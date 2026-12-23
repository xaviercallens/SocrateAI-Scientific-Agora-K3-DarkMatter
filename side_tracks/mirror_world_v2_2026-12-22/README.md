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
| **PHM2** | Complément sur `NOTE_PHM2.md`, ablation Pauli, spectre complet de recul Xe, $\nu'$ dans `arXiv:2502.14981`, canal $Z'$, limites spectrales $e'$ | **ACCEPTÉ AVEC NOTES** *(corrigé en NOTE1 A.2 sur B.1)* | Ablation 1-par-1 prouvant l'effet Pauli ; non-thermalisation $\nu'$ confirmée au jeu I + anomalie cinématique $M_N \ll m_{W',h'}$ (**erratum NOTE1 A.2** : B.1 avait omis $\Psi_1 \to \ell_L H$, pas de domination de matière à 30 GeV mais $\mathrm{Br}_{\mathrm{mir}} = 2,65\times 10^{-7}$) ; `9,8–10,0 Br` jeu II vs `6,7–7,2 Br` jeu I ; 1-boucle $\gamma'\to\nu'\bar\nu'$ à `−2,73 %` ; bornes réelles CMB (`1610.06933`), Fermi-LAT IGRB (`1811.05988`), AMS-02 (`1309.2570`) : $y < (1,0\text{–}1,3)\times 10^{-26}$. | [V2_REPORT_PHM2.md](reports/V2_REPORT_PHM2.md) |
| **SYM1** | Stabilité de l'électron miroir dans `arXiv:2502.14981`, preuve Lean 4.15.0, remèdes A ($\mathbb{Z}_2$) et B ($k'$ charge 2) | **ACCEPTÉ AVEC NOTES** | `StabiliteElectronMiroir.lean` compile (Lean 4.15.0, sans Mathlib, 0 `sorry`, axiomes `[propext, Quot.sound]` ou aucun). Gel aveugle : fuites dim 5 $L$-conservatrices manquantes ($(\bar{\ell}'_R\tilde{H}')e'_L\eta'/\Lambda$, gravité en A à $y = 2,38\times 10^{-11}$, pire de $10^{11}\times$ que `3e-22`), oubli de $\Phi$ dans `pas_oscillation`, bornes CHAMP instantanées/non instantanées ($k^{++}$ visible décroît dès $m_k > M_\Phi$), antériorité manquante (`1904.10468`, `2106.12578`, `1908.03559`). | [V2_REPORT_SYM1.md](reports/V2_REPORT_SYM1.md) |
| **NOTE1** *(intérimaire)* | Partage $\Psi_1$ ($\delta_\beta^2$ vs $\delta_\beta^4$), Jeu I toutes voies, SIDM $e'e'$ Yukawa répulsif, jeu proposé ($10^9/10^8/10^{-8}/0{,}1$), `MirrorElectronStability.lean` | **A, B.1, B.2, B.3-Lean : ACCEPTÉ AVEC NOTES** *(finalisé en NOTE1b)* | Gel aveugle Partie A (`2026-12-22T12:09:40Z`) : partage $f_{\mathrm{mir}}\simeq\delta_\beta^2$ confirmé (bug facteur 2 Majorana/Dirac dans `checks.py` l. 8) ; Jeu I $\mathrm{Br}_{\mathrm{mir}}=2,65\times 10^{-7}$ (erratum PHM2 B.1 reconnu) ; SIDM $28,47$ et $17,11\text{ MeV}$ à $0,1\text{ cm}^2/\text{g}$ ($30\text{ km/s}$), accord `<0,04 %` sauf bug RK4 `+73,6 %` dans `ph.c`/`sidm.py` (corrigé dans `sidm3.py` à `1,1105e-4` vs `1,1103e-4`) ; jeu proposé passe l'éq. (36) ($T_* = 2,07\times 10^6 \ll M_N = 10^8\text{ GeV}$). | [V2_REPORT_NOTE1_INTERIM.md](reports/V2_REPORT_NOTE1_INTERIM.md) |
| **NOTE1b** *(final)* | Relecture hostile complète de `NOTE_AUTEURS_v2_2026-12-22.md` (B.3 Sec. 5 vs Lean, audit des 10 références, oscillation + Sommerfeld Yukawa exact, espace de phase, $g'_{*R}\approx 43{,}5$, meilleure parade auteurs) | **ACCEPTÉ AVEC RÉVISIONS MINEURES** *(avant relecture spécialiste)* | 11 corrections `Ancien → Nouveau` ; `MirrorElectronStability.lean` compile (0 `sorry`, `[propext, Quot.sound]` / `[propext, Classical.choice, Quot.sound]`, écarts mineurs l. 85–86 : charge impaire et $L'=0$) ; erreur de nuance `2106.12578` (Majorana WIMP vs Dirac asymétrique) et LZ (`2410.17036`) omis ; oscillation : densité relique survit ($\Gamma_{\mathrm{ann}}/H = 6,4\text{–}7,8\times 10^{-3}$ au vrai $T'_{\mathrm{kd}}$), mais annihilation reprise exclue $\ge 13\times$ (jusqu'à $457\times$) par Planck CMB seul (`sommerfeld_yukawa.c`, résonance $n=2$ à $187,8\text{ MeV}$) ; espace de phase exact `−8,8 %` ($\delta_\beta = 0,1052$, polarisations transverses $W'_T, Z'_T$ omises dans `osc.py`). | [V2_REPORT_NOTE1.md](reports/V2_REPORT_NOTE1.md) |

---

## Arborescence

- `reports/` — Rapports de vérification V2 (`V2_REPORT_MIR3_MIR4.md`, `V2_REPORT_MIR4b_PHM1.md`, `V2_REPORT_PHM2.md`, `V2_REPORT_SYM1.md`, `V2_REPORT_NOTE1_INTERIM.md`, `V2_REPORT_NOTE1.md`, `RETOUR_V2_POUR_CLAUDE_CODE.md`).
- `prompts/` — Consignes et compléments d'audit V2 archivés pour traçabilité (`CONSIGNE_ANTIGRAVITY_V2b_2026-12-21.md`, `CONSIGNE_ANTIGRAVITY_V2_miroir_MIR3_MIR4_2026-12-22.md`, `COMPLEMENT_V2_PHM2_2026-12-22.md`, `CONSIGNE_V2_SYM1_2026-12-22.md`, `CONSIGNE_V2_NOTE1_2026-12-22.md`, `COMPLEMENT_V2_NOTE1_2026-12-22.md`).
- `producer/` — Copies en lecture seule des fichiers producteurs (Claude) issus des archives vérifiées (`mir/`, `phm2/`, `sym1/`, `note1/`, `note1b/` incluant `StabiliteElectronMiroir.lean`, `MirrorElectronStability.lean`, `NOTE_AUTEURS_v2_2026-12-22.md`, `ADD_NOTE1.md`, `osc.py`, `sidm.py`, `sidm2/2b/3.py`, `ph.c`, `checks.py`, `RESULT_SIDM1.json`, `SHA256b.txt`).
- `verifier/` — Gels aveugles horodatés (`*.sha256`, `*.json`, `BLIND_SYM1_OPS.md`, `BLIND_NOTE1_A.md`), données primaires HEPData LZ (`10.17182/hepdata.155182.v2/t1` : `lz_si_3_9GeV.csv`, `lz_si_9_20GeV.csv`, `lz_si_9_65GeV.csv`, `lz_si_full_v2.csv`), table EoS Saikawa–Shirai 2018 (`standardmodel2018.dat`), contours vectoriels extraits des PDF sources de `arXiv:2610.35379`, journaux de rejeu (`replay_logs/`, `note1b/replay_osc_output.txt`, `note1b/sommerfeld_yukawa_output.txt`), ainsi que les sources Rust (`rusty-SUNDIALS` CVODE BDF, dépendance `xaviercallens/rusty-SUNDIALS @ f564fa8`), C (`yukawa_sidm.c`, `verify_sidm.c`, `sommerfeld_yukawa.c`) et Python (`freeze_blind_sym1.py`, `freeze_blind_part_a.py`, `audit_b1_b2.py`).
- `MANIFEST.sha256` — Empreintes SHA-256 de l'ensemble des fichiers archivés dans ce répertoire.

## Vérification et reproduction

```bash
# 1. Intégrité des empreintes
(cd side_tracks/mirror_world_v2_2026-12-22 && sha256sum -c MANIFEST.sha256)

# 2. Compilation Lean 4.15.0 (sans Mathlib)
lean side_tracks/mirror_world_v2_2026-12-22/producer/sym1/StabiliteElectronMiroir.lean
lean side_tracks/mirror_world_v2_2026-12-22/producer/note1/MirrorElectronStability.lean

# 3. Énumération symbolique SYM1 (dim <= 5), solveur SIDM exact (NOTE1 A.3) et Sommerfeld Yukawa (NOTE1b)
python3 side_tracks/mirror_world_v2_2026-12-22/verifier/sym1/freeze_blind_sym1.py
gcc -O3 side_tracks/mirror_world_v2_2026-12-22/verifier/note1/yukawa_sidm.c -lm -o /tmp/yukawa_sidm && /tmp/yukawa_sidm
gcc -O3 -Wall -Wextra side_tracks/mirror_world_v2_2026-12-22/verifier/note1b/sommerfeld_yukawa.c -lm -o /tmp/sommerfeld_yukawa && /tmp/sommerfeld_yukawa
```

## Limites explicitement reconnues et pièces manquantes

### Statut documentaire
- **Note anglaise aux auteurs (`NOTE_AUTEURS_v2_2026-12-22.md`) :** reçue dans `Miroir_NOTE1b_2026-12-22.zip` (`producer/note1b/`) et intégralement auditée dans [V2_REPORT_NOTE1.md](reports/V2_REPORT_NOTE1.md). Reste à joindre la figure référencée l. 77 et à appliquer les 11 corrections listées avant toute relecture par un physicien des particules (**aucun contact avec les auteurs**).
- **Consigne MIR4b+PHM1 :** transmise directement dans le chat (pas de fichier `.md` séparé) ; l'archive autonome `Miroir_MIR4b_2026-12-22.zip` (`ca7b1973…`) a été remplacée par son superset `Miroir_PHM1_2026-12-22.zip` (`99d6a619…`, intégralement archivé dans `producer/mir/`).
- **Dépendance Rust externe :** les `Cargo.toml` sous `verifier/*/v2_rusty_*` pointent vers un checkout local de [`xaviercallens/rusty-SUNDIALS`](https://github.com/xaviercallens/rusty-SUNDIALS) au commit `f564fa8` (à cloner localement pour recompiler les binaires Rust).

### Limites scientifiques ouvertes
- Pas de calcul BBN complet des abondances primordiales ($Y_p, \mathrm{D/H}$) pour $\tau > 0,05\text{ s}$ ni d'oscillations complètes 3-saveurs des neutrinos dans PHM1.
- Pas de recalcul ab-initio du transport radiatif de supernova de `arXiv:2610.35379` (utilisation des contours publiés ; LESNe repose sur un profil SN unique `SFHo-18.8`).
- `StabiliteElectronMiroir.lean` et `MirrorElectronStability.lean` formalisent une comptabilité modulaire de charges (sans dynamique, chiralité de Lorentz, ni spectre de masses).
- L'anomalie cinématique $M_N = 10^6\text{ GeV} \ll m_{W',Z',h'}$ du jeu I de `arXiv:2502.14981` (Table II) conduit à $\mathrm{Br}_{\mathrm{mir}} = 2,65\times 10^{-7}$ (corrigé en NOTE1 A.2).
- L'oscillation $e'^-\leftrightarrow e'^+$ induite par la gravité dim. 6 sur le scalaire de charge 2 n'épuise pas la densité relique ($\Gamma_{\mathrm{ann}}/H < 10^{-2}$), mais l'annihilation reprise aujourd'hui est exclue de $\ge 13\times$ par Planck CMB (et $30\times$–$250\times$ par AMS-02), exigeant une protection supplémentaire (ex. $B'-L'$ jaugé).

