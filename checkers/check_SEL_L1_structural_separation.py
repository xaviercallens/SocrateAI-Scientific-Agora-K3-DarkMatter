#!/usr/bin/env python3
"""
check_SEL_L1_structural_separation.py -- evaluator for condition 1 of T0's "Niveau 1" in SELECTOR.md §3
(frozen by T0 on 2026-12-09, annotated tag selector-freeze-2026-12-09), on the arithmetic of T(X) only.

T0's text (verbatim, SELECTOR.md §3): « Le sélecteur attracteur est déclaré en échec au niveau 1 si l'une des conditions
suivantes est réalisée : 1. Aucune propriété structurale interne calculée dans le protocole (groupe d'automorphismes,
fibration, monodromie, arithmétique de T(X)) ne distingue X_3 de X_4 autrement que par l'inégalité numérique des
discriminants (3 < 4). 2. Le bras de contrôle X_4 satisfait exactement les mêmes critères de sélection que X_3 à l'issue
du test apparié Arm V / Arm P / Arm 0. »

What it computes (exact integer enumeration, no network, deterministic), for T = [[2a,b],[b,2c]] (the repository's
convention, checkers/check_selected_k3_identification.py:5) of each arm:
  counted (« arithmétique de T(X) »):  |O(T)|; |SO(T)|, the isometries of the positive 2-plane that preserve its
                                       orientation, i.e. the Hodge isometries of T; the root system of T (vectors of norm 2)
  reported, NOT counted (discriminant data, i.e. « l'inégalité numérique des discriminants » restated): D, |D|, the
                                       discriminant group (Smith invariants of the Gram matrix), the CM field Q(sqrt D)
  NOT computed: Aut(X) (needs the lifting conditions of a Hodge isometry to X, not verified), elliptic fibrations, monodromy

Reading ruled by T0 on 2026-12-10 (D47′): the natural reading; a standalone checker counts as « le protocole ».
The certificate still states both readings:
  natural reading -- a property counts if it is a structural invariant of T other than the discriminant data. Argument: T0's
    own list names « arithmétique de T(X) » as a qualifying kind of property; for a pair of class number 1 every invariant of
    T is a function of D, so the strict reading below would leave that category empty for every such pair.
  strict reading  -- only properties not determined by D count. For X_3 and X_4 (class number 1) none does: condition 1 would
    be realised and, by T0's switching rules, the Fricke fallback activated.

Inputs: data/certificates/C6_CROSSFAMILY_SELECTOR.json (selected.T, control_arm.T, their D, per_family class numbers),
SELECTOR.md (to read whether §2's arm template is still marked NOT POSABLE). Output:
data/certificates/SEL_L1_STRUCTURAL_SEPARATION.json. Exit codes: 0 certificate written; 2 refused (input missing or
inconsistent).

Sealing clause of the frozen text: nothing from k3_astro/ or any other repository is read.
Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: checkers/test_SEL_L1_structural_separation_controls.py | Reviewed-by: T0 N
"""
import hashlib
import json
import math
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
INPUT = REPO_ROOT / "data" / "certificates" / "C6_CROSSFAMILY_SELECTOR.json"
SELECTOR = REPO_ROOT / "SELECTOR.md"
OUTPUT = REPO_ROOT / "data" / "certificates" / "SEL_L1_STRUCTURAL_SEPARATION.json"
VERSION = "1.1.0"

# T0 ruling D47′ (2026-12-10, briefs/T0_DECISIONS_2026_12_10_STREAM2.md), carried in band by the certificate:
# (a) condition 1 is read naturally; (b) a standalone checker counts as « le protocole » of T0's clause.
RULING = {"decision": "D47′", "date": "2026-12-10", "source": "briefs/T0_DECISIONS_2026_12_10_STREAM2.md",
          "condition_1_reading": "natural", "standalone_checker_counts_as_le_protocole": True}

COUNTED = ("order_O", "order_SO", "root_system")
REPORTED_NOT_COUNTED = ("D", "abs_D", "discriminant_group_smith", "cm_field_squarefree")


class Refused(Exception):
    pass


def gram(abc):
    a, b, c = abc
    return ((2 * a, b), (b, 2 * c))


def disc(abc):
    a, b, c = abc
    return b * b - 4 * a * c


def norm(G, v):
    (p, q), (_, r) = G
    x, y = v
    return p * x * x + 2 * q * x * y + r * y * y


def pair(G, u, v):
    (p, q), (_, r) = G
    return p * u[0] * v[0] + q * (u[0] * v[1] + u[1] * v[0]) + r * u[1] * v[1]


def vectors_of_norm(G, n):
    """All integer v with v^T G v = n, G positive definite 2x2 (exact; bounds from completing the square)."""
    (p, q), (_, r) = G
    det = p * r - q * q
    if p <= 0 or det <= 0:
        raise Refused("Gram matrix not positive definite")
    ymax = math.isqrt(n * p // det) + 1
    xmax = math.isqrt(n * r // det) + 1
    return sorted((x, y) for x in range(-xmax, xmax + 1) for y in range(-ymax, ymax + 1) if norm(G, (x, y)) == n)


def isometries(G):
    """All M in GL2(Z) with M^T G M = G, as column pairs (c1, c2)."""
    (p, q), (_, r) = G
    out = []
    for c1 in vectors_of_norm(G, p):
        for c2 in vectors_of_norm(G, r):
            if pair(G, c1, c2) == q:
                out.append((c1, c2))
    return out


def det_cols(m):
    (a, c), (b, d) = m  # columns c1 = (a, c), c2 = (b, d)
    return a * d - b * c


def root_system(G):
    roots = vectors_of_norm(G, 2)
    n = len(roots)
    if n == 0:
        return "empty", 0
    if n == 2:
        return "A1", 2
    if n == 4:
        u = roots[0]
        others = [v for v in roots if v not in (u, (-u[0], -u[1]))]
        return ("A1+A1" if all(pair(G, u, v) == 0 for v in others) else f"other({n})"), n
    if n == 6:
        return "A2", 6
    return f"other({n})", n


def smith_2x2(G):
    (p, q), (_, r) = G
    d1 = math.gcd(math.gcd(p, q), r)
    det = abs(p * r - q * q)
    return [d1, det // d1] if d1 else [0, 0]


def squarefree_part(n):
    s, k, m = 1 if n > 0 else -1, 2, abs(n)
    while k * k <= m:
        while m % (k * k) == 0:
            m //= k * k
        k += 1
    return s * m


def invariants(abc):
    G = gram(abc)
    iso = isometries(G)
    so = [m for m in iso if det_cols(m) == 1]
    rs, nroots = root_system(G)
    D = disc(abc)
    return {"form_abc": list(abc), "gram": [list(G[0]), list(G[1])],
            "order_O": len(iso), "order_SO": len(so), "root_system": rs, "number_of_norm2_vectors": nroots,
            "D": D, "abs_D": abs(D), "discriminant_group_smith": smith_2x2(G), "cm_field_squarefree": squarefree_part(D)}


def compare_pair(abc_sel, abc_ctl):
    """Condition 1 on two forms, under the declared (natural) reading."""
    i_sel, i_ctl = invariants(abc_sel), invariants(abc_ctl)
    differing = [k for k in COUNTED if i_sel[k] != i_ctl[k]]
    reported_differing = [k for k in REPORTED_NOT_COUNTED if i_sel[k] != i_ctl[k]]
    cond1 = "non réalisée" if differing else "réalisée"
    return {"selected": i_sel, "control": i_ctl, "counted_properties": list(COUNTED),
            "distinguishing_counted": differing, "differing_but_not_counted": reported_differing,
            "condition_1_natural_reading": cond1}


def condition_2_status(selector_text):
    sec2 = selector_text.split("## 2.", 1)[1].split("## 3.", 1)[0] if "## 2." in selector_text else ""
    if "NOT POSABLE" in sec2:
        return "non évaluable", "SELECTOR.md §2 marks the Arm V / Arm P / Arm 0 template NOT POSABLE"
    return "non évaluée", "SELECTOR.md §2 no longer marks the template NOT POSABLE; this checker does not evaluate condition 2"


def read_inputs(cert_path, selector_path):
    try:
        cert = json.loads(Path(cert_path).read_text())
        sel, ctl = cert["selected"], cert["control_arm"]
        abc_sel, abc_ctl = tuple(sel["T"]), tuple(ctl["T"])
        D_sel, D_ctl = sel["D"], ctl["D"]
        h = {f["family"]: f.get("class_number_h_D") for f in cert["result"]["per_family"]}
    except (KeyError, TypeError, ValueError, FileNotFoundError) as e:
        raise Refused(f"input certificate missing or malformed: {e!r}")
    if len(abc_sel) != 3 or len(abc_ctl) != 3:
        raise Refused("T must be a form (a, b, c)")
    if disc(abc_sel) != D_sel or disc(abc_ctl) != D_ctl:
        raise Refused(f"D recomputed from T disagrees with the certificate: {disc(abc_sel)} vs {D_sel}, {disc(abc_ctl)} vs {D_ctl}")
    try:
        selector_text = Path(selector_path).read_text()
    except FileNotFoundError as e:
        raise Refused(f"SELECTOR.md missing: {e!r}")
    return cert, sel, ctl, abc_sel, abc_ctl, h, selector_text


def evaluate(cert_path=INPUT, selector_path=SELECTOR):
    cert, sel, ctl, abc_sel, abc_ctl, h, selector_text = read_inputs(cert_path, selector_path)
    cmp_ = compare_pair(abc_sel, abc_ctl)
    c2, c2_reason = condition_2_status(selector_text)
    cond1 = cmp_["condition_1_natural_reading"]
    if cond1 == "réalisée":
        level1 = "échec au niveau 1 (condition 1), sous la lecture déclarée"
    else:
        level1 = "aucun échec établi au niveau 1 (lecture naturelle, D47′) ; condition 2 " + c2
    both_h1 = h.get(sel["family"]) == 1 and h.get(ctl["family"]) == 1
    strict = ("réalisée: both arms have class number 1, so every invariant of T is a function of D; under the strict reading "
              "no property counts, level 1 fails and T0's switching rules activate the Fricke fallback"
              if both_h1 else "not determined: a class number other than 1 is recorded")
    return {
        "certificate": "SEL_L1_STRUCTURAL_SEPARATION",
        "checker": "checkers/check_SEL_L1_structural_separation.py",
        "checker_version": VERSION,
        "tier": "B (exact integer enumeration; reading of T0's clause ruled by T0, D47′)",
        "t0_ruling": RULING,
        "criterion": "SELECTOR.md §3, T0's 'Niveau 1', condition 1 (frozen, tag selector-freeze-2026-12-09)",
        "inputs": {"C6_CROSSFAMILY_SELECTOR.json_sha256": hashlib.sha256(Path(cert_path).read_bytes()).hexdigest(),
                   "SELECTOR.md_sha256": hashlib.sha256(Path(selector_path).read_bytes()).hexdigest(),
                   "selected": {"family": sel["family"], "T": list(abc_sel), "D": sel["D"]},
                   "control_arm": {"family": ctl["family"], "T": list(abc_ctl), "D": ctl["D"]},
                   "class_numbers": h, "gram_convention": "T = [[2a, b], [b, 2c]] (checkers/check_selected_k3_identification.py:5)"},
        "comparison": cmp_,
        "condition_1": {"natural_reading": cond1, "strict_reading": strict,
                        "reading_status": f"ruled by T0: natural reading ({RULING['decision']}, {RULING['date']}); the strict reading is recorded, not applied",
                        "verdict_of_record": cond1},
        "condition_2": {"status": c2, "reason": c2_reason},
        "level_1_reading": level1,
        "not_computed": ["Aut(X) (lifting of Hodge isometries to X, and preservation of the Kähler/B data, not verified)",
                         "elliptic fibrations", "monodromy"],
        "not_claimed": ["any physical reading of either arm (ledger item 4; F5b)",
                        "that |O(T)|, |SO(T)| or the root system of T are automorphisms of X",
                        "D45' level 1 (S)(H), the integrity precondition: not evaluated here",
                        "'passed': T0's text defines failure only",
                        "blindness: the frozen session note already discloses printed structural differences between X_3 and X_4"],
        "controls": "checkers/test_SEL_L1_structural_separation_controls.py",
        "provenance": "Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: checkers/test_SEL_L1_structural_separation_controls.py | Reviewed-by: T0 N",
    }


def main(argv=None):
    try:
        res = evaluate()
    except Refused as e:
        print("REFUSED:", e)
        return 2
    OUTPUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    c = res["comparison"]
    print(f"selected {res['inputs']['selected']}: |O|={c['selected']['order_O']} |SO|={c['selected']['order_SO']} roots={c['selected']['root_system']}")
    print(f"control  {res['inputs']['control_arm']}: |O|={c['control']['order_O']} |SO|={c['control']['order_SO']} roots={c['control']['root_system']}")
    print("condition 1 (natural reading):", res["condition_1"]["natural_reading"], "| distinguishing:", c["distinguishing_counted"])
    print("condition 2:", res["condition_2"]["status"])
    print("level 1:", res["level_1_reading"])
    print("wrote", OUTPUT.relative_to(REPO_ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
