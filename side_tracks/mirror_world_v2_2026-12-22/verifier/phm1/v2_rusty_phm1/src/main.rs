use std::f64::consts::PI;
use std::fs;
use std::path::Path;
use std::sync::Arc;
use std::time::Instant;

use cvode::{CvodeBuilder, DenseMat, Method, Task};
use nvector::SerialVector;
use rayon::prelude::*;
use serde::Serialize;

// Fundamental constants in MeV / s units
const HBAR_MEV_S: f64 = 6.582119569e-22;
const M_PL_MEV: f64 = 1.22091e22; // unreduced Planck mass in MeV
const G_F_MEV2: f64 = 1.1663787e-11; // MeV^-2
const ALPHA_EM: f64 = 1.0 / 137.035999084;
const M_E: f64 = 0.51099895; // MeV
const M_MU: f64 = 105.6583755; // MeV
const M_NUCLEON_GEV: f64 = 0.93891875;
const M_XE_GEV: f64 = 131.293 * 0.9314941;
const Z_OVER_A_XE: f64 = 54.0 / 131.293;
const HBARC2_GEV2_CM2: f64 = 0.389379372e-27;

// Escudero 2001.04466 (NUDEC_BSM) weak couplings & FD Pauli-blocking factors
const G_EL: f64 = 0.727;
const G_ER: f64 = 0.233;
const G_ML: f64 = -0.273;
const G_MR: f64 = 0.233;
const F_A_FD: f64 = 0.884108;
const F_S_FD: f64 = 0.828743;

const N_Q_DEFAULT: usize = 40; // Comoving momentum grid for exact dark photon distribution f_A'(q_i)

fn gauss_legendre(n: usize) -> (Vec<f64>, Vec<f64>) {
    let mut nodes = vec![0.0; n];
    let mut weights = vec![0.0; n];
    let m = (n + 1) / 2;
    for i in 0..m {
        let mut z = (PI * ((i as f64) + 0.75) / ((n as f64) + 0.5)).cos();
        let mut pp;
        loop {
            let mut p1 = 1.0;
            let mut p2 = 0.0;
            for j in 1..=n {
                let p3 = p2;
                p2 = p1;
                p1 = ((2 * j - 1) as f64 * z * p2 - ((j - 1) as f64) * p3) / (j as f64);
            }
            pp = (n as f64) * (z * p1 - p2) / (z * z - 1.0);
            let z1 = z;
            z = z1 - p1 / pp;
            if (z - z1).abs() < 1e-15 {
                break;
            }
        }
        nodes[i] = -z;
        nodes[n - 1 - i] = z;
        let w = 2.0 / ((1.0 - z * z) * pp * pp);
        weights[i] = w;
        weights[n - 1 - i] = w;
    }
    (nodes, weights)
}

/// Exact Fermi-Dirac thermodynamic table for massive fermions (e^\pm, \mu^\pm, g=4).
struct FermionThermo {
    x_max: f64,
    dx: f64,
    i_rho: Vec<f64>,
    i_p: Vec<f64>,
    i_drho: Vec<f64>,
}

impl FermionThermo {
    fn build() -> Self {
        let n = 4000usize;
        let x_max = 80.0;
        let dx = x_max / (n as f64);
        let (gx, gw) = gauss_legendre(64);
        let norm_rho = 120.0 / (7.0 * PI.powi(4));
        let norm_p = 360.0 / (7.0 * PI.powi(4));
        let norm_drho = 30.0 / (7.0 * PI.powi(4));
        let mut i_rho = Vec::with_capacity(n + 1);
        let mut i_p = Vec::with_capacity(n + 1);
        let mut i_drho = Vec::with_capacity(n + 1);
        for i in 0..=n {
            let x = (i as f64) * dx;
            if x == 0.0 {
                i_rho.push(1.0);
                i_p.push(1.0);
                i_drho.push(1.0);
                continue;
            }
            let c = 4.0;
            let (mut sr, mut sp, mut sd) = (0.0, 0.0, 0.0);
            for (&z, &w) in gx.iter().zip(gw.iter()) {
                let omz = 1.0 - z;
                let s = c * (1.0 + z) / omz;
                let jac = 2.0 * c / (omz * omz);
                let e = x + s;
                if e > 500.0 {
                    continue;
                }
                let u2 = s * (s + 2.0 * x);
                let u = u2.sqrt();
                let em = (-e).exp();
                let denom = 1.0 + em;
                let f = em / denom;
                let df_fact = f / denom;
                sr += w * jac * u * e * e * f;
                sp += w * jac * u2 * u / 3.0 * f;
                sd += w * jac * u * e * e * e * df_fact;
            }
            i_rho.push(norm_rho * sr);
            i_p.push(norm_p * sp);
            i_drho.push(norm_drho * sd);
        }
        Self { x_max, dx, i_rho, i_p, i_drho }
    }

    #[inline]
    fn interp(tbl: &[f64], x: f64, dx: f64, x_max: f64) -> f64 {
        if x <= 0.0 {
            return 1.0;
        }
        if x >= x_max {
            return 0.0;
        }
        let pos = x / dx;
        let idx = (pos as usize).min(tbl.len() - 2);
        let f = pos - (idx as f64);
        tbl[idx] * (1.0 - f) + tbl[idx + 1] * f
    }

    /// Returns (rho, P, drho/dT) for a g=4 Dirac fermion of mass m at temperature T.
    #[inline]
    fn eval(&self, m: f64, t: f64) -> (f64, f64, f64) {
        let x = m / t;
        let ir = Self::interp(&self.i_rho, x, self.dx, self.x_max);
        let ip = Self::interp(&self.i_p, x, self.dx, self.x_max);
        let id = Self::interp(&self.i_drho, x, self.dx, self.x_max);
        let c4 = (7.0 / 8.0) * (PI * PI / 30.0) * 4.0;
        let t3 = t * t * t;
        let t4 = t3 * t;
        (c4 * t4 * ir, (c4 / 3.0) * t4 * ip, 4.0 * c4 * t3 * id)
    }
}

/// Dark photon decay width Gamma(A' -> e+e- [+ mu+mu-]) in MeV for given m (MeV) and epsilon.
fn gamma_ap_mev(m: f64, eps: f64) -> (f64, f64) {
    let ch = |ml: f64| -> f64 {
        if m <= 2.0 * ml {
            return 0.0;
        }
        let r = ml * ml / (m * m);
        (eps * eps * ALPHA_EM * m / 3.0) * (1.0 - 4.0 * r).sqrt() * (1.0 + 2.0 * r)
    };
    (ch(M_E), ch(M_MU))
}

fn eps_from_tau(m: f64, tau_s: f64) -> f64 {
    let (ge1, gm1) = gamma_ap_mev(m, 1.0);
    let g1_mev = ge1 + gm1;
    let g_target_mev = HBAR_MEV_S / tau_s;
    (g_target_mev / g1_mev).sqrt()
}

/// Exact spin-averaged Pauli-blocking / Bose-enhancement factor B(E, p, T) for A' <-> l+ l-.
#[inline]
fn pauli_bose_factor(e: f64, p: f64, t: f64, m: f64, ml: f64) -> f64 {
    if m <= 2.0 * ml || t <= 0.0 {
        return 1.0;
    }
    let beta = (1.0 - 4.0 * ml * ml / (m * m)).sqrt();
    let dp = p * beta;
    if dp / t < 1e-4 {
        return (e / (4.0 * t)).tanh();
    }
    let ep = 0.5 * (e + dp);
    let em = 0.5 * (e - dp);
    let l1 = (-ep / t).exp().ln_1p();
    let l2 = (-em / t).exp().ln_1p();
    (1.0 + (2.0 * t / dp) * (l1 - l2)).clamp(1e-12, 1.0)
}

/// Build n_q-point comoving momentum quadrature covering BOTH frozen BE at x*T_init and thermal eq up to 1000 MeV.
fn build_q_grid(t_init: f64, x_init: f64, m: f64, n_q: usize) -> (Vec<f64>, Vec<f64>) {
    let q_scale = (x_init * t_init).max(10.0);
    let q_mid = 8.0 * q_scale;
    let q_max = (25.0 * q_scale).max(20.0 * m.min(60.0)).max(600.0);
    let (gx, gw) = gauss_legendre(n_q / 2);
    let mut qs = Vec::with_capacity(n_q);
    let mut ws = Vec::with_capacity(n_q);

    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let u = 0.5 * (z + 1.0);
        let wu = 0.5 * w;
        let q = q_mid * u.powf(1.5);
        let dq_du = 1.5 * q_mid * u.sqrt();
        qs.push(q);
        ws.push(wu * dq_du);
    }
    let l0 = q_mid.ln();
    let l1 = q_max.ln();
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let lq = l0 + 0.5 * (z + 1.0) * (l1 - l0);
        let q = lq.exp();
        let dq = 0.5 * (l1 - l0) * q;
        qs.push(q);
        ws.push(w * dq);
    }
    (qs, ws)
}

#[inline]
fn weak_f_fd(t1: f64, t2: f64) -> f64 {
    let dt = t1 - t2;
    let t1_4 = t1 * t1 * t1 * t1;
    let t2_4 = t2 * t2 * t2 * t2;
    let diff9 = if dt.abs() < 1e-4 * t1.max(t2) {
        let tm = 0.5 * (t1 + t2);
        9.0 * tm.powi(8) * dt * (1.0 + (7.0 / 3.0) * (dt / (2.0 * tm)).powi(2))
    } else {
        t1.powi(9) - t2.powi(9)
    };
    32.0 * F_A_FD * diff9 + 56.0 * F_S_FD * t1_4 * t2_4 * dt
}

#[derive(Clone, Copy)]
struct SimOpts {
    t_init: f64,
    n_q: usize,
    rtol: f64,
    use_me_supp: bool,
    init_massive_eq: bool,
    mu_to_nu_split: bool, // If true, A'->mu+mu- sends 2/3 of 2 m_mu equally to nu_e and nu_mu (rest-decay partition)
}

impl Default for SimOpts {
    fn default() -> Self {
        Self {
            t_init: 20.0,
            n_q: N_Q_DEFAULT,
            rtol: 1e-7,
            use_me_supp: true,
            init_massive_eq: false,
            mu_to_nu_split: false,
        }
    }
}

struct PhmSystem {
    ferm: Arc<FermionThermo>,
    m: f64,
    gamma_ee: f64,
    gamma_mumu: f64,
    qs: Vec<f64>,
    ws: Vec<f64>,
    include_ap: bool,
    use_me_supp: bool,
    mu_to_nu_split: bool,
}

impl PhmSystem {
    fn eval_rhs(&self, n_ln_a: f64, y: &[f64], ydot: &mut [f64]) -> Result<(), String> {
        let tg = y[0];
        let tne = y[1];
        let tnm = y[2];
        if !tg.is_finite() || !tne.is_finite() || !tnm.is_finite() || tg <= 1e-6 || tne <= 1e-6 || tnm <= 1e-6 {
            return Err(format!("bad T at N={n_ln_a}: ({tg}, {tne}, {tnm})"));
        }

        let rho_g = (PI * PI / 15.0) * tg.powi(4);
        let drho_g = 4.0 * (PI * PI / 15.0) * tg.powi(3);
        let (rho_e, p_e, drho_e) = self.ferm.eval(M_E, tg);
        let (rho_mu, p_mu, drho_mu) = self.ferm.eval(M_MU, tg);

        let c_nu = (7.0 / 8.0) * (PI * PI / 15.0);
        let rho_ne = c_nu * tne.powi(4);
        let rho_nm = c_nu * tnm.powi(4);
        let drho_ne = 4.0 * c_nu * tne.powi(3);
        let drho_nm = 4.0 * c_nu * tnm.powi(3);

        let inv_a = (-n_ln_a).exp();
        let inv_a3 = (-3.0 * n_ln_a).exp();
        let pref_ap = 3.0 / (2.0 * PI * PI) * inv_a3;
        let n_q = self.qs.len();

        let mut rho_ap = 0.0;
        if self.include_ap {
            for i in 0..n_q {
                let fi = y[3 + i];
                if !fi.is_finite() {
                    return Err(format!("non-finite f_{i} at N={n_ln_a}"));
                }
                let p = self.qs[i] * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                rho_ap += self.ws[i] * self.qs[i] * self.qs[i] * e * fi.max(0.0);
            }
            rho_ap *= pref_ap;
        }

        let rho_tot = rho_g + rho_e + rho_mu + rho_ne + 2.0 * rho_nm + rho_ap;
        let h = ((8.0 * PI / 3.0) * rho_tot).sqrt() / M_PL_MEV;

        let f_me_supp = if self.use_me_supp {
            rho_e / ((7.0 / 8.0) * (PI * PI / 30.0) * 4.0 * tg.powi(4))
        } else {
            1.0
        };
        let pref_w = G_F_MEV2 * G_F_MEV2 / PI.powi(5);
        let ge2 = 4.0 * (G_EL * G_EL + G_ER * G_ER);
        let gm2 = 4.0 * (G_ML * G_ML + G_MR * G_MR);

        let f_g_ne = f_me_supp * weak_f_fd(tg, tne);
        let f_g_nm = f_me_supp * weak_f_fd(tg, tnm);
        let f_nm_ne = weak_f_fd(tnm, tne);

        let mut drho_ne_dt = pref_w * (ge2 * f_g_ne + 2.0 * f_nm_ne);
        let mut drho_nm_dt = pref_w * (gm2 * f_g_nm - f_nm_ne);

        let mut drho_em_from_ap_dt = 0.0;
        let mut drho_ne_from_mu_dt = 0.0;
        let mut drho_nm_from_mu_dt = 0.0;
        if self.include_ap {
            for i in 0..n_q {
                let fi = y[3 + i];
                let q = self.qs[i];
                let p = q * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                let feq = if e / tg > 600.0 {
                    0.0
                } else {
                    1.0 / ((e / tg).exp_m1())
                };
                let gee_eff = self.gamma_ee * pauli_bose_factor(e, p, tg, self.m, M_E);
                let gmu_eff = self.gamma_mumu * pauli_bose_factor(e, p, tg, self.m, M_MU);
                let g_eff = gee_eff + gmu_eff;
                let rate = (self.m / e) * g_eff;
                let df_dt = -rate * (fi - feq);
                ydot[3 + i] = df_dt / h;
                let wq2 = self.ws[i] * q * q;
                let de_ee = wq2 * self.m * gee_eff * (fi - feq);
                let de_mu = wq2 * self.m * gmu_eff * (fi - feq);
                if self.mu_to_nu_split && gmu_eff > 0.0 && fi > feq {
                    // Muons stop in ~1e-15 s (losing kinetic energy E - 2 m_mu to EM) then decay at rest:
                    // 1/3 of 2 m_mu -> e+- (EM), 1/3 -> nu_e, 1/3 -> nu_mu (counted per flavor: 1/6 of 2 m_mu per mu/tau? No, 1 nu_mu per decay -> split 1/2 across the 2 nu_{mu,tau} flavors in drho_nm_dt!)
                    let frac_nu_tot = (4.0 / 3.0) * M_MU / e; // fraction of A' energy going to (nu_e + nu_mu)
                    let frac_em = (1.0 - frac_nu_tot).max(0.0);
                    drho_em_from_ap_dt += de_ee + frac_em * de_mu;
                    drho_ne_from_mu_dt += 0.5 * frac_nu_tot * de_mu; // goes to nu_e (1 flavor)
                    drho_nm_from_mu_dt += 0.25 * frac_nu_tot * de_mu; // goes to nu_mu (so 2*drho_nm_from_mu_dt = 0.5 * frac_nu_tot * de_mu)
                } else {
                    drho_em_from_ap_dt += de_ee + de_mu;
                }
            }
            drho_em_from_ap_dt *= pref_ap;
            drho_ne_from_mu_dt *= pref_ap;
            drho_nm_from_mu_dt *= pref_ap;
        }
        drho_ne_dt += drho_ne_from_mu_dt;
        drho_nm_dt += drho_nm_from_mu_dt;

        let num_g = 4.0 * rho_g
            + 3.0 * (rho_e + p_e + rho_mu + p_mu)
            + (pref_w * (ge2 * f_g_ne + 2.0 * gm2 * f_g_nm) - drho_em_from_ap_dt) / h;
        let den_g = drho_g + drho_e + drho_mu;
        ydot[0] = -num_g / den_g;
        ydot[1] = -tne + (drho_ne_dt / h) / drho_ne;
        ydot[2] = -tnm + (drho_nm_dt / h) / drho_nm;

        Ok(())
    }

    fn eval_jac_fd(&self, n_ln_a: f64, y: &[f64], jmat: &mut DenseMat) -> Result<(), String> {
        let dim = y.len();
        let mut f0 = vec![0.0; dim];
        self.eval_rhs(n_ln_a, y, &mut f0)?;
        for col in 0..dim {
            for row in 0..dim {
                jmat.cols[col][row] = 0.0;
            }
        }
        let mut yp = y.to_vec();
        let mut fp = vec![0.0; dim];
        for col in 0..3 {
            let eps = 1e-7 * y[col].abs().max(1e-6);
            yp[col] = y[col] + eps;
            self.eval_rhs(n_ln_a, &yp, &mut fp)?;
            yp[col] = y[col];
            for row in 0..dim {
                jmat.cols[col][row] = (fp[row] - f0[row]) / eps;
            }
        }
        if self.include_ap {
            let tg = y[0];
            let tne = y[1];
            let tnm = y[2];
            let rho_g = (PI * PI / 15.0) * tg.powi(4);
            let drho_g = 4.0 * (PI * PI / 15.0) * tg.powi(3);
            let (rho_e, _, drho_e) = self.ferm.eval(M_E, tg);
            let (rho_mu, _, drho_mu) = self.ferm.eval(M_MU, tg);
            let c_nu = (7.0 / 8.0) * (PI * PI / 15.0);
            let drho_ne = 4.0 * c_nu * tne.powi(3);
            let drho_nm = 4.0 * c_nu * tnm.powi(3);
            let inv_a = (-n_ln_a).exp();
            let inv_a3 = (-3.0 * n_ln_a).exp();
            let pref_ap = 3.0 / (2.0 * PI * PI) * inv_a3;
            let n_q = self.qs.len();
            let mut rho_ap = 0.0;
            for i in 0..n_q {
                let p = self.qs[i] * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                rho_ap += self.ws[i] * self.qs[i] * self.qs[i] * e * y[3 + i].max(0.0);
            }
            rho_ap *= pref_ap;
            let rho_tot = rho_g + rho_e + rho_mu + c_nu * (tne.powi(4) + 2.0 * tnm.powi(4)) + rho_ap;
            let h = ((8.0 * PI / 3.0) * rho_tot).sqrt() / M_PL_MEV;
            let den_g = drho_g + drho_e + drho_mu;

            for i in 0..n_q {
                let q = self.qs[i];
                let p = q * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                let gee_eff = self.gamma_ee * pauli_bose_factor(e, p, tg, self.m, M_E);
                let gmu_eff = self.gamma_mumu * pauli_bose_factor(e, p, tg, self.m, M_MU);
                let g_eff = gee_eff + gmu_eff;
                let rate = (self.m / e) * g_eff;
                jmat.cols[3 + i][3 + i] = -rate / h;
                if self.mu_to_nu_split && gmu_eff > 0.0 {
                    let frac_nu_tot = (4.0 / 3.0) * M_MU / e;
                    let frac_em = (1.0 - frac_nu_tot).max(0.0);
                    let wq2m = pref_ap * self.ws[i] * q * q * self.m;
                    jmat.cols[3 + i][0] = wq2m * (gee_eff + frac_em * gmu_eff) / (h * den_g);
                    jmat.cols[3 + i][1] = wq2m * (0.5 * frac_nu_tot * gmu_eff) / (h * drho_ne);
                    jmat.cols[3 + i][2] = wq2m * (0.25 * frac_nu_tot * gmu_eff) / (h * drho_nm);
                } else {
                    jmat.cols[3 + i][0] = pref_ap * self.ws[i] * q * q * self.m * g_eff / (h * den_g);
                }
            }
        }
        Ok(())
    }
}

fn integrate_phm(
    ferm: Arc<FermionThermo>,
    m: f64,
    tau_s: f64,
    x_init: f64,
    include_ap: bool,
    opts: SimOpts,
) -> (f64, f64, f64, f64) {
    let t_init = opts.t_init;
    let n_q = opts.n_q;
    let (qs, ws) = if include_ap {
        build_q_grid(t_init, x_init, m, n_q)
    } else {
        (vec![], vec![])
    };
    let (gamma_ee, gamma_mumu) = if include_ap {
        let eps = eps_from_tau(m, tau_s);
        gamma_ap_mev(m, eps)
    } else {
        (0.0, 0.0)
    };

    let dim = if include_ap { 3 + n_q } else { 3 };
    let mut y0 = vec![0.0; dim];
    y0[0] = t_init;
    y0[1] = t_init;
    y0[2] = t_init;
    if include_ap {
        let tp0 = x_init * t_init;
        for i in 0..n_q {
            let e0 = if opts.init_massive_eq {
                (m * m + qs[i] * qs[i]).sqrt()
            } else {
                qs[i]
            };
            let z = e0 / tp0;
            y0[3 + i] = if z > 600.0 { 0.0 } else { 1.0 / z.exp_m1() };
        }
    }

    let sys = Arc::new(PhmSystem {
        ferm,
        m,
        gamma_ee,
        gamma_mumu,
        qs,
        ws,
        include_ap,
        use_me_supp: opts.use_me_supp,
        mu_to_nu_split: opts.mu_to_nu_split,
    });
    let sys_rhs = sys.clone();
    let sys_jac = sys.clone();

    let mut solver = CvodeBuilder::new(Method::Bdf)
        .rtol(opts.rtol)
        .atol(opts.rtol * 1e-4)
        .max_steps(300_000)
        .max_step(0.05)
        .init_step(1e-5)
        .jacobian(move |n, y, jmat: &mut DenseMat| sys_jac.eval_jac_fd(n, y, jmat))
        .build(
            move |n, y, ydot| sys_rhs.eval_rhs(n, y, ydot),
            0.0,
            SerialVector::from_slice(&y0),
        )
        .expect("cvode build phm1");

    let mut y_end = y0.clone();
    loop {
        let (n_curr, ys) = solver.solve(25.0, Task::OneStep).expect("cvode step phm1");
        y_end.copy_from_slice(ys);
        let tg = y_end[0];
        let mut rho_ap = 0.0;
        if include_ap {
            let inv_a = (-n_curr).exp();
            let inv_a3 = (-3.0 * n_curr).exp();
            for i in 0..n_q {
                let p = sys.qs[i] * inv_a;
                let e = (m * m + p * p).sqrt();
                rho_ap += sys.ws[i] * sys.qs[i] * sys.qs[i] * e * y_end[3 + i].max(0.0);
            }
            rho_ap *= 3.0 / (2.0 * PI * PI) * inv_a3;
        }
        let rho_g = (PI * PI / 15.0) * tg.powi(4);
        if tg <= 0.008 && rho_ap / rho_g < 1e-7 {
            break;
        }
        if n_curr > 22.0 {
            break;
        }
    }
    let tg = y_end[0];
    let tne = y_end[1];
    let tnm = y_end[2];
    let neff = (11.0_f64 / 4.0).powf(4.0 / 3.0) * ((tne / tg).powi(4) + 2.0 * (tnm / tg).powi(4));
    (neff, tg, tne / tg, tnm / tg)
}

// -------------------- Direct Detection (Exact HEPData LZ, q=0 AND finite-q recoil-matched) --------------------
struct LzTable {
    masses: Vec<f64>,
    obs: Vec<f64>,
    med: Vec<f64>,
}

impl LzTable {
    fn load(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("read lz");
        let (mut m, mut o, mut med) = (vec![], vec![], vec![]);
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') || s.starts_with("mass") {
                continue;
            }
            let p: Vec<f64> = s.split(',').map(|w| w.trim().parse().unwrap()).collect();
            m.push(p[0]);
            o.push(p[1]);
            med.push(p[2]);
        }
        Self { masses: m, obs: o, med }
    }

    fn interp(&self, mass: f64) -> (f64, f64) {
        for i in 0..(self.masses.len() - 1) {
            if mass >= self.masses[i] && mass <= self.masses[i + 1] {
                let t = (mass.ln() - self.masses[i].ln()) / (self.masses[i + 1].ln() - self.masses[i].ln());
                let o = (self.obs[i].ln() + t * (self.obs[i + 1].ln() - self.obs[i].ln())).exp();
                let med = (self.med[i].ln() + t * (self.med[i + 1].ln() - self.med[i].ln())).exp();
                return (o, med);
            }
        }
        panic!("mass {mass} out of LZ bounds");
    }
}

fn helm_f2_xe(q_gev: f64) -> f64 {
    let hbar_c = 0.19732698;
    let q_fm = q_gev / hbar_c;
    let a = 0.52_f64;
    let s = 0.9_f64;
    let c = 1.23 * 131.293_f64.cbrt() - 0.60;
    let r_n = (c * c + (7.0 / 3.0) * PI * PI * a * a - 5.0 * s * s).sqrt();
    let qr = q_fm * r_n;
    let j1 = if qr < 1e-6 { qr / 3.0 } else { qr.sin() / (qr * qr) - qr.cos() / qr };
    let f = 3.0 * j1 / qr.max(1e-12) * (-0.5 * (q_fm * s).powi(2)).exp();
    f * f
}

/// Standard Halo Model eta(v_min) (v0=220, vE=232, vesc=544 km/s) up to overall constant (cancels in rate ratio!).
fn shm_eta(v_min_km_s: f64) -> f64 {
    let v0 = 220.0_f64;
    let ve = 232.0_f64;
    let vesc = 544.0_f64;
    if v_min_km_s >= vesc + ve {
        return 0.0;
    }
    let (gx, gw) = gauss_legendre(32);
    // Integrate v in [v_min, v_esc + v_E], average over cos_theta so |v + v_E| <= v_esc
    let hi = vesc + ve;
    let mut sum = 0.0;
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let v = 0.5 * ((hi - v_min_km_s) * z + (hi + v_min_km_s));
        let dv = 0.5 * (hi - v_min_km_s);
        // angular integral of exp(-|v + v_E|^2 / v0^2) over cos_th in [-1, 1] with |v+v_E| <= v_esc:
        // |v + v_E|^2 = v^2 + vE^2 + 2 v vE c <= vesc^2 => c <= (vesc^2 - v^2 - vE^2)/(2 v vE)
        let c_max = ((vesc * vesc - v * v - ve * ve) / (2.0 * v * ve)).min(1.0);
        if c_max <= -1.0 {
            continue;
        }
        let u_lo = (v - ve).abs() / v0;
        let u_hi = (v * v + ve * ve + 2.0 * v * ve * c_max).max(0.0).sqrt() / v0;
        // int_{-1}^{c_max} exp(-(v^2+vE^2+2 v vE c)/v0^2) dc = (v0^2 / (2 v vE)) [exp(-u_lo^2) - exp(-u_hi^2)]
        let ang = (v0 * v0 / (2.0 * v * ve)) * ((-u_lo * u_lo).exp() - (-u_hi * u_hi).exp());
        sum += w * dv * v * ang; // v^2 / v = v
    }
    sum
}

/// Compute exact epsilon_max from LZ (both contact q=0 AND recoil-rate-matched finite-q over E_R in [2, 50] keV).
fn eps_max_lz(m_dm_gev: f64, m_ap_mev: f64, sigma_lz_cm2: f64) -> (f64, f64) {
    let mu_n = m_dm_gev * M_NUCLEON_GEV / (m_dm_gev + M_NUCLEON_GEV);
    let m_ap_gev = m_ap_mev * 1e-3;
    // Contact (q = 0): sigma_n^SI = 16 pi alpha^2 eps^2 mu_n^2 (Z/A)^2 hbarc^2 / m_ap^4
    let pref = 16.0 * PI * ALPHA_EM * ALPHA_EM * mu_n * mu_n * Z_OVER_A_XE * Z_OVER_A_XE * HBARC2_GEV2_CM2;
    let eps_q0 = (sigma_lz_cm2 * m_ap_gev.powi(4) / pref).sqrt();

    // Finite-q recoil-rate matching over E_R in [2, 50] keV (for 5.03 GeV, E_max ~ 2.5 keV, use [0.5, 50] keV so 5.03 GeV has non-zero rate!)
    let mu_xe = m_dm_gev * M_XE_GEV / (m_dm_gev + M_XE_GEV);
    let er_min = if m_dm_gev < 10.0 { 0.5e-6 } else { 2.0e-6 }; // GeV
    let er_max = 50.0e-6; // GeV
    let (gx, gw) = gauss_legendre(48);
    let (mut r_contact, mut r_light) = (0.0, 0.0);
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let er = 0.5 * ((er_max - er_min) * z + (er_max + er_min));
        let der = 0.5 * (er_max - er_min);
        let q = (2.0 * M_XE_GEV * er).sqrt(); // GeV
        let v_min_c = (M_XE_GEV * er / (2.0 * mu_xe * mu_xe)).sqrt();
        let v_min_kms = v_min_c * 299792.458;
        let eta = shm_eta(v_min_kms);
        if eta <= 0.0 {
            continue;
        }
        let f2 = helm_f2_xe(q);
        let w_er = w * der * eta * f2;
        r_contact += w_er;
        r_light += w_er / (1.0 + (q / m_ap_gev).powi(2)).powi(2);
    }
    let eps_fin_q = if r_light > 0.0 {
        eps_q0 * (r_contact / r_light).sqrt()
    } else {
        eps_q0
    };
    (eps_q0, eps_fin_q)
}

// -------------------- SN1987A + LESNe + Beam-Dump Polygon Checkers --------------------
fn eps_band_poly(poly: &[(f64, f64)], m_mev: f64) -> Option<(f64, f64)> {
    let lm = m_mev.log10();
    let n = poly.len();
    let mut hits = Vec::new();
    for i in 0..n {
        let x1 = poly[i].0.log10();
        let y1 = poly[i].1.log10();
        let x2 = poly[(i + 1) % n].0.log10();
        let y2 = poly[(i + 1) % n].1.log10();
        if (x1 <= lm && lm < x2) || (x2 <= lm && lm < x1) {
            let t = (lm - x1) / (x2 - x1);
            hits.push(10.0_f64.powf(y1 + t * (y2 - y1)));
        }
    }
    if hits.len() >= 2 {
        let lo = hits.iter().cloned().fold(f64::INFINITY, f64::min);
        let hi = hits.iter().cloned().fold(0.0_f64, f64::max);
        Some((lo, hi))
    } else {
        None
    }
}

fn beam_dump_eps_min(bd: &[(f64, f64)], m_mev: f64) -> f64 {
    if m_mev <= bd[0].0 {
        return bd[0].1;
    }
    for i in 0..(bd.len() - 1) {
        if m_mev >= bd[i].0 && m_mev <= bd[i + 1].0 {
            let t = (m_mev.ln() - bd[i].0.ln()) / (bd[i + 1].0.ln() - bd[i].0.ln());
            return (bd[i].1.ln() + t * (bd[i + 1].1.ln() - bd[i].1.ln())).exp();
        }
    }
    1e-6
}

#[derive(Serialize)]
struct GridPoint {
    x: f64,
    m_mev: f64,
    dn_at_tau_0003: f64,
    dn_at_tau_001: f64,
    dn_at_tau_003: f64,
    dn_at_tau_01: f64,
    dn_at_tau_03: f64,
    dn_at_tau_1: f64,
    dn_at_tau_3: f64,
    tau_max_s: Option<f64>,
    eps_min: Option<f64>,
    eps_lz_q0_5: f64,
    eps_lz_fq_5: f64,
    eps_lz_q0_166: f64,
    eps_lz_fq_166: f64,
    eps_lz_q0_469: f64,
    eps_lz_fq_469: f64,
    eps_beam_dump: f64,
    sn_fischer: Option<(f64, f64)>,
    sn_sfho188: Option<(f64, f64)>,
    sn_ls220: Option<(f64, f64)>,
    sn_lesne: Option<(f64, f64)>,
}

fn find_tau_max_near(ferm: Arc<FermionThermo>, neff_sm: f64, x: f64, m: f64, t_hint: f64, opts: SimOpts) -> Option<f64> {
    let dn_at = |tau: f64| -> f64 {
        integrate_phm(ferm.clone(), m, tau, x, true, opts).0 - neff_sm
    };
    let mut lo = t_hint * 0.85;
    let mut hi = t_hint * 1.15;
    while dn_at(lo) < -0.194 && lo > 1e-4 { lo *= 0.5; }
    while dn_at(hi) > -0.194 && hi < 50.0 { hi *= 2.0; }
    if dn_at(lo) < -0.194 || dn_at(hi) > -0.194 {
        return None;
    }
    let (mut a, mut b) = (lo.ln(), hi.ln());
    for _ in 0..18 {
        let mid = 0.5 * (a + b);
        if dn_at(mid.exp()) > -0.194 { a = mid; } else { b = mid; }
    }
    Some((0.5 * (a + b)).exp())
}

fn find_tau_max(ferm: Arc<FermionThermo>, neff_sm: f64, x: f64, m: f64, opts: SimOpts) -> Option<f64> {
    let dn_at = |tau: f64| -> f64 {
        integrate_phm(ferm.clone(), m, tau, x, true, opts).0 - neff_sm
    };
    let dn0003 = dn_at(0.003);
    if dn0003 < -0.194 {
        if dn_at(1e-4) < -0.194 {
            None
        } else {
            let (mut a, mut b) = (1e-4_f64.ln(), 0.003_f64.ln());
            for _ in 0..24 {
                let mid = 0.5 * (a + b);
                if dn_at(mid.exp()) > -0.194 { a = mid; } else { b = mid; }
            }
            Some((0.5 * (a + b)).exp())
        }
    } else {
        let mut a = 0.003_f64.ln();
        let mut b = 3.0_f64.ln();
        if dn_at(3.0) > -0.194 {
            let mut hi = 3.0_f64;
            while hi < 100.0 && dn_at(hi) > -0.194 {
                a = hi.ln();
                hi *= 2.0;
            }
            b = hi.ln();
        }
        if dn_at(b.exp()) < -0.194 {
            for _ in 0..24 {
                let mid = 0.5 * (a + b);
                if dn_at(mid.exp()) > -0.194 { a = mid; } else { b = mid; }
            }
            Some((0.5 * (a + b)).exp())
        } else {
            None
        }
    }
}

fn main() {
    let t0 = Instant::now();
    let base = Path::new("/home/antigravity/miroir_v2_phm1/aveugle");
    let ferm = Arc::new(FermionThermo::build());
    let lz_low = LzTable::load(&base.join("lz_si_3_9GeV.csv"));
    let lz_hi = LzTable::load(&base.join("lz_si_full_v2.csv"));

    let sn_map: std::collections::HashMap<String, Vec<(f64, f64)>> =
        serde_json::from_str(&fs::read_to_string(base.join("sn_2610_35379_polygons.json")).unwrap()).unwrap();
    let bd_curve: Vec<(f64, f64)> =
        serde_json::from_str(&fs::read_to_string(base.join("beam_dump_2610_35379.json")).unwrap()).unwrap();

    // 1. SM baseline + tolerance & m_e convergence checks
    let opts_hi = SimOpts { rtol: 1e-9, ..SimOpts::default() };
    let opts_lo = SimOpts { rtol: 1e-6, ..SimOpts::default() };
    let opts_nome = SimOpts { rtol: 1e-9, use_me_supp: false, ..SimOpts::default() };
    let (neff_sm, tg_sm, rne_sm, rnm_sm) = integrate_phm(ferm.clone(), 0.0, 1.0, 0.0, false, opts_hi);
    let (neff_sm_lo, _, _, _) = integrate_phm(ferm.clone(), 0.0, 1.0, 0.0, false, opts_lo);
    let (neff_sm_nome, _, _, _) = integrate_phm(ferm.clone(), 0.0, 1.0, 0.0, false, opts_nome);
    println!("=== 1. SM BASELINE ===");
    println!("  N_eff^SM (rtol=1e-9, m_e supp) = {neff_sm:.6} (T_g={tg_sm:.4}, Tne/Tg={rne_sm:.6}, Tnm/Tg={rnm_sm:.6})");
    println!("  N_eff^SM (rtol=1e-6)           = {neff_sm_lo:.6} (diff = {:.2e})", (neff_sm - neff_sm_lo).abs());
    println!("  N_eff^SM (m_e=0 weak rates)    = {neff_sm_nome:.6} (diff = {:+.5})", neff_sm_nome - neff_sm);

    // 2. Equilibrium minimum dark photon mass (Delta N = -0.194 at tau -> 0)
    println!("\n=== 2. EQUILIBRIUM MINIMUM DARK PHOTON MASS (Delta N = -0.194) ===");
    let opts_eq = SimOpts { rtol: 1e-8, init_massive_eq: true, ..SimOpts::default() };
    let eq_dn = |m: f64, o: SimOpts, base_sm: f64| -> f64 {
        integrate_phm(ferm.clone(), m, 1e-4, 1.0, true, o).0 - base_sm
    };
    for &m_test in &[8.0, 10.0, 12.0, 13.0, 14.0, 16.0, 20.0] {
        println!("  m = {m_test:5.1} MeV (eq, tau=1e-4 s): Delta N = {:+.5}", eq_dn(m_test, opts_eq, neff_sm));
    }
    let solve_m_eq = |o: SimOpts, base_sm: f64| -> f64 {
        let (mut lo_m, mut hi_m) = (6.0_f64, 25.0_f64);
        for _ in 0..35 {
            let mid = 0.5 * (lo_m + hi_m);
            if eq_dn(mid, o, base_sm) < -0.194 { lo_m = mid; } else { hi_m = mid; }
        }
        0.5 * (lo_m + hi_m)
    };
    let m_min_eq = solve_m_eq(opts_eq, neff_sm);
    let m_min_eq_t30 = solve_m_eq(SimOpts { t_init: 30.0, n_q: 80, rtol: 1e-9, init_massive_eq: true, ..SimOpts::default() }, neff_sm);
    let m_min_eq_nome = solve_m_eq(SimOpts { rtol: 1e-8, use_me_supp: false, init_massive_eq: true, ..SimOpts::default() }, neff_sm_nome);
    let dn_check_t5 = integrate_phm(ferm.clone(), m_min_eq, 1e-5, 1.0, true, opts_eq).0 - neff_sm;
    println!("  ==> m_min^eq (T0=20, N_Q=40, massive BE) = {m_min_eq:.4} MeV");
    println!("  ==> m_min^eq (T0=30, N_Q=80, rtol=1e-9)  = {m_min_eq_t30:.4} MeV (diff = {:+.4} MeV)", m_min_eq_t30 - m_min_eq);
    println!("  ==> m_min^eq (m_e=0 weak rates)          = {m_min_eq_nome:.4} MeV (diff = {:+.4} MeV)", m_min_eq_nome - m_min_eq);
    println!("  Check at tau=1e-5 s: Delta N({m_min_eq:.3} MeV) = {dn_check_t5:+.5}");

    // 3. Full (x, m) grid sweep: x in {0.35, 0.60, 1.26}, 22 masses in [14..450] MeV
    println!("\n=== 3. BLIND PHM1 GRID SWEEP (x = 0.35, 0.60, 1.26; m = 14..450 MeV) ===");
    let xs = [0.35, 0.60, 1.26];
    let masses = [
        14.0, 15.0, 16.0, 18.0, 20.0, 25.0, 30.0, 40.0, 50.0, 70.0, 100.0,
        130.0, 160.0, 200.0, 210.0, 215.0, 230.0, 260.0, 300.0, 350.0, 400.0, 450.0,
    ];
    let (sig_5, med_5) = lz_low.interp(5.03);
    let (sig_166, med_166) = lz_hi.interp(166.0);
    let (sig_469, med_469) = lz_hi.interp(469.0);
    println!("  Real HEPData LZ: 5.03 GeV={sig_5:.3e} (med {med_5:.3e}) | 166 GeV={sig_166:.3e} (med {med_166:.3e}) | 469 GeV={sig_469:.3e} (med {med_469:.3e})");

    let mut pairs = Vec::new();
    for &x in &xs {
        for &m in &masses {
            pairs.push((x, m));
        }
    }

    let opts_std = SimOpts::default();
    let results: Vec<GridPoint> = pairs
        .par_iter()
        .map(|&(x, m)| {
            let dn_at = |tau: f64| -> f64 {
                integrate_phm(ferm.clone(), m, tau, x, true, opts_std).0 - neff_sm
            };
            let dn0003 = dn_at(0.003);
            let dn001 = dn_at(0.01);
            let dn003 = dn_at(0.03);
            let dn01 = dn_at(0.1);
            let dn03 = dn_at(0.3);
            let dn1 = dn_at(1.0);
            let dn3 = dn_at(3.0);

            let tau_max = if dn0003 < -0.194 {
                if dn_at(1e-4) < -0.194 {
                    None
                } else {
                    let (mut a, mut b) = (1e-4_f64.ln(), 0.003_f64.ln());
                    for _ in 0..32 {
                        let mid = 0.5 * (a + b);
                        if dn_at(mid.exp()) > -0.194 { a = mid; } else { b = mid; }
                    }
                    Some((0.5 * (a + b)).exp())
                }
            } else {
                let mut a = 0.003_f64.ln();
                let mut b = 3.0_f64.ln();
                if dn3 > -0.194 {
                    let mut hi = 3.0_f64;
                    while hi < 100.0 && dn_at(hi) > -0.194 {
                        a = hi.ln();
                        hi *= 2.0;
                    }
                    b = hi.ln();
                } else {
                    for &(t_ref, d_ref) in &[(0.01_f64, dn001), (0.03, dn003), (0.1, dn01), (0.3, dn03), (1.0, dn1)] {
                        let lt = t_ref.ln();
                        if a < lt && lt < b {
                            if d_ref > -0.194 { a = lt; } else { b = lt; }
                        }
                    }
                }
                if dn_at(b.exp()) < -0.194 {
                    for _ in 0..32 {
                        let mid = 0.5 * (a + b);
                        if dn_at(mid.exp()) > -0.194 { a = mid; } else { b = mid; }
                    }
                    Some((0.5 * (a + b)).exp())
                } else {
                    None
                }
            };
            let eps_min = tau_max.map(|t| eps_from_tau(m, t));

            let (lz_q0_5, lz_fq_5) = eps_max_lz(5.03, m, sig_5);
            let (lz_q0_166, lz_fq_166) = eps_max_lz(166.0, m, sig_166);
            let (lz_q0_469, lz_fq_469) = eps_max_lz(469.0, m, sig_469);
            let bd = beam_dump_eps_min(&bd_curve, m);

            GridPoint {
                x,
                m_mev: m,
                dn_at_tau_0003: dn0003,
                dn_at_tau_001: dn001,
                dn_at_tau_003: dn003,
                dn_at_tau_01: dn01,
                dn_at_tau_03: dn03,
                dn_at_tau_1: dn1,
                dn_at_tau_3: dn3,
                tau_max_s: tau_max,
                eps_min,
                eps_lz_q0_5: lz_q0_5,
                eps_lz_fq_5: lz_fq_5,
                eps_lz_q0_166: lz_q0_166,
                eps_lz_fq_166: lz_fq_166,
                eps_lz_q0_469: lz_q0_469,
                eps_lz_fq_469: lz_fq_469,
                eps_beam_dump: bd,
                sn_fischer: eps_band_poly(&sn_map["SN_Fischer_11.8Msun"], m),
                sn_sfho188: eps_band_poly(&sn_map["SN_SFHo18.8_18.8Msun"], m),
                sn_ls220: eps_band_poly(&sn_map["SN_LS220_20Msun"], m),
                sn_lesne: eps_band_poly(&sn_map["LESNe_SFHo18.8"], m),
            }
        })
        .collect();

    for &x in &xs {
        println!("\n  --- x = {x:.2} ---");
        println!("  m(MeV) | tau_max(s) | eps_min   | LZ(5) q0/fq       | LZ(166) q0/fq     | LZ(469) q0/fq     | BD_min");
        for r in results.iter().filter(|p| (p.x - x).abs() < 1e-6) {
            let ts = r.tau_max_s.map(|v| format!("{v:9.4}")).unwrap_or("      ---".into());
            let es = r.eps_min.map(|v| format!("{v:9.2e}")).unwrap_or("      ---".into());
            println!(
                "  {:6.0} | {} | {} | {:.2e}/{:.2e} | {:.2e}/{:.2e} | {:.2e}/{:.2e} | {:.2e}",
                r.m_mev, ts, es,
                r.eps_lz_q0_5, r.eps_lz_fq_5,
                r.eps_lz_q0_166, r.eps_lz_fq_166,
                r.eps_lz_q0_469, r.eps_lz_fq_469,
                r.eps_beam_dump
            );
        }
    }

    // 4. Convergence & Physics-Sensitivity Audit
    println!("\n=== 4. CONVERGENCE & PHYSICS SENSITIVITY AUDIT ===");
    let conv_cases = [(0.35, 14.0), (0.35, 50.0), (0.35, 350.0), (1.26, 14.0), (1.26, 50.0), (1.26, 350.0)];
    let opts_fine = SimOpts { n_q: 80, rtol: 1e-8, ..SimOpts::default() };
    let opts_rtol9 = SimOpts { n_q: 80, rtol: 1e-9, ..SimOpts::default() };
    let conv_audit: Vec<serde_json::Value> = conv_cases
        .par_iter()
        .map(|&(x, m)| {
            let t_std = results.iter().find(|p| (p.x - x).abs() < 1e-6 && (p.m_mev - m).abs() < 1e-6).unwrap().tau_max_s.unwrap();
            let dn_fine_at_tstd = integrate_phm(ferm.clone(), m, t_std, x, true, opts_rtol9).0 - neff_sm;
            let t_fine = find_tau_max_near(ferm.clone(), neff_sm, x, m, t_std, opts_fine).unwrap();
            let t_nome = find_tau_max_near(ferm.clone(), neff_sm_nome, x, m, t_std, SimOpts { use_me_supp: false, ..SimOpts::default() }).unwrap();
            let rel_fine = (t_fine - t_std) / t_std * 100.0;
            let rel_nome = (t_nome - t_std) / t_std * 100.0;
            serde_json::json!({
                "x": x, "m_mev": m,
                "tau_std_40_1e7": t_std,
                "dn_nq80_rtol1e9_at_tstd": dn_fine_at_tstd,
                "tau_fine_80_1e8": t_fine,
                "rel_diff_fine_pct": rel_fine,
                "tau_nome": t_nome,
                "rel_diff_nome_pct": rel_nome
            })
        })
        .collect();
    for c in &conv_audit {
        println!(
            "  (x={:.2}, m={:3.0}): std={:.5}s | dN(NQ80,1e-9)={:+.5} | NQ80+1e-8={:.5}s ({:+.3}%) | m_e=0={:.5}s ({:+.3}%)",
            c["x"].as_f64().unwrap(), c["m_mev"].as_f64().unwrap(),
            c["tau_std_40_1e7"].as_f64().unwrap(),
            c["dn_nq80_rtol1e9_at_tstd"].as_f64().unwrap(),
            c["tau_fine_80_1e8"].as_f64().unwrap(), c["rel_diff_fine_pct"].as_f64().unwrap(),
            c["tau_nome"].as_f64().unwrap(), c["rel_diff_nome_pct"].as_f64().unwrap()
        );
    }

    // Model 2 sensitivity: muon rest-decay sends 2/3 of 2*m_mu into nu_e + nu_mu
    println!("\n  --- Muon rest-decay to neutrinos sensitivity (m > 2 m_mu = 211.3 MeV) ---");
    let mu_cases = [
        (0.35, 230.0), (0.35, 300.0), (0.35, 350.0),
        (0.60, 230.0), (0.60, 300.0), (0.60, 350.0),
        (1.26, 230.0), (1.26, 300.0), (1.26, 350.0),
    ];
    let opts_mu_nu = SimOpts { mu_to_nu_split: true, ..SimOpts::default() };
    let mu_audit: Vec<serde_json::Value> = mu_cases
        .par_iter()
        .map(|&(x, m)| {
            let r_std = results.iter().find(|p| (p.x - x).abs() < 1e-6 && (p.m_mev - m).abs() < 1e-6).unwrap();
            let t_std = r_std.tau_max_s.unwrap();
            let e_std = r_std.eps_min.unwrap();
            let t_m2 = find_tau_max_near(ferm.clone(), neff_sm, x, m, t_std, opts_mu_nu);
            let e_m2 = t_m2.map(|t| eps_from_tau(m, t));
            let dn_m2_03 = integrate_phm(ferm.clone(), m, 0.3, x, true, opts_mu_nu).0 - neff_sm;
            serde_json::json!({
                "x": x, "m_mev": m,
                "tau_em_only": t_std, "eps_em_only": e_std,
                "tau_mu_nu_split": t_m2, "eps_mu_nu_split": e_m2,
                "dn_mu_nu_at_03s": dn_m2_03
            })
        })
        .collect();
    for c in &mu_audit {
        println!(
            "  (x={:.2}, m={:3.0}): EM-only tau={:.4}s (eps={:.2e}) | mu->nu split tau={:?} (eps={:?}, dN@0.3s={:+.3})",
            c["x"].as_f64().unwrap(), c["m_mev"].as_f64().unwrap(),
            c["tau_em_only"].as_f64().unwrap(), c["eps_em_only"].as_f64().unwrap(),
            c["tau_mu_nu_split"].as_f64(), c["eps_mu_nu_split"].as_f64(),
            c["dn_mu_nu_at_03s"].as_f64().unwrap()
        );
    }

    // 5. Fine-grained scan of minimum allowed dark photon mass m_min
    // Smooth interpolation on tau_max(m), then exact analytical eps_from_tau(m, tau_max) across muon threshold!
    println!("\n=== 5. MINIMUM ALLOWED DARK PHOTON MASS m_min (MeV) ===");
    let interp_eps_min = |x_val: f64, m_mev: f64| -> Option<f64> {
        let pts: Vec<(f64, f64)> = results
            .iter()
            .filter(|p| (p.x - x_val).abs() < 1e-6)
            .filter_map(|p| p.tau_max_s.map(|t| (p.m_mev, t)))
            .collect();
        if m_mev < m_min_eq {
            return None;
        }
        let tau = if m_mev <= pts[0].0 {
            pts[0].1
        } else if m_mev >= pts[pts.len() - 1].0 {
            let n = pts.len();
            let u = (m_mev.ln() - pts[n - 2].0.ln()) / (pts[n - 1].0.ln() - pts[n - 2].0.ln());
            (pts[n - 2].1.ln() + u * (pts[n - 1].1.ln() - pts[n - 2].1.ln())).exp()
        } else {
            let mut val = pts[0].1;
            for i in 0..(pts.len() - 1) {
                if m_mev >= pts[i].0 && m_mev <= pts[i + 1].0 {
                    let u = (m_mev.ln() - pts[i].0.ln()) / (pts[i + 1].0.ln() - pts[i].0.ln());
                    val = (pts[i].1.ln() + u * (pts[i + 1].1.ln() - pts[i].1.ln())).exp();
                    break;
                }
            }
            val
        };
        Some(eps_from_tau(m_mev, tau))
    };

    let has_allowed_eps = |eps_lo: f64, eps_hi: f64, sn_band: Option<(f64, f64)>| -> Option<(f64, f64)> {
        if eps_hi <= eps_lo {
            return None;
        }
        match sn_band {
            None => Some((eps_lo, eps_hi)),
            Some((s_lo, s_hi)) => {
                let below = if eps_lo < s_lo.min(eps_hi) { Some((eps_lo, s_lo.min(eps_hi))) } else { None };
                let above = if s_hi.max(eps_lo) < eps_hi { Some((s_hi.max(eps_lo), eps_hi)) } else { None };
                match (below, above) {
                    (Some(a), Some(b)) => if (a.1 / a.0) >= (b.1 / b.0) { Some(a) } else { Some(b) },
                    (Some(a), None) => Some(a),
                    (None, Some(b)) => Some(b),
                    (None, None) => None,
                }
            }
        }
    };

    let mut m_min_summary = serde_json::Map::new();
    for &(dm_name, m_dm, sig_lz) in &[("5.03GeV", 5.03, sig_5), ("166GeV", 166.0, sig_166), ("469GeV", 469.0, sig_469)] {
        for &(lz_mode, use_fq) in &[("q0", false), ("finite_q", true)] {
            println!("\n  [DM = {dm_name}, LZ mode = {lz_mode}]");
            for &x in &xs {
                let mut row = serde_json::Map::new();
                let mut line = format!("    x={x:.2}:");
                for &(sn_name, sn_key) in &[
                    ("no_SN", ""),
                    ("Fischer", "SN_Fischer_11.8Msun"),
                    ("SFHo18.8", "SN_SFHo18.8_18.8Msun"),
                    ("LS220", "SN_LS220_20Msun"),
                    ("LESNe", "LESNe_SFHo18.8"),
                ] {
                    let mut found_m: Option<f64> = None;
                    let mut found_band: Option<(f64, f64)> = None;
                    for k in 24..=1100 {
                        let m = 0.5 * (k as f64);
                        if m < m_min_eq { continue; }
                        let Some(e_lo) = interp_eps_min(x, m) else { continue };
                        let (e_q0, e_fq) = eps_max_lz(m_dm, m, sig_lz);
                        let e_lz = if use_fq { e_fq } else { e_q0 };
                        let e_bd = beam_dump_eps_min(&bd_curve, m);
                        let e_hi = e_lz.min(e_bd);
                        let sn_b = if sn_key.is_empty() { None } else { eps_band_poly(&sn_map[sn_key], m) };
                        if let Some(win) = has_allowed_eps(e_lo, e_hi, sn_b) {
                            found_m = Some(m);
                            found_band = Some(win);
                            break;
                        }
                    }
                    let txt = match (found_m, found_band) {
                        (Some(m), Some((a, b))) => format!("{m:5.1}MeV([{a:.1e},{b:.1e}])"),
                        _ => "NONE".to_string(),
                    };
                    line.push_str(&format!("  {sn_name}={txt}"));
                    row.insert(sn_name.into(), serde_json::json!({"m_min_mev": found_m, "eps_win": found_band}));
                }
                println!("{line}");
                m_min_summary.insert(format!("{dm_name}_{lz_mode}_x{x}"), serde_json::Value::Object(row));
            }
        }
    }

    let out = serde_json::json!({
        "metadata": {
            "phase": "PHM1 BLIND (Miroir_PHM1_2026-12-22.zip NOT opened)",
            "solver": "rusty-SUNDIALS v6.4.0 cvode Method::Bdf, 40-mode comoving momentum Boltzmann + Escudero 2001.04466 (T_g, T_ne, T_nm)",
            "neff_sm_baseline": neff_sm,
            "neff_sm_rtol1e6": neff_sm_lo,
            "neff_sm_nome": neff_sm_nome,
            "neff_window_delta_n": [-0.194, 0.086],
            "runtime_seconds": t0.elapsed().as_secs_f64(),
        },
        "m_min_equilibrium_mev": m_min_eq,
        "m_min_equilibrium_checks": {
            "t0_30_nq80_rtol1e9": m_min_eq_t30,
            "me0_weak_rates": m_min_eq_nome,
            "dn_at_tau1e5s": dn_check_t5,
        },
        "lz_hepdata_points": {
            "5.03GeV": {"obs_cm2": sig_5, "med_cm2": med_5},
            "166GeV": {"obs_cm2": sig_166, "med_cm2": med_166},
            "469GeV": {"obs_cm2": sig_469, "med_cm2": med_469},
        },
        "convergence_audit": conv_audit,
        "muon_neutrino_decay_sensitivity": mu_audit,
        "grid_results": results,
        "m_min_windows": m_min_summary,
    });
    let out_path = base.join("V2_PHM1_NUMBERS.json");
    fs::write(&out_path, serde_json::to_string_pretty(&out).unwrap()).unwrap();
    println!("\nWrote {} in {:.2}s", out_path.display(), t0.elapsed().as_secs_f64());
}
