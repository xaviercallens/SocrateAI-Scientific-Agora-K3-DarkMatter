# Audit — la surface K3 associée à cooper_s10 (verrou 3)

*Stream 2, 2026-12-08. Document généré par `scripts/render_cooper_s10_k3_audit.py` à partir de `S10_DPS_BRIDGE.json`, `S10_NEWTON_POLYTOPE.json`, `INOSE_MODEL_M10.json`, `INOSE_MODEL_M10_FIBRE_TYPES.json`, `S10_LAURENT_JUNCTION.json` et `S10_LAURENT_WEIERSTRASS.json` : aucun nombre n'est saisi à la main.*

**Objet.** Le mémo du 8 décembre demande s'il existe une équation explicite de famille de surfaces K3 pour cooper_s10 (suite A005260, s₁₀(n) = Σ_k C(n,k)⁴), de réseau transcendant attendu U ⊕ ⟨20⟩, par trois étapes séparées : épinglage, voie 1 (polynôme de Laurent), voie 2 (Weierstrass de Shioda–Inose), avec contrôles.

**Règle d'engagement, tenue.** Ce document ne dit rien de la physique, rien du sélecteur, rien de X₃ ni de X₄. Il porte sur un objet géométrique et sur son lien arithmétique avec cooper_s10. Les types de fibres de Kodaira ne sont écrits que pour le modèle W_x (§5.5), par décision T0 D46' du 2026-12-08, et pour la fibration exhibée sur le membre du pinceau (§6.5), par l'extension que T0 en a donnée le même jour ; partout ailleurs, seuls des **ordres** de racines du discriminant sont donnés (ledger, points 3 et 10).

**Niveaux.** L = imprimé dans une source épinglée, avec page. B = calculé ici en arithmétique exacte, avec contrôles négatifs ; les identités entre séries en q sont des `PASS(N)` à ordre fini. C = lecture, non établie. Rien n'est promu en Tier A : aucune preuve noyau Lean n'a été produite dans ce module.

## 1. Résultat en sept points

1. **Aucune équation de famille K3 pour m = 10 n'est imprimée** dans les neuf sources lues (L, §2). Le verrou 3 n'est donc pas levé par la littérature épinglée.
2. **cooper_s10 et la période f₁₀ de Doran–Pioline–Schimannek sont la même série en q**, mais dans deux coordonnées : z = u(1 + u) avec u = 1/J₁₀⁺ (B, `PASS(80)`). La droite de cooper_s10 est un **quotient de degré 2** de la droite de J₁₀⁺. C'est le sens inverse de celui que le mémo envisageait (« relèvement d'indice 2 »).
3. **Voie 1.** Le polytope de Newton est réflexif (14 sommets, 15 points entiers ; indice **2355** dans la base de SageMath des 4319 polytopes réflexifs de dimension 3 (liste de Kreuzer–Skarke en forme normale PALP ; SageMath version 9.5, Release Date: 2022-01-30)). Le terme constant de Pⁿ vaut s₁₀(n) jusqu'à n = 20. La récurrence est démontrée pour tout n par un certificat de télescopage créatif vérifié comme identité polynomiale (sympy, pas le noyau Lean).
4. **Le test décisif de la voie 1 est tranché au niveau du réseau (§6).** Tiré en arrière sur la droite de J₁₀⁺, le pinceau porte 39 classes de courbes explicites dont le réseau est U ⊕ E8(−1)² ⊕ ⟨−20⟩, de rang 19 (B, exact, aux sondes h = 3, 5/2, -5). Sur la droite de cooper_s10 elle-même, deux des courbes nécessaires sont échangées.
5. **Voie 2.** Un modèle de Weierstrass explicite, à coefficients dans ℤ[x], est écrit sur la droite x = J₁₀⁺ (B, `PASS(90)` pour ses invariants). Ses ordres de fibres, ses points spéciaux et leur image sur la droite de cooper_s10 sont calculés exactement. La période de cooper_s10 lui est reliée par une identité exacte entre formes modulaires ; le passage du modèle à sa période n'est pas établi ici.
6. **Contrôles.** Le contrôle positif de niveau 7 reproduit le modèle M₇ déjà certifié, coefficient par coefficient. Les contrôles négatifs (suite M₅, mauvais niveau, mauvaise substitution, certificat altéré) échouent comme prévu (§7).
7. **Raccord avec W_x (§6).** Une fibration à deux fibres d'ordre 10 et une section est exhibée sur le pinceau, en courbes explicites, avec son paramètre elliptique. Ses deux invariants de forme normale sont **égaux à ceux de W_x en x = −h/(h+1), comme identité dans ℚ(h)** (membre générique, §6.5), et aussi, par un second calcul, aux 4 valeurs de h essayées (`S10_LAURENT_WEIERSTRASS_GENERIC_MEMBER_EXACT+PROBES_PASS(4)`). Le membre générique du pinceau et W_x sont donc isomorphes sur une clôture algébrique. Réserves : l'énoncé vaut au point générique, pas en chaque h ; les parties symboliques ne sont calculées que par SageMath ; producteur = vérificateur. Les traces de Frobenius s'accordent par ailleurs sur 698 couples (p, h) (§6.4).

## 2. Épinglage (Tier L)

Les PDF sont dans le dépôt LeanMaster, `papers/foundations/`, avec leur sha256 dans `MANIFEST.md` (PR LeanMaster #23). Extraits complets, avec pages : rapport de lecture joint à cette PR (`briefs/STREAM2_COOPER_S10_PINNING_EXTRACTS_2026_12_08.md`).

| Source | Ce qui y est imprimé | Page |
|---|---|---|
| arXiv:2408.02994v1 (DPS) | (A.8) : c₁₀(d) = Σ_j Σ_ℓ C(j,ℓ)⁴ C(j, 2j−d), termes {1, 2, 20, 200, 2320, 28984, 381128, …} | 48 |
| idem | (C.68) : J₁₀⁺, Hauptmodul de Γ₀(10)⁺ (extension par Fricke seule) ; (C.69) : f₁₀ | 60 |
| idem | Table 6 : m ∈ {2, 3, 4, 5, 6, 7, 8, 9, 11} ; m = 10 absent | 16 |
| arXiv:1701.03279v3 (DHNT) | Table 3.1 : familles pour n ∈ {2,…,9, 11} ; n = 10 absent | 17 |
| idem | Thm 2.12–2.13, Cor. 2.14 : pour n = 10 une telle fibration donne un Calabi–Yau rigide ; les familles ne sont construites que pour les n non rigides | 14–15 |
| idem | X_n défini pour tout n ≥ 2 comme tiré en arrière de la quartique de Clingher–Doran, « but in general this is difficult to do » | 5 |
| arXiv:1312.6434v1 (DHNT) | familles explicites pour n ≤ 4 | 30–35 |
| arXiv:1503.07500v4 (Doran–Malmendier) | Remarque 10.8 : « 1 ≤ n ≤ 11, n ≠ 10 » | 57 |
| arXiv:2102.11839v2 (Gorodetsky) | Prop. 3.3 : s₁₀ est la suite des termes constants de (xyz)⁻¹(x+1)(y+1)(z+1)(xyz+1) ; le mot K3 n'y figure pas | 10 |
| arXiv:2302.00757v2 (Cooper) | Thm 4.2 : w, 1/X = 1/w + 8 + 16w, Z = η₁η₂η₅η₁₀/X^(3/4) = Σ s₁₀(n)Xⁿ ; aucun groupe n'est nommé | 15 |
| arXiv:1910.10761v1, 2002.00789v2, 1310.4131v2 | diagonale, opérateur ; pas d'équation de surface | — |

**Écarts avec le mémo, constatés à la lecture.**

- (A.8) n'est pas A005260. c₁₀ = 1, 2, 20, 200, 2320, 28984, … ; s₁₀ = 1, 2, 18, 164, 1810, 21252, … Les deux suites coïncident sur 2 des 12 premiers termes. Le lien exact est c₁₀(d) = Σ_j C(j, 2j−d)·s₁₀(j).
- La coordonnée de cooper_s10 n'est pas 1/J₁₀⁺ : c'est u(1 + u) avec u = 1/J₁₀⁺.
- (4.25) de DPS est la K3 de degré 10 dans Gr(2,5) ; la famille M₅ en est le miroir.
- arXiv:2002.00789 n'est pas l'article « Heun » ; celui-ci est arXiv:1910.10761. Les deux sont épinglés.
- La combinaison nommée E₂^(10,+) en (C.64) et celle écrite dans (C.69) diffèrent par un signe, tels qu'imprimés. La série f₁₀ est égale à celle de (C.69) ; elle n'est pas égale à −1/12 de celle de (C.64). Constat, non résolu.

**Non obtenus** (pas sur arXiv) : Cooper, *Sporadic sequences…* (Ramanujan J. 2012) ; Cooper, *Level 10 analogues…* (2012) ; Chan–Tanigawa–Yang–Zudilin (Adv. Math. 2011) ; Cooper, *Ramanujan's Theta Functions* (les théorèmes cités comme preuve du Thm 4.2). Aucun PDF n'a été lu page par page en entier.

## 3. Pont arithmétique cooper_s10 ↔ DPS (Tier B)

`checkers/check_s10_dps_bridge.py` → `S10_DPS_BRIDGE.json`, verdict `S10_DPS_BRIDGE_PASS(80)`.

| Jambe | Énoncé | Portée |
|---|---|---|
| B1 | CT(Pⁿ) = Σ_k C(n,k)⁴, P = (1+x)(1+y)(1+z)(1+1/(xyz)) | `PASS(20)` |
| B2 | la récurrence de `refs/recurrences_v1.json` est celle du gabarit de Cooper (a,b,c,d) = (6, 2, -64, 4), et elle est démontrée pour la forme close par un certificat de Zeilberger vérifié | tout n ≥ 0, modulo l'arithmétique polynomiale de sympy |
| B3 | (A.8) reproduit les termes imprimés ; Σ c₁₀(d)wᵈ = F(w(1+w)) | `PASS(80)` |
| B4 | les quotients d'êta de (C.66), (C.68) reproduisent les coefficients imprimés ; relation imprimée entre J₁₀⁺ et J₁₀ | `PASS(80)` |
| B5 | z(q) de cooper_s10 = u(1+u), u = 1/J₁₀⁺ | `PASS(80)` |
| B6 | f₁₀ = Σ c₁₀(d)uᵈ = Σ s₁₀(n)zⁿ = combinaison d'Eisenstein de (C.69) | `PASS(80)` |
| B7 | le polynôme de Gorodetsky est celui de B1 ; la récurrence et w, X de Cooper sont ceux des refs et du certificat ; Z⁴X³ = (η₁η₂η₅η₁₀)⁴ | `PASS(80)` |

L'application u ↦ z = u(1+u) est de degré 2. Son involution est u ↦ −1 − u, soit x ↦ −x/(x+1) pour x = J₁₀⁺. Ses points de branchement sont z = −1/4 (x = −2) et z = ∞ (x = 0).

Ceci s'accorde avec deux certificats déjà présents : `HAUPTMODUL_S10_GAMMA010STAR.json` (z est un Hauptmodul de Γ₀(10)\*, le groupe avec **toutes** les involutions d'Atkin–Lehner, Tier B) et `ATKIN_LEHNER_DISC_FORM.json` (la monodromie de cooper_s10 agit non trivialement sur le groupe discriminant modulo ±1). J₁₀⁺ est un Hauptmodul du groupe plus petit Γ₀(10)⁺.

## 4. Voie 1 — le polynôme de Laurent

### 4.1 Polytope (Tier B)

`checkers/check_s10_newton_polytope.py` → `S10_NEWTON_POLYTOPE.json`. Δ = enveloppe convexe des 15 exposants de P : vecteur f (14, 24, 12), 15 points entiers dont 1 intérieur (l'origine), 0 point intérieur aux facettes. Réflexif par la définition (origine intérieure, toutes les facettes à distance entière 1). Polaire : vecteur f (12, 24, 14), 13 points entiers ; le polaire du polaire redonne Δ. Identification : indice **2355** dans la base de SageMath des 4319 polytopes réflexifs de dimension 3 (liste de Kreuzer–Skarke en forme normale PALP ; SageMath version 9.5, Release Date: 2022-01-30). Ce numéro est celui de la base de Sage ; il n'est pas affirmé que ce soit le numéro d'une autre table.

### 4.2 Opérateur de Picard–Fuchs (Tier B)

La période du pinceau 1 − tP = 0 est Σ CT(Pⁿ)tⁿ. Par B1 et B2 ses coefficients sont s₁₀(n) et vérifient la récurrence de `refs/recurrences_v1.json`, c'est-à-dire l'opérateur de cooper_s10. Le changement de variable vers (C.69) est t = w(1+w) (B3, B5), et non t = z(1+z) lu dans l'autre sens.

### 4.3 Le test décisif, et la règle d'arrêt

**Ce qui est acquis avant ce module.** `C2_cooper_s10_v5.json` : le réseau invariant par la monodromie de l'opérateur est U ⊕ ⟨20⟩ (Tier B ; l'identification avec T repose sur Dolgachev/Doran, ledger point 11).

**Ce que ce module ajoute par le polytope.** Le pinceau a bien cet opérateur (B1, B2). Le polytope ne donne ni le rang de Picard ni T : le pinceau est une droite dans un système linéaire à 11 paramètres (15 coefficients moins le tore et l'échelle).

**Règle d'arrêt du mémo.** Δ est réflexif et le réseau de monodromie certifié n'est pas différent de U ⊕ ⟨20⟩ : la règle d'arrêt ne se déclenche pas. La voie 2 a été faite quand même, parce que la question de la polarisation reste ouverte.

**Lecture (Tier C, non établie ici).** D'après Dolgachev 1996 (épinglé) cité par DHNT, l'espace de modules des K3 M_n-polarisées est Γ₀(n)⁺\H. La droite de cooper_s10 est le quotient de cette courbe par l'involution d'Atkin–Lehner restante. Une famille au-dessus de la droite z ne pourrait donc porter une M₁₀-polarisation qu'après changement de base vers la droite x. La question du mémo « X_t est-elle M₁₀-polarisée ou un relèvement d'indice 2 ? » se reformulerait ainsi : il ne s'agirait pas d'un sous-réseau d'indice 2, mais d'un revêtement double de la **base**. Ce qui le testerait : calculer NS d'un membre du pinceau, ou exhiber sur le pinceau tiré en arrière une fibration elliptique à deux fibres d'ordre 10 et la comparer au modèle du §5. **C'est ce que fait le §6**, sur décision T0 du 2026-12-08 : le revêtement double de la base y est calculé, et il est celui de la droite de J₁₀⁺.

## 5. Voie 2 — modèle de Weierstrass de Shioda–Inose sur la droite de J₁₀⁺

`checkers/check_inose_model_M10.py` → `INOSE_MODEL_M10.json`, verdict `INOSE_MODEL_M10_PASS(90)`. Source de la forme normale : Shioda, MPIM 2007-137, (1.2)–(1.4) (épinglé dans `docs/literature`).

### 5.1 Invariants (Tier B)

Avec x = J₁₀⁺, J normalisé par J(i) = 1, σ = J(τ) + J(10τ), π = J(τ)J(10τ) :

- π = N(x)³ / (12⁶ (x+1)⁷), N = `x**6 + 232*x**5 + 1400*x**4 + 2720*x**3 + 2320*x**2 + 912*x + 144` ;
- σ = `((x**5 - 15*x**4 + 81*x**2 + 88*x + 24)*(x**10 - 30*x**9 + 225*x**8 + 159*x**7 - 2953*x**6 - 7488*x**5 - 6519*x**4 - 864*x**3 + 1936*x**2 + 1056*x + 144)/1728) / (x + 1)^5` ;
- π − σ + 1 = M(x)² / (12⁶ (x+1)⁷), M = `x*(x**2 + 2*x + 2)*(x**2 + 20*x + 20)*(x**4 - 538*x**3 - 1366*x**2 - 1152*x - 324)` ;
- numérateur de D = σ² − 4π : `x**2*(x**2 - 16*x - 16)*(x**2 - 12*x - 12)**2*(x**2 - 4*x - 4)**2*(x**2 - x - 1)**2*(x**3 - 7*x**2 - 16*x - 9)**2*(x**4 - 13*x**3 - 43*x**2 - 39*x - 9)**2`.

Ces fractions sont résolues sur les premiers ordres puis vérifiées sur tous les ordres restants jusqu'à q^90 (71 ordres hors ajustement pour π, 74 pour σ). Les degrés et les exposants de (x+1) viennent des largeurs des pointes de Γ₀(10). Contrôle numérique à 30 chiffres en quatre points τ, dont un générique : écart relatif maximal 1.0e-26.

Le seul facteur de multiplicité impaire de D est `x**2 - 16*x - 16`.

### 5.2 Le modèle (Tier B pour l'algèbre, Tier L pour sa signification)

```
W_x :  y^2 = X^3 - 3 N(x) t^4 X + t^5 (t^2 - 2 M(x) t + 12^6 (x+1)^7)
```

Coefficients dans ℤ[x]. Ses invariants de forme normale sont α³ = π et β² = π − σ + 1 (changement d'échelle vérifié symboliquement). Degrés de Weierstrass [4, 7] : surface K3 pour x ≠ −1. Discriminant : 27 t^10 R(t), R = (t^2 - 2 M t + 12^6 (x+1)^7)^2 - 4 N^3 t^2. Donc ordre 10 en t = 0, ordre 10 en t = ∞, et quatre racines simples pour x générique : ordres {10, 10, 1, 1, 1, 1}.

D'après les sources épinglées (Shioda ; Clingher–Doran ; CDLW §3.2), W_x est la surface d'Inose de la paire (E_τ, E_10τ), et une telle surface est M_n-polarisée quand les deux courbes sont cycliquement n-isogènes. C'est une application des sources (Tier L) ; aucun réseau n'est calculé à partir de W_x dans ce module.

### 5.3 Points spéciaux (Tier B, ordres seulement)

Les x où des racines de R se rencontrent sont les racines de disc_t(R). Le motif de multiplicité est calculé exactement dans ℚ[x]/(f) pour chaque facteur irréductible f. « Table » = `CM_POINTS_RHO20.json`, lignes cooper_s10, qui est une fenêtre finie.

| Facteur en x | z = (1+x)/x² | points x par point z | Ordres | Divise | Table CM |
|---|---|---|---|---|---|
| `x` | infinity | 1 | {10, 10, 2, 2} | M, D | D = -4, forme [1, 0, 1] |
| `x**2 - 16*x - 16` | 1/16 | 2 | {10, 10, 2, 1, 1} | D | D = -40, forme [1, 0, 10] |
| `x**2 - 12*x - 12` | 1/12 | 2 | {10, 10, 2, 1, 1} | D | hors de la fenêtre de la table |
| `x**2 - 4*x - 4` | 1/4 | 2 | {10, 10, 2, 1, 1} | D | D = -24, forme [1, 0, 6] |
| `x**2 - x - 1` | 1 | 2 | {10, 10, 2, 1, 1} | D | D = -15, forme [1, 1, 4] |
| `x**3 - 7*x**2 - 16*x - 9` | root of [-1, 5, 14, 81] (ascending) | 1 | {10, 10, 2, 1, 1} | D | hors de la fenêtre de la table |
| `x**4 - 13*x**3 - 43*x**2 - 39*x - 9` | root of [1, -5, -122, -396, 81] (ascending) | 1 | {10, 10, 2, 1, 1} | D | hors de la fenêtre de la table |
| `x**6 + 232*x**5 + 1400*x**4 + 2720*x**3 + 2320*x**2 + 912*x + 144` | root of [1, 224, -480, 39200, 217600, -32256, 20736] (ascending) | 1 | {10, 10, 2, 2} | N | hors de la fenêtre de la table |

x = −1 est la seconde pointe de X₀(10)⁺ : le modèle y dégénère, ce n'est pas un membre K3.

Les trois lieux du certificat `CM_POINTS_RHO20.json` pour cooper_s10, vus sur la droite x :

| Lieu | Facteur en x | J(τ) = J(10τ) ? | D (certificat) | Forme (certificat) |
|---|---|---|---|---|
| z = infinity | `x` | oui | -4 | [1, 0, 1] |
| z = 1/16 | `x**2 - 16*x - 16` | oui | -40 | [1, 0, 10] |
| z = -1/4 | `x + 2` | non | -20 | [2, 2, 3] |

Le lieu singulier z = 1/16 de l'opérateur est l'image des deux points fixes de Fricke, là où les deux courbes sont isomorphes. Le lieu z = −1/4 est l'image de x = −2, point fixe de l'involution x ↦ −x/(x+1) : les deux courbes n'y sont pas isomorphes (σ = 19750/27, π = -166375/729, partie sans carré de σ² − 4π : 5), et les ordres de W_x y sont génériques. Les deux lieux singuliers de cooper_s10 n'ont donc pas la même origine sur la droite x. En x = 0 (z = ∞) : σ = 2, π = 1, ce qui s'accorde avec la ligne du certificat pour ce lieu. Cet accord est attendu (même construction modulaire) ; ce n'est pas une corroboration indépendante.

### 5.4 Comparaison des périodes

Identité exacte entre formes modulaires (B, `PASS(90)`) :

```
f10^4 = x^6 E4(tau) E4(10 tau) / N(x) = x^6 (eta1 eta10)^22 / (eta2 eta5)^14
```

avec f₁₀ = Σ s₁₀(n)zⁿ. Elle équivaut à l'identité Z⁴X³ = (η₁η₂η₅η₁₀)⁴ imprimée par Cooper (Thm 4.2), transportée par z = u(1+u).

**Lecture (non établie ici).** Si la période d'une surface d'Inose est le produit des périodes de ses deux courbes (énoncé classique, non épinglé, non vérifié dans ce module), alors la période de W_x est (E₄(τ)E₄(10τ)/(144 N(x)))^(1/4), et f₁₀ en diffère par le facteur (144 x⁶)^(1/4) : les deux opérateurs de Picard–Fuchs seraient conjugués par une fonction algébrique de x. L'opérateur de W_x n'a **pas** été calculé à partir de W_x.

### 5.5 Types de fibres de W_x (décision T0 D46')

Le point 10 du ledger est « réversible par une phrase de T0 qui nomme la dérivation acceptée ». T0 a choisi le 2026-12-08 : « Lever D14′ pour W_x par l'algorithme de Tate » (`briefs/T0_DECISIONS_2026_12_08_STREAM2.md`). Portée : le modèle W_x de INOSE_MODEL_M10.json seulement. Le point 3 reste en vigueur (aucun type lu sur un exposant de L₂ ou L₃), ainsi que le point 10 pour le modèle de niveau 7.

`checkers/check_inose_model_M10_fibre_types.py` → `INOSE_MODEL_M10_FIBRE_TYPES.json`. En caractéristique 0 l'algorithme de Tate se réduit à la table des ordres d'annulation (v(a), v(b), v(Δ)) : Schütt–Shioda, arXiv:0907.0298, §4.5, Table 1 (Tier L, `refs/kodaira_table_schuett_shioda.json`). Types géométriques ; les formes déployées ou non sur ℚ(x) ne sont pas calculées.

| x | z | Fibres de W_x |
|---|---|---|
| générique (sondes x = 3, 7, 5/11) | — | II*, II*, I1, I1, I1, I1 |
| racines de `x` | infinity | II*, II*, I2, I2 |
| racines de `x**2 - 16*x - 16` | 1/16 | II*, II*, I1, I1, I2 |
| racines de `x**2 - 12*x - 12` | 1/12 | II*, II*, I1, I1, I2 |
| racines de `x**2 - 4*x - 4` | 1/4 | II*, II*, I1, I1, I2 |
| racines de `x**2 - x - 1` | 1 | II*, II*, I1, I1, I2 |
| racines de `x**3 - 7*x**2 - 16*x - 9` | root of [-1, 5, 14, 81] (ascending) | II*, II*, I1, I1, I2 |
| racines de `x**4 - 13*x**3 - 43*x**2 - 39*x - 9` | root of [1, -5, -122, -396, 81] (ascending) | II*, II*, I1, I1, I2 |
| racines de `x**6 + 232*x**5 + 1400*x**4 + 2720*x**3 + 2320*x**2 + 912*x + 144` | root of [1, 224, -480, 39200, 217600, -32256, 20736] (ascending) | II*, II*, II, II |

Ce sont les fibres d'**une** fibration elliptique sur chaque surface W_x. Ce ne sont pas des « dégénérescences de la famille », et elles ne qualifient pas les lieux singuliers z = −1/4 et z = 1/16 de l'opérateur.

## 6. Raccord géométrique (choix T0 n° 4 du 2026-12-08)

Certificat : `data/certificates/S10_LAURENT_JUNCTION.json`, produit par `checkers/check_s10_laurent_junction.py`. Notation : S_L est l'adhérence dans P¹×P¹×P¹ de (1+x)(1+y)(1+z)(1+xyz) = L·xyz, le membre t = 1/L du pinceau 1 − tP = 0. Dans ce paragraphe x, y, z sont les coordonnées du tore et h désigne la coordonnée J₁₀⁺ (notée x au §5).

### 6.1 Le revêtement double est celui de la droite de J₁₀⁺ (Tier B, exact en h)

La fibration (x, y, z) ↦ xy de S_L a deux fibres réductibles hors de 0 et ∞, au-dessus des racines de t² − (L+2)t + 1. Le discriminant de ce trinôme est L(L+4). Avec L = h²/(1+h) :

- L(L+4) = `h**2*(h + 2)**2/(h + 1)**2`, un carré ; les deux racines sont 1+h et 1/(1+h) ;
- chacune des deux fibres se scinde en deux coniques, par exemple pour xy = 1+h : `h*z + x*z + x + z + 1 = 0` et `h*x*z + h*z + h + x*z + x + z + 1 = 0` ;
- 1/L = (1+h)/h² = u(1+u) avec u = 1/h : c'est la coordonnée z de cooper_s10 du §3, h étant J₁₀⁺ ;
- points de branchement : L = 0 (z = ∞, h = 0) et L = −4 (z = −1/4, h = −2) ; l'involution h ↦ −h/(h+1) fixe L.

Les coniques sont donc définies sur la droite de J₁₀⁺ et échangées au-dessus de la droite de cooper_s10. Le revêtement double que le §4.3 attendait par lecture est ici calculé sur le pinceau lui-même, et ses points de branchement sont ceux du §3.

### 6.2 Un réseau de courbes de rang 19 (Tier B, exact, aux sondes)

**Surface.** Pour h = 3, 5/2, -5, S_L a exactement 6 points singuliers, les permutations de (−1, 0, ∞), tous doubles ordinaires (hessienne de rang 3) ; calcul par bases de Gröbner dans les huit cartes affines.

**Classes sur la résolution minimale.** 3 diviseurs tirés en arrière des trois facteurs, 18 droites, 12 coniques (celles du §6.1 pour les trois paires de coordonnées), 6 courbes exceptionnelles. Les nombres d'intersection sont calculés à partir des paramétrisations ; la matrice est la même aux trois sondes.

| Quantité | Valeur |
|---|---|
| relations qui doivent tenir (sections planes, paires de coniques) | 12 vérifiées |
| rang du quotient par le radical | 19 |
| déterminant, parité, signature | 20, pair, (1, 18) |
| groupe discriminant | ℤ/20, q(générateur) = 31/20 mod 2, soit −1/20 après changement de générateur |
| sans les coniques | rang 18, groupe discriminant ℤ/2 × ℤ/10 |

Ce réseau est primitif dans le réseau de Néron–Severi : un sur-réseau d'indice k aurait pour déterminant 20/k² ; k = 2 donnerait 5, impair, alors qu'un réseau pair de rang impair a un déterminant pair. Il lui est égal exactement quand le nombre de Picard vaut 19, ce qui n'est pas calculé ici.

### 6.3 Deux fibres d'ordre 10 (Tier B, exact)

Parmi les 36 courbes de carré −2, une configuration de neuf courbes en diagramme de Dynkin étendu de E8, avec ses multiplicités, est une fibre d'une fibration elliptique, d'ordre 10 dans le discriminant. Configuration exhibée :

| | courbes (multiplicité) |
|---|---|
| fibre 1 | L[x=0,y=∞] (6), C[xy,0] (3), L[x=0,z=∞] (4), E(0, −1, ∞) (2), E(0, ∞, −1) (5), L[x=0,z=−1] (4), L[y=0,z=−1] (3), L[x=−1,y=0] (2), E(−1, 0, ∞) (1) |
| fibre 2 | E(∞, −1, 0) (6), L[y=−1,z=0] (3), L[x=∞,z=0] (4), L[x=∞,y=0] (2), L[x=∞,y=−1] (5), L[x=∞,z=−1] (4), C[yz,1] (3), E(−1, ∞, 0) (2), L[x=−1,y=∞] (1) |
| section | L[x=−1,z=∞], qui coupe E(−1, 0, ∞) et L[x=−1,y=∞] |

Les deux fibres sont numériquement équivalentes ; la classe de fibre F vérifie F·D_x, F·D_y, F·D_z = 6, 11, 11. F, la section et les seize racines engendrent un réseau unimodulaire (|dét| = 1) ; son orthogonal dans le réseau du §6.2 est engendré par une classe de carré -20. Le réseau du §6.2 est donc **U ⊕ E8(−1)² ⊕ ⟨−20⟩**, par une base explicite, sans théorème d'unicité.

Décompte : 57216 configurations en diagramme étendu de E8, 56016 classes de fibre distinctes, dont 240 ont une seconde fibre du même type et une section parmi les courbes listées.

Les mots « diagramme étendu de E8 » décrivent une configuration de courbes sur S_L, calculée. Les types de Kodaira de la fibration sont donnés au §6.5, par l'extension de D46′ ; aucun n'est attaché à un lieu de cooper_s10.

### 6.4 Comparaison avec W_x par les traces de Frobenius (`PASS(n)`, pas une preuve)

Cette comparaison a été faite avant le calcul du §6.5 et en est indépendante : elle ne passe par aucune fibration. Pour p premier et h ∈ F_p admissible :

- tS = #S̃_L(F_p) − 1 − p² − 19p, où 19 est le rang du §6.2 (toutes ces classes sont définies sur F_p) ;
- w = Σ_{t, X} (symbole de Legendre du second membre de W_h), la somme qui porte la partie non triviale du décompte de W_h.

**Règle testée.** tS − χ_p(−3h)·w = ±p pour un couple générique ; = 0 quand h est racine simple mod p d'un seul facteur CM de D (les facteurs de multiplicité paire du §5.3, x exclu). Les couples où deux points CM de la droite de J₁₀⁺ coïncident mod p sont exclus et comptés. χ_p est le symbole de Legendre.

| Bloc | Premiers | Couples conformes | dont génériques | dont CM | collisions exclues |
|---|---|---|---|---|---|
| ajustement | 7 à 59 | 368 / 368 | 325 / 325 | 43 / 43 | 8 |
| tenu à l'écart | 61 à 79 | 330 / 330 | 306 / 306 | 24 / 24 | 0 |

**Ce qui a été ajusté et non prédit.** La torsion par −3h a été ajustée sur des comptages exploratoires (p ≤ 59). L'exclusion des collisions a été introduite après 7 écarts à la règle, tous pour p ≤ 23. Le bloc « tenu à l'écart » a été calculé après que les deux ont été fixées.

**Taux de base.** Avec la règle sans signe, le bon paramètre donne 368 / 368 ; le mauvais paramètre x = h + 1 donne 65 / 370. Une coïncidence isolée n'est donc pas rare ; c'est l'accord sur tous les couples qui porte l'information.

**Image par l'involution.** Avec x = −h/(h+1) la règle sans signe tient aussi (368 / 368). Le test ne sépare donc pas h de son image : il ne dit pas à laquelle des deux la fibration du §6.3 correspond.

### 6.5 Les invariants de la fibration sont ceux de W_x (Tier B ; identité dans ℚ(h), et exact aux sondes)

Certificat : `data/certificates/S10_LAURENT_WEIERSTRASS.json` (`checkers/check_s10_laurent_weierstrass.py`, jambe SageMath `checkers/s10_laurent_weierstrass_leg.sage`). Sur réponse de T0 du 2026-12-08 (« Oui, calculer l'équation »).

**Configuration enregistrée.** Une autre des 240 configurations du §6.3, retenue parce que son paramètre elliptique est de petit degré (tri-degré (1, 4, 7) : linéaire en x). Elle a été trouvée par un programme linéaire en entiers ; rien ne repose sur la façon dont elle a été trouvée, tout est revérifié.

| | courbes (multiplicité) |
|---|---|
| fibre F₁ (u = 0) | L[y=∞,z=0] (6), C[yz,0] (3), L[x=∞,z=0] (4), E(∞, −1, 0) (2), E(−1, ∞, 0) (5), L[x=−1,z=0] (4), L[x=−1,y=0] (3), L[y=0,z=−1] (2), E(∞, 0, −1) (1) |
| fibre F₂ (u = ∞) | E(0, −1, ∞) (6), L[x=0,y=−1] (3), L[x=0,z=∞] (4), L[y=0,z=∞] (2), L[y=−1,z=∞] (5), L[x=−1,z=∞] (4), C[xy,1] (3), E(0, ∞, −1) (2), L[y=∞,z=−1] (1) |
| section | L[x=∞,z=−1] |
| diviseur résiduel R | L[x=∞,y=−1] (1), L[x=−1,z=0] (1), L[x=0,z=−1] (1), L[y=−1,z=0] (5), L[y=0,z=∞] (2), L[y=∞,z=−1] (1), C[xz,3] (2), C[yz,1] (1), E(−1, 0, ∞) (4), E(−1, ∞, 0) (1), E(0, ∞, −1) (1), E(∞, −1, 0) (4) |

**Paramètre elliptique.** F₁ + R et F₂ + R sont numériquement égaux à 1·D_x + 4·D_y + 7·D_z. À chaque sonde il existe une seule forme A, et une seule forme B, de ce tri-degré s'annulant le long de F₁ + R, resp. F₂ + R (noyaux de dimension 1 ; 80 inconnues, 1620 conditions). Les ordres d'annulation de A et B le long de chaque courbe sont ensuite revérifiés avec le paramètre de la courbe symbolique. Le diviseur de A est alors F₁ + R exactement (un diviseur effectif numériquement nul est nul), et u = A/B a pour diviseur F₁ − F₂. Sur la section, u est de degré 1.

**Forme normale, et ce qui n'est pas calculé.** L'équation de Weierstrass de la fibration n'est **pas** obtenue par un changement de coordonnées explicite sur la fibre cubique. Elle est déterminée ainsi. Les fibres en u = 0 et u = ∞ sont des diagrammes étendus de E8 avec leurs multiplicités ; par la classification de Kodaira et la table de Tate, les ordres d'annulation de (a₄, a₆, Δ) y sont (4, 5, 10). Sur une K3, a₄ est de degré 8 et a₆ de degré 12 : il reste, après changements d'échelle, y² = X³ − 3α t⁴ X + t⁵ (t² − 2β t + 1) (dérivation directe, écrite ici, non sourcée). Ses autres fibres singulières sont aux racines de `-4*alpha3*t**2 + 4*beta**2*t**2 - 4*beta*t**3 - 4*beta*t + t**4 + 2*t**2 + 1` (développé par le checker). Les valeurs critiques de u hors de F₁ et F₂ sont les racines d'un polynôme q calculé par saturation et élimination (Singular) : à chaque sonde, une quartique sans facteur carré, ce qui épuise le nombre d'Euler (10 + 10 + 4 = 24). Avec u = c·t, les coefficients de q donnent `c^4 = q0 ; c^2 = q1/q3`, `β² = q3^2/(16 c^2)`, `α³ = (2 + 4 beta^2 - q2/c^2)/4`. La relation c⁴ = q₀ est un test qui peut échouer ; elle tient à chaque sonde.

| h | L | x′ = −h/(h+1) | α³ | β² | (α³, β²) = (π, π − σ + 1)(x′) | … (x = h) |
|---|---|---|---|---|---|---|
| 3 | 9/4 | -3/4 | 16484028625/17179869184 | 2199891409/17179869184 | oui | non |
| -3/4 | 9/4 | 3 | 26317335668625/67108864 | 26322881919889/67108864 | oui | non |
| 5/2 | 25/14 | -5/7 | 430644255790238281/755746050223374336 | 116281460350455625/755746050223374336 | oui | non |
| -5 | -25/4 | -5/4 | -1907039182132729/12524124635136 | -1739363327205625/12524124635136 | oui | non |

**Deux fibrations sur le même membre.** Les sondes h = 3 et h = -3/4 donnent le même membre L = 9/4. Ce membre porte donc deux fibrations de ce type, l'une aux invariants de W en x = -3/4, l'autre en x = 3 : les surfaces W_x en ces deux points sont isomorphes à ce même membre, donc entre elles, sur une clôture algébrique.

**Membre générique : h symbolique.** Fichier témoin `data/certificates/S10_LAURENT_WEIERSTRASS_QH_WITNESS.json` : les formes A et B à coefficients dans ℤ[h], et les quatre points critiques de u écrits (X(t), Y(t), Z(t)) pour Q(t) = 0, à coefficients dans ℚ(h) (degrés en h, numérateur et dénominateur : X (32, 30), Y (32, 29), Z (28, 26), Q (15, 11)). Ces données ont été trouvées par interpolation (noyaux à h entier ; bases de Gröbner sur des corps finis, puis reconstruction rationnelle) : une exploration non versionnée, sur laquelle rien ne repose. Le checker vérifie, exactement :

- *(SageMath, h et le paramètre de courbe symboliques)* A et B s'annulent le long de chacune des 18 courbes de F₁ + R, resp. F₂ + R, à l'ordre enregistré exactement ; u est de degré 1 sur la section ;
- *(SageMath, dans ℚ(h)[t]/(Q))* les points enregistrés sont sur la surface, sur la fibre u = t, et sont des points critiques de u ; B, x, y, z et une dérivée partielle de F y sont inversibles ; Q est une quartique sans facteur carré, Q(0) ≠ 0. Les quatre racines de Q sont donc quatre fibres singulières hors de u = 0 et u = ∞ : toutes, par le nombre d'Euler ;
- *(sympy, second système)* à partir de Q seul : c⁴ = q₀, `c² = (h + 1)/h**2` = 1/L, et

  `α³ = (h**6 - 8*h**5 + 200*h**4 + 320*h**3 - 80*h**2 - 48*h + 144)**3/(2985984*(h + 1)**11)`

  `β² = h**2*(h**2 + 2*h + 2)**2*(h**2 + 20*h + 20)**2*(h**4 - 34*h**3 + 146*h**2 - 144*h - 324)**2/(2985984*(h + 1)**11)`

  égaux à π(x′) et π(x′) − σ(x′) + 1 du modèle en x′ = −h/(h+1), comme fractions rationnelles en h ; et différents de ceux en x = h ;
- *(fractions exactes en Python, second système, à h numérique)* la même substitution à 8 valeurs de h ;
- *(lien entre les deux calculs)* à chaque sonde, Q spécialisée est l'éliminant obtenu par saturation et élimination, et A, B spécialisées sont proportionnelles aux formes trouvées à la sonde.

**Portée de l'énoncé générique.** Ce sont des identités dans ℚ(h). Elles se spécialisent en une valeur de h hors d'un ensemble fini que ce module ne détermine pas (zéros de dénominateurs, racine multiple de Q, dégénérescence de la configuration). Les nombres d'intersection qui donnent div(A) = F₁ + R sont lus aux trois sondes du §6.2 ; qu'ils soient ceux du membre générique est la constance des nombres d'intersection dans une famille : un argument, pas un calcul.

**Types de fibres de la fibration exhibée** (D46′ étendue au membre du pinceau, T0, 2026-12-08). Par la table épinglée et les ordres de la forme normale : II* en u = 0 et en u = ∞ (ordres (4, 5, 10)), I1 aux quatre racines simples. Ce sont les fibres d'une fibration elliptique sur un membre ; aucun type n'est attaché à un lieu de la droite de cooper_s10 (ledger 3).

**Second système, partiel.** Le checker relit A et B comme chaînes et vérifie avec sympy, sur des courbes reconstruites par le constructeur du §6.2, que A est nulle sur les droites et coniques de F₁, B sur celles de F₂, et que u est de degré 1 sur la section. Les ordres supérieurs à 1, les courbes exceptionnelles et l'élimination ne sont calculés que par SageMath.

### 6.6 Ce que le raccord établit, et ce qu'il laisse ouvert

- **Établi (B, exact).** Le pinceau de Laurent de cooper_s10, tiré en arrière sur la droite de J₁₀⁺, porte un réseau primitif de courbes isométrique à M₁₀ = U ⊕ E8(−1)² ⊕ ⟨−20⟩ (aux sondes) et une fibration elliptique à deux fibres d'ordre 10 avec section, dont les invariants sont ceux de W_x en x = −h/(h+1) : identité dans ℚ(h). Le membre générique et W_x sont isomorphes sur une clôture algébrique ; h et −h/(h+1) donnant le même membre, W_x et W_{−x/(x+1)} le sont aussi. La question du mémo (« M₁₀-polarisée, ou relèvement d'indice 2 ? ») reçoit la réponse du §4.3, cette fois calculée : le réseau M₁₀ apparaît après revêtement double de la base, pas comme sous-réseau d'indice 2.
- **Observé (`PASS(n)`).** Les traces de Frobenius de la partie transcendante de S_L et celles de W_h, tordu par −3h, coïncident à ±p près sur tous les couples testés.
- **Ouvert.** L'ensemble fini des h où l'énoncé générique ne se spécialise pas ; un isomorphisme sur ℚ, et l'origine de la torsion par −3h ; le nombre de Picard d'un membre ; l'indépendance en h de la matrice d'intersection, calculée et non argumentée ; un second système pour les ordres d'annulation symboliques.

## 7. Contrôles

| Fichier | Contenu |
|---|---|
| `checkers/test_s10_dps_bridge_controls.py` | bogue d'exposant dans P ; certificat de télescopage altéré ; c₁₀ corrompu ; **suite M₅ de (A.1) à la place de c₁₀** ; substitutions w(1−w), w/(1+w) ; cartes z = u, u(1−u), u/(1+u) ; exposants d'êta déplacés ; coordonnée de cooper_s7 ; identité d'êta altérée |
| `checkers/test_s10_newton_polytope_controls.py` | simplexe de P³ (contrôle positif, décompte calculé) ; 2Δ ; cube ; sommet déplacé ; entrée coplanaire |
| `checkers/test_inose_model_M10_controls.py` | **contrôle positif M₇ : le même ajusteur, au niveau 7, reproduit σ(z), π(z) de `INOSE_MODEL_M7.json`** ; paire (J(τ), J(5τ)) ; paire de niveau 10 sur la coordonnée de niveau 7 ; exposant du dénominateur abaissé ; x(q) brouillé ; x⁵ au lieu de x⁶ ; σ décalé de 10⁻¹⁰ ; motifs de multiplicité sur quatre quartiques synthétiques |
| `checkers/test_inose_model_M10_fibre_types_controls.py` | deux surfaces elliptiques rationnelles de manuel (contrôles positifs) ; variante non minimale ; triplet d'ordres incohérent ; ordre d'annulation non uniforme ; module réductible ; lignes II et III de la table échangées |
| `checkers/test_s10_laurent_weierstrass_controls.py` | certificat reproduit sans SageMath ; formules d'extraction sur des quartiques choisies ; diviseur résiduel altéré ; courbes échangées dans une fibre ; éliminant altéré (relation c⁴ = q₀, puis invariants) ; **modèle en x = h et x = h + 1** ; formes d'une sonde sur un autre membre ; un ordre d'annulation de trop (aucune forme) ; **membre générique** : point critique altéré, quartique altérée (deux façons), forme A altérée, points pris en h + 1, A et B échangées |
| `checkers/test_s10_laurent_junction_controls.py` | comptages refaits par force brute (p = 7, 11) ; réseau sans les coniques (rang 18) ; fibre xy = t₀ hors des deux valeurs ; nombre d'intersection altéré ; courbe remplacée dans la fibre exhibée ; **mauvais paramètre x = h + 1** ; mauvaise torsion ; 18 classes au lieu de 19 ; membre L + 1 du pinceau |

Le contrôle négatif demandé par le mémo (la famille M₅ ne doit pas redonner cooper_s10) est tenu sous deux formes : la suite c₅ de (A.1) est refusée par B3, et la paire (J(τ), J(5τ)) n'est pas une fonction du type voulu sur la droite de J₁₀⁺.

Un premier choix de contrôle négatif pour le polytope s'est révélé être lui-même un polytope réflexif ; il a été remplacé et l'observation est gardée dans le fichier de contrôles.

## 8. Ce que ce module ne prouve pas

1. **Que le verrou 3 est levé sans réserve.** L'identification du membre du pinceau avec W_x est une identité dans ℚ(h) (§6.5), donc un énoncé sur le membre générique, de Tier B. Elle n'est pas établie en chaque h (l'ensemble exceptionnel n'est pas déterminé), elle n'a été relue par aucun tiers, ses parties symboliques ne sont calculées que par un système, et elle n'est pas une preuve noyau.
2. Un isomorphisme sur ℚ, ou une application explicite entre le membre du pinceau et W_x. L'équation de Weierstrass du membre n'est pas écrite par changement de coordonnées : ses deux invariants sont lus sur les positions des fibres singulières (§6.5), en passant par la classification de Kodaira. L'égalité des invariants donne un isomorphisme sur une clôture algébrique (les changements d'échelle prennent une racine carrée et une racine cubique) ; la torsion par −3h du §6.4 est observée, pas expliquée.
3. Le rang de Picard générique, le réseau de Néron–Severi entier ou le réseau transcendant d'un membre du pinceau, ou de W_x. Le §6.2 donne un sous-réseau primitif de rang 19 ; U ⊕ ⟨20⟩ reste ce que dit `C2_cooper_s10_v5.json` (Tier B). Que le réseau transcendant soit l'orthogonal attendu n'est pas calculé.
4. L'opérateur de Picard–Fuchs de W_x. Le §5.4 est une identité entre formes modulaires, plus une lecture.
5. Que W_x et W_x′, x′ = −x/(x+1), sont isomorphes en chaque x, ou sur ℚ. C'est établi au point générique, sur une clôture algébrique (§6.5, §6.6).
6. Les identités entre séries en q au-delà de l'ordre indiqué. Ce sont des `PASS(N)`. Entre fonctions modulaires de poids et de pôles bornés un ordre fini suffirait, mais la borne n'est pas calculée ici.
7. La récurrence au sens du noyau Lean. B2 est une identité polynomiale vérifiée par sympy.
8. Un type de fibre de Kodaira en dehors du modèle W_x et de la fibration exhibée du §6.5. Ces types ne disent rien des lieux singuliers de l'opérateur (ledger 3) ni du modèle de niveau 7 (ledger 10). Aucun second système ne les a recalculés.
9. Que le numéro de la base de Sage est le numéro de Kreuzer–Skarke d'une autre table.
10. Que la matrice d'intersection du §6.2 est correcte au-delà de ses propres contrôles : elle repose sur une règle locale aux nœuds (deux branches de directions distinctes ne se coupent plus après résolution), vérifiée par les relations du tableau, par aucun second système dans le dépôt. Une première exploration sous SageMath a donné les mêmes invariants ; elle n'est pas versionnée.
11. Que la torsion par −3h et l'exclusion des collisions du §6.4 étaient prévues : elles ont été ajustées sur les comptages, puis testées sur des premiers tenus à l'écart.
12. Quoi que ce soit sur la physique, sur le sélecteur, sur X₃ ou X₄.

Limite de méthode : producteur = vérificateur pour tout ce module. Les contrôles sont de moi ; aucune relecture indépendante n'a eu lieu. Les extraits de lecture viennent d'un sous-agent ; j'en ai revérifié à la source les citations qui portent une conclusion (Thm 2.12, 2.13, Cor. 2.14, Table 3.1, p. 5 de 1701.03279 ; Remarque 10.8 ; Prop. 3.3 ; Thm 4.2 sur l'image de la page).

## 9. Suites possibles (aucune n'est engagée)

- Déterminer l'ensemble fini des h où l'énoncé générique du §6.5 ne se spécialise pas ; refaire les ordres d'annulation symboliques dans un second système ; expliquer la torsion par −3h du §6.4.
- Période de W_x : intégration numérique sur un 2-cycle, comparée à f₁₀/(144x⁶)^(1/4).
- Tier A : l'identité polynomiale de B2 est un candidat direct pour une preuve noyau (Stream 1).
- Épingler la source de « période d'une surface d'Inose = produit des périodes ».
- Note datée sous le point 10 du ledger pour D46′ : texte proposé dans le brief T0 ; `CLAUDE.md` est à modifier par T0.

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_s10_dps_bridge_controls.py, test_s10_newton_polytope_controls.py, test_inose_model_M10_controls.py, test_inose_model_M10_fibre_types_controls.py, test_s10_laurent_junction_controls.py, test_s10_laurent_weierstrass_controls.py | Reviewed-by: T0 N
