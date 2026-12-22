# Consigne Antigravity (Gemini) — vérification V2b : résultats F42, F40-a1/F35 et Lean Q5

Version 1 — 21 décembre 2026. Propriétaire : Xavier « Xav » Callens, SocrateAI Lab.
Dépôt : `xaviercallens/SocrateAI-Scientific-FrustratedOptimality`.
Suite de `CONSIGNE_ANTIGRAVITY_V2_2026-12-20.md` (les règles de la section 0 y sont reprises à l'identique). Cette consigne ne couvre que les résultats **nouveaux du 21 décembre**. Ce qui a déjà reçu une V2 (F41, T-691b, le **vérificateur** de F42, F30, damier, triangulaire) n'est pas à refaire.

## 0. Rôle et principe

Tu es le **vérificateur V2**. Les résultats ont été produits et filtrés (V1) par des modèles de la famille Claude, sur une autre machine. Ta valeur : **un autre modèle, une autre machine, tes propres chiffres avant de voir ceux du producteur**.

Règles non négociables :

1. **Producteur ≠ vérificateur.** Tu ne corriges ni ne « répares » le code du producteur. Si ça casse, tu rapportes tel quel.
2. **Aucune promotion de palier.** Verdicts permis : `confirmé / confirmé partiel / écart / non exécuté`. Les paliers (A, B, C, X) restent proposés ; seul Xav les pose.
3. **Ordre aveugle.** Pour chaque résultat : (a) lire le PREREG et le code, (b) calculer et **écrire tes chiffres dans ton rapport**, (c) seulement ensuite ouvrir `RESULT.md` du producteur et comparer. Note l'heure de chaque étape.
4. **Aucune écriture sur `main`, aucun contact extérieur, aucune publication.** Tu livres un dossier ; Xav le committe.
5. **Ne modifie jamais un fichier `PREREG*`.** Lecture seule.
6. **Résultats négatifs inclus**, jamais effacés.
7. **Déclare l'assistance IA** : modèle, version, outil, date, machine.
8. **Le moteur de recherche Rust (`torus`) n'est pas digne de confiance** : il ne fait que proposer un arbre de boîtes. Seul le vérificateur Arb compte, et **tu dois aussi vérifier le vérificateur par une voie indépendante** (voir P-B).

## 1. Mise en place

1. `git clone`, `git fetch --tags`. Note `git rev-parse HEAD`. Le commit de la certification Lean complète est `e722183`.
2. Note : OS, CPU, RAM, versions de Lean, Mathlib (`lake-manifest.json`), Rust, Python, python-flint (Arb), mpmath.
3. Vérifie `SHA256SUMS` du dépôt (`sha256sum -c`). Un écart est rapporté.
4. Les noms du dépôt font foi. Si une commande de reproduction manque ou échoue, cherche la colonne « Reproduire » de `RESULTS_LOG.md` et le `README` de l'expérience ; sinon écris « non reproductible tel que documenté » avec l'erreur exacte. N'invente pas de commande.
5. **Piège R-4 (connu)** : des points de reprise versionnés peuvent court-circuiter un rejeu naïf. Rejoue **dans un dossier propre**, sans `verdicts/` ni `certs/` préexistants, et dis que tu l'as fait.
6. Compile le moteur : `cd rust/frustopt && cargo build --release --bin torus`. Python du vérificateur : `python3 -I`, avec python-flint.

## 2. Périmètre, dans l'ordre

### P-A. Lean : relecture de `Q5.lean` et certification complète (rapide, à faire d'abord)

Fichiers : `lean/ArgBound/Q5.lean` (théorème `q5_ne_zero_arctan`), `OnePrime`, `Criterion`, `TailInt`, et la sortie `experiments/F42_smooth_torus/E1/lean_certify_output.txt` (16 fichiers).

1. `bash repro/lean_certify.sh` : code de retour, durée par fichier, `#print axioms` (seuls `propext`, `Classical.choice`, `Quot.sound` acceptés ; tout `sorry`, `axiom`, `native_decide` est un **écart**).
2. **Audit de fidélité de l'énoncé.** Recopie l'énoncé de `q5_ne_zero_arctan` et dis en une phrase s'il affirme ce que le journal affirme : ½(1+3·5^−s)ζ(s)+½L(χ₅,s) ≠ 0 pour Re s > 1 **sous** l'hypothèse A(σ) < π écrite avec arctan.
3. **Test de non-vacuité (leçon de VR-02 / R9).** La première version exigeait une hypothèse en arcsin qui était **fausse** aux seuils de F18. Vérifie par un calcul Arb ou mpmath indépendant que l'hypothèse arctan A(σ) < π est **vraie** aux seuils certifiés par F18 (demi-plan Re s ≥ 1,1323 pour q = 5). Si elle est fausse ou non vérifiable, c'est un écart majeur.
4. Même contrôle pour les autres fichiers de la liste : liste les hypothèses explicites de chaque théorème principal et dis si elles sont des hypothèses (acceptable) ou des axiomes (écart).
5. Compile sur la version de Mathlib du manifeste, pas une version flottante.

### P-B. F42 — le résultat, pas seulement le code

**Contexte.** PREREG figé au tag `prereg/F42`, addenda `prereg/F42-a1`, `-a2`, `-a3` (le vérificateur a déjà reçu une V2 : reject → corrigé → accept_with_notes). Le journal annonce : CsCl, 11 bandes sur 11 certifiées (aucun zéro pour Re s ≥ 2,310) ; blende, seules [2,200 ; 2,210] certifiées, les six bandes [2,170 ; 2,200] en échec. Le run complet a duré environ 17 h sur la machine du producteur : **tu ne le refais pas en entier**.

Premier geste : vérifie que le sha256 de chaque PREREG et addendum correspond à celui du journal. **Écart de sha = arrêt et rapport immédiat.**

Fenêtre minimale exigée (écris « fenêtre réduite » dans le rapport ; le verdict est alors `confirmé partiel`, jamais `confirmé`) :

| Bande | Matériau | Attendu |
|---|---|---|
| [2,360 ; 2,365] | cscl | certifiée |
| [2,335 ; 2,340] | cscl | certifiée |
| [2,310 ; 2,315] | cscl | certifiée (la plus longue : environ 650 000 nœuds ; si trop long, « non exécuté, temps estimé X ») |
| [2,205 ; 2,210] | zns | certifiée |
| [2,195 ; 2,200] | zns | **échec attendu** (marge négative d'environ −2·10⁻⁵) |

Commande par bande (tirée de `E1/run.sh`, remplacer `<mid>`, `<s1>`, `<s2>`) :

```
torus <mat> 13 20000 <mid> <mid> 0.1 20000000 <pad> <outdir>/certs smooth o2
python3 -I experiments/F42_smooth_torus/E1/check_cert42.py <mat> <outdir>/certs/cert_<mat>_<mid>.json <s1> <s2>
```
avec pad 0,006 (cscl) et 0,004 (zns).

Puis :

1. Rejoue la **porte des 9 mutants** (`E1/mutants.py`) et les trois contrôles sur le certificat de la bande haute (`--plant`, `drop_leaf`, `--sound`). Rapporte chaque ligne.
2. **L'échec compte autant que le succès.** Pour [2,195 ; 2,200] zns, confirme que le vérificateur dit bien « non certifié » avec une marge négative, et que **toutes** les bandes plus basses échouent comme annoncé. Un échec du producteur non reproduit (la bande passe chez toi) est un écart à analyser, pas une bonne nouvelle.
3. Rappelle dans le rapport ce que le journal divulgue : les bandes ont été choisies après une exploration en flottant (non à l'aveugle).

**Réimplémentation indépendante partielle (le vrai test).** Sans lire `check_cert42.py` avant d'avoir écrit la tienne :

- à partir de la définition mathématique dans le PREREG, calcule **indépendamment** (mpmath, précision déclarée) la **marge de slack** pour la bande cscl [2,360 ; 2,365] : partie non lisse, queue Z³, terme E de variation en σ. Compare à `slack = 0,0721503` annoncé ;
- vérifie, sur au moins 200 points aléatoires du tore (et quelques points de σ dans la bande), que |Z_S| est bien **au-dessus** du slack annoncé, ou signale tout point où il ne l'est pas ;
- échantillonne la fonction complète Z(s) sur une grille dense de la bande (σ de 2,31 à 2,365, t sur une fenêtre raisonnable) avec un N de troncature plus grand, et dis si un zéro approché apparaît (il ne doit pas y en avoir). Un échantillonnage ne **certifie** rien : écris-le.

### P-C. F40 (addendum 1) et F35

Tags : `prereg/F40`, `prereg/F40-a1`, `result/F40-a1`, `prereg/F35-pred`. Fichier : `experiments/F40_beat_outofsample/RESULT.md`.

Historique à connaître : F40 a d'abord rendu **NO VERDICT** (le contrôle planté C2 donnait un enroulement de 2,0000 au lieu de 1 ; diagnostic du producteur : le témoin g = Z + ε·1,3^(−s) avait un second zéro dans G13). L'addendum 1 remplace le témoin par **C2b : g = Z·(s−s₀)/(s−s₁)**, gelé avant le run. C'est donc **un changement de conception après un échec** : dis-le comme tel.

1. Vérifie les sha256 des PREREG et de l'addendum, et que l'ordre des dates (gel du C2b avant l'exécution) est cohérent avec l'historique git.
2. Lis la définition du contrôle et dis, **par le calcul**, si g = Z·(s−s₀)/(s−s₁) ajoute bien **exactement un zéro** (en s₀) et un pôle (en s₁) dans la région testée selon les positions choisies : vérifie que s₀ est dans G13 et s₁ **en dehors** ; sinon l'enroulement attendu n'est pas +1.
3. Compte les zéros de Z indépendamment (principe de l'argument à pas adaptatif, mpmath ou python-flint, méthode **différente** de celle du producteur) dans les bandes annoncées sur 11,1·T₂ < t ≤ 16,1·T₂ : G11 à G15 sans zéro, **un seul zéro en B14**. Écris ton décompte avant d'ouvrir `RESULT.md`.
4. F35 : lis la règle du PREREG, vérifie que W = 1 est bien dans {1..4} selon ta propre lecture, et que la valeur prédite 2,33 est celle du fichier figé.
5. Ne conclus pas « confirmé » si ta fenêtre est plus petite : `confirmé partiel`. Rappelle que « prédiction non réfutée » ne signifie pas « confirmée » et que la fenêtre contient un seul zéro.

### P-D. Hors périmètre (ne pas vérifier, ne pas citer comme vérifié)

- Toute affirmation sur 691 / R₁ / H-F / échelle Planck–Hubble : analogies et conjectures.
- Les flâneries (leptogenèse L1, calcul ADM, `ADM_HD.lean`) : elles ont leur propre consigne (`CONSIGNE_GEMINI_V2_flaneries_2026-12-20.md`).
- Le projet de rétro-ingénierie des shtukas absolus (dépôt amont) : pas de V2 ici.
- Le moteur Rust `torus` comme preuve : il n'en est pas une.

## 3. Livrable : dossier `v2_gemini_2026-12-21/`

1. `V2_REPORT.md` avec, **en tête**, le tableau : identifiant, verdict, fenêtre exécutée, durée, commit/tag, sha256 du fichier de sortie.
2. « Machine et modèle » : modèle exact, outil (Antigravity), OS, matériel, versions, début et fin, commit du dépôt.
3. Pour chaque résultat : tes chiffres (avant d'ouvrir `RESULT.md`), puis ceux du producteur, puis la comparaison ligne à ligne.
4. « Écarts et réserves » : tout ce qui diffère, même mineur (formulation Lean, avertissements du compilateur, avertissements Arb, limites de fenêtre).
5. « Ce que ce rapport ne montre pas » : (a) un rejeu ne prouve pas que le PREREG était bien posé ; (b) les bandes F42 ont été choisies après une exploration en flottant ; (c) l'échantillonnage de Z ne certifie rien ; (d) F40 non réfutée n'est pas F40 confirmée, et le contrôle C2b est un changement de conception après échec ; (e) les énoncés Lean ne couvrent que ce qu'ils disent.
6. Journaux bruts (stdout/stderr) et `SHA256SUMS` de tous les fichiers du dossier.
7. Signature : « Vérification V2b réalisée par <modèle> sur <machine>, assistance IA déclarée. Aucun palier promu. »

## 4. Après ta livraison (pas ton rôle)

Xav relit, commite le dossier sur une branche dédiée, met à jour la colonne « Vérification » de `RESULTS_LOG.md` et décide seul de toute promotion de palier. Une relecture humaine (H) reste distincte de V2.

## 5. En cas de doute

Résultat ambigu : « ambigu, voici pourquoi ». Calcul trop long : « non exécuté, temps estimé X ». Mieux vaut un rapport honnête et incomplet qu'un rapport complet et flatteur. Si les deux ordres de priorité entrent en conflit, fais **P-A, puis P-B (bandes haute, basse et l'échec zns), puis P-C**.
