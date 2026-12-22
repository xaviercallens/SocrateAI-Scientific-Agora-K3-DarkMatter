mod eos;
mod integrator;
mod phase_b;

use std::collections::BTreeMap;
use std::fs;
use std::path::Path;
use std::sync::Arc;
use std::time::Instant;

use rayon::prelude::*;
use serde::Serialize;

use crate::eos::{BoseTable, DarkParams, SwitchMode, T_C_VIS, VisibleEos};
use crate::integrator::{RunResult, solve_cvode, solve_sdirk3};
use crate::phase_b::{
    B1Result, B2Result, B3Result, LzTable, M_XE_GEV, compute_m1, run_b1, run_b2, run_b3, run_b5,
    solve_m_dd,
};

#[derive(Clone, Debug, Serialize)]
pub struct CurveResult {
    pub key: String,
    pub block: String,
    pub table: String,
    pub m_r: f64,
    pub r: f64,
    pub eta: Option<f64>,
    pub t_cp_gev: f64,
    pub gs_tcp: f64,
    pub floor_440: f64,
    pub lr_grid: Vec<f64>,
    pub dneff_cvode: Vec<f64>,
    pub dneff_sdirk3: Vec<f64>,
    pub max_solver_rel_diff_pct: f64,
    pub grid_min_dneff: f64,
    pub grid_min_lr: f64,
    pub refined_min_dneff: f64,
    pub refined_min_lr: f64,
    pub floor_respected_all: bool,
    pub min_over_floor: f64,
    pub interval_014_lr: Option<[f64; 2]>,
    pub interval_014_r: Option<[f64; 2]>,
    pub interval_0107_lr: Option<[f64; 2]>,
    pub interval_0107_r: Option<[f64; 2]>,
    pub interval_0107_grid_lr: Option<[f64; 2]>,
}

#[derive(Clone, Debug, Serialize)]
pub struct EtaMaxEntry {
    pub table: String,
    pub m_r: f64,
    pub r0: f64,
    pub eta_max_interp_lin_eta_ln_d: f64,
    pub eta_max_interp_ln_eta_ln_d: f64,
    pub eta_max_exact_bisection: f64,
    pub bracket_etas: [f64; 2],
    pub bracket_mins: [f64; 2],
}

#[derive(Clone, Debug, Serialize)]
pub struct ControlsReport {
    pub c1_r0_entropy_sigma_b: [f64; 2],
    pub c1_r0_entropy_sigma_ss: [f64; 2],
    pub c1_r0_entropy_logt_b: [f64; 2],
    pub c1_r0_entropy_logt_ss: [f64; 2],
    pub c1_pass: bool,
    pub c2_uncut_r1e9_cvode_b: RunResult,
    pub c2_uncut_r1e9_sdirk3_b: RunResult,
    pub c2_uncut_r1e9_cvode_ss: RunResult,
    pub c2_pass: bool,
    pub c3_min_ratio_dneff_over_floor: f64,
    pub c3_worst_case: String,
    pub c3_all_50_curves_pass: bool,
    pub c4_cvode_tol_max_rel_diff_pct: f64,
    pub c4_sdirk3_tol_max_rel_diff_pct: f64,
    pub c4_cvode_vs_sdirk3_all_grid_max_rel_diff_pct: f64,
    pub c4_pass: bool,
    pub c5_b_vs_ss_max_rel_diff_over_b_pct: f64,
    pub c5_b_vs_ss_max_rel_diff_over_ss_pct: f64,
    pub c5_t_at_max_gev: f64,
    pub c5_pass: bool,
}

#[derive(Clone, Debug, Serialize)]
pub struct MutantsReport {
    pub m1_inverted_j_r1e2_cvode: RunResult,
    pub m1_inverted_j_r1e3_cvode: RunResult,
    pub m1_inverted_j_r1e3_sdirk3: RunResult,
    pub m1_baseline_r1e3_cvode: RunResult,
    pub m2_w_always_one_min_dneff: f64,
    pub m2_w_always_one_at_lr3: f64,
    pub m2_baseline_min_dneff: f64,
    pub m3_geff_1075_dneff: f64,
    pub m3_baseline_391_dneff: f64,
    pub m3_ratio: f64,
    pub m3_expected_ratio: f64,
    pub m4_tanh_r1e10_cvode_loose: RunResult,
    pub m4_tanh_r1e10_cvode_tight: RunResult,
    pub m4_tanh_r1e10_sdirk3_loose: RunResult,
    pub m4_tanh_r1e10_sdirk3_tight: RunResult,
    pub m4_smoothstep_r1e10_cvode_tight: RunResult,
}

#[derive(Clone, Debug, Serialize)]
pub struct B4WindowRow {
    pub table: String,
    pub m_r: f64,
    pub eta: f64,
    pub r: f64,
    pub t_cp_gev: f64,
    pub m_bp_gev: f64,
    pub min_dneff: f64,
    pub thermal_passes_0107: bool,
    pub lr_low_0107: Option<f64>,
    pub lr_high_0107: Option<f64>,
    pub m1_ode_h0_gev: f64,
    pub m1_gc37_h0_gev: f64,
    pub m_max_c1_gev: Option<f64>,
    pub m_max_c_scat_gev: Option<f64>,
    pub m_max_c2_gev: Option<f64>,
    pub m_max_c1_gc37h0_gev: Option<f64>,
    pub m_max_c2_gc37h0_gev: Option<f64>,
    pub sigma_lz_obs_cm2: f64,
    pub sigma_lz_med_cm2: f64,
    pub m_dd_obs_full_ed2_gev: f64,
    pub m_dd_obs_full_kin_gev: f64,
    pub m_dd_obs_ll_gev: f64,
    pub m_dd_med_full_ed2_gev: f64,
    pub ratio_c1_obs_full: Option<f64>,
    pub ratio_c_scat_obs_full: Option<f64>,
    pub ratio_c2_obs_full: Option<f64>,
    pub ratio_c1_obs_ll: Option<f64>,
    pub ratio_c2_obs_ll: Option<f64>,
    pub ratio_c1_med_full: Option<f64>,
    pub ratio_c2_med_full: Option<f64>,
    pub window_c1_obs_full: String,
    pub window_c2_obs_full: String,
    pub window_c1_obs_ll: String,
    pub window_c2_obs_ll: String,
}

#[derive(Clone, Debug, Serialize)]
pub struct V2Numbers {
    pub metadata: BTreeMap<String, String>,
    pub bose_checks: BTreeMap<String, f64>,
    pub phase_a_curves: Vec<CurveResult>,
    pub phase_a_eta_max_0107: Vec<EtaMaxEntry>,
    pub controls: ControlsReport,
    pub mutants: MutantsReport,
    pub phase_b1: B1Result,
    pub phase_b2: B2Result,
    pub phase_b3: B3Result,
    pub phase_b4: Vec<B4WindowRow>,
    pub phase_b5: crate::phase_b::B5Result,
}

fn find_threshold_interval_grid(lr: &[f64], dn: &[f64], thresh: f64) -> Option<[f64; 2]> {
    let mut below_indices = Vec::new();
    for (i, &v) in dn.iter().enumerate() {
        if v < thresh {
            below_indices.push(i);
        }
    }
    if below_indices.is_empty() {
        return None;
    }
    let i_first = below_indices[0];
    let i_last = *below_indices.last().unwrap();

    let lr_lo = if i_first == 0 {
        lr[0]
    } else {
        // Linear interpolation in ln(dneff) vs lr
        let y0 = dn[i_first - 1].ln();
        let y1 = dn[i_first].ln();
        let yt = thresh.ln();
        let frac = (yt - y0) / (y1 - y0);
        lr[i_first - 1] + frac * (lr[i_first] - lr[i_first - 1])
    };

    let lr_hi = if i_last == lr.len() - 1 {
        lr[lr.len() - 1]
    } else {
        let y0 = dn[i_last].ln();
        let y1 = dn[i_last + 1].ln();
        let yt = thresh.ln();
        let frac = (yt - y0) / (y1 - y0);
        lr[i_last] + frac * (lr[i_last + 1] - lr[i_last])
    };
    Some([lr_lo, lr_hi])
}

/// Refine minimum of dneff(lr) using golden-section search around the grid minimum,
/// and exact root bisection for dneff(lr) = thresh.
fn refine_min_and_roots(
    vis: Arc<VisibleEos>,
    bose: Arc<BoseTable>,
    params: DarkParams,
    lr_grid: &[f64],
    dn_grid: &[f64],
    rtol: f64,
    atol: f64,
) -> (f64, f64, Option<[f64; 2]>, Option<[f64; 2]>) {
    let eval = |lr: f64| -> f64 {
        solve_cvode(vis.clone(), bose.clone(), params, 10.0_f64.powf(lr), rtol, atol).d_neff
    };

    // Grid minimum index
    let mut i_min = 0;
    for i in 1..dn_grid.len() {
        if dn_grid[i] < dn_grid[i_min] {
            i_min = i;
        }
    }
    let mut a = if i_min > 0 { lr_grid[i_min - 1] } else { lr_grid[0] };
    let mut b = if i_min + 1 < lr_grid.len() {
        lr_grid[i_min + 1]
    } else {
        *lr_grid.last().unwrap()
    };
    let phi = 0.5 * (5.0_f64.sqrt() - 1.0);
    let mut c = b - phi * (b - a);
    let mut d = a + phi * (b - a);
    let mut fc = eval(c);
    let mut fd = eval(d);
    for _ in 0..22 {
        if fc < fd {
            b = d;
            d = c;
            fd = fc;
            c = b - phi * (b - a);
            fc = eval(c);
        } else {
            a = c;
            c = d;
            fc = fd;
            d = a + phi * (b - a);
            fd = eval(d);
        }
    }
    let min_lr = 0.5 * (a + b);
    let min_val = eval(min_lr).min(dn_grid[i_min]);

    let find_exact_interval = |thresh: f64| -> Option<[f64; 2]> {
        if min_val >= thresh {
            return None;
        }
        // Left root between lr_grid[0] and min_lr
        let left = if dn_grid[0] <= thresh {
            lr_grid[0]
        } else {
            // Find bracket
            let mut lo = lr_grid[0];
            let mut hi = min_lr;
            for i in 0..lr_grid.len() {
                if lr_grid[i] < min_lr && dn_grid[i] > thresh {
                    lo = lr_grid[i];
                } else if lr_grid[i] <= min_lr && dn_grid[i] <= thresh {
                    hi = lr_grid[i];
                    break;
                }
            }
            for _ in 0..26 {
                let mid = 0.5 * (lo + hi);
                if eval(mid) > thresh {
                    lo = mid;
                } else {
                    hi = mid;
                }
            }
            0.5 * (lo + hi)
        };
        // Right root between min_lr and lr_grid.last()
        let right = if *dn_grid.last().unwrap() <= thresh {
            *lr_grid.last().unwrap()
        } else {
            let mut lo = min_lr;
            let mut hi = *lr_grid.last().unwrap();
            for i in (0..lr_grid.len()).rev() {
                if lr_grid[i] > min_lr && dn_grid[i] > thresh {
                    hi = lr_grid[i];
                } else if lr_grid[i] >= min_lr && dn_grid[i] <= thresh {
                    lo = lr_grid[i];
                    break;
                }
            }
            for _ in 0..26 {
                let mid = 0.5 * (lo + hi);
                if eval(mid) <= thresh {
                    lo = mid;
                } else {
                    hi = mid;
                }
            }
            0.5 * (lo + hi)
        };
        Some([left, right])
    };

    let int_014 = find_exact_interval(0.14);
    let int_0107 = find_exact_interval(0.107);
    (min_lr, min_val, int_014, int_0107)
}

fn compute_curve(
    key: String,
    block: String,
    vis: Arc<VisibleEos>,
    bose: Arc<BoseTable>,
    m_r: f64,
    r: f64,
    eta: Option<f64>,
    lr_grid: &[f64],
) -> CurveResult {
    let params = DarkParams::standard(m_r, r);
    let t_cp = params.t_cp;
    let gs_tcp = vis.gs(t_cp);
    let floor_440 = 4.40 * (3.91 / gs_tcp).powf(4.0 / 3.0);

    let rtol = 1e-8;
    let atol = 1e-11;

    let mut dneff_cvode = Vec::with_capacity(lr_grid.len());
    let mut dneff_sdirk3 = Vec::with_capacity(lr_grid.len());
    let mut max_solver_rel_diff_pct = 0.0_f64;

    for &lr in lr_grid {
        let rv = 10.0_f64.powf(lr);
        let rc = solve_cvode(vis.clone(), bose.clone(), params, rv, rtol, atol);
        let rs = solve_sdirk3(vis.clone(), bose.clone(), params, rv, 1e-7, 1e-10);
        assert!(rc.ok, "CVODE failed on {key} lr={lr}: {:?}", rc.err_msg);
        assert!(rs.ok, "SDIRK3 failed on {key} lr={lr}: {:?}", rs.err_msg);
        let rel = (rc.d_neff - rs.d_neff).abs() / rc.d_neff * 100.0;
        if rel > max_solver_rel_diff_pct {
            max_solver_rel_diff_pct = rel;
        }
        dneff_cvode.push(rc.d_neff);
        dneff_sdirk3.push(rs.d_neff);
    }

    let mut i_min = 0;
    for i in 1..dneff_cvode.len() {
        if dneff_cvode[i] < dneff_cvode[i_min] {
            i_min = i;
        }
    }
    let grid_min_dneff = dneff_cvode[i_min];
    let grid_min_lr = lr_grid[i_min];

    let (refined_min_lr, refined_min_dneff, int_014_lr, int_0107_lr) =
        refine_min_and_roots(vis.clone(), bose.clone(), params, lr_grid, &dneff_cvode, rtol, atol);

    let int_0107_grid_lr = find_threshold_interval_grid(lr_grid, &dneff_cvode, 0.107);
    let min_over_floor = refined_min_dneff / floor_440;
    let floor_respected_all = dneff_cvode.iter().all(|&v| v >= floor_440) && refined_min_dneff >= floor_440;

    CurveResult {
        key,
        block,
        table: vis.kind.name().into(),
        m_r,
        r,
        eta,
        t_cp_gev: t_cp,
        gs_tcp,
        floor_440,
        lr_grid: lr_grid.to_vec(),
        dneff_cvode,
        dneff_sdirk3,
        max_solver_rel_diff_pct,
        grid_min_dneff,
        grid_min_lr,
        refined_min_dneff,
        refined_min_lr,
        floor_respected_all,
        min_over_floor,
        interval_014_lr: int_014_lr,
        interval_014_r: int_014_lr.map(|[a, b]| [10.0_f64.powf(a), 10.0_f64.powf(b)]),
        interval_0107_lr: int_0107_lr,
        interval_0107_r: int_0107_lr.map(|[a, b]| [10.0_f64.powf(a), 10.0_f64.powf(b)]),
        interval_0107_grid_lr: int_0107_grid_lr,
    }
}

fn main() {
    let t_start = Instant::now();
    let base = Path::new("/home/antigravity/miroir_v2/aveugle");
    let vis_b = Arc::new(VisibleEos::load_borsanyi(&base.join("Borsanyi2016_tableS2.txt")));
    let vis_ss = Arc::new(VisibleEos::load_ss(&base.join("SS2018_table1.txt")));
    let bose = Arc::new(BoseTable::build());

    // Sanity check Bose table
    let mut bose_checks = BTreeMap::new();
    for x in [0.0, 0.5, 1.0, 2.0, 3.0, 6.0, 10.0] {
        let (v, _) = bose.eval_val_deriv(x);
        bose_checks.insert(format!("f({x})"), v);
    }

    // Standard grid: log10 R from 0.5 to 6.0 in steps of 0.25 (23 points)
    let lr_grid: Vec<f64> = (0..=22).map(|k| 0.5 + 0.25 * (k as f64)).collect();

    // Build all 50 Phase A cases (25 physical cases x 2 tables)
    struct Spec {
        key: String,
        block: String,
        table: &'static str,
        m_r: f64,
        r: f64,
        eta: Option<f64>,
    }
    let mut specs = Vec::new();
    let a1_pairs = [(2.0, 5.24), (3.0, 4.62), (4.0, 4.14), (5.0, 3.75), (6.0, 3.42)];
    let a2_mrs = [3.0, 6.0, 10.0];
    let a3_r0 = [(4.0, 4.14), (5.0, 3.75), (6.0, 3.42)];
    let a3_etas = [0.8, 0.6, 0.5, 0.4, 0.3];
    let a4_rs = [5.36, 10.0];

    for tbl in ["B", "SS"] {
        for &(m_r, r) in &a1_pairs {
            specs.push(Spec {
                key: format!("{tbl}_coh{}", m_r as i32),
                block: "A1".into(),
                table: tbl,
                m_r,
                r,
                eta: Some(1.0),
            });
        }
        for &m_r in &a2_mrs {
            specs.push(Spec {
                key: format!("{tbl}_m{}", m_r as i32),
                block: "A2".into(),
                table: tbl,
                m_r,
                r: 5.36,
                eta: None,
            });
        }
        for &(m_r, r0) in &a3_r0 {
            for &eta in &a3_etas {
                specs.push(Spec {
                    key: format!("{tbl}_m{}_e{eta}", m_r as i32),
                    block: "A3".into(),
                    table: tbl,
                    m_r,
                    r: r0 / eta,
                    eta: Some(eta),
                });
            }
        }
        for &r in &a4_rs {
            specs.push(Spec {
                key: format!("{tbl}_fail_m0.5_r{r}"),
                block: "A4".into(),
                table: tbl,
                m_r: 0.5,
                r,
                eta: None,
            });
        }
    }

    println!("Running {} Phase A curves (x23 grid points x2 solvers = {} ODE runs)...", specs.len(), specs.len() * 46);
    let curves: Vec<CurveResult> = specs
        .par_iter()
        .map(|s| {
            let vis = if s.table == "B" { vis_b.clone() } else { vis_ss.clone() };
            compute_curve(s.key.clone(), s.block.clone(), vis, bose.clone(), s.m_r, s.r, s.eta, &lr_grid)
        })
        .collect();

    println!("Phase A curves done in {:.2}s", t_start.elapsed().as_secs_f64());

    // Compute max eta reaching 0.107 for A3 (m_r = 4, 5, 6; B and SS)
    let mut eta_max_entries = Vec::new();
    for tbl in ["B", "SS"] {
        let vis = if tbl == "B" { vis_b.clone() } else { vis_ss.clone() };
        for &(m_r, r0) in &a3_r0 {
            // Collect (eta, min_dneff) from A1 (eta=1.0) and A3 (0.8, 0.6, 0.5, 0.4, 0.3)
            let mut pts = Vec::new();
            for &eta in &[1.0_f64, 0.8, 0.6, 0.5, 0.4, 0.3] {
                let key = if (eta - 1.0).abs() < 1e-9 {
                    format!("{tbl}_coh{}", m_r as i32)
                } else {
                    format!("{tbl}_m{}_e{eta}", m_r as i32)
                };
                let c = curves.iter().find(|c| c.key == key).unwrap();
                pts.push((eta, c.refined_min_dneff));
            }
            // Find pair bracketing 0.107 (dneff decreases as eta decreases)
            let mut brk_idx = 0;
            for i in 0..(pts.len() - 1) {
                if pts[i].1 >= 0.107 && pts[i + 1].1 <= 0.107 {
                    brk_idx = i;
                    break;
                }
            }
            let (e_hi, d_hi) = pts[brk_idx];
            let (e_lo, d_lo) = pts[brk_idx + 1];
            let frac = (0.107_f64.ln() - d_hi.ln()) / (d_lo.ln() - d_hi.ln());
            let eta_lin_ln_d = e_hi + frac * (e_lo - e_hi);
            let eta_ln_ln_d = (e_hi.ln() + frac * (e_lo.ln() - e_hi.ln())).exp();

            // Exact bisection on refined_min_dneff(eta) = 0.107
            let mut lo = e_lo;
            let mut hi = e_hi;
            for _ in 0..16 {
                let mid = 0.5 * (lo + hi);
                let params = DarkParams::standard(m_r, r0 / mid);
                let dn_coarse: Vec<f64> = lr_grid
                    .iter()
                    .map(|&lr| solve_cvode(vis.clone(), bose.clone(), params, 10.0_f64.powf(lr), 1e-8, 1e-11).d_neff)
                    .collect();
                let (_, min_mid, _, _) = refine_min_and_roots(vis.clone(), bose.clone(), params, &lr_grid, &dn_coarse, 1e-8, 1e-11);
                if min_mid < 0.107 {
                    lo = mid;
                } else {
                    hi = mid;
                }
            }
            let eta_exact = 0.5 * (lo + hi);
            eta_max_entries.push(EtaMaxEntry {
                table: tbl.into(),
                m_r,
                r0,
                eta_max_interp_lin_eta_ln_d: eta_lin_ln_d,
                eta_max_interp_ln_eta_ln_d: eta_ln_ln_d,
                eta_max_exact_bisection: eta_exact,
                bracket_etas: [e_lo, e_hi],
                bracket_mins: [d_lo, d_hi],
            });
        }
    }

    // === 5 MANDATORY CONTROLS ===
    let p_ctrl = DarkParams::standard(6.0, 5.36);
    // Control 1: R=0 entropy conservation (both CVODE and SDIRK3 in genuine ln(T) coordinates!)
    let c1_cv_b = solve_cvode(vis_b.clone(), bose.clone(), p_ctrl, 0.0, 1e-8, 1e-11);
    let c1_cv_ss = solve_cvode(vis_ss.clone(), bose.clone(), p_ctrl, 0.0, 1e-8, 1e-11);
    let c1_sd_b = solve_sdirk3(vis_b.clone(), bose.clone(), p_ctrl, 0.0, 1e-7, 1e-10);
    let c1_sd_ss = solve_sdirk3(vis_ss.clone(), bose.clone(), p_ctrl, 0.0, 1e-7, 1e-10);
    let c1_pass = c1_cv_b.sa3_rel_err < 1e-4
        && c1_cv_b.spa3_rel_err < 1e-4
        && c1_cv_ss.sa3_rel_err < 1e-4
        && c1_cv_ss.spa3_rel_err < 1e-4
        && c1_sd_b.sa3_rel_err < 1e-4
        && c1_sd_b.spa3_rel_err < 1e-4
        && c1_sd_ss.sa3_rel_err < 1e-4
        && c1_sd_ss.spa3_rel_err < 1e-4;

    // Control 2: Uncut contact at R = 1e9 => T' = T
    let mut p_c2 = DarkParams::standard(6.0, 5.36);
    p_c2.uncut_contact = true;
    let c2_cv_b = solve_cvode(vis_b.clone(), bose.clone(), p_c2, 1e9, 1e-8, 1e-11);
    let c2_sd_b = solve_sdirk3(vis_b.clone(), bose.clone(), p_c2, 1e9, 1e-7, 1e-10);
    let c2_cv_ss = solve_cvode(vis_ss.clone(), bose.clone(), p_c2, 1e9, 1e-8, 1e-11);
    let c2_pass = c2_cv_b.ok && c2_cv_b.end_rel_dt < 1e-3 && c2_cv_b.max_rel_dt < 1e-3 && c2_sd_b.ok && c2_sd_b.end_rel_dt < 1e-3;

    // Control 3: Floor respected on all 50 curves
    let mut c3_min_ratio = f64::INFINITY;
    let mut c3_worst = String::new();
    let mut c3_all_pass = true;
    for c in &curves {
        if !c.floor_respected_all {
            c3_all_pass = false;
        }
        if c.min_over_floor < c3_min_ratio {
            c3_min_ratio = c.min_over_floor;
            c3_worst = c.key.clone();
        }
    }

    // Control 4: Convergence across two tolerances (CVODE & SDIRK3) + CVODE vs SDIRK3 across all 1150 grid points
    let mut c4_cv_max = 0.0_f64;
    let mut c4_sd_max = 0.0_f64;
    for &lr in &[1.0, 2.0, 3.0, 4.0, 5.0] {
        let rv = 10.0_f64.powf(lr);
        for p in [DarkParams::standard(6.0, 5.36), DarkParams::standard(6.0, 3.42 / 0.4)] {
            let a = solve_cvode(vis_b.clone(), bose.clone(), p, rv, 1e-6, 1e-9).d_neff;
            let b = solve_cvode(vis_b.clone(), bose.clone(), p, rv, 1e-9, 1e-12).d_neff;
            c4_cv_max = c4_cv_max.max((a - b).abs() / b * 100.0);

            let sa = solve_sdirk3(vis_b.clone(), bose.clone(), p, rv, 1e-5, 1e-8).d_neff;
            let sb = solve_sdirk3(vis_b.clone(), bose.clone(), p, rv, 1e-8, 1e-11).d_neff;
            c4_sd_max = c4_sd_max.max((sa - sb).abs() / sb * 100.0);
        }
    }
    let c4_cross_max = curves
        .iter()
        .map(|c| c.max_solver_rel_diff_pct)
        .fold(0.0_f64, f64::max);
    let c4_pass = c4_cv_max < 1.0 && c4_sd_max < 1.0 && c4_cross_max < 1.0;

    // Control 5: B vs SS within 5% on [0.13, 1.0] GeV
    let mut c5_max_b = 0.0_f64;
    let mut c5_max_ss = 0.0_f64;
    let mut c5_t_max = 0.13_f64;
    for k in 0..=1000 {
        let t = 0.13 * (1.0_f64 / 0.13).powf((k as f64) / 1000.0);
        let gb = vis_b.gs(t);
        let gss = vis_ss.gs(t);
        let db = (gb - gss).abs() / gb * 100.0;
        let dss = (gb - gss).abs() / gss * 100.0;
        if db > c5_max_b {
            c5_max_b = db;
            c5_t_max = t;
        }
        if dss > c5_max_ss {
            c5_max_ss = dss;
        }
    }
    let c5_pass = c5_max_b < 5.0 && c5_max_ss < 5.0;

    let controls = ControlsReport {
        c1_r0_entropy_sigma_b: [c1_cv_b.sa3_rel_err, c1_cv_b.spa3_rel_err],
        c1_r0_entropy_sigma_ss: [c1_cv_ss.sa3_rel_err, c1_cv_ss.spa3_rel_err],
        c1_r0_entropy_logt_b: [c1_sd_b.sa3_rel_err, c1_sd_b.spa3_rel_err],
        c1_r0_entropy_logt_ss: [c1_sd_ss.sa3_rel_err, c1_sd_ss.spa3_rel_err],
        c1_pass,
        c2_uncut_r1e9_cvode_b: c2_cv_b,
        c2_uncut_r1e9_sdirk3_b: c2_sd_b,
        c2_uncut_r1e9_cvode_ss: c2_cv_ss,
        c2_pass,
        c3_min_ratio_dneff_over_floor: c3_min_ratio,
        c3_worst_case: c3_worst,
        c3_all_50_curves_pass: c3_all_pass,
        c4_cvode_tol_max_rel_diff_pct: c4_cv_max,
        c4_sdirk3_tol_max_rel_diff_pct: c4_sd_max,
        c4_cvode_vs_sdirk3_all_grid_max_rel_diff_pct: c4_cross_max,
        c4_pass,
        c5_b_vs_ss_max_rel_diff_over_b_pct: c5_max_b,
        c5_b_vs_ss_max_rel_diff_over_ss_pct: c5_max_ss,
        c5_t_at_max_gev: c5_t_max,
        c5_pass,
    };

    // === 4 MUTANTS ===
    println!("Running 4 mutants...");
    let mut p_m1 = DarkParams::standard(6.0, 5.36);
    p_m1.j_sign = -1.0;
    let m1_r1e2 = solve_cvode(vis_b.clone(), bose.clone(), p_m1, 1e2, 1e-9, 1e-12);
    let m1_r1e3 = solve_cvode(vis_b.clone(), bose.clone(), p_m1, 1e3, 1e-9, 1e-12);
    let m1_r1e3_sd = solve_sdirk3(vis_b.clone(), bose.clone(), p_m1, 1e3, 1e-8, 1e-11);
    let m1_base = solve_cvode(vis_b.clone(), bose.clone(), DarkParams::standard(6.0, 5.36), 1e3, 1e-10, 1e-13);

    let mut p_m2 = DarkParams::standard(6.0, 5.36);
    p_m2.switch_mode = SwitchMode::AlwaysOne;
    let m2_vals: Vec<f64> = lr_grid
        .iter()
        .map(|&lr| solve_cvode(vis_b.clone(), bose.clone(), p_m2, 10.0_f64.powf(lr), 1e-9, 1e-12).d_neff)
        .collect();
    let m2_min = m2_vals.iter().cloned().fold(f64::INFINITY, f64::min);
    let m2_lr3 = solve_cvode(vis_b.clone(), bose.clone(), p_m2, 1e3, 1e-9, 1e-12).d_neff;
    let base_b_m6 = curves.iter().find(|c| c.key == "B_m6").unwrap();

    let mut p_m3 = DarkParams::standard(6.0, 5.36);
    p_m3.g_eff_late = 10.75;
    let m3_dn = solve_cvode(vis_b.clone(), bose.clone(), p_m3, 10.0_f64.powf(base_b_m6.refined_min_lr), 1e-10, 1e-13).d_neff;
    let m3_base = base_b_m6.refined_min_dneff;

    let mut p_m4 = DarkParams::standard(10.0, 5.36);
    p_m4.switch_mode = SwitchMode::Tanh(0.05);
    let m4_cv_loose = solve_cvode(vis_b.clone(), bose.clone(), p_m4, 1e10, 1e-6, 1e-9);
    let m4_cv_tight = solve_cvode(vis_b.clone(), bose.clone(), p_m4, 1e10, 1e-10, 1e-13);
    let m4_sd_loose = solve_sdirk3(vis_b.clone(), bose.clone(), p_m4, 1e10, 1e-6, 1e-9);
    let m4_sd_tight = solve_sdirk3(vis_b.clone(), bose.clone(), p_m4, 1e10, 1e-10, 1e-13);
    let m4_smooth_ref = solve_cvode(vis_b.clone(), bose.clone(), DarkParams::standard(10.0, 5.36), 1e10, 1e-10, 1e-13);

    let mutants = MutantsReport {
        m1_inverted_j_r1e2_cvode: m1_r1e2,
        m1_inverted_j_r1e3_cvode: m1_r1e3,
        m1_inverted_j_r1e3_sdirk3: m1_r1e3_sd,
        m1_baseline_r1e3_cvode: m1_base,
        m2_w_always_one_min_dneff: m2_min,
        m2_w_always_one_at_lr3: m2_lr3,
        m2_baseline_min_dneff: base_b_m6.refined_min_dneff,
        m3_geff_1075_dneff: m3_dn,
        m3_baseline_391_dneff: m3_base,
        m3_ratio: m3_dn / m3_base,
        m3_expected_ratio: (10.75_f64 / 3.91).powf(4.0 / 3.0),
        m4_tanh_r1e10_cvode_loose: m4_cv_loose,
        m4_tanh_r1e10_cvode_tight: m4_cv_tight,
        m4_tanh_r1e10_sdirk3_loose: m4_sd_loose,
        m4_tanh_r1e10_sdirk3_tight: m4_sd_tight,
        m4_smoothstep_r1e10_cvode_tight: m4_smooth_ref,
    };

    // === PHASE B ===
    println!("Running Phase B (B1-B5 with numerica + real HEPData LZ tables)...");
    let b1 = run_b1(&vis_b, &vis_ss, &bose);
    let b2 = run_b2();
    let lz_low = LzTable::load_csv(&base.join("lz_si_3_9GeV.csv"));
    let lz_hi = LzTable::load_csv(&base.join("lz_si_9_20GeV.csv"));
    let b3 = run_b3(&lz_low, &lz_hi);
    let b5 = run_b5();

    // B4: Decisive window table for eta in {0.6, 0.5, 0.4, 0.3}, m_r in {4, 5, 6}, both B and SS
    let (gl_x, gl_w) = crate::eos::gauss_legendre(64);
    let q_ed2 = (2.0 * M_XE_GEV * 2.0e-6).sqrt();
    let mut b4_rows = Vec::new();
    for tbl in ["B", "SS"] {
        let vis = if tbl == "B" { &vis_b } else { &vis_ss };
        for &(m_r, r0) in &a3_r0 {
            for &eta in &[0.6, 0.5, 0.4, 0.3] {
                let r = r0 / eta;
                let key = format!("{tbl}_m{}_e{eta}", m_r as i32);
                let curve = curves.iter().find(|c| c.key == key).unwrap();
                let m_bp = 5.03 / eta;
                let (obs, med, _) = if m_bp < 9.0 {
                    lz_low.interp_local(m_bp).unwrap()
                } else {
                    lz_hi.interp_local(m_bp).unwrap()
                };
                let mu_xe = (m_bp * M_XE_GEV) / (m_bp + M_XE_GEV);
                let q_kin = mu_xe * 1e-3;
                let m_dd_obs_full_ed2 = solve_m_dd(m_bp, obs, 3.0, true, q_ed2, &gl_x, &gl_w);
                let m_dd_obs_full_kin = solve_m_dd(m_bp, obs, 3.0, true, q_kin, &gl_x, &gl_w);
                let m_dd_obs_ll = solve_m_dd(m_bp, obs, 3.0, false, 0.0, &gl_x, &gl_w);
                let m_dd_med_full_ed2 = solve_m_dd(m_bp, med, 3.0, true, q_ed2, &gl_x, &gl_w);

                let (m1_ode, _, _) = compute_m1(vis, &bose, m_r, r, true);
                let (m1_37, _, _) = compute_m1(vis, &bose, m_r, r, false);
                let c_scat_fac = (43.0_f64 / 36.0).powf(0.25);
                let c2_fac = 2.0_f64.powf(0.25);

                let (lr_lo, lr_hi, m_max_c1, m_max_cs, m_max_c2, m_max_c1_37, m_max_c2_37) =
                    if let Some([lo, hi]) = curve.interval_0107_lr {
                        let r_lo = 10.0_f64.powf(lo);
                        let m_c1 = m1_ode * r_lo.powf(-0.25);
                        let m_c1_37 = m1_37 * r_lo.powf(-0.25);
                        (
                            Some(lo),
                            Some(hi),
                            Some(m_c1),
                            Some(m_c1 * c_scat_fac),
                            Some(m_c1 * c2_fac),
                            Some(m_c1_37),
                            Some(m_c1_37 * c2_fac),
                        )
                    } else {
                        (None, None, None, None, None, None, None)
                    };

                let status = |opt_rat: Option<f64>| -> String {
                    match opt_rat {
                        None => "FERMEE (thermique)".into(),
                        Some(v) if v > 1.0 => "OUVERTE".into(),
                        Some(_) => "FERMEE (DD)".into(),
                    }
                };
                let r_c1_full = m_max_c1.map(|m| m / m_dd_obs_full_ed2);
                let r_cs_full = m_max_cs.map(|m| m / m_dd_obs_full_ed2);
                let r_c2_full = m_max_c2.map(|m| m / m_dd_obs_full_ed2);
                let r_c1_ll = m_max_c1.map(|m| m / m_dd_obs_ll);
                let r_c2_ll = m_max_c2.map(|m| m / m_dd_obs_ll);
                let r_c1_med = m_max_c1.map(|m| m / m_dd_med_full_ed2);
                let r_c2_med = m_max_c2.map(|m| m / m_dd_med_full_ed2);

                b4_rows.push(B4WindowRow {
                    table: tbl.into(),
                    m_r,
                    eta,
                    r,
                    t_cp_gev: r * T_C_VIS,
                    m_bp_gev: m_bp,
                    min_dneff: curve.refined_min_dneff,
                    thermal_passes_0107: curve.interval_0107_lr.is_some(),
                    lr_low_0107: lr_lo,
                    lr_high_0107: lr_hi,
                    m1_ode_h0_gev: m1_ode,
                    m1_gc37_h0_gev: m1_37,
                    m_max_c1_gev: m_max_c1,
                    m_max_c_scat_gev: m_max_cs,
                    m_max_c2_gev: m_max_c2,
                    m_max_c1_gc37h0_gev: m_max_c1_37,
                    m_max_c2_gc37h0_gev: m_max_c2_37,
                    sigma_lz_obs_cm2: obs,
                    sigma_lz_med_cm2: med,
                    m_dd_obs_full_ed2_gev: m_dd_obs_full_ed2,
                    m_dd_obs_full_kin_gev: m_dd_obs_full_kin,
                    m_dd_obs_ll_gev: m_dd_obs_ll,
                    m_dd_med_full_ed2_gev: m_dd_med_full_ed2,
                    ratio_c1_obs_full: r_c1_full,
                    ratio_c_scat_obs_full: r_cs_full,
                    ratio_c2_obs_full: r_c2_full,
                    ratio_c1_obs_ll: r_c1_ll,
                    ratio_c2_obs_ll: r_c2_ll,
                    ratio_c1_med_full: r_c1_med,
                    ratio_c2_med_full: r_c2_med,
                    window_c1_obs_full: status(r_c1_full),
                    window_c2_obs_full: status(r_c2_full),
                    window_c1_obs_ll: status(r_c1_ll),
                    window_c2_obs_ll: status(r_c2_ll),
                });
            }
        }
    }

    let mut metadata = BTreeMap::new();
    metadata.insert("solver_primary".into(), "xaviercallens/rusty-SUNDIALS v6.4.0 (crates/cvode Method::Bdf + analytical DenseMat Jacobian)".into());
    metadata.insert("solver_crosscheck".into(), "Independent non-BDF Alexander L-stable SDIRK3(2) in Rust".into());
    metadata.insert("exact_and_mc_library".into(), "numerica v3.0.2 (Rational + Vegas ContinuousGrid MC)".into());
    metadata.insert("language".into(), "Rust 2024 edition (rustc 1.100.0)".into());
    metadata.insert("blindness_mir4".into(), "STRICTLY BLIND to PREREG_MIR4.md, go_f.py, RESULT_MIR4.json, MIR4 README.md".into());
    metadata.insert("blindness_mir1_3".into(), "Previously unblinded in earlier turn after an earlier blind Rust run; MIR4 never opened".into());
    metadata.insert("runtime_seconds".into(), format!("{:.3}", t_start.elapsed().as_secs_f64()));

    let out = V2Numbers {
        metadata,
        bose_checks,
        phase_a_curves: curves,
        phase_a_eta_max_0107: eta_max_entries,
        controls,
        mutants,
        phase_b1: b1,
        phase_b2: b2,
        phase_b3: b3,
        phase_b4: b4_rows,
        phase_b5: b5,
    };

    let json_path = base.join("V2_NUMBERS.json");
    fs::write(&json_path, serde_json::to_string_pretty(&out).unwrap()).expect("write V2_NUMBERS.json");
    println!("Wrote {} in {:.2}s", json_path.display(), t_start.elapsed().as_secs_f64());

    // Print concise summary to stdout
    println!("\n=== CONTROLS ===");
    println!("C1 (R=0 entropy): pass={} | sigma_B={:?} | logT_B={:?} | logT_SS={:?}",
        out.controls.c1_pass, out.controls.c1_r0_entropy_sigma_b, out.controls.c1_r0_entropy_logt_b, out.controls.c1_r0_entropy_logt_ss);
    println!("C2 (uncut R=1e9): pass={} | CVODE_B end_dT={:.3e} max_dT={:.3e} | SDIRK3_B end_dT={:.3e}",
        out.controls.c2_pass, out.controls.c2_uncut_r1e9_cvode_b.end_rel_dt, out.controls.c2_uncut_r1e9_cvode_b.max_rel_dt, out.controls.c2_uncut_r1e9_sdirk3_b.end_rel_dt);
    println!("C3 (floor 4.40):  pass={} | min(dN/floor)={:.5} ({})",
        out.controls.c3_all_50_curves_pass, out.controls.c3_min_ratio_dneff_over_floor, out.controls.c3_worst_case);
    println!("C4 (convergence): pass={} | CVODE_tol={:.4e}% | SDIRK3_tol={:.4e}% | CVODE_vs_SDIRK3_max={:.4e}%",
        out.controls.c4_pass, out.controls.c4_cvode_tol_max_rel_diff_pct, out.controls.c4_sdirk3_tol_max_rel_diff_pct, out.controls.c4_cvode_vs_sdirk3_all_grid_max_rel_diff_pct);
    println!("C5 (B vs SS):     pass={} | max/B={:.4}% max/SS={:.4}% at T={:.4} GeV",
        out.controls.c5_pass, out.controls.c5_b_vs_ss_max_rel_diff_over_b_pct, out.controls.c5_b_vs_ss_max_rel_diff_over_ss_pct, out.controls.c5_t_at_max_gev);

    println!("\n=== MUTANTS ===");
    println!("M1 (J->-J): R=1e2 ok={} dN={:.5}, R=1e3 CVODE ok={} err={:?}, SDIRK3 ok={} err={:?}",
        out.mutants.m1_inverted_j_r1e2_cvode.ok, out.mutants.m1_inverted_j_r1e2_cvode.d_neff,
        out.mutants.m1_inverted_j_r1e3_cvode.ok, out.mutants.m1_inverted_j_r1e3_cvode.err_msg,
        out.mutants.m1_inverted_j_r1e3_sdirk3.ok, out.mutants.m1_inverted_j_r1e3_sdirk3.err_msg);
    println!("M2 (w=1):   min={:.5} (at R=1e3: {:.5}) vs baseline min={:.5}",
        out.mutants.m2_w_always_one_min_dneff, out.mutants.m2_w_always_one_at_lr3, out.mutants.m2_baseline_min_dneff);
    println!("M3 (10.75): dN={:.5} vs baseline={:.5} (ratio={:.6}, expected={:.6})",
        out.mutants.m3_geff_1075_dneff, out.mutants.m3_baseline_391_dneff, out.mutants.m3_ratio, out.mutants.m3_expected_ratio);
    println!("M4 (tanh 0.05, R=1e10, m_r=10, r=5.36): CVODE loose={:.6} tight={:.6} | SDIRK3 loose={:.6} tight={:.6} | smoothstep={:.6}",
        out.mutants.m4_tanh_r1e10_cvode_loose.d_neff, out.mutants.m4_tanh_r1e10_cvode_tight.d_neff,
        out.mutants.m4_tanh_r1e10_sdirk3_loose.d_neff, out.mutants.m4_tanh_r1e10_sdirk3_tight.d_neff,
        out.mutants.m4_smoothstep_r1e10_cvode_tight.d_neff);

    println!("\n=== PHASE A MINIMA (A1, A2, A4) ===");
    for c in &out.phase_a_curves {
        if c.block != "A3" {
            println!("{:18} min={:.5} (grid {:.5} @ lR={:.2}) floor={:.5} int014={:?} int0107={:?}",
                c.key, c.refined_min_dneff, c.grid_min_dneff, c.grid_min_lr, c.floor_440, c.interval_014_lr, c.interval_0107_lr);
        }
    }

    println!("\n=== PHASE A3 MAX ETA FOR 0.107 ===");
    for e in &out.phase_a_eta_max_0107 {
        println!("{} m_r={}: eta_max(lin-lnD)={:.4}  eta_max(ln-lnD)={:.4}  exact={:.4}",
            e.table, e.m_r, e.eta_max_interp_lin_eta_ln_d, e.eta_max_interp_ln_eta_ln_d, e.eta_max_exact_bisection);
    }

    println!("\n=== PHASE B1 ===");
    println!("channels={}  pref={}/pi^7={:.6}  J_scat/J_ann={} ({:.5})  MC_ann={:.4}+/-{:.4} (64)  MC_el={:.4}+/-{:.4} (28)",
        out.phase_b1.channels_exact, out.phase_b1.prefactor_num_over_37_exact, out.phase_b1.prefactor_over_pi7,
        out.phase_b1.j_scat_over_j_ann_exact, out.phase_b1.j_scat_over_j_ann_f64,
        out.phase_b1.mc_q_ann_1to1_pi5, out.phase_b1.mc_q_ann_1to1_pi5_err,
        out.phase_b1.mc_j_el_1to1_pi5, out.phase_b1.mc_j_el_1to1_pi5_err);
    for bm in &out.phase_b1.benchmarks {
        println!("  {} r={:.2}: M1(ODE H0)={:.1} GeV | M1(gc37 H0)={:.1} GeV (diff={:+.2}%)",
            bm.table, bm.r, bm.m1_ode_h0_gev, bm.m1_gc37_h0_gev, bm.rel_diff_h0_pct);
    }

    println!("\n=== PHASE B4 (DECISIVE WINDOW, real HEPData LZ tables, Full 1-loop Ed=2keV) ===");
    println!("{:3} {:3} {:4} {:6} {:7} {:8} {:8} {:8} {:7} {:7} {:14} {:14}",
        "Tbl", "m_r", "eta", "m_B'", "min_dN", "Mmax_c1", "Mmax_c2", "MDD_fl", "rat_c1", "rat_c2", "win_c1", "win_c2");
    for w in &out.phase_b4 {
        let f_opt = |o: Option<f64>| o.map(|v| format!("{v:7.1}")).unwrap_or_else(|| "    ---".into());
        let r_opt = |o: Option<f64>| o.map(|v| format!("{v:7.3}")).unwrap_or_else(|| "    ---".into());
        println!("{:3} {:3.0} {:4.1} {:6.2} {:7.4} {} {} {:8.1} {} {} {:14} {:14}",
            w.table, w.m_r, w.eta, w.m_bp_gev, w.min_dneff,
            f_opt(w.m_max_c1_gev), f_opt(w.m_max_c2_gev), w.m_dd_obs_full_ed2_gev,
            r_opt(w.ratio_c1_obs_full), r_opt(w.ratio_c2_obs_full),
            w.window_c1_obs_full, w.window_c2_obs_full);
    }

    println!("\n=== PHASE B5 (numerica exact Rational) ===");
    println!("Ng=3, NH=1 => {} (ok={}), NH->inf => {}, range(vis NH=1)=[{}, {}], range(both free)=[{}, {}]",
        out.phase_b5.sm_b_over_bm_l_exact, out.phase_b5.sm_verified_28_79,
        out.phase_b5.limit_nh_inf_exact,
        out.phase_b5.ratio_range_vis_nh1_exact[0], out.phase_b5.ratio_range_vis_nh1_exact[1],
        out.phase_b5.ratio_range_both_free_exact[0], out.phase_b5.ratio_range_both_free_exact[1]);
}
