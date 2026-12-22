mod eos;
mod integrator;

use std::f64::consts::PI;
use std::fs;
use std::path::Path;
use std::sync::Arc;
use std::time::Instant;

use numerica::numerical_integration::{ContinuousGrid, MonteCarloRng, Sample};
use rayon::prelude::*;
use serde::Serialize;

use crate::eos::{BoseTable, DarkParams, T_C_VIS, VisibleEos, gauss_legendre};
use crate::integrator::{ThermalSystem, solve_cvode, solve_sdirk3};

const ALPHA_EM: f64 = 1.0 / 137.035999084;
const M_NUCLEON: f64 = 0.93891875;
const M_XE_GEV: f64 = 131.293 * 0.9314941;
const Z_OVER_A_XE: f64 = 54.0 / 131.293;
const HBARC2_GEV2_CM2: f64 = 0.389379372e-27;
const M_LEPTONS: [f64; 3] = [0.00051099895, 0.1056583755, 1.77686];

// -------------------- Coherent line r0(m_r) for MIR4b --------------------
fn r0_mir4b(m_r: f64) -> (f64, f64, f64, f64) {
    let tc = 0.1497 / (1.0 - 0.039 * m_r);
    let m_pi = m_r * tc;
    let slope = (4.796 - 1.634) / (2.984 - 0.806);
    let m_n = if m_pi <= 0.806 {
        0.8 + m_pi
    } else {
        1.634 + slope * (m_pi - 0.806)
    };
    let r0 = (5.03 / T_C_VIS) * (tc / m_n);
    (r0, tc, m_pi, m_n)
}

fn r0_mir4(m_r: f64) -> f64 {
    match m_r as i32 {
        4 => 4.14,
        5 => 3.75,
        6 => 3.42,
        _ => panic!("unexpected m_r"),
    }
}

// -------------------- Exact Quantum Rate (4D GL + numerica Vegas 5D 4-vec MC) --------------------
#[derive(Clone, Debug, Serialize)]
struct QuantumRateResult {
    c_ann_mb_gl: f64,
    c_el_mb_gl: f64,
    c_ann_fd_gl: f64,
    c_el_fd_gl: f64,
    c_tot_fd_gl: f64,
    ratio_ann_fd_over_mb_ann: f64,
    ratio_el_fd_over_mb_ann: f64,
    ratio_el_fd_over_el_mb: f64,
    ratio_tot_fd_over_mb_ann: f64,
    ratio_tot_fd_over_mb_tot: f64,
    m_shift_vs_mb_ann: f64,
    // Independent 5D brute-force 4-vector Lorentz boost Vegas MC (numerica)
    mc_c_ann_fd: f64,
    mc_c_ann_fd_err: f64,
    mc_c_el_fd: f64,
    mc_c_el_fd_err: f64,
}

fn compute_quantum_rate() -> QuantumRateResult {
    // 4D Gauss-Legendre (40 x 28 nodes, parallelized over i1)
    let n_e = 40usize;
    let n_a = 28usize;
    let (xe, we) = gauss_legendre(n_e);
    let (xa, wa) = gauss_legendre(n_a);

    let mut e_nodes = vec![0.0; n_e];
    let mut ew_nodes = vec![0.0; n_e]; // E * dE weight
    for i in 0..n_e {
        let u = 0.5 * (xe[i] + 1.0);
        let wu = 0.5 * we[i];
        let e = -4.0 * (1.0 - u).ln();
        let jac = 4.0 / (1.0 - u);
        e_nodes[i] = e;
        ew_nodes[i] = wu * jac * e;
    }

    let sums: (f64, f64, f64, f64) = (0..n_e)
        .into_par_iter()
        .map(|i1| {
            let e1 = e_nodes[i1];
            let w1 = ew_nodes[i1];
            let f1 = 1.0 / (e1.exp() + 1.0);
            let em1 = (-e1).exp();
            let (mut ma, mut me, mut fa, mut fe) = (0.0, 0.0, 0.0, 0.0);
            for i2 in 0..n_e {
                let e2 = e_nodes[i2];
                let w12 = w1 * ew_nodes[i2];
                let f2 = 1.0 / (e2.exp() + 1.0);
                let em12 = em1 * (-e2).exp();
                let f12 = f1 * f2;
                let ep = e1 + e2;
                let ep2 = ep * ep;
                for ic12 in 0..n_a {
                    let c12 = xa[ic12];
                    let w123 = w12 * wa[ic12];
                    let s = (2.0 * e1 * e2 * (1.0 - c12)).max(1e-300);
                    let s2 = s * s;
                    let p = (ep2 - s).max(1e-300).sqrt();
                    let calpha = ((e1 - e2) / p).clamp(-1.0, 1.0);
                    let salpha2 = (1.0 - calpha * calpha).max(0.0);
                    for icst in 0..n_a {
                        let cst = xa[icst];
                        let w = w123 * wa[icst];
                        let sst2 = (1.0 - cst * cst).max(0.0);
                        let e3 = 0.5 * (ep + p * cst);
                        let e4 = 0.5 * (ep - p * cst);
                        let cth = calpha * cst;
                        let cth2 = cth * cth + 0.5 * salpha2 * sst2;
                        let omf34 = (1.0 / (1.0 + (-e3).exp())) * (1.0 / (1.0 + (-e4).exp()));

                        let ker_a = (1.0 / 64.0) * (0.5 * s2 * (1.0 + cth2)) * ep2;
                        let de = e3 - e1;
                        let ker_e = (1.0 / 32.0) * (s2 * (1.0 + 0.25 * (1.0 + 2.0 * cth + cth2))) * (de * de);

                        ma += w * ker_a * em12;
                        me += w * ker_e * em12;
                        fa += w * ker_a * f12 * omf34;
                        fe += w * ker_e * f12 * omf34;
                    }
                }
            }
            (ma, me, fa, fe)
        })
        .reduce(|| (0.0, 0.0, 0.0, 0.0), |a, b| (a.0 + b.0, a.1 + b.1, a.2 + b.2, a.3 + b.3));

    // Independent 5D brute-force 4-vector Lorentz boost Vegas MC via numerica
    let eval_4vec = |x: &[f64], is_elastic: bool| -> f64 {
        let u1 = x[0].min(1.0 - 1e-12);
        let u2 = x[1].min(1.0 - 1e-12);
        let e1 = -4.0 * (1.0 - u1).ln();
        let e2 = -4.0 * (1.0 - u2).ln();
        let w1 = 4.0 / (1.0 - u1);
        let w2 = 4.0 / (1.0 - u2);
        let c12 = 2.0 * x[2] - 1.0;
        let s12 = (1.0 - c12 * c12).max(0.0).sqrt();
        let cz = 2.0 * x[3] - 1.0;
        let sz = (1.0 - cz * cz).max(0.0).sqrt();
        let phi = 2.0 * PI * x[4];

        let p1 = [e1, 0.0, 0.0, e1];
        let p2 = [e2, e2 * s12, 0.0, e2 * c12];
        let ep = e1 + e2;
        let pv = [p2[1], 0.0, p1[3] + p2[3]];
        let s = (2.0 * e1 * e2 * (1.0 - c12)).max(1e-300);
        let sqs = s.sqrt();
        let e3s = 0.5 * sqs;
        let p3sv = [e3s * sz * phi.cos(), e3s * sz * phi.sin(), e3s * cz];

        let beta = [pv[0] / ep, pv[1] / ep, pv[2] / ep];
        let gamma = ep / sqs;
        let bn = beta[0] * p3sv[0] + beta[1] * p3sv[1] + beta[2] * p3sv[2];
        let e3 = gamma * (e3s + bn);
        let coef = gamma * gamma / (gamma + 1.0) * bn + gamma * e3s;
        let p3 = [
            e3,
            p3sv[0] + coef * beta[0],
            p3sv[1] + coef * beta[1],
            p3sv[2] + coef * beta[2],
        ];
        let e4 = (ep - e3).max(0.0);
        let p4 = [e4, pv[0] - p3[1], pv[1] - p3[2], pv[2] - p3[3]];
        let dot = |a: [f64; 4], b: [f64; 4]| a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3];
        let t = -2.0 * dot(p1, p3);
        let u = -2.0 * dot(p1, p4);

        let w0 = (1.0 / (e1.exp() + 1.0))
            * (1.0 / (e2.exp() + 1.0))
            * (1.0 / (1.0 + (-e3).exp()))
            * (1.0 / (1.0 + (-e4).exp()));
        let ps = e1 * e2 * w1 * w2 / 128.0;
        if is_elastic {
            ps * 16.0 * (s * s + u * u) * (e3 - e1).powi(2) * w0
        } else {
            ps * 8.0 * (t * t + u * u) * ep * ep * w0
        }
    };

    let run_vegas_5d = |is_elastic: bool, seed: u64| -> (f64, f64) {
        let mut grid = ContinuousGrid::new(5, 32, 1000, None, false).unwrap();
        let mut rng = MonteCarloRng::new(seed, 0);
        let mut sample = Sample::new();
        for iter in 0..8 {
            let n_samp = if iter < 3 { 40_000 } else { 80_000 };
            for _ in 0..n_samp {
                grid.sample(&mut rng, &mut sample);
                if let Sample::Continuous(w, ref xs) = sample {
                    let v = eval_4vec(xs, is_elastic);
                    grid.add_training_sample(&sample, v).unwrap();
                    let _ = w;
                }
            }
            grid.update(1.5);
        }
        (grid.accumulator.avg, grid.accumulator.err)
    };

    let (mc_a, mc_ae) = run_vegas_5d(false, 20261222);
    let (mc_e, mc_ee) = run_vegas_5d(true, 20261223);

    let (ma, me, fa, fe) = sums;
    let ftot = fa + fe;
    QuantumRateResult {
        c_ann_mb_gl: ma,
        c_el_mb_gl: me,
        c_ann_fd_gl: fa,
        c_el_fd_gl: fe,
        c_tot_fd_gl: ftot,
        ratio_ann_fd_over_mb_ann: fa / ma,
        ratio_el_fd_over_mb_ann: fe / ma,
        ratio_el_fd_over_el_mb: fe / me,
        ratio_tot_fd_over_mb_ann: ftot / ma,
        ratio_tot_fd_over_mb_tot: ftot / (ma + me),
        m_shift_vs_mb_ann: (ftot / ma).powf(0.25),
        mc_c_ann_fd: mc_a,
        mc_c_ann_fd_err: mc_ae,
        mc_c_el_fd: mc_e,
        mc_c_el_fd_err: mc_ee,
    }
}

// -------------------- Kopp 0907.3159v2 Appendix A & LZ Tables --------------------
fn kopp_l_full(m_tev_in_gev: f64, q_e: f64, m_l: f64) -> f64 {
    let r = 4.0 * m_l * m_l / (q_e * q_e);
    let beta = (1.0 + r).sqrt();
    let ratio = if r > 1e6 {
        // beta - 1 = r / (2*(beta+1))... wait: exact cancellation-free:
        // ln((beta+1)/(beta-1)) = 2 * asinh(1/sqrt(r))
        2.0 * (1.0 / r.sqrt()).asinh()
    } else {
        ((beta + 1.0) / (beta - 1.0)).ln()
    };
    (m_tev_in_gev * m_tev_in_gev / (m_l * m_l)).ln() + 5.0 / 3.0 - r - beta * (1.0 - 0.5 * r) * ratio
}

fn sigma_si_cm2(m_bp: f64, m_cut: f64, c_v: f64, full_loop: bool, q_e: f64) -> f64 {
    let mu_n = m_bp * M_NUCLEON / (m_bp + M_NUCLEON);
    let sum_l: f64 = M_LEPTONS
        .iter()
        .map(|&ml| {
            if full_loop {
                kopp_l_full(m_cut, q_e, ml)
            } else {
                (m_cut * m_cut / (ml * ml)).ln()
            }
        })
        .sum();
    let amp = (c_v / 3.0) * (ALPHA_EM / PI) * Z_OVER_A_XE * sum_l / (m_cut * m_cut);
    (mu_n * mu_n / PI) * amp * amp * HBARC2_GEV2_CM2
}

fn solve_m_dd_gev(m_bp: f64, sigma_lim: f64, c_v: f64, full_loop: bool, q_e: f64) -> f64 {
    let mut lo = 50.0_f64;
    let mut hi = 5.0e6_f64;
    for _ in 0..100 {
        let mid = (lo * hi).sqrt();
        if sigma_si_cm2(m_bp, mid, c_v, full_loop, q_e) > sigma_lim {
            lo = mid;
        } else {
            hi = mid;
        }
        if (hi - lo) / mid < 1e-12 {
            break;
        }
    }
    (lo * hi).sqrt()
}

struct LzTable {
    masses: Vec<f64>,
    obs: Vec<f64>,
    med: Vec<f64>,
}

impl LzTable {
    fn load(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("read lz csv");
        let (mut m, mut o, mut med) = (vec![], vec![], vec![]);
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') || s.starts_with("mass") {
                continue;
            }
            let parts: Vec<f64> = s.split(',').map(|w| w.trim().parse().unwrap()).collect();
            m.push(parts[0]);
            o.push(parts[1]);
            med.push(parts[2]);
        }
        Self { masses: m, obs: o, med }
    }

    fn interp_loglog(&self, mass: f64) -> (f64, f64, (f64, f64)) {
        let n = self.masses.len();
        assert!(mass >= self.masses[0] && mass <= self.masses[n - 1], "mass {mass} out of LZ range");
        let mut idx = 0;
        for i in 0..(n - 1) {
            if mass >= self.masses[i] && mass <= self.masses[i + 1] {
                idx = i;
                break;
            }
        }
        let t = (mass.ln() - self.masses[idx].ln()) / (self.masses[idx + 1].ln() - self.masses[idx].ln());
        let o = (self.obs[idx].ln() + t * (self.obs[idx + 1].ln() - self.obs[idx].ln())).exp();
        let med = (self.med[idx].ln() + t * (self.med[idx + 1].ln() - self.med[idx].ln())).exp();
        (o, med, (self.masses[idx], self.masses[idx + 1]))
    }
}

/// Lewin-Smith Helm nuclear form factor F^2(q) for Xe (A=131.3), q in GeV.
fn helm_f2_xe(q_gev: f64) -> f64 {
    let hbar_c = 0.19732698; // GeV fm
    let q_fm = q_gev / hbar_c;
    let a = 0.52_f64;
    let s = 0.9_f64;
    let c = 1.23 * 131.293_f64.cbrt() - 0.60;
    let r_n = (c * c + (7.0 / 3.0) * PI * PI * a * a - 5.0 * s * s).sqrt();
    let qr = q_fm * r_n;
    let j1 = if qr < 1e-6 {
        qr / 3.0
    } else {
        (qr.sin() / (qr * qr) - qr.cos() / qr)
    };
    let f = 3.0 * j1 / qr.max(1e-12) * (-0.5 * (q_fm * s).powi(2)).exp();
    f * f
}

/// Exact Fermi-Dirac normalized energy-transfer/density weight for massive tau (relative to massless).
fn fermi_rho_suppression(x: f64) -> f64 {
    if x <= 0.0 {
        return 1.0;
    }
    if x > 80.0 {
        return 0.0;
    }
    let (gl_x, gl_w) = gauss_legendre(48);
    let norm = 120.0 / (7.0 * PI.powi(4));
    let c = 4.0;
    let mut sum = 0.0;
    for (&z, &w) in gl_x.iter().zip(gl_w.iter()) {
        let omz = 1.0 - z;
        let s = c * (1.0 + z) / omz;
        let jac = 2.0 * c / (omz * omz);
        let e = x + s;
        if e > 500.0 {
            continue;
        }
        let u = (s * (s + 2.0 * x)).sqrt();
        let occ = 1.0 / (e.exp() + 1.0);
        sum += w * jac * u * e * e * occ;
    }
    norm * sum
}

// -------------------- Curve Sweep Helper --------------------
#[derive(Clone, Debug, Serialize)]
struct Mir4bCase {
    key: String,
    table: String,
    m_r: f64,
    eta: f64,
    r0: f64,
    r: f64,
    t_cp_gev: f64,
    t_start_gev: f64,
    m_bp_gev: f64,
    h0_ode_gev: f64,
    m1_tev: f64,
    floor_440: f64,
    min_dneff: f64,
    min_lr: f64,
    max_sdirk_rel_diff_pct: Option<f64>,
    thermal_passes_0107: bool,
    lr_low_0107: Option<f64>,
    lr_high_0107_true: Option<f64>,
    lr_high_exceeds_6: bool,
    m_max_tev: Option<f64>,
    m_th_min_true_tev: Option<f64>,
    m_th_min_cap6_tev: Option<f64>,
    sigma_lz_obs_cm2: f64,
    sigma_lz_med_cm2: f64,
    m_dd_obs_tev: f64,
    m_dd_med_tev: f64,
    ratio_obs: Option<f64>,
    ratio_intersected_obs: Option<f64>,
    ratio_med: Option<f64>,
    open_obs: bool,
}

fn eval_dneff(vis: &Arc<VisibleEos>, bose: &Arc<BoseTable>, params: DarkParams, lr: f64) -> f64 {
    let r = 10.0_f64.powf(lr);
    let res = solve_cvode(vis.clone(), bose.clone(), params, r, 1e-9, 1e-12);
    assert!(res.ok, "CVODE failed at lr={lr}: {:?}", res.err_msg);
    res.d_neff
}

fn solve_case(
    vis: Arc<VisibleEos>,
    bose: Arc<BoseTable>,
    params: DarkParams,
    table_name: &str,
    m_r: f64,
    eta: f64,
    r0: f64,
    c_tot_rate: f64,
    lz_low: &LzTable,
    lz_hi: &LzTable,
    run_sdirk_check: bool,
) -> Mir4bCase {
    let r = params.r;
    let t_cp = params.t_cp;
    let m_bp = 5.03 / eta;
    let floor_440 = 4.40 * (3.91 / vis.gs(t_cp)).powf(4.0 / 3.0);

    // Exact ODE H0 at (T_c', T_c')
    let sys0 = ThermalSystem::new(vis.clone(), bose.clone(), params, 1.0, None);
    let h0 = sys0.h0;

    // Linearized matching at T = T' = T_c'^+ with g_c = g_qgp_contact (21 in MIR4b, 37 in MIR4):
    // dJ_mod/dT = R * H0 * (4 pi^2 / 30) * g_c * T_c'^3
    // dJ_phys/dT = 27 * (c_tot_rate / pi^5) * T_c'^8 / M^4
    // => M_1^4 = [27 * c_tot_rate / pi^5] / [(4 pi^2 / 30) * g_c * H0] * T_c'^5
    //          = [202.5 * c_tot_rate / (g_c * pi^7)] * T_c'^5 / H0
    let m1_gev = ((202.5 * c_tot_rate / (params.g_qgp_contact * PI.powi(7))) * (t_cp.powi(5) / h0)).powf(0.25);
    let m1_tev = m1_gev / 1e3;

    // 23-point grid lR in [0.5, 6.0] step 0.25
    let lrs: Vec<f64> = (0..23).map(|i| 0.5 + 0.25 * (i as f64)).collect();
    let mut ds = Vec::with_capacity(23);
    let mut max_sdirk = 0.0_f64;
    for &lr in &lrs {
        let rc = 10.0_f64.powf(lr);
        let res_c = solve_cvode(vis.clone(), bose.clone(), params, rc, 1e-9, 1e-12);
        assert!(res_c.ok, "CVODE failed on {table_name} m={m_r} e={eta} lR={lr}: {:?}", res_c.err_msg);
        if run_sdirk_check {
            let res_s = solve_sdirk3(vis.clone(), bose.clone(), params, rc, 1e-7, 1e-10);
            assert!(res_s.ok, "SDIRK3 failed on {table_name} m={m_r} e={eta} lR={lr}: {:?}", res_s.err_msg);
            let rel = ((res_c.d_neff - res_s.d_neff) / res_c.d_neff).abs() * 100.0;
            if rel > max_sdirk {
                max_sdirk = rel;
            }
        }
        ds.push(res_c.d_neff);
    }

    // Refine minimum by golden section around best grid index
    let mut best_i = 0;
    for i in 1..ds.len() {
        if ds[i] < ds[best_i] {
            best_i = i;
        }
    }
    let mut a = if best_i > 0 { lrs[best_i - 1] } else { lrs[0] };
    let mut b = if best_i + 1 < lrs.len() { lrs[best_i + 1] } else { lrs[lrs.len() - 1] };
    let phi = 0.5 * (5.0_f64.sqrt() - 1.0);
    let mut c = b - phi * (b - a);
    let mut d = a + phi * (b - a);
    let mut fc = eval_dneff(&vis, &bose, params, c);
    let mut fd = eval_dneff(&vis, &bose, params, d);
    for _ in 0..32 {
        if fc < fd {
            b = d;
            d = c;
            fd = fc;
            c = b - phi * (b - a);
            fc = eval_dneff(&vis, &bose, params, c);
        } else {
            a = c;
            c = d;
            fc = fd;
            d = a + phi * (b - a);
            fd = eval_dneff(&vis, &bose, params, d);
        }
        if (b - a) < 1e-5 {
            break;
        }
    }
    let min_lr = 0.5 * (a + b);
    let min_dneff = eval_dneff(&vis, &bose, params, min_lr);

    // Find 0.107 threshold crossings
    let th = 0.107;
    let passes = min_dneff < th;
    let (lr_low, lr_high_true, exceeds_6) = if passes {
        // Low crossing between 0.5 and min_lr
        let mut lo = 0.5_f64;
        // find closest grid point < min_lr with D >= th
        for i in 0..lrs.len() {
            if lrs[i] < min_lr && ds[i] >= th {
                lo = lrs[i];
            }
        }
        let mut hi = min_lr;
        // if even at 0.5 it's below th, extend left
        while eval_dneff(&vis, &bose, params, lo) < th && lo > -2.0 {
            hi = lo;
            lo -= 0.5;
        }
        for _ in 0..40 {
            let mid = 0.5 * (lo + hi);
            if eval_dneff(&vis, &bose, params, mid) > th {
                lo = mid;
            } else {
                hi = mid;
            }
            if (hi - lo) < 1e-5 {
                break;
            }
        }
        let l_lo = 0.5 * (lo + hi);

        // High crossing above min_lr
        let mut lo2 = min_lr;
        let mut hi2 = 6.0_f64;
        let mut found_in_grid = false;
        for i in 0..lrs.len() {
            if lrs[i] > min_lr {
                if ds[i] < th {
                    lo2 = lrs[i];
                } else {
                    hi2 = lrs[i];
                    found_in_grid = true;
                    break;
                }
            }
        }
        let mut exc6 = false;
        if !found_in_grid {
            exc6 = true;
            lo2 = 6.0;
            hi2 = 6.5;
            while hi2 < 12.0 && eval_dneff(&vis, &bose, params, hi2) < th {
                lo2 = hi2;
                hi2 += 0.5;
            }
        }
        let l_hi = if eval_dneff(&vis, &bose, params, hi2) >= th {
            for _ in 0..40 {
                let mid = 0.5 * (lo2 + hi2);
                if eval_dneff(&vis, &bose, params, mid) < th {
                    lo2 = mid;
                } else {
                    hi2 = mid;
                }
                if (hi2 - lo2) < 1e-5 {
                    break;
                }
            }
            Some(0.5 * (lo2 + hi2))
        } else {
            None
        };
        (Some(l_lo), l_hi, exc6)
    } else {
        (None, None, false)
    };

    let m_max_tev = lr_low.map(|l| m1_tev * 10.0_f64.powf(-l / 4.0));
    let m_th_min_true_tev = lr_high_true.map(|l| m1_tev * 10.0_f64.powf(-l / 4.0));
    let m_th_min_cap6_tev = lr_high_true.map(|l| m1_tev * 10.0_f64.powf(-l.min(6.0) / 4.0));

    let q_ed2 = (2.0 * M_XE_GEV * 2.0e-6).sqrt();
    let (sig_obs, sig_med, _) = if m_bp < 9.0 {
        lz_low.interp_loglog(m_bp)
    } else {
        lz_hi.interp_loglog(m_bp)
    };
    let m_dd_obs_tev = solve_m_dd_gev(m_bp, sig_obs, 3.0, true, q_ed2) / 1e3;
    let m_dd_med_tev = solve_m_dd_gev(m_bp, sig_med, 3.0, true, q_ed2) / 1e3;

    let ratio_obs = m_max_tev.map(|mm| mm / m_dd_obs_tev);
    let ratio_intersected_obs = match (m_max_tev, m_th_min_true_tev) {
        (Some(mm), Some(mlo)) => Some(mm / m_dd_obs_tev.max(mlo)),
        (Some(mm), None) => Some(mm / m_dd_obs_tev),
        _ => None,
    };
    let ratio_med = m_max_tev.map(|mm| mm / m_dd_med_tev);
    let open_obs = ratio_intersected_obs.map(|x| x > 1.0).unwrap_or(false);

    Mir4bCase {
        key: format!("{table_name}_m{m_r:.0}_e{eta}"),
        table: table_name.to_string(),
        m_r,
        eta,
        r0,
        r,
        t_cp_gev: t_cp,
        t_start_gev: 3.0 * t_cp,
        m_bp_gev: m_bp,
        h0_ode_gev: h0,
        m1_tev,
        floor_440,
        min_dneff,
        min_lr,
        max_sdirk_rel_diff_pct: if run_sdirk_check { Some(max_sdirk) } else { None },
        thermal_passes_0107: passes,
        lr_low_0107: lr_low,
        lr_high_0107_true: lr_high_true,
        lr_high_exceeds_6: exceeds_6,
        m_max_tev,
        m_th_min_true_tev,
        m_th_min_cap6_tev,
        sigma_lz_obs_cm2: sig_obs,
        sigma_lz_med_cm2: sig_med,
        m_dd_obs_tev,
        m_dd_med_tev,
        ratio_obs,
        ratio_intersected_obs,
        ratio_med,
        open_obs,
    }
}

#[derive(Serialize)]
struct Lz20to60Check {
    eta: f64,
    m_bp_gev: f64,
    sigma_full_hepdata: f64,
    m_dd_full_tev: f64,
    sigma_2pt_21_40_clamped: f64,
    m_dd_2pt_clamped_tev: f64,
    m_dd_diff_clamped_pct: f64,
    sigma_2pt_21_40_extrap: f64,
    m_dd_2pt_extrap_tev: f64,
    m_dd_diff_extrap_pct: f64,
}

#[derive(Serialize)]
struct LowEtaDiag {
    m_r: f64,
    eta: f64,
    t_cp_gev: f64,
    t_start_gev: f64,
    m_bp_gev: f64,
    tau_rho_suppression_at_tcp: f64,
    neff_lep_effective_at_tcp: f64,
    e_r_typ_kev: f64,
    q_typ_mev: f64,
    helm_f2_at_qtyp: f64,
    m_dd_ed2_tev: f64,
    m_dd_ed10_tev: f64,
    m_dd_ed20_tev: f64,
    m_dd_ed40_tev: f64,
}

#[derive(Serialize)]
struct D4EmChargeCheck {
    eta: f64,
    m_bp_gev: f64,
    m_dd_cv3_tev: f64,
    m_dd_cv1_tev: f64,
    m_dd_ratio_cv1_over_cv3: f64,
    m_max_ratio_em_over_univ: f64,
    net_window_factor_em_over_univ: f64,
}

#[derive(Serialize)]
struct D5SupercoolCheck {
    key: String,
    mir4_base_min: f64,
    mir4_base_ratio_c1: f64,
    sc20_min: f64,
    sc20_m_max_tev: Option<f64>,
    sc20_ratio_c1: Option<f64>,
    sc20_closed: bool,
}

#[derive(Serialize)]
struct D7Mir4Check {
    key: String,
    ss_m1s_open: bool,
    ss_anc_open: bool,
    ss_p1s_open: bool,
    ss_p1s_min: f64,
    ss_p1s_ratio_c1: Option<f64>,
}

#[derive(Serialize)]
struct OutputBundle {
    metadata: serde_json::Value,
    r0_mir4b: serde_json::Value,
    quantum_rate: QuantumRateResult,
    mir4b_cases: Vec<Mir4bCase>,
    open_counts_eta_06_03: serde_json::Value,
    open_counts_all_eta: serde_json::Value,
    priority_2_1_lz_20_60: Vec<Lz20to60Check>,
    priority_2_3_low_eta: Vec<LowEtaDiag>,
    clarify_3_1_xenonnt: serde_json::Value,
    clarify_3_2_ss_table: serde_json::Value,
    clarify_3_3_d4_em_charges: Vec<D4EmChargeCheck>,
    clarify_3_4_d5_supercooling: Vec<D5SupercoolCheck>,
    clarify_3_5_d7_mir4_ss_band: serde_json::Value,
}

fn main() {
    let t0 = Instant::now();
    let base = Path::new("/home/antigravity/miroir_v2_4b/aveugle");

    let vis_b = Arc::new(VisibleEos::load_borsanyi(&base.join("Borsanyi2016_tableS2.txt")));
    let vis_ss = Arc::new(VisibleEos::load_ss(&base.join("SS2018_table1.txt")));
    let vis_ss_anc = Arc::new(VisibleEos::load_ss_anc(&base.join("standardmodel2018.dat"), 0.0, "SS_anc"));
    let vis_ss_m1s = Arc::new(VisibleEos::load_ss_anc(&base.join("standardmodel2018.dat"), -1.0, "SS_m1s"));
    let vis_ss_p1s = Arc::new(VisibleEos::load_ss_anc(&base.join("standardmodel2018.dat"), 1.0, "SS_p1s"));
    let bose = Arc::new(BoseTable::build());
    let lz_low = LzTable::load(&base.join("lz_si_3_9GeV.csv"));
    let lz_hi = LzTable::load(&base.join("lz_si_9_65GeV.csv"));

    println!("=== 1. QUANTUM RATE (FD + Pauli blocking, linear response) ===");
    let qrate = compute_quantum_rate();
    println!(
        "  GL 40x28: MB ann={:.6}, el={:.6} | FD ann={:.6}, el={:.6}, tot={:.6}",
        qrate.c_ann_mb_gl, qrate.c_el_mb_gl, qrate.c_ann_fd_gl, qrate.c_el_fd_gl, qrate.c_tot_fd_gl
    );
    println!(
        "  Ratios vs MB ann(576): ann_FD={:.6}, el_FD={:.6}, tot_FD={:.6} -> M_shift={:.6}",
        qrate.ratio_ann_fd_over_mb_ann,
        qrate.ratio_el_fd_over_mb_ann,
        qrate.ratio_tot_fd_over_mb_ann,
        qrate.m_shift_vs_mb_ann
    );
    println!(
        "  numerica Vegas 5D 4-vec MC: FD ann={:.3} +/- {:.3}, el={:.3} +/- {:.3}",
        qrate.mc_c_ann_fd, qrate.mc_c_ann_fd_err, qrate.mc_c_el_fd, qrate.mc_c_el_fd_err
    );

    println!("\n=== 2. MIR4b BLIND GRID (5 tables x 3 m_r x 7 eta = 105 cases) ===");
    let tables: Vec<(&str, Arc<VisibleEos>, bool)> = vec![
        ("B", vis_b.clone(), true),
        ("SS", vis_ss.clone(), true),
        ("SS_m1s", vis_ss_m1s.clone(), true),
        ("SS_anc", vis_ss_anc.clone(), false),
        ("SS_p1s", vis_ss_p1s.clone(), false),
    ];
    let mrs = [4.0, 5.0, 6.0];
    let etas = [0.6, 0.5, 0.4, 0.3, 0.2, 0.15, 0.1];

    let mut jobs = Vec::new();
    for &(tname, ref vis, sdirk) in &tables {
        for &mr in &mrs {
            let (r0, _, _, _) = r0_mir4b(mr);
            for &eta in &etas {
                jobs.push((tname, vis.clone(), sdirk, mr, eta, r0));
            }
        }
    }

    let cases: Vec<Mir4bCase> = jobs
        .par_iter()
        .map(|(tname, vis, sdirk, mr, eta, r0)| {
            let params = DarkParams::mir4b(*mr, *r0 / *eta);
            solve_case(
                vis.clone(),
                bose.clone(),
                params,
                tname,
                *mr,
                *eta,
                *r0,
                qrate.c_tot_fd_gl,
                &lz_low,
                &lz_hi,
                *sdirk,
            )
        })
        .collect();

    let max_sdirk_all = cases
        .iter()
        .filter_map(|c| c.max_sdirk_rel_diff_pct)
        .fold(0.0_f64, f64::max);
    println!("  Max CVODE vs SDIRK3 diff across all 63 core cases (1449 pts): {:.6}%", max_sdirk_all);

    for tname in ["B", "SS", "SS_m1s", "SS_anc", "SS_p1s"] {
        let sub: Vec<&Mir4bCase> = cases.iter().filter(|c| c.table == tname).collect();
        let open_06_03 = sub.iter().filter(|c| c.eta >= 0.29 && c.open_obs).count();
        let open_all = sub.iter().filter(|c| c.open_obs).count();
        println!("\n  --- Table {tname} (open eta 0.6..0.3: {open_06_03}/12 ; all eta 0.6..0.1: {open_all}/21) ---");
        for c in &sub {
            let mm = c.m_max_tev.map(|v| format!("{v:6.2}")).unwrap_or("   ---".into());
            let ml = c.m_th_min_true_tev.map(|v| format!("{v:6.2}")).unwrap_or("   ---".into());
            let rat = c.ratio_obs.map(|v| format!("{v:5.3}")).unwrap_or("  ---".into());
            let rint = c.ratio_intersected_obs.map(|v| format!("{v:5.3}")).unwrap_or("  ---".into());
            let tag = if c.open_obs { "OPEN" } else { "CLOS" };
            let cap = if c.lr_high_exceeds_6 { ">6" } else { "  " };
            println!(
                "    {:13} m_B={:5.2} Tc'={:5.3} min={:.5} Mmax={} Mdd={:6.2} r={} r_int={} Mlo={} {} {}",
                c.key, c.m_bp_gev, c.t_cp_gev, c.min_dneff, mm, c.m_dd_obs_tev, rat, rint, ml, cap, tag
            );
        }
    }

    // Priority 2.1: LZ 20-60 GeV full vs 2-point (21, 40)
    println!("\n=== 3. PRIORITY 2.1: LZ 20-60 GeV FULL HEPData vs 2-POINT (21, 40 GeV) ===");
    let q_ed2 = (2.0 * M_XE_GEV * 2.0e-6).sqrt();
    let s21 = 3.264671412324803e-48_f64;
    let s40 = 2.1816833824484827e-48_f64;
    let mut lz_checks = Vec::new();
    for &eta in &[0.2, 0.15, 0.1] {
        let m_bp = 5.03 / eta;
        let (s_full, _, _) = lz_hi.interp_loglog(m_bp);
        let t_clamped = ((m_bp.clamp(21.0, 40.0)).ln() - 21.0_f64.ln()) / (40.0_f64.ln() - 21.0_f64.ln());
        let s_clamp = (s21.ln() + t_clamped * (s40.ln() - s21.ln())).exp();
        let t_extrap = (m_bp.ln() - 21.0_f64.ln()) / (40.0_f64.ln() - 21.0_f64.ln());
        let s_extrap = (s21.ln() + t_extrap * (s40.ln() - s21.ln())).exp();

        let m_full = solve_m_dd_gev(m_bp, s_full, 3.0, true, q_ed2) / 1e3;
        let m_clamp = solve_m_dd_gev(m_bp, s_clamp, 3.0, true, q_ed2) / 1e3;
        let m_extrap = solve_m_dd_gev(m_bp, s_extrap, 3.0, true, q_ed2) / 1e3;
        println!(
            "  eta={eta:<4} mB={m_bp:5.2}: full={s_full:.3e} (Mdd={m_full:.3}) | 2pt_clamp={s_clamp:.3e} ({m_clamp:.3}, {:+.2}%) | 2pt_extrap={s_extrap:.3e} ({m_extrap:.3}, {:+.2}%)",
            (m_clamp - m_full) / m_full * 100.0,
            (m_extrap - m_full) / m_full * 100.0
        );
        lz_checks.push(Lz20to60Check {
            eta,
            m_bp_gev: m_bp,
            sigma_full_hepdata: s_full,
            m_dd_full_tev: m_full,
            sigma_2pt_21_40_clamped: s_clamp,
            m_dd_2pt_clamped_tev: m_clamp,
            m_dd_diff_clamped_pct: (m_clamp - m_full) / m_full * 100.0,
            sigma_2pt_21_40_extrap: s_extrap,
            m_dd_2pt_extrap_tev: m_extrap,
            m_dd_diff_extrap_pct: (m_extrap - m_full) / m_full * 100.0,
        });
    }

    // Priority 2.3: Low-eta diagnostics (m_r=5 representative + m_r=4,6)
    println!("\n=== 4. PRIORITY 2.3: LOW-ETA PHYSICS DIAGNOSTICS ===");
    let mut low_eta_diags = Vec::new();
    for &mr in &[4.0, 5.0, 6.0] {
        let (r0, _, _, _) = r0_mir4b(mr);
        for &eta in &etas {
            let t_cp = (r0 / eta) * T_C_VIS;
            let m_bp = 5.03 / eta;
            let f_tau = fermi_rho_suppression(1.77686 / t_cp);
            let neff_lep = 3.5 + f_tau; // e + mu + 3*0.5 nu = 3.5, plus tau
            let mu_xe = m_bp * M_XE_GEV / (m_bp + M_XE_GEV);
            let v = 1.0e-3;
            let er_gev = 2.0 * mu_xe * mu_xe * v * v / M_XE_GEV;
            let q_typ = (2.0 * M_XE_GEV * er_gev).sqrt();
            let f2 = helm_f2_xe(q_typ);
            let (s_obs, _, _) = if m_bp < 9.0 { lz_low.interp_loglog(m_bp) } else { lz_hi.interp_loglog(m_bp) };
            let m2 = solve_m_dd_gev(m_bp, s_obs, 3.0, true, (2.0 * M_XE_GEV * 2e-6).sqrt()) / 1e3;
            let m10 = solve_m_dd_gev(m_bp, s_obs, 3.0, true, (2.0 * M_XE_GEV * 10e-6).sqrt()) / 1e3;
            let m20 = solve_m_dd_gev(m_bp, s_obs, 3.0, true, (2.0 * M_XE_GEV * 20e-6).sqrt()) / 1e3;
            let m40 = solve_m_dd_gev(m_bp, s_obs, 3.0, true, (2.0 * M_XE_GEV * 40e-6).sqrt()) / 1e3;
            if mr == 5.0 {
                println!(
                    "  m=5 eta={eta:<4} Tc'={t_cp:5.2} 3Tc'={:5.2} f_tau={f_tau:.3} (N_l={neff_lep:.2}/4.5) ER_typ={:5.2}keV q={:5.1}MeV F^2={f2:.3} | Mdd(2/10/20/40keV)={m2:.2}/{m10:.2}/{m20:.2}/{m40:.2}",
                    3.0 * t_cp, er_gev * 1e6, q_typ * 1e3
                );
            }
            low_eta_diags.push(LowEtaDiag {
                m_r: mr,
                eta,
                t_cp_gev: t_cp,
                t_start_gev: 3.0 * t_cp,
                m_bp_gev: m_bp,
                tau_rho_suppression_at_tcp: f_tau,
                neff_lep_effective_at_tcp: neff_lep,
                e_r_typ_kev: er_gev * 1e6,
                q_typ_mev: q_typ * 1e3,
                helm_f2_at_qtyp: f2,
                m_dd_ed2_tev: m2,
                m_dd_ed10_tev: m10,
                m_dd_ed20_tev: m20,
                m_dd_ed40_tev: m40,
            });
        }
    }

    // Section 3 Clarifications
    println!("\n=== 5. CLARIFICATIONS OF PREVIOUS REPORT (3.1 - 3.5) ===");
    // 3.1 XENONnT
    let xnt_full = solve_m_dd_gev(5.0, 6.0e-45, 3.0, true, q_ed2) / 1e3;
    let xnt_ll = solve_m_dd_gev(5.0, 6.0e-45, 3.0, false, 0.0) / 1e3;
    println!("  3.1 XENONnT 5.0 GeV 6e-45: M_DD_full = {xnt_full:.4} TeV, M_DD_LL = {xnt_ll:.4} TeV");

    // 3.2 SS poly vs SS_anc on MIR4 m6_e0.5
    let p_m6_e05 = DarkParams::mir4(6.0, 3.42 / 0.5);
    let c_mir4_ss = solve_case(vis_ss.clone(), bose.clone(), p_m6_e05, "SS_mir4", 6.0, 0.5, 3.42, 576.0, &lz_low, &lz_hi, false);
    let c_mir4_anc = solve_case(vis_ss_anc.clone(), bose.clone(), p_m6_e05, "SS_anc_mir4", 6.0, 0.5, 3.42, 576.0, &lz_low, &lz_hi, false);
    println!("  3.2 MIR4 m6_e0.5: SS2018_table1 = {:.5}, standardmodel2018.dat = {:.5} (diff {:.3}%)",
        c_mir4_ss.min_dneff, c_mir4_anc.min_dneff,
        (c_mir4_anc.min_dneff - c_mir4_ss.min_dneff) / c_mir4_ss.min_dneff * 100.0);

    // 3.3 D4 EM charges Q_u=+2/3, Q_d=-1/3 -> sum Q^2 = 5/9 vs 2 (rate * 5/18 -> M_max * (5/18)^(1/4)), c_V(p') = 1 vs 3
    let m_max_fac_em = (5.0_f64 / 18.0).powf(0.25);
    let mut d4_checks = Vec::new();
    println!("  3.3 D4 EM charges (Q_u=+2/3, Q_d=-1/3): M_max factor = (5/18)^(1/4) = {m_max_fac_em:.5}");
    for &eta in &[0.6, 0.5, 0.4, 0.3, 0.2, 0.1] {
        let m_bp = 5.03 / eta;
        let (s_obs, _, _) = if m_bp < 9.0 { lz_low.interp_loglog(m_bp) } else { lz_hi.interp_loglog(m_bp) };
        let m3 = solve_m_dd_gev(m_bp, s_obs, 3.0, true, q_ed2) / 1e3;
        let m1 = solve_m_dd_gev(m_bp, s_obs, 1.0, true, q_ed2) / 1e3;
        let net = m_max_fac_em / (m1 / m3);
        println!("    eta={eta:<4} mB={m_bp:5.2}: Mdd(cV=3)={m3:6.3}, Mdd(cV=1)={m1:6.3} (ratio {:.4}) -> net window factor = {net:.4} ({:+.2}%)",
            m1 / m3, (net - 1.0) * 100.0);
        d4_checks.push(D4EmChargeCheck {
            eta,
            m_bp_gev: m_bp,
            m_dd_cv3_tev: m3,
            m_dd_cv1_tev: m1,
            m_dd_ratio_cv1_over_cv3: m1 / m3,
            m_max_ratio_em_over_univ: m_max_fac_em,
            net_window_factor_em_over_univ: net,
        });
    }

    // 3.4 D5 20% supercooling on MIR4 B cases (specifically B_m5_e0.5 and all open B cases)
    println!("  3.4 D5 20% supercooling on MIR4 B cases:");
    let mut d5_checks = Vec::new();
    for &mr in &[4.0, 5.0, 6.0] {
        let r0 = r0_mir4(mr);
        for &eta in &[0.6, 0.5, 0.4, 0.3] {
            let p_base = DarkParams::mir4(mr, r0 / eta);
            let c_base = solve_case(vis_b.clone(), bose.clone(), p_base, "B_mir4", mr, eta, r0, 576.0, &lz_low, &lz_hi, false);
            if !c_base.open_obs { continue; }
            let mut p_sc = p_base;
            p_sc.t_center_fac = 0.80;
            let c_sc = solve_case(vis_b.clone(), bose.clone(), p_sc, "B_mir4_sc20", mr, eta, r0, 576.0, &lz_low, &lz_hi, false);
            let r_base = c_base.ratio_obs.unwrap();
            let r_sc = c_sc.ratio_obs;
            println!("    B_m{mr:.0}_e{eta}: base min={:.4} r={r_base:.3} | sc20 min={:.4} Mmax={:?} r={:?} -> {}",
                c_base.min_dneff, c_sc.min_dneff,
                c_sc.m_max_tev.map(|x| (x*100.0).round()/100.0),
                r_sc.map(|x| (x*1000.0).round()/1000.0),
                if !c_sc.open_obs { "CLOSED" } else { "OPEN" });
            d5_checks.push(D5SupercoolCheck {
                key: format!("B_m{mr:.0}_e{eta}"),
                mir4_base_min: c_base.min_dneff,
                mir4_base_ratio_c1: r_base,
                sc20_min: c_sc.min_dneff,
                sc20_m_max_tev: c_sc.m_max_tev,
                sc20_ratio_c1: r_sc,
                sc20_closed: !c_sc.open_obs,
            });
        }
    }

    // 3.5 D7 MIR4 open windows AFTER LZ for SS-1s, SS_anc, SS+1s (12 cases m=4,5,6 x eta=0.6..0.3, c=1)
    println!("  3.5 D7 MIR4 open windows AFTER LZ (c=1, 12 cases m=4..6 x eta=0.6..0.3):");
    let mut d7_rows = Vec::new();
    let (mut n_m1s, mut n_anc, mut n_p1s, mut n_p1s_th) = (0, 0, 0, 0);
    for &mr in &[4.0, 5.0, 6.0] {
        let r0 = r0_mir4(mr);
        for &eta in &[0.6, 0.5, 0.4, 0.3] {
            let p = DarkParams::mir4(mr, r0 / eta);
            let cm = solve_case(vis_ss_m1s.clone(), bose.clone(), p, "SS_m1s", mr, eta, r0, 576.0, &lz_low, &lz_hi, false);
            let c0 = solve_case(vis_ss_anc.clone(), bose.clone(), p, "SS_anc", mr, eta, r0, 576.0, &lz_low, &lz_hi, false);
            let cp = solve_case(vis_ss_p1s.clone(), bose.clone(), p, "SS_p1s", mr, eta, r0, 576.0, &lz_low, &lz_hi, false);
            if cm.open_obs { n_m1s += 1; }
            if c0.open_obs { n_anc += 1; }
            if cp.open_obs { n_p1s += 1; }
            if cp.thermal_passes_0107 { n_p1s_th += 1; }
            println!("    m={mr:.0} e={eta}: SS-1s {} | SS_anc {} | SS+1s min={:.4} r={:?} {}",
                if cm.open_obs { "OPEN" } else { "CLOS" },
                if c0.open_obs { "OPEN" } else { "CLOS" },
                cp.min_dneff,
                cp.ratio_intersected_obs.map(|x| (x*1000.0).round()/1000.0),
                if cp.open_obs { "OPEN" } else { "CLOS" });
            d7_rows.push(D7Mir4Check {
                key: format!("SS_m{mr:.0}_e{eta}"),
                ss_m1s_open: cm.open_obs,
                ss_anc_open: c0.open_obs,
                ss_p1s_open: cp.open_obs,
                ss_p1s_min: cp.min_dneff,
                ss_p1s_ratio_c1: cp.ratio_intersected_obs,
            });
        }
    }
    println!("  D7 MIR4 totals after LZ (c=1): SS-1s={n_m1s}/12, SS_anc={n_anc}/12, SS+1s={n_p1s}/12 (thermal pass {n_p1s_th}/12)");

    let count_open = |tname: &str, min_eta: f64| -> usize {
        cases.iter().filter(|c| c.table == tname && c.eta >= min_eta && c.open_obs).count()
    };

    let bundle = OutputBundle {
        metadata: serde_json::json!({
            "phase": "MIR4b BLIND (Miroir_MIR4b_2026-12-22.zip NOT opened)",
            "solver_primary": "rusty-SUNDIALS v6.4.0 cvode Method::Bdf (commit f564fa82)",
            "solver_crosscheck": "Alexander L-stable SDIRK3(2) on 100% of 63 core cases",
            "max_sdirk_rel_diff_pct": max_sdirk_all,
            "mc_library": "numerica v3.0.2 ContinuousGrid Vegas",
            "runtime_seconds": t0.elapsed().as_secs_f64(),
        }),
        r0_mir4b: serde_json::json!({
            "m4": r0_mir4b(4.0),
            "m5": r0_mir4b(5.0),
            "m6": r0_mir4b(6.0),
        }),
        quantum_rate: qrate,
        mir4b_cases: cases.clone(),
        open_counts_eta_06_03: serde_json::json!({
            "B": count_open("B", 0.29),
            "SS": count_open("SS", 0.29),
            "SS_anc": count_open("SS_anc", 0.29),
            "SS_m1s": count_open("SS_m1s", 0.29),
            "SS_p1s": count_open("SS_p1s", 0.29),
            "out_of": 12
        }),
        open_counts_all_eta: serde_json::json!({
            "B": count_open("B", 0.0),
            "SS": count_open("SS", 0.0),
            "SS_anc": count_open("SS_anc", 0.0),
            "SS_m1s": count_open("SS_m1s", 0.0),
            "SS_p1s": count_open("SS_p1s", 0.0),
            "out_of": 21
        }),
        priority_2_1_lz_20_60: lz_checks,
        priority_2_3_low_eta: low_eta_diags,
        clarify_3_1_xenonnt: serde_json::json!({
            "m_dd_full_ed2kev_tev": xnt_full,
            "m_dd_ll_tev": xnt_ll,
            "note": "V2_NUMBERS.json (2.545 TeV) is exact; V2_REPORT.md line 114 (2.812 TeV) was a text transcription error that did not affect any B3/B4 LZ table."
        }),
        clarify_3_2_ss_table: serde_json::json!({
            "mir4_m6_e05_ss2018_table1": c_mir4_ss.min_dneff,
            "mir4_m6_e05_standardmodel2018_dat": c_mir4_anc.min_dneff,
            "rel_diff_pct": (c_mir4_anc.min_dneff - c_mir4_ss.min_dneff) / c_mir4_ss.min_dneff * 100.0
        }),
        clarify_3_3_d4_em_charges: d4_checks,
        clarify_3_4_d5_supercooling: d5_checks,
        clarify_3_5_d7_mir4_ss_band: serde_json::json!({
            "open_after_lz_ss_m1s": n_m1s,
            "open_after_lz_ss_anc": n_anc,
            "open_after_lz_ss_p1s": n_p1s,
            "thermal_pass_ss_p1s": n_p1s_th,
            "out_of": 12,
            "rows": d7_rows
        }),
    };

    let out_path = base.join("V2_MIR4b_NUMBERS.json");
    fs::write(&out_path, serde_json::to_string_pretty(&bundle).unwrap()).unwrap();
    println!("\nWrote {} in {:.2}s", out_path.display(), t0.elapsed().as_secs_f64());
}
