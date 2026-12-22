# ADDENDUM (22 dec. 2026)
SIDM1 : P1 manquee (28,5 MeV ; prevu 40-80), P2 tenue (0,0022), P3 manquee (17,1 ; prevu 20-50). P4 est analytique et ecrite avant le script checks.py, mais apres reflexion : pas une prediction.
Controle Born : 1,2e-4. Pas h et h/2 : < 1e-5. Potentiel quasi nul (alpha = 1e-14) : voir sortie, lance apres coup.
Desaccord avec la V2 PHM2 (B.1) : elle calcule Gamma(3 corps) de N' vers le miroir et conclut a une desintegration vers T ~ 30 GeV. Elle oublie que N1 et N1' forment un seul fermion de Dirac, qui se desintegre surtout en l H visible (~7e-10 GeV).
Lean : MirrorElectronStability.lean remplace les enonces trop larges de SYM1 (Phi ajoute, etat final decrit par sa charge totale).
