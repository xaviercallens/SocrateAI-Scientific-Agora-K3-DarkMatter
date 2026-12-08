# P-ID v2.1 — test de non-régression d'un lecteur d'équations et d'un compteur (PROTOCOLE RÉPARÉ ; SEULS LES CONTRÔLES ONT TOURNÉ)

> **État au 2026-12-08.** Version réparée de `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_2026_12_08.md` (v2, laissée telle
> quelle sous son bandeau) d'après la relecture adverse `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_REDTEAM_2026_12_08.md`.
> Décision de T0 du jour, option choisie : « Réparer en test de non-régression — J'applique les réparations (RC devient
> un simple enregistrement, G0 est décrit comme une égalité d'équations), j'écris le lecteur d'équations et le checker
> avec leurs contrôles sur des surfaces non candidates, puis une relecture du code. Exécution sur X₃/X₄ seulement après
> votre tag sur SELECTOR.md. »
> - **Exécuté :** le mode par défaut de `checkers/check_pid_regression.py`, sur seize surfaces qui ne sont pas des
>   candidats, et `checkers/test_pid_regression_controls.py`.
> - **Non exécuté :** tout ce qui touche un modèle de X₃ ou de X₄. Aucune équation de bras n'a été donnée au lecteur,
>   aucun point n'a été compté, aucune règle n'a été évaluée sur M₃, M₄ ou leurs tordues. Le mode « bras » existe, il
>   est verrouillé (§7) et il refuse aujourd'hui.
> - **Relecture adverse du code, faite (2026-12-08, coordinateur) :**
>   `briefs/STREAM2_SELECTOR_PID_V2_1_CODE_REVIEW_2026_12_08.md`. Verdict : *exécutable après le tag, après
>   réparations listées*. Un constat bloquant (R1 : la branche « bras » de `main` sort en 0 quel que soit le verdict des
>   règles, sans verdict par bras) et quatre majeurs (R2 à R5). R1 et R3 ont été relus dans le code par le
>   coordinateur et sont exacts. **Le mode « bras » ne doit pas être exécuté, même après le tag, avant ces
>   réparations.** Le mode par défaut (contrôles sur des non-candidats) n'est pas mis en cause.
> - **Reste dû :** les réparations R1 à R12 ; le tag de T0 sur `SELECTOR.md`.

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
| Réseau de racines, Mordell–Weil, T (L) | A₂ + 2E₈, (0), (2 1 2) : SZ n° 297, l. 1051 | D₄ + 2E₇, Z/(2), (2 0 2) : SZ n° 279, l. 1027 |
| Signature enregistrée (ord c₄, ord c₆, ord Δ) par place (C, à la main, reprise de v2) | t = 0 : (∞, 5, 10) ; t = ∞ : (∞, 5, 10) ; t = −1 : (∞, 2, 4) | t = 0 : (3, ∞, 9) ; t = ∞ : (3, ∞, 9) ; t = 1 : (2, ∞, 6) |
| Corps K, premiers décomposés | ℚ(√−3) ; p ≡ 1 mod 3 | ℚ(i) ; p ≡ 1 mod 4 |
| Liste d'étiquettes | 9 : (a, b), a, b ∈ ℤ/3 | 4 : e ∈ {1, 2, 3, 6} (deux atteignables, §1) |
| Calibrage 𝒫₀ | {7, 13} | {5, 13} |

Aucun type de fibre n'est écrit, ni ici ni dans le fichier refs (ledger, items 3 et 10) : ordres d'annulation et réseaux
de racines seulement. Les lignes de S08 qui portent un symbole de fibre ne sont gardées que par leur sha256, ou par un
préfixe qui s'arrête avant le symbole.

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
- tout caractère hors de {chiffres, t, x, y, δ, +, −, =, (, ), espace}, le trait d'union ASCII compris ;
- tout ce qui n'est pas y² + a₁xy + a₃y = x³ + a₂x² + a₄x + a₆ à coefficients dans ℤ[t].
Autour de l'équation il accepte une étiquette `X:` ou `Xδ :`, un point final, et, après trois espaces ou plus, un
numéro d'équation `(n)` ou la déclaration `(δ ∈ Q∗ ).` ; tout autre texte est refusé. Une ligne qui contient δ est
refusée si aucune valeur n'est donnée. Constaté (B) : la ligne 685 de S08 (K27) est refusée pour « deux nombres de
suite ».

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
- Bras : m = 0 (réseau trivial de rang 2 + 18 = 20 d'après SZ n° 297 et 279).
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
| **G0**, avant tout comptage | **Égalité avec l'équation enregistrée**, à un carré près : poids K3 ; signature égale à celle du §2 ; modèle minimal ; tous les coefficients égaux à ceux de M_S sauf un, a₆ (X₃) ou a₄ (X₄), dont le rapport à celui de M_S est un carré rationnel non nul (c², resp. δ carré) | Oui, sur toute équation autre que l'enregistrée à c² ou δ carré près. N'accepte aucun non-candidat : pas de contrôle positif hors des bras | porte ; **pas un test de H1** |
| **RA**, premiers décomposés | pour tout p ∈ 𝒫 décomposé : (2p − S_p)/3 (X₃), resp. (2p − S_p)/4 (X₄), est le carré d'un entier n_p ≥ 1. Appui : S08 (9) l. 391, (17) l. 510, Lemma 17 l. 472–501 | Oui (§5, CN-A, CN-E). Aveugle à toute tordue quadratique côté ℚ(i) (§6). Après G0 : forcée par S08 Lemma 17 | règle |
| **RB**, par prédiction | les deux valeurs S_p, p ∈ 𝒫₀, désignent une étiquette unique ; sa suite, calculée comme au §2, égale S_p en **tout** autre p décomposé de 𝒫 | Oui sur une surface sans CM, sur une tordue quadratique côté ℚ(√−3) (§5, CN-B). Le calibrage ne peut pas échouer après RA. Passe quel que soit d (§5, CB) | règle |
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

**Verdict d'un bras.** *Réussi* : G0, RA et RB passent sur M_S et M_S′, et tous les contrôles du §5 sont conformes.
*Échoué* : une règle échoue, contrôles conformes. *Non concluant* : un contrôle n'est pas conforme. RC n'entre pas dans
le verdict.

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
| **G0-EQ**, G0 sur des remplaçants : E1m (case a₆) et NC4 (case a₄) pris comme équations enregistrées | accepte l'enregistrée et ses multiples par 4 et 9 ; refuse −1, 2, une autre signature, une autre équation | conforme, 12 cas | … la comparaison de case ou le test de carré sont faux. Ne teste pas H1 |
| **IDENT**, identités de comptage (§3) | toutes vraies | 8 sur 8 | … les opérations de torsion ou le compteur sont faux |
| **NC4-CLOSED** | S_p(NC4) = a_p(y² = x³ − x)·a_p(s² = t³ − t − 1) | égal aux 43 bons premiers | … la boucle sur la base, le terme a₄ ou la fibre à l'infini sont faux |
| **DRY-RUN**, le code de paire du mode « bras » sur deux remplaçants (E1m, a₆ ↦ 9a₆ ; NC4, a₄ ↦ 4a₄ avec sa ligne de famille) | E1m : G0, RA, RB passent, mêmes comptages que E1m et E1m3 ; NC4 : G0 passe, RA et RB échouent, δ = 2 refusé par G0 | conforme | … le code de paire diffère du code des contrôles |

K12 et E1m ont les mêmes S_p aux 43 premiers communs (B ; RT F8), avec T = [2,0,6] et T = [4,2,4] : CB et CL-H1
partagent leurs données.

**Contrôles du lecteur, du compteur, du fichier refs et du verrou** (`checkers/test_pid_regression_controls.py`, 66
contrôles, chacun avec sa ligne « can fail because … ») : 19 lignes ambiguës ou mal formées toutes refusées ; ligne
imprimée altérée refusée au chargement (sha256 de ligne), puis par la ligne du manifeste, puis vue par CP-11 si les deux
sont contournés ; comptages altérés vus par RA (écart de 1 ; quotient entier non carré) et par RB (autre valeur
admissible pour RA) ; compteur muté (fibre à l'infini retirée) qui manque la ligne 11 ; table dégénérée où deux
étiquettes coïncident sur 𝒫₀ ; modèle non minimal refusé ; le verrou (§7). Trente mutations du checker
ont été lancées hors dépôt (`…/tmp/pid21/mutate.py`, journal `mutate.log`) : quatre ont survécu au premier jet des
contrôles (test de carré de RA, minimalité, unicité au calibrage, garde redondante de `run_arms`) et ont chacune reçu un
contrôle ; les trente sont arrêtées aujourd'hui, dont une par une exception Python et non par une ligne FAIL.
Ce n'est pas une preuve qu'aucune erreur ne passe.

**Contrôles retirés ou réduits.**
- *P1, P2* (modèle (3) de S06 et X^(3), côté X₃) : **non codés** dans le checker 1.0.0. Leur rôle déclaré, faire échouer
  le compteur en forme longue ou la lecture, est tenu avant le tag par CP-11 et CP-27 sur des non-candidats. Les valeurs
  imprimées de S06 restent du « connu d'avance » (§1). À T0 de dire s'ils doivent être ajoutés avant l'exécution.
- *N4′* (tordue X₂ de M₄) : réduit à sa partie G0 (δ = 2 n'est pas un carré : refus), la seule qui ne soit pas forcée.
  Sa partie RA est une identité de comptage (RT F4 : lecture dérivée, jamais lancée) ; elle n'est pas comptée.
- Rejet de E1, E1m, E1m3 par G0 contre les équations de bras : forcé par la façon dont ces surfaces sont construites
  (RT F2). Non lancé avant le tag ; remplacé par G0-EQ sur des remplaçants.

## 6. Appariement

Champs de `SELECTOR.md` §2 sur chaque certificat de bras : `arm` ∈ {X3, X4} ; `pair_key` = `PID2.1/<bras>/<tordue 0|1>` ;
`checker_sha` unique pour les deux bras ; `candidate_inputs` = matrice de Gram de T ; équation (fichier, lignes, sha256
des lignes, sha256 du PDF) ; modèle sur ℚ ; paramètre de torsion ; signature enregistrée ; 𝒫, 𝒫₀, liste d'étiquettes.
Dans le certificat des contrôles, ces champs valent `not_run_before_tag` pour X3 et X4.

| Quantité rapportée | Étiquette |
|---|---|
| Verdicts G0, RA, RB, verdict du bras | *shared* s'ils sont égaux ; sinon *differs, uses further inputs* (équation, modèle sur ℚ, torsion) |
| K, d_K, partition décomposé / inerte, type de torsion, taille de la liste | *differs, function of T only* |
| Valeurs S_p, étiquette désignée, g de chaque tordue | *differs, uses further inputs* (modèle sur ℚ, torsion, fibration) ; jamais lu comme une donnée de la surface |
| Signature, réseau de racines | *differs, uses further inputs* (choix de fibration) |
| N4′, partie G0 | **NOT APPLICABLE** côté X₃ : aucune famille de tordues n'est imprimée pour M₃ ; raison à faire accepter par T0 |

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
   Le verrou est une fonction, `arm_gate`. Le mode « bras » refuse sauf si les cinq conditions sont réunies :
   (1) `--arms` est donné ; (2) `SELECTOR.md` ne porte plus aucun de ses six marqueurs de brouillon (titre « NOT YET
   FROZEN », ligne « **Status:** draft », « Not frozen: », « no tag exists », « stays a DRAFT », « freeze N » du pied de
   page) ; (3) il porte « freeze Y » ; (4) `--selector-tag` nomme un tag git dont le `SELECTOR.md` est, octet pour
   octet, le fichier sur disque ; (5) `--verify-source` a trouvé chaque ligne recopiée identique à la couche texte.
   Si le fichier gelé est rédigé autrement, le verrou refuse : il faut alors le modifier dans un commit relu.
   **Constaté aujourd'hui (B) :** refus ; les six marqueurs sont présents, « freeze Y » est absent, aucun tag n'est donné.
   Constaté dans un dépôt bac à sable : le verrou s'ouvre quand les cinq conditions sont réunies, et se referme si l'une
   manque.
2. **Pas avant la relecture adverse du code** (décision de T0). À attaquer en premier : la règle E ; `arm_gate` ; la
   branche « bras » de `main`, jamais exécutée ; `run_arms` ; les dérivations de K12, K16 et NC4.
3. Ordre : `--verify-source` ; contrôles du §5 (le mode « bras » ne démarre pas si l'un n'est pas conforme) ; impression
   de 𝒫 et des exclus ; puis les deux bras dans la même exécution, sous un seul `checker_sha`.
4. **Une règle échoue sur un seul bras.** Enregistré : « défaut du modèle de ce bras », causes à examiner dans l'ordre :
   lecture ou transcription ; 𝒫 ; G0 ; torsion ; lemme cité ; et seulement ensuite l'équation n'est pas la surface
   annoncée. Le résultat de l'autre bras est étiqueté *differs, uses further inputs* et n'est lu ni pour ni contre la
   règle de sélection. Le repli de `SELECTOR.md` §3 n'est pas activé. L'identification par le réseau (tier B) n'est pas
   touchée.
5. **Si le lecteur refuse une ligne de bras** (leur mise en page n'a pas pu être essayée, §8), l'exécution s'arrête
   avant tout comptage ; toute modification du lecteur passe par un commit relu et change le `checker_sha`.

## 8. Ce qui reste non testable ; ce qui n'a pas été vérifié

**Non testable avant le tag, dit sans détour.**
- La branche « bras » de `main` et la lecture des trois lignes de bras n'ont jamais tourné. Les fonctions `run_arms`
  (𝒫 commune aux quatre modèles, champs d'appariement) et `run_pair` ont tourné sur deux remplaçants seulement, avec un
  verrou ouvert dans un dépôt bac à sable.
- Si le lecteur accepte la mise en page des trois lignes de bras : inconnu, elles ne lui ont pas été données. Les
  étiquettes `X:`, `Xδ :`, le numéro d'équation et la déclaration de δ ont été essayés sur des lignes de remplacement.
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

Generated-by: Claude (Fable 5.2), subagent | Verified-by: checkers/test_pid_regression_controls.py (controls only; no execution on the arms) | Reviewed-by: T0 N
