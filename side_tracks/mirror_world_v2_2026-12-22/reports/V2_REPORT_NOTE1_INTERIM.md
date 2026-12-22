# RAPPORT V2 (INTÉRIMAIRE) — NOTE1 (`arXiv:2502.14981`, SIDM $e'e'$, partage $\Psi_1$, Lean 4.15.0)

- **Rôle :** Vérificateur indépendant (Antigravity/Gemini). **Producteur :** Claude. **Aucun palier, aucun contact avec les auteurs.**
- **Archive vérifiée :** `Miroir_NOTE1_2026-12-22_(1).zip` (`sha256: 61dbaab116061a335f5e0b682c82ff23433b84e990b40a3171fee3a46a3eda39`), 7/7 fichiers `SHA256.txt` conformes.
- **Gel aveugle Partie A :** `2026-12-22T12:09:40Z` (`BLIND_NOTE1_A.sha256`, strictement avant ouverture du zip).
- **Verdict intérimaire :** **Parties A, B.1, B.2, B.3-Lean : ACCEPTÉ AVEC NOTES** — **B.3 (section 5) et B.4 (relecture hostile + références + phrases à changer) : BLOQUÉS / EN ATTENTE**, car la **note anglaise** (*« texte joint par Xav »*) est absente de l'archive et des fichiers téléversés.

---

## 1. Partie A (aveugle) vs Producteur

- **A.1 — Partage de l'énergie de $\Phi$ via le fermion de Dirac unique $\Psi_1 = (N'_{1L}, N_{1R})$ (éq. 2–8) :**
  **Confirmé.** $N_{1R}$ et $N'_{1L}$ forment un seul fermion de Dirac $\Psi_1$ de masse $M$. Par génération ($M \gg v, v'$, 2 composantes $SU(2)$), $\Gamma(\Psi_1 \to \ell_L H) = \frac{y_N^2 c_\alpha^2 M}{16\pi}$ et $\Gamma(\Psi_1 \to \ell'_R H') = \frac{y_N^2 \delta_\beta^2 M}{16\pi}$. La fraction d'énergie (et d'asymétrie $L+L'$) allant au miroir est $f_{\mathrm{mir}} = \frac{\delta_\beta^2}{c_\alpha^2 + \delta_\beta^2} \simeq \delta_\beta^2$ (et non $\mathrm{Br} = \delta_\beta^4$ : facteur $9{,}1\times$ à $\delta_\beta = 0{,}3162$, $99\times$ à $\delta_\beta = 0{,}10$). **Écart repéré dans `checks.py` (l. 8) :** le producteur écrit `G2 = yN**2*M/(8*pi)` (`6,72e-10 GeV`, formule Majorana) au lieu de $\frac{y_N^2 M}{16\pi}$ (`3,36e-10 GeV`, Dirac, 1 gén.).
- **A.2 — Jeu I ($M_N = 10^6\text{ GeV}$, $v' = 5{,}7\times 10^7\text{ GeV}$) et aveu d'erreur PHM2 (B.1) :**
  **Non**, mon rapport PHM2 (B.1) n'avait **pas** inclus la voie visible 2 corps $\Psi_1 \to \ell_L H$ ; j'avais repris à tort la séparation $N_1/N'_1$ des auteurs et conclu à une désintégration tardive ($T_{\mathrm{dec}} \sim 30\text{ GeV}$, domination de matière $25\times$). En incluant toutes les voies (trace $4\times 4$ exacte sur les canaux 3 corps $W'^*/Z'^*$, $C_{\mathrm{tot}} = 8{,}162$ : CC $4{,}917$, NC+int $3{,}245$), $\Psi_1$ se désintègre vers le secteur **visible** à $T_{\mathrm{dec}} \approx 1{,}54\times 10^4\text{ GeV}$ (1 gén., pas de domination à $30\text{ GeV}$), tandis que $\Gamma_{\mathrm{mir,3c}} = 8{,}91\times 10^{-17}\text{ GeV}$ ($\delta_\beta = 0{,}3162$) donne $\mathrm{Br}_{\mathrm{mir}}^{\mathrm{Jeu\,I}} = \mathbf{2{,}65\times 10^{-7}}$ ($3{,}8\times 10^4\times$ sous $0{,}01$). Le Jeu I échoue donc par effondrement du branchement miroir (quasi-absence de DM miroir), non par domination de matière à $30\text{ GeV}$.
- **A.3 — Diffusion $e'e'$ (Yukawa répulsif, $\alpha'=1/137$, fermions identiques, $\frac{3}{2}\sigma_V/m$ [cm$^2$/g], solveur C Numerov `yukawa_sidm.c`, convergence $h/2 < 4\times 10^{-6}$) :**

| $m_{\gamma'}$ [MeV] | 166 GeV, 30 km/s | 166 GeV, 1500 km/s | 469 GeV, 30 km/s | 469 GeV, 1500 km/s | Écart producteur (`RESULT_SIDM1.json`) |
|---:|---:|---:|---:|---:|---|
| 5 | `3,075e+00` | `1,851e-03` | `7,019e-01` | `1,110e-04` | `469/1500` : **`1,927e-04` (+73,6 % — bug RK4)** |
| 10 | `9,927e-01` | `1,419e-03` | `2,372e-01` | `9,171e-05` | `469/1500` : `+0,42 %` ; autres `< 0,04 %` |
| 20 | `2,432e-01` | `1,007e-03` | `7,754e-02` | `7,241e-05` | `−0,01` à `−0,04 %` ($\alpha' = 1/137{,}036$) |
| 30 | `8,774e-02` | `7,854e-04` | `3,983e-02` | `6,128e-05` | `−0,01` à `−0,04 %` |
| 100 | `4,372e-03` | `2,827e-04` | `2,589e-03` | `3,110e-05` | `−0,01` à `−0,04 %` |
| 400 | `9,020e-05` | `3,490e-05` | `7,684e-05` | `8,389e-06` | `−0,02` à `−0,04 %` |

- **Seuil $0{,}1\text{ cm}^2/\text{g}$ à $30\text{ km/s}$ :** $m_{\gamma'} = \mathbf{28{,}47\text{ MeV}}$ ($166\text{ GeV}$) et $\mathbf{17{,}11\text{ MeV}}$ ($469\text{ GeV}$) — accord exact avec le producteur ($28{,}5$ et $17{,}1\text{ MeV}$). **Diagnostic du bug `+73,6 %` dans `ph.c`/`sidm.py` :** à $469\text{ GeV}, 5\text{ MeV}, 1500\text{ km/s}$ ($a = 234{,}7$, $z = 5869$), RK4 accumule une dérive de phase parasite $\sim 3\times 10^{-4}$ même à $b=0$ ($> \mathrm{tol} = 10^{-5}$), empêchant la troncature jusqu'à $\ell = 3000$.

---

## 2. Audits B.1, B.2 et B.3 (Lean 4.15.0)

- **B.1 — Ce qui casse (ou non) le partage $f_{\mathrm{mir}} \simeq \delta_\beta^2$ :**
  1. *États de Majorana pendant l'oscillation de $\Phi$ :* à $H = \Gamma_\Phi$, $|\Phi_{\mathrm{dec}}| = \frac{\sqrt{3}}{4\pi} y_\Phi^2 M_P$, donc $m_{\mathrm{Maj}} = 2 y_\Phi |\Phi_{\mathrm{dec}}| = 6{,}6\times 10^{-4}\text{ GeV}$ (Jeu I), $0{,}66\text{ GeV}$ (Jeu II) et $6{,}6\times 10^{-7}\text{ GeV}$ (jeu proposé), soit $10^{-10}\text{–}10^{-15}\,M_N$ (il faudrait $y_\Phi \gtrsim 1{,}2\times 10^{-4}\text{–}1{,}2\times 10^{-3}$, et $\Phi(t)$ passe par zéro à fréquence $M_\Phi \gg \Gamma_{\Psi_1}$). Ne casse pas l'argument.
  2. *Largeurs :* $\Gamma_{\Psi_1}/M_N \sim 10^{-16}\text{–}10^{-12} \ll 1$ (aucune décohérence ; trace relativiste exacte indépendante du boost $M_\Phi / M_N$).
  3. *$N_2, N'_2$ ($M' \gg M_\Phi$) :* contribution hors couche $\lesssim 10^{-14}$ ; si $M' < M_\Phi/2$, $\Phi \to \Psi_2 \Psi_2$ détruit l'asymétrie ($f_{\mathrm{mir}} \to 0{,}5$).
  4. *Saveurs :* seule une hiérarchie de saveurs ($M_1 < m_{H'} < M_2 < M_\Phi/2$) ou une fermeture cinématique ($M_N < m_{h'}$) peut faire dévier $f_{\mathrm{mir}}$ de $\delta_\beta^2$.
  - Confirmé aussi (`checks.py` §E) : $m_{\mathrm{Re}\,\eta'} \sim v'$ (sect. 8 de `2502.14981`) est impossible dans le potentiel de l'éq. (1) ($\lambda_\eta \sim 1{,}5\times 10^{15}\text{–}10^{18}$, plafond perturbatif $m_{\mathrm{Re}\,\eta'} \le 0{,}2\text{–}5{,}0\text{ GeV} \ll 166\text{ GeV}$).
- **B.2 — Jeu proposé ($M_\Phi = 10^9\text{ GeV}, M_N = 10^8\text{ GeV}, y_\Phi = 10^{-8}, \delta_\beta = 0{,}1$) face à TOUTES les contraintes de `2502.14981` :**
  - **Passe :** $T_R = 7{,}47\times 10^4\text{ GeV} > 130\text{ GeV}$, $K = 7{,}47\times 10^{-5} \in (8{,}4\times 10^{-9}, 1)$, $\epsilon = 7{,}08\times 10^{-13}$ ($\epsilon/(\Gamma_\Phi/M_\Phi) = 8{,}9\times 10^4 \gg 10$), washout éq. (23) largement passé, $M_\Phi > 2M_N$, $M_N > m_{h'} = 4{,}07\times 10^7\text{ GeV}$, $\Gamma_{\Psi_1}/\Gamma_\Phi = 1267$, $v' = 5{,}67\times 10^7 > T'_R$, et **éq. (36)** : $T_* = \mathbf{2{,}07\times 10^6\text{ GeV}} \ll M_N = 10^8\text{ GeV}$ ($T_*/M_N = 0{,}0207$, $e^{-M_N/T_R} = e^{-1338}$), même si $T_* > T_R$ ($27{,}7\times$).
  - **Trois nuances quantitatives :** (i) l'espace de phase 2 corps fini ($m_{h',Z',W'}/M_N$) vaut $0{,}9118$, réduisant $f_{\mathrm{mir}}$ de $-8{,}8\,\%$ ($0{,}00904$, décalant $m_{e'} \to \sim 185\text{ GeV}$) ; (ii) $g'_{*R}(T'_R) \approx 43{,}5 \neq g_{*R} = 106{,}75$ ; (iii) les $\nu'_R$ thermiques découplent ($T'_{\nu,\mathrm{dec}} = 1{,}06\times 10^5\text{ GeV} > T'_R$), mais les $\nu'_R$ de haute énergie issus de $\Psi_1$ ($5\times 10^7\text{ GeV}$) diffusent ($\Gamma/H \approx 380$) jusqu'à quelques $T'_R$.
- **B.3 — `MirrorElectronStability.lean` (Lean 4.15.0, sans Mathlib) :**
  - **Compile avec code 0**, 0 `sorry`/`admit`/`axiom`/`native_decide`. `#print axioms` : `charge2_closes_decay` $\to$ `[propext, Quot.sound]` ; `majorana_iff_odd_Phi` $\to$ `[propext, Classical.choice, Quot.sound]` ; 5 autres théorèmes : aucun axiome. Les défauts de `SYM1` ($\Phi$ absent, final states restreints) sont proprement corrigés (`odd_final_state_allowed` explicite l'hypothèse de spectre).
  - **Point de physique critique (remède charge 2) :** `charge2_allows_pair` montre que $e'e'$ est permis par la jauge ; `no_majorana_without_Phi` repose sur un $Z_4$ **global** (`L'(S) = 0`). Si la gravité brise $L+L'$ global à dim. 6 ($\frac{H'^\dagger H'}{M_P^2} e'_L e'_L k'$), avec $v_{k'} \approx 0{,}35\text{ GeV}$ ($m_{\gamma'} = 300\text{ MeV}$), on obtient $\delta m \approx 1{,}95\times 10^{-22}\text{ GeV}$ ($\tau_{\mathrm{osc}} \approx 3{,}4\text{ ms}$), ce qui oscille $e'^- \leftrightarrow e'^+$ et détruit l'asymétrie DM sauf $B'-L'$ jaugé.
- **Ce qui n'a pas pu être fait :** comparaison de `MirrorElectronStability.lean` à la section 5 de la note anglaise (B.3) et relecture hostile complète / vérification des références / liste des phrases à changer (B.4), faute de disposer du fichier de la note anglaise.
