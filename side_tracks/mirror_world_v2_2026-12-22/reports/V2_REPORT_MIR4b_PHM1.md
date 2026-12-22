# RAPPORT V2 — MIR4b et PHM1 (Vérificateur : Antigravity/Gemini ; Producteur : Claude)

**Date :** 22 déc. 2026 | **Archive :** `Miroir_PHM1_2026-12-22_(1).zip`, `sha256 = 99d6a6198426e08db82b49e274d8f83b1206e3ecee5b506895468eb9f3a669f9` (match exact ; 38/38 SHA-256 internes du `README.md` vérifiés OK). **Gel aveugle vérifié avant ouverture :** `V2_MIR4b_NUMBERS.json` (`0f0c58c5…`, 09:37:10 UTC) et `V2_PHM1_NUMBERS.json` (`c1c16626…`, 10:00:45 UTC). **Rejeu isolé des 4 scripts producteurs** (`go_g.py`, `sens_g.py`, `phm.py`, `diag_phm.py`) : code de sortie 0, 0 NaN, reproduction à `< 1e-4`. **Aucun palier, aucun push, aucune publication.**

---

## VERDICTS

- **PARTIE I — MIR4b : ACCEPTÉ AVEC NOTES.** Accord numérique remarquable (`< 0,15 %` sur $\min \Delta N_{\mathrm{eff}}$, `< 0,6 %` sur $M_{\max}$, 42/42 verdicts ouvert/fermé identiques). Notes : (i) table LZ plafonnée à 2 points (21 et 40 GeV) induisant `−2,4 %` à `+1,6 %` sur $M_{\mathrm{DD}}$ pour $\eta \le 0,2$ ; (ii) borne thermique basse `Mlow` tronquée par la grille `lR ≤ 4` du producteur à $\eta \le 0,2$ ; (iii) sensibilité `SENS_MIR4b.txt` en `−8 %` plat au lieu de la table publiée `SS − 1σ` ; (iv) régime $\eta \le 0,2$ hors domaine strict du modèle QCD à 3 saveurs ($T_{\mathrm{start}}$ jusqu'à 17,7 GeV).
- **PARTIE II — PHM1 : ACCEPTÉ AVEC NOTES (révision quantitative significative sur les planchers de masse).** Mécanisme qualitatif confirmé ($m_{\min}^{\mathrm{eq}} = 11,989\text{ MeV}$ vs $12,1\text{ MeV}$), mais 4 défauts quantitatifs chez le producteur : (i) omission du blocage de Pauli $B(E,p,T)$ dans `phm.py` l. 25, biaisant $\tau_{\max}$ de `+12,7/+13,4 %` à 14 MeV et `−16,5 %` à 20 MeV ($x=0,35$) ; (ii) biais de raideur `−0,0023` à $T_0=20\text{ MeV}$ (`ADD_PHM1.md`) et $+0,0034$ de $m_e=0$ ; (iii) approximations rectangulaires SN1987A trop sévères et absence de LESNe (faux « `None` » sur LS220 jusqu'à 350 MeV, alors que les vraies courbes ouvrent à 175,5–273 MeV, puis LESNe remonte le plancher à 302–319,5 MeV) ; (iv) formule LZ $> 100\text{ GeV}$ de mémoire (`−2,8 %` à 166 GeV dans `phm.py`, `−3,2 %` par la formule) et énergie de recul unique.

---

## PARTIE I — MIR4b

### 1. Tableau des écarts (Producteur `go_g.py` vs V2 aveugle Rust `rusty-SUNDIALS` CVODE BDF)
Taux quantique FD : producteur `cFD = 601,9094` (`1,04498 × 576`, MC 6M) vs V2 `602,0654` (`1,04525 × 576`, GL 4D ; Vegas 5D : `602,73 ± 0,55`), écart **`−0,026 %`**. Ratios $r_0$ exacts : `3,8132 / 3,3272 / 2,9277` ($m_r=4,5,6$). Contrôle `ctl_B_m6_e0.5` : `1,138` vs V2 `1,140` (`−0,2 %`, PASS). Sur 42 cas (B et SS) : $\max|\Delta\min| = 0,149\,\%$ (`SS_m5_e0.1`), $\max|\Delta M_{\max}| = 0,584\,\%$ (`B_m4_e0.4`), $\max|\Delta M_{\mathrm{DD}}| = 2,367\,\%$ (`e0.2`).

| Cas | $\min \Delta N_{\mathrm{eff}}$ (Prod / V2, écart) | $M_{\max}$ [TeV] (P / V2) | $M_{\mathrm{DD}}$ [TeV] (P / V2, écart) | Rapport (P / V2) | $M_{\mathrm{low}}$ [TeV] (P / V2 vrai) |
|---|---|---:|---:|---:|---:|
| `B_m6_e0.6` | `0,11379 / 0,11378` (`+0,01 %`) | — / — | `6,997 / 6,998` (`−0,01 %`) | — / — | — / — |
| `B_m6_e0.5` | `0,10600 / 0,10605` (`−0,05 %`) | `9,22 / 9,27` | `9,472 / 9,471` (`+0,02 %`) | `0,973 / 0,979` | `7,22 / 7,26` |
| `B_m5_e0.5` | `0,10652 / 0,10659` (`−0,06 %`) | `10,63 / 10,67` | `9,472 / 9,471` (`+0,02 %`) | `1,123 / 1,127` | `8,82 / 8,90` |
| `B_m4_e0.4` | `0,10168 / 0,10174` (`−0,06 %`) | `16,24 / 16,33` | `13,092 / 13,098` (`−0,05 %`) | `1,240 / 1,247` | `6,18 / 5,79` |
| `B_m4_e0.2` | `0,08647 / 0,08654` (`−0,08 %`) | `29,81 / 29,91` | `20,147 / 20,636` (`−2,37 %`) | `1,479 / 1,449` | `10,34 / 0,64`* |
| `B_m4_e0.1` | `0,07952 / 0,07956` (`−0,05 %`) | `51,05 / 51,02` | `21,904 / 21,561` (`+1,59 %`) | `2,331 / 2,366` | `17,36 / —`* |
| `SS_m6_e0.5`| `0,11084 / 0,11094` (`−0,09 %`) | — / — | `9,472 / 9,471` (`+0,02 %`) | — / — | — / — |
| `SS_m6_e0.4`| `0,10420 / 0,10427` (`−0,06 %`) | `11,34 / 11,33` | `13,092 / 13,098` (`−0,05 %`) | `0,866 / 0,865` | `6,08 / 6,13` |
| `SS_m4_e0.2`| `0,09243 / 0,09253` (`−0,11 %`) | `28,86 / 28,96` | `20,147 / 20,636` (`−2,37 %`) | `1,433 / 1,403` | `10,38 / 1,15`* |
| `SS_m4_e0.1`| `0,08410 / 0,08416` (`−0,07 %`) | `50,04 / 50,23` | `21,904 / 21,561` (`+1,59 %`) | `2,285 / 2,329` | `17,41 / —`* |

*\*Note `Mlow` : `go_g.py` coupe `log10 R ≤ 4` (d'où `Mlow` artificiel à 10–17 TeV), alors que la vraie racine basse tombe à `0,64 TeV` (`B_m4_e0.2`) ou disparaît sous le plancher (`B_m4_e0.1`). `SENS_MIR4b.txt` (`−8 %` plat $>0,15\text{ GeV}$) vs vraie table `SS − 1σ` : `min` diffère de `~0,5 %` (`0,10327` vs `0,10282` à `m4_e0.2`), même bilan ouvert/fermé (`0/12` sur `[0,3–0,6]`, `8/9` sur `[0,1–0,2]`). `PREREG_MIR4b` : Q1 Boltzmann (`7/36`) PASS, Q1 FD (`[0,75; 1,0]`) MANQUÉE (`1,045`), Q2 (`1–4` B / `0–1` SS) MANQUÉE de +1 (`5` B / `2` SS), Q3 PASS (`1,449` B / `1,403` SS).*

### 2. Réponses aux points prioritaires (§I.2)
1. **LZ HEPData `20–60 GeV` (`10.17182/hepdata.155182.v2/t1`, toutes lignes entre 19 et 65 GeV, $\sigma_{\mathrm{obs}}$ / médiane [$\mathrm{cm}^2$]) :**
   `19 GeV`: `3,919e-48` / `9,303e-48` | `21`: `3,265e-48` / `7,630e-48` | `23`: `2,911e-48` / `6,860e-48` | `26`: `2,581e-48` / `6,096e-48` | `29`: `2,428e-48` / `5,602e-48` | `32`: `2,293e-48` / `5,309e-48` | `36`: `2,212e-48` / `5,091e-48` | `40`: `2,182e-48` / `5,059e-48` | `43`: `2,218e-48` / `5,055e-48` | `46`: `2,268e-48` / `5,195e-48` | `65`: `2,546e-48` / `5,993e-48`.
   Le minimum réel est à `40 GeV` (`2,182e-48`) ; l'interpolation 2 points (21, 40) surestime $\sigma$ de `+9,4 %` à `25,15 GeV` et `+7,8 %` à `33,53 GeV` ($M_{\mathrm{DD}}$ sous-estimé de `2,37 / 2,08 %`), puis le plafond plat `2,2e-48` sous-estime $\sigma$ à `50,3 GeV` (`2,337e-48` réel $\implies$ $M_{\mathrm{DD}}$ surestimé de `+1,59 %`).
2. **Rapport taux quantique (annihilation + diffusion FD avec blocage) / annihilation Boltzmann :**
   - Annihilation FD / MB : `509,25 / 576,00 = 0,8841` (`−11,6 %`).
   - Diffusion FD / MB : `92,82 / 112,00 = 0,8287` (`112/576 = 7/36 = 0,1944` en MB ; `92,82/576 = 0,1611` en FD).
   - **Total FD / annihilation MB : `602,07 / 576,00 = 1,04525` (`+4,53 %`, décalage $M_{\max}$ de `×1,0111`).** Total FD / total MB : `602,07 / 688,00 = 0,8751`.
3. **Validité du modèle pour $\eta \le 0,2$ ($T'_c = 2,27–5,91\text{ GeV}$, $T_{\mathrm{start}} = 6,81–17,73\text{ GeV}$) :**
   - *Charme et bottom* : `g_vis` inclut déjà $c, b$ côté SM, mais côté miroir le modèle QCD à 3 saveurs ($g'_q = 37$) devient tendu dès $T' > 5\text{ GeV}$ (si un $c'$ existe) ; de plus $\tau$ devient relativiste ($N_{\mathrm{eff}}^{\mathrm{lep}} \to 4,49$).
   - *Contact effectif* : valide ($T_{\mathrm{start}} \le 17,7\text{ GeV} \ll M \sim 20–51\text{ TeV}$, $T/M < 10^{-3}$).
   - *Facteur de forme Xe* : à $m_{b'} = 50,3\text{ GeV}$ ($\eta=0,1$), $E_{R,\mathrm{typ}} = 20,8\text{ keV}$, $q_{\mathrm{typ}} = 71,3\text{ MeV}$, $F_{\mathrm{Helm}}^2(q_{\mathrm{typ}}) = 0,346$. Ce facteur est déjà absorbé par LZ dans sa limite $\sigma_n^{\mathrm{SI}}$ (qui suppose un contact lourd), et la boucle de Kopp ne varie que de `−2,3 %` sur $M_{\mathrm{DD}}$ entre $E_d=2$ et $40\text{ keV}$ (`21,56 -> 21,07 TeV`).
4. **Nombre de cas ouverts sur $\eta \in [0,3; 0,6]$ (sur 12) / tous $\eta \in [0,1; 0,6]$ (sur 21) :**
   **Table B : `5/12` (`14/21`)** | **Table SS : `2/12` (`11/21`)** | `SS_anc` : `3/12` (`12/21`) | **`SS − 1σ` : `0/12` (`8/21`)** | `SS + 1σ` : `8/12` (`17/21`).

### 3. Clarifications du rapport V2 précédent (§I.3)
1. **XENONnT :** `2,545 TeV` (`V2_NUMBERS.json`, boucle complète $E_d=2\text{ keV}$ ; LL `2,673 TeV`) est exact ; `2,812 TeV` (l. 114 de `V2_REPORT.md`) était une coquille de transcription sans impact sur les tableaux LZ.
2. **Phase D (`0,10549` vs `0,10597` pour `m6_e0.5`) :** la phase D utilisait `standardmodel2018.dat` (`0,10549`) contre `SS2018_table1.txt` dans le corps (`0,10597`, écart `−0,46 %`).
3. **D4 (charges EM $+2/3, -1/3$) :** $\sum Q^2 = 5/9$ vs $2$ réduit le taux thermique par `5/18` $\implies M_{\max} \times (5/18)^{1/4} = 0,7260$, tandis que $c_V^{p'} = 1$ au lieu de $3$ réduit $M_{\mathrm{DD}}$ de `×0,562–0,564` $\implies$ **gain net sur la fenêtre = `×1,29` (`+29 %`)**.
4. **D5 (surfusion 20 %) :** **OUI**, elle ferme aussi `B_m5_e0.5` (`1,249 -> 0,942`) et **10/10** des cas MIR4 ouverts en table B (`B_m6_e0.6` ne passe plus `0,107` ; les 9 autres rapports tombent dans `[0,803; 0,995]`).
5. **D7 (MIR4 `SS + 1σ` après LZ, $c=1$) :** **`11/12` fenêtres ouvertes** (`×1,045–1,447`), contre `3/12` (`SS_anc`) et `0/12` (`SS − 1σ`).

---

## PARTIE II — PHM1 (Photon miroir massif)

### 1. Tableau des écarts (Producteur `phm.py` vs V2 aveugle Rust CVODE BDF, 40 modes, $B(E,p,T)$ exact)
- **$N_{\mathrm{eff}}^{\mathrm{SM}}$ :** producteur `3,04014` (`+0,0020` raideur `solve_ivp` à $T_0=20\text{ MeV}$ sans jacobien + `+0,0034` de $m_e=0$) vs V2 **`3,03492`** (Escudero `2001.04466` : `3,0350` à `8e-5`).
- **$m_{\min}^{\mathrm{eq}}$ ($\tau \to 0$) :** producteur `12,1 MeV` vs V2 **`11,989 MeV`** (invariant à `< 1e-4 MeV` à $N_Q=80, T_0=30, \mathrm{rtol}=10^{-9}$). La prédiction S2 (`8–12 MeV`) est pile à la frontière (`11,99` passe en V2, `12,1` échoue chez le producteur).
- **LZ HEPData v2 exact (`obs / med` $\mathrm{cm}^2$) :** `5,03 GeV` : `4,355e-45 / 5,256e-45` | `166 GeV` : **`5,143e-48` / `1,218e-47`** (prod `5,0e-48`, `−2,8 %`) | `469 GeV` : **`1,427e-47` / `3,206e-47`** (prod `1,4e-47`, `−1,9 %`).
- **Grille $\tau_{\max}$ [s] et $\varepsilon_{\min}$ (sélection ; écarts max à 14–20 MeV dus à l'absence de blocage de Pauli chez le producteur, voir `V2_REPORT_PHM2.md` §A.4) :**

| $(x, m\text{ [MeV]})$ | $\tau_{\max}$ Prod / V2 (écart) | $\varepsilon_{\min}$ Prod / V2 (écart) | $(x, m)$ | $\tau_{\max}$ Prod / V2 (écart) | $\varepsilon_{\min}$ Prod / V2 (écart) |
|---|---:|---:|---|---:|---:|
| `(0,35 ; 14)` | `0,02377 / 0,02391` (`−0,6 %`) | `9,02e-10 / 8,99e-10` (`+0,3 %`) | `(0,60 ; 14)` | `0,02054 / 0,01822` (`+12,7 %`) | `9,70e-10 / 1,03e-9` (`−5,8 %`) |
| `(0,35 ; 20)` | `0,11313 / 0,13540` (`−16,5 %`)| `3,46e-10 / 3,16e-10` (`+9,4 %`) | `(0,60 ; 50)` | `0,05174 / 0,05226` (`−1,0 %`) | `3,23e-10 / 3,22e-10` (`+0,5 %`) |
| `(0,35 ; 50)` | `0,12024 / 0,12708` (`−5,4 %`) | `2,12e-10 / 2,06e-10` (`+2,8 %`) | `(0,60 ; 350)`| `0,03124 / 0,03205` (`−2,5 %`) | `1,13e-10 / 1,11e-10` (`+1,3 %`) |
| `(0,35 ; 350)`| `0,04638 / 0,04895` (`−5,3 %`) | `9,26e-11 / 9,02e-11` (`+2,7 %`) | `(1,26 ; 14)` | `0,01177 / 0,01037` (`+13,4 %`) | `1,28e-9 / 1,37e-9` (`−6,1 %`) |
| `(1,26 ; 50)` | `0,02891 / 0,02904` (`−0,5 %`) | `4,33e-10 / 4,32e-10` (`+0,2 %`) | `(1,26 ; 350)`| `0,02606 / 0,02745` (`−5,1 %`) | `1,24e-10 / 1,20e-10` (`+2,6 %`) |

*Sensibilité $\mu^\pm \to e^\pm \nu_e \bar\nu_\mu$ ($m > 2m_\mu$) : réinjecter 2/3 de l'énergie muonique en neutrinos accroît $\tau_{\max}$ de `+20–37 %` ($\varepsilon_{\min}$ réduit de `8–15 %`), mais l'effet reste inclus dans la plage haute $> 211\text{ MeV}$.*

- **Masses minimales $m_{\min}$ [MeV] — Producteur (rectangles, `Ed` fixe) vs V2 aveugle (vraies courbes Fig. 3–4 de `arXiv:2610.35379`, spectre Xe `finite_q` / `q=0`) :**

| Cas $(M_\chi, x)$ | Sans SN (P / V2 `fq` / `q0`) | Fischer (P / V2) | SFHo 18.8 (P / V2) | LS220 (P / V2) | LESNe (V2 seul) |
|---|---:|---:|---:|---:|---:|
| `5,03 GeV, 0,35` | `29,1 / 32,0 / 34,5` | `45,2 / 46,0` | `129,9 / 82,5` | `None / 175,5` (`176,0 q0`) | **`302,0`** |
| `5,03 GeV, 0,60` | `37,0 / 40,0 / 42,0` | `159,0 / 76,5` | `209,4 / 113,0` | `None / 175,5` (`176,0 q0`) | **`314,5`** |
| `5,03 GeV, 1,26` | `43,2 / 46,0 / 47,5` | `160,5 / 88,0` | `231,6 / 124,5` | `None / 175,5` (`176,0 q0`) | **`319,5`** |
| `166 GeV, 0,35`  | `161,9 / 155,0 / 164,5`| `161,9 / 155,0` | `161,9 / 155,0` | `None / 241,5` | **`302,0`** |
| `166 GeV, 0,60`  | `180,8 / 178,5 / 186,5`| `180,8 / 178,5` | `209,4 / 178,5` | `None / 264,5` | **`314,5`** |
| `166 GeV, 1,26`  | `189,3 / 189,5 / 196,5`| `189,3 / 189,5` | `231,6 / 189,5` | `None / 273,0` | **`319,5`** |
| `469 GeV, 0,35`  | `125,3 / 119,5 / 131,5`| `125,3 / 119,5` | `129,9 / 119,5` | `None / 241,5` | **`302,0`** |
| `469 GeV, 0,60`  | `146,4 / 140,5 / 150,5`| `159,0 / 140,5` | `209,4 / 140,5` | `None / 264,5` | **`314,5`** |
| `469 GeV, 1,26`  | `156,1 / 151,5 / 160,5`| `160,5 / 151,5` | `231,6 / 151,5` | `None / 273,0` | **`319,5`** |

### 2. Contestations (§II.2)
1. **Lecture complète de Mohapatra & Okada (`arXiv:2502.14981`) :** Confirmé : l'article ne donne **aucun canal de désintégration du photon miroir**, écarte explicitement le mélange cinétique (sec. 1, l. 90), et se contredit entre sec. 7.3 ($\gamma'$ sans masse dans $g'_*=7,25$) et sec. 8 ($m_{\gamma'}=10–100\text{ MeV}$ pour l'auto-interaction).
2. **Couplage $y\,\ell'_e\ell'_j\eta'$ (fin sec. 8, l. 661) :** Alourdir $\mathrm{Re}\,\eta' \sim v'$ ne protège pas $e'$ : la composante longitudinale $A'_L$ (Goldstone $\mathrm{Im}\,\eta'$) reste légère et ouvre $e' \to \bar\nu'_j + A'_L$ avec $\Gamma = \frac{y^2 m_{e'}}{64\pi}(1-r^2)^2(1+2r^2)$ ($r=m_{\gamma'}/m_{e'}$, $m_{\gamma'}=e'v_{\eta'}$ s'annule en jauge unitaire). De plus, ce terme brise $L'$ de 2 unités alors que le texte revendique $L'$ conservé (l. 81, 137). À $m_{e'}=166\text{ GeV}$ : $y < 1,35\times 10^{-21}$ ($t_0$), $3,18\times 10^{-22}$ (DM invisible $>250\text{ Gyr}$), et avec $\gamma'\to e^+e^-$ : $y < 9,7\times 10^{-25}$ (CMB Planck) et **`1,0–2,4 × 10^-26`** (AMS-02 / Fermi-LAT IGRB ; voir `V2_REPORT_PHM2.md` §B.5).
3. **Formule $\Delta N_{\mathrm{eff}} = 7,0\,\mathrm{Br}$ :** Exacte (`7,005 Br`) uniquement si $\gamma'$ reste sans masse *et* $\nu'$ reste couplé jusqu'à la fin ($g'_*=7,25$). Si $\gamma'$ massif se désintègre dans le SM avant BBN : `4,27 Br` ($g'=8,25$, $\nu'$ couplés), `3,00 Br` ($g'=10,75$), et dans le vrai modèle `2502.14981` ($v'/v \sim 2\times 10^4–3\times 10^5$, $\nu'$ découplés tôt) : **`0,14–0,30 Br`** (si $\nu'$ thermalisés) ou **`0,65–1,00 Br`** (si $\nu'$ non thermalisés dans le jeu I).
4. **Courbes réelles SN1987A / LESNe / cible épaisse (`arXiv:2610.35379`) vs rectangles :** Les rectangles du producteur surestimaient $m_{\min}$ de `+40 à +110 MeV` sur Fischer/SFHo et fermaient à tort LS220 jusqu'à 350 MeV (les vraies courbes ouvrent *sous* le bord bas à `241,5–273 MeV` pour `166/469 GeV`, et *au-dessus* du plafond de piégeage à `175,5–176,0 MeV` pour `5,03 GeV`). Inversement, l'omission de **LESNe** sous-estimait la borne la plus forte (`302,0–319,5 MeV`). Les cibles épaisses (SLAC E137, NuCal, CHARM, Orsay) restent toujours au-dessus de LZ (`> 3e-8` à 176 MeV).
5. **Comparaison Ibe et al. (`arXiv:1805.06876`, Fig. 1) :** Même topologie triangulaire ($\Delta N_{\mathrm{eff}}$ / DD / SN1987A), mais `1805.06876` obtenait $m_{\min}^{\mathrm{eq}} \approx 20\text{ MeV}$ via un découplage instantané $T_{\nu}=3\text{ MeV}$ (corrigé dans `1912.12152` à `8,5 MeV` Planck / `12,0 MeV` ici), utilisait PandaX-II 2018 ($8,5\text{ GeV}$, 50 % $p'$) et Chang 2018 SN (`~150 MeV`). Les données 2026 (LZ + `2603.13226` + `2610.35379`) repoussent la fenêtre survivante vers `120–320 MeV`.

---

## CE QUI N'A PAS ÉTÉ FAIT
- Calcul BBN complet des abondances primordiales ($Y_p, \mathrm{D/H}$) pour $\tau > 0,05\text{ s}$ (injection $e^\pm$ non thermique) ni oscillations complètes 3-saveurs de neutrinos.
- Inclusion d'un second seuil de saveur sombre ($c'$) ou de transitions de phase du 1er ordre hors équilibre dans MIR4b à $\eta \le 0,2$.
- Recalcul ab-initio du transport radiatif de supernova dans `2610.35379` (les contours vectoriels publiés ont été extraits directement des PDF sources arXiv).
- Aucune modification de palier, aucun `git push`, aucune diffusion externe.
