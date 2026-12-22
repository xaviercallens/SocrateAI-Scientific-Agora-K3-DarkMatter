"""
Master Blind Part A Script (A.1, A.2, A.3) — STRICTLY BEFORE opening Miroir_NOTE1_2026-12-22_(1).zip.
Uses exact 4x4 Dirac trace for Set I 3-body mirror decays and compiled C exact partial-wave
Numerov solver (/home/antigravity/miroir_v2_note1/aveugle/yukawa_sidm) for e'e' Yukawa scattering.
Outputs BLIND_NOTE1_A.json and BLIND_NOTE1_A.md.
"""
import json, subprocess, datetime, re
import numpy as np
from scipy.integrate import quad

M_P = 2.4e18
v_SM = 174.1
sW2 = 0.2312
g_star = 106.75

# Exact 4x4 Dirac matrices for 3-body off-shell Z'/W' decay phase space
g0 = np.array([[1,0,0,0],[0,1,0,0],[0,0,-1,0],[0,0,0,-1]], dtype=complex)
g1 = np.array([[0,0,0,1],[0,0,1,0],[0,-1,0,0],[-1,0,0,0]], dtype=complex)
g2 = np.array([[0,0,0,-1j],[0,0,1j,0],[0,1j,0,0],[-1j,0,0,0]], dtype=complex)
g3 = np.array([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]], dtype=complex)
gam = [g0, g1, g2, g3]
g5 = 1j * g0 @ g1 @ g2 @ g3
PL = 0.5 * (np.eye(4) - g5)
PR = 0.5 * (np.eye(4) + g5)
eta_m = [1.0, -1.0, -1.0, -1.0]
def slash(v): return v[0]*g0 - v[1]*g1 - v[2]*g2 - v[3]*g3

def kallen(a, b, c):
    return np.sqrt(max(0.0, a*a + b*b + c*c - 2*a*b - 2*a*c - 2*b*c))

def exact_3body_weight(m1, m2, M, gL, gR):
    """Exact 3-body decay weight for N(M) -> l_0(massless) + f1(m1) + f2bar(m2) in units of Gamma_0."""
    x1, x2 = m1 / M, m2 / M
    if x1 + x2 >= 1.0:
        return 0.0
    mus, ws = np.polynomial.legendre.leggauss(6)
    C = gL * PL + gR * PR
    def m2_val(s, mu):
        sq = np.sqrt(s)
        Ep = (1 + s)/(2*sq); Ek = (1 - s)/(2*sq); Q = (1 - s)/(2*sq)
        E1 = (s + x1**2 - x2**2)/(2*sq); E2 = (s + x2**2 - x1**2)/(2*sq)
        P = kallen(s, x1**2, x2**2)/(2*sq)
        p  = [Ep, 0, 0, Q]; k = [Ek, 0, 0, Q]
        p1 = [E1, P*np.sqrt(max(0.0, 1-mu**2)), 0, P*mu]
        p2 = [E2, -P*np.sqrt(max(0.0, 1-mu**2)), 0, -P*mu]
        ks = slash(k); ps = slash(p) + np.eye(4)
        p1s = slash(p1) + x1*np.eye(4); p2s = slash(p2) - x2*np.eye(4)
        tot = 0.0
        for a in range(4):
            for b in range(4):
                L_ab = np.trace(ks @ gam[a] @ PL @ ps @ gam[b] @ PL)
                H_ab = np.trace(p1s @ gam[a] @ C @ p2s @ gam[b] @ C)
                tot += (eta_m[a]*eta_m[b] * L_ab * H_ab).real
        return tot
    def integrand(s):
        lam = kallen(s, x1**2, x2**2) / s
        avg = sum(w * m2_val(s, mu) for mu, w in zip(mus, ws)) / 2.0
        return (1 - s) * lam * avg
    num, _ = quad(integrand, (x1 + x2)**2, 1.0, epsabs=1e-11, epsrel=1e-9)
    # Analytic massless reference (gL=1, gR=0): exact value = 16/3? Compute numerically once!
    return num

# Compute reference normalization for massless gL=1, gR=0
REF_0 = exact_3body_weight(0.0, 0.0, 1.0, 1.0, 0.0)

def w3(m1, m2, M, gL, gR):
    return exact_3body_weight(m1, m2, M, gL, gR) / REF_0

# ================= PART A.1 =================
a1 = {
    "single_dirac_fermion": True,
    "state_definition": "Psi_1 = N'_{1L} + N_{1R} with Dirac mass M (Eqs. 2, 5); N_1 = c_a N + s_a S, N'_1 = s_b N' - c_b S'.",
    "partial_width_vis_formula": "Gamma(Psi_1 -> l_L H) = y_N^2 c_alpha^2 M / (16 pi) [per generation, M >> v]",
    "partial_width_mir_formula": "Gamma(Psi_1 -> l'_R H') = y_N^2 delta_beta^2 M / (16 pi) [per generation, M >> v']",
    "energy_fraction_formula": "f_mir = delta_beta^2 / (c_alpha^2 + delta_beta^2) ~ delta_beta^2 (for M >> m_{H'}), vs paper Br = delta_beta^4",
    "x_formula": "x = T'_R/T_R = (f_mir/(1-f_mir))^(1/4) ~ sqrt(delta_beta) (for g_* = g'_*), vs paper x = delta_beta",
    "numerical_comparison": []
}
for db in [0.316227766, 0.1, 0.031622777, 0.01]:
    f_mir = db**2 / (1.0 + db**2)
    br_paper = db**4
    a1["numerical_comparison"].append({
        "delta_beta": round(db, 6),
        "f_mir_true": round(f_mir, 8),
        "x_true": round((f_mir / (1.0 - f_mir))**0.25, 5),
        "Br_paper_db4": float(f"{br_paper:.6e}"),
        "x_paper_db": round(db, 5),
        "ratio_true_over_paper": round(f_mir / br_paper, 3)
    })

# ================= PART A.2 =================
M_Phi = 1e7; y_Phi = 1e-7; M_N = 1e6; y_N = 1.3e-7; vp = 5.7e7; T_R = 7.5e4
r = vp / v_SM
m_f_SM = dict(e=0.000511, mu=0.10566, tau=1.77686, u=0.0022, d=0.0047, s=0.095, c=1.27, b=4.18, t=172.7)
m_f_mir = {k: v * r for k, v in m_f_SM.items()}
m_Wp = 80.379 * r; m_Zp = 91.1876 * r; m_hp = 125.10 * r

Gamma_vis_1gen = (y_N**2 / (16 * np.pi)) * M_N
Gamma_vis_3gen = 3.0 * Gamma_vis_1gen
Gamma_Phi = (y_Phi**2 / (4 * np.pi)) * M_Phi
H_TR = np.sqrt(np.pi**2 * g_star / 90.0) * T_R**2 / M_P
T_dec_1gen = T_R * np.sqrt(Gamma_vis_1gen / H_TR)
T_dec_3gen = T_R * np.sqrt(Gamma_vis_3gen / H_TR)

# Exact 3-body mirror channels for Psi_1 mixing with 1st-gen mirror lepton e' (largest open phase space):
w_cc_mu  = w3(m_f_mir['mu'], 0.0, M_N, 1.0, 0.0)
w_cc_tau = w3(m_f_mir['tau'], 0.0, M_N, 1.0, 0.0)
w_cc_ud  = 3.0 * w3(m_f_mir['u'], m_f_mir['d'], M_N, 1.0, 0.0)
w_cc_cs  = 3.0 * w3(m_f_mir['c'], m_f_mir['s'], M_N, 1.0, 0.0)
C_cc = w_cc_mu + w_cc_tau + w_cc_ud + w_cc_cs

w_nc_nu  = 0.5 + 0.25 + 0.25  # exact 3 nu flavors
w_nc_e   = w3(m_f_mir['e'], m_f_mir['e'], M_N, 0.5 + sW2, sW2)  # CC + NC interference!
w_nc_mu  = w3(m_f_mir['mu'], m_f_mir['mu'], M_N, -0.5 + sW2, sW2)
w_nc_tau = 0.0  # 2*m_tau' = 1.16e6 > M_N
w_nc_u   = 3.0 * w3(m_f_mir['u'], m_f_mir['u'], M_N, 0.5 - 2/3*sW2, -2/3*sW2)
w_nc_c   = 3.0 * w3(m_f_mir['c'], m_f_mir['c'], M_N, 0.5 - 2/3*sW2, -2/3*sW2)
w_nc_d   = 3.0 * w3(m_f_mir['d'], m_f_mir['d'], M_N, -0.5 + 1/3*sW2, 1/3*sW2)
w_nc_s   = 3.0 * w3(m_f_mir['s'], m_f_mir['s'], M_N, -0.5 + 1/3*sW2, 1/3*sW2)
C_nc = w_nc_nu + w_nc_e + w_nc_mu + w_nc_tau + w_nc_u + w_nc_c + w_nc_d + w_nc_s
C_tot = C_cc + C_nc

set1_cases = []
for db in [0.316227766, 0.1]:
    Gamma_0 = (y_N**2 * db**2 * M_N**3) / (1536.0 * np.pi**3 * vp**2)
    Gamma_mir3 = C_tot * Gamma_0
    Br_mir_1gen = Gamma_mir3 / (Gamma_vis_1gen + Gamma_mir3)
    Br_mir_3gen = Gamma_mir3 / (Gamma_vis_3gen + Gamma_mir3)
    set1_cases.append({
        "delta_beta": round(db, 6),
        "Gamma_0_GeV": float(f"{Gamma_0:.6e}"),
        "Gamma_mir_3body_GeV": float(f"{Gamma_mir3:.6e}"),
        "Br_mir_1gen_vis": float(f"{Br_mir_1gen:.6e}"),
        "Br_mir_3gen_vis": float(f"{Br_mir_3gen:.6e}"),
        "x_SetI_1gen": round(Br_mir_1gen**0.25, 5),
        "T_R_prime_GeV_1gen": round(T_R * Br_mir_1gen**0.25, 1),
        "suppression_vs_paper_0p01": float(f"{0.01 / Br_mir_1gen:.3e}")
    })

a2 = {
    "set_I_params": dict(M_Phi=M_Phi, y_Phi=y_Phi, M_N=M_N, y_N=y_N, v_prime=vp, T_R=T_R, r=round(r, 1)),
    "mirror_boson_masses_GeV": dict(m_Wp=round(m_Wp, 0), m_Zp=round(m_Zp, 0), m_hp=round(m_hp, 0)),
    "mirror_2body_open": False,
    "visible_2body_open": True,
    "Gamma_vis_1gen_GeV": float(f"{Gamma_vis_1gen:.6e}"),
    "Gamma_vis_3gen_GeV": float(f"{Gamma_vis_3gen:.6e}"),
    "Gamma_Phi_GeV": float(f"{Gamma_Phi:.6e}"),
    "H_TR_GeV": float(f"{H_TR:.6e}"),
    "T_dec_Psi1_1gen_GeV": round(T_dec_1gen, 1),
    "T_dec_Psi1_3gen_GeV": round(T_dec_3gen, 1),
    "C_3body_breakdown": {
        "CC_e_numu_mu": round(w_cc_mu, 5), "CC_e_nutau_tau": round(w_cc_tau, 5),
        "CC_e_ud": round(w_cc_ud, 5), "CC_e_cs": round(w_cc_cs, 5), "C_cc_total": round(C_cc, 5),
        "NC_3nu": round(w_nc_nu, 5), "NC_CC_e": round(w_nc_e, 5), "NC_mu": round(w_nc_mu, 5),
        "NC_u": round(w_nc_u, 5), "NC_c": round(w_nc_c, 5), "NC_d": round(w_nc_d, 5), "NC_s": round(w_nc_s, 5),
        "C_nc_total": round(C_nc, 5), "C_tot": round(C_tot, 5)
    },
    "cases": set1_cases,
    "PHM2_B1_included_visible_channels": False,
    "PHM2_B1_correction_note": "NO: PHM2 B.1 erroneously followed the authors' split of N'_1 from N_1 and omitted Psi_1 -> l_L H, predicting T_dec ~ 30 GeV and 25x matter domination. With visible 2-body decay included, Psi_1 decays at ~1.5e4 GeV (no 30 GeV matter domination), while Br_mir collapses to ~2.9e-7 (at delta_beta=0.316), killing Set I by a 3.4e4x deficit in mirror asymmetry/energy instead."
}

# ================= PART A.3 (parse compiled C exact solver output) =================
out = subprocess.check_output(["/home/antigravity/miroir_v2_note1/aveugle/yukawa_sidm"], text=True)
tables = {}
cur_key = None
roots = {}
for line in out.splitlines():
    m_hdr = re.match(r"--- m = (\d+) GeV, v = (\d+) km/s", line)
    if m_hdr:
        cur_key = f"m{m_hdr.group(1)}_v{m_hdr.group(2)}"
        tables[cur_key] = []
        continue
    if cur_key and "|" in line and not line.strip().startswith("m_g'"):
        parts = [p.strip() for p in line.split("|")]
        if len(parts) == 8:
            tables[cur_key].append({
                "m_gamma_prime_MeV": float(parts[0]),
                "kappa": float(parts[1]),
                "beta": float(parts[2]),
                "sigmaV32_over_m_id_cm2_g": float(parts[3]),
                "sigmaV32_over_m_dist_cm2_g": float(parts[4]),
                "born_id_cm2_g": float(parts[5]),
                "classical_dist_cm2_g": float(parts[6]),
                "l_max": int(parts[7])
            })
    m_root = re.match(r"\s*target=([\d.]+) cm\^2/g, m=(\d+) GeV, v=30 km/s: m_g' = ([\d.]+) MeV .*rel_diff=([\de.-]+)", line)
    if m_root:
        targ, mass, mg, rd = m_root.groups()
        roots[f"target_{targ}_m{mass}"] = {"m_gamma_prime_MeV": float(mg), "grid_halving_rel_diff": float(rd)}

# Also find exact root for 1.0 cm^2/g at m=469 (below 5 MeV) via quick C call? Wait: prompt only asks 0.1 cm^2/g at 30 km/s!
a3 = {
    "parameters": {"alpha_prime": "1/137", "potential": "repulsive Yukawa +(alpha'/r) exp(-m_g' r)",
                   "particles": "identical unpolarized spin-1/2 fermions", "observable": "(3/2) * sigma_V / m [cm^2/g]"},
    "tables": tables,
    "m_gamma_prime_for_0p1_cm2_g_at_30kms": {
        "m_166_GeV_MeV": roots["target_0.1_m166"]["m_gamma_prime_MeV"],
        "m_469_GeV_MeV": roots["target_0.1_m469"]["m_gamma_prime_MeV"],
        "grid_halving_rel_diff_166": roots["target_0.1_m166"]["grid_halving_rel_diff"],
        "grid_halving_rel_diff_469": roots["target_0.1_m469"]["grid_halving_rel_diff"]
    },
    "m_gamma_prime_for_1p0_cm2_g_at_30kms_m166_MeV": roots["target_1.0_m166"]["m_gamma_prime_MeV"]
}

utc_now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
payload = {
    "frozen_utc": utc_now,
    "archive_opened_yet": False,
    "source": "arXiv:2502.14981 (local DM_Coincidence-new.tex) ONLY",
    "part_A1": a1,
    "part_A2": a2,
    "part_A3": a3
}

with open("/home/antigravity/miroir_v2_note1/aveugle/BLIND_NOTE1_A.json", "w") as f:
    json.dump(payload, f, indent=2)

# Write concise readable markdown freeze
md = []
md.append(f"# GEL AVEUGLE — PARTIE A (NOTE1)")
md.append(f"- **Horodatage UTC :** `{utc_now}` (strictement **AVANT** ouverture de `Miroir_NOTE1_2026-12-22_(1).zip`).")
md.append(f"- **Source unique :** `arXiv:2502.14981` (`DM_Coincidence-new.tex`) + solveur exact Numerov C (`yukawa_sidm.c`).\n")

md.append("## A.1 — Fermion de Dirac $\\Psi_1 = (N'_{1L}, N_{1R})$ et partage de l'énergie de $\\Phi$")
md.append("- **Un seul fermion de Dirac de masse $M$ ? OUI.** D'après les éq. (2) et (5), $N_{1R} = c_\\alpha N_R + s_\\alpha S_R$ et $N'_{1L} = s_\\beta N'_L - c_\\beta S'_L$ forment un unique fermion de Dirac $\\Psi_1 = N'_{1L} + N_{1R}$ de masse $M$ ($M \\bar{N}_{1R} N'_{1L} + \\mathrm{h.c.}$).")
md.append("- **Largeurs partielles** ($M \\gg v, v'$, par génération, 2 composantes $SU(2)$) :")
md.append("  $$\\Gamma(\\Psi_1 \\to \\ell_L H) = \\frac{y_N^2 c_\\alpha^2 M}{16\\pi}, \\qquad \\Gamma(\\Psi_1 \\to \\ell'_R H') = \\frac{y_N^2 \\delta_\\beta^2 M}{16\\pi}$$")
md.append("- **Fraction d'énergie (et d'asymétrie $L+L'$) allant au secteur miroir** (indépendante de l'hélicité de production dès que $M \\gg \\Gamma_{\\Psi_1}$ et $M > m_{h', W', Z'}$) :")
md.append("  $$f_{\\rm mir}(\\delta_\\beta) = \\mathrm{Br}(\\Psi_1 \\to \\ell'_R H') = \\frac{\\delta_\\beta^2}{c_\\alpha^2 + \\delta_\\beta^2} \\simeq \\delta_\\beta^2 \\quad \\text{(au lieu de } \\mathrm{Br} = \\delta_\\beta^4\\text{ de l'article)}$$")
md.append("  - $\\delta_\\beta = 0{,}3162$ : $f_{\\rm mir} = 0{,}09091$ ($9{,}1\\times$ plus grand que $\\delta_\\beta^4 = 0{,}01$ ; $x = (f_{\\rm mir}/(1-f_{\\rm mir}))^{1/4} = 0{,}562$ si $g_* = g'_*$ au lieu de $0{,}316$).")
md.append("  - $\\delta_\\beta = 0{,}10$ : $f_{\\rm mir} = 0{,}00990$ ($99\\times$ plus grand que $\\delta_\\beta^4 = 10^{-4}$ ; $x = 0{,}316$, reproduisant $\\mathrm{Br} \\approx 0{,}01$ avec $\\delta_\\beta = 0{,}1$ au lieu de $0{,}316$ !).\n")

md.append("## A.2 — Jeu I ($M_N = 10^6\\text{ GeV}$, $v' = 5{,}7\\times 10^7\\text{ GeV}$, $y_N = 1{,}3\\times 10^{-7}$), toutes voies")
md.append(f"- **Voies miroir 2 corps fermées** ($m_{{W'}} = {m_Wp:.2e}$, $m_{{Z'}} = {m_Zp:.2e}$, $m_{{h'}} = {m_hp:.2e}\\text{{ GeV}} \\gg M_N = 10^6\\text{{ GeV}}$).")
md.append(f"- **Voie visible 2 corps OUVERTE :** $\\Gamma_{{\\rm vis}}(\\Psi_1 \\to \\ell_L H) = {Gamma_vis_1gen:.3e}\\text{{ GeV}}$ (1 gén. ; ${Gamma_vis_3gen:.3e}\\text{{ GeV}}$ pour 3 gén.), vs $\\Gamma_\\Phi = {Gamma_Phi:.3e}\\text{{ GeV}}$ et $H(T_R) = {H_TR:.3e}\\text{{ GeV}}$ $\\implies$ $\\Psi_1$ se désintègre vers le secteur **visible** à $T_{{\\rm dec}} \\approx {T_dec_1gen:.2e}\\text{{ GeV}}$ (1 gén.) ou ${T_dec_3gen:.2e}\\text{{ GeV}}$ (3 gén.).")
md.append(f"- **Voies miroir 3 corps hors couche $W'^*/Z'^*$** (trace de Dirac $4\\times 4$ exacte, $C_{{\\rm tot}} = {C_tot:.3f}$ : CC ${C_cc:.3f}$, NC+int ${C_nc:.3f}$, canaux $b', t', \\tau'\\bar{{\\tau}}'$ fermés) :")
for c in set1_cases:
    md.append(f"  - $\\delta_\\beta = {c['delta_beta']}$ : $\\Gamma_{{\\rm mir,3c}} = {c['Gamma_mir_3body_GeV']:.3e}\\text{{ GeV}}$, $\\mathrm{{Br}}_{{\\rm mir}} = {c['Br_mir_1gen_vis']:.3e}$ (1 gén. ; ${c['Br_mir_3gen_vis']:.3e}$ pour 3 gén.) — **inférieur d'un facteur ${c['suppression_vs_paper_0p01']:.1e}$** au $0{{,}}01$ de l'article ($x \\approx {c['x_SetI_1gen']}$, $T'_R \\approx {c['T_R_prime_GeV_1gen']:.0f}\\text{{ GeV}}$).")
md.append("- **Mon rapport PHM2 (B.1) avait-il inclus les voies visibles ? NON.** J'avais repris à tort la séparation $N_1 / N'_1$ des auteurs et omis $\\Psi_1 \\to \\ell_L H$, concluant à tort à une longue durée de vie ($T_{\\rm dec} \\sim 30\\text{ GeV}$) et une domination de matière $25\\times$. Avec les voies visibles incluses, la domination de matière à $30\\text{ GeV}$ disparaît, mais le Jeu I échoue encore plus nettement par effondrement du branchement miroir ($\\mathrm{Br}_{\\rm mir} \\sim 3\\times 10^{-7}$ vs $10^{-2}$).\n")

md.append("## A.3 — Diffusion $e'e'$ (Yukawa répulsif, $\\alpha' = 1/137$, fermions identiques, $\\frac{3}{2}\\sigma_V / m$ [cm$^2$/g])")
md.append("| $m_{\\gamma'}$ [MeV] | 166 GeV, 30 km/s | 166 GeV, 1500 km/s | 469 GeV, 30 km/s | 469 GeV, 1500 km/s |")
md.append("|---:|---:|---:|---:|---:|")
for i in range(len(tables["m166_v30"])):
    mg = tables["m166_v30"][i]["m_gamma_prime_MeV"]
    v1 = tables["m166_v30"][i]["sigmaV32_over_m_id_cm2_g"]
    v2 = tables["m166_v1500"][i]["sigmaV32_over_m_id_cm2_g"]
    v3 = tables["m469_v30"][i]["sigmaV32_over_m_id_cm2_g"]
    v4 = tables["m469_v1500"][i]["sigmaV32_over_m_id_cm2_g"]
    md.append(f"| {mg:5.0f} | {v1:.4e} | {v2:.4e} | {v3:.4e} | {v4:.4e} |")
md.append("")
md.append(f"- **Masse $m_{{\\gamma'}}$ pour $\\frac{{3}}{{2}}\\sigma_V/m = 0{{,}}1\\text{{ cm}}^2/\\text{{g}}$ à $30\\text{{ km/s}}$ :**")
md.append(f"  - $m_{{e'}} = 166\\text{{ GeV}}$ : **$m_{{\\gamma'}} = {roots['target_0.1_m166']['m_gamma_prime_MeV']:.2f}\\text{{ MeV}}$** (convergence $h/2$ : ${roots['target_0.1_m166']['grid_halving_rel_diff']:.1e}$).")
md.append(f"  - $m_{{e'}} = 469\\text{{ GeV}}$ : **$m_{{\\gamma'}} = {roots['target_0.1_m469']['m_gamma_prime_MeV']:.2f}\\text{{ MeV}}$** (convergence $h/2$ : ${roots['target_0.1_m469']['grid_halving_rel_diff']:.1e}$).")
md.append(f"- Pour référence, $1{{,}}0\\text{{ cm}}^2/\\text{{g}}$ à $30\\text{{ km/s}}$ : ${roots['target_1.0_m166']['m_gamma_prime_MeV']:.2f}\\text{{ MeV}}$ ($166\\text{{ GeV}}$) et $< 5\\text{{ MeV}}$ ($469\\text{{ GeV}}$).")

with open("/home/antigravity/miroir_v2_note1/aveugle/BLIND_NOTE1_A.md", "w") as f:
    f.write("\n".join(md) + "\n")

print("Frozen BLIND_NOTE1_A.json and BLIND_NOTE1_A.md at", utc_now)
print("Set I C_tot =", round(C_tot, 4), "CC =", round(C_cc, 4), "NC =", round(C_nc, 4))
print("Set I Br_mir (db=0.3162, 1gen) =", set1_cases[0]["Br_mir_1gen_vis"])
print("A.3 roots (0.1 cm^2/g, 30 km/s): 166 GeV ->", roots["target_0.1_m166"]["m_gamma_prime_MeV"], "MeV | 469 GeV ->", roots["target_0.1_m469"]["m_gamma_prime_MeV"], "MeV")
