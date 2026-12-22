/*
 * Exact quantum partial-wave solver for repulsive Yukawa potential V(r) = +(alpha'/r) exp(-m_phi r)
 * for identical unpolarized spin-1/2 fermions: (3/2) sigma_V / m.
 * Uses rescaled 4th-order Numerov integration + Miller downward recurrence for Riccati-Bessel j_l
 * + upward recurrence for n_l, verified via exact Wronskian, Born limit, grid halving, and
 * classical deflection-angle integration.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* Compute Riccati-Bessel hat_j_l(x) = x j_l(x) and hat_n_l(x) = x n_l(x) for l = 0..lmax
 * Note convention: hat_j_0(x) = sin(x), hat_n_0(x) = -cos(x)
 * Wronskian: hat_j_{l+1}(x) hat_n_l(x) - hat_j_l(x) hat_n_{l+1}(x) = 1.
 */
static void riccati_bessel_all(int lmax, double x, double *jl, double *nl) {
    /* Upward recurrence for hat_n_l(x): always stable! */
    nl[0] = -cos(x);
    if (lmax >= 1) {
        nl[1] = -cos(x) / x - sin(x);
    }
    for (int l = 1; l < lmax; l++) {
        nl[l + 1] = ((2.0 * l + 1.0) / x) * nl[l] - nl[l - 1];
    }

    /* For l <= x, upward recurrence for hat_j_l(x) is strictly stable (both solutions O(1)).
     * If lmax <= floor(x), upward recurrence gives full machine precision in O(lmax) ops!
     */
    if (lmax <= (int)floor(x)) {
        jl[0] = sin(x);
        if (lmax >= 1) {
            jl[1] = sin(x) / x - cos(x);
        }
        for (int l = 1; l < lmax; l++) {
            jl[l + 1] = ((2.0 * l + 1.0) / x) * jl[l] - jl[l - 1];
        }
        return;
    }

    /* Otherwise, downward Miller recurrence starting strictly ABOVE max(lmax, x)! */
    double base = (lmax > x) ? (double)lmax : x;
    int lstart = (int)ceil(base + 80.0 + 8.0 * sqrt(base + 10.0));
    double jp1 = 0.0;
    double jcur = 1e-100;
    for (int l = lstart; l >= 0; l--) {
        if (l <= lmax) jl[l] = jcur;
        double jm1 = ((2.0 * l + 1.0) / x) * jcur - jp1;
        jp1 = jcur;
        jcur = jm1;
        if (fabs(jcur) > 1e100) {
            double sc = 1e-100;
            jcur *= sc;
            jp1 *= sc;
            for (int k = l; k <= lmax; k++) jl[k] *= sc;
        }
    }
    double j0_exact = sin(x);
    double j1_exact = sin(x) / x - cos(x);
    double scale = (fabs(j0_exact) >= fabs(j1_exact)) ? (j0_exact / jl[0]) : (j1_exact / jl[1]);
    for (int l = 0; l <= lmax; l++) jl[l] *= scale;
}

/* Compute phase shift delta_l for repulsive Yukawa:
 * u''(x) + [1 - l(l+1)/x^2 - (2*eta/x)*exp(-x/kappa)] u(x) = 0
 * Uses rescaled Numerov starting inside the classical turning point (or near 0).
 */
static double phase_shift_numerov(int l, double eta, double kappa,
                                  double x_match, double h,
                                  double jl1, double nl1, double jl2, double nl2) {
    /* Choose starting point x_start:
     * For l == 0, regular solution near 0 has u(x) ~ x (1 + eta x + ...).
     * For large l or large repulsive barrier, start well inside turning point where
     * WKB suppression is > 40 e-folds, OR at h if barrier is small.
     */
    double x_start = h;
    /* Estimate classical turning point x_turn where l(l+1)/x^2 + 2*eta/x * exp(-x/kappa) = 1 */
    double x_cent = sqrt((double)l * (l + 1.0));
    double x_turn = x_cent;
    /* Find repulsive Yukawa turning point by simple iteration if larger */
    if (eta > 0.0) {
        double xt = (x_turn > 1e-3) ? x_turn : 1.0;
        for (int it = 0; it < 40; it++) {
            double f = (double)l * (l + 1.0) / (xt * xt) + (2.0 * eta / xt) * exp(-xt / kappa) - 1.0;
            double df = -2.0 * (double)l * (l + 1.0) / (xt * xt * xt)
                        - (2.0 * eta / xt) * (1.0 / xt + 1.0 / kappa) * exp(-xt / kappa);
            if (f > 0.0 && xt < x_match * 0.5) {
                double step = -f / df;
                if (step > xt) step = xt;
                xt += step;
            } else if (f < 0.0 && it < 5) {
                xt *= 0.5;
                if (xt < h) { xt = h; break; }
            } else {
                double step = -f / df;
                if (fabs(step) < 1e-6 * xt) break;
                xt += step;
                if (xt < h) { xt = h; break; }
            }
        }
        if (xt > x_turn) x_turn = xt;
    }

    /* Walk inward from x_turn accumulating WKB action until action >= 65 (e^-65 < 6e-29) */
    int n_start = 1;
    if (x_turn > 10.0 * h) {
        double act = 0.0;
        int n_turn = (int)(x_turn / h);
        for (int n = n_turn; n >= 2; n--) {
            double x = n * h;
            double k2 = 1.0 - (double)l * (l + 1.0) / (x * x) - (2.0 * eta / x) * exp(-x / kappa);
            if (k2 < 0.0) act += sqrt(-k2) * h;
            if (act >= 65.0) {
                n_start = n;
                break;
            }
        }
    }

    int n_match = (int)llround(x_match / h);
    double h2_12 = (h * h) / 12.0;

    double u_prev, u_curr;
    double k2_prev, k2_curr;

    if (n_start == 1) {
        /* Exact Frobenius expansion u(x) = x^(l+1) * (1 + c1*x + c2*x^2 + c3*x^3) */
        double x1 = h;
        double x2 = 2.0 * h;
        double c1 = eta / (double)(l + 1);
        double c2 = (2.0 * eta * c1 - 2.0 * eta / kappa - 1.0) / (2.0 * (2.0 * l + 3.0));
        double c3 = (2.0 * eta * c2 - (1.0 + 2.0 * eta / kappa) * c1 + eta / (kappa * kappa)) / (6.0 * (l + 2.0));
        /* Use ratio to avoid underflow for moderate l: u(x2)/u(x1) = 2^(l+1) * p2/p1 */
        double p1 = 1.0 + x1 * (c1 + x1 * (c2 + x1 * c3));
        double p2 = 1.0 + x2 * (c1 + x2 * (c2 + x2 * c3));
        u_prev = p1 * pow(0.5, l + 1);
        u_curr = p2;
        k2_prev = 1.0 - (double)l * (l + 1.0) / (x1 * x1) - (2.0 * eta / x1) * exp(-x1 / kappa);
        k2_curr = 1.0 - (double)l * (l + 1.0) / (x2 * x2) - (2.0 * eta / x2) * exp(-x2 / kappa);
        n_start = 2;
    } else {
        double x1 = (n_start - 1) * h;
        double x2 = n_start * h;
        k2_prev = 1.0 - (double)l * (l + 1.0) / (x1 * x1) - (2.0 * eta / x1) * exp(-x1 / kappa);
        k2_curr = 1.0 - (double)l * (l + 1.0) / (x2 * x2) - (2.0 * eta / x2) * exp(-x2 / kappa);
        /* Growing WKB solution inside barrier */
        u_prev = 1e-100;
        double q = sqrt(fmax(0.0, -k2_curr));
        u_curr = u_prev * exp(fmin(5.0, q * h));
    }

    double f_prev = 1.0 + h2_12 * k2_prev;
    double f_curr = 1.0 + h2_12 * k2_curr;

    double u_m1 = 0.0, u_m2 = 0.0;
    for (int n = n_start; n <= n_match; n++) {
        double x_next = (n + 1) * h;
        double k2_next = 1.0 - (double)l * (l + 1.0) / (x_next * x_next)
                         - (2.0 * eta / x_next) * exp(-x_next / kappa);
        double f_next = 1.0 + h2_12 * k2_next;
        double u_next = ((12.0 - 10.0 * f_curr) * u_curr - f_prev * u_prev) / f_next;

        if (fabs(u_next) > 1e100) {
            u_next *= 1e-100;
            u_curr *= 1e-100;
            u_prev *= 1e-100;
        } else if (fabs(u_next) < 1e-100 && fabs(u_curr) < 1e-100 && fabs(u_next) > 0.0) {
            u_next *= 1e100;
            u_curr *= 1e100;
            u_prev *= 1e100;
        }

        if (n + 1 == n_match) {
            u_m1 = u_curr;
            u_m2 = u_next;
        }
        u_prev = u_curr;
        u_curr = u_next;
        f_prev = f_curr;
        f_curr = f_next;
    }

    /* Match at x1 = (n_match - 1)*h and x2 = n_match*h:
     * tan(delta) = (u1*j2 - u2*j1) / (u1*n2 - u2*n1)
     */
    double num = u_m1 * jl2 - u_m2 * jl1;
    double den = u_m1 * nl2 - u_m2 * nl1;
    return atan2(num, den);
}

/* Compute exact (3/2) sigma_V [in units of 1/k^2] for identical spin-1/2 fermions
 * and distinguishable particles, given eta = alpha'/v and kappa = k / m_phi.
 */
static void compute_sigmaV_quantum(double eta, double kappa, double h_factor,
                                   double *sigV32_id_k2, double *sigV32_dist_k2,
                                   int *l_used_out) {
    /* Choose matching radius x_match so that (2*eta/x)*exp(-x/kappa) < 1e-13 */
    double y_match = 35.0 + log(1.0 + 2.0 * eta / kappa);
    if (y_match < 40.0) y_match = 40.0;
    double x_match = y_match * kappa;
    if (x_match < 30.0) x_match = 30.0;

    /* Choose step h: must resolve both oscillations (h <= 0.05) AND Yukawa range (h <= kappa/10) */
    double h = 0.05 * h_factor;
    if (h > 0.08 * kappa * h_factor) h = 0.08 * kappa * h_factor;
    if (h < 1e-4) h = 1e-4;
    /* Snap x_match to integer multiple of h */
    int n_match = (int)ceil(x_match / h);
    if (n_match < 400) n_match = 400;
    x_match = n_match * h;
    double x1 = (n_match - 1) * h;
    double x2 = n_match * h;

    /* Estimate max l needed */
    int lmax = (int)(4.0 * kappa * log(2.0 + 2.0 * eta / kappa) + 60.0);
    if (lmax < 80) lmax = 80;
    if (lmax > 4000) lmax = 4000;
    /* Ensure x_match > lmax + 30 for clean asymptotic matching */
    if (x_match < (double)lmax + 50.0) {
        n_match = (int)ceil(((double)lmax + 50.0) / h);
        x_match = n_match * h;
        x1 = (n_match - 1) * h;
        x2 = n_match * h;
    }

    double *jl1 = (double *)malloc((lmax + 2) * sizeof(double));
    double *nl1 = (double *)malloc((lmax + 2) * sizeof(double));
    double *jl2 = (double *)malloc((lmax + 2) * sizeof(double));
    double *nl2 = (double *)malloc((lmax + 2) * sizeof(double));
    double *del = (double *)malloc((lmax + 2) * sizeof(double));

    riccati_bessel_all(lmax, x1, jl1, nl1);
    riccati_bessel_all(lmax, x2, jl2, nl2);

    /* Verify Wronskian across ALL l = 0..lmax-1 */
    double wmax = 0.0;
    for (int l = 0; l < lmax; l++) {
        double w = fabs(jl2[l + 1] * nl2[l] - jl2[l] * nl2[l + 1] - 1.0);
        if (w > wmax) wmax = w;
    }
    if (wmax > 1e-10) {
        fprintf(stderr, "WARNING: max Wronskian error %.3e at x=%.2f (lmax=%d)\n", wmax, x2, lmax);
    }

    double sum_even = 0.0;
    double sum_odd = 0.0;
    int l_converged = lmax;
    int small_count = 0;

    for (int l = 0; l <= lmax; l++) {
        del[l] = phase_shift_numerov(l, eta, kappa, x_match, h, jl1[l], nl1[l], jl2[l], nl2[l]);
        if (l >= 2) {
            int lp = l - 2;
            double s = sin(del[l] - del[lp]);
            double term = ((double)(lp + 1) * (lp + 2) / (2.0 * lp + 3.0)) * s * s;
            if (lp % 2 == 0) sum_even += term;
            else sum_odd += term;

            double cur_tot = 3.0 * M_PI * sum_even + 9.0 * M_PI * sum_odd;
            if (l > 15 && term < 1e-11 * (cur_tot / (6.0 * M_PI) + 1e-30)) {
                small_count++;
                if (small_count >= 12) {
                    l_converged = l;
                    break;
                }
            } else {
                small_count = 0;
            }
        }
    }

    *sigV32_id_k2 = 3.0 * M_PI * sum_even + 9.0 * M_PI * sum_odd;
    *sigV32_dist_k2 = 6.0 * M_PI * (sum_even + sum_odd);
    *l_used_out = l_converged;

    free(jl1); free(nl1); free(jl2); free(nl2); free(del);
}

/* Exact Born formula for (3/2) sigma_V * k^2 */
static void born_sigmaV32_k2(double eta, double kappa, double *id_k2, double *dist_k2) {
    double c = 1.0 + 1.0 / (2.0 * kappa * kappa);
    double L = log(1.0 + 4.0 * kappa * kappa);
    /* Avoid catastrophic cancellation for small kappa (large c) */
    if (kappa < 0.02) {
        /* 2 J1 - J2 = 4/(3 c^2) * (1 + ...) -> exact series in eps = 1/c */
        double e = 1.0 / c;
        double e2 = e * e;
        /* Direct Gauss-Legendre 32-pt or Taylor series */
        double s_id = 0.0, s_dist = 0.0;
        /* Use 64-pt midpoint rule on [-1,1] for exact precision at tiny kappa */
        int N = 200;
        double dm = 2.0 / N;
        for (int i = 0; i < N; i++) {
            double mu = -1.0 + (i + 0.5) * dm;
            double w = (1.0 - mu * mu) * dm;
            double f1 = 1.0 / ((c - mu) * (c - mu));
            double f2 = 1.0 / (c * c - mu * mu);
            s_dist += w * f1;
            s_id += w * (2.0 * f1 - f2);
        }
        *dist_k2 = 3.0 * M_PI * eta * eta * s_dist;
        *id_k2 = 1.5 * M_PI * eta * eta * s_id;
        return;
    }
    double J1 = 2.0 * (c * L - 2.0);
    double J2 = 2.0 - ((c * c - 1.0) / c) * L;
    *dist_k2 = 3.0 * M_PI * eta * eta * J1;
    *id_k2 = 1.5 * M_PI * eta * eta * (2.0 * J1 - J2);
}

/* Classical deflection angle theta(b) for repulsive Yukawa V(y)/E = (2*beta/y)*exp(-y)
 * where beta = 2*alpha'*m_phi/(m*v^2) = eta/kappa, y = m_phi*r, b_y = m_phi*b.
 * Returns (3/2) sigma_V * m_phi^2 = 3*pi * int_0^inf b_y * sin^2(theta(b_y)) db_y.
 */
static double classical_theta(double by, double beta) {
    /* Find turning point y0 where 1 - by^2/y0^2 - (2*beta/y0)*exp(-y0) = 0 */
    double y0 = fmax(by, 0.5);
    for (int it = 0; it < 60; it++) {
        double f = 1.0 - (by * by) / (y0 * y0) - (2.0 * beta / y0) * exp(-y0);
        double df = 2.0 * (by * by) / (y0 * y0 * y0) + (2.0 * beta / y0) * (1.0 / y0 + 1.0) * exp(-y0);
        double step = -f / df;
        if (step < -0.5 * y0) step = -0.5 * y0;
        y0 += step;
        if (fabs(step) < 1e-13 * y0) break;
    }
    /* Substitute u = y0 / y in [0, 1], then substitute u = sin(phi), phi in [0, pi/2]
     * to remove the 1/sqrt(1-u) integrable singularity at u = 1!
     * theta = pi - 2 * by/y0 * int_0^{pi/2} cos(phi) / sqrt(1 - (by^2/y0^2)*sin^2(phi) - (2*beta/y0)*sin(phi)*exp(-y0/sin(phi))) dphi
     */
    int N = 400;
    double dphi = (0.5 * M_PI) / N;
    double integral = 0.0;
    for (int i = 0; i < N; i++) {
        double phi = (i + 0.5) * dphi;
        double u = sin(phi);
        double cu = cos(phi);
        double pot = (u > 1e-300) ? (2.0 * beta / y0) * u * exp(-y0 / u) : 0.0;
        double rad = 1.0 - (by * by / (y0 * y0)) * u * u - pot;
        if (rad <= 0.0) rad = 1e-30;
        integral += (cu / sqrt(rad)) * dphi;
    }
    return M_PI - 2.0 * (by / y0) * integral;
}

static double classical_sigmaV32_mphi2(double beta) {
    /* Integrate 3*pi * int_0^bmax by * sin^2(theta(by)) dby with log-spaced + linear grid */
    double bmax = 12.0 + 3.0 * log(1.0 + 2.0 * beta);
    int N = 600;
    double sum = 0.0;
    /* Use substitution by = bmax * t^2 to pack points near small by */
    double dt = 1.0 / N;
    for (int i = 0; i < N; i++) {
        double t = (i + 0.5) * dt;
        double by = bmax * t * t;
        double dby = 2.0 * bmax * t * dt;
        double th = classical_theta(by, beta);
        double s = sin(th);
        sum += by * s * s * dby;
    }
    return 3.0 * M_PI * sum;
}

int main(void) {
    /* Unit conversions:
     * hbar*c = 0.1973269804 GeV*fm -> (hbar*c)^2 = 0.3893793721e-27 cm^2 * GeV^2
     * 1 GeV/c^2 = 1.7826619216e-24 g
     * Therefore: [GeV^-3] -> [cm^2 / g] = 0.3893793721e-27 / 1.7826619216e-24 = 2.18425812e-4
     */
    const double HBARC2_CM2 = 0.3893793721e-27;
    const double GEV_TO_G = 1.7826619216e-24;
    const double GEV3_TO_CM2_G = HBARC2_CM2 / GEV_TO_G;
    const double C_KMS = 299792.458;
    const double ALPHA = 1.0 / 137.0;

    printf("# === SELF-VERIFICATION 1: BORN LIMIT (eta = 1e-4) ===\n");
    double kappas_test[] = {0.1, 1.0, 5.0};
    for (int i = 0; i < 3; i++) {
        double kap = kappas_test[i];
        double q_id, q_dist, b_id, b_dist;
        int lu;
        compute_sigmaV_quantum(1e-4, kap, 1.0, &q_id, &q_dist, &lu);
        born_sigmaV32_k2(1e-4, kap, &b_id, &b_dist);
        printf("  kappa=%4.1f: quantum_id=%.8e born_id=%.8e rel_err=%.2e | quantum_dist=%.8e born_dist=%.8e rel_err=%.2e (l=%d)\n",
               kap, q_id, b_id, fabs(q_id - b_id) / b_id, q_dist, b_dist, fabs(q_dist - b_dist) / b_dist, lu);
    }

    printf("\n# === SELF-VERIFICATION 2: CLASSICAL LIMIT & GRID HALVING ===\n");
    {
        /* Test high kappa, high eta: kappa=20, eta=20 (beta=1) */
        double q_id, q_dist, q_id_fine, q_dist_fine;
        int lu1, lu2;
        compute_sigmaV_quantum(20.0, 20.0, 1.0, &q_id, &q_dist, &lu1);
        compute_sigmaV_quantum(20.0, 20.0, 0.5, &q_id_fine, &q_dist_fine, &lu2);
        double cl_mphi2 = classical_sigmaV32_mphi2(1.0);
        double cl_k2 = cl_mphi2 * 20.0 * 20.0;
        printf("  eta=20, kappa=20 (beta=1): q_id=%.6f (h/2: %.6f, diff=%.2e) q_dist=%.6f classical=%.6f (q_id/cl=%.4f, l=%d)\n",
               q_id, q_id_fine, fabs(q_id - q_id_fine)/q_id_fine, q_dist, cl_k2, q_id/cl_k2, lu1);
    }

    printf("\n# === PART A.3 MAIN TABLE: (3/2) sigma_V / m [cm^2/g], alpha'=1/137, identical spin-1/2 fermions ===\n");
    double masses[] = {166.0, 469.0};
    double vels[] = {30.0, 1500.0};
    double mphis_MeV[] = {5, 10, 20, 30, 50, 70, 100, 150, 200, 250, 300, 350, 400};
    int nmphi = sizeof(mphis_MeV) / sizeof(mphis_MeV[0]);

    for (int im = 0; im < 2; im++) {
        double m = masses[im];
        for (int iv = 0; iv < 2; iv++) {
            double v_kms = vels[iv];
            double v = v_kms / C_KMS;
            double k = 0.5 * m * v;
            double eta = ALPHA / v;
            printf("\n--- m = %.0f GeV, v = %.0f km/s (v/c = %.6e, eta = %.4f) ---\n", m, v_kms, v, eta);
            printf("m_g' [MeV] |    kappa   |    beta    | (3/2)sV/m_id [cm2/g] | (3/2)sV/m_dist | Born_id   | Class_dist | l_max\n");
            for (int ip = 0; ip < nmphi; ip++) {
                double mphi = mphis_MeV[ip] * 1e-3; /* GeV */
                double kappa = k / mphi;
                double beta = eta / kappa;
                double q_id, q_dist, b_id, b_dist;
                int lu;
                compute_sigmaV_quantum(eta, kappa, 1.0, &q_id, &q_dist, &lu);
                born_sigmaV32_k2(eta, kappa, &b_id, &b_dist);
                double cl_k2 = classical_sigmaV32_mphi2(beta) * kappa * kappa;

                double conv = GEV3_TO_CM2_G / (k * k * m);
                printf("%10.1f | %10.4f | %10.4e | %20.6e | %14.6e | %9.3e | %10.3e | %5d\n",
                       mphis_MeV[ip], kappa, beta, q_id * conv, q_dist * conv, b_id * conv, cl_k2 * conv, lu);
            }
        }
    }

    printf("\n# === PART A.3 ROOT FINDING: m_gamma' where (3/2) sigma_V / m = 0.1 and 1.0 cm^2/g at v = 30 km/s ===\n");
    double targets[] = {0.1, 1.0};
    for (int it = 0; it < 2; it++) {
        double targ = targets[it];
        for (int im = 0; im < 2; im++) {
            double m = masses[im];
            double v = 30.0 / C_KMS;
            double k = 0.5 * m * v;
            double eta = ALPHA / v;
            double conv = GEV3_TO_CM2_G / (k * k * m);
            /* Bisection on m_phi in [0.005, 1.5] GeV */
            double lo = 0.005, hi = 1.5;
            for (int iter = 0; iter < 40; iter++) {
                double mid = 0.5 * (lo + hi);
                double q_id, q_dist; int lu;
                compute_sigmaV_quantum(eta, k / mid, 1.0, &q_id, &q_dist, &lu);
                double val = q_id * conv;
                if (val > targ) lo = mid;
                else hi = mid;
            }
            double m_root = 0.5 * (lo + hi);
            /* Verify at h/2 */
            double q_id1, q_dist1, q_id2, q_dist2; int lu1, lu2;
            compute_sigmaV_quantum(eta, k / m_root, 1.0, &q_id1, &q_dist1, &lu1);
            compute_sigmaV_quantum(eta, k / m_root, 0.5, &q_id2, &q_dist2, &lu2);
            printf("  target=%.1f cm^2/g, m=%.0f GeV, v=30 km/s: m_g' = %.3f MeV (val=%.6f, h/2 val=%.6f, rel_diff=%.2e, dist_val=%.6f)\n",
                   targ, m, m_root * 1e3, q_id1 * conv, q_id2 * conv, fabs(q_id1 - q_id2)/q_id2, q_dist1 * conv);
        }
    }

    return 0;
}
