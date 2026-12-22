use std::f64::consts::PI;
use std::fs;
use std::path::Path;
use std::sync::Arc;

use cvode::{CvodeBuilder, DenseMat, Method, Task};
use nvector::SerialVector;
use rayon::prelude::*;

const M_PL: f64 = 1.22e19;
const T_C_VIS: f64 = 0.155;
const K_ENT: f64 = 2.0 * PI * PI / 45.0;
const T_END: f64 = 0.004;

// --- Spline & EOS ---
#[derive(Clone)]
struct Spline {
    x: Vec<f64>,
    a: Vec<f64>,
    b: Vec<f64>,
    c: Vec<f64>,
    d: Vec<f64>,
}

impl Spline {
    fn new(x: Vec<f64>, y: Vec<f64>) -> Self {
        let n = x.len();
        let mut h = vec![0.0; n - 1];
        for i in 0..(n - 1) { h[i] = x[i + 1] - x[i]; }
        // Natural / tridiagonal cubic spline (or not-a-knot for small B table)
        if n <= 30 {
            let mut mat = vec![vec![0.0; n]; n];
            let mut rhs = vec![0.0; n];
            mat[0][0] = h[1]; mat[0][1] = -(h[0] + h[1]); mat[0][2] = h[0];
            for i in 1..(n - 1) {
                mat[i][i - 1] = h[i - 1]; mat[i][i] = 2.0 * (h[i - 1] + h[i]); mat[i][i + 1] = h[i];
                rhs[i] = 6.0 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1]);
            }
            mat[n - 1][n - 3] = h[n - 2]; mat[n - 1][n - 2] = -(h[n - 3] + h[n - 2]); mat[n - 1][n - 1] = h[n - 3];
            let m = solve_dense(mat, rhs);
            return Self::from_m(x, y, h, m);
        }
        // Thomas algorithm for natural cubic spline on dense 1000+ pt SS uncertainty table
        let mut dl = vec![0.0; n];
        let mut diag = vec![1.0; n];
        let mut du = vec![0.0; n];
        let mut rhs = vec![0.0; n];
        for i in 1..(n - 1) {
            dl[i] = h[i - 1];
            diag[i] = 2.0 * (h[i - 1] + h[i]);
            du[i] = h[i];
            rhs[i] = 6.0 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1]);
        }
        for i in 1..n {
            let w = dl[i] / diag[i - 1];
            diag[i] -= w * du[i - 1];
            rhs[i] -= w * rhs[i - 1];
        }
        let mut m = vec![0.0; n];
        m[n - 1] = rhs[n - 1] / diag[n - 1];
        for i in (0..(n - 1)).rev() {
            m[i] = (rhs[i] - du[i] * m[i + 1]) / diag[i];
        }
        Self::from_m(x, y, h, m)
    }

    fn from_m(x: Vec<f64>, y: Vec<f64>, h: Vec<f64>, m: Vec<f64>) -> Self {
        let n = x.len();
        let (mut a, mut b, mut c, mut d) = (vec![0.0; n - 1], vec![0.0; n - 1], vec![0.0; n - 1], vec![0.0; n - 1]);
        for i in 0..(n - 1) {
            a[i] = y[i];
            b[i] = (y[i + 1] - y[i]) / h[i] - h[i] * (2.0 * m[i] + m[i + 1]) / 6.0;
            c[i] = m[i] / 2.0;
            d[i] = (m[i + 1] - m[i]) / (6.0 * h[i]);
        }
        Self { x, a, b, c, d }
    }

    fn eval(&self, xv: f64) -> (f64, f64) {
        let n = self.x.len();
        let idx = if xv <= self.x[0] { 0 } else if xv >= self.x[n - 1] { n - 2 } else {
            let (mut lo, mut hi) = (0, n - 1);
            while hi - lo > 1 { let mid = (lo + hi) / 2; if self.x[mid] <= xv { lo = mid; } else { hi = mid; } }
            lo
        };
        let dx = xv - self.x[idx];
        (self.a[idx] + dx * (self.b[idx] + dx * (self.c[idx] + dx * self.d[idx])),
         self.b[idx] + dx * (2.0 * self.c[idx] + 3.0 * dx * self.d[idx]))
    }
}

fn solve_dense(mut a: Vec<Vec<f64>>, mut b: Vec<f64>) -> Vec<f64> {
    let n = b.len();
    for k in 0..n {
        let mut piv = k;
        for i in (k + 1)..n { if a[i][k].abs() > a[piv][k].abs() { piv = i; } }
        a.swap(k, piv); b.swap(k, piv);
        for i in (k + 1)..n {
            let f = a[i][k] / a[k][k];
            for j in k..n { a[i][j] -= f * a[k][j]; }
            b[i] -= f * b[k];
        }
    }
    let mut x = vec![0.0; n];
    for i in (0..n).rev() {
        let mut s = b[i];
        for j in (i + 1)..n { s -= a[i][j] * x[j]; }
        x[i] = s / a[i][i];
    }
    x
}

#[derive(Clone)]
enum VisEos {
    B(Spline, Spline),
    Tabulated(Spline), // ln(T/GeV) -> g_s(T) directly from standardmodel2018.dat (central, +1sig, -1sig)
}

impl VisEos {
    fn load_b(p: &Path) -> Self {
        let txt = fs::read_to_string(p).unwrap();
        let (mut x, mut gr, mut rat) = (vec![], vec![], vec![]);
        for l in txt.lines() {
            let s = l.trim(); if s.is_empty() { continue; }
            let v: Vec<f64> = s.split_whitespace().map(|w| w.parse().unwrap()).collect();
            x.push(v[0]); gr.push(v[1]); rat.push(v[2]);
        }
        VisEos::B(Spline::new(x.clone(), gr), Spline::new(x, rat))
    }

    fn load_ss_dat(p: &Path, sigma_shift: f64) -> Self {
        let txt = fs::read_to_string(p).unwrap();
        let (mut lnt, mut gs) = (vec![], vec![]);
        for l in txt.lines() {
            let s = l.trim(); if s.is_empty() || s.starts_with('#') { continue; }
            let v: Vec<f64> = s.split_whitespace().map(|w| w.parse().unwrap()).collect();
            if v[0] >= 1e-4 && v[0] <= 100.0 {
                lnt.push(v[0].ln());
                gs.push(v[3] + sigma_shift * v[4]);
            }
        }
        VisEos::Tabulated(Spline::new(lnt, gs))
    }

    fn gs_and_d(&self, t: f64) -> (f64, f64) {
        match self {
            VisEos::B(s_gr, s_rat) => {
                let lt = (t * 1000.0).log10();
                let (gr, dgr) = s_gr.eval(lt);
                let (rat, drat) = s_rat.eval(lt);
                let g = gr / rat;
                let dg = (dgr * rat - gr * drat) / (rat * rat) / (t * 10.0_f64.ln());
                (g, dg)
            }
            VisEos::Tabulated(sp) => {
                let (g, dg_dlnt) = sp.eval(t.ln());
                (g, dg_dlnt / t)
            }
        }
    }

    fn s_and_d(&self, t: f64) -> (f64, f64) {
        let (g, dg) = self.gs_and_d(t);
        (K_ENT * g * t.powi(3), K_ENT * t * t * (3.0 * g + t * dg))
    }
}

// --- Bose & Fermi entropy factor tables ---
struct StatTable { x_max: f64, dx: f64, vals: Vec<f64>, ders: Vec<f64> }

impl StatTable {
    fn build(fermion: bool) -> Self {
        let n = 3000usize;
        let x_max = 60.0;
        let dx = x_max / (n as f64);
        let (gl_x, gl_w) = gl(64);
        let norm = if fermion { 45.0 / (4.0 * PI.powi(4) * 0.875) } else { 45.0 / (4.0 * PI.powi(4)) };
        let sgn = if fermion { 1.0 } else { -1.0 };
        let (mut vals, mut ders) = (Vec::with_capacity(n + 1), Vec::with_capacity(n + 1));
        for i in 0..=n {
            let x = (i as f64) * dx;
            if x == 0.0 { vals.push(1.0); ders.push(0.0); continue; }
            let c = 4.0;
            let (mut sv, mut sd) = (0.0, 0.0);
            for (&z, &w) in gl_x.iter().zip(gl_w.iter()) {
                let omz = 1.0 - z;
                let s = c * (1.0 + z) / omz;
                let jac = 2.0 * c / (omz * omz);
                let e = x + s;
                if e > 600.0 { continue; }
                let u2 = s * (s + 2.0 * x);
                let u = u2.sqrt();
                let em = (-e).exp();
                let denom = 1.0 + sgn * em;
                let occ = em / denom;
                let g = e + u2 / (3.0 * e);
                let dg = 1.0 - u2 / (3.0 * e * e);
                let docc = -occ / denom;
                sv += w * jac * u * e * g * occ;
                sd += w * jac * x * u * (dg * occ + g * docc);
            }
            vals.push(norm * sv); ders.push(norm * sd);
        }
        Self { x_max, dx, vals, ders }
    }

    fn eval(&self, x: f64) -> (f64, f64) {
        if x <= 0.0 { return (1.0, 0.0); }
        if x >= self.x_max {
            if x > 600.0 { return (0.0, 0.0); }
            let pref = (45.0 / (4.0 * PI.powi(4))) * (PI / 2.0).sqrt(); // approx MB
            let v = pref * x.powf(2.5) * (-x).exp() * (1.0 + 35.0 / (8.0 * x));
            return (v, -v);
        }
        let pos = x / self.dx;
        let i = (pos as usize).min(self.vals.len() - 2);
        let t = pos - (i as f64);
        let (t2, t3) = (t * t, t * t * t);
        let (y0, y1, m0, m1) = (self.vals[i], self.vals[i + 1], self.ders[i] * self.dx, self.ders[i + 1] * self.dx);
        let val = (2.0 * t3 - 3.0 * t2 + 1.0) * y0 + (t3 - 2.0 * t2 + t) * m0 + (-2.0 * t3 + 3.0 * t2) * y1 + (t3 - t2) * m1;
        let der = ((6.0 * t2 - 6.0 * t) * y0 + (3.0 * t2 - 4.0 * t + 1.0) * m0 + (-6.0 * t2 + 6.0 * t) * y1 + (3.0 * t2 - 2.0 * t) * m1) / self.dx;
        (val.max(0.0), der)
    }
}

fn gl(n: usize) -> (Vec<f64>, Vec<f64>) {
    let (mut x, mut w) = (vec![0.0; n], vec![0.0; n]);
    for i in 0..((n + 1) / 2) {
        let mut z = (PI * ((i as f64) + 0.75) / ((n as f64) + 0.5)).cos();
        let mut pp;
        loop {
            let (mut p1, mut p2) = (1.0, 0.0);
            for j in 1..=n { let p3 = p2; p2 = p1; p1 = ((2 * j - 1) as f64 * z * p2 - ((j - 1) as f64) * p3) / (j as f64); }
            pp = (n as f64) * (z * p1 - p2) / (z * z - 1.0);
            let z1 = z; z -= p1 / pp;
            if (z - z1).abs() < 1e-15 { break; }
        }
        x[i] = -z; x[n - 1 - i] = z;
        let wi = 2.0 / ((1.0 - z * z) * pp * pp);
        w[i] = wi; w[n - 1 - i] = wi;
    }
    (x, w)
}

#[derive(Clone, Copy)]
struct ModelCfg {
    m_r: f64,
    r: f64,
    g_had: f64,
    half_width: f64,     // 0.10 normally (i.e. [0.9, 1.1] T_c')
    t_center_fac: f64,   // 1.0 normally, < 1.0 for supercooling (e.g. 0.90)
    m_q_over_tcp: f64,   // 0.0 normally (massless dark quarks)
    gluons_in_j: bool,   // true in baseline (37), false in D4 quarks-only contact (21)
    extra_rho_dof: f64,  // 0.0 normally, 9.0 for HRG test (rho mesons at m_rho ~ 1.3*m_pi or 5*T_c')
    m_rho_over_tcp: f64,
}

impl ModelCfg {
    fn base(m_r: f64, r: f64) -> Self {
        Self { m_r, r, g_had: 3.0, half_width: 0.10, t_center_fac: 1.0, m_q_over_tcp: 0.0, gluons_in_j: true, extra_rho_dof: 0.0, m_rho_over_tcp: 7.0 }
    }

    fn w_and_d(&self, t: f64) -> (f64, f64) {
        let tcp = self.r * T_C_VIS;
        let tc = self.t_center_fac * tcp;
        let hw = self.half_width * tcp;
        let u = (t - (tc - hw)) / (2.0 * hw);
        if u <= 0.0 { (0.0, 0.0) } else if u >= 1.0 { (1.0, 0.0) } else {
            (u * u * u * (10.0 - 15.0 * u + 6.0 * u * u), 30.0 * u * u * (1.0 - u) * (1.0 - u) / (2.0 * hw))
        }
    }

    fn g_bath_and_d(&self, t: f64, bose: &StatTable, fermi: &StatTable) -> (f64, f64) {
        let tcp = self.r * T_C_VIS;
        let (w, dw) = self.w_and_d(t);
        let (fq, dfq_dx) = if self.m_q_over_tcp > 0.0 { fermi.eval(self.m_q_over_tcp * tcp / t) } else { (1.0, 0.0) };
        let dfq_dt = dfq_dx * (-self.m_q_over_tcp * tcp / (t * t));
        let g_deconf = 16.0 + 21.0 * fq;
        let dg_deconf = 21.0 * dfq_dt;

        let m_pi = self.m_r * tcp;
        let (fpi, dfpi_dx) = bose.eval(m_pi / t);
        let dfpi_dt = dfpi_dx * (-m_pi / (t * t));
        let (frho, dfrho_dt) = if self.extra_rho_dof > 0.0 {
            let mr = self.m_rho_over_tcp * tcp;
            let (v, dv) = bose.eval(mr / t);
            (v, dv * (-mr / (t * t)))
        } else { (0.0, 0.0) };

        let g_conf = self.g_had * fpi + self.extra_rho_dof * frho;
        let dg_conf = self.g_had * dfpi_dt + self.extra_rho_dof * dfrho_dt;

        let gc = w * g_deconf + (1.0 - w) * g_conf;
        let dgc = (g_deconf - g_conf) * dw + w * dg_deconf + (1.0 - w) * dg_conf;
        (2.0 + gc, dgc)
    }

    fn g_contact(&self, t: f64, bose: &StatTable, fermi: &StatTable) -> f64 {
        let tcp = self.r * T_C_VIS;
        let (w, _) = self.w_and_d(t);
        let (fq, _) = if self.m_q_over_tcp > 0.0 { fermi.eval(self.m_q_over_tcp * tcp / t) } else { (1.0, 0.0) };
        let g_dec = if self.gluons_in_j { 16.0 + 21.0 * fq } else { 21.0 * fq };
        let (fpi, _) = bose.eval(self.m_r * tcp / t);
        w * g_dec + (1.0 - w) * self.g_had * fpi
    }
}

fn run_cvode(vis: Arc<VisEos>, bose: Arc<StatTable>, fermi: Arc<StatTable>, cfg: ModelCfg, r_coup: f64) -> f64 {
    let tcp = cfg.r * T_C_VIS;
    let (s0_c, _) = vis.s_and_d(tcp);
    let (gp0_c, _) = cfg.g_bath_and_d(tcp, &bose, &fermi);
    let sp0_c = K_ENT * gp0_c * tcp.powi(3);
    let h0 = (2.0 * PI * (tcp * s0_c + tcp * sp0_c)).sqrt() / M_PL;
    // Normalize R physically when gluons_in_j == false so same R means same physical scale M:
    // scale J by 37/21 when gluons_in_j == false? NO — keep raw J(g_contact) so we see both raw R and physical M!
    let t0 = 3.0 * tcp;
    let y0 = [t0.ln(), t0.ln()];

    let eval_rhs = {
        let vis = vis.clone(); let bose = bose.clone(); let fermi = fermi.clone();
        move |y: &[f64], ydot: &mut [f64]| -> Result<(), String> {
            let t = y[0].exp(); let tp = y[1].exp();
            let (s, ds) = vis.s_and_d(t);
            let (gp, dgp) = cfg.g_bath_and_d(tp, &bose, &fermi);
            let sp = K_ENT * gp * tp.powi(3);
            let dsp = K_ENT * tp * tp * (3.0 * gp + tp * dgp);
            let gc_t = cfg.g_contact(t, &bose, &fermi);
            let gc_tp = cfg.g_contact(tp, &bose, &fermi);
            let drho = 0.75 * K_ENT * (gc_t * (-t.powi(4) * (4.0 * (y[1] - y[0])).exp_m1()) + (gc_t - gc_tp) * tp.powi(4));
            let j = r_coup * h0 * (t / tcp).powi(5) * drho;
            let h = (2.0 * PI * (t * s + tp * sp)).sqrt() / M_PL;
            ydot[0] = -(3.0 * s + j / (h * t)) / (t * ds);
            ydot[1] = -(3.0 * sp - j / (h * tp)) / (tp * dsp);
            Ok(())
        }
    };

    let eval_rhs_j = eval_rhs.clone();
    let max_step = (cfg.half_width * 0.25).clamp(0.002, 0.025);
    let mut solver = CvodeBuilder::new(Method::Bdf)
        .rtol(1e-8).atol(1e-11).max_steps(200_000).max_step(max_step).init_step(1e-5)
        .jacobian(move |_n, y, jmat: &mut DenseMat| {
            let eps = 1e-7;
            let (mut fp, mut fm) = ([0.0; 2], [0.0; 2]);
            for col in 0..2 {
                let (mut yp, mut ym) = ([y[0], y[1]], [y[0], y[1]]);
                yp[col] += eps; ym[col] -= eps;
                eval_rhs_j(&yp, &mut fp)?; eval_rhs_j(&ym, &mut fm)?;
                jmat.cols[col][0] = (fp[0] - fm[0]) / (2.0 * eps);
                jmat.cols[col][1] = (fp[1] - fm[1]) / (2.0 * eps);
            }
            Ok(())
        })
        .build(move |_n, y, ydot| eval_rhs(y, ydot), 0.0, SerialVector::from_slice(&y0))
        .unwrap();

    let ln_end = T_END.ln();
    let (mut n_prev, mut y_prev) = (0.0, y0);
    loop {
        let (n_curr, ys) = solver.solve(100.0, Task::OneStep).unwrap();
        let y_curr = [ys[0], ys[1]];
        if y_curr[0] <= ln_end {
            let (mut lo, mut hi) = (n_prev, n_curr);
            let mut ym = [0.0; 2];
            for _ in 0..50 {
                let mid = 0.5 * (lo + hi);
                if solver.get_dky(mid, 0, &mut ym).is_err() {
                    let f = (mid - n_prev) / (n_curr - n_prev);
                    ym = [y_prev[0] + f * (y_curr[0] - y_prev[0]), y_prev[1] + f * (y_curr[1] - y_prev[1])];
                }
                if ym[0] > ln_end { lo = mid; } else { hi = mid; }
            }
            let n_e = 0.5 * (lo + hi);
            let _ = solver.get_dky(n_e, 0, &mut ym);
            let te = ym[0].exp(); let tpe = ym[1].exp();
            let gs = vis.gs_and_d(te).0;
            let gp = cfg.g_bath_and_d(tpe, &bose, &fermi).0;
            let x3 = (gp * tpe.powi(3)) * (3.91 / 2.0) / gs / te.powi(3);
            return (8.0 / 7.0) * (11.0_f64 / 4.0).powf(4.0 / 3.0) * x3.powf(4.0 / 3.0);
        }
        n_prev = n_curr; y_prev = y_curr;
    }
}

fn sweep_min_and_lo(vis: Arc<VisEos>, bose: Arc<StatTable>, fermi: Arc<StatTable>, cfg: ModelCfg, thresh: f64) -> (f64, f64, Option<f64>) {
    let lrs: Vec<f64> = (0..=22).map(|k| 0.5 + 0.25 * (k as f64)).collect();
    let dns: Vec<f64> = lrs.par_iter().map(|&lr| run_cvode(vis.clone(), bose.clone(), fermi.clone(), cfg, 10.0_f64.powf(lr))).collect();
    let mut im = 0;
    for i in 1..dns.len() { if dns[i] < dns[im] { im = i; } }
    // Golden-section refine
    let mut a = if im > 0 { lrs[im - 1] } else { lrs[0] };
    let mut b = if im + 1 < lrs.len() { lrs[im + 1] } else { *lrs.last().unwrap() };
    let phi = 0.5 * (5.0_f64.sqrt() - 1.0);
    let mut c = b - phi * (b - a); let mut d = a + phi * (b - a);
    let mut fc = run_cvode(vis.clone(), bose.clone(), fermi.clone(), cfg, 10.0_f64.powf(c));
    let mut fd = run_cvode(vis.clone(), bose.clone(), fermi.clone(), cfg, 10.0_f64.powf(d));
    for _ in 0..18 {
        if fc < fd { b = d; d = c; fd = fc; c = b - phi * (b - a); fc = run_cvode(vis.clone(), bose.clone(), fermi.clone(), cfg, 10.0_f64.powf(c)); }
        else { a = c; c = d; fc = fd; d = a + phi * (b - a); fd = run_cvode(vis.clone(), bose.clone(), fermi.clone(), cfg, 10.0_f64.powf(d)); }
    }
    let min_lr = 0.5 * (a + b);
    let min_dn = fc.min(fd).min(dns[im]);
    let lr_lo = if min_dn >= thresh { None } else {
        let (mut lo, mut hi) = (lrs[0], min_lr);
        for i in 0..lrs.len() {
            if lrs[i] < min_lr && dns[i] > thresh { lo = lrs[i]; }
            else if lrs[i] <= min_lr && dns[i] <= thresh { hi = lrs[i]; break; }
        }
        for _ in 0..22 {
            let mid = 0.5 * (lo + hi);
            if run_cvode(vis.clone(), bose.clone(), fermi.clone(), cfg, 10.0_f64.powf(mid)) > thresh { lo = mid; } else { hi = mid; }
        }
        Some(0.5 * (lo + hi))
    };
    (min_dn, min_lr, lr_lo)
}

fn main() {
    let vis_b = Arc::new(VisEos::load_b(Path::new("/home/antigravity/miroir_v2/aveugle/Borsanyi2016_tableS2.txt")));
    let ss_dat = Path::new("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/8d91f377-9ff9-46bc-bf06-00215c5e94bd/scratch/external_refs/1803.01038/anc/standardmodel2018.dat");
    let vis_ss0 = Arc::new(VisEos::load_ss_dat(ss_dat, 0.0));
    let vis_ss_hi = Arc::new(VisEos::load_ss_dat(ss_dat, 1.0));
    let vis_ss_lo = Arc::new(VisEos::load_ss_dat(ss_dat, -1.0));
    let bose = Arc::new(StatTable::build(false));
    let fermi = Arc::new(StatTable::build(true));

    // === D1: Heavy-pion lattice nucleon mass beyond m_pi = 0.76 GeV ===
    // Fit physical interpolation passing through:
    //   m_pi = 0.135 -> m_N = 0.939 (physical)
    //   m_pi = 0.806 -> m_N = 1.634 (NPLQCD 1206.5219 SU(3) symmetric point; ruler gives 1.606)
    //   m_pi = 2.984 (eta_c) -> m_B = 4.796 (lattice Omega_ccc, Alexandrou et al. 2014 / Padmanath 2014; heavy-quark limit 1.5*m_pi = 4.476 + binding)
    // Model A (piecewise heavy-quark slope 3/2 above 0.76 GeV): m_N = 0.8 + m_pi + 0.5*(m_pi - 0.76)_+
    // Model B (smooth hyperbola approaching 1.5*m_pi): m_N = 0.78 + 1.5*m_pi - 0.5*m_pi / (1 + (m_pi/1.0)^2)
    //   check Model B: at 0.135 -> 0.916; better: m_N(m_pi) = 0.80 + m_pi + 0.5 * (m_pi - 0.76)^2 / ((m_pi - 0.76) + 0.5) for m_pi > 0.76
    //   check at 0.806: 1.608; at 1.093 (mr=5): 1.960 (+3.5%); at 1.379 (mr=6): 2.349 (+7.8%); at 2.984: 4.696!
    // Model C (direct heavy-quark 3/2 slope above 0.76): at 1.093 -> 2.060 (+8.8%); at 1.379 -> 2.488 (+14.2%); at 2.984 -> 4.896!
    println!("=== D1: HEAVY-PION NUCLEON MASS BEYOND m_pi = 0.76 GeV ===");
    for mr in [4.0, 5.0, 6.0] {
        let mpi = 0.176 * mr / (1.0 - 0.039 * mr);
        let tc = 0.176 + 0.039 * mpi;
        let mn_ruler = 0.8 + mpi;
        let r0_ruler = 5.03 * tc / (mn_ruler * 0.155);
        // Smooth transition to 3/2 slope (passes near NPLQCD 0.806->1.634 and Omega_ccc 2.984->4.796)
        let d = (mpi - 0.76_f64).max(0.0);
        let mn_smooth = 0.8 + mpi + 0.5 * d * d / (d + 0.5);
        let mn_kink15 = 0.8 + mpi + 0.5 * d;
        let r0_smooth = 5.03 * tc / (mn_smooth * 0.155);
        let r0_kink15 = 5.03 * tc / (mn_kink15 * 0.155);
        let (dn_rul_b, _, _) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), ModelCfg::base(mr, r0_ruler), 0.14);
        let (dn_smo_b, _, _) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), ModelCfg::base(mr, r0_smooth), 0.14);
        let (dn_knk_b, _, _) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), ModelCfg::base(mr, r0_kink15), 0.14);
        let (dn_knk_ss, _, _) = sweep_min_and_lo(vis_ss0.clone(), bose.clone(), fermi.clone(), ModelCfg::base(mr, r0_kink15), 0.14);
        println!("m_r={mr:.0}: m_pi={mpi:.3} GeV | ruler: mN={mn_ruler:.3} r0={r0_ruler:.3} dN_B={dn_rul_b:.4} | smooth3/2: mN={mn_smooth:.3} r0={r0_smooth:.3} dN_B={dn_smo_b:.4} | slope3/2: mN={mn_kink15:.3} r0={r0_kink15:.3} dN_B={dn_knk_b:.4} dN_SS={dn_knk_ss:.4}");
    }

    // === D2: T_c(0) = 0.155 GeV (and physical anchor T_c(0.135)=0.155 => T_c(0)=0.1497) instead of 0.176 GeV ===
    println!("\n=== D2: T_c(0) = 0.155 GeV (and T_c(0.135)=0.155) vs 0.176 GeV ===");
    for (label, tc0) in [("Tc(0)=0.155", 0.155_f64), ("Tc(0.135)=0.155 [Tc0=0.1497]", 0.155 - 0.039 * 0.135)] {
        println!("--- {label} ---");
        for mr in [2.0, 3.0, 4.0, 5.0, 6.0] {
            let mpi = tc0 * mr / (1.0 - 0.039 * mr);
            let tc = tc0 + 0.039 * mpi;
            let mn = 0.8 + mpi;
            let r0 = 5.03 * tc / (mn * 0.155);
            let (dn_b, _, _) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), ModelCfg::base(mr, r0), 0.14);
            let (dn_ss, _, _) = sweep_min_and_lo(vis_ss0.clone(), bose.clone(), fermi.clone(), ModelCfg::base(mr, r0), 0.14);
            println!("  m_r={mr:.0}: m_pi={mpi:.3} Tc={tc:.4} r0={r0:.3} | B min={dn_b:.5} ({}) | SS min={dn_ss:.5} ({})",
                if dn_b < 0.14 { "<0.14" } else { ">0.14 FAIL" },
                if dn_ss < 0.14 { "<0.14" } else { ">0.14 FAIL" });
        }
    }

    // === D3: Single glueball 0++ (g=1) at m_r=6.0 and 6.3 vs 3 pions, and HRG (3pi + 9rho) ===
    println!("\n=== D3: GLUEBALL ALONE (g=1) & HRG (3pi + 9rho) vs 3 PIONS ===");
    for (desc, r_val, mr, g_had, extra_rho) in [
        ("3pi baseline (coh6, r=3.42)", 3.42, 6.0, 3.0, 0.0),
        ("1 glueball m=6.0 (r=3.42)", 3.42, 6.0, 1.0, 0.0),
        ("1 glueball m=6.3 (r=3.42)", 3.42, 6.3, 1.0, 0.0),
        ("3pi + 9rho (r=3.42)", 3.42, 6.0, 3.0, 9.0),
        ("3pi baseline (m6_e0.5, r=6.84)", 3.42 / 0.5, 6.0, 3.0, 0.0),
        ("1 glueball m=6.0 (r=6.84)", 3.42 / 0.5, 6.0, 1.0, 0.0),
        ("1 glueball m=6.3 (r=6.84)", 3.42 / 0.5, 6.3, 1.0, 0.0),
        ("3pi baseline (r=5.36)", 5.36, 6.0, 3.0, 0.0),
        ("1 glueball m=6.0 (r=5.36)", 5.36, 6.0, 1.0, 0.0),
        ("1 glueball m=6.3 (r=5.36)", 5.36, 6.3, 1.0, 0.0),
    ] {
        let mut cfg = ModelCfg::base(mr, r_val);
        cfg.g_had = g_had;
        cfg.extra_rho_dof = extra_rho;
        let (dn_b, lrm_b, _) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), cfg, 0.107);
        let (dn_ss, _, _) = sweep_min_and_lo(vis_ss0.clone(), bose.clone(), fermi.clone(), cfg, 0.107);
        println!("  {:34} B min={dn_b:.5} (@lR={lrm_b:.2}) | SS min={dn_ss:.5}", desc);
    }

    // === D4: 37 DOFs vs 21 quark-only DOFs in J (massless, m_q=1.5 Tc', m_q=2.5 Tc', exact Fermi-Dirac) ===
    println!("\n=== D4: QUARKS-ONLY CONTACT (21 FD DOFs, NO GLUONS IN J) vs BASELINE (37) ===");
    for &(label, r_val) in &[("coh6 (r=3.42)", 3.42), ("m6_e0.5 (r=6.84)", 3.42 / 0.5), ("m6_e0.4 (r=8.55)", 3.42 / 0.4)] {
        let base = ModelCfg::base(6.0, r_val);
        let (dn_base, lr_base, lo_base) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), base, 0.107);

        let mut q21_m0 = base; q21_m0.gluons_in_j = false;
        let (dn_21, lr_21, lo_21) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), q21_m0, 0.107);

        let mut p5_glu = base; p5_glu.m_q_over_tcp = 1.5; p5_glu.gluons_in_j = true;
        let (dn_p5g, lr_p5g, lo_p5g) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), p5_glu, 0.107);

        let mut p5_qonly = base; p5_qonly.m_q_over_tcp = 1.5; p5_qonly.gluons_in_j = false;
        let (dn_p5q, lr_p5q, lo_p5q) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), p5_qonly, 0.107);

        let mut q25_qonly = base; q25_qonly.m_q_over_tcp = 2.5; q25_qonly.gluons_in_j = false;
        let (dn_25q, lr_25q, lo_25q) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), q25_qonly, 0.107);

        // Compute effective shift in M_max! Note: in J_model = R * H0 * (T/Tc')^5 * (3/4 K g_contact),
        // physical M^4 = (15552/pi^5) / [(4*3/4 K g_c_ref) * R], so if g_c_ref changes from 37 -> 21,
        // M(R) scales as (37 / 21)^(1/4) * R^(-1/4) => M_max_ratio = (37/21)^0.25 * 10^(-(lo_new - lo_base)/4)!
        let m_shift = |lo_new: Option<f64>, g_ref: f64| -> String {
            match (lo_base, lo_new) {
                (Some(lb), Some(ln)) => format!("{:+.2}%", ((37.0 / g_ref).powf(0.25) * 10.0_f64.powf(-(ln - lb) / 4.0) - 1.0) * 100.0),
                _ => "n/a".into(),
            }
        };
        println!("--- {label} (B) ---");
        println!("  baseline (37, mq=0):      min={dn_base:.5} (@lR={lr_base:.2}) lo0107={:?}", lo_base);
        println!("  quarks-only (21, mq=0):   min={dn_21:.5} ({:+.2}%) (@lR={lr_21:.2}) lo0107={:?} dMmax={}", (dn_21/dn_base-1.0)*100.0, lo_21, m_shift(lo_21, 21.0));
        println!("  FD mq=1.5 + gluons in J:  min={dn_p5g:.5} ({:+.2}%) (@lR={lr_p5g:.2}) lo0107={:?} dMmax={}", (dn_p5g/dn_base-1.0)*100.0, lo_p5g, m_shift(lo_p5g, 37.0));
        println!("  FD mq=1.5 quarks-only J:  min={dn_p5q:.5} ({:+.2}%) (@lR={lr_p5q:.2}) lo0107={:?} dMmax={}", (dn_p5q/dn_base-1.0)*100.0, lo_p5q, m_shift(lo_p5q, 21.0));
        println!("  FD mq=2.5 quarks-only J:  min={dn_25q:.5} ({:+.2}%) (@lR={lr_25q:.2}) lo0107={:?} dMmax={}", (dn_25q/dn_base-1.0)*100.0, lo_25q, m_shift(lo_25q, 21.0));
    }

    // === D5: Transition width (20% down to 0.5% = latent-heat plateau) & supercooling ===
    println!("\n=== D5: TRANSITION WIDTH & SUPERCOOLING (B, m_r=6, r=6.84 [eta=0.5]) ===");
    let r_d5 = 3.42 / 0.5;
    for &(label, hw, tcf) in &[
        ("half-width 20% (smooth)", 0.20, 1.00),
        ("half-width 10% (baseline)", 0.10, 1.00),
        ("half-width 5%", 0.05, 1.00),
        ("half-width 2%", 0.02, 1.00),
        ("half-width 0.5% (1st-order plateau)", 0.005, 1.00),
        ("supercooling 10% (center 0.90 Tc', hw 2%)", 0.02, 0.90),
        ("supercooling 20% (center 0.80 Tc', hw 2%)", 0.02, 0.80),
    ] {
        let mut cfg = ModelCfg::base(6.0, r_d5);
        cfg.half_width = hw;
        cfg.t_center_fac = tcf;
        let (dn, lr, lo) = sweep_min_and_lo(vis_b.clone(), bose.clone(), fermi.clone(), cfg, 0.107);
        println!("  {:42} min={dn:.5} (@lR={lr:.2}) lo0107={:?}", label, lo);
    }

    // === D7: Official SS standardmodel2018.dat +/- 1 sigma propagated onto MIR4 ===
    println!("\n=== D7: SAIKAWA-SHIRAI 2018 +/-1 SIGMA UNCERTAINTY PROPAGATED TO MIR4 ===");
    for t in [0.5, 0.8, 1.0, 1.2, 1.5, 2.0] {
        let g0 = vis_ss0.gs_and_d(t).0;
        let gp = vis_ss_hi.gs_and_d(t).0;
        let gm = vis_ss_lo.gs_and_d(t).0;
        println!("  T={t:.2} GeV: g_s = {g0:.3} +/- {:.3} ({:.2}%)", 0.5*(gp-gm), 0.5*(gp-gm)/g0*100.0);
    }
    println!("{:4} {:4} {:6} | {:8} {:8} {:8} | {:10} {:10} {:10}",
        "m_r", "eta", "Tcp", "SS-1sig", "SS_cent", "SS+1sig", "pass(-1s)", "pass(0)", "pass(+1s)");
    for &(mr, r0) in &[(4.0, 4.14), (5.0, 3.75), (6.0, 3.42)] {
        for &eta in &[0.6, 0.5, 0.4, 0.3] {
            let r = r0 / eta;
            let cfg = ModelCfg::base(mr, r);
            let (dm, _, lom) = sweep_min_and_lo(vis_ss_lo.clone(), bose.clone(), fermi.clone(), cfg, 0.107);
            let (d0, _, lo0) = sweep_min_and_lo(vis_ss0.clone(), bose.clone(), fermi.clone(), cfg, 0.107);
            let (dp, _, lop) = sweep_min_and_lo(vis_ss_hi.clone(), bose.clone(), fermi.clone(), cfg, 0.107);
            println!("{:4.0} {:4.1} {:6.3} | {:8.5} {:8.5} {:8.5} | {:10} {:10} {:10}",
                mr, eta, r * T_C_VIS, dm, d0, dp,
                if lom.is_some() { format!("YES({:.2})", lom.unwrap()) } else { "NO".into() },
                if lo0.is_some() { format!("YES({:.2})", lo0.unwrap()) } else { "NO".into() },
                if lop.is_some() { format!("YES({:.2})", lop.unwrap()) } else { "NO".into() });
        }
    }
}
