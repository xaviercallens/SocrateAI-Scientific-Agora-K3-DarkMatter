# Sélection K3 : proposition fondée sur la boucle simuleanflow

**Date :** 2026-12-07 · **Pour :** T0 (Xavier) · **Statut :** proposition. Rien n'est gelé, lancé ni calculé ici. Ce brief ne
modifie ni `SELECTOR.md`, ni C6, ni le ledger, ni le registre de la boucle.
**Demande :** « help me on the K3 selection and make proposal based on the loop of simulean » (Xavier, 2026-12-07).
**Lu à :** K3-DarkMatter `origin/main` = `b320b3d` · DualScaleSimulator `origin/main` = `34412f1` (boucle : `vacua_filter/`) ·
LeanMaster `origin/main` = `7975824`.
**Complète :** `briefs/STREAM2_SELECTOR_FREEZE_OPTIONS_2026_12_07.md` (les cinq entrées ouvertes de `SELECTOR.md`).
Le commentaire est en français ; les textes à coller sont en anglais, comme `SELECTOR.md`.

---

## 1. En bref

- **Le sélecteur ne change pas.** AM-10 retient X₃ (D = −3), avec X₄ (D = −4) en bras de contrôle
  (`C6_CROSSFAMILY_SELECTOR.json:selected.D`, `control_arm.D`).
- **Ce qui manque pour geler `SELECTOR.md`** : un critère d'échec qui puisse réellement échouer. Le brief d'options montre
  qu'aucun critère « sur observable » n'est admissible aujourd'hui (ledger item 4, F5b).
- **Ce que la boucle apporte** : elle est l'instrument qui rend ce critère *posable sans l'inventer*. Elle a déjà les
  pièces : des énoncés gelés et vérifiés par le noyau Lean, une traduction gelée par campagne, un juge, des nuls, et une
  porte d'identifiabilité (VF-I) qui refuse un classement quand la géométrie n'y entre pas.
- **Ma proposition, en trois temps :**
  1. geler `SELECTOR.md` avec un critère **à deux niveaux** : intégrité (évaluable aujourd'hui) et clause de boucle
     (évaluable plus tard, seule voie vers un « échec sur le fond ») ;
  2. ouvrir une campagne **formelle** `K3-SEL-F1`, qui assemble le dossier apparié des deux bras. Il est déjà vérifié par
     le noyau Lean dans LeanMaster pour l'essentiel ; il reste peu à ajouter ;
  3. lancer un paquet de **lecture** pour une couche de traduction où l'arithmétique de T entre. Aucun calcul avant que
     tu l'aies admise.
- **Résultat attendu, écrit d'avance :** au gel, le niveau 1 est « passed » et le niveau 2 est « inconclusive ». Le repli
  de Fricke reste donc inactif. Ce n'est pas un échec de la proposition : c'est l'état réel des connaissances, rendu
  mécanique.

## 2. Ce que la boucle sait faire aujourd'hui (faits, avec leur source)

| fait | source |
|---|---|
| Quatre couches : générateur, F (Lean), T (traduction, Tier C), C (juge sur DESI DR2 BAO + Pantheon+ + CMB compressé) | Simulator `vacua_filter/README.md` §1 |
| « The loop eliminates and orders. It does not show that any vacuum is physical. » | idem |
| Registre v0 en vigueur. Plafond S ≤ 6.999, seuil enregistré 10.38 : **aucun candidat ne peut passer** sur les données actuelles. Le registre ne produit que des exclusions | `vacua_filter/REGISTER.md` en-tête, §4, §6 |
| Couche T v0 : un module à potentiel exponentiel. H1 : pentes de la littérature, indépendantes du candidat. H2 : λ_eff = λ₁/√N avec N lu comme un nombre de Hodge | `REGISTER.md` §4b |
| Porte VF-I (identifiabilité) : part de variance portée par la géométrie ≥ 0.5 et p ≤ 0.01. Mesuré sur H2 : 0.32, p = 0.999, **échec** | `REGISTER.md` §5 ; `VF_J0B_REPORT.md` |
| Porte VF-R : un candidat doit survivre sous au moins deux jeux d'hypothèses | `REGISTER.md` §5 |
| Résolution du juge : 0.055 en w0, 0.207 en wa | `REGISTER.md` §4 |
| Couche Lean : 334 théorèmes, dont le réseau K3 et les 56 lignes de flux K3×K3 | `vacua_filter/README.md` |
| Les deux bras y figurent déjà : ligne (flux 3, ⟨1,1,1⟩, ⟨1,1,1⟩) et ligne (flux 4, ⟨1,0,1⟩, ⟨1,0,1⟩) | `vacua_filter/lean/VacuaFilter/K3K3Data.lean` l. 11–12 |
| Pare-feu : aucun candidat de la boucle n'est la famille de niveau 7 ; « No VF output is evidence for or against a level » ; pas d'affirmation de sélection K3 | `vacua_filter/README.md` §3 |

**Conséquence pour la sélection.** Telle qu'elle est gelée, la boucle **ne peut pas** départager X₃ et X₄ :
- H1 ignore le candidat ;
- H2 lit un nombre de Hodge. Ceux d'une surface K3 ne dépendent pas de son réseau T, et dans la famille VF-E2 ils
  dépendent du triplet de Nikulin, pas du discriminant de T ;
- le juge ne voit que (w0, wa).

Aucune source épinglée dans le programme ne relie aujourd'hui disc T à (w0, wa). **Je n'en propose pas** : en écrire une
de tête serait fabriquer une observable (ledger item 4).

## 3. Proposition

### 3.1 Critère d'échec à deux niveaux (texte à coller dans `SELECTOR.md` §3)

Le niveau 1 est l'option 1-A du brief d'options, inchangée. Le niveau 2 est nouveau.

```markdown
**Activated only if** the attractor arm fails at level 1 or at level 2 below. "Inconclusive" never activates the fallback.

**Level 1, integrity (evaluable now).** As option 1-A of `briefs/STREAM2_SELECTOR_FREEZE_OPTIONS_2026_12_07.md`:
checks (S) and (H), run on both arms. Disclosed: at the freeze the verdict is "passed".

**Level 2, loop clause (evaluable only in a registered campaign of the vacua-filter loop).**
A campaign may evaluate this level only if all of the following hold, each recorded in the campaign's own registration
before any real data vector is read:
1. T0 has admitted, in writing, a translation layer (Layer T, version ≥ 1) in which the arithmetic of the transcendental
   lattice enters. Every hypothesis set of that layer is pinned to its source by file and lines. Its tier is C.
2. At least two hypothesis sets are registered (gate VF-R).
3. The identifiability gate VF-I passes: the share of the score's variance carried by the geometry is at least 0.5, with a
   permutation p-value at most 0.01. A translation that ignores the lattice is run as the control and must fail this gate.
4. The arms are: V₃ = X₃ and V₄ = X₄, both at rank 20; for each, an arm P, a non-CM member of the same family matched on
   every continuous input of the translation; and arm 0, the reference model of the judge. Kill rule: if an arm P cannot
   be matched to its arm V, there is no verdict.
5. The statistic is the paired difference Δ = E(X₃) − E(X₄) of the campaign's exclusion statistic. Its null distribution
   is measured on at least 1 000 mocks, and the threshold is the 99 % quantile, under the rule N_null(1 − q) ≥ 10.

Verdicts:
- **failed**: under at least two hypothesis sets, Δ exceeds the threshold (X₄ is preferred to X₃), and neither arm P
  reproduces the preference.
- **passed**: conditions 1–5 hold, an injection test shows that the campaign would detect a registered difference in at
  least 80 % of realisations, and Δ does not exceed the threshold.
- **inconclusive**: any other case. This includes: no admitted Layer T, gate VF-I failed, arms not matched, sensitivity
  insufficient, judge out of scope.

Disclosed at the freeze: no Layer T of version ≥ 1 exists, and on Layer T version 0 gate VF-I fails (share 0.32,
p = 0.999, `vacua_filter/VF_J0B_REPORT.md` of the Simulator repository). The level-2 verdict is therefore
"inconclusive" today. A level-2 verdict is a record about a translation hypothesis (Tier C). It is not evidence that
either surface is physical, and it attaches no observable to X₃ or X₄ outside the registered campaign.
```

**Pourquoi cette forme.**
- Elle reprend le gabarit V / P / 0 de la revue (`docs/literature/external_reviews/FABLE51_K3_SELECTION_REVIEW_2026_09_21.md`
  l. 404–412) et sa règle d'arrêt, au lieu de les déclarer « not posable » pour toujours.
- Elle ne lève F5b que **dans** une campagne enregistrée et seulement après un texte de T0 (ledger 5, D12′).
- Elle interdit le piège principal : un classement produit par la traduction seule. C'est le rôle de VF-I, et son contrôle
  négatif doit échouer.
- Elle garde les seuils et les règles déjà mesurés dans le registre (99 %, 1 000 nuls, injection à 80 %).

**Ce qui la rendrait fausse ou inutile.** Si aucune couche T admissible n'est jamais trouvée, le niveau 2 reste
« inconclusive » indéfiniment, et le repli de Fricke ne peut alors être activé que par le niveau 1. C'est à accepter en
connaissance de cause (voir §5, décision 1).

### 3.2 Campagne formelle `K3-SEL-F1` : assembler le dossier apparié, qui existe déjà en grande partie

**But.** AM-10 dit que X₄ « runs beside X₃ with the same protocol ». Le dossier formel des deux bras et des points du
repli est déjà vérifié par le noyau Lean, mais dans LeanMaster, pas dans la boucle, et aucun document ne le présente
bras contre bras. La campagne l'assemble et ne comble que ce qui manque.

**Candidats (liste figée, pas de générateur adaptatif) :**
- X₃, forme (1,1,1) ; X₄, forme (1,0,1) ;
- les points de Fricke du repli : D₀ = −28 et −7 pour s7, D₀ = −40 pour s10
  (`D3_FRICKE_FALLBACK.json:result.cooper_s7.fricke_fixed_elliptic_points`, `result.cooper_s10…`).

**Ce qui existe déjà (LeanMaster `origin/main` = `7975824`, module `DualScaleDyons`, énoncés sous verrou) :**

| objet | théorème | fichier |
|---|---|---|
| X₃ : s7, z = ∞, v² = −42, T = A₂, D = −3 | `s7_z_infinity` | `RankJump.lean` l. 177 |
| X₄ : s10, z = ∞, v² = −20, T = ⟨2⟩⊕⟨2⟩, D = −4 | `s10_z_infinity` | `RankJump.lean` l. 225 |
| repli s7 : D = −28 et D = −7 | `s7_z_1_27`, `s7_z_minus_1` | `RankJump.lean` l. 149, 161 |
| repli s10 : D = −40 | `s10_z_1_16` | `RankJump.lean` l. 199 |
| 4ac − b² > 0 force 4ac − b² ≥ 3 | `discriminant_gap` | `AttractorCharges.lean` l. 133 |
| une seule forme réduite à D = 3, une seule à D = 4, aucune des deux n'est de Kummer | `most_attractive` | `WhichK3.lean` l. 81 |
| −3 est un carré mod 28 et non mod 40 (A₂ est dans s7, pas dans s10) | `neg_three_is_square_mod_28`, `neg_three_not_square_mod_40` | `RankJump.lean` |

Donc « X₄ est le second partout, pas seulement dans le registre {s7, s10} » est déjà acquis au noyau : il n'y a pas
d'entier entre 3 et 4, et chacun des deux discriminants porte une seule forme.

**Ce qui manque (seul travail nouveau) :**

| id | contenu | remarque |
|---|---|---|
| F1-d | dans les 56 lignes de flux de la boucle, les lignes dont les deux facteurs valent (1,1,1), et celles dont les deux valent (1,0,1), avec leur flux | lecture des données Lean existantes de `vacua_filter` ; **record, jamais une porte** (ledger 14) |
| F1-t | un tableau « bras contre bras » qui renvoie, pour chaque ligne, au théorème et au certificat Stream 2 correspondants, avec les lignes sans équivalent marquées comme telles | document, pas de preuve nouvelle |
| F1-g | les cinq portes de la skill `lean-proof-gate` relancées sur `DualScaleDyons` à un commit fixé, avec leurs codes de sortie | je n'ai pas reconstruit Lean pour ce brief |
| F1-r | la relecture par toi des énoncés cités (sont-ils ce que `SELECTOR.md` leur fait dire ?) | à ma connaissance aucune relecture de ces énoncés par T0 n'est enregistrée : à vérifier, pas à supposer |

**Ce que cette campagne ne fait pas.** Elle ne classe rien : le rang 3 < 4 est acquis d'avance, et le dire en Lean ne le
rend pas plus vrai physiquement. Elle n'utilise ni la couche T, ni le juge, ni aucune donnée réelle. Son résultat est de
tier As (noyau Lean, sans rejeu indépendant), sur des énoncés d'arithmétique des réseaux.

**Ce qu'elle exige de toi.** Seul F1-d touche la boucle. Il lui faut une phrase écrite de ta part, du même type que
VF-D7 (« certificats seulement, jamais notés »), parce que le pare-feu de la boucle (`vacua_filter/README.md` §3) exclut
toute sortie qui serait une preuve pour ou contre un niveau. Le reste se fait dans LeanMaster et K3, sans exception.

### 3.3 Paquet de lecture `K3-SEL-T1` : chercher une traduction, sans rien calculer

**But.** Dire, sources en main, s'il existe dans la littérature une chaîne qui fait entrer l'arithmétique de T dans une
quantité à quatre dimensions que le juge peut lire. Le modèle est K3×K3 (ledger 14), seul cadre où le tadpole est posable.

**Livrable.** Un tableau « piste, source épinglée (fichier et lignes), ce qui dépend de T, ce qui manque », et l'un des
deux verdicts : « au moins deux jeux d'hypothèses candidats, à soumettre à T0 » ou « aucun trouvé ».

**Pistes à lire (Tier C, aucune n'est épinglée ; ce sont des questions, pas des résultats) :**
- le nombre de branes mobiles laissé par le flux, 24 − flux, qui diffère entre les deux lignes Lean citées au §2 ;
- la valeur de W₀ ou la masse du gravitino dans les vides de flux K3×K3, si une source la donne en fonction des périodes ;
- le spectre de masses des modules fixés par le flux.

**Issue attendue, écrite d'avance.** La plus probable est « aucun trouvé ». Le niveau 2 reste alors « inconclusive », et le
programme peut écrire, sans réserve cachée : *la boucle ne sait pas distinguer X₃ de X₄, et dit pourquoi.*

## 4. Deux faits déjà vus, à déclarer avant tout protocole

Ils sont connus aujourd'hui. Aucun critère futur ne peut donc les traiter comme une prédiction aveugle.

1. **Lignes de flux.** La première ligne Lean est (flux 3, ⟨1,1,1⟩, ⟨1,1,1⟩) et la deuxième (flux 4, ⟨1,0,1⟩, ⟨1,0,1⟩)
   (`K3K3Data.lean` l. 11–12). L'accord avec l'ordre des discriminants est très probablement forcé par l'arithmétique ;
   comme pour SEL-D dans C6, ce n'est pas une corroboration. Le bloc de taux de base de `KK1_K3xK3_FLUX_CENSUS.json` fait
   partie de toute citation.
2. **Enregistrement Narain (KK4, tier B).** Au point dont le réseau est celui de X₄, tr H vaut 4 et la borne est saturée
   (`KK4_NARAIN_POINTS_OF_A_LATTICE.json:result.table[0]`, `saturates_bound = true`). Au point dont le réseau est celui de
   X₃, tr H vaut 16/3 (`result.table[6]`, `saturates_bound = false`).
   - Le certificat écarte lui-même toute lecture de sélection : `not_claimed` contient « that the intrinsic minimum is
     selected by anything » et « any ordering of the two C6-selected candidates ».
   - Je le signale seulement parce que ta raison de choisir X₄ comme contrôle était « apparié » : sur cet enregistrement,
     les deux bras ne sont pas symétriques. Toute utilisation au-delà demande un texte de T0.

## 5. Décisions demandées

| # | décision | ma recommandation |
|---|---|---|
| 1 | Adopter le critère à deux niveaux du §3.1 pour l'entrée 1 de `SELECTOR.md` | **oui.** Le niveau 1 seul (option 1-A) est honnête, mais il ne peut jamais échouer « sur le fond ». Le niveau 2 dit à quelles conditions un échec de fond deviendrait posable |
| 2 | Ouvrir `K3-SEL-F1` : assemblage, portes relancées, relecture des énoncés, et F1-d sous une phrase « certificats seulement » | **oui** : peu coûteux, l'essentiel existe |
| 3 | Lancer le paquet de lecture `K3-SEL-T1` | **oui** : il ne coûte que de la lecture, et son issue négative est un résultat |
| 4 | Inscrire les deux faits du §4 dans `SELECTOR.md` comme « vus avant le protocole » | **oui** |
| 5 | Les quatre autres entrées (gabarit, départage N = 7, courbe, portée) | inchangé : 2-A, 3-C, 4-A, 5-B du brief d'options. Le §3.1 est compatible avec 2-A, dont il est la version « posable sous conditions » |

Ordre conseillé : décisions 1, 4 et 5, puis gel de `SELECTOR.md` sous tag ; ensuite 2 et 3 en parallèle.

## 6. Ce que cette proposition ne fait pas

- Elle ne change pas le sélecteur et ne propose aucun score (D31′).
- Elle n'attache aucune observable à X₃ ni à X₄. Le niveau 2 n'est qu'un texte conditionnel tant que T0 n'a pas admis une
  couche T.
- Elle ne dit pas que la boucle peut valider une K3 : le registre v0 exclut tout résultat positif sur les données
  actuelles.
- Elle ne tranche pas la licence d'utiliser KK4 ou les lignes de flux comme sélecteurs : les certificats l'excluent.

---
*Generated-by: Claude (Fable 5.2), 2026-12-07 | Verified-by: chaque champ de certificat et chaque ligne cités ont été lus
via `git show origin/main:` (K3 `b320b3d`, Simulator `34412f1`, LeanMaster `7975824`) ; Lean non reconstruit pour ce
brief (les théorèmes LeanMaster sont cités d'après leur source et le verrou d'énoncés, pas d'après un build) ; producteur =
vérificateur, pas de relecture tierce | Reviewed-by: T0 N*
