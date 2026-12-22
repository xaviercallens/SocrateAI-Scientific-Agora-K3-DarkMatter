# PREREG_MIR2 — seuils actuels, plancher, contact par les leptons, robustesse (22 dec. 2026)
Palier vise : X. Producteur : Claude. V2 due. Suite de MIR1b (code mir_b.py, modele inchange sauf parametres exposes).
## Litterature lue avant de figer (extraits)
- Barbieri, Hall, Harigaya 2016 (1609.05589) : decoupler sous la transition QCD miroir resout le rayonnement sombre ;
  contact par le Higgs. L'idee « decouplage entre les deux transitions » n'est donc pas nouvelle (aussi Lonsdale-Volkas 2018).
- Bornes actuelles : Delta N_eff < 0,14 (95 %, P-ACT, cite par 2512.19633) ; < 0,107 (95 %, 2603.13226, CMB+BAO+helium).
  CONSEQUENCE : le seuil 0,3 de MIR1 etait trop lache. Erreur de cadrage de Claude (seuil non verifie avant MIR1).
## Estimations grossieres faites avant de figer
- Plancher analytique (photon sombre seul, decouplage a T_d) : 4,40 x (3,91/g_vis(T_d))^(4/3) ; g = 61,75 -> 0,111 ; g = 70 -> 0,094.
- Portail leptons, boucle : G_eff = (alpha/3pi) Sum_l ln(M^2/max(m_l^2,q^2)) / M^2 par unite de charge (de memoire, log dominant) ;
  amplitude ~ 0,07 contre 9 pour les quarks -> M_DD ~ 2,8 TeV (quarks : ~32 TeV).
- Taux : J_ann = N x 192 kappa (T'^9 - T^9)/pi^4 (Maxwell-Boltzmann), kappa = 1/(12 pi M^4) -> M(R=1) ~ 25-30 TeV.
## Deja vu (relecture de MIR1b, NON aveugle)
D1  seuil 0,14 : m = 3 Tc' garde ~2,5 decades en R ; seuil 0,107 : m = 3 Tc' echoue (min 0,126), m = 6 Tc' passe de justesse (0,104).
## Predictions aveugles
P1  m = 10 Tc' : minimum entre 0,095 et 0,104 ; m = 20 Tc' : entre 0,093 et 0,103 (sondes non physiques du plancher).
P2  g_vis x 1,1, m = 6 : minimum entre 0,088 et 0,097 ; g_vis x 0,9 : entre 0,113 et 0,127 (aucune fenetre a 0,107).
P3  largeur de transition 2,5 % ou 10 % (m = 6) : le minimum bouge de moins de 10 %.
P4  portail leptons (e, mu, tau + neutrinos gauches) : M_DD entre 1,5 et 5 TeV ; portail quarks : entre 25 et 40 TeV.
P5  M(R=1) entre 22 et 32 TeV (annihilation seule ; x2 si diffusion comparable).
P6  fenetre combinee (thermique ET detection directe), seuil 0,14, m = 6 : non vide pour les leptons, facteur 2 a 10 en M ;
    vide pour les quarks.
P7  seuil 0,107, m = 6 : fenetre en R de moins de 3 decades.
## Controles
C+  integrale de taux par Monte-Carlo = 192/pi^4 a 1 % pres.
C+  tout minimum >= plancher analytique evalue a g_vis(Tc') (tolerance 3 %).
C-  m = 0,5 Tc' : aucune fenetre a 0,14, y compris avec g_vis x 1,1.
Non-vacuite : au moins un cas reussit et un cas echoue a chaque seuil.
Arret : un controle en echec -> aucun verdict.
