# Rapport de vérification V2 — Modèle « monde miroir » (MIR3 + MIR4)

## 1. Verdict global et réponse à B4

- **MIR3 (thermique, tables publiées B/SS, ligne cohérente $r_0(m_r)$) : `accepté avec notes`.** Reproduction thermique indépendante à $\le 0{,}49\,\%$ ($\le 0{,}21\,\%$ hors `m=0.5`), 5/5 contrôles passés, 6/6 prédictions tenues sur le modèle figé ; notes majeures sur $T_c(0)=0{,}176\text{ GeV}$ et $m_N=0{,}8+m_\pi$ au-delà de $0{,}76\text{ GeV}$ (D1–D2).
- **MIR4 thermique (nombres inégaux $\eta$, sphalérons) : `accepté avec notes`.** Accord thermique $\le 0{,}29\,\%$ sur tous les minima ($\le 0{,}10\,\%$ point par point), mais P2 manquée sur B et SS, P5 non tranchée/inversée sans gluons dans $J$, et l'incertitude publiée $\pm 7{,}7\text{–}8{,}0\,\%$ de SS (1–2 GeV) renverse 9/12 verdicts thermiques à $0{,}107$ (D7).
- **MIR4 détection directe (contact leptonique + LZ + fenêtre combinée B4) : `refusé`.** Écarts de $+12{,}5\,\%$ à $+41{,}2\,\%$ sur $M_{\rm DD}$ (jusqu'à $+47{,}1\,\%$ en log dominant) dus à l'interpolation 9–40 GeV qui surestime $\sigma_{\rm LZ}$ de $1{,}74\times$ à $4{,}12\times$ face à HEPData (`10.17182/hepdata.155182.v2/t1`), aggravés par un bug $q = 2\times 10^{-3}\mu_n$ ($\sim 10\times$ trop petit) et une incohérence interne de $H_0$ ($-2{,}4\,\%$ sur $M_{\max}$).
- **Réponse décisive à B4 (seuil $0{,}107$, vraies tables HEPData LZ observées à contrainte de puissance, boucle complète Kopp annexe A à $E_d=2\text{ keV}$, $c_V=3$) :**
  - **Annihilation seule ($c=1$)** : sur **SS**, **tout $m_r=6$ est FERMÉ** ($\eta=0{,}6$ thermique ; $\eta=0{,}5\to \times 0{,}980$, $0{,}4\to \times 0{,}960$, $0{,}3\to \times 0{,}968$) ainsi que `SS_m4_e0.4` ($\times 0{,}982$) ; seuls 3/12 points SS restent faiblement ouverts (`SS_m5_e0.4` $\times 1{,}047$, `SS_m5_e0.3` $\times 1{,}064$, `SS_m4_e0.3` $\times 1{,}131$). Sur **B**, 10/12 points restent ouverts ($\times 1{,}020$ à $\times 1{,}249$, mais `B_m6_e0.4` $\times 1{,}036$ et `B_m6_e0.3` $\times 1{,}020$ se ferment en log dominant : $\times 0{,}993$ et $\times 0{,}978$).
  - **Taux doublé ($c=2$, $+18{,}9\,\%$ sur $M_{\max}$ ; alors que la diffusion élastique exacte n'ajoute que $7/36 = +19{,}4\,\%$ au taux soit $+4{,}54\,\%$ sur $M_{\max}$)** : toutes les fenêtres thermiquement ouvertes rouvrent à $\times 1{,}14$–$\times 1{,}49$ (B et SS) ; sur la sensibilité médiane LZ, elles s'élargissent de $\times 1{,}24$ supplémentaire. Aucun palier posé.

---

## 2. Statut d'aveugle, machine, langage et versions

- **Statut d'aveugle (déclaration transparente) :**
  - **MIR4 (`PREREG_MIR4.md`, `go_f.py`, `RESULT_MIR4.json`, `README.md` MIR4) : 100 % AVEUGLE** pendant toutes les phases A, B et le gel (section 4). L'archive `Miroir_MIR4_2026-12-22_(1).zip` (SHA-256 vérifié : `c50cc3a8f2347c174d076bb87623dd61b7da4212d32e302a6a1317633fc9ee7c`) n'a été décompressée que pour les deux tables publiées (`Borsanyi2016_tableS2.txt`, `SS2018_table1.txt`), le dossier `producteur/` étant vérifié vide au moment du gel SHA-256 (`2026-12-22T08:33:29+00:00`).
  - **MIR1 à MIR3 (`PREREG_MIR1..3.md`, `mir_d.py`, `mir_e.py`, `go_c.py`, `go_e.py`, `RESULT_MIR2b/3.json`) : NON AVEUGLE sur cette deuxième passe**, car l'archive MIR3 avait déjà été ouverte dans une session précédente (après un premier gel aveugle en Rust le `2026-12-22T07:46:21Z`, SHA-256 `5bb7892b...`). Le code Rust V2 ci-présent a toutefois été réécrit de zéro depuis les équations de la section 2 avec `rusty-SUNDIALS` et `numerica`, sans ajustement vers le producteur.
- **Empreintes gelées (`aveugle/V2_NUMBERS.sha256`, `2026-12-22T08:33:29+00:00`) :**
  - `V2_NUMBERS.json` : `badb40b765acb95db77b1b0a764a552ebdc158ceec74c274bd593eb39af91912`
  - `lz_si_9_20GeV.csv` : `cdef9a090eb5d8dabb09e1be02aeff9b79addd77321c355b52af4bd4b6b75b22`
  - `lz_si_3_9GeV.csv` : `4ce110ebee16899a9949ac68737ad6fb597e40247e2a31b480179a13a6596272`
- **Intégrité de l'archive producteur :** 25/25 empreintes SHA-256 de `producteur/README.md` vérifiées `OK` (`PREREG_MIR4.md` : `42410fe39e30b77b2d0f490d4968155109f999a5e784750e1327771299ed13ae`).
- **Machine et pile logicielle :**
  - OS / matériel : Linux `devbox` `6.18.65` x86_64, 4 vCPU Intel Xeon @ 2,00 GHz, 15 GiB RAM.
  - **Code V2 (Phase A & B) :** Rust 2024 edition (`rustc 1.100.0`, `cargo 1.100.0`), exécuté en 20,6 s pour l'intégralité des 2 300 intégrations EDO (50 courbes × 23 points × 2 intégrateurs) + contrôles + mutants + Phase B.
  - **Intégrateur principal :** `xaviercallens/rusty-SUNDIALS` v6.4.0 (`commit f564fa8208d8e7e5deb5625e5cd7d56faa641561`), crate `cvode` (`Method::Bdf`, jacobien dense exact par différences centrées dans les coordonnées autonomes $(\ln T, \ln T')$, séparation exacte à $T=0{,}12\text{ GeV}$ pour SS avec conservation exacte de l'entropie comobile, et différence $\rho_c(T)-\rho_c(T')$ sans annulation catastrophique via `expm1`).
  - **Intégrateur indépendant non-BDF (contre-vérification systématique sur 100 % de la grille) :** Alexander (1977) L-stable **SDIRK3(2)** (Runge-Kutta diagonalement implicite d'ordre 3 à 3 étages, totalement distinct de BDF). Écart maximal CVODE vs SDIRK3 sur les 1 150 points de grille : **`0,000298 %`** ($3\times 10^{-6}$).
  - **Calcul exact et Monte-Carlo :** `numerica` v3.0.2 (`numerica::domains::rational::Rational` pour B1/B5 et `numerica::numerical_integration::ContinuousGrid` Vegas MC pour les intégrales thermiques B1 et de boucle B2).
  - **Rejeu Python producteur :** Python `3.12.16`, `numpy 2.5.5`, `scipy 1.18.1`, `mpmath 1.4.1` dans `.venv`.

---

## 3. Tableau comparatif : V2 (`rusty-SUNDIALS` + `numerica`) vs Producteur

### 3.1 Phase A — Blocs A1, A2, A4 (comparaison à `RESULT_MIR3.json`)

Toutes les quantités thermiques s'accordent à **$\le 0{,}49\,\%$** (seuil : $2\,\%$) ; écart maximal point par point sur les courbes $D(\log_{10} R)$ communes de MIR3 et MIR4 : **`0,0987 %`**. Les planchers s'accordent à `0,000 %`.

| Quantité / Cas | $m_r$ | $r$ | Ma valeur V2 (min affiné / grille) | Valeur producteur | Écart (%) | Plancher V2 (= Prod.) | Fenêtre $\log_{10} R$ ($<0{,}14$) | Fenêtre $\log_{10} R$ ($<0{,}107$) |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `B_coh2` (A1) | 2 | 5,24 | 0,18454 (0,18459) | 0,18453 | +0,005 % | 0,09551 | vide | vide |
| `B_coh3` (A1) | 3 | 4,62 | 0,15563 (0,15565) | 0,15561 | +0,012 % | 0,09948 | vide | vide |
| `B_coh4` (A1) | 4 | 4,14 | 0,14210 (0,14219) | 0,14220 | −0,072 % | 0,10344 | vide | vide |
| `B_coh5` (A1) | 5 | 3,75 | 0,13557 (0,13558) | 0,13539 | +0,130 % | 0,10746 | [1,74 ; 2,52] | vide |
| `B_coh6` (A1) | 6 | 3,42 | 0,13311 (0,13344) | 0,13329 | −0,139 % | 0,11163 | [1,80 ; 2,80] | vide |
| `SS_coh2` (A1) | 2 | 5,24 | 0,18542 (0,18542) | 0,18540 | +0,013 % | 0,10112 | vide | vide |
| `SS_coh3` (A1) | 3 | 4,62 | 0,15696 (0,15721) | 0,15696 | −0,001 % | 0,10461 | vide | vide |
| `SS_coh4` (A1) | 4 | 4,14 | 0,14388 (0,14388) | 0,14373 | +0,104 % | 0,10802 | vide | vide |
| `SS_coh5` (A1) | 5 | 3,75 | 0,13732 (0,13742) | 0,13704 | +0,208 % | 0,11144 | [1,82 ; 2,45] | vide |
| `SS_coh6` (A1) | 6 | 3,42 | 0,13467 (0,13482) | 0,13478 | −0,085 % | 0,11497 | [1,85 ; 2,75] | vide |
| `B_m3` (A2) | 3 | 5,36 | 0,14390 (0,14398) | 0,14392 | −0,018 % | 0,09486 | vide | vide |
| `B_m6` (A2) | 6 | 5,36 | 0,10918 (0,10918) | 0,10915 | +0,027 % | 0,09486 | [1,53 ; 5,42] | vide |
| `B_m10` (A2) | 10 | 5,36 | 0,09980 (0,09983) | 0,09980 | −0,000 % | 0,09486 | [1,57 ; 6,00] | [2,10 ; 4,45] |
| `SS_m3` (A2) | 3 | 5,36 | 0,14576 (0,14578) | 0,14574 | +0,018 % | 0,10054 | vide | vide |
| `SS_m6` (A2) | 6 | 5,36 | 0,11372 (0,11376) | 0,11360 | +0,107 % | 0,10054 | [1,58 ; 5,39] | vide |
| `SS_m10` (A2) | 10 | 5,36 | 0,10504 (0,10504) | 0,10498 | +0,062 % | 0,10054 | [1,63 ; 6,00] | [2,45 ; 3,69] |
| `B_m0.5` (A4) | 0,5 | 5,36 | 0,41181 (0,41213) | 0,41124 | +0,139 % | 0,09486 | vide | vide |
| `SS_m0.5` (A4) | 0,5 | 5,36 | 0,41777 (0,41778) | 0,41575 | +0,487 % | 0,10054 | vide | vide |
| `B_m0.5_e0.5` (A4) | 0,5 | 10,0 | 0,29783 (0,29867) | 0,29870 | −0,293 % | 0,08274 | vide | vide |
| `SS_m0.5_e0.5` (A4) | 0,5 | 10,0 | 0,31098 (0,31109) | 0,31069 | +0,094 % | 0,08846 | vide | vide |

### 3.2 Phase A — Bloc A3 et seuils $\eta_{\max}(0{,}107)$ (comparaison à `RESULT_MIR4.json`)

| Clé (A3) | Ma valeur V2 | Producteur | Écart (%) | Clé (A3) | Ma valeur V2 | Producteur | Écart (%) |
|---|---:|---:|---:|---|---:|---:|---:|
| `B_m4_e0.8` | 0,12778 | 0,12766 | +0,094 % | `SS_m4_e0.8` | 0,13087 | 0,13084 | +0,023 % |
| `B_m4_e0.6` | 0,11356 | 0,11357 | −0,010 % | `SS_m4_e0.6` | 0,11820 | 0,11818 | +0,023 % |
| `B_m4_e0.5` | 0,10643 | 0,10640 | +0,026 % | `SS_m4_e0.5` | 0,11181 | 0,11175 | +0,052 % |
| `B_m4_e0.4` | 0,09929 | 0,09929 | +0,003 % | `SS_m4_e0.4` | 0,10527 | 0,10524 | +0,032 % |
| `B_m4_e0.3` | 0,09223 | 0,09224 | −0,002 % | `SS_m4_e0.3` | 0,09847 | 0,09847 | −0,002 % |
| `B_m5_e0.8` | 0,12209 | 0,12179 | +0,246 % | `SS_m5_e0.8` | 0,12534 | 0,12545 | −0,093 % |
| `B_m5_e0.6` | 0,10885 | 0,10894 | −0,078 % | `SS_m5_e0.6` | 0,11381 | 0,11378 | +0,031 % |
| `B_m5_e0.5` | 0,10236 | 0,10236 | −0,006 % | `SS_m5_e0.5` | 0,10804 | 0,10792 | +0,112 % |
| `B_m5_e0.4` | 0,09599 | 0,09592 | +0,076 % | `SS_m5_e0.4` | 0,10214 | 0,10216 | −0,020 % |
| `B_m5_e0.3` | 0,08980 | 0,08979 | +0,008 % | `SS_m5_e0.3` | 0,09600 | 0,09599 | +0,009 % |
| `B_m6_e0.8` | 0,11978 | 0,11985 | −0,062 % | `SS_m6_e0.8` | 0,12287 | 0,12284 | +0,027 % |
| `B_m6_e0.6` | 0,10672 | 0,10666 | +0,053 % | `SS_m6_e0.6` | 0,11159 | 0,11147 | +0,110 % |
| `B_m6_e0.5` | 0,10034 | 0,10022 | +0,118 % | `SS_m6_e0.5` | 0,10597 | 0,10581 | +0,151 % |
| `B_m6_e0.4` | 0,09416 | 0,09422 | −0,069 % | `SS_m6_e0.4` | 0,10027 | 0,10027 | +0,008 % |
| `B_m6_e0.3` | 0,08830 | 0,08829 | +0,012 % | `SS_m6_e0.3` | 0,09442 | 0,09438 | +0,042 % |

**Plus grand $\eta$ atteignant $\Delta N_{\rm eff} = 0{,}107$ (interpolation linéaire en $\ln\Delta N$, et bissection exacte) :**

| Table & $m_r$ | V2 interp ($\eta$–$\ln\Delta N$) | V2 bissection exacte | Producteur (`go_f.py`) | Écart (%) |
|---|---:|---:|---:|---:|
| B, $m_r=4$ | 0,5082 | 0,5080 | 0,508 | +0,0 % |
| B, $m_r=5$ | 0,5721 | 0,5716 | 0,571 | +0,1 % |
| B, $m_r=6$ | 0,6045 | 0,6043 | 0,605 | −0,1 % |
| SS, $m_r=4$ | 0,4270 | 0,4261 | 0,426 | +0,0 % |
| SS, $m_r=5$ | 0,4828 | 0,4822 | 0,484 | −0,4 % |
| SS, $m_r=6$ | 0,5187 | 0,5183 | 0,520 | −0,3 % |

### 3.3 Phase B — Taux (B1), boucle Kopp (B2), limites LZ/XENONnT (B3), sphalérons (B5)

- **B1 (taux et $M_1$) :**
  - Dérivation exacte vérifiée par `numerica::domains::rational::Rational` et Monte-Carlo Vegas 3D (`numerica::numerical_integration`) :
    - $N_c' N_f' N_\ell^{\rm eff} = 3 \times 2 \times (3 + 3/2) = 27$ canaux ; $\sigma(q'\bar q' \to \ell\bar\ell) = s/(12\pi M^4)$ ; $Q_{1\to 1} = \frac{64}{\pi^5}\frac{T^9}{M^4}$ (MC Vegas : `64,036 ± 0,069`) ; $J_{\rm ann} = \frac{1728}{\pi^5 M^4}(T^9 - T'^9)$.
    - Linéarisation à $T'=T_c'$ avec $g_c = 37$ : $\partial_T J_{\rm ann} = \frac{15552}{\pi^5 M^4} T_c'^8$ contre $\partial_T J_{\rm mod} = R H_0 \frac{74\pi^2}{15} T_c'^3 \implies M^4 = \frac{116640}{37 \pi^7}\frac{T_c'^5}{R H_0}$ (préfacteur `1,043750`).
    - **Diffusion élastique ($q'\ell \to q'\ell$, 4 combinaisons particule/antiparticule)** : $J_{\rm el,1\to 1} = \frac{28}{\pi^5 M^4} T'^4 T^4 (T-T')$ (MC Vegas : `27,82 ± 0,14`), soit $J_{\rm scat}/J_{\rm ann} = \mathbf{7/36 \approx 19{,}44\,\%}$ au voisinage de $T=T_c'$ (et $\propto T'^4 \to 0$ hors équilibre quand $T' \ll T$). La diffusion n'augmente donc $M_1$ que de $(43/36)^{1/4} = \mathbf{1{,}0454}$ (**$+4{,}54\,\%$**), et non d'un facteur $2^{1/4} = 1{,}1892$ ($+18{,}9\,\%$) : le cas « taux doublé » ($c=2$) est donc une borne supérieure généreuse.
    - **Valeurs de $M_1$ et écart de $+2{,}4\,\%$ sur $H_0$ :** `mir_d.py` définit $H_0 = H(T_c', T_c')$ où $w(T_c')=0{,}5 \implies g_c(T_c') \approx 18{,}5$, alors que `go_f.py` (ligne 32) utilise $g_c = 37$ (`G(Tcp) + 39`) pour inverser $R \to M$. Cette incohérence interne du producteur abaisse son $M_1$ de $2{,}4\text{–}2{,}6\,\%$ :
      - `B, r=5,36` : V2 ($H_0$ EDO) = **`26,091 TeV`** | V2 ($H_0$ à $g_c=37$) = `25,492 TeV` | Prod. `go_f.py` = `25,491 TeV` (**`+2,35 %`**).
      - `B, r=3,42` : V2 ($H_0$ EDO) = **`18,844 TeV`** | V2 ($H_0$ à $g_c=37$) = `18,374 TeV` | Prod. `go_f.py` = `18,373 TeV` (**`+2,56 %`**).
      - `SS, r=5,36` : V2 ($H_0$ EDO) = **`26,200 TeV`** | V2 ($H_0$ à $g_c=37$) = `25,580 TeV` (**`+2,42 %`**).
      - `SS, r=3,42` : V2 ($H_0$ EDO) = **`18,883 TeV`** | V2 ($H_0$ à $g_c=37$) = `18,405 TeV` (**`+2,60 %`**).
- **B2 (boucle Kopp et al. `arXiv:0907.3159v2`) :**
  - **Note de citation :** Dans `dama-el.tex` (`0907.3159v2`), **l'éq. (17)** (`eq:vector:nucl`) est le courant **vectoriel**, tandis que **l'éq. (18)** (`eq:tensor:nucl`, citée dans `PREREG_MIR4.md`) est le courant **tensoriel** ! L'éq. (21) est $d\sigma_N^1/dE_d$, l'éq. (22) la section totale vectorielle, l'éq. (26) $\sigma_N^1$, et **l'annexe A éq. (A3)** (`CV1`) donne le facteur 1-boucle complet :
    $$L_\ell^{\rm full}(M, q_E) = -6 \int_0^1 dx\,x(1-x)\ln\!\frac{x(1-x)q_E^2 + m_\ell^2}{M^2} = \ln\frac{M^2}{m_\ell^2} + \frac{5}{3} - r - \beta\left(1-\frac{r}{2}\right)\ln\frac{\beta+1}{\beta-1}$$
    avec $r = 4m_\ell^2/q_E^2$, $\beta = \sqrt{1+r}$ (vérifié à $10^{-14}$ entre quadrature GL-64, forme analytique et MC Vegas `numerica` : `27,916 ± 0,002` vs `27,9155` à $M=10\text{ TeV}, q_E=20\text{ MeV}$).
  - Pour 3 quarks sombres par baryon ($c_V^{B'}=3$, qui annule le $1/3$ de $\alpha_{\rm em}/3\pi$) et somme cohérente des 3 leptons chargés ($e,\mu,\tau$) sur Xe ($Z/A = 54/131{,}3$) :
    $$\sigma_n^{\rm SI} = \frac{\mu_n^2}{\pi}\left(\frac{\alpha_{\rm em}}{\pi M^2}\frac{Z}{A}\sum_{\ell=e,\mu,\tau} L_\ell\right)^2 (\hbar c)^2.$$
  - **Comparaison log dominant (éq. A4, $q=0$) vs 1-boucle complet (éq. A3, $E_d=2\text{ keV} \implies q_E = 22{,}12\text{ MeV}$ sur Xe) :** à $M=10\text{ TeV}$, $L_e^{\rm LL}=33{,}58 \to L_e^{\rm full}=27{,}71$ ($-17{,}5\,\%$), tandis que $\mu,\tau$ sont quasi inchangés ; $L_{\rm tot}^{\rm LL}=73{,}77 \to L_{\rm tot}^{\rm full}=67{,}90$, soit $\sigma^{\rm full}/\sigma^{\rm LL} = \mathbf{0{,}847}$ ($-15{,}3\,\%$) et $M_{\rm DD}^{\rm full}/M_{\rm DD}^{\rm LL} = \mathbf{0{,}959}$ (**$-4{,}1\,\%$**). (À $E_d=5\text{ keV}$, $q_E=35{,}0\text{ MeV}$, le décalage est $-4{,}7\,\%$.)
- **B3 (vérification des limites expérimentales) :**
  - **XENONnT `6,0e-45 cm²` à 5 GeV : vérifié.** XENON Collaboration, *Light Dark Matter Search with 7.8 Tonne-Year of Ionization-Only Data in XENONnT*, `arXiv:2601.11296`, *Phys. Rev. Lett.* **137**, 051003 (2026), DOI `10.1103/2lrq-f6bk` ($M_{\rm DD} = 2{,}812\text{ TeV}$ en boucle complète, `2,953 TeV` en LL).
  - **LZ 3–9 GeV (`arXiv:2512.08065`, PRL `10.1103/jvqf-njpj`) : table publique HEPData récupérée** (`10.17182/hepdata.167350.v3/t1`, `ins3091049` v3, sauvegardée dans `aveugle/lz_si_3_9GeV.csv`). À 5 GeV : `4,607e-45 cm²` (plus serrée que XENONnT) ; à 8,0 / 8,5 / 9,0 GeV : `1,792e-46` / `1,367e-46` / `1,112e-46 cm²`.
  - **LZ $\ge 9\text{ GeV}$ (`ins2841863` v2, DOI `10.17182/hepdata.155182.v2/t1`) : table publique HEPData récupérée** et recopiée (lignes 9, 11, 13, 16, 17, 19 GeV + note sur 21 GeV, limite observée à contrainte de puissance et sensibilité médiane) dans `aveugle/lz_si_9_20GeV.csv` le `2026-12-22`. Aucune interpolation entre 9 et 40 GeV.
- **B5 (fractions exactes via `numerica::domains::rational::Rational`) :**
  - $B/(B-L) = (8N_g+4N_H)/(22N_g+13N_H)$ : vérifié exact **`28/79`** pour $N_g=3, N_H=1$ et **`8/23`** pour $N_H=2$.
  - Identité exacte de décroissance stricte : $f(3, N_H) - 4/13 = \frac{48}{13(66+13N_H)} > 0$.
  - Plage exacte du rapport sombre/visible à $B-L$ égal ($N_g=3$) : **`[79/91, 1]`** ($\approx [0{,}86813, 1{,}00000]$) pour $N_H^{\rm vis}=1$ et $N_H' \in [1, \infty)$ (et **`[79/91, 91/79]`** $\approx [0{,}86813, 1{,}15190]$ si $N_H^{\rm vis}$ varie aussi dans $[1,\infty)$). Exactement en accord avec `go_f.py` (`0.8681`).

### 3.4 Phase B4 — Décomposition terme par terme des écarts $> 2\,\%$ et verdict de la fenêtre combinée

#### Écarts $> 2\,\%$ sur $M_{\rm DD}$ (TeV) — décomposition terme par terme (toutes les causes identifiées du côté producteur)

| $\eta$ | $m_{B'}$ (GeV) | $\sigma_{\rm LZ}$ Prod. | $\sigma_{\rm LZ}$ réel HEPData | Rapport $\sigma$ | $M_{\rm DD}$ Prod. (`go_f.py`) | + Étape 1 : vrai LZ HEPData | + Étape 2 : vrai $q_{\rm Xe}=22{,}1$ MeV | + Étape 3 : Kopp Ann. A (V2) | Écart total V2 vs Prod. | V2 LL ($q=0$) | V2 Médiane LZ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,6 | 8,38 | 1,78e-46 | 1,45e-46 | 1,23× | 6,816 | 7,189 (+5,5 %) | 6,905 (−4,0 %) | **6,998** (+1,3 %) | **+2,66 %** | 7,318 (+7,4 %) | 6,460 |
| 0,5 | 10,06 | 8,21e-47 | 4,73e-47 | 1,74× | 8,417 | 9,720 (+15,5 %) | 9,348 (−3,8 %) | **9,470** (+1,3 %) | **+12,51 %** | 9,891 (+17,5 %) | 7,589 |
| 0,4 | 12,57 | 4,58e-47 | 1,42e-47 | 3,23× | 9,893 | 13,430 (+35,8 %) | 12,934 (−3,7 %) | **13,098** (+1,3 %) | **+32,39 %** | 13,663 (+38,1 %) | 10,506 |
| 0,3 | 16,77 | 2,15e-47 | 5,22e-48 | 4,12× | 12,152 | 17,578 (+44,6 %) | 16,948 (−3,6 %) | **17,158** (+1,2 %) | **+41,18 %** | 17,882 (+47,1 %) | 13,701 |

*Diagnostic exact des 3 erreurs de `go_f.py` sur $M_{\rm DD}$ :* (1) L'interpolation log-log 9–40 GeV surestime la vraie limite LZ de $1{,}74\times$ à $4{,}12\times$ ($+15{,}5\,\%$ à $+44{,}6\,\%$ sur $M_{\rm DD}$). (2) `go_f.py` ligne 26 calcule `q = 2e-3 * mu` avec la masse réduite *nucléon* $\mu_n \approx 0{,}86\text{ GeV}$ au lieu de la masse réduite *xénon* $\mu_{\rm Xe} \approx 9{,}3\text{ GeV}$, sous-estimant $q$ d'un facteur $\sim 10$ ($1{,}7\text{ MeV}$ au lieu de $22\text{ MeV}$), ce qui gonfle artificiellement $\ln(M^2/q^2)$ de $+3{,}8\,\%$ sur $M_{\rm DD}$. (3) L'heuristique `max(m^2, q^2)` omet le terme fini $+5/3$ de Kopp annexe A ($-1{,}3\,\%$ sur $M_{\rm DD}$).

*Diagnostic exact des écarts de $+2{,}6\,\%$ à $+6{,}3\,\%$ sur $M_{\max}$ :* À grille et $H_0(g_c=37)$ identiques, V2 reproduit `go_f.py` à **$\le 0{,}03\,\%$** (`B_m6_e0.5` : `10,376` vs `10,376 TeV`, `+0,01 %`). L'écart provient intégralement de (a) l'incohérence interne de $H_0$ dans `go_f.py` ($g_c=37$ au lieu de $g_c(T_c')=18{,}5$ dans `mir_d.py`, $+2{,}3\text{–}2{,}6\,\%$ sur $M_{\max}$) et (b) l'interpolation linéaire grossière de `win()` au pas $0{,}25$ près d'un minimum rasant (`+0,3 %` à `+3,9 %`).

#### Tableau décisif B4 — Fenêtre combinée (seuil $\Delta N_{\rm eff} < 0{,}107$, vraies tables HEPData LZ observées à contrainte de puissance, Kopp annexe A $E_d=2\text{ keV}$)

| Cas | $m_{B'}$ (GeV) | $\min\Delta N_{\rm eff}$ | $M_{\max}^{c=1}$ (TeV) | $M_{\max}^{c=2}$ (TeV) | $M_{\rm DD}^{\rm V2}$ (TeV) | V2 $M_{\max}/M_{\rm DD}$ ($c=1$) | Prod. `go_f` ($c=1$) | V2 $M_{\max}/M_{\rm DD}$ ($c=2$) | V2 LL ($c=1$) | V2 Médiane LZ ($c=1$) | Verdict B4 V2 ($c=1$ / $c=2$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `B_m4_e0.6` | 8,38 | 0,1136 | — | — | 7,00 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `B_m4_e0.5` | 10,06 | 0,1064 | 10,98 | 13,06 | 9,47 | **1,159** | 1,252 | **1,379** | 1,110 | 1,447 | OUVERTE / OUVERTE |
| `B_m4_e0.4` | 12,57 | 0,0993 | 15,96 | 18,98 | 13,10 | **1,218** | 1,558 | **1,449** | 1,168 | 1,519 | OUVERTE / OUVERTE |
| `B_m4_e0.3` | 16,77 | 0,0922 | 20,87 | 24,82 | 17,16 | **1,216** | 1,650 | **1,446** | 1,167 | 1,523 | OUVERTE / OUVERTE |
| `B_m5_e0.6` | 8,38 | 0,1089 | — | — | 7,00 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `B_m5_e0.5` | 10,06 | 0,1024 | 11,83 | 14,06 | 9,47 | **1,249** | 1,350 | **1,485** | 1,196 | 1,558 | OUVERTE / OUVERTE |
| `B_m5_e0.4` | 12,57 | 0,0960 | 14,93 | 17,75 | 13,10 | **1,140** | 1,459 | **1,355** | 1,093 | 1,421 | OUVERTE / OUVERTE |
| `B_m5_e0.3` | 16,77 | 0,0898 | 19,22 | 22,85 | 17,16 | **1,120** | 1,525 | **1,332** | 1,075 | 1,403 | OUVERTE / OUVERTE |
| `B_m6_e0.6` | 8,38 | 0,1067 | 7,94 | 9,44 | 7,00 | **1,134** | 1,076* | **1,349** | 1,085 | 1,229 | OUVERTE / OUVERTE |
| `B_m6_e0.5` | 10,06 | 0,1003 | 10,80 | 12,84 | 9,47 | **1,140** | 1,233 | **1,356** | 1,092 | 1,423 | OUVERTE / OUVERTE |
| `B_m6_e0.4` | 12,57 | 0,0942 | 13,57 | 16,13 | 13,10 | **1,036** | 1,337 | **1,232** | **0,993** | 1,291 | OUVERTE (rasante, **FERMÉE** LL) / OUVERTE |
| `B_m6_e0.3` | 16,77 | 0,0883 | 17,50 | 20,81 | 17,16 | **1,020** | 1,393 | **1,213** | **0,978** | 1,277 | OUVERTE (rasante, **FERMÉE** LL) / OUVERTE |
| `SS_m4_e0.6` | 8,38 | 0,1182 | — | — | 7,00 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `SS_m4_e0.5` | 10,06 | 0,1118 | — | — | 9,47 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `SS_m4_e0.4` | 12,57 | 0,1053 | 12,87 | 15,30 | 13,10 | **0,982** | 1,262 | **1,168** | **0,942** | 1,225 | **FERMÉE (DD)** / OUVERTE |
| `SS_m4_e0.3` | 16,77 | 0,0985 | 19,40 | 23,07 | 17,16 | **1,131** | 1,555 | **1,345** | 1,085 | 1,416 | OUVERTE / OUVERTE |
| `SS_m5_e0.6` | 8,38 | 0,1138 | — | — | 7,00 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `SS_m5_e0.5` | 10,06 | 0,1080 | — | — | 9,47 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `SS_m5_e0.4` | 12,57 | 0,1021 | 13,71 | 16,31 | 13,10 | **1,047** | 1,328 | **1,245** | 1,004 | 1,305 | OUVERTE (rasante) / OUVERTE |
| `SS_m5_e0.3` | 16,77 | 0,0960 | 18,26 | 21,72 | 17,16 | **1,064** | 1,459 | **1,266** | 1,021 | 1,333 | OUVERTE / OUVERTE |
| `SS_m6_e0.6` | 8,38 | 0,1116 | — | — | 7,00 | — | — | — | — | — | **FERMÉE** (th.) / **FERMÉE** |
| `SS_m6_e0.5` | 10,06 | 0,1060 | 9,28 | 11,04 | 9,47 | **0,980** | 1,046 | **1,165** | **0,938** | 1,223 | **FERMÉE (DD)** / OUVERTE |
| `SS_m6_e0.4` | 12,57 | 0,1003 | 12,57 | 14,95 | 13,10 | **0,960** | 1,221 | **1,141** | **0,920** | 1,197 | **FERMÉE (DD)** / OUVERTE |
| `SS_m6_e0.3` | 16,77 | 0,0944 | 16,62 | 19,76 | 17,16 | **0,968** | 1,335 | **1,152** | **0,929** | 1,213 | **FERMÉE (DD)** / OUVERTE |

*\*Note : pour `B_m6_e0.6` à $c=2$, la borne thermique inférieure $M_{\rm th,min} = 8{,}20\text{ TeV}$ dépasse $M_{\rm DD} = 7{,}00\text{ TeV}$, donc la largeur de la fenêtre intersectée est $9{,}44/8{,}20 = \times 1{,}151$ (tandis que $M_{\max}/M_{\rm DD} = 1{,}349$). Avec la diffusion élastique exacte ($c = 43/36$, $+4{,}54\,\%$ sur $M_{\max}$), `SS_m6_e0.5` / `0.4` / `0.3` passent à $\times 1{,}024$ / $\times 1{,}003$ / $\times 1{,}012$ en boucle complète (mais restent tous **fermés** en log dominant : $\times 0{,}981$ / $\times 0{,}962$ / $\times 0{,}971$).*

---

## 4. Contrôles, mutants et rejeu du producteur

### 4.1 Contrôles obligatoires (Phase A) et vérification des tables

| Contrôle | Statut | Mesure exacte (V2) |
|---|---|---|
| **C1** ($R=0$, conservation $s a^3, s' a^3 \le 10^{-4}$) | **PASSÉ** | CVODE B : `(2,05e-7, 2,47e-7)` ; CVODE SS : `(2,92e-7, 2,47e-7)` ; SDIRK3 B : `(4,44e-7, 3,90e-6)` ; SDIRK3 SS : `(1,78e-6, 3,89e-6)` (test non trivial en coordonnées $(\ln T, \ln T')$). |
| **C2** (contact non coupé, $R=10^9 \implies T'=T$) | **PASSÉ** | CVODE B : $|T'-T|/T = 3{,}17\times 10^{-6}$ à 4 MeV (max trajectoire $3{,}23\times 10^{-6}$) ; SDIRK3 B : $3{,}17\times 10^{-6}$ ; CVODE SS : $3{,}17\times 10^{-6}$. |
| **C3** (plancher $4{,}40[3{,}91/g_s(T_c')]^{4/3}$ sur A1–A4) | **PASSÉ** | Respecté sur les 50 courbes (1 150 points + minima affinés). Ratio minimal : `1,04478` (`SS_m10`). |
| **C4** (convergence 2 tolérances $< 1\,\%$ + inter-solveurs) | **PASSÉ** | CVODE (`1e-6` vs `1e-9`) : max `0,00370 %` ; SDIRK3 (`1e-5` vs `1e-8`) : max `0,00798 %` ; CVODE vs SDIRK3 non-BDF (tous les 1 150 points) : max **`0,000298 %`**. |
| **C5** (B et SS à $< 5\,\%$ sur $[0{,}13 ; 1{,}0]\text{ GeV}$) | **PASSÉ** | Max $|g_s^B - g_s^{SS}|/g_s^B = \mathbf{4{,}7437\,\%}$ et $/g_s^{SS} = \mathbf{4{,}9799\,\%}$ à $T = 1{,}000\text{ GeV}$. |
| **Vérification tables contre articles** | **PASSÉ** | `Borsanyi2016_tableS2.txt` vs `arXiv:1606.07494/som_eos.tex` (16×3 valeurs) : écart max **`0,000e+00`**. `SS2018_table1.txt` vs `arXiv:1803.01038/17gweos_v2.tex` (12×4 valeurs) : écart max **`0,000e+00`**. |
| **Rejeu `go_e.py` (copie `producteur_rejeu/`)** | **PASSÉ** | Exécuté en 308,4 s (Python 3.12 / SciPy 1.18.1) : 33/33 clés, écart max sur `min` = `0,040 %`, sur `D` = `0,083 %` vs `producteur/RESULT_MIR3.json`. |
| **Rejeu `go_f.py` (copie `producteur_rejeu/`)** | **PASSÉ** | Exécuté en 289,8 s (script `go_f.py` intact, SHA-256 identique, alloué sur 4 workers via lanceur Python sur les 4 vCPU car `Pool(2)` dépassait le plafond de commande de 10 min) : 60/60 clés, 0 NaN, écart max sur `min` = `0,072 %`, sur `D` = `0,089 %`, sur `MDD` = `0,000 %`, sur `win` = `0,204 %` vs `producteur/RESULT_MIR4.json`. |

### 4.2 Mutants (Phase A)

| Mutant | Statut | Effet observé (base : `B_m6` min = `0,10918`, `B_m10` min = `0,09980`) |
|---|---|---|
| **M1** (signe de $J$ inversé, $J \to -J$) | **PASSÉ (casse)** | Emballement thermique immédiat ($T'$ s'effondre vers $e^{-25}$, violation du second principe) : échec CVODE et SDIRK3 dès $R = 10^2$ et $10^3$. |
| **M2** ($w \equiv 1$ partout, sans confinement) | **PASSÉ (casse)** | Suppression totale du découplage : $\min \Delta N_{\rm eff} = \mathbf{6{,}617}$ (à $R=10^3$ : `39,74`) contre `0,1092` (facteur $> 60\times$). |
| **M3** (`3,91` $\to$ `10,75` dans $X$) | **PASSÉ (casse)** | $\Delta N_{\rm eff} = \mathbf{0{,}42052}$ contre `0,10918`, rapport `3,851608` (analytique $(10{,}75/3{,}91)^{4/3} = 3{,}851610$). |
| **M4** (`tanh` largeur $0{,}05 T_c'$, $R=10^{10}, m_r=10, r=5{,}36$) | **PASSÉ (observé)** | À $R=10^{10}$, $\Delta N_{\rm eff}$ remonte de `0,0998` à **`0,145868`** (vs `0,145461` en smoothstep) : la queue résiduelle empêche le découplage à très grand $R$. Contrairement au BDF flottant naïf de MIR2 (où `1 + tanh` créait un escalier dépendant de la tolérance), notre formulation autonome sans annulation (`expm1`) converge à 6 chiffres significatifs entre deux tolérances (`1e-6` : `0,145869` ; `1e-10` : `0,145868`, identique sous CVODE et SDIRK3). |

---

## 5. Jugement indépendant des prédictions

### 5.1 `PREREG_MIR3.md` (Producteur : 6/6 ; V2 : **6/6 tenues** sur le modèle figé)

| Prédiction | Énoncé résumé | Mesure V2 | Verdict V2 |
|---|---|---|---|
| **P1** | $r=5{,}36, m=6$ : `0,108–0,116` (B), `0,111–0,120` (SS), $0{,}107$ non passé | B `0,10918`, SS `0,11372` ($>0{,}107$) | **Tenue** |
| **P2** | $r=5{,}36, m=3$ : `0,130–0,155` (B et SS) | B `0,14390`, SS `0,14576` | **Tenue** |
| **P3** | $r=5{,}36, m=10$ : `0,098–0,106` (B), `0,103–0,110` (SS) | B `0,09980`, SS `0,10504` | **Tenue** |
| **P4** | Ligne cohérente : $m=3$ échoue $0{,}14$ (`0,145–0,18`) ; $m=6$ dans `0,130–0,150` | $m=3$ : B `0,15563`, SS `0,15696` ; $m=6$ : B `0,13311`, SS `0,13467` | **Tenue** *(note D1–D2)* |
| **P5** | Ligne cohérente : $0{,}107$ échoue pour tout $m \le 6$ | Min pour $m\le 6$ : `0,13311` (B), `0,13467` (SS) | **Tenue** |
| **P6** | $m=6, r$ libre : seuil $0{,}14$ dans $[3, 4]$ ; seuil $0{,}107 > 5{,}36$ | $0{,}14$ entre `3,0` et `3,42` ; $0{,}107$ à `r≈5,66` (B) et `6,60` (SS) | **Tenue** |

### 5.2 `PREREG_MIR4.md` (Producteur : 5/6 ; V2 : **3/6 franchement tenues, 1 tenue avec réserve majeure, 1 non tranchée/manquée physiquement, 1 franchement manquée**)

| Prédiction | Énoncé résumé | Mesure V2 | Verdict V2 |
|---|---|---|---|
| **P1** | $m=5$, seuil $0{,}107$ : $\eta \in [0{,}45 ; 0{,}62]$ (B), $[0{,}35 ; 0{,}52]$ (SS) | B `0,572`, SS `0,483` | **Tenue** |
| **P2** | $m=4$, seuil $0{,}107$ : $\eta \in [0{,}33 ; 0{,}50]$ (B), $[0{,}18 ; 0{,}40]$ (SS) | B **`0,508`** ($>0{,}50$), SS **`0,427`** ($>0{,}40$) | **Manquée** |
| **P3** | Sphalérons seuls ($\eta \ge 0{,}87$) ne suffisent jamais à $0{,}107$ | Min exact $79/91=0{,}8681$ ; même à $\eta=0{,}80$, min $\ge 0{,}1198 > 0{,}107$ | **Tenue** |
| **P4** | Fenêtre combinée $m=6, \eta=0{,}5, c=1$ : `1,1–1,8` (B) ; vide ou `<1,2` (SS) | Sur vrai LZ + App. A + $H_0$ EDO : B **`×1,140`**, SS **vide (`×0,980`)**. Mais avec $H_0(g_c=37)$ de `go_f.py` ou en log dominant : B = **`×1,096` / `×1,049` ($<1{,}1$)** ! Et le calcul producteur (`×1,233` / `×1,046`) reposait sur un LZ faussé. | **Tenue (avec réserve majeure)** |
| **P5** | Quarks sombres massifs ($m_q=1{,}5 T_c'$) : le minimum baisse de `0 à 8 %` | Dans `go_f.py` : `−0,01 %` à `−0,05 %` (quasi nul), et **`+0,04 %` (hausse !)** sur `SS_m6q_e0.4`. En Fermi-Dirac exact sans gluons dans $J$ (D4) : **hausse de `+0,17 %` à `+0,81 %`** (signe opposé). | **Non tranchée / manquée physiquement** |
| **P6** | Contact par les quarks : toujours exclu | $M_{\rm DD}^{\rm quark} \gtrsim 80\text{–}200\text{ TeV} \implies M_{\max}/M_{\rm DD} \le 0{,}20$ | **Tenue** |

---

## 6. Phase D — Contestation point par point

1. **Masse du nucléon $m_N = 0{,}8\text{ GeV} + m_\pi$ au-delà de $0{,}76\text{ GeV}$ (`arXiv:1304.6341`) — `fausse` en régime lourd / `fragile` sur $m_r=4\text{–}6$.**
   - Walker-Loud (`1304.6341`) observe la « ruler approximation » uniquement pour $0{,}17 \lesssim m_\pi \lesssim 0{,}76\text{ GeV}$. Or le modèle évalue $m_r = 4, 5, 6$ à $m_\pi = 0{,}834 ; 1{,}093 ; 1{,}379\text{ GeV}$ — **tous au-delà de $0{,}76\text{ GeV}$**. Dans la limite quarks lourds ($m_\pi \to 2 m_q$, $m_N \to 3 m_q$), la pente tend vers **$3/2$** (confirmée sur réseau par NPLQCD `1206.5219` $m_N(0{,}806)=1{,}634\text{ GeV}$ et le baryon charmé $\Omega_{ccc}$ à $m_{\eta_c}=2{,}984\text{ GeV} \implies m_{\Omega_{ccc}}=4{,}796\text{ GeV}$ contre `3,784 GeV` en extrapolation linéaire, $-21\,\%$).
   - **Impact chiffré (`phase_d_audit`, `rusty-SUNDIALS`) :** avec une transition douce vers la pente $3/2$, $r_0(5) = 3{,}62$ et $r_0(6) = 3{,}17$ (`B_coh6` monte de `0,1331` à `0,1384`). Avec une pente $3/2$ directe au-delà de $0{,}76\text{ GeV}$, $r_0(5)=3{,}445$ et $r_0(6)=2{,}997$ (`-12,4 %`) : **`B_coh5` (`0,1417`), `B_coh6` (`0,1428`), `SS_coh5` (`0,1409`) et `SS_coh6` (`0,1416`) passent TOUS au-dessus de `0,14`**, fermant entièrement MIR3 à $\eta=1$.

2. **Température $T_c(m_\pi) = 0{,}176 + 0{,}039\,m_\pi$ (`hep-lat/0401031`, `hep-lat/0012023`) vs $T_c(0) = 0{,}155\text{ GeV}$ — `fausse` (incohérence interne de 17 %).**
   - Karsch (`hep-lat/0012023`, `0401031`) a obtenu $T_c(0) = 173 \pm 8\text{ MeV}$ ($N_f=2$) et pente $0{,}04(1)$ sur des réseaux grossiers $N_\tau=4$ (qui surestiment $T_c$ de $\sim 20\text{ MeV}$). Utiliser $T_c(0)=0{,}176\text{ GeV}$ pour le secteur sombre tout en fixant $T_c^{\rm vis} = 0{,}155\text{ GeV}$ donne $T_c(0{,}135) = 0{,}1813\text{ GeV} \ne 0{,}155\text{ GeV}$ (+17 %) pour la QCD visible elle-même !
   - **Impact chiffré :** avec $T_c(0) = 0{,}155\text{ GeV}$, $r_0(2..6) = 4{,}801 ; 4{,}294 ; 3{,}884 ; 3{,}545 ; 3{,}260$ : `m_r=5` frôle l'échec (`0,1395` B, `0,1390` SS) et `m_r=6` passe à `0,1364` B / `0,1357` SS (encore $<0{,}14$). Avec l'ancrage physique cohérent $T_c(0{,}135)=0{,}155 \implies T_c(0)=0{,}1497\text{ GeV}$, $r_0(5)=3{,}489, r_0(6)=3{,}215$ : **`m_r=5` échoue à `0,14` (`0,1407` B, `0,1400` SS)**, seul `m_r=6` survit de justesse (`0,1374` B, `0,1367` SS) — et combiné avec D1, tout $\eta=1$ échoue nettement.

3. **Trois pions remplacent tout le spectre sombre vs une boule de glu seule vers $6 T_c'$ — `fragile`.**
   - **Impact chiffré :** remplacer 3 pions par 1 boule de glu scalaire $0^{++}$ ($g=1$) à $m_r = 6{,}0$ (ou $6{,}3$, valeur réseau pure $SU(3)$) **abaisse** $\min \Delta N_{\rm eff}$ de $3{,}4\,\%$ à $5{,}6\,\%$ (`B_coh6` : `0,1331 -> 0,1270` / `0,1257` ; `B_m6` à $r=5{,}36$ : `0,1092 -> 0,1050` / `0,1041`, qui passe alors $0{,}107$ ! ; `B_m6_e0.5` : `0,1003 -> 0,0969` / `0,0962`).
   - **Mais deux objections physiques opposées :** (i) une boule de glu $0^{++}$ est neutre en saveur et ne porte aucun courant vectoriel dim-6 $(\bar q'\gamma^\mu q')$ (couplage uniquement dim-8 via boucle de quarks) ; (ii) à $m_\pi = 4\text{–}6 T_c'$, ajouter les résonances hadroniques ($9$ d.l. de mésons $\rho'$ à $7 T_c'$) **remonte** `B_coh6` de `0,1331` à `0,1390`, annulant presque la marge sous `0,14`.
   - *Note supplémentaire :* utiliser le facteur d'entropie $I_s(x)$ au lieu de la densité d'énergie $I_\rho(x)$ dans $\rho_c$ sous-estime $\rho_\pi$ non-relativiste de 25 % (effet négligeable $<0{,}3\,\%$ à $m_r \ge 5$, mais $+4{,}3\,\%$ à $m_r=3$).

4. **37 d.l. portent le contact (gluons compris) — `fausse` conceptuellement, impact numérique `modéré` (`+0,14 %` à `+1,0 %` sur min, `+1 %` à `+6 %` sur $M_{\max}$).**
   - Seuls les **21 d.l. de quarks** ($N_c' N_f' \times 4 \times 7/8 = 21$) couplent aux leptons ; les 16 gluons restent dans le bain thermique $s'$ via $\alpha_s' \sim O(1)$ mais ne doivent pas entrer dans $J$.
   - **Impact chiffré (`phase_d_audit`, Fermi-Dirac exact) :** à quarks sans masse, retirer les gluons de $J$ ne déplace $\min\Delta N_{\rm eff}$ que de $+0{,}14\,\%$ à $+0{,}69\,\%$ (`B_m6_e0.5` : `0,10034 -> 0,10060`) et $M_{\max}$ de $+5{,}3\,\%$ à $+6{,}1\,\%$ (le facteur d'appariement $(37/21)^{1/4}$ compense presque le décalage en $R$). En revanche, avec des **quarks massifs** ($m_q = 1{,}5 T_c'$ ou $2{,}5 T_c'$, réaliste pour $m_\pi = 6 T_c'$), retirer les gluons de $J$ inverse le signe de P5 : le minimum **augmente** (`+0,30 %` à `+1,04 %`) et le gain en $M_{\max}$ retombe à `+0,1 %`–`+1,2 %` à $m_q = 2{,}5 T_c'$.
   - *Contestation complémentaire (3 quarks sombres chargés par baryon, $c_V^{B'}=3$) :* pour un courant vectoriel universel $\sum_{q'} \bar q'\gamma^\mu q'$ (nombre baryonique sombre), $c_V^{B'}=3$ est exact. Mais si le médiateur couple à une charge de type électromagnétique ($Q_{u'}=+2/3, Q_{d'}=-1/3$), un proton sombre a $c_V=1$ ($M_{\rm DD}$ divisé par $\sqrt{3}$, ouvrant la fenêtre B4 à $\times 1{,}7\text{–}2{,}2$) et un **neutron sombre** a $c_V=0$ (annulant la boucle vectorielle dominante !).

5. **Transition sans chaleur latente, largeur 10 % — `solide` pour la largeur pure sans surfusion, `fragile` dès qu'il y a surfusion (transition du 1er ordre).**
   - **Impact chiffré (`B_m6_e0.5`) :** rétrécir la demi-largeur de `20 %` $\to$ `10 %` $\to$ `5 %` $\to$ `2 %` $\to$ `0,5 %` (plateau isotherme de 1er ordre sans surfusion) change $\min \Delta N_{\rm eff}$ de moins de `1,3 %` (`0,10119 -> 0,10034 -> 0,09992`, et `lo0107` passe de `1,84` à `1,74`, soit $+6\,\%$ sur $M_{\max}$).
   - **En revanche**, une transition du 1er ordre (attendue en QCD lourde / pure $SU(3)$) s'accompagne de **surfusion** : $10\,\%$ de surfusion (`0,90 Tc'`) fait remonter `lo0107` à `1,94` ($-5{,}3\,\%$ sur $M_{\max}$) et **$20\,\%$ de surfusion (`0,80 Tc'`)** pousse `lo0107` à `2,22`, abaissant $M_{\max}$ de **$-19{,}3\,\%$** — ce qui **ferme la fenêtre B4 même sur la table B**.

6. **Limites $\Delta N_{\rm eff} < 0{,}14$ (`2512.19633` / ACT DR6 `2503.14454`) et $< 0{,}107$ (`2603.13226`), libre vs en interaction — `solide` en ordre de grandeur, `fragile` sur la neutralité sombre.**
   - **Originaux vérifiés :** ACT DR6 (`arXiv:2503.14454`, Calabrese et al. 2025) donne en libre parcours $N_{\rm eff} = 2{,}86 \pm 0{,}13$ (P-ACT-LB ; `< 0,14` à 95 % avec prior $\Delta N_{\rm eff}\ge 0$, cité par `2512.19633`) et en **rayonnement sombre auto-interactif (SIDR) $N_{\rm idr} < 0{,}134$ (95 % CL, §VI.5.1)** — soit **encore plus serré que `0,14`**. L'article `arXiv:2603.13226` (Planck+ACT+SPT+DESI+LBT $Y_p$+D) obtient $N_{\rm eff} = 2{,}990 \pm 0{,}070$ et $\Delta N_{\rm eff} < 0{,}107$ (95 % CL), dont une part majeure provient de la **BBN** ($N_{\rm eff}^{\rm BBN} = 2{,}976 \pm 0{,}093$), totalement insensible à la nature libre ou interactive du rayonnement.
   - **Point physique critique du « cas A » :** le modèle suppose le photon sombre $\gamma'$ sans masse mais aucun électron sombre léger ($e'$). Si le baryon sombre est électriquement **neutre** ($n'$), $\gamma'$ se propage librement au CMB (les bornes $0{,}14$ et $0{,}107$ s'appliquent directement). S'il est **chargé** ($p'$), il ne peut pas recombiner faute de $e'$ et reste couplé à $\gamma'$ (oscillations acoustiques sombres DM–DR), ce qui **durcit encore** les contraintes CMB/LSS.

7. **Incertitude de la table SS vers 1–2 GeV (`standardmodel2018.dat`) — `fragile` / CRITIQUE (renverse 9/12 verdicts thermiques de MIR4).**
   - L'incertitude publiée dans `arXiv:1803.01038` (`anc/standardmodel2018.dat`) atteint **$\pm 7{,}69\,\%$ à $1{,}0\text{ GeV}$, $\pm 7{,}89\,\%$ à $1{,}5\text{ GeV}$ et $\pm 7{,}99\,\%$ à $2{,}0\text{ GeV}$** sur $g_{*s}$ (soit $\pm 10\,\%$ sur $\Delta N_{\rm eff}$).
   - **Propagation exacte dans l'EDO (`phase_d_audit`, `rusty-SUNDIALS`) sur les 12 cas de MIR4 ($m_r=4,5,6 \times \eta=0{,}6\text{–}0{,}3$) :**
     - À **`SS − 1σ`** : **10/12 cas échouent au seuil thermique $0{,}107$** (seuls `m5_e0.3` à `0,1068` et `m6_e0.3` à `0,1050` passent, et sont tous deux **fermés par LZ** : $M_{\max} \approx 13{,}7\text{–}14{,}5\text{ TeV} < 17{,}16\text{ TeV}$ $\implies$ **0/12 fenêtre ouverte** !).
     - À **`SS central`** : 7/12 passent le seuil thermique (3/12 ouverts après LZ à $c=1$).
     - À **`SS + 1σ`** : **11/12 passent le seuil thermique $0{,}107$** (même `m6_e0.6` descend à `0,1012` et `m5_e0.5` à `0,0980`).
   - **Verdict D7 : OUI**, l'incertitude publiée de SS à 1–2 GeV suffit à elle seule à faire basculer de `0/12` à `11/12` les cas viables de MIR4 (la marge du modèle est inférieure à l'incertitude de l'équation d'état QCD).

8. **Originalité (`1609.05589`, `1801.05561`, `2307.04662` et littérature citante) — `fragile` (niche étroite, ingrédients déjà publiés).**
   - Vérification INSPIRE-HEP : le découplage entre $T_c'$ et $T_c$ pour diluer $\Delta N_{\rm eff}$ est déjà dans Barbieri-Hall-Harigaya `1609.05589` (113 cit.) et Lonsdale-Volkas `1801.05561` (53 cit., qui pose explicitement le réglage fin du découplage cinétique) ; $\eta = n_{B'}/n_B \ne 1$ dans Bittar-Burdman-Kiriliuk `2307.04662` (14 cit.) ; les portails d'entropie/réchauffage asymétrique de secteurs confinants dans `1805.06876`, `2112.08374`, `2401.12286`, `2404.05999`, `2502.14981` et la revue `2606.30760`. La combinaison précise « coupure d'un contact vectoriel leptonique dim-6 par le confinement sombre à $\eta < 1$ » n'a pas été retrouvée telle quelle dans INSPIRE, mais chaque brique est connue et la fenêtre survivante est quasi fermée par LZ + ACT DR6/LBT 2026.

---

## 7. Ce que je n'ai pas pu vérifier

1. **Simulation QCD sur réseau dédiée pour $m_N(m_\pi)$ dans $[0{,}8 ; 1{,}5]\text{ GeV}$ :** non réalisée ; la contestation D1 s'appuie sur des points réseau publiés encadrants (point physique, NPLQCD `1206.5219` à $0{,}806\text{ GeV}$ et $\Omega_{ccc}/\eta_c$ à $2{,}984\text{ GeV}$) et l'asymptotique quarks lourds $m_N \to \frac{3}{2}m_\pi$.
2. **Intégration Boltzmann complète en statistique quantique (Fermi-Dirac / blocage de Pauli) et taux inélastiques $2\leftrightarrow 3$ :** B1 a été vérifiée exactement en statistique de Maxwell-Boltzmann conformément à la consigne (§3 B1) ; l'effet Fermi-Dirac ($\sim -15\text{ à }-20\,\%$ sur le taux, soit $\sim -4\text{ à }-5\,\%$ sur $M_{\max}$, défavorable à l'ouverture de B4) n'a pas été intégré dans l'EDO complète.
3. **Recalcul de la vraisemblance CMB+BAO+BBN (CLASS/CAMB) pour un photon miroir couplé à des baryons sombres chargés (DAO) :** non exécuté ; l'analyse D6 s'appuie sur les bornes publiées `2503.14454` (ACT DR6 libre et SIDR $N_{\rm idr} < 0{,}134$) et `2603.13226` (BBN+CMB+BAO `< 0,107`).
4. **Facteur de forme nucléaire intégré sur la fonction de réponse exacte de LZ (et recul électronique $\chi e \to \chi e$) :** B2/B4 évaluent la section efficace SI équivalente par nucléon à $q_E$ typique ($E_d = 2\text{ keV}$, plus sensibilité à $q_{\rm kin} = \mu_{\rm Xe} v$ et $E_d = 5\text{ keV}$, variant de $< 0{,}8\,\%$ sur $M_{\rm DD}$) directement contre la courbe SI publique HEPData de LZ, sans re-simuler l'efficacité détecteur S1/S2.
5. **Rejeu intégral de `go_c.py` et des versions archivées obsolètes (`MIR1`, `MIR1b`, `MIR2`, `MIR2b`) :** seuls `go_e.py` (MIR3) et `go_f.py` (MIR4), désignés en vigueur par `README.md` et §5.3, ont été rejoués.
