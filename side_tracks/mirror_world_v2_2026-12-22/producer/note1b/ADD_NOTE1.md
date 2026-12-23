# ADDENDUM (22 dec. 2026)
SIDM1 : P1 manquee (28,5 MeV ; prevu 40-80), P2 tenue (0,0022), P3 manquee (17,1 ; prevu 20-50). P4 est analytique et ecrite avant le script checks.py, mais apres reflexion : pas une prediction.
Controle Born : 1,2e-4. Pas h et h/2 : < 1e-5. Potentiel quasi nul (alpha = 1e-14) : voir sortie, lance apres coup.
Desaccord avec la V2 PHM2 (B.1) : elle calcule Gamma(3 corps) de N' vers le miroir et conclut a une desintegration vers T ~ 30 GeV. Elle oublie que N1 et N1' forment un seul fermion de Dirac, qui se desintegre surtout en l H visible (~7e-10 GeV).
Lean : MirrorElectronStability.lean remplace les enonces trop larges de SYM1 (Phi ajoute, etat final decrit par sa charge totale).

# ADDENDUM 2 (apres la partie A de la V2)
1. Partage et auto-interaction retrouves en aveugle (f = d^2/(1+d^2) ; 28,47 et 17,11 MeV).
2. Largeur de Dirac : y^2 M/16pi par generation, pas /8pi. Corrige dans la note.
3. Bug ph.c/sidm.py a 469 GeV, 5 MeV, 1500 km/s confirme. sidm2.py (soustraction de la phase libre) N'A PAS corrige (2,76e-4). sidm3.py (pas 0,02 et coupure 1e-3) donne 1,1105e-4, contre 1,110e-4 en V2.
4. Objection « l'oscillation detruit l'asymetrie » : osc.py. Oscillation des T ~ 20-30 MeV, mais Gamma_ann/H <= 7e-2 meme avec un Sommerfeld de Coulomb majorant : la densite survit. L'annihilation reprend : sigma v ~ 7e-26 cm3/s sans Sommerfeld, donc probleme de detection indirecte. NON confronte a une limite publiee.
5. Espace de phase, jeu propose : -19 % ici (premier ordre), -8,8 % en V2. A departager. La note dit 10 a 20 % et prend delta = 0,11.
