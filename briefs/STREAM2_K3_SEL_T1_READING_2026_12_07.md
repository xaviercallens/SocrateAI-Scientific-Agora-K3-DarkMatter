# K3-SEL-T1 — paquet de lecture : l'arithmétique de T(X) entre-t-elle dans une quantité que le juge lit ?

> **Note datée, 2026-12-08 (corrections en bande ; voir `briefs/STREAM2_SELECTOR_R3_T1_GAPS_AND_JUDGES_2026_12_08.md`).**
> 1. **Piste 3 (lignes 1e et 3b du tableau).** L'énoncé de Kanno–Watari sur des valeurs propres de masse dans ℚ̄ ne
>    s'applique pas quand les deux K3 sont attractives : « there is no moduli fluctuation fields » dans ce cas
>    (arXiv:2012.01111v3, l. 1887–1890). Il ne porte donc pas sur les candidats du programme.
> 2. **« Le plus proche » (§3).** Après lecture de Berglund–Mayr (hep-th/0504058v2), la chaîne imprimée la plus proche
>    passe par un préfacteur d'instanton ; elle remplace Moore (3.107). Dans le tableau de R3 §A3, les maillons 5, 6 et 9
>    sont absents, le maillon 7 est imprimé négatif (vides instables) et le maillon 8 n'est imprimé que comme possibilité.
> 3. **La « réf. [26] »** citée sans identifiant est arXiv:2503.19428 ; lue par R3, sans effet sur le verdict.
> Le verdict « aucun trouvé » est inchangé.

**Date :** 2026-12-07 · **Pour :** T0 (propriétaire) · **Statut :** paquet de lecture K3-SEL-T1 (décision D45′). Aucun calcul, aucune
formule nouvelle. Les PDF lus ne sont pas dans le dépôt et ne sont pas épinglés dans `docs/literature/MANIFEST.md` ; leurs sha256
sont en annexe A. Trois citations ont été relues par le coordinateur (BKW l. 1770, Moore l. 2484–2486, AK l. 518–520).
**Question posée :** la littérature publiée contient-elle une chaîne qui fait entrer l'arithmétique du réseau transcendant
T(X) d'une surface K3 attractive (ρ = 20) dans une quantité à quatre dimensions lisible par une vraisemblance de cosmologie
tardive, pour M-théorie sur K3×K3 avec flux G ?
**Lu à :** K3-DarkMatter `origin/main` = `b320b3d` (+ brief sur `origin/stream2/selector-freeze-options-2026-12-07`) ·
DualScaleSimulator `origin/main` = `34412f1` · LeanMaster `origin/main` = `7975824`.

## 0. Conventions de ce document

- **Sources.** 43 PDF arXiv téléchargés ce jour dans `/mnt/disks/disk-socrateai-local-1/k3_sel_t1_papers_2026_12_07/papers/<id>/paper.pdf` (copie hors dépôt, sur le disque de données), convertis par `pdftotext -layout`.
  Les numéros de ligne (« l. ») renvoient à `paper.txt` du même dossier ; « p. PDF » est la page du fichier PDF (comptée par
  les sauts de page de l'extraction), pas la pagination imprimée. Les sha256 sont écrits par script (annexe A) ; dans le
  tableau seuls les 16 premiers caractères figurent.
- **Tiers.** **L** = imprimé dans la source, lu à l'endroit indiqué. **C** = conjecture ou lecture de ma part. Tout lien
  entre une quantité d'une source et (w0, wa) qui n'est pas imprimé est **C** et marqué « lien manquant » ; il n'est pas
  comblé.
- **Aucun nombre sur X₃ ou X₄ n'est calculé ici.** Quand une source imprime un nombre, il est cité entre guillemets, en
  anglais, avec son emplacement. Aucune formule n'est évaluée sur un candidat.
- **Notation des sources.** Braun–Kimura–Watari écrivent `[a b c]` pour T = [[2a, b], [b, 2c]] (l. 601–605 de leur texte, p. PDF 12) et
  disent eux-mêmes « X[1 0 1] (also denoted by X4 in the mathematics literature) » (arXiv:1401.5908v1, l. 1536).

## 1. Tableau

Abréviations : AK = Aspinwall–Kallosh ; BKW = Braun–Kimura–Watari ; BHLV = Braun–Hebecker–Lüdeling–Valandro ; KW = Kanno–Watari ;
ADFT = Angelantonj–D'Auria–Ferrara–Trigiante ; GIU = Gonzalo–Ibáñez–Uranga.

| # | piste | source (arXiv, version, endroit, sha256) | ce que la source imprime | ce qui dépend de T, et comment | ce qui manque pour atteindre une quantité que le juge lit | tier |
|---|---|---|---|---|---|---|
| 1a | W₀ / gravitino | AK, hep-th/0506014v1, §2.2 éq. (20)–(25), Thm 3, l. 296–336 (p. PDF 7–8) · sha256 `b10e40cb107e68b5…` | G = Re(γ Ω₁∧Ω₂) est entier ssi « det(Q1 Q2) is a perfect square » ; ½G² = \|γ\|² det(Q₁Q₂)/(q₁² q₂²) = 24 | les deux discriminants (leur produit doit être un carré, donc même corps quadratique) et γ | aucune échelle 4D : ni W₀, ni masse, ni énergie du vide ; vides supersymétriques de Minkowski ; « all 20 such complex degrees of freedom remain undetermined by the fluxes » (l. 419–420) | L |
| 1b | W₀ / gravitino | BKW, 1401.5908v1, éq. (80)–(84), l. 1727–1775 (p. PDF 33) · sha256 `9f4971069fb5a7b3…` | W ∝ √(Q₁Q₂)[…] en fonction de τ₁, τ₂, γ ; puis « the vacuum expectation value of this superpotential vanishes » (l. 1771) | périodes τ_j ∈ ℚ(√−D_j) et γ ; mais la valeur dans le vide est nulle sur **toutes** les lignes du recensement (flux purement (2,2)) | W₀ = 0 pour chaque ligne, quel que soit T : pas de masse du gravitino venant du flux ; un W₀ ≠ 0 demande une composante (4,0)+(0,4), absente du recensement | L |
| 1c | W₀ / échelle du vide | Moore, hep-th/0401049v4, §3.8, éq. (3.90), (3.102)–(3.107), l. 2246–2440 (p. PDF 51–55 ; (3.107) vérifiée sur l'image de la p. PDF 54) · sha256 `ffe89f647217f796…` | pour S×S̃ (T⁴ ou K3) : \|Z(G)\|² = (aã/a′ã′)\|(x₁₁U − x₂₁)Ũ − (x₁₂U − x₂₂)\|² ; « the scale of the cosmological constant is, roughly speaking, governed by the value of the normalized period (3.90) with γ = G » | coefficients a, ã des deux formes, a′, ã′, U, Ũ dans les corps quadratiques, **et** les entiers de flux x_ij | (i) ne vaut que pour G⁴'⁰ ≠ 0, vide AdS obtenu « by including further quantum corrections » ; (ii) n'est pas une fonction de T seul ; (iii) si les deux corps diffèrent, les valeurs sont « dense in ℝ » (l. 2439–2440) ; (iv) signe négatif ; (v) **lien manquant** vers (w0, wa) : aucun imprimé | L pour la formule ; C pour tout usage |
| 1d | gravitino | KW, 1705.05110v2, éq. (4) l. 84–92 (p. PDF 3), résumé l. 19–31 · sha256 `b9b029ae84a52715…` | m₃/₂/M_Pl ∝ ⟨∫G∧Ω⟩/√(i∫Ω∧Ω̄) · g_s^{1/2} (type IIB sur CY3) ; flux supersymétriques non triviaux ssi le corps réflexe est isomorphe au corps quadratique imaginaire de l'axio-dilaton | corps CM (condition d'**existence** d'un flux à W = 0) | threefold, pas K3×K3 ; dans ces vides W = 0, donc m₃/₂ = 0 à l'ordre des arbres ; **lien manquant** vers l'énergie noire | L |
| 1e | W₀ et masses | KW, 2012.01111v3, résumé l. 22–31 ; note 1 l. 115 ; éq. (46) l. 1398 ; §2.4.3 l. 1647–1662 (p. PDF 34, vérifiée sur image) · sha256 `5bcbdbe174e8c702…` | orbifolds ℤ₂ de K3×K3 de type CM : condition arithmétique (46) pour un flux DW = W = 0 ; « the (n − 2) Dirac mass eigenvalues (all the values in ℚ̄) can be computed systematically » | corps d'endomorphismes K de T_X et ses plongements | « we do not discuss stabilization of Kähler moduli » ; ⟨W⟩ = 0 ; masses sans normalisation physique ; orbifold, pas le produit ; **lien manquant** | L |
| 2a | branes mobiles | BKW, 1401.5908v1, éq. (17) l. 376–381 ; Fig. 1 légende l. 593–596 (p. PDF 12, vérifiée sur image) ; l. 1536–1541 (p. PDF 29) · sha256 `9f4971069fb5a7b3…` | N_M2/D3 = 24 − ½∫G∧G ; pour chacune des deux paires diagonales la légende imprime **quatre** valeurs de la contribution du flux (citation au §2) | **rien comme fonction de T** : le nombre de branes dépend du choix de γ et du partenaire | aucune source ne relie N_D3 à une quantité d'énergie noire | L (le constat) |
| 2b | branes mobiles | ADFT, hep-th/0312019v3, §2.3 l. 316–318 (p. PDF 7), §4 l. 431–434 (p. PDF 9), éq. (2.20) l. 335–341 (p. PDF 7) · sha256 `6792b587dd7fafc6…` | « the D7 moduli are stabilised while the D3 moduli are not » ; un W(y) donnerait le terme e^K K^{yȳ} ∂_yW ∂_ȳW̄ | rien | cadre orientifold K3×T²/ℤ₂, que les deux lignes diagonales n'ont pas (§2, piste 2) ; potentiel des D3 non donné | L |
| 2c | branes mobiles → masse 4D | Haack–Kallosh–Krause–Linde–Lüst–Zagermann, 0804.3961v3, éq. (6.1)–(6.6) l. 1633–1669 (p. PDF 35), éq. (7.30) l. 2057–2065 (p. PDF 44, vérifiée sur image) · sha256 `7376d41d22803dad…` | position de la D3 = inflaton ; m² ∝ 3a Re(Δ) + 4t₂\|Δ\|², Δ(t) = Υ δ(t), δ(t) = E₂(t) + ϑ₃⁴(0,t) + ϑ₄⁴(0,t) ; « m² depends on the complex structure and is thus tunable via a choice of fluxes » | la structure complexe t du T² (donc une période du facteur **de Kummer**), pas le discriminant en tant que tel | (i) inflation : univers primordial, hors du champ du juge ; (ii) pas de lecture orientifold pour les lignes diagonales ; (iii) le nombre de D3 n'est pas la variable ; (iv) la source n'évalue δ en aucun point CM | L ; C pour tout rapprochement |
| 3a | spectre de masses | BHLV, 0811.2416v2, éq. (2.14) l. 371–385 (p. PDF 9), éq. (2.30) l. 610–620 (p. PDF 13) · sha256 `41266dc4d3bb20ac…` | potentiel des modules en fonction de la matrice de flux ; m² ∼ (νν̃)⁻³ G G g ; « the volumes of the two K3's are flat directions » | via la matrice de flux et la métrique au vide (donc via les modules), pas via disc T | volumes non fixés, donc aucune échelle ; **lien manquant** | L |
| 3b | spectre de masses | BKW, 1401.5908v1, l. 1769 ; éq. (81)–(84) ; note 33 l. 1512 (p. PDF 28, vérifiée sur image) · sha256 `9f4971069fb5a7b3…` | « This potential contains mass terms of all the fluctuations » ; « the mass scale is typically M³_KK/M²_str » | coefficients (a, b, c) des deux formes et γ, dans le développement de W | normalisation de Kähler et volumes absents ; échelle très au-dessus de H₀ : ces modules ne roulent pas ; « This article is not committed to a particular mechanism of Kähler moduli stabilization » (l. 2161) | L |
| 3c | spectre de masses | Bena–Blåbäck–Graña–Lüst, 2010.10519v3, §4.3 l. 895–930 (p. PDF 20–21) · sha256 `3170c27593fc0ef0…` | recherche numérique sur K3×K3 lisse : charge minimale trouvée pour fixer tous les modules fixables hors singularités, éq. (4.20), au-dessus de la borne (4.21) | rien | limite la portée de toute « spectre complet » : hors points singuliers, la borne du tadpole n'a pas été satisfaite dans leur recherche | L |
| 3d | spectre de masses | AK, hep-th/0506014v1, Thm 5 l. 720 (p. PDF 16) ; l. 771–772 (p. PDF 17) · sha256 `b10e40cb107e68b5…` | « If G0 is zero we generically fix all moduli » par instantons ; « The obvious next step should be to compute these instanton effects more explicitly » | rien d'explicite | l'effet qui fixerait les modules de Kähler n'est pas calculé | L |
| 3e | spectre (Kaluza–Klein) | Ahmed–Ruehle, 2304.00027v1, résumé l. 21–33 · sha256 `67c764c89da46c2f…` | croisements de niveaux du laplacien scalaire aux points CM (tore : démontré ; quartique K3 : numérique) | la propriété CM (motif de dégénérescence) | masses à l'échelle de Kaluza–Klein ; aucune observable cosmologique | L |
| 4a | pente / échelle de quintessence dépendant de disc ou du corps CM | — | **aucune source trouvée** pour K3×K3 ni pour une K3 attractive | — | tout | — |
| 4b | quintessence modulaire | Anchordoqui et al., 2506.02731v2, éq. (2.9) l. 246–253 (p. PDF 5) ; éq. (4.13)–(4.14) l. 770–787 (p. PDF 14) ; l. 134–136 (p. PDF 3) · sha256 `999b03526ac211ff…` | potentiel invariant modulaire, « an educated guess » ; quintessence « starting from a self-dual critical point » ; w(z) fixé par K = √(1 − (4/3)M_p² V″(0)/V(0)) et par w0, « w0 is a free parameter » | rien dans la source ; seul contenu arithmétique : le point de départ est le point fixe ℤ₂ de SL(2,ℤ) | s est « the dilaton … but more generally it could represent another geometric modulus » (l. 134–136) ; un seul point fixe traité ; aucun K3 ; w0 libre ; **lien manquant** vers la structure complexe d'une K3 fixée par flux | L pour la source ; C pour tout rapprochement |
| 4c | extrema aux deux points fixes | GIU, 1812.06520v2, §4.1 l. 843–1025 (p. PDF 20–23) · sha256 `720e7a7052d66fc0…` | potentiels N = 1 invariants modulaires d'un module T hétérotique : « the points T = i and T = ρ … are always extrema » ; nature de l'extremum selon (n, m, P) ; « By choosing different P all types of extrema can occur at T = i » | rien (module de Kähler d'un orbifold hétérotique) | potentiel non unique ; pas de K3 ; N = 1 non perturbatif ; **lien manquant** | L |
| 4d | idem | Leedom–Righi–Westphal, 2212.03876v2, éq. (2.27) l. 508–519 (p. PDF 12) ; Fig. 2 l. 778–783 (p. PDF 18) · sha256 `7d193ff259aad810…` | ∂_T V = 0 en T = i, ρ ; conditions de dS différentes aux deux points selon (m, n) | rien | idem 4c | L |
| 4e | quintessence modulaire | Gordillo-Ruiz et al., 2509.22781v3, §4 l. 1136–1448 (p. PDF 25–31) · sha256 `9b42fa66e0634fdc…` | orbifold hétérotique T²/ℤ₃ : quintessence « hilltop » multi-champs depuis un point selle dS ; la valeur à la selle « must be fine-tuned » ; « by slightly adjusting the initial displacement from the saddle point, one can obtain values of w0 closer to those in (56) » | rien ; la selle représentative n'est pas à un point fixe (Table 3) | paramètres et déplacement initial libres ; pas de K3 ; **lien manquant** | L |
| 5a | disc dans une quantité 4D | Moore, hep-th/9807087v3, éq. (3.8) l. 1147–1160 (p. PDF 26) · sha256 `174138260dcc3e89…` | D = 4 : A(γ)/4π = \|Z∗\|² = √(−D(γ)) | **le discriminant, directement** | c'est l'aire d'horizon d'un trou noir BPS ; T y est fixé par les charges ; aucune quantité cosmologique | L |
| 5b | arithmétique des vides de flux | DeWolfe–Giryavets–Kachru–Taylor, hep-th/0411061v2, §4.3.3 éq. (4.46), (4.53)–(4.55) l. 1911–2016 (p. PDF 46–48) · sha256 `d83d403d315b4516…` | sur (T²)³ symétrique, vides W = 0 : (fk)(4ln − m²) = 3N_flux ; décompte par nombres de classes ; coefficients différents imprimés en τ = i et en τ = exp(πi/3) | (analogue) le discriminant de la forme satisfaite par τ entre dans le tadpole et dans le décompte | T⁶, pas K3×K3 ; un décompte, pas une observable ; « a long and rather tenuous chain of reasoning » (l. 3226) | L |
| 5c | idem | Ishiguro–Kobayashi–Otsuka, 2011.09154v1, l. 634–648 (p. PDF 14), l. 790–803 (p. PDF 17) · sha256 `64ffce883620e517…` | T⁶/(ℤ₂×ℤ₂′) : « Z3 fixed point is statistically favored in the string landscape » | (analogue) point fixe ℤ₃ contre ℤ₂ | une mesure sur les vides, pas une observable | L |
| 5d | idem | Grimm–van de Heisteeg, 2404.12422v2, §5.3 l. 3195–3262 (p. PDF 54–55) · sha256 `afef62de69d6a51f…` | fourfold de Hulek–Verrill : vides aux points CM d'une K3 ; « Attractive K3 surfaces » ; borne ac − b² = L∗ ; note 21 (formes quadratiques de discriminant fixé) | le discriminant égale la charge de tadpole dans leur exemple | pas K3×K3 ; aucun observable | L |
| 5e | modularité | Kachru–Nally–Yang, 2001.06022v2, l. 243–251, 1014–1017 ; 2010.07285v2, l. 899–903 · sha256 `151b4ddd7a0e96f6…` ; sha256 `a37c36b732989e1b…` | les K3 singulières sont modulaires (forme de poids trois) ; interprétation physique des coefficients : « a clear goal for future work » | T (représentation galoisienne de dimension 2) | la source dit elle-même que l'interprétation physique manque | L |
| 5f | attracteurs de rang deux | Candelas–de la Ossa–Elmi–van Straten, 1912.06146v1, résumé l. 40–41 · sha256 `1c26504d856d67ec…` | « the critical L-values enter into the calculation of physical quantities such as the area of the black hole » | — (**threefold de Calabi–Yau**, pas K3) | trou noir, pas cosmologie | L |
| 5g | question ouverte | Moore, hep-th/0401049v4, §3.9 l. 2482–2486 (p. PDF 56) · sha256 `ffe89f647217f796…` | « The main open question … is whether the arithmetic of these varieties has any important physical significance. » | — | — | L |
| 5h | disc dans un paramètre du dual hétérotique | BKW, 1401.5908v1, éq. (95)–(96) l. 1994–2012 (p. PDF 37) · sha256 `9f4971069fb5a7b3…` | « vol(T²)/ℓ_s² = Im(ρ_H) = √Q_X/2 = √(4ac − b²)/2, \|ρ_H\| = √(ac) » ; BKW s'en servent comme paramètre de distribution des vides de la Table 2 | **le discriminant, directement** (et a, c), dans un repère | le volume du tore hétérotique n'est pas lu par le juge ; dépend du repère ; régime hors supergravité pour a, b, c modérés (l. 2010–2012) ; `KK3…:not_claimed` | L ; C pour tout usage |

## 2. Justification, piste par piste

### Piste 1 — W₀ et masse du gravitino

Les sources impriment bien un superpotentiel de flux en fonction des périodes des deux K3 : BKW, éq. (83)–(84), l. 1760–1766,
« W ∝ ⟨G₁, (Ω_S1^tot ⊗ Ω_S2^tot)⟩ = √(Q₁Q₂)[Re(γτ₁τ̄₂) + …] ». Mais la phrase suivante est « Note first the vacuum expectation
value of this superpotential vanishes » (l. 1771), et BKW précisent que c'est « a straightforward consequence of choosing the
four-form flux to be purely of (2, 2) type » (l. 1773–1774). Le recensement du programme est exactement ce cas (G₀ = 0, flux de
type G₁) : sur ses lignes, W₀ est nul pour toute paire de réseaux. La seule formule lue où l'arithmétique des deux réseaux entre
dans une quantité non nulle est celle de Moore, éq. (3.107), pour des flux avec G⁴'⁰ ≠ 0 ; Moore la relie, « roughly speaking »,
à l'échelle d'une constante cosmologique **AdS**, et elle dépend des entiers de flux x_ij autant que des formes. Kanno–Watari
(2017, éq. (4)) impriment la masse du gravitino comme période normalisée pour un threefold ; leur article de 2020 traite des
orbifolds de K3×K3 de type CM mais à W = 0 et sans modules de Kähler (note 1, l. 115). **Lien manquant** : aucune source ne va de
W₀ ou de m₃/₂ à un couple (w0, wa). *Lecture de ma part (C)* : une énergie du vide constante donnerait au juge le même point pour
tous les candidats, ce que la porte VF-I refuse par construction.

### Piste 2 — nombre de branes mobiles (24 − flux)

La légende de la Figure 1 de BKW (l. 593–596 ; lue aussi sur l'image de la p. PDF 12) est : « Possible values of γ ∈ ℂ appearing
in Table 2 for X[1 0 1] × X[1 0 1] and X[1 1 1] × X[1 1 1], respectively. In (a), black, red, green and blue points (from inside
to outside) correspond to [G1]·[G1]/2 = 4, 8, 16 and 20, respectively, while in (b), the black, red, green and blue points give
rise to the contributions 3, 9, 12 and 21, respectively. » Chacune des deux paires diagonales porte donc plusieurs valeurs de
flux ; les données Lean du programme le disent aussi (`vacua_filter/lean/VacuaFilter/K3K3Data.lean` l. 11, 18, 24, 48 pour la
première paire ; l. 12, 15, 32, 44 pour la seconde). Le nombre de branes n'est donc pas une fonction de la paire de réseaux, et
encore moins de T(X) seul : il dépend du choix de γ, et du partenaire, que rien ne fixe (ledger 14). Côté physique, ADFT
impriment que le flux ne fixe pas les modules de D3 (« the D7 moduli are stabilised while the D3 moduli are not », l. 431–432).
La seule quantité 4D lue qui dépende d'une D3 mobile est la masse de l'inflaton de D3/D7 (Haack et al., éq. (7.30)) ; BKW
évoquent la même chose (« we expect D3–D7 hybrid inflation to occur », note 55, l. 2164–2167). C'est de l'inflation : le
registre du juge la place hors champ (`REGISTER.md` §2). **Lien manquant** : aucune source lue ne relie N_D3 à l'énergie noire
tardive.

Deux réserves supplémentaires, lues dans les sources. (i) AK posent « n_M2 = 0 » pour toute leur analyse (l. 144). (ii) La
lecture « type IIB sur K3×T²/ℤ₂ » n'existe que si l'un des deux facteurs est de Kummer : « Only the F-theory compactifications on
K3×K3 which satisfy this property will have orientifold interpretations » (AK, l. 518–520). Le certificat du programme marque
`orientifold_reading: false` pour toutes les lignes dont les deux facteurs valent (1,1,1), et pour toutes celles dont les deux
valent (1,0,1) (`KK1_K3xK3_FLUX_CENSUS.json:result.census[16, 43, 47, 55]` et `[19, 27, 49, 54]`). Les articles écrits dans le
cadre orientifold (ADFT, Haack et al.) ne couvrent donc pas directement ces lignes.

### Piste 3 — spectre de masses des modules fixés par le flux

BHLV donnent le potentiel et la matrice de masse en fonction de la matrice de flux, éq. (2.14) et (2.30) : « m² ∼ (νν̃)⁻³ G_IΣ
G_JΛ g^IJ », et notent que « the volumes of the two K3's are flat directions » (l. 383). BKW écrivent que le superpotentiel
(84) « contains mass terms of all the fluctuations » (l. 1769) et donnent l'ordre de grandeur « typically M³_KK/M²_str » (note
33). Kanno–Watari (2020) montrent que, pour les orbifolds de type CM, les valeurs propres de masse sont des nombres algébriques
calculables à partir du corps CM (l. 1657–1659). L'arithmétique de T entre donc bien dans les **rapports** de masses des modules
de structure complexe. Mais (a) l'échelle absolue dépend de volumes que le flux ne fixe pas ; (b) cette échelle est celle du
flux, très au-dessus de H₀ : ces champs ne sont pas des champs de quintessence ; (c) le registre v0 n'applique aucune borne de
masse de module (`REGISTER.md` §5, « Modulus mass: not applied in version 0 »). Bena et al. ajoutent que, sur K3×K3 lisse, leur
recherche n'a trouvé aucun flux fixant tous les modules fixables sous la borne du tadpole (l. 915–917, 927–929). **Lien
manquant** : aucun passage lu ne va d'un spectre de modules lourds à (w0, wa).

### Piste 4 — pente de quintessence, constante de désintégration d'axion ou échelle de potentiel dépendant de disc T ou du corps CM

Rien de tel n'a été trouvé pour K3×K3, ni pour une K3 attractive dans un autre cadre. Ce qui s'en approche le plus vient d'une
autre famille de modèles : des potentiels invariants sous SL(2,ℤ) pour un module **non fixé** du tore hétérotique. Quatre
morceaux, lus dans cinq sources :

- GIU impriment que « the points T = i and T = ρ = e^{2πi/3} are always extrema » (l. 874–878), et Leedom et al. que « the
  fixed points are always extrema in the T-sector » (l. 519). GIU ajoutent qu'à T = i « all types of extrema can occur » selon
  le choix de P (l. 944) : le point fixe ne détermine pas la courbure.
- Anchordoqui et al. proposent une quintessence qui part du point auto-dual, avec un potentiel qu'ils qualifient d'« educated
  guess » (l. 246) et un w0 « free parameter » (l. 787).
- Gordillo-Ruiz et al. réalisent une quintessence de sommet de colline dans un orbifold hétérotique, avec une selle hors point
  fixe, une échelle réglée à la main (l. 1291–1296) et un w0 que l'on déplace en changeant la condition initiale (l. 1414 et
  1448).
- BKW impriment, pour F-théorie sur une K3 attractive elliptique dans le repère où les deux E₈ sont intacts, le dictionnaire
  « τ_H ↔ τ_X, ρ_H ↔ cτ_X » (éq. (95), l. 1998) et « vol(T²)/ℓ_s² = Im(ρ_H) = √Q_X/2 = √(4ac − b²)/2, |ρ_H| = √(ac) » (éq. (96),
  l. 2000–2003, p. PDF 37). C'est le seul endroit lu où le discriminant de T(X) fixe directement un paramètre du tore hétérotique.

Mis bout à bout par nous (C), ces morceaux donneraient : T(X) → modules (τ_H, ρ_H) du tore hétérotique → potentiel invariant
modulaire → quintessence depuis un point critique. **Aucune source ne fait cet assemblage**, et chaque jointure manque :

1. dans K3×K3 avec flux, τ_X est **fixé** par le flux avec une masse (piste 3) : ce n'est pas un champ qui roule. Le certificat
   du programme écarte lui-même « that the flux vacuum has this heterotic dual » (`KK3_HETEROTIC_NARAIN_DUAL_SCALE.json:
   not_claimed[0]`) et la dépendance au repère (`not_claimed[1]`) ;
2. le potentiel invariant modulaire vient de la condensation de jauginos dans des orbifolds N = 1 ; GIU précisent que dans les
   sous-secteurs N = 2 de type K3×T², « since the K3 moduli belong to hypermultiplets, they cannot appear in the threshold
   correction » (l. 380–382, p. PDF 10) : seuls les modules du tore y entrent ;
3. BKW notent que « for moderate choices of a, b and c … the F-theory flux vacua are not attracted towards the region where the
   heterotic dual has a good supergravity approximation » (l. 2010–2012) ;
4. le potentiel n'est pas unique, et aucune source ne donne V″/V aux deux points fixes pour un même potentiel dans un usage de
   quintessence ;
5. w0 est libre dans les deux sources qui produisent un w(z).

Le seul « contenu arithmétique » de ces modèles est que les deux points fixes de SL(2,ℤ) sont les racines des formes
qu'Ishiguro et al. notent « (l, m, n) = (1, 0, 1) for Z2 fixed point and (l, m, n) = (1, −1, 1) for Z3 fixed point »
(2011.09154v1, l. 798). Le rapprochement avec les deux bras est de ma part (C) ; l'équivalence de (1, −1, 1) avec (1, 1, 1)
n'est pas vérifiée ici, et savoir si le point hétérotique d'un candidat tombe sur un point fixe relève des certificats KK3/KK4,
pas de ce document. Le ledger 12 écrit de plus que « A compactification's T² is **not** E or E′ » (`CLAUDE.md` l. 130).

Les pentes de H1 (`LITERATURE_PINS.md` §4) restent ce qu'elles étaient : des propriétés du type de limite, indépendantes du
candidat. Je n'ai rien lu qui les fasse dépendre de T.

### Piste 5 — autres entrées de disc T ou du corps CM dans une quantité de basse énergie

Le cas le plus net est celui de Moore : « In the SUGRA approximation the near-horizon metric of black holes and strings only
depends on the discriminant », avec A/4π = √(−D) à quatre dimensions (éq. (3.8)). Le discriminant y entre directement, mais dans
l'aire d'horizon d'un trou noir BPS dont les charges **fixent** T ; ce n'est pas une donnée cosmologique. Dans les paysages de
flux, le discriminant entre dans la charge de tadpole et dans les décomptes : DeWolfe et al., éq. (4.46) et (4.53)–(4.55), sur
(T²)³ ; Grimm–van de Heisteeg, « ac − b² = L∗ », sur un fourfold dont les périodes sont celles d'une K3 ; Ishiguro et al., qui
trouvent le point ℤ₃ « statistically favored ». Ce sont des poids statistiques, pas des observables, et DeWolfe et al. le disent
(« a long and rather tenuous chain of reasoning », l. 3226). BKW, éq. (96), font entrer le discriminant dans le volume du tore hétérotique dual (ligne 5h ; déjà enregistré par le programme dans KK3). Kachru–Nally–Yang rappellent que les K3 singulières sont modulaires
et laissent l'interprétation physique à un travail futur. Candelas et al. concernent des **threefolds** : les valeurs L y entrent
dans l'aire d'un trou noir. Moore conclut ses cours par la question ouverte citée en 5g.

*Conséquence pour le §4, fait 1, de la proposition (C, lecture de ma part).* La forme de AK (25) et les analogues ci-dessus
vont dans le sens de ce que la proposition écrit déjà : l'accord entre l'ordre des flux minimaux et l'ordre des discriminants
relève de l'arithmétique du tadpole, pas d'une corroboration.

## 3. Verdict

**« aucun trouvé »**

Aucune source lue ne contient une chaîne, même partielle et d'un seul tenant, allant de l'arithmétique de T(X) d'une K3
attractive dans K3×K3 avec flux à une quantité de cosmologie tardive. Il n'y a donc pas deux jeux d'hypothèses candidats à
soumettre ; il n'y en a pas un seul qui soit épinglé à une source sans étape ajoutée par nous.

**Le plus proche, et le maillon exact qui manque :**

1. **Moore, éq. (3.107)** (hep-th/0401049v4, l. 2424–2440). C'est la seule formule imprimée où les coefficients des deux formes
   quadratiques entrent dans une quantité que la source relie à une échelle d'énergie du vide à quatre dimensions. Maillons
   absents : (a) elle est nulle sur toutes les lignes du recensement (flux (2,2)) ; (b) hors de ce cas elle dépend des entiers
   de flux, pas de T seul ; (c) le vide associé est AdS et suppose des corrections non calculées ; (d) aucun texte ne passe
   d'une énergie du vide à (w0, wa), et une constante n'est pas distinguable entre candidats par le juge.
2. **Quintessence depuis un point critique d'un potentiel invariant modulaire**, précédée du dictionnaire hétérotique de BKW
   (1401.5908v1, éq. (95)–(96) ; 1812.06520v2 et 2212.03876v2 pour les extrema ; 2506.02731v2 et 2509.22781v3 pour le w(z)).
   C'est la seule famille lue qui produise un w(z) tardif, et le seul endroit où disc T fixe un paramètre du tore en jeu.
   Maillon absent, et c'est le premier : dans K3×K3 avec flux, le module que le dictionnaire relie à T(X) est fixé par le flux ;
   aucune source ne le laisse rouler dans un tel potentiel. Suivent les quatre autres manques listés à la piste 4.
3. **Masse de l'inflaton D3/D7** (0804.3961v3, éq. (7.30) et (6.6)). C'est la seule masse 4D lue qui soit imprimée comme fonction
   d'une structure complexe fixée par le flux. Maillons absents : c'est de l'inflation (hors champ du juge) ; la structure
   complexe est celle du T² de l'orientifold, lecture que les deux lignes diagonales n'ont pas.

**Ce qu'il faudrait qu'une source imprime pour que le verdict change** (constat, pas proposition) : soit un potentiel pour un
champ léger aujourd'hui dont la forme dépende de T(X) (et pas seulement d'un module libre) ; soit une règle, dans K3×K3, qui fixe
le partenaire et le flux à partir de T(X), plus un mécanisme tardif sensible à ce choix. Je n'ai trouvé ni l'un ni l'autre.

**Effet sur la proposition du 2026-12-07.** Le niveau 2 du critère reste « inconclusive », comme elle l'annonçait. La phrase « la
boucle ne sait pas distinguer X₃ de X₄, et dit pourquoi » peut s'appuyer sur ce document, dans les limites de la liste du §5.

## 4. Points du brief qui se sont révélés inexacts ou trop larges

1. **« équivalent, dans la limite de F-théorie, au type IIB sur K3×T²/ℤ₂ ».** Vrai seulement si un facteur est de Kummer (AK,
   l. 518–520). Pour les lignes diagonales des deux bras, le certificat KK1 donne `orientifold_reading: false`.
2. **« 24 − flux diffère entre la ligne (flux 3) et la ligne (flux 4) ».** Ces deux lignes sont les plus petites de deux séries ;
   chaque paire porte quatre valeurs de flux (BKW, légende de la Fig. 1). Le nombre de branes n'est pas une fonction des réseaux.
3. **Piste 1 telle que posée.** Sur les lignes du recensement, la valeur de W_GVW dans le vide est nulle (BKW, l. 1771) : la
   question « W₀ dépend-il de T ? » n'a de contenu que pour des flux absents du recensement.
4. **DeWolfe et al.** traitent un threefold rigide, (T²)³ et des hypersurfaces, pas K3×K3 ; leur résultat utile ici est un
   décompte.
5. **LeanMaster.** Les textes épinglés sont sous `papers/foundations/` (`hep-th_9807087.pdf`, même sha256 que le MANIFEST de K3).

## 5. Non lu / non vérifié

- **Lecture par grep puis passages ciblés, pas d'un bout à l'autre** : toutes les sources du tableau. Les passages cités ont été
  lus dans la couche texte ; cinq pages ont été contrôlées sur image (Moore p. PDF 54 ; Haack et al. p. PDF 44 ; BKW p. PDF 12 et
  28 ; KW 2020 p. PDF 34). Les autres formules n'ont pas été contrôlées sur image : une extraction de texte peut perdre un
  exposant ou une barre.
- **Téléchargés, résumé et grep seulement** : hep-th/0407130v2 (Görlich et al.), hep-th/0501139v1 (Lüst et al.),
  hep-th/0301139v3 (Tripathy–Trivedi), 1910.10725v2 (Honma–Otsuka), 2009.11873v1 (Braun–Valandro), 2103.03250v1 (Bena et al.,
  second article), 1909.04666v1 (Cheng–Moore–Paquette), hep-th/0203213v2 (Gukov–Vafa), 2003.01056v2 (Schimmrigk),
  2608.24054v3 (Furuta et al.), 2201.02020v2 (Novichkov et al.), 2405.08924v3 (King–Wang), 1909.08625v2 (Hebecker et al.),
  2610.36064v1 (Andriot et al.), 2607.20613v1 (Caraffi et al.), 2604.16281v1 (Cicoli), 2312.08923v3 (Israël et al.).
- **Téléchargés, non ouverts** : hep-th/9807056v2 (Moore, version courte), hep-th/0302174v1 (Andrianopoli et al.),
  hep-th/9908088v3 (Dasgupta–Rajesh–Sethi), 0801.2163v2 (Braun–Hebecker–Triendl), hep-th/0105097v2 (Giddings–Kachru–Polchinski).
- **Non téléchargés** : Berglund–Mayr hep-th/0504058 ; Koyama–Tachikawa–Watari et Dasgupta–Herdeiro–Hirano–Kallosh (D3/D7) ;
  2611.37441 (Wang–Yanagida) ; 0807.2317 (énergie noire par mouvement de D-brane) ; 2212.02533 (spectres de masse IIB) ;
  Cvetič et al. 1991 ; la référence [26] d'Anchordoqui et al. (potentiel S-dual) ; Shioda–Inose ; Livné.
- **Recherche.** Six requêtes alphaXiv et trois requêtes par mots à l'API arXiv, toutes en termes génériques. Une absence dans ces
  résultats n'est pas une preuve d'absence dans la littérature ; en particulier, rien n'a été cherché hors arXiv.
- **Non vérifié** : que le `[1 1 1]` de BKW et la forme (1,1,1) du programme désignent la même classe au-delà de la convention
  T = [[2a, b], [b, 2c]] commune aux deux ; les coefficients imprimés par DeWolfe et al. et par Ishiguro et al. ; toute
  affirmation des sources elles-mêmes (je rapporte ce qu'elles impriment, pas qu'elles ont raison).
- **Relecture.** Producteur = vérificateur. Aucune relecture par un second lecteur.

## Annexe A — sha256 des PDF téléchargés (écrits par script)

Les huit PDF déjà épinglés par le programme ont été retéléchargés ; résultat de la comparaison avec
`docs/literature/MANIFEST.md` (K3 `b320b3d`) : 8 sur 8 identiques (hep-th/0506014v1, 1401.5908v1, 0811.2416v2, hep-th/9807087v3, hep-th/0301139v3, hep-th/0407130v2, hep-th/0302174v1, hep-th/9908088v3) ; aucun écart.

```
b10e40cb107e68b536f22877d9de1350ac39b2524c7c8941552e215698d93a22  arXiv:hep-th/0506014v1  2026-12-07  lines=972
9f4971069fb5a7b300092a526acf4157efd860ba0104ef21de80d9c53bd45bb0  arXiv:1401.5908v1  2026-12-07  lines=4467
41266dc4d3bb20acfd2849de301fed4856bb6d9a0571ff274b7c7f5ec363b1a1  arXiv:0811.2416v2  2026-12-07  lines=2111
174138260dcc3e89bd2ad6265bde7529c66f3580902512090460783ec17f6481  arXiv:hep-th/9807087v3  2026-12-07  lines=4994
cd3727a192992faad5fa2a904086e9f4618c55f84e7a9c797a36a15de81282fb  arXiv:hep-th/9807056v2  2026-12-07  lines=470
ffe89f647217f7961fbb55163425c1c3df8d9524d4116ddbd3e86068c878c717  arXiv:hep-th/0401049v4  2026-12-07  lines=2737
5bcbdbe174e8c702fe81efb0d54da9d8a6abd5c0a4004dc4ead6e9ee289973a6  arXiv:2012.01111v3  2026-12-07  lines=3463
b9b029ae84a527151ac540472c8fb427f8637e1ad15a79cae572af51e0177cc8  arXiv:1705.05110v2  2026-12-07  lines=2312
d83d403d315b4516221087ed4ac36a2017c76032b9ce7221c6b6689faca1a591  arXiv:hep-th/0411061v2  2026-12-07  lines=3571
151b4ddd7a0e96f607d76f21fadcfd72de0dd7ded25008ab8ff5d2f548f87a34  arXiv:2001.06022v2  2026-12-07  lines=2077
a37c36b732989e1b2022d324ac766fbffecb8b93a55d5115d29cdf3931ec8ca7  arXiv:2010.07285v2  2026-12-07  lines=1336
1c26504d856d67ecc0f8e116b3cdf926ec4eabb82a4bfbe4306f72aa63499fe4  arXiv:1912.06146v1  2026-12-07  lines=4307
ee30a5aa021708a9d340864dcb071651b2e0f366578cedfc81b570f9c2838f18  arXiv:hep-th/0301139v3  2026-12-07  lines=2218
979d701f64ecb3ccc89cc92b239284e6ca6d0dbff7201ff31baa8371b782c8dd  arXiv:hep-th/0407130v2  2026-12-07  lines=997
6792b587dd7fafc61d8e2d71b45206a06427160704d5b16227fbffa7dda07a46  arXiv:hep-th/0312019v3  2026-12-07  lines=660
e07533af0c24dbefd49ba5bb7243b2ab7d74f7d614cc5fb0abf701a91836b7bc  arXiv:hep-th/0302174v1  2026-12-07  lines=1237
ee7bd821a81e72dda577f3ccec2723cf1f9dc7638f5f8a9f15b6602433133652  arXiv:hep-th/0501139v1  2026-12-07  lines=3179
3170c27593fc0ef0a664c496b1c23a08716fde24bf0aad211ee2a48f95b8e713  arXiv:2010.10519v3  2026-12-07  lines=1710
16b4f02559e7f27cac66255fdf682f6e870d671257b9b3f3172dfbd60315da0f  arXiv:2103.03250v1  2026-12-07  lines=1744
cd289526edcf82bfd6b62735c4e4cea4fc5e018d7b5c2b70d4762b9003ab1159  arXiv:2009.11873v1  2026-12-07  lines=1761
b8c3c546f14093412b89997a5768861955ed265d96357f1d8caf6b116527e411  arXiv:hep-th/9908088v3  2026-12-07  lines=1261
d39dc80aabd1b12fdfa9f1df0bca9d93637c33617acdb198e4eee6728b72d090  arXiv:hep-th/0203213v2  2026-12-07  lines=1655
727dc41ca6f72acaf6e0d9df40b95bf08bc3ad3c0a2b65e32a4308e645cbf2c3  arXiv:0801.2163v2  2026-12-07  lines=1827
ad6c64f1f00030a7c5f304a0084f443bf1745096f21ccfc451092c23ba9d5cdf  arXiv:2003.01056v2  2026-12-07  lines=1039
2ffdc1c218312fdf0f8185d84757797268b7a8ddea8e587ed1de7b40a2e6e753  arXiv:1909.04666v1  2026-12-07  lines=1825
afef62de69d6a51f811c590df3f049206a58a8c65355f84e7c15b03153c1bc9f  arXiv:2404.12422v2  2026-12-07  lines=5141
d88a01e43f1850f551459717f33fbbcab89d6f94fc8fe8c2300f3586a9d0f28e  arXiv:2608.24054v3  2026-12-07  lines=1888
5400236edaccaf3d5004f5fed0c2c8a16f71a1f623f21bbc167d2579e04f1736  arXiv:1910.10725v2  2026-12-07  lines=1164
7376d41d22803dad2cff9121ffd9fdea783f8acc6cab9601e94dafbef680fee5  arXiv:0804.3961v3  2026-12-07  lines=4634
999b03526ac211ff6ef53056638e706c0b601bd4c2e20c298de7056f2530d032  arXiv:2506.02731v2  2026-12-07  lines=1234
88cd07182830448a6740e2db1677464ca0ac209964ac687a8e70743375d5222f  arXiv:2610.36064v1  2026-12-07  lines=3679
cc059132e05553a5bc2be5a44663eef88503c1d625beb143c5ea2d2e5ef3b186  arXiv:2607.20613v1  2026-12-07  lines=2538
720e7a7052d66fc07a0f17588cb6d8621f6fda0adb38ecf3e1d0ad9467683bdd  arXiv:1812.06520v2  2026-12-07  lines=1876
7d193ff259aad81072fd103489a0c20206a12efc2524001a744e996bab20a8a5  arXiv:2212.03876v2  2026-12-07  lines=2791
f4f8a22f57619162a3713ea7e0dfd71dbbbae7d2c4c38268bbe06e8777eb19bc  arXiv:2201.02020v2  2026-12-07  lines=1432
64ffce883620e517f2beff81d35cb5469ec0349e3dd545622d19bf1decf373a7  arXiv:2011.09154v1  2026-12-07  lines=2041
dad019ecf9fd6ea0aae0630d4d8a3a5db39d8545364f666e6a0efd47a8d93f72  arXiv:1909.08625v2  2026-12-07  lines=1132
20e700c52c65ece28595aa0bac443f0293c9ee191377314fb3557526181d6e23  arXiv:hep-th/0105097v2  2026-12-07  lines=1520
67c764c89da46c2f727c6cab9ccb100b454db28742ea225a5354cb6be88be4aa  arXiv:2304.00027v1  2026-12-07  lines=1635
0b77c0bf8b526ecb70e0710961ed8cec90dc35a5afb3520c1411718f2d38c76d  arXiv:2312.08923v3  2026-12-07  lines=3569
6c013347bea6c6ead73821f959a8a990da9e8ff8f5cfb42a461b0aa9462e194b  arXiv:2604.16281v1  2026-12-07  lines=1552
13460f3f49641ff3154848138aa3d27cec1dd956c400391b72c5bc43d3cad6ec  arXiv:2405.08924v3  2026-12-07  lines=688
9b42fa66e0634fdc5c841269297fdf2ad58894dd8d781a8b9ed9053afb8a6daf  arXiv:2509.22781v3  2026-12-07  lines=2317
```

---
*Generated-by: Claude (Fable 5.2), subagent, 2026-12-07 | Verified-by: couche texte (`pdftotext -layout`) de 43 PDF arXiv
téléchargés ce jour, sha256 écrits par script ; chaque passage cité relu aux lignes indiquées ; cinq pages contrôlées sur image
(Moore p. 54, Haack et al. p. 44, BKW p. 12 et 28, KW 2020 p. 34) ; fichiers du programme lus par `git show` aux commits
`b320b3d`, `34412f1`, `7975824` ; aucun second lecteur | Reviewed-by: T0 N*
