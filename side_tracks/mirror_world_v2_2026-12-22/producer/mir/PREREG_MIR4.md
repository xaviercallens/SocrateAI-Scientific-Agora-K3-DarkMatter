# PREREG_MIR4 — issue 2 : nombres de baryons inegaux (22 dec. 2026)
Palier vise : X. Producteur : Claude. V2 due. Base : MIR3 (tables B et SS, r coherent). Nouveau parametre :
eta = n_B'/n_B <= 1 ; m_B' = 5,03 GeV / eta ; r = r0(m)/eta avec r0 = 4,14 ; 3,75 ; 3,42 pour m = 4, 5, 6 T_c'.
## Litterature lue avant de figer (extraits)
- Bittar, Burdman, Kiriliuk 2023 (2307.04662) : eta != 1 par desalignement de phases, eta ~ sin(phi')/sin(phi), sans brisure dure de Z2.
  Ils l'utilisent dans l'autre sens (m ~ 1 GeV, eta ~ 5). L'ingredient n'est donc pas nouveau.
- Rosa, Silva 2022 (2211.10359) : densites comparables sans coincidence de masses.
- LZ 2025 (2512.08065) : sigma_SI < 1,1e-46 cm2 a 9 GeV. LZ (2410.17036) : 2,2e-48 a 40 GeV. XENONnT : 6,0e-45 a 5 GeV.
- LEP (1103.0240) : echelle du contact electronique > 250-500 GeV seulement.
- Kopp et al. 2009 (0907.3159), eq. 18 et 21 : amplitude alpha/(3 pi) ln par lepton ; confirme la formule ecrite de memoire en MIR2.
## Calcul exact prealable (a lancer avec le reste)
Conversion par spharelons a B-L egal : B/(B-L) = (8 Ng + 4 NH)/(22 Ng + 13 NH). Question : quelle plage de eta ?
Estimation : Ng = 3, NH de 1 a l'infini -> eta entre 0,87 et 1.
## Deja lisible dans MIR3 (NON aveugle) : m = 6, seuil a 0,107 vers eta = 0,60 (B) et 0,52 (SS).
## Predictions aveugles
P1  m = 5, seuil a 0,107 : eta entre 0,45 et 0,62 (B), 0,35 et 0,52 (SS).
P2  m = 4, seuil a 0,107 : eta entre 0,33 et 0,50 (B), 0,18 et 0,40 (SS).
P3  Les spharelons seuls (eta >= 0,87) ne suffisent jamais a 0,107.
P4  Fenetre combinee (chaleur ET LZ), m = 6, eta = 0,5, contact leptonique, annihilation seule :
    facteur 1,1 a 1,8 en M (B) ; vide ou < 1,2 (SS).
P5  Masse des quarks sombres comptee (m_q = 1,5 T_c', estimation) : le minimum baisse de 0 a 8 %.
P6  Contact par les quarks : toujours exclu.
## Limite directe utilisee
Interpolation log-log : (3 ; 2,1e-42), (5 ; 6,0e-45), (9 ; 1,1e-46), (40 ; 2,2e-48). Au-dessus de 9 GeV la vraie courbe est plus basse :
choix favorable au modele, a remplacer par la courbe publiee.
## Controles
eta = 1 redonne MIR3 a 0,5 %. Minimum >= plancher. Deux tolerances < 1 %. m = 0,5 (eta = 0,5) echoue. NH = 1 redonne 28/79 et NH = 2 redonne 8/23.
Un controle en echec -> aucun verdict.
