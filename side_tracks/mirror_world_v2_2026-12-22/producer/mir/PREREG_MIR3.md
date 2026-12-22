# PREREG_MIR3 — table publiee et coherence des masses (22 dec. 2026)
Palier vise : X. Producteur : Claude. V2 due. Code : mir_d.py (MIR2b), seule la table g_s visible change ; puis r lie a m.
## Tables publiees
B  : Borsanyi et al. 2016, arXiv:1606.07494, tableau S2 (spline cubique en log10 T ; precision annoncee ~1 %).
SS : Saikawa, Shirai 2018, arXiv:1803.01038, eq. C.1-C.4 et tableau 1 (incertitude plus prudente).
Constate avant de figer : ma table de memoire etait trop haute de 10 a 18 % entre 0,2 et 0,4 GeV, de ~6 % a 0,5 GeV.
## Defaut de modele repere avant de figer
MIR1-MIR2b fixaient r = 5,36 quelle que soit la masse des pions. Or m_B' = 5,03 GeV est fixe et m_B'/T_c' croit avec m_pi'.
Parametrisation (de memoire, a sourcer) : m_N = 0,8 GeV + m_pi ; T_c = 0,176 GeV + 0,039 m_pi (unites QCD).
-> r coherent = 5,24 ; 4,62 ; 4,14 ; 3,75 ; 3,42 pour m = 2, 3, 4, 5, 6 T_c'.
Borne : la boule de glu la plus legere est vers 6 T_c (de memoire) ; m > 6 n'est donc pas physique (m = 10 : sonde).
## Estimation faite avant de figer : g effectif de MIR2b relu dans les nouvelles tables
## Predictions (seuils 0,14 et 0,107)
P1  r = 5,36, m = 6 : minimum 0,108-0,116 (B), 0,111-0,120 (SS). La limite 0,107 n'est plus passee.
P2  r = 5,36, m = 3 : minimum 0,130-0,155 (les deux tables).
P3  r = 5,36, m = 10 (sonde) : 0,098-0,106 (B), 0,103-0,110 (SS).
P4  Ligne coherente r(m) : m = 3 echoue a 0,14 (minimum 0,145-0,18) ; m = 6 : 0,130-0,150, issue incertaine.
P5  Ligne coherente : 0,107 echoue pour tout m <= 6.
P6  m = 6, r libre : seuil pour 0,14 entre r = 3 et 4 ; seuil pour 0,107 au-dessus de 5,36.
## Controles
Tables : B et SS a moins de 5 % l'une de l'autre entre 0,13 et 1 GeV. Minimum >= plancher a g(T_c'). Deux tolerances, ecart < 1 %.
Non-regression : avec l'ancienne table, m = 6 redonne 0,1039 a 0,5 %. m = 0,5 echoue partout.
Un controle en echec -> aucun verdict.
