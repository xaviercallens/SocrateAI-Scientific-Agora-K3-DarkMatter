# R1 — Paysage des sélecteurs : ce que chaque principe publié retourne, lu à la source

> **Note datée, 2026-12-08, même jour (corrections en bande).** (1) La phrase du §3 (i), « aucun principe ne retourne X₃ seule,
> en tant que surface K3, au tier L », doit être affaiblie : des théorèmes de caractérisation retournent X₃ seule, chacun avec un
> jumeau imprimé qui retourne X₄ seule (`briefs/STREAM2_SELECTOR_R4_SYMMETRY_AND_MOST_ALGEBRAIC_2026_12_08.md` §3). (2) Au §3,
> « s'y ramène au réseau hexagonal » n'est imprimé que pour l'écart de tension des cordes (p, q), pas pour la hauteur de Faltings
> ni pour les décomptes de vides (`briefs/STREAM2_SELECTOR_REDTEAM_A_2026_12_08.md`, M1 à M3 ; `…_REDTEAM_PASS2_…`, P2-11).

**Date :** 2026-12-08 · **Pour :** T0 (propriétaire) · **Statut :** paquet de lecture R1 (boucle 2). Aucun calcul, aucun nombre nouveau
sur X₃ ou X₄, aucune modification de dépôt. Les PDF nouveaux sont hors dépôt, sur le disque de données ; leurs sha256 sont en annexe.
**Question posée :** pour chaque principe de sélection que la littérature publiée offre pour distinguer une surface K3 (ou un point des
modules de K3 / K3×T²), que dit la source primaire : (a) ce qui est extrémisé ou requis, et sur quel espace ; (b) ce qui est retourné,
et en particulier ce qui est dit de X₃ et de X₄ ; (c) théorème, mécanisme physique avec modèle, ou heuristique ; (d) ordre entre X₃ et
X₄, ou simple appartenance à un ensemble.

## 0. Conventions

- **Sources.** « l. » = numéro de ligne du `paper.txt` (extraction `pdftotext -layout`) du dossier indiqué en annexe ; « p. » = page
  imprimée ; « p. PDF » = page du fichier. T1 = `/mnt/disks/disk-socrateai-local-1/k3_sel_t1_papers_2026_12_07/papers/` (PDF d'hier,
  réutilisés) ; R1 = `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R1/papers/` (PDF de ce jour) ; dépôt = `docs/literature/`
  du dépôt K3 (fichiers épinglés dans son `MANIFEST.md`). Dans le tableau, seuls les 16 premiers caractères du sha256 figurent ; ils
  sont écrits par script, pas tapés.
- **Tiers.** **L** = imprimé dans la source, lu à l'endroit indiqué. **C** = lecture ou lien de ma part ; le pas manquant est nommé.
  « Le sélecteur choisit X » n'est **L** que si la source le dit en mots ou par une liste explicite.
- **Notation.** X₃ : T de forme réduite (1,1,1), matrice [[2,1],[1,2]] ; X₄ : forme (1,0,1), matrice [[2,0],[0,2]]. Vinberg et
  Shimada écrivent ces mêmes matrices ; Braun–Kimura–Watari écrivent X[1 1 1] et X[1 0 1].
- **La revue externe** (`FABLE51_K3_SELECTION_REVIEW_2026_09_21.md`) n'est citée nulle part comme source. Le §3 (ii) dit lesquelles de
  ses affirmations ont été retrouvées dans une source primaire.
- **Silence.** « Silence » veut dire : j'ai cherché « D = −3 », « D = −4 », les deux matrices, « X3 », « X4 », « Vinberg » dans le texte
  et n'ai rien trouvé qui concerne une sélection. C'est un résultat de recherche par motif, pas une lecture intégrale (voir §4).

## 1. Tableau

| # | principe | source primaire (id, endroit, sha256) | ce qui est extrémisé ou requis, et où | verdict sur X₃ | verdict sur X₄ | ordre ou appartenance | nature | tier |
|---|---|---|---|---|---|---|---|---|
| 1 | Attracteur (charges → géométrie) | Moore, hep-th/9807087v3, §3.1 éq. (3.8) l. 1147–1155, §4.2 l. 1401–1411, Cor. 4.4.1 l. 1581–1589 · `174138260dcc3e89…` ; Moore, hep-th/0401049v4, résumé l. 23–25, §3.9 l. 2482–2486 · `ffe89f647217f796…` | pour une charge γ = (p, q) **donnée**, le point fixe du flot (minimum de la masse BPS) dans les modules de structure complexe de K3×T² ; aucune extrémisation **sur les charges** | pas nommée ; atteinte pour les charges dont la forme est la sienne (C : instanciation de la bijection) | idem | **aucun ordre** dans la source ; ensemble retourné = toutes les K3 attractives, « a dense set » ; l'aire d'horizon vaut √(−D) (L), la source ne la minimise pas | mécanisme physique avec modèle (supergravité, IIB sur K3×T²) + théorème (Shioda–Inose) pour l'identification | L pour la bijection ; **C** pour « choisit X₃ » (pas manquant : une règle sur les charges) |
| 2 | « Les deux K3 les plus algébriques » | Vinberg, Math. Ann. 265 (1983) 1–21 (scan GDZ, lu en images), p. 1, §2.1 p. 7, §3.1 p. 13, §3.2 p. 14 · `db7e28b827008b06…` ; Shioda–Inose 1977 : **non lu** (de seconde main : Schütt math/0612396v2 Thm 5 l. 137–141 · `ed422971b56d2853…`) | ρ = 20 (maximal) **et** module du discriminant minimal possible ; sur l'ensemble des K3 algébriques | **retournée** (« X₃ … discriminants equal to 3 ») | **retournée** (« X₄ … and 4 ») | appartenance à une **paire** ; pas de classement entre les deux (l'ordre 3 < 4 est celui des entiers imprimés ; Vinberg traite X₄ au §2, X₃ au §3) | théorème de mathématiques | L |
| 3 | Symétrie maximale du modèle sigma | Gaberdiel–Hohenegger–Volpato, 1106.4315v1, Théorème l. 144–155 · `b5168ebb07517de7…` ; Gaberdiel–Taormina–Volpato–Wendland, 1309.4127v1, résumé l. 27–33, l. 147–149, 851–855, 1511–1512 · `5688175d8cf879f5…` ; Harvey–Moore, 2003.13700v1, l. 736–737, 1223–1224 · `46ac6c9236050e7b…` ; Taormina–Wendland, 1107.3834v5, Prop. 4.2.3 et suite l. 1927–1972 · `c4d9fa4f357dc26e…` ; Nahm–Wendland, hep-th/9912067v3, Thm 2.13 l. 1836–1898, tableau p. 50 (l. 2985–3005, vérifié sur image) · `d7317fce9cfabadd…` | groupe des symétries préservant N = (4,4) maximal ; sur l'espace des modules des modèles sigma K3 (pas sur celui des surfaces) | **non retournée** ; silence (aucune mention du discriminant 3) | **non retournée** par le critère maximal ; la forme diag(2,2) est imprimée pour la « Z4 orbifold-line », qui porte le modèle de Gepner (2)⁴, de groupe non maximal | aucun ordre ; le point retourné (modèle GTVW, orbifold ℤ₂ du tore D₄) porte une surface de forme **diag(4,4)** sur T : ni X₃ ni X₄ | théorème (classification des groupes) ; « prendre le plus symétrique » est un choix, pas un mécanisme | L pour la sortie ; C pour tout lien à X₃ |
| 4 | Rationalité de la CFT ⇔ multiplication complexe | Gukov–Vafa, hep-th/0203213v2, résumé l. 31–35, §7 l. 1418–1419, 1486–1490 · `d39dc80aabd1b12f…` ; Chen, math/0512470v2, résumé l. 7–10 · `cbd1058c5196129c…` ; Kidambi–Okada–Watari, 2408.00861v1, résumé l. 28–33, l. 3163–3173 · `c5cb0263c90ec12e…` ; Moore, hep-th/0401049v4, §3.7.1 l. 2035–2038 | la SCFT est rationnelle ; conjecturé équivalent à : M et son miroir W ont multiplication complexe sur le même corps | pas nommée ; membre (C : toute K3 attractive est CM, imprimé de seconde main dans Grimm–van de Heisteeg l. 3212) | idem ; « D = −4 » n'apparaît que comme exemple de tore T² (Fig. 4, l. 1129–1130) | appartenance à un ensemble **dense** (« RCFT's on K3 may be dense ») ; aucun ordre | conjecture pour K3 ; théorème pour T² et T⁴ | L pour les énoncés ; C pour l'appartenance |
| 5 | Corps de définition / groupe de classes | Schütt, math/0612396v2, Thm 9 l. 194–196, Thm 15 l. 293–296, l. 463–466 · `ed422971b56d2853…` ; Schütt, 0804.1558v3, Thm 1 l. 43–45, l. 54–56, tableau l. 646–662 · `e77f7cd8c9e9f4d4…` ; Elkies–Schütt, 0809.0830v4, Thm 1 l. 57–59, liste l. 215–223 · `725fafa24dfc1210…` ; Šafarevič 1996 : **non lu** | existence d'un modèle sur ℚ (ou : rang de Picard 20 **sur ℚ**) ; sur l'ensemble des K3 singulières | **membre** : ligne « −3 » du tableau des 13 réseaux | **membre** : ligne « −4 » du même tableau | appartenance à une liste finie (13 réseaux pour ρ = 20 sur ℚ ; « 101 discriminants » pour un modèle sur ℚ) ; aucun ordre | théorème (la complétude de la liste des 65 corps suppose ERH, Elkies–Schütt) | L |
| 6a | Points fixes modulaires comme lieux de stabilisation | Gonzalo–Ibáñez–Uranga, 1812.06520v2, §4.1 l. 874–878, 944–947 · `720e7a7052d66fc0…` ; Leedom–Righi–Westphal, 2212.03876v2, éq. (2.27) l. 513–519, l. 780–781 · `7d193ff259aad810…` ; Novichkov–Penedo–Petcov, 2201.02020v2, l. 430–459, 600–616 · `f4f8a22f57619162…` ; Cvetič–Font–Ibáñez–Lüst–Quevedo 1991 : **non lu** | minimum d'un potentiel N = 1 invariant sous SL(2,ℤ), sur le domaine fondamental d'un module T (Kähler, orbifold hétérotique) ou τ | silence (aucune K3) ; le point T = ρ est « always » un extremum | silence ; le point T = i est « always » un extremum | **pas d'ordre fixe** : lequel des deux est le minimum dépend des entiers (m, n) et du polynôme P(j) du modèle (L) | mécanisme physique avec modèle (supergravité, condensation de jauginos), non unique | L pour la source ; C pour tout lien à T(X) (pas manquant : aucune source n'identifie ce module à une période de K3 fixée) |
| 6b | Décompte de vides de flux aux points symétriques | DeWolfe–Giryavets–Kachru–Taylor, hep-th/0411061v2, §4.3.3 éq. (4.55) l. 2003–2017 · `d83d403d315b4516…` ; Ishiguro–Kobayashi–Otsuka, 2011.09154v1, l. 634, 800–801 · `64ffce883620e517…` | nombre de vides W = 0 à τ fixé, sur (T²)³ symétrique (resp. T⁶/(ℤ₂×ℤ₂′)) | silence sur K3 ; τ = exp(πi/3) : coefficient imprimé le plus grand des deux | silence sur K3 ; τ = i : coefficient imprimé le plus petit des deux | **ordre imprimé** entre les deux points de τ (plus de vides au point ℤ₃), sur un tore, pas sur une K3 | statistique de paysage (heuristique), pas un mécanisme de sélection | L pour les nombres imprimés ; C pour tout lien à X₃, X₄ |
| 7 | Arithmétique des vides de flux sur K3×K3 | Aspinwall–Kallosh, hep-th/0506014v1, Thm 3 l. 312–313, éq. (25), Table 1 l. 380–411 · `b10e40cb107e68b5…` ; Braun–Kimura–Watari, 1401.5908v1, l. 494–504, Fig. 1 l. 593–596, l. 1536–1541 · `9f4971069fb5a7b3…` ; Kanno–Watari, 1705.05110v2 et 2012.01111v3 (résumés) | flux G entier de type (2,2) et condition de tadpole (= 24 chez AK ; ≤ 24 chez BKW) ; sur les **paires** de K3 attractives | **membre** : sa matrice figure dans Table 1 d'AK comme second facteur ; la paire diagonale figure chez BKW | **membre** : idem | appartenance ; **aucune préférence imprimée** ; la condition porte sur la paire, pas sur une surface | théorème d'arithmétique à l'intérieur d'un modèle physique | L |
| 8 | Hauteur (complexité arithmétique) | Löbrich, 1505.00602v3, Thm 1.1 (Deligne) l. 31–40, l. 82–86 · `01b968d31f6dec4b…` ; Burgos Gil–Menares–Rivera-Letelier, 1609.00071v3, Thm 1 l. 117–125, liste l. 169–176 · `10629ba4025658a3…` ; Deligne 1985 et Colmez 1993 : **non lus** | minimum de la hauteur de Faltings stable, sur les classes de **courbes elliptiques** sur ℚ̄ | la source retourne j = 0 (« complex multiplication by the ring of integers of Q(√−3) ») ; passage à X₃ : **C** (pas manquant : aucune hauteur de K3 n'est imprimée) | **non distinguée** : la seconde valeur imprimée est en j = 1, et j = 1728 ne figure pas parmi les quatre premiers minima imprimés | **ordre** sur les courbes elliptiques : j = 0 premier, unique ; le partenaire de X₄ n'est pas second | théorème | L pour les courbes ; C pour les K3 |
| 9 | Miroir de familles polarisées / points fixes de Fricke | Dolgachev, alg-geom/9502005, Thm (7.1) l. 1088–1095, Thm (7.3) l. 1367–1384, l. 1446–1448, Exemple (7.8) l. 1616–1681 (p. 28–29, fin vérifiée sur image) · `a913a0f3de990432…` ; Doran, math/9812162, l. 108–110, Thm 5.3 l. 866–869 · `2a3ce0656f6b36ea…` | points de H/Γ₀(n)+ où la polarisation M_n cesse d'être ample (Thm 7.3) ; pour n > 1 ce sont les points fixes de la classe de Fricke | dans la famille n = 1 : l'orbite de e^{2πi/3} porte Pic ≅ U ⊥ E₈ ⊥ E₈ ⊥ A₂ (L) ; c'est X₃ (C : complément orthogonal ; Vinberg §3.2 imprime le même réseau pour S(X₃)) ; ce n'est **pas** le point non ample | dans la famille n = 1 : l'orbite de i porte Pic ≅ U ⊥ E₈ ⊥ E₈ ⊥ ⟨−2⟩ ⊥ ⟨−2⟩ et c'est le point « non-ample » (L) ; c'est X₄ (C : complément orthogonal) | les deux sont les **deux points elliptiques d'une même famille** (n = 1) ; le critère « point non ample / Fricke » y retourne X₄ seul ; aucun ordre imprimé | théorème | L pour les réseaux de Picard ; C pour « = X₃ », « = X₄ » et pour l'usage comme sélecteur |
| 10 | Marécage : échelle des espèces, « desert point » | van de Heisteeg–Vafa–Wiesner–Wu, 2212.06841v1, résumé l. 27–29, §5.1 l. 711–725, 765–778 · `e2d6608d8071a69b…` ; van de Heisteeg–Vafa–Wiesner, 2303.13580v1, l. 899–948 · `358df08b32365c0f…` ; Long–Montero–Vafa–Valenzuela, 2112.11467v1, l. 276–294 · `ae5b8fe569be5506…` | maximum de l'échelle des espèces (minimum de F₁), ou maximum de l'écart de tension des cordes (p, q) ; sur le module d'un T² | silence sur K3 (« we suppress all dependence on the K3-moduli ») ; le point retourné est τ = e^{2πi/3} | silence sur K3 ; t = i est imprimé « a local maximum », non global | **ordre imprimé** entre les deux points du module de T² ; pas sur une K3 | définition proposée (conjectures du marécage) ; l'optimalité du réseau hexagonal est un théorème d'empilement | L pour la source ; C pour tout lien à X₃, X₄ |
| 11 | (ajouté) Automorphismes supplémentaires de T | Vinberg 1983, §1.5 p. 4, §2.1 p. 7, §3.1 p. 13 (même sha256 que ligne 2) ; Schütt, 0804.1558v3, l. 446–448 | le groupe U ⊂ O(T) des transformations qui multiplient la 2-forme par un nombre est plus grand que {±1} | imprimé : « U ≃ C₆ » | imprimé : « U ≃ C₄ » | appartenance (les deux) ; que ce soient les **seules** n'est pas imprimé dans les pages lues (C) | théorème | L pour les deux groupes ; C pour l'exclusivité |

## 2. Justification, principe par principe

### 1 — Mécanisme d'attracteur

Moore résout les équations d'attracteur pour IIB sur S×T² et lit la solution comme une condition sur le réseau de Néron–Severi :
« (4.4a) implies that the K3 surface has NS(S) = ⟨p, q⟩⊥ ⊂ H²(K3; ℤ) » (hep-th/9807087v3, l. 1405–1406), puis : « These conditions
define what we call attractive K3 surfaces. Attractive K3 surfaces are "maximally algebraic" and form a dense set in the moduli space
of algebraic K3's » (l. 1410–1411). Le corollaire 4.4.1 (l. 1581–1589) dit que la variété d'attracteur déterminée par (p, q) est
« S_{2Q_{p,q}} × E_{τ(p,q)} », où S est la surface de Shioda–Inose de la forme. La source établit donc une **application** charge →
surface, et le théorème 4.3.2 (l. 1510–1511) en fait une bijection avec les classes de formes : « There is a 1-1 correspondence between
attractive K3 surfaces and PSL(2,ℤ) equivalence classes of positive even binary quadratic forms. » Elle n'extrémise rien sur les
charges. Le seul endroit lu où le discriminant entre dans une quantité est l'aire : « A(γ)/4π = |Z∗|² = √(−D(γ)) » (éq. (3.8),
l. 1150–1152), et Moore en tire un décompte, pas un choix : « At large entropy the number of U-duality inequivalent black holes with
fixed area A grows like A » (l. 1267–1268). Les notes de 2004 parlent de « the role of the "attractor mechanism" of supergravity in
selecting certain arithmetic Calabi-Yau's as distinguished compactifications » (hep-th/0401049v4, l. 23–25) : ce qui est distingué est
la **classe** des variétés arithmétiques, et la conclusion est « The main open question … is whether the arithmetic of these varieties
has any important physical significance » (l. 2484–2486). Ni « D = −3 » ni « D = −4 » n'apparaissent dans les deux textes comme objets
d'une sélection ; les courbes j = 0 et j = 1728 n'y figurent que comme modèles de Weierstrass (hep-th/0401049v4, l. 1753–1755).
**Lecture (C) :** « l'attracteur choisit X₃ » demande une règle supplémentaire sur les charges (la plus petite aire, donc le plus petit
|D|) ; cette règle est celle du programme (AM-10), pas celle de Moore. Travaux postérieurs lus : Benjamin–Kachru–Ono–Rolen
(1807.00797v3 · `f0ed8773e8141e73…`) ne sélectionnent rien et citent D = −3, −4 dans la liste des discriminants de nombre de
classes un (l. 476–479) ; Candelas–de la Ossa–Elmi–van Straten (1912.06146v1) traitent des attracteurs de rang deux d'un threefold,
pas d'une K3.

### 2 — « The two most algebraic K3 surfaces » et Shioda–Inose

Vinberg, lu sur le scan GDZ (pas de couche texte), p. 1 : « Among algebraic K3 surfaces (over the field of complex numbers) two
surfaces, that we will denote by X₃ and X₄, are distinguished; their lattices of algebraic two-dimensional cycles have the maximum
possible dimension equal to 20 and the minimum possible moduli of discriminants equal to 3 and 4, respectively. » Il attribue à sa
référence [8] (Shioda–Inose 1977) le fait que « the surface X_m (m = 3, 4) is birationally isomorphic to (Y_m × Y_m)/Γ_m » avec
Y_m = ℂ/(ℤ + ℤω_m), et que « the groups of automorphisms of X₃ and X₄ are infinite ». §2.1 (p. 7) : « The surface X₄ is the unique K3
surface for which the lattice T of transcendental cycles is of the form T = [2 0; 0 2] [8] » ; §3.1 (p. 13) : « The surface X₃ is the
unique K3 surface for which the lattice T of transcendental cycles is of the form T = [2 1; 1 2] (see [8]) » ; §3.2 (p. 14) : « The
lattice S = S(X₃) is the unique even quadratic lattice of signature (1,19) with the discriminant −3. » Le principe est donc un
**théorème** qui retourne une **paire**. Le titre met les deux surfaces sur le même plan ; l'article ne classe pas l'une avant l'autre.
Shioda–Inose 1977 n'a pas été lu (chapitre de livre, pas de copie légale trouvée) ; de seconde main : « The map X ↦ T_X induces a
(1:1)-correspondence between isomorphism classes of singular K3 surfaces and isomorphism classes of positive definite even oriented
lattices of rank two » (Schütt, math/0612396v2, Thm 5, l. 137–141), et Shimada : « disc T_X = ac − b² is congruent to 0 or 3 mod 4 »
(1304.7427v6, l. 114–115 · `7782d00a4469f826…`), avec les deux premières lignes de son tableau attribuées à « Vinberg [39] »
(l. 1837–1838). Usage ultérieur du nom : Brandhorst–Zach écrivent au singulier « Vinberg's most algebraic K3 surface, the unique K3
surface of Picard rank 20 and discriminant 3 » (2311.11766v1, l. 16–17 · `4a734e547c44078a…`). Braun–Kimura–Watari notent
« X[1 1 1] (often denoted also by X3) » (1401.5908v1, l. 1332–1333) et « X[1 0 1] (also denoted by X4 in the mathematics
literature) » (l. 1536).

### 3 — Symétrie des modèles sigma K3

Le théorème de Gaberdiel–Hohenegger–Volpato classe les groupes G de symétries préservant l'algèbre N = (4,4) : quatre cas, dont
« (i) G = G′.G″ … » et trois cas exceptionnels (1106.4315v1, l. 144–155) ; il dit que ces groupes « are not, in general, subgroups of
M24 » (l. 1177–1178). Il ne nomme aucune surface et prédit seulement « the existence of a model with symmetry group ℤ₂⁸ ⋊ M₂₀, that
might correspond to a certain T⁴/ℤ₂ orbifold » (l. 1205–1206). GTVW identifient ce modèle : « the ℤ₂-orbifold of the D₄-torus theory
… This model therefore accounts for one of the largest maximal symmetry groups of K3 sigma models » (1309.4127v1, l. 27–33), et
précisent « one of the maximal groups of symmetries is ℤ₂⁸ : M₂₀, i.e. there is no bigger symmetry group that contains ℤ₂⁸ : M₂₀ »
(l. 1511–1512) : maximal pour l'inclusion, « one of the largest », pas « le plus grand ». Harvey–Moore : « It is a distinguished K3
because it has the maximal group 2⁸ : M₂₀ allowed by the results of [40] (GHV) » (2003.13700v1, l. 736–737), dans un texte qui pose
par ailleurs qu'il n'y a « no clear principle that would select one special point in this landscape as describing our universe »
(l. 108–109).

Quelle surface ? GTVW : le modèle « has a geometric interpretation on the tetrahedral Kummer surface » (l. 851–852). Taormina–Wendland
impriment son réseau transcendant : « the relevant quadratic form is ⟨I_i, I_j⟩ = 4δ_ij, in agreement with (3.3). In other words,
X_{D4} and the Kummer surface X₀ constructed from the square torus T₀ share the same complex structure » (1107.3834v5, l. 1967–1970),
(3.3) étant diag(4,4) (l. 1048–1051). Nahm–Wendland donnent le même diag(4,4) pour leur « D4-line » (hep-th/9912067v3, tableau p. 50).
**Le sélecteur de symétrie maximale, lu à la source, retourne donc une surface dont T a la forme diag(4,4) : ni X₃ ni X₄.**

Deux réserves imprimées. (a) Un point de l'espace des modèles sigma ne détermine pas une surface : « The ℤ₄ orbifold of T(ℤ⁴, 0)
admits a geometric interpretation on the Fermat quartic » (Nahm–Wendland, Thm 2.13, l. 1836–1838), dont la forme est diag(8,8)
(l. 1897–1898), alors que la « Z4 orbifold-line » du même tableau porte diag(2,2) ; Wendland l'écrit en chaîne, « Q_{X₀} = diag(8, 8)
→ diag(4, 4) → diag(2, 2) » (hep-th/0307066v2, éq. (14), l. 822–829 · `245f27fb63e7a9eb…`), et « X = T₀/ℤ₄ is an attractive
K3-surface, which by the result of [SI77] … has associated quadratic form Q_X = diag(2, 2) » (l. 510–512). La matrice de X₄ est donc
imprimée pour une interprétation géométrique du modèle de Gepner (2)⁴ ; ce modèle n'est pas celui de symétrie maximale. (b) Pour X₃,
rien n'est imprimé dans les textes lus. Gaberdiel–Volpato : le groupe contient 3^{1+4} : ℤ₂ « if and only if C is a ℤ₃-orbifold of a
torus model » (1206.5143v1, l. 682–683 · `44d263d3b6629f86…`), avec pour exemple « the torus ℝ⁴/(A₂ ⊕ A₂) » (l. 1239–1241).
**Lien de ma part (C) :** Vinberg imprime que X₃ est birationnelle à (Y₃×Y₃)/Γ₃ ; rapprocher cela d'un orbifold ℤ₃ de tore est
plausible mais n'est fait par aucune source lue, et le réseau transcendant d'un tel modèle n'est pas imprimé.

### 4 — Rationalité de la CFT et multiplication complexe

Gukov–Vafa proposent : « Sigma model on Calabi-Yau corresponding to the pair (M, W) is RCFT if and only if M and W admit complex
multiplication over the same number field » (hep-th/0203213v2, l. 1418–1419). C'est une conjecture ; pour K3 ils écrivent « RCFT's on
K3 may be dense » (l. 33) et, pour les threefolds, que les points CM « may end up being interesting points when the moduli of
Calabi-Yau manifolds get frozen by some mechanism » (l. 1488–1490). Aucune K3 n'est nommée ; « D = −4 » n'apparaît que dans la légende
d'une figure sur le tore T² (l. 1129–1130). Chen démontre le cas des variétés abéliennes : « complex multiplication on abelian
varieties is equivalent to the existence of a constant rational Kähler metric » (math/0512470v2, l. 7–8). Kidambi–Okada–Watari
raffinent l'énoncé et le démontrent pour T⁴ (« which we indeed prove to be true in the case the target space is T⁴ », 2408.00861v1,
l. 31–32) ; pour K3 il reste conditionnel : « The case M = K3: Condition 1 is already a non-trivial characterization of K3-target
SCFTs that are rational, if Conj. 1.2 is true » (l. 3163–3164). Moore relie la même condition à F-théorie : la condition hétérotique
de rationalité sur T² « corresponds to the K3 surface S being attractive » (hep-th/0401049v4, l. 2035–2038). **Verdict :** le principe
retourne un ensemble dense, dont X₃ et X₄ sont membres par instanciation (C) ; il ne donne aucun ordre et ne distingue aucun
discriminant.

### 5 — Corps de définition et groupe de classes

Schütt rappelle le théorème de finitude : « Fix n ∈ ℕ. Up to isomorphism, there is only a finite number of complex singular K3
surfaces which possess a model defined over a number field of degree at most n over ℚ » (math/0612396v2, Thm 9, attribué à Šafarevič,
l. 194–196). Son théorème 15 : les conjuguées galoisiennes parcourent le genre de T_X (l. 293–296), d'où, pour un modèle sur ℚ :
« the class group in this case is only 2-torsion. One easily finds 101 discriminants satisfying this condition » (l. 463–465). Le
critère plus fort (rang de Picard 20 engendré sur ℚ) donne une liste courte : « Let X be a K3 surface with Picard rank 20 over ℚ.
Then the transcendental lattice T(X) is primitive of class number one » (0804.1558v3, Thm 1, attribué à Elkies, l. 43–45), avec
réciproque (l. 54–56) et un tableau de 13 lignes dont les deux premières sont « −3 » et « −4 » (l. 649–650). Elkies–Schütt : « every
Hecke eigenform of weight 3 with rational eigenvalues is associated to a K3 surface over ℚ » sous ERH (0809.0830v4, l. 57–59), avec
la liste des 65 corps, dont la première ligne est « 1 : −3, −4, −7, −8, −11, −19, −43, −67, −163 » (l. 223). **Verdict :** X₃ et X₄
sont tous deux membres, par liste imprimée (L) ; le principe ne les ordonne pas. Schütt traite à part « the special cases
d_K = −3, −4 » à cause des unités (0804.1558v3, l. 447–448), ce qui rejoint la ligne 11.

### 6 — Points fixes modulaires (τ = i, τ = ω)

**6a, potentiels.** Gonzalo–Ibáñez–Uranga : « the points T = i and T = ρ = e^{2πi/3} are always extrema, since they are fixed points
under … finite order subgroups » (1812.06520v2, l. 874–877), et « By choosing different P all types of extrema can occur at T = i:
maximum, minimum or saddle point » (l. 944–945). Leedom–Righi–Westphal : « the fixed points are always extrema in the T-sector »
(2212.03876v2, l. 519), et « For (m, 0), T = ρ is a dS minimum if A(S, S̄) > 3. For (0, n), T = i can be a dS vacuum for a window of
A(S, S̄) values » (l. 780–781). Novichkov–Penedo–Petcov classent les minima globaux de leur potentiel (2.12) selon (m, n) : « (0, n)
is a single minimum at the symmetric point τ = i attained when m = 0, n ≠ 0 ; (m, 0) and (m, 0)* are a pair of degenerate minima …
located in the vicinity of the left cusp τ = ω » (2201.02020v2, l. 603–608). Le principe est un mécanisme avec modèle, mais le modèle
n'est pas unique et **le point retenu dépend de ses entiers**. Cvetič et al. 1991 n'a pas été lu ; de seconde main, GIU lui
attribuent la conjecture que « all extrema lie on the boundary of the fundamental region » (l. 879–880), que Leedom et al. disent
contredire (résumé, l. 27–29). Aucune de ces sources ne parle de K3 : le module est un module de Kähler d'orbifold hétérotique ou un
module de saveur.

**6b, décomptes.** DeWolfe et al. impriment, pour les vides W = 0 sur (T²)³ symétrique : « the number of vacua at τ = i … is
π²/1728 L² ≈ 0.00571 L², while the number of vacua at τ = exp(πi/3) (P = τ² − τ + 1) goes as π²/108 L² ≈ 0.09139 L² »
(hep-th/0411061v2, l. 2015–2017). Ishiguro–Kobayashi–Otsuka : « Z3 fixed point is statistically favored in the string landscape »
(2011.09154v1, l. 800–801). C'est un **ordre imprimé** entre les deux points, pour le module τ d'un tore dans un orientifold de T⁶ ;
c'est une mesure de comptage, et aucune des deux sources ne la transporte à une K3.

### 7 — Arithmétique des vides de flux sur K3×K3

Aspinwall–Kallosh : « A pair of attractive K3 surfaces S₁ and S₂ will correspond to a choice of integral G-flux if and only if
det(Q₁Q₂) is a perfect square » (hep-th/0506014v1, Thm 3, l. 312–313), puis « there are 13 possibilities up to SL(2,ℤ) equivalence
which we list in table 1 » (l. 375–376). Dans cette table (l. 380–411 ; relue sur l'image de la p. PDF 9), la matrice [2 1; 1 2] figure comme Q₂ dans plusieurs lignes
et la matrice [2 0; 0 2] dans d'autres ; les paires diagonales X₃×X₃ et X₄×X₄ n'y figurent pas (AK imposent ½G² = 24 exactement).
Braun–Kimura–Watari étendent à ½G² ≤ 24 : « Out of the 66 entries in Table 2, some pairs of K3 surfaces appear more than once …
For the pairs S₁ × S₂ = X[1 0 1] × X[1 0 1] and X[1 1 1] × X[1 1 1], all the possible values of γ ∈ ℂ … are shown in Figure 1 »
(1401.5908v1, l. 497–501), avec les contributions « 4, 8, 16 and 20 » et « 3, 9, 12 and 21 » (légende, l. 593–596, déjà citée dans le
paquet T1). Aucune des deux sources n'imprime de préférence pour une paire. Kanno–Watari donnent des conditions d'existence d'un flux
à W = 0 en termes du corps CM, pour des threefolds (1705.05110v2, résumé l. 25–29) et pour des orbifolds de K3×K3 (2012.01111v3,
résumé) ; ni X₃ ni X₄ n'y sont nommées (recherche par motif). **Verdict :** appartenance, pour les deux ; la condition porte sur une
paire et sur γ, et le choix du partenaire n'est fixé par rien (c'est le constat du paquet T1, piste 2).

### 8 — Hauteurs

La seule minimalité de hauteur trouvée porte sur les courbes elliptiques. Löbrich : « Theorem 1.1 (Deligne). The Faltings height for
elliptic curves is minimal precisely at elliptic curves with j-invariant 0 having everywhere good reduction » et « The minimal value
of the Faltings height arises from elliptic curves with complex multiplication by the ring of integers of Q(√−3) » (1505.00602v3,
l. 31–40). Burgos Gil–Menares–Rivera-Letelier : « The first minimum of h_F is h_F(0), and the second h_F(1) » (1609.00071v3, l. 119 ;
Thm 1, l. 120–125), et leur liste numérique des quatre premiers minima est en j = 0, j = 1, une racine primitive sixième et une
racine primitive dixième de l'unité (l. 169–176). **Le point j = 1728 n'y figure pas.** Leur corollaire ajoute : « if the degree of α
is at most 10, then α is an algebraic unit » pour toute valeur sous le minimum essentiel (l. 149–150). Le principe donne donc un
ordre, démontré, qui met la courbe de X₃ en tête et **ne met pas celle de X₄ en second**. Le passage à la surface est de ma part (C) :
aucune source lue n'imprime une hauteur de surface K3 ni n'énonce « plus petite hauteur » pour une K3 singulière ; Deligne (1985) et
Colmez (1993) n'ont pas été lus. Une recherche alphaXiv (« Faltings height », « K3 », « Colmez ») n'a rien retourné de tel.

### 9 — Symétrie miroir des familles polarisées, points de Fricke

Dolgachev : l'espace des modules miroir des K3 de degré 2n est « the modular curve X₀(n)+ = H/Γ₀(n)+, where Γ₀(n)+ is the Fricke
double extension of the modular group Γ₀(n) » (alg-geom/9502005, l. 102–104 ; Thm (7.1), l. 1088–1095). L'involution de Fricke y est
un **élément du groupe** qui uniformise la famille miroir ; la source ne l'appelle pas « involution miroir ». Le théorème (7.3)
(l. 1367–1384) décrit le lieu S où la polarisation n'est pas ample, et sa preuve identifie ces points aux points fixes des
involutions de la classe de Fricke pour n > 1 ; pour n = 1 : « If n = 1, Γ₀(1)+ = Γ, and there is only one orbit of such points »
(l. 1447). L'exemple (7.8) (n = 1) dit lesquels : la période s'étend en un isomorphisme « which sends the point 0 to the orbit of
e^{2πi/3} and 1 to the orbit of i. The first point is a period of the surface X(0, 0), the second point is a period of the surface
X(a, −1/2). The latter surface is non-ample M-polarized surface » (l. 1667–1670), et : « X(0, 0) ≅ X₀ has the Picard lattice of rank
20 isomorphic to U ⊥ E₈ ⊥ E₈ ⊥ A₂, and X(a, −1/2) has Picard lattice of rank 20 isomorphic to U ⊥ E₈ ⊥ E₈ ⊥ ⟨−2⟩ ⊥ ⟨−2⟩ »
(l. 1677–1681 ; vérifié sur l'image de la p. 29).

**Lecture (C), pas manquant nommé :** le complément orthogonal de ces deux réseaux dans le réseau K3 unimodulaire est de rang 2, et
l'unicité de Shioda–Inose identifie alors les deux surfaces à X₃ et X₄ ; Vinberg imprime d'ailleurs pour S(X₃) « the orthogonal sum
of the reflective lattice of type 2E₈ + A₂ and the lattice [0 1; 1 0] » (p. 14). Dolgachev ne fait pas cette identification en ces
termes. Conséquences pour le programme, toutes de tier C :
- **X₃ et X₄ sont les deux points elliptiques d'une seule et même famille**, la famille M₁ (module = la droite des j) ;
- dans cette famille, le critère « point de Fricke / point non ample » retourne X₄, c'est-à-dire le bras de contrôle ;
- dans les familles du programme (N = 7, N = 10), le relevé D3 dit que ni X₃ ni X₄ n'est un point de Fricke (`SELECTOR.md` §3, de
  seconde main, non relu ici) : les deux constats sont compatibles, ils portent sur des familles différentes.

Doran reprend Dolgachev (« the (coarse) moduli space for M_n-polarized K3 surfaces is uniformized by the group Γ₀(n)* obtained by
adding the Fricke involution », math/9812162, l. 108–110) et ne dit rien d'un point distingué.

### 10 — Énoncés de type marécage sur des points spéciaux

Trois textes lus, tous sur le module d'un tore. Long–Montero–Vafa–Valenzuela maximisent l'écart de tension des cordes (p, q) et
concluent : « the optimal point … corresponds to the hexagonal lattice with τ a third root of unity … it is interesting that it does
not correspond to the cusp at τ = i, as one might have naively expected » (2112.11467v1, l. 285–294). van de Heisteeg–Vafa–Wiesner–Wu
définissent le centre de l'espace des modules : « by minimizing F₁ we define the center of the moduli space (the "desert point") as a
point where the species scale is maximal » (2212.06841v1, l. 27–29) ; pour T², « which can be viewed as part of a CY 3-fold (for
instance K3 × T²) » (l. 712), F₁ « is minimized at the cusp of the fundamental domain τ = exp(2πi/3) » (l. 724–725). Pour
(K3×T²)/ℤ₂ : « The cusps t = (±1 + i√3)/2 are global maxima of Λ_s, while t = i is a local maximum » (2303.13580v1, l. 922), « while
we suppress all dependence on the K3-moduli » (l. 926). **Verdict :** un ordre imprimé entre les deux points, mais pour le module
(de Kähler ou de structure complexe) d'un T², pas pour une K3 ; aucune de ces sources ne mentionne un réseau transcendant. Le
transport vers X₃ (par le tore E_τ du corollaire 4.4.1 de Moore, ou par le partenaire de Shioda–Inose) est de ma part (C), et rien
n'est imprimé qui le fasse.

### 11 — (ajouté) Automorphismes supplémentaires du réseau transcendant

Vinberg définit U, sous-groupe de O(T) « consisting of transformations that multiply ω by a number. It is a finite cyclic group »
(§1.5, p. 4), et imprime « U ≃ C₄ » pour X₄ (§2.1, p. 7) et « U ≃ C₆ » pour X₃ (§3.1, p. 13). C'est la contrepartie, sur la surface,
des unités supplémentaires des corps de discriminant −3 et −4 que Schütt traite à part (0804.1558v3, l. 447–448). Ce principe
retourne la paire ; que ces deux surfaces soient les seules K3 singulières à U ≠ {±1} n'est pas imprimé dans les pages lues (C).

## 3. Synthèse (strictement à partir du tableau)

### (i) Qui retourne quoi, lu à la source

- **X₃ seule :** aucun principe ne retourne X₃ *en tant que surface K3* au tier L. Trois principes retournent le point τ = e^{2πi/3}
  ou j = 0 pour une **courbe elliptique ou un tore** : la hauteur de Faltings (ligne 8, théorème), le « desert point » (ligne 10,
  définition proposée), et, comme ordre de comptage, les vides de flux (ligne 6b). Le passage à X₃ est C dans les trois cas.
- **X₄ seule :** le critère « point non ample / point de Fricke » dans la famille n = 1 de Dolgachev (ligne 9 ; réseau de Picard L,
  identification C). Aucun principe ne la « choisit » en mots.
- **Les deux :** Vinberg (ligne 2, L, une paire) ; corps de définition (ligne 5, L, deux lignes d'une liste de 13) ; flux sur K3×K3
  (ligne 7, L, sans préférence) ; automorphismes de T (ligne 11, L) ; attracteur tel qu'il est écrit (ligne 1, bijection, C pour
  l'instanciation) ; rationalité/CM (ligne 4, ensemble dense, C) ; points elliptiques de la famille n = 1 (ligne 9) ; potentiels
  modulaires (ligne 6a : les deux points sont toujours des extrema).
- **Aucune des deux :** la symétrie maximale du modèle sigma (ligne 3) : la surface portée a la forme diag(4,4).

### (ii) Les affirmations de la revue externe : retrouvées ou non

| affirmation de la revue | retrouvée dans une source primaire ? |
|---|---|
| attracteur → X₃ | **En partie.** L'application charge → K3 singulière est dans Moore (Cor. 4.4.1). Que l'attracteur « choisisse » X₃ n'y est pas : il faut une règle de minimalité sur les charges, absente de la source. |
| symétrie du modèle sigma → orbifold du tore D₄ | **Oui** (GTVW, Harvey–Moore), avec deux précisions imprimées : « one of the largest maximal symmetry groups », et la surface portée a la forme diag(4,4). Que ℤ₂⁸:M₂₀ soit « le plus grand connu » et le nombre 245 760 n'ont pas été trouvés imprimés dans les pages lues. |
| corps de définition → liste finie | **Oui** (Schütt : classe 2-torsion, « 101 discriminants » ; finitude de Šafarevič de seconde main). X₃ et X₄ sont **tous deux** dans la liste : ce sélecteur ne les sépare pas. |
| filtration par « hauteur » → X₄ d'abord | **Non.** Aucune source ne définit cette filtration (hauteur du vecteur de la classe algébrique) ; c'est une construction de la revue. La hauteur publiée (Faltings) va dans l'autre sens pour les courbes : j = 0 d'abord, et j = 1728 n'est pas second. |
| « l'involution miroir » (point de Fricke, N = 1) → X₄ | **En partie.** Dolgachev, Ex. (7.8), imprime le réseau de Picard à l'orbite de i dans la famille n = 1, compatible avec X₄ (C). Mais « l'involution de Fricke est l'involution miroir, et c'est un théorème » n'est pas imprimé : chez Dolgachev, Fricke est un élément du groupe modulaire de la famille miroir. |
| point auto-dual de matière condensée (Γ₀(2), effet Hall) → X₄ | **Non.** Aucune source trouvée ne relie ce point à une période de K3 (une recherche alphaXiv, non exhaustive). La revue qualifie elle-même ce rapprochement de lecture. |
| « une Kummer n'a jamais T = A₂ ni ⟨2⟩⊕⟨2⟩ (Kummer double la forme) » | **Oui** : « T_{Km(A)} = T_A(2) » (Schütt, math/0612396v2, l. 168–170). |

### (iii) Y a-t-il un principe pour lequel X₃ contre X₄ n'est pas décidé d'avance par l'arithmétique ?

**Un seul, et sous réserve : la ligne 6a.** Pour un potentiel invariant modulaire, les deux points fixes sont toujours des extrema,
et lequel est le minimum dépend des entiers (m, n) et du polynôme P(j) : « By choosing different P all types of extrema can occur at
T = i ». Le résultat peut donc sortir dans un sens ou dans l'autre. Trois limites, toutes lues : (a) ce qui décide est un choix de
modèle, pas une observation ; (b) le module est celui d'un tore, et aucune source ne l'identifie à une période de K3 fixée par le
flux (c'est le « lien manquant » du paquet T1, piste 4) ; (c) aucune de ces sources ne compare les deux points à une donnée.

Partout ailleurs la comparaison est fixée avant toute physique : par les entiers 3 et 4 (lignes 1 avec AM-10, 2), par l'optimalité du
réseau hexagonal (lignes 8, 10), par une formule de comptage en fonction du discriminant (ligne 6b), ou bien il n'y a pas de
comparaison du tout (lignes 3, 4, 5, 7, 9, 11). La ligne 7 mérite une mention : quelle paire admet quel flux dépend de γ et du
partenaire, donc d'un choix libre et non de l'arithmétique d'une surface seule ; mais la source n'en tire aucun classement.

### Ce que cela change pour la présentation du sélecteur (lecture de ma part, C)

1. Le sélecteur d'enregistrement n'est pas « l'attracteur de Moore » mais « l'attracteur **plus** une règle de minimalité sur les
   charges ». La source mathématique de la minimalité est Vinberg, qui retourne une paire, pas une surface.
2. X₃ et X₄ ne sont pas deux candidats indépendants : ce sont les deux points elliptiques de la famille M₁ (Dolgachev), et le repli
   « Fricke », appliqué à cette famille, retourne le bras de contrôle.
3. Tout ce qui met ω avant i dans la littérature porte sur une courbe elliptique ou un tore, et s'y ramène au réseau hexagonal ; ce
   ne sont pas des confirmations indépendantes de AM-10.
4. Le sélecteur de symétrie, à lister à côté (AM-6), retourne un **modèle sigma**, pas une surface, et sa surface n'est ni X₃ ni X₄.
5. « X₄ second » ne tient que par l'ordre des discriminants : la hauteur de Faltings ne place pas j = 1728 en second.

## 4. Non lu / non vérifié

- **Non lus :** Shioda–Inose 1977 ; Šafarevič 1996 ; Deligne 1985 (Bourbaki 616) ; Colmez 1993 ; Cvetič–Font–Ibáñez–Lüst–Quevedo 1991
  (CDS refuse l'accès automatique ; INSPIRE n'a pas de fichier) ; Font–Ibáñez–Lüst–Quevedo 1990 ; Oguiso–Zhang 1996 (« most algebraic
  K3 surfaces and most extremal log Enriques surfaces », pas sur arXiv). Tout ce qui leur est attribué ici est de seconde main et
  marqué tel.
- **Téléchargés, non lus (recherche par motif seulement) :** Wendland 1503.08426v1 (le brief l'appelait « K3 en route to moonshine » ;
  le titre est « K3 en route From Geometry to Conformal Field Theory ») ; Brandhorst–Hashimoto 1910.05952v3 ; Shimada math/0611208v2 ;
  Volpato 1403.2410v2 ; Hosono–Lian–Oguiso–Yau hep-th/0211230v3 (résumé seulement) ; Okada–Watari 2212.13028v2 et
  Kidambi–Okada–Watari 2205.10299v2 (résumés et passages K3 seulement).
- **Lus en partie :** Vinberg (p. 1, 2, 4, 5, 6, 7, 13, 14, 21 sur 21 ; les §2.2–2.14 et §3.3–3.10 non lus) ; tous les articles de
  physique (résumé, théorèmes et passages cités ; jamais l'intégralité).
- **Vérifié sur image de page :** Vinberg (tout ce qui est cité), Dolgachev p. 29, Nahm–Wendland p. 50, Aspinwall–Kallosh
  Table 1 (p. PDF 9). **Tout le reste vient de la
  couche texte** ; la Table 2 de Braun–Kimura–Watari n'a pas été revérifiée sur image dans ce paquet (le MANIFEST du dépôt dit qu'elle
  l'a été le 2026-11-29).
- **Non fait :** aucune comparaison entre versions arXiv et versions publiées ; aucune recherche systématique des travaux qui citent
  Vinberg ; les recherches alphaXiv (deux requêtes) ne sont pas exhaustives ; le relevé D3 du dépôt et `SELECTED_K3_IDENTIFICATION.json`
  n'ont pas été rouverts.
- **Silences :** établis par recherche de motifs dans la couche texte, pas par lecture intégrale.
- **Identifications C non vérifiées par calcul** (aucun calcul n'était permis) : « Pic ≅ U ⊥ E₈ ⊥ E₈ ⊥ A₂ ⇒ X₃ » et
  « Pic ≅ U ⊥ E₈ ⊥ E₈ ⊥ ⟨−2⟩ ⊥ ⟨−2⟩ ⇒ X₄ » ; « orbifold ℤ₃ ↔ X₃ ».

## 5. Annexe — sha256 des PDF (écrits par script)

| source | sha256 (PDF) | emplacement |
|---|---|---|
| arXiv:hep-th/9807087v3 | `174138260dcc3e89bd2ad6265bde7529c66f3580902512090460783ec17f6481` | T1/papers/hep-th_9807087v3 |
| arXiv:hep-th/0401049v4 | `ffe89f647217f7961fbb55163425c1c3df8d9524d4116ddbd3e86068c878c717` | T1/papers/hep-th_0401049v4 |
| GDZ:PPN235181684_0265/LOG_0007 | `db7e28b827008b06b65e0ee9d77233beb813bbed1c186947799de9944c356c13` | R1/papers/vinberg_1983_mathann265 |
| arXiv:math/0612396v2 | `ed422971b56d28532c6e7de4ea8487b33d220e612498fb90a4045023a4047da1` | R1/papers/math_0612396v2 |
| arXiv:1106.4315v1 | `b5168ebb07517de740890f1c2965575aaa12f6d5e8ad703149f4e1f09050fb7c` | R1/papers/1106.4315v1 |
| arXiv:1309.4127v1 | `5688175d8cf879f5a00b7be095d8fb7e80dae4ad67087203dbaaa8797ab9d648` | R1/papers/1309.4127v1 |
| arXiv:2003.13700v1 | `46ac6c9236050e7bb35ba452201ec61458bebdc441631da7dc0cb6aa0bfecbd8` | R1/papers/2003.13700v1 |
| arXiv:1107.3834v5 | `c4d9fa4f357dc26ee49fead6068f7c60def5599744b3e396fdad59e98900c44b` | R1/papers/1107.3834v5 |
| arXiv:hep-th/9912067v3 | `d7317fce9cfabadd77da416c6b398b24fc693a7c926c0bba0ee534e000d7a9c7` | R1/papers/hep-th_9912067v3 |
| arXiv:hep-th/0203213v2 | `d39dc80aabd1b12fdfa9f1df0bca9d93637c33617acdb198e4eee6728b72d090` | T1/papers/hep-th_0203213v2 |
| arXiv:math/0512470v2 | `cbd1058c5196129cccdd647c263e7d5af5ae44c620449538cb8990be3fb878a5` | R1/papers/math_0512470v2 |
| arXiv:2408.00861v1 | `c5cb0263c90ec12ee907d1d119b215713716d9921fc25ce414cb2367828623e8` | R1/papers/2408.00861v1 |
| arXiv:0804.1558v3 | `e77f7cd8c9e9f4d4106ca9caefb27e80717de2e9abb4b4f43394e49f141b2295` | R1/papers/0804.1558v3 |
| arXiv:0809.0830v4 | `725fafa24dfc1210afbe80276bbd8adcdd633ef8915a4d77a53ab0b3dbd7f329` | R1/papers/0809.0830v4 |
| arXiv:1812.06520v2 | `720e7a7052d66fc07a0f17588cb6d8621f6fda0adb38ecf3e1d0ad9467683bdd` | T1/papers/1812.06520v2 |
| arXiv:2212.03876v2 | `7d193ff259aad81072fd103489a0c20206a12efc2524001a744e996bab20a8a5` | T1/papers/2212.03876v2 |
| arXiv:2201.02020v2 | `f4f8a22f57619162a3713ea7e0dfd71dbbbae7d2c4c38268bbe06e8777eb19bc` | T1/papers/2201.02020v2 |
| arXiv:hep-th/0411061v2 | `d83d403d315b4516221087ed4ac36a2017c76032b9ce7221c6b6689faca1a591` | T1/papers/hep-th_0411061v2 |
| arXiv:2011.09154v1 | `64ffce883620e517f2beff81d35cb5469ec0349e3dd545622d19bf1decf373a7` | T1/papers/2011.09154v1 |
| arXiv:hep-th/0506014v1 | `b10e40cb107e68b536f22877d9de1350ac39b2524c7c8941552e215698d93a22` | T1/papers/hep-th_0506014v1 |
| arXiv:1401.5908v1 | `9f4971069fb5a7b300092a526acf4157efd860ba0104ef21de80d9c53bd45bb0` | T1/papers/1401.5908v1 |
| arXiv:1505.00602v3 | `01b968d31f6dec4bfd7351746935ab8e4aacd3e244783912ef71229b9e9fc1cb` | R1/papers/1505.00602v3 |
| arXiv:1609.00071v3 | `10629ba4025658a38ef3feb1e908ed51a9729d3b8817f79ae104d1ba737a1f52` | R1/papers/1609.00071v3 |
| repo:dolgachev | `a913a0f3de9904320129a1273e77006cc98d1a9c298800d8560a82a21b777b50` | dépôt docs/literature/dolgachev_1996_mirror_lattice_polarized_k3.pdf (alg-geom/9502005) |
| repo:doran | `2a3ce0656f6b36ea78aafbbb77472e74d51c86952dda1b767780e24cefbaac44` | dépôt docs/literature/doran_1998_picard_fuchs_uniformization.pdf (math/9812162) |
| arXiv:2212.06841v1 | `e2d6608d8071a69b19c57121accc9aafcd940212a55073398d683ec228ea68d5` | R1/papers/2212.06841v1 |
| arXiv:2303.13580v1 | `358df08b32365c0f26a297e29d9aec98822c2bf758f759d844193fb18aa4decd` | R1/papers/2303.13580v1 |
| arXiv:2112.11467v1 | `ae5b8fe569be5506bc88c6a5b2335f841db61d777c5c912191e3c898b47199dd` | R1/papers/2112.11467v1 |
| arXiv:1807.00797v3 | `f0ed8773e8141e73db518e31adefdf408b78dedd4e7b1b1c5060720c5efce12d` | R1/papers/1807.00797v3 |
| arXiv:1304.7427v6 | `7782d00a4469f8260b84e49a39cab7f162139b060c3f6c5190334d92f17f40c3` | R1/papers/1304.7427v6 |
| arXiv:2311.11766v1 | `4a734e547c44078acd6acb98581b93c26f57c0173f6ed1c513d504061098b6f2` | R1/papers/2311.11766v1 |
| arXiv:hep-th/0307066v2 | `245f27fb63e7a9ebbd8729e5950ab3e914c0d0cb94473d865e0d61c67fc62a03` | R1/papers/hep-th_0307066v2 |
| arXiv:1206.5143v1 | `44d263d3b6629f86947fab0fea23e65935dd75d28448543e96eacc478f5518ca` | R1/papers/1206.5143v1 |
| arXiv:1912.06146v1 | `1c26504d856d67ecc0f8e116b3cdf926ec4eabb82a4bfbe4306f72aa63499fe4` | T1/papers/1912.06146v1 |
| arXiv:1705.05110v2 | `b9b029ae84a527151ac540472c8fb427f8637e1ad15a79cae572af51e0177cc8` | T1/papers/1705.05110v2 |
| arXiv:2012.01111v3 | `5bcbdbe174e8c702fe81efb0d54da9d8a6abd5c0a4004dc4ead6e9ee289973a6` | T1/papers/2012.01111v3 |
| arXiv:2404.12422v2 | `afef62de69d6a51f811c590df3f049206a58a8c65355f84e7c15b03153c1bc9f` | T1/papers/2404.12422v2 |
| arXiv:1503.08426v1 | `4dfe2338ac3e6ea163a1ab9f48e7fa00370abf9414ab324362c861e6671f088a` | R1/papers/1503.08426v1 |
| arXiv:1910.05952v3 | `4edd12e18c9ee11b49a28f6f8a985ce70d1c3934a33854aa380abf471c72bde4` | R1/papers/1910.05952v3 |
| arXiv:math/0611208v2 | `2bd07d7b6f8d8bc1bb3dd9b93cffc74caa0ddd060696565ef02ff08786db232e` | R1/papers/math_0611208v2 |
| arXiv:1403.2410v2 | `5c9c546cb0a60b7f947ca8fe12f44a2947921e41560b855c299ab8d93af39747` | R1/papers/1403.2410v2 |
| arXiv:hep-th/0211230v3 | `43cac34daa67109270795ed473dfd43d2b3cfd6e8cc7ba7669020c8509969564` | R1/papers/hep-th_0211230v3 |
| arXiv:2212.13028v2 | `79ac617633090e45fc2b2e41278ad8ce4d0d75051b7d03b462dc3494b2176978` | R1/papers/2212.13028v2 |
| arXiv:2205.10299v2 | `3416bcb0daedc1b9885774db7dc15a10d2121cdceb8df4479e243700141bbcfc` | R1/papers/2205.10299v2 |

Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: citations relues dans les `paper.txt` aux lignes indiquées (contrôle automatique de présence de 70 extraits, script `r1_scripts/check_quotes.py`) ; Vinberg, Dolgachev p. 29, Nahm–Wendland p. 50 et Aspinwall–Kallosh Table 1 relus sur images ; sha256 écrits par script | Reviewed-by: T0 N
