/*
 * Exact s-wave Sommerfeld enhancement S(v_rel) and Maxwell-Boltzmann thermal average
 * <S> for attractive Yukawa potential:
 *   V(r) = -(alpha'/r) exp(-m_g' r)
 * Reduced mass mu = m/2, CM momentum k = mu * v_rel = (m/2) * v_rel.
 * Radial Schrodinger eq. in y = m_g' * r:
 *   u''(y) + [a^2 + (b/y) exp(-y)] u(y) = 0,  a = m*v_rel/(2*m_g'),  b = alpha'*m/m_g'.
 * Exact Sommerfeld factor (Arkani-Hamed et al. 0810.0713; Cassel 0903.5307):
 *   With u(0)=0, u'(0)=1:  S = 1 / (a^2 * u(y)^2 + u'(y)^2) as y -> inf.
 * Coulomb limit (m_g' -> 0): S_Coul(v_rel) = (2*pi*alpha'/v_rel) / (1 - exp(-2*pi*alpha'/v_rel)).
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

static double sommerfeld_yukawa(double alpha, double m, double mphi, double v_rel) {
    double a = 0.5 * m * v_rel / mphi;
    double b = alpha * m / mphi;
    double y_max = 35.0 + log(1.0 + b);
    if (y_max < 45.0) y_max = 45.0;

    double y = 1e-6 / (1.0 + b);
    double u = y * (1.0 - 0.5 * b * y + (b * b + 2.0 * b - 2.0 * a * a) / 12.0 * y * y);
    double up = 1.0 - b * y + (b * b + 2.0 * b - 2.0 * a * a) / 4.0 * y * y;

    double h0 = 0.01;
    while (y < y_max) {
        double q = a * a + (b / y) * exp(-y);
        double h = h0 / sqrt(q + 1.0 + 1.0 / (y * y));
        if (h > 0.02) h = 0.02;
        if (y + h > y_max) h = y_max - y;

        double y1 = y, y2 = y + 0.5 * h, y4 = y + h;
        double f1 = -(a * a + (b / y1) * exp(-y1));
        double f2 = -(a * a + (b / y2) * exp(-y2));
        double f4 = -(a * a + (b / y4) * exp(-y4));

        double k1u = up,            k1v = f1 * u;
        double k2u = up + 0.5*h*k1v, k2v = f2 * (u + 0.5*h*k1u);
        double k3u = up + 0.5*h*k2v, k3v = f2 * (u + 0.5*h*k2u);
        double k4u = up + h*k3v,     k4v = f4 * (u + h*k3u);

        u  += (h / 6.0) * (k1u + 2.0*k2u + 2.0*k3u + k4u);
        up += (h / 6.0) * (k1v + 2.0*k2v + 2.0*k3v + k4v);
        y  += h;
    }
    return 1.0 / (a * a * u * u + up * up);
}

/* Maxwell-Boltzmann average over relative velocity:
 * f(v_rel) dv_rel = (4/sqrt(pi)) * (v_rel / v_scale)^2 * exp(-(v_rel/v_scale)^2) d(v_rel/v_scale)
 * where v_scale = sqrt(4 * T_DM / m) for thermal DM at temperature T_DM,
 * or v_scale = sqrt(2) * v_0 for halo dispersion f(v) ~ exp(-v^2 / v_0^2).
 */
static double avg_sommerfeld_mb(double alpha, double m, double mphi, double v_scale) {
    /* Integrate u = v_rel / v_scale from 0 to 5 using Simpson's rule (N=60) */
    const int N = 60;
    const double u_max = 5.0;
    const double du = u_max / N;
    double sum = 0.0;
    double norm = 0.0;
    for (int i = 1; i <= N; i++) {
        double u = i * du;
        double w = (i == N) ? 1.0 : ((i % 2 == 1) ? 4.0 : 2.0);
        double pdf = u * u * exp(-u * u);
        double S = sommerfeld_yukawa(alpha, m, mphi, u * v_scale);
        sum += w * pdf * S;
        norm += w * pdf;
    }
    return sum / norm;
}

/* Analytic Hulthen approximation (Cassel 0903.5307): eps_v = v_CM / alpha = v_rel / (2*alpha) */
static double sommerfeld_hulthen(double alpha, double m, double mphi, double v_rel) {
    double eps_v = 0.5 * v_rel / alpha;
    double eps_phi = mphi / (alpha * m);
    double eps_star = (M_PI * M_PI / 6.0) * eps_phi;
    double X = 2.0 * M_PI * eps_v / eps_star;
    double arg = 1.0 / eps_star - (eps_v * eps_v) / (eps_star * eps_star);
    double cterm = (arg >= 0.0) ? cos(2.0 * M_PI * sqrt(arg)) : cosh(2.0 * M_PI * sqrt(-arg));
    if (X > 500.0) return (M_PI / eps_v);
    if (X < 1e-6) return (M_PI / eps_v) * X / (1.0 - cterm + 0.5 * X * X);
    return (M_PI / eps_v) * sinh(X) / (cosh(X) - cterm);
}

int main(void) {
    const double al = 1.0 / 137.035999;
    const double m = 166.0;
    const double c_kms = 299792.458;
    const double MP = 2.435e18, Mpl = 1.2209e19;
    const double g = 10.75;
    const double Y = 0.12 / (2.74e8 * m);
    const double sv0_Dirac = M_PI * al * al / (m * m); /* GeV^-2 */
    const double gev2_to_cm3s = 1.16733e-17; /* (hbar*c)^2 * c */
    const double sv0_eff_cm3s = 0.5 * sv0_Dirac * gev2_to_cm3s; /* 50/50 Dirac -> Majorana equiv */

    /* Self-test 1: Coulomb limit (mphi = 2e-3 GeV, v_rel = 0.05) */
    double v_t = 0.05;
    double eta_t = al / v_t;
    double S_coul = 2.0 * M_PI * eta_t / (1.0 - exp(-2.0 * M_PI * eta_t));
    double S_num = sommerfeld_yukawa(al, m, 2e-3, v_t);
    printf("# Self-test Coulomb (m_g'=2e-3 GeV, v_rel=0.05): exact=%.6f, analytic=%.6f, rel=%.2e\n",
           S_num, S_coul, fabs(S_num - S_coul)/S_coul);
    printf("# sv0_Dirac = %.4e cm^3/s, sv0_eff (50/50 Dirac) = %.4e cm^3/s\n\n",
           sv0_Dirac * gev2_to_cm3s, sv0_eff_cm3s);

    printf("m_g'[MeV] | T_osc[MeV] | <S>(Tk=6) | G/H(Tk=6) | <S>(T_kd) | G/H(T_kd) | S(CMB) | <S>(dSph) | <S>(MW) | sv_CMB | sv_dSph | sv_MW\n");
    double mgs[] = {155, 165, 175, 187.8, 220, 302, 310, 313};
    int nmg = sizeof(mgs)/sizeof(mgs[0]);
    for (int i = 0; i < nmg; i++) {
        double mp = mgs[i] * 1e-3;
        /* T_osc from osc.py: vk = m_g' / (2*sqrt(2)*e'), dm = 2*(v'/sqrt2 / MP)^2 * vk */
        double vk = mp / (2.0 * sqrt(2.0) * sqrt(4.0 * M_PI * al));
        double dm = 2.0 * pow(5.7e7 / MP, 2) * vk;
        double T_osc = sqrt(dm * Mpl / (1.66 * sqrt(g)));
        double H = 1.66 * sqrt(g) * T_osc * T_osc / Mpl;
        double s = (2.0 * M_PI * M_PI / 45.0) * g * pow(T_osc, 3);
        double GH0 = 0.5 * Y * s * sv0_Dirac / H;

        /* Case A: osc.py Tk = 6 GeV -> T_DM = T_osc^2 / 6 -> v_scale = sqrt(4 * T_DM / m) */
        double T_DM_6 = T_osc * T_osc / 6.0;
        double v_scale_6 = sqrt(4.0 * T_DM_6 / m);
        double S_tk6 = avg_sommerfeld_mb(al, m, mp, v_scale_6);

        /* Case B: true kinetic decoupling T'_kd ~ 12-23 MeV -> at T_osc ~ 21-30 MeV, T_DM ~ x * T_osc (x~0.45) */
        double T_DM_true = 0.45 * T_osc;
        double v_scale_true = sqrt(4.0 * T_DM_true / m);
        double S_tkt = avg_sommerfeld_mb(al, m, mp, v_scale_true);

        /* Indirect detection: CMB (v_rel=1e-6), dSph (v0=14.1 km/s -> v_scale=20 km/s), MW (v0=220 km/s -> v_scale=311 km/s) */
        double S_cmb  = sommerfeld_yukawa(al, m, mp, 1e-6);
        double S_dsph = avg_sommerfeld_mb(al, m, mp, 20.0 / c_kms);
        double S_mw   = avg_sommerfeld_mb(al, m, mp, sqrt(2.0) * 220.0 / c_kms);

        printf("%9.1f | %10.2f | %9.2f | %9.4f | %9.2f | %9.5f | %6.1f | %9.2f | %7.2f | %.2e | %.2e | %.2e\n",
               mgs[i], T_osc*1e3, S_tk6, GH0*S_tk6, S_tkt, GH0*S_tkt, S_cmb, S_dsph, S_mw,
               sv0_eff_cm3s*S_cmb, sv0_eff_cm3s*S_dsph, sv0_eff_cm3s*S_mw);
    }

    /* Also check Hulthen cross-check at 155, 310 MeV */
    printf("\n# Hulthen check (v_rel=1e-6): 155 MeV: exact=%.2f Hulthen=%.2f | 310 MeV: exact=%.2f Hulthen=%.2f\n",
           sommerfeld_yukawa(al, m, 0.155, 1e-6), sommerfeld_hulthen(al, m, 0.155, 1e-6),
           sommerfeld_yukawa(al, m, 0.310, 1e-6), sommerfeld_hulthen(al, m, 0.310, 1e-6));
    return 0;
}
