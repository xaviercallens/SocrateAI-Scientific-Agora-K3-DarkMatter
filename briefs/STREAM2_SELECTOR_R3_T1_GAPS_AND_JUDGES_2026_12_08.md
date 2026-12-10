# R3 — combler les lacunes de T1, et demander quel juge pourrait lire l'arithmétique de T

**Date :** 2026-12-08 · **Pour :** T0 (propriétaire) · **Statut :** paquet de lecture, hors dépôt. Aucun calcul, aucune
formule nouvelle, aucune modification de dépôt, aucun commit.
**Lu d'abord, en entier :** `briefs/STREAM2_K3_SEL_T1_READING_2026_12_07.md` (K3-DarkMatter,
`origin/stream2/selector-freeze-options-2026-12-07`), `SELECTOR.md` §3 « Level 2 » (même réf.), `vacua_filter/REGISTER.md`
§2, §4b, §5 (DualScaleSimulator `origin/main`), en-tête de `DualScaleDyons/WhichK3.lean` (LeanMaster `origin/main` = `7975824`).

## 0. Conventions

- **Sources.** « T1/ » = `/mnt/disks/disk-socrateai-local-1/k3_sel_t1_papers_2026_12_07/papers/<id>/paper.txt` (les 43 PDF de
  T1). « R3/ » = `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R3/papers/<id>/paper.txt` (47 PDF arXiv
  téléchargés ce jour, `pdftotext -layout`, sha256 écrits par script, annexe A). « l. » = numéro de ligne de ce `paper.txt`.
- **Tiers.** **L** = imprimé dans la source à l'endroit cité. **C** = lecture de ma part. Un maillon non imprimé est écrit
  « absent » ; il n'est pas comblé.
- **Qui a lu quoi.** Les 28 articles du §A1 ont été lus (lecture ciblée : introduction, sections sur la stabilisation des
  modules, l'énergie du vide ou la cosmologie, conclusions) par deux sous-agents de lecture ; chacune de leurs 218 citations a
  été recontrôlée par un script à moi (`r3_scripts/verify_quotes.py` : la citation, espaces normalisés, doit être une
  sous-chaîne des lignes annoncées) : 218 sur 218 concordent. J'ai relu moi-même les passages décisifs (marqués **[relu]**).
  Les sources du §A2 et de la partie B ont été lues par moi, par grep puis passages ciblés, sauf mention contraire.
- **Aucun nombre sur X₃ ou X₄ n'est calculé ni tapé ici.** Aucune formule n'est évaluée sur un candidat. Les nombres cités
  sont ceux que les sources impriment, entre guillemets, avec leur emplacement.

---

# Partie A — les lacunes de T1

## A1. Les articles que T1 n'avait pas ouverts, ou seulement survolés

Verdict d'impact : **NON** = ne change rien à « aucun trouvé » ; **NON-partiel** = imprime un maillon isolé (lequel est dit) ;
**OUI** = imprime une chaîne. Aucun article n'obtient OUI.

### A1.a — téléchargés par T1, non ouverts (5)

| source | impact | ce que la source imprime, et où |
|---|---|---|
| Giddings–Kachru–Polchinski, hep-th/0105097v2 (T1/) | NON | Pas d'exemple K3×K3. « This is independent of ρ » (l. 560) ; « the radial modulus is a flat direction with zero cosmological constant » (l. 103) ; « discriminant » (l. 961) est celui de la fibration de Weierstrass, pas d'un réseau. |
| Dasgupta–Rajesh–Sethi, hep-th/9908088v3 (T1/) | NON | Exemple T⁴/ℤ₄ : « The resulting K3 has Picard number 20 [21] » (l. 559–560), « The intersection matrix for these transcendental integral classes is given by [21] » (l. 562–563). Aucune échelle, masse ou potentiel n'y est attaché ; aucune occurrence de cosmolog-, de Sitter, vacuum energy (grep). |
| Braun–Hebecker–Triendl, 0801.2163v2 (T1/) | NON | Dictionnaire périodes de K3 ↔ positions des D7 en 8D, sans flux ni potentiel. « The brane positions are given by the zeros of the discriminant of the Weierstrass equation (17) » (l. 348–349) ; K3×K3 renvoyé à plus tard (l. 1639–1641). |
| Andrianopoli–D'Auria–Ferrara–Lledó, hep-th/0302174v1 (T1/) | NON | Point particulier imprimé : « which implies τ = σ = i and g0 = g1 » (l. 700), « this point is the self dual point of SL(2, R)/SO(2) » (l. 704–705). Mais « V ≥ 0 and that V = 0 at the extrema » (l. 823–824) ; masses du gravitino « measured in terms of the K3 volume and the T2 Kaehler modulus » (l. 848–849), non fixés. |
| Moore (version courte), hep-th/9807056v2 (T1/) | NON | Entropie, nombre de classes, masses BPS (voir partie B). Ni flux ni cosmologie. « the near-horizon metric of the black hole only depends on \|Dp,q\| » (l. 233–234). |

### A1.b — téléchargés par T1, résumé et grep seulement (17)

| source | impact | ce que la source imprime, et où |
|---|---|---|
| Görlich–Kachru–Tripathy–Trivedi, hep-th/0407130v2 | **NON-partiel** | K3×K3 avec condensation de jauginos : « WNP = Ae−S/c2 m (5.7) » (l. 600) et « A above is a coefficient that depends on the expectation values of the frozen complex structure moduli » (l. 602–603). **Maillon imprimé :** le préfacteur dépend de la structure complexe gelée par le flux. **Absent :** la fonction A n'est pas donnée ; le potentiel n'est pas minimisé ; de Sitter n'apparaît que dans le rappel de KKLT (l. 54, 122–132, d'après le sous-agent). |
| Lüst–Mayr–Reffert–Stieberger, hep-th/0501139v1 | NON | « Generically all open and closed string moduli are fixed, except for a volume factor. » (l. 35–36) ; branche N = 1 : « where W = 0 » (l. 746–747) ; m₃/₂ = Y^(−1/2) W (l. 2436). Rien d'arithmétique. |
| Tripathy–Trivedi, hep-th/0301139v3 | NON | Dilaton et module du T² fixés à des racines de polynômes entiers, éq. (3.26)–(3.27) (l. 585–596), exemple « φ = τ = i in the susy vacuum » (l. 921). La source ne nomme pas l'arithmétique et n'y attache aucune masse : « the most serious limitation of these models is that the volume modulus (in the IIB description) is not stabilised » (l. 1750–1751). |
| Honma–Otsuka, 1910.10725v2 | NON | « Attractor » y désigne le mécanisme de supergravité ; le fourfold n'est pas K3×K3 ; structure no-scale imposée (l. 32–33) ; « the no-scale analysis which ignores the Kähler moduli stabilization does not support the accelerated expansion in itself » (l. 127–128). |
| Braun–Valandro, 2009.11873v1 | NON | Un paragraphe final : « A similar statement holds for attractive K3 surfaces [41], which appear in the study of flux vacua on the 'toy' fourfold K3 × K3 [10] » (l. 1476–1477), à propos de modularité. Vides « at zero cosmological constant (i.e. they are Minkowski vacua) » (l. 244). |
| Bena–Blåbäck–Graña–Lüst (2ᵉ article), 2103.03250v1 | NON | « complex multiplication » n'apparaît que dans des titres de références (l. 1690, 1731). Résultat utile : « moduli stabilization always leads to K3×K3 manifolds with non-Abelian gauge groups » (l. 1059–1060) ; volumes non fixés (l. 282–283). |
| Cheng–Moore–Paquette, 1909.04666v1 | NON | Décompte de vides par volumes d'espaces de modules ; K3×K3 = une note (« which gives Lmax = 24 », l. 809). |
| Gukov–Vafa, hep-th/0203213v2 | NON | CFT rationnelle ⇔ multiplication complexe (voir partie B). Seule phrase sur des modules gelés : « These may end up being interesting points when the moduli of Calabi-Yau manifolds get frozen by some mechanism. » (l. 1489–1490) — spéculation déclarée (résumé, l. 33–35). |
| Schimmrigk, 2003.01056v2 | NON | Modularité ↔ existence de vides W = 0 ; « modularity is not a necessary ingredient for the existence of supersymmetric flux vacua » (l. 750–751). Aucun observable 4D. |
| Furuta et al., 2608.24054v3 | **NON-partiel** | T⁶/(ℤ₂×ℤ₂′), secteur tronqué : « the solution belongs to the imaginary quadratic number field Q(√−D(k)) » (l. 331) ; groupe de classes (l. 1551–1552) ; dégénérescences entières en u = i et e^{πi/3} (l. 608–609, 621–623). **Maillon imprimé :** flux → module à un point CM. **Absent :** W₀, masses ou V en fonction de D ; et « generic solutions of Da W = 0 with W ≠ 0 are not supersymmetric vacua of the complete type IIB theory » (l. 186–187). Pas de K3. |
| Novichkov–Penedo–Petcov, 2201.02020v2 | NON | Stabilisation du module pour la saveur. « we do not identify their minimum values with the cosmological constant » (l. 393–394). Voir partie B, ligne 14. |
| King–Wang, 2405.08924v3 | **NON-partiel** | **[relu]** Un même potentiel, comportement différent aux deux points fixes : « τ = ω always corresponds to a de Sitter minimum as long as A(S, S) > 3 [31, 32], while τ = i can only be a minimum when 3 ≤ A(S, S) ≤ 3.596. When A(S, S) > 3.596, τ = i becomes a saddle point. » (l. 192–196 ; colonne de gauche d'un texte sur deux colonnes, recollée par moi ; les barres de conjugaison sont perdues dans la couche texte). **Absent :** c'est de l'inflation ; « A is treated as a free parameter » (l. 158) ; aucune valeur imprimée en τ = ω ; pas de K3, pas de flux. |
| Hebecker–Skrzypek–Wittner, 1909.08625v2 | NON | Article d'obstructions. Force à longue portée : « This lightness makes the quintessence scalar susceptible to fifth-force constraints, ruling out in particular the overall-volume modulus. » (l. 62–63) ; couplages à maintenir « about a factor of 10−11 below gravitational strength [70] » (l. 176–177). Le champ qui roule est un module de Kähler, non fixé par le flux (l. 210–211). **Utile au registre** : c'est une source imprimée pour l'item [M] de `REGISTER.md` §4b (porte VF-D pour un module qui roule). |
| Andriot–Putti–Veissière, 2610.36064v1 | **NON-partiel** | Seul bout « tardif » complet : hétérotique sur CY3, axion de Kähler ; « Hilltop − like : w0proj = −0.80 , waproj = −0.29 » (l. 2488). **Absent :** toute donnée arithmétique ; « W0 = 10−19 » posé à la main (l. 1997–1998) ; « The constant vacuum-energy contribution also remains an independent input. » (l. 2729–2730) ; le K3 n'est qu'un ansatz de volume (l. 1770–1771). |
| Caraffi–Carta–Cicoli et al., 2607.20613v1 | NON | Nomme la place où la structure complexe entrerait : « Wnp = ∑ Ai (U ) e−2πTi + poly-instantons » (l. 371), « where U are the complex structure moduli » (l. 375) ; jamais évalué : « A5 ≃ 0.47 \|W0\| and A3 ≃ 13.3 \|W0\|−2 » ajustés (l. 1904). |
| Cicoli (revue), 2604.16281v1 | NON | **[relu]** Aucun modèle où une donnée discrète fixe w0 ou wa. « only axion hilltop quintessence has any sensible hope to be a viable description of dark energy » (l. 856–857) ; « sub-Planckian decay constants require tuned initial conditions » (l. 1123–1124). |
| Israël–Melnikov–Minasian–Proto, 2312.08923v3 | **NON-partiel** | **[relu]** Hétérotique avec flux de torsion, N = 1 : « supersymmetry fixes the periods of the K3 manifold. In particular, its Picard number is ϱ(M ) = 20: in other words, M is an attractive K3 surface. » (l. 2625–2627) ; classe de la matrice D (l. 2628–2629) ; structure complexe du tore fixée par (6.2) (l. 2630–2635) ; (τ, ρ) « constrained to belong to the same quadratic field » (l. 2641–2643). **Maillon imprimé :** flux → K3 attractive + tore à un point CM, côté hétérotique. **Absent :** vides de Minkowski (l. 20), aucun potentiel ; K3×K3 avec flux G seulement en perspective (l. 2892–2893). |

### A1.c — non téléchargés par T1 (obtenus ce jour)

| source | impact | ce que la source imprime, et où |
|---|---|---|
| Berglund–Mayr, hep-th/0504058v2 (R3/ ; sha256 identique à la ligne du MANIFEST) | **NON-partiel — le plus proche** | **[relu, éq. (5.5) contrôlée sur l'image de la p. PDF 22]** Superpotentiel d'instantons D3 sur K3×K3 dont le préfacteur est une forme modulaire : « b0 Q (1 − 240q1 − 141444q1² + ...) = b0 Q E4E6/η²⁴ (q1), n = 0 » et « b1 Q (1 + 252q1 + 5130q1² + ...) = b1 Q E4/η¹² (q1), n = 1 » (éq. (5.5), l. 1040–1047 ; couche texte abîmée, lue sur image ; « valid up to O(Q2 , q21 ) », l. 1051) ; « t1 ∼ U and t2 ∼ SII are the two 7-brane moduli » (note 24, l. 1064) ; ces modules sont « fixed by the classical potential » (l. 1192–1193). Terme en D « that may lift the vacuum energy to positive values » (l. 591–592). **§7.2, que le lecteur précédent avait sauté :** « in the supersymmetric case W0 = 0, the weakly coupled vacua are unstable against decompactification » (l. 1887–1888) ; « Most vacua are destabilized by the D3 instanton effects and decompactify to eight dimensions. » (l. 1946–1947). **Absent :** évaluation en un point CM ; vide dS exhibé ; toute quantité tardive. |
| Koyama–Tachikawa–Watari, hep-th/0311191v3 (R3/) | NON | Titre imprimé : « Supergravity Analysis of Hybrid Inflation Model from D3–D7 System ». Inflation ; « Other moduli, including the volume of K3 and T 2 , are not stabilized in the toy model » (l. 554–555). |
| Dasgupta–Herdeiro–Hirano–Kallosh, hep-th/0203019v2 (R3/) | NON | Inflation D3/D7 ; K3×K3 comme relèvement (l. 997) ; état final « with vanishing cosmological constant » (l. 1285–1286). |
| Wang–Yanagida, 2611.37441v1 (R3/) | NON | Inflation. « The fixed point τ = ω ≡ e2πi/3 of the modulus is preferred, while τ = i fails to accommodate the minimal Z2 topological inflation. » (l. 15–16) : sélection discrète par l'annulation de E₄(ω) (l. 163) et de E₆(i) (l. 185). « quintessence » n'apparaît que dans deux titres de références (l. 536, 540), qui sont deux articles déjà lus par T1 (2506.02731, 2509.22781). |
| Chingangbam–Deshamukhya, 0807.2317v1 (R3/) | NON | Énergie noire par mouvement de D3 dans une gorge ; pas de K3 ; paramètres ajustés (lu par sous-agent, l. 10–12, 259–261). |
| Coudarchet–Marchesano–Prieto–Urkiola, 2212.02533v1 (R3/) | NON | Masses en fonction des quanta de flux à grande structure complexe ; « The discriminant ∆ of the cubic » (l. 1036) est celui d'une cubique auxiliaire. Pas de K3. |
| Anchordoqui–Antoniadis–Lüst, 2503.19428v3 (R3/) = la « référence [26] » d'Anchordoqui et al. (T1/2506.02731v2, l. 1090–1091) | NON | **[lu par moi]** V(ϕ) = Λ sech(√2 ϕ/Mp), « Λ ∼ 10−120 Mp4 » posé (l. 24–25) ; « we do not propose a direct connection to a particular string vacuum » (l. 59–61). |

### A1.d — non obtenus

Cvetič–Font–Ibáñez–Lüst–Quevedo 1991, Dixon–Kaplunovsky–Louis 1991, Shioda–Inose 1977, Livné 1995 : pas sur arXiv ; **non lus**.
Aucune affirmation de ce document ne repose sur eux. (Shioda–Inose et Livné sont des mathématiques pures ; les deux autres
sont l'origine des potentiels invariants modulaires que T1 a lus à travers 1812.06520 et 2212.03876.)

## A2. Seconde recherche, sous un autre angle

Outil principal : l'API publique d'INSPIRE-HEP (`refersto:recid:…`, `fulltext:…`), 53 requêtes conservées avec leurs
résultats dans `r3_scripts/search/` ; plus 3 requêtes alphaXiv (`discover_papers`). Termes génériques seulement.
**Limites :** `fulltext:` ne couvre que les textes indexés par INSPIRE ; une absence n'est pas une preuve d'absence ; rien
n'a été cherché hors arXiv/INSPIRE. La requête `fulltext:"K3×K3" …` a rendu 302 résultats sans rapport (le signe × est mal
découpé) : inutilisable, écartée.

### (i) Citations aval

| article cité | citations (INSPIRE) | filtrées titre/résumé (énergie noire, quintessence, de Sitter, constante cosmologique, cosmologie, inflation, stabilisation, masses, swampland) | plein texte « dark energy » / « quintessence » / « moduli masses » |
|---|---|---|---|
| Moore, hep-th/9807087 | 298 | 18 | 6 / 4 / 2 |
| Moore, hep-th/9807056 | 118 | 4 | — |
| Moore, hep-th/0401049 | 113 | 9 | 5 / 0 / 3 |
| Aspinwall–Kallosh, hep-th/0506014 | 83 | 31 | 13 / 7 / 5 |
| Braun–Kimura–Watari, 1401.5908 | 29 | 6 | 3 / 1 / 3 |
| Kanno–Watari, 2012.01111 | 7 | 1 | 0 / 0 / 0 |
| Kanno–Watari, 1705.05110 | 14 | 2 | 0 / 0 / 1 |
| Gukov–Vafa, hep-th/0203213 | 74 | 2 | — |

Ouverts parce que le titre le justifiait :

- **Hayashi–Matsuda–Watari, 1410.7522v1 (R3/)** — cite Moore, AK et BKW. Inflation par modules de structure complexe. Vides
  approximativement arithmétiques sur un threefold : « they generate an algebraic number field Q[ζ∗ , τ∗ ], once all the flux
  quanta are fixed » (l. 1668–1669). K3×K3 évoqué comme piste (l. 1807–1815), avec cette réserve : « A down side of the K3 x K3
  compactification of F-theory is that all the 7-branes are parallel, so that quarks and leptons are not generated in 7-brane
  intersections. » (l. 1817–1818). Inflation : hors champ du juge. **NON.**
- **Bernardo–Brahma–Dasgupta–Tatar, 2104.10186v1 (R3/)** — seul article trouvé qui prolonge Kanno–Watari vers un potentiel :
  vides AdS « purely non-perturbative » avec W₀ = 0. Mais : « [32] consider an F-theory compactification on K3 × K3 which
  implies a pretty large value for h1,1 , it would be interesting to see how to explicitly fix all but one of the Kähler
  deformations » (l. 291–294). Programme annoncé, non fait ; AdS ; rien ne dépend de T. **NON.**
- **Becker–Chung–Guo, 0706.2502v1 (R3/)** — cite Moore pour l'analogie attracteurs / flux (l. 541, 650). Rien sur une K3
  attractive. **NON.**
- **Cecotti–Vafa, 1808.03483v1 (R3/)** — cite Moore (l. 230, 285). **Trouvaille pour la partie B (ligne 12)** : threefolds rigides
  à multiplication complexe, couplage du graviphoton fixé par l'arithmétique.
- Non ouverts (titres sans rapport direct, ou thèses) : 2607.05488 (Benakli et al.), 2102.03205 (Cecotti ; grep : Moore cité
  une fois, l. 3928), 0711.4547 et 0807.3503 (Bellucci et al.), hep-th/0509112 et hep-th/0510024 (Kallosh), hep-th/0404257
  (Denef–Douglas–Florea), hep-th/0303194 (Douglas), 2609.35985 (Junghans), 2202.04087 (Gao et al.), 1408.6156 (voir B),
  les revues hep-th/0610327, 0710.2951, 1404.2601, hep-th/0702059, et les thèses listées par INSPIRE.

### (ii) « attractive K3 » / « singular K3 » / « complex multiplication » + cosmologie, depuis 2019

| requête plein texte (INSPIRE) | résultats |
|---|---|
| "attractive K3" et ("dark energy" ou quintessence), ≥ 2019 | 3 |
| "attractive K3" et "de Sitter", ≥ 2019 | 8 |
| "attractive K3", ≥ 2019 (sans autre filtre) | 21 |
| ("singular K3 surface" ou "attractive K3 surface"), ≥ 2019 | 44 |
| "singular K3" et ("dark energy" ou quintessence) | 9 |
| "complex multiplication" et ("dark energy" ou quintessence), ≥ 2019 | 8 |
| "complex multiplication" et "flux vacua" et "cosmological constant", ≥ 2019 | 5 |
| "complex multiplication" et ("de Sitter" ou uplift) et "W = 0", ≥ 2019 | 16 |
| "transcendental lattice" et ("dark energy" ou quintessence ou "cosmological constant") | 14 |
| "CM point" et ("dark energy" ou quintessence ou "moduli stabilization") | 9 |
| "imaginary quadratic" et quintessence | 1 (une thèse de 2011, sans rapport) |
| "class number" et "flux vacua", ≥ 2019 | 5 |
| ("Shioda-Inose") et ("dark energy" ou quintessence ou "cosmological constant") | 1 (Moore 0401049, déjà lu par T1) |
| "arithmetic" et "flux vacua" et quintessence, ≥ 2019 | 8 |
| ("rank two attractor" ou "attractor points") et "flux vacua" et ("dark energy" ou quintessence) | 10 |
| "modular invariant" et quintessence et "K3", ≥ 2019 | 21 |

Tous les titres ont été lus ; ont été ouverts (grep, puis passages) ceux qui pouvaient porter un lien :

- **Braun–Cicoli–Milioli–Valandro, 2606.19440v1 (R3/)** (« singular K3 », « transcendental lattice », quintessence) — threefold
  fibré en K3, LVS, dimension sombre. « The potential can feature either a dS vacuum or a quintessence runaway, although in
  both cases some degree of tuning is required » (l. 41–43). Le « transcendental lattice » n'y sert qu'à paramétrer Ω dans une
  dégénérescence de Tyurin (l. 2324) ; « singular K3 fibres » = fibres géométriquement singulières (l. 1898). **NON.**
- **Hernández-Segura–Liu–Nilles–Ramos-Sánchez, 2611.23381v1 (R3/)** (CM + énergie noire) — potentiels invariants sous Sp(4,ℤ),
  points fixes qui sont des « complex multiplication (CM) points » (l. 1868–1870). Les auteurs écrivent eux-mêmes : « an
  ultralight scalar could enter dark-energy models. The present construction accounts only for a suppression relative to the
  overall superpotential scale. It does not determine the very small absolute scale required for dark energy or remove the
  usual fifth-force and cosmological-stability constraints. » (l. 1249–1252). Pas de K3. **NON** — et c'est la phrase la plus
  nette trouvée, dans la famille « points fixes modulaires », sur ce qui manque.
- **Castellano (thèse), 2409.10003v1 (R3/)** — « attractive K3 » n'y sert qu'à simplifier M-théorie sur K3 en 7D : « We moreover
  restrict ourselves to the attractive K3 case, since the analysis is enormously simplified » (l. 8851–8852). **NON.**
- **Kidambi–Okada–Watari, 2205.10299v2 (R3/)** — répète l'idée de Kanno–Watari : « When the complex structure of the Calabi–Yau
  threefold has period integrals characterized by number fields […], then the gravitino mass can be much smaller than the
  Planck scale for a much larger fraction of flux configurations » (l. 131–134). Oui/non, pas une valeur. **NON.**
- Grep seulement, aucun passage liant K3 attractive et cosmologie : 2402.08389 (WGC sur K3×K3 : aucune occurrence d'« attractive
  K3 », « dark energy », « quintessence », « cosmological constant »), 2506.03253 (l. 432), 2312.07611 (points « AK3 » d'un
  fourfold, l. 235–257 : arithmétique), 1904.06344 (l. 886–897 : K3 attractive pour un couplage de jauge 6D), 2304.06751 (voir
  B, ligne 9), 2512.20444, 2108.00021, 2408.00861, 2605.23900 (l. 1652), 1811.01959 (l. 900 : fibration « singular K3 » au sens
  géométrique), 2512.17095 (grep de « complex multiplication » sans résultat dans le texte extrait, bien qu'INSPIRE l'ait rendu).
- Non ouverts : 2405.20332, 2311.01536, 2212.03908, 2401.00470, 2011.04460, 2103.03088, 2009.11769, 1903.03608, 1902.00944,
  2303.13502 (titres hors sujet : limites à distance infinie, T-branes, classification de fibrations), et les thèses.

### (iii) F-théorie sur K3×K3, effets non perturbatifs, préfacteur dépendant de la structure complexe

Requêtes : « K3×K3 » dans le titre (7 résultats) ; ("K3 x K3") et Pfaffian et (M5 ou gaugino) et "theta function" (1, une
revue) ; "M5-brane instanton" et "K3 x K3" et "complex structure" (0) ; "attractive K3" et (gaugino ou instanton) (32) ;
"gaugino condensation" et "complex multiplication" (6) ; alphaXiv, une requête (12 résultats).

- **Touché, un seul :** Berglund–Mayr (A1.c ci-dessus) imprime le préfacteur comme forme modulaire d'un module de 7-brane
  fixé par le flux.
- **Kallosh–Kashani-Poor–Tomasiello, hep-th/0503138v2 (R3/)** : la dépendance existe mais n'est pas calculée — « Winst = T (zi )
  exp(2πiρ) . Here, T (zi ) is a complex structure dependent one-loop determinant » (l. 70–71) ; sur K3×K3, « instanton
  corrections are possible for a divisor on K3 × P1 » (l. 551–552). **NON-partiel** (même maillon que Görlich et al.).
- Görlich et al. (A1.b) : préfacteur A « depends on the expectation values of the frozen complex structure moduli », non donné.
- Aspinwall–Kallosh, Thm 5 et « The obvious next step should be to compute these instanton effects more explicitly » : déjà
  dans T1 (ligne 3d).
- Non touchés : Kerstan–Weigand 1205.4720v3, Bershadsky et al. hep-th/9703194v1, Witten hep-th/9604030v2, Kim 2301.03602v4,
  Saulina hep-th/0503125v3 (téléchargés, grep seulement : aucun n'évalue un préfacteur en un point CM ; Witten : pour beaucoup
  de X « the superpotential is identically zero », l. 48–50).

### (iv) Hétérotique sur K3×T², corrections de seuil aux points CM du T²

Requêtes : "threshold corrections" et "complex multiplication" (21) ; "threshold corrections" et "K3 x T2" et ("CM point" ou
"complex multiplication" ou Chowla) (1, un mémoire) ; "Chowla-Selberg" et (flux ou "moduli stabilization" ou threshold) (39) ;
alphaXiv, une requête (13).

- **Harvey–Moore, hep-th/9510182v2 (R3/)** : seuils en fonction de (T, U), éq. (A.32) « −2 log \|j(T ) − j(U )\|² − 2 log
  \|η(T )η(U )\|^{2c(0)} » (l. 2615) ; symétries accrues : « a double intersection at the points T = U = i and a triple
  intersection at T = U = ρ » (l. 1277–1278), « enhanced SU (2) × SU (2) or SU (3) gauge symmetry » (l. 1802). Aucune
  évaluation en un point CM, aucun potentiel. Lerche–Stieberger hep-th/9910207v1 dit la même chose (l. 167).
- **Aucune source trouvée** où une correction de seuil hétérotique sur K3×T², évaluée en un point CM, alimente un potentiel de
  modules. Rappel de T1 (GIU 1812.06520v2, l. 380–382, relu) : « since the K3 moduli belong to hypermultiplets, they cannot
  appear in the threshold correction ».
- Les potentiels invariants modulaires de la famille Font–Ibáñez–Lüst–Quevedo (orbifolds N = 1) sont le seul endroit où un
  seuil alimente un potentiel ; T1 les a lus (piste 4) ; s'y ajoutent King–Wang, Wang–Yanagida, Novichkov et al.,
  Hernández-Segura et al. (ci-dessus). Tous concernent un module de Kähler ou de structure complexe **d'un tore d'orbifold,
  non fixé par un flux**, et l'inflation ou la saveur.

## A3. Le verdict, dans sa forme la plus ferme honnête

**Le verdict de T1 tient : « aucun trouvé ».** Forme ferme, en quatre constats, chacun limité à ce qui a été lu (T1 : 43
articles ; R3 : 28 articles de lacune lus de façon ciblée, une vingtaine d'autres ouverts par passages, 56 requêtes) :

1. **Aucune source lue n'imprime une quantité de cosmologie tardive comme fonction de T(X), de son discriminant, de son corps
   CM ou de sa classe** — ni pour K3×K3 avec flux, ni pour un autre cadre contenant une K3 attractive.
2. **Dans chaque source lue qui produit un w(z) ou une échelle d'énergie noire, le champ qui roule est un champ que le flux ne
   fixe pas** (module de Kähler, axion, position de brane, dilaton), et l'échelle, la condition initiale ou W₀ sont posés à la
   main (2610.36064 l. 1997–1998, 2729–2730 ; 2607.20613 l. 1904 ; 2604.16281 l. 1123–1124 ; 2503.19428 l. 24–25, 59–61 ;
   1909.08625 l. 667–669). La structure complexe, seule porteuse de l'arithmétique de T, y est « fixée par le flux et
   intégrée » (2607.20613 l. 1690–1691).
3. **Dans chaque source lue où l'arithmétique de T est imprimée, il n'y a pas d'échelle** : vides de Minkowski ou W = 0,
   volumes non fixés, ou horizon de trou noir (AK, BKW, KW, DRS, Tripathy–Trivedi, ADFL, Israël et al., Moore).
4. **Les auteurs le disent eux-mêmes**, à quatre endroits indépendants : Moore, « The main open question … is whether the
   arithmetic of these varieties has any important physical significance » (T1, ligne 5g) ; Braun–Valandro, modularité des
   vides « fascinating to explore » (l. 1474–1480) ; Hernández-Segura et al., « It does not determine the very small absolute
   scale required for dark energy » (l. 1251–1252) ; Bernardo et al., « it would be interesting to see how to explicitly fix …
   the Kähler deformations » sur le K3×K3 de Kanno–Watari (l. 293–294).

Ce que ce verdict **n'est pas** : une preuve d'absence dans la littérature. Il porte sur arXiv/INSPIRE, sur des lectures
ciblées et non intégrales, et quatre références anciennes n'ont pas pu être obtenues (A1.d).

### La chaîne imprimée la plus proche (une seule), maillon par maillon

T1 donnait trois « plus proches ». Après lecture de Berglund–Mayr, la plus proche est celle-ci, parce que c'est la seule où
chaque étape jusqu'à un terme du potentiel des modules de Kähler est imprimée pour K3×K3 :

| # | maillon | statut | source, endroit |
|---|---|---|---|
| 1 | flux G de type (2,2) sur K3×K3 ⇒ les deux K3 sont attractives ; condition arithmétique sur les deux formes | **L** | AK, hep-th/0506014v1, éq. (20)–(25), Thm 3 (T1, ligne 1a) |
| 2 | sur ces vides, la valeur du superpotentiel de flux est nulle | **L** | BKW, 1401.5908v1, l. 1771 (T1, ligne 1b) |
| 3 | des instantons existent sur K3×P¹ ⊂ K3×K3 et donnent W_inst = (préfacteur) · e^{2πiρ} ; le préfacteur dépend de la structure complexe | **L** | KKT, hep-th/0503138v2, l. 70–71, 551–552 ; Görlich et al., hep-th/0407130v2, l. 602–603 |
| 4 | ce préfacteur est une forme modulaire explicite (E₄E₆/η²⁴ ou E₄/η¹²) d'un module de 7-brane t₁ ∼ U fixé par le flux | **L** (développement, « valid up to O(Q2 , q21 ) », l. 1051) | Berglund–Mayr, hep-th/0504058v2, éq. (5.5), note 24, l. 1192–1193 |
| 5 | la valeur de t₁ est celle que fixe T(X) | **absent** | aucune source ne relie le t₁ de Berglund–Mayr au réseau transcendant ; BKW éq. (95) donne un dictionnaire dans un autre repère (T1, ligne 5h) |
| 6 | le préfacteur est évalué en un point CM | **absent** | aucune source lue ; (5.5) est un développement en q₁ |
| 7 | avec W₀ = 0, le minimum existe | **L, négatif** | Berglund–Mayr §7.2 : ces vides « are unstable against decompactification » (l. 1887–1888), sauf dynamique infrarouge forte (l. 1946–1949) |
| 8 | relèvement vers une énergie du vide positive | **L comme possibilité** (« may lift »), **absent** comme vide exhibé | Berglund–Mayr l. 591–592 ; §7 « preliminary » |
| 9 | énergie du vide ⇒ (w0, wa) distinguant deux candidats | **absent** | aucune source ; une constante donne le même point au juge (C, déjà dit par T1) |

*Remarque (C, lecture de ma part, sans évaluation sur un candidat).* Les deux formes modulaires du maillon 4 sont de celles
dont une autre source rappelle les zéros : « E4 (ω) = 0 = E6 (i) » (2611.23381v1, l. 75). Aucune source ne dit que (5.5) vaut
hors de son régime de développement, ni où se trouve t₁ pour une K3 donnée. Je ne le dis pas non plus ; je signale seulement
que c'est l'endroit où une lecture future devrait regarder.

**Ce qui change par rapport à T1 :** la formule de Moore (3.107), que T1 plaçait en tête, reste la seule où les coefficients
des deux formes entrent dans une échelle de vide, mais elle exige G⁽⁴'⁰⁾ ≠ 0, absent du recensement. La chaîne ci-dessus part
des vides du recensement (W₀ = 0) ; elle est plus longue en maillons imprimés, et son maillon 7 est **négatif**.

---

# Partie B — quel juge pourrait lire l'arithmétique de T ?

## B1. Tableau des quantités dont une source imprime une dépendance arithmétique

« Discret » = oui/non ou entier, décidé par l'arithmétique. « Continu » = nombre réel qu'une mesure pourrait en principe
borner. « Prise » = prise observationnelle ou expérimentale.

| # | quantité | source, endroit | dépendance imprimée | discret / continu | juge qu'il faudrait | prise | tier |
|---|---|---|---|---|---|---|---|
| 1 | aire d'horizon / entropie d'un trou noir BPS (K3×T², N = 4) | Moore, hep-th/9807087v3, éq. (3.8), l. 1147–1157 (T1/) ; hep-th/9807056v2, l. 233–234 | A(γ)/4π = \|Z∗\|² = √(−D(γ)) (formule affichée, recollée par moi depuis la couche texte) ; « the near-horizon metric of black holes and strings only depends on the discriminant » (l. 1148–1149) : le discriminant seul, pas la classe | continu, mais fonction d'un entier fixé par les charges | un catalogue de trous noirs BPS extrémaux d'une supergravité N = 4 | **non** (aucun tel objet observé ; ce n'est pas un trou noir astrophysique) | L |
| 2 | nombre de trous noirs U-inéquivalents de même aire | Moore, éq. (3.17)–(3.18), l. 1250–1258 ; Denef–Douglas, hep-th/0404116v2, l. 1679–1682 (R3/) ; `WhichK3.lean` (`moore_vs_hurwitz`, `most_attractive`) | « N (D) = h(D) » ; « N (D) = Σ h(D/m²) » | discret (entier) | — | **non** ; mathématique pure | L |
| 3 | dégénérescences de dyons 1/4-BPS | Dabholkar–Murthy–Zagier, 1208.4074v2, l. 244–254, 2027 (R3/) ; Kachru–Tripathy, 1705.06295v1, l. 23–25 ; Benjamin et al., 1807.00797v3 | coefficients de Fourier donnés par « class numbers of imaginary quadratic fields » ; « depends only on the integral charges and not on the moduli » | discret (entiers) | — | **non** ; mathématique pure | L |
| 4 | spectre de masses BPS aux points attracteurs (dual hétérotique 8D ; modèle FHSV) | Moore, hep-th/9807087v3, éq. (10.18), l. 3225–3233 ; §5, l. 1623–1730 ; hep-th/9807056v2, l. 280–282 | M² = ½(n²p² + 2mn p·q + m²q²) (formule affichée, recollée) : « norms of ideals in the ideal class associated to 2Qp,q » — **la classe de T, pas seulement D** | discret (ensemble d'entiers, à une constante près) | spectroscopie d'états de cordes | **non** (masses à l'échelle des cordes) | L |
| 5 | rationalité de la CFT de la surface d'univers | Moore, l. 3171–3172 ; Gukov–Vafa, hep-th/0203213v2, l. 641–643, 947, 1476 ; Hosono–Lian–Oguiso–Yau, hep-th/0211230v3, l. 55–56 (R3/) ; Israël et al., l. 2641–2643 | « heterotic compactification on RCFT's corresponds to IIB compactification on attractive K3 surfaces » ; « CFT is rational if (and only if) both τ and ρ take values in the same imaginary quadratic field. The discriminant of this field gives the dimension of the chiral ring. » | discret (oui/non ; un entier) | — | **non** ; propriété de surface d'univers ; Gukov–Vafa notent que ces points sont denses pour K3 (l. 1476) | L |
| 6 | existence d'un flux supersymétrique à W = 0 | AK Thm 3 (T1, 1a) ; Kanno–Watari 1705.05110v2 (T1, 1d) et 2012.01111v3 éq. (46) (T1, 1e) ; DeWolfe et al. (T1, 5b) ; Schimmrigk, l. 750–751 ; Furuta et al., l. 331 | condition sur le produit des discriminants / sur le corps réflexe / sur le corps d'endomorphismes | discret (oui/non) | — | **non** | L |
| 6′ | conséquence annoncée de 6 : gravitino léger, « petite constante cosmologique » | Kanno–Watari, 2012.01111v3, l. 136–137 et note 4, l. 170–173 **[relu]** ; Kidambi–Okada–Watari, 2205.10299v2, l. 128–134 | « an attractive phenomenology idea for the small value of the cosmological constant » ; la note 4 ajoute « with an extra assumption on Kähler moduli vev » | discret (⟨W⟩ = 0 ou non) : identique pour tous les points CM qui satisfont la condition | — | **non** : ne distingue pas deux points CM entre eux | L pour la phrase ; C pour tout usage |
| 7 | charge de tadpole du flux, nombre de vides | AK éq. (25) et Table 1 ; BKW Fig. 1 / Table 2 (T1, 2a) ; DeWolfe et al. éq. (4.46), (4.53)–(4.55), l. 1417, 1968 ; Grimm–van de Heisteeg (T1, 5d) ; Furuta et al., l. 608–609 | entiers ; décomptes par nombres de classes | discret | une mesure sur les vides, qui n'existe pas | **non** ; DeWolfe et al. : « a long and rather tenuous chain of reasoning » (l. 3226–3227) | L |
| 8 | valeurs propres de masse des modules de structure complexe | Kanno–Watari, 2012.01111v3, l. 1655–1659 ; **et l. 1887–1890 [relu]** ; BKW, l. 1769, note 33 (T1, 3b) | « the (n − 2) Dirac mass eigenvalues (all the values in Q) » (couche texte ; ℚ̄ sur l'image d'après T1), avec n = rang de T_X ; **mais** « there is no moduli fluctuation fields within D(T_X⁽¹⁾) × D(T_X⁽²⁾), which is when both X⁽¹⁾ and X⁽²⁾ are attractive » | continu (nombres algébriques), dépend aussi du flux | une borne sur des masses de modules lourds | **non** : pour deux K3 attractives l'énoncé de KW est vide (n − 2 = 0) ; les masses des 20 + 20 autres déformations (BKW) dépendent de γ et de volumes non fixés ; le registre v0 n'applique aucune borne de masse (`REGISTER.md` §5) | L |
| 9 | groupe de jauge des 7-branes, son rang | Braun–Fraiman–Graña–Lüst–Parra de Freitas, 2304.06751v1, l. 36–44, Table 3 l. 1094–1100 (R3/) ; Bena et al., 2103.03250v1, l. 1059–1060 ; Font et al., 2007.10358v2, l. 832–842 ; BKW | « the minimal rank of the left-over non-abelian gauge group for all flux configurations within the tadpole bound » ; tableau par T_S ; « all simple ADE Lie algebras of rank ≤ 18 appear » | discret (algèbre de Lie, entier) ; dépend de T **et** du choix de fibration | le groupe de jauge observé | **en principe oui, en pratique non** : « we cannot even hope to obtain a semi-realistic model of low-energy physics » (Braun–Watari, 1408.6156v2, l. 52–55, texte sur deux colonnes) ; « all the 7-branes are parallel, so that quarks and leptons are not generated » (1410.7522v1, l. 1817–1818) | L |
| 10 | symétrie de jauge accrue aux points T = U = i, ρ (hétérotique sur K3×T²) | Harvey–Moore, hep-th/9510182v2, l. 1276–1279, 1802 (R3/) | « SU (2) × SU (2) or SU (3) » | discret | — | **non** (théorie N = 2) | L |
| 11 | corrections de seuil / couplages de jauge fonctions de (T, U) | Harvey–Moore, éq. (A.32), l. 2615 ; GIU (T1), l. 380–382 | fonctions modulaires de T, U ; jamais évaluées en un point CM ; les modules de K3 n'y entrent pas | continu | unification des couplages | **non imprimée** pour K3×T² ; la dépendance en T(X) est **absente** par construction (hypermultiplets) | L |
| 12 | couplage et angle θ du graviphoton, threefolds **rigides** à multiplication complexe | Cecotti–Vafa, 1808.03483v1, l. 265–268, 279–280, 290–294 **[lu par moi]** (R3/) | « θ = π in the very special case that Calabi-Yau has complex multiplication » ; « τ = (1 + √−d)/2 » ; « only finitely many values of the fine structure constant α = 1/Im τ are expected to be quantum consistent » | continu (un couplage), fixé par d | une mesure de α et de θ dans un univers N = 2 sans multiplets vectoriels | **hypothétique seulement** : « If we lived in a world with N = 2 supergravity coupled to hypermultiplets and no vector multiplets » (l. 290–291). Threefold, **pas K3** ; transposition à une K3 : absente | L ; C pour tout rapprochement |
| 13 | échelle des espèces, « point désert » | van de Heisteeg–Vafa–Wiesner–Wu, 2310.07213v2, éq. (3.24)–(3.25), l. 883–885 ; l. 3024–3028 (R3/) ; 2212.06841v1, l. 713–715 | valeurs **différentes aux deux points fixes**, imprimées : « Λs (τ = ρ) ≈ 0.756 » et « Λs (τ = i) ≈ 0.754 » (IIB en 10D, τ = axio-dilaton) ; calcul exact « whenever τ lies in an imaginary quadratic field » | continu | une mesure de la coupure de gravité quantique | **non** ; et τ est l'axio-dilaton, pas T(X) : lien **absent** | L ; C pour tout rapprochement |
| 14 | forme d'un potentiel invariant modulaire aux deux points fixes ; hiérarchies de masses de fermions | King–Wang, 2405.08924v3, l. 192–196, éq. (11) l. 236 ; Novichkov et al., 2201.02020v2, l. 605–608, 646–648 ; Wang–Yanagida, l. 15–16 ; GIU et Leedom et al. (T1, 4c–4d) | minimum ou selle selon le point fixe et selon un paramètre libre A ou des entiers (m, n) | mixte | CMB (n_s, r) pour l'inflation ; masses et mélanges des fermions pour la saveur | **oui pour ces modèles, mais hors sujet** : inflation = hors champ du juge (`REGISTER.md` §2) ; saveur = aucun jeu de données dans la boucle ; le module est celui d'un tore d'orbifold, non fixé par flux ; lien vers T(X) **absent** | L ; C pour tout rapprochement |
| 15 | préfacteur d'instanton, forme modulaire d'un module fixé par le flux | Berglund–Mayr, éq. (5.5) ; Görlich et al., l. 602–603 ; KKT, l. 70–71 | voir A3, maillons 3–4 | continu | aucun directement ; entrerait dans une énergie du vide | **non** | L |
| 16 | position du tore hétérotique dual | BKW éq. (95)–(96) (T1, 5h) ; Israël et al., éq. (6.2), l. 2630–2635 | τ et vol(T²) fonctions des entiers de la forme | continu, fixé par les entiers | — | **non** (ce n'est pas une observable ; dépend du repère) | L |
| 17 | croisements de niveaux du laplacien aux points CM | Ahmed–Ruehle, 2304.00027v1, résumé l. 26–30 (T1/) | « at points … where Laplacian eigenmodes cross, the torus has complex multiplication » ; K3 quartique : numérique | discret (motif de dégénérescence) | spectroscopie de Kaluza–Klein | **non** | L |
| 18 | échelle d'une constante cosmologique AdS | Moore, hep-th/0401049v4, éq. (3.107) (T1, 1c) | coefficients des deux formes **et** entiers de flux ; « dense in ℝ » si les corps diffèrent | continu | — | **non** (signe négatif, flux absents du recensement) | L |
| 19 | modularité, valeurs L | Kachru–Nally–Yang (T1, 5e) ; Schimmrigk, l. 494–496 ; Candelas et al. (T1, 5f) | forme de poids trois attachée à T ; valeurs L dans une aire de trou noir (threefolds) | continu pour les valeurs L | — | **non** ; « a clear goal for future work » (T1, 5e) | L |

**Mathématique pure, sans aucune prise :** lignes 2, 3, 5, 6, 7, 17, 19. **Physique mais inobservable :** lignes 1, 4, 8, 10, 13,
15, 16, 18. **Avec une prise, mais sans lien imprimé vers T(X) d'une K3 :** lignes 12 (hypothétique) et 14. **Avec un lien vers T
et une prise de principe, mais discret et dans une théorie sans matière chirale :** ligne 9.

## B2. Réponse à la question aux trois conditions

*Existe-t-il une quantité imprimée qui (i) dépende de l'arithmétique de T, (ii) ne soit pas un invariant discret fixé
d'avance, et (iii) ait une prise observationnelle ou expérimentale ?*

**Non. Je n'en ai trouvé aucune.** C'est le résultat.

Ce que chaque combinaison de deux conditions donne, dans ce qui a été lu :

- **(i) et (ii), sans (iii)** : l'aire d'horizon √(−D) (ligne 1) ; les valeurs propres de masse dans ℚ̄ (ligne 8, mais vide
  pour une paire de K3 attractives, d'après Kanno–Watari eux-mêmes) ; le préfacteur d'instanton (ligne 15) ; la position du
  tore dual (ligne 16) ; l'échelle AdS de Moore (ligne 18). Aucune n'est lisible par un jeu de données existant ou concevable
  à court terme.
- **(i) et (iii), sans (ii)** : le groupe de jauge (ligne 9). C'est un invariant discret, et les sources disent que K3×K3 ne
  peut pas porter un modèle semi-réaliste.
- **(ii) et (iii), sans (i)** : les potentiels aux points fixes modulaires et la saveur modulaire (ligne 14), la quintessence
  axionique (2610.36064). Le module en jeu n'est pas la structure complexe d'une K3, et aucune source ne le relie à T(X).
- **Le plus près des trois à la fois, mais hors K3** : Cecotti–Vafa (ligne 12). Un couplage y est fixé par le discriminant
  d'un corps CM — pour un threefold rigide, dans un univers N = 2 que les auteurs disent hypothétique.

*Conséquence pour le niveau 2 du critère (C, lecture de ma part).* La condition 1 du niveau 2 de `SELECTOR.md` §3 demande une
couche T « in which the arithmetic of the transcendental lattice enters », épinglée à une source. Après T1 et R3, aucune
source ne fournit une telle couche pour le juge (w0, wa), et aucune n'en fournit une pour un autre juge existant. Le niveau 2
ne peut donc être évalué par aucun juge que la littérature lue permette de construire sans ajouter une étape de notre main.
Dire cela dans le critère est un constat ; proposer un juge serait une autre tâche, qui n'est pas faite ici.

---

# Ce qui, dans le brief ou dans T1, s'est révélé inexact ou trop large

1. **Brief : « Berglund–Mayr hep-th/0504058 [a pinned copy exists in the repo's `docs/literature/`] ».** Le `MANIFEST.md` en
   épingle le sha256 (l. 83, addendum du 2026-11-29), mais l'addendum dit que ces PDF ne sont « NOT stored in the repo », et
   `git ls-tree` ne trouve aucun fichier de ce nom. Le PDF retéléchargé ce jour a le sha256 du MANIFEST (`ee3b5827…`).
2. **Brief : « moduli mass matrices with eigenvalues in ℚ̄ (Kanno–Watari 2012.01111) » comme quantité pour une K3 attractive.**
   L'énoncé porte sur (n − 2) valeurs propres avec n = rang de T_X ; pour deux K3 attractives, Kanno–Watari écrivent qu'il
   n'y a « no moduli fluctuation fields » dans cet espace (l. 1887–1890). **T1 est trop large au même endroit** : sa phrase
   « L'arithmétique de T entre donc bien dans les rapports de masses des modules de structure complexe » (piste 3) ne vaut,
   chez KW, que pour des K3 de type CM avec rang T > 2 ; pour les candidats attractifs il ne reste que la phrase de BKW
   (l. 1769), qui n'imprime aucun rapport.
3. **T1, ligne 1e** cite « ℚ̄ » ; la couche texte de `paper.txt` donne « Q » (l. 1658), la barre étant perdue. T1 dit l'avoir
   contrôlé sur image ; je ne l'ai pas recontrôlé.
4. **Brief : « Koyama–Tachikawa–Watari » sans titre.** Le titre imprimé de hep-th/0311191v3 est « Supergravity Analysis of
   Hybrid Inflation Model from D3–D7 System ».
5. **Brief : GKP comme article à ouvrir pour K3×K3.** GKP ne contient aucun exemple K3×K3 (grep ; exemple F-théorie = fibration
   elliptique sur une quartique, l. 946–954 d'après le sous-agent).
6. **T1, verdict, « le plus proche » n° 1.** La formule de Moore (3.107) n'est plus la chaîne la plus proche une fois
   Berglund–Mayr lu : voir A3. Ce n'est pas une erreur de T1, c'est l'effet d'un article qu'il n'avait pas.
7. **T1, §5 : « la référence [26] d'Anchordoqui et al. » non identifiée.** C'est arXiv:2503.19428 (T1/2506.02731v2,
   l. 1090–1091) ; lu, sans effet.
8. **Brief : « enhanced gauge symmetry and its rank at CM points of the heterotic dual (Narain) ».** Pas de source « Narain »
   lue ; ce qui est imprimé l'est dans Harvey–Moore, Font et al. et Moore §10 (lignes 9–10 du tableau).

# Non lu / non vérifié

- **Lecture ciblée, jamais intégrale.** Aucun article n'a été lu d'un bout à l'autre. Les sections non lues de chacun des 28
  articles de lacune sont listées dans `r3_scripts/gap_group1.json` et `gap_group2.json` (champ `not_read`) ; entre autres :
  Berglund–Mayr §6 et l. 660–700, 800–836 ; Lüst et al. §4–§6 ; Tripathy–Trivedi §5–§8 ; Braun–Valandro §3–§6 ; Gukov–Vafa
  §2–4, §6 ; Israël et al. §2–§5 ; Andriot et al. §2.1–2.2, §3.1, §4.3 ; Cicoli §2.
- **Lu par sous-agent seulement** (citations contrôlées par script, sens non relu par moi) : tous les articles de A1 sauf les
  passages marqués [relu]. Le contrôle par script garantit que la phrase est à la ligne dite, pas que le résumé du sous-agent
  est juste.
- **Formules sur deux colonnes** (King–Wang, Wang–Yanagida, Braun–Watari, Anchordoqui et al.) : lues dans une couche texte où
  les colonnes s'entremêlent ; seule King–Wang a été contrôlée sur image (par le sous-agent, p. PDF 3–4).
- **Images contrôlées par moi :** une seule page, Berglund–Mayr p. PDF 22 (éq. (5.5)). Toute autre formule vient de la couche
  texte et peut avoir perdu un exposant ou une barre.
- **Téléchargés, grep seulement :** 2402.08389, 2506.03253, 2512.20444, 2312.07611, 1904.06344, 2108.00021, 2408.00861,
  2605.23900, 1811.01959, 2512.17095, 2102.03205, 2204.06506, 1205.4720, hep-th/9703194, hep-th/9604030, 2301.03602,
  hep-th/9910207, hep-th/0503125, hep-th/0201028, hep-th/0307049 (un passage), 1807.00797 (résumé).
- **Résultats de recherche non ouverts :** listés en A2 (i) et (ii). En particulier 0711.4547, hep-th/0509112, hep-th/0510024
  (attracteurs et vides de flux), 2607.05488, hep-th/0404257, hep-th/0303194.
- **Non obtenus :** Cvetič et al. 1991, Dixon–Kaplunovsky–Louis 1991, Shioda–Inose 1977, Livné 1995.
- **Non vérifié :** que le t₁ ∼ U de Berglund–Mayr corresponde à un module que T(X) fixe (maillon 5, absent) ; le domaine de
  validité de (5.5) ; toute affirmation des sources elles-mêmes ; les lignes de T1 que je cite « via T1 » sans les avoir
  relues (lignes 1a, 1b, 1c, 1d, 2a, 3b, 3d, 5b–5h de son tableau), à l'exception de Moore éq. (3.8), (3.17)–(3.18),
  §10.3, de Kanno–Watari l. 1655–1659 et de GIU l. 380–382, relus ce jour.
- **Recherche :** INSPIRE et alphaXiv seulement ; pas de MathSciNet, pas de Google Scholar, pas de livres.
- **Relecture :** producteur = vérificateur pour les parties A2, A3 et B. Aucun second lecteur humain.

## Annexe A — sha256 des PDF téléchargés pour R3 (écrits par script, `r3_scripts/fetch.sh`)

Comparaison avec `docs/literature/MANIFEST.md` : hep-th/0504058 (Berglund–Mayr) et hep-th/0211230 (Hosono–Lian–Oguiso–Yau)
identiques aux lignes du MANIFEST (addendum du 2026-11-29). Les sha256 des 43 PDF de T1, réutilisés tels quels, sont dans
l'annexe A de T1.

```
ee3b58270d424ab57397238f5b6f17f8b9e46a51a92a7b3e5acc428c916a9ecd  arXiv:hep-th/0504058v2  2026-12-08  lines=2408
7ce0b3ce1a3d3dea83774f7395ea90415bc033424814ad0b4896bc856f03cd4c  arXiv:hep-th/0311191v3  2026-12-08  lines=996
c240246a21aa75108341f8d1d4ae2675d43b3e039fb799ff748598801ddae7cb  arXiv:hep-th/0203019v2  2026-12-08  lines=1457
9369d2e45c26442a7f1ec5003db81ac05f5024c1464e20c1c6dc56c80e03fd7a  arXiv:2611.37441v1  2026-12-08  lines=555
094d59f6c15d688864f8ab88a4b7008027a377e1655d032e0c2c5ac32c886fd4  arXiv:0807.2317v1  2026-12-08  lines=322
245005071b762ecc8ad68107d7c14da939553a7927f817fc379bc66c8620ebd7  arXiv:2212.02533v1  2026-12-08  lines=2696
7260e103bdfb71d9f06d727f88432a789efcaee9ddcd2fde5cff30521f670213  arXiv:1208.4074v2  2026-12-08  lines=8028
edb782437bf685665efb0e5458efafa42b2a7146a5041847ef23631a98a09a82  arXiv:hep-th/9510182v2  2026-12-08  lines=3133
9900183e750158947e7ae60df58962478c0dc73cdb5e54bf57afe9ae3b86dc3b  arXiv:hep-th/0307049v3  2026-12-08  lines=1922
49e3df4e825b21b53eba556003be50a51ece4eb23136285c8f3ed14eff41d164  arXiv:hep-th/0404116v2  2026-12-08  lines=2550
dd920afe3c2218f0e187c851f4fff25f9d28619eaa4e96f228b6c309ebad8e06  arXiv:2606.19440v1  2026-12-08  lines=2711
019e002da9b5ba007f1f35252f0d8a36e73897e298b7bfdc66b5e7495eadd9eb  arXiv:1410.7522v1  2026-12-08  lines=2066
dcd2f65e712755e7d284b74318b43159687c197305c21c398ce13354724d089b  arXiv:2104.10186v1  2026-12-08  lines=743
b1218bd03c0f5957d86062315237f484fc8d4993555a0d73ced209143211f710  arXiv:0706.2502v1  2026-12-08  lines=1066
2450edf7f80e73dd59e61a68edd4adbef869f262815f7ccbbdb541ddf9747c25  arXiv:2611.23381v1  2026-12-08  lines=2035
16c4e3d093baa6b03f019fe2db309e5ecb79687c7190bc6fd24a3bfe3cb21e6f  arXiv:2605.23900v2  2026-12-08  lines=2524
2ea0fb79625593475d235a39a6e2932cdca71423828332e57b63f67e1e7204ee  arXiv:1811.01959v3  2026-12-08  lines=3131
43cac34daa67109270795ed473dfd43d2b3cfd6e8cc7ba7669020c8509969564  arXiv:hep-th/0211230v3  2026-12-08  lines=2521
420b32db69fa997c15673346357563bf061b3975f45be15453d029fc3db5301d  arXiv:1408.6156v2  2026-12-08  lines=318
a8bb38399f5e80e4411b5ad55072f8200784648c8233bc7c4e7b4de0d542c416  arXiv:hep-th/0503125v3  2026-12-08  lines=415
a919c6e230849e45d98d1bb02c66176ec4d1de31a84f5556102842d2120af5f1  arXiv:hep-th/0503138v2  2026-12-08  lines=657
e2d6608d8071a69b19c57121accc9aafcd940212a55073398d683ec228ea68d5  arXiv:2212.06841v1  2026-12-08  lines=1463
a33cce68da320b222518120197521243295d54a19c4b1164acd2e75b424f6b3d  arXiv:2310.07213v2  2026-12-08  lines=3546
0062c002f9c1d255b09f28ec37c08ee0bd0582b0fde92e077fe288579b6e2ced  arXiv:hep-th/0201028v2  2026-12-08  lines=2194
9a1a4283143622ab2b2d48867c582b3c336b483889f1b6b77bddbf96393c65bd  arXiv:1705.06295v1  2026-12-08  lines=235
f0ed8773e8141e73db518e31adefdf408b78dedd4e7b1b1c5060720c5efce12d  arXiv:1807.00797v3  2026-12-08  lines=1075
dbdd161013b958496c9515e63df290f27a2574f84d179bab04ed75866bb0f2a7  arXiv:2108.00021v2  2026-12-08  lines=2556
3416bcb0daedc1b9885774db7dc15a10d2121cdceb8df4479e243700141bbcfc  arXiv:2205.10299v2  2026-12-08  lines=3213
c5cb0263c90ec12ee907d1d119b215713716d9921fc25ce414cb2367828623e8  arXiv:2408.00861v1  2026-12-08  lines=4961
8d61d326623854496aba77ab811b6d8cf852f66886c95bd1d1f4eefca4725895  arXiv:2409.10003v1  2026-12-08  lines=18994
18b6bd59799296985ad9d8368f7a5800b4877501b8fdb954c75760ad9d240127  arXiv:2512.17095v1  2026-12-08  lines=12409
f85e9c17e602bf6c93a37be74efc80f514aeaeec273b30ca3bd4ec99c7836893  arXiv:2402.08389v1  2026-12-08  lines=3621
9580a8d7e6d785c6da9a02bb76df38ed7a509f477e3617f679ca58bea0475085  arXiv:2506.03253v2  2026-12-08  lines=4355
2acc44cfd7ec8349cc712c567ccc617205e6a615489ec5b60f28bfafde16769c  arXiv:2512.20444v1  2026-12-08  lines=6780
30d106a839299a68aacb49974790761eadde22c1d562d72b6ec94757306b1515  arXiv:2304.06751v1  2026-12-08  lines=1893
16f26795951548455e91687956de503dda74a39d54e7a59c6aa5ef880a95dad7  arXiv:2312.07611v3  2026-12-08  lines=5226
d0ae7b8c2ccb09b80fb61bc1508adf8485c1add29a24c7e13b08acde4cb25260  arXiv:1904.06344v2  2026-12-08  lines=1627
05b53732ce9eb9b34de8d4c80d425ec9e67fba3b0b66ad8a7b62d2dbca4f7fe6  arXiv:1205.4720v3  2026-12-08  lines=2643
ce61843faa3b4d80edab27795a3d0e0cf29c20c570ccb206cc328b4380be8420  arXiv:hep-th/9703194v1  2026-12-08  lines=715
4c35bafca3ad315554a9406504944d242423773fd6b5207328ae5c0a790c20b6  arXiv:hep-th/9604030v2  2026-12-08  lines=843
9711f73924f18458a21f3d8978f172c0c1a34f2e0e3dff2312d7f854bd05d3f7  arXiv:2301.03602v4  2026-12-08  lines=926
604b297e91677fbaf0fac2cfe67b38185e0f288428de0bbd57bb1c712c781c28  arXiv:hep-th/9910207v1  2026-12-08  lines=1558
1a60b7fb2af4864076076e460ca1c30b8f11e3d80f2dd47132eed8cd3674cd0b  arXiv:2007.10358v2  2026-12-08  lines=6295
dba8a3d248b84f87189582192030b99bd5d9b093a491d33decb974d14469af7a  arXiv:1808.03483v1  2026-12-08  lines=364
96aba17ee63eb7d6c02008222aa20bb8cd07575491a6280fa058fe592a49a483  arXiv:2102.03205v3  2026-12-08  lines=3975
f1730efd78593ebcf1686cf03c434830428c83e3ffc0b7561158f5cf2f1ce870  arXiv:2204.06506v1  2026-12-08  lines=2562
f8be3d759c408aaaa7c6ed70572d9fca777a89aa09760d876be0fbb86a4cf74b  arXiv:2503.19428v3  2026-12-08  lines=630
```

Scripts et journaux (hors dépôt) : `/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/r3_scripts/` —
`fetch.sh` (téléchargement, conversion, sha256), `inspire.py` et `recid.py` (requêtes), `search/` (53 résultats de requêtes),
`gap_group1.json` et `gap_group2.json` (fiches de lecture des 28 articles, 218 citations), `verify_quotes.py` (contrôle des
218 citations : 218 concordent), `verify_mine.py` (contrôle de 105 citations tapées dans ce document, après correction de quatre numéros de ligne :
105 concordent, à la normalisation Unicode et aux césures de fin de ligne près).

---
*Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: couche texte (`pdftotext -layout`) de 47 PDF arXiv
téléchargés ce jour (sha256 par script) et des 43 PDF de T1 ; 28 articles de lacune lus par deux sous-agents de lecture, leurs
218 citations recontrôlées par script (218/218) ; passages décisifs relus par l'auteur (marqués [relu]) ; une page contrôlée
sur image (Berglund–Mayr p. PDF 22, éq. (5.5)) ; fichiers du programme lus par `git show` ; aucun second lecteur humain |
Reviewed-by: T0 N*
