# Sélection K3 : proposition v2, après revue de littérature

> **REMPLACÉE le 2026-12-08 par `briefs/STREAM2_SELECTOR_PROPOSAL_V3_2026_12_08.md`. Ne rien coller depuis ce fichier.**
> Deux relectures adverses (`briefs/STREAM2_SELECTOR_REDTEAM_A_2026_12_08.md`, `…_REDTEAM_B_2026_12_08.md`) y ont trouvé
> cinq défauts bloquants : le bloc du §2 redéfinit le sélecteur AM-10 et supprime « not corroboration » ; le bloc du §3
> contredit le niveau 2 décidé le 2026-12-07 ; « 71 papers » au §5 est un nombre tapé et faux ; dans le protocole P-ID
> du §4, le contrôle d'aveuglement échouerait là où il doit réussir et un contrôle négatif ne peut pas échouer.
> Ce fichier est conservé tel quel comme trace.

**Date :** 2026-12-08 · **Pour :** T0 (Xavier) · **Statut :** proposition. Elle ne modifie ni `SELECTOR.md`, ni C6, ni le
ledger. Rien n'est calculé ni lancé.
**Demande :** « continue sur la selection K3 avec litterature review et fait des boucles pour ameliore la proposition »
(Xavier, 2026-12-08).
**Remplace :** `briefs/STREAM2_SELECTOR_LOOP_PROPOSAL_2026_12_07.md` (v1) pour tout ce qui suit ; D45′ reste en vigueur.
**S'appuie sur trois lectures du jour**, chacune avec ses citations aux lignes et sa liste « non lu » :
- R1, paysage des sélecteurs : `briefs/STREAM2_SELECTOR_R1_LANDSCAPE_2026_12_08.md` ;
- R2, contrôle d'identification arithmétique : `briefs/STREAM2_SELECTOR_R2_ARITHMETIC_IDENTIFICATION_2026_12_08.md` ;
- R3, lacunes de T1 et autres juges : `briefs/STREAM2_SELECTOR_R3_T1_GAPS_AND_JUDGES_2026_12_08.md`.

Le commentaire est en français ; les textes à coller sont en anglais, comme `SELECTOR.md`.

---

## 1. Ce que la revue de littérature change

| # | constat | source | conséquence pour la proposition |
|---|---|---|---|
| 1 | **Aucun principe publié ne retourne X₃ seule, en tant que surface K3.** L'attracteur de Moore est une application charge → surface, bijective avec les classes de formes ; il n'extrémise rien sur les charges. La minimalité du discriminant est imprimée chez Vinberg, qui retourne **la paire** {X₃, X₄} | R1 §2.1, §2.2, §3 (i) | le sélecteur d'enregistrement est « l'application d'attracteur **plus** une règle de minimalité propre au programme (AM-10) ». Il faut l'écrire ainsi (§2) |
| 2 | Tout ce qui place ω avant i dans la littérature lue porte sur une **courbe elliptique ou un tore** (hauteur de Faltings, échelle des espèces, décompte de vides sur des tores), pas sur une K3 | R1 §3, points 3 et 5 | ces résultats ne sont pas des confirmations indépendantes de AM-10 ; à déclarer comme « vus avant le protocole » |
| 3 | Le sélecteur « symétrie maximale du modèle sigma » retourne un modèle sigma dont la surface a la forme diag(4,4) : **ni X₃ ni X₄** | R1 §2.3 | à lister à côté du sélecteur (AM-6) |
| 4 | Sous chaque principe lu, la comparaison X₃ contre X₄ est **fixée d'avance par l'arithmétique**, sauf pour les potentiels invariants modulaires, où elle dépend d'un choix de modèle sur un module de tore sans lien imprimé avec T(X) | R1 §3 (iii) | un « contrôle apparié » ne peut pas tester le sélecteur. Il faut dire à quoi sert le bras X₄ (§3) |
| 5 | Le verdict de T1 tient, dans une forme plus ferme : aucune source lue n'imprime une quantité de cosmologie tardive en fonction de T(X). Aucune quantité imprimée ne réunit les trois conditions : dépendre de l'arithmétique de T, ne pas être un invariant discret fixé d'avance, avoir une prise observationnelle | R3 §A3, §B2 | le niveau 2 reste « inconclusive », sans route connue. Je propose d'en faire un **crible d'admission** explicite (§5) |
| 6 | Un contrôle **d'identification** tournant à l'identique sur les deux bras est soutenu par les sources : des modèles explicites sur ℚ de X₃ et de X₄ sont imprimés dans une même famille, et le comptage de points teste « multiplication complexe par le bon corps, bonne classe de torsion » | R2 §1.2, §2, §3 | c'est le premier contenu réel de « same protocol » (AM-10). Je propose d'en faire un paquet de travail (§4) |
| 7 | Ce contrôle ne peut **pas** séparer D = −3 de −12 ou −27, ni −4 de −16 ou −64 | R2 §2.4 (Schütt, Observation 18) | il identifie le modèle, pas le réseau, et encore moins le sélecteur. Un « contrôle d'aveuglement » l'enregistre par le calcul |

**Trois corrections à ce qui a été écrit hier**, à porter en bande (§7) :
- T1, piste 3 : l'énoncé « valeurs propres de masse dans ℚ̄ » de Kanno–Watari est vide quand les deux K3 sont attractives
  (2012.01111v3, l. 1887–1890, relu par le coordinateur). Il ne s'applique donc pas aux candidats.
- T1, « chaîne la plus proche » : après lecture de Berglund–Mayr (hep-th/0504058v2), la chaîne la plus proche passe par
  un préfacteur d'instanton, et elle se rompt à trois maillons (R3 §A3, maillons 5, 6 et 9).
- `SELECTOR.md` §1 dit « Attractor selector: minimise the discriminant of the charge form ». La minimisation n'est pas
  dans Moore.

## 2. Le sélecteur, dit exactement (texte à coller, `SELECTOR.md` §1)

```markdown
**Selector of record (AM-10).** Two ingredients, of different standing:
1. *The attractor map* (Moore, hep-th/9807087v3, Cor. 4.4.1 and Thm 4.3.2; Tier L): a charge (p, q) with a positive
   definite form determines an attractive K3 surface, and attractive K3 surfaces correspond one-to-one to classes of
   positive even binary forms. The map extremises nothing over charges and selects no surface.
2. *A minimality rule, which is this program's own* (AM-10, T0's decision D44′): among the candidates of the Tier-A
   register, take the one of minimal |disc T|. It selects X₃. The mathematical statement of minimality in the literature
   is Vinberg's (Math. Ann. 265, 1983, p. 1): X₃ and X₄ are the K3 surfaces of maximal Picard number with the minimum
   discriminants 3 and 4. It names the pair, not one surface.

So "the attractor selects X₃" is shorthand for "the attractor map, with the program's minimality rule". The physical
reading of either ingredient is Tier C.

**Listed beside it (AM-6), each read at its primary source** (`briefs/STREAM2_SELECTOR_R1_LANDSCAPE_2026_12_08.md`):
- maximal symmetry of the K3 sigma model: returns a sigma model whose surface has transcendental form diag(4,4);
  neither X₃ nor X₄;
- field of definition over ℚ: a finite list that contains both X₃ and X₄; it does not separate them;
- rationality of the worldsheet theory (complex multiplication): a dense set that contains both;
- flux on K3 × K3: both occur; no source prints a preference;
- minimal Faltings height, the "desert point" of the species scale, counts of flux vacua on tori: these single out
  j = 0 (τ = e^{2πi/3}) for an elliptic curve or a torus. The step from that curve to X₃ is Tier C, and all of them
  come down to the hexagonal lattice: they are not independent support for the minimality rule;
- modular-invariant potentials: τ = i and τ = e^{2πi/3} are both always extrema; which one is a minimum depends on the
  model. No source links that modulus to T(X).
```

## 3. À quoi sert le bras X₄ (ce que « contrôle apparié » peut vouloir dire)

La v1 gardait l'idée qu'un jour X₃ pourrait « échouer face à X₄ ». Les lectures montrent que, dans tout ce qui est
publié, l'ordre entre les deux est une lecture des entiers 3 et 4. Je propose de dire franchement ce que le bras X₄ fait
et ne fait pas.

```markdown
**What the control arm is for.** X₄ does not test whether the minimality rule is right: under every published principle
read so far the comparison of X₃ and X₄ is fixed in advance by arithmetic (R1 §3 (iii)). X₄ is a *calibration arm*:
1. every computation the program runs on X₃ is run on X₄ with the same code and the same inputs format;
2. any property the program reports as special to X₃ is reported with its value on X₄ in the same sentence, and is
   marked "shared", "differs as a reading of the discriminant", or "differs otherwise";
3. a result obtained on X₃ whose X₄ counterpart was not computed is reported as UNPAIRED.
A property marked "differs otherwise" would be the first datum not decided by the integers 3 and 4. None is known today.
```

**Pourquoi c'est une amélioration.** Cela donne au bras X₄ une fonction vérifiable par un checker (tout résultat sur X₃
a son jumeau, ou porte l'étiquette UNPAIRED), au lieu d'une fonction de test qu'il ne peut pas remplir. Le dossier F1
d'hier en est la première instance : il y a déjà trois lignes « sans équivalent ».

## 4. Paquet de travail proposé : le contrôle d'identification P-ID

Conception complète : R2 §3 (tier C, rien d'exécuté). Résumé de ce que je propose d'en retenir.

- **Question posée, par bras :** l'équation explicite retenue est-elle un modèle sur ℚ d'une K3 singulière à
  multiplication complexe par le bon corps (ℚ(√−3) pour X₃, ℚ(i) pour X₄), dans une classe de torsion admise ?
- **Entrées :** les deux modèles de Shioda, tirés de la même famille par deux valeurs de paramètres (source déjà épinglée
  au dépôt, relue par le coordinateur aux l. 936–951) ; un second modèle par bras (Takatsu, épinglé) ; les équations sont
  lues par le checker dans les fichiers épinglés, jamais tapées.
- **Calcul :** des comptages de points sur 𝔽_p, en entiers exacts, sur une liste de premiers fixée d'avance et identique
  pour les deux bras. Aucun type de fibre n'est utilisé.
- **Règles fixées d'avance :** trace nulle aux premiers inertes ; valeurs permises aux premiers décomposés ; une seule
  torsion, fixée sur un jeu de calibrage puis vérifiée sur le reste ; accord entre deux modèles.
- **Contrôles :**
  - positif : un modèle de discriminant 3 dont une source imprime onze traces (Schütt, math/0605560v3) ;
  - négatifs : le croisement des bras (chaque modèle soumis aux règles de l'autre doit échouer), un modèle faussé, un
    voisin non CM de la même famille ;
  - **aveuglement** : une surface de même corps CM et de discriminant plus grand doit **réussir**. Le protocole
    enregistre ainsi, par le calcul, qu'il ne prouve pas T = A₂.
- **Verdict par bras :** réussi, échoué, ou non concluant si un contrôle ne se comporte pas comme annoncé.
- **Ce qu'un échec entraîne :** le retrait en bande de la ligne « modèle explicite » du bras. Il n'active pas le repli,
  ne dit rien du sélecteur et ne touche pas l'identification par le réseau (tier B).

**Limites à écrire dans le pré-enregistrement, avant tout calcul :**
1. **Asymétrie de la littérature.** Aucune source lue n'imprime de traces pour un modèle de X₄ ; le contrôle positif du
   côté ℚ(i) passe par la quartique de Fermat, qui n'est pas X₄.
2. **Asymétrie du dossier (écart G2 de R2).** Rien ne relie cooper_s10 en z = ∞ à une équation. Du côté X₄, le contrôle
   identifierait « la K3 de la littérature de réseau ⟨2⟩⊕⟨2⟩ », pas un membre de la famille du programme. Du côté X₃, le
   pont entre le modèle du certificat et le modèle de Shioda repose sur une lecture (écart G1).
3. **Le voisin non CM échoue pour une raison de structure**, pas par finesse du test : c'est un contrôle négatif réel
   mais faible (R2 §2.4).
4. **Affirmation de conception non vérifiée** : que le comptage sur le modèle de Weierstrass donne la trace sur la partie
   transcendante. Elle est validée ou réfutée par le contrôle positif, avant tout usage.

**Ce que P-ID apporte, et rien de plus :** le premier calcul qui tourne à l'identique sur les deux bras et qui peut
échouer sur chacun. C'est un contrôle de la chaîne « surface nommée → équation », pas un test de sélection.

## 5. Le niveau 2, réécrit comme un crible d'admission

Le niveau 2 de D45′ dit : « évaluable seulement si T0 admet une couche de traduction où l'arithmétique de T entre ». Deux
lectures n'en ont trouvé aucune. Je propose d'ajouter, devant les conditions 1 à 5 existantes, le crible que toute
hypothèse candidate doit passer avant même d'être soumise à T0 (texte à coller) :

```markdown
**Admission screen for a hypothesis set of Layer T (before it is put to T0).** A candidate hypothesis is screened on
four questions, each answered from a pinned source by file and lines:
(a) does the source print a dependence of the quantity on the discriminant, the CM field or the class of T(X)?
(b) is the quantity something other than a discrete invariant fixed in advance by that arithmetic?
(c) does a registered judge read it (an observational or experimental handle exists)?
(d) is the field that carries the dependence fixed by the candidate's own data, and not rolled or set by hand?
A hypothesis that fails any of (a)–(d) is not submitted. State on 2026-12-08, after two reading packages (71 papers
fetched, read in targeted passages, arXiv and INSPIRE only): no printed quantity passes (a), (b) and (c) together
(`briefs/STREAM2_SELECTOR_R3_T1_GAPS_AND_JUDGES_2026_12_08.md` §B2). Level 2 is "inconclusive", and no route to
evaluating it is known. This is a statement about what was read, not a proof of absence.
```

**Liste de veille** (où regarder si une lecture future reprend ; aucune de ces pistes ne passe le crible aujourd'hui) :
- le préfacteur d'instanton de Berglund–Mayr sur K3×K3 : il manque le lien entre le module de 7-brane et T(X), son
  évaluation en un point CM, et un vide stable (R3 §A3) ;
- les threefolds rigides à multiplication complexe de Cecotti–Vafa (1808.03483v1) : une quantité continue avec une prise
  de principe, mais pour un univers N = 2 hypothétique et sans K3 (R3 §B1, ligne 12) ;
- les potentiels invariants modulaires : le seul endroit où i contre ω peut sortir dans les deux sens, mais sur un module
  de tore sans lien imprimé avec T(X) (R1 §3 (iii)).

## 6. Un point sur le repli, à connaître (lecture, tier C)

R1 lit chez Dolgachev (alg-geom/9502005, Exemple 7.8) que la famille de niveau 1 a deux points elliptiques, aux orbites
de i et de e^{2πi/3}, et que le réseau imprimé au premier est compatible avec X₄. **Cette identification n'a pas été
calculée.** Si elle tient, X₃ et X₄ sont les deux points spéciaux d'une même famille, et un sélecteur « point de Fricke »
appliqué à cette famille retourne le bras de contrôle. Le repli de `SELECTOR.md` porte sur les familles de niveau 7 et
10 et n'est pas touché. Je ne propose aucun changement ; je propose seulement un checker exact qui confirme ou infirme
l'identification (§8, décision 5), parce qu'elle dirait que « attracteur contre symétrique » et « X₃ contre X₄ »
sont la même opposition au niveau 1.

## 7. Corrections en bande déjà faites sur cette branche

- `briefs/STREAM2_K3_SEL_T1_READING_2026_12_07.md` : note datée en tête, qui renvoie à R3 pour les trois points
  corrigés (piste 3 inapplicable aux candidats ; chaîne la plus proche remplacée ; référence [26] identifiée).

Aucune autre modification : `SELECTOR.md` n'est changé que si tu le décides (§8).

## 8. Décisions demandées

| # | décision | ma recommandation |
|---|---|---|
| 1 | Remplacer le premier paragraphe de `SELECTOR.md` §1 par le texte du §2 (sélecteur = application d'attracteur + règle de minimalité du programme ; liste AM-6 sourcée) | **oui** : c'est une correction d'attribution, pas un changement de sélecteur |
| 2 | Ajouter à `SELECTOR.md` §2 le texte « What the control arm is for » (§3) | **oui** |
| 3 | Ouvrir le paquet P-ID : pré-enregistrement sous tag, puis checker avec ses contrôles, sur les modèles de la littérature | **oui**, en acceptant d'avance les limites 1 à 4 du §4 |
| 4 | Ajouter le crible d'admission au niveau 2 (§5) | **oui** |
| 5 | Écrire le checker qui confirme ou infirme l'identification des deux réseaux de Dolgachev (niveau 1) avec X₃ et X₄ | **oui** : calcul de réseaux exact, sans physique |
| 6 | Les sources nomment des types de fibres de Kodaira pour X₃ et X₄ en tant que surfaces de la littérature. Peut-on les recopier dans un document du programme, alors que X₃ est identifiée à un lieu de cooper_s7 (ledger 3 et 10) ? | **non** : continuer à les omettre. P-ID n'en a pas besoin |

## 9. Ce que cette proposition ne fait pas

- Elle ne change pas le sélecteur, ne propose aucun score et n'ordonne rien (D31′).
- Elle n'attache aucune observable à X₃ ni à X₄ (ledger 4 ; F5b).
- Elle ne dit pas que la littérature exclut un lien entre l'arithmétique de T et la cosmologie : elle dit que deux
  lectures ciblées, limitées à arXiv et INSPIRE, n'en ont pas trouvé d'imprimé.
- Elle ne fait pas de P-ID un test du sélecteur : c'est un contrôle d'identification de modèles.

---
*Generated-by: Claude (Fable 5.2), 2026-12-08 | Verified-by: par le coordinateur, relus à la source : Moore Thm 4.3.2 et
Cor. 4.4.1 (hep-th/9807087v3, l. 1510–1511, 1581–1589) ; Kanno–Watari 2012.01111v3 l. 1887–1890 ; Berglund–Mayr
hep-th/0504058v2 l. 1886–1888, 1945–1948 ; Hernández-Segura et al. 2611.23381v1 l. 1249–1252 ; Shioda MPIM 2007-137
l. 936–951 ; Schütt 0804.1558v3 l. 523–527. Tout le reste est repris des rapports R1–R3, dont les citations ont été
contrôlées par script par leurs auteurs, pas par le coordinateur. Producteur = vérificateur ; pas de relecture tierce |
Reviewed-by: T0 N*
