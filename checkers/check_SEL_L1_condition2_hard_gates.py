#!/usr/bin/env python3
"""
check_SEL_L1_condition2_hard_gates.py -- T0's level 1, condition 2 (SELECTOR.md §3, T0's criterion, frozen by the annotated
tag selector-freeze-2026-12-09), under the reading T0 chose on 2026-12-11 (D49′).

The text (SELECTOR.md §3, verbatim):
  « Le bras de contrôle X₄ satisfait exactement les mêmes critères de sélection que X₃ à l'issue du test apparié
    Arm V / Arm P / Arm 0. »

T0's ruling (D49′, briefs/T0_DECISIONS_2026_12_11_STREAM2.md): « critères de sélection » are read as the hard gates
C1 / C2 / C3-symbolic (certified by C3b) / T3. T0 chose this reading knowing its stated consequence: X₄ passes the same hard
gates as X₃, so condition 2 is réalisée, level 1 fails, and the Fricke fallback activates.

Implementation (declared):
  - The status of each gate on each arm is read by check_SEL_D45_L1_integrity.hard_gates (imported, not copied), with the
    same pin to the freeze tag for K3_CRITERIA.md and scripts/render_status_table.py, the same verdict vocabularies, and the
    same refusal of unknown verdict strings. Inherited limit: (H) cannot fail through C2 (check_U1_lattice emits no failing
    token).
  - « satisfait exactement les mêmes critères »: every gate has status pass or fail on both arms (none 'neither'), and the set
    of gates passed by cooper_s10 equals the set passed by cooper_s7. Then the condition is « réalisée ».
    Any 'neither' (absent, DRAFT, RETRACTED, not a source of record) on either arm: « non évaluable », never « réalisée ».
    Otherwise: « non réalisée ».
  - C6 is not in the set, by T0's choice of option: it is the selector itself, and including it would make the condition
    unrealisable by construction.
  - Condition 1 is recomputed by check_SEL_L1_structural_separation.evaluate (D47′, natural reading), not read from its
    certificate.
  - T0's level 1 fails iff condition 1 or condition 2 is « réalisée ». SELECTOR.md §3 (dated note of 2026-12-09): « The fallback
    is activated by a failure of D45′ level 1, or of T0's level 1 (structural separation). »
  - Reachability table: the D45′ level-1 verdict function and this condition are run on four synthetic gate patterns (each arm
    all-pass, or failing C1 only), with (S) as stated. It records that no pattern leaves the attractor pick standing. This is
    computed by the imported functions, not typed.

Output: data/certificates/SEL_L1_CONDITION2_HARD_GATES.json. Exit: 0 written; 2 refused; 3 evaluator error.
Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: checkers/test_SEL_L1_condition2_hard_gates_controls.py | Reviewed-by: T0 N
"""
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_SEL_D45_L1_integrity as d45  # noqa: E402
import check_SEL_L1_structural_separation as ss  # noqa: E402

VERSION = "1.0.0"
OUTPUT = d45.CERTS / "SEL_L1_CONDITION2_HARD_GATES.json"
SELECTOR = REPO / "SELECTOR.md"
ARMS = d45.ARMS  # ("cooper_s7", "cooper_s10")
GATES = ("C1", "C2", "C3", "T3")  # C3 = C3-symbolic, certified by C3b_symsqrt_* (AM-2, D8')

CONDITION_2_TEXT = ("Le bras de contrôle $X_4$ satisfait exactement les mêmes critères de sélection que $X_3$ à l'issue du "
                    "test apparié Arm V / Arm P / Arm 0.")
FALLBACK_RULE_TEXT = "The fallback is activated by a failure of D45′ level 1, or of T0's level 1 (structural separation)."

RULING = {"decision": "D49′", "date": "2026-12-11", "source": "briefs/T0_DECISIONS_2026_12_11_STREAM2.md",
          "condition_2_reading": "hard gates",
          "owner_option_verbatim": "Hard gates C1/C2/C3b/T3",
          "owner_option_description_verbatim": "X₄ passes the same hard gates as X₃ (D45 certificate « passed »), so "
                                               "condition 2 is réalisée. Level 1 then FAILS and the Fricke fallback "
                                               "activates, with the N = 7 ambiguity to resolve (W₇ has two fixed points).",
          "gates": ["C1", "C2", "C3-symbolic (C3b)", "T3"], "C6_in_set": False}


class Refused(Exception):
    pass


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def condition_2(statuses):
    """statuses: {fam: {gate: 'pass'|'fail'|'neither'}} -> (status, reason)."""
    missing = [f"{fam}:{g}" for fam in ARMS for g in GATES if statuses[fam][g] == "neither"]
    if missing:
        return "non évaluable", "a gate is neither pass nor fail (absent, DRAFT, RETRACTED or not a source of record): " + \
               ", ".join(missing)
    passed = {fam: sorted(g for g in GATES if statuses[fam][g] == "pass") for fam in ARMS}
    if passed["cooper_s10"] == passed["cooper_s7"]:
        return "réalisée", f"cooper_s10 passes exactly the gates cooper_s7 passes: {passed['cooper_s7']}"
    return "non réalisée", f"gates passed differ: cooper_s7 {passed['cooper_s7']}, cooper_s10 {passed['cooper_s10']}"


def level_1(cond1, cond2):
    which = [n for n, c in (("condition 1", cond1), ("condition 2", cond2)) if c == "réalisée"]
    if which:
        return "échec au niveau 1", "réalisée: " + ", ".join(which)
    if "non évaluable" in (cond1, cond2):
        return "aucun échec établi", "no condition réalisée; at least one non évaluable"
    return "aucun échec établi", "no condition réalisée"


def reachability(cond1):
    """Runs the D45' verdict function and condition_2 on four synthetic gate patterns, (S) as stated."""
    S = {"status": "as stated", "reason": None}
    allpass = {g: "pass" for g in GATES}
    c1fail = dict(allpass, C1="fail")
    rows = []
    for name7, g7 in (("all pass", allpass), ("C1 fails", c1fail)):
        for name10, g10 in (("all pass", allpass), ("C1 fails", c1fail)):
            h7 = "fail" if "fail" in g7.values() else "pass"
            h10 = "fail" if "fail" in g10.values() else "pass"
            v45, _ = d45.verdict(S, h7, h10)
            c2, _ = condition_2({"cooper_s7": g7, "cooper_s10": g10})
            l1, _ = level_1(cond1, c2)
            activates = v45 == "failed" or l1 == "échec au niveau 1"
            stands = v45 == "passed" and l1 != "échec au niveau 1"
            rows.append({"cooper_s7": name7, "cooper_s10": name10, "D45_level_1": v45, "condition_2": c2,
                         "T0_level_1": l1, "fallback_activated": activates,
                         "escalated_to_T0": v45 == "inconclusive", "attractor_pick_stands": stands})
    return {"condition_1_used": cond1, "rows": rows,
            "attractor_pick_stands_in_some_row": any(r["attractor_pick_stands"] for r in rows)}


def evaluate(criteria_file=d45.CRITERIA, certs_dir=d45.CERTS, selector_file=SELECTOR, pin=True):
    if pin:
        try:
            d45.pin_check(criteria_file)
        except d45.Refused as e:
            raise Refused(str(e))
    sel_text = Path(selector_file).read_text(encoding="utf-8")
    if CONDITION_2_TEXT not in sel_text:
        raise Refused("the verbatim text of condition 2 is not found in SELECTOR.md")
    if FALLBACK_RULE_TEXT not in sel_text:
        raise Refused("the fallback activation rule is not found in SELECTOR.md §3")
    gates = {}
    try:
        for fam in ARMS:
            gates[fam] = d45.hard_gates(fam, certs_dir)[1]
    except d45.Refused as e:
        raise Refused(str(e))
    statuses = {fam: {g: gates[fam][g]["status"] for g in GATES} for fam in ARMS}
    c2, c2_reason = condition_2(statuses)
    try:
        r1 = ss.evaluate(Path(certs_dir) / "C6_CROSSFAMILY_SELECTOR.json", selector_file)
    except ss.Refused as e:
        raise Refused("condition 1: " + str(e))
    c1 = r1["condition_1"]["verdict_of_record"]
    l1, l1_reason = level_1(c1, c2)
    return {
        "certificate": "SEL_L1_CONDITION2_HARD_GATES",
        "checker": "checkers/check_SEL_L1_condition2_hard_gates.py",
        "checker_version": VERSION,
        "tier": "B (mechanical reading of certified inputs under a T0 reading)",
        "t0_ruling": RULING,
        "criterion": "SELECTOR.md §3, T0's 'Niveau 1', condition 2 (frozen, tag selector-freeze-2026-12-09)",
        "condition_2_text": CONDITION_2_TEXT,
        "inputs": {"K3_CRITERIA.md_sha256": sha(criteria_file),
                   "render_status_table.py_sha256": sha(REPO / "scripts" / "render_status_table.py"),
                   "SELECTOR.md_sha256": sha(selector_file),
                   "pinned_to_tag": bool(pin)},
        "gates": gates,
        "condition_2": {"status": c2, "reason": c2_reason,
                        "definition": "réalisée iff no gate is 'neither' on either arm and the set of gates passed by "
                                      "cooper_s10 equals the set passed by cooper_s7; any 'neither' gives non évaluable"},
        "condition_1": {"verdict_of_record": c1, "source": "check_SEL_L1_structural_separation.evaluate (D47′), recomputed"},
        "T0_level_1": {"verdict": l1, "reason": l1_reason},
        "fallback": {"rule": FALLBACK_RULE_TEXT,
                     "status": "activated" if l1 == "échec au niveau 1" else "not activated by T0's level 1",
                     "candidates": "read from data/certificates/D3_FRICKE_FALLBACK.json re-emitted on the same inputs "
                                   "(SELECTOR.md §3); not read by this checker"},
        "reachability": reachability(c1),
        "supersedes": {"SEL_L1_STRUCTURAL_SEPARATION.json": ["condition_2", "level_1_reading"]},
        "not_covered": ["C2: no failing verdict exists (inherited from check_SEL_D45_L1_integrity)",
                        "C6, outside the set by T0's choice",
                        "the paired arm test Arm V / Arm P / Arm 0, still NOT POSABLE (SELECTOR.md §2)",
                        "T0's level 2"],
        "not_claimed": ["any physical reading of any arm or Fricke point (ledger item 4; F5b)",
                        "any score or ranking run (D31')",
                        "that the fallback's surfaces are 'the' K3 of the programme (SELECTOR.md §3)",
                        "validity after a re-emission of any input: rerun (the sha256 values identify the inputs read)"],
        "controls": "checkers/test_SEL_L1_condition2_hard_gates_controls.py",
        "provenance": "Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: "
                      "checkers/test_SEL_L1_condition2_hard_gates_controls.py | Reviewed-by: T0 N",
    }


def main(argv=None):
    try:
        res = evaluate()
    except Refused as e:
        print("REFUSED:", e)
        return 2
    except Exception as e:  # noqa: BLE001
        print("EVALUATOR ERROR:", repr(e))
        return 3
    OUTPUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    for fam in ARMS:
        print(f"{fam}:", ", ".join(f"{g} {res['gates'][fam][g]['status']}" for g in GATES))
    print("condition 2:", res["condition_2"]["status"], "--", res["condition_2"]["reason"])
    print("condition 1 (D47′, recomputed):", res["condition_1"]["verdict_of_record"])
    print("T0 level 1:", res["T0_level_1"]["verdict"], "--", res["T0_level_1"]["reason"])
    print("fallback:", res["fallback"]["status"])
    print("attractor pick stands in some reachability row:", res["reachability"]["attractor_pick_stands_in_some_row"])
    print("wrote", OUTPUT.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
