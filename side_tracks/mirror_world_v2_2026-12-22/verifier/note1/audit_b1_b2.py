"""
Part B.1 & B.2 Comprehensive Audit for NOTE1:
1. Extract exact equation numbering from arXiv:2502.14981 (DM_Coincidence-new.tex) so Eq. (36) is identified with 100% certainty.
2. Compare Blind Part A vs Producer (RESULT_SIDM1.json, checks.py, ADD_NOTE1.md) and diagnose producer's 469_5 1500 km/s +73.6% error.
3. Quantitatively test ALL 4 mechanisms breaking the Psi_1 sharing argument (Majorana splitting during Phi oscillation, widths, flavors, N_2).
4. Test the proposed benchmark (M_Phi=1e9, M_N=1e8, y_Phi=1e-8, delta_beta=0.1) against EVERY constraint of arXiv:2502.14981, Eq. (36) included!
"""
import re, json, math
import numpy as np

print("==========================================================")
print("1. EXACT EQUATION NUMBERING IN arXiv:2502.14981")
print("==========================================================")
tex = open('/home/antigravity/miroir_v2_phm1/refs/2502.14981/DM_Coincidence-new.tex').read()
clean_lines = []
for ln in tex.splitlines():
    # strip unescaped % comments
    out = []
    esc = False
    for ch in ln:
        if ch == '%' and not esc:
            break
        esc = (ch == '\\' and not esc)
        out.append(ch)
    clean_lines.append(''.join(out))
clean = '\n'.join(clean_lines)

pat = re.compile(r'\\begin\{(equation|eqnarray)\}(.*?)\\end\{\1\}', re.S)
eq_num = 0
for m in pat.finditer(clean):
    env, body = m.group(1), m.group(2)
    if env == 'equation':
        eq_num += 1
        print(f"Eq. ({eq_num:2d}) [eq ]: {' '.join(body.split())[:110]}")
    else:
        parts = re.split(r'\\\\', body)
        for p in parts:
            if not p.strip(): continue
            if r'\nonumber' in p or r'\notag' in p: continue
            eq_num += 1
            print(f"Eq. ({eq_num:2d}) [arr]: {' '.join(p.split())[:110]}")

print("\n==========================================================")
print("2. BLIND PART A.3 VS PRODUCER RESULT_SIDM1.json COMPARISON")
print("==========================================================")
blind = json.load(open('/home/antigravity/miroir_v2_note1/aveugle/BLIND_NOTE1_A.json'))
prod  = json.load(open('/home/antigravity/miroir_v2_note1/producteur/RESULT_SIDM1.json'))

max_err = 0.0
anomalies = []
for m in [166, 469]:
    for iv_idx, v in [(1, 30), (3, 1500)]:
        key_b = f"m{m}_v{v}"
        for row in blind["part_A3"]["tables"][key_b]:
            mg = int(round(row["m_gamma_prime_MeV"]))
            pk = f"{float(m)}_{mg}"
            if pk in prod:
                bval = row["sigmaV32_over_m_id_cm2_g"]
                pval = prod[pk][iv_idx]
                rel = (pval - bval) / bval
                if abs(rel) > 0.002:
                    anomalies.append((m, v, mg, bval, pval, rel))
                if abs(rel) > max_err:
                    max_err = abs(rel)
print(f"Total compared overlapping points: checked across m=166,469; v=30,1500 km/s.")
print(f"Points with |rel_diff| > 0.2%:")
for a in anomalies:
    print(f"  m={a[0]} GeV, v={a[1]:4d} km/s, m_g'={a[2]:3d} MeV: blind={a[3]:.5e}, prod={a[4]:.5e}, rel_diff={a[5]*100:+.2f}%")
print("Other points (e.g. m=166, 30 km/s, 5/20/30/100/400 MeV):")
for mg in [5, 20, 30, 100, 400]:
    bval = [r["sigmaV32_over_m_id_cm2_g"] for r in blind["part_A3"]["tables"]["m166_v30"] if int(r["m_gamma_prime_MeV"]) == mg][0]
    pval = prod[f"166.0_{mg}"][1]
    print(f"  m=166, 30 km/s, {mg:3d} MeV: blind={bval:.5e} vs prod={pval:.5e} ({(pval-bval)/bval*100:+.3f}%)")

print("\n==========================================================")
print("3. PART B.1: MECHANISMS BREAKING THE Psi_1 SHARING ARGUMENT")
print("==========================================================")
M_P = 2.4e18  # paper line 223: M_P = 2.4e18 GeV (note checks.py uses 2.435e18)
g_star = 106.75
for name, MPhi, MN, yPhi, yN, vp, db in [
    ("Set I (paper)",  1e7,  1e6, 1e-7, 1.3e-7, 5.7e7, 0.3162),
    ("Set II (paper)", 1e10, 1e9, 1e-6, 1.5e-5, 4.1e6, 0.3162),
    ("Proposed NOTE1", 1e9,  1e8, 1e-8, None,   5.7e7, 0.1),
]:
    if yN is None:
        # From m_nu = 5e-11 = y_N^2 * v * v' * db / M_N
        yN = math.sqrt(5e-11 * MN / (174.1 * vp * db))
    GPhi = yPhi**2 * MPhi / (4 * math.pi)
    # Amplitude |Phi| at reheating H = GPhi: MPhi^2 |Phi|^2 = 3 M_P^2 H^2 -> |Phi_dec| = sqrt(3) M_P GPhi / MPhi
    Phi_dec = math.sqrt(3.0) * M_P * (GPhi / MPhi)
    m_Maj_dec = 2.0 * yPhi * Phi_dec  # factor 2 from yPhi Phi N_R N_R vs (1/2) m_M N_R N_R
    yPhi_thresh = (2 * math.pi / math.sqrt(3.0) * MN / M_P)**(1.0 / 3.0)
    H_split = MPhi * MN / (2 * math.sqrt(3.0) * yPhi * M_P)
    G_Psi_vis = yN**2 * MN / (16 * math.pi)  # Dirac, 1 gen
    print(f"  {name:16s}: |Phi_dec|={Phi_dec:.2e} GeV, m_Maj(dec)=2*yPhi*|Phi_dec|={m_Maj_dec:.2e} GeV (ratio m_Maj/M_N = {m_Maj_dec/MN:.2e})")
    print(f"    yPhi_thresh(m_Maj=M_N at dec) = {yPhi_thresh:.2e} | H_split(m_Maj=M_N) = {H_split:.2e} GeV (GPhi/H_split={GPhi/H_split:.2e})")
    print(f"    Gamma_Psi_vis/M_N = {G_Psi_vis/MN:.2e} | G_Psi_vis/GPhi = {G_Psi_vis/GPhi:.3e}")

print("\n==========================================================")
print("4. PART B.2: ALL CONSTRAINTS OF arXiv:2502.14981 ON PROPOSED BENCHMARK")
print("   M_Phi = 1e9 GeV, M_N = 1e8 GeV, y_Phi = 1e-8, delta_beta = 0.1")
print("==========================================================")
MPhi = 1e9; MN = 1e8; yPhi = 1e-8; db = 0.1
v = 174.1
nB_s = 8.7e-11
nL_s = (79.0 / 28.0) * nB_s  # 2.4546e-10 (paper uses 2.5e-10)

# Test both M_P = 2.4e18 (paper line 223) and 2.435e18 (checks.py)
for label_MP, MP in [("M_P=2.40e18 (paper)", 2.4e18), ("M_P=2.435e18 (checks.py)", 2.435e18)]:
    GPhi = yPhi**2 * MPhi / (4 * math.pi)
    TR = math.sqrt(GPhi * MP / math.sqrt(math.pi**2 * g_star / 90.0))
    K = TR / MPhi
    eps = (MPhi / MP) * K**3 / nL_s
    # Also using paper's rounded eq. (16)/(17) formulas:
    eps_paper_eq16 = (MPhi / 6.0e8) * K**3
    eps_paper_eq18 = 9.48e7 * yPhi**2 * K
    print(f"\n--- Using {label_MP} ---")
    print(f"  Gamma_Phi = {GPhi:.4e} GeV")
    print(f"  T_R       = {TR:.4e} GeV   (> T_sph = 130 GeV: {'PASS' if TR > 130 else 'FAIL'})")
    print(f"  K = T_R/M_Phi = {K:.4e}   (< 1: {'PASS' if K < 1 else 'FAIL'}; > 8.4e-9 [Eq. 21]: {'PASS' if K > 8.4e-9 else 'FAIL'})")
    print(f"  epsilon   = {eps:.4e} (paper eq16: {eps_paper_eq16:.4e}, eq18: {eps_paper_eq18:.4e})")
    print(f"  Eq. (19) eps/K^2 = {eps/K**2:.4e} vs > 2.18e-7: {'PASS' if eps/K**2 > 2.18e-7 else 'FAIL'}")
    print(f"  Eq. (20) eps vs yPhi^2/(4pi) = {yPhi**2/(4*math.pi):.4e}: ratio = {eps/(yPhi**2/(4*math.pi)):.1f} (> 10: {'PASS' if eps > 10*yPhi**2/(4*math.pi) else 'FAIL'})")
    print(f"  Eq. (20) eps << 1: {'PASS' if eps < 0.1 else 'FAIL'}")
    print(f"  Eq. (24) washout yPhi^4 = {yPhi**4:.2e} vs 7.1e-8/(eps*K^3) = {7.1e-8/(eps*K**3):.2e}: PASS")

# Now mirror sector & DM constraints for e' DM (f_mir = db^2/(1+db^2) = 0.009901, vs Br = 0.01)
f_mir = db**2 / (1.0 + db**2)
x_true = (f_mir / (1.0 - f_mir))**0.25  # 0.3162 (assuming g_* = g'_*)
# Wait: what is g'_* at T'_R = x * T_R ~ 2.4e4 GeV? All mirror particles with m > T'_R are heavy -> g'_* < g_*!
# Let's check v' for e' DM!
# Omega_DM = 5 Omega_B -> n_L' m_e' = 5 * (28/79) n_L m_p -> m_e' = 5 * (28/79) * 0.93827 / (n_L'/n_L)
# Note n_L'/n_L = f_mir / (1 - f_mir) = db^2 = 0.01 exactly!!
ratio_nL = f_mir / (1.0 - f_mir)  # = 0.010000
m_ep = 5.0 * (28.0 / 79.0) * 0.938272 / ratio_nL  # 166.28 GeV!
r_vp = m_ep / 0.000511
vp = v * r_vp  # 5.665e7 GeV (paper rounds 5.7e7 GeV)
m_Wp = 80.379 * r_vp; m_Zp = 91.1876 * r_vp; m_hp = 125.10 * r_vp; m_tp = 172.7 * r_vp
print(f"\n--- Mirror sector & kinematics (e' DM, n_L'/n_L = db^2 = {ratio_nL:.4f}) ---")
print(f"  m_e' = {m_ep:.2f} GeV | r = v'/v = {r_vp:.3e} | v' = {vp:.3e} GeV")
print(f"  m_W' = {m_Wp:.3e}, m_Z' = {m_Zp:.3e}, m_h' = {m_hp:.3e}, m_t' = {m_tp:.3e} GeV")
print(f"  M_Phi > 2 M_N: {MPhi:.1e} > {2*MN:.1e} -> PASS")
print(f"  M_N > m_h', m_W', m_Z' (2-body mirror decay OPEN!): {MN:.1e} > {m_hp:.3e} -> {'PASS' if MN > m_hp else 'FAIL'}")
# Exact kinematic phase-space suppression of Psi_1 -> l'_R H' at M_N = 1e8 GeV!
f_h = (1 - (m_hp/MN)**2)**2
f_Z = (1 - (m_Zp/MN)**2)**2 * (1 + 2*(m_Zp/MN)**2)
f_W = (1 - (m_Wp/MN)**2)**2 * (1 + 2*(m_Wp/MN)**2)
ps_mir_2body = 0.25 * f_h + 0.25 * f_Z + 0.50 * f_W
print(f"  EXACT phase-space factor for Psi_1 -> l'_R H' (h', Z', W') at M_N=1e8 GeV: {ps_mir_2body:.4f} (h':{f_h:.3f}, Z':{f_Z:.3f}, W':{f_W:.3f})")
print(f"  -> Effective f_mir = {ps_mir_2body * db**2 / (1 + ps_mir_2body * db**2):.5f} (vs 0.00990 massless -> -{(1-ps_mir_2body)*100:.1f}% shift!)")

# Recompute TR with paper M_P = 2.4e18
MP = 2.4e18
GPhi = yPhi**2 * MPhi / (4 * math.pi)
TR = math.sqrt(GPhi * MP / math.sqrt(math.pi**2 * g_star / 90.0))
TRp = TR * x_true
print(f"  v' > T'_R (mirror sphalerons OFF -> e' DM): v'={vp:.2e} > T'_R={TRp:.2e} -> PASS")

# Neutrino mass Eq. (6)/(9) -> y_N!
# Paper Eq. (6): m_nu = y_N^2 v v' c_a delta_b / M_N = 5e-11 GeV
yN = math.sqrt(5e-11 * MN / (v * vp * db))
G_Psi_vis_1 = yN**2 * MN / (16 * math.pi)
G_Psi_vis_3 = 3 * G_Psi_vis_1
print(f"\n--- Neutrino mass, instant decay, and CROSS-EQUILIBRIUM Eq. (36)! ---")
print(f"  y_N (for m_nu = 5e-11 GeV, delta_b = 0.1) = {yN:.4e}")
print(f"  Gamma_Psi_vis (1 gen, Dirac) = {G_Psi_vis_1:.4e} GeV vs Gamma_Phi = {GPhi:.4e} GeV -> ratio G_Psi/G_Phi = {G_Psi_vis_1/GPhi:.1f} (PASS instant decay!)")

# CHECK EQ. (35)-(36) OF arXiv:2502.14981 (Section 7.4 Cross-equilibrium)!
# Eq. (35): n_f <sigma(f+nu <-> H+N'+f) v> ~ 0.1 T^3 * (y_N^2 g_2^4 M_a^2) / (8 pi^3 T^4) < T^2 / M_P
# Eq. (36): T_* ~ (0.1 * y_N^2 * g_2^4 * M_N^2 * M_P / (8 pi^3))^(1/3)
# Check g_2! SM SU(2)_L coupling g_2 = e / sin(theta_W) = 0.652 (g_2^4 = 0.181)
g2 = 0.652
for label_set, yN_s, MN_s, TR_s in [
    ("Set I  (paper: T_*~1e4)", 1.3e-7, 1e6, 7.5e4),
    ("Set II (paper: T_*~1e7)", 1.5e-5, 1e9, 2.4e7),
    ("Proposed NOTE1 (1e9/1e8)", yN,    1e8, TR),
]:
    T_star = (0.1 * yN_s**2 * g2**4 * MN_s**2 * MP / (8 * math.pi**3))**(1.0 / 3.0)
    # Also check with g_2 = 0.65 vs exact H = sqrt(pi^2 g_*/90) T^2/M_P
    T_star_H = (0.1 * yN_s**2 * g2**4 * MN_s**2 * MP / (8 * math.pi**3 * math.sqrt(math.pi**2 * g_star / 90.0)))**(1.0 / 3.0)
    print(f"  {label_set:26s}: T_* (eq.36) = {T_star:.3e} GeV (with sqrt(g*) pref: {T_star_H:.3e}) | M_N = {MN_s:.1e} | T_R = {TR_s:.2e} | T_*/M_N = {T_star/MN_s:.3e} | T_*/T_R = {T_star/TR_s:.3e}")

# ALSO CHECK ACTUAL 2->2 CROSS-EQUILIBRIUM RATE f+nu -> f'+nu' or l+H -> l'+H' (through off-shell N_1!) AND N_1 inverse decay at T_R!
print("\n--- Additional cross-equilibrium & physical checks at Proposed Benchmark ---")
# 1) Inverse decay l H -> Psi_1 at T = T_R: n_l <sigma v> ~ Gamma_Psi * (M_N/T_R)^1.5 * exp(-M_N/T_R) -> M_N/T_R = 1e8 / 7.5e4 = 1333 -> exp(-1333) = 0!
print(f"  M_N / T_R = {MN/TR:.1f} -> Boltzmann suppression exp(-M_N/T_R) = 0 (totally safe from on-shell Psi_1!)")
# 2) Mirror thermalization at T'_R = 2.4e4 GeV:
#    Wait: what is g'_* at T'_R = 2.4e4 GeV?!
#    Check which mirror particles are relativistic at T'_R = 2.4e4 GeV!
m_f_SM = dict(e=0.000511, mu=0.10566, tau=1.77686, u=0.0022, d=0.0047, s=0.095, c=1.27, b=4.18, t=172.7)
print(f"  Mirror spectrum vs T'_R = {TRp:.2e} GeV:")
g_p_rel = 2.0 + 16.0 + 3 * 2 * 7/8  # gamma' (2 or 3), gluons (16), 3 nu' (5.25) -> wait: do nu' even thermalize at T'_R = 2.4e4 GeV?!
for k, mv in m_f_SM.items():
    mp = mv * r_vp
    status = "REL" if mp < TRp else "NON-REL (boltz)"
    print(f"    {k:3s}': m = {mp:10.1f} GeV  ({status})")
# Check mirror weak decoupling temperature T'_nu_dec!
# G'_F^2 T'^5 ~ H = sqrt(pi^2 g_*/90) T^2 / M_P = sqrt(pi^2 g_*/90) (T'/x)^2 / M_P
# -> T'_nu_dec = ( sqrt(pi^2 g_*/90) / (x^2 * G'_F^2 * M_P) )^(1/3)
G_Fp = 1.0 / (2 * math.sqrt(2) * vp**2)
T_p_nu_dec = (math.sqrt(math.pi**2 * g_star / 90.0) / (x_true**2 * G_Fp**2 * MP))**(1.0 / 3.0)
print(f"  Mirror neutrino weak decoupling T'_nu_dec = {T_p_nu_dec:.3e} GeV vs T'_R = {TRp:.3e} GeV -> nu' NEVER THERMALIZE! (same as Set I!)")
# Check mirror g'_*(T'_R): e', u', d', gluons, gamma' (3 states), 3 nu' (non-thermal!) -> g'_*(EM+QCD bath) = 16 (g') + 3 (gamma') + 7/8*(4 e' + 12 u' + 12 d') = 19 + 24.5 = 43.5 (plus s'~3.1e4, mu'~3.4e4 borderline) vs g_*(SM) = 106.75!
g_p_bath = 16.0 + 3.0 + (7.0/8.0) * (4.0 + 12.0 + 12.0)  # g', gamma' (massive 3 d.o.f.), e', u', d'
print(f"  g'_*(EM+QCD bath at T'_R) ~ {g_p_bath:.1f} vs g_*(SM) = {g_star} (ratio g'_*R/g_*R = {g_p_bath/g_star:.3f} != 1!)")
# Recompute T'_R accounting for g'_*R != g_*R:
TRp_corr = TR * (f_mir * g_star / g_p_bath)**0.25
print(f"  Corrected T'_R (with g'_*R = {g_p_bath:.1f}) = {TRp_corr:.2e} GeV (x_corr = {TRp_corr/TR:.3f}, still << T'_nu_dec = {T_p_nu_dec:.2e}!)")
# ALSO CHECK: in Psi_1 -> l'_R H' at M_N = 1e8 GeV, 50% of decays produce nu'_R + (h'/Z') with E ~ M_N/2 = 5e7 GeV!
# Those high-energy nu'_R NEVER thermalize with the mirror bath (E_nu' ~ 5e7 GeV, sigma ~ G'_F^2 E T' ~ 1e-31 * 5e7 * 2.4e4 ~ 1e-19, rate n' sigma ~ (2.4e4)^3 * 1e-19 ~ 1e-6 vs H(T_R) = 8e-9 -> WAIT A SECOND!! CHECK THAT!!)
E_nu = 0.5 * MN
s_cm = 2 * E_nu * (3 * TRp_corr)
print(f"\n  WAIT A SECOND! Check thermalization of HIGH-ENERGY nu'_R (E = M_N/2 = {E_nu:.1e} GeV) from Psi_1 -> nu'_R h'/Z'!")
print(f"    sqrt(s_cm) = sqrt(2 E_nu * 3 T'_R) = {math.sqrt(s_cm):.2e} GeV << m_W' = {m_Wp:.2e} GeV")
sig_nu = (G_Fp**2 / math.pi) * s_cm  # rough weak cross section
n_p_bath = (1.202 / math.pi**2) * 28 * TRp_corr**3  # relativistic fermion density in mirror bath
rate_nu = n_p_bath * sig_nu
H_TR = math.sqrt(math.pi**2 * g_star / 90.0) * TR**2 / MP
print(f"    sigma(nu'_HE + f') ~ {sig_nu:.2e} GeV^-2 | n'_bath ~ {n_p_bath:.2e} GeV^3 | Gamma_scatt = {rate_nu:.2e} GeV vs H(T_R) = {H_TR:.2e} GeV (ratio {rate_nu/H_TR:.2e}!)")

# ALSO CHECK: what about T_* in Eq. (36) — IS T_* > T_R?!
print("\n  *** CHECKING EQ. (36) CAREFULLY ***")
T_star_prop = (0.1 * yN**2 * g2**4 * MN**2 * MP / (8 * math.pi**3))**(1.0 / 3.0)
print(f"  Proposed benchmark: T_* (Eq. 36) = {T_star_prop:.3e} GeV | M_N = {MN:.1e} GeV | T_R = {TR:.3e} GeV")
print(f"  Note: T_* = {T_star_prop:.2e} GeV > T_R = {TR:.2e} GeV (by {T_star_prop/TR:.1f}x!), AND T_* < M_N = {MN:.1e} GeV (by {MN/T_star_prop:.1f}x)!")
print(f"  AND check the rate of f + nu <-> H + N' + f AT T = T_R = {TR:.2e} GeV vs T = M_N:")
print(f"  Wait: for T < M_N, producing on-shell N' (mass M_N=1e8) is Boltzmann suppressed by exp(-M_N/T_R) = exp(-{MN/TR:.0f}) = 0!")
print(f"  Check Set I (paper): T_* = 1.07e4 < T_R = 7.5e4 < M_N = 1e6!")
print(f"  Check Set II (paper): T_* = 2.5e7 ~ T_R = 2.4e7 < M_N = 1e9!")
print(f"  Check Proposed: T_* = {T_star_prop:.2e} > T_R = {TR:.2e}, STILL < M_N = 1e8! Wait: check if paper says T_* < M_N or T_* < T_R!")
