# ADDENDUM MIR1b (21 dec. 2026) — ecrit APRES avoir vu les courbes MIR1, avant la relance
MIR1 : AUCUN VERDICT. Deux defauts, de conception/codage (Claude) :
1. Conversion finale du cas A : x^3 divise une fois de trop par K = 2 pi^2/45 ; Delta N_eff trop grand de 3,000 = K^(-4/3).
   Repere car la reference (0,558) contredisait l'estimation ecrite a la main (~0,15). Cas B non touche.
2. C- : la coupure brutale est une discontinuite traversee par l'integrateur ; valeurs absurdes pour R > 1e8.
   Correction : integration en deux segments (avant / apres coupure).
Predictions P1-P5 et controles INCHANGES. Les valeurs corrigees de MIR1 ont ete vues : la relance confirme, elle n'est plus aveugle.
Ajouts : convergence (rtol 1e-6 contre 1e-9, ecart < 1 %) ; domaine annonce des fenetres : R <= 1e12 et, separement, M >= 1 TeV.
Exploratoire (non prevu) : balayage en r et en m ; ordre de grandeur de la detection directe si le contact est vectoriel entre quarks.
