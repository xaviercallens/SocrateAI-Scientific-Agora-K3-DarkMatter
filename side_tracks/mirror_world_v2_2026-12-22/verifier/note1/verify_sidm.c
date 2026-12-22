/* Quick grid-halving & Born-convergence verification + JSON emitter for Part A.3 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* Include the exact solver logic with finer step option and JSON output */
static void riccati_bessel_all(int lmax, double x, double *jl, double *nl) {
    nl[0] = -cos(x);
    if (lmax >= 1) nl[1] = -cos(x) / x - sin(x);
    for (int l = 1; l < lmax; l++) nl[l + 1] = ((2.0 * l + 1.0) / x) * nl[l] - nl[l - 1];
    if (lmax <= (int)floor(x)) {
        jl[0] = sin(x);
        if (lmax >= 1) jl[1] = sin(x) / x - cos(x);
        for (int l = 1; l < lmax; l++) jl[l + 1] = ((2.0 * l + 1.0) / x) * jl[l] - jl[l - 1];
        return;
    }
    double base = (lmax > x) ? (double)lmax : x;
    int lstart = (int)ceil(base + 80.0 + 8.0 * sqrt(base + 10.0));
    double jp1 = 0.0, jcur = 1e-100;
    for (int l = lstart; l >= 0; l--) {
        if (l <= lmax) jl[l] = jcur;
        double jm1 = ((2.0 * l + 1.0) / x) * jcur - jp1;
        jp1 = jcur; jcur = jm1;
        if (fabs(jcur) > 1e100) {
            double sc = 1e-100; jcur *= sc; jp1 *= sc;
            for (int k = l; k <= lmax; k++) jl[k] *= sc;
        }
    }
    double j0e = sin(x), j1e = sin(x) / x - cos(x);
    double sc = (fabs(j0e) >= fabs(j1e)) ? (j0e / jl[0]) : (j1e / jl[1]);
    for (int l = 0; l <= lmax; l++) jl[l] *= sc;
}

static double phase_shift_numerov(int l, double eta, double kappa,
                                  double x_match, double h,
                                  double jl1, double nl1, double jl2, double nl2) {
    double x_turn = sqrt((double)l * (l + 1.0));
    if (eta > 0.0) {
        double xt = (x_turn > 1e-3) ? x_turn : 1.0;
        for (int it = 0; it < 40; it++) {
            double f = (double)l * (l + 1.0) / (xt * xt) + (2.0 * eta / xt) * exp(-xt / kappa) - 1.0;
            double df = -2.0 * (double)l * (l + 1.0) / (xt * xt * xt)
                        - (2.0 * eta / xt) * (1.0 / xt + 1.0 / kappa) * exp(-xt / kappa);
            double step = -f / df;
            if (f > 0.0 && step > xt) step = xt;
            if (fabs(step) < 1e-6 * xt) break;
            xt += step;
            if (xt < h) { xt = h; break; }
        }
        if (xt > x_turn) x_turn = xt;
    }
    int n_start = 1;
    if (x_turn > 10.0 * h) {
        double act = 0.0;
        int n_turn = (int)(x_turn / h);
        for (int n = n_turn; n >= 2; n--) {
            double x = n * h;
            double k2 = 1.0 - (double)l * (l + 1.0) / (x * x) - (2.0 * eta / x) * exp(-x / kappa);
            if (k2 < 0.0) act += sqrt(-k2) * h;
            if (act >= 65.0) { n_start = n; break; }
        }
    }
    int n_match = (int)llround(x_match / h);
    double h2_12 = (h * h) / 12.0;
    double u_prev, u_curr, k2_prev, k2_curr;
    if (n_start == 1) {
        double x1 = h, x2 = 2.0 * h;
        double c1 = eta / (double)(l + 1);
        double c2 = (2.0 * eta * c1 - 2.0 * eta / kappa - 1.0) / (2.0 * (2.0 * l + 3.0));
        double c3 = (2.0 * eta * c2 - (1.0 + 2.0 * eta / kappa) * c1 + eta / (kappa * kappa)) / (6.0 * (l + 2.0));
        u_prev = (1.0 + x1 * (c1 + x1 * (c2 + x1 * c3))) * pow(0.5, l + 1);
        u_curr = 1.0 + x2 * (c1 + x2 * (c2 + x2 * c3));
        k2_prev = 1.0 - (double)l * (l + 1.0) / (x1 * x1) - (2.0 * eta / x1) * exp(-x1 / kappa);
        k2_curr = 1.0 - (double)l * (l + 1.0) / (x2 * x2) - (2.0 * eta / x2) * exp(-x2 / kappa);
        n_start = 2;
    } else {
        double x1 = (n_start - 1) * h, x2 = n_start * h;
        k2_prev = 1.0 - (double)l * (l + 1.0) / (x1 * x1) - (2.0 * eta / x1) * exp(-x1 / kappa);
        k2_curr = 1.0 - (double)l * (l + 1.0) / (x2 * x2) - (2.0 * eta / x2) * exp(-x2 / kappa);
        u_prev = 1e-100;
        u_curr = u_prev * exp(fmin(5.0, sqrt(fmax(0.0, -k2_curr)) * h));
    }
    double f_prev = 1.0 + h2_12 * k2_prev, f_curr = 1.0 + h2_12 * k2_curr;
    double u_m1 = 0.0, u_m2 = 0.0;
    for (int n = n_start; n <= n_match; n++) {
        double x_next = (n + 1) * h;
        double k2_next = 1.0 - (double)l * (l + 1.0) / (x_next * x_next) - (2.0 * eta / x_next) * exp(-x_next / kappa);
        double f_next = 1.0 + h2_12 * k2_next;
        double u_next = ((12.0 - 10.0 * f_curr) * u_curr - f_prev * u_prev) / f_next;
        if (fabs(u_next) > 1e100) { u_next *= 1e-100; u_curr *= 1e-100; u_prev *= 1e-100; }
        else if (fabs(u_next) < 1e-100 && fabs(u_curr) < 1e-100 && fabs(u_next) > 0.0) { u_next *= 1e100; u_curr *= 1e100; u_prev *= 1e100; }
        if (n + 1 == n_match) { u_m1 = u_curr; u_m2 = u_next; }
        u_prev = u_curr; u_curr = u_next; f_prev = f_curr; f_curr = f_next;
    }
    return atan2(u_m1 * jl2 - u_m2 * jl1, u_m1 * nl2 - u_m2 * nl1);
}

static void compute_sigmaV_quantum(double eta, double kappa, double h_factor,
                                   double *sigV32_id_k2, double *sigV32_dist_k2, int *lu) {
    double y_match = 35.0 + log(1.0 + 2.0 * eta / kappa);
    if (y_match < 40.0) y_match = 40.0;
    double x_match = fmax(30.0, y_match * kappa);
    double h = fmin(0.05, 0.08 * kappa) * h_factor;
    if (h < 1e-4) h = 1e-4;
    int lmax = (int)(4.0 * kappa * log(2.0 + 2.0 * eta / kappa) + 60.0);
    if (lmax < 80) lmax = 80;
    if (lmax > 4000) lmax = 4000;
    if (x_match < (double)lmax + 50.0) x_match = (double)lmax + 50.0;
    int n_match = (int)ceil(x_match / h);
    if (n_match < 400) n_match = 400;
    x_match = n_match * h;
    double x1 = (n_match - 1) * h, x2 = n_match * h;

    double *jl1 = malloc((lmax + 2) * sizeof(double)), *nl1 = malloc((lmax + 2) * sizeof(double));
    double *jl2 = malloc((lmax + 2) * sizeof(double)), *nl2 = malloc((lmax + 2) * sizeof(double));
    double *del = malloc((lmax + 2) * sizeof(double));
    riccati_bessel_all(lmax, x1, jl1, nl1);
    riccati_bessel_all(lmax, x2, jl2, nl2);

    double sum_even = 0.0, sum_odd = 0.0;
    int l_conv = lmax, small_c = 0;
    for (int l = 0; l <= lmax; l++) {
        del[l] = phase_shift_numerov(l, eta, kappa, x_match, h, jl1[l], nl1[l], jl2[l], nl2[l]);
        if (l >= 2) {
            int lp = l - 2;
            double s = sin(del[l] - del[lp]);
            double term = ((double)(lp + 1) * (lp + 2) / (2.0 * lp + 3.0)) * s * s;
            if (lp % 2 == 0) sum_even += term; else sum_odd += term;
            double cur = 3.0 * M_PI * sum_even + 9.0 * M_PI * sum_odd;
            if (l > 15 && term < 1e-12 * (cur / (6.0 * M_PI) + 1e-30)) {
                if (++small_c >= 12) { l_conv = l; break; }
            } else small_c = 0;
        }
    }
    *sigV32_id_k2 = 3.0 * M_PI * sum_even + 9.0 * M_PI * sum_odd;
    *sigV32_dist_k2 = 6.0 * M_PI * (sum_even + sum_odd);
    *lu = l_conv;
    free(jl1); free(nl1); free(jl2); free(nl2); free(del);
}

int main(void) {
    /* 1. Check Born convergence at eta = 1e-3 with h_factor = 1.0, 0.25, 0.1 */
    double c = 1.5, L = log(5.0);
    double J1 = 2.0 * (c * L - 2.0), J2 = 2.0 - ((c * c - 1.0) / c) * L;
    double born_id = 1.5 * M_PI * 1e-6 * (2.0 * J1 - J2);
    printf("Born convergence test (eta=1e-3, kappa=1.0, exact_born=%.10e):\n", born_id);
    double hfs[] = {1.0, 0.5, 0.25, 0.1};
    for (int i = 0; i < 4; i++) {
        double qid, qd; int lu;
        compute_sigmaV_quantum(1e-3, 1.0, hfs[i], &qid, &qd, &lu);
        printf("  h_fac=%4.2f: q_id=%.10e rel_err_vs_born=%.3e (l=%d)\n", hfs[i], qid, fabs(qid - born_id)/born_id, lu);
    }

    /* 2. Check h/2 convergence at v=1500 km/s endpoints */
    const double HBARC2_CM2 = 0.3893793721e-27;
    const double GEV_TO_G = 1.7826619216e-24;
    const double CONV0 = HBARC2_CM2 / GEV_TO_G;
    const double C_KMS = 299792.458;
    const double ALPHA = 1.0 / 137.0;
    double tests[4][3] = {
        {166.0, 1500.0, 5.0},
        {166.0, 1500.0, 400.0},
        {469.0, 1500.0, 5.0},
        {469.0, 1500.0, 400.0}
    };
    printf("\nv=1500 km/s grid-halving checks:\n");
    for (int i = 0; i < 4; i++) {
        double m = tests[i][0], v = tests[i][1] / C_KMS, mp = tests[i][2] * 1e-3;
        double k = 0.5 * m * v, eta = ALPHA / v, kap = k / mp, conv = CONV0 / (k * k * m);
        double q1, d1, q2, d2; int l1, l2;
        compute_sigmaV_quantum(eta, kap, 1.0, &q1, &d1, &l1);
        compute_sigmaV_quantum(eta, kap, 0.5, &q2, &d2, &l2);
        printf("  m=%.0f m_g'=%.0f MeV: h=%.8e h/2=%.8e rel_diff=%.3e (l=%d)\n",
               m, tests[i][2], q1 * conv, q2 * conv, fabs(q1 - q2) / q2, l1);
    }

    /* 3. Also check alpha' = 1/137.035999 and v/c = 1e-4 sensitivity for 0.1 cm^2/g root! */
    printf("\nSensitivity of 0.1 cm^2/g root at 30 km/s:\n");
    double masses[] = {166.0, 469.0};
    for (int im = 0; im < 2; im++) {
        double m = masses[im];
        double v_exact = 30.0 / C_KMS;
        double v_1e4 = 1e-4;
        double alphas[] = {1.0/137.0, 1.0/137.035999, 1.0/137.0};
        double vs[]     = {v_exact,   v_exact,        v_1e4};
        const char *lbl[] = {"a=1/137, v=30/c", "a=1/137.036, v=30/c", "a=1/137, v=1e-4"};
        for (int ic = 0; ic < 3; ic++) {
            double k = 0.5 * m * vs[ic], eta = alphas[ic] / vs[ic], conv = CONV0 / (k * k * m);
            double lo = 0.002, hi = 0.5;
            for (int it = 0; it < 40; it++) {
                double mid = 0.5 * (lo + hi), qid, qd; int lu;
                compute_sigmaV_quantum(eta, k / mid, 1.0, &qid, &qd, &lu);
                if (qid * conv > 0.1) lo = mid; else hi = mid;
            }
            printf("  m=%.0f GeV [%s]: m_g'(0.1 cm^2/g) = %.4f MeV\n", m, lbl[ic], 0.5*(lo+hi)*1e3);
        }
    }
    return 0;
}
