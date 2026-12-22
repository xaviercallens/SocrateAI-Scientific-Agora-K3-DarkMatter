# NOTE PHM2 — apres les nombres V2 de PHM1 (22 dec. 2026)
Palier vise : X. Non aveugle : ecrite apres lecture de la synthese V2. Producteur : Claude. Script : note_phm2.py.

## 1. Accord des deux solveurs
tau_max : ecart de 0,3 a 5 % entre 50 et 350 MeV ; +13 % a 14 MeV pour x = 0,60 et 1,26 (dans le sens favorable au modele). A expliquer (grille de tau grossiere chez le producteur : 13 points, interpolation lineaire).
Masse minimale a l'equilibre : 12,1 (producteur) contre 11,989 MeV. S2 (8 a 12) reste classee manquee ; elle est au bord.

## 2. Ce que la V2 corrige chez le producteur
- Les rectangles de supernova etaient trop severes. Avec les courbes reelles, la fenetre s'ouvre sous les contours. La phrase « rien n'est permis jusqu'a 350 MeV avec le profil severe » est retiree.
- Le producteur n'avait pas inclus la limite des supernovae de faible energie, plus forte.
- L'explication « Re eta' lourd » ne protege pas la matiere noire (theoreme d'equivalence). Formule et nombres refaits : y < 1,35e-21 ; 3,2e-22 ; 2,8e-25 ; 2,8e-26.

## 3. Ce que le producteur retire de son propre texte
« Delta N_eff = 7,0 Br, donc Br < 0,015 » suppose un photon miroir relativiste ET des neutrinos miroir couples a lui jusqu'a la fin. Aucune des deux hypotheses ne tient dans leur modele :
v'/v = 2e4 a 3e5, donc les neutrinos miroir se decouplent vers 4e3 a 1,4e5 GeV.

## 4. Trois cas pour le photon miroir (Br = 0,01)
| Photon miroir | Consequence |
|---|---|
| sans masse | Delta N_eff ~ 9,9 Br, donc Br < 0,011 ; auto-interaction non ecrantee |
| massif et stable | Omega h2 ~ 3e4 a 10 MeV : exclu |
| massif, melange au notre | Delta N_eff ~ 0,3 Br si nu' thermalises, au plus ~2,9 Br si toute l'energie va dans nu' : plus de borne utile |
Omega h2 vaut 8,7e3 dans PHM1 (nu' supposes couples, x = 0,35) et 3,3e4 ici (nu' decouples, x = 0,54). x = 0,54 est donc le bon depart pour leur modele : lire la ligne x = 0,60, pas x = 0,35.

## 5. Canal cache (nouveau dans nos notes, a contester)
Le champ eta' est un singulet charge : sa valeur moyenne melange aussi photon miroir et Z'. D'ou photon miroir -> nu' nu'bar :
Gamma = alpha m (m/M_Z')^4 / (8 c_W^4), pour trois familles. Duree : 3e18 s (10 MeV) et 3e13 s (100 MeV) pour l'electron miroir ;
9e13 s et 9e8 s pour le baryon miroir. Beaucoup trop lent : ce canal ne sauve pas le modele. Diagramme a une boucle neglige.

## 6. Tension finale
Le melange qui vide le miroir rend aussi visible la desintegration e' -> nu' + photon miroir (puis e+e-). La limite sur y passe de ~1e-21 a ~3e-26.
Une symetrie qui interdit l'l'eta' au premier ordre est donc necessaire, ou un autre champ pour donner la masse.

## 7. Precision, meme jour (table II de l'article relue)
Jeu I : T_R = 7,5e4 GeV, donc T'_R = 2,4e4 GeV avec Br = 0,01, sous le decouplage estime (1,4e5 GeV) : nu' n'est jamais thermalise.
Le cas « 9,9 Br » ne vaut donc que pour le jeu II (T'_R = 7,6e6 GeV contre 4e3 GeV). Pour le jeu I, il faut connaitre la part de Phi qui va dans nu'.
