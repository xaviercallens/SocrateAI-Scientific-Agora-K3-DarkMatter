# P-ID v2 — protocole corrigé de non-régression des équations de X₃ et X₄ (PROTOCOLE SEUL)

> **BANDEAU — état au 2026-12-08, après relecture adverse (coordinateur). NE PAS EXÉCUTER TEL QU'ÉCRIT.**
> **Suite (2026-12-08, plus tard).** T0 a choisi « Réparer en test de non-régression ». La version réparée est
> `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_1_2026_12_08.md` ; ce fichier-ci reste tel que relu.
> Relecture : `briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_REDTEAM_2026_12_08.md`. Verdict : *exécutable après réparations*,
> trois défauts bloquants. Le texte ci-dessous est laissé tel que relu ; les réparations ne sont pas appliquées.
> 1. **RC ne peut pas échouer une fois RB passée** (relecture F1). La phrase du §4 « deux tordues d'un même bras ne
>    tombent jamais toutes deux dans {(0,0), (1,0)} » est ce fait même. Vérifié par le coordinateur dans les journaux du
>    relecteur : la paire (K16, K16 tordue par 2), d = −16, passe RA, RB et RC. **La phrase « RC écarte |d| ≠ |d_K| »
>    est retirée** ; RC ne reste possible que comme enregistrement.
> 2. **G0 est une égalité avec l'équation enregistrée, pas un test de H1** (F2). Sa clause de rationalité n'est atteinte
>    par aucun contrôle du côté X₃. Non revérifié par le coordinateur.
> 3. **Le lecteur d'équations et le checker n'existent pas** (F3) ; « parsées, jamais tapées » demande une règle
>    d'exposants que le texte ne donne pas. Constaté : aucun code de ce protocole n'est dans le dépôt.
> 4. **Les deux bras sont forcés** par ce qui est déjà imprimé (relecture, réparations mineures). Après réparation, ce
>    protocole serait un test de non-régression d'un lecteur et d'un compteur ; il ne donnerait aucune information sur d
>    au-delà de la lecture des fibres. C'est la conclusion du §5 de la proposition v3, retrouvée par une autre voie.
> Ce que la relecture confirme : la statistique, les tables de caractères et tous les nombres des contrôles sont
> reproduits par un code indépendant ; les équations dérivées K12 et K16 sont celles annoncées.
> Scripts et journaux des deux agents, copiés hors du dossier temporaire :
> `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2/pid2_scratch/` (`author/`, `redteam/` ;
> sha256 de `SHA256SUMS` : `24d0dfb08e4cf0b6a1173094565fffd4d741483d60fb1f4a7bf9a3d68338463f`).
> Décision d'ouvrir, de réparer ou d'abandonner : T0. Rien ne s'exécute avant son tag sur `SELECTOR.md`.


**Date :** 2026-12-08 · **Pour :** T0 (Xavier) · **Nature :** texte de pré-enregistrement, à relire par un relecteur adverse
avant toute exécution. **Rien n'a été compté sur un modèle de X₃ ou de X₄.** Lu à : worktree `K3-DarkMatter-wt-selector-v2`,
`507dea7`. Destiné à remplacer le §3 de `briefs/STREAM2_SELECTOR_R2_ARITHMETIC_IDENTIFICATION_2026_12_08.md` (bandeau « ne pas exécuter »).

**Tiers.** L = imprimé dans une source lue ici, fichier et lignes ; B = calculé ici, script donné ; C = ma lecture.
**Sources** (`R2/` = `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2/papers/<id>/paper.txt`) :
S08 = `R2/0804.1558v3` (Schütt, rang de Picard 20 sur ℚ ; sha256 du PDF `e77f7cd8…2295`) ; S06 = `R2/math_0605560v3` ;
S05 = `R2/math_0511228v5` ; L12 = `R2/1202.1066v4` ; Shi = `R2/math_0611208v2` ; SZ = `R2/math_0007171v1` ;
Sh = `docs/literature/shioda_2007_mpim_137_k3_sphere_packings.txt` ; RB = `briefs/STREAM2_SELECTOR_REDTEAM_B_2026_12_08.md`.

**Ce qui a été lancé pour écrire ce texte (B).** Dossier `/home/callensxavier_gmail_com/.claude/jobs/31f1e8de/tmp/pid2/` :
`derive_k12.sage`, `controls.sage`, `controls2.sage` (bibliothèque `controls_lib.sage`), `check_controls_structure.sage`,
lancés avec Sage ; sorties `controls_counts.json`, `controls2_counts.json`, `controls_rules.json`. Comptages exacts sur **neuf surfaces qui ne sont pas des candidats**
(K27, K12, K16, E1, E1m, E1m3, NC1, NC2, NC3 ; définies au §5), aux premiers 5 ≤ p < 200, et arithmétique sur des
caractères de Hecke (aucune surface). Sur les équations des bras : seulement de l'algèbre à la main (ordres d'annulation,
un changement de variable).

## 1. Question posée, et ce qu'une réussite établirait / n'établirait pas

**Question, par bras S ∈ {X₃, X₄}.** « L'équation M_S lue dans la source, et sa tordue enregistrée, passent-elles G0, RA,
RB et RC (§4) aux premiers de 𝒫 (§2) ? » Une réponse binaire par règle.

**Plafond.** La phrase du relecteur B reste le plafond de ce que RA et RB disent
(`briefs/STREAM2_SELECTOR_PROPOSAL_V3_2026_12_08.md` l. 236–239) : les traces de Frobenius hors du réseau trivial
coïncident, aux premiers listés, avec une torsion de la forme de poids 3 à multiplication complexe par le corps attendu ;
la surface n'est pas distinguée des autres K3 singulières de même corps ; l'équation n'est reliée à aucune famille du programme.

**Ce que RC ajoute, exactement, et sous quelles hypothèses.** S08 imprime (l. 508–527) : pour X de rang de Picard 20 sur
ℚ et de discriminant d = N²·d_K, à tout bon premier décomposé, « p = x_p² + D y_p² such that a_p = 2(x_p² − D y_p²) and
4D y_p² = M_p² |d| » (17), puis « N | gcd(y_p ; p good split prime for X). Hence, if for instance there was one y_p = 1
resp. y_p = ½ occurring, then d = d_K » (Observation 18). RC vérifie cette condition suffisante. Si RC passe, la conséquence
imprimée est N = 1, soit d = −3 (resp. −4), **à condition que** :
- H0 : les énoncés cités soient justes (non redérivés ici ; la preuve du Lemma 26 de S08 est omise dans la source, l. 757–758) ;
- H1 : toutes les classes de Néron–Severi du modèle soient définies sur ℚ. C'est la porte symbolique G0 qui la porte, pas
  les comptages : **les comptages ne voient pas H1** (B, contrôle CL-H1 : une surface de |disc NS| = 12 obtient g = 1) ;
- H2 : le plongement NS(X) → NS(X_p) soit primitif au premier utilisé. S08 n'imprime que « For almost all p » (l. 314) ;
  L12 l. 451–453 rapporte Elsenhans–Jahnel : « primitive (i.e. the cokernel is torsion-free) in a wide range of cases
  including smooth surfaces over Q with good reduction at 𝔭 ≠ 2ℤ » (lu sur l'image de la page 10). Seconde main ;
- H3 : la surface soit une K3 de rang 20 à CM par K : G0 donne le rang du réseau trivial, RA et RB un nombre fini de premiers.

**Ce que cela ne change pas.**
1. Pour une équation correctement transcrite, la réussite est **prédite** par théorème et par la table du §4 (B) : P-ID v2
   reste un test de non-régression d'un lecteur d'équations. Il peut échouer sur une erreur de transcription, de lecture
   ou de code, et sur une erreur dans une source citée.
2. Le gain porte sur un seul point : parmi les K3 de rang 20 sur ℚ à CM par K (|d| ∈ {3, 12, 27}, resp. {4, 16} : S08
   Theorem 1 l. 43–45, table l. 647–663), RC écarte |d| ≠ |d_K|, ce que R1–R3 de l'ancien protocole ne faisaient pas.
   Vu sur trois non-candidats (K12, K27, K16 : RA et RB passent, RC non). Ce n'est pas un chemin indépendant des données
   de fibres : H1 vient de la même lecture de l'équation que la jambe « réseau » (Shioda–Tate).
3. **Connu d'avance, à déclarer.** Côté X₃, l'issue de RC est déjà imprimée pour un autre modèle sur ℚ : S06 l. 590–591
   (« inherits the trivial action of Gal(Q̄/Q) on NS(X^(d)) ») et l. 597–598 (X^(3), « with trace 11 at 7 »), d'où
   (2·7 − 11)/3 = 1. Pour le modèle non tordu de S06, les traces imprimées l. 139–140 donnent n_p = 3, 3, 3, 6, 3 en
   p = 7, 13, 19, 31, 37 : issue « non décidée ». Côté X₄ rien n'est imprimé (asymétrie de la littérature).
4. Rien sur la sélection, sur AM-10, ni sur le lien entre une équation et cooper_s7 / cooper_s10 (écarts G1 et G2 du
   brief R2, §3.7, inchangés). Aucune observable.

## 2. Entrées fixées d'avance

| Entrée | Bras X₃ | Bras X₄ |
|---|---|---|
| Modèle M_S (L) | « X : y² = x³ − t⁵(t + 1)² », S08 Lemma 26, l. 749–755 | « X : y² = x³ − t³(t − 1)² x (19) », S08 Lemma 25, l. 726–733 |
| Même surface dans la source épinglée | Sh l. 936–941, « y² = x³ + t + 1/t − 2 » ; x → x/t², y → y/t³, t → −t donne M₃ (C, à la main ; RB F8) | Sh l. 946–951 imprime un autre modèle (réseau de racines 2E₈ + 2A₁ d'après RB F8) ; **non utilisé ici** |
| Tordue enregistrée M_S′ | cubique, c = 3 : y² = x³ − 9 t⁵(t + 1)² (forme y² = x³ − c² t⁵(t+1)² : C ; « cubic twist », l. 755) | quadratique, δ = 4 : « X_δ : y² = x³ − δ t³(t − 1)² x », l. 738 ; « if and only if δ is a square », l. 743–745 |
| Réseau de racines, Mordell–Weil, T (L) | A₂ + 2E₈, (0), (2 1 2) : SZ n° 297, l. 1051 | D₄ + 2E₇, Z/(2), (2 0 2) : SZ n° 279, l. 1027 |
| Signature enregistrée : (ord c₄, ord c₆, ord Δ) par place (C, à la main) | t = 0 : (∞, 5, 10) ; t = ∞ : (∞, 5, 10) ; t = −1 : (∞, 2, 4) | t = 0 : (3, ∞, 9) ; t = ∞ : (3, ∞, 9) ; t = 1 : (2, ∞, 6) |
| Corps K, premiers décomposés | ℚ(√−3) ; p ≡ 1 mod 3 | ℚ(i) ; p ≡ 1 mod 4 |
| Liste de caractères 𝓛_S (ramification permise en 2 et 3) | 9 : ψ₂₇·(2ᵃ3ᵇ/·)₃, a, b ∈ ℤ/3 | 4 : f₁₆ ⊗ (e/·), e ∈ {1, 2, 3, 6} |
| Calibrage 𝒫₀ (B : sépare 𝓛_S) | {7, 13} | {5, 13} |

- **Lecture des équations.** Elles sont parsées depuis `R2/0804.1558v3/paper.txt` aux lignes citées, jamais tapées ; le
  fichier est à épingler au dépôt avant l'exécution. Aucun type de fibre n'est écrit ici pour les bras (ledger, items 3 et
  10) : réseaux de racines et ordres d'annulation seulement.
- **Premiers 𝒫 (répare F16).** p premier, 5 ≤ p ≤ 199, « bon pour la fibration » pour les quatre modèles de bras à la
  fois : le multi-ensemble des (ord c₄, ord c₆, ord Δ) sur les points géométriques de P¹ (poids K3 : 8, 12, 24, place à
  l'infini comprise) est le même modulo p que sur ℚ̄, et le modèle est minimal en chaque place. Fonction `signature` de
  `controls_lib.sage`. La liste, et les premiers exclus, sont imprimés avant tout comptage. La même 𝒫 sert aux deux bras ;
  seule la partition décomposé / inerte change. Attendu à la main : aucun exclu (C).
- **Ce qui est compté.** N_W(p) = nombre de points sur F_p du modèle de Weierstrass projectif au-dessus de P¹(F_p), fibre à
  l'infini comprise (aᵢ remplacé par son coefficient de t^{2i}). Entiers exacts. Fonction `S_p`, même fichier.
- **Tables calculées avant tout comptage (B, `controls2.sage`, aucune surface).** Les coefficients des 9 et des 4 formes
  sont recalculés depuis le caractère de Hecke ; (0,0) redonne la ligne 27 de la Table 1 de S05 (l. 710) aux six premiers
  décomposés ≤ 53, e = 1 la ligne 16 (l. 706) aux sept. La Table 1 n'a pas de ligne 12.

## 3. Statistique

S_p := N_W(p) − (p + 1)² = Σ_v Σ_x χ(D_v(x)), avec D_v = 4x³ + b₂x² + 2b₄x + b₆ sur la fibre v.

**Formule (RB §1, l. 32–64 ; reprise, non redérivée) :** pour p bon pour la fibration,
S_p = t_p + p·Tr(Frob_p | MW(X_ℚ̄) ⊗ ℚ), où t_p est la trace sur la partie transcendante. S_p = t_p quand le rang de
Mordell–Weil **géométrique** est nul, c'est-à-dire quand le réseau trivial est de rang 20.

**Traitement du terme de Mordell–Weil.**
- Bras : M₃, M₃′, M₄, M₄′ ont un réseau trivial de rang 2 + 18 = 20 (SZ n° 297 et 279, L ; la signature du §2 est
  revérifiée par G0). Donc S_p = t_p, sans soustraction.
- Contrôle K27 : rang 1, section P définie sur ℚ (S08 l. 691–693, L) ; t_p = S_p − p. Vérifié (B) : S_p − p égale le
  coefficient du caractère (0,0) aux 21 premiers décomposés < 200 (dont les six valeurs imprimées de la ligne 27) et
  S_p = p aux 23 inertes ; sans la soustraction, RA passe en 0 premier sur 21. C'est le seul test numérique fait ici du
  terme correctif ; il ne couvre que la trace +1.
- Aucune surface de rang de Mordell–Weil géométrique > 0 sans source imprimée pour l'action de Galois n'est utilisée
  (répare F1, F6).

## 4. Règles de réussite

n_p désigne 2y_p pour X₃ (y_p ∈ ½ℕ) et y_p pour X₄ (y_p ∈ ℕ), notations de S08 (17).

| Règle | (a) Ce qu'elle vérifie | (b) Échec constaté ou imprimé sur une surface qui n'est pas la cible | (c) Répare |
|---|---|---|---|
| **G0**, avant tout comptage, symbolique | l'équation parsée a les poids K3, la signature enregistrée en trois places rationnelles, est minimale ; condition de rationalité : X₃, la valeur de B/(t+1)² en t = −1 est un carré non nul (C) ; X₄, δ est un carré (L, S08 l. 740–745) | B : E1, E1m, E1m3 (exposants (4,3) au lieu de (5,2)) ont la signature (∞,3,6), (∞,4,8), (∞,5,10) : rejet. L : X_δ avec δ = 2 : rejet | F16, F18 ; porte H1 ; F10 pour les erreurs d'exposants |
| **RA**, premiers décomposés | pour tout p ∈ 𝒫 décomposé : (2p − S_p)/3 (X₃), resp. (2p − S_p)/4 (X₄), est le carré d'un entier n_p ≥ 1. Appui : S08 (9) l. 391, (17) l. 510, Lemma 17 l. 472–501 | B : NC1 (ρ = 18), échec dès p = 7, réussite en 1 premier sur 21 ; NC3, échec dès p = 5, 1 sur 21 ; **E1 (CM par ℚ(√−3), \|disc NS\| = 12), échec dès p = 7, réussite en 9 sur 21, alors que l'ensemble permis de l'ancienne R2 l'accepte en 21 sur 21** | F4 (ensemble de 3 valeurs au lieu de 6, resp. 2 au lieu de 4) ; F7 |
| **RB**, un seul caractère, par prédiction | les deux valeurs S_p, p ∈ 𝒫₀, désignent un élément unique de 𝓛_S ; ses coefficients, recalculés depuis le caractère, égalent S_p en **tout** autre p décomposé de 𝒫. Relation entre tordues : X₃, caractère(M₃′) = caractère(M₃) + (0, 2) (convention du script, calibrée (B) sur E1m → E1m3 : (1,0) → (1,2)) | B : NC1, NC2, NC3 et E1 ne coïncident avec aucun élément de 𝓛 | F4 (liste finie, séparation calculée d'avance, n₀ = 2, P_max = 199 fixés) |
| **RC**, pgcd | g(M) := pgcd des n_p sur les p décomposés de 𝒫. Réussite : g = 1 pour **au moins une** des deux tordues du bras. Appui : S08 Observation 18, l. 518–527 ; Remark 21, l. 577–582 | B : K12 (d = −12), g = 2 ; K27 (d = −27), g = 3 ; K16 (d = −16), g = 2 ; les trois passent RA et RB | F7 ; rend F1 bilatéral |

**Pourquoi « au moins une des deux tordues » (B, table de `controls2.sage`).** Sur les 21 premiers décomposés < 200 :
g = 3 pour le caractère (0,0), g = 2 pour (1,0), g = 1 pour les sept autres ; côté ℚ(i), g = 2 pour e = 1 et g = 1 pour
e = 2, 3, 6. La tordue enregistrée décale le caractère de (0, 2), resp. de e = 2 : deux tordues d'un même bras ne tombent
jamais toutes deux dans {(0,0), (1,0)}, resp. {1}. Les trois issues possibles de RC sur un seul modèle de X₃ sont donc
« d = −3 », « {−3, −27} » et « {−3, −12} » ; avec deux tordues, l'issue « non décidée » n'existe plus pour une équation
juste. La tordue qui donne g = 1 est un artefact du modèle sur ℚ, pas une donnée de la surface (RB F11).

**Ce qui n'est pas une règle.**
- *Premiers inertes, S_p = 0.* Identité de symétrie de ces modèles (RB F3). Vérifié (B) : nulle aux 23 inertes sur NC1 et
  aux 22 sur NC3, deux surfaces de ρ = 18, qui ne sont donc pas des K3 singulières. Elle est calculée comme contrôle de
  code, sans poids.
- *Relation entre M₄ et M₄′.* S_p(M₄′) = (2/p)·S_p(M₄) est une identité du comptage (x → 2x) : relecture, pas un test.
  Le comptage de M₄′ est fait quand même, par le même code que M₃′.

**Constats de RB traités ailleurs que dans une règle.** F8 : M₃ est l'équation de Sh (§2). F15 : P1 aux dix premiers
p ≥ 5 (§5). F17 : clos par les tables du §2. F2, F5, F6, F9, F14 : contrôles retirés ou remplacés (§5).

**Verdict d'un bras.** *Réussi* : G0, RA, RB, RC passent et tous les contrôles du §5 se comportent comme enregistré.
*Échoué* : une règle échoue, contrôles conformes. *Non concluant* : un contrôle n'est pas conforme.

## 5. Contrôles

Surfaces (aucune n'est un candidat ; équations dans `controls.sage`, `controls2.sage`) :
- **K27** : S08 Example 23, l. 680–698 (équation relue sur l'image de la page 12), d = −27, « X has Picard rank 20 over Q ».
- **K12** : y² = x³ − 3t³(5t + 4)x + 2t⁵(2t² + 5t + 20), dérivée ici (`derive_k12.sage`, C puis B) de la configuration
  « [2, 3, III*, II*] », MW {0}, de la table de S08 (l. 654) ; la fibre « I3 » est déployée (B, `check_controls_structure.sage` :
  en t = 1, x³ − 27x + 54 = (x − 3)²(x + 6), et 9 est un carré), condition de S08 l. 665–667.
- **K16** : y² + 4(t² − 1)xy + 4t²(t² − 1)²y = x³ + t²(t² − 1)x², dérivée ici de S08 l. 673–678 (changement de base
  quadratique de la surface rationnelle « [1, 4, 1*] » à section de 4-torsion ; (0, 0) est d'ordre 4, B, même script), d = −16.
- **E1** : y² = x³ − t⁴(t + 1)³ ; **E1m** : y² = x³ + t⁴(t + 1)³ ; **E1m3** : y² = x³ + 9t⁴(t + 1)³. Réseau trivial
  U + E₈ + E₆ + D₄, de déterminant 12, sans torsion possible : |disc NS| = 12 (C), donc pas X₃.
- **NC1, NC2, NC3** : famille de Sh (1.2), (α, β) = (0, 2), (1, 2), (2, 0) ; ρ = 18, 19, 18 (C, d'après Sh (1.4) l. 79).

| Contrôle | Attendu | Observé ici (B) | Peut échouer parce que … |
|---|---|---|---|
| **CP-27**, positif, chaîne ℚ(√−3) et terme de Mordell–Weil | S_p − p = coefficient de (0,0), soit la ligne 27 de S05 là où elle est imprimée (S08 Remark 21 : « the unique newform of weight 3 and level \|d\| ») | conforme, 21 sur 21 ; inertes 23 sur 23 | … le terme correctif, la fibre à l'infini ou le compteur en forme longue sont faux : sans la soustraction, 0 sur 21 |
| **CP-16**, positif, chaîne ℚ(i) (répare F9) | S_p = coefficient de e = 1, soit la ligne 16 de S05 là où elle est imprimée | conforme, 21 sur 21, dont les sept valeurs imprimées −6, 10, −30, 42, −70, 18, 90 | … l'équation de K16 est dérivée ici, pas imprimée : une tordue par un signe change les valeurs (E1 contre E1m) |
| **CB**, aveuglement : K12, K27 aux règles de X₃ ; K16 à celles de X₄ | RA et RB **passent** | 21 sur 21 ; caractères (1,0), (0,0), e = 1 | … RA et RB dépendraient de N, ou le modèle dérivé serait dans la mauvaise classe de torsion |
| **CN-C**, négatif de RC : les mêmes trois | RC **ne rend pas** g = 1 (N = 2, 3, 2 divise g) | g = 2, 3, 2 | … g n'est pas contraint par le code : E1m3, de même \|disc NS\| = 12, rend g = 1. N \| g est un théorème sous H1 seulement |
| **CN-A**, négatif de RA : NC1 (règles X₃), NC3 (règles X₄) | RA échoue | échec en 20 premiers sur 21 chacun | … une trace sans CM satisfait RA en un premier isolé (vu : p = 163, p = 17) ; la règle porte sur tous les décomposés |
| **CN-E**, erreur d'exposant : E1 | G0 rejette ; RA échoue | rejet ; échec en 12 sur 21 | … le rejet par RA tient à un signe : E1m passe RA (21 sur 21, g = 2). Seul G0 rejette les trois |
| **CL-H1**, limite de RC : E1m3 | G0 rejette | G0 rejette ; **RA 21 sur 21, RB désigne (1,2), g = 1** | … G0 est un chemin de code séparé : sans lui, E1m3 obtiendrait une réussite complète avec \|disc NS\| = 12 |

**Contrôles retirés, résultat forcé.** N1 croisé (F14). N3, voisin non CM : NC2 est non nul aux 23 inertes des deux corps
(B), pour la raison de F6 et non par détection de la CM. Tordue quadratique de M₃ ou de M₄ (le N4 réparé de F2, côté X₃) :
S_p ↦ (δ/p)·S_p, simple relecture. R5 et les plans doubles (F5). Quartique de Fermat (F9).

**Contrôles côté bras, à l'exécution seulement (ce sont des comptages sur des modèles des candidats).**
- P1, P2 (X₃) : modèle (3) de S06 aux dix premiers 5 ≤ p ≤ 37 (l. 139–140) et X^(3), trace 11 en 7 (l. 597–598). Peut
  échouer parce que le compteur en forme longue ou la lecture de l'équation sont faux. Pas de pendant imprimé pour X₄.
- N4′ (X₄) : tordue biquadratique X₂ de M₄ : G0 rejette (2 n'est pas un carré) et RA doit échouer (S08 l. 491–493 :
  « 2(x ∓ 2y)² ≠ 4n² »). Comptage nouveau, pas une relecture. Le pendant côté X₃ est une relecture (ci-dessus).

## 6. Appariement

Champs de `SELECTOR.md` §2 (l. 77–95) sur chaque certificat : `arm` ∈ {X3, X4} ; `pair_key` = `PID2/<règle ou
contrôle>/<tordue 0|1>` ; `checker_sha` unique pour les deux bras et pour les contrôles ; `candidate_inputs` = matrice de
Gram de T ; équation (fichier source, sha256, lignes) ; paramètre de torsion ; fibration (signature enregistrée) ; 𝒫, 𝒫₀, 𝓛_S.

| Quantité rapportée | Étiquette |
|---|---|
| Verdicts G0, RA, RB, RC, verdict du bras | *shared* s'ils sont égaux ; sinon *differs, uses further inputs* (équation, modèle sur ℚ, torsion) |
| K, d_K, partition décomposé / inerte, ordre du groupe des unités, type de torsion (cubique / quadratique), taille de 𝓛 | *differs, function of T only* |
| Valeurs S_p, caractère désigné, g de chaque tordue, tordue qui donne g = 1 | *differs, uses further inputs* (modèle sur ℚ, torsion, fibration) ; jamais lu comme une donnée de la surface |
| Signature, réseau de racines | *differs, uses further inputs* (choix de fibration) |
| P1, P2 | **NOT APPLICABLE** côté X₄ : aucune table de traces imprimée pour un modèle de X₄ ; raison à faire accepter par T0 |
| N4′ | apparié ; côté X₃ le pendant est une relecture, déclarée comme telle |

Asymétries déclarées : (i) la seconde tordue est un comptage nouveau côté X₃ et une relecture côté X₄ (fonction de T :
unités) ; (ii) deux contrôles d'aveuglement côté ℚ(√−3), un côté ℚ(i) ; (iii) la preuve de H1 est imprimée pour M₄ et omise
pour M₃ ; (iv) M₃ est aussi l'équation de la source épinglée Sh, M₄ non.

## 7. Conditions d'exécution

1. **Pas avant le tag de T0 sur `SELECTOR.md`** (§4, l. 216–217 : « Nothing that uses X₃ as "the" K3 starts before the
   freeze »). Compter sur M₃ ou M₄ est un calcul nouveau sur les candidats.
2. **Pas avant une seconde relecture adverse de ce fichier**, scripts fournis. Points à attaquer en premier : G0 et H1 ;
   H2 ; la preuve omise du Lemma 26 ; les dérivations de K12 et K16 ; le caractère forcé de chaque règle et contrôle.
3. Ordre : épinglage de S08 ; impression de 𝒫, des signatures, des tables de caractères, du `checker_sha` ; contrôles du §5 ;
   puis les deux bras dans la même exécution.
4. **Une règle échoue sur un seul bras.** Enregistré : « défaut du modèle de ce bras », causes à examiner dans l'ordre :
   transcription ou parsing ; 𝒫 ; G0 ; torsion ; lemme cité ; et seulement ensuite l'équation n'est pas la surface
   annoncée. La ligne de modèle explicite du bras est retirée en bande. Le résultat de l'autre bras est étiqueté *differs,
   uses further inputs* et n'est lu ni pour ni contre la règle de sélection. Le repli de `SELECTOR.md` §3 n'est pas activé :
   ce contrôle n'est ni (S) ni (H). L'identification par le réseau (tier B) n'est pas touchée.
5. **Une réussite** est un test de non-régression d'un lecteur d'équations. Elle ne dit rien de la sélection ni de la
   physique, et n'attache aucune observable à X₃ ou X₄.

## 8. Ce que ce protocole ne fait pas ; ce qui n'a pas été vérifié

**Ne fait pas.** Ne relie aucune équation à cooper_s7 ou cooper_s10 (G1, G2). Ne teste pas H1 par comptage : je n'ai pas
trouvé de test par comptage de la rationalité des classes (le comptage de Weierstrass y est aveugle, RB §1). Ne classe ni ne
sélectionne. N'utilise pas le second modèle de X₄ (Sh l. 946–951), ni les sextiques de Takatsu.

**Repris d'une source sans redérivation.** S08 : (6)–(9), Lemma 17, (17), Observation 18, Remark 21, Lemma 22, Lemmas 25 et
26, Remark 27, Theorem 1 (attribué à Elkies), Theorem 4 (Livné, non lu). RB §1 : la formule de S_p et « bon pour la
fibration ⇒ bonne réduction de X ». L12 l. 451–453 pour H2 : la source écrit « embedding (7) », le contexte désigne le
plongement de spécialisation (6) ; Elsenhans–Jahnel n'est pas sur disque. Shi, Corollary 2.2.2 (l. 368–369), ne couvre que
la réduction supersingulière. SZ : lignes 279 et 297 seulement. S06 : l. 135–140, 590–601, 671–675.

**Mes lectures (C), non vérifiées par un tiers.**
- La forme y² = x³ − c²t⁵(t+1)² des tordues cubiques et la condition de rationalité de G0 côté X₃.
- La complétude de 𝓛₃ (neuf caractères cubiques à coefficients rationnels non ramifiés hors de 2 et 3 ; S06 l. 156–162
  imprime les trois de conducteur en 3) et de 𝓛₄.
- Les équations de K12 et K16. Leur accord avec les formes de niveau 12 et 16 en 21 premiers est un indice, pas une preuve
  qu'elles sont les surfaces de la table de S08.
- |disc NS| = 12 pour E1, E1m, E1m3 ; ρ de NC1, NC2, NC3.
- Le changement de variable de Sh vers M₃ et les signatures du §2, faits à la main.

**Je n'ai pas pu trancher.**
- Si la condition de rationalité de G0 (un coefficient dominant, pas un type de fibre) est compatible avec l'item 10 du
  ledger : à T0.
- Si le Lemma 26 couvre bien « M₃ lui-même est de rang 20 sur ℚ » : sa preuve est omise.
- Le caractère que portent M₃ et M₄ : non calculé, par règle. La table du §4 rend ce point sans effet sur le verdict.
- Pourquoi la Table 1 de S05 (« minimal level ») n'a pas de ligne 12 alors que S08 Remark 21 nomme une forme de niveau 12.
- La ligne d = −3 de la table de S08 (l. 649) : l'image de la page 12 porte « [1³, 3, 12*] », Z/4, « Lem. 26 » ;
  l'incohérence relevée par le brief R2 reste entière.
- Si 44 premiers suffisent contre une erreur que je n'ai pas imaginée ; la table ne couvre que les 9 et 4 caractères de 𝓛.

**Écarts avec les briefs antérieurs.** (1) Les surfaces « de discriminant −27 » (S08 l. 613) et −12, −16 (Sh, n = 2) du
contrôle B1 de R2 sont celles des réseaux **imprimitifs** 3A₂, 2A₂, 2(⟨2⟩⊕⟨2⟩) : S08 Lemma 22 (l. 596–621) dit qu'aucun
modèle n'en a le rang 20 sur ℚ ; les surfaces de la table (l. 647–663) en sont d'autres. (2) v3 §5 et RB F7 annoncent deux
issues pour RC côté X₃ ; il y en a trois, et deux tordues suffisent à décider. (3) Le N4 réparé de RB F2, côté X₃, est une
relecture. (4) RB F9 (« no positive control exists for the ℚ(i) side ») : K16 en est un, sur une équation dérivée.

Generated-by: Claude (Fable 5.2), subagent | Verified-by: none (protocol only; no execution) | Reviewed-by: T0 N
