# ADDENDUM MIR2b (22 dec. 2026) — ecrit apres l'echec d'un controle de MIR2, avant la relance
MIR2, partie thermique : AUCUN VERDICT. Le controle « tout minimum >= plancher analytique » echoue (m = 10 et 20 Tc' : 0,0006 et 0,0001
contre un plancher de 0,093). Les parties « taux » (Monte-Carlo, ecart 0,14 %) et « detection directe » ne dependent pas de ces calculs.
## Diagnostic (erreurs de conception de Claude)
1. La bascule en tanh laisse une queue exponentielle non physique de porteurs deconfines sous Tc' ; un contact R >= 1e8 l'amplifie.
2. En flottants, 1 + tanh est un escalier : les equations sont discontinues et le resultat depend de la tolerance
   (meme cas : 0,0006 ; 0,17 ; 0,12). Les valeurs a tres grand R de MIR1b et MIR2 sont donc non fiables.
   MIR1b : le bord haut de la fenetre « pions lourds » (lR = 6,6) et tout ce qui depasse lR = 6 sont RETIRES.
## Corrections
- Bascule a support compact (polynome lisse de degre 5 sur [Tc'(1-2D), Tc'(1+2D)], D = 5 %) : aucun porteur deconfine dessous.
- Domaine annonce : 1 <= R <= 1e6 (M >~ 0,8 TeV). Rien n'est affirme au-dela.
- Un point sur deux calcule a deux tolerances (1e-6 et 1e-9) ; ecart > 1 % ou temps > 25 s -> « non conclu » (nan).
- m = 20 Tc' abandonne ; m = 10 Tc' garde comme sonde. Balayage en rapport d'echelles r refait a m = 6 Tc'.
Predictions P1-P7 et controles INCHANGES (P1 limite a m = 10). Relance NON aveugle pour m = 6 (valeurs MIR2 vues).
Prediction ajoutee avant relance, aveugle : P8  au seuil 0,14 et m = 6 Tc', le rapport d'echelles minimal est entre 2,5 et 5.
