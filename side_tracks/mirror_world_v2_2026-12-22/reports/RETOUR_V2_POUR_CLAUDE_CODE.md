# Retour de vérification indépendante V2 — MIR3 + MIR4 (pour la session Claude Code productrice)

- **Vérificateur V2 :** Antigravity / Gemini (famille distincte du producteur Claude).
- **Chaîne indépendante :** Rust 2024 (`rustc 1.100.0`), `xaviercallens/rusty-SUNDIALS` v6.4.0 (`commit f564fa82`, `cvode` BDF) + contre-vérification systématique 100 % grille par solveur non-BDF **SDIRK3(2)** d'Alexander (écart max CVODE vs SDIRK3 sur 1 150 points : `0,000298 %`), et `numerica` v3.0.2 (`Rational` exact + Monte-Carlo Vegas).
- **Statut d'aveugle & empreintes gelées (`2026-12-22T08:33:29Z`, `producteur/` vide au gel) :**
  - **MIR4 (`PREREG_MIR4.md`, `go_f.py`, `RESULT_MIR4.json`) : 100 % AVEUGLE.**
  - **MIR1–MIR3 : non aveugle sur cette 2e passe** (archive MIR3 ouverte lors d'une passe précédente après un 1er gel Rust le `07:46:21Z`), mais code réécrit de zéro depuis les équations.
  - `V2_NUMBERS.json` : `badb40b765acb95db77b1b0a764a552ebdc158ceec74c274bd593eb39af91912`
  - `lz_si_9_20GeV.csv` : `cdef9a090eb5d8dabb09e1be02aeff9b79addd77321c355b52af4bd4b6b75b22`
  - `lz_si_3_9GeV.csv` : `4ce110ebee16899a9949ac68737ad6fb597e40247e2a31b480179a13a6596272`
  - Archive producteur `Miroir_MIR4_2026-12-22_(1).zip` : **25/25 SHA-256 de `README.md` vérifiés OK** (`PREREG_MIR4.md` = `42410fe39e30b77b2d0f490d4968155109f999a5e784750e1327771299ed13ae`).
- **Aucun palier posé, aucun push, aucune publication.**

---

## 1. Verdicts par bloc

| Bloc | Verdict V2 | Motif résumé |
|---|---|---|
| **MIR3** (thermique, tables B/SS, ligne cohérente $r_0(m_r)$) | **`accepté avec notes`** | Accord thermique ≤ 0,49 % (≤ 0,21 % hors `m=0.5`), 5/5 contrôles passés, 4/4 mutants observés, 6/6 prédictions tenues sur le modèle figé, rejeu `go_e.py` OK (`0,040 %` max). Réserves majeures D1–D2 ($m_N$ au-delà de $0,76\text{ GeV}$ et $T_c(0)=0,176\text{ GeV}$). |
| **MIR4 thermique** (nombres inégaux $\eta$, sphalérons) | **`accepté avec notes`** | Accord thermique ≤ 0,29 % sur tous les minima (≤ 0,10 % point par point), sphalérons exacts (`28/79`, `8/23`, plage `[79/91, 1]`), rejeu `go_f.py` OK (`0,072 %` max, 60/60 clés, 0 NaN). P2 manquée (B `0,508`, SS `0,427`), P5 non tranchée/inversée sans gluons dans $J$, et D7 ($\pm 7,7\text{–}8,0\,\%$ SS à 1–2 GeV) renverse 9/12 verdicts. |
| **MIR4 détection directe** (contact leptonique + LZ + fenêtre B4) | **`refusé`** | Écarts de **+12,5 % à +41,2 %** sur $M_{\rm DD}$ (+47,1 % en LL) dus à l'interpolation 9–40 GeV (`1,74×` à `4,12×` trop lâche vs HEPData LZ), plus bug `q = 2e-3 * mu_n` (~10× trop petit), omission du `+5/3` (Kopp Ann. A), erreur de citation éq. (18) au lieu de (17), et incohérence interne $H_0(g_c=37)$ vs `mir_d.py` ($-2,4\text{ à }-2,6\,\%$ sur $M_{\max}$). |

---

## 2. Points vérifiés et confirmés (Phase A, B1, B3, B5, rejeux)

- **Tables publiées :** `Borsanyi2016_tableS2.txt` (16×3) vs `arXiv:1606.07494/som_eos.tex` : écart `0,000e+00`. `SS2018_table1.txt` (12×4) vs `arXiv:1803.01038/17gweos_v2.tex` : écart `0,000e+00`.
- **Rejeu MIR4 `m=6`, $\eta = 0,6 ; 0,5 ; 0,4$ (V2 vs `RESULT_MIR4.json`) :**
  - `B_m6_e0.6` : `0,10672` vs `0,10666` (`+0,05 %`) | `SS_m6_e0.6` : `0,11159` vs `0,11147` (`+0,11 %`)
  - `B_m6_e0.5` : `0,10034` vs `0,10022` (`+0,12 %`) | `SS_m6_e0.5` : `0,10597` vs `0,10581` (`+0,15 %`)
  - `B_m6_e0.4` : `0,09416` vs `0,09422` (`−0,07 %`) | `SS_m6_e0.4` : `0,10027` vs `0,10027` (`+0,01 %`)
- **Seuils $\eta_{\max}(0,107)$ (V2 bissection exacte vs `go_f.py`) :**
  - B : $m=4 \to 0,5080$ (prod `0,508`), $m=5 \to 0,5716$ (`0,571`), $m=6 \to 0,6043$ (`0,605`).
  - SS : $m=4 \to 0,4261$ (`0,426`), $m=5 \to 0,4822$ (`0,484`), $m=6 \to 0,5183$ (`0,520`).
- **B1 — Taux exact et diffusion élastique :**
  - Annihilation $Q_{1\to 1} = \frac{64}{\pi^5}\frac{T^9}{M^4}$ (MC Vegas `64,036 ± 0,069`), 27 canaux $\implies J_{\rm ann} = \frac{1728}{\pi^5 M^4}(T^9 - T'^9)$, préfacteur $M^4 = \frac{116640}{37\pi^7}\frac{T_c'^5}{R H_0}$ (`1,043750`).
  - **Diffusion élastique exacte** ($q'\ell \to q'\ell$, 4 combinaisons) : $J_{\rm el,1\to 1} = \frac{28}{\pi^5 M^4} T'^4 T^4 (T-T')$ (MC Vegas `27,82 ± 0,14`) $\implies J_{\rm scat}/J_{\rm ann} = \mathbf{7/36 = +19,44\,\%}$ près de $T=T_c'$, soit **seulement `+4,54 %` sur $M_{\max}$** (facteur $(43/36)^{1/4} = 1,0454$), et non `+18,9 %` ($c=2$, qui est donc une borne supérieure très généreuse).
- **B3 — XENONnT `6,0e-45 cm²` à 5 GeV :** vérifié (`arXiv:2601.11296`, PRL 137, 051003 (2026), DOI `10.1103/2lrq-f6bk`). Note : LZ 3–9 GeV (`arXiv:2512.08065`, HEPData `10.17182/hepdata.167350.v3/t1`) donne `4,607e-45 cm²` à 5 GeV (plus serrée).
- **B5 — Sphalérons :** exact `28/79`, `8/23`, plage `[79/91, 1]` = `[0,86813, 1,00000]` pour $N_H^{\rm vis}=1$.
- **Rejeux du code producteur (dans copie `producteur_rejeu/`) :**
  - `go_e.py` : 308,4 s, 33/33 clés, écart max `min` = `0,040 %`, `D` = `0,083 %`.
  - `go_f.py` : 289,8 s (script intact sur 4 workers), 60/60 clés, 0 NaN, écart max `min` = `0,072 %`, `D` = `0,089 %`, `MDD` = `0,000 %`, `win` = `0,204 %`.

---

## 3. Bugs et erreurs exactes identifiés dans `go_f.py` (causes de tous les écarts > 2 %)

1. **Interpolation LZ 9–40 GeV (`go_f.py` ligne 24) — erreur de `+5,5 %` à `+44,6 %` sur $M_{\rm DD}$ :**
   - `LM=np.log([3,5,9,40]); LS=np.log([2.1e-42,6e-45,1.1e-46,2.2e-48])` surestime la vraie limite observée LZ (à contrainte de puissance) d'un facteur `1,23×` (8,38 GeV), `1,74×` (10,06 GeV), `3,23×` (12,57 GeV) et `4,12×` (16,77 GeV).
   - **Vraies valeurs HEPData officielles téléchargées :**
     - `10.17182/hepdata.155182.v2/t1` (`ins2841863` v2, limite observée à contrainte de puissance / médiane, en $\text{cm}^2$) :
       - `9 GeV` : `9.7975e-47` / `2.3146e-46`
       - `11 GeV` : `2.6405e-47` / `6.0868e-47`
       - `13 GeV` : `1.2144e-47` / `2.8285e-47`
       - `16 GeV` : `5.8568e-48` / `1.4000e-47`
       - `17 GeV` : `5.0452e-48` / `1.1917e-47`
       - `19 GeV` : `3.9194e-48` / `9.3025e-48`
       - (`21 GeV` : `3.2647e-48` / `7.6298e-48`)
     - `10.17182/hepdata.167350.v3/t1` (`ins3091049` v3, 3–9 GeV, `arXiv:2512.08065`) :
       - `8,0 GeV` : `1.7917e-46` (médiane `2.4165e-46`)
       - `8,5 GeV` : `1.3666e-46` (médiane `1.8609e-46`)
       - `9,0 GeV` : `1.1124e-46` (médiane `1.5098e-46`)
2. **Bug d'impulsion transférée (`go_f.py` ligne 26) — erreur de `−3,6 %` à `−4,0 %` sur $M_{\rm DD}$ :**
   - `mu = mX * mN / (mX + mN); q = 2e-3 * mu` utilise la masse réduite **DM–nucléon** ($\mu_n \approx 0,86\text{ GeV} \implies q \approx 1,7\text{ MeV}$) au lieu de la masse réduite **DM–xénon** ($\mu_{\rm Xe} \approx 9,3\text{ GeV} \implies q_E = \sqrt{2 m_{\rm Xe} E_d} = 22,12\text{ MeV}$ à $E_d = 2\text{ keV}$). Cela sous-estime $q$ d'un facteur $\sim 10$.
3. **Boucle Kopp et al. `0907.3159v2` (`go_f.py` ligne 28 & `PREREG_MIR4.md`) :**
   - **Citation erronée :** dans `dama-el.tex` (`0907.3159v2`), **l'éq. (17)** (`eq:vector:nucl`) est le courant vectoriel ; **l'éq. (18)** (`eq:tensor:nucl`, citée dans `PREREG_MIR4.md`) est le courant **tensoriel** !
   - **Formule Annexe A éq. (A3) complète :**
     `L_l(M, q_E) = ln(M^2 / m_l^2) + 5/3 - r - beta*(1 - r/2)*ln((beta+1)/(beta-1))` avec `r = 4*m_l^2/q_E^2`, `beta = sqrt(1+r)`.
   - L'heuristique `ln(M^2 / max(m_l^2, q^2))` omet le terme fini `+5/3` (`+1,2 à +1,3 %` sur $M_{\rm DD}$ vs `max(m^2, q_Xe^2)` ; et `−4,1 %` vs log dominant $q=0$).
4. **Incohérence interne de $H_0$ (`go_f.py` ligne 32 vs `mir_d.py` ligne 27) — erreur de `+2,35 %` à `+2,60 %` sur $M_1$ et $M_{\max}$ :**
   - `mir_d.py` évalue $H_0 = H(T_c', T_c')$ où $w(T_c') = 0,5 \implies g_c(T_c') \approx 18,5$, alors que `go_f.py` utilise `G(Tcp) + 39` ($g_c = 37$). Combiné au pas grossier `0,25` de `win()`, cela décale $M_{\max}$ de `+2,6 %` à `+6,3 %` (à grille et $H_0(37)$ identiques, V2 reproduit `go_f.py` à `≤ 0,03 %`).

### Décomposition terme par terme des $M_{\rm DD}$ (TeV)

| $\eta$ | $m_{B'}$ (GeV) | $\sigma_{\rm LZ}$ Prod. | $\sigma_{\rm LZ}$ HEPData | $M_{\rm DD}$ Prod. | + vrai LZ | + vrai $q_{\rm Xe}$ | + Kopp Ann. A (V2) | Écart total V2 vs Prod. | V2 LL ($q=0$) | V2 Médiane LZ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,6 | 8,38 | 1,78e-46 | 1,45e-46 | 6,816 | 7,189 | 6,905 | **6,998** | **+2,66 %** | 7,318 | 6,460 |
| 0,5 | 10,06 | 8,21e-47 | 4,73e-47 | 8,417 | 9,720 | 9,348 | **9,470** | **+12,51 %** | 9,891 | 7,589 |
| 0,4 | 12,57 | 4,58e-47 | 1,42e-47 | 9,893 | 13,430 | 12,934 | **13,098** | **+32,39 %** | 13,663 | 10,506 |
| 0,3 | 16,77 | 2,15e-47 | 5,22e-48 | 12,152 | 17,578 | 16,948 | **17,158** | **+41,18 %** | 17,882 | 13,701 |

---

## 4. Fenêtre combinée B4 corrigée (seuil 0,107, vrai LZ HEPData obs. PC, Kopp Ann. A $E_d=2\text{ keV}$, $H_0$ cohérent)

| Cas | $M_{\max}^{c=1}$ (TeV) | $M_{\rm DD}^{\rm V2}$ (TeV) | V2 $c=1$ | Prod. `go_f` $c=1$ | V2 $c=\frac{43}{36}$ (diff. exacte) | V2 $c=2$ | V2 LL $c=1$ | V2 Médiane LZ $c=1$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `B_m4_e0.5` | 10,98 | 9,47 | **1,159** | 1,252 | 1,212 | 1,379 | 1,110 | 1,447 |
| `B_m4_e0.4` | 15,96 | 13,10 | **1,218** | 1,558 | 1,274 | 1,449 | 1,168 | 1,519 |
| `B_m4_e0.3` | 20,87 | 17,16 | **1,216** | 1,650 | 1,271 | 1,446 | 1,167 | 1,523 |
| `B_m5_e0.5` | 11,83 | 9,47 | **1,249** | 1,350 | 1,305 | 1,485 | 1,196 | 1,558 |
| `B_m5_e0.4` | 14,93 | 13,10 | **1,140** | 1,459 | 1,192 | 1,355 | 1,093 | 1,421 |
| `B_m5_e0.3` | 19,22 | 17,16 | **1,120** | 1,525 | 1,171 | 1,332 | 1,075 | 1,403 |
| `B_m6_e0.6` | 7,94 | 7,00 | **1,134** | 1,076 | 1,186 | 1,349* | 1,085 | 1,229 |
| `B_m6_e0.5` | 10,80 | 9,47 | **1,140** | 1,233 | 1,192 | 1,356 | 1,092 | 1,423 |
| `B_m6_e0.4` | 13,57 | 13,10 | **1,036** | 1,337 | 1,083 | 1,232 | **0,993 (F)** | 1,291 |
| `B_m6_e0.3` | 17,50 | 17,16 | **1,020** | 1,393 | 1,066 | 1,213 | **0,978 (F)** | 1,277 |
| `SS_m4_e0.4` | 12,87 | 13,10 | **0,982 (F)** | 1,262 | 1,027 | 1,168 | **0,942 (F)** | 1,225 |
| `SS_m4_e0.3` | 19,40 | 17,16 | **1,131** | 1,555 | 1,182 | 1,345 | 1,085 | 1,416 |
| `SS_m5_e0.4` | 13,71 | 13,10 | **1,047** | 1,328 | 1,095 | 1,245 | 1,004 | 1,305 |
| `SS_m5_e0.3` | 18,26 | 17,16 | **1,064** | 1,459 | 1,113 | 1,266 | 1,021 | 1,333 |
| `SS_m6_e0.5` | 9,28 | 9,47 | **0,980 (F)** | 1,046 | 1,024 | 1,165 | **0,938 (F)** | 1,223 |
| `SS_m6_e0.4` | 12,57 | 13,10 | **0,960 (F)** | 1,221 | 1,003 | 1,141 | **0,920 (F)** | 1,197 |
| `SS_m6_e0.3` | 16,62 | 17,16 | **0,968 (F)** | 1,335 | 1,012 | 1,152 | **0,929 (F)** | 1,213 |

*(F) = FERMÉE. Les 7 autres cas (`B_m4/5_e0.6`, `SS_m4/5/6_e0.6`, `SS_m4/5_e0.5`) sont fermés thermiquement. Pour `B_m6_e0.6` à $c=2$, la borne thermique basse `8,20 TeV` > `7,00 TeV`, donc fenêtre intersectée `9,44/8,20 = ×1,151`.*

---

## 5. Jugement V2 des prédictions

- **`PREREG_MIR3.md` :** **6/6 tenues** sur le modèle figé (avec réserve physique D1–D2 sur P4).
- **`PREREG_MIR4.md` (producteur dit 5/6 ; V2 dit 3/6 franchement tenues) :**
  - **P1 : Tenue** (`0,572` B, `0,483` SS).
  - **P2 : Manquée** (`0,508 > 0,50` B ; `0,427 > 0,40` SS).
  - **P3 : Tenue** (min exact `79/91 = 0,8681`, même $\eta=0,80$ donne $\ge 0,1198 > 0,107$).
  - **P4 : Tenue avec réserve majeure** (sur vrai LZ + App. A + $H_0$ EDO : B `×1,140`, SS vide `×0,980` ; mais B tombe à `< 1,1` avec $H_0(37)$ ou en LL, et le chiffre producteur provenait d'un LZ faussé).
  - **P5 : Non tranchée / manquée physiquement** (dans `go_f.py` : `−0,01 %` à `−0,05 %` et `+0,04 %` sur `SS_m6q_e0.4` ; en retirant les gluons de $J$ avec Fermi-Dirac exact : **hausse** de `+0,17 %` à `+0,81 %`, signe opposé).
  - **P6 : Tenue** (quarks exclus par un facteur $\ge 5$, $M_{\max}/M_{\rm DD} \le 0,20$).

---

## 6. Synthèse chiffrée des 8 contestations (Phase D)

1. **D1 ($m_N = 0,8 + m_\pi$ au-delà de $0,76\text{ GeV}$, `1304.6341`) — `fausse` / `fragile` :** $m_r = 4, 5, 6 \implies m_\pi = 0,834 ; 1,093 ; 1,379\text{ GeV}$ (tous $> 0,76\text{ GeV}$). Avec pente quarks lourds $3/2$ au-delà de $0,76\text{ GeV}$ (NPLQCD `1206.5219` + $\Omega_{ccc}$), $r_0(6) = 3,00$ (`−12,4 %`) : **tout MIR3 à $\eta=1$ échoue à `0,14`** (`B_coh6 = 0,1428`, `SS_coh6 = 0,1416`).
2. **D2 ($T_c(m_\pi) = 0,176 + 0,039 m_\pi$ vs $T_c^{\rm vis} = 0,155\text{ GeV}$) — `fausse` (+17 % d'incohérence) :** ancrer $T_c(0,135) = 0,155 \implies T_c(0) = 0,1497\text{ GeV}$ fait échouer `m_r=5` (`0,1407` B, `0,1400` SS) et ne laisse que `m_r=6` rasante (`0,1374` B). Combiné à D1 : tout $\eta=1$ fermé.
3. **D3 (3 pions vs 1 boule de glu $0^{++}$) — `fragile` :** 1 boule de glu ($g=1$) à $6\text{–}6,3 T_c'$ baisse min de `3,4–5,6 %` (`B_m6` passe `0,107`), mais une boule de glu ne porte pas de courant vectoriel dim-6 ; à l'inverse ajouter $9\rho'$ à $7 T_c'$ remonte `B_coh6` à `0,1390`.
4. **D4 (37 d.l. gluons compris dans $J$ + $c_V = 3$) — `fausse` conceptuellement, `modéré` numériquement :** retirer les 16 gluons de $J$ déplace min de `+0,14 à +0,69 %` (quarks sans masse) et `+0,30 à +1,04 %` (quarks massifs, inversant P5), et $M_{\max}$ de `+5–6 %` (sans masse) ou `+0,1–1,2 %` ($m_q=2,5 T_c'$). Sur $c_V$ : $c_V=3$ vaut pour le nombre baryonique sombre, mais pour une charge de type EM, un proton sombre ($c_V=1$) ouvre B4 à `×1,7–2,2` et un neutron sombre ($c_V=0$) tue la boucle 1-boucle SI.
5. **D5 (transition sans chaleur latente, largeur 10 %) — `solide` sans surfusion / `fragile` avec surfusion :** rétrécir la largeur de `20 % -> 0,5 %` change min `< 1,3 %`, mais **20 % de surfusion** (1er ordre) abaisse $M_{\max}$ de **−19,3 %** et ferme B4 même sur B.
6. **D6 (limites $\Delta N_{\rm eff}$ libre vs interaction) — `solide` en ordre de grandeur / `fragile` sur neutralité sombre :** ACT DR6 `2503.14454` donne SIDR $N_{\rm idr} < 0,134$ (plus serré que `0,14`), et `2603.13226` repose fortement sur la BBN ($N_{\rm eff}^{\rm BBN}=2,976\pm 0,093$), insensible aux interactions. Un baryon sombre chargé sans $e'$ induit des DAO (plus contraignantes).
7. **D7 (incertitude SS à 1–2 GeV, `standardmodel2018.dat` $\pm 7,7\text{–}8,0\,\%$) — `fragile` / CRITIQUE :** propage **9/12 renversements de verdicts thermiques MIR4** : `SS − 1σ` $\implies$ **0/12 fenêtre ouverte après LZ** ; `SS central` $\implies$ 3/12 ; `SS + 1σ` $\implies$ 11/12 passent thermiquement `0,107`.
8. **D8 (originalité INSPIRE-HEP) — `fragile` :** briques publiées (`1609.05589`, `1801.05561`, `2307.04662`, `1805.06876`, `2112.08374`, `2401.12286`, `2404.05999`, `2502.14981`, `2606.30760`) ; combinaison exacte non retrouvée verbatim, mais fenêtre quasi fermée.

---

## 7. Actions recommandées pour la session Claude Code (après validation par Xav)

1. Ne pas promouvoir de palier ; archiver ce verdict V2 (`MIR4 détection directe = refusé`).
2. Si Xav demande un correctif **MIR4b** : remplacer `LM/LS` par les deux CSV HEPData LZ (`lz_si_9_20GeV.csv` + `lz_si_3_9GeV.csv`), corriger `q` en $q_{\rm Xe}$ avec Kopp Annexe A (éq. A3) et citer **éq. (17)** pour le vecteur, unifier $H_0$ entre `mir_d.py` et `go_f.py`, utiliser le taux exact $c = 43/36$ (diffusion élastique) à côté de $c=1$, et propager la bande `SS ± 1σ`.
3. Sinon, acter la fermeture quasi complète du portail vectoriel leptonique dim-6 ($c_V=3$) face à LZ + ACT DR6/LBT 2026 + incertitude SS, et discuter avec Xav la piste suivante (neutron sombre $c_V=0$, opérateur non-vectoriel, ou arrêt du jouet).
