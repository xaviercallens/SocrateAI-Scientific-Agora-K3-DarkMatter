# Sélection K3 : proposition v3, après revue de littérature et relecture adverse

**Date :** 2026-12-08 · **Pour :** T0 (Xavier) · **Statut :** proposition. Elle ne modifie ni `SELECTOR.md`, ni
`K3_CRITERIA.md`, ni le ledger. Aucun calcul sur un candidat n'a été lancé.
**Demande :** « continue sur la selection K3 avec litterature review et fait des boucles pour ameliore la proposition »
(Xavier, 2026-12-08).
**Remplace :** la v2 du même jour (`briefs/STREAM2_SELECTOR_PROPOSAL_V2_2026_12_08.md`, conservée avec un bandeau). La v1
(`briefs/STREAM2_SELECTOR_LOOP_PROPOSAL_2026_12_07.md`) et la décision D45′ restent en vigueur.

**Comment elle a été produite (quatre boucles) :**

| boucle | quoi | fichier |
|---|---|---|
| 1, lecture | paysage des sélecteurs publiés (R1) ; contrôle d'identification arithmétique (R2) ; lacunes de T1 et autres juges (R3) | `briefs/STREAM2_SELECTOR_R{1,2,3}_*_2026_12_08.md` |
| 2, écriture | proposition v2 | `briefs/STREAM2_SELECTOR_PROPOSAL_V2_2026_12_08.md` |
| 3, attaque | deux relecteurs indépendants chargés de réfuter la v2 : fidélité aux sources et au ledger (A) ; solidité des protocoles (B) | `briefs/STREAM2_SELECTOR_REDTEAM_{A,B}_2026_12_08.md` |
| 4, lecture ciblée | la piste que le relecteur A a signalée comme non lue : symétrie maximale, orbifold ℤ₃, « most algebraic » (R4) | `briefs/STREAM2_SELECTOR_R4_SYMMETRY_AND_MOST_ALGEBRAIC_2026_12_08.md` |

Le commentaire est en français ; les textes à coller sont en anglais, comme `SELECTOR.md`.

---

## 1. Le résultat, en cinq points

1. **La règle de sélection est celle du programme.** Moore imprime une application (charge → surface) et une formule
   d'aire ; aucune extrémisation sur les charges n'y a été trouvée (recherche plein texte, article non lu en entier).
   Le pas « prendre la charge de plus petit discriminant » est celui de LeanMaster (`smallest_black_hole`) et de AM-10.
2. **Dans ce qui a été lu, l'ordre entre X₃ et X₄ est l'ordre des entiers 3 et 4**, ou bien il n'y a pas de
   comparaison, ou bien elle dépend d'un choix libre (R1 §3 (iii)). Des théorèmes de caractérisation retournent X₃
   seule ; chacun a un jumeau imprimé qui retourne X₄ seule (R4, §2.2).
3. **Aucune quantité imprimée, dans ce qui a été lu, ne réunit les trois conditions : dépendre de l'arithmétique de
   T, ne pas être un invariant discret fixé d'avance, avoir une prise observationnelle** (R3 §B2). Le cas le plus
   proche, avec deux conditions sur trois, est l'algèbre de jauge des 7-branes (discrète). Le niveau 2 du critère d'échec reste « inconclusive » ; aucune route n'a été trouvée.
4. **Le contrôle d'identification par comptage de points (P-ID), que la v2 recommandait, ne tient pas comme test.** Tel
   que conçu, son verdict était forcé : « inconclusive ». Réparé, sa réussite serait forcée par théorème pour une
   équation correctement recopiée. Plusieurs de ses règles ne peuvent pas échouer, et deux de ses contrôles étaient
   faux (relecteur B).
5. **Ce qui reste proposable est modeste :** trois notes datées dans `SELECTOR.md` et une règle d'appariement décidable
   par script sur les champs déclarés. Rien ici ne rend le sélecteur testable.

## 2. Ce que les lectures établissent

### 2.1 Sélecteurs publiés (R1, corrigé par le relecteur A)

| principe | ce que la source retourne | statut |
|---|---|---|
| application d'attracteur (Moore, hep-th/9807087v3, Thm 4.3.2, Cor. 4.4.1) | une surface attractive par charge ; les surfaces attractives correspondent une à une aux classes de formes binaires paires positives | L ; relu par le coordinateur et par le relecteur A |
| discriminant minimal (Vinberg 1983, p. 1) | **la paire** X₃, X₄, de discriminants 3 et 4 | L ; page relue sur image par le relecteur A |
| « most algebraic K3 surface » au singulier (Brandhorst–Zach, 2311.11766v1, résumé) | X₃ seule, « the unique K3 surface of Picard rank 20 and discriminant 3 » | L ; relu par le coordinateur. C'est de nouveau l'ordre 3 < 4, pas un appui indépendant |
| corps de définition sur ℚ (Schütt ; finitude de Šafarevič de seconde main) | une condition nécessaire : 101 discriminants, au plus un de plus ; les deux y sont | L, seconde main pour le théorème |
| rationalité de la théorie de surface d'univers (Gukov–Vafa) | une conjecture : équivalence avec la multiplication complexe ; l'ensemble « may be dense » | conjecture ; l'appartenance des deux surfaces est une lecture (C) |
| flux sur K3×K3 (Aspinwall–Kallosh ; Braun–Kimura–Watari) | les deux apparaissent, comme membres de paires ; le partenaire n'est fixé par rien (ledger 14) | L |
| hauteur de Faltings minimale ; « desert point » ; décomptes de vides sur des tores | le point j = 0 d'une **courbe elliptique ou d'un tore**. Le passage à X₃ est une lecture (C). Le réseau hexagonal n'est imprimé que pour l'écart de tension des cordes (p, q) (2112.11467v1, l. 285–287) | L pour la courbe, de seconde main pour la hauteur (Deligne, via Löbrich) ; C pour la K3 |
| potentiels invariants modulaires | τ = i et τ = e^{2πi/3} sont toujours des extrema ; qu'un des deux soit un minimum, et lequel, dépend du modèle ; des minima hors des deux points sont imprimés. Aucune source lue ne relie ce module à T(X) | L |
| point non ample de la famille de niveau 1 (Dolgachev, Exemple 7.8) | le réseau de Picard de déterminant 4 : **X₄ seule** | réseau L ; l'identification à X₄ suit de l'unicité de la forme réduite de déterminant 4 (`most_attractive`), ligne dérivée non encore écrite |
| sous-groupe U de O(T) qui multiplie la 2-forme par un nombre (Vinberg, p. 7 et 13) | cyclique d'ordre 6 pour X₃, d'ordre 4 pour X₄ | L, images lues par R1 seul ; lecture du discriminant |

Deux affirmations de la revue externe citée par AM-6 **n'ont été retrouvées dans aucune source lue** (R1 §3 (ii)) :
« la filtration par la hauteur retourne X₄ d'abord » et « Fricke est l'involution miroir, par théorème ». Je n'ai
pas refait cette recherche moi-même.

### 2.2 Symétrie maximale et « most algebraic » (R4)

R4 a lu la piste que le relecteur A signalait : la phrase « aucun principe ne retourne X₃ seule » **doit être affaiblie**.

| énoncé | ce qu'il retourne | son jumeau | statut |
|---|---|---|---|
| Oguiso–Zhang 1996, Thm 3, cité par Zhang (math/0506612v1, Thm 3.16, l. 444–451) : un automorphisme d'ordre 3 agissant par ζ₃ sur la 2-forme, dont le lieu fixe est fait de courbes rationnelles et de points isolés, avec au moins 6 courbes rationnelles | **X₃ seule**, à isomorphisme près | Thm 4 (Thm 3.15, l. 432–442) : une involution agissant par −1, au moins 10 courbes rationnelles fixes : **X₄ seule** (le X₂ de Zhang ; identification dans sa Remarque 3.17, non relue par moi) | L, de seconde main (l'article de 1996 n'a pas été obtenu) ; les deux énoncés relus par le coordinateur |
| surface de l'orbifold ℤ₃ de E_ζ × E_ζ (Budzik–Taormina–Ungureanu–Wendland–Zadeh, 2504.16248v2, l. 1252–1254) | réseau transcendant de forme (2 1 ; 1 2), donc X₃ | orbifold ℤ₄ du tore carré : X₄ (Vinberg p. 1 ; Wendland), d'après R4 | L ; la citation ℤ₃ relue par le coordinateur |
| Gaberdiel–Volpato (1206.5143v1, l. 682–683) : le groupe de symétrie contient 3¹⁺⁴:ℤ₂ **si et seulement si** le modèle est un orbifold ℤ₃ d'un modèle de tore | une classe de modèles sigma ; aucune surface n'est nommée | — | L pour l'équivalence, relue par le coordinateur. Le lien avec X₃ est une composition (C) de trois énoncés. C'est une équivalence, pas une maximisation |
| symétrie maximale : modèle sigma de groupe ℤ₂⁸:M₂₀ ; groupe fini d'ordre 3840 (Kondo, de seconde main) | surfaces de forme diag(4,4) : **ni X₃ ni X₄** ; « X₄ is not a Kummer surface » (Keum–Oguiso–Yu, 2608.18535, l. 190–191, relu par le coordinateur) | — | L |
| 42 paires de Brandhorst–Hashimoto (actions symplectiques maximales étendues) | aucune n'a le réseau de X₃ ni celui de X₄, d'après R4 (tables lues sur image) | — | L, non relu par le coordinateur |

**Forme qui tient après R4 :** aucun principe de sélection physique lu, et aucun critère de maximisation de symétrie lu,
ne retourne X₃ seule. Les énoncés lus qui retournent X₃ seule sont des théorèmes de caractérisation, et chacun a un
jumeau imprimé qui retourne X₄ seule. Passer de l'un à l'autre revient à choisir 3 plutôt que 2 ou 4 (lecture, C).

Limites de R4 : 21 des 124 travaux citant Vinberg (liste OpenAlex ; décompte à la main de R4) ont été ouverts ; Oguiso–Zhang 1996, Kondo
1999 et Shioda–Inose 1977 n'ont pas été obtenus.

### 2.3 Le niveau 2 (R3)

- Le verdict de T1, « aucun trouvé », tient. R3 répond **non** à la question : existe-t-il une quantité imprimée qui
  dépende de l'arithmétique de T, ne soit pas un invariant discret, et ait une prise observationnelle ?
- La chaîne imprimée la plus proche passe par un préfacteur d'instanton sur K3×K3 (Berglund–Mayr, hep-th/0504058v2).
  Dans le tableau de R3 §A3, les maillons 5, 6 et 9 sont absents, le maillon 7 est imprimé négatif (vides instables,
  l. 1887–1888, relu par le coordinateur) et le maillon 8 n'est imprimé que comme possibilité.
- Ce sont des constats sur ce qui a été lu, pas une preuve d'absence.

## 3. Ce que la relecture adverse a renversé dans la v2

| v2 | défaut | suite dans la v3 |
|---|---|---|
| §2 : réécrire `SELECTOR.md` §1 en « deux ingrédients » | redéfinit AM-10, dont la règle est le seul discriminant minimal ; supprime « not corroboration » ; contredit le texte de C6 sans le dire (A-B1) | une **note datée** qui ne retire rien (§4.1) |
| §3 : « X₄ does not test whether the rule is right » ; « calibration arm » | contredit le niveau 2 décidé le 2026-12-07, où « X₄ préférée » est le verdict d'échec ; quitte le terme du ledger ; la classe « differs otherwise » est vide par théorème (A-B2, B-F11) | règle d'appariement par entrées déclarées, hors niveau 2 (§4.2) |
| §5 : « 71 papers fetched » | nombre tapé et faux (A-B3) | comptes écrits par script (§4.3) |
| §5 : crible d'admission en quatre questions | clause (b) incohérente, (c) et (d) mal posées ; filtre unilatéral placé avant T0, qui modifie D45′ de fait (B-F12) | un journal tenu par la session, hors `SELECTOR.md` (§4.3) |
| §4 : paquet P-ID recommandé | voir §5 | **retiré de la recommandation** |
| §6 et décision 5 : checker « confirme ou infirme » pour la famille de niveau 1 | ne peut pas échouer : Dolgachev imprime les deux réseaux, et chaque déterminant n'a qu'une forme réduite ; « point de Fricke » n'a pas de sens au niveau 1 (B-F13) | une ligne dérivée, pas un test (§4.4) |
| §1 : « aucun principe publié », « tout ce qui est publié », « neither X₃ nor X₄ », « all come down to » | « non trouvé dans ce qui a été lu » était devenu « n'existe pas » ; qualificatifs des rapports perdus (A-M1 à M5, M7) | tableau du §2.1 |

## 4. Ce que je propose

### 4.1 Une note datée dans `SELECTOR.md` §1 (texte à coller sous le paragraphe existant, sans rien retirer)

```markdown
*Dated note, 2026-12-08 (reading packages R1 and R4; nothing above is changed).* The rule is AM-10's: minimal |disc T|
across the Tier-A register. What the word "attractor" contributes, read at the source:
- Moore (hep-th/9807087v3; Tier L). Corollary 4.4.1: charges (p, q) that span a primitive rank-two sublattice give the
  attractor variety S × E, with S the Shioda–Inose surface of the form 2Q_{p,q} (Q_{p,q} > 0 is his condition for a
  solution, l. 1115–1116). Theorem 4.3.2: attractive K3 surfaces correspond one-to-one to classes of positive even
  binary forms. He prints A/4π = √(−D) in four dimensions (eq. 3.8, supergravity approximation). This is a statement
  about solutions of the attractor equations; the physical reading stays Tier C, as above.
- No extremisation over charges was found in that paper (full-text search; the paper was not read cover to cover).
  The minimisation is the program's, in two places that agree by construction: over charge forms in LeanMaster
  (`discriminant_gap`, `smallest_black_hole`) and over the register in the rule above. AM-10 itself says nothing about
  charges.
- A printed statement of minimality is Vinberg's (Math. Ann. 265, 1983, p. 1; Tier L): X₃ and X₄ are the K3 surfaces
  of Picard number 20 with the smallest discriminants, 3 and 4. Brandhorst–Zach (arXiv:2311.11766v1, abstract) call X₃
  "Vinberg's most algebraic K3 surface". Both state the same fact, that 3 and 4 are the two smallest discriminants;
  neither is support independent of it (reading, Tier C).
- Characterisation theorems return each surface alone, in twin pairs (Oguiso–Zhang 1996, Theorems 3 and 4, read second
  hand in Zhang, arXiv:math/0506612v1, Thm 3.16 and 3.15): a non-symplectic automorphism of order 3 whose fixed locus
  consists of rational curves and isolated points, with at least 6 rational curves, gives X₃; a non-symplectic
  involution with at least 10 fixed rational curves gives X₄ (Zhang's X₂; identification in his Remark 3.17).
- In Dolgachev's level-1 family (Example 7.8; lattices Tier L, identification derived and not yet certified) the
  non-ample point carries the Picard lattice of determinant 4, that is X₄.
- No criterion read that maximises a symmetry group returns either surface (R4: the sigma-model group ℤ₂⁸:M₂₀ and,
  second hand, Kondo's group of order 3840 sit on surfaces of form diag(4,4); Brandhorst–Hashimoto's 42 pairs, tables
  read on image). The ℤ₃-orbifold type of sigma-model group is linked to X₃ only by a composition of three printed
  statements (Tier C); it is an equivalence, not a maximisation.
The sentence "The agreement is forced and is not corroboration (C6)" stands.
Other published principles, each with what it returns and how it was read:
`briefs/STREAM2_SELECTOR_PROPOSAL_V3_2026_12_08.md` §2.
```

`K3_CRITERIA.md` (C6, l. 257–258) dit : « the attractor mechanism (LeanMaster `smallest_black_hole`) and SEL-D minimise the
same |D| » ; D44′ dit : « LeanMaster's `smallest_black_hole` and SEL-D minimise the same |D| ». Lues ainsi, ces phrases
parlent du théorème de LeanMaster et restent exactes. Je ne
propose aucune modification de C6 ni du ledger ; si tu veux y porter la même précision, c'est une phrase de T0.

### 4.2 Une règle d'appariement décidable (texte à coller à la fin de `SELECTOR.md` §2)

```markdown
**Pairing rule (outside the failure criterion of §3; levels 1 and 2 are unchanged).** It applies to certificates emitted
after the tag. Every certificate that uses the selected surface carries the fields `arm`, `pair_key`, `checker_sha` and
`candidate_inputs` (its declared candidate-dependent inputs), and its counterpart on the control arm (X₄ at this
commit) is produced with the same protocol and under the same `checker_sha`. Each reported property is labelled from
these fields. The labels are checked on what is declared; a script cannot check that a declaration is complete, and
the choice between UNPAIRED and NOT APPLICABLE is declared, not computed.
- *shared*: equal values on the two arms;
- *differs, function of T only*: the Gram matrix of T is the only candidate-dependent input;
- *differs, uses further inputs*: anything else; each further input is named (the family and its level, an explicit
  equation, a choice of fibration, a model over ℚ, a partner surface);
- *UNPAIRED*: the counterpart is defined and was not computed. This is a defect to close, not a reporting option: an
  UNPAIRED result is not cited as a result about the selected surface;
- *NOT APPLICABLE*: the counterpart is not defined; the reason is stated in the certificate. AM-10 has no exception
  for this case: such a result is not cited as a result about the selected surface until T0 has accepted the stated
  reason.
For the arms X₃ and X₄, each is fixed up to isomorphism by T (Shioda–Inose, Tier L; one reduced form at discriminant 3
and one at 4, `most_attractive`). So a difference of the second kind is a function of the integers 3 and 4. A
difference of the third kind cannot be attributed to T alone: it depends on the further input named. Outside §3,
neither kind is read as evidence for or against the selector rule (reading, Tier C).
```

**Pourquoi.** AM-10 demande « the same protocol on every computation ». Le dossier F1 d'hier a déjà quatre lignes « sans
équivalent », qui mélangent « non calculé » et « non défini ». Cette règle les sépare, et un script peut la vérifier sur
les champs déclarés des certificats (pas sur la prose, ni sur le caractère complet d'une déclaration). **C'est une
règle nouvelle qui complète AM-10** : l'étiquette NOT APPLICABLE n'existe pas dans AM-10 et ne vaut qu'après ton accord
sur la raison donnée. Elle entre dans le checker de niveau 1 que je dois écrire après ton tag.

### 4.3 Le niveau 2 : aucun changement de D45′, un état daté et un journal

Texte à coller dans `SELECTOR.md` §4, sous la ligne K3-SEL-T1 :

```markdown
*Dated note, 2026-12-08.* Further reading packages (R1 to R4) and three adversarial reviews were run. In what was read,
no printed quantity depends on the arithmetic of T, is not a discrete invariant fixed in advance, and has an
observational handle (`briefs/STREAM2_SELECTOR_R3_T1_GAPS_AND_JUDGES_2026_12_08.md` §B2). The nearest case with two of
the three is the 7-brane gauge algebra (same brief, §B1 row 9): it depends on T and on a choice of fibration, it is
discrete, and its sources say that K3 × K3 cannot carry a semi-realistic model. Level 2 stays "inconclusive", and no
route to evaluating it was found. This is a statement about what was read, not a proof of absence. Papers fetched,
counted by script on the directories: 170 distinct paper directories over five packages (T1 43, R1 28, R2 24, R3 47,
R4 39; 11 directories occur in two packages; not deduplicated against `docs/literature/`). None was read cover to
cover; several were searched by pattern only.
```

**Journal des hypothèses examinées** (tenu par la session, dans `briefs/`, hors `SELECTOR.md` ; il ne filtre rien à ta
place et tu peux y passer outre). Pour chaque hypothèse candidate de couche T, quatre réponses, chacune avec fichier et
lignes :
- (a) la source imprime-t-elle une dépendance en le discriminant, le corps CM ou la classe de T(X) ?
- (b) la quantité est-elle définie sur la famille, aux membres des bras P et 0, et la source imprime-t-elle comment
  elle y varie ? (C'est ce que demandent les conditions 3 et 4 du niveau 2.)
- (c) un juge du registre de la boucle la lit-il (lequel), ou aucun ? Et, séparément : une prise observationnelle
  existe-t-elle en principe ?
- (d) la variable dont la source imprime la dépendance est-elle identifiée, dans la source, à une donnée de T(X) ?

Quatre entrées ouvrent ce journal, aucune ne passant les quatre questions :

| hypothèse | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| préfacteur d'instanton de Berglund–Mayr sur K3×K3 | non (forme modulaire d'un module de 7-brane) | non | aucun juge | non : aucun lien imprimé entre ce module et T(X) |
| threefolds rigides à multiplication complexe (Cecotti–Vafa, 1808.03483v1) | oui, mais sans K3 | non | aucun juge ; prise de principe dans un univers N = 2 hypothétique | sans objet |
| potentiels invariants modulaires | non | oui, sur un module de tore | aucun juge du registre ; une prise existe (masses de fermions) | non |
| algèbre de jauge des 7-branes sur K3×K3 (R3 §B1, ligne 9) | oui, avec un choix de fibration | non (invariant discret) | aucun juge du registre ; une prise de principe | oui |

Ces réponses reprennent R3 §A3 et §B1 ; je n'ai relu moi-même que les lignes de Berglund–Mayr.

### 4.4 La famille de niveau 1 : une ligne dérivée, pas un test

Dolgachev imprime les deux réseaux de Picard de rang 20 de la famille de niveau 1 (Exemple 7.8, l. 1677–1681 du texte
épinglé, relu par le coordinateur) : l'un contient A₂, l'autre ⟨−2⟩ ⊥ ⟨−2⟩. Les réseaux transcendants sont alors de déterminant 3 et 4,
et chacun de ces déterminants n'a qu'une forme réduite. X₃ et X₄ sont donc les deux points spéciaux d'une même famille à
un paramètre. D'après les relecteurs (l. 1447 et 1669–1670, non relues par moi), le point « non ample » de Dolgachev
est celui de X₄. **Statut :** dérivation des relecteurs, non écrite comme
certificat. Je propose de l'écrire comme ligne dérivée (tier B) quand le checker de niveau 1 sera fait, avec un contrôle
négatif où le déterminant ne fixe pas la forme (déterminant 12, deux classes). Ce n'est pas un test : son résultat est
imprimé.

## 5. P-ID : pourquoi je retire la recommandation

Le relecteur B a dérivé ce que la statistique de comptage mesure réellement, puis attaqué chaque règle.

| élément du protocole (R2 §3) | constat du relecteur B | vérifié par le coordinateur |
|---|---|---|
| statistique S_p | vaut la trace transcendante **plus** p fois la trace sur le groupe de Mordell–Weil géométrique ; juste sur les modèles de bras, fausse sur les surfaces du contrôle d'aveuglement | non (dérivation lue, non refaite) |
| R1, trace nulle aux premiers inertes | identité de symétrie, vraie pour toute la famille y compris sans multiplication complexe : ne peut pas échouer | **oui**, à la main, pour y² = x³ + B(t) et pour le modèle de X₄ |
| R2 + R3, valeurs permises et torsion ajustée | l'ensemble permis est celui de toutes les torsions et la torsion est ajustée : toute K3 singulière à CM par le bon corps passe | non |
| R5, accord de deux modèles | aucune contrainte de plus ; le second modèle n'est défini qu'à torsion quadratique près | non |
| contrôle d'aveuglement B1 | échouerait là où il doit réussir (rang de Mordell–Weil géométrique 2 imprimé, Schütt 0804.1558v3 l. 613–616) | la citation oui ; la conséquence non |
| contrôle négatif N4, bras X₄ | une tordue quadratique réussit R4 : ne peut pas échouer | non |
| contrôle N1 | résultat forcé : les mêmes comptages relus avec l'autre symbole | non |
| contrôle N3 | résultat forcé pour toute valeur du paramètre | non |
| écart G4 de R2 (« rang de Picard 19 sur ℚ pour le modèle de X₄ ») | faux : les deux fibres supplémentaires sont en t = ±1 | **oui**, à la main (4 − (t + 1/t)² = −(t² − 1)²/t²) |

**Ce qu'une réussite de P-ID établirait** (phrase du relecteur B, que je reprends) : l'équation définit une K3 dont les
traces de Frobenius hors du réseau trivial coïncident, aux premiers listés, avec une torsion de la forme de poids 3 à
multiplication complexe par le corps attendu. Elle n'identifie pas la surface parmi les K3 singulières de même corps, et
ne relie pas l'équation à une famille du programme. C'est un test de non-régression d'un lecteur d'équations.

**Ce qui pourrait porter une information, et que je n'ai pas le droit de calculer avant ton tag :** la règle
d'Artin–Tate réécrite pour enregistrer le plus grand diviseur commun des y_p. Selon la classe de torsion que porte le
modèle, elle fixe d = −3 (resp. −4) ou laisse {−3, −27} (resp. {−4, −16}). Le relecteur B ne peut pas dire laquelle sans
compter.

**Ma recommandation :** ne pas ouvrir P-ID. Il ne dit rien de la sélection, et l'écart G2 reste entier : rien au dossier
ne relie cooper_s10 à une équation. Si tu le veux quand même, il doit venir après le tag (c'est un calcul nouveau sur
les candidats ; avant le tag ce serait une exception à `SELECTOR.md` §4, l. 170–171), sous le nom « test de non-régression des équations »,
et dans la forme réparée de `briefs/STREAM2_SELECTOR_REDTEAM_B_2026_12_08.md` (F1 à F10, F15, F16). Le protocole de
R2 §3 porte un bandeau : ne pas exécuter tel qu'écrit.

*(Note datée, 2026-12-08, après la réponse de T0.)* T0 a choisi de rouvrir P-ID avec un nouveau protocole et une
nouvelle relecture adverse avant toute exécution (`briefs/T0_DECISIONS_2026_12_08_STREAM2.md`, sur la branche de la
PR #109). Les deux sont écrits : `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_2026_12_08.md` et
`briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_REDTEAM_2026_12_08.md`. Verdict de la relecture : exécutable après réparations,
trois défauts bloquants ; la règle du pgcd, seule à porter une information sur d, ne peut pas échouer une fois le
caractère identifié. Rien n'a été compté sur X₃ ni sur X₄. La décision d'aller plus loin revient à T0.

## 6. Ce que ces constats pourraient toucher dans D44′

Ta phrase du 2026-12-04 pour l'option B était : « va pour B considerant notre nouvelle capacite de tester plus avec
notre boucle ». D44′ l'enregistre telle quelle, sans la lire. Deux constats de ce document pourraient toucher cette
raison, selon ce que « tester plus » voulait dire ; c'est à toi de le dire :
- hors du critère d'échec du §3, une différence entre X₃ et X₄ est, selon la règle du §4.2, soit une fonction de T seul
  (donc des entiers 3 et 4), soit dépendante d'une entrée supplémentaire nommée ; je ne lis aucune des deux comme un
  test de la règle (lecture, C) ;
- le niveau 2 demande une couche de traduction où l'arithmétique de T entre ; les lectures n'en ont pas trouvé.

Le sélecteur AM-10 reste une règle bien définie et vérifiée par son checker. AM-10 est réversible par une phrase de T0
(retour à AM-8). Aucun changement n'est proposé.

## 7. Décisions demandées

| # | décision | ma recommandation |
|---|---|---|
| 1 | Porter dans `SELECTOR.md` (branche de la PR #107, avant ton tag) les trois textes des §4.1, §4.2 et §4.3. Le §4.2 est une règle nouvelle qui complète AM-10 : elle serait enregistrée comme une décision de T0 | **oui** : deux notes datées qui ne retirent rien, et une règle vérifiable sur les champs déclarés |
| 2 | AM-10, au vu du §6 | aucun changement proposé ; signalé pour ta lecture |
| 3 | P-ID | **ne pas l'ouvrir** |
| 4 | Types de fibres de Kodaira imprimés par les sources pour X₃ et X₄ comme surfaces de la littérature (et par Dolgachev, Exemple 7.8) : peut-on les recopier ? | **non**, continuer à les omettre (ledger 3 et 10). Note : la validité de la statistique de comptage repose sur des rangs de réseaux de racines, pas sur des types |

## 8. Ce que ce document ne fait pas, et ce qui n'a pas été vérifié

- Il ne change pas le sélecteur, ne propose aucun score et n'ordonne rien (D31′). Il n'attache aucune observable à X₃ ni
  à X₄ (ledger 4 ; F5b).
- Il ne dit pas que la littérature exclut un lien entre l'arithmétique de T et la cosmologie.
- **Non vérifié par le coordinateur :** les tableaux de R1 à R4 au-delà des lignes citées en pied de page (pour R4 :
  les tables de Brandhorst–Hashimoto, Kondo et Vinberg lus sur image ou de seconde main) ; la
  dérivation du relecteur B pour S_p ; ses constats sur R2, R3, R5, B1, N1, N3, N4 ; l'identification du point non ample de
  Dolgachev.
- **Non vérifié par les relecteurs** (leurs propres listes) : les sources arithmétiques de R2 au-delà des formules ; la
  plupart des lignes de R3 et les requêtes INSPIRE ; Vinberg au-delà de la page 1 ; Livné 1995 (de seconde main
  partout) ; quelle torsion portent les modèles de Shioda, de Schütt et de Takatsu.
- **Coquille dans une source épinglée :** le texte de Shioda imprime l'équation du modèle de X₄ sous l'indice du modèle
  de X₃ (l. 949). Un lecteur automatique devra le savoir.
- Les deux premières relectures adverses ont porté sur la v2. La v3 a reçu une seconde passe (§9), puis des corrections
  qui, elles, n'ont pas été relues par un tiers.

## 9. Seconde passe de relecture (sur la v3)

Rapport : `briefs/STREAM2_SELECTOR_REDTEAM_PASS2_2026_12_08.md`, sur la v3 au commit `b7d5906`. Résultat : 1 défaut
bloquant, 4 majeurs, 14 mineurs. Des cinq défauts bloquants de la v2, quatre étaient levés et un (A-B2) en partie.

| constat | suite |
|---|---|
| P2-01, bloquant, nouveau dans la v3 : la phrase sur le niveau 2 avait perdu une de ses trois conditions | rétablie au §1 et dans le bloc du §4.3 ; l'algèbre de jauge des 7-branes est nommée et ajoutée au journal |
| P2-02 à P2-04 : la règle d'appariement dépassait ce qu'elle peut dire, ajoutait une exception non annoncée à AM-10, et n'était décidable qu'en partie | bloc du §4.2 réécrit avec les formulations du relecteur ; l'exception est annoncée au §4.2 et au §7 |
| P2-05, P2-14 : le §6 était plus fort que le §4.2 et orientait la décision | §6 réécrit ; la décision 2 ne porte plus de recommandation |
| P2-06 à P2-13, P2-16, P2-18, P2-19 (mineurs) | formulations du relecteur reprises dans les blocs et les tableaux |
| P2-15 : le §9 était vide alors que le §8 annonçait une seconde passe | ce paragraphe |
| P2-17 : R1 ne portait pas de note datée | note ajoutée en tête de R1 |

Ces corrections sont de ma main et n'ont pas été relues.

---
*Generated-by: Claude (Fable 5.2), 2026-12-08 | Verified-by: par le coordinateur, relus à la source : Moore Thm 4.3.2 et
Cor. 4.4.1 (hep-th/9807087v3, l. 1510–1511, 1581–1589) ; Kanno–Watari 2012.01111v3 l. 1887–1890 ; Berglund–Mayr
hep-th/0504058v2 l. 1886–1888 ; Shioda MPIM 2007-137 l. 936–951 ; Schütt 0804.1558v3 l. 523–527 et 611–616 ; Dolgachev 1996 l. 1677–1681 ;
Brandhorst–Zach
2311.11766v1 l. 14–17 ; Zhang math/0506612v1 l. 418–451 ; Budzik et al. 2504.16248v2 l. 1252–1254 ; Gaberdiel–Volpato
1206.5143v1 l. 682–684 ; Keum–Oguiso–Yu 2608.18535 l. 190–191 ; `K3_CRITERIA.md` l. 233–258 ; `SELECTOR.md` l. 16–19, 114–140, 166–180 ; deux identités du
relecteur B refaites à la main (§5). Comptes de répertoires par script. Tout le reste est repris des rapports R1–R4 et
des deux relectures. Producteur = vérificateur pour la v3, sauf la passe du §9 | Reviewed-by: T0 N*
