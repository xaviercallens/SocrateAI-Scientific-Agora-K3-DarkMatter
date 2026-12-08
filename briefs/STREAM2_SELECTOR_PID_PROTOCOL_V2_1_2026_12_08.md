# P-ID v2.1 — test de non-régression d'un lecteur d'équations et d'un compteur (PROTOCOLE RÉPARÉ ; SEULS LES CONTRÔLES ONT TOURNÉ)

> **État au 2026-12-08.** Version réparée de `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_2026_12_08.md` (v2, laissée telle
> quelle sous son bandeau) d'après la relecture adverse `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_REDTEAM_2026_12_08.md`.
> Décision de T0 du jour, option choisie : « Réparer en test de non-régression — J'applique les réparations (RC devient
> un simple enregistrement, G0 est décrit comme une égalité d'équations), j'écris le lecteur d'équations et le checker
> avec leurs contrôles sur des surfaces non candidates, puis une relecture du code. Exécution sur X₃/X₄ seulement après
> votre tag sur SELECTOR.md. »
> - **Exécuté :** le mode par défaut de `checkers/check_pid_regression.py`, sur 16 surfaces qui ne sont pas des
>   candidats, et `checkers/test_pid_regression_controls.py`. Depuis les réparations du §9 : la branche « bras » de la
>   ligne de commande, dans des copies bac à sable assainies seulement, où les lignes et les enregistrements de bras
>   sont remplacés par ceux de non-candidats (§5, groupe S).
> - **Non exécuté :** tout ce qui touche un modèle de X₃ ou de X₄. Aucune équation de bras n'a été donnée au lecteur,
>   aucun point n'a été compté, aucune règle n'a été évaluée sur M₃, M₄ ou leurs tordues. Le mode « bras » existe, il
>   est verrouillé (§7) et il refuse aujourd'hui.
> - **Relecture adverse du code, faite (2026-12-08, coordinateur) :**
>   `briefs/STREAM2_SELECTOR_PID_V2_1_CODE_REVIEW_2026_12_08.md`. Verdict : *exécutable après le tag, après
>   réparations listées*. Un constat bloquant (R1 : la branche « bras » de `main` sort en 0 quel que soit le verdict des
>   règles, sans verdict par bras) et quatre majeurs (R2 à R5). R1 et R3 ont été relus dans le code par le
>   coordinateur et sont exacts. **Le mode « bras » ne doit pas être exécuté, même après le tag, avant ces
>   réparations.** Le mode par défaut (contrôles sur des non-candidats) n'est pas mis en cause.
> - **Réparations R1 à R12 : appliquées le 2026-12-08 (checker 1.1.0), détail au §9.** Le coordinateur a relancé
>   lui-même les trois commandes finales (certificat identique, contrôles sans FAIL ni saut, lint) et commité ; il
>   n'a pas relu le code des réparations ligne à ligne. Aucun tiers ne les a relues. Sur ce dépôt `--arms` n'a jamais
>   été passé.
> - **Reste dû :** une relecture des réparations (le code du verrou, des verdicts, des planchers et des préalables
>   est nouveau) ; les décisions de T0 listées au §9 (nom du tag de gel, tolérance des planchers, raisons
>   NOT APPLICABLE côté X₃, notes R13 et R14) ; le tag de T0 sur `SELECTOR.md`. Le mode « bras » ne doit pas tourner
>   avant ce tag.

**Date :** 2026-12-08 · **Pour :** T0 (Xavier) · **Lu à :** worktree `K3-DarkMatter-wt-selector-v2`, `d6244ab`.

**Tiers.** L = imprimé dans une source lue, fichier et lignes ; B = calculé ici, par le checker, certificat
`data/certificates/PID_REGRESSION_CONTROLS.json` ; C = lecture (la mienne, celle de l'auteur de v2 ou celle du relecteur).
**Sources** (`R2/` = `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2/`, hors dépôt) : S08 =
`R2/papers/0804.1558v3` (sha256 du PDF `e77f7cd8…2295`) ; S05 = `R2/papers/math_0511228v5` (`1ee6ca74…1f15`) ;
S06 = `R2/papers/math_0605560v3` ; L12 = `R2/papers/1202.1066v4` ; Shi = `R2/papers/math_0611208v2` ;
SZ = `R2/papers/math_0007171v1` ; Sh = `docs/literature/shioda_2007_mpim_137_k3_sphere_packings.txt` ;
RB = `briefs/STREAM2_SELECTOR_REDTEAM_B_2026_12_08.md` ; RT = la relecture adverse de v2 (constats F1 à F12).
Les lignes que le checker lit sont recopiées, avec leur sha256, dans `refs/pid_printed_equations.json` (ligne ajoutée à
`refs/MANIFEST.md`). Scripts et journaux des deux agents antérieurs : `R2/pid2_scratch/{author,redteam}/`.

## 0. Ce qui change par rapport à v2

| Constat de RT | Réparation appliquée ici |
|---|---|
| F1, RC ne peut pas échouer après RB | RC est un **enregistrement** (§4). La phrase de v2 sur ce que RC « écarte » est retirée. CN-C est renommé « consultation après CB » (*lookup after CB*). Deux paires de non-candidats sont enregistrées comme démonstration (§5, DEMO-RC) |
| F2, G0 est une liste blanche | G0 est dit pour ce qu'il est : une **égalité avec l'équation enregistrée** à un carré près (§4), option (a) de RT. H1 repose sur une lecture ; aucun contrôle |
| F3, ni lecteur ni checker | Écrits : `checkers/check_pid_regression.py`, règle d'exposants énoncée (§2). Contrôle de lecture sur la ligne imprimée d = −11 de S08 (l. 670) |
| F4, la seconde tordue et N4′ sont des identités de comptage | Dit au §3 et au §6 : « relecture à une racine de l'unité près ». Chaque bras ne donne qu'**une** suite indépendante |
| F5, ce qui est connu d'avance | §1, « Connu d'avance » étendu à G0, RA et RB sur les deux bras : **les deux verdicts sont forcés** |
| F6, asymétries non déclarées | §6 |
| F7, phrases qui disent plus que ce qui est vérifié | « jamais tapées » : §2 dit ce qui est tapé. « minimal level » : §8. « Seul G0 rejette les trois » : retiré |
| F8 à F12, notes | §5 (K12 et E1m ont les mêmes comptages), §8 (dérivation de K12, ligne d = −3 de la table de S08, H2), §2 (premiers des contrôles, calibrage) |

## 1. Question posée ; ce qu'une réussite établirait

**Question, par bras S ∈ {X₃, X₄}, après le tag.** « La ligne imprimée de S08 que le lecteur lit, et sa tordue
enregistrée, passent-elles G0, RA et RB (§4) aux premiers de 𝒫 (§2) ? » Une réponse binaire par règle, et un
enregistrement (RC).

### Ce qu'une réussite établirait

- Que le **lecteur** rend, pour la ligne de S08, l'équation enregistrée au §2 ; et que le **compteur** rend, sur cette
  équation, une suite d'entiers égale à l'une des suites de la table du §2. C'est un **test de non-régression d'un
  lecteur d'équations et d'un compteur**. Il peut échouer sur une erreur de lecture, de transcription ou de code, et
  sur une erreur dans une source citée.
- **Aucune information sur d au-delà de la lecture des fibres.** Ce qui dit d = d_K, c'est la lecture de l'équation
  (réseau trivial, Shioda–Tate, H1) avec l'Observation 18 de S08 ; les comptages n'y ajoutent rien (RT F1, F2 ; §5,
  contrôles CL-H1 et DEMO-RC : des surfaces de d = −16 et de |disc NS| = 12 obtiennent le même résultat).
- **Rien sur la sélection, sur AM-10, ni sur la physique.** Aucune observable n'est attachée à X₃ ou à X₄ (ledger,
  item 4). Aucune équation n'est reliée à cooper_s7 ou cooper_s10 (écarts G1 et G2 du brief R2, inchangés).

**Plafond** (inchangé, `briefs/STREAM2_SELECTOR_PROPOSAL_V3_2026_12_08.md` l. 236–239) : aux premiers listés, les traces
hors du réseau trivial coïncident avec une torsion de la forme de poids 3 à multiplication complexe par le corps
attendu ; la surface n'est pas distinguée des autres K3 singulières de même corps.

**Connu d'avance, à déclarer (répare F5). Les deux bras sont forcés.**
1. *G0 et 𝒫.* v2 a déjà évalué à la main, sur les quatre modèles de bras, les signatures du §2 et « aucun premier
   exclu ». RT a fait la même algèbre. Savoir si c'est « un calcul sur les candidats » au sens de `SELECTOR.md` §4 :
   à T0. Ici ces signatures sont reprises de v2 comme données enregistrées ; elles ne sont pas recalculées.
2. *RA et RB, bras X₃.* S06 Theorem 8.1 (l. 600–601) avec S08 Remark 27 (l. 760–763) met en imprimé toutes les suites
   que le bras peut rendre : ψ_f ⊗ (d/·)₃. v2 (§1, point 3) a de plus évalué RA et RC sur les traces imprimées de deux
   modèles sur ℚ de X₃ (S06 l. 139–140 et l. 597–598) ; ces évaluations ne sont pas refaites ici.
3. *RA et RB, bras X₄.* D'après RT F5 (lecture, non refaite) : S08 Lemma 17 (ii) et Lemma 25, avec mauvaise réduction
   en 2 seulement, ne laissent que e ∈ {1, 2} ; les étiquettes e = 3 et e = 6 de la liste ne peuvent pas sortir.
4. L'inconnue de chaque bras est donc une **étiquette** (une parmi neuf ; une parmi deux), que le §6 interdit de lire
   comme une donnée de la surface.

**Hypothèses sous lesquelles l'enregistrement RC se lit** (inchangées) : H0, les énoncés cités de S08 sont justes (la
preuve du Lemma 26 est omise dans la source, l. 757–758) ; H1, toutes les classes de Néron–Severi du modèle sont
définies sur ℚ ; H2, le plongement NS(X) → NS(X_p) est primitif au premier utilisé (S08 l. 314 : « For almost all p » ;
L12 l. 451–453, seconde main ; Shi l. 362–369 d'après RT F12) ; H3, la surface est une K3 de rang 20 à CM par K.

## 2. Entrées fixées d'avance

| Entrée | Bras X₃ | Bras X₄ |
|---|---|---|
| Ligne lue (L), recopiée dans le fichier refs | S08 l. 752 (Lemma 26) | S08 l. 729 (Lemma 25, équation (19)) ; l. 738 pour la famille X_δ |
| Équation enregistrée M_S, tapée ici et dans le fichier refs (`registered_pairs.arms`) | y² = x³ − t⁵(t + 1)² | y² = x³ − t³(t − 1)² x |
| Tordue enregistrée M_S′ | a₆ ↦ 9·a₆ (tordue cubique, c = 3 ; forme y² = x³ − c² t⁵(t+1)² : C) | a₄ ↦ 4·a₄ (X_δ avec δ = 4, l. 738 ; « if and only if δ is a square », l. 743–745) |
| Mordell–Weil, T (L) | (0), (2 1 2) : SZ n° 297, l. 1051 | Z/(2), (2 0 2) : SZ n° 279, l. 1027 |
| Signature enregistrée (ord c₄, ord c₆, ord Δ) par place (C, à la main, reprise de v2) | t = 0 : (∞, 5, 10) ; t = ∞ : (∞, 5, 10) ; t = −1 : (∞, 2, 4) | t = 0 : (3, ∞, 9) ; t = ∞ : (3, ∞, 9) ; t = 1 : (2, ∞, 6) |
| Corps K, premiers décomposés | ℚ(√−3) ; p ≡ 1 mod 3 | ℚ(i) ; p ≡ 1 mod 4 |
| Liste d'étiquettes | 9 : (a, b), a, b ∈ ℤ/3 | 4 : e ∈ {1, 2, 3, 6} (deux atteignables, §1) |
| Calibrage 𝒫₀ | {7, 13} | {5, 13} |

Aucun type de fibre n'est écrit, ni ici ni dans le fichier refs (ledger, items 3 et 10) : ordres d'annulation
seulement. Les lignes de S08 qui portent un symbole de fibre ne sont gardées que par leur sha256, ou par un préfixe qui
s'arrête avant le symbole.

*Note du 2026-12-08 (relecture du code, R14).* La ligne « Mordell–Weil, T » du tableau donnait aussi, d'après SZ, la
somme de réseaux de racines de chaque fibration. Placée à côté des ordres par place, elle se lisait d'une ligne à
l'autre comme l'attribution d'un type à chaque place. Elle est retirée : le tableau est réduit aux ordres. La somme
reste dans la source, aux lignes citées ; elle ne figure ni dans le fichier refs, ni dans le checker, ni dans le
certificat (recherche par motif, aucun résultat). Savoir si l'item 10 permet de la réécrire : à T0.

**Ce qui est lu et ce qui est tapé (répare « jamais tapées », F3, F7).**
- *Lu dans la couche texte, coupé par numéro de ligne par un script, avec sha256 par ligne :* la ligne d = −11 (S08
  l. 670), les trois lignes de bras (l. 729, 738, 752), l'en-tête et les lignes 11, 16, 27 de la Table 1 de S05
  (l. 701, 704, 706, 710), les énoncés cités (S08 l. 508–511, 518–524, 665, 673, 680, 691–692).
- *Tapé, et déclaré tel :* les équations enregistrées M₃ et M₄ ci-dessus (c'est à elles que G0 compare la lecture) ;
  l'équation de K27, lue sur l'image de la page 12 parce que la couche texte (S08 l. 684–686) a perdu ses grandes
  parenthèses ; les équations dérivées des contrôles (§5).

**Règle d'exposants du lecteur (règle E, la seule).** Dans la couche texte aplatie (`y 2 = x3 − t5 (t + 1)2`) :
*un nombre n'est un coefficient qu'en début de terme, c'est-à-dire après `=`, `+`, `−`, `(` ou au début d'un membre ;
partout ailleurs, un chiffre est l'exposant de la variable ou de la parenthèse fermante qui le précède.*
Le lecteur **refuse**, au lieu de deviner :
- un exposant de plus d'un chiffre, ou égal à 0 ou 1 ;
- un chiffre séparé par une espace d'une parenthèse fermante ;
- un chiffre séparé par une espace d'une variable et suivi d'un autre facteur (`y 2t`) ; la forme `y 2 =` est donc
  lue y², la forme `y 2t` est refusée ;
- deux nombres de suite (`3 2t2`) ; un nombre après un exposant ; des parenthèses imbriquées ; deux espaces à
  l'intérieur de l'équation ;
- un nombre de plus d'un chiffre (dans la couche aplatie, `33` peut être 3³), sauf si l'entrée du fichier refs le
  déclare (`multi_digit_numbers` ; seule K12, équation dérivée et tapée, le fait) ;
- tout caractère hors de {chiffres, t, x, y, δ, +, −, =, (, ), espace}, le trait d'union ASCII compris ;
- tout ce qui n'est pas y² + a₁xy + a₃y = x³ + a₂x² + a₄x + a₆ à coefficients dans ℤ[t].
Autour de l'équation il accepte une étiquette `X:` ou `Xδ :`, un point final, et, après trois espaces ou plus, **un
seul** champ : le numéro d'équation que l'entrée **enregistre** (`equation_number` ; tout autre nombre entre
parenthèses pourrait être un facteur, il est refusé), ou la déclaration `(δ ∈ Q∗ ).` sur une ligne lue avec une valeur
de δ ; tout autre texte est refusé. Une ligne qui contient δ est refusée si aucune valeur n'est donnée. Constaté (B) :
la ligne 685 de S08 (K27) est refusée pour « deux nombres de suite ».

**Limite du lecteur, dite (relecture du code, R8).** Il ne voit qu'**une** ligne. Un exposant remonté sur la ligne du
dessus (c'est ce qui arrive à K27, l. 684) ou une suite d'équation sur la ligne du dessous seraient perdus sans refus.
Chaque ligne imprimée que le lecteur lit enregistre donc ses deux voisines comme vides (sha256 de la ligne vide) ; le
chargement l'exige, et `--verify-source` compare ces voisines à la couche texte. Constaté (B, contrôle X1) : les
voisines de la ligne 670 et celles des trois lignes de bras sont vides dans la couche texte. Les lignes de bras
elles-mêmes n'ont pas été données au lecteur ni relues pour cette réparation : le numéro `(19)` enregistré pour la
ligne 729 est repris du tableau ci-dessus (« équation (19) »), pas d'une lecture de la ligne. Si la ligne porte autre
chose, le lecteur la refusera après le tag et l'exécution s'arrêtera avant tout comptage (§7.5).

**Premiers.** p premier, 5 ≤ p ≤ 199, « bon pour la fibration » : le multi-ensemble des (ord c₄, ord c₆, ord Δ) sur
les points géométriques de P¹ (poids K3 : 8, 12, 24, place à l'infini comprise) est le même modulo p que sur ℚ̄, et le
modèle est minimal en chaque place.
- *Bras :* 𝒫 = les premiers bons pour les quatre modèles de bras à la fois ; liste et exclus imprimés avant tout
  comptage. La même 𝒫 sert aux deux bras.
- *Contrôles (répare F10) :* le filtre est appliqué surface par surface et les exclus sont imprimés : 11 pour le modèle
  d = −11, 5 pour K12 et sa tordue, 7 pour NC3, 23 pour NC4 et sa tordue (B).
- Les deux premiers de 𝒫₀ ne portent pas d'information pour RB : toutes les paires admissibles pour RA y sont dans les
  listes (RT F10). Le contenu de RB, ce sont les 19 autres premiers décomposés.

**Tables d'étiquettes (B, sans aucune surface), construites depuis des courbes elliptiques à CM.** Pour E à
multiplication complexe et p décomposé, a_p(E) = u + ū avec uū = p, donc u² + ū² = a_p(E)² − 2p : c'est le coefficient
de la forme de poids 3 attachée au carré du caractère de Hecke de E. a_p(E) est calculé par −Σ_x χ(x³ + Ax + B).
- ℚ(√−3) : l'étiquette (a, b) désigne la suite a_p(y² = x³ + 16·2ᵃ·3ᵇ)² − 2p. Ce sont les étiquettes de RT ; celles
  de v2 sont leurs opposées modulo 3 (le (1,0) de v2 est (2,0) ici).
- ℚ(i) : l'étiquette e désigne (e/p)·(a_p(y² = x³ − x)² − 2p).
- Ancrages (B contre L) : (0,0) égale la ligne 27 de la Table 1 de S05 aux six premiers décomposés où elle est
  imprimée, e = 1 la ligne 16 aux sept ; la table construite depuis y² = x³ + 1 ne redonne pas la ligne 27.
- Que (0,0) et e = 1 soient les formes de niveau 27 et 16 aux autres premiers a été vérifié par RT contre Sage
  (`rt_chars.log`) ; ce n'est pas refait ici (pas de Sage dans le checker).
- Les neuf et les quatre suites sont deux à deux distinctes, et déjà distinctes sur 𝒫₀ (B).

## 3. Statistique

S_p := N_W(p) − (p + 1)² = Σ_v Σ_x χ(4x³ + b₂x² + 2b₄x + b₆), v parcourant P¹(F_p), fibre à l'infini comprise (aᵢ
remplacé par son coefficient de t^{2i}). Entiers exacts. Un second compteur, par énumération des (x, y), sert de
contrôle aux petits premiers.

**Formule (RB §1, l. 32–64 ; reprise, non redérivée) :** pour p bon pour la fibration,
S_p = t_p + p·Tr(Frob_p | MW(X_ℚ̄) ⊗ ℚ). Le checker calcule t_p = S_p − m·p, où m est la trace enregistrée avec la
surface : m = 0 quand le réseau trivial est de rang 20 (ou égal à ρ) ; m = +1 pour K27 (rang 1, section P sur ℚ, S08
l. 691–692). Une surface sans m enregistré est refusée.
- Bras : m = 0 (réseau trivial de rang 2 + 18 = 20 d'après SZ n° 297 et 279). La valeur est enregistrée par bras
  dans le fichier refs (`mw_trace`) ; c'est elle que le code des bras utilise (contrôle V11, sur un remplaçant).
- Le seul test numérique du terme correctif reste K27, et il ne couvre que la trace +1 : sans la soustraction, RA ne
  passe en aucun des 21 premiers décomposés (B).

**La seconde tordue n'est pas un second test (répare F4).** Constaté sur des non-candidats (B) : S_p(K16 tordue par 2)
= (2/p)·S_p(K16) aux 44 premiers ; pour E1m, les comptages des tordues a₆ ↦ 9a₆, 4a₆, 36a₆ sont, aux 21 premiers
décomposés, dans l'ensemble à trois éléments {S, (−S ± 3·n_p·X_p)/2}, X_p = √(2p + S_p), fixé par S_p(E1m) seul. Le
comptage de M_S′ est donc une **relecture à une racine de l'unité près** : chaque bras rend **une** suite indépendante
de 21 entiers.

## 4. Règles et enregistrement

n_p désigne 2y_p pour X₃ (y_p ∈ ½ℕ) et y_p pour X₄ (y_p ∈ ℕ), notations de S08 (17), l. 510–511.

| | (a) Ce qui est vérifié | (b) Peut échouer sur une entrée fausse ? | (c) Statut |
|---|---|---|---|
| **G0**, avant tout comptage | **Égalité avec l'équation enregistrée** : poids K3 ; signature égale à celle du §2 ; modèle minimal ; tous les coefficients égaux à ceux de M_S sauf un, a₆ (X₃) ou a₄ (X₄), proportionnel à celui de M_S. Dans le code des bras le rapport doit valoir **exactement 1** pour la ligne lue et **exactement le facteur enregistré** (9, resp. 4) pour la tordue construite (R6). La forme « à un carré près » (rapport carré rationnel non nul) ne sert plus qu'au refus enregistré N4′ et aux contrôles | Oui, sur toute équation autre que l'enregistrée ; un multiple carré de la ligne est refusé pour la ligne lue (§5, G0-EQ ; contrôle V5). Les clauses « signature » et « minimal » sont impliquées par l'égalité des coefficients : à l'exécution elles comparent la signature tapée au §2 à celle du modèle lu (R11). N'accepte aucun non-candidat : pas de contrôle positif hors des bras | porte ; **pas un test de H1** |
| **RA**, premiers décomposés | pour tout p ∈ 𝒫 décomposé : (2p − S_p)/3 (X₃), resp. (2p − S_p)/4 (X₄), est le carré d'un entier n_p ≥ 1. Appui : S08 (9) l. 391, (17) l. 510, Lemma 17 l. 472–501. Issue : *échec* dès qu'un premier décomposé échoue (n_p = 0 compris) ; *réussite* seulement si au moins 16 premiers décomposés ont été vus ; sinon *non concluant* | Oui (§5, CN-A, CN-E). Aveugle à toute tordue quadratique côté ℚ(i) (§6). Après G0 : forcée par S08 Lemma 17 | règle |
| **RB**, par prédiction | les deux valeurs S_p, p ∈ 𝒫₀, désignent une étiquette unique ; sa suite, calculée comme au §2, égale S_p en **tout** autre p décomposé de 𝒫. Issue : *non concluant* si un premier de 𝒫₀ n'est pas bon pour le modèle ; *échec* si aucune étiquette ou plusieurs sont désignées, ou si un premier prédit diffère ; *réussite* seulement si au moins 14 premiers ont été prédits ; sinon *non concluant* | Oui sur une surface sans CM, sur une tordue quadratique côté ℚ(√−3) (§5, CN-B). Le calibrage ne peut pas échouer après RA. Passe quel que soit d (§5, CB) | règle |
| **RC** | **Enregistrement**, pas une règle : g(M_S) et g(M_S′), g := pgcd des n_p sur les p décomposés de 𝒫 | Non, une fois RB passée : g est une fonction de l'étiquette désignée (RT F1 ; §5, F1-TABLE) | enregistrement |

**H1 repose sur une lecture ; aucun contrôle (répare F2, option (a)).** Pour M₃ et M₃′ : x = (t+1)x₁, y = (t+1)y₁ donne
y₁² = −c²t⁵ en t = −1, un carré (C, trois lignes de RT ; S08 omet la preuve, l. 757–758). Pour M₄ : S08 l. 740–745 (L).
G0 n'ajoute rien à cette lecture : il vérifie que l'équation lue est bien celle pour laquelle la lecture a été faite.
Il rejette K12, K16 et K27, où H1 vaut, pour la même raison qu'il rejette E1m3, où H1 ne vaut pas : une autre équation.

**L'enregistrement RC, et l'énoncé sur lequel il s'appuie.** S08 Observation 18 (l. 518–524, recopiée dans le fichier
refs) : « Let gcd denote the greatest common divisor in N if dK = −4D, resp. in ½N if dK = −D. Let yp be given by (17)
at a good split prime p. Then N | gcd(yp ; p good split prime for X). » (La couche texte écrit « 12 N » pour ½ℕ ; lu
ainsi par v2 et par RT.) Hypothèses de l'énoncé : X de rang de Picard 20
sur ℚ (l. 506–507) ; d = N²·d_K (l. 512) ; y_p donné par (17) aux bons premiers décomposés. Sont enregistrés g(M_S) et
g(M_S′) ; la lecture, par modèle, est « N divise g, sous H0–H3 », donc N divise pgcd(g(M_S), g(M_S′)).
Ce qui exclut |d| ≠ |d_K|, c'est G0 avec cet énoncé, et G0 est une lecture des fibres.

**Pourquoi ce n'est plus une règle (B, table sans surface).** g vaut 3 pour (0,0), 2 pour (2,0), 1 pour les sept autres
étiquettes ; 2 pour e = 1 et 1 pour e = 2, 3, 6. La tordue enregistrée décale l'étiquette de (0, 1) (mesuré sur la paire
E1m, E1m3), resp. de e en 2e. Pour 9 étiquettes sur 9 et 4 sur 4, l'étiquette ou sa tordue a g = 1 : la forme que v2
donnait à RC (« g = 1 pour au moins une des deux tordues ») est vraie dès que RB passe, quelle que soit la surface. Le
choix c = 3 est celui pour lequel l'échec est impossible : avec c = 2, la paire (E1m, a₆ ↦ 4a₆) donne g = 2 et 3.

**Ce qui n'est pas une règle.** Premiers inertes, S_p = 0 : identité de symétrie de certains modèles (RB F3), calculée
comme contrôle de code, sans poids. Relation entre les étiquettes de M_S et de M_S′ : enregistrée, identité de comptage (§3).

**Planchers de RA et de RB (relecture du code, R3), enregistrés avant toute exécution.** Dans la version précédente
RB « passait » sans rien prédire et RA sur un seul premier. Est maintenant enregistrée, dans le fichier refs
(`registered_pairs.floors`) et dans le checker, qui refuse de se charger si les deux diffèrent, une **tolérance de
5 premiers décomposés perdus** : sur les 21 premiers décomposés de l'intervalle, de chaque côté, RA ne
réussit que si au moins 21 − 5 = 16 ont été vus, RB que si au moins 19 − 5 = 14 ont été
prédits (les 19 sont les décomposés hors 𝒫₀). En dessous, sans échec constaté, l'issue est *non concluant*.
- *Raison de la valeur (B, tables sans aucune surface, contrôle FLOORS).* Deux étiquettes d'une même liste diffèrent
  en au moins 13 des 19 premiers prédits côté ℚ(√−3) (paire la plus proche : (0,0) / (0,1)) et en au moins 10
  côté ℚ(i) (e=1 / e=6). Avec 5 premiers perdus au plus, deux étiquettes diffèrent encore en au moins
  8, resp. 5, des premiers prédits : une mauvaise étiquette ne passe pas RB par le seul effet
  des premiers manquants. 5 est la moitié de la plus petite des deux séparations.
- *Ce que la valeur ne doit à aucun bras.* Elle est tirée des tables et de l'intervalle. Aucune liste de premiers n'a
  été calculée pour un modèle de bras. Ce que je savais en la choisissant : v2 annonce, à la main, « aucun premier
  exclu » pour les quatre modèles de bras (§1, point 1). Si c'est exact, les planchers ne mordent pas sur les bras ;
  ils servent contre une liste courte rendue par une erreur de filtre ou de lecture.
- *Sur les non-candidats (B).* Aucune des 16 paires (surface, côté) des contrôles ne perd de premier
  décomposé (maximum observé : 0).
- La valeur 5 est une proposition : à T0 de la confirmer ou de la changer avant le tag (un changement modifie le
  fichier refs et le checker, donc le `checker_sha`).

**Verdict d'un bras** (`arm_verdict`).
- *Réussi* : G0, RA et RB passent sur M_S et M_S′, planchers atteints, et tous les contrôles sont conformes.
- *Échoué* : une règle échoue, contrôles conformes.
- *Non concluant* : un contrôle n'est pas conforme, ou bien aucune règle n'échoue et un plancher n'est pas atteint.
  Les contrôles qui comptent : ceux du §5 et la suite entière (préalables du §7.3), et les deux **contrôles propres
  au bras** que la version précédente enregistrait sans les évaluer (R1) : la ligne de famille X_δ, relue avec le
  paramètre enregistré, est la tordue construite ; le paramètre refusé enregistré (N4′, δ = 2) est refusé par G0,
  par sa clause de carré et par elle seule. Un contrôle non conforme l'emporte sur une règle échouée.
- RC n'entre pas dans le verdict.

**Code de sortie du mode « bras ».** 0 : les deux bras sont réussis. 1 : un bras a échoué et aucun n'est non
concluant. 4 : un bras au moins est non concluant, ou le mode n'a pas démarré (§7.3). 2 : arrêt par un refus du
chargement ou du lecteur avant tout comptage (§7.5). 3 : refus du verrou ; rien n'est écrit. Dans ces cas, le 3
excepté, un certificat est écrit, avec le verdict de chaque bras. Une erreur interne du programme (une exception
Python) dans la branche « bras » sort aussi en 4, avec une ligne qui la nomme et sans verdict : jamais en 1, qui est
le code d'un bras échoué (contrôle S10, en copie assainie).

## 5. Contrôles (tous sur des surfaces qui ne sont pas des candidats)

Surfaces. *Imprimée, lue par le lecteur :* **D11**, le modèle d = −11 de S08 l. 670. *Imprimée, tapée depuis l'image de
la page :* **K27**, S08 Example 23 (l. 680–693), d = −27. *Dérivées, tapées dans la convention du lecteur (bloc
`derived` du fichier refs) :* **K12** (ligne d = −12 de la table de S08 ; `derive_k12.sage` de l'auteur, voir §8) ;
**K16** (changement de base quadratique décrit à S08 l. 673–678) ; **E1**, **E1m**, **E1m3** (exposants (4,3) au lieu de
(5,2) ; |disc NS| = 12, SZ n° 323 d'après RT) ; **NC1, NC2, NC3** (famille de Sh (1.2) ; ρ = 18, 19, 18, lecture de
l'auteur). *Ajoutées par RT, construites par le checker :* K16 tordue par 2, K12 tordue par −1, E1m avec a₆ ↦ 4a₆ et
a₆ ↦ 36a₆. *Ajoutée ici, non relue :* **NC4**, y² = x³ − (t³ − t − 1)² x, quotient de (y² = x³ − x) × (s² = t³ − t − 1)
par −1 ; la seconde courbe a j = −6912/23, non entier, donc pas de CM et ρ = 18 (C, ma lecture). Elle sert à exercer la
case a₄ de G0 et le chemin du paramètre δ, et donne un contrôle fermé du compteur.

Les comptages des treize surfaces communes sont égaux à ceux des deux codes antérieurs (Sage de l'auteur ; traces PARI
de RT) en chacun des premiers communs, avec les mêmes premiers exclus : 963 comparaisons, aucune différence (B, contrôle
X3, quand le disque R2 est monté).

| Contrôle | Attendu | Observé (B) | Peut échouer parce que … |
|---|---|---|---|
| **CP-11**, lecteur et compteur en forme longue | S_p du modèle d = −11, lu à la ligne 670, égale la ligne 11 de la Table 1 de S05 | égal aux 13 premiers de la table bons pour la fibration (11 exclu) | … le lecteur, les termes a₂, a₄ du compteur ou la fibre à l'infini sont faux |
| **CP-27**, chaîne ℚ(√−3), terme de Mordell–Weil | S_p − p égale la ligne 27 là où elle est imprimée, et l'étiquette (0,0) ailleurs | égal aux 14 premiers imprimés ≥ 5 et aux 21 décomposés ; nul aux 23 inertes | … le terme −p, les termes a₁, a₃ ou la transcription sont faux : sans la soustraction, RA passe en 0 premier sur 21 |
| **CP-16**, chaîne ℚ(i) | S_p(K16) égale la ligne 16 là où elle est imprimée, et e = 1 ailleurs | égal aux 14 premiers imprimés ≥ 5 et aux 21 décomposés | … l'équation de K16 est dérivée, pas imprimée : une autre classe de torsion change les valeurs |
| **CB**, aveuglement : K12, K27 aux règles de X₃ ; K16 à celles de X₄ | RA et RB **passent** bien que \|d\| ≠ \|d_K\| | 21 sur 21 ; étiquettes (2,0), (0,0), e = 1 | … RA ou RB dépendraient de N, ou un modèle dérivé serait dans la mauvaise classe de torsion |
| **Consultation après CB** (« lookup after CB », ex-CN-C ; `LOOKUP-after-CB` dans le certificat) | N, tiré du d imprimé, divise g ; g est celui de l'étiquette désignée | N = 2, 3, 2 ; g = 2, 3, 2 | … seulement si CB échoue : g est une fonction de l'étiquette. **Ce n'est pas un contrôle indépendant** |
| **CN-A**, négatif de RA : NC1 (règles X₃), NC3 et NC4 (règles X₄) | RA échoue | réussite en 1, 1 et 0 premier sur 21 (p = 163 ; p = 17) | … une trace sans CM satisfait RA en un premier isolé ; la règle porte sur tous les décomposés |
| **CN-B**, négatif de RB : NC1, NC2, NC3, NC4, E1, K12 tordue par −1 | RB ne désigne aucune étiquette | aucune, dès le calibrage | … RB accepterait toute suite, ou une tordue quadratique côté ℚ(√−3) |
| **CN-E**, erreur d'exposant : E1 | RA échoue | réussite en 9 premiers sur 21, échec dès p = 7 | … l'échec tient à un signe : E1m, la tordue par −1, passe RA en 21 sur 21 |
| **CL-H1**, limite des comptages, des deux côtés : E1m3 ; K16 tordue par 2 | RA et RB passent et g = 1, avec \|disc NS\| = 12, resp. d = −16 | 21 sur 21 ; étiquettes (2,1) et e = 2 ; g = 1 et 1 | … s'il échouait, les comptages porteraient sur d une information que ce protocole dit qu'ils ne portent pas |
| **DEMO-RC**, la démonstration qui compte : paires (K16, K16 tordue par 2), d = −16, et (E1m, E1m3), T = [4,2,4] | RA et RB passent sur les deux modèles ; l'ancienne forme de RC **passerait** | RA 21 sur 21 quatre fois ; g = (2, 1) et (2, 1) | … les comptages ou les tordues sont faux ; s'il échouait, RC aurait été une règle |
| **F1-TABLE** (sans surface) | pour chaque étiquette, elle ou sa tordue enregistrée a g = 1 | 9 sur 9 et 4 sur 4 | … les tables ou le décalage mesuré sont faux |
| **G0-EQ**, G0 sur des remplaçants : E1m (case a₆) et NC4 (case a₄) pris comme équations enregistrées | forme carrée : accepte l'enregistrée et ses multiples par 4 et 9 ; refuse −1, 2, 4/3, une autre signature, une autre équation ; trois modèles sont refusés chacun par **une seule** clause (a₁ et a₂ autres à a₄ et ordres égaux ; a₆ non proportionnel à ordres et degré égaux ; rapport 4/3). Forme exacte, celle du code des bras : rapport 1 exigé, le multiple par 4 est refusé ; rapport 9 exigé, le multiple par 36 est refusé | conforme, 19 cas | … la comparaison de case, la proportionnalité ou le test du rapport sont faux. Ne teste pas H1 |
| **IDENT**, identités de comptage (§3) | toutes vraies | 8 sur 8 | … les opérations de torsion ou le compteur sont faux |
| **NC4-CLOSED** | S_p(NC4) = a_p(y² = x³ − x)·a_p(s² = t³ − t − 1) | égal aux 43 bons premiers | … la boucle sur la base, le terme a₄ ou la fibre à l'infini sont faux |
| **DRY-RUN**, le code des bras (`_run_records`, par `run_standins`, sans verrou) sur deux remplaçants (E1m, a₆ ↦ 9a₆ ; NC4, a₄ ↦ 4a₄ avec sa ligne de famille) | E1m : G0, RA, RB passent, verdict *réussi*, mêmes comptages que E1m et E1m3 ; NC4 : G0 passe, RA et RB échouent, verdict *échoué* ; la ligne de famille relue avec δ = 4 est la tordue construite ; δ = 2 est refusé par la clause de carré ; code de sortie 1 | conforme ; verdicts passed et failed, code 1, premier exclu : 23 | … le code des bras diffère du code des contrôles, ou le verdict, les étiquettes ou le code de sortie sont faux |
| **FILTER-C4C6**, filtre des premiers sur un modèle synthétique (NC5) construit pour qu'un ordre de c₄ change en un premier où aucun ordre de Δ ne change | ce premier est exclu | exclus : 5, 23, 43 ; par les seuls ordres de Δ : 23, 43 ; par c₄ ou c₆ seulement : 5 | … le filtre ne comparerait que les ordres de Δ |
| **FLOORS**, la tolérance enregistrée contre les tables et contre les surfaces des contrôles (§4) | deux étiquettes d'un côté diffèrent en plus de premiers prédits que la tolérance ; aucune surface des contrôles ne perd plus de premiers décomposés que la tolérance | séparations minimales 13 et 10 ; tolérance 5 ; perte maximale 0 | … deux étiquettes coïncideraient en tant de premiers que la perte tolérée cacherait leur différence |

K12 et E1m ont les mêmes S_p aux 43 premiers communs (B ; RT F8), avec T = [2,0,6] et T = [4,2,4] : CB et CL-H1
partagent leurs données.

**Contrôles du lecteur, du compteur, des règles, du verdict, du fichier refs et du verrou**
(`checkers/test_pid_regression_controls.py`, 114 contrôles, chacun avec sa phrase « can fail because … » ; les
66 de la version précédente ont été réécrits après la relecture du code). Un contrôle qui lève une exception Python
est rapporté par une ligne FAIL qui nomme l'exception, et l'exécution continue (R10). Par groupe :
- **M, R** : ligne du manifeste, sha256 par ligne, voisines vides, enregistrements comparés aux constantes du checker ;
  23 lignes ambiguës ou mal formées, chacune refusée **pour la raison annoncée** (un fragment du message de refus
  est exigé) ; signe moins en tête de membre et de parenthèse ; ligne altérée refusée au chargement, puis par le
  manifeste, puis vue par CP-11 si les deux sont contournés.
- **C, T** : second compteur ; compteur muté ; comptages altérés vus par RA et par RB, pour RB au premier, à un
  médian et au dernier des premiers prédits, et sur une suite synthétique qui change d'étiquette à partir de 100
  (R4) ; n_p = 0 ; planchers de RA et de RB sur les vrais comptages de K16 tronqués ; premier de calibrage exclu ;
  le pgcd porte sur tous les n_p ; trois étiquettes recalculées à part.
- **P** : les contrôles du tableau ci-dessus, et les clauses de G0 une à une.
- **V** : verdict d'un bras, étiquettes d'appariement et code de sortie, sur des enregistrements de remplaçants :
  réussi et échoué ; les deux réussis ; N4′ accepté à tort, ou ligne de famille d'une autre famille : non concluant ;
  la ligne lue est un multiple carré de l'enregistrée : G0 échoue, rien n'est compté, RA et RB sont **UNPAIRED** ;
  G0 échoue des deux côtés : aucune étiquette *shared* ; intervalle coupé à 97 : planchers non atteints, non concluant.
- **A** : le verrou (§7.1), sur ce dépôt et sur des dépôts bac à sable ; les entrées de bras refusées sans verrou,
  avec un verrou qui refuse, avec des verrous forgés et avec une décision obtenue sur un autre dépôt, le lecteur, le
  compteur et la signature étant remplacés par des fonctions qui lèvent si elles sont atteintes.
- **X** : lignes recopiées contre les couches texte ; comptages contre ceux des deux codes antérieurs.
- **S** : la **ligne de commande** du checker, branche « bras » comprise, lancée en sous-processus dans des **copies
  bac à sable assainies** : les trois lignes de rôle « arm » y sont écrasées par numéro de ligne, sans être
  regardées, par des lignes de remplaçants, les deux enregistrements de bras par ceux de remplaçants, et la racine
  des sources est une copie écrasée de même. Observé : codes de sortie 1 (réussi, échoué), 0 (les deux réussis),
  3 (brouillon sans tag ; ligne recopiée différente de la source), 4 (certificat des contrôles périmé ; suite qui
  saute un contrôle ou sort en 1 ; erreur interne), 2 (ligne refusée par le lecteur). `--check` reste à 0 quand `SELECTOR.md` a
  reçu une phrase après l'écriture du certificat, et le dit (R9).

Avec `--require-all`, un contrôle sauté (disque R2 absent, git absent) donne le code de sortie 1 : c'est ainsi que
le mode « bras » lance la suite (§7.3). Sans cette option un saut est listé et le code reste 0.
La campagne de mutation est au §9. Ce n'est pas une preuve qu'aucune erreur ne passe.

**Contrôles retirés ou réduits.**
- *P1, P2* (modèle (3) de S06 et X^(3), côté X₃) : **non codés** dans le checker 1.0.0. Leur rôle déclaré, faire échouer
  le compteur en forme longue ou la lecture, est tenu avant le tag par CP-11 et CP-27 sur des non-candidats. Les valeurs
  imprimées de S06 restent du « connu d'avance » (§1). À T0 de dire s'ils doivent être ajoutés avant l'exécution.
- *N4′* (tordue X₂ de M₄) : réduit à sa partie G0 (δ = 2 n'est pas un carré : refus), la seule qui ne soit pas forcée.
  Sa partie RA est une identité de comptage (RT F4 : lecture dérivée, jamais lancée) ; elle n'est pas comptée.
  Depuis la réparation R1 cette partie G0 est **évaluée** par le code des bras et entre dans le verdict (§4).
- Rejet de E1, E1m, E1m3 par G0 contre les équations de bras : forcé par la façon dont ces surfaces sont construites
  (RT F2). Non lancé avant le tag ; remplacé par G0-EQ sur des remplaçants.

## 6. Appariement

Champs de `SELECTOR.md` §2 sur chaque certificat de bras : `arm` ∈ {X3, X4} ; `pair_key` = `PID2.1/<bras>/<tordue 0|1>` ;
`checker_sha` unique pour les deux bras ; `candidate_inputs` = matrice de Gram de T ; équation (fichier, lignes, sha256
des lignes, sha256 du PDF), **pour chaque ligne lue : l. 729 et l. 738 côté X₄, l. 752 côté X₃** (R1) ; modèle sur
ℚ ; paramètre de torsion ; signature enregistrée ; trace de Mordell–Weil enregistrée ; 𝒫, 𝒫₀, planchers, liste
d'étiquettes. Dans le certificat des contrôles, ces champs valent `not_run_before_tag` pour X3 et X4.
Le certificat des bras porte en plus (R1) : le sha256 du fichier refs, celui de `SELECTOR.md`, le tag, le commit du
tag et le nom de qui l'a posé (enregistré, non vérifié), la racine donnée à `--verify-source`, le sha256 du certificat
des contrôles et de la suite de contrôles, et le verdict de chaque bras.

| Quantité rapportée | Étiquette |
|---|---|
| Verdicts G0, RA, RB, verdict du bras | *shared* seulement si la valeur a été calculée sur les deux bras et y est égale (pour G0 : réussi des deux côtés) ; sinon *differs, uses further inputs* (équation, modèle sur ℚ, torsion). G0 échoue des deux côtés : **pas** *shared* ; *differs, uses further inputs*, défaut du modèle ou de la lecture de chaque bras (§7.4). RA ou RB non évaluée sur un bras (G0 y a échoué) : **UNPAIRED**. Un bras non concluant : pas d'étiquette, c'est dit |
| K, d_K, partition décomposé / inerte, type de torsion, taille de la liste | *differs, function of T only* |
| Valeurs S_p, étiquette désignée, g de chaque tordue | *differs, uses further inputs* (modèle sur ℚ, torsion, fibration) ; jamais lu comme une donnée de la surface |
| Signature (ordres par place) | *differs, uses further inputs* (choix de fibration) |
| Relecture de la ligne de famille (l. 738) | **NOT APPLICABLE** côté X₃ : S08 n'imprime la famille X_δ que pour le modèle du Lemma 25 ; il n'y a pas de seconde ligne à relire. Raison écrite dans le fichier refs et recopiée dans le certificat ; à faire accepter par T0 |
| N4′, partie G0 | **NOT APPLICABLE** côté X₃ : N4′ est un membre de la famille imprimée X_δ ; aucune famille de ce genre n'est imprimée pour M₃. Même statut |

**Asymétries déclarées (répare F6).**
1. La seconde tordue est une relecture des deux côtés, à une racine de l'unité près (§3) : racines cubiques côté X₃,
   signe côté X₄ (fonction de T : unités).
2. La clause de carré de G0 est exercée à l'exécution côté X₄ (N4′) et jamais côté X₃.
3. RA n'a pas la même force : côté ℚ(i), toute tordue quadratique passe RA (RT, `rt_chars.log` : e = 7 et e = −1,
   21 sur 21) ; côté ℚ(√−3), une tordue quadratique échoue (ici, B : K12 tordue par −1, 9 sur 21).
4. La liste a 9 étiquettes atteignables côté X₃, 2 sur 4 côté X₄ (§1).
5. Deux contrôles d'aveuglement côté ℚ(√−3) (K12, K27), un côté ℚ(i) (K16). CL-H1 existe maintenant des deux côtés.
6. La preuve de H1 est imprimée pour M₄ et omise pour M₃ ; M₃ est aussi l'équation de la source épinglée Sh, M₄ non.
7. La ligne de famille X_δ est imprimée côté X₄ (l. 738) et relue par le lecteur ; rien d'équivalent côté X₃.

## 7. Conditions d'exécution

1. **Pas avant le tag de T0 sur `SELECTOR.md`** (§4 : « Nothing that uses X₃ as "the" K3 starts before the freeze »).
   Le verrou est une fonction, `arm_gate`. Le mode « bras » refuse sauf si **tout** ce qui suit est réuni :
   (1) `--arms` est donné ;
   (2) `SELECTOR.md` est un fichier ordinaire, pas un lien symbolique, au sommet du dépôt, et ne porte aucun de ses
   8 marqueurs de brouillon : un titre qui contient NOT, YET ou DRAFT ; une ligne « **Status:** draft » ;
   « not (yet) frozen » ; « no tag » ; « stays / remains / still a draft » ; « freeze N » ; « reading of this text N » ;
   un item « **Still open:** ». Les deux champs à N sont cherchés tels quels ; les autres sans tenir compte de la
   casse ; les formulations en phrase, sans tenir compte des retours à la ligne ;
   (3) il dit positivement qu'il est gelé, par 4 énoncés : un titre qui contient FROZEN ; un dernier paragraphe
   (le pied de provenance) qui porte « Reviewed-by: T0 Y », « reading of this text Y » et « freeze Y » ;
   (4) `--selector-tag` nomme un tag git **annoté**, de la forme `selector-freeze-AAAA-MM-JJ`, qui se résout en un
   commit dont le `SELECTOR.md` est, octet pour octet, le fichier sur disque ; git est appelé sans les variables
   `GIT_*` de l'environnement ;
   (5) `--verify-source` a trouvé chaque ligne recopiée, voisines comprises, identique à la couche texte.
   **Le verrou n'est pas transférable (R2).** Une décision est un enregistrement, pas une clef : tout ce qui lit une
   entrée de rôle « arm » recalcule la décision sur le `SELECTOR.md` de ce dépôt (`gate_recheck`) et exige le même
   fichier, les mêmes octets et le même commit de tag. `run_arms` ne prend ni décision ni fichier refs en argument.
   Les remplaçants passent par une fonction séparée, `run_standins`, qui ne prend que des noms d'enregistrements de
   remplaçants et refuse toute entrée de rôle « arm ».
   **Ce que ce test garantit et ne garantit pas (phrase de la version précédente corrigée, R7).** La version
   précédente écrivait : « Si le fichier gelé est rédigé autrement, le verrou refuse. » Ce n'était vrai que de
   l'absence de « freeze Y ». Aujourd'hui : un fichier gelé qui ne porte pas les 4 énoncés de (3) dans cette
   rédaction est refusé, et il faut alors modifier le verrou dans un commit relu. En revanche la liste des marqueurs
   est finie : un texte encore en brouillon, dit dans des termes qu'aucun des 8 marqueurs ne voit, et qui
   porterait les 4 énoncés, ne serait pas refusé par sa rédaction. Ce qui le refuse encore, c'est l'absence d'un
   tag annoté, de la forme convenue, sur ce fichier exact. Le verrou vérifie une rédaction et un tag ; il ne vérifie
   pas que T0 a lu le texte. Le nom de qui a posé le tag est enregistré, pas vérifié (aucune signature n'est
   exigée) ; un faux `git` placé en tête du `PATH` n'est pas paré, le chemin du binaire utilisé est enregistré.
   **Proposition à T0, à confirmer :** poser le gel par `git tag -a selector-freeze-AAAA-MM-JJ` sur le commit qui
   contient le `SELECTOR.md` gelé. Un tag d'un autre nom, un tag léger, ou un tag de version posé pour autre chose
   sont refusés.
   **Constaté aujourd'hui (B) :** refus ; les 8 marqueurs sont présents, « reading of this text Y » et
   « freeze Y » sont absents du pied, aucun tag n'est donné. Constaté dans des dépôts bac à sable (contrôles du
   groupe A) : le verrou s'ouvre quand tout est réuni et se referme si un élément manque.
2. **Pas avant la relecture adverse du code** (décision de T0). Faite : `briefs/STREAM2_SELECTOR_PID_V2_1_CODE_REVIEW_2026_12_08.md`.
   Les réparations qu'elle demande sont au §9 ; elles n'ont pas été relues par un tiers.
3. Ordre, imposé par le code (R5) : `--verify-source` ; le verrou ; puis les **préalables**
   (`controls_prerequisites`), tous exigés : (a) les contrôles du mode par défaut, recalculés sur le moment, sont
   conformes, refus des lignes 684 à 686 de K27 compris ; (b) le certificat des contrôles stocké est ce recalcul
   (date, blocs du verrou et versions à part) ; il épingle le sha256 du checker, du fichier refs et de la suite de
   contrôles ; (c) la suite, lancée sur le moment avec `--require-all` et la même racine de sources, sort en 0, sans
   ligne FAIL et sans contrôle sauté. Si l'un manque, le mode « bras » ne démarre pas : rien n'est lu ni compté, un
   certificat est écrit avec les deux bras *non concluants*, code de sortie 4. Ensuite : impression de 𝒫 et des
   exclus ; puis les deux bras dans la même exécution, sous un seul `checker_sha`. Commande, après le tag :
   `python3 checkers/check_pid_regression.py --arms --selector-tag selector-freeze-AAAA-MM-JJ --verify-source <R2>`.
4. **Une règle échoue sur un seul bras.** Enregistré : « défaut du modèle de ce bras », causes à examiner dans l'ordre :
   lecture ou transcription ; 𝒫 ; G0 ; torsion ; lemme cité ; et seulement ensuite l'équation n'est pas la surface
   annoncée. Le résultat de l'autre bras est étiqueté *differs, uses further inputs* et n'est lu ni pour ni contre la
   règle de sélection. Le repli de `SELECTOR.md` §3 n'est pas activé. L'identification par le réseau (tier B) n'est pas
   touchée.
5. **Si le lecteur refuse une ligne de bras** (leur mise en page n'a pas pu être essayée, §8), l'exécution s'arrête
   avant tout comptage : code de sortie 2, certificat écrit avec les deux bras *non concluants* et la raison du refus.
   Toute modification du lecteur passe par un commit relu et change le `checker_sha`.

## 8. Ce qui reste non testable ; ce qui n'a pas été vérifié

**Non testable avant le tag, dit sans détour.**
- La lecture des trois lignes de bras n'a jamais tourné. La branche « bras » de `main` a tourné par la ligne de
  commande, mais dans des copies bac à sable assainies seulement, sur des remplaçants (§5, groupe S) ; le code des
  bras (`_run_records`, `run_pair`) a tourné sur des remplaçants. Sur ce dépôt `--arms` n'a jamais été passé.
- Si le lecteur accepte la mise en page des trois lignes de bras : inconnu, elles ne lui ont pas été données. Les
  étiquettes `X:`, `Xδ :`, le numéro d'équation et la déclaration de δ ont été essayés sur des lignes de remplacement.
  Le numéro `(19)` enregistré pour la ligne 729 n'a pas été comparé à la ligne (§2).
- Aucun remplaçant qui **réussisse** côté ℚ(i) dans la forme enregistrée (une seule case multipliée) n'a été trouvé :
  K16 n'est pas de cette forme. La paire de remplaçants qui réussit (E1m, et E1m avec a₆ ↦ 4a₆ muni d'une ligne de
  famille) est du côté ℚ(√−3). Le chemin « bras X₄ réussi » n'a donc été exercé que par morceaux : case a₄, ligne de
  famille et refus de δ = 2 sur NC4, qui échoue à RA et à RB ; réussite de RA et de RB côté ℚ(i) sur K16, dans le
  mode par défaut.
- Les planchers n'ont été exercés que sur des suites tronquées de non-candidats.
- Le verrou a été ouvert dans des dépôts bac à sable seulement ; jamais sur le `SELECTOR.md` de ce dépôt, qui est un
  brouillon.
- G0 contre les équations de bras n'accepte aucun non-candidat : pas de contrôle positif hors des bras.
- H1 : aucun contrôle. Je n'ai pas trouvé de test par comptage de la rationalité des classes.
- Le terme de Mordell–Weil n'est testé que pour la trace +1 (K27).

**Repris d'une source sans redérivation.** S08 : (9), Lemma 17, (17), Observation 18, Remark 21, Lemma 22, Lemmas 25 et
26, Remark 27. RB §1 : la formule de S_p et « bon pour la fibration ⇒ bonne réduction ». L12 l. 451–453 pour H2. S06
Theorem 8.1. SZ : lignes 279, 297, 323, 324 et 121 (les trois dernières d'après RT).

**Lectures (C), non vérifiées par un tiers, ou vérifiées par RT seulement.**
- La forme des tordues cubiques et la lecture de H1 pour M₃ (RT l'a refaite à la main).
- Les équations de K12 et K16 : confirmées par RT (signature, SZ, formes de niveau 12 et 16 par Sage). Les trois pas qui
  mènent de la sortie de `derive_k12.sage` à K12 ne sont dans aucun script (RT F9).
- NC4 et son ρ = 18 : ma lecture, non relue.
- La transcription de K27 depuis l'image : même lecture que l'auteur de v2 et que RT ; elle redonne la ligne 27.
- La complétude de la liste des neuf étiquettes (RT : K(∛c), c ∈ ⟨2, 3⟩ modulo les cubes).

**Points clos ou déplacés depuis v2.**
- « Pourquoi la Table 1 de S05 n'a pas de ligne 12 » (répare F7) : « minimal level » est dit de la Table 2, poids 4
  (S05 l. 696–698) ; la Table 1 est une liste « up to twisting » (S05 l. 29). La forme de niveau 12 est la suite
  d'étiquette (2,0), tordue cubique de la ligne 27 par un caractère de 2 (RT, `rt_chars.log`).
- La ligne d = −3 de la table de S08 (l. 649) : coquille d'après l'arithmétique de RT F11. Elle n'est pas utilisée et
  n'est pas recopiée ici (ledger, item 10).
- H2 (RT F12) : Shi l. 362–369, la torsion du conoyau est p-primaire et l'indice divise disc NS ; la liste des d
  possibles est elle-même prouvée avec « almost all p ».

**Écart relevé dans les journaux antérieurs, sans effet sur les constats.** `rt_chars.log` applique à ses propres
étiquettes le décalage (0, 2) que v2 donnait dans les siennes ; mesuré sur (E1m, E1m3), dans les étiquettes de RT, le
décalage est (0, 1) (`rt_rules.log` le montre aussi : (2,0) → (2,1)). « Au moins un g = 1 » vaut pour les deux décalages.

**Je n'ai pas pu trancher.** Si l'évaluation à la main de G0 sur les bras avant le tag est permise (§1, point 1) : à T0.
Si une porte générale de rationalité des fibres (option (b) de RT F2) est compatible avec l'item 10 du ledger : à T0 ;
non codée. Si 44 premiers suffisent contre une erreur que personne n'a imaginée.

## 9. Réparations après relecture du code (2026-12-08)

Relecture : `briefs/STREAM2_SELECTOR_PID_V2_1_CODE_REVIEW_2026_12_08.md`, constats R1 à R15. Fichiers modifiés :
`checkers/check_pid_regression.py` (version 1.1.0), `checkers/test_pid_regression_controls.py`,
`refs/pid_printed_equations.json` (schéma 2) et sa ligne de `refs/MANIFEST.md`,
`data/certificates/PID_REGRESSION_CONTROLS.json` (régénéré par le mode par défaut), ce brief, deux lignes de `TODO.md`.
Rien n'a été commité par l'auteur des réparations. Les réparations n'ont été relues par personne d'autre que lui.

| Constat | État | Ce qui a changé | Contrôles qui le gardent |
|---|---|---|---|
| **R1**, bloquant : la branche « bras » n'appliquait ni le §4 ni la règle d'appariement | réparé | Verdict par bras calculé (`arm_verdict`), imprimé et écrit. Les deux refus enregistrés sont **évalués** et entrent dans le verdict : ligne de famille relue, N4′. Code de sortie non nul sauf si les deux bras sont réussis (§4). Étiquettes : un échec de G0 des deux côtés n'est plus *shared* ; UNPAIRED ; entrées NOT APPLICABLE avec la raison écrite dans le fichier refs. La l. 738 est déclarée dans `candidate_inputs`. Le certificat des bras porte le sha256 du fichier refs, de `SELECTOR.md`, du certificat des contrôles, le tag et son commit, la racine des sources. Une erreur interne sort en 4, jamais en 1. Exercé sur des remplaçants seulement | V1 à V12, V4b (en processus) ; S1 à S10 (ligne de commande, copies assainies) |
| **R2**, majeur : verrou transférable ; un contrôle à un mot-clé des bras | réparé | `gate_recheck` recalcule la décision sur le `SELECTOR.md` de ce dépôt ; `model_from_entry` et le code des bras revérifient au lieu de croire un objet. `run_arms(tag, r2_root, checker_sha)` ne prend ni décision ni document. Les remplaçants passent par `run_standins(doc, names, p_max)`, qui ne prend que des noms et refuse toute entrée de rôle « arm ». L'ancien contrôle A9b est supprimé : plus aucun contrôle ne tient une décision ouvrante valable pour ce dépôt | A10 à A15, dont A11b |
| **R3**, majeur : RB passait sans rien prédire, RA sur un premier | réparé | Planchers enregistrés (§4), issue *non concluant* en dessous ; n_p = 0 échoue ; premier de calibrage exclu : non concluant | C10 à C13, C15, V7, M7, FLOORS |
| **R4**, majeur : aucun contrôle au-delà du premier premier prédit | réparé | Altération au premier, à un médian et au dernier premier prédit ; suite synthétique qui change d'étiquette à partir de 100 | C5, C5b |
| **R5**, majeur : le mode « bras » ne dépendait que de 20 contrôles ; aucun contrôle n'appelait `main` ; un saut sortait en 0 | réparé | Préalables du §7.3 : recalcul conforme, certificat stocké identique, suite entière relancée avec `--require-all`. Le groupe S appelle `main`, branche « bras » comprise, dans des copies assainies | S1 à S10 ; en particulier S4 et S5 |
| **R6**, mineur : G0 acceptait tout multiple carré pour la ligne lue | réparé | Rapport exactement 1 pour la ligne lue, exactement le facteur enregistré pour la tordue | G0-EQ (forme exacte), V5 |
| **R7**, mineur : marqueurs littéraux, tag quelconque, environnement hérité | réparé, avec une limite dite | Marqueurs élargis et énoncés positifs exigés, « reading of this text Y » compris ; tag annoté, de forme convenue, résolu en commit ; variables `GIT_*` retirées ; lien symbolique refusé. La phrase du §7.1 est corrigée. Limite : la liste des marqueurs est finie ; un faux `git` en tête du `PATH` n'est pas paré (§7.1) | A3 à A9b |
| **R8**, mineur : trois lectures silencieuses ; deux refus contrôlés pour une autre raison | réparé | Les trois lectures sont des refus : nombre de plus d'un chiffre (sauf enregistré) ; `(n)` qui n'est pas le numéro enregistré ; voisines exigées vides. Chaque ligne refusée du contrôle R4 doit l'être pour sa raison annoncée ; les trois lignes demandées par le relecteur y sont, avec le signe moins en tête | R4, R5, R7b, R7c, M8, X1 |
| **R9**, mineur : valeurs tapées | réparé | Date d'exécution lue à l'horloge (`protocol_date` reste la date du protocole) ; premiers de calibrage du fichier refs comparés à ceux du checker au chargement ; `--check` ne compare ni la date, ni les blocs du verrou, ni les versions, et l'imprime ; versions de Python et de sympy enregistrées | M6, A14, S8, S9 |
| **R10**, mineur : contrôles arrêtés par une exception | réparé | Chaque contrôle est une fonction décorée : une exception devient une ligne FAIL qui la nomme, et la suite continue ; un échec du chargement donne une ligne FAIL et le code 1. Dans le checker, trois endroits où une entrée fausse levait une exception donnent maintenant une non-conformité ou un refus : identités de comptage quand une tordue perd un premier ; table d'étiquettes sans valeur en un premier de la règle ; enregistrement auquel manque un champ | M10, C15 ; tableau des mutants ci-dessous, colonnes « exception » |
| **R11**, mineur : clauses de G0 jamais seules | réparé | Trois cas à une seule clause (§5, G0-EQ) et une signature enregistrée altérée. Dit au §4 : les clauses « signature » et « minimal » sont impliquées par l'égalité des coefficients | P12b, P13 |
| **R12**, mineur : autres survivants | réparé | Modèle synthétique NC5 pour le filtre ; ligne de famille d'une autre famille ; pgcd sur tous les n_p ; référence hors `refs/tags` au nom d'un tag de gel ; fichier modifié d'un seul retour à la ligne après le tag ; trois étiquettes recalculées à part | FILTER-C4C6, C7b, V4, C14, A7, A8, T6 |
| **R13**, note pour T0 : ce qui est déjà écrit sur les bras | pas d'action, comme demandé | Rien n'est retiré. Les listes de coefficients tapées de `registered_pairs.arms` restent lisibles par une machine, hors de la garde de rôle ; le checker les charge et ni lui ni la suite ne les évaluent avant le tag ; l'exécution instrumentée décrite plus bas les lit, pour comparaison seulement, et c'est dit. La question du §1, point 1, reste à T0 | — |
| **R14**, note pour T0 : item 10 du ledger | réduit aux ordres | La somme de réseaux de racines est retirée du tableau du §2 ; note datée au §2 | — |
| **R15**, note : muter sur un fichier refs assaini | appliqué | Les mutants tournent dans une copie assainie construite comme celle du relecteur (lignes et enregistrements de bras remplacés) ; jamais dans le dépôt | — |

### Mutants

Méthode. Hors dépôt, dans une copie assainie (`…/tmp/pid21_repair/build_sandbox.py`, d'après le `build_sandbox.py` du
relecteur) : les trois lignes de rôle « arm » y sont écrasées par numéro de ligne par celles de remplaçants, les deux
enregistrements de bras par ceux de remplaçants. Chaque mutant est une substitution de texte dans le checker
(`…/tmp/pid21_repair/mutate.py`, résultats dans `mutants_final2/*.result.json`). Les 38 mutants du relecteur visaient le
code 1.0.0 ; ceux dont le texte a changé ont été **portés à la main** sur le code réparé, avec la même intention :
c'est ma lecture de leur intention, pas la sienne. Un mutant est lancé contre la suite sans le groupe S, puis, s'il
passe, contre la suite entière ; enfin le certificat du mode par défaut est recalculé et comparé à celui de la copie
non mutée, sha256 du checker à part. Le checker non muté passe la suite entière dans cette copie (114 ok, 0 FAIL, 0 skip).
Les fichiers de la copie sont, octet pour octet, le checker et la suite de ce dépôt (sha256 comparés).

| Famille | Mutants | Arrêtés par une ligne FAIL | … par des lignes FAIL qui rapportent toutes une exception rattrapée | … par un refus au chargement (ligne FAIL) | … par une exception au chargement (ligne FAIL) | … par une exception non rattrapée | Suite passée, certificat recalculé différent | Survivants |
|---|---|---|---|---|---|---|---|---|
| relecteur (m01 à m38, et deux variantes de portage, m04b et m31b) | 40 | 37 | 0 | 3 | 0 | 0 | 0 | 0 |
| auteur, premier jet (28 des 30 ; les deux autres sont m11 et m31) | 28 | 25 | 0 | 3 | 0 | 0 | 0 | 0 |
| nouveaux, sur le code des réparations (n01 à n42, et trois variantes) | 45 | 45 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | 113 | 107 | 0 | 6 | 0 | 0 | 0 | 0 |

Les mutants que la relecture avait trouvés survivants ou partiels :

| Mutant du relecteur | Dans la relecture | Aujourd'hui |
|---|---|---|
| m01 : reader: a leading minus (start of a side or of a bracket) is read as plus | survivant | ligne FAIL : R7b |
| m03 : reader: a spaced digit after a variable is an exponent whatever follows | survivant | ligne FAIL : R4 |
| m04 : reader: TAG_RE widened to any bracketed field (literal port) | survivant | ligne FAIL : R4 |
| m12 : primes: the filter compares the orders of Delta only | survivant | ligne FAIL : R10, C7b, P16 |
| m15 : RA: n_p = 0 accepted (q >= 0) | survivant | ligne FAIL : C10 |
| m16 : RA: passes when there is no split prime (ported: the floor of RA is removed) | survivant | ligne FAIL : C11, V7 |
| m18 : RB: only the first three other split primes are predicted | survivant | ligne FAIL : C5, C5b |
| m19 : RB: only the other split primes below 100 are predicted | survivant | ligne FAIL : C5, C5b |
| m20 : RB: passes when a calibration prime is not good for the model (ported) | survivant | ligne FAIL : C13 |
| m21 : RC: gcd over the first five n_p only | survivant | ligne FAIL : C14 |
| m24 : G0: the denominator of the ratio is not tested for squareness | survivant | ligne FAIL : R10, P12, P12b, P16 |
| m26 : gate: any revision name is accepted in place of a tag (ported) | survivant | ligne FAIL : A7 |
| m27 : gate: the comparison with the tagged file ignores surrounding white space (ported) | survivant | ligne FAIL : A8 |
| m28 : main: the refusal branch of the command line is removed (ported) | survivant | ligne FAIL : S3, S7 |
| m29 : main: the arm mode starts even when the controls are not conform (ported) | survivant | ligne FAIL : S4, S5 |
| m33 : run_pair: the family line is not compared, the flag is always true (ported) | survivant | ligne FAIL : V4 |
| m22 : G0: the coefficients outside the slot are not compared | partiel (seul le certificat changeait) | ligne FAIL : R10, P12, P12b, P16 |
| m23 : G0: proportionality of the slot not checked | partiel (seul le certificat changeait) | ligne FAIL : R10, P12, P12b, P16, V4b |
| m34 : tables: the roles of 2 and 3 are exchanged in the nine labels | partiel (seul le certificat changeait) | ligne FAIL : T6 |

Aucun des 113 mutants ne passe à la fois la suite et la comparaison du certificat.

Mutants arrêtés seulement par le groupe S (la ligne de commande en copie assainie) : m28, m29, n02, n07, n14, n15, n15b, n16, n32, n33, n34, n35, n39, n40.
Parmi les lignes FAIL de a02, m09, m10, m11, n07, une rapporte une exception rattrapée (C12, S1) ; les autres lignes FAIL de ces mutants sont des conditions jugées.
Un refus au chargement arrête la suite après une seule ligne FAIL : les autres contrôles ne sont alors pas évalués.

Deux passes antérieures, sur des états antérieurs des deux fichiers, ont servi à trouver ce qui manquait ; leurs
résultats ne sont pas ceux du tableau. Elles avaient laissé deux survivants, m31b (la garde propre de `run_arms`
retirée) et n09b (tout refus de G0 compté comme le refus enregistré), et deux arrêts par une exception dans le
checker lui-même, m37 et a20 (premier jet). Ajoutés en réponse : les contrôles A11b et V4b ; dans le checker, les
trois garde-fous de la ligne R10 ci-dessus ; et le code de sortie 4 sur erreur interne (contrôle S10).
Ce n'est pas une preuve qu'aucune erreur ne passe : les mutants sont ceux que deux lecteurs ont imaginés.

### Ce qui n'a pas été calculé sur les bras, et comment je le sais

- `--arms` n'a été passé qu'à des copies assainies, qui ne contiennent ni ligne ni enregistrement de bras (contrôle S0).
- Dans le dépôt, les entrées de rôle « arm » ne sont nommées que pour observer un refus, le lecteur, le compteur et la
  signature étant remplacés par des fonctions qui lèvent si elles sont atteintes (contrôles A10 à A12) ; aucune liste
  du mode par défaut, aucune opération dérivée, aucun enregistrement de remplaçant ne nomme une entrée de bras (A13).
- Exécution instrumentée, hors dépôt (`…/tmp/pid21_repair/trace_no_arm.py`) : le mode par défaut puis les
  114 contrôles, avec le lecteur, la signature, les deux compteurs, le filtre des premiers et G0 enveloppés.
  Chaque appel compare son entrée aux données de bras du fichier refs, donnée contre donnée : sha256 de la ligne
  contre les sha256 stockés des trois lignes ; modèle contre les coefficients enregistrés (égal hors de la case,
  proportionnel dans la case) ; coefficients enregistrés donnés à G0 contre ceux des deux bras. Sur
  190 appels du lecteur, 5171 de la signature, 4352 du compteur et
  133 de G0 : **0 rencontre**. Le fil a été vérifié sur un remplaçant avant l'exécution.
  Les sous-processus du groupe S ne sont pas instrumentés ; ils tournent dans les copies assainies.
  **À dire sans détour :** cette comparaison lit les deux listes de coefficients tapées des bras (celles que R13
  signale comme lisibles hors de la garde de rôle). Elle ne calcule rien sur elles : ni signature, ni comptage, ni
  règle, ni lecture d'une ligne. Mais son résultat, aucune rencontre, recouvre la partie « coefficients » du contrôle
  retiré au §5 (rejet de E1, E1m, E1m3 par G0 contre les équations de bras), partie forcée par la construction de ces
  surfaces. Si T0 ou le coordinateur juge que c'est déjà de trop avant le tag, ce point est à rayer et cette exécution
  à tenir pour non faite ; les deux points précédents ne dépendent pas d'elle.
  **Décision du coordinateur (2026-12-08) :** cette exécution n'est pas retenue comme argument. Elle a lu les deux
  listes de coefficients tapées des bras pour un test d'égalité, sans rien évaluer sur elles ; par prudence au regard
  de `SELECTOR.md` §4, elle est tenue pour non faite et signalée à T0. L'absence de calcul sur les bras repose sur
  les deux points précédents seulement.
- Ce que cela ne couvre pas : les évaluations à la main antérieures, déclarées au §1 (R13).

### À décider par T0 avant le tag

1. Le nom du tag de gel : `selector-freeze-AAAA-MM-JJ`, annoté (§7.1). Un autre nom oblige à modifier le verrou.
2. La tolérance des planchers (§4).
3. Les deux raisons NOT APPLICABLE côté X₃ (§6).
4. R13 : si les évaluations à la main déjà écrites sur les bras sont compatibles avec `SELECTOR.md` §4 (§1, point 1).
5. R14 : si l'item 10 permet de réécrire la somme de réseaux de racines à côté des ordres (§2).
6. Si une seconde relecture, par un tiers, des réparations est exigée avant l'exécution : elle est due selon moi.

Generated-by: Claude (Fable 5.2), subagent; repaired after the code review, 2026-12-08 (section 9) | Verified-by: checkers/test_pid_regression_controls.py (controls only; no execution on the arms) | Reviewed-by: T0 N
