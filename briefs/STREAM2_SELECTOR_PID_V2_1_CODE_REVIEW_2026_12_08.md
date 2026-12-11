# Relecture adverse du code — P-ID v2.1 (commit `369f269`)

**Verdict : EXÉCUTABLE APRÈS LE TAG, APRÈS RÉPARATIONS LISTÉES**

**Date :** 2026-12-08 · **Pour :** T0 (Xavier) · **Lu à :** worktree `K3-DarkMatter-wt-selector-v2`, branche
`stream2/selector-proposal-v2-2026-12-08`, `369f269`. Rien n'est modifié dans les fichiers relus ; rien n'est commité.
**Objet :** `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_1_2026_12_08.md` (« le brief »), `checkers/check_pid_regression.py`
(« le checker », sha256 `0dbf3b94…8473`), `checkers/test_pid_regression_controls.py` (« les contrôles »),
`refs/pid_printed_equations.json` (« le fichier refs »), `data/certificates/PID_REGRESSION_CONTROLS.json`.
**Limite tenue :** rien n'a été lu par le lecteur, compté ou évalué sur un modèle de X₃ ou de X₄ (§5).
**Mes scripts et journaux** (hors dépôt) : `/home/callensxavier_gmail_com/.claude/jobs/31f1e8de/tmp/pid21_review/`,
noté `S/` ci-dessous. Python 3.10.12, sympy 1.14.0.

## 0. En six lignes

1. Le compteur est juste sur ce que j'ai pu recompter : six surfaces non candidates, mon propre code, 300 comparaisons,
   aucune différence (§3).
2. Le lecteur refuse plutôt qu'il ne devine ; je n'ai trouvé aucune ligne acceptée à tort parmi 4000 lignes
   synthétiques. Trois lectures silencieuses sont à déclarer ; aucune ne concerne la forme des trois lignes de bras (R8).
3. La ligne de commande refuse aujourd'hui, et je n'ai trouvé aucun nom de tag, répertoire ou lien qui l'ouvre tant
   que `SELECTOR.md` porte ses marqueurs. Mais le verrou est un objet transférable : une décision obtenue dans un
   autre dépôt ouvre `run_arms` (R2).
4. La branche « bras » de `main` tourne de bout en bout sur des remplaçants (je l'ai lancée dans une copie assainie).
   Elle ne calcule pas le verdict du §4 du brief et sort avec le code 0 quand une règle échoue (R1).
5. Les contrôles laissent passer 16 de mes 38 mutants, dont deux qui amputent la prédiction de RB (R4).
6. Tous les nombres du brief que j'ai comparés au certificat y sont (§3). F1 à F12 sont réparés ou déclarés (§3).

## 1. Constats

### R1 — bloquant — la branche « bras » n'applique pas le §4 du brief ni la règle d'appariement de `SELECTOR.md` §2

Constat fait dans une copie assainie (voir §5), verrou ouvert dans un dépôt bac à sable, les deux « bras » étant les
remplaçants E1m et NC4 :
```
python3 checkers/check_pid_regression.py --standin-arms --selector-tag sandbox-freeze --verify-source S/fakeR2 ; echo $?
  stored lines against the source files: verbatim
  primes good for the four models of this run: [5, 7, 11, 13, 17, 19, 29, …, 199] excluded: [23]
wrote …/PID_REGRESSION_ARMS.json
0
```
Dans ce certificat le second remplaçant a `verdicts = {G0: True, RA: False, RB: False}`. Le code de sortie est 0
(`main`, l. 1219 : `return 0` sans condition) et rien n'est imprimé sur les règles. Ce qui manque (journaux
`S/logs_cli_b4.log`, `S/run_arms_probe.py` et `S/logs_run_arms_probe.log`) :
- aucun champ « verdict du bras » (réussi / échoué / non concluant, brief §4 l. 197–199) ; il n'existe que
  `verdicts` par règle, et `"verdict": "G0 failed: nothing is counted"` quand G0 échoue ;
- N4′ (brief §5 l. 253, « la seule partie qui ne soit pas forcée ») est enregistré dans `refused_twist` et n'est
  jamais évalué : avec un δ carré mis à la place de 2, G0 l'accepte et rien ne le signale ;
- `family_line_reread.equal_to_built_twist` est enregistré et n'entre dans rien ;
- quand G0 échoue sur les deux bras, l'étiquette d'appariement des verdicts vaut `shared` (`None == None`, l. 847–849) ;
- `SELECTOR.md` §2 : « NOT APPLICABLE : […] the reason is stated in the certificate ». Le brief §6 déclare N4′ non
  applicable côté X₃ ; `pairing_labels` n'a aucune entrée pour N4′ ni pour la ligne de famille ;
- `candidate_inputs.equation` du bras X₄ ne cite que la l. 729 ; la l. 738, lue elle aussi, n'y est pas ;
- le certificat des bras ne porte ni le sha256 du fichier refs, ni celui de `SELECTOR.md`, ni le commit du tag, ni
  la racine donnée à `--verify-source`, ni le sha256 du certificat des contrôles.

Pourquoi bloquant : toute réparation faite après la première exécution change le `checker_sha` et oblige à relancer
les deux bras, résultats connus. Le brief §7.5 pose cette règle pour le lecteur ; elle vaut pour la forme du certificat.

Réparation. Calculer et écrire, par bras, le verdict du §4 ; y faire entrer N4′ (refus attendu) et l'égalité de la
ligne de famille comme contrôles ; code de sortie non nul sauf si les deux bras sont « réussi » ; imprimer les
verdicts ; ajouter les entrées NOT APPLICABLE avec leur raison ; déclarer la l. 738 ; ajouter les cinq empreintes
ci-dessus ; traiter à part le cas « G0 échoue des deux côtés ». Puis rejouer l'essai ci-dessus sur remplaçants.

### R2 — majeur, à réparer avant le tag — le verrou est transférable d'un dépôt à l'autre

`run_arms` (l. 818) et `model_from_entry` (l. 694) acceptent tout `GateDecision` dont `allowed` est vrai. Rien ne lie
la décision au `SELECTOR.md` du dépôt du checker. Démonstration (`S/logs_run_arms_probe.log`), copie assainie,
enregistrements par défaut de cette copie, c'est-à-dire les deux remplaçants :
```
gate computed on the checker's own SELECTOR.md: False            (brouillon du jour, 6 marqueurs)
gate computed on ANOTHER repository (gate_work/A, …): True
run_arms(doc, foreign_gate) with the default records -> {'SBX3': {'G0': True, 'RA': True, 'RB': True}, 'SBX4': {…}}
```
Dans le dépôt réel, les deux mêmes appels Python, sans modifier le code, sans toucher `SELECTOR.md` et sans tag,
liraient et compteraient les bras aujourd'hui. Je ne l'ai pas fait. `GateDecision(True, [])` construit à la main
passe aussi. Le contrôle A9b commité est dans ce cas : `pid.run_arms(doc, sb_gate, "0" * 64, specs=…stand_ins)`
(contrôles l. 401), verrou ouvert obtenu dans un bac à sable, lecteur et compteur réels, `doc` = le fichier refs
réel. Seul le mot-clé `specs=` le sépare d'une exécution sur les bras. La phrase d'en-tête des contrôles (l. 6–8,
« called only with a refusing gate and with the reader and the counter replaced ») est donc inexacte pour A9b.
Même remarque pour une copie de l'arbre avec un autre `SELECTOR.md` et un tag local : le fichier refs voyage avec.

Réparation. `run_arms` sans `specs` recalcule lui-même le verrou sur les constantes `SELECTOR` et `REPO` (ou
`GateDecision` porte chemin et sha256 du fichier lu, vérifiés à l'usage). Les remplaçants passent par une fonction
séparée qui refuse toute entrée de rôle « arm » et ne prend aucun verrou. A9b n'a alors plus besoin d'un verrou ouvert.

### R3 — majeur — RB peut passer sans rien prédire ; RA sur un seul premier

`rule_RB` l. 549 : `"pass": not mism`. `S/rule_tests.py`, comptages de non-candidats restreints à 𝒫₀ :
```
E1m: RA pass=True n_split=2 | RB pass=True designated=(2,0) n_predicted=0
K16: RA pass=True n_split=2 | RB pass=True designated=e=1 n_predicted=0
one split prime: {'pass': True, 'n_split': 1, 'n_pass': 1}
```
Le brief §2 dit que « le contenu de RB, ce sont les 19 autres premiers décomposés » ; le code n'exige aucun minimum.
Le cas se produit si le filtre de `run_arms`, jamais exécuté sur les bras, rend une liste courte.
Réparation. Enregistrer un plancher (nombre de premiers prédits, nombre de décomposés) dans le brief et le fichier
refs ; en dessous, verdict « non concluant ». Ajouter le contrôle.

### R4 — majeur — aucun contrôle n'atteint la prédiction de RB au-delà du premier premier prédit

Mutants (`S/mutate.py`, `S/logs_mutants.log`) : m18 (« seuls les trois premiers autres décomposés sont prédits ») et
m19 (« seulement p < 100 ») passent les 66 contrôles, et le certificat recalculé est identique au sha du checker près.
C5 n'altère que le premier décomposé hors 𝒫₀ (contrôles l. 211) ; les négatifs CN-B échouent tous dès le calibrage.
Le code actuel est juste sur ce point (`S/rule_tests.py`, suite synthétique égale à (0,0) jusqu'à 100 puis à (0,1) :
RB échoue en 109, 127, …), mais rien ne le garde. Passent de même : m15 (n_p = 0 accepté), m16 (RA sans premier
décomposé), m20 (RB « passe » quand un premier de 𝒫₀ est exclu).
Réparation. Altérer le dernier décomposé et un du milieu ; ajouter la suite synthétique ci-dessus ; RA sur
`{p: 2p}` et sur un ensemble sans décomposé ; RB sur K12 aux règles de ℚ(i) (5 exclu : refus attendu, observé).

### R5 — majeur — le mode « bras » ne dépend que de 20 des contrôles

Brief §7.3 : « contrôles du §5 (le mode "bras" ne démarre pas si l'un n'est pas conforme) ». `main` l. 1202–1205 ne
regarde que `all_controls_conform`. Ne sont pas exigés : le refus des lignes 684–686 (il entre dans le verdict du mode
par défaut, l. 1127, pas ici) ; les 66 contrôles ; l'identité du certificat stocké. Mutants m28 (branche de refus de
`main` retirée) et m29 (démarrage malgré un contrôle non conforme) passent les 66 contrôles : aucun n'appelle `main`.
Les contrôles sortent avec 0 quand X1–X3 sont sautés (`PID_R2_ROOT=/nonexistent` : « 62 ok, 0 FAIL, 3 skip », code 0).
Réparation. Le mode « bras » exige le refus du lecteur sur K27, relance les contrôles (ou vérifie un journal haché),
et refuse si l'un est sauté. Un contrôle exécute `main` sur remplaçants dans une copie assainie, comme en R1.

### R6 — mineur — G0 accepte, pour la ligne lue elle-même, tout multiple carré de l'équation enregistrée

Brief §1 : le lecteur « rend, pour la ligne de S08, l'équation enregistrée ». `run_pair` l. 781 applique la même
tolérance aux deux modèles. Remplaçant, entrée E1m4 (4 × l'enregistrée) : `G0 {'0': (True, '4'), '1': (True, '36')}`,
verdicts tous vrais, étiquettes (0,0) et (0,1) au lieu de (2,0) et (2,1). Le rapport est dans le certificat ; il
n'entre dans aucun verdict. Réparation : exiger le rapport 1 sur M_S et le facteur enregistré sur M_S′.

### R7 — mineur — verrou : marqueurs littéraux, tag quelconque, environnement hérité

`S/gate_tests.py`, `S/logs_gate_tests.log`. Ce qui tient : `SELECTOR.md` du jour refusé avec chacun des 50 tags du
dépôt ; `HEAD`, un nom de branche, `../heads/…`, `x/../../heads/main`, `-n`, chaîne vide : refusés ; fichier modifié
après le tag, fins de ligne changées, git absent, répertoire qui n'est pas un dépôt : refusés ; lancement depuis un
autre répertoire ou par un lien symbolique : le checker lit le `SELECTOR.md` de son propre dépôt.
Ce qui ne tient pas :
- onze formulations de brouillon sur douze passent dès que « freeze Y » figure quelque part : titre « DRAFT, not
  frozen », « **Status:** DRAFT », « stays a draft », « no tag yet », « freeze: N » avec « freeze Y » cité plus bas,
  pied de page recoupé (« freeze » en fin de ligne). La phrase du brief §7.1 « Si le fichier gelé est rédigé
  autrement, le verrou refuse » ne vaut que pour l'absence de « freeze Y » ;
- « reading of this text N » reste dans le texte gelé des contrôles (A3) et n'est pas regardé ;
- tout tag convient, y compris un tag de version posé pour autre chose, ou un tag sur un objet arbre sans commit ;
- `GIT_DIR` pointant vers un autre dépôt, ou un faux `git` en tête de `PATH`, ouvrent le verrou pour un fichier gelé
  jamais commité. Il faut dans les deux cas un `SELECTOR.md` sur disque sans marqueur : c'est la vraie clef.
Réparation. Convention de nom pour le tag de gel, tag annoté, auteur et commit du tag écrits dans le certificat ;
environnement nettoyé des variables `GIT_*` ; exiger aussi « reading of this text Y » ; corriger la phrase du §7.1.

### R8 — mineur — lecteur : trois lectures silencieuses, deux refus contrôlés pour une autre raison

`S/reader_tests.py`, `S/logs_reader_tests.log` (59 lignes adverses ; 4000 lignes aléatoires comparées à une évaluation
directe : 4000 lues juste, 0 fausse).
- `y 2 = x3 + 33 t` est lu a₆ = 33 t : une puissance d'une constante aplatie (3³) est lue comme un nombre à
  plusieurs chiffres. `22 33 t` est refusé (deux nombres de suite).
- `y 2 = x3 + t5   (2)` est lu a₆ = t⁵ : tout `(chiffres)` après trois espaces est pris pour un numéro d'équation.
- Le lecteur ne regarde pas les lignes voisines : un exposant remonté sur la ligne du dessus (c'est le cas de K27,
  l. 684) ou une suite d'équation sur la ligne du dessous seraient perdus sans refus. K27 est refusé pour une autre
  raison. Pour les trois lignes de bras, lu comme texte : les lignes 728, 730, 751 et 753 sont vides (empreinte de
  la chaîne vide dans `hash_only`), ainsi que 737 et 739 dans la couche texte.
- R4, cas « digit after a variable and a space, then a factor » (`y 2t = …`) : refusé aussi quand la règle est
  retirée (mutant m03), parce que y² a alors le coefficient t. Cas « text after the equation » : ne couvre pas un
  champ entre parenthèses (m04). Aucune ligne des contrôles n'a de signe moins en tête de membre ou de parenthèse (m01).
- Jugé à la lecture, sans les donner au code : les lignes 729, 738 et 752 n'ont ni nombre à plusieurs chiffres, ni
  chiffre isolé, et leurs caractères hors ASCII sont ceux de l'alphabet du lecteur (U+2212, U+03B4, U+2208, U+2217,
  vus par `cat -A` sur la couche texte). Leur acceptation reste à constater après le tag. Sur les bras, une erreur
  de lecture est arrêtée par G0, sauf si elle multiplie la case par un carré (R6).
Réparation. Dire ces limites au §2 du brief ; refuser un nombre de plus d'un chiffre sur une ligne imprimée, ou
l'enregistrer ; exiger que les lignes n − 1 et n + 1 soient vides ; trois lignes de contrôle : `y 2 = x3 + t 2x`,
`y 2 = x3 + t5     (t + 1)`, `y 2 = x3 + (− t + 1)2 x`.

### R9 — mineur — valeurs tapées qui se substituent à des valeurs calculées ou enregistrées

- `AUDIT_DATE = "2026-12-08"` (l. 95) : le certificat des bras, émis après le tag, porterait cette date.
- `calibration_primes` de l'enregistrement est recopié dans `candidate_inputs` (l. 844) ; `rule_RB` utilise
  `SIDES[side]["calibration"]` (l. 538). Enregistrement mis à [19, 31] : `rule_RB used: [7, 13]`.
- Le certificat des contrôles contient le sha256 de `SELECTOR.md` et la liste des marqueurs. Une ligne ajoutée à
  `SELECTOR.md` : `--check` sort avec 1. Il est dans le bloc de régression de `TODO.md` (l. 540).
- Les équations y sont écrites par `sympy.factor` ; la version de sympy n'est pas enregistrée.
Réparation. Date lue à l'exécution ; `chk` d'égalité entre l'enregistrement et `SIDES` ; sortir de la comparaison
`--check` le bloc du verrou, ou le dire dans `TODO.md` ; enregistrer les versions.

### R10 — mineur — contrôles : arrêt par exception, et `--check` ne distingue rien

- Contrôles l. 217 : `pid.rule_RA(S, 4)["n_p"][p_t] ** 2` lève `TypeError` dès que RA échoue déjà sur K16. Mes
  mutants m09, m10, m11 et les mutants m02, m29 de l'auteur s'arrêtent ainsi, après quelques lignes FAIL ; le groupe
  A (le verrou) n'est alors pas évalué dans cette exécution. m37 (le mien) et m20 (de l'auteur) s'arrêtent à
  l'import, sans aucune ligne FAIL (`KeyError`).
- Avis demandé : un arrêt par exception vaut arrêt, le code de sortie est 1. Il n'est pas acceptable comme état
  final : le rapport est tronqué et la cause n'est pas nommée. À réparer par un FAIL explicite.
- `--check` sort avec 1 pour tout mutant, parce que le certificat contient le sha256 du checker. J'ai donc comparé
  les certificats recalculés hors ce champ (`S/mutants_certdiff.py`).

### R11 — mineur — clauses de G0 jamais exercées seules

m22 (coefficients hors case non comparés) et m23 (proportionnalité non vérifiée) passent les 66 contrôles ; seules
les listes `reasons` du certificat changent. m24 (dénominateur du rapport non testé) ne change rien du tout.
Les clauses « signature » et « minimal » sont impliquées par l'égalité des coefficients : à l'exécution elles
comparent la signature tapée à la main (reprise de v2) à celle du modèle lu, pas la ligne à autre chose.
Réparation. Trois cas : même signature et a₂ = t² ajouté ; `t4 (t + 2)3` (refusé aujourd'hui, observé) ; rapport 4/3.

### R12 — mineur — autres survivants

m12 (filtre des premiers réduit aux ordres de Δ, c₄ et c₆ ignorés) : mêmes exclusions sur les seize surfaces.
m33 (`equal_to_built_twist` toujours vrai) : DRY-RUN ne lance pas la ligne de famille avec un autre δ. m21 (pgcd sur
les cinq premiers n_p) : mêmes g. m26 (toute révision acceptée à la place d'un tag) et m27 (espaces ignorés dans la
comparaison au tag) : aucun contrôle ne donne un nom de branche. m34 (rôles de 2 et 3 échangés dans les neuf
étiquettes) passe les 66 contrôles ; le certificat change en 119 endroits : les étiquettes désignées ne sont fixées
que là. C1 partage `_fibre_values` avec `S_p` (déclaré) ; mon recomptage ne le partage pas.

### R13 — note, pour T0 — ce qui est déjà écrit sur les bras, et d'où cela vient

Cherché dans le certificat : 38 chaînes mentionnent un bras, toutes des libellés ; `arms.X3` et `arms.X4` valent
`not_run_before_tag` sur sept champs ; les seize surfaces de `result.surfaces` sont les non-candidats. Aucun S_p,
aucune étiquette désignée, aucun g, aucune liste de premiers pour un modèle de bras.
Ce qui est stocké :
1. fichier refs, `printed` : les trois lignes verbatim (l. 729, 738, 752) ;
2. fichier refs, `registered_pairs.arms` : les deux équations **tapées** en listes de coefficients, hors de la
   garde de rôle (la garde protège la lecture des lignes, pas ces listes) ; le facteur de torsion ; la matrice de T ;
   la **signature tapée**, trois triplets par bras, évaluée à la main dans v2 (v2 l. 90, « C, à la main ») ; δ = 2 ;
3. brief §2 l. 86–88 : ces signatures place par place, et les réseaux de racines, groupes de Mordell–Weil et T
   repris de SZ ; brief §1 : « aucun premier exclu » (v2 l. 102, « Attendu à la main : aucun exclu ») et « mauvaise
   réduction en 2 seulement » (lecture de RT F5) ; brief §4 l. 175–176 : l'éclatement en t = −1 fait à la main par RT ;
4. v2 l. 75–78, inchangé : des valeurs n_p de deux modèles sur ℚ de X₃, tirées des traces imprimées dans S06 ;
5. certificat, `character_tables` : les neuf et quatre suites dont, d'après les énoncés cités au brief §1, la suite
   de chaque bras est l'une. Calculées sans surface, depuis deux courbes elliptiques à CM.
Les points 2 à 4 sont des évaluations à la main sur les candidats, antérieures au tag. Le brief les déclare (§1,
« Connu d'avance ») et renvoie la question à T0 ; je n'ai rien à y ajouter, sinon que le point 2 est lisible par
une machine. Je n'ai pas vérifié que les listes tapées sont les développements des lignes imprimées (limite 1).

### R14 — note, pour T0 — item 10 du ledger

Les cinq fichiers relus ne contiennent aucun symbole de type de fibre (recherche par motif : aucun résultat). Le
brief l. 87 donne, pour chaque bras, une somme de réseaux de racines à côté des ordres par place de la l. 88 : la
correspondance se lit d'une ligne à l'autre. Si l'item 10 le permet : à T0. v2 l. 253 et RT F11 sont inchangés.

### R15 — note — le journal de mutation de l'auteur

`…/tmp/pid21/mutate.log` (09:55) porte sur un checker qui diffère du commité par trois blocs (`tier`, `asked_with`,
verrou du certificat dans `main`). J'ai relancé les trente définitions sur le checker commité, dans la copie
assainie (`S/logs_author_mutants_rerun.log`) : 30 arrêtés, 0 survivant, 3 par exception, dont 1 sans ligne FAIL. La
phrase du brief est exacte. Les exécutions de l'auteur pointaient sur le fichier refs réel par lien symbolique ; ses
mutants m03 et m04 ouvraient le verrou ou retiraient la garde. Lu dans le code : les lignes de bras n'ont été
atteintes que sous les fonctions `boom` des contrôles, qui lèvent avant toute lecture. À l'avenir, muter sur un
fichier refs assaini.

## 2. Mutants

38 mutants, tous différents de ceux de l'auteur sauf m11 (son m29), lancés dans la copie assainie ; base m00 :
« 66 ok, 0 FAIL, 0 skip ». « Survit » = les contrôles sortent avec 0 **et** le certificat recalculé est identique
hors `checker_sha256`.

| Issue | Mutants |
|---|---|
| Survivent (16) | m01 moins en tête lu plus · m03 chiffre espacé toujours exposant · m04 champ entre parenthèses après trois espaces écarté · m12 filtre sur ord Δ seul · m15 RA accepte n_p = 0 · m16 RA sans premier décomposé · m18 RB prédit trois premiers · m19 RB prédit p < 100 · m20 RB passe si un premier de 𝒫₀ est exclu · m21 pgcd sur cinq n_p · m24 G0 sans test du dénominateur · m26 toute révision vaut tag · m27 comparaison au tag hors espaces · m28 `main` sans branche de refus · m29 `main` démarre malgré un contrôle non conforme · m33 drapeau de la ligne de famille constant |
| Passent les 66 contrôles, certificat différent, verdict toujours CONTROLS_CONFORM (3) | m22, m23 (clauses de G0) · m34 (étiquettes) |
| Arrêtés par des lignes FAIL (12) | m02, m07, m08, m13, m17, m25, m30, m31, m32, m35, m36, m38 |
| Arrêtés par refus au chargement (3) | m05, m06, m14 (« the checker refused its own registered inputs ») |
| Arrêtés par une exception Python (4) | m09, m10, m11 (`TypeError`, contrôles l. 217, après des FAIL) · m37 (`KeyError` à l'import, aucun FAIL) |

Les gardes tiennent : m30 (rôle « arm » ignoré) est arrêté par A10 et A12, m31 (garde de `run_arms` retirée) par A11,
m32 (premiers non communs) par A9b. m07 et m08 (mauvais indice à l'infini pour a₆, a₄) sont arrêtés grâce à K16
tordue par 2, seule surface dont a₄ et a₆ atteignent les degrés 8 et 12.

## 3. Vérifié, et qui tient

- **H, reproductibilité.** Dans le dépôt, codes de sortie lus directement :
  `python3 checkers/check_pid_regression.py --check` → 0 ; `python3 checkers/test_pid_regression_controls.py` → 0
  (« 66 ok, 0 FAIL, 0 skip »). `--check` → 0 avec `PYTHONHASHSEED` = 0, 1, 12345, depuis `/tmp`, et avec
  `--verify-source` (« verbatim »). Deux écritures du certificat dans la copie : même sha256. La ligne de
  `refs/MANIFEST.md` porte le sha256 du fichier (`bc44b519…628a`), une seule ligne à ce nom.
- **D, compteur.** `S/indep_count.py`, sans importer le checker, équations tapées par moi sous forme homogène, fibre
  à l'infini = le point (1 : 0). D11, K27, K16, NC4, K12, E1m : énumération de P² sur chaque fibre aux premiers ≤ 23,
  et comptage par table de racines carrées aux bons premiers ; 300 comparaisons avec le certificat, 0 différence.
  Mes comptages redonnent les lignes 11, 27, 16 de S05 aux 13, 14, 14 premiers imprimés. `S/indep_labels.py` : K27,
  K12, E1m, K16 égalent les suites tirées des courbes à CM aux 21 décomposés ; NC4 égale le produit de traces aux 43.
  `S/indep_primes.py` : ordres de Δ par décomposition sans carré, neuf surfaces ; premiers où ils changent = exclus
  du certificat (11, 5, 23, 7, rien ailleurs). p = 2, 3 : hors de portée (`P_MIN = 5`).
- **C, lecteur.** Voir R8. La ligne 670 lue par le lecteur et l'équation de K27 tapée sont celles de l'image de la
  page 12, que j'ai regardée.
- **E, règles.** RA et RB sont celles du brief §4. Rien n'est ajusté : étiquettes fixées d'avance, traces de
  Mordell–Weil enregistrées. Le calibrage ne peut pas échouer après RA, comme le brief le dit : 9 paires sur 9 et 4
  sur 4 désignent une étiquette. RC n'entre dans aucun verdict de bras ; g ne sert qu'aux contrôles sur non-candidats.
  G0 : refus du signe −1, du facteur 2, d'un translaté, d'un polynôme non proportionnel (observés).
- **A, chemins sans verrou.** Entrées de rôle « arm » (remplaçants, copie assainie), lecteur remplacé par une
  fonction qui lève : `model_from_entry` sans verrou, avec un objet quelconque, avec un verrou refusant ;
  `count_surfaces` ; entrées dérivées dont `operation.of` pointe sur une telle entrée, y compris à deux niveaux ;
  `run_pair` sans verrou ; `run_arms(None)` et avec un faux objet : tous refusés. `reader_controls` ne lit que
  `K27_TEXTLAYER` ; `verify_source` et `load_refs` ne font que hacher et comparer du texte.
- **G, nombres du brief.** Comparés au certificat par script : 44 premiers, 21 et 21 décomposés, exclusions, CP-11
  (13), CP-27 (14, 21, 23 inertes nuls, 0 sur 21 sans le terme), CP-16 (14, 21), ancrages (6 et 7), g par étiquette,
  CB et consultation, CN-A (1, 1, 0 ; p = 163, 17), CN-E (9, dès 7), CL-H1, DEMO-RC, décalage (0, 1), c = 2 → (2, 3),
  G0-EQ (12), IDENT (8), NC4-CLOSED (43), K12 = E1m (43), K12 tordue par −1 (9 sur 21), 19 prédits, 963 comparaisons
  sur 13 surfaces, 19 lignes refusées, 66 contrôles. Aucun écart.
- **G, F1 à F12.** F1 : RC est un enregistrement dans le code, CN-C renommé, deux paires enregistrées. F2 : option
  (a) dite au §4. F3 : lecteur, checker, contrôle sur la l. 670, RB « calibrer puis prédire » ; les cinq nombres
  autrefois sur la sortie standard sont dans le certificat. F4, F5, F6, F7, F8, F10, F12 : dits, et F4, F8 calculés
  (IDENT). F9 : déclaré, non réparé (les trois pas de K12 ne sont toujours dans aucun script). F11 : la chaîne n'est
  pas recopiée dans v2.1 ; v2 est inchangé.

## 4. Ce que je n'ai pas vérifié

- La lecture des trois lignes de bras par le lecteur, l'égalité entre les listes tapées et les lignes, les signatures
  tapées des bras : dus après le tag (limite 1).
- Le refus de `--arms` par la ligne de commande dans le dépôt réel : non lancé (limite 1). Lancé dans la copie
  assainie, drapeau renommé (§5) ; sur le dépôt réel, `arm_gate` appelé seul.
- Pas de Sage ni de PARI : que (0,0) et e = 1 soient les formes de niveau 27 et 16 au-delà des premiers imprimés ;
  les dérivations de K12 et K16 (réseaux, d) ; ρ = 18 pour NC4 (j'ai seulement recalculé j et le produit de traces).
- La formule S_p = t_p + p·Tr, « bon pour la fibration ⇒ bonne réduction », H1, H2, les énoncés de S08, S06, SZ.
  Lu dans S08 : l. 664–694, 724–760 et l'image de la page 12, rien d'autre.
- La partie c₄, c₆ du filtre des premiers : aucun cas où elle seule exclut (m12).
- sympy (factorisation modulo p) est pris tel quel. Aucun mutant des contrôles eux-mêmes, aucun mutant combiné.
- Le reste du bloc de régression de `TODO.md` : non lancé.

## 5. Rien n'a été calculé sur les bras : comment je le sais

- Je n'ai jamais passé `--arms`. Dans le dépôt, le code relu n'a tourné que par trois commandes : `--check`, les
  contrôles commités, `--check --verify-source`. S'y ajoutent `arm_gate` appelé seul sur le `SELECTOR.md` réel (il
  ne lit que ce fichier et git), des empreintes, et la lecture du fichier refs et du certificat comme données. Les contrôles appellent `model_from_entry`, `run_arms` et
  `count_surfaces` sur les noms de bras pour constater le refus, lecteur, compteur et signature remplacés par des
  fonctions qui lèvent ; `--verify-source` hache les lignes 729 et 752.
- Tout le reste a tourné dans `S/sbx*`, copies **assainies** par `S/build_sandbox.py` : les trois lignes de bras y
  sont remplacées, par indice et sans être lues, par des lignes de E1m, NC4 et sa famille ; `registered_pairs.arms`
  y est remplacé par les deux remplaçants ; une fausse racine R2 porte les mêmes lignes. Vérifié avant chaque
  usage : `grep -c` des deux membres de droite des bras dans le fichier refs de la copie rend 0.
- La branche « bras » de `main` a été lancée dans cette copie seulement, drapeau renommé `--standin-arms` dans la
  copie du checker. Les « bras » y sont E1m et NC4.
- `S/indep_count.py`, `indep_primes.py`, `indep_labels.py` ne contiennent que D11, K27, K16, NC4, K12, E1m, NC1,
  NC2, NC3, tapés par moi ; ils lisent dans le dépôt le certificat et les lignes de la Table 1 de S05.
- À la main : j'ai lu les trois lignes comme du texte (suite de jetons, caractères, lignes voisines) et compté les
  entrées des listes tapées. Aucun développement, aucun discriminant, aucune signature, aucun comptage.
- À déclarer : en lisant v2 l. 77, j'ai rapproché de tête une valeur n_p qui y est imprimée d'une case de la ligne 27
  de S05. Ce rapprochement porte sur deux nombres déjà imprimés ; il n'est repris nulle part ici.

Generated-by: Claude (Fable 5.2), reviewer subagent | Verified-by: none (producer of the review = its only checker) | Reviewed-by: T0 N
