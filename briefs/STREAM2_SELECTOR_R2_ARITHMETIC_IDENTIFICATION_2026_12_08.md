# R2 — Un contrôle d'identification arithmétique qui tourne à l'identique sur les deux bras (X₃, X₄)

> **Note datée, 2026-12-08, même jour (corrections en bande après relecture adverse ; détail et dérivations dans
> `briefs/STREAM2_SELECTOR_REDTEAM_B_2026_12_08.md`).** Le protocole du §3 ne doit pas être exécuté tel qu'écrit.
> 1. **§3.3, affirmation de conception.** S_p est la trace de Frobenius sur le complément du réseau trivial, soit la
>    trace transcendante **plus** p fois la trace sur le groupe de Mordell–Weil géométrique tensorisé par ℚ. Elle n'égale
>    la trace transcendante que si le rang de Mordell–Weil **géométrique** est nul ; la finitude sur ℚ(t) ne suffit pas.
> 2. **Contrôle B1.** Les surfaces proposées ont un rang de Mordell–Weil géométrique non nul : B1 échouerait là où le
>    texte annonce qu'il réussit.
> 3. **Contrôle N4, bras X₄.** Une tordue quadratique du modèle B4 réussit R4 ; le contrôle ne peut pas échouer.
> 4. **Règle R1.** Sur les six modèles de bras, elle tient par une identité de symétrie valable aussi pour des surfaces
>    sans multiplication complexe : elle ne peut pas échouer et ne porte aucune information.
> 5. **Règles R3 et R5, contrôles N1 et N3.** Résultat forcé d'avance (voir le rapport, F4, F5, F6, F14).
> 6. **§3.7, écart G4.** Faux : les deux fibres supplémentaires du modèle A4 sont en t = ±1, points rationnels.
>    **§3.2 :** les modèles A3 et B3 sont la même équation, à un changement de variables près.
> 7. **§2.4, « ne distingue pas ».** L'Observation 18 de Schütt n'imprime que −3 contre −27, « a priori », et dit qu'une
>    seule petite valeur peut fixer d. Les valeurs −12, −16 et −64 sont une lecture (C) d'une autre source.
> Ces sept points sont ceux du relecteur ; le coordinateur a revérifié à la main les points 4 et 6 seulement.

**Date :** 2026-12-08 · **Pour :** T0 (Xavier) · **Nature :** paquet de LECTURE et de CONCEPTION. Aucun calcul n'a été lancé,
aucun dépôt modifié, rien n'est attaché à une observable. Les énoncés sont de tier **L** (imprimé dans une source lue,
citée avec lignes) ou **C** (ma lecture ou ma conception, non vérifiée par un checker).
**Lu à :** K3-DarkMatter `origin/stream2/selector-freeze-options-2026-12-07` = `97c47a9`.

## Réponse courte

**Oui, un contrôle d'identification symétrique entre les bras est supporté par les sources — mais seulement comme
contrôle du MODÈLE explicite, pas du sélecteur.** Raison en une phrase : pour une surface K3 singulière définie sur ℚ, la
trace de Frobenius sur la partie transcendante est le coefficient d'une forme nouvelle de poids 3 à multiplication
complexe par ℚ(√d) (Livné, cité par Schütt et Elkies–Schütt), donc compter des points sur l'équation teste, par un
chemin de calcul indépendant de l'arithmétique des réseaux, que l'équation est bien une surface à CM par le bon corps ;
un modèle faux échoue.

Trois limites, à lire avant le reste :
1. Le résultat attendu sur chaque bras est **fixé d'avance par T** (par théorème). Rien dans cette arithmétique ne peut
   sortir différemment pour X₃ et X₄ d'une façon qui ne soit pas forcée par D = −3 contre D = −4 (§4, question 5).
2. Le comptage de points voit le **corps CM**, c'est-à-dire le discriminant **à un carré près**, et la classe de
   torsion (twist) du modèle. Il ne distingue pas d = −3 de d = −12 ou −27, ni d = −4 de d = −16 ou −64 (§2.4). Le
   discriminant exact reste l'affaire de la jambe « réseau » (Shioda–Tate), déjà au dossier pour X₃ seulement.
3. Le dossier du programme n'a **pas** de chaîne « cooper_s10 → modèle explicite » : le bras X₄ du contrôle porterait
   sur un modèle de la littérature, pas sur un membre de la famille du programme (§3.7, écart G2).

Convention de ce document sur les fibres : les sources impriment des types de Kodaira pour leurs surfaces. Je les ai
**omis des citations** (marque `[…]`) et je décris les fibrations par réseaux de racines et groupes de Mordell–Weil,
comme le font déjà `TW2_RHO20_LOCI.json` et `SELECTED_K3_DOSSIER.json`. La question de savoir si une surface de la
littérature « est » un lieu cooper_s7/s10 au sens des items 3 et 10 du ledger est signalée au §3.6 et laissée à T0.

Conventions de signe : Elkies–Schütt et Schütt écrivent d = disc NS < 0 (d = −3, −4) ; Takatsu et Vinberg écrivent
« discriminant 3, 4 ». Notation des formes : Shimada–Zhang et Takatsu donnent la matrice de Gram (a b ; b c), donc
X₃ ↔ (2,1,2) et X₄ ↔ (2,0,2) ; le programme écrit les formes réduites (1,1,1) et (1,0,1).

Chemins : `R2/` = `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2/papers/<id>/paper.txt` ;
`lit/` = `docs/literature/` du dépôt à la référence ci-dessus. « l. » = numéro de ligne du fichier texte.

---

## 1. Modèles explicites imprimés (question 1)

### 1.1 Ce que le dossier du programme contient déjà (lu dans les certificats)

| | X₃ (cooper_s7, z = ∞) | X₄ (cooper_s10, z = ∞) |
|---|---|---|
| `SELECTED_K3_DOSSIER.json`, bloc `families` | `shioda_inose_partner` = « E_omega x E_omega (sigma = pi = 0 at z = infinity) », source `INOSE_MODEL_M7.json S6`, tier B ; `neron_severi_structure` = « U + E8 + E8 + A2 », `mordell_weil_rank` 0, source `TW2_RHO20_LOCI.json` | ni `shioda_inose_partner`, ni `neron_severi_structure` ; seulement v, D, T, `A2_membership: ABSENT` |
| `INOSE_MODEL_M7.json` | modèle M₇ sur la coordonnée de s7 ; `S6.both_zero_E_omega_x_E_omega = true` | `not_claimed` : « anything about cooper_s10 » |
| `INOSE_FIBRATION_MULTIPLICITIES.json`, `T6_special_values` | ligne « J=0 (lam^2-lam+1=0) » : ordres finis {s : 4, s−1 : 10, s+1 : 10}, ordre 0 à l'infini | **ligne « J=1 (lam=-1) », j = 1728 : ordres {s : 2, s−1 : 10, s+1 : 10}, ordre 2 à l'infini** ; `not_claimed` : « anything about cooper_s10 » |
| `SELECTED_K3_IDENTIFICATION.json` | « X_3 (Takatsu Sec. 5 …) », `explicit_model_consistency` présent, lu « forced … not independent corroboration » | « X_4 (Takatsu Sec. 5 …) », pas de bloc `explicit_model_consistency` |

**Lecture (C).** L'asymétrie annoncée (« modèle explicite seulement du côté X₃ ») est exacte pour la **chaîne**
famille → modèle, mais pas tout à fait pour l'équation : la fibration de Kuwata–Shioda du certificat est une famille à
deux paramètres, et sa valeur spéciale λ₁ = λ₂ = −1 (j = 1728, donc E_i × E_i) est déjà une ligne du certificat. Ce
qui manque pour X₄ est le lien entre cette ligne et cooper_s10 (pas d'analogue M₁₀ de `INOSE_MODEL_M7`), et les blocs
Néron–Severi et partenaire dans le dossier.

### 1.2 Table des modèles de la littérature

| # | Surface | Équation telle qu'imprimée | Corps | Source, emplacement | Énoncé qui identifie T |
|---|---|---|---|---|---|
| A3 | X₃ | « X = F^(1)_{0,1} with the defining equation: y² = x³ + t + 1/t − 2 corresponds to Q_X = (2 1 ; 1 2) » | ℚ (coefficients ; lecture C) | Shioda, MPIM 2007-137, Example 8.1 ; `lit/shioda_2007_mpim_137_k3_sphere_packings.txt` l. 936–941 (**épinglé au dépôt**) | même source, l. 912–914 : « (1) The correspondence X → Q_X defines a bijection … (see [4]) », l. 916–917 : « (2) Every singular K3 surface X is isomorphic to an elliptic surface F^(1)_{α,β} for some α, β … ([4], [14]) », et relation (1.4) l. 79 : « α³ = j₁j₂, β² = (1 − j₁)(1 − j₂) » ; [4] = Inose–Shioda 1977, **non lu** |
| A4 | X₄ | « Let j₁ = j₂ = 1, so that we can take α = 1, β = 0. Then X = F^(1)_{1,0} corresponds to Q_X = (2 0 ; 0 2). By Theorem 8.1, F^(n)_{0,1} : y² = x³ − 3x + tⁿ + 1/tⁿ corresponds to nQ_X » | ℚ (C) | même fichier, Example 8.2, l. 946–951 | idem. **Coquille de la source :** l'indice imprimé est « F_{0,1} » là où le contexte donne F_{1,0} |
| famille | F^(n)_{α,β} | « y² = x³ − 3αx + (tⁿ + 1/tⁿ − 2β) » | ℚ(α, β) | même fichier, (1.2) l. 61–64 | l. 922–923 : « We have ρ(X) = 20 iff C₁, C₂ are isogenous elliptic curves with complex multiplications » |
| B3 | X₃ | « X : y² = x³ − t⁵ (t + 1)² with singular fibres […] at 0 and ∞ and […] at −1. Then any K3 surface with discriminant d and Picard rank 20 over Q is Q-isomorphic to a cubic twist of X. » | ℚ | Schütt, arXiv:0804.1558v3, Lemma 26 ; `R2/0804.1558v3` l. 749–755 | nommée « Inose's fibration » pour d = −3 ; « We omit the proof which is analogous to the previous one » (l. 757–758) |
| B4 | X₄ | « X : y² = x³ − t³ (t − 1)² x (19) with singular fibres […] at 0 and ∞ and […] at 1 and two-torsion section (0, 0). Then any K3 surface with discriminant d and Picard rank 20 over Q is Q-isomorphic to a quadratic twist of X. » ; tordues « X_δ : y² = x³ − δ t³ (t − 1)² x (δ ∈ Q*) » | ℚ | même source, Lemma 25, l. 726–745 | preuve l. 735–745 : « The configuration determines a unique elliptic fibration over C » ; table du §10 (l. 647–650) : d = −4, MW = Z/2, référence Lem. 25 |
| C3 | X₃ | « y² + s² x y = x³ + 2s x² + s² x. (3) » ; tordues cubiques « X^(d) : y² + d² s² x y = x³ + 2s x² + s² x. (9) » | ℚ, bonne réduction hors de 3 (l. 85–87) | Schütt, arXiv:math/0605560v3, §2 et §8 ; `R2/math_0605560v3` l. 75, l. 588 | calcul imprimé l. 96–113 : « V = A11 ⊕ D7 ⊕ U has discriminant d_V = −12 · 4 = −48 … d_NS(X) = d_V / \|MW(X)\|² … We obtain d_NS(X) = −3 and d_TX = 3. Then the (reduced) intersection form on T_X can only be (2 1 ; 1 2) » ; « No. 166 in [S-Z] » (l. 39) |
| D3 | X₃ | six équations de Weierstrass, une par fibration : (1) « Y² = X³ + u₁⁵(u₁ − 1)² » ; (2) « Y² = X³ − 2u₂(u₂³ − 2)X² + u₂⁸X » ; (3) « Y² = X³ + 4u₃³X² − 4u₃³X » ; (4) « Y² = X³ + (X − u₄⁶)² » ; (5) « Y² = X³ + (u₅² − 1)⁴ » ; (6) « Y² = X³ − 2(u₆³ − 2)X² + u₆⁶X » | ℚ (C) | Utsumi, arXiv:1405.3577v1, Table 1, p. 2 (**lue sur l'image de la page** ; la couche texte l. 58–84 est brouillée) | Theorem 1 (l. 36–38) : « For each Jacobian fibration in Nishiyama's list [8, Table 1.1] … » ; §2 l. 92–96 : X₃ = résolution de C_ω × C_ω/⟨σ⟩ « (see [10, Lemma 5.1]) » = Shioda–Inose, non lu |
| E3 | X₃ | sextique de ramification « (x₀ − x₁)(x₁ − x₂)(x₂ − x₀){(x₀ + x₁ + x₂)³ + (x₀ − x₁)(x₁ − x₂)(x₂ − x₀)} = 0 » ; « NS(X₃) has a sublattice of finite index isomorphic to U ⊕ E6⊕3 » | ℚ (C) | Takatsu, arXiv:1903.03054v1, Prop. 6.1 (i) ; `lit/takatsu_1903.03054.txt` l. 464–469 (**épinglé**) | Prop. 6.1 « X_d (d = 3, 4) can be constructed by the double covering » ; preuve l. 474 et suivantes **lue seulement au début** |
| E4 | X₄ | sextique « x₀x₁x₂(x₀ − x₁)(x₁ − x₂)(x₂ − x₀) = 0 » ; « NS(X₄) has a sublattice of finite index isomorphic to U ⊕ D6⊕3 » | ℚ (C) | même fichier, Prop. 6.1 (ii), l. 470–473 | idem |
| F4 | X₄ | « The surface X₄ is birationally isomorphic to the following quartics Y, Y′ ⊂ P³ : Y : x₀⁴ = −x₁x₂x₃(x₁ + x₂ + x₃), Y′ : x₀⁴ = x₂²x₃² + x₃²x₁² + x₁²x₂² − 2x₁x₂x₃(x₁ + x₂ + x₃) » | ℚ (C) | Vinberg, Math. Ann. 265 (1983) 1–21, Theorem 2.5, p. 9 (scan GDZ sans couche texte, **lu sur image**, page PDF 10) | §2.1 p. 7 : « The surface X₄ is the unique K3 surface for which the lattice T of transcendental cycles is of the form T = (2 0 ; 0 2) [8] » ; [8] = Shioda–Inose, non lu |
| F3 | X₃ | « The surface X₃ is birationally isomorphic to the following surfaces of degree 6 in P⁴ : Y : { y² = −(x₂x₃ + x₃x₁ + x₁x₂), z³ = x₁x₂x₃ } ; Y′ : { y² = x₁² + x₂² + x₃² − 2(x₂x₃ + x₃x₁ + x₁x₂), z³ = x₁x₂x₃ } » | ℚ (C) | Vinberg, Theorem 3.4, p. 16 (image, page PDF 17) | §3.1 p. 13 : « The surface X₃ is the unique K3 surface for which the lattice T of transcendental cycles is of the form T = (2 1 ; 1 2) (see [8]) » (lu sur planche à basse résolution) |
| G | X₃, X₄ | quotients : « E_ζm × E_ζm /⟨σ : (z₁, z₂) ↦ (ζ_m z₁, ζ_m⁻¹ z₂)⟩ » (m = 3, 4) | ℂ | Nishiyama, Japan. J. Math. 22 (1996), p. 299 (image) ; Vinberg p. 1 ; Takatsu §5.1, l. 319–331 | Takatsu l. 329–331 : « Then the minimal resolution Y₄ of the quotient A/σ is a singular K3 surface isomorphic to X₄ » ; attribué à Shioda–Inose [6], non lu |
| H | toute K3 singulière | pinceau d'Inose « X : y² = x³ − 3 α t⁴ x + t⁵ (t² − 2 β t + 1) » ; modèle descendu « X : y² = x³ − 3 A B t⁴ x + A B t⁵ (B t² − 2 B t + 1) (5) », A = α³, B = β² ; « If α β = 0, it suffices to substitute the zero entries in the above transformation by 1 » | ℚ(j(τ₁), j(τ₂)) | Schütt, arXiv:math/0612396v2, Prop. 10 ; `R2/math_0612396v2` l. 209–234 ; j normalisé par j(i) = 1 (l. 207) | Theorem 5 (Shioda–Inose [14, Thm. 4]), l. 137–141 : bijection X ↦ T_X |

**Classification des fibrations (L).**
- Nishiyama 1996, Main Theorem 3.1, Tables 1.1 et 1.2, p. 300 (image de la page PDF 8) :
  - X₃, six types (réseau de racines ; Mordell–Weil) : E8⊕2 ⊕ A2 ; 0 · D16 ⊕ A2 ; Z/2 · E7 ⊕ D10 ; Z ⊕ Z/2 · A17 ;
    Z ⊕ Z/3 · E6⊕3 ; Z/3 · D7 ⊕ A11 ; Z/4.
  - X₄, treize types : E8⊕2 ⊕ A1⊕2 ; 0 · E8 ⊕ D10 ; 0 · D16 ⊕ A1⊕2 ; Z/2 · E7⊕2 ⊕ D4 ; Z/2 · E7 ⊕ D10 ⊕ A1 ; Z/2 ·
    A17 ⊕ A1 ; Z/3 · D18 ; 0 · D12 ⊕ D6 ; Z/2 · D8⊕2 ⊕ A1⊕2 ; (Z/2)² · A15 ⊕ A3 ; Z/4 · E6 ⊕ A11 ; Z ⊕ Z/3 · D6⊕3 ;
    (Z/2)² · A9⊕2 ; Z/5.
- Recopié pour X₃ par Braun–Kimura–Watari, arXiv:1312.4421v1, Table 3 (`R2/1312.4421v1` l. 1287–1297), avec les numéros
  de Shimada–Zhang 297, 216, 219, 166 ; l. 1269–1272 : « J₂(X) consists of 13, 6, 63 and 30 entries ».
- Shimada–Zhang, arXiv:math/0007171v1, Theorem 1.1 (l. 42–44) et Table 2 : lignes de T = (2,1,2) trouvées par
  recherche : n° 166 (l. 891), 216 (l. 947), 219 (l. 950), 297 (l. 1051) ; lignes de T = (2,0,2) : n° 54 (l. 732–733),
  108 (l. 815), 111 (l. 819–820), 136 (l. 854), 169 (l. 894), 206 (l. 937), 215 (l. 946), 218 (l. 949), 279 (l. 1027),
  290 (l. 1038), 296 (l. 1050), 320 (l. 1074). Les comptes (4 et 12) coïncident avec les types de Nishiyama à
  Mordell–Weil fini ; je n'ai pas vérifié l'exhaustivité de ma recherche dans la table.
- Schütt, arXiv:math/0412049v3, table du §7 : n° 166 et 216 (T = 2 1 2) et n° 215, 218 (T = 2 0 2) sont marqués
  « def. Q » (`R2/math_0412049v3` l. 1491, 1515–1517) ; ils y sont construits par changement de base, l'équation de
  chacun n'est pas imprimée ligne par ligne.

**Incohérence relevée dans une source (non résolue).** Dans la table du §10 de Schütt 0804.1558v3 (l. 649, vérifiée
sur l'image de la page 12), la ligne d = −3 imprime une configuration dont le réseau de racines est A2 + D16, avec
MW = Z/4 et la référence « Lem. 26 ». Or Shimada–Zhang donne Z/2 pour A2 + D16 (n° 216) et Z/4 pour A11 + D7
(n° 166), Nishiyama de même, et le Lemma 26 porte sur la fibration A2 + 2 E8 (n° 297, MW trivial). La ligne est donc
fautive sur au moins un de ses trois champs ; version de journal non consultée.

---

## 2. Modularité (questions 2 et 3)

### 2.1 L'énoncé

Livné 1995 lui-même n'est **pas lu** (Israel J. Math. 92, 149–156 ; pas de copie libre trouvée). Quatre sources lues
l'énoncent :

- Elkies–Schütt, arXiv:0809.0830v4, Theorem 3 (`R2/0809.0830v4` l. 132–139) : « Theorem 3 (Livné [23]). Every singular
  K3 surface over Q is modular: there is a Hecke eigenform with system of eigenvalues {c_p}, such that
  trace ϱ(Frob_p) = c_p for almost all p. The corresponding Hecke eigenform f has weight 3 and CM by the imaginary
  quadratic field K = Q(√d), where d = disc(NS(X)) < 0 is the discriminant of X. The Hecke eigenvalues of f are all
  rational integers. »
- Schütt, arXiv:0804.1558v3, Theorem 4 (l. 149–151) : « Every singular K3 surface X over Q is modular. The L-series
  of the transcendental lattice T(X) is the Mellin transform of a Hecke eigenform of weight 3 with CM by K. »
- Schütt, arXiv:1202.1066v4, Theorem 29 (l. 1022–1024), et formule de comptage (20), l. 1018 :
  « #X_p(F_p) = 1 + b_p + h_p + p² where the integer h encodes the action of Frob*_p on NS(X_p ⊗ F̄_p) ».
- Schütt–Shioda, arXiv:0907.0298, Theorem 13.4 (`lit/schuett_shioda_0907.0298.txt` l. 3494–3496, **épinglé**).

Sur une extension, sans hypothèse « sur ℚ » : Schütt 0804.1558v3, Theorem 29 (Shioda–Inose [32, Theorem 6]),
l. 789–796 : « Upon increasing the base field, the ζ-function of a singular K3 surface X splits into one-dimensional
factors. Then the L-function of the transcendental lattice factors as L(T(X), s) = L(ψ², s) L(ψ̄², s) where ψ is the
Hecke character associated to an elliptic curve with CM in K. »

### 2.2 Quelle forme nouvelle, telle qu'imprimée

Schütt, « CM newforms with rational coefficients », **arXiv:math/0511228v5** (Ramanujan J. 19 (2009) ; l'identifiant
0711.3147 du brief est un autre article, voir §6).

- Classification, Prop. 7.1 (`R2/math_0511228v5` l. 642–658) : « Consider the following classifications of singular K3
  surfaces over Q: (i) by the discriminant d of the transcendental lattice of the surface up to square, (ii) by the
  discriminant −d of the Néron-Severi lattice of the surface up to square, (iii) by the associated newform up to
  twisting, (iv) by the level of the associated newform up to square, (v) by the CM-field Q(√−d) of the associated
  newform. These classifications are equivalent. » La preuve renvoie à « [L, Thm. 1.3, Ex. 1.6] » (l. 657).
- Table 1 (l. 701 et suivantes ; « Tab. 1: The CM newforms of weight 3 with rational Fourier coefficients », l. 770),
  colonnes p = 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53 :
  - ligne **27** (l. 710) : « 27   0   0   0   −13   0   −1   0   11   0   0   −46   47   0   −22   0   0 »
  - ligne **16** (l. 706) : « 16   0   0   −6   0   0   10   −30   0   0   42   0   −70   18   0   0   90 »
  - Texte d'accompagnement (l. 681–684, déplacé par la mise en page) : « In Table 1, the first column lists the level N
    of the respective CM newforms. By Proposition 7.1, such a newform has CM by Q(√−N). »
  - La table n'a ni ligne 3 ni ligne 4 ; ses premières lignes sont 7, 8, 11, 15, 16, 19, 20, 24, 27.
  - Alignement des colonnes lu sur la couche texte seulement.

**Discriminant 3.** Une source imprime la forme attachée à un modèle précis de X₃ : Schütt, arXiv:math/0605560v3, §3
(`R2/math_0605560v3`), pour le modèle C3 de la table 1.2 :
- l. 137 : « #X(F_p) = 1 + 20 p + tr ρ(Frob_p) + p². »
- l. 139–140, traces imprimées : p = 2, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37 ↦ tr ρ = 0, 0, −13, 0, −1, 0, 11, 0, 0,
  −46, 47.
- l. 142–144 : « By inspection, these traces coincide with the Fourier coefficients of the newform f = Σ a_n qⁿ of
  level 27 and weight 3 from [S2, Tab. 1]. » ; Proposition 3.1 (l. 147–149) : « L(T_X, s) = L(f, s). » ; Corollary 3.2
  (l. 170) : « ζ(X, s) = ζ(s) ζ(s − 1)²⁰ L(f, s) ζ(s − 2). »
- Les onze traces imprimées coïncident avec la ligne 27 de la Table 1 ci-dessus aux mêmes premiers (comparaison de
  deux textes, C).

**Discriminant 4.** Aucune source lue n'imprime la table des traces d'un modèle précis de X₄. Ce qui est imprimé :
- Schütt 0804.1558v3, Lemma 17 (l. 472–477) : « Let X be a K3 surface of Picard rank 20 over Q. Let f denote the
  associated newform. (i) If d_K ≠ −3, −4, then f = f_K. (ii) If d_K = −4, then f is a quadratic twist of f_K.
  (iii) If d_K = −3, then f is a cubic twist of f_K. »
- même source, §7 et Example 16 (l. 446–470) : D′ = « 27, if d_K = −3 ; 4, if d_K = −4 » ; « If p splits in K, then we
  rewrite (13) uniquely as p = x² + D′y², x, y ∈ ½N … We obtain the newform f_K of weight 3 and level D′ from [23,
  Tab. 1] with coefficients a_p = 2(x² − D′y²). (14) »
- **Écart entre sources, non résolu :** « level D′ » donnerait 4 pour d_K = −4, alors que la Table 1 de [23] n'a pas de
  ligne 4 et porte la forme à CM par ℚ(i) à la ligne 16. Je ne tranche pas ; un checker doit recalculer les
  coefficients depuis le caractère de Hecke, pas depuis ce mot.
- Pour une **autre** surface à CM par ℚ(i), la quartique de Fermat (T = (8 0 ; 0 8), d = −64), Elkies–Schütt
  l. 140–143 : « For the model S in Example 2, the associated newform is the η-product η(4τ)⁶ of weight 3 and level
  16 » ; Schütt 1202.1066v4, Example 30 (l. 1025–1033), imprime sa fonction zêta complète.

### 2.3 L'ambiguïté de torsion et sa dépendance au modèle sur ℚ

- math/0511228v5, l. 179–184 : « If we twist f_ψ by a Dirichlet character φ, this corresponds to twisting ψ by
  φ ∘ N … In general, the coefficients stay real only if φ is quadratic. If K = Q(√−1) or Q(√−3), we can twist ψ
  also by quartic resp. sextic characters. »
- Elkies–Schütt, l. 189–203 : « Unless K = Q(√−1) or Q(√−3), twisting refers to modifying the Fourier coefficients
  by a quadratic Dirichlet character χ … If K = Q(√−1) or Q(√−3), then we can also twist the associated Hecke
  character by a biquadratic resp. cubic character. Twisting can often be achieved geometrically, for instance for
  elliptic fibrations in Weierstrass form ». Réalisation géométrique, l. 380–382 : la fibration « d y² = x³ + B(t)x +
  C(t) » « realizes the twist of f by the quadratic Dirichlet character (d/·) ».
- Schütt 0804.1558v3, Remark 27 (l. 760–763) : « If d = −3 or −4, then there are infinitely many possible associated
  newforms by Lemma 17. By the previous two lemmata, each of these twists (quadratic resp. cubic) is associated to a
  unique K3 surface of Picard rank 20 over Q. »
- Cas travaillé pour X₃, Schütt math/0605560v3 : l. 156–163, trois possibilités « ψ_g = ψ_f or ψ_g = ψ_f ⊗ (3/·)₃ or
  ψ_g = ψ_f ⊗ (3/·)₃² … it suffices to compare the Fourier coefficients (or traces) at 7 » ; Theorem 8.1 (l. 600–601) :
  « X^(d) corresponds to the twist ψ_f ⊗ (d/·)₃ » ; l. 596–598 : X^(3) a « trace 11 at 7 ».
- math/0511228v5, Remark 2.5 (l. 278–281) : « Given the bad primes, it suffices to check a small number of primes to
  deduce the precise form. »

**Lecture (C).** La forme attachée dépend du **modèle sur ℚ**, pas seulement de la surface complexe. Deux modèles de
la même X₃ peuvent différer par une torsion quadratique, cubique ou sextique du caractère ; deux modèles de X₄ par une
torsion quadratique ou biquadratique. Une règle de réussite fixée d'avance doit donc porter soit sur un invariant de
la classe de torsion, soit sur une torsion déterminée sur un jeu de premiers de calibrage déclaré avant le calcul.
L'asymétrie « cubique contre biquadratique » est forcée par les unités de ℚ(√−3) et de ℚ(i).

### 2.4 Ce que le comptage de points distingue (question 3)

| Ce qui est testé | Énoncé imprimé | Ce que cela distingue |
|---|---|---|
| Trace sur la partie transcendante = coefficient de la forme | Elkies–Schütt (6)–(7), l. 545–556 : « #X(F_p) = 1 + trace Frob*_p(H²(X)) + p² » ; « α_p + β_p = a_p » | un modèle donné contre une forme donnée, torsion comprise |
| Annulation aux premiers inertes | Elkies–Schütt, l. 889–890 : « At the inert primes p in K, the Fourier coefficient a_p of the associated newform is zero. The resulting eigenvalues of Frob_p are p and −p. » | CM par K contre tout le reste |
| Rang de Picard de la réduction | Elkies–Schütt (12), l. 872–877 : « ρ(X_p) = 20, if p splits in K ; 22, if p is inert or ramified in K » ; Shimada, arXiv:math/0611208v2, Theorem 1 (l. 73–78) : hors d'un ensemble fini, S_p(X) est vide si χ_p(d(X)) = 1 et vaut tous les premiers au-dessus de p si χ_p(d(X)) = −1 | le corps K (symbole de Legendre de d) |
| Valeurs permises aux premiers décomposés | Schütt 0804.1558v3, preuve du Lemma 17, l. 486–499 : pour d_K = −4 et p = x² + 4y², « a_p = ±2(x² − 4y²) » ou « ±8xy », « The second case occurs (at some split p) if and only if f is a biquadratic twist of f_K » ; pour d_K = −3, « a_p = ±2(x² − 3y²) where non-uniquely p = x² + 3y², x, y ∈ ½N » | la classe de torsion |
| Artin–Tate aux premiers décomposés | même source, (6) l. 340 : « P(X/F_p, T) = (1 − pT)²⁰ (1 − a_p T + (d/p) p² T²) » ; (9) l. 391 : « 2p − a_p = M²\|d\| = (MN)²\|d_K\| » avec M² = \|Br(X/F_p)\| | d **à un carré près**, et la torsion à rang de Picard 20 sur ℚ |

**Ce que le comptage ne distingue pas (L).** Schütt 0804.1558v3, Observation 18, l. 525–527 : « let the associated
newform f have level 27. Then by construction 3 | y_p for all split p. Hence at least d = −3 and d = −27 would be
possible a priori. » Prop. 7.1 de math/0511228v5 dit la même chose en général : la forme classe les surfaces par d à un
carré près. La surface de discriminant −27 est imprimée (0804.1558v3, l. 613–614 : « X : y² = x³ + t⁵ (3t² − 2·11·23 t
+ 3) »), celle de discriminant −12 aussi (Shioda, Example 8.1, n = 2 : nQ_X).

**L'analogue littéraire du « bras P » (membre voisin non CM).**
- Elkies–Schütt, l. 527–562 (Algorithm 11 et son préambule) : pour une famille à ρ ≥ 19, la condition (7) « gives a
  criterion to either rule out λ₀ or collect evidence for ρ(X) = 20 » et « As it stands, our condition for ρ = 20 is
  necessary but not sufficient ». C'est exactement l'usage « un membre non CM échoue au test ».
- Charles, arXiv:1111.4117v1, Theorem 1 (`R2/1111.4117v1` l. 97–110) : « (1) If E is a CM field or the dimension of T
  as an E-vector space is even, then there exist infinitely many places p of good reduction such that ρ_p = ρ.
  Furthermore, after replacing k by a finite extension, this equality holds for a set of places of density 1.
  (2) Assume E is a totally real field and the dimension of T as an E-vector space is odd. … If X_p satisfies the Tate
  conjecture, then ρ_p ≥ ρ + [E : Q]. … this equality holds for a set of places of density 1. »
- Shankar–Shankar–Tang–Tayou, arXiv:1909.07473v3, Theorem 1.1 (l. 49–51) : sous une hypothèse de bonne réduction
  potentielle partout, « there are infinitely many finite places P of K such that ρ(X_P) > ρ(X_K) » (l'analogue K3
  du théorème d'Elkies sur les premiers supersinguliers).
- Charles, arXiv:1411.2914v1, Theorem 1.1 (l. 41–43) : les réductions de deux courbes elliptiques sont
  géométriquement isogènes en une infinité de places ; densité nulle si elles ne sont pas isogènes.
- Elsenhans–Jahnel, arXiv:2102.10620v3, résumé (l. 9–16) : comparaison expérimentale avec Sato–Tate pour des K3
  génériques, à multiplication réelle et à CM ; Remark 2.7 (l. 416–422) cite des surfaces qui « reduce to geometric
  Picard rank 22 at exactly half the primes ».

**Lecture (C).** La différence mesurable imprimée est celle-ci : sur ℚ, un bras à CM se réduit en rang 22 à tous les
premiers inertes (la moitié des premiers) et a une trace transcendante nulle en ces premiers ; un voisin non CM de
rang 19 se réduit en rang 20 sur un ensemble de densité 1 (après extension finie) et en rang plus grand seulement sur
un ensemble infini de densité nulle. Un voisin non CM échoue donc au test « trace nulle aux inertes » dès les premiers
premiers. C'est un contrôle négatif réel, mais faible : il échoue pour une raison de structure (partie transcendante
de dimension 3), pas par finesse du test.

---

## 3. CONCEPTION (tier C) : contrôle R2-ID, squelette de pré-enregistrement

**Statut : supporté par les sources comme contrôle d'identification du modèle. Ce n'est pas un test de sélection, et
il n'est pas exécutable « sur le modèle du dossier » pour X₄ tant que l'écart G2 du §3.7 n'est pas fermé.** Rien
ci-dessous n'a été exécuté. Chaque étape nomme l'énoncé L dont elle dépend.

### 3.1 Question posée

Pour chaque bras S ∈ {X₃, X₄} : « l'équation explicite retenue pour S est-elle un modèle sur ℚ d'une K3 singulière à CM
par K_S, dans une classe de torsion admise, compatible avec |d_S| à un carré près ? », avec K_{X₃} = ℚ(√−3), |d| = 3 et
K_{X₄} = ℚ(i), |d| = 4. Réponse binaire par règle.

### 3.2 Entrées (fixées avant tout calcul)

| Entrée | Bras X₃ | Bras X₄ | Source épinglée |
|---|---|---|---|
| Modèle principal W_S | A3 : F^(1)_{0,1} | A4 : F^(1)_{1,0} | `lit/shioda_2007_mpim_137_k3_sphere_packings.txt` l. 936–951 ; même famille (1.2), mêmes formules, (α, β) = (0, 1) et (1, 0) |
| Second modèle C_S | E3 : sextique de Takatsu (i) | E4 : sextique de Takatsu (ii) | `lit/takatsu_1903.03054.txt` l. 464–473 |
| Modèle « rang 20 sur ℚ » | B3 (Schütt, Lemma 26) | B4 (Schütt, Lemma 25) | à épingler : `R2/0804.1558v3` (sha256 en annexe) |
| Liste de premiers 𝒫 | tous les premiers p avec 5 ≤ p ≤ P_max, hors mauvais premiers ; la même liste pour les deux bras | idem | P_max, et la liste des mauvais premiers calculée par le checker depuis le discriminant du modèle, écrits dans l'enregistrement avant le comptage |
| Jeu de calibrage 𝒫₀ ⊂ 𝒫 | les n₀ premiers décomposés les plus petits | idem | n₀ déclaré d'avance |

Les équations sont **parsées** depuis les fichiers épinglés (comme `check_selected_k3_identification.py` parse la table
de Takatsu), jamais tapées. La mise sous forme polynomiale de A3 et A4 (multiplication par une puissance de t) est faite
par le checker et vérifiée symboliquement ; elle n'est pas faite ici.

### 3.3 Ce qui est calculé (entiers exacts)

Pour chaque p ∈ 𝒫 :
- **S_p(W)** := N_W(p) − (p + 1)², où N_W(p) est le nombre de points projectifs sur F_p du modèle de Weierstrass
  minimal au-dessus de P¹(F_p), fibre à l'infini comprise (chaque fibre est une cubique plane, lisse ou non).
- **S′_p(C)** := Σ sur x ∈ P²(F_p) du symbole de Legendre de f₆(x), pour le plan double w² = f₆.
- Pour le modèle « rang 20 sur ℚ » : la même S_p.

**Affirmation de conception (C, à valider par le contrôle positif P1 avant tout usage) :** pour une fibration à
Mordell–Weil fini, S_p est la trace de Frobenius sur la partie transcendante. Raison : le comptage sur le modèle de
Weierstrass ne voit ni les composantes de fibres ajoutées par la résolution, ni leur type ; il ne voit que la section
nulle, la classe de fibre et le reste. Appuis L : Elkies–Schütt (6) ; Schütt 1202.1066v4 (20) ; formule de
Shioda–Tate, Schütt–Shioda Cor. 6.13 (`lit/schuett_shioda_0907.0298.txt` l. 1255–1262) ; Mordell–Weil fini pour A3 et
A4 : Shioda (1.5), l. 88–92, lue avec les lignes 297 et 296 de Shimada–Zhang (MW = (0)). **Cette étape n'utilise
aucun type de fibre**, seulement l'équation.

### 3.4 Règles de réussite, fixées d'avance, identiques sur les deux bras (K et |d| changent seuls)

| Règle | Énoncé | Appui L |
|---|---|---|
| R1, inertes | pour tout p ∈ 𝒫 inerte dans K : S_p = 0 | Elkies–Schütt l. 889–890 ; Livné via Thm 3 |
| R2, décomposés | pour tout p ∈ 𝒫 décomposé dans K : S_p appartient à l'ensemble fini imprimé par Schütt (d_K = −4 : ±2(x² − 4y²), ±8xy avec p = x² + 4y² ; d_K = −3 : ±2(x² − 3y²) sur les écritures p = x² + 3y², x, y ∈ ½N) | 0804.1558v3 l. 486–499 |
| R3, une seule torsion | un caractère de torsion (ordre divisant 6, resp. 4, ramifié seulement aux mauvais premiers) est déterminé sur 𝒫₀ ; il doit prédire S_p **exactement** sur tout 𝒫 ∖ 𝒫₀ ; les coefficients sont recalculés depuis le caractère de Hecke par le checker, et comparés aux lignes 27 et 16 parsées de la Table 1 là où elles existent | math/0511228v5 Rem. 2.5, l. 278–281 ; Table 1 l. 701–710 ; math/0605560v3 l. 156–163 |
| R4, Artin–Tate | sur le modèle « rang 20 sur ℚ » seulement : pour tout p ∈ 𝒫 décomposé, (2p − S_p)/\|d\| est le carré d'un entier | 0804.1558v3 (9), l. 391 ; Lemmas 25, 26 |
| R5, deux modèles | S′_p(C_S) et S_p(W_S) définissent la même forme à une torsion admise près, fixée sur 𝒫₀ | Takatsu Prop. 6.1 ; Torelli (Schütt 1202.1066v4, Thm 18, l. 641–643) |

Verdict d'un bras : **réussi** si R1–R5 passent ; **échoué** si une règle échoue alors que les contrôles du §3.5 se
comportent comme annoncé ; **non concluant** si un contrôle ne se comporte pas comme annoncé (le protocole, pas la
surface, est alors en cause).

### 3.5 Contrôles

**Positifs (doivent réussir, sinon le protocole est faux).**
- P1 : le modèle C3 de Schütt (math/0605560v3, équation (3)), dont les onze traces sont imprimées (l. 139–140) : S_p
  doit les reproduire une à une. C'est le seul point où une valeur numérique attendue est imprimée pour une K3 de
  discriminant 3 ; il valide l'affirmation de conception du §3.3.
- P2 : sa tordue X^(3) : « trace 11 at 7 » (l. 596–598) ; valide la détection de la torsion cubique.
- P3 : la quartique de Fermat avec sa fonction zêta imprimée (Schütt 1202.1066v4, Example 30). **Ce n'est pas X₄**
  (d = −64) : elle valide la chaîne de comptage du côté ℚ(i), pas le bras.
- Asymétrie de la littérature, à déclarer : je n'ai trouvé aucune table de traces imprimée pour un modèle de X₄.

**Négatifs (doivent échouer, sinon le test ne teste rien).**
- N1, croisé entre bras : W₄ soumis aux règles de X₃ et W₃ aux règles de X₄. Chacun doit échouer à R1 en un premier
  inerte pour un corps et décomposé pour l'autre. C'est le contrôle le plus informatif : il montre que le test
  sépare les deux modèles.
- N2, modèle délibérément faux : un coefficient changé dans (1.2), par exemple (α, β) = (0, 2), déclaré d'avance.
- N3, voisin non CM (« bras P ») : un membre (α, β) = (c², 1 − c³) avec c rationnel déclaré d'avance, hors des valeurs
  CM. Lecture C de (1.4) : cette courbe de paramètres est la sous-famille j₁ = j₂ = c³, qui contient les deux bras
  (c = 0 et c = 1). Doit échouer à R1. Contrôle faible, voir §2.4.
- N4, mauvaise torsion : une tordue quadratique de B3 ou de B4 par un δ déclaré ; doit échouer à R4 seulement.

**Contrôle d'aveuglement (doit RÉUSSIR R1–R3, et c'est le point).**
- B1 : la surface de discriminant −27 (Schütt l. 613–614) ou −12 (Shioda, Example 8.1, n = 2) du côté ℚ(√−3) ; la
  surface de discriminant −16 ou la quartique de Fermat du côté ℚ(i) (Shioda, Example 8.2, n = 2 et n = 4, l. 946–962). Elles ont le même corps CM que le bras. Si elles
  passent R1–R3, l'enregistrement établit par le calcul ce que Schütt imprime (Observation 18) : **réussir R2-ID ne
  prouve pas T = A₂ ni T = ⟨2⟩ ⊕ ⟨2⟩**, seulement « CM par K, bonne classe de torsion ».

### 3.6 Ce qu'un échec sur un bras et pas sur l'autre voudrait dire, et ne voudrait pas dire

Voudrait dire, dans l'ordre à examiner : erreur de transcription ou de parsing de l'équation ; liste de mauvais
premiers fausse ; modèle non minimal en un point ; torsion mal déclarée ; et seulement ensuite : le modèle retenu
n'est pas la surface annoncée. Conséquence : la ligne `explicit_model_consistency` (ou son équivalent) du bras est
retirée en bande ; l'identification par le réseau (`CM_POINTS_RHO20.json`, tier B) n'est pas touchée.

Ne voudrait pas dire : que l'autre surface est préférée ; que le sélecteur AM-10 est faux ; quoi que ce soit sur T comme
réseau abstrait ; quoi que ce soit de physique (ledger item 4). Un échec n'active pas le repli de `SELECTOR.md` §3 : ce
contrôle n'est ni (S) ni (H).

**Notes de compatibilité avec le ledger (question 6).**
- R1, R2, R3, R5 et tous les contrôles ne demandent que des équations, des comptages de points et des rangs : aucun
  type de fibre.
- R4 demande que toutes les classes de Néron–Severi soient rationnelles sur F_p. Je propose de ne l'appliquer qu'aux
  modèles pour lesquels une source imprime « Picard rank 20 over Q », en citant la source, pour ne pas dériver
  nous-mêmes la rationalité des composantes à partir de types de fibres.
- La jambe « réseau » (discriminant exact par Shioda–Tate) demande rang et déterminant des réseaux de racines et
  l'ordre de la torsion : c'est le niveau déjà pratiqué par `TW2_RHO20_LOCI.json` (« only discriminant-root orders and
  root-lattice rank/determinant are used »).
- Les lemmes 25 et 26 de Schütt, la table d'Utsumi et le §2 de math/0605560 **nomment des types de Kodaira** pour X₃
  et X₄. Ces surfaces sont des objets de la littérature ; mais `SELECTED_K3_IDENTIFICATION.json` identifie X₃ au point
  z = ∞ de cooper_s7. Recopier ces types dans un document du programme, est-ce « attacher un type de fibre à un lieu
  cooper_s7/s10 » (items 3 et 10) ? **Je ne tranche pas : c'est à T0.** Ce document les a omis des citations par
  précaution ; le protocole ci-dessus n'en dépend pas.
- Aucune observable, aucun score, aucun classement (items 4, 13, 15).

### 3.7 Écarts à fermer avant d'écrire le checker

- **G1 (bras X₃, pont dossier → littérature).** Le dossier arrive à X₃ par σ = π = 0 en z = ∞ puis par la fibration
  de Kuwata–Shioda en λ racine de λ² − λ + 1, qui n'est pas à coefficients rationnels. R1 demande un modèle sur ℚ. Le
  pont est : Clingher–Doran, Cor. 1.3, « π = a³, σ = a³ − b² + 1 » (`lit/arxiv_math_0602146.txt`, équation (5), l. 120) et
  Shioda (1.4), « α³ = j₁j₂, β² = (1 − j₁)(1 − j₂) » : mêmes relations, donc (a, b) = (α, β) = (0, ±1) (lecture C). Que
  la quartique d'Inose de Clingher–Doran (équation (4), l. 93) et F^(1)_{α,β} de Shioda soient la même surface n'est
  imprimé dans aucune des deux sources lues ; les deux renvoient à Inose. Un checker doit exhiber l'isomorphisme, ou
  le protocole doit dire qu'il identifie le modèle de Shioda et non celui du certificat.
- **G2 (bras X₄, pas de pont du tout).** Rien au dossier ne relie cooper_s10 en z = ∞ à une équation. Le contrôle
  tournerait à l'identique sur les deux équations de Shioda, mais du côté X₄ il identifierait « la K3 de la
  littérature de réseau ⟨2⟩ ⊕ ⟨2⟩ », pas « le membre z = ∞ de cooper_s10 ». Fermer G2 demande un analogue M₁₀ de
  `INOSE_MODEL_M7.json` : c'est un autre paquet de travail, pas de l'arithmétique.
- **G3.** L'écart « level D′ » contre ligne 16 (§2.2) : sans effet si les coefficients sont recalculés depuis le
  caractère.
- **G4.** Rang de Picard sur ℚ du modèle A4 : ma lecture (C, non vérifiée) est qu'il vaut 19 et non 20, parce que deux
  fibres réductibles sont conjuguées sur ℚ(i). C'est pour cela que R4 est renvoyée au modèle B4. Schütt, Prop. 28
  (l. 773–786), couvre le cas d'un rang 20 atteint sur une extension quadratique.

---

## 4. Ce que ce contrôle ne peut pas faire (questions 4 et 5)

### 4.1 Les autres invariants symétriques, et pourquoi ils ne font pas mieux

| Invariant | Source | Ce qui serait calculé | Ce qu'un échec voudrait dire | Décidé d'avance par T ? |
|---|---|---|---|---|
| Néron–Severi par Shioda–Tate | Schütt–Shioda Cor. 6.13 et (22)–(23) (`lit/…0907.0298.txt` l. 1255–1262, 2268–2275) ; exemple travaillé math/0605560v3 l. 96–113 ; tables de Nishiyama | pour une fibration : rang et déterminant des réseaux de racines, ordre de la torsion, donc \|disc NS\| | données de fibres incohérentes avec le modèle, ou modèle faux | oui : toute fibration de la bonne surface donne \|d\| |
| Groupe de Mordell–Weil | Nishiyama, Tables 1.1 et 1.2 ; Utsumi, Table 1 (générateurs pour X₃) | sections explicites et hauteurs | section annoncée absente : modèle faux | oui |
| Groupe d'automorphismes | Vinberg, Thm 2.4 (p. 8) : « Aut X₄ is a non-trivial central extension of O⁺(S) ≅ (C₂ * … * C₂) ⋊ S₅ [5 times] … by means of U₀ ≅ C₂ » ; théorème du §3.3 (p. 16) : « Aut X₃ is the trivial central extension of O⁺(S) ≅ (C₂ * … * C₂) ⋊ ((S₃ × S₃) ⋊ C₂) [12 times] by means of U₀ ≅ C₃ » | rien de praticable sur un modèle | pas de mode d'échec exploitable | oui : Vinberg le déduit du réseau S |
| Corps de définition de tout NS | Schütt 0804.1558v3, Thm 1 (Elkies) l. 43–45 : « Let X be a K3 surface with Picard rank 20 over Q. Then the transcendental lattice T(X) is primitive of class number one » ; Thm 2 l. 63–65 ; Elkies–Schütt Thm 9 | action de Galois sur NS d'un modèle (par comptages) | modèle dans la mauvaise torsion | oui pour la surface (h(−3) = h(−4) = 1) ; la torsion dépend du modèle |
| Premiers supersinguliers | Elkies–Schütt (12) ; Shimada Thm 1 ; math/0605560v3 l. 263–266 | polynôme de Frobenius en p (comptages sur F_p et F_p²) | mauvais corps CM | oui : symbole de Legendre de d |
| Artin–Tate | Schütt (7)–(9) ; Kloosterman, arXiv:math/0502439v1, Prop. 4.2 (l. 284–288) : « the determinant of the Gram matrices … differ by a square », et l. 369–370 : « we are only interested in knowing ∆(NS(Y_Fq)) up to squares » ; Shimada l. 60–61 : le réseau de réduction supersingulière a discriminant −p² d(X) | partie sans carré de 2p − a_p | d faux à un carré près, ou torsion fausse | oui |
| Nombre de fibrations jacobiennes | Nishiyama (6 et 13) ; Schütt–Shioda l. 3293–3297 | recherche de fibrations (Utsumi l'a fait pour X₃) | lourd, pas un contrôle | oui |

### 4.2 Réponse à la question 5, sans détour

1. **Tout ce qui précède est décidé d'avance une fois T fixé.** Par Torelli (Shioda–Inose, cité par toutes les
   sources), T fixe la surface complexe ; par Livné, la surface et son modèle sur ℚ fixent la forme. Ces contrôles
   testent donc le **modèle** (transcription, équation, torsion, corps CM), jamais le sélecteur.
2. **Il n'existe, dans cette arithmétique, rien qui puisse sortir différemment pour X₃ et X₄ d'une façon non forcée
   par D = −3 contre D = −4.** Les différences qui existent sont toutes des lectures de D : le corps CM (ℚ(√−3) contre
   ℚ(i)), l'ensemble des premiers inertes (p ≡ 2 mod 3 contre p ≡ 3 mod 4), le type de torsion (cubique contre
   biquadratique, par les unités), le niveau de la forme, le nombre de fibrations (6 contre 13), le groupe
   d'automorphismes. Aucune n'est une information nouvelle sur la sélection.
3. **Le contrôle satisfait les critères (i) et (ii) du propriétaire, et le critère (iii) seulement au sens faible.**
   (i) Il tourne à l'identique. (ii) Il a un mode d'échec réel sur chaque bras, montré par les contrôles négatifs.
   (iii) Son résultat n'est pas *calculé* par l'arithmétique des réseaux qui a défini les bras (c'est un comptage sur
   une équation), mais il est *prédit* par elle. C'est une vérification de cohérence entre deux chemins de calcul, pas
   un contraste entre deux bras.
4. **Il ne classe pas et ne sélectionne pas.** Deux bras qui réussissent tous deux n'apprennent rien sur l'ordre
   3 < 4. Un contraste « X₃ réussit, X₄ échoue » est un défaut de modèle du côté X₄, rien d'autre.
5. **Il ne remplace pas le bras V / P / 0.** Le voisin non CM y joue le rôle d'un contrôle négatif d'un test
   d'identification. Il ne fournit aucune observable ; le gabarit de `SELECTOR.md` §2 reste « NOT POSABLE ».
6. **Il ne fixe pas le discriminant.** Voir le contrôle d'aveuglement B1.

---

## 5. Non lu / non vérifié

**Non lu.**
- Livné 1995 : tous ses énoncés ici sont de seconde main (Schütt, Elkies–Schütt, Schütt–Shioda), y compris « [L, Thm.
  1.3, Ex. 1.6] ».
- Shioda–Inose 1977 (« On singular K3 surfaces ») et Inose 1978 (« Defining equations … ») : seconde main partout.
- Elkies, théorème des premiers supersinguliers (1987) ; Elkies, générateurs de Mordell–Weil cités « [6] » par Schütt ;
  Ahlgren–Ono–Penniston ; Beukers–Stienstra : non récupérés.
- Récupérés, non lus : Taelman 1507.08547v2 ; Ito 1710.00225v3 ; Schütt–Top math/0510063v1.

**Lu en partie seulement.**
- Vinberg 1983 : pages 1, 7, 8, 9, 16 lues sur image à résolution de lecture ; pages 11 à 16 vues sur planche à basse
  résolution (d'où le §3.1 et l'énoncé du §3.3) ; preuves non lues.
- Nishiyama 1996 : pages 299–300 sur image ; couche OCR médiocre ; preuves non lues.
- Utsumi 1405.3577v1 : Table 1 (image) et début du §2. Utsumi 1205.3429v2 : introduction ; il porte sur six droites
  **génériques** (rang 16), pas sur X₄.
- Braun–Kimura–Watari 1312.4421v1 : l. 1262–1320. Brandhorst–Zach 2311.11766v1 : résumé.
- Shimada–Zhang : Thm 1.1, §2.1, lignes de table trouvées par recherche (exhaustivité non vérifiée).
- Schütt math/0412049v3 : lignes de table ; Schütt math/0605560v3 : §1–3 et début du §8 ; Schütt 0804.1558v3 : §1,
  3, 5 à 12 ; Schütt math/0612396v2 : §3–4 ; Schütt 1202.1066v4 : §11, 14, 15 ; math/0511228v5 : §1, 2, 6, 7, 9.
- Elkies–Schütt : §2, 3, Lemma 7, Thm 8 et 9, début du §6, l. 865–900.
- Charles 1111.4117v1, Charles 1411.2914v1, SSTT, CEJ 1610.07823v3, Elsenhans–Jahnel : résumé et énoncé principal.
  Je n'ai pas vérifié qu'Elsenhans–Jahnel traitent une K3 de rang 20.
- Kloosterman : l. 60–80, Prop. 4.2, Conj. 4.6. Shimada math/0611208v2 : résumé, Prop. 1.0.1, Thm 1.
- Takatsu : preuve de la Prop. 6.1 lue jusqu'à la l. 500 environ.

**Non vérifié (lectures C de ce document, aucun calcul lancé).**
- La formule S_p = N_W − (p + 1)² et son analogue pour les plans doubles (§3.3).
- Que A3, A4, E3, E4, F3, F4 sont à coefficients rationnels « utilisables » (bonne réduction, minimalité).
- La sous-famille (c², 1 − c³) et le fait qu'elle contient les deux bras.
- Le rang de Picard sur ℚ du modèle A4 (G4).
- L'égalité (a, b) = (α, β) entre Clingher–Doran et Shioda (G1).
- Le passage de A3 à B3 par changement de variable.
- L'alignement des colonnes de la Table 1 de math/0511228v5 (couche texte seulement). La concordance entre ses lignes
  et les traces de math/0605560v3 est une comparaison de deux extractions de texte.
- L'équation (4) de Clingher–Doran est tronquée dans la couche texte (l. 93) ; elle n'est pas citée ici comme
  équation.

---

## 6. Ce qui était inexact dans le brief

1. « arXiv:0711.3147 » n'est pas l'article de Schütt (c'est « Object oriented data analysis: Sets of trees »,
   Wang–Marron). Le bon identifiant est **math/0511228v5**, vérifié par l'API d'arXiv.
2. « Vinberg 1983 … not on arXiv » : exact, mais le scan est libre sur GDZ (PPN235181684_0265, LOG_0007) ; lu.
3. « Nishiyama 1996 … journal only » : le PDF est libre sur J-STAGE ; tables lues.
4. « The dossier has an explicit model only on the X₃ side » : vrai pour la chaîne famille → modèle, mais
   `INOSE_FIBRATION_MULTIPLICITIES.json` porte déjà la ligne « J=1 (lam=-1) » (j = 1728), et la source épinglée de
   Shioda imprime les deux modèles côte à côte (Examples 8.1 et 8.2).
5. « Elkies' supersingular reduction theorem for K3 » : l'énoncé K3 trouvé est celui de
   Shankar–Shankar–Tang–Tayou, sous hypothèse de bonne réduction potentielle partout ; le résultat de Charles 2011
   donne la densité.

---

## Annexe — sha256 (écrits par script, non tapés)

Fichier des sommes : `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2/SHA256SUMS.txt` (du `paper.pdf`
de chaque répertoire).

| Répertoire `R2/papers/` | Source | sha256 du PDF |
|---|---|---|
| 0804.1558v3 | Schütt, *K3 surfaces with Picard rank 20* | e77f7cd8c9e9f4d4106ca9caefb27e80717de2e9abb4b4f43394e49f141b2295 |
| 0809.0830v4 | Elkies–Schütt, *Modular forms and K3 surfaces* | 725fafa24dfc1210afbe80276bbd8adcdd633ef8915a4d77a53ab0b3dbd7f329 |
| math_0511228v5 | Schütt, *CM newforms with rational coefficients* | 1ee6ca745927168c769b1a9672d32e7490db6362c9373c6f1dbe24174e481f15 |
| math_0605560v3 | Schütt, *Arithmetic of a singular K3 surface* | 04d0bc75d904b4dba4628f2716aee69dcb14f7c3712c47ce7462b5da0a2b9550 |
| math_0612396v2 | Schütt, *Fields of definition of singular K3 surfaces* | ed422971b56d28532c6e7de4ea8487b33d220e612498fb90a4045023a4047da1 |
| math_0412049v3 | Schütt, *Elliptic fibrations of some extremal K3 surfaces* | 648296e2f735bb01d808096e92ac6a382c80c968887d475503b2aac5efdf1d57 |
| 1202.1066v4 | Schütt, *Two lectures on the arithmetic of K3 surfaces* | a4336e0d0dfea7af6fddd611cd205a4a776367d858b45adc175f0f94be9901ee |
| math_0007171v1 | Shimada–Zhang, *Classification of extremal elliptic K3 surfaces …* | aa4f25e6f14905fcfb331e6754c6b9dc83188c469c1b13a9f261520619439ff4 |
| math_0611208v2 | Shimada, *Transcendental lattices and supersingular reduction lattices …* | 2bd07d7b6f8d8bc1bb3dd9b93cffc74caa0ddd060696565ef02ff08786db232e |
| 1312.4421v1 | Braun–Kimura–Watari, *On the Classification of Elliptic Fibrations …* | f1edce99d6a352f74578e4cd0993ccc669b0f08864196ccb502ce163a0943254 |
| 1405.3577v1 | Utsumi, *Jacobian fibrations on the singular K3 surface of discriminant 3* | 2699080ac4864a737ad7d32567d7ec49ffdcbfd84a023c717c3962ac2bb73a38 |
| 1205.3429v2 | Utsumi, *Weierstrass equations for Jacobian fibrations on a certain K3 surface* | b38331e3a67f7657806bce55b1ecb84b1adbe5b3c8a9aa3a4a0d71fa1da9425a |
| 2311.11766v1 | Brandhorst–Zach, *Elliptic Fibrations on Vinberg's Most Algebraic K3 Surface* | 4a734e547c44078acd6acb98581b93c26f57c0173f6ed1c513d504061098b6f2 |
| vinberg_1983_mathann265 | Vinberg, Math. Ann. 265 (1983) 1–21, scan GDZ | db7e28b827008b06b65e0ee9d77233beb813bbed1c186947799de9944c356c13 |
| nishiyama_1996_jjm22 | Nishiyama, Japan. J. Math. 22 (1996) 293–347, J-STAGE | b27762141ac72e16cafbd61c7412c6cd293a4d7a6e620d038391a24d556b20f4 |
| 1111.4117v1 | Charles, *On the Picard number of K3 surfaces over number fields* | d017bb10b524cb4dc46293f1ba593abd4110c88f91e130beba15ce9f18e58027 |
| 1411.2914v1 | Charles, *Frobenius distribution for pairs of elliptic curves …* | 101d14b55e798fa44a67d7b33518ee0eea3792a53af57687bdabd44eb7d15010 |
| 1909.07473v3 | Shankar–Shankar–Tang–Tayou, *Exceptional jumps of Picard ranks …* | 37adf1c13e7aa3945e41d323b1137b68481c8391de8c1f88e2a48784b5e73680 |
| 1610.07823v3 | Costa–Elsenhans–Jahnel, *On the distribution of the Picard ranks …* | 13949ce53e75796b15740c6ce572872138db86e9f2849dc30ea17b02d69a48aa |
| 2102.10620v3 | Elsenhans–Jahnel, *Frobenius trace distributions for K3 surfaces* | f8c35606a02f5115b2993d55689703705f1553cb18db2e5c5406be87c62b28aa |
| math_0502439v1 | Kloosterman, *Elliptic K3 surfaces with geometric Mordell-Weil rank 15* | 9bed64ecafbc4a59eaf66b476822b18df52f9c9c14c88eea50e1c296948b8646 |
| math_0510063v1 | Schütt–Top (non lu) | 483fc32b49ec1bb27ae2126003a73a1580e1eba7fb62a6fed0eb0307c4326cf9 |
| 1507.08547v2 | Taelman (non lu) | 6f8806ceedac427da6300aadbbe7bff1330fab12290eeacff4188751bd020aa9 |
| 1710.00225v3 | Ito (non lu) | b63b83f22ef5f5b8947b80b7e0890900539ff60fe4e7482fdbf862ea4cb86def |

Fichiers du dépôt lus à `97c47a9` (sha256 du contenu rendu par `git show`) :

| Fichier | sha256 |
|---|---|
| `SELECTOR.md` | be047bf79f0027d796e1a52b0811239f14719ea9e04fec954d10171a73d44013 |
| `briefs/STREAM2_K3_SEL_F1_PAIRED_DOSSIER_2026_12_07.md` | 4b894a39a8e98527136b92fe1b678399ff467d4e716851480eb814f0222dc41f |
| `CLAUDE.md` | dff2f18900097f28d80431453d6a2369cb8cda13ab21f902e0d29526ee104c37 |
| `data/certificates/INOSE_MODEL_M7.json` | 96abd41a9cd36ed2299f10bc21a70588c02954a22dc66c550b60e083b4c684e6 |
| `data/certificates/INOSE_FIBRATION_MULTIPLICITIES.json` | e75d3ff3633443a9e7b905a7dcca6333bbe64e06102dcff434d3f13a845bd99c |
| `data/certificates/SELECTED_K3_IDENTIFICATION.json` | c83011d1ec5215b5e92a8beced9cc49605aaa99dc2ecbc524c6583fdbb2b73d8 |
| `data/certificates/SELECTED_K3_DOSSIER.json` | 06c8de880c7068821ed53aaf054d26d6f82ef34931b4f97588a4af2259996eb0 |
| `data/certificates/TW2_RHO20_LOCI.json` | c1f5e195b2fbd39812caf57c2d278569f1ad6f7ab18db876e5f898a9e2d6b60e |
| `docs/literature/shioda_2007_mpim_137_k3_sphere_packings.txt` | 9366a5934ef7723922c3001db26e864b727de305f6edbc825a1332dfcd2ae5fe |
| `docs/literature/takatsu_1903.03054.txt` | 7c0f2794ae6312490e63527d0ab3f4d9a2edd7f8f4f959830c46a9b715709915 |
| `docs/literature/schuett_shioda_0907.0298.txt` | b65f3b2e301d0c41ae0910dfc1254a0e20a0c4933f9ef45cc2e55d253daba79d |
| `docs/literature/arxiv_math_0609473.txt` | 12e773ef68d4b3c77931c541d933ad3aa3820bff6cb72f1bdbb78ed6b853ee6a |
| `docs/literature/arxiv_math_0602146.txt` | 93c3c77ca456a5d4525833c976220e3bce9c73f39c2d8ece80024baa3d3d960f |

Les PDF épinglés correspondants gardent les sommes de `docs/literature/MANIFEST.md` ; je ne les ai pas recalculées.

---
*Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: citations relues dans les fichiers texte aux
lignes indiquées ; tables de Vinberg, Nishiyama, Utsumi et table du §10 de Schütt 0804.1558 lues sur images de pages ;
identifiants arXiv vérifiés par l'API ; sha256 par script ; aucun calcul sur X₃ ou X₄ ; producteur = vérificateur |
Reviewed-by: T0 N*
