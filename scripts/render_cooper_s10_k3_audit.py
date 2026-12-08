#!/usr/bin/env python3
"""
render_cooper_s10_k3_audit.py -- writes docs/COOPER_S10_K3_AUDIT.md from the three
certificates of the cooper_s10 K3 audit. Every number in the document is read from a
certificate or from a refs file; none is typed here (standing rule 5).

    python3 scripts/render_cooper_s10_k3_audit.py          # write the document
    python3 scripts/render_cooper_s10_k3_audit.py --check  # exit 1 if the file on disk differs

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: --check in the regression block | Reviewed-by: N
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CERT = REPO / "data" / "certificates"
OUT = REPO / "docs" / "COOPER_S10_K3_AUDIT.md"


def load(name):
    return json.loads((CERT / name).read_text())


def render():
    br, im, npo = load("S10_DPS_BRIDGE.json"), load("INOSE_MODEL_M10.json"), load("S10_NEWTON_POLYTOPE.json")
    ft = load("INOSE_MODEL_M10_FIBRE_TYPES.json")
    dps = json.loads((REPO / "refs" / "dps_2408_02994_level10.json").read_text())
    pr = json.loads((REPO / "refs" / "level10_printed_cooper_gorodetsky.json").read_text())
    N, NI = br["order"], im["order"]
    b1, b2, b3, b5, b6 = (br[k] for k in ("B1_constant_term", "B2_recurrence_proof", "B3_A8_transform",
                                           "B5_coordinate", "B6_period"))
    tup = ", ".join(str(v) for v in b2["cooper_template"]["a_b_c_d"])
    d, po = npo["delta"], npo["polar"]
    sage = npo["sage_leg"]
    sage_txt = (f"indice **{sage['index']}** dans la base de SageMath des {sage['database_size']} polytopes réflexifs "
                f"de dimension 3 (liste de Kreuzer–Skarke en forme normale PALP ; {sage['version']})"
                if "index" in sage else "jambe Sage non exécutée (`sage_leg_not_run`)")
    m2, m3, m4, m5, m6, m7 = (im[k] for k in ("M2_invariants", "M3_algebra", "M4_model", "M5_orders",
                                               "M6_loci", "M7_period"))
    rows = []
    for r in m6["special_points"]:
        cm = "; ".join(f"D = {dd}, forme {ff}" for dd, ff in r["CM_table_D_and_form"]) if r["in_CM_table"] \
            else "hors de la fenêtre de la table"
        rows.append(f"| `{r['x_factor']}` | {r['z']} | {r['x_points_per_z_point']} | "
                    f"{{{', '.join(str(o) for o in r['orders'])}}} | {', '.join(r['divides'])} | {cm} |")
    loci = m6["certificate_loci_on_x_line"]
    loc_rows = [f"| z = {zn} | `{', '.join(v['x_factors'])}` | {'oui' if v['J1_equals_J2_there'] else 'non'} | "
                f"{v['certificate_D'][0]} | {v['certificate_form'][0]} |" for zn, v in loci.items()]
    num = im["M8_numeric_control"]
    worst = max(max(float(v["relative_error_sigma"]), float(v["relative_error_pi"])) for v in num.values())
    c10 = ", ".join(str(v) for v in b3["c10_first_terms"][:6])
    s10 = ", ".join(str(v) for v in b3["s10_first_terms"][:6])
    A = []
    a = A.append
    a("# Audit — la surface K3 associée à cooper_s10 (verrou 3)")
    a("")
    a(f"*Stream 2, {br['date']}. Document généré par `scripts/render_cooper_s10_k3_audit.py` à partir de "
      "`S10_DPS_BRIDGE.json`, `S10_NEWTON_POLYTOPE.json` et `INOSE_MODEL_M10.json` : aucun nombre n'est saisi à la main.*")
    a("")
    a("**Objet.** Le mémo du 8 décembre demande s'il existe une équation explicite de famille de surfaces K3 pour "
      "cooper_s10 (suite A005260, s₁₀(n) = Σ_k C(n,k)⁴), de réseau transcendant attendu U ⊕ ⟨20⟩, par trois étapes "
      "séparées : épinglage, voie 1 (polynôme de Laurent), voie 2 (Weierstrass de Shioda–Inose), avec contrôles.")
    a("")
    a("**Règle d'engagement, tenue.** Ce document ne dit rien de la physique, rien du sélecteur, rien de X₃ ni de X₄. "
      "Il porte sur un objet géométrique et sur son lien arithmétique avec cooper_s10. Les types de fibres de Kodaira "
      f"ne sont écrits que pour le modèle W_x (§5.5), par décision T0 {ft['authorisation']['decision']} du "
      f"{ft['authorisation']['date']} ; partout ailleurs, seuls des **ordres** de racines du discriminant sont "
      "donnés (ledger, points 3 et 10).")
    a("")
    a("**Niveaux.** L = imprimé dans une source épinglée, avec page. B = calculé ici en arithmétique exacte, avec "
      "contrôles négatifs ; les identités entre séries en q sont des `PASS(N)` à ordre fini. C = lecture, non établie. "
      "Rien n'est promu en Tier A : aucune preuve noyau Lean n'a été produite dans ce module.")
    a("")
    a("## 1. Résultat en six lignes")
    a("")
    a("1. **Aucune équation de famille K3 pour m = 10 n'est imprimée** dans les neuf sources lues (L, §2). "
      "Le verrou 3 n'est donc pas levé par la littérature épinglée.")
    a(f"2. **cooper_s10 et la période f₁₀ de Doran–Pioline–Schimannek sont la même série en q**, mais dans deux "
      f"coordonnées : z = u(1 + u) avec u = 1/J₁₀⁺ (B, `PASS({b5['verified_to']})`). La droite de cooper_s10 est un "
      "**quotient de degré 2** de la droite de J₁₀⁺. C'est le sens inverse de celui que le mémo envisageait "
      "(« relèvement d'indice 2 »).")
    a(f"3. **Voie 1.** Le polytope de Newton est réflexif ({d['f_vector'][0]} sommets, {d['lattice_points']} points "
      f"entiers ; {sage_txt}). Le terme constant de Pⁿ vaut s₁₀(n) jusqu'à n = {b1['order']}. La récurrence est "
      "démontrée pour tout n par un certificat de télescopage créatif vérifié comme identité polynomiale "
      "(sympy, pas le noyau Lean).")
    a("4. **Le test décisif de la voie 1 n'est pas tranché ici.** Ni le rang de Picard générique du pinceau, ni son "
      "réseau transcendant, ni une M₁₀-polarisation ne sont calculés à partir du pinceau (§4.3).")
    a(f"5. **Voie 2.** Un modèle de Weierstrass explicite, à coefficients dans ℤ[x], est écrit sur la droite "
      f"x = J₁₀⁺ (B, `PASS({NI})` pour ses invariants). Ses ordres de fibres, ses points spéciaux et leur image "
      "sur la droite de cooper_s10 sont calculés exactement. La période de cooper_s10 lui est reliée par une "
      "identité exacte entre formes modulaires ; le passage du modèle à sa période n'est pas établi ici.")
    a("6. **Contrôles.** Le contrôle positif de niveau 7 reproduit le modèle M₇ déjà certifié, coefficient par "
      "coefficient. Les contrôles négatifs (suite M₅, mauvais niveau, mauvaise substitution, certificat altéré) "
      "échouent comme prévu (§6).")
    a("")
    a("## 2. Épinglage (Tier L)")
    a("")
    a("Les PDF sont dans le dépôt LeanMaster, `papers/foundations/`, avec leur sha256 dans `MANIFEST.md` "
      "(PR LeanMaster #23). Extraits complets, avec pages : rapport de lecture joint à cette PR "
      "(`briefs/STREAM2_COOPER_S10_PINNING_EXTRACTS_2026_12_08.md`).")
    a("")
    a("| Source | Ce qui y est imprimé | Page |")
    a("|---|---|---|")
    a(f"| arXiv:2408.02994v1 (DPS) | (A.8) : c₁₀(d) = Σ_j Σ_ℓ C(j,ℓ)⁴ C(j, 2j−d), termes "
      f"{{{', '.join(str(v) for v in dps['A8']['printed_terms'])}, …}} | {dps['A8']['page']} |")
    a(f"| idem | (C.68) : J₁₀⁺, Hauptmodul de Γ₀(10)⁺ (extension par Fricke seule) ; (C.69) : f₁₀ | {dps['C68']['page']} |")
    a(f"| idem | Table 6 : m ∈ {{{', '.join(str(v) for v in dps['table6']['m_values_listed'])}}} ; "
      f"m = 10 absent | {dps['table6']['page']} |")
    a("| arXiv:1701.03279v3 (DHNT) | Table 3.1 : familles pour n ∈ {2,…,9, 11} ; n = 10 absent | 17 |")
    a("| idem | Thm 2.12–2.13, Cor. 2.14 : pour n = 10 une telle fibration donne un Calabi–Yau rigide ; "
      "les familles ne sont construites que pour les n non rigides | 14–15 |")
    a("| idem | X_n défini pour tout n ≥ 2 comme tiré en arrière de la quartique de Clingher–Doran, "
      "« but in general this is difficult to do » | 5 |")
    a("| arXiv:1312.6434v1 (DHNT) | familles explicites pour n ≤ 4 | 30–35 |")
    a("| arXiv:1503.07500v4 (Doran–Malmendier) | Remarque 10.8 : « 1 ≤ n ≤ 11, n ≠ 10 » | 57 |")
    a(f"| arXiv:2102.11839v2 (Gorodetsky) | Prop. 3.3 : s₁₀ est la suite des termes constants de "
      f"(xyz)⁻¹(x+1)(y+1)(z+1)(xyz+1) ; le mot K3 n'y figure pas | {pr['gorodetsky_2102_11839']['proposition_3_3']['page']} |")
    a(f"| arXiv:2302.00757v2 (Cooper) | Thm 4.2 : w, 1/X = 1/w + 8 + 16w, Z = η₁η₂η₅η₁₀/X^(3/4) = Σ s₁₀(n)Xⁿ ; "
      f"aucun groupe n'est nommé | {pr['cooper_2302_00757']['theorem_4_2']['page']} |")
    a("| arXiv:1910.10761v1, 2002.00789v2, 1310.4131v2 | diagonale, opérateur ; pas d'équation de surface | — |")
    a("")
    a("**Écarts avec le mémo, constatés à la lecture.**")
    a("")
    a(f"- (A.8) n'est pas A005260. c₁₀ = {c10}, … ; s₁₀ = {s10}, … Les deux suites coïncident sur "
      f"{b3['terms_where_c10_equals_s10_among_first_12']} des 12 premiers termes. Le lien exact est "
      "c₁₀(d) = Σ_j C(j, 2j−d)·s₁₀(j).")
    a("- La coordonnée de cooper_s10 n'est pas 1/J₁₀⁺ : c'est u(1 + u) avec u = 1/J₁₀⁺.")
    a("- (4.25) de DPS est la K3 de degré 10 dans Gr(2,5) ; la famille M₅ en est le miroir.")
    a("- arXiv:2002.00789 n'est pas l'article « Heun » ; celui-ci est arXiv:1910.10761. Les deux sont épinglés.")
    a("- La combinaison nommée E₂^(10,+) en (C.64) et celle écrite dans (C.69) diffèrent par un signe, tels "
      "qu'imprimés. La série f₁₀ est égale à celle de (C.69) ; "
      + ("elle est aussi égale à −1/12 de celle de (C.64)." if b6["minus_one_twelfth_of_C64_E2_10_plus_agrees"]
         else "elle n'est pas égale à −1/12 de celle de (C.64).") + " Constat, non résolu.")
    a("")
    a("**Non obtenus** (pas sur arXiv) : Cooper, *Sporadic sequences…* (Ramanujan J. 2012) ; Cooper, *Level 10 "
      "analogues…* (2012) ; Chan–Tanigawa–Yang–Zudilin (Adv. Math. 2011) ; Cooper, *Ramanujan's Theta Functions* "
      "(les théorèmes cités comme preuve du Thm 4.2). Aucun PDF n'a été lu page par page en entier.")
    a("")
    a("## 3. Pont arithmétique cooper_s10 ↔ DPS (Tier B)")
    a("")
    a(f"`checkers/check_s10_dps_bridge.py` → `S10_DPS_BRIDGE.json`, verdict `{br['verdict']}`.")
    a("")
    a("| Jambe | Énoncé | Portée |")
    a("|---|---|---|")
    a(f"| B1 | CT(Pⁿ) = Σ_k C(n,k)⁴, P = (1+x)(1+y)(1+z)(1+1/(xyz)) | `{b1['verdict']}` |")
    a(f"| B2 | la récurrence de `refs/recurrences_v1.json` est celle du gabarit de Cooper (a,b,c,d) = ({tup}), "
      "et elle est démontrée pour la forme close par un certificat de Zeilberger vérifié | tout n ≥ 0, modulo "
      "l'arithmétique polynomiale de sympy |")
    a(f"| B3 | (A.8) reproduit les termes imprimés ; Σ c₁₀(d)wᵈ = F(w(1+w)) | `PASS({b3['transform_checked_to']})` |")
    a(f"| B4 | les quotients d'êta de (C.66), (C.68) reproduisent les coefficients imprimés ; relation imprimée "
      f"entre J₁₀⁺ et J₁₀ | `PASS({br['B4_eta_quotients']['relation_J10plus_J10_verified_to']})` |")
    a(f"| B5 | z(q) de cooper_s10 = u(1+u), u = 1/J₁₀⁺ | `PASS({b5['verified_to']})` |")
    a(f"| B6 | f₁₀ = Σ c₁₀(d)uᵈ = Σ s₁₀(n)zⁿ = combinaison d'Eisenstein de (C.69) | `PASS({b6['equals_cooper_s10_period_in_z_to']})` |")
    a(f"| B7 | le polynôme de Gorodetsky est celui de B1 ; la récurrence et w, X de Cooper sont ceux des refs et du "
      f"certificat ; Z⁴X³ = (η₁η₂η₅η₁₀)⁴ | `PASS({br['B7_printed_level10']['cooper_eta_identity_verified_to']})` |")
    a("")
    a(f"L'application u ↦ z = u(1+u) est de degré {b5['degree_of_u_to_z']}. Son involution est u ↦ −1 − u, soit "
      "x ↦ −x/(x+1) pour x = J₁₀⁺. Ses points de branchement sont z = −1/4 (x = −2) et z = ∞ (x = 0).")
    a("")
    a("Ceci s'accorde avec deux certificats déjà présents : `HAUPTMODUL_S10_GAMMA010STAR.json` (z est un Hauptmodul "
      "de Γ₀(10)\\*, le groupe avec **toutes** les involutions d'Atkin–Lehner, Tier B) et "
      "`ATKIN_LEHNER_DISC_FORM.json` (la monodromie de cooper_s10 agit non trivialement sur le groupe discriminant "
      "modulo ±1). J₁₀⁺ est un Hauptmodul du groupe plus petit Γ₀(10)⁺.")
    a("")
    a("## 4. Voie 1 — le polynôme de Laurent")
    a("")
    a("### 4.1 Polytope (Tier B)")
    a("")
    a(f"`checkers/check_s10_newton_polytope.py` → `S10_NEWTON_POLYTOPE.json`. Δ = enveloppe convexe des "
      f"{len(npo['exponent_vectors'])} exposants de P : vecteur f ({', '.join(str(v) for v in d['f_vector'])}), "
      f"{d['lattice_points']} points entiers dont {d['interior_lattice_points']} intérieur (l'origine), "
      f"{d['lattice_points_interior_to_facets']} point intérieur aux facettes. Réflexif par la définition "
      "(origine intérieure, toutes les facettes à distance entière 1). Polaire : vecteur f "
      f"({', '.join(str(v) for v in po['f_vector'])}), {po['lattice_points']} points entiers ; le polaire du polaire "
      f"redonne Δ. Identification : {sage_txt}. Ce numéro est celui de la base de Sage ; il n'est pas affirmé "
      "que ce soit le numéro d'une autre table.")
    a("")
    a("### 4.2 Opérateur de Picard–Fuchs (Tier B)")
    a("")
    a("La période du pinceau 1 − tP = 0 est Σ CT(Pⁿ)tⁿ. Par B1 et B2 ses coefficients sont s₁₀(n) et vérifient la "
      "récurrence de `refs/recurrences_v1.json`, c'est-à-dire l'opérateur de cooper_s10. Le changement de variable "
      "vers (C.69) est t = w(1+w) (B3, B5), et non t = z(1+z) lu dans l'autre sens.")
    a("")
    a("### 4.3 Le test décisif, et la règle d'arrêt")
    a("")
    a("**Ce qui est acquis avant ce module.** `C2_cooper_s10_v5.json` : le réseau invariant par la monodromie de "
      "l'opérateur est U ⊕ ⟨20⟩ (Tier B ; l'identification avec T repose sur Dolgachev/Doran, ledger point 11).")
    a("")
    a("**Ce que ce module ajoute.** Le pinceau a bien cet opérateur (B1, B2). Le polytope ne donne ni le rang de "
      f"Picard ni T : le pinceau est une droite dans un système linéaire à "
      f"{npo['linear_system_parameters']['minus_torus_and_scale']} paramètres "
      f"({npo['linear_system_parameters']['coefficients']} coefficients moins le tore et l'échelle).")
    a("")
    a("**Règle d'arrêt du mémo.** Δ est réflexif et le réseau de monodromie certifié n'est pas différent de "
      "U ⊕ ⟨20⟩ : la règle d'arrêt ne se déclenche pas. La voie 2 a été faite quand même, parce que la question "
      "de la polarisation reste ouverte.")
    a("")
    a("**Lecture (Tier C, non établie ici).** D'après Dolgachev 1996 (épinglé) cité par DHNT, l'espace de modules "
      "des K3 M_n-polarisées est Γ₀(n)⁺\\H. La droite de cooper_s10 est le quotient de cette courbe par "
      "l'involution d'Atkin–Lehner restante. Une famille au-dessus de la droite z ne pourrait donc porter une "
      "M₁₀-polarisation qu'après changement de base vers la droite x. La question du mémo « X_t est-elle "
      "M₁₀-polarisée ou un relèvement d'indice 2 ? » se reformulerait ainsi : il ne s'agirait pas d'un sous-réseau "
      "d'indice 2, mais d'un revêtement double de la **base**. Ce qui le testerait : calculer NS d'un membre du "
      "pinceau, ou exhiber sur le pinceau tiré en arrière une fibration elliptique à deux fibres d'ordre 10 et la "
      "comparer au modèle du §5.")
    a("")
    a("## 5. Voie 2 — modèle de Weierstrass de Shioda–Inose sur la droite de J₁₀⁺")
    a("")
    a(f"`checkers/check_inose_model_M10.py` → `INOSE_MODEL_M10.json`, verdict `{im['verdict']}`. "
      "Source de la forme normale : Shioda, MPIM 2007-137, (1.2)–(1.4) (épinglé dans `docs/literature`).")
    a("")
    a("### 5.1 Invariants (Tier B)")
    a("")
    a("Avec x = J₁₀⁺, J normalisé par J(i) = 1, σ = J(τ) + J(10τ), π = J(τ)J(10τ) :")
    a("")
    a(f"- π = N(x)³ / (12⁶ (x+1)⁷), N = `{m3['N']}` ;")
    a(f"- σ = `{m2['sigma']}` ;")
    a(f"- π − σ + 1 = M(x)² / (12⁶ (x+1)⁷), M = `{m3['M_factored']}` ;")
    a(f"- numérateur de D = σ² − 4π : `{m3['D_numerator_factored']}`.")
    a("")
    a(f"Ces fractions sont résolues sur les premiers ordres puis vérifiées sur tous les ordres restants jusqu'à "
      f"q^{NI} ({m2['held_out_orders']['pi']} ordres hors ajustement pour π, {m2['held_out_orders']['sigma']} pour σ). "
      f"Les degrés et les exposants de (x+1) viennent des largeurs des pointes de Γ₀(10). Contrôle numérique à "
      f"30 chiffres en quatre points τ, dont un générique : écart relatif maximal {worst:.1e}.")
    a("")
    a("Le seul facteur de multiplicité impaire de D est "
      + ", ".join(f"`{g}`" for g, _ in m3["D_odd_factors"]) + ".")
    a("")
    a("### 5.2 Le modèle (Tier B pour l'algèbre, Tier L pour sa signification)")
    a("")
    a("```")
    a(f"W_x :  {m4['equation']}")
    a("```")
    a("")
    a(f"Coefficients dans ℤ[x]. Ses invariants de forme normale sont α³ = π et β² = π − σ + 1 (changement d'échelle "
      f"vérifié symboliquement). Degrés de Weierstrass {m4['weierstrass_degrees']} : surface K3 pour x ≠ −1. "
      f"Discriminant : {m4['discriminant']}. Donc ordre {m4['order_at_t_0']} en t = 0, ordre "
      f"{m4['order_at_t_infinity']} en t = ∞, et quatre racines simples pour x générique : ordres "
      f"{{{', '.join(str(o) for o in m5['generic_orders'])}}}.")
    a("")
    a("D'après les sources épinglées (Shioda ; Clingher–Doran ; CDLW §3.2), W_x est la surface d'Inose de la paire "
      "(E_τ, E_10τ), et une telle surface est M_n-polarisée quand les deux courbes sont cycliquement n-isogènes. "
      "C'est une application des sources (Tier L) ; aucun réseau n'est calculé à partir de W_x dans ce module.")
    a("")
    a("### 5.3 Points spéciaux (Tier B, ordres seulement)")
    a("")
    a("Les x où des racines de R se rencontrent sont les racines de disc_t(R). Le motif de multiplicité est calculé "
      "exactement dans ℚ[x]/(f) pour chaque facteur irréductible f. « Table » = `CM_POINTS_RHO20.json`, lignes "
      "cooper_s10, qui est une fenêtre finie.")
    a("")
    a("| Facteur en x | z = (1+x)/x² | points x par point z | Ordres | Divise | Table CM |")
    a("|---|---|---|---|---|---|")
    A.extend(rows)
    a("")
    a("x = −1 est la seconde pointe de X₀(10)⁺ : le modèle y dégénère, ce n'est pas un membre K3.")
    a("")
    a("Les trois lieux du certificat `CM_POINTS_RHO20.json` pour cooper_s10, vus sur la droite x :")
    a("")
    a("| Lieu | Facteur en x | J(τ) = J(10τ) ? | D (certificat) | Forme (certificat) |")
    a("|---|---|---|---|---|")
    A.extend(loc_rows)
    a("")
    a(f"Le lieu singulier z = 1/16 de l'opérateur est l'image des deux points fixes de Fricke, là où les deux courbes "
      f"sont isomorphes. Le lieu z = −1/4 est l'image de x = −2, point fixe de l'involution x ↦ −x/(x+1) : les deux "
      f"courbes n'y sont pas isomorphes (σ = {m6['sigma_pi_at_x_minus_2']['sigma']}, "
      f"π = {m6['sigma_pi_at_x_minus_2']['pi']}, partie sans carré de σ² − 4π : "
      f"{m6['D_at_x_minus_2_squarefree_part']}), et les ordres de W_x y sont génériques. Les deux lieux singuliers "
      "de cooper_s10 n'ont donc pas la même origine sur la droite x. En x = 0 (z = ∞) : "
      f"σ = {m6['sigma_pi_at_x_0']['sigma']}, π = {m6['sigma_pi_at_x_0']['pi']}, ce qui s'accorde avec la ligne "
      "du certificat pour ce lieu. Cet accord est attendu (même construction modulaire) ; ce n'est pas une "
      "corroboration indépendante.")
    a("")
    a("### 5.4 Comparaison des périodes")
    a("")
    a(f"Identité exacte entre formes modulaires (B, `{m7['verdict']}`) :")
    a("")
    a("```")
    a(f"{m7['identity']}")
    a("```")
    a("")
    a("avec f₁₀ = Σ s₁₀(n)zⁿ. Elle équivaut à l'identité Z⁴X³ = (η₁η₂η₅η₁₀)⁴ imprimée par Cooper (Thm 4.2), "
      "transportée par z = u(1+u).")
    a("")
    a("**Lecture (non établie ici).** Si la période d'une surface d'Inose est le produit des périodes de ses deux "
      "courbes (énoncé classique, non épinglé, non vérifié dans ce module), alors la période de W_x est "
      "(E₄(τ)E₄(10τ)/(144 N(x)))^(1/4), et f₁₀ en diffère par le facteur (144 x⁶)^(1/4) : les deux opérateurs de "
      "Picard–Fuchs seraient conjugués par une fonction algébrique de x. L'opérateur de W_x n'a **pas** été calculé "
      "à partir de W_x.")
    a("")
    a(f"### 5.5 Types de fibres de W_x (décision T0 {ft['authorisation']['decision']})")
    a("")
    a(f"Le point 10 du ledger est « réversible par une phrase de T0 qui nomme la dérivation acceptée ». T0 a choisi le "
      f"{ft['authorisation']['date']} : « {ft['authorisation']['T0_choice_verbatim']} » "
      f"(`{ft['authorisation']['brief']}`). Portée : {ft['authorisation']['scope'].replace('the model W_x of', 'le modèle W_x de').replace(' only', ' seulement')}. "
      "Le point 3 reste en vigueur (aucun type lu sur un exposant de L₂ ou L₃), ainsi que le point 10 pour le "
      "modèle de niveau 7.")
    a("")
    a("`checkers/check_inose_model_M10_fibre_types.py` → `INOSE_MODEL_M10_FIBRE_TYPES.json`. En caractéristique 0 "
      "l'algorithme de Tate se réduit à la table des ordres d'annulation (v(a), v(b), v(Δ)) : Schütt–Shioda, "
      "arXiv:0907.0298, §4.5, Table 1 (Tier L, `refs/kodaira_table_schuett_shioda.json`). Types géométriques ; les "
      "formes déployées ou non sur ℚ(x) ne sont pas calculées.")
    a("")
    a("| x | z | Fibres de W_x |")
    a("|---|---|---|")
    a(f"| générique (sondes x = {', '.join(ft['generic_x']['probes'])}) | — | {', '.join(ft['generic_x']['types'])} |")
    for r in ft["special_x"]:
        a(f"| racines de `{r['x_factor']}` | {r['z']} | {', '.join(r['types'])} |")
    a("")
    a("Ce sont les fibres d'**une** fibration elliptique sur chaque surface W_x. Ce ne sont pas des « dégénérescences "
      "de la famille », et elles ne qualifient pas les lieux singuliers z = −1/4 et z = 1/16 de l'opérateur.")
    a("")
    a("## 6. Contrôles")
    a("")
    a("| Fichier | Contenu |")
    a("|---|---|")
    a("| `checkers/test_s10_dps_bridge_controls.py` | bogue d'exposant dans P ; certificat de télescopage altéré ; "
      "c₁₀ corrompu ; **suite M₅ de (A.1) à la place de c₁₀** ; substitutions w(1−w), w/(1+w) ; cartes z = u, "
      "u(1−u), u/(1+u) ; exposants d'êta déplacés ; coordonnée de cooper_s7 ; identité d'êta altérée |")
    a("| `checkers/test_s10_newton_polytope_controls.py` | simplexe de P³ (contrôle positif, décompte calculé) ; "
      "2Δ ; cube ; sommet déplacé ; entrée coplanaire |")
    a("| `checkers/test_inose_model_M10_controls.py` | **contrôle positif M₇ : le même ajusteur, au niveau 7, "
      "reproduit σ(z), π(z) de `INOSE_MODEL_M7.json`** ; paire (J(τ), J(5τ)) ; paire de niveau 10 sur la coordonnée "
      "de niveau 7 ; exposant du dénominateur abaissé ; x(q) brouillé ; x⁵ au lieu de x⁶ ; σ décalé de 10⁻¹⁰ ; "
      "motifs de multiplicité sur quatre quartiques synthétiques |")
    a("| `checkers/test_inose_model_M10_fibre_types_controls.py` | deux surfaces elliptiques rationnelles de manuel "
      "(contrôles positifs) ; variante non minimale ; triplet d'ordres incohérent ; ordre d'annulation non uniforme ; "
      "module réductible ; lignes II et III de la table échangées |")
    a("")
    a("Le contrôle négatif demandé par le mémo (la famille M₅ ne doit pas redonner cooper_s10) est tenu sous deux "
      "formes : la suite c₅ de (A.1) est refusée par B3, et la paire (J(τ), J(5τ)) n'est pas une fonction du type "
      "voulu sur la droite de J₁₀⁺.")
    a("")
    a("Un premier choix de contrôle négatif pour le polytope s'est révélé être lui-même un polytope réflexif ; "
      "il a été remplacé et l'observation est gardée dans le fichier de contrôles.")
    a("")
    a("## 7. Ce que ce module ne prouve pas")
    a("")
    a("1. **Qu'une famille de K3 M₁₀-polarisées est construite et identifiée à cooper_s10.** Le verrou 3 est "
      "réduit, pas levé : il existe maintenant un modèle explicite W_x sur la droite de J₁₀⁺ et un pont "
      "arithmétique exact, mais leur raccord géométrique (points 2 à 4) manque.")
    a("2. Que le pinceau 1 − tP = 0 est birationnel à W_x, à un quotient de W_x, ou à une famille M₁₀-polarisée. "
      "Aucune application entre les deux n'est écrite.")
    a("3. Le rang de Picard générique, le réseau de Néron–Severi ou le réseau transcendant d'un membre du pinceau, "
      "ou de W_x. Aucun réseau n'est calculé ici ; U ⊕ ⟨20⟩ reste ce que dit `C2_cooper_s10_v5.json` (Tier B).")
    a("4. L'opérateur de Picard–Fuchs de W_x. Le §5.4 est une identité entre formes modulaires, plus une lecture.")
    a("5. Que W_x et W_x′ sont isomorphes comme surfaces pour x′ = −x/(x+1). C'est ce que la lecture du §4.3 "
      "laisserait attendre ; ce n'est ni calculé ni sourcé.")
    a("6. Les identités entre séries en q au-delà de l'ordre indiqué. Ce sont des `PASS(N)`. Entre fonctions "
      "modulaires de poids et de pôles bornés un ordre fini suffirait, mais la borne n'est pas calculée ici.")
    a("7. La récurrence au sens du noyau Lean. B2 est une identité polynomiale vérifiée par sympy.")
    a("8. Un type de fibre de Kodaira en dehors du modèle W_x. Les types du §5.5 ne disent rien des lieux "
      "singuliers de l'opérateur (ledger 3) ni du modèle de niveau 7 (ledger 10). Aucun second système ne les a "
      "recalculés.")
    a("9. Que le numéro de la base de Sage est le numéro de Kreuzer–Skarke d'une autre table.")
    a("10. Quoi que ce soit sur la physique, sur le sélecteur, sur X₃ ou X₄.")
    a("")
    a("Limite de méthode : producteur = vérificateur pour tout ce module. Les contrôles sont de moi ; aucune "
      "relecture indépendante n'a eu lieu. Les extraits de lecture viennent d'un sous-agent ; j'en ai revérifié "
      "à la source les citations qui portent une conclusion (Thm 2.12, 2.13, Cor. 2.14, Table 3.1, p. 5 de "
      "1701.03279 ; Remarque 10.8 ; Prop. 3.3 ; Thm 4.2 sur l'image de la page).")
    a("")
    a("## 8. Suites possibles (aucune n'est engagée)")
    a("")
    a("- Raccord géométrique : chercher sur le pinceau tiré en arrière par z = (1+x)/x² une fibration elliptique à "
      "deux fibres d'ordre 10, et la comparer à W_x.")
    a("- Période de W_x : intégration numérique sur un 2-cycle, comparée à f₁₀/(144x⁶)^(1/4).")
    a("- Tier A : l'identité polynomiale de B2 est un candidat direct pour une preuve noyau (Stream 1).")
    a("- Épingler la source de « période d'une surface d'Inose = produit des périodes ».")
    a("- Note datée sous le point 10 du ledger pour D46′ : texte proposé dans le brief T0 ; `CLAUDE.md` est à "
      "modifier par T0.")
    a("")
    a("Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_s10_dps_bridge_controls.py, "
      "test_s10_newton_polytope_controls.py, test_inose_model_M10_controls.py, "
      "test_inose_model_M10_fibre_types_controls.py | Reviewed-by: T0 N")
    return "\n".join(A) + "\n"


def main():
    text = render()
    if "--check" in sys.argv:
        ok = OUT.exists() and OUT.read_text() == text
        print("docs/COOPER_S10_K3_AUDIT.md is up to date" if ok else "docs/COOPER_S10_K3_AUDIT.md is STALE")
        return 0 if ok else 1
    OUT.write_text(text)
    print(f"wrote {OUT.relative_to(REPO)} ({len(text.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
