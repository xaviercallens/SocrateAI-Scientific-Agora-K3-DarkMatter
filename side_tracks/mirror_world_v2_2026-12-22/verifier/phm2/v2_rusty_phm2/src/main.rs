use std::f64::consts::PI;
use std::fs;
use std::path::Path;
use std::sync::Arc;
use std::time::Instant;

use cvode::{CvodeBuilder, DenseMat, Method, Task};
use nvector::SerialVector;
use rayon::prelude::*;

const HBAR_MEV_S: f64 = 6.582119569e-22;
const M_PL_MEV: f64 = 1.22091e22;
const G_F_MEV2: f64 = 1.1663787e-11;
const ALPHA_EM: f64 = 1.0 / 137.035999084;
const M_E: f64 = 0.51099895;
const M_MU: f64 = 105.6583755;
const M_NUCLEON_GEV: f64 = 0.93891875;
const M_XE_GEV: f64 = 131.293 * 0.9314941;
const Z_OVER_A_XE: f64 = 54.0 / 131.293;
const HBARC2_GEV2_CM2: f64 = 0.389379372e-27;
const G_EL: f64 = 0.727;
const G_ER: f64 = 0.233;
const G_ML: f64 = -0.273;
const G_MR: f64 = 0.233;
const F_A_FD: f64 = 0.884108;
const F_S_FD: f64 = 0.828743;

fn gauss_legendre(n: usize) -> (Vec<f64>, Vec<f64>) {
    let mut nodes = vec![0.0; n];
    let mut weights = vec![0.0; n];
    let m = (n + 1) / 2;
    for i in 0..m {
        let mut z = (PI * ((i as f64) + 0.75) / ((n as f64) + 0.5)).cos();
        let mut pp;
        loop {
            let (mut p1, mut p2) = (1.0, 0.0);
            for j in 1..=n {
                let p3 = p2;
                p2 = p1;
                p1 = ((2 * j - 1) as f64 * z * p2 - ((j - 1) as f64) * p3) / (j as f64);
            }
            pp = (n as f64) * (z * p1 - p2) / (z * z - 1.0);
            let z1 = z;
            z = z1 - p1 / pp;
            if (z - z1).abs() < 1e-15 { break; }
        }
        nodes[i] = -z;
        nodes[n - 1 - i] = z;
        let w = 2.0 / ((1.0 - z * z) * pp * pp);
        weights[i] = w;
        weights[n - 1 - i] = w;
    }
    (nodes, weights)
}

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
        let (mut i_rho, mut i_p, mut i_drho) = (Vec::with_capacity(n + 1), Vec::with_capacity(n + 1), Vec::with_capacity(n + 1));
        for i in 0..=n {
            let x = (i as f64) * dx;
            if x == 0.0 {
                i_rho.push(1.0); i_p.push(1.0); i_drho.push(1.0); continue;
            }
            let c = 4.0;
            let (mut sr, mut sp, mut sd) = (0.0, 0.0, 0.0);
            for (&z, &w) in gx.iter().zip(gw.iter()) {
                let omz = 1.0 - z;
                let s = c * (1.0 + z) / omz;
                let jac = 2.0 * c / (omz * omz);
                let e = x + s;
                if e > 500.0 { continue; }
                let u2 = s * (s + 2.0 * x);
                let u = u2.sqrt();
                let em = (-e).exp();
                let denom = 1.0 + em;
                let f = em / denom;
                let df = f / denom;
                sr += w * jac * u * e * e * f;
                sp += w * jac * u2 * u / 3.0 * f;
                sd += w * jac * u * e * e * e * df;
            }
            i_rho.push(norm_rho * sr);
            i_p.push(norm_p * sp);
            i_drho.push(norm_drho * sd);
        }
        Self { x_max, dx, i_rho, i_p, i_drho }
    }

    #[inline]
    fn interp(tbl: &[f64], x: f64, dx: f64, x_max: f64) -> f64 {
        if x <= 0.0 { return 1.0; }
        if x >= x_max { return 0.0; }
        let pos = x / dx;
        let idx = (pos as usize).min(tbl.len() - 2);
        let f = pos - (idx as f64);
        tbl[idx] * (1.0 - f) + tbl[idx + 1] * f
    }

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

fn gamma_ap_mev(m: f64, eps: f64) -> (f64, f64) {
    let ch = |ml: f64| -> f64 {
        if m <= 2.0 * ml { return 0.0; }
        let r = ml * ml / (m * m);
        (eps * eps * ALPHA_EM * m / 3.0) * (1.0 - 4.0 * r).sqrt() * (1.0 + 2.0 * r)
    };
    (ch(M_E), ch(M_MU))
}

fn eps_from_tau(m: f64, tau_s: f64) -> f64 {
    let (ge1, gm1) = gamma_ap_mev(m, 1.0);
    (HBAR_MEV_S / tau_s / (ge1 + gm1)).sqrt()
}

#[inline]
fn pauli_bose_factor(e: f64, p: f64, t: f64, m: f64, ml: f64) -> f64 {
    if m <= 2.0 * ml || t <= 0.0 { return 1.0; }
    let beta = (1.0 - 4.0 * ml * ml / (m * m)).sqrt();
    let dp = p * beta;
    if dp / t < 1e-4 { return (e / (4.0 * t)).tanh(); }
    let ep = 0.5 * (e + dp);
    let em = 0.5 * (e - dp);
    let l1 = (-ep / t).exp().ln_1p();
    let l2 = (-em / t).exp().ln_1p();
    (1.0 + (2.0 * t / dp) * (l1 - l2)).clamp(1e-12, 1.0)
}

fn build_q_grid(t_init: f64, x_init: f64, m: f64, n_q: usize) -> (Vec<f64>, Vec<f64>) {
    let q_scale = (x_init * t_init).max(10.0);
    let q_mid = 8.0 * q_scale;
    let q_max = (25.0 * q_scale).max(20.0 * m.min(60.0)).max(600.0);
    let (gx, gw) = gauss_legendre(n_q / 2);
    let (mut qs, mut ws) = (Vec::with_capacity(n_q), Vec::with_capacity(n_q));
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let u = 0.5 * (z + 1.0);
        qs.push(q_mid * u.powf(1.5));
        ws.push(0.5 * w * 1.5 * q_mid * u.sqrt());
    }
    let (l0, l1) = (q_mid.ln(), q_max.ln());
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let q = (l0 + 0.5 * (z + 1.0) * (l1 - l0)).exp();
        qs.push(q);
        ws.push(w * 0.5 * (l1 - l0) * q);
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
struct Opts {
    use_pauli: bool,
    use_me_supp: bool,
    use_mu_bath: bool,
    rtol: f64,
}

struct PhmSys {
    ferm: Arc<FermionThermo>,
    m: f64,
    gee: f64,
    gmu: f64,
    qs: Vec<f64>,
    ws: Vec<f64>,
    include_ap: bool,
    opts: Opts,
}

impl PhmSys {
    fn eval_rhs(&self, n_ln_a: f64, y: &[f64], ydot: &mut [f64]) -> Result<(), String> {
        let (tg, tne, tnm) = (y[0], y[1], y[2]);
        if !tg.is_finite() || tg <= 1e-6 || tne <= 1e-6 || tnm <= 1e-6 {
            return Err("bad T".into());
        }
        let rho_g = (PI * PI / 15.0) * tg.powi(4);
        let drho_g = 4.0 * (PI * PI / 15.0) * tg.powi(3);
        let (rho_e, p_e, drho_e) = self.ferm.eval(M_E, tg);
        let (rho_mu, p_mu, drho_mu) = if self.opts.use_mu_bath { self.ferm.eval(M_MU, tg) } else { (0.0, 0.0, 0.0) };
        let c_nu = (7.0 / 8.0) * (PI * PI / 15.0);
        let (rho_ne, rho_nm) = (c_nu * tne.powi(4), c_nu * tnm.powi(4));
        let (drho_ne, drho_nm) = (4.0 * c_nu * tne.powi(3), 4.0 * c_nu * tnm.powi(3));

        let inv_a = (-n_ln_a).exp();
        let inv_a3 = (-3.0 * n_ln_a).exp();
        let pref_ap = 3.0 / (2.0 * PI * PI) * inv_a3;
        let n_q = self.qs.len();
        let mut rho_ap = 0.0;
        if self.include_ap {
            for i in 0..n_q {
                let p = self.qs[i] * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                rho_ap += self.ws[i] * self.qs[i] * self.qs[i] * e * y[3 + i].max(0.0);
            }
            rho_ap *= pref_ap;
        }
        let rho_tot = rho_g + rho_e + rho_mu + rho_ne + 2.0 * rho_nm + rho_ap;
        let h = ((8.0 * PI / 3.0) * rho_tot).sqrt() / M_PL_MEV;

        let f_me = if self.opts.use_me_supp { rho_e / ((7.0 / 8.0) * (PI * PI / 30.0) * 4.0 * tg.powi(4)) } else { 1.0 };
        let pref_w = G_F_MEV2 * G_F_MEV2 / PI.powi(5);
        let ge2 = 4.0 * (G_EL * G_EL + G_ER * G_ER);
        let gm2 = 4.0 * (G_ML * G_ML + G_MR * G_MR);
        let f_g_ne = f_me * weak_f_fd(tg, tne);
        let f_g_nm = f_me * weak_f_fd(tg, tnm);
        let f_nm_ne = weak_f_fd(tnm, tne);
        let drho_ne_dt = pref_w * (ge2 * f_g_ne + 2.0 * f_nm_ne);
        let drho_nm_dt = pref_w * (gm2 * f_g_nm - f_nm_ne);

        let mut drho_em_dt = 0.0;
        if self.include_ap {
            for i in 0..n_q {
                let fi = y[3 + i];
                let q = self.qs[i];
                let p = q * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                let feq = if e / tg > 600.0 { 0.0 } else { 1.0 / (e / tg).exp_m1() };
                let g_eff = if self.opts.use_pauli {
                    self.gee * pauli_bose_factor(e, p, tg, self.m, M_E)
                        + self.gmu * pauli_bose_factor(e, p, tg, self.m, M_MU)
                } else {
                    self.gee + self.gmu
                };
                ydot[3 + i] = -(self.m / e) * g_eff * (fi - feq) / h;
                drho_em_dt += self.ws[i] * q * q * self.m * g_eff * (fi - feq);
            }
            drho_em_dt *= pref_ap;
        }
        let num_g = 4.0 * rho_g + 3.0 * (rho_e + p_e + rho_mu + p_mu)
            + (drho_ne_dt + 2.0 * drho_nm_dt - drho_em_dt) / h;
        ydot[0] = -num_g / (drho_g + drho_e + drho_mu);
        ydot[1] = -tne + (drho_ne_dt / h) / drho_ne;
        ydot[2] = -tnm + (drho_nm_dt / h) / drho_nm;
        Ok(())
    }

    fn eval_jac(&self, n_ln_a: f64, y: &[f64], jmat: &mut DenseMat) -> Result<(), String> {
        let dim = y.len();
        let mut f0 = vec![0.0; dim];
        self.eval_rhs(n_ln_a, y, &mut f0)?;
        for c in 0..dim { for r in 0..dim { jmat.cols[c][r] = 0.0; } }
        let mut yp = y.to_vec();
        let mut fp = vec![0.0; dim];
        for col in 0..3 {
            let eps = 1e-7 * y[col].abs().max(1e-6);
            yp[col] = y[col] + eps;
            self.eval_rhs(n_ln_a, &yp, &mut fp)?;
            yp[col] = y[col];
            for row in 0..dim { jmat.cols[col][row] = (fp[row] - f0[row]) / eps; }
        }
        if self.include_ap {
            let (tg, tne, tnm) = (y[0], y[1], y[2]);
            let rho_g = (PI * PI / 15.0) * tg.powi(4);
            let drho_g = 4.0 * (PI * PI / 15.0) * tg.powi(3);
            let (rho_e, _, drho_e) = self.ferm.eval(M_E, tg);
            let (rho_mu, _, drho_mu) = if self.opts.use_mu_bath { self.ferm.eval(M_MU, tg) } else { (0.0, 0.0, 0.0) };
            let c_nu = (7.0 / 8.0) * (PI * PI / 15.0);
            let inv_a = (-n_ln_a).exp();
            let pref_ap = 3.0 / (2.0 * PI * PI) * (-3.0 * n_ln_a).exp();
            let n_q = self.qs.len();
            let mut rho_ap = 0.0;
            for i in 0..n_q {
                let p = self.qs[i] * inv_a;
                rho_ap += self.ws[i] * self.qs[i] * self.qs[i] * (self.m * self.m + p * p).sqrt() * y[3 + i].max(0.0);
            }
            rho_ap *= pref_ap;
            let h = ((8.0 * PI / 3.0) * (rho_g + rho_e + rho_mu + c_nu * (tne.powi(4) + 2.0 * tnm.powi(4)) + rho_ap)).sqrt() / M_PL_MEV;
            let den_g = drho_g + drho_e + drho_mu;
            for i in 0..n_q {
                let q = self.qs[i];
                let p = q * inv_a;
                let e = (self.m * self.m + p * p).sqrt();
                let g_eff = if self.opts.use_pauli {
                    self.gee * pauli_bose_factor(e, p, tg, self.m, M_E)
                        + self.gmu * pauli_bose_factor(e, p, tg, self.m, M_MU)
                } else {
                    self.gee + self.gmu
                };
                jmat.cols[3 + i][3 + i] = -(self.m / e) * g_eff / h;
                jmat.cols[3 + i][0] = pref_ap * self.ws[i] * q * q * self.m * g_eff / (h * den_g);
            }
        }
        Ok(())
    }
}

fn run_neff(ferm: Arc<FermionThermo>, m: f64, tau_s: f64, x: f64, include_ap: bool, opts: Opts) -> f64 {
    let t0 = 20.0;
    let n_q = 40;
    let (qs, ws) = if include_ap { build_q_grid(t0, x, m, n_q) } else { (vec![], vec![]) };
    let (gee, gmu) = if include_ap { gamma_ap_mev(m, eps_from_tau(m, tau_s)) } else { (0.0, 0.0) };
    let mut y0 = vec![0.0; if include_ap { 3 + n_q } else { 3 }];
    y0[0] = t0; y0[1] = t0; y0[2] = t0;
    if include_ap {
        for i in 0..n_q {
            let z = qs[i] / (x * t0);
            y0[3 + i] = if z > 600.0 { 0.0 } else { 1.0 / z.exp_m1() };
        }
    }
    let sys = Arc::new(PhmSys { ferm, m, gee, gmu, qs, ws, include_ap, opts });
    let (sr, sj) = (sys.clone(), sys.clone());
    let mut solver = CvodeBuilder::new(Method::Bdf)
        .rtol(opts.rtol).atol(opts.rtol * 1e-4).max_steps(300_000).max_step(0.05).init_step(1e-5)
        .jacobian(move |n, y, j| sj.eval_jac(n, y, j))
        .build(move |n, y, yd| sr.eval_rhs(n, y, yd), 0.0, SerialVector::from_slice(&y0))
        .expect("cvode");
    let mut y_end = y0;
    loop {
        let (nc, ys) = solver.solve(25.0, Task::OneStep).expect("step");
        y_end.copy_from_slice(ys);
        let tg = y_end[0];
        let mut rho_ap = 0.0;
        if include_ap {
            let inv_a = (-nc).exp();
            for i in 0..n_q {
                let p = sys.qs[i] * inv_a;
                rho_ap += sys.ws[i] * sys.qs[i] * sys.qs[i] * (m * m + p * p).sqrt() * y_end[3 + i].max(0.0);
            }
            rho_ap *= 3.0 / (2.0 * PI * PI) * (-3.0 * nc).exp();
        }
        if (tg <= 0.008 && rho_ap / ((PI * PI / 15.0) * tg.powi(4)) < 1e-7) || nc > 22.0 { break; }
    }
    (11.0_f64 / 4.0).powf(4.0 / 3.0) * ((y_end[1] / y_end[0]).powi(4) + 2.0 * (y_end[2] / y_end[0]).powi(4))
}

fn solve_tau(ferm: Arc<FermionThermo>, n0: f64, x: f64, m: f64, opts: Opts) -> f64 {
    let dn = |tau: f64| run_neff(ferm.clone(), m, tau, x, true, opts) - n0;
    let (mut a, mut b) = (0.001_f64.ln(), 0.5_f64.ln());
    while dn(b.exp()) > -0.194 { b = (b.exp() * 2.0).ln(); }
    for _ in 0..28 {
        let mid = 0.5 * (a + b);
        if dn(mid.exp()) > -0.194 { a = mid; } else { b = mid; }
    }
    (0.5 * (a + b)).exp()
}

fn helm_f2_xe(q_gev: f64) -> f64 {
    let q_fm = q_gev / 0.19732698;
    let c = 1.23 * 131.293_f64.cbrt() - 0.60;
    let rn = (c * c + (7.0 / 3.0) * PI * PI * 0.52 * 0.52 - 5.0 * 0.9 * 0.9).sqrt();
    let qr = q_fm * rn;
    let j1 = if qr < 1e-6 { qr / 3.0 } else { qr.sin() / (qr * qr) - qr.cos() / qr };
    let f = 3.0 * j1 / qr.max(1e-12) * (-0.5 * (q_fm * 0.9).powi(2)).exp();
    f * f
}

fn shm_eta(v_min: f64) -> f64 {
    let (v0, ve, vesc) = (220.0, 232.0, 544.0);
    if v_min >= vesc + ve { return 0.0; }
    let (gx, gw) = gauss_legendre(32);
    let hi = vesc + ve;
    let mut sum = 0.0;
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let v = 0.5 * ((hi - v_min) * z + (hi + v_min));
        let dv = 0.5 * (hi - v_min);
        let c_max = ((vesc * vesc - v * v - ve * ve) / (2.0 * v * ve)).min(1.0);
        if c_max <= -1.0 { continue; }
        let u_lo = (v - ve).abs() / v0;
        let u_hi = (v * v + ve * ve + 2.0 * v * ve * c_max).max(0.0).sqrt() / v0;
        let ang = (v0 * v0 / (2.0 * v * ve)) * ((-u_lo * u_lo).exp() - (-u_hi * u_hi).exp());
        sum += w * dv * v * ang;
    }
    sum
}

/// LZ WS2024 NR efficiency approximation: smooth turn-on 50% at 4.5 keV (width 1.2 keV), flat to 55 keV (for m>=10 GeV)
fn lz_eff_nr(er_kev: f64, low_mass: bool) -> f64 {
    if low_mass {
        // LZ low-mass (3-9 GeV) S2-only / low-threshold turn-on around 0.7-1.2 keV
        1.0 / (1.0 + (-(er_kev - 0.9) / 0.25).exp())
    } else {
        1.0 / (1.0 + (-(er_kev - 4.5) / 1.2).exp())
    }
}

/// Compute eps_max for: (0) q=0, (1) fixed E_d (2 / 10 keV), (2) full Xe spectrum flat [2,50]/[0.5,50], (3) full Xe spectrum with LZ NR efficiency
fn eps_lz_modes(m_dm: f64, m_ap_mev: f64, sig_cm2: f64) -> (f64, f64, f64, f64) {
    let mu_n = m_dm * M_NUCLEON_GEV / (m_dm + M_NUCLEON_GEV);
    let m_ap = m_ap_mev * 1e-3;
    let pref = 16.0 * PI * ALPHA_EM * ALPHA_EM * mu_n * mu_n * Z_OVER_A_XE * Z_OVER_A_XE * HBARC2_GEV2_CM2;
    let eps_q0 = (sig_cm2 * m_ap.powi(4) / pref).sqrt();

    let ed_fix = if m_dm < 10.0 { 2.0e-6 } else { 10.0e-6 };
    let q2_fix = 2.0 * M_XE_GEV * ed_fix;
    let eps_fix = eps_q0 * (1.0 + q2_fix / (m_ap * m_ap));

    let mu_xe = m_dm * M_XE_GEV / (m_dm + M_XE_GEV);
    let low_mass = m_dm < 10.0;
    let (er_lo, er_hi) = if low_mass { (0.5e-6, 5.0e-6) } else { (2.0e-6, 55.0e-6) };
    let (gx, gw) = gauss_legendre(48);
    let (mut rc_f, mut rl_f, mut rc_e, mut rl_e) = (0.0, 0.0, 0.0, 0.0);
    for (&z, &w) in gx.iter().zip(gw.iter()) {
        let er = 0.5 * ((er_hi - er_lo) * z + (er_hi + er_lo));
        let der = 0.5 * (er_hi - er_lo);
        let q = (2.0 * M_XE_GEV * er).sqrt();
        let vmin = (M_XE_GEV * er / (2.0 * mu_xe * mu_xe)).sqrt() * 299792.458;
        let eta = shm_eta(vmin);
        if eta <= 0.0 { continue; }
        let f2 = helm_f2_xe(q);
        let prop = 1.0 / (1.0 + (q / m_ap).powi(2)).powi(2);
        let wf = w * der * eta * f2;
        let we = wf * lz_eff_nr(er * 1e6, low_mass);
        rc_f += wf; rl_f += wf * prop;
        rc_e += we; rl_e += we * prop;
    }
    let eps_flat = eps_q0 * (rc_f / rl_f).sqrt();
    let eps_eff = eps_q0 * (rc_e / rl_e).sqrt();
    (eps_q0, eps_fix, eps_flat, eps_eff)
}

fn eps_band(poly: &[(f64, f64)], m: f64) -> Option<(f64, f64)> {
    let lm = m.log10();
    let n = poly.len();
    let mut hits = Vec::new();
    for i in 0..n {
        let (x1, y1) = (poly[i].0.log10(), poly[i].1.log10());
        let (x2, y2) = (poly[(i + 1) % n].0.log10(), poly[(i + 1) % n].1.log10());
        if (x1 <= lm && lm < x2) || (x2 <= lm && lm < x1) {
            let t = (lm - x1) / (x2 - x1);
            hits.push(10.0_f64.powf(y1 + t * (y2 - y1)));
        }
    }
    if hits.len() >= 2 {
        Some((hits.iter().cloned().fold(f64::INFINITY, f64::min), hits.iter().cloned().fold(0.0, f64::max)))
    } else { None }
}

/// Stretch polygon horizontally in log(m) above m_anchor=30 MeV so max(m) matches m_target (A.3 test!)
fn stretch_poly(poly: &[(f64, f64)], m_anchor: f64, m_target: f64) -> Vec<(f64, f64)> {
    let m_cur_max = poly.iter().map(|p| p.0).fold(0.0_f64, f64::max);
    let scale = (m_target / m_anchor).ln() / (m_cur_max / m_anchor).ln();
    poly.iter().map(|&(m, e)| {
        if m > m_anchor {
            (m_anchor * (m / m_anchor).powf(scale), e)
        } else { (m, e) }
    }).collect()
}

fn bd_eps(bd: &[(f64, f64)], m: f64) -> f64 {
    if m <= bd[0].0 { return bd[0].1; }
    for i in 0..(bd.len() - 1) {
        if m >= bd[i].0 && m <= bd[i + 1].0 {
            let t = (m.ln() - bd[i].0.ln()) / (bd[i + 1].0.ln() - bd[i].0.ln());
            return (bd[i].1.ln() + t * (bd[i + 1].1.ln() - bd[i].1.ln())).exp();
        }
    }
    1e-6
}

fn has_win(lo: f64, hi: f64, sn: Option<(f64, f64)>) -> Option<(f64, f64)> {
    if hi <= lo { return None; }
    match sn {
        None => Some((lo, hi)),
        Some((s_lo, s_hi)) => {
            let b = if lo < s_lo.min(hi) { Some((lo, s_lo.min(hi))) } else { None };
            let a = if s_hi.max(lo) < hi { Some((s_hi.max(lo), hi)) } else { None };
            match (b, a) {
                (Some(x), Some(y)) => if (x.1 / x.0) >= (y.1 / y.0) { Some(x) } else { Some(y) },
                (Some(x), None) => Some(x),
                (None, Some(y)) => Some(y),
                (None, None) => None,
            }
        }
    }
}

fn main() {
    let t0 = Instant::now();
    let ferm = Arc::new(FermionThermo::build());
    let base = Path::new("/home/antigravity/miroir_v2_phm1/aveugle");
    let sn_map: std::collections::HashMap<String, Vec<(f64, f64)>> =
        serde_json::from_str(&fs::read_to_string(base.join("sn_2610_35379_polygons.json")).unwrap()).unwrap();
    let bd_curve: Vec<(f64, f64)> =
        serde_json::from_str(&fs::read_to_string(base.join("beam_dump_2610_35379.json")).unwrap()).unwrap();

    // 1. EXACT RUST 1-BY-1 PHYSICS ABLATION AT m=14, 20, 50, 350 (Complement A.4)
    println!("=== A.4 EXACT RUST PHYSICS ABLATION (Pauli, m_e, mu_bath) ===");
    let o_v2 = Opts { use_pauli: true, use_me_supp: true, use_mu_bath: true, rtol: 1e-7 };
    let o_nopauli = Opts { use_pauli: false, use_me_supp: true, use_mu_bath: true, rtol: 1e-7 };
    let o_nome = Opts { use_pauli: false, use_me_supp: false, use_mu_bath: true, rtol: 1e-7 };
    let o_phm_phys = Opts { use_pauli: false, use_me_supp: false, use_mu_bath: false, rtol: 1e-7 };

    let n0_v2 = run_neff(ferm.clone(), 0.0, 1.0, 0.0, false, o_v2);
    let n0_nome = run_neff(ferm.clone(), 0.0, 1.0, 0.0, false, o_nome);
    let n0_phm = run_neff(ferm.clone(), 0.0, 1.0, 0.0, false, o_phm_phys);
    println!("  N0_v2={n0_v2:.6} | N0_nome={n0_nome:.6} | N0_phm_phys(no mu)={n0_phm:.6}");

    let abl_pts = [(0.35, 14.0), (0.60, 14.0), (1.26, 14.0), (0.35, 20.0), (0.60, 20.0), (0.35, 50.0), (0.60, 350.0)];
    let abl_res: Vec<_> = abl_pts.par_iter().map(|&(x, m)| {
        let t_v2 = solve_tau(ferm.clone(), n0_v2, x, m, o_v2);
        let t_np = solve_tau(ferm.clone(), n0_v2, x, m, o_nopauli);
        let t_nm = solve_tau(ferm.clone(), n0_nome, x, m, o_nome);
        let t_ph = solve_tau(ferm.clone(), n0_phm, x, m, o_phm_phys);
        (x, m, t_v2, t_np, t_nm, t_ph)
    }).collect();
    for (x, m, tv2, tnp, tnm, tph) in &abl_res {
        println!(
            "  (x={x:.2}, m={m:3.0}): V2={tv2:.5} | -Pauli={tnp:.5} ({:+.2}%) | -m_e={tnm:.5} ({:+.2}%) | -mu_bath={tph:.5} ({:+.2}%) | total_phys={:+.2}%",
            (tnp / tv2 - 1.0) * 100.0, (tnm / tnp - 1.0) * 100.0, (tph / tnm - 1.0) * 100.0, (tph / tv2 - 1.0) * 100.0
        );
    }

    // 2. EXACT CVODE SWEEP FOR x = 0.35, 0.47, 0.54, 0.60, 1.26 (Complement B.3 + A.3 + A.5)
    let xs = [0.35, 0.47, 0.54, 0.60, 1.26];
    let masses = [14.0, 15.0, 16.0, 18.0, 20.0, 25.0, 30.0, 40.0, 50.0, 70.0, 100.0, 130.0, 160.0, 200.0, 210.0, 215.0, 230.0, 260.0, 300.0, 350.0, 400.0, 450.0, 500.0];
    let mut jobs = Vec::new();
    for &x in &xs { for &m in &masses { jobs.push((x, m)); } }
    let tau_grid: Vec<((usize, usize), f64)> = (0..jobs.len()).into_par_iter().map(|idx| {
        let (x, m) = jobs[idx];
        let ix = xs.iter().position(|&v| v == x).unwrap();
        let im = masses.iter().position(|&v| v == m).unwrap();
        ((ix, im), solve_tau(ferm.clone(), n0_v2, x, m, o_v2))
    }).collect();
    let mut taus = vec![vec![0.0; masses.len()]; xs.len()];
    for ((ix, im), t) in tau_grid { taus[ix][im] = t; }

    println!("\n=== B.3 EXACT TABLE FOR x = 0.54 (and x = 0.47 for 3-state massive gamma') ===");
    for &ix in &[1usize, 2usize] {
        println!("  --- x = {:.2} ---", xs[ix]);
        for (im, &m) in masses.iter().enumerate() {
            if [14.0, 20.0, 30.0, 50.0, 100.0, 160.0, 200.0, 230.0, 300.0, 350.0, 450.0].contains(&m) {
                println!("    m={m:3.0} MeV: tau_max={:.4} s | eps_min={:.2e}", taus[ix][im], eps_from_tau(m, taus[ix][im]));
            }
        }
    }

    let interp_eps = |ix: usize, m: f64| -> f64 {
        let ts = &taus[ix];
        let tau = if m <= masses[0] { ts[0] } else if m >= masses[masses.len() - 1] { ts[masses.len() - 1] } else {
            let mut v = ts[0];
            for i in 0..(masses.len() - 1) {
                if m >= masses[i] && m <= masses[i + 1] {
                    let u = (m.ln() - masses[i].ln()) / (masses[i + 1].ln() - masses[i].ln());
                    v = (ts[i].ln() + u * (ts[i + 1].ln() - ts[i].ln())).exp();
                    break;
                }
            }
            v
        };
        eps_from_tau(m, tau)
    };

    // 3. COMPLEMENT A.2: 5.03 GeV AT 176 MeV (and 175..250 MeV)
    println!("\n=== A.2: 5.03 GeV ABOVE-LS220 WINDOW (170..250 MeV) ===");
    let sig_5 = 4.35523e-45;
    let sig_166 = 5.14266e-48;
    let sig_469 = 1.42670e-47;
    for &m in &[174.0, 175.0, 175.5, 176.0, 180.0, 200.0, 220.0, 250.0, 300.0] {
        let (lq0, lfix, lflat, leff) = eps_lz_modes(5.03, m, sig_5);
        let bd = bd_eps(&bd_curve, m);
        let ls = eps_band(&sn_map["SN_LS220_20Msun"], m);
        let le = eps_band(&sn_map["LESNe_SFHo18.8"], m);
        let e_lo_126 = interp_eps(4, m);
        println!("  m={m:5.1} MeV: eps_min(1.26)={e_lo_126:.2e} | LZ q0/flat/eff={lq0:.2e}/{lflat:.2e}/{leff:.2e} | BD={bd:.2e} | LS220={ls:?} | LESNe={le:?}");
    }

    // 4. COMPLEMENT A.3 (text 160/230/490 stretched polygons) + A.5 (4 Xe recoil modes) + B.3 (x=0.54, 0.47)
    let sn_fischer_txt = stretch_poly(&sn_map["SN_Fischer_11.8Msun"], 30.0, 160.0);
    let sn_sfho_txt = stretch_poly(&sn_map["SN_SFHo18.8_18.8Msun"], 30.0, 230.0);
    let sn_ls220_txt = stretch_poly(&sn_map["SN_LS220_20Msun"], 30.0, 490.0);

    let scenarios: Vec<(&str, Option<&[(f64, f64)]>)> = vec![
        ("no_SN", None),
        ("Fischer_fig(150)", Some(&sn_map["SN_Fischer_11.8Msun"])),
        ("Fischer_txt(160)", Some(&sn_fischer_txt)),
        ("SFHo_fig(229)", Some(&sn_map["SN_SFHo18.8_18.8Msun"])),
        ("LS220_fig(388)", Some(&sn_map["SN_LS220_20Msun"])),
        ("LS220_txt(490)", Some(&sn_ls220_txt)),
        ("LESNe(449)", Some(&sn_map["LESNe_SFHo18.8"])),
    ];

    println!("\n=== A.3, A.5 & B.3 FULL m_min TABLE (MeV) ===");
    let mut out_map = serde_json::Map::new();
    for &(dm_lbl, m_dm, sig) in &[("5.03GeV", 5.03, sig_5), ("166GeV", 166.0, sig_166), ("469GeV", 469.0, sig_469)] {
        for &(mode_lbl, mode_idx) in &[("q0", 0usize), ("fix_Ed", 1), ("Xe_flat", 2), ("Xe_LZeff", 3)] {
            println!("\n  [{dm_lbl}, {mode_lbl}]");
            for (ix, &x) in xs.iter().enumerate() {
                let mut line = format!("    x={x:.2}:");
                let mut row = serde_json::Map::new();
                for &(sn_lbl, poly_opt) in &scenarios {
                    let mut m_hit = None;
                    for k in 24..=1200 {
                        let m = 0.5 * (k as f64);
                        if m < 12.0 { continue; }
                        let e_lo = interp_eps(ix, m);
                        let (e0, e1, e2, e3) = eps_lz_modes(m_dm, m, sig);
                        let e_lz = [e0, e1, e2, e3][mode_idx];
                        let e_hi = e_lz.min(bd_eps(&bd_curve, m));
                        let sn_b = poly_opt.and_then(|p| eps_band(p, m));
                        if has_win(e_lo, e_hi, sn_b).is_some() {
                            m_hit = Some(m);
                            break;
                        }
                    }
                    line.push_str(&format!("  {}={}", sn_lbl, m_hit.map(|v| format!("{v:5.1}")).unwrap_or(" NONE".into())));
                    row.insert(sn_lbl.into(), serde_json::json!(m_hit));
                }
                println!("{line}");
                out_map.insert(format!("{dm_lbl}_{mode_lbl}_x{x:.2}"), serde_json::Value::Object(row));
            }
        }
    }
    let out = serde_json::json!({
        "runtime_s": t0.elapsed().as_secs_f64(),
        "x_054_grid": masses.iter().enumerate().map(|(i, &m)| serde_json::json!({"m": m, "tau_max": taus[2][i], "eps_min": eps_from_tau(m, taus[2][i])})).collect::<Vec<_>>(),
        "x_047_grid": masses.iter().enumerate().map(|(i, &m)| serde_json::json!({"m": m, "tau_max": taus[1][i], "eps_min": eps_from_tau(m, taus[1][i])})).collect::<Vec<_>>(),
        "m_min_full": out_map,
    });
    fs::write("/home/antigravity/miroir_v2_phm2/V2_PHM2_NUMBERS.json", serde_json::to_string_pretty(&out).unwrap()).unwrap();
    println!("\nDone in {:.2}s", t0.elapsed().as_secs_f64());
}
