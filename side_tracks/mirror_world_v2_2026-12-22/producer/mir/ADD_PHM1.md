# ADDENDUM PHM1 (22 dec. 2026), apres lecture des resultats
Controle « tau court » : -0,0023, hors de la plage ecrite (0 a 0,005) par le signe, pas par la taille. Diagnostic dans diag_phm.py.
La plage avait ete mal ecrite : une petite valeur negative n'etait pas prevue. L'ecart vaut 1/40 de la fenetre acceptee (0,28) et ne change aucun verdict.
Conclusion donnee avec cette reserve, laissee a juger a la V2.
## Complement, meme jour, apres diag_phm.py
Cause trouvee : le meme ecart (-0,0023) apparait sans photon miroir (x = 0). C'est l'erreur numerique de la reference N_std (echange neutrinos-electrons
raide au depart a 20 MeV). Depart a 10 MeV : ecart < 1e-4. Les Delta N publies portent donc un biais de -0,002, sans effet sur les verdicts.
