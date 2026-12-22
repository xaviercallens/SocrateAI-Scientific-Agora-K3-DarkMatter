# Complement V2 — MIR4 (a faire APRES la V2 de MIR3 ; ne change rien a la consigne deja lancee)
1. Verifie le sha256 de PREREG_MIR4.md (voir README) et relis les predictions avant les resultats.
2. Rejoue avec ton code : m = 6, eta = 0,6 ; 0,5 ; 0,4, tables B et SS. Attendu : 0,1067/0,1115 ; 0,1002/0,1058 ; 0,0942/0,1003 (a 2 %).
3. Telecharge la table « SI cross section » de HEPData, record ins2841863 version 2 (LZ, 10.17182/hepdata.155182.v2/t1).
   Remplace l'interpolation de go_f.py (LM, LS) par ces points et recalcule la fenetre combinee. C'est le point decisif.
4. Verifie la formule de boucle contre Kopp et al. 0907.3159, eq. 18 et 21, et l'expression complete de leur annexe A.
5. Conteste : trois quarks sombres charges par baryon, porteurs du contact = quarks ET gluons, r0(m) au-dela de m_pi = 0,76 GeV.
6. Verdict avec ecarts chiffres. Aucun palier.
