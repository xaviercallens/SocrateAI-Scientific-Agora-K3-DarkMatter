# cooper_s10 (A005260) — épinglage bibliographique et extraits verbatim

Objet : épingler les sources demandées et en extraire, mot pour mot, ce qu'elles impriment sur une famille de surfaces K3 pour m = 10 (M₁₀) et pour la suite s₁₀(n) = Σ_k C(n,k)⁴. Aucune conclusion de physique. Rien n'est affirmé au-delà de ce qui est imprimé.

**Niveaux.** **L** = imprimé dans une source ouverte ici (citation + page). **C** = ma lecture, ou un contrôle numérique fait ici ; jamais une affirmation de la source.

**Conventions.**
- Dans les huit PDF épinglés et dans 2408.02994, le numéro de page imprimé est égal au numéro de page PDF ; « p. N » vaut pour les deux.
- Les citations restent dans la langue de la source. Elles viennent de la couche texte (`pdftotext -layout`). Les formules ont été relues sur l'image de la page quand c'est indiqué par « (image) » ; les autres formules sont marquées « (couche texte) ».
- Normalisation typographique des citations : `h−2ni` de la couche texte est rendu ⟨−2n⟩, `6=` est rendu ≠, les indices et exposants sont remis en place (M_n, X₀(n)⁺), les césures de fin de ligne sont recollées. Rien d'autre n'est modifié.
- « Non trouvé dans ce que j'ai lu » ne veut jamais dire « n'existe pas ». La section (h) dit ce qui a été lu.

---

## (0) Fichiers épinglés

Répertoire : `~/LeanMaster-wt-found2408/papers/foundations/`. Pour chaque PDF, un `.txt` (`pdftotext -layout`) a été créé à côté. Les sha256 ci-dessous sont calculés par script (`scripts/fill_sha.py`), pas saisis. Huit lignes ont été ajoutées à `MANIFEST.md`, juste après la ligne `2408_02994.pdf`, par `scripts/add_manifest_rows.py`. Rien n'est commité ni poussé ; aucun autre fichier du dépôt n'est touché.

| Fichier | arXiv id + version | Titre (page abs) | Auteurs | Dates (page abs) | sha256 (16 premiers) | Pages |
|---|---|---|---|---|---|---|
| `1701_03279.pdf` | 1701.03279v3 | Calabi-Yau threefolds fibred by high rank lattice polarized K3 surfaces | C. F. Doran, A. Harder, A. Y. Novoseltsev, A. Thompson | v1 12 Jan 2017 ; v3 2 Mar 2019 ; Math. Z. 294 (2020) 783–815 | `cd50de59242f3526` | 34 |
| `1312_6434.pdf` | 1312.6434v1 | Families of lattice polarized K3 surfaces with monodromy | C. F. Doran, A. Harder, A. Y. Novoseltsev, A. Thompson | v1 22 Dec 2013 (seule version) ; IMRN (2015), No. 23, 12265–12318 | `8b5c336307261765` | 41 |
| `1503_07500.pdf` | 1503.07500v4 | Calabi-Yau manifolds realizing symplectically rigid monodromy tuples | C. F. Doran, A. Malmendier | v1 25 Mar 2015 ; v4 28 Apr 2019 ; Adv. Theor. Math. Phys. 23 (2019) 1271–1359 | `a3c21dea05e727fc` | 65 |
| `2002_00789.pdf` | 2002.00789v2 | Diagonals of rational functions: from differential algebra to effective algebraic geometry (unabridged version) | Y. Abdelaziz, S. Boukraa, C. Koutschan, J-M. Maillard | v1 3 Feb 2020 ; v2 26 Apr 2022 | `c1abad7c4d537a0d` | 51 |
| `1310_4131.pdf` | 1310.4131v2 | Arithmetic properties of Apéry-like numbers | É. Delaygue | v1 15 Oct 2013 ; v2 18 Nov 2015 ; Compositio Math. 154 (2018) 249–274 | `8f628873b093f9c4` | 25 |
| `1910_10761.pdf` (ajout) | 1910.10761v1 | Heun functions and diagonals of rational functions (unabridged version) | Y. Abdelaziz, S. Boukraa, C. Koutschan, J-M. Maillard | v1 23 Oct 2019 (seule version) | `7a146ad5ea7e2737` | 64 |
| `2302_00757.pdf` (bonus) | 2302.00757v2 | Apéry-like sequences defined by four-term recurrence relations | S. Cooper | v1 1 Feb 2023 ; v2 8 May 2024 | `f4a87e20e3a04cd4` | 44 |
| `2102_11839.pdf` (bonus) | 2102.11839v2 | New representations for all sporadic Apéry-like sequences, with applications to congruences | O. Gorodetsky | v1 23 Feb 2021 ; v2 5 Jan 2025 ; Exp. Math. 32 (2023) 641–656 | `520da4b0171128d2` | 20 |

Déjà épinglé avant cette tâche et relu ici : `2408_02994.pdf` (2408.02994v1, Doran–Pioline–Schimannek, 82 pages).

**Correspondance des identifiants.**
- 1701.03279, 1312.6434, 1503.07500, 1310.4131 : titre et auteurs conformes à ce que le brief attendait.
- 2002.00789 : les auteurs sont ceux attendus et l'article traite de diagonales et de formes modulaires, mais ce n'est **pas** l'article « Heun ». Son titre est « Diagonals of rational functions: from differential algebra to effective algebraic geometry (unabridged version) ». L'article sur les fonctions de Heun est son compagnon, cité par lui en réf. [16], [17] : « Heun functions and diagonals of rational functions (unabridged version) », arXiv:1910.10761 (version publiée : J. Phys. A 53 (2020) 075206). C'est 1910.10761 qui imprime la diagonale 1 + 2x + 18x² + 164x³ + … ; 2002.00789 ne l'imprime pas dans ce que j'ai cherché. Les deux sont épinglés ; aucun n'a été substitué à l'autre.

**Consultés, non épinglés** (copies temporaires dans `tmp/s10pin/dl2/`, sha256 calculé par script) : 1512.04608v2 Cooper–Wan–Zudilin, « Holonomic alchemy and series for 1/π » (`030aaa30edafce83`) ; 1508.00297v1 Malik–Straub, « Divisibility properties of sporadic Apéry-like numbers » (`b3694b4d597b4898`) ; 2408.16616v2 Beukers–Tsai–Ye, « Lucas congruences using modular forms » (`08f2da9bb84f6047`) ; 0803.3322v2 Yang–Zudilin, « On Sp₄ modularity of Picard–Fuchs differential equations for Calabi–Yau threefolds » (`e0d162233adc829f`, recherche par mots-clés seulement, rien de pertinent trouvé).

---

## (a) 1701.03279v3 — Doran, Harder, Novoseltsev, Thompson

### Le réseau M_n

**L**, p. 1 : « this paper is concerned with the study of threefolds fibred by M_n-polarized K3 surfaces, where M_n is the rank 19 lattice M_n := H ⊕ E₈ ⊕ E₈ ⊕ ⟨−2n⟩; here H denotes the hyperbolic plane lattice and E₈ denotes the negative definite E₈ root lattice. »

**L**, p. 3 : « Let M_n^⊥ = H ⊕ ⟨2n⟩ denote the orthogonal complement of M_n in the K3 lattice Λ_K3 := H^{⊕3} ⊕ E₈^{⊕2}. »

**C** : pour n = 10 cette formule donne M₁₀^⊥ = H ⊕ ⟨20⟩. La source n'écrit pas ce cas particulier.

### Table 3.1 en entier (p. 17, image)

Légende, **L** : « Table 3.1. The families X̄_n ». En-têtes de colonnes : « n », « Ambient space », « Family ».

| n | Ambient space | Family |
|---|---|---|
| 2 | P³[x, y, z, t] | t⁴ + λxyz(x + y + z − t) = 0 |
| 3 | P¹[r, s] × P²[x, y, z] | s²z³ + λr(r − s)xy(z − x − y) = 0 |
| 4 | ∏_{i=1}^{3} P¹[r_i, s_i] | s₁²s₂²s₃² − λr₁(s₁ − r₁)r₂(s₂ − r₂)r₃(s₃ − r₃) = 0 |
| 5 | P³[x, y, z, t] | (x² + xy + xz + xt + yz + yt + zt)² − λxyzt = 0 |
| 6 | P³[x, y, z, t] | (x + z + t)(x + y + z + t)(z + t)(y + z) − λxyzt = 0 |
| 7 | P³[x, y, z, t] | (x + y + z + t)(y + z + t)(z + t)² + (x + y + z + t)²yz − λxyzt = 0 |
| 8 | P³[x, y, z, t] | (x + y + z + t)(x + t)(y + t)(z + t) − λxyzt = 0 |
| 9 | P³[x, y, z, t] | (x + y + z)(xt² + yt² + zt² + xyt + xzt + yzt + xyz) − λxyzt = 0 |
| 11 | P³[x, y, z, t] | (z + t)(x + y + t)(xy + zt) + x²y² + xyz² + 3xyzt − λxyzt = 0 |

**n = 10 n'est pas dans la Table 3.1.** Les lignes sont n = 2, 3, 4, 5, 6, 7, 8, 9, 11, et rien d'autre. Les Tables 2.1 (p. 17), 3.2 et 3.3 (p. 18) ont les mêmes neuf valeurs de n.

### Texte qui entoure la table

**L**, p. 17 (§3.1) : « We will show that the modular families X_n agree with a set of families first computed by Przyjalkowski [Prz13] in the context of Landau-Ginzburg models; these are defined as the maximal crepant resolutions of the families X̄_n given explicitly in Table 3.1. In this table, the “Ambient space” column gives the ambient space of the fibres and λ ∈ C ∪ {∞} denotes a parameter on the base M_{M_n} of the family, chosen so that the a-orbifold point and the cusp occur at λ = 0 and λ = ∞ respectively. »

**L**, p. 18 : « Proposition 3.1. For n ∈ {2, 3, 4, 5, 6, 7, 8, 9, 11}, the families X̂_n^U → U_{M_n} defined as above are M_n-polarized families of K3 surfaces in the sense of Definition 2.1. Moreover, these families are modular, in the sense that their generalized functional invariant maps are isomorphisms. » Puis : « For n ∈ {2, 3, 4}, Proposition 3.1 was proved in [DHNT15, Section 5.4]. So suppose that n ∈ {5, 6, 7, 8, 9, 11}. In these cases, Doran et al. [DHK+16] have shown that X̂_n^U → U_{M_n} is an M_n-polarized family of K3 surfaces. »

**L**, p. 19 : « Przyjalkowski [Prz13] constructs these families as weak Landau-Ginzburg models of certain rank 1 Fano threefolds. […] These regularized quantum differential operators are computed for all rank 1 Fano threefolds by Golyshev [Gol07]; the family X̂_n^U corresponds to row n of the d = 1 table in [Gol07, Section 5.8]. »

### Quels n, et pourquoi la liste s'arrête

**L**, p. 2 (introduction) : « for which n do there exist Calabi-Yau threefolds fibred non-isotrivially by M_n-polarized K3 surfaces, and can they also be classified? The aim of this paper is to answer that question. »

**L**, p. 2 : « the main results of the paper (Theorems 2.12 and 2.13) show that a Calabi-Yau threefold may only admit a non-isotrivial fibration by M_n-polarized K3 surfaces if n ∈ {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 23} and, moreover, that the resulting Calabi-Yau threefolds are rigid unless n ∈ {1, 2, 3, 4, 5, 6, 7, 8, 9, 11}. »

**L**, p. 13 (§2.5) : « Summarizing, we see that in order for X to be a smooth Calabi-Yau, the following two conditions must hold: (1) The curve X₀(n)⁺ must have genus 0 (by Hurwitz's theorem), and (2) The local system V_n⁺ must satisfy rank H¹(X₀(n)⁺, i_*⁺V_n⁺) ≤ 2. »

**L**, p. 13 : « a complete list of all integers n so that X₀(n) has genus 0 is known: {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25}. » Puis : « We thus find that X₀(n)⁺ has genus 0 if and only if n is an element of one of these three sets; i.e. when n lies in the set {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 29, 31, 32, 35, 36, 39, 41, 47, 49, 50, 59, 71}. »

**L**, p. 14 : « Theorem 2.12. Suppose n ≥ 2 and X₀(n)⁺ is rational. H¹(X₀(n)⁺, i_*⁺V_n⁺) = 0 if and only if n is an element of the set {2, 3, 4, 5, 6, 7, 8, 9, 11} and H¹(X₀(n)⁺, i_*⁺V_n⁺) = 2 if and only if n is an element of the set {10, 12, 13, 14, 15, 16, 17, 19, 23}. In particular, if n ≠ 1 and X is a smooth Calabi-Yau threefold fibred non-isotrivially by M_n-polarized K3 surfaces, n must be one of the integers contained in the sets above. »

**L**, p. 14 : « Theorem 2.13. If X is a smooth Calabi-Yau threefold fibred non-isotrivially by M_n-polarized K3 surfaces and n is an element of the set {10, 12, 13, 14, 15, 16, 17, 19, 23}, then X is a rigid Calabi-Yau threefold. »

**L**, p. 15 : « Corollary 2.14. If X is a smooth, non-rigid Calabi-Yau threefold fibred non-isotrivially by M_n-polarized K3 surfaces, n must be an element of the set {1, 2, 3, 4, 5, 6, 7, 8, 9, 11}. »

**L**, p. 15 (Remark 2.16) : « Using the well-known classification by Iskovskih [Isk77, Isk78], one may easily compute the hypersurface degrees for all smooth Fano threefolds of Picard rank 1 (c.f. [Gol07, Theorem 2.1]). The set of integers one obtains are precisely those appearing in Corollary 2.14. We postulate that this is not a coincidence. »

**L**, p. 16 (§3, début) : « Next we turn our attention to the converse question: when do smooth non-rigid Calabi-Yau threefolds fibred non-isotrivially by M_n-polarized K3 surfaces satisfying the conditions of the previous section actually exist? To answer this question, we will attempt to find an explicit construction for these threefolds. »

**C** (lecture) : n = 10 apparaît donc dans cet article, mais seulement dans des listes : X₀(10) de genre 0 (p. 13), H¹ = 2 (Théorème 2.12), rigidité (Théorème 2.13). La Section 3 ne construit des familles que pour les n du Corollaire 2.14 (cas non rigide, n ≥ 2), d'où une table qui s'arrête à {2,…,9, 11}. Aucune phrase lue ne dit qu'une famille modulaire X₁₀ n'existe pas.

### Ce que l'article dit d'une famille X_n pour n quelconque (donc aussi n = 10)

**L**, p. 4 (image) : « Clingher and Doran [CD07] proved that there is a family of K3 surfaces written as resolutions of singular quartics in P³
X(a, b, d) := {y²zw − 4x³z + 3axzw² − ½(dz²w² + w⁴) + bzw³ = 0},
with parameters a, b, d ∈ C. […] every K3 surface in the above form admits a polarization by the lattice M = E₈ ⊕ E₈ ⊕ H, and every M-polarized K3 surface can be expressed in the above form. »

**L**, p. 5 : « Therefore, the curves in WP(2, 3, 6) which support M_n-polarized K3 surfaces may be identified with the curves M_{M_n} whenever n ≥ 2. So for n ≥ 2 we may define a family X_n of K3 surfaces over M_{M_n} to be a maximal crepant resolution of the pull-back of the family X(a, b, d) by the map M_{M_n} → WP(2, 3, 6) ». Et : « We will compute some of the families X_n explicitly, for small values of n, in Section 3; but in general this is difficult to do. »

**C** : pour n = 10, l'article donne donc une définition (tiré en arrière de X(a, b, d) le long d'une courbe de WP(2, 3, 6)) mais n'imprime pas cette courbe, donc pas d'équation à un paramètre.

### Espace de modules

**L**, p. 9 (preuve du Lemme 2.9) : « a modular family of M_n-polarized K3 surfaces with smooth total space over X₀(n)⁺ ≅ M_{M_n} ». **L**, p. 13 : « the double cover X₀(n) → X₀(n)⁺ induced by the Fricke involution τ_n ». L'extension est par l'involution de Fricke seule.

---

## (b) 1312.6434v1 — Doran, Harder, Novoseltsev, Thompson

### Polarisations traitées

**L**, p. 2 : « In a large number of cases (summarized by Theorem 5.10), we found fibrations by K3 surfaces polarized by the rank 19 lattices M_n := H ⊕ E₈ ⊕ E₈ ⊕ ⟨−2n⟩, which contain the lattice M as a sublattice. »

**L**, p. 23 : « In most other cases (see Theorem 5.10) the Néron-Severi lattice of the general fibre is a lattice enhancement of M to a lattice M_n := M ⊕ ⟨−2n⟩, with 1 ≤ n ≤ 4. »

**L**, p. 25 : « With this notation, we have M_{M_n} ≅ Γ₀(n)⁺ \ H [Dol96, Theorem 7.1]. » (Γ₀(n)⁺ := Γ₀(n) ∪ τ_nΓ₀(n), τ_n « the Fricke involution », même page.)

**L**, p. 29 : « Theorem 5.10. There exist K3 fibrations with M_n-polarized generic fibre, for 2 ≤ n ≤ 4, on nine of the threefolds in [DM06, Table 1], given by the mirrors of those listed in the appropriate sections of Table 5.1. »

### Table 5.1 (p. 30, image)

Légende, **L** : « Table 5.1. Lattice polarized K3 fibrations on the threefolds from [DM06, Table 1]. » Colonnes : Lattice | Mirror threefold | Toric? | (i, j) | Arithmetic/thin. Blocs : **M₁** (5 lignes : WP(1,1,1,1,2)[6], WP(1,1,1,1,4)[8], WP(1,1,1,2,5)[10], WP(1,1,1,1,1,3)[2,6]*, WP(1,1,1,2,2,3)[4,6]*), **M₂** (5 lignes : P⁴[5], WP(1,1,1,1,2)[6], WP(1,1,1,1,4)[8], P⁵[2,4], WP(1,1,1,1,2,2)[4,4]), **M₃** (5 lignes : P⁴[5], P⁵[2,4], P⁵[3,3], WP(1,1,1,1,1,2)[3,4]*, P⁶[2,2,3]), **M₄** (3 lignes : P⁵[2,4], P⁶[2,2,3], P⁷[2,2,2,2]), **M** (1 ligne : WP(1,1,1,1,4,6)[2,12]). C'est une table de fibrations sur des variétés de dimension 3, pas une table d'équations de familles K3.

### Familles explicites imprimées

- **M₂**, **L**, p. 30 (image) : « (5.1) x₁ + x₂ + x₃ + λ/(x₁x₂x₃) = 1 », et p. 31 (couche texte) : « This is easily compactified to a singular hypersurface of degree 4 in P³, given by the equation λw⁴ + xyz(x + y + z − w) = 0 ».
- **M₃**, **L**, p. 32 (couche texte) : « (5.2) x₁ + λ/(x₁x₂x₃(1 − x₂ − x₃)) = 1 », compactifiée en « λs²z³ + r(r − s)xy(z − x − y) = 0 ».
- **M₄**, **L**, p. 33 (couche texte) : « (5.3) x₁ + λ/(x₂(1 − x₂)x₃(1 − x₃)x₁) = 1 », compactifiée en « λs₁²s₂²s₃² − r₁(s₁ − r₁)r₂(s₂ − r₂)r₃(s₃ − r₃) = 0 ».
- **M₁**, **L**, p. 35 (couche texte) : famille à deux paramètres « (5.5) y + z + α/(x³yz) + x + 1 + β/x = 0 ».

**C** : le paramètre λ de (5.1)–(5.3) est placé autrement que dans la Table 3.1 de 1701.03279 (λ devant t⁴ ici, devant xyz(…) là-bas) ; c'est ce qui est imprimé dans chacun.

### M₁₀, U ⊕ ⟨20⟩, niveau 10

Recherche sur toute la couche texte des chaînes `M10`, `n = 10`, `h20i`, `h−20i`, `Γ0 (10)`, `X0 (10)`, `level 10` : **aucune occurrence**. Les seuls « 10 » trouvés sont « Theorem 5.10 », « Proposition 4.10 », « [10] » dans WP(1,1,1,2,5)[10], et « the 10 curves ». Non trouvé dans ce que j'ai lu ; je n'ai pas lu les 41 pages une à une.

### Structure de Shioda–Inose et invariants j (utile pour (d))

**L**, p. 17–18 (p. 18 sur image) : « Clingher and Doran [CD07, Theorem 3.13] have shown that the resolved quotient Y = X/β is isomorphic to the Kummer surface Kum(A), where A ≅ E₁ × E₂ is an Abelian surface that splits as a product of elliptic curves. By [CD07, Corollary 4.2] the j-invariants of these elliptic curves are given by the roots of the equation j² − σj + π = 0, where σ and π are given in terms of the (a, b) values associated to (X, i) by σ = a³ − b² + 1 and π = a³. » (avec la normalisation d = 1, p. 17.)

---

## (c) 2408.02994v1 — Doran, Pioline, Schimannek

### Pourquoi m = 10 est exclu de (3.1)

**L**, p. 11 : « In the rest of this subsection we focus on M_m-polarized K3 surfaces, and, for reasons which will become clear in §3, we restrict attention to the range m ≤ 11 and m ≠ 10. »

**L**, p. 15 (début du §3) : « In this section we use the results from [83, 18, 17] to explicitly construct a family of M_m-polarized K3 fibered CY threefolds Y_{m,s}^{[i,j]} with h_{2,1}(Y_{m,s}^{[i,j]}) = 2. »

**L**, p. 15 (§3.1) : « Concretely, the geometry Y is a crepant resolution of the pullback of the modular families X̄_m → X₀(m)⁺ listed in Table 6 along Λ. »

**L**, p. 15–16 (la phrase enjambe la Table 6) : « We are interested in families over U = P¹ that are smooth CY threefolds. The corresponding maps Λ : P¹ → X₀(m)⁺ have been classified for m ≥ 2 in [18] and the m = 1 case was treated in [17]. The only possible values for m are (3.1) m ∈ {1, 2, 3, 4, 5, 6, 7, 8, 9, 11}. »

C'est **tout** ce que le §3 imprime comme raison : un renvoi à la classification de [18] (= 1701.03279) et [17] (Kooistra–Thompson). Le nombre 10 n'est pas écrit dans le §3, et aucune phrase du §3 ne dit explicitement « m = 10 est exclu parce que … ».

**C** (lecture, à ne pas attribuer à 2408.02994) : la phrase imprimée dit « smooth CY threefolds » sans « non-rigid ». Dans 1701.03279, la liste {1,…,9, 11} est celle du Corollaire 2.14 (cas lisse **non rigide**) ; pour n = 10 le Théorème 2.13 dit que la variété de Calabi–Yau est rigide, ce qui ne laisse pas h^{2,1} = 2. Voir (a).

Autres phrases de contexte, **L** :
- p. 15 : « the classification of CY threefolds fibered by M_m-polarized K3 surfaces in [83, 18, 17] mirrors Iskovskih's classification [65, 66] of pairs of smooth Fano threefolds of rank 1 with a common anticanonical K3. »
- p. 8, légende de la Table 3 : « The 17 Fano threefolds of Picard rank one, as classified in [65, 66]. » Les couples (m, i) de cette table ont m ∈ {1,…,9, 11} ; pas de ligne m = 10.
- p. 13 : « More generally, for our cases of interest m = 1, …, 9, 11, the modular curve X₀(m)⁺ has genus 0 ».
- p. 17 : « The case m = 11 is special in that it is not covered by the smoothness results from [18]. »

### Table 6 (p. 16, image)

Légende, **L** : « Table 6. Modular families X̄_m of M_m-polarized K3 surfaces. The cases m = 2, …, 4 as well as m = 9, 11 are reproduced from [16, Table 3.1]. The families for m = 5, …, 8 are alternatives to the ones listed in [16] and are, to the best of our knowledge, new. They are obtained in Section 4.3 and Appendix B. » Lignes : m = 2, 3, 4, 5, 6, 7, 8, 9, 11. **Pas de ligne m = 10.** Les Tables 4 (p. 12, opérateurs de Picard–Fuchs) et 5 (p. 13, structure de X₀(m)⁺) n'ont pas non plus de ligne m = 10.

### Toutes les mentions de m = 10, M₁₀, Γ₀(10) trouvées (recherche sur toute la couche texte)

1. **p. 1** (résumé) : « labelled by certain integer quadruples (m, i, j, s) with m ≤ 11 ».
2. **p. 2** (table des matières) : « C.9. m = 10 … 60 ».
3. **p. 11** : la phrase « m ≤ 11 and m ≠ 10 » citée plus haut.
4. **p. 46** : titre « Appendix A. Fundamental periods of Σ_m for m = 5, …, 9 » et « In this section we collect various representations of the coefficients c_m(d) of the fundamental period f_m(λ) = Σ_{d≥0} c_m(d)λ^{−d} of a M_m-polarized K3 surface Σ_m with m = 5, …, 9. » Le titre s'arrête à 9, mais l'appendice contient des items m = 10 et m = 11.
5. **p. 48** (image) : « • m = 10 » suivi, sans aucune phrase d'accompagnement, de
 « (A.8) c₁₀(d) = Σ_{j=0}^{d} Σ_{ℓ=0}^{j} C(j, ℓ)⁴ C(j, 2j − d) = {1, 2, 20, 200, 2320, 28984, 381128, …} ».
 Les items m = 8 et m = 9 de la même page ont une phrase du type « This is checked to agree with the regularized quantum period of the Fano fourfold … » ; l'item m = 10 n'en a pas.
6. **p. 52** : « For m ≤ 10 or m ∈ {12, 13, 16, 18, 25}, X₀(m) is a rational curve with h marked points. »
7. **p. 53** : « The modular curve X₀(m)⁺ is the quotient of X₀(m) under the Fricke involution; unlike X₀(m), it is rational for all m ≤ 20 as well as m = 24, 26, 28, 30, 31, … (see [131]). »
8. **p. 54** : « When X₀(m) itself has genus 0, one has J_m⁺ = J_m + J_m|W_m + γ_m » ; « we record the generators of the ring of modular forms and the Hauptmoduls of Γ₀(m) and Γ₀(m)⁺ for m ≤ 11. »
9. **p. 60, §C.9 en entier** (image) :
 - « C.9. m = 10. The congruence subgroup Γ₀(10) has index 18 in SL(2, Z), and 4 cusps (0, 1/2, 1/5, ∞). The dimensions of M_k(Γ₀(10)) are given by (C.63) Σ_{k≥0} dim M_k(Γ₀(10)) x^k = (1 + 3x² + 6x⁴ + 5x⁶ + 3x⁸)/((1 − x⁴)(1 − x⁶)) = (1 + 2x² + 3x⁴)/((1 − x²)(1 − x⁴)) = 1 + 3x² + 7x⁴ + 9x⁶ + 13x⁸ + 15x¹⁰ + 19x¹² + 21x¹⁴ + 25x¹⁶ + 27x¹⁸ + 31x²⁰ + 33x²² + 37x²⁴ + … »
 - « In weight 2, we have the Eisenstein series E₂^{(10)}(τ) and (C.64) E₂^{(10,−)}(τ) := 2E₂^{(5)}(2τ) − 5E₂^{(2)}(5τ), E₂^{(10,+)}(τ) := E₂^{(10)}(τ) − 5E₂^{(2)}(5τ) − 2E₂^{(5)}(2τ) which are odd, odd and even under the Fricke involution, respectively. The first cusp forms arise in weight 4, consisting of the two old forms Ξ₄^{(5)}(τ) and 4Ξ₅(2τ), exchanged by the Fricke involution, and the new form (C.65) Ξ₁₀(τ) = η⁵(2τ)η⁵(10τ)/(η(τ)η(10τ)) = q + q² − 3q³ − 2q⁴ − 8q⁶ + q⁷ + 20q⁸ + 7q⁹ + 5q¹⁰ + … which is even under Fricke. »
 - « The Hauptmodul is given by the McKay-Thompson series of class 10E, (C.66) J₁₀(τ) = η⁵(5τ)η(2τ)/(η⁵(10τ)η(τ)) − 1 = 1/q + q + 2q² + 2q³ − 2q⁴ − q⁵ − 4q⁷ − 2q⁸ + 5q⁹ + … »
 - « such that J(τ) = (J₁₀⁶ + 242J₁₀⁵ + 2635J₁₀⁴ + 10060J₁₀³ + 20615J₁₀² + 20642J₁₀ + 7949)³ / ((J₁₀ − 3)¹⁰(J₁₀ + 1)²(J₁₀ + 2)⁵), (C.67) J(10τ) = (J₁₀⁶ + 2J₁₀⁵ − 5J₁₀⁴ − 20J₁₀³ − 25J₁₀² + 2J₁₀ + 29)³ / ((J₁₀ − 3)(J₁₀ + 1)⁵(J₁₀ + 2)²) »
 - « The Hauptmodul of Γ₀(10)⁺ is the McKay-Thompson series of class 10D, given by (C.68) J₁₀⁺ = (η(5τ)η(2τ))⁶/(η(τ)η(10τ))⁶ − 1 = J₁₀ + 20/(J₁₀ − 3) + 5 = 1/q + 5 + 21q + 62q² + 162q³ + 378q⁴ + … »
 - « With this definition, the fundamental period for M₁₀-polarized K3 surfaces is given by (C.69) f₁₀(J₁₀⁺(τ)) = Σ_{d≥0} c₁₀(d)(J₁₀⁺(τ))^{−d} = −(1/12)(E₂^{(10)} − 5E₂^{(2)}(5τ) + 2E₂^{(5)}(2τ)) = 1 + 2q + 10q² + 8q³ + 26q⁴ + 2q⁵ + … where the coefficients c₁₀(d) are given in (A.8). »
10. **p. 63–64** (Appendice D ; ici m est l'indice de formes de Jacobi, lié aux fibrations K3 de degré 2m, pas à M_m) : ligne « 10 » de la Table 17 (« 10 | 2t + 3t³ + 3t⁵ + 2t⁷ + t⁹ | 2 3 5 7 9 10 | 11 0 10 ») ; « T_{2,m/2} for m = 4, 8, 10, 12 » ; « V₁₀Θ^{(1)} = 2V₅Θ^{(2)} = 2V₂Θ^{(5)} = Θ^{(10)} + T_{2,5} » ; « For 8 ≤ m ≤ 10, J⁺_{3,m} is three-dimensional ».

Dans le corps (§§2–6), en dehors de la p. 11, je n'ai trouvé aucune occurrence de m = 10. La chaîne « A005260 » n'apparaît nulle part. Ni équation de famille K3 pour m = 10, ni opérateur de Picard–Fuchs pour m = 10 ne sont imprimés.

**C** (contrôle numérique, script `scripts/check_series.py`) : la formule (A.8) redonne bien {1, 2, 20, 200, 2320, 28984, 381128}. Le facteur Σ_ℓ C(j, ℓ)⁴ de (A.8) est A005260(j), mais c₁₀(d) n'est **pas** A005260(d) : A005260 = 1, 2, 18, 164, 1810, … Comme C(j, 2j − d) = C(j, d − j), on a c₁₀(d) = Σ_j C(j, d − j)·A005260(j). Voir l'encadré de (f).

### Éq. (4.25) et son contexte (p. 25, image)

**L** : « 4.3. Non-toric cases m = 5. We now come to non-toric cases, starting with m = 5. As discussed e.g. in [74], the generic degree 10 polarized K3 surface Σ⁵ can be realized as the intersection of the Plücker embedding of Gr(2, 5) in P⁹ with a quadric and a linear subspace of codimension three, i.e. (4.25) Σ⁵ = X^{2,5}_{O(1)^{⊕3}⊕O(2)}. Using the “Trick with the Factorials” from [21], one finds that the coefficients (A.1) of the fundamental period f₅(λ) of the mirror Σ₅ can be rewritten as (4.26) c₅(d) = Σ_{l₁,l₂≥0} C(l₁, l₂) C(d, l₁)² C(d, l₂) C(2d, d) = Σ_{l=0}^{d} C(2d, d) C(d, l)² C(d + l, l) ».

**Correction de la description du brief** : (4.25) n'est pas « la famille M₅ ». C'est la surface K3 générique polarisée de **degré 10** (intersection complète dans Gr(2, 5)), dont la surface M₅-polarisée est le miroir (« of the mirror Σ₅ », phrase suivante). « degree-10 / Gr(2,5) » est exact ; « M₅ » désigne le miroir. La même identification figure p. 11, éq. (2.3), ligne « m = 5 : X^{2,5}_{O(1)^{⊕3}⊕O(2)} », présentée comme réalisation des « degree 2m polarized K3 surfaces Σ_m ».

---

## (d) 1503.07500v4 — Doran, Malmendier

### Ce que l'article annonce

**L**, p. 3 : « [n = 2] families of M_k-lattice polarized K3 surfaces over the modular curves for Γ₀(k)⁺ with k = 1, 2, 3, 4, 5, 6, 8, 9, and families of M-lattice polarized K3 surfaces (and closely related lattices of Picard rank 18) ».

### Formes de Weierstrass imprimées

**Lemme 6.9, éq. (6.5), p. 32 (image).** Citation d'une source sur des familles de la littérature (M_n, n = 1,…,4), types de fibres compris ; ce n'est pas un énoncé sur les familles candidates du programme.
**L** : « We denote by M_n the lattices M_n = H ⊕ E₈ ⊕ E₈ ⊕ ⟨−2n⟩ for n ∈ N. We have the following: Lemma 6.9. For (n, μ) ∈ {(1, 1/6), (2, 1/4), (3, 1/3), (4, 1/2)}, the twisted families with generalized functional invariant (i, j, α) = (1, 1, 1) given by
(6.5) Y² = 4X³ − g₂(−t/(4u(u + 1))) (u(u + 1))⁴ X − g₃(−t/(4u(u + 1))) (u(u + 1))⁶,
with g₂(t) and g₃(t) determined by (n, μ) in Table 5, define families of Jacobian elliptic K3 surfaces of Picard rank 19 with two singular fibers of Kodaira-type II*, III*, IV*, or I₁* at u = 0 and u = −1, a fiber of Kodaira-type I_{2n} at u = ∞, and two singular fibers of type I₁ at u = −1/2 ± √(1 − t)/2. The families are families of M_n-lattice polarized K3 surfaces for n = 1, …, 4. » (Dans (6.5), les deux coefficients sont nommés g₂(t, u) et g₃(t, u) par des accolades.)

**Table 5, p. 31 (image, agrandie), colonnes g₂, g₃, Δ, J** — les données qui entrent dans (6.5) :

| name | G | μ | g₂ | g₃ | Δ | J |
|---|---|---|---|---|---|---|
| X₁₄₁ | Γ₀(4) | 1/2 | (1/3)(4t² − 64t + 64) | (8/27)(2 − t)(32 − 32t − t²) | −256 t⁴(t − 1) | −(t² − 16t + 16)³/(108t⁴(t − 1)) |
| X₄₃₁ | Γ₀(3) | 1/3 | 27 − 24t | 27 − 36t + 8t² | −1728 t³(t − 1) | (−9 + 8t)³/(64t³(t − 1)) |
| X₃₂₁ | Γ₀(2) | 1/4 | 16/3 − 4t | −64/27 + (8/3)t | −64 t²(t − 1) | (−4 + 3t)³/(27t²(t − 1)) |
| X₂₁₁ | Γ₀(1) | 1/6 | 3 | −1 + 2t | −108 t(t − 1) | −1/(4t(t − 1)) |

(Légende, **L** : « Table 5: Extremal rational fibrations ». La table a aussi des colonnes de sections et de fibres singulières, non recopiées ici. Pour la ligne X₂₁₁, la valeur de J est lue sur la couche texte et sur l'image à 110 dpi.)

**Autres formes de Weierstrass imprimées, L (couche texte) :**
- p. 24, (5.19) : famille à deux paramètres a, b : « ỹ²z̃ = 4x̃³ − g₂(a + (a − b)v₁²/(4v₀(v₀ + v₁)), u) v₀⁴(v₀ + v₁)⁴ x̃z̃² − g₃(a + (a − b)v₁²/(4v₀(v₀ + v₁)), u) v₀⁶(v₀ + v₁)⁶ z̃³ ».
- p. 26, (5.25) : « ŷ²ẑ = 4x̂³ − g₂(w₀/w₁, u) w₁⁴(w₀ − aw₁)²(w₀ − bw₁)² x̂ẑ² − g₃(w₀/w₁, u) w₁⁶(w₀ − aw₁)³(w₀ − bw₁)³ ẑ³ », et, même page, pour une surface K3 : « ŷ²ẑ = 4x̂³ − g₂(t)(t − a)²(t − b)² x̂ẑ² − g₃(t)(t − a)³(t − b)³ ẑ³ ».
- p. 35, (6.10) : Lemme 6.12, familles de rang de Picard 18 (réseaux M, M̃, M′, M̃′), même forme avec argument t(1 + 1/(2u(u + 1))).

### Comment les invariants j entrent

Dans ce que j'ai lu, l'article **n'imprime pas** de forme normale d'Inose écrite avec les invariants j de deux courbes elliptiques. Ce qui est imprimé : la forme (6.5), où entre l'invariant J(t) **d'une** surface elliptique rationnelle (colonne J de la Table 5), et deux phrases :
- **L**, p. 35 : « The geometric origin of Equation (6.8) and (6.9) is the fact that an M_n-polarized K3 surface admits a Shioda-Inose structure relating it to a Kummer surface associated with the product of two isogenous elliptic curves; see [29]. »
- **L**, p. 36 (Remark 6.13) : « The two-parameter family of M-lattice polarized K3 surfaces X̃ admits a Shioda-Inose structure, relating it to Kummer surfaces X̂ associated with two non-isogenous elliptic curves [20]. […] the period domain is (PSL(2, Z) × PSL(2, Z)) ⋊ Z/2Z \ H × H, the moduli space of two elliptic curves ».
La relation explicite entre (a, b, d) et les deux invariants j (j² − σj + π = 0) est imprimée dans 1312.6434, p. 18 ; la quartique X(a, b, d) dans 1701.03279, p. 4. Voir (a) et (b).

### Tables de familles à un paramètre de surfaces K3 M_n-polarisées

- **Table 7, p. 33** (« K3 surfaces from extremal rational surfaces ») : quatre lignes, dérivées de X₁₄₁, X₄₃₁, X₃₂₁, X₂₁₁, avec ρ = 19 et Λ = M₄, M₃, M₂, M₁ ; colonne « disc Q » : 2³, 2·3, 2², 2.
- **L**, p. 33 : « Corollary 6.10. The twisted families with generalized functional invariant (1, 1, 1) of the families of elliptic curves in Lemma 6.1 are families of M_n-lattice polarized K3 surfaces over the rational modular curves H/Γ₀(n)⁺ for n = 1, 2, 3, 4. »
- **Table 8, p. 34** (« Triangle groups ») : n = 1, 2, 3, 4 ; μ = 1/6, 1/4, 1/3, 1/2 ; (2, 3, ∞), (2, 4, ∞), (2, 6, ∞), (2, ∞, ∞).
- **n = 5, 6, 8, 9**, **L**, p. 57 : « Corollary 10.7. The twisted families with generalized functional invariant (i, j, α) = (1, 1, 1) given by Equation (6.5), of the families in Corollary 10.6 are families over the rational modular curves H/Γ₀(n)⁺ of M_n-lattice polarized K3 surfaces with n = 5, 6, 8, 9. […] (10.9) ω = (2πi)² ₁F₀(1/2 | t) ⋆ Hℓ(a, q; 1, 1, 1, 1 | t) ». Les surfaces elliptiques de départ sont X₅₅₁₁ (Γ₁(5)), X₆₃₂₁ (Γ₀(6)), X₈₂₁₁ (Γ₀(8)), X₉₁₁₁ (Γ₀(9)) (p. 55) ; la Table 18 (p. 56) donne g₂, g₃ pour X₅₅₁₁ et X₆₃₂₁, la Table 19 (p. 57) les paramètres de Heun.

### n = 10 et Σ C(n,k)⁴

**L**, p. 57 : « Remark 10.8. […] If one considers non-rigid, smooth Calabi-Yau threefolds (non-isotrivially) fibered by K3 surfaces admitting a M_n-lattice polarization, then it wash shown in [33] that 1 ≤ n ≤ 11, n ≠ 10 and that all such n can be realized. Our twist construction provides explicit examples for such Calabi-Yau threefolds for n ∈ {1, 2, 3, 4, 5, 6, 8, 9}. » ([33] = 1701.03279 ; « wash » est dans la source.)

C'est la seule mention de n = 10 que j'ai trouvée, et c'est une exclusion. Aucune famille pour n = 10 (ni pour n = 7, 11). Recherche de `binom`, `Apéry`, `Apery`, `Zagier`, `sporadic`, `Γ0 (10)` sur toute la couche texte : aucune occurrence. La suite Σ C(n,k)⁴ n'apparaît pas dans ce que j'ai cherché.

---

## (e) 2002.00789v2, 1310.4131v2, et le compagnon 1910.10761v1

### 2002.00789v2 (Abdelaziz, Boukraa, Koutschan, Maillard)

Recherche sur toute la couche texte : `A005260`, `OEIS`, `binom`, `Franel`, `Cooper`, `Zagier`, `sporadic`, `level`, `Γ0`, `Atkin`, et les valeurs `18 x2`, `164 x3`, `1810`, `21252` : **aucune occurrence**. Les signes de somme du texte (éq. (7), (18), (32)–(34), (137), (158), (A.1), (A.3), (C.2)) sont des définitions générales, pas des sommes de binomiaux. L'article renvoie à son compagnon, **L**, p. 2 : « In another previous paper [16, 17], dedicated to Heun functions that are diagonals of simple rational functions, […] we have obtained many solutions of order-three telescopers having squares of Heun functions as solutions ». Non trouvé dans ce que j'ai lu : équation K3 ou paramétrisation modulaire pour Σ C(n,k)⁴.

### 1910.10761v1 (mêmes auteurs) — c'est ici que la diagonale est imprimée

**L**, p. 4 (image) : « • Example 1. The diagonal of the rational function (11) R(x, y, z, w) = 1/(1 − (wxy + wxz + wyz + xyz + wx + yz)) ».

**L**, p. 5 (image) : « reads: (12) Diag(R(x, y, z, w)) = 1 + 2x + 18x² + 164x³ + 1810x⁴ + ⋯
A creative telescoping program [6] gives the order-three linear differential operator annihilating the diagonal (12) of the previous rational function (11):
(13) L₃ = 2 + 60x − (1 − 40x − 444x²)·D_x − 3x·(1 − 18x − 128x²)·D_x² − x²·(1 + 4x)·(1 − 16x)·D_x³.
This order-three linear differential operator corresponds to the symmetric square of the order-two linear differential operator:
(14) L₂ = x²·(8θ + 5)·(8θ + 3) + x·(12θ² + 6θ + 1) − θ².
Thus the solution corresponding to the diagonal of (11) is given by the square of a Heun function:
(15) Heun(−1/4, 1/16, 3/8, 5/8, 1, 1/2, −4x)² = 1 + 2x + 18x² + 164x³ + 1810x⁴ + 21252x⁵ + 263844x⁶ + 3395016x⁷ + 44916498x⁸ + ⋯ »

**L**, p. 5 (image) : « (16) Heun(−1/4, 1/16, 3/8, 5/8, 1, 1/2, −4x) = A · ₂F₁([1/8, 3/8], [1], H), where A and the Hauptmodul H are algebraic functions expressed with square roots:
(17) H_± = −128x · (1 − 20x + 50x² + 400x³ − 224x⁴ − 512x⁵)/(1 − 88x − 112x² − 256x³)² ± 128x · (1 + 2x)(1 − 12x)(1 − 4x)·(1 + 4x)^{1/2}·(1 − 16x)^{1/2}/(1 − 88x − 112x² − 256x³)².
These Hauptmoduls (17) are also given by the genus-zero quadratic relation
(18) (256x³ + 112x² + 88x − 1)²·H_±² − 256·x·(512x⁵ + 224x⁴ − 400x³ − 50x² + 20x − 1)·H_± + 65536x⁶ = 0,
and have the series expansions:
(19) H_− = −256x − 39936x² − 5116416x³ − 595357696x⁴ − 65525931776x⁵ − 6954923846656x⁶ − 719583708750336x⁷ + ⋯, H_+ = −256x⁵ − 5120x⁶ − 89600x⁷ − 1433600x⁸ − 22201600x⁹ − 337755136x¹⁰ − 5094679040x¹¹ + ⋯
The relation between these two Hauptmoduls corresponds to a genus-zero q ↔ q⁵ modular equation (q denotes the nome of the order-two operator). »

**L**, p. 60–61 (couche texte, Appendix L.1) : « This order-three linear differential operator (L.8) is exactly the telescoper L₃ given by (13), pullbacked by x → −1/64/x. […] Example 1 was seen to correspond to a classical modular form with an integer series and a formal series with a logarithm at x = 0. The point at infinity x = ∞ is an elliptic point with no logarithm ».

Ce que cette source **ne** dit **pas**, dans ce que j'ai lu : elle ne nomme pas la suite (ni « Σ C(n,k)⁴ », ni A005260, ni Cooper), ne nomme pas de niveau 10 ni de groupe Γ₀(10), et ne présente pas le lieu d'annulation du dénominateur de (11) comme une surface K3.
**C** (script) : les neuf coefficients imprimés en (15) sont égaux à A005260(0..8), et l'opérateur (13) annule Σ A005260(n)xⁿ (coefficients 0 à 35 vérifiés).

### 1310.4131v2 (Delaygue)

**L**, p. 8 (image), table du §1.6, ligne 5 : « Σ_{k=0}^{n} C(n, k)⁴ | (n₁ + n₂)!⁴/(n₁!⁴n₂!⁴) | [14],[15] | (A005260) ». ([14], [15] = J. Franel, L'intermédiaire des mathématiciens, 1894 et 1895.)

**L**, p. 8 (image) : « All differential operators listed in the above table are of type I for all primes p, except the one associated with A₅(n) := Σ_{k=0}^{n} C(n, k)⁴ which reads
L₅ = θ³ − z2(2θ + 1)(3θ² + 3θ + 1) − z²4(θ + 1)(4θ + 5)(4θ + 3).
Hence L₅ is of type II for all primes p. By a result of Calkin [8, Proposition 3], for all primes p, we have A₅(p − 1) ≡ 0 mod p ».

Recherche de `modular`, `K3`, `Calabi`, `period`, `geometr`, `surface`, `Hauptmodul`, `level` sur toute la couche texte : seules occurrences, deux titres de la bibliographie (Beukers–Stienstra « … certain elliptic K3-surfaces » ; « hypergeometric mirror maps »). L'article imprime donc la suite et son opérateur différentiel, mais, dans ce que j'ai lu, **ni** surface ou famille K3, **ni** paramétrisation modulaire.
**C** (script) : L₅ annule Σ A005260(n)zⁿ (coefficients 2 à 39 vérifiés).

---

## (f) Bonus — paramétrisation modulaire de Σ C(n,k)⁴

### Cooper, arXiv:2302.00757v2 (épinglé) — imprime la paramétrisation de niveau 10

**L**, p. 15 (image) : « To give another example in explicit detail, here is the result for level 10. Theorem 4.2. Let w, X and Z be defined by
w = η₂⁴η₁₀⁴/(η₁⁴η₅⁴), 1/X = 1/w + 8 + 16w and Z = η₁η₂η₅η₁₀/X^{3/4}.
Then: (a) The differentiation formula q dX/dq = Z X B holds, where B = √((1 + 4X)(1 − 16X)). (b) The differential equation D²Z − (1/(2Z))(DZ)² = HZ holds, where D = B X d/dX and H = 2X(1 + 15X), and B is as above. (c) The coefficients T(n) in the expansion Z = Σ_{n=0}^{∞} T(n)Xⁿ satisfy the three-term recurrence relation
(n + 1)³T(n + 1) = 2(2n + 1)(3n² + 3n + 1)T(n) + 4n(16n² − 1)T(n − 1)
and initial condition T(0) = 1, the single initial condition being sufficient to start the recurrence. Hence, in a neighbourhood of q = 0, the following power series expansion holds: Z = Σ_{n=0}^{∞} {Σ_{j=0}^{n} C(n, j)⁴} Xⁿ.
Proof. Parts (a) and (c) follow from Theorems 10.15, 10.17, 10.19 and 10.24 in [16]. Part (b) follows from Theorem 10.20 in [16] by change of variable. A different proof of (c) has been given in [10]. » ([16] = Cooper, *Ramanujan's Theta Functions*, Springer 2017 ; [10] = Chan–Tanigawa–Yang–Zudilin, Adv. Math. 228 (2011).)

**L**, p. 18 (image), Table 3 (« Data for Z = Σ T(n)Xⁿ », avec η_N = q^{N/24} ∏_{j≥1}(1 − q^{jN})), ligne « 10 » : w = η₂⁴η₁₀⁴/(η₁⁴η₅⁴) ; X = w/(1 + 4w)² ; Z = η₁η₂η₅η₁₀/X^{3/4} ; T(n) = Σ_j C(n, j)⁴.

**Quel groupe ?** Dans les pages lues (15–18, et extraits des pp. 20, 22, 26), Cooper **ne nomme pas** le groupe dont X serait un Hauptmodul. Recherche de `Γ0`, `Gamma`, `Atkin`, `Fricke`, `Hauptmodul`, `involution` sur toute la couche texte : une seule occurrence pertinente, p. 26 (« a fixed Hauptmodul for Γ₀(14) + m », couche texte), qui concerne le niveau 14. La question « Γ₀(10)+ avec toutes les involutions d'Atkin–Lehner, ou Fricke seule » n'est donc **pas** tranchée par un énoncé imprimé que j'aie lu dans cette source.

### Gorodetsky, arXiv:2102.11839v2 (épinglé) — imprime un polynôme de Laurent pour s₁₀

**L**, p. 3 (image pour la table) : « Cooper found 3 additional sporadic solutions, named s₇, s₁₀ and s₁₈. He established their modular parametrization (the subscript is related to the level of the corresponding modular form). Formulas for the terms of s₇, s₁₀ and s₁₈ were obtained by Zudilin » ; ligne de table : « (a, b, c, d) = (6, 2, −64, 4) | s₁₀ | u_n = Σ_{k=0}^{n} C(n, k)⁴ | Yang-Zudilin numbers ». L'équation associée, même page (couche texte) : « (1.7) (θ³ − z(2θ + 1)(aθ² + aθ + b) + z²(c(θ + 1)³ + d(θ + 1)))y = 0 ».

**L**, p. 3 : « We say that a sequence {u_n}_{n≥1} is the constant term sequence of a Laurent polynomial Λ ∈ C[x₁^{±1}, x₂^{±1}, …, x_d^{±1}] if u_n is the constant term of Λⁿ for every n ≥ 1. »

**L**, p. 10 (image) : « Proposition 3.3. The constant term series of the Laurent polynomials in the second column are g.f.s of the sequences in the first column: […] s₁₀ | (xyz)^{−1}(x + 1)(y + 1)(z + 1)(xyz + 1) ».

**L**, p. 9 (couche texte) : « The diagonal of ((1 − x₁)(1 − x₂)(1 − x₃)(1 − x₄) − x₁x₂x₃x₄)^{−1} is the g.f. for s₁₀, see Straub [51, Ex. 3.6]. Coserea [49] also provides the rational function (1 − (x₂x₃x₄ + x₁x₃x₄ + x₁x₂x₄ + x₁x₂x₃ + x₁x₄ + x₂x₃))^{−1}. » ([51] = Straub, Algebra Number Theory 8 (2014) ; [49] = OEIS.)

Cette source ne parle pas de surface K3 à propos de ce polynôme, dans ce que j'ai lu.
**C** : la fonction rationnelle attribuée à Coserea est, à renommage des variables près, la fonction (11) de 1910.10761.

### Consultés, non épinglés

- Cooper–Wan–Zudilin, 1512.04608v2. **L**, p. 2 : « 2. Conjectures (5.1)–(5.8): Level 10 […] We will prove three lemmas and use them to convert the series (2.1) to an equivalent series that can be parameterized by level 10 modular forms. Lemma 2.1. The following identity holds: Σ_{k=0}^{n} C(n, k)⁴ = Σ_{k=0}^{n} C(2k, k) C(2n − 2k, n − k) C(n + k, n − k) C(n − k, k). » (formule lue sur la couche texte seulement). **L**, p. 4 : « Theorem 2.4. The identities (5.1)–(5.8) in Sun's Conjecture 5 in [19] are equivalent to the eight series for 1/π in Theorem 5.3 of [8]. » ([8] = S. Cooper, « Level 10 analogues of Ramanujan's series for 1/π », J. Ramanujan Math. Soc. 27 (2012) 59–76.) Le Hauptmodul et le groupe n'y sont pas imprimés.
- Malik–Straub, 1508.00297v1. **L**, p. 5 : « Remarkably, these sequences are again connected to modular forms [Coo12] (the subscript refers to the level) […] the binomial expressions for s₇ and s₁₈ were found subsequently by Zudilin (sequence s₁₀ was well-known before). »
- Beukers–Tsai–Ye, 2408.16616v2. **L**, p. 4 : « This contains the cases of level 7, 10, 18 in Table 3 of [9]. For the reader's convenience, in [9, Table 3] one can find all related modular forms and functions. » ([9] = Cooper, 2302.00757.)

### Non obtenus (pas sur arXiv d'après une recherche par titre dans l'API arXiv)

- S. Cooper, « Sporadic sequences, modular forms and new series for 1/π », Ramanujan J. 29 (2012) 163–183 — la source où, d'après Gorodetsky p. 3, la suite est nommée s₁₀.
- S. Cooper, « Level 10 analogues of Ramanujan's series for 1/π », J. Ramanujan Math. Soc. 27 (2012) 59–76.
- H. H. Chan, Y. Tanigawa, Y. Yang, W. Zudilin, « New analogues of Clausen's identities arising from the theory of modular forms », Adv. Math. 228 (2011) 1294–1314.
- S. Cooper, *Ramanujan's Theta Functions*, Springer 2017 (Théorèmes 10.15–10.24, cités comme preuve du Théorème 4.2).
- Les listes de Zagier, Chan–Zudilin, Verrill : non cherchées (hors du quart d'heure).

### Encadré — contrôle numérique croisé (niveau C, pas une preuve)

Script `scripts/check_series.py`, arithmétique exacte, séries en q tronquées à O(q⁴⁰). Il ne lit aucun fichier téléchargé.

1. Avec w, X de Cooper (Théorème 4.2) : (Σ_n A005260(n) Xⁿ)⁴ · X³ = (η₁η₂η₅η₁₀)⁴ jusqu'à O(q⁴⁰). X = q − 4q² − 6q³ + 56q⁴ − 45q⁵ − … ; Z = 1 + 2q + 10q² + 8q³ + 26q⁴ + 2q⁵ + 40q⁶ + …
2. Avec J₁₀⁺ de 2408.02994 (C.68) : q·J₁₀⁺ = 1 + 5q + 21q² + 62q³ + 162q⁴ + 378q⁵ + … (conforme à l'imprimé) ; Σ_d c₁₀(d)(J₁₀⁺)^{−d} = 1 + 2q + 10q² + 8q³ + 26q⁴ + 2q⁵ + 40q⁶ + … (conforme à (C.69)).
3. Les deux séries sont égales jusqu'à O(q⁴⁰) : f₁₀ (2408.02994) = Z (Cooper).
4. Les deux variables sont liées par **X = y + y², avec y = 1/J₁₀⁺**, jusqu'à O(q⁴⁰). C'est l'identité formelle derrière c₁₀(d) = Σ_j C(j, d − j)·A005260(j) (vérifiée pour d ≤ 30).

Lecture (C) : la même série en q est développée avec les coefficients A005260 dans la variable X de Cooper, et avec les coefficients c₁₀(d) de (A.8) dans la variable 1/J₁₀⁺ de 2408.02994 ; X est une fonction de degré 2 de J₁₀⁺, que 2408.02994 présente comme Hauptmodul de Γ₀(10)⁺ (extension par Fricke). Aucune des sources lues n'imprime cette relation, ni le groupe pour lequel X serait un Hauptmodul. Ce contrôle ne dit rien sur une équation de surface.

---

## (g) Réponse directe

**Question : une équation explicite d'une famille de surfaces K3 pour m = 10, ou pour Σ C(n,k)⁴, est-elle imprimée dans l'une de ces sources ?**

**Pour m = 10 (famille modulaire de surfaces K3 M₁₀-polarisées) : non, dans ce que j'ai lu.**
- 1701.03279, Table 3.1 (p. 17) : n ∈ {2, 3, 4, 5, 6, 7, 8, 9, 11} seulement. Le cas n = 10 n'a qu'une définition abstraite (p. 5 : « a maximal crepant resolution of the pull-back of the family X(a, b, d) by the map M_{M_n} → WP(2, 3, 6) »), sans la courbe, avec l'aveu « in general this is difficult to do ».
- 2408.02994, Table 6 (p. 16) : mêmes neuf valeurs. Pour m = 10 l'article imprime seulement les coefficients (A.8) (p. 48) et le §C.9 (p. 60) : Hauptmoduln J₁₀, J₁₀⁺ et « the fundamental period for M₁₀-polarized K3 surfaces ». Ni équation, ni opérateur de Picard–Fuchs.
- 1312.6434 : n = 1,…,4 seulement. 1503.07500 : n ∈ {1, 2, 3, 4, 5, 6, 8, 9} ; n = 10 n'apparaît que comme exclu (Remark 10.8, p. 57).

**Pour Σ C(n,k)⁴ : aucune source lue n'imprime une équation présentée comme famille de surfaces K3.** Trois objets algébriques explicites sont imprimés, sans le mot K3 :
- Gorodetsky 2102.11839, Prop. 3.3, p. 10 : polynôme de Laurent « (xyz)^{−1}(x + 1)(y + 1)(z + 1)(xyz + 1) », dont la suite des termes constants est s₁₀.
- Gorodetsky, p. 9 : deux fonctions rationnelles en quatre variables dont la diagonale est la série génératrice de s₁₀.
- 1910.10761, éq. (11), p. 4 : « R(x, y, z, w) = 1/(1 − (wxy + wxz + wyz + xyz + wx + yz)) », de diagonale 1 + 2x + 18x² + 164x³ + … ; la suite n'y est pas nommée.

**C** : que les surfaces de niveau du polynôme de Laurent de Gorodetsky forment une famille de surfaces K3, et avec quelle polarisation, n'est imprimé dans aucune des sources lues ; non vérifié ici.

**Paramétrisation modulaire : oui**, Cooper 2302.00757, Théorème 4.2 (p. 15) et Table 3 (p. 18) : w = η₂⁴η₁₀⁴/(η₁⁴η₅⁴), X = w/(1 + 4w)², Z = η₁η₂η₅η₁₀/X^{3/4} = Σ_n {Σ_j C(n, j)⁴} Xⁿ. Le groupe n'est pas nommé dans les pages lues. 2408.02994 imprime une autre variable, J₁₀⁺, dite Hauptmodul de Γ₀(10)⁺, dans laquelle les coefficients sont c₁₀(d) et non A005260.

**Opérateur différentiel / récurrence : oui**, Delaygue p. 8 (L₅), Cooper p. 15 (récurrence à trois termes), 1910.10761 p. 5 (L₃, L₂), Gorodetsky p. 3 ((1.7) avec (6, 2, −64, 4)).

---

## (h) Non lu / non obtenu / non vérifié

**Non lu en entier.** Aucun des PDF n'a été lu page à page. Pages lues :
- 1701.03279 : pp. 1–5, 9–19, 32–33 (couche texte) ; pp. 4, 17 (images). Non lues : pp. 6–8, 20–31 (Section 3.2 et suivantes, Section 4), sauf recherche par mots-clés.
- 1312.6434 : pp. 2–3, 17–18, 23, 25, 29–35 (couche texte) ; pp. 18 (haut), 30 (images). Les équations (5.2), (5.3), (5.5) et leurs compactifications sont lues sur la couche texte seulement.
- 1503.07500 : pp. 3, 24–26, 30–36, 55–58 (couche texte) ; pp. 31, 32, 57 (images). Les équations (5.19), (5.25), (6.10) sont lues sur la couche texte seulement ; les Tables 11–18 ne sont pas recopiées.
- 2002.00789 : pp. 1–3, 17–19 (couche texte) ; recherche par mots-clés et par valeurs numériques sur le reste. Aucune page relue sur image.
- 1310.4131 : pp. 1, 7–9, 24–25 (couche texte) ; pp. 7–8 (images).
- 1910.10761 : pp. 3–6, 60–61 (couche texte) ; pp. 4 (bas), 5 (images).
- 2302.00757 : pp. 15–18, 20, 22, 26 (couche texte, les trois dernières par extraits) ; pp. 15, 18 (images). La Table 4 (p. 20 ; données B², H ; ligne niveau 10 : « (1 + 4X)(1 − 16X) | 2X(1 + 15X) | [10], [13], [16] », couche texte) n'a pas été relue sur image.
- 2102.11839 : pp. 2–3, 8–11 (couche texte) ; pp. 3 (bas), 10 (haut) (images).
- 2408.02994 : pp. 1, 4, 8, 11–13, 15–18, 25, 46–48, 52–54, 60, 63–64 (couche texte) ; pp. 16, 25, 48, 60 (images) ; recherche de « 10 » sur toute la couche texte.

**Non obtenu.** Les quatre références de la liste (f) ; [DHK+16] (« Manuscript in preparation » d'après 1701.03279) ; [Prz13] et [Gol07] (sources des familles de la Table 3.1) ; [CD07] Clingher–Doran ; Dolgachev [Dol96] ; Kooistra–Thompson (réf. [17] de 2408.02994) ; Straub 2014 et les entrées OEIS citées par Gorodetsky.

**Non vérifié.**
- L'identification « class 10E » / « class 10D » des séries de McKay–Thompson dans 2408.02994 (C.66), (C.68) : recopiée, non confrontée à Conway–Norton.
- Les signes de (C.64) et (C.69) de 2408.02994 diffèrent sur le terme en E₂^{(5)}(2τ) (« − 2E₂^{(5)}(2τ) » dans E₂^{(10,+)}, « + 2E₂^{(5)}(2τ) » dans (C.69)) ; les deux sont recopiés tels qu'imprimés. Je n'ai pas calculé ces séries d'Eisenstein. Seul le développement en q de (C.69) a été contrôlé numériquement, via Σ c₁₀(d)(J₁₀⁺)^{−d}.
- Que les familles de 1701.03279 pour n = 5,…,8 et celles de 2408.02994 pour m = 5,…,8 (dites « alternatives ») aient les mêmes périodes : non vérifié.
- Le groupe modulaire attaché à la variable X de Cooper : non imprimé dans ce que j'ai lu, non déterminé ici.
- Toute propriété géométrique (K3, réseau de polarisation, fibres) des hypersurfaces définies par le polynôme de Laurent de Gorodetsky ou par le dénominateur de 1910.10761 (11) : non vérifiée, et non énoncée ici.
- Les contrôles de `check_series.py` sont numériques (ordre fini) ; ce ne sont pas des preuves.
- Dans Cooper p. 22, la phrase « for (a, b, c, d) = (6, 2, 64, −4), (13, 4, 27, −3) and (14, 6, −192, 12), respectively », placée après « levels 7, 10 and 18 », n'a pas le même ordre ni les mêmes signes que la table de Gorodetsky p. 3 ((6, 2, −64, 4) pour s₁₀) ; les conventions de signe des deux récurrences diffèrent. Non réconcilié au-delà du contrôle de la récurrence du Théorème 4.2(c).

---

## (i) Points inexacts ou à préciser dans le brief

1. **« (A.8) » et A005260.** La transcription de (A.8) donnée par le brief est exacte, mais (A.8) n'est pas la suite A005260 : c₁₀(d) = 1, 2, 20, 200, 2320, … alors que A005260 = 1, 2, 18, 164, 1810, … Le lien est c₁₀(d) = Σ_j C(j, d − j)·A005260(j) (C, par lecture de la formule et contrôle numérique). La « période fondamentale des surfaces K3 M₁₀-polarisées » de 2408.02994 a donc pour coefficients c₁₀(d) dans la variable 1/J₁₀⁺, pas Σ C(n,k)⁴.
2. **« (4.25) = la famille M₅ ».** (4.25) est la surface K3 polarisée de degré 10 dans Gr(2, 5) ; la surface M₅-polarisée est son miroir. Voir (c).
3. **2002.00789.** Auteurs conformes, mais ce n'est pas l'article sur les fonctions de Heun ; celui-ci est 1910.10761. La suite n'est imprimée que dans 1910.10761, et sans être nommée.
4. **Réf. [16] de 2408.02994.** Exact, mais le même article figure aussi en réf. [18] (doublon dans la bibliographie) ; le texte du §3 cite [18], la légende de la Table 6 cite [16].
5. **« the passage in §3 that explains WHY m = 10 is excluded ».** Il n'y a pas de passage qui l'explique en toutes lettres. Le §3 renvoie à la classification de [18] et écrit « The only possible values for m are (3.1) ». La raison (rigidité pour n = 10) est imprimée dans 1701.03279, Théorèmes 2.12–2.13, pas dans 2408.02994.
6. **« Table 3.1 … n or m ».** La table de 1701.03279 est indexée par n ; celle de 2408.02994 (Table 6) par m.
7. **« Appendix A » de 2408.02994.** Son titre annonce « m = 5, …, 9 » ; les items m = 10 et m = 11 y figurent quand même (p. 48).
8. **Groupe de niveau 10.** Le brief oppose « Γ₀(10)+ avec toutes les involutions d'Atkin–Lehner » et « Fricke seule ». Ce qui est imprimé : 2408.02994 définit Γ₀(m)⁺ comme l'extension par Fricke et donne J₁₀⁺ pour ce groupe ; Cooper ne nomme pas de groupe pour X. Le contrôle numérique X = y + y², y = 1/J₁₀⁺ (C) montre que les deux variables ne sont pas la même fonction.
9. **Expression « expected generic transcendental lattice U ⊕ ⟨20⟩ ».** Les sources lues impriment M_n^⊥ = H ⊕ ⟨2n⟩ pour n général (1701.03279, p. 3) ; le cas n = 10 n'y est pas écrit en toutes lettres, et aucune source lue ne rattache explicitement ce réseau à la suite Σ C(n,k)⁴ autrement que par (A.8)/(C.69).

---

Scripts (dans `~/.claude/jobs/31f1e8de/tmp/s10pin/scripts/`) : `absmeta.py` (métadonnées des pages abs), `add_manifest_rows.py` (lignes du MANIFEST, sha256 calculé), `check_series.py` (contrôles numériques), `fill_sha.py` (sha256 de ce document). Images de pages : `tmp/s10pin/img/`. Téléchargements : `https://arxiv.org/pdf/<id>` et `https://arxiv.org/abs/<id>`, plus l'API `export.arxiv.org` pour des recherches par titre, avec un User-Agent générique ; aucune information personnelle ou de projet envoyée.

`Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: none (sha256 et contrôles numériques par script ; formules relues sur images de pages là où c'est indiqué ; aucune relecture indépendante) | Reviewed-by: T0 N`
