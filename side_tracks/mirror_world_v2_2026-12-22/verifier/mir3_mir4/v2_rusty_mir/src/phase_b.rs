use std::f64::consts::PI;
use std::fs;
use std::path::Path;

use numerica::domains::rational::Rational;
use numerica::numerical_integration::{ContinuousGrid, Grid, MonteCarloRng, Sample};
use serde::Serialize;

use crate::eos::{BoseTable, DarkParams, M_PL, T_C_VIS, VisibleEos, gauss_legendre};

pub const ALPHA_EM: f64 = 1.0 / 137.035999084;
pub const HBAR_C_GEV_CM: f64 = 0.1973269804e-13; // GeV * cm
pub const GEV_M2_TO_CM2: f64 = HBAR_C_GEV_CM * HBAR_C_GEV_CM; // 3.893793721e-28 cm^2 GeV^2
pub const M_NUCLEON_GEV: f64 = 0.93891897; // average nucleon mass (GeV)
pub const Z_XE: f64 = 54.0;
pub const A_XE: f64 = 131.3;
pub const M_XE_GEV: f64 = 131.3 * 0.93149410242; // 122.305 GeV
pub const M_E_GEV: f64 = 0.51099895e-3;
pub const M_MU_GEV: f64 = 0.1056583755;
pub const M_TAU_GEV: f64 = 1.77686;

#[derive(Clone, Debug, Serialize)]
pub struct B1Benchmark {
    pub table: String,
    pub r: f64,
    pub t_cp_gev: f64,
    pub gs_tcp: f64,
    pub h0_ode_gev: f64,
    pub h0_gc37_gev: f64,
    pub m1_ode_h0_gev: f64,
    pub m1_gc37_h0_gev: f64,
    pub rel_diff_h0_pct: f64,
}

#[derive(Clone, Debug, Serialize)]
pub struct B1Result {
    pub channels_exact: String,
    pub prefactor_num_over_37_exact: String,
    pub prefactor_over_pi7: f64,
    pub j_scat_over_j_ann_exact: String,
    pub j_scat_over_j_ann_f64: f64,
    pub m_shift_with_scattering_factor: f64,
    pub m_shift_doubled_rate_factor: f64,
    pub mc_q_ann_1to1_pi5: f64,
    pub mc_q_ann_1to1_pi5_err: f64,
    pub mc_q_ann_exact_pi5: f64,
    pub mc_j_el_1to1_pi5: f64,
    pub mc_j_el_1to1_pi5_err: f64,
    pub mc_j_el_exact_pi5: f64,
    pub benchmarks: Vec<B1Benchmark>,
}

/// Compute M_1(r) in GeV such that M(R) = M_1 * R^(-1/4).
/// `use_ode_h0`: if true, uses exact §2 H_0 = H(T=T'=T_c') where w(T_c')=0.5 (g_c(T_c') ~ 18.5);
/// if false, uses g_c = 37 inside H_0.
pub fn compute_m1(vis: &VisibleEos, bose: &BoseTable, m_r: f64, r: f64, use_ode_h0: bool) -> (f64, f64, f64) {
    let params = DarkParams::standard(m_r, r);
    let t_cp = params.t_cp;
    let gs_tcp = vis.gs(t_cp);
    let (s0, _) = vis.s_and_deriv(t_cp);
    let sp0 = if use_ode_h0 {
        params.sp_and_deriv(t_cp, bose).0
    } else {
        crate::eos::K_ENTROPY * (2.0 + 37.0) * t_cp.powi(3)
    };
    let h0 = (2.0 * PI * (t_cp * s0 + t_cp * sp0)).sqrt() / M_PL;

    // Exact analytic matching:
    // J_ann = (1728 / pi^5) * (T^9 - T'^9) / M^4 => dJ_ann/dT|_{T_c'} = (15552 / pi^5) * T_c'^8 / M^4
    // J_model = R * H_0 * (T/T_c')^5 * (pi^2/30)*37*(T^4 - T'^4) => dJ_model/dT|_{T_c'} = R * H_0 * (74 pi^2 / 15) * T_c'^3
    // M^4 = [116640 / (37 * pi^7)] * T_c'^5 / (R * H_0)
    let pref = 116640.0 / (37.0 * PI.powi(7));
    let m1 = (pref * t_cp.powi(5) / h0).powf(0.25);
    (m1, h0, gs_tcp)
}

pub fn run_b1(vis_b: &VisibleEos, vis_ss: &VisibleEos, bose: &BoseTable) -> B1Result {
    // Exact rational arithmetic via `numerica`
    let nc = Rational::new(3, 1);
    let nf = Rational::new(2, 1);
    let n_ch = Rational::new(3, 1);
    let n_nu = Rational::new(3, 2);
    let n_channels = &(&nc * &nf) * &(&n_ch + &n_nu); // 6 * 9/2 = 27
    let q_coeff = &n_channels * &Rational::new(64, 1); // 1728
    let lin_ann = &q_coeff * &Rational::new(9, 1); // 15552
    let lin_model_over_pi2 = Rational::new(74, 15);
    let pref_exact = &lin_ann / &lin_model_over_pi2; // 116640 / 37

    // Elastic scattering linearized ratio: 4 * 27 * 28 = 3024 vs 15552 => 7 / 36
    let lin_scat = &(&Rational::new(4, 1) * &n_channels) * &Rational::new(28, 1);
    let scat_ratio = &lin_scat / &lin_ann;

    // Independent 3D Vegas Monte Carlo verification with `numerica::numerical_integration`!
    // Verify Q_{1->1}(T=1) * pi^5 = 64:
    // Q_{1->1}(1) * pi^5 = (1 / 6) * \int_0^\infty dE1 \int_0^\infty dE2 \int_{-1}^1 (dmu/2) (1-mu)^2 * (E1+E2) * E1^3 * E2^3 * e^{-(E1+E2)} * pi^5 / pi^5
    // Map u1, u2 in (0, 1) -> E = -4*ln(1 - u), so dE = 4 du/(1-u) and e^{-E} dE = 4 (1-u)^3 du (removes heavy tail!)
    let mut grid_ann = Grid::Continuous(ContinuousGrid::<f64>::new(3, 64, 100, None, false).unwrap());
    let mut rng = MonteCarloRng::new(20261222, 1);
    let mut sample = Sample::new();
    for _ in 0..10 {
        for _ in 0..40_000 {
            grid_ann.sample(&mut rng, &mut sample);
            if let Sample::Continuous(_, xs) = &sample {
                let u1 = xs[0].clamp(1e-12, 1.0 - 1e-12);
                let u2 = xs[1].clamp(1e-12, 1.0 - 1e-12);
                let mu = 2.0 * xs[2] - 1.0; // [-1, 1], Jacobian dmu/2 = d(xs[2])
                let om1 = 1.0 - u1;
                let om2 = 1.0 - u2;
                let e1 = -4.0 * om1.ln();
                let e2 = -4.0 * om2.ln();
                let w_e = 16.0 * om1.powi(3) * om2.powi(3);
                let val = w_e * (1.0 / 6.0) * (1.0 - mu).powi(2) * (e1 + e2) * e1.powi(3) * e2.powi(3);
                grid_ann.add_training_sample(&sample, val).unwrap();
            }
        }
        grid_ann.update(1.5, 1.5);
    }
    let st_ann = grid_ann.get_statistics();

    // Verify J_{el, 1->1}(T=1+dT, T'=1) / dT * pi^5 = 28 via 3D Vegas MC:
    let mut grid_el = Grid::Continuous(ContinuousGrid::<f64>::new(3, 64, 100, None, false).unwrap());
    let mut rng2 = MonteCarloRng::new(20261222, 2);
    for _ in 0..10 {
        for _ in 0..40_000 {
            grid_el.sample(&mut rng2, &mut sample);
            if let Sample::Continuous(_, xs) = &sample {
                let u1 = xs[0].clamp(1e-12, 1.0 - 1e-12);
                let u2 = xs[1].clamp(1e-12, 1.0 - 1e-12);
                let mu = 2.0 * xs[2] - 1.0;
                let om1 = 1.0 - u1;
                let om2 = 1.0 - u2;
                let e1 = -4.0 * om1.ln();
                let e2 = -4.0 * om2.ln();
                let w_e = 16.0 * om1.powi(3) * om2.powi(3);
                let val = w_e * (7.0 / 48.0) * (1.0 - mu).powi(2) * (e2 - e1) * e2 * e1.powi(3) * e2.powi(3);
                grid_el.add_training_sample(&sample, val).unwrap();
            }
        }
        grid_el.update(1.5, 1.5);
    }
    let st_el = grid_el.get_statistics();

    let mut benchmarks = Vec::new();
    for (tbl_name, eos) in [("B", vis_b), ("SS", vis_ss)] {
        for r in [5.36, 3.42] {
            let (m1_ode, h0_ode, gs_tcp) = compute_m1(eos, bose, 6.0, r, true);
            let (m1_37, h0_37, _) = compute_m1(eos, bose, 6.0, r, false);
            benchmarks.push(B1Benchmark {
                table: tbl_name.into(),
                r,
                t_cp_gev: r * T_C_VIS,
                gs_tcp,
                h0_ode_gev: h0_ode,
                h0_gc37_gev: h0_37,
                m1_ode_h0_gev: m1_ode,
                m1_gc37_h0_gev: m1_37,
                rel_diff_h0_pct: (m1_ode - m1_37) / m1_37 * 100.0,
            });
        }
    }

    B1Result {
        channels_exact: format!("{n_channels}"),
        prefactor_num_over_37_exact: format!("{pref_exact}"),
        prefactor_over_pi7: pref_exact.to_f64() / PI.powi(7),
        j_scat_over_j_ann_exact: format!("{scat_ratio}"),
        j_scat_over_j_ann_f64: scat_ratio.to_f64(),
        m_shift_with_scattering_factor: (1.0 + scat_ratio.to_f64()).powf(0.25),
        m_shift_doubled_rate_factor: 2.0_f64.powf(0.25),
        mc_q_ann_1to1_pi5: st_ann.avg,
        mc_q_ann_1to1_pi5_err: st_ann.err,
        mc_q_ann_exact_pi5: 64.0,
        mc_j_el_1to1_pi5: st_el.avg,
        mc_j_el_1to1_pi5_err: st_el.err,
        mc_j_el_exact_pi5: 28.0,
        benchmarks,
    }
}

/// Kopp et al. 0907.3159v2 Appendix A Eq. (A3):
/// L_l^{full}(M, q_E) = -6 * \int_0^1 dx x(1-x) ln[(x(1-x) q_E^2 + m_l^2) / M^2].
/// Reduces to L_l^{LL}(M) = ln(M^2 / m_l^2) when q_E = 0.
pub fn kopp_loop_l_full(m_scale_gev: f64, m_lep_gev: f64, q_e_gev: f64, gl_x: &[f64], gl_w: &[f64]) -> f64 {
    let m2 = m_scale_gev * m_scale_gev;
    let ml2 = m_lep_gev * m_lep_gev;
    let q2 = q_e_gev * q_e_gev;
    let mut sum = 0.0;
    for (&z, &w) in gl_x.iter().zip(gl_w.iter()) {
        // map z in [-1, 1] to x in [0, 1]
        let x = 0.5 * (z + 1.0);
        let xx = x * (1.0 - x);
        sum += 0.5 * w * xx * ((xx * q2 + ml2) / m2).ln();
    }
    -6.0 * sum
}

pub fn kopp_loop_l_ll(m_scale_gev: f64, m_lep_gev: f64) -> f64 {
    (m_scale_gev / m_lep_gev).ln() * 2.0
}

/// Exact analytical closed form of Kopp Appendix A Eq. (A3) for space-like q^2 = -q_E^2 < 0:
/// L(M, m_l, q_E) = ln(M^2 / m_l^2) + 5/3 - r - beta*(1 - r/2)*ln((beta+1)/(beta-1)), where r = 4 m_l^2 / q_E^2, beta = sqrt(1 + r).
pub fn kopp_loop_l_analytic(m_scale_gev: f64, m_lep_gev: f64, q_e_gev: f64) -> f64 {
    if q_e_gev <= 1e-12 * m_lep_gev {
        return kopp_loop_l_ll(m_scale_gev, m_lep_gev);
    }
    let r = 4.0 * m_lep_gev * m_lep_gev / (q_e_gev * q_e_gev);
    let beta = (1.0 + r).sqrt();
    let log_term = ((beta + 1.0) / (beta - 1.0)).ln();
    2.0 * (m_scale_gev / m_lep_gev).ln() + 5.0 / 3.0 - r - beta * (1.0 - 0.5 * r) * log_term
}

/// SI per-nucleon cross section in cm^2 for dark baryon of mass m_bp_gev with c_v_b dark quarks (3)
/// interacting via 1/M^2 vector contact with all 3 charged leptons (e, mu, tau).
pub fn sigma_si_cm2(
    m_bp_gev: f64,
    m_scale_gev: f64,
    c_v_b: f64,
    full_1loop: bool,
    q_e_gev: f64,
    gl_x: &[f64],
    gl_w: &[f64],
) -> f64 {
    let mu_n = (m_bp_gev * M_NUCLEON_GEV) / (m_bp_gev + M_NUCLEON_GEV);
    let l_sum: f64 = [M_E_GEV, M_MU_GEV, M_TAU_GEV]
        .iter()
        .map(|&ml| {
            if full_1loop {
                kopp_loop_l_full(m_scale_gev, ml, q_e_gev, gl_x, gl_w)
            } else {
                kopp_loop_l_ll(m_scale_gev, ml)
            }
        })
        .sum();
    // From Kopp Eq. (17)/(22)/(26)/(A3):
    // C_V = -(alpha_em / (3 pi M^2)) * l_sum
    // sigma_N = (mu_N^2 / pi) * (Z * c_v_b * C_V)^2
    // sigma_n^{SI} = sigma_N * (mu_n / mu_N)^2 / A^2 = (mu_n^2 / pi) * ((alpha_em / pi) * (Z/A) * (c_v_b / 3) * l_sum / M^2)^2
    let amp = (ALPHA_EM / PI) * (Z_XE / A_XE) * (c_v_b / 3.0) * l_sum / (m_scale_gev * m_scale_gev);
    (mu_n * mu_n / PI) * amp * amp * GEV_M2_TO_CM2
}

/// Self-consistent fixed-point solve for M_DD (GeV) such that sigma_si_cm2(m_bp, M_DD) = sigma_lim_cm2.
pub fn solve_m_dd(
    m_bp_gev: f64,
    sigma_lim_cm2: f64,
    c_v_b: f64,
    full_1loop: bool,
    q_e_gev: f64,
    gl_x: &[f64],
    gl_w: &[f64],
) -> f64 {
    let mut m = 5000.0_f64;
    for _ in 0..40 {
        let sig = sigma_si_cm2(m_bp_gev, m, c_v_b, full_1loop, q_e_gev, gl_x, gl_w);
        let m_next = m * (sig / sigma_lim_cm2).powf(0.25);
        if (m_next - m).abs() / m < 1e-13 {
            return m_next;
        }
        m = m_next;
    }
    m
}

#[derive(Clone, Debug, Serialize)]
pub struct B2ComparisonRow {
    pub m_scale_gev: f64,
    pub q_e_mev: f64,
    pub e_recoil_kev: f64,
    pub l_e_ll: f64,
    pub l_e_full: f64,
    pub l_e_analytic: f64,
    pub l_mu_ll: f64,
    pub l_mu_full: f64,
    pub l_tau_ll: f64,
    pub l_tau_full: f64,
    pub l_tot_ll: f64,
    pub l_tot_full: f64,
    pub sigma_ratio_full_over_ll: f64,
    pub m_dd_ratio_full_over_ll: f64,
}

#[derive(Clone, Debug, Serialize)]
pub struct B2Result {
    pub equation_numbering_note: String,
    pub vegas_mc_l_e_full_10tev_20mev: f64,
    pub vegas_mc_l_e_full_err: f64,
    pub gl64_l_e_full_10tev_20mev: f64,
    pub analytic_l_e_full_10tev_20mev: f64,
    pub comparisons: Vec<B2ComparisonRow>,
}

pub fn run_b2() -> B2Result {
    let (gl_x, gl_w) = gauss_legendre(64);

    // Cross-check Appendix A integral with `numerica` Vegas MC at M=10 TeV, q_E=20 MeV
    let mut grid = Grid::Continuous(ContinuousGrid::<f64>::new(1, 64, 100, None, false).unwrap());
    let mut rng = MonteCarloRng::new(20261222, 3);
    let mut sample = Sample::new();
    let m2 = 1e4_f64.powi(2);
    let ml2 = M_E_GEV * M_E_GEV;
    let q2 = 0.020_f64.powi(2);
    for _ in 0..8 {
        for _ in 0..20_000 {
            grid.sample(&mut rng, &mut sample);
            if let Sample::Continuous(_, xs) = &sample {
                let x = xs[0];
                let xx = x * (1.0 - x);
                let val = -6.0 * xx * ((xx * q2 + ml2) / m2).ln();
                grid.add_training_sample(&sample, val).unwrap();
            }
        }
        grid.update(1.5, 1.5);
    }
    let st = grid.get_statistics();
    let gl_ref = kopp_loop_l_full(1e4, M_E_GEV, 0.020, &gl_x, &gl_w);
    let an_ref = kopp_loop_l_analytic(1e4, M_E_GEV, 0.020);

    let mut comparisons = Vec::new();
    for m_scale in [5000.0, 10000.0, 15000.0] {
        for q_mev in [10.0, 15.65, 22.12, 31.28, 35.0] {
            let q_gev = q_mev * 1e-3;
            let e_kev = (q_gev * q_gev / (2.0 * M_XE_GEV)) * 1e6;
            let l_e_ll = kopp_loop_l_ll(m_scale, M_E_GEV);
            let l_e_full = kopp_loop_l_full(m_scale, M_E_GEV, q_gev, &gl_x, &gl_w);
            let l_e_an = kopp_loop_l_analytic(m_scale, M_E_GEV, q_gev);
            let l_mu_ll = kopp_loop_l_ll(m_scale, M_MU_GEV);
            let l_mu_full = kopp_loop_l_full(m_scale, M_MU_GEV, q_gev, &gl_x, &gl_w);
            let l_tau_ll = kopp_loop_l_ll(m_scale, M_TAU_GEV);
            let l_tau_full = kopp_loop_l_full(m_scale, M_TAU_GEV, q_gev, &gl_x, &gl_w);
            let l_tot_ll = l_e_ll + l_mu_ll + l_tau_ll;
            let l_tot_full = l_e_full + l_mu_full + l_tau_full;
            let sig_rat = (l_tot_full / l_tot_ll).powi(2);
            comparisons.push(B2ComparisonRow {
                m_scale_gev: m_scale,
                q_e_mev: q_mev,
                e_recoil_kev: e_kev,
                l_e_ll,
                l_e_full,
                l_e_analytic: l_e_an,
                l_mu_ll,
                l_mu_full,
                l_tau_ll,
                l_tau_full,
                l_tot_ll,
                l_tot_full,
                sigma_ratio_full_over_ll: sig_rat,
                m_dd_ratio_full_over_ll: sig_rat.powf(0.25),
            });
        }
    }

    B2Result {
        equation_numbering_note: "In Kopp et al. arXiv:0907.3159v2 (dama-el.tex): Eq. (17) [eq:vector:nucl] is vector 1-loop dsigma/dEd; Eq. (18) [eq:tensor:nucl] is tensor; Eq. (21) [diff:sigma1] is dsigma_N^1/dEd; Eq. (22) [vec:full] is integrated vector sigma; Eq. (26) [eq:sigma1] is sigma_N^1; Appendix A Eq. (A3) [CV1] is full 1-loop C_V^(1)(mu) and Eq. (A4) is leading-log C_V^LL(mu).".into(),
        vegas_mc_l_e_full_10tev_20mev: st.avg,
        vegas_mc_l_e_full_err: st.err,
        gl64_l_e_full_10tev_20mev: gl_ref,
        analytic_l_e_full_10tev_20mev: an_ref,
        comparisons,
    }
}

#[derive(Clone, Debug)]
pub struct LzTable {
    pub masses: Vec<f64>,
    pub limits: Vec<f64>,
    pub medians: Vec<f64>,
}

impl LzTable {
    pub fn load_csv(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("read lz csv");
        let mut masses = Vec::new();
        let mut limits = Vec::new();
        let mut medians = Vec::new();
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') || s.starts_with("mass") {
                continue;
            }
            let p: Vec<&str> = s.split(',').collect();
            masses.push(p[0].parse::<f64>().unwrap());
            limits.push(p[1].parse::<f64>().unwrap());
            medians.push(p[2].parse::<f64>().unwrap());
        }
        Self { masses, limits, medians }
    }

    /// Strictly local log-log interpolation between adjacent HEPData points (NEVER across wide gaps).
    pub fn interp_local(&self, m: f64) -> Option<(f64, f64, (f64, f64))> {
        let n = self.masses.len();
        if m < self.masses[0] || m > self.masses[n - 1] {
            return None;
        }
        for i in 0..(n - 1) {
            if m >= self.masses[i] && m <= self.masses[i + 1] {
                let m0 = self.masses[i];
                let m1 = self.masses[i + 1];
                let t = (m.ln() - m0.ln()) / (m1.ln() - m0.ln());
                let lim = (self.limits[i].ln() + t * (self.limits[i + 1].ln() - self.limits[i].ln())).exp();
                let med = (self.medians[i].ln() + t * (self.medians[i + 1].ln() - self.medians[i].ln())).exp();
                return Some((lim, med, (m0, m1)));
            }
        }
        None
    }
}

#[derive(Clone, Debug, Serialize)]
pub struct B3Point {
    pub eta: f64,
    pub m_bp_gev: f64,
    pub source_table: String,
    pub bracket_gev: [f64; 2],
    pub sigma_obs_cm2: f64,
    pub sigma_med_cm2: f64,
    pub q_e_kin_mev: f64,
    pub m_dd_obs_full_ed2kev_gev: f64,
    pub m_dd_obs_full_kin_gev: f64,
    pub m_dd_obs_full_ed5kev_gev: f64,
    pub m_dd_obs_ll_gev: f64,
    pub m_dd_med_full_ed2kev_gev: f64,
    pub m_dd_med_ll_gev: f64,
    pub m_dd_obs_full_cv1_gev: f64,
}

#[derive(Clone, Debug, Serialize)]
pub struct B3Result {
    pub xenonnt_5gev_cm2: f64,
    pub xenonnt_source: String,
    pub xenonnt_m_dd_full_ed2kev_gev: f64,
    pub xenonnt_m_dd_ll_gev: f64,
    pub lz_low_5gev_cm2: f64,
    pub lz_low_5gev_source: String,
    pub points: Vec<B3Point>,
}

pub fn run_b3(lz_low: &LzTable, lz_hi: &LzTable) -> B3Result {
    let (gl_x, gl_w) = gauss_legendre(64);
    let q_ed2 = (2.0 * M_XE_GEV * 2.0e-6).sqrt(); // 22.12 MeV
    let q_ed5 = (2.0 * M_XE_GEV * 5.0e-6).sqrt(); // 34.97 MeV

    let xnt_sig = 6.0e-45;
    let xnt_m_full = solve_m_dd(5.0, xnt_sig, 3.0, true, q_ed2, &gl_x, &gl_w);
    let xnt_m_ll = solve_m_dd(5.0, xnt_sig, 3.0, false, 0.0, &gl_x, &gl_w);
    let (lz5_obs, _, _) = lz_low.interp_local(5.0).unwrap();

    let mut points = Vec::new();
    for &eta in &[1.0, 0.8, 0.6, 0.5, 0.4, 0.3] {
        let m_bp = 5.03 / eta;
        let (src, (obs, med, brk)) = if m_bp < 9.0 {
            (
                "HEPData 10.17182/hepdata.167350.v3/t1 (LZ 3-9 GeV, arXiv:2512.08065)".to_string(),
                lz_low.interp_local(m_bp).unwrap(),
            )
        } else {
            (
                "HEPData 10.17182/hepdata.155182.v2/t1 (LZ >=9 GeV, ins2841863 v2)".to_string(),
                lz_hi.interp_local(m_bp).unwrap(),
            )
        };
        let mu_xe = (m_bp * M_XE_GEV) / (m_bp + M_XE_GEV);
        let q_kin = mu_xe * 1e-3; // v = 10^-3
        points.push(B3Point {
            eta,
            m_bp_gev: m_bp,
            source_table: src,
            bracket_gev: [brk.0, brk.1],
            sigma_obs_cm2: obs,
            sigma_med_cm2: med,
            q_e_kin_mev: q_kin * 1e3,
            m_dd_obs_full_ed2kev_gev: solve_m_dd(m_bp, obs, 3.0, true, q_ed2, &gl_x, &gl_w),
            m_dd_obs_full_kin_gev: solve_m_dd(m_bp, obs, 3.0, true, q_kin, &gl_x, &gl_w),
            m_dd_obs_full_ed5kev_gev: solve_m_dd(m_bp, obs, 3.0, true, q_ed5, &gl_x, &gl_w),
            m_dd_obs_ll_gev: solve_m_dd(m_bp, obs, 3.0, false, 0.0, &gl_x, &gl_w),
            m_dd_med_full_ed2kev_gev: solve_m_dd(m_bp, med, 3.0, true, q_ed2, &gl_x, &gl_w),
            m_dd_med_ll_gev: solve_m_dd(m_bp, med, 3.0, false, 0.0, &gl_x, &gl_w),
            m_dd_obs_full_cv1_gev: solve_m_dd(m_bp, obs, 1.0, true, q_ed2, &gl_x, &gl_w),
        });
    }

    B3Result {
        xenonnt_5gev_cm2: xnt_sig,
        xenonnt_source: "XENON Collaboration, Light Dark Matter Search with 7.8 Tonne-Year of Ionization-Only Data in XENONnT, arXiv:2601.11296, PRL 137, 051003 (2026), DOI 10.1103/2lrq-f6bk".into(),
        xenonnt_m_dd_full_ed2kev_gev: xnt_m_full,
        xenonnt_m_dd_ll_gev: xnt_m_ll,
        lz_low_5gev_cm2: lz5_obs,
        lz_low_5gev_source: "HEPData 10.17182/hepdata.167350.v3/t1 (LZ 3-9 GeV, arXiv:2512.08065)".into(),
        points,
    }
}

#[derive(Clone, Debug, Serialize)]
pub struct B5Sample {
    pub n_h: i64,
    pub b_over_bm_l_exact: String,
    pub b_over_bm_l_f64: f64,
    pub ratio_dark_over_vis_sm_exact: String,
    pub ratio_dark_over_vis_sm_f64: f64,
}

#[derive(Clone, Debug, Serialize)]
pub struct B5Result {
    pub ng: i64,
    pub nh_sm: i64,
    pub sm_b_over_bm_l_exact: String,
    pub sm_verified_28_79: bool,
    pub limit_nh_inf_exact: String,
    pub limit_nh_inf_f64: f64,
    pub ratio_range_vis_nh1_exact: [String; 2],
    pub ratio_range_vis_nh1_f64: [f64; 2],
    pub ratio_range_both_free_exact: [String; 2],
    pub ratio_range_both_free_f64: [f64; 2],
    pub monotonicity_proof: String,
    pub samples: Vec<B5Sample>,
}

pub fn run_b5() -> B5Result {
    let ng = 3i64;
    let b_over_bml = |nh: i64| -> Rational {
        Rational::new(8 * ng + 4 * nh, 22 * ng + 13 * nh)
    };
    let sm = b_over_bml(1);
    let expected_sm = Rational::new(28, 79);
    assert_eq!(sm, expected_sm, "B/(B-L) for Ng=3, NH=1 must equal 28/79");

    let lim_inf = Rational::new(4, 13);
    let min_ratio = &lim_inf / &sm; // (4/13) / (28/79) = 79 / 91
    let max_ratio_free = &sm / &lim_inf; // 91 / 79
    assert_eq!(min_ratio, Rational::new(79, 91));
    assert_eq!(max_ratio_free, Rational::new(91, 79));

    // Verify exact difference f(3, NH) - 4/13 = 48 / (13 * (66 + 13*NH)) > 0 for sample values
    let mut samples = Vec::new();
    for &nh in &[1, 2, 3, 4, 5, 10, 100, 1000] {
        let val = b_over_bml(nh);
        let diff = &val - &lim_inf;
        let expected_diff = Rational::new(48, 13 * (66 + 13 * nh));
        assert_eq!(diff, expected_diff);
        let rat = &val / &sm;
        samples.push(B5Sample {
            n_h: nh,
            b_over_bm_l_exact: format!("{val}"),
            b_over_bm_l_f64: val.to_f64(),
            ratio_dark_over_vis_sm_exact: format!("{rat}"),
            ratio_dark_over_vis_sm_f64: rat.to_f64(),
        });
    }

    B5Result {
        ng,
        nh_sm: 1,
        sm_b_over_bm_l_exact: format!("{sm}"),
        sm_verified_28_79: sm == expected_sm,
        limit_nh_inf_exact: format!("{lim_inf}"),
        limit_nh_inf_f64: lim_inf.to_f64(),
        ratio_range_vis_nh1_exact: [format!("{min_ratio}"), "1".into()],
        ratio_range_vis_nh1_f64: [min_ratio.to_f64(), 1.0],
        ratio_range_both_free_exact: [format!("{min_ratio}"), format!("{max_ratio_free}")],
        ratio_range_both_free_f64: [min_ratio.to_f64(), max_ratio_free.to_f64()],
        monotonicity_proof: "Exact identity verified in numerica Rational: (24 + 4*N_H)/(66 + 13*N_H) - 4/13 = 48 / [13*(66 + 13*N_H)] > 0, strictly decreasing from 28/79 (N_H=1) to 4/13 (N_H->inf).".into(),
        samples,
    }
}
