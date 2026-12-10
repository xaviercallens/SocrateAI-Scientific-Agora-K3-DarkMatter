# SELECTOR.md : options de gel des cinq entrées ouvertes

**Date :** 2026-12-07 · **Pour :** T0 (Xavier) · **Statut :** note de décision pour T0. Elle ne modifie ni `SELECTOR.md`, ni C6, ni le ledger.
**Lu à :** K3-DarkMatter `origin/main` = `b320b3d` (PR #105) · LeanMaster `origin/main` = `7975824` · DualScaleSimulator `origin/main` = `34412f1`.
Le commentaire est en français. Les textes à coller sont en anglais, comme `SELECTOR.md`.
Chaque nombre vient d'un champ de certificat, cité sous la forme `FICHIER.json:chemin.du.champ`. Tous les certificats sont sous `data/certificates/`.

---

## 0. Deux constats à lire avant les options

### 0.1 Le gabarit Arm V / P / 0 existe déjà dans le dépôt K3

`SELECTOR.md` §2 dit que le gabarit « was not found in the program repositories ». Le brief de réconciliation du 2026-12-04 (tableau, dernière ligne) dit la même chose, et le ROADMAP du Simulator (l. 76-77) écrit « to locate ». C'est inexact.

- **« La revue K3 »** est `docs/literature/external_reviews/FABLE51_K3_SELECTION_REVIEW_2026_09_21.md` (Fable 5.1, 2026-09-21), dans ce même dépôt.
- **Version K3, l. 404-412 :**
  - *Arm V* : on impose l'étiquette arithmétique et on évalue l'observable au point CM de rang 20.
  - *Arm P* : on impose « the same surplus non-topologically: a nearby non-CM point matched by bisection […] on every continuous quantity the model has (period, metric, volume), with no rank jump ».
  - *Arm 0* : « the generic point, untouched ».
  - *Kill rule* : « If V and P cannot be matched, no claim. »
- **Version laboratoire, l. 466 :** c'est celle que reprend le point 11 du rapport de décembre pour E2 (paire duale, paire non duale appariée, point générique).
- L'en-tête du fichier dit qu'il ne peut servir de preuve pour aucun candidat. Le citer comme **protocole** reste permis.
- **Le précédent est contraignant.** `briefs/EXTERNAL_REVIEW_FABLE51_AUDIT_AND_DIRECTIONS_2026_09_27.md`, §3 point 4 : « Arm V / Arm P / Arm 0 (the control design) is not posable here today. It needs an observable evaluated at a CM point; ledger item 4 / F5b […]. The purely lattice version is vacuous — the rank jump is by construction. » Le §5 du même brief range « running Arm V/P/0 (no observable) » parmi les choses **refusées** (« Declined »).
- Le certificat d'audit `EXTERNAL_REVIEW_FABLE_2026_09_21_AUDIT.json` n'évalue pas le dispositif à trois bras. Ses clauses F1-F12 portent sur les lieux singuliers, les points de Fricke, Gauss-Bonnet et le Sym². Les expériences E1-E4 sont dans `out_of_scope_not_scored`.

C'est un constat à signaler, pas une correction faite ici. La ligne de `SELECTOR.md` §2 sera remplacée de toute façon au gel (entrée 2).

### 0.2 Aucun critère d'échec admissible n'existe au sens du mémo

« Le sélecteur attracteur échoue à son contrôle apparié » suppose qu'on compare **une observable** entre les bras X₃ et X₄. Trois textes l'interdisent aujourd'hui :
- l'item 4 du ledger et F5b (aucune observable, ni m_φ, ni α_D, ni Λ_D) ;
- la clause « not physical » de C6 ;
- la ligne de `SELECTOR.md` §5 : « It attaches no observable to X₃ or X₄ ».

Un contraste purement sur le réseau entre X₃ et X₄ est **joué d'avance**. |D| vaut 3 contre 4 (`C6_CROSSFAMILY_SELECTOR.json:selected.D = -3`, `control_arm.D = -4`), et un test qui ne peut pas échouer n'est pas un test (règle permanente 1 ; brief du 09-27, « vacuous »).

Seuls des **substituts au niveau des checkers** sont admissibles. Ils vérifient que le sélecteur reste défini sur des entrées certifiées et que son choix survit aux portes dures. Ils ne disent pas si l'attracteur est « le bon » sélecteur.

Un critère de fond demanderait quatre choses :
1. un texte T0 qui admet une observable nommée par le protocole d'épinglage (item 5 du ledger, D12′ : amendement PREDICTION v2, bras, kill rule, tag avant toute donnée) ;
2. pour les familles cooper, la levée de F5b, qui est impossible sans base B₃ ;
3. le modèle K3×K3 (item 14) ne suffit pas : le tadpole y est posable, mais `KK1_K3xK3_FLUX_CENSUS.json` est « a record: never a gate, never scored », et « the partner surface of a selected candidate is not specified by anything in the program ». Il faudrait donc un texte T0 qui en fasse une porte et qui fixe la surface partenaire ;
4. un checker avec contrôle négatif, sous tag avant tout calcul.

---

## 1. §3 « Activated only if » : le critère d'échec

**Données déjà connues, à déclarer comme connaissances préalables (comme le gabarit E2 déclare les résultats 2016 et 2022).** Toutes les portes dures passent déjà sur les deux bras.

| contrôle | X₃ (cooper_s7) | X₄ (cooper_s10) |
|---|---|---|
| C1 | `C1_mirror_integrality_cooper_s7.json:verdict` = `PASS(60)` | `C1_mirror_integrality_cooper_s10.json:verdict` = `PASS(60)` |
| C2 | `C2_cooper_s7_v6.json:status` = « LIVE v6 … » | `C2_cooper_s10_v5.json:status` = « LIVE v5 … » |
| C3 symbolique | `C3b_symsqrt_cooper_s7.json:verdict` = `SYM2_OPERATOR_IDENTITY_PROVEN(…)` | `C3b_symsqrt_cooper_s10.json:verdict` = `SYM2_OPERATOR_IDENTITY_PROVEN(…)` |
| T3 | `T3_LEVEL_CONSISTENCY.json:results.cooper_s7.verdict` = `T3_AGREE(n=7)` | `T3_LEVEL_CONSISTENCY.json:results.cooper_s10.verdict` = `T3_AGREE(n=10)` |

Pour AM-10, `check_C6_selector_crossfamily.py` sort avec le code 0 (brief D44′), avec `C6_CROSSFAMILY_SELECTOR.json:selected.family` = `cooper_s7` et `control_arm.family` = `cooper_s10`. `C6_SELECTOR_COMPARISON.json:result.families.*.SEL-D.unique_on_curve` vaut `true` pour les deux familles.

### Option 1-A : intégrité du sélecteur et portes dures sur les deux bras (RECOMMANDÉE)

```text
**Activated only if** the attractor arm FAILS its paired control under the following checker-level criterion
(an integrity criterion: it tests that the attractor rule stays defined on certified inputs and that its pick
survives the hard gates; it does not test that the attractor selector is physically right, which no admissible
check can do while ledger item 4 and F5b stand).

Checks, each run on both arms with the same inputs at every re-emission of a certificate they read:
- (S) Separation: `checkers/check_C6_selector_crossfamily.py` exits 0 and its certificate names
  selected = cooper_s7 (D = -3, z = infinity) and control_arm = cooper_s10 (D = -4, z = infinity), as in
  `data/certificates/C6_CROSSFAMILY_SELECTOR.json` (fields selected.D, control_arm.D) at this tag.
- (H) Hard gates (K3_CRITERIA.md §4 as it stands at this tag, plus T3 under AM-9): no certificate with a failing
  verdict for C1, C2, C3-symbolic, and no `T3_DISAGREE`, for the arm's family.

Verdicts:
- **failed**: (S) refuses for a reason that names cooper_s7 (not unique on its curve, window does not realise its
  minimum), or refuses on a tie between the two arms, or names a selected surface other than cooper_s7 / D = -3;
  or (H) fails for cooper_s7 while (H) passes for cooper_s10. Only this verdict activates the fallback.
- **passed**: (S) exits 0 as stated and (H) passes on both arms.
- **inconclusive**: (H) fails for cooper_s10 (the control is lost), or fails on both arms, or (S) refuses for a
  reason that does not single out cooper_s7 (for example AM-10's prose text missing); or any certificate a check
  needs is absent or DRAFT (K3_CRITERIA.md §4: neither a pass nor a failure). Inconclusive never activates the
  fallback; it is escalated to T0.

Disclosed prior knowledge: at this tag every input above already exists and every check passes (C1 PASS(60),
C2 LIVE, C3 SYM2_OPERATOR_IDENTITY_PROVEN, T3_AGREE, on both families; check_C6_selector_crossfamily.py exit 0).
The criterion therefore reads "passed" at the freeze and can only change through a re-emitted or retracted
certificate. It is a gate, never a margin: it excludes or activates, and contributes no score term (§4, D31′).
Evaluator: a dedicated checker with negative controls, to be written after the freeze from this text alone. Until it
exists, the verdict is read by hand from the listed certificate fields (the C1/C3 `verdict` fields, the C2 `status`
fields, `T3_LEVEL_CONSISTENCY.json` results.*.verdict, and the exit code and selected/control_arm fields of
check_C6_selector_crossfamily.py), and each reading is recorded in a brief as a manual reading.
```

- **Qui l'évalue :** (S) est évalué par `check_C6_selector_crossfamily.py`, qui existe déjà avec 10 contrôles. (H) l'est par les certificats C1, C2, C3 et T3, qui existent tous.
- **Le checker qui combine les deux n'existe pas.** `check_C6_selector_crossfamily.py` lit le registre depuis le §1 de `K3_CRITERIA.md` (ligne `TIER_A_POOL`) et ne lit aucun certificat de porte dure. Un retrait F1 de cooper_s7 ne le ferait donc pas réagir. Il faut écrire un nouveau checker, par exemple `check_selector_failure_criterion.py`, avec ses contrôles négatifs : un verdict C1 muté, un `T3_DISAGREE` injecté, une égalité, une perte du contrôle.
- **Conflits :**
  - §4 laisse encore « confirm the hard set » en `TBD-AT-FREEZE`. Le texte fige donc l'ensemble « tel qu'il est à ce tag ». Si la v1.0 change l'ensemble dur, `SELECTOR.md` devra être ré-tagué.
  - Sinon, aucun conflit : pas d'observable, pas de score, pas de nouvelle quantité extrémisée.
- **Pourquoi la recommander :**
  - C'est la seule option qui donne au mémo un « échec au contrôle apparié » exécutable sans enfreindre l'item 4.
  - Elle a une lecture naturelle : X₃ échoue face à X₄ quand la règle ne sépare plus X₃ de X₄ (égalité, perte d'unicité sur la courbe) ou quand X₃ quitte le pool alors que X₄ y reste.
  - Elle ne peut échouer que par une rétractation ou une réémission, ce qu'elle déclare.
  - Elle rend explicite que le verdict au gel est déjà connu.
  - Elle ne crée aucune quantité nouvelle (AM-6), aucun score (D31′) et aucune observable (F5b).

### Option 1-B : 1-A plus une porte dont le verdict n'est pas encore calculé (C3b)

```text
As 1-A, with a third check (M): C3b (Shioda–Inose moduli map, `checkers/check_C3b_moduli_map.py`) at the order N
fixed by the K3_CRITERIA.md v1.0 freeze, run on both arms' families. failed / passed / inconclusive as in 1-A.
(M) is not evaluated before that freeze; until then it reads inconclusive.
```

- **Qui l'évalue :**
  - Le checker `checkers/check_C3b_moduli_map.py` existe.
  - **Aucune ligne du registre n'a de certificat C3b** : `K3_CRITERIA.md` §5 indique `no certificate` pour K-s7 et K-s10, et les certificats `*__apery_zeta2` sont un test de partenaire écarté.
  - C'est le seul contrôle dont le verdict n'est pas déjà connu, donc le seul vraiment pré-enregistré.
- **Conflits :**
  - Le N de C3b est `TBD-AT-FREEZE` dans `K3_CRITERIA.md`. Le fixer dans `SELECTOR.md` reviendrait à amender les critères hors du protocole du §6. 1-B doit donc attendre la v1.0, et le critère reste « inconclusive » jusque-là.
  - C3b n'appartient pas à l'ensemble dur du §4 : son échec retire le candidat de l'entrée MVM, pas du registre. En faire un déclencheur du repli élargit son rôle, ce qui demande un texte T0.

### Option 1-C : aucun critère, repli dormant

```text
**Activated only if:** NOT POSABLE at this tag. A failure of the attractor arm against its paired control needs an
observable compared across arms; ledger item 4 and F5b bar any observable on X₃ or X₄, and the lattice-only
contrast is decided by arithmetic (vacuous; briefs/EXTERNAL_REVIEW_FABLE51_AUDIT_AND_DIRECTIONS_2026_09_27.md
§3 item 4). The fallback is DORMANT: it cannot be activated until T0 adopts, by its own text, a failure criterion
that names the observable or check, its threshold and its three verdicts, under the pin protocol (ledger item 5),
before any computation that could inform it.
```

- **Qui l'évalue :** personne. Aucun checker n'est nécessaire.
- **Conflits :** aucun avec le ledger. Le mémo, lui, n'est pas réalisé : le repli ne peut jamais se déclencher.
- 1-C est la position la plus stricte. 1-A peut l'incorporer en ajoutant une phrase : « A substantive criterion (an observable) is NOT POSABLE; 1-A is the only operative criterion. »

---

## 2. §2 : le gabarit des bras (Arm V / Arm P / Arm 0)

**Question de fond.** Ce que le bras P doit apparier dépend de la propriété qu'on isole.
- Si la propriété isolée est **le saut de rang (CM)**, la revue est explicite : P est un point **non CM** voisin, et X₄ n'est **pas** un bras P. X₄ est lui aussi un point CM de rang 20, c'est-à-dire un second point de type V.
- Si la propriété isolée est **le plancher en |D| (l'attracteur)**, X₄ est apparié sur tout ce qui est certifié sauf |D| :
  - `C6_SELECTOR_COMPARISON.json:result.families.{cooper_s7,cooper_s10}.SEL-D.class_number_h_D` = 1 et `points_on_curve_at_D` = 1 pour les deux familles ;
  - z = ∞ pour les deux ;
  - `SELECTED_K3_IDENTIFICATION.json:points[*].determined_by_discriminant_alone` = `true` pour les deux points z = ∞.
- Dans ce second cas, le contraste entre bras est décidé par l'arithmétique, ce qui le rend vide (brief du 09-27).

**Asymétrie à noter pour la règle « same protocol ».** `SELECTED_K3_DOSSIER.json:families.cooper_s7` a `shioda_inose_partner` (source `INOSE_MODEL_M7.json`) et `neron_severi_structure` ; `families.cooper_s10` n'a ni l'un ni l'autre. Le seul modèle explicite du dépôt est M₇-polarisé. Un calcul sur un modèle explicite ne peut donc pas encore être exécuté « with the same protocol » sur X₄.

### Option 2-A : la revue K3 à la lettre, figée comme texte, NON POSABLE (RECOMMANDÉE)

```text
**Arm template** (Arm V / Arm P / Arm 0 of the K3 review,
`docs/literature/external_reviews/FABLE51_K3_SELECTION_REVIEW_2026_09_21.md` l. 404–412; cited as a protocol, not as
evidence). For each surface S in {X₃ (selected), X₄ (paired control)}:
- Arm V(S): S itself, the rank-20 CM point of its family (z = infinity).
- Arm P(S): a nearby non-CM member of the same family, matched on every continuous quantity the model has, with no
  rank jump.
- Arm 0(S): a generic (non-CM) member of the same family, with the family's generic transcendental lattice as in its
  C2 certificate (`C2_cooper_s7_v6.json`, `C2_cooper_s10_v5.json`).
- Kill rule: if V and P cannot be matched, no claim.
X₄ is a second V-type point (also CM, rank 20), run in parallel with X₃; it is not Arm P.
**Status: NOT POSABLE** (briefs/EXTERNAL_REVIEW_FABLE51_AUDIT_AND_DIRECTIONS_2026_09_27.md §3 item 4: the design
needs an observable at a CM point; ledger item 4 / F5b; the lattice-only version is vacuous). No arm is run until a
PREDICTION v2 amendment under the pin protocol (ledger item 5, D12′) names an observable that T0 admits by its own
text, with the matching quantities and the threshold, under a git tag before any computation. Until then the only
operative arm rule is AM-10's: every checker-level computation that uses X₃ is run on X₄ with the same protocol.
```

- **Qui l'évalue :** personne aujourd'hui. Il n'existe ni observable, ni « continuous quantity » définie, ni checker d'appariement. Le seul élément opératoire, la règle d'appariement de AM-10, est déjà vérifié par `check_C6_selector_crossfamily.py`.
- **Conflits :** aucun. Le gabarit est figé comme texte et marqué non posable, comme le brief du 09-27 l'avait déjà décidé.
- **Pourquoi la recommander :**
  - Elle suit la source réelle du gabarit, que le brouillon croyait introuvable.
  - Elle garde le sens du mémo : X₄ est évalué en parallèle selon le gabarit.
  - Elle évite l'erreur de classer X₄ comme bras P.
  - Elle ne contredit pas la décision « Declined » déjà prise.
  - Elle dit exactement ce qui débloquerait le gabarit : une observable admise par T0 sous le protocole d'épinglage.

### Option 2-B : la lecture littérale du mémo (V = X₃, P = X₄, 0 = point générique)

```text
**Arm template:** Arm V = X₃ (selected; the attractor floor of |disc T|); Arm P = X₄ (paired control, matched on the
certified attributes h(D) = 1, one point on its modular curve, z = infinity, named by its discriminant alone; it
differs in the property under test, the |disc T| floor); Arm 0 = a generic (non-CM) member of each family, lattice as in its C2 certificate.
The property isolated is the attractor floor, not the rank jump. No observable is attached to any arm (ledger item 4).
```

- **Qui l'évalue :** les attributs appariés sont déjà dans les certificats cités plus haut. Aucun checker ne vérifie un appariement.
- **Conflits :**
  1. Le bras P de la revue (l. 406) est un point non CM sans saut de rang. Appeler X₄ « Arm P » est une relecture du gabarit qu'il faudrait déclarer.
  2. Sans observable, le contraste V/P est décidé par l'arithmétique (3 < 4). C'est un test qui ne peut pas échouer (règle permanente 1, et « vacuous » dans le brief du 09-27).
  3. L'asymétrie du dossier (aucun modèle explicite pour X₄) empêche d'appliquer le même protocole aux calculs sur modèle.

### Option 2-C : remplacer le gabarit

```text
**Arm template:** replaced. The selector's arms are AM-10's: X₃ selected, X₄ paired control, the same protocol on
every computation that uses the selected surface. The Arm V / P / 0 design (K3 review l. 404–412, l. 466) is kept
for laboratory and observable-level tests only, which enter through the pin protocol (ledger item 5, D12′).
```

- **Qui l'évalue :** `check_C6_selector_crossfamily.py`, qui existe.
- **Conflits :** aucun. C'est la forme la plus courte. Elle abandonne toutefois le lien explicite que le mémo fait entre X₄ et le gabarit, et le fait de le choisir revient à une décision T0 de remplacement, ce que D44′ prévoit (« or its replacement »).

---

## 3. Départage à N = 7, ou acceptation de deux surfaces

**Données.** `D3_FRICKE_FALLBACK.json:result.cooper_s7.fricke_fixed_elliptic_points` contient deux points.

| z | D0 | v | `points_on_X0n_star` | `gamma0_classes` | identification |
|---|---|---|---|---|---|
| `1/27` | −28 | [1, −1, 0] | 1 | 1 | `SELECTED_K3_IDENTIFICATION.json:points[2]` : T = [2,0,14], `number_of_classes` = 2, `determined_by_discriminant_alone` = `false` |
| `−1` | −7 | [2, −4, 1] | 1 | 1 | `SELECTED_K3_IDENTIFICATION.json:points[1]` : X₇, `determined_by_discriminant_alone` = `true` |

Ce sont aussi les deux lignes ex æquo de SEL-N dans cooper_s7 (`C6_CROSSFAMILY_SELECTOR.json:result.per_family[0].SEL-N.tied_rows`, mêmes vecteurs v). D'après l'audit F7 (`EXTERNAL_REVIEW_FABLE_2026_09_21_AUDIT.json`, clause F7), les deux ont h = 1.

AM-6 impose une règle dans tous les cas : quel que soit le départage adopté, les sorties des autres sélecteurs sont listées à côté (SEL-D → D = −3, SEL-N → les deux mêmes lignes, choix par hauteur de réseau → ⟨2⟩⊕⟨2⟩ dans s10).

### Option 3-A : départage par |disc T| minimal

```text
**Tiebreak at N = 7:** among the W₇-fixed points on the family curve, the one of minimal |disc T|. Listed beside it
(AM-6): the other W₇-fixed point, SEL-N's tie, SEL-D's pick.
```

- **Qui l'évalue :** les champs D0 du certificat D3. D'après ces champs, ce départage désignerait le point D0 = −7 (z = −1, X₇). C'est une lecture de champs, pas la sortie d'un checker : aucun checker n'applique ce départage, il faut en écrire un avec contrôles avant adoption.
- **Conflits :** aucun avec le ledger, mais le repli réutiliserait alors la quantité même du sélecteur qu'il remplace. Il ne serait plus indépendant du bras attracteur.

### Option 3-B : départage par div(v) minimal

```text
**Tiebreak at N = 7:** among the W₇-fixed points, the one whose algebraic class v has minimal divisibility div(v).
Listed beside it (AM-6): the other W₇-fixed point, SEL-N's tie, SEL-D's pick.
```

- **Qui l'évalue :** le champ `C6_SELECTOR_COMPARISON.json:result.families.cooper_s7.SEL-N.one_stated_tiebreak_minimal_div_v` donne v = [1, −1, 0], D = −28, `div_v` = 1. La note qui l'accompagne : « NOT part of SEL-N as defined; reported only to show what one natural tiebreak would give, for T0 to accept, replace or reject explicitly ». La valeur est calculée, mais pas comme une règle adoptée.
- **Conflits :** aucun avec le ledger. La quantité n'a pas de justification énoncée, et la surface désignée n'est pas déterminée par son seul discriminant (`determined_by_discriminant_alone` = `false`).

### Option 3-C : accepter deux surfaces (RECOMMANDÉE)

```text
**At N = 7 the fallback names two surfaces, not one:** the W₇-fixed points D = −28 (z = 1/27) and D = −7 (z = −1)
on X₀(7)* (D3_FRICKE_FALLBACK.json). No tiebreak is adopted. If the fallback is activated in cooper_s7, both are
run with the same protocol, and nothing downstream may treat either as "the" K3 of the program. A tiebreak, if ever
wanted, needs its own T0 text naming the extremised quantity, with the other selectors listed beside it (AM-6).
```

- **Qui l'évalue :** `check_D3_fricke_fallback.py`, qui existe avec 8 contrôles : `count` = 2, `ambiguous` = `true`.
- **Conflits :** aucun. Ce choix suit l'esprit de AM-10 (« a tie selects nothing ») et le jugement du propriétaire, « ambigu dès N = 7 ».
- **Pourquoi la recommander :**
  - Elle ne crée aucune quantité extrémisée nouvelle, ce que AM-6 soumettrait à son propre texte T0.
  - 3-A rendrait le repli dépendant de la quantité de l'attracteur.
  - 3-B repose sur une quantité que son propre certificat présente comme non adoptée et sans justification.
  - Les deux points sont chacun un point unique sur X₀(7)\*. Les garder tous deux est donc bien défini.

---

## 4. La courbe sur laquelle on compte les points fixes

**Notation.** Le dépôt écrit Γ₀(n)+ pour l'extension par Fricke seule. Conway–Norton écrit « N+ » pour Γ₀(N) étendu par **tous** ses Atkin–Lehner. D'où Γ₀(7)+ = Γ₀(7)\* et Γ₀(10)\* = Γ₀(10)+ de Conway–Norton, alors que Γ₀(10)+10 ne contient que W₁₀.

**Critère qui tranche.**
- Les coordonnées des familles sont des Hauptmoduln de Γ₀(7)\* et de Γ₀(10)\* (`T3_LEVEL_CONSISTENCY.json:results.cooper_s7.t1_certificate.verdict` = `GAMMA07PLUS_HAUPTMODUL`, `results.cooper_s10.t1_certificate.verdict` = `GAMMA010STAR_HAUPTMODUL`).
- Le sélecteur principal compte déjà son unicité sur X₀(n)\* (`points_on_X0n_star`).
- Sur X₀(N) lui-même, X₃ et X₄ ne seraient pas uniques : `CM_COMPLETENESS.json:families.cooper_s7.per_D[D=-3].gamma0_classes` = 2 et `families.cooper_s10.per_D[D=-4].gamma0_classes` = 2.

### Option 4-A : X₀(N)\* (RECOMMANDÉE)

```text
**Curve:** fixed points of W_N are counted on X₀(N)* = X₀(N)/⟨all Atkin–Lehner involutions⟩, the curve the family's
coordinate uniformises (T1): for N = 7, X₀(7)* = X₀(7)/⟨W₇⟩ (written Γ₀(7)+ in this repository, 7+ in Conway–Norton);
for N = 10, X₀(10)* = X₀(10)/⟨W₂, W₅, W₁₀⟩ (Γ₀(10)* here, 10+ in Conway–Norton; NOT Γ₀(10)+10 = X₀(10)/⟨W₁₀⟩).
This is the curve on which AM-8/AM-10 count uniqueness (CM_COMPLETENESS.json, points_on_X0n_star).
```

- **Qui l'évalue :** `check_D3_fricke_fallback.py`, qui existe. Résultat : à N = 7, deux points (`result.cooper_s7.count` = 2) ; à N = 10, un seul (`result.cooper_s10.count` = 1, D0 = −40, `points_on_X0n_star` = 1).
- **Conflits :** aucun. C'est la même courbe que pour le sélecteur principal.
- **Pourquoi la recommander :** c'est la seule courbe cohérente à la fois avec T1 et avec la façon dont AM-8 et AM-10 comptent l'unicité. Compter ailleurs rendrait X₃ et X₄ non uniques eux aussi.

### Option 4-B : X₀(N)

```text
**Curve:** fixed points of W_N are counted on X₀(N) itself (Γ₀(N)-classes).
```

- **Qui l'évalue :** aucun checker. `D3_FRICKE_FALLBACK.json:not_claimed` exclut explicitement les « fixed points of W_N on X_0(N) itself, beyond the Gamma0-class counts ». Les seuls nombres disponibles sont des comptes de classes : `result.cooper_s10.fricke_fixed_elliptic_points[0].gamma0_classes` = 2 pour D = −40. Un nouveau checker serait nécessaire.
- **Conflits :** incohérente avec AM-8 et AM-10, qui comptent sur X₀(n)\*. Sur X₀(N), X₃ et X₄ perdraient aussi leur unicité (`gamma0_classes` = 2, voir plus haut). Enfin, la coordonnée de la famille n'est pas une coordonnée sur X₀(N).

### Option 4-C : X₀(N)/⟨W_N⟩ (Fricke seul)

```text
**Curve:** fixed points are counted on X₀(N)+N = X₀(N)/⟨W_N⟩.
```

- **Qui l'évalue :** `check_D3_fricke_fallback.py`. Pour N = 7 cette courbe coïncide avec X₀(7)\* (brief D3, « the two notations agree »). Pour N = 10, `result.gamma0_10_plus_10.fails` = `true` : `area_over_2pi` = 3/2 contre `orbifold_euler_rhs` = 7/4 avec les ordres de s10. Ce n'est donc pas la courbe de cooper_s10. L'audit F6 le confirme.
- **Conflits :** inadmissible pour cooper_s10. À rejeter, sauf si le périmètre retenu (entrée 5) se limite à cooper_s7, et même alors 4-A dit la même chose plus proprement.

---

## 5. Le périmètre du repli entre familles (AM-10)

**Interaction avec l'entrée 1.** Avec 1-A, il y a deux façons d'échouer :
- **(i)** cooper_s7 est retiré par F1 (porte dure). Alors un repli limité à « la famille sélectionnée » est vide.
- **(ii)** (S) refuse alors que cooper_s7 reste dans le pool. La question de N = 7 (entrée 3) devient alors pertinente.

### Option 5-A : la famille sélectionnée seule (cooper_s7, N = 7)

```text
**Scope:** the fallback applies to the selected family only (cooper_s7, W₇ on X₀(7)*). cooper_s10 keeps no fallback role.
```

- **Qui l'évalue :** `D3_FRICKE_FALLBACK.json:result.cooper_s7`.
- **Conflits :** sans contrôle apparié, ce qui va contre AM-10 (« the same protocol on every computation »). Avec 1-A, le repli est vide sur la voie (i).

### Option 5-B : appariée, chaque bras prend le point de Fricke de sa famille (RECOMMANDÉE)

```text
**Scope (paired):** the fallback keeps AM-10's pairing. The selected arm is replaced by the Fricke point(s) of the
family that carried the attractor pick, the control arm by the Fricke point(s) of the control family, both counted on
X₀(N)* (cooper_s7: W₇, the N = 7 rule of §3; cooper_s10: W₁₀; at this tag one point, D0 = −40, per
`data/certificates/D3_FRICKE_FALLBACK.json` result.cooper_s10.fricke_fixed_elliptic_points). The fallback's candidates
are read from `D3_FRICKE_FALLBACK.json` re-emitted on the inputs that produced the failure verdict, never from the copy
at this tag. A family removed by a failing hard gate contributes no arm; if only one family remains, its Fricke
point(s) are run without a control, flagged UNCONTROLLED, and T0 is asked before anything downstream relies on them.
```

*Pourquoi la clause de réémission :* sur la voie (ii), (S) refuse parce que `CM_COMPLETENESS.json` ou `CM_POINTS_RHO20.json` a changé, et `D3_FRICKE_FALLBACK.json` lit lui-même `CM_COMPLETENESS.json` (voir son `inputs.sha256`). Les valeurs D3 figées à ce tag sont donc précisément celles que l'échec rendrait caduques.

- **Qui l'évalue :** `check_D3_fricke_fallback.py`, qui existe :
  - `result.cooper_s7.fricke_fixed_elliptic_points` : deux points, D0 = −28 et −7 ;
  - `result.cooper_s10.fricke_fixed_elliptic_points[0].D0` = −40, `points_on_X0n_star` = 1.
  - Il faudrait étendre le checker à 1-A pour savoir quel bras est retiré.
- **Conflits :** aucun. Cette option n'ordonne pas les familles et ne crée pas de quantité nouvelle.
- **Pourquoi la recommander :**
  - C'est la seule option qui garde la structure appariée imposée par AM-10.
  - Elle reste non vide sur la voie (i) : le point W₁₀ de cooper_s10 subsiste.
  - Elle n'introduit aucun ordre nouveau entre les familles.
  - Elle dit explicitement ce qui arrive quand un bras disparaît.

### Option 5-C : sélecteur de Fricke trans-familles (points de Fricke mis en commun, puis ordonnés)

```text
**Scope (cross-family):** the Fricke-fixed points of every Tier-A family are pooled on X₀(N)* and ordered by a named
extremised quantity, adopted by its own T0 text (an AM-10-style amendment); the first is the fallback's selected
surface, the next its control.
```

- **Qui l'évalue :** **aucun checker n'ordonne ce pool aujourd'hui.** Son résultat n'est donc pas donné ici (règle permanente 5).
- **Conflits :**
  - Il faut un nouvel amendement à C6 (AM-6 exige un texte T0 qui nomme la quantité).
  - Si la quantité est |D|, le repli redevient l'attracteur restreint aux points de Fricke.
  - L'ambiguïté à N = 7 subsiste, ou se résout par la même quantité.

### Tableau d'interaction (avec les recommandations 1-A, 3-C, 4-A, 5-B)

Les valeurs D0 ci-dessous sont celles de `D3_FRICKE_FALLBACK.json` à `b320b3d`. Après un échec, elles sont à relire dans le certificat réémis.

| voie d'échec (1-A) | ce que donne le repli |
|---|---|
| (ii) : (S) refuse, cooper_s7 reste dans le pool | bras sélectionné : les deux surfaces W₇ de X₀(7)\*, D0 = −28 et −7, ensemble (3-C). Contrôle : D0 = −40 sur X₀(10)\* |
| (i) : cooper_s7 retiré par F1, cooper_s10 passe | bras sélectionné : aucun. Point W₁₀ de cooper_s10 (D0 = −40) exécuté seul, marqué UNCONTROLLED, puis question à T0 |
| X₄ perdu ou échec sur les deux bras | « inconclusive » : pas de repli, escalade |
| passed (état au gel) | repli inactif |

---

## 6. Ce qui reste à faire au gel, quelle que soit l'option

1. Remplacer la phrase « template not found » de `SELECTOR.md` §2 par la référence à la revue K3 (l. 404-412, 466) et au brief du 09-27.
2. Si 1-A est retenue, écrire après le gel le checker combiné (S)+(H), avec ses contrôles négatifs, à partir du seul texte figé. Il n'existe pas aujourd'hui.
3. Si 5-B est retenue, étendre `check_D3_fricke_fallback.py`, ou ce nouveau checker, pour qu'il lise quel bras a été retiré.
4. Le gel se fait sous un tag git, avant tout calcul qui utiliserait X₃ comme « le » K3 (`SELECTOR.md` §4).

## Ce que cette note ne fait pas

Elle ne modifie aucun dépôt. Elle ne préfère aucune option à la place de T0 : les recommandations sont des propositions. Elle n'attache aucune observable à X₃, à X₄ ni à un point de Fricke (item 4 du ledger, F5b). Elle ne définit aucun score (D31′). Elle n'écrit aucun nombre qu'aucun certificat ne contient : les lectures de champs sans checker sont signalées comme telles (option 3-A).

*Generated-by: Claude (Opus 5.5), subagent, 2026-12-07 | Verified-by: the certificate fields quoted, read via `git show origin/main:` at K3 `b320b3d`; producer = verifier, not externally checked | Reviewed-by: T0 N*

*Contrôle de forme :* les blocs à coller ont été passés à `check_text()` du linter de langage de tier du dépôt (`stream3_mirror/scripts/check_tier_language.py`, lu par `git show`, exécuté hors dépôt) : 0 violation. Ce linter ne lit que le préambule et les sections résumé ; les blocs destinés aux §2-§3 de `SELECTOR.md` sont donc hors de son champ de toute façon.
