use std::f64::consts::PI;
use std::fs;
use std::path::Path;

pub const M_PL: f64 = 1.22e19; // GeV
pub const T_C_VIS: f64 = 0.155; // GeV
pub const K_ENTROPY: f64 = 2.0 * PI * PI / 45.0;

/// Not-a-knot cubic spline matching scipy.interpolate.CubicSpline(bc_type='not-a-knot').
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
        // Solve for second derivatives m_i = S''(x_i), i = 0..n
        // Interior equations (i = 1..n-1):
        // h_{i-1} m_{i-1} + 2(h_{i-1} + h_i) m_i + h_i m_{i+1} = 6[(y_{i+1}-y_i)/h_i - (y_i-y_{i-1})/h_{i-1}]
        // Not-a-knot at x_1: (m_1 - m_0)/h_0 = (m_2 - m_1)/h_1 => h_1 m_0 - (h_0 + h_1) m_1 + h_0 m_2 = 0
        // Not-a-knot at x_{n-2}: h_{n-2} m_{n-3} - (h_{n-3} + h_{n-2}) m_{n-2} + h_{n-3} m_{n-1} = 0
        let mut mat = vec![vec![0.0; n]; n];
        let mut rhs = vec![0.0; n];

        mat[0][0] = h[1];
        mat[0][1] = -(h[0] + h[1]);
        mat[0][2] = h[0];
        rhs[0] = 0.0;

        for i in 1..(n - 1) {
            mat[i][i - 1] = h[i - 1];
            mat[i][i] = 2.0 * (h[i - 1] + h[i]);
            mat[i][i + 1] = h[i];
            rhs[i] = 6.0 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1]);
        }

        mat[n - 1][n - 3] = h[n - 2];
        mat[n - 1][n - 2] = -(h[n - 3] + h[n - 2]);
        mat[n - 1][n - 1] = h[n - 3];
        rhs[n - 1] = 0.0;

        let m = solve_dense(mat, rhs);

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

fn solve_dense(mut a: Vec<Vec<f64>>, mut b: Vec<f64>) -> Vec<f64> {
    let n = b.len();
    for k in 0..n {
        let mut piv = k;
        let mut max_v = a[k][k].abs();
        for i in (k + 1)..n {
            if a[i][k].abs() > max_v {
                max_v = a[i][k].abs();
                piv = i;
            }
        }
        a.swap(k, piv);
        b.swap(k, piv);
        let akk = a[k][k];
        for i in (k + 1)..n {
            let f = a[i][k] / akk;
            for j in k..n {
                a[i][j] -= f * a[k][j];
            }
            b[i] -= f * b[k];
        }
    }
    let mut x = vec![0.0; n];
    for i in (0..n).rev() {
        let mut sum = b[i];
        for j in (i + 1)..n {
            sum -= a[i][j] * x[j];
        }
        x[i] = sum / a[i][i];
    }
    x
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum TableKind {
    B,
    SS,
}

impl TableKind {
    pub fn name(&self) -> &'static str {
        match self {
            TableKind::B => "B",
            TableKind::SS => "SS",
        }
    }
}

#[derive(Clone, Debug)]
pub struct VisibleEos {
    pub kind: TableKind,
    b_gr: Option<CubicSpline>,
    b_rat: Option<CubicSpline>,
    ss_a: [f64; 12],
    ss_b: [f64; 12],
    ss_c: [f64; 12],
    ss_d: [f64; 12],
    ss_s_hi_120: f64,
}

impl VisibleEos {
    pub fn load_borsanyi(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("read Borsanyi2016_tableS2.txt");
        let mut x = Vec::new();
        let mut gr = Vec::new();
        let mut rat = Vec::new();
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') {
                continue;
            }
            let p: Vec<f64> = s
                .split_whitespace()
                .map(|w| w.parse::<f64>().unwrap())
                .collect();
            x.push(p[0]);
            gr.push(p[1]);
            rat.push(p[2]);
        }
        Self {
            kind: TableKind::B,
            b_gr: Some(CubicSpline::new(x.clone(), gr)),
            b_rat: Some(CubicSpline::new(x, rat)),
            ss_a: [0.0; 12],
            ss_b: [0.0; 12],
            ss_c: [0.0; 12],
            ss_d: [0.0; 12],
            ss_s_hi_120: 0.0,
        }
    }

    pub fn load_ss(path: &Path) -> Self {
        let txt = fs::read_to_string(path).expect("read SS2018_table1.txt");
        let mut a = [0.0; 12];
        let mut b = [0.0; 12];
        let mut c = [0.0; 12];
        let mut d = [0.0; 12];
        let mut idx = 0;
        for line in txt.lines() {
            let s = line.trim();
            if s.is_empty() || s.starts_with('#') {
                continue;
            }
            let p: Vec<f64> = s
                .split_whitespace()
                .map(|w| w.parse::<f64>().unwrap())
                .collect();
            a[idx] = p[0];
            b[idx] = p[1];
            c[idx] = p[2];
            d[idx] = p[3];
            idx += 1;
        }
        assert_eq!(idx, 12, "expected 12 rows in SS2018_table1.txt");
        let mut eos = Self {
            kind: TableKind::SS,
            b_gr: None,
            b_rat: None,
            ss_a: a,
            ss_b: b,
            ss_c: c,
            ss_d: d,
            ss_s_hi_120: 0.0,
        };
        let (gs_120, _) = eos.gs_ss_hi(0.12);
        eos.ss_s_hi_120 = K_ENTROPY * gs_120 * 0.12_f64.powi(3);
        eos
    }

    fn gs_ss_hi(&self, t_gev: f64) -> (f64, f64) {
        // t = ln(T/GeV)
        let t = t_gev.ln();
        let mut na = 0.0;
        let mut dna = 0.0;
        let mut db = 0.0;
        let mut ddb = 0.0;
        let mut nc = 0.0;
        let mut dnc = 0.0;
        let mut dd = 0.0;
        let mut ddd = 0.0;
        let mut tp = 1.0;
        for i in 0..12 {
            na += self.ss_a[i] * tp;
            db += self.ss_b[i] * tp;
            nc += self.ss_c[i] * tp;
            dd += self.ss_d[i] * tp;
            if i > 0 {
                let dtp = (i as f64) * t.powi((i - 1) as i32);
                dna += self.ss_a[i] * dtp;
                ddb += self.ss_b[i] * dtp;
                dnc += self.ss_c[i] * dtp;
                ddd += self.ss_d[i] * dtp;
            }
            tp *= t;
        }
        let gr = na / db;
        let dgr_dt = (dna * db - na * ddb) / (db * db);
        let rat = 1.0 + nc / dd;
        let drat_dt = (dnc * dd - nc * ddd) / (dd * dd);
        let gs = gr / rat;
        let dgs_dt = (dgr_dt * rat - gr * drat_dt) / (rat * rat);
        // dgs/dT = (dgs/dt) / T
        (gs, dgs_dt / t_gev)
    }

    fn gs_ss_lo(t_gev: f64) -> (f64, f64) {
        // Saikawa & Shirai 2018 Eq. (C.4)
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

    /// Returns (g_s(T), dg_s/dT) for T in GeV.
    pub fn gs_and_deriv(&self, t_gev: f64) -> (f64, f64) {
        match self.kind {
            TableKind::B => {
                let lt = (t_gev * 1000.0).log10();
                let (gr, dgr_dlt) = self.b_gr.as_ref().unwrap().eval_val_deriv(lt);
                let (rat, drat_dlt) = self.b_rat.as_ref().unwrap().eval_val_deriv(lt);
                let gs = gr / rat;
                let dgs_dlt = (dgr_dlt * rat - gr * drat_dlt) / (rat * rat);
                let dgs_dt = dgs_dlt / (t_gev * 10.0_f64.ln());
                (gs, dgs_dt)
            }
            TableKind::SS => {
                if t_gev >= 0.12 {
                    self.gs_ss_hi(t_gev)
                } else {
                    Self::gs_ss_lo(t_gev)
                }
            }
        }
    }

    pub fn gs(&self, t_gev: f64) -> f64 {
        self.gs_and_deriv(t_gev).0
    }

    /// Returns (s(T), ds/dT) for T in GeV.
    pub fn s_and_deriv(&self, t_gev: f64) -> (f64, f64) {
        let (gs, dgs) = self.gs_and_deriv(t_gev);
        let t2 = t_gev * t_gev;
        let t3 = t2 * t_gev;
        let s = K_ENTROPY * gs * t3;
        let ds = K_ENTROPY * t2 * (3.0 * gs + t_gev * dgs);
        (s, ds)
    }

    /// Explicit high/low branch for SS so segment integration never crosses the 0.12 GeV piece boundary.
    pub fn s_and_deriv_ss_branch(&self, t_gev: f64, high: bool) -> (f64, f64) {
        let (gs, dgs) = if high {
            self.gs_ss_hi(t_gev)
        } else {
            Self::gs_ss_lo(t_gev)
        };
        let t2 = t_gev * t_gev;
        let t3 = t2 * t_gev;
        let s = K_ENTROPY * gs * t3;
        let ds = K_ENTROPY * t2 * (3.0 * gs + t_gev * dgs);
        (s, ds)
    }

    /// Invert s(T) = s_target on a specific SS branch (high or low) to machine precision.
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
            if f < 0.0 { lo = lt; } else { hi = lt; }
            let der = t * ds / s;
            let cand = lt - f / der;
            lt = if cand > lo && cand < hi { cand } else { 0.5 * (lo + hi) };
        }
        lt.exp()
    }

    /// Invert s(T) = s_target to machine precision using safeguarded Newton in ln(T).
    pub fn invert_s(&self, s_target: f64, t_guess: Option<f64>) -> f64 {
        assert!(s_target > 0.0, "s_target must be positive");
        let ln_target = s_target.ln();

        // For SS, handle the tiny -0.0374% mismatch at T=0.12 GeV cleanly by branch selection.
        let (mut lo, mut hi, branch_hi) = match self.kind {
            TableKind::B => (1e-5_f64.ln(), 300.0_f64.ln(), true),
            TableKind::SS => {
                if s_target >= self.ss_s_hi_120 {
                    (0.12_f64.ln(), 1e4_f64.ln(), true)
                } else {
                    (1e-5_f64.ln(), 0.12_f64.ln(), false)
                }
            }
        };

        let eval_ln_s = |ln_t: f64| -> (f64, f64) {
            let t = ln_t.exp();
            let (gs, dgs) = match self.kind {
                TableKind::B => self.gs_and_deriv(t),
                TableKind::SS => {
                    if branch_hi {
                        self.gs_ss_hi(t)
                    } else {
                        Self::gs_ss_lo(t)
                    }
                }
            };
            let s = K_ENTROPY * gs * t * t * t;
            let dln_s_dln_t = 3.0 + t * dgs / gs;
            (s.ln(), dln_s_dln_t)
        };

        // Initial guess
        let mut lt = if let Some(tg) = t_guess {
            let g = tg.ln();
            if g > lo && g < hi { g } else { 0.5 * (lo + hi) }
        } else {
            let approx = (s_target / (K_ENTROPY * 30.0)).cbrt().ln();
            approx.clamp(lo + 1e-6, hi - 1e-6)
        };

        for _ in 0..60 {
            let (val, der) = eval_ln_s(lt);
            let f = val - ln_target;
            if f.abs() < 1e-14 {
                return lt.exp();
            }
            if f < 0.0 {
                lo = lt;
            } else {
                hi = lt;
            }
            let step = f / der;
            let cand = lt - step;
            if cand > lo && cand < hi && step.abs() < 2.0 {
                lt = cand;
            } else {
                lt = 0.5 * (lo + hi);
            }
            if (hi - lo) < 1e-15 {
                break;
            }
        }
        lt.exp()
    }
}

/// Exact Bose-Einstein entropy factor:
/// f(x) = [45 / (4 pi^4)] * \int_0^\infty u^2 [E + u^2 / (3 E)] / (e^E - 1) du, E = sqrt(u^2 + x^2).
/// Normalized to f(0) = 1. Precomputed on a dense 4000-knot grid on [0, 80] via 96-pt Gauss-Legendre.
#[derive(Clone, Debug)]
pub struct BoseTable {
    x_max: f64,
    dx: f64,
    vals: Vec<f64>,
    ders: Vec<f64>,
}

impl BoseTable {
    pub fn build() -> Self {
        let n_knots = 4000usize;
        let x_max = 80.0;
        let dx = x_max / (n_knots as f64);
        let (gl_x, gl_w) = gauss_legendre(96);

        let mut vals = Vec::with_capacity(n_knots + 1);
        let mut ders = Vec::with_capacity(n_knots + 1);
        for i in 0..=n_knots {
            let x = (i as f64) * dx;
            let (v, dv) = bose_f_quad(x, &gl_x, &gl_w);
            vals.push(v);
            ders.push(dv);
        }
        Self { x_max, dx, vals, ders }
    }

    /// Returns (f(x), f'(x)).
    pub fn eval_val_deriv(&self, x: f64) -> (f64, f64) {
        if x <= 0.0 {
            return (1.0, 0.0);
        }
        if x >= self.x_max {
            // Asymptotic expansion of (45 / (4 pi^4)) * x^3 * K_3(x):
            // K_3(x) ~ sqrt(pi/(2x)) e^{-x} (1 + 35/(8x) + 945/(128 x^2) - 3465/(1024 x^3))
            if x > 700.0 {
                return (0.0, 0.0);
            }
            let pref = (45.0 / (4.0 * PI.powi(4))) * (PI / 2.0).sqrt();
            let ix = 1.0 / x;
            let series = 1.0 + ix * (35.0 / 8.0 + ix * (945.0 / 128.0 - ix * 3465.0 / 1024.0));
            let dseries = -ix * ix * (35.0 / 8.0 + ix * (1890.0 / 128.0 - ix * 10395.0 / 1024.0));
            let base = pref * x.powf(2.5) * (-x).exp();
            let val = base * series;
            let der = base * ((2.5 * ix - 1.0) * series + dseries);
            return (val, der);
        }
        // Cubic Hermite interpolation on [x_i, x_{i+1}]
        let pos = x / self.dx;
        let i = (pos as usize).min(self.vals.len() - 2);
        let t = pos - (i as f64);
        let t2 = t * t;
        let t3 = t2 * t;
        let h00 = 2.0 * t3 - 3.0 * t2 + 1.0;
        let h10 = t3 - 2.0 * t2 + t;
        let h01 = -2.0 * t3 + 3.0 * t2;
        let h11 = t3 - t2;

        let dh00 = 6.0 * t2 - 6.0 * t;
        let dh10 = 3.0 * t2 - 4.0 * t + 1.0;
        let dh01 = -6.0 * t2 + 6.0 * t;
        let dh11 = 3.0 * t2 - 2.0 * t;

        let y0 = self.vals[i];
        let y1 = self.vals[i + 1];
        let m0 = self.ders[i] * self.dx;
        let m1 = self.ders[i + 1] * self.dx;

        let val = h00 * y0 + h10 * m0 + h01 * y1 + h11 * m1;
        let der = (dh00 * y0 + dh10 * m0 + dh01 * y1 + dh11 * m1) / self.dx;
        (val.max(0.0), der)
    }
}

/// Direct high-accuracy quadrature for f(x) and f'(x) using substitution u = sqrt((x + s)^2 - x^2) => E = x + s, s in [0, inf).
pub fn bose_f_quad(x: f64, gl_x: &[f64], gl_w: &[f64]) -> (f64, f64) {
    let norm = 45.0 / (4.0 * PI.powi(4));
    if x == 0.0 {
        return (1.0, 0.0);
    }
    // Change variable E = x + t, t in [0, inf), u = sqrt(t(t + 2x)), u du = E dE => u^2 du = u E dE.
    // Integrand for f(x): u^2 (E + u^2/(3E)) / (e^E - 1) du = u (E^2 + u^2/3) / (e^E - 1) dE.
    // Integrand for f'(x): note d/dx [ u (E^2 + u^2/3) / (e^E - 1) ] with fixed u:
    // Better: compute exact d/dx at fixed u!
    // I(x) = \int_0^\infty u^2 [E + u^2/(3E)] / (e^E - 1) du, with u = s / (1 - s) or u = L * t / (1 - t).
    // Even cleaner: integrate over s in [0, inf) with u = sqrt(s*(s + 2x)), E = x + s, map s = c * (1+z)/(1-z) with c = 4.0.
    // For derivative f'(x), exact differentiation under the integral at fixed u gives:
    // d/dx [ u^2 (E + u^2/(3E)) / (e^E - 1) ]
    // = u^2 * (x / E) * [ (1 - u^2/(3E^2)) / (e^E - 1) - (E + u^2/(3E)) * e^E / (e^E - 1)^2 ].
    // With u du = E dE, the (x/E) * (u^2 du) = x * u dE!
    let c = 4.0_f64;
    let mut sum_v = 0.0;
    let mut sum_d = 0.0;
    for (&z, &w) in gl_x.iter().zip(gl_w.iter()) {
        // map z in (-1, 1) to s in (0, inf): s = c * (1+z)/(1-z), ds/dz = 2c / (1-z)^2
        let omz = 1.0 - z;
        let s = c * (1.0 + z) / omz;
        let jac = 2.0 * c / (omz * omz);
        let e = x + s;
        if e > 700.0 {
            continue;
        }
        let u2 = s * (s + 2.0 * x);
        let u = u2.sqrt();
        let em = (-e).exp();
        let denom = 1.0 - em; // 1 - e^{-E}, so 1/(e^E - 1) = e^{-E} / (1 - e^{-E})
        let bose = em / denom;
        let inv_e = 1.0 / e;
        let g = e + u2 * inv_e / 3.0;
        let dg_de = 1.0 - u2 * inv_e * inv_e / 3.0;
        let dbose_de = -bose / denom; // d/dE [1/(e^E - 1)] = -e^E / (e^E - 1)^2 = -bose / (1 - e^{-E})

        // f(x): u * E * g * bose ds
        sum_v += w * jac * u * e * g * bose;
        // f'(x): x * u * (dg_de * bose + g * dbose_de) ds
        sum_d += w * jac * x * u * (dg_de * bose + g * dbose_de);
    }
    (norm * sum_v, norm * sum_d)
}

/// Compute n-point Gauss-Legendre nodes and weights on [-1, 1].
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
pub enum SwitchMode {
    Smoothstep10Pct,
    AlwaysOne,
    Tanh(f64), // width as fraction of T_c', e.g. 0.05
}

#[derive(Clone, Copy, Debug)]
pub struct DarkParams {
    pub m_r: f64,
    pub r: f64,
    pub t_cp: f64,
    pub m_pi: f64,
    pub switch_mode: SwitchMode,
    pub uncut_contact: bool,
    pub j_sign: f64,
    pub g_eff_late: f64, // 3.91 normally, 10.75 for Mutant 3
    pub g_had: f64,      // 3.0 normally (3 pions); configurable for Phase D glueball test!
}

impl DarkParams {
    pub fn standard(m_r: f64, r: f64) -> Self {
        let t_cp = r * T_C_VIS;
        Self {
            m_r,
            r,
            t_cp,
            m_pi: m_r * t_cp,
            switch_mode: SwitchMode::Smoothstep10Pct,
            uncut_contact: false,
            j_sign: 1.0,
            g_eff_late: 3.91,
            g_had: 3.0,
        }
    }

    /// Returns (w(T), dw/dT).
    pub fn w_and_deriv(&self, t: f64) -> (f64, f64) {
        match self.switch_mode {
            SwitchMode::AlwaysOne => (1.0, 0.0),
            SwitchMode::Smoothstep10Pct => {
                let u_raw = (t - 0.9 * self.t_cp) / (0.2 * self.t_cp);
                if u_raw <= 0.0 {
                    (0.0, 0.0)
                } else if u_raw >= 1.0 {
                    (1.0, 0.0)
                } else {
                    let u = u_raw;
                    let w = u * u * u * (10.0 - 15.0 * u + 6.0 * u * u);
                    let dw_du = 30.0 * u * u * (1.0 - u) * (1.0 - u);
                    (w, dw_du / (0.2 * self.t_cp))
                }
            }
            SwitchMode::Tanh(width_frac) => {
                let width = width_frac * self.t_cp;
                let z = (t - self.t_cp) / width;
                let th = z.tanh();
                let w = 0.5 * (1.0 + th);
                let sech2 = 1.0 - th * th;
                (w, 0.5 * sech2 / width)
            }
        }
    }

    /// Returns (g_c(T), dg_c/dT).
    pub fn gc_and_deriv(&self, t: f64, bose: &BoseTable) -> (f64, f64) {
        let (w, dw) = self.w_and_deriv(t);
        let x = self.m_pi / t;
        let (fx, dfx_dx) = bose.eval_val_deriv(x);
        let dfx_dt = dfx_dx * (-x / t);
        let gc = 37.0 * w + self.g_had * (1.0 - w) * fx;
        let dgc = (37.0 - self.g_had * fx) * dw + self.g_had * (1.0 - w) * dfx_dt;
        (gc, dgc)
    }

    /// Returns (s'(T'), ds'/dT').
    pub fn sp_and_deriv(&self, tp: f64, bose: &BoseTable) -> (f64, f64) {
        let (gc, dgc) = self.gc_and_deriv(tp, bose);
        let gp = 2.0 + gc;
        let tp2 = tp * tp;
        let s = K_ENTROPY * gp * tp2 * tp;
        let ds = K_ENTROPY * tp2 * (3.0 * gp + tp * dgc);
        (s, ds)
    }

    /// Returns (rho_c(T), drho_c/dT). Note: for Control 2 (uncut_contact), g_c -> 2 + g_c.
    pub fn rhoc_and_deriv(&self, t: f64, bose: &BoseTable) -> (f64, f64) {
        let (gc, dgc) = self.gc_and_deriv(t, bose);
        let g = if self.uncut_contact { 2.0 + gc } else { gc };
        let pref = 0.75 * K_ENTROPY;
        let t3 = t * t * t;
        let rho = pref * g * t3 * t;
        let drho = pref * t3 * (4.0 * g + t * dgc);
        (rho, drho)
    }

    /// Invert s'(T') = sp_target to machine precision using safeguarded Newton in ln(T').
    pub fn invert_sp(&self, sp_target: f64, bose: &BoseTable, tp_guess: Option<f64>) -> f64 {
        assert!(sp_target > 0.0, "sp_target must be positive");
        let ln_target = sp_target.ln();
        // Bracket using bounds 2 <= 2 + g_c <= 39:
        let t_lo = (sp_target / (K_ENTROPY * 40.0)).cbrt() * 0.5;
        let t_hi = (sp_target / (K_ENTROPY * 2.0)).cbrt() * 1.5;
        let mut lo = t_lo.ln();
        let mut hi = t_hi.ln();

        let mut lt = if let Some(tg) = tp_guess {
            let g = tg.ln();
            if g > lo && g < hi { g } else { 0.5 * (lo + hi) }
        } else {
            0.5 * (lo + hi)
        };

        for _ in 0..60 {
            let tp = lt.exp();
            let (sp, dsp) = self.sp_and_deriv(tp, bose);
            let f = sp.ln() - ln_target;
            if f.abs() < 1e-14 {
                return tp;
            }
            if f < 0.0 {
                lo = lt;
            } else {
                hi = lt;
            }
            let dln_sp_dln_tp = tp * dsp / sp;
            let step = f / dln_sp_dln_tp;
            let cand = lt - step;
            if cand > lo && cand < hi && step.abs() < 2.0 {
                lt = cand;
            } else {
                lt = 0.5 * (lo + hi);
            }
            if (hi - lo) < 1e-15 {
                break;
            }
        }
        lt.exp()
    }
}
