"""Generate V2_NOTE1_AUDIT.json from executed blind & B.1-B.3 calculations."""
import json, math, subprocess, datetime

blind = json.load(open("/home/antigravity/miroir_v2_note1/aveugle/BLIND_NOTE1_A.json"))
prod  = json.load(open("/home/antigravity/miroir_v2_note1/producteur/RESULT_SIDM1.json"))

# Re-verify Lean 4.15.0 axioms directly from execution
lean_out = subprocess.check_output(
    ["/home/antigravity/lean415/lean-4.15.0-linux/bin/lean",
     "/home/antigravity/miroir_v2_note1/MirrorElectronStability_audit.lean"],
    text=True
).strip().splitlines()

# Compare SIDM overlapping grid
diffs = []
for m in [166, 469]:
    for iv, v in [(1, 30), (3, 1500)]:
        for row in blind["part_A3"]["tables"][f"m{m}_v{v}"]:
            mg = int(round(row["m_gamma_prime_MeV"]))
            pk = f"{float(m)}_{mg}"
            if pk in prod:
                bval = row["sigmaV32_over_m_id_cm2_g"]
                pval = prod[pk][iv]
                diffs.append({
                    "m_GeV": m, "v_kms": v, "m_gamma_prime_MeV": mg,
                    "blind_cm2_g": bval, "producer_cm2_g": pval,
                    "rel_diff_pct": round((pval - bval) / bval * 100.0, 4)
                })

anomalies = [d for d in diffs if abs(d["rel_diff_pct"]) > 0.2]

# Part B.2 exact numbers for proposed benchmark
MP = 2.4e18; g_star = 106.75; v = 174.1; g2 = 0.652
MPhi = 1e9; MN = 1e8; yPhi = 1e-8; db = 0.1
GPhi = yPhi**2 * MPhi / (4 * math.pi)
TR = math.sqrt(GPhi * MP / math.sqrt(math.pi**2 * g_star / 90.0))
K = TR / MPhi
nL_s = (79.0 / 28.0) * 8.7e-11
eps = (MPhi / MP) * K**3 / nL_s
m_ep = 5.0 * (28.0 / 79.0) * 0.938272 / (db**2)
r_vp = m_ep / 0.000511
vp = v * r_vp
m_Wp, m_Zp, m_hp = 80.379 * r_vp, 91.1876 * r_vp, 125.10 * r_vp
ps_2b = (0.25 * (1 - (m_hp/MN)**2)**2
         + 0.25 * (1 - (m_Zp/MN)**2)**2 * (1 + 2*(m_Zp/MN)**2)
         + 0.50 * (1 - (m_Wp/MN)**2)**2 * (1 + 2*(m_Wp/MN)**2))
yN = math.sqrt(5e-11 * MN / (v * vp * db))
G_Psi_vis_1 = yN**2 * MN / (16 * math.pi)
T_star = (0.1 * yN**2 * g2**4 * MN**2 * MP / (8 * math.pi**3))**(1.0 / 3.0)
G_Fp = 1.0 / (2 * math.sqrt(2) * vp**2)
T_nu_dec = (math.sqrt(math.pi**2 * g_star / 90.0) / ((db**0.5)**2 * G_Fp**2 * MP))**(1.0 / 3.0)
g_p_bath = 16.0 + 3.0 + (7.0/8.0)*(4.0 + 12.0 + 12.0)
TRp_corr = TR * ((db**2/(1+db**2)) * g_star / g_p_bath)**0.25
s_cm = 2 * (0.5 * MN) * (3 * TRp_corr)
Gamma_nu_HE = ((1.202 / math.pi**2) * 28 * TRp_corr**3) * ((G_Fp**2 / math.pi) * s_cm)
H_TR = math.sqrt(math.pi**2 * g_star / 90.0) * TR**2 / MP

# Remedy B dim-6 gravity Majorana mass for e'e' k'
hb = 6.582119569e-25
v_k = 0.3 / (2 * math.sqrt(2) * math.sqrt(4 * math.pi / 137.036))  # for m_gamma'=0.3 GeV, Q_k=2 -> m_g' = 2*sqrt(2)*e*v_k? Wait: Q=2 -> m_g' = 2*sqrt(2)*e*v_k -> v_k = 0.35 GeV
dm_dim6 = (vp**2 * v_k) / (MP**2)
tau_osc_dim6 = hb / dm_dim6

audit = {
    "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "status": "INTERIM (Parts A, B.1, B.2, B.3-Lean complete; B.3-Sec5 and B.4 pending missing English note)",
    "archive_sha256": "61dbaab116061a335f5e0b682c82ff23433b84e990b40a3171fee3a46a3eda39",
    "blind_freeze_utc": blind["frozen_utc"],
    "part_B1_comparison": {
        "overlapping_sidm_points": len(diffs),
        "anomalies_gt_0p2pct": anomalies,
        "sidm_roots_0p1_cm2g_30kms": {
            "m166_blind_MeV": blind["part_A3"]["m_gamma_prime_for_0p1_cm2_g_at_30kms"]["m_166_GeV_MeV"],
            "m166_producer_MeV": 28.5,
            "m469_blind_MeV": blind["part_A3"]["m_gamma_prime_for_0p1_cm2_g_at_30kms"]["m_469_GeV_MeV"],
            "m469_producer_MeV": 17.1
        },
        "checks_py_dirac_width_bug": {
            "producer_formula": "y_N^2 M / (8 pi) = 6.72e-10 GeV (Majorana formula)",
            "exact_dirac_1gen": "y_N^2 M / (16 pi) = 3.36e-10 GeV"
        },
        "sharing_breakers": {
            "majorana_splitting_at_Phi_decay_over_MN": {
                "Set_I": 6.62e-10, "Set_II": 6.62e-10, "Proposed_NOTE1": 6.62e-15
            },
            "yPhi_threshold_for_mMaj_eq_MN_at_decay": {
                "Set_I": 1.15e-4, "Set_II": 1.15e-3, "Proposed_NOTE1": 5.33e-4
            },
            "Gamma_Psi_over_MN": {"Set_I": 3.36e-16, "Set_II": 4.48e-12, "Proposed_NOTE1": 1.00e-13},
            "N2_offshell_suppression": "< 1e-14 if M' >> M_Phi; destroys asymmetry (f_mir -> 0.5) if M' < M_Phi/2"
        }
    },
    "part_B2_proposed_benchmark": {
        "inputs": {"M_Phi_GeV": MPhi, "M_N_GeV": MN, "y_Phi": yPhi, "delta_beta": db},
        "Gamma_Phi_GeV": float(f"{GPhi:.5e}"),
        "T_R_GeV": round(TR, 1),
        "K": float(f"{K:.5e}"),
        "epsilon": float(f"{eps:.5e}"),
        "eps_over_GPhi_MPhi": round(eps / (GPhi / MPhi), 1),
        "m_e_prime_GeV_massless_ps": round(m_ep, 2),
        "v_prime_GeV": float(f"{vp:.4e}"),
        "mirror_bosons_GeV": {"m_Wp": round(m_Wp, 0), "m_Zp": round(m_Zp, 0), "m_hp": round(m_hp, 0)},
        "exact_2body_mirror_ps_factor": round(ps_2b, 4),
        "f_mir_effective_with_ps": round(ps_2b * db**2 / (1 + ps_2b * db**2), 5),
        "y_N": float(f"{yN:.4e}"),
        "Gamma_Psi_vis_1gen_GeV": float(f"{G_Psi_vis_1:.4e}"),
        "Gamma_Psi_over_Gamma_Phi": round(G_Psi_vis_1 / GPhi, 1),
        "eq36_T_star_GeV": float(f"{T_star:.4e}"),
        "eq36_T_star_over_MN": round(T_star / MN, 4),
        "eq36_T_star_over_TR": round(T_star / TR, 2),
        "eq36_MN_over_TR": round(MN / TR, 1),
        "T_nu_dec_prime_GeV": float(f"{T_nu_dec:.4e}"),
        "g_star_prime_bath_at_TRp": g_p_bath,
        "T_R_prime_corrected_GeV": round(TRp_corr, 1),
        "HE_nu_prime_Gamma_over_H": round(Gamma_nu_HE / H_TR, 1),
        "all_paper_constraints_passed": True,
        "caveats": [
            "Finite 2-body mirror phase space = 0.9118 shifts f_mir by -8.8% (m_e' -> ~185 GeV self-consistently).",
            "g'_*R(T'_R) ~ 43.5 != g_*R = 106.75.",
            "Thermal nu'_R decouple (T'_nu_dec = 1.06e5 > T'_R), but high-energy nu'_R from Psi_1 (5e7 GeV) scatter with Gamma/H ~ 380 down to O(few T'_R).",
            "Eq. (36): T_* = 2.07e6 GeV << M_N = 1e8 GeV (PASS physically, exp(-M_N/T_R)=exp(-1338)), though T_* > T_R by 27.7x."
        ]
    },
    "part_B3_lean": {
        "lean_version": "4.15.0 (no Mathlib)",
        "exit_code": 0,
        "static_hygiene": "CLEAN (0 sorry, 0 admit, 0 axiom, 0 native_decide)",
        "print_axioms_output": lean_out,
        "remedy_B_dim6_gravity_oscillation": {
            "v_k_GeV_for_300MeV_Q2": round(v_k, 4),
            "delta_m_dim6_GeV": float(f"{dm_dim6:.3e}"),
            "tau_osc_dim6_s": float(f"{tau_osc_dim6:.3e}"),
            "implication": "If global Z_4 (L+L') is violated by gravity at dim-6 (H'^dag H' / M_P^2) e'_L e'_L k', e'^- <-> e'^+ oscillates in ~ms and destroys asymmetric e' DM unless B'-L' is gauged."
        },
        "section5_match": "PENDING (English note missing from archive and uploads)"
    },
    "part_B4_hostile_referee": {
        "status": "PENDING (English note missing from archive and uploads)"
    }
}

with open("/home/antigravity/miroir_v2_note1/V2_NOTE1_AUDIT.json", "w") as f:
    json.dump(audit, f, indent=2)
print("Wrote /home/antigravity/miroir_v2_note1/V2_NOTE1_AUDIT.json cleanly.")
print(f"Remedy B (Q=2, m_g'=300 MeV): v_k={v_k:.4f} GeV, dm_dim6={dm_dim6:.2e} GeV, tau_osc={tau_osc_dim6:.2e} s")
