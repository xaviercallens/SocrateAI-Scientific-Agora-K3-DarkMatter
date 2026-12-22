# GEL AVEUGLE — PARTIE A (NOTE1)
- **Horodatage UTC :** `2026-12-22T12:09:40Z` (strictement **AVANT** ouverture de `Miroir_NOTE1_2026-12-22_(1).zip`).
- **Source unique :** `arXiv:2502.14981` (`DM_Coincidence-new.tex`) + solveur exact Numerov C (`yukawa_sidm.c`).

## A.1 — Fermion de Dirac $\Psi_1 = (N'_{1L}, N_{1R})$ et partage de l'énergie de $\Phi$
- **Un seul fermion de Dirac de masse $M$ ? OUI.** D'après les éq. (2) et (5), $N_{1R} = c_\alpha N_R + s_\alpha S_R$ et $N'_{1L} = s_\beta N'_L - c_\beta S'_L$ forment un unique fermion de Dirac $\Psi_1 = N'_{1L} + N_{1R}$ de masse $M$ ($M \bar{N}_{1R} N'_{1L} + \mathrm{h.c.}$).
- **Largeurs partielles** ($M \gg v, v'$, par génération, 2 composantes $SU(2)$) :
  $$\Gamma(\Psi_1 \to \ell_L H) = \frac{y_N^2 c_\alpha^2 M}{16\pi}, \qquad \Gamma(\Psi_1 \to \ell'_R H') = \frac{y_N^2 \delta_\beta^2 M}{16\pi}$$
- **Fraction d'énergie (et d'asymétrie $L+L'$) allant au secteur miroir** (indépendante de l'hélicité de production dès que $M \gg \Gamma_{\Psi_1}$ et $M > m_{h', W', Z'}$) :
  $$f_{\rm mir}(\delta_\beta) = \mathrm{Br}(\Psi_1 \to \ell'_R H') = \frac{\delta_\beta^2}{c_\alpha^2 + \delta_\beta^2} \simeq \delta_\beta^2 \quad \text{(au lieu de } \mathrm{Br} = \delta_\beta^4\text{ de l'article)}$$
  - $\delta_\beta = 0{,}3162$ : $f_{\rm mir} = 0{,}09091$ ($9{,}1\times$ plus grand que $\delta_\beta^4 = 0{,}01$ ; $x = (f_{\rm mir}/(1-f_{\rm mir}))^{1/4} = 0{,}562$ si $g_* = g'_*$ au lieu de $0{,}316$).
  - $\delta_\beta = 0{,}10$ : $f_{\rm mir} = 0{,}00990$ ($99\times$ plus grand que $\delta_\beta^4 = 10^{-4}$ ; $x = 0{,}316$, reproduisant $\mathrm{Br} \approx 0{,}01$ avec $\delta_\beta = 0{,}1$ au lieu de $0{,}316$ !).

## A.2 — Jeu I ($M_N = 10^6\text{ GeV}$, $v' = 5{,}7\times 10^7\text{ GeV}$, $y_N = 1{,}3\times 10^{-7}$), toutes voies
- **Voies miroir 2 corps fermées** ($m_{W'} = 2.63e+07$, $m_{Z'} = 2.99e+07$, $m_{h'} = 4.10e+07\text{ GeV} \gg M_N = 10^6\text{ GeV}$).
- **Voie visible 2 corps OUVERTE :** $\Gamma_{\rm vis}(\Psi_1 \to \ell_L H) = 3.362e-10\text{ GeV}$ (1 gén. ; $1.009e-09\text{ GeV}$ pour 3 gén.), vs $\Gamma_\Phi = 7.958e-09\text{ GeV}$ et $H(T_R) = 8.019e-09\text{ GeV}$ $\implies$ $\Psi_1$ se désintègre vers le secteur **visible** à $T_{\rm dec} \approx 1.54e+04\text{ GeV}$ (1 gén.) ou $2.66e+04\text{ GeV}$ (3 gén.).
- **Voies miroir 3 corps hors couche $W'^*/Z'^*$** (trace de Dirac $4\times 4$ exacte, $C_{\rm tot} = 8.162$ : CC $4.917$, NC+int $3.245$, canaux $b', t', \tau'\bar{\tau}'$ fermés) :
  - $\delta_\beta = 0.316228$ : $\Gamma_{\rm mir,3c} = 8.914e-17\text{ GeV}$, $\mathrm{Br}_{\rm mir} = 2.651e-07$ (1 gén. ; $8.838e-08$ pour 3 gén.) — **inférieur d'un facteur $3.8e+04$** au $0{,}01$ de l'article ($x \approx 0.02269$, $T'_R \approx 1702\text{ GeV}$).
  - $\delta_\beta = 0.1$ : $\Gamma_{\rm mir,3c} = 8.914e-18\text{ GeV}$, $\mathrm{Br}_{\rm mir} = 2.651e-08$ (1 gén. ; $8.838e-09$ pour 3 gén.) — **inférieur d'un facteur $3.8e+05$** au $0{,}01$ de l'article ($x \approx 0.01276$, $T'_R \approx 957\text{ GeV}$).
- **Mon rapport PHM2 (B.1) avait-il inclus les voies visibles ? NON.** J'avais repris à tort la séparation $N_1 / N'_1$ des auteurs et omis $\Psi_1 \to \ell_L H$, concluant à tort à une longue durée de vie ($T_{\rm dec} \sim 30\text{ GeV}$) et une domination de matière $25\times$. Avec les voies visibles incluses, la domination de matière à $30\text{ GeV}$ disparaît, mais le Jeu I échoue encore plus nettement par effondrement du branchement miroir ($\mathrm{Br}_{\rm mir} \sim 3\times 10^{-7}$ vs $10^{-2}$).

## A.3 — Diffusion $e'e'$ (Yukawa répulsif, $\alpha' = 1/137$, fermions identiques, $\frac{3}{2}\sigma_V / m$ [cm$^2$/g])
| $m_{\gamma'}$ [MeV] | 166 GeV, 30 km/s | 166 GeV, 1500 km/s | 469 GeV, 30 km/s | 469 GeV, 1500 km/s |
|---:|---:|---:|---:|---:|
|     5 | 3.0749e+00 | 1.8510e-03 | 7.0190e-01 | 1.1103e-04 |
|    10 | 9.9270e-01 | 1.4189e-03 | 2.3719e-01 | 9.1714e-05 |
|    20 | 2.4315e-01 | 1.0066e-03 | 7.7537e-02 | 7.2410e-05 |
|    30 | 8.7738e-02 | 7.8537e-04 | 3.9832e-02 | 6.1283e-05 |
|    50 | 2.5182e-02 | 5.3986e-04 | 1.4503e-02 | 4.7747e-05 |
|    70 | 1.0932e-02 | 4.0329e-04 | 6.2880e-03 | 3.9345e-05 |
|   100 | 4.3720e-03 | 2.8268e-04 | 2.5891e-03 | 3.1098e-05 |
|   150 | 1.4815e-03 | 1.7588e-04 | 9.6399e-04 | 2.2789e-05 |
|   200 | 6.7020e-04 | 1.1859e-04 | 4.7121e-04 | 1.7697e-05 |
|   250 | 3.5681e-04 | 8.3831e-05 | 2.6647e-04 | 1.4242e-05 |
|   300 | 2.1098e-04 | 6.1190e-05 | 1.6561e-04 | 1.1744e-05 |
|   350 | 1.3425e-04 | 4.5755e-05 | 1.1003e-04 | 9.8585e-06 |
|   400 | 9.0203e-05 | 3.4896e-05 | 7.6840e-05 | 8.3886e-06 |

- **Masse $m_{\gamma'}$ pour $\frac{3}{2}\sigma_V/m = 0{,}1\text{ cm}^2/\text{g}$ à $30\text{ km/s}$ :**
  - $m_{e'} = 166\text{ GeV}$ : **$m_{\gamma'} = 28.47\text{ MeV}$** (convergence $h/2$ : $2.5e-08$).
  - $m_{e'} = 469\text{ GeV}$ : **$m_{\gamma'} = 17.11\text{ MeV}$** (convergence $h/2$ : $1.1e-07$).
- Pour référence, $1{,}0\text{ cm}^2/\text{g}$ à $30\text{ km/s}$ : $9.96\text{ MeV}$ ($166\text{ GeV}$) et $< 5\text{ MeV}$ ($469\text{ GeV}$).
