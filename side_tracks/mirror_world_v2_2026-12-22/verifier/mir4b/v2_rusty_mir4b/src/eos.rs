use std::f64::consts::PI;
use std::fs;
use std::path::Path;

pub const M_PL: f64 = 1.22e19; // GeV
pub const T_C_VIS: f64 = 0.155; // GeV
pub const K_ENTROPY: f64 = 2.0 * PI * PI / 45.0;

/// Fast O(n) not-a-knot cubic spline matching scipy.interpolate.CubicSpline(bc_type='not-a-knot').
#[derive(Clone, Debug)]
pub struct CubicSpline {
    x: Vec<f64>,
    a: Vec<f64>,
    b: Vec<f64>,
    c: Vec<f64>,
    d: Vec<f64>,
}

impl CubicSpline {
    pub fn new(x: Vec<f64>, y: Vec<f64>) -> Self {
        let n = x.len();
        assert!(n >= 4 && y.len() == n, "need at least 4 knots for not-a-knot spline");
        let mut h = vec![0.0; n - 1];
        for i in 0..(n - 1) {
            h[i] = x[i + 1] - x[i];
            assert!(h[i] > 0.0, "knots must be strictly increasing");
        }
        // Reduce not-a-knot system to strictly diagonally dominant (n-2)x(n-2) tridiagonal system
        // for m_1 .. m_{n-2}:
        //   m_0 = ((h0+h1)/h1) m_1 - (h0/h1) m_2
        //   m_{n-1} = ((h_{n-3}+h_{n-2})/h_{n-3}) m_{n-2} - (h_{n-2}/h_{n-3}) m_{n-3}
        let k = n - 2;
        let mut dl = vec![0.0; k];
        let mut dm = vec![0.0; k];
        let mut du = vec![0.0; k];
        let mut rhs = vec![0.0; k];

        for j in 0..k {
            let i = j + 1; // interior node index 1..n-1
            dl[j] = h[i - 1];
            dm[j] = 2.0 * (h[i - 1] + h[i]);
            du[j] = h[i];
            rhs[j] = 6.0 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1]);
        }

        // Substitute m_0 into j = 0 (i = 1)
        dm[0] += h[0] * (h[0] + h[1]) / h[1];
        du[0] -= h[0] * h[0] / h[1];
        dl[0] = 0.0;

        // Substitute m_{n-1} into j = k-1 (i = n-2)
        dl[k - 1] -= h[n - 2] * h[n - 2] / h[n - 3];
        dm[k - 1] += h[n - 2] * (h[n - 3] + h[n - 2]) / h[n - 3];
        du[k - 1] = 0.0;

        // Thomas algorithm on strictly diagonally dominant system
        for j in 1..k {
            let w = dl[j] / dm[j - 1];
            dm[j] -= w * du[j - 1];
            rhs[j] -= w * rhs[j - 1];
        }
        let mut m = vec![0.0; n];
        m[n - 2] = rhs[k - 1] / dm[k - 1];
        for j in (0..(k - 1)).rev() {
            m[j + 1] = (rhs[j] - du[j] * m[j + 2]) / dm[j];
        }
        m[0] = ((h[0] + h[1]) * m[1] - h[0] * m[2]) / h[1];
        m[n - 1] = ((h[n - 3] + h[n - 2]) * m[n - 2] - h[n - 2] * m[n - 3]) / h[n - 3];

        let mut a = vec![0.0; n - 1];
        let mut b = vec![0.0; n - 1];
        let mut c = vec![0.0; n - 1];
        let mut d = vec![0.0; n - 1];
        for i in 0..(n - 1) {
            a[i] = y[i];
            b[i] = (y[i + 1] - y[i]) / h[i] - h[i] * (2.0 * m[i] + m[i + 1]) / 6.0;
            c[i] = m[i] / 2.0;
            d[i] = (m[i + 1] - m[i]) / (6.0 * h[i]);
        }
        Self { x, a, b, c, d }
    }

    pub fn eval_val_deriv(&self, xv: f64) -> (f64, f64) {
        let n = self.x.len();
        let idx = if xv <= self.x[0] {
            0
        } else if xv >= self.x[n - 1] {
            n - 2
        } else {
            let mut lo = 0;
            let mut hi = n - 1;
            while hi - lo > 1 {
                let mid = (lo + hi) / 2;
                if self.x[mid] <= xv {
                    lo = mid;
                } else {
                    hi = mid;
                }
            }
            lo
        };
        let dx = xv - self.x[idx];
        let val = self.a[idx] + dx * (self.b[idx] + dx * (self.c[idx] + dx * self.d[idx]));
        let der = self.b[idx] + dx * (2.0 * self.c[idx] + 3.0 * dx * self.d[idx]);
        (val, der)
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum TableKind {
    B,
    SS,
    SSAnc,
}

#[derive(Clone, Debug)]
pub struct VisibleEos {
    pub kind: TableKind,
    pub label: String,
    b_grho: Option<CubicSpline>,
    b_ratio: Option<CubicSpline>,
    ss_a: Vec<f64>,
    ss_b: Vec<f64>,
    ss_c: Vec<f64>,
    ss_d: Vec<f64>,
    anc_gs: Option<CubicSpline>,
}

impl VisibleEos {
    pub fn load_borsanyi(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("failed to read Borsanyi table");
        let mut x = Vec::new();
        let mut gr = Vec::new();
        let mut rat = Vec::new();
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') {
                continue;
            }
            let parts: Vec<f64> = s
                .split_whitespace()
                .map(|w| w.parse::<f64>().expect("float parse"))
                .collect();
            if parts.len() >= 3 {
                x.push(parts[0]);
                gr.push(parts[1]);
                rat.push(parts[2]);
            }
        }
        Self {
            kind: TableKind::B,
            label: "B".to_string(),
            b_grho: Some(CubicSpline::new(x.clone(), gr)),
            b_ratio: Some(CubicSpline::new(x, rat)),
            ss_a: vec![],
            ss_b: vec![],
            ss_c: vec![],
            ss_d: vec![],
            anc_gs: None,
        }
    }

    pub fn load_ss(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("failed to read SS table");
        let (mut a, mut b, mut c, mut d) = (vec![], vec![], vec![], vec![]);
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') {
                continue;
            }
            let parts: Vec<f64> = s
                .split_whitespace()
                .map(|w| w.parse::<f64>().expect("float parse"))
                .collect();
            if parts.len() >= 4 {
                a.push(parts[0]);
                b.push(parts[1]);
                c.push(parts[2]);
                d.push(parts[3]);
            }
        }
        Self {
            kind: TableKind::SS,
            label: "SS".to_string(),
            b_grho: None,
            b_ratio: None,
            ss_a: a,
            ss_b: b,
            ss_c: c,
            ss_d: d,
            anc_gs: None,
        }
    }

    pub fn load_ss_anc(path: &Path, sigma_shift: f64, label: &str) -> Self {
        let txt = fs::read_to_string(path).expect("failed to read standardmodel2018.dat");
        let mut lnt = Vec::new();
        let mut gs = Vec::new();
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') {
                continue;
            }
            let parts: Vec<f64> = s
                .split_whitespace()
                .map(|w| w.parse::<f64>().expect("float parse"))
                .collect();
            if parts.len() >= 5 && parts[0] >= 1e-4 && parts[0] <= 200.0 {
                lnt.push(parts[0].ln());
                gs.push(parts[3] + sigma_shift * parts[4]);
            }
        }
        Self {
            kind: TableKind::SSAnc,
            label: label.to_string(),
            b_grho: None,
            b_ratio: None,
            ss_a: vec![],
            ss_b: vec![],
            ss_c: vec![],
            ss_d: vec![],
            anc_gs: Some(CubicSpline::new(lnt, gs)),
        }
    }

    fn eval_ss_branch(&self, t: f64, hi_branch: bool) -> (f64, f64) {
        let lt = t.ln();
        if hi_branch {
            // Eq. (C.1)-(C.2) for T >= 0.12 GeV
            let (mut p_c, mut dp_c) = (0.0, 0.0);
            let (mut p_d, mut dp_d) = (0.0, 0.0);
            let mut pow = 1.0;
            for i in 0..self.ss_c.len() {
                p_c += self.ss_c[i] * pow;
                p_d += self.ss_d[i] * pow;
                if i > 0 {
                    dp_c += (i as f64) * self.ss_c[i] * (pow / lt);
                    dp_d += (i as f64) * self.ss_d[i] * (pow / lt);
                }
                pow *= lt;
            }
            let ratio_ge_gs = 1.0 + p_c / p_d;
            let dratio_dlt = (dp_c * p_d - p_c * dp_d) / (p_d * p_d);
            // g_rho(T) from Eq. (C.1)
            let (mut num, mut dnum) = (0.0, 0.0);
            let (mut den, mut dden) = (0.0, 0.0);
            let mut p2 = 1.0;
            for i in 0..self.ss_a.len() {
                num += self.ss_a[i] * p2;
                den += self.ss_b[i] * p2;
                if i > 0 {
                    dnum += (i as f64) * self.ss_a[i] * (p2 / lt);
                    dden += (i as f64) * self.ss_b[i] * (p2 / lt);
                }
                p2 *= lt;
            }
            let grho = num / den;
            let dgrho_dlt = (dnum * den - num * dden) / (den * den);
            let gs = grho / ratio_ge_gs;
            let dgs_dlt = (dgrho_dlt * ratio_ge_gs - grho * dratio_dlt) / (ratio_ge_gs * ratio_ge_gs);
            (gs, dgs_dlt / t)
        } else {
            Self::gs_ss_lo(t)
        }
    }

    fn gs_ss_lo(t_gev: f64) -> (f64, f64) {
        #[inline]
        fn poly_exp(x: f64, c0: f64, c1: f64, c2: f64, c3: f64) -> (f64, f64) {
            let e = (-c0 * x).exp();
            let p = 1.0 + x * (c1 + x * (c2 + x * c3));
            let dp = c1 + x * (2.0 * c2 + 3.0 * x * c3);
            let val = e * p;
            let dval_dx = e * (dp - c0 * p);
            (val, dval_dx)
        }
        let fs = |m: f64| -> (f64, f64) {
            let x = m / t_gev;
            let (v, dv_dx) = poly_exp(x, 1.04190, 1.03400, 0.456426, 0.0595248);
            (v, dv_dx * (-x / t_gev))
        };
        let bs = |m: f64| -> (f64, f64) {
            let x = m / t_gev;
            let (v, dv_dx) = poly_exp(x, 1.03365, 1.03397, 0.342548, 0.0506182);
            (v, dv_dx * (-x / t_gev))
        };
        let sfit = |m: f64| -> (f64, f64) {
            let x = m / t_gev;
            let (v, dv_dx) = poly_exp(x, 1.0419, 1.034, 0.456426, 0.0595249);
            (1.0 + 1.75 * v, 1.75 * dv_dx * (-x / t_gev))
        };

        let mut g = 2.008;
        let mut dg = 0.0;
        let terms: [(f64, (f64, f64)); 9] = [
            (1.923, sfit(5.11e-4)),
            (3.442, fs(5.11e-4)),
            (3.468, fs(0.1056)),
            (1.034, bs(0.135)),
            (2.068, bs(0.140)),
            (4.16, bs(0.5)),
            (30.55, bs(0.77)),
            (90.0, bs(1.2)),
            (6209.0, bs(2.0)),
        ];
        for (w, (v, dv)) in terms {
            g += w * v;
            dg += w * dv;
        }
        (g, dg)
    }

    pub fn gs_and_deriv_ss_branch(&self, t: f64, hi_branch: bool) -> (f64, f64) {
        self.eval_ss_branch(t, hi_branch)
    }

    pub fn gs_and_deriv(&self, t: f64) -> (f64, f64) {
        match self.kind {
            TableKind::B => {
                let lt = (t * 1000.0).log10();
                let (gr, dgr) = self.b_grho.as_ref().unwrap().eval_val_deriv(lt);
                let (rat, drat) = self.b_ratio.as_ref().unwrap().eval_val_deriv(lt);
                let g = gr / rat;
                let dg_dlt = (dgr * rat - gr * drat) / (rat * rat);
                (g, dg_dlt / (t * 10.0_f64.ln()))
            }
            TableKind::SS => self.eval_ss_branch(t, t >= 0.12),
            TableKind::SSAnc => {
                let (g, dg_dlnt) = self.anc_gs.as_ref().unwrap().eval_val_deriv(t.ln());
                (g, dg_dlnt / t)
            }
        }
    }

    pub fn gs(&self, t: f64) -> f64 {
        self.gs_and_deriv(t).0
    }

    pub fn s_and_deriv(&self, t: f64) -> (f64, f64) {
        let (g, dg) = self.gs_and_deriv(t);
        let t2 = t * t;
        (K_ENTROPY * g * t2 * t, K_ENTROPY * t2 * (3.0 * g + t * dg))
    }

    pub fn s_and_deriv_ss_branch(&self, t: f64, hi_branch: bool) -> (f64, f64) {
        let (g, dg) = self.gs_and_deriv_ss_branch(t, hi_branch);
        let t2 = t * t;
        (K_ENTROPY * g * t2 * t, K_ENTROPY * t2 * (3.0 * g + t * dg))
    }

    pub fn invert_s_ss_branch(&self, s_target: f64, high: bool) -> f64 {
        let ln_target = s_target.ln();
        let mut lo = if high { 0.05_f64.ln() } else { 1e-5_f64.ln() };
        let mut hi = if high { 1e4_f64.ln() } else { 0.25_f64.ln() };
        let mut lt = 0.12_f64.ln();
        for _ in 0..60 {
            let t = lt.exp();
            let (s, ds) = self.s_and_deriv_ss_branch(t, high);
            let f = s.ln() - ln_target;
            if f.abs() < 1e-15 {
                return t;
            }
            if f < 0.0 {
                lo = lt;
            } else {
                hi = lt;
            }
            let der = t * ds / s;
            let cand = lt - f / der;
            lt = if cand > lo && cand < hi { cand } else { 0.5 * (lo + hi) };
        }
        lt.exp()
    }
}

fn exact_s_factor(x: f64, fermion: bool) -> (f64, f64) {
    if x <= 0.0 {
        return (1.0, 0.0);
    }
    if x > 80.0 {
        return (0.0, 0.0);
    }
    let (gl_x, gl_w) = gauss_legendre(48);
    let norm = if fermion {
        45.0 / (4.0 * PI.powi(4) * 0.875)
    } else {
        45.0 / (4.0 * PI.powi(4))
    };
    let sgn = if fermion { 1.0 } else { -1.0 };
    let c = 4.0;
    let (mut sv, mut sd) = (0.0, 0.0);
    for (&z, &w) in gl_x.iter().zip(gl_w.iter()) {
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
        let denom = 1.0 + sgn * em;
        let occ = em / denom;
        let g = e + u2 / (3.0 * e);
        let dg = 1.0 - u2 / (3.0 * e * e);
        let docc = -occ / denom;
        sv += w * jac * u * e * g * occ;
        sd += w * jac * x * u * (dg * occ + g * docc);
    }
    (norm * sv, norm * sd)
}

#[derive(Clone, Debug)]
pub struct BoseTable {
    x_max: f64,
    dx: f64,
    vals: Vec<f64>,
    ders: Vec<f64>,
}

impl BoseTable {
    pub fn build() -> Self {
        let n = 4000usize;
        let x_max = 80.0;
        let dx = x_max / (n as f64);
        let (gl_x, gl_w) = gauss_legendre(64);
        let norm = 45.0 / (4.0 * PI.powi(4));
        let mut vals = Vec::with_capacity(n + 1);
        let mut ders = Vec::with_capacity(n + 1);
        for i in 0..=n {
            let x = (i as f64) * dx;
            if x == 0.0 {
                vals.push(1.0);
                ders.push(0.0);
                continue;
            }
            let c = 4.0;
            let (mut sv, mut sd) = (0.0, 0.0);
            for (&z, &w) in gl_x.iter().zip(gl_w.iter()) {
                let omz = 1.0 - z;
                let s = c * (1.0 + z) / omz;
                let jac = 2.0 * c / (omz * omz);
                let e = x + s;
                if e > 600.0 {
                    continue;
                }
                let u2 = s * (s + 2.0 * x);
                let u = u2.sqrt();
                let em = (-e).exp();
                let denom = 1.0 - em;
                let bose = em / denom;
                let inv_e = 1.0 / e;
                let g = e + u2 * inv_e / 3.0;
                let dg = 1.0 - u2 * inv_e * inv_e / 3.0;
                let dbose = -bose / denom;
                sv += w * jac * u * e * g * bose;
                sd += w * jac * x * u * (dg * bose + g * dbose);
            }
            vals.push(norm * sv);
            ders.push(norm * sd);
        }
        Self { x_max, dx, vals, ders }
    }

    #[inline]
    pub fn eval_val_deriv(&self, x: f64) -> (f64, f64) {
        if x <= 0.0 {
            return (1.0, 0.0);
        }
        if x >= self.x_max {
            return (0.0, 0.0);
        }
        let pos = x / self.dx;
        let idx = (pos as usize).min(self.vals.len() - 2);
        let t = pos - (idx as f64);
        let h = self.dx;
        let y0 = self.vals[idx];
        let y1 = self.vals[idx + 1];
        let m0 = self.ders[idx] * h;
        let m1 = self.ders[idx + 1] * h;
        let t2 = t * t;
        let t3 = t2 * t;
        let val = (2.0 * t3 - 3.0 * t2 + 1.0) * y0
            + (t3 - 2.0 * t2 + t) * m0
            + (-2.0 * t3 + 3.0 * t2) * y1
            + (t3 - t2) * m1;
        let dval = ((6.0 * t2 - 6.0 * t) * y0
            + (3.0 * t2 - 4.0 * t + 1.0) * m0
            + (-6.0 * t2 + 6.0 * t) * y1
            + (3.0 * t2 - 2.0 * t) * m1)
            / h;
        (val.max(0.0), dval)
    }
}

pub fn gauss_legendre(n: usize) -> (Vec<f64>, Vec<f64>) {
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

#[derive(Clone, Copy, Debug)]
pub struct DarkParams {
    pub m_r: f64,
    pub r: f64,
    pub t_cp: f64,
    pub m_pi: f64,
    pub g_qgp_entropy: f64, // 37.0 (quarks + gluons in dark entropy)
    pub g_qgp_contact: f64, // 21.0 in MIR4b (quarks only in rho_c), 37.0 in MIR4
    pub g_had: f64,         // 3.0 (3 pions)
    pub t_center_fac: f64,  // 1.0 normally, 0.80 for 20% supercooling
}

impl DarkParams {
    pub fn mir4b(m_r: f64, r: f64) -> Self {
        let t_cp = r * T_C_VIS;
        Self {
            m_r,
            r,
            t_cp,
            m_pi: m_r * t_cp,
            g_qgp_entropy: 37.0,
            g_qgp_contact: 21.0,
            g_had: 3.0,
            t_center_fac: 1.0,
        }
    }

    pub fn mir4(m_r: f64, r: f64) -> Self {
        let mut p = Self::mir4b(m_r, r);
        p.g_qgp_contact = 37.0;
        p
    }

    #[inline]
    pub fn w_and_deriv(&self, t: f64) -> (f64, f64) {
        let tc_eff = self.t_center_fac * self.t_cp;
        let hw = 0.1 * self.t_cp;
        let u_raw = (t - (tc_eff - hw)) / (2.0 * hw);
        if u_raw <= 0.0 {
            (0.0, 0.0)
        } else if u_raw >= 1.0 {
            (1.0, 0.0)
        } else {
            let u = u_raw;
            let w = u * u * u * (10.0 - 15.0 * u + 6.0 * u * u);
            let dw = 30.0 * u * u * (1.0 - u) * (1.0 - u) / (2.0 * hw);
            (w, dw)
        }
    }

    /// Dark entropy degrees of freedom (excluding 2 for dark photon): 37 above T_c', 3 f(m_pi/T) below.
    #[inline]
    pub fn gc_entropy_and_deriv(&self, t: f64, bose: &BoseTable) -> (f64, f64) {
        let (w, dw) = self.w_and_deriv(t);
        let x = self.m_pi / t;
        let (fx, dfx_dx) = bose.eval_val_deriv(x);
        let dfx_dt = dfx_dx * (-x / t);
        let gc = self.g_qgp_entropy * w + self.g_had * (1.0 - w) * fx;
        let dgc = (self.g_qgp_entropy - self.g_had * fx) * dw + self.g_had * (1.0 - w) * dfx_dt;
        (gc, dgc)
    }

    /// Contact degrees of freedom in rho_c: 21 (quarks) above T_c' in MIR4b, 3 f(m_pi/T) below.
    #[inline]
    pub fn gc_contact_and_deriv(&self, t: f64, bose: &BoseTable) -> (f64, f64) {
        let (w, dw) = self.w_and_deriv(t);
        let x = self.m_pi / t;
        let (fx, dfx_dx) = bose.eval_val_deriv(x);
        let dfx_dt = dfx_dx * (-x / t);
        let gc = self.g_qgp_contact * w + self.g_had * (1.0 - w) * fx;
        let dgc = (self.g_qgp_contact - self.g_had * fx) * dw + self.g_had * (1.0 - w) * dfx_dt;
        (gc, dgc)
    }

    #[inline]
    pub fn sp_and_deriv(&self, tp: f64, bose: &BoseTable) -> (f64, f64) {
        let (gc, dgc) = self.gc_entropy_and_deriv(tp, bose);
        let gp = 2.0 + gc;
        let tp2 = tp * tp;
        let s = K_ENTROPY * gp * tp2 * tp;
        let ds = K_ENTROPY * tp2 * (3.0 * gp + tp * dgc);
        (s, ds)
    }
}
