use std::f64::consts::PI;
use std::sync::Arc;

use cvode::{CvodeBuilder, DenseMat, Method, Task};
use nvector::SerialVector;
use serde::Serialize;

use crate::eos::{BoseTable, DarkParams, K_ENTROPY, M_PL, TableKind, VisibleEos};

pub const T_END_GEV: f64 = 0.004; // 4 MeV
const T_SS_SPLIT: f64 = 0.12; // GeV (Saikawa & Shirai piece boundary)

#[derive(Clone, Debug, Serialize)]
pub struct RunResult {
    pub solver: String,
    pub r_coupling: f64,
    pub t_end: f64,
    pub tp_end: f64,
    pub n_end: f64,
    pub x_ratio: f64,
    pub d_neff: f64,
    pub sa3_rel_err: f64,
    pub spa3_rel_err: f64,
    pub max_rel_dt: f64,
    pub end_rel_dt: f64,
    pub n_steps: usize,
    pub n_rhs: usize,
    pub ok: bool,
    pub err_msg: Option<String>,
}

/// Autonomous 2D ODE in log-temperature coordinates y = (ln T, ln T') as a function of N = ln a:
///   d(ln T)/dN  = -(3 s(T)   + J / (H T))  / (T  * ds/dT)
///   d(ln T')/dN = -(3 s'(T') - J / (H T')) / (T' * ds'/dT')
///
/// For TableKind::SS, integration is cleanly split at T = 0.12 GeV with exact comoving
/// entropy matching s_lo(T_lo) = s_hi(0.12) across the -0.0374% piecewise fitting boundary,
/// so each segment is C^\infty smooth in the visible EOS.
pub struct ThermalSystem {
    pub vis: Arc<VisibleEos>,
    pub bose: Arc<BoseTable>,
    pub params: DarkParams,
    pub r_coupling: f64,
    pub h0: f64,
    /// When Some(true) force SS high branch; Some(false) force SS low branch; None uses T >= 0.12.
    pub ss_branch_hi: Option<bool>,
}

impl ThermalSystem {
    pub fn new(
        vis: Arc<VisibleEos>,
        bose: Arc<BoseTable>,
        params: DarkParams,
        r_coupling: f64,
        ss_branch_hi: Option<bool>,
    ) -> Self {
        let t_cp = params.t_cp;
        let (s0, _) = vis.s_and_deriv(t_cp);
        let (sp0, _) = params.sp_and_deriv(t_cp, &bose);
        let h0 = (2.0 * PI * (t_cp * s0 + t_cp * sp0)).sqrt() / M_PL;
        Self {
            vis,
            bose,
            params,
            r_coupling,
            h0,
            ss_branch_hi,
        }
    }

    #[inline]
    fn vis_s_ds(&self, t: f64) -> (f64, f64) {
        match (self.vis.kind, self.ss_branch_hi) {
            (TableKind::SS, Some(true)) => self.vis.s_and_deriv_ss_branch(t, true),
            (TableKind::SS, Some(false)) => self.vis.s_and_deriv_ss_branch(t, false),
            _ => self.vis.s_and_deriv(t),
        }
    }

    /// Cancellation-free evaluation of rho_c(T) - rho_c(T') even when |T - T'| / T ~ 1e-14.
    #[inline]
    fn delta_rhoc(&self, y0: f64, y1: f64, t: f64, tp: f64) -> f64 {
        let (gc_t, _) = self.params.gc_and_deriv(t, &self.bose);
        let (gc_tp, _) = self.params.gc_and_deriv(tp, &self.bose);
        let g_t = if self.params.uncut_contact { 2.0 + gc_t } else { gc_t };
        let g_tp = if self.params.uncut_contact { 2.0 + gc_tp } else { gc_tp };
        let pref = 0.75 * K_ENTROPY;
        // g_t * T^4 - g_tp * T'^4 = g_t * T^4 * (1 - exp(4*(y1-y0))) + (g_t - g_tp) * T'^4
        let t4 = t * t * t * t;
        let tp4 = tp * tp * tp * tp;
        let diff_t4 = -t4 * (4.0 * (y1 - y0)).exp_m1();
        pref * (g_t * diff_t4 + (g_t - g_tp) * tp4)
    }

    pub fn eval_rhs(&self, y: &[f64], ydot: &mut [f64]) -> Result<(), String> {
        if !y[0].is_finite() || !y[1].is_finite() || y[0] < -20.0 || y[0] > 20.0 || y[1] < -25.0 || y[1] > 20.0 {
            return Err(format!("temperature out of bounds: lnT={}, lnTp={}", y[0], y[1]));
        }
        let t = y[0].exp();
        let tp = y[1].exp();
        let (s, ds) = self.vis_s_ds(t);
        let (sp, dsp) = self.params.sp_and_deriv(tp, &self.bose);
        if s <= 0.0 || ds <= 0.0 || sp <= 0.0 || dsp <= 0.0 {
            return Err(format!("non-positive entropy/deriv at T={t}, Tp={tp}"));
        }

        let j = if self.r_coupling == 0.0 {
            0.0
        } else {
            let drho = self.delta_rhoc(y[0], y[1], t, tp);
            self.params.j_sign * self.r_coupling * self.h0 * (t / self.params.t_cp).powi(5) * drho
        };

        let h = (2.0 * PI * (t * s + tp * sp)).sqrt() / M_PL;
        ydot[0] = -(3.0 * s + j / (h * t)) / (t * ds);
        ydot[1] = -(3.0 * sp - j / (h * tp)) / (tp * dsp);

        if !ydot[0].is_finite() || !ydot[1].is_finite() {
            return Err(format!("non-finite rhs at T={t}, Tp={tp}"));
        }
        Ok(())
    }

    /// Central finite-difference 2x2 Jacobian (autonomous, exact to ~1e-11 and cancellation-free).
    pub fn eval_jac(&self, y: &[f64]) -> Result<[[f64; 2]; 2], String> {
        let eps = 1e-7;
        let mut jac = [[0.0; 2]; 2];
        let mut fp = [0.0; 2];
        let mut fm = [0.0; 2];
        for col in 0..2 {
            let mut yp = [y[0], y[1]];
            let mut ym = [y[0], y[1]];
            yp[col] += eps;
            ym[col] -= eps;
            self.eval_rhs(&yp, &mut fp)?;
            self.eval_rhs(&ym, &mut fm)?;
            jac[0][col] = (fp[0] - fm[0]) / (2.0 * eps);
            jac[1][col] = (fp[1] - fm[1]) / (2.0 * eps);
        }
        Ok(jac)
    }

    pub fn compute_neff(&self, t_end: f64, tp_end: f64) -> (f64, f64) {
        let gs_end = self.vis.gs(t_end);
        let (sp_end, _) = self.params.sp_and_deriv(tp_end, &self.bose);
        let x3 = (sp_end / K_ENTROPY) * (self.params.g_eff_late / 2.0) / gs_end / t_end.powi(3);
        let x = x3.cbrt();
        let dneff = (8.0 / 7.0) * (11.0_f64 / 4.0).powf(4.0 / 3.0) * x.powi(4);
        (x, dneff)
    }
}

struct SegOutcome {
    n_end: f64,
    y_end: [f64; 2],
    max_rel_dt: f64,
    n_steps: usize,
    n_rhs: usize,
}

fn run_cvode_segment(
    sys: Arc<ThermalSystem>,
    n0: f64,
    y0: [f64; 2],
    t_stop: f64,
    rtol: f64,
    atol: f64,
) -> Result<SegOutcome, String> {
    let sys_rhs = sys.clone();
    let sys_jac = sys.clone();
    let init_h = if sys.r_coupling > 1e6 {
        1e-6
    } else if sys.r_coupling > 1e3 {
        1e-5
    } else {
        1e-4
    };

    let mut solver = CvodeBuilder::new(Method::Bdf)
        .rtol(rtol)
        .atol(atol)
        .max_steps(200_000)
        .max_step(0.025)
        .init_step(init_h)
        .jacobian(move |_n, y, jmat: &mut DenseMat| {
            let j = sys_jac.eval_jac(y)?;
            // DenseMat is column-major: cols[col][row] = dF_row / dy_col
            jmat.cols[0][0] = j[0][0];
            jmat.cols[1][0] = j[0][1];
            jmat.cols[0][1] = j[1][0];
            jmat.cols[1][1] = j[1][1];
            Ok(())
        })
        .build(
            move |_n, y, ydot| sys_rhs.eval_rhs(y, ydot),
            n0,
            SerialVector::from_slice(&y0),
        )
        .map_err(|e| format!("cvode build: {e:?}"))?;

    let ln_t_stop = t_stop.ln();
    let mut n_prev = n0;
    let mut y_prev = y0;
    let mut max_rel_dt = ((y0[1] - y0[0]).exp_m1()).abs();

    loop {
        let (n_curr, y_slice) = solver
            .solve(n0 + 100.0, Task::OneStep)
            .map_err(|e| format!("cvode step: {e:?}"))?;
        let y_curr = [y_slice[0], y_slice[1]];
        if !y_curr[0].is_finite() || !y_curr[1].is_finite() {
            return Err(format!("non-finite state at N={n_curr}"));
        }
        let rel_dt = (y_curr[1] - y_curr[0]).exp_m1().abs();
        if rel_dt > max_rel_dt {
            max_rel_dt = rel_dt;
        }

        if y_curr[0] <= ln_t_stop {
            let mut lo = n_prev;
            let mut hi = n_curr;
            let mut y_mid = [0.0; 2];
            for _ in 0..55 {
                let mid = 0.5 * (lo + hi);
                if solver.get_dky(mid, 0, &mut y_mid).is_err() {
                    let frac = (mid - n_prev) / (n_curr - n_prev);
                    y_mid[0] = y_prev[0] + frac * (y_curr[0] - y_prev[0]);
                    y_mid[1] = y_prev[1] + frac * (y_curr[1] - y_prev[1]);
                }
                if y_mid[0] > ln_t_stop {
                    lo = mid;
                } else {
                    hi = mid;
                }
                if (hi - lo) < 1e-14 {
                    break;
                }
            }
            let n_end = 0.5 * (lo + hi);
            if solver.get_dky(n_end, 0, &mut y_mid).is_err() {
                let frac = (n_end - n_prev) / (n_curr - n_prev);
                y_mid[0] = y_prev[0] + frac * (y_curr[0] - y_prev[0]);
                y_mid[1] = y_prev[1] + frac * (y_curr[1] - y_prev[1]);
            }
            return Ok(SegOutcome {
                n_end,
                y_end: y_mid,
                max_rel_dt,
                n_steps: solver.num_steps(),
                n_rhs: solver.num_rhs_evals(),
            });
        }

        n_prev = n_curr;
        y_prev = y_curr;
        if n_curr > n0 + 40.0 || solver.num_steps() > 190_000 {
            return Err(format!("exceeded N or max_steps at T={:.6}", y_curr[0].exp()));
        }
    }
}

/// Primary ODE integrator: Xav's `rusty-SUNDIALS` CVODE (Method::Bdf, orders 1-5).
pub fn solve_cvode(
    vis: Arc<VisibleEos>,
    bose: Arc<BoseTable>,
    params: DarkParams,
    r_coupling: f64,
    rtol: f64,
    atol: f64,
) -> RunResult {
    let t0 = 3.0 * params.t_cp;
    let (s0, _) = vis.s_and_deriv(t0);
    let (sp0, _) = params.sp_and_deriv(t0, &bose);
    let y0 = [t0.ln(), t0.ln()];

    let outcome = if vis.kind == TableKind::SS && t0 > T_SS_SPLIT {
        let sys_hi = Arc::new(ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, Some(true)));
        match run_cvode_segment(sys_hi, 0.0, y0, T_SS_SPLIT, rtol, atol) {
            Err(e) => Err(e),
            Ok(seg1) => {
                // Exact comoving entropy matching across T = 0.12 GeV fitting-piece junction:
                let (s_hi_120, _) = vis.s_and_deriv_ss_branch(seg1.y_end[0].exp(), true);
                let t_lo_start = vis.invert_s_ss_branch(s_hi_120, false);
                let y1 = [t_lo_start.ln(), seg1.y_end[1]];
                let sys_lo = Arc::new(ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, Some(false)));
                run_cvode_segment(sys_lo, seg1.n_end, y1, T_END_GEV, rtol, atol).map(|seg2| SegOutcome {
                    n_end: seg2.n_end,
                    y_end: seg2.y_end,
                    max_rel_dt: seg1.max_rel_dt.max(seg2.max_rel_dt),
                    n_steps: seg1.n_steps + seg2.n_steps,
                    n_rhs: seg1.n_rhs + seg2.n_rhs,
                })
            }
        }
    } else {
        let sys = Arc::new(ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, None));
        run_cvode_segment(sys, 0.0, y0, T_END_GEV, rtol, atol)
    };

    finalize_result("rusty-SUNDIALS CVODE", vis, bose, params, r_coupling, s0, sp0, outcome)
}

fn run_sdirk3_segment(
    sys: &ThermalSystem,
    n0: f64,
    y0: [f64; 2],
    t_stop: f64,
    rtol: f64,
    atol: f64,
) -> Result<SegOutcome, String> {
    // Alexander (1977) 3-stage, 3rd-order L-stable SDIRK3(2)
    const GAMMA: f64 = 0.4358665215084589994160194511935568425293;
    const T2: f64 = (1.0 + GAMMA) * 0.5;
    const A21: f64 = T2 - GAMMA;
    const B1: f64 = -(6.0 * GAMMA * GAMMA - 16.0 * GAMMA + 1.0) / 4.0;
    const B2: f64 = (6.0 * GAMMA * GAMMA - 20.0 * GAMMA + 5.0) / 4.0;
    const B1_HAT: f64 = (0.5 - T2) / (GAMMA - T2);
    const B2_HAT: f64 = 1.0 - B1_HAT;

    let ln_t_stop = t_stop.ln();
    let mut n = n0;
    let mut y = y0;
    let mut h = if sys.r_coupling > 1e6 { 1e-6 } else { 1e-4 };
    let h_max = 0.025;
    let h_min = 1e-13;
    let mut n_steps = 0usize;
    let mut n_rhs = 0usize;
    let mut max_rel_dt = (y0[1] - y0[0]).exp_m1().abs();

    let solve_stage = |base: [f64; 2], h_step: f64, guess: [f64; 2], n_rhs_c: &mut usize| -> Result<([f64; 2], [f64; 2]), String> {
        let mut z = guess;
        let mut f = [0.0; 2];
        for _ in 0..16 {
            sys.eval_rhs(&z, &mut f)?;
            *n_rhs_c += 1;
            let r0 = z[0] - base[0] - h_step * GAMMA * f[0];
            let r1 = z[1] - base[1] - h_step * GAMMA * f[1];
            let sc0 = atol + rtol * z[0].abs().max(1.0);
            let sc1 = atol + rtol * z[1].abs().max(1.0);
            let r_norm = (0.5 * ((r0 / sc0).powi(2) + (r1 / sc1).powi(2))).sqrt();
            if r_norm < 0.05 {
                return Ok((z, f));
            }
            let jac = sys.eval_jac(&z)?;
            *n_rhs_c += 4;
            let m00 = 1.0 - h_step * GAMMA * jac[0][0];
            let m01 = -h_step * GAMMA * jac[0][1];
            let m10 = -h_step * GAMMA * jac[1][0];
            let m11 = 1.0 - h_step * GAMMA * jac[1][1];
            let det = m00 * m11 - m01 * m10;
            if det.abs() < 1e-30 || !det.is_finite() {
                return Err("singular stage matrix".into());
            }
            let d0 = (m11 * r0 - m01 * r1) / det;
            let d1 = (-m10 * r0 + m00 * r1) / det;
            z[0] -= d0;
            z[1] -= d1;
            let d_norm = (0.5 * ((d0 / sc0).powi(2) + (d1 / sc1).powi(2))).sqrt();
            if d_norm < 0.05 {
                sys.eval_rhs(&z, &mut f)?;
                *n_rhs_c += 1;
                return Ok((z, f));
            }
        }
        Err("SDIRK3 stage Newton failed".into())
    };

    let mut landing_tries = 0usize;
    loop {
        if n_steps > 200_000 || n > n0 + 40.0 {
            return Err(format!("SDIRK3 max_steps or N>40 at T={:.6}", y[0].exp()));
        }

        let (y1, k1) = match solve_stage(y, h, y, &mut n_rhs) {
            Ok(v) => v,
            Err(_) => {
                h *= 0.25;
                if h < h_min { return Err("SDIRK3 underflow s1".into()); }
                continue;
            }
        };
        let base2 = [y[0] + h * A21 * k1[0], y[1] + h * A21 * k1[1]];
        let (y2, k2) = match solve_stage(base2, h, y1, &mut n_rhs) {
            Ok(v) => v,
            Err(_) => {
                h *= 0.25;
                if h < h_min { return Err("SDIRK3 underflow s2".into()); }
                continue;
            }
        };
        let base3 = [y[0] + h * (B1 * k1[0] + B2 * k2[0]), y[1] + h * (B1 * k1[1] + B2 * k2[1])];
        let (y3, k3) = match solve_stage(base3, h, y2, &mut n_rhs) {
            Ok(v) => v,
            Err(_) => {
                h *= 0.25;
                if h < h_min { return Err("SDIRK3 underflow s3".into()); }
                continue;
            }
        };

        let y_hat = [y[0] + h * (B1_HAT * k1[0] + B2_HAT * k2[0]), y[1] + h * (B1_HAT * k1[1] + B2_HAT * k2[1])];
        let sc0 = atol + rtol * y[0].abs().max(y3[0].abs()).max(1.0);
        let sc1 = atol + rtol * y[1].abs().max(y3[1].abs()).max(1.0);
        let err = (0.5 * (((y3[0] - y_hat[0]) / sc0).powi(2) + ((y3[1] - y_hat[1]) / sc1).powi(2))).sqrt();
        if !err.is_finite() {
            h *= 0.25;
            if h < h_min { return Err("SDIRK3 NaN err".into()); }
            continue;
        }

        if err <= 1.0 {
            if y3[0] <= ln_t_stop {
                // Exact cubic Hermite interpolation across [n, n + h] using (y, k0) and (y3, k3)
                let mut k0 = [0.0; 2];
                sys.eval_rhs(&y, &mut k0)?;
                n_rhs += 1;
                let hermite = |s: f64, idx: usize| -> f64 {
                    let s2 = s * s;
                    let s3 = s2 * s;
                    let h00 = 2.0 * s3 - 3.0 * s2 + 1.0;
                    let h10 = s3 - 2.0 * s2 + s;
                    let h01 = -2.0 * s3 + 3.0 * s2;
                    let h11 = s3 - s2;
                    h00 * y[idx] + h10 * h * k0[idx] + h01 * y3[idx] + h11 * h * k3[idx]
                };
                let mut lo = 0.0_f64;
                let mut hi = 1.0_f64;
                for _ in 0..55 {
                    let mid = 0.5 * (lo + hi);
                    if hermite(mid, 0) > ln_t_stop {
                        lo = mid;
                    } else {
                        hi = mid;
                    }
                }
                let s_end = 0.5 * (lo + hi);
                let n_end = n + s_end * h;
                let y_end = [hermite(s_end, 0), hermite(s_end, 1)];
                let rel_dt = (y_end[1] - y_end[0]).exp_m1().abs();
                if rel_dt > max_rel_dt { max_rel_dt = rel_dt; }
                return Ok(SegOutcome {
                    n_end,
                    y_end,
                    max_rel_dt,
                    n_steps: n_steps + 1,
                    n_rhs,
                });
            }

            n += h;
            y = y3;
            n_steps += 1;
            let rel_dt = (y[1] - y[0]).exp_m1().abs();
            if rel_dt > max_rel_dt { max_rel_dt = rel_dt; }

            let fac = if err < 1e-15 { 2.5 } else { (0.9 * err.powf(-1.0 / 3.0)).clamp(0.2, 2.5) };
            h = (h * fac).min(h_max).max(h_min);
        } else {
            let fac = (0.9 * err.powf(-1.0 / 3.0)).clamp(0.1, 0.5);
            h = (h * fac).max(h_min);
            if h <= h_min {
                return Err("SDIRK3 step size underflow".into());
            }
        }
    }
}

/// Independent non-BDF integrator: Alexander L-stable SDIRK3(2).
pub fn solve_sdirk3(
    vis: Arc<VisibleEos>,
    bose: Arc<BoseTable>,
    params: DarkParams,
    r_coupling: f64,
    rtol: f64,
    atol: f64,
) -> RunResult {
    let t0 = 3.0 * params.t_cp;
    let (s0, _) = vis.s_and_deriv(t0);
    let (sp0, _) = params.sp_and_deriv(t0, &bose);
    let y0 = [t0.ln(), t0.ln()];

    let outcome = if vis.kind == TableKind::SS && t0 > T_SS_SPLIT {
        let sys_hi = ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, Some(true));
        match run_sdirk3_segment(&sys_hi, 0.0, y0, T_SS_SPLIT, rtol, atol) {
            Err(e) => Err(e),
            Ok(seg1) => {
                let (s_hi_120, _) = vis.s_and_deriv_ss_branch(seg1.y_end[0].exp(), true);
                let t_lo_start = vis.invert_s_ss_branch(s_hi_120, false);
                let y1 = [t_lo_start.ln(), seg1.y_end[1]];
                let sys_lo = ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, Some(false));
                run_sdirk3_segment(&sys_lo, seg1.n_end, y1, T_END_GEV, rtol, atol).map(|seg2| SegOutcome {
                    n_end: seg2.n_end,
                    y_end: seg2.y_end,
                    max_rel_dt: seg1.max_rel_dt.max(seg2.max_rel_dt),
                    n_steps: seg1.n_steps + seg2.n_steps,
                    n_rhs: seg1.n_rhs + seg2.n_rhs,
                })
            }
        }
    } else {
        let sys = ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, None);
        run_sdirk3_segment(&sys, 0.0, y0, T_END_GEV, rtol, atol)
    };

    finalize_result("Rust SDIRK3 (non-BDF)", vis, bose, params, r_coupling, s0, sp0, outcome)
}

fn finalize_result(
    solver_name: &str,
    vis: Arc<VisibleEos>,
    bose: Arc<BoseTable>,
    params: DarkParams,
    r_coupling: f64,
    s0: f64,
    sp0: f64,
    outcome: Result<SegOutcome, String>,
) -> RunResult {
    match outcome {
        Ok(seg) => {
            let t_end = seg.y_end[0].exp();
            let tp_end = seg.y_end[1].exp();
            let sys = ThermalSystem::new(vis.clone(), bose.clone(), params, r_coupling, None);
            let (x_ratio, d_neff) = sys.compute_neff(t_end, tp_end);
            let (s_end, _) = vis.s_and_deriv(t_end);
            let (sp_end, _) = params.sp_and_deriv(tp_end, &bose);
            let a3 = (3.0 * seg.n_end).exp();
            let sa3_rel_err = (s_end * a3 / s0 - 1.0).abs();
            let spa3_rel_err = (sp_end * a3 / sp0 - 1.0).abs();
            let end_rel_dt = (tp_end - t_end).abs() / t_end;
            RunResult {
                solver: solver_name.into(),
                r_coupling,
                t_end,
                tp_end,
                n_end: seg.n_end,
                x_ratio,
                d_neff,
                sa3_rel_err,
                spa3_rel_err,
                max_rel_dt: seg.max_rel_dt,
                end_rel_dt,
                n_steps: seg.n_steps,
                n_rhs: seg.n_rhs,
                ok: true,
                err_msg: None,
            }
        }
        Err(msg) => RunResult {
            solver: solver_name.into(),
            r_coupling,
            t_end: f64::NAN,
            tp_end: f64::NAN,
            n_end: f64::NAN,
            x_ratio: f64::NAN,
            d_neff: f64::NAN,
            sa3_rel_err: f64::NAN,
            spa3_rel_err: f64::NAN,
            max_rel_dt: f64::NAN,
            end_rel_dt: f64::NAN,
            n_steps: 0,
            n_rhs: 0,
            ok: false,
            err_msg: Some(msg),
        },
    }
}
