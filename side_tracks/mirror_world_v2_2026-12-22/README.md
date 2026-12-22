# Side-Track Exploratoire — Monde Miroir & Stabilité de l'Électron Miroir (Audit V2, 21–22 déc. 2026)

> **Statut épistémique et périmètre (Rule 6 — Atomic Caveat Propagation) :**
> Ce répertoire archive un **à-côté exploratoire** (« flâneries scientifiques ») conduit les 21–22 décembre 2026 selon le protocole **Producteur ≠ Vérificateur** (Producteur : Claude ; Vérificateur indépendant : Antigravity/Gemini, avec gels aveugles horodatés avant ouverture des archives).
> - **Aucun palier** n'est promu ni revendiqué (ce travail est strictement hors registre Tier A/B/C du programme principal `K3×T²` / `K3×K3`).
> - **Aucun lien physique ou mathématique** avec le programme Dual-Scale K3, le nombre 691, Hardy–Ramanujan–Faber, l'hypothèse de Riemann, Planck–Hubble ou l'énergie noire holographique.
> - Aucun fichier du cœur K3 (`CLAUDE.md`, `TODO.md`, `SELECTOR.md`, `K3_CRITERIA.md`, `lean4_formal_proofs/`, `checkers/`, `refs/`, `stream3_mirror/`) n'est modifié.

---

## Synthèse des verdicts V2

| Phase | Objet | Verdict V2 | Points clés & réserves ouvertes | Rapport |
|---|---|---|---|---|
| **MIR1–MIR4** | Baryons sombres miroir, contact leptonique (Borsanyi 2016, Saikawa–Shirai 2018), détection directe LZ | Thermique : **ACCEPTÉ AVEC NOTES**<br>Détection directe MIR4 : **REFUSÉ** | Interpolation LZ de `go_f.py` surestimée de `2,1–3,9×` face à HEPData `ins2841863 v2` ; boucle de Kopp incomplète ; omission diffusion élastique et surfusion. | [V2_REPORT_MIR3_MIR4.md](reports/V2_REPORT_MIR3_MIR4.md) |
| **MIR4b** | Corrections V2 réunies (21 d.l. quarks, taux quantique FD avec blocage, $H_0$ ODE, boucle Kopp complète, $\eta \in [0,1; 0,6]$) | **ACCEPTÉ AVEC NOTES** | Accord `< 0,15 %` sur $\min\Delta N_{\mathrm{eff}}$, `−0,026 %` sur `cFD` (`601,91` vs `602,07`), 42/42 verdicts identiques (`5/12` B, `2/12` SS sur $\eta\in[0,3;0,6]$). Réserves : table LZ 2 points à $\eta\le 0,2$, troncature `lR ≤ 4` de `Mlow`, `SENS_MIR4b.txt` en `−8 %` plat vs `SS−1σ`, régime $T_{\mathrm{start}}\le 17,7\text{ GeV}$ tendu pour QCD 3 saveurs. | [V2_REPORT_MIR4b_PHM1.md](reports/V2_REPORT_MIR4b_PHM1.md) |
| **PHM1** | Photon miroir massif ($m = 14\text{–}350\text{ MeV}$, $x = 0,35 ; 0,60 ; 1,26$), $\Delta N_{\mathrm{eff}}$ (`arXiv:2603.13226`), LZ, SN1987A/LESNe (`arXiv:2610.35379`) | **ACCEPTÉ AVEC NOTES** | Mécanisme confirmé ($m_{\min}^{\mathrm{eq}}=11,989\text{ MeV}$), mais révision quantitative majeure : omission du blocage de Pauli $B(E,p,T)$ dans `phm.py` (`+12,7/+13,4 %` à 14 MeV, `−16,5 %` à 20 MeV), rectangles SN trop sévères (faux `None` LS220) et omission de LESNe (`302–319,5 MeV`). | [V2_REPORT_MIR4b_PHM1.md](reports/V2_REPORT_MIR4b_PHM1.md) |
| **PHM2** | Complément sur `NOTE_PHM2.md`, ablation Pauli, spectre complet de recul Xe, $\nu'$ dans `arXiv:2502.14981`, canal $Z'$, limites spectrales $e'$ | **ACCEPTÉ AVEC NOTES** | Ablation 1-par-1 prouvant l'effet Pauli ; non-thermalisation $\nu'$ confirmée au jeu I + anomalie cinématique cachée $M_N \ll m_{W',h'}$ (Table II) ; `9,8–10,0 Br` jeu II vs `6,7–7,2 Br` jeu I ; 1-boucle $\gamma'\to\nu'\bar\nu'$ à `−2,73 %` ; bornes réelles CMB (`1610.06933`), Fermi-LAT IGRB (`1811.05988`), AMS-02 (`1309.2570`) : $y < (1,0\text{–}1,3)\times 10^{-26}$. | [V2_REPORT_PHM2.md](reports/V2_REPORT_PHM2.md) |
| **SYM1** | Stabilité de l'électron miroir dans `arXiv:2502.14981`, preuve Lean 4.15.0, remèdes A ($\mathbb{Z}_2$) et B ($k'$ charge 2) | **ACCEPTÉ AVEC NOTES** | `StabiliteElectronMiroir.lean` compile (Lean 4.15.0, sans Mathlib, 0 `sorry`, axiomes `[propext, Quot.sound]` ou aucun). Gel aveugle : fuites dim 5 $L$-conservatrices manquantes ($(\bar{\ell}'_R\tilde{H}')e'_L\eta'/\Lambda$, gravité en A à $y = 2,38\times 10^{-11}$, pire de $10^{11}\times$ que `3e-22`), oubli de $\Phi$ dans `pas_oscillation`, bornes CHAMP instantanées/non instantanées ($k^{++}$ visible décroît dès $m_k > M_\Phi$), antériorité manquante (`1904.10468`, `2106.12578`, `1908.03559`). | [V2_REPORT_SYM1.md](reports/V2_REPORT_SYM1.md) |

---

## Arborescence

- `reports/` — Les quatre rapports de vérification V2 (`V2_REPORT_MIR3_MIR4.md`, `V2_REPORT_MIR4b_PHM1.md`, `V2_REPORT_PHM2.md`, `V2_REPORT_SYM1.md`).
- `producer/` — Copies en lecture seule des fichiers producteurs (Claude) issus des archives vérifiées (`mir/`, `phm2/`, `sym1/` incluant `StabiliteElectronMiroir.lean` et `test_pauli.py`).
- `verifier/` — Gels aveugles horodatés (`*.sha256`, `*.json`, `BLIND_SYM1_OPS.md`), données primaires HEPData LZ (`10.17182/hepdata.155182.v2/t1`) et contours vectoriels extraits des PDF sources de `arXiv:2610.35379`, ainsi que les sources Rust (`rusty-SUNDIALS` CVODE BDF) et Python (`freeze_blind_sym1.py`).
- `MANIFEST.sha256` — Empreintes SHA-256 de l'ensemble des fichiers archivés dans ce répertoire.

## Vérification et reproduction

```bash
# 1. Intégrité des empreintes
(cd side_tracks/mirror_world_v2_2026-12-22 && sha256sum -c MANIFEST.sha256)

# 2. Compilation Lean 4.15.0 (sans Mathlib)
lean side_tracks/mirror_world_v2_2026-12-22/producer/sym1/StabiliteElectronMiroir.lean

# 3. Énumération symbolique SYM1 (dim <= 5)
python3 side_tracks/mirror_world_v2_2026-12-22/verifier/sym1/freeze_blind_sym1.py
```

## Limites explicitement reconnues (non traitées)
- Pas de calcul BBN complet des abondances primordiales ($Y_p, \mathrm{D/H}$) pour $\tau > 0,05\text{ s}$ ni d'oscillations complètes 3-saveurs des neutrinos dans PHM1.
- Pas de recalcul ab-initio du transport radiatif de supernova de `arXiv:2610.35379` (utilisation des contours publiés).
- `StabiliteElectronMiroir.lean` formalise une comptabilité modulaire de charges (sans dynamique, chiralité de Lorentz, ni spectre de masses).
- L'anomalie cinématique $M_N = 10^6\text{ GeV} \ll m_{W',Z',h'}$ du jeu I de `arXiv:2502.14981` (Table II) reste ouverte côté modèle original.
