#!/usr/bin/env python3
"""
test_SEL_L1_structural_separation_controls.py -- controls for checkers/check_SEL_L1_structural_separation.py.

Standing rule 1: a test that cannot fail is not a test. Every control uses NON-candidate forms (never (1,1,1) or (1,0,1)).

  E1  isometry-group orders and root systems of four non-candidate forms, cross-checked against an independent brute force
      over all integer 2x2 matrices with entries in [-4, 4]
  N1  a GL2(Z)-equivalent pair, (1,1,2) and (1,-1,2): condition 1 'réalisée' (the failing verdict is reachable)
  N2  different D, same computed structure, (1,0,2) D=-8 and (1,0,3) D=-12: 'réalisée' (discriminant data is not counted)
  P1  structurally different non-candidates, (2,2,2) and (2,0,2): 'non réalisée'
  T1  sandbox copy of C6_CROSSFAMILY_SELECTOR.json with both arms set to the non-candidate (2,2,2): 'réalisée'
  R1  refusals: control_arm removed; T edited without its D; SELECTOR.md missing
  C2  condition 2 reader: §2 text with / without 'NOT POSABLE' (synthetic text)
"""
import itertools
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))
import check_SEL_L1_structural_separation as sl  # noqa: E402

CANDIDATES = {(1, 1, 1), (1, 0, 1)}
failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def brute_orders(abc, box=4):
    G = sl.gram(abc)
    o = so = 0
    for a, b, c, d in itertools.product(range(-box, box + 1), repeat=4):
        cols = ((a, c), (b, d))
        if (sl.norm(G, cols[0]) == G[0][0] and sl.norm(G, cols[1]) == G[1][1]
                and sl.pair(G, cols[0], cols[1]) == G[0][1]):
            o += 1
            so += a * d - b * c == 1
    return o, so


def sandbox_paths(edit_cert=None, drop_selector=False):
    root = Path(tempfile.mkdtemp(prefix="sel_l1_ctl_"))
    cert = root / "C6_CROSSFAMILY_SELECTOR.json"
    sel = root / "SELECTOR.md"
    d = json.loads(sl.INPUT.read_text())
    if edit_cert:
        edit_cert(d)
    cert.write_text(json.dumps(d))
    if not drop_selector:
        shutil.copy(sl.SELECTOR, sel)
    return cert, sel


def refused(name, fn):
    try:
        fn()
        check(name, False, "not refused")
    except sl.Refused:
        check(name, True)


def main():
    print("E1 enumeration")
    known = {(2, 2, 2): (12, 6, "empty"), (2, 0, 2): (8, 4, "empty"),
             (1, 0, 2): (4, 2, "A1"), (1, 1, 2): (4, 2, "A1")}
    for abc, (o_exp, so_exp, rs_exp) in known.items():
        assert abc not in CANDIDATES
        inv = sl.invariants(abc)
        bo, bso = brute_orders(abc)
        check(f"E1 {abc}: |O|={inv['order_O']} |SO|={inv['order_SO']} roots={inv['root_system']}",
              (inv["order_O"], inv["order_SO"], inv["root_system"]) == (o_exp, so_exp, rs_exp) and (bo, bso) == (o_exp, so_exp),
              f"brute force {bo},{bso}")

    print("N1 / N2 / P1 pairs")
    r = sl.compare_pair((1, 1, 2), (1, -1, 2))
    check("N1 equivalent pair -> réalisée", r["condition_1_natural_reading"] == "réalisée", str(r["distinguishing_counted"]))
    r = sl.compare_pair((1, 0, 2), (1, 0, 3))
    check("N2 only D differs -> réalisée", r["condition_1_natural_reading"] == "réalisée"
          and "D" in r["differing_but_not_counted"], str(r))
    r = sl.compare_pair((2, 2, 2), (2, 0, 2))
    check("P1 different structure -> non réalisée", r["condition_1_natural_reading"] == "non réalisée"
          and set(r["distinguishing_counted"]) == {"order_O", "order_SO"}, str(r["distinguishing_counted"]))

    print("T1 tamper (both arms set to a non-candidate)")
    def both_222(d):
        d["selected"]["T"], d["selected"]["D"] = [2, 2, 2], -12
        d["control_arm"]["T"], d["control_arm"]["D"] = [2, 2, 2], -12
    c, s = sandbox_paths(both_222)
    res = sl.evaluate(c, s)
    check("T1 identical arms -> réalisée, level 1 failure", res["condition_1"]["natural_reading"] == "réalisée"
          and res["level_1_reading"].startswith("échec"), res["level_1_reading"])

    print("R1 refusals")
    def drop_ctl(d):
        del d["control_arm"]
    c, s = sandbox_paths(drop_ctl)
    refused("R1a control_arm missing", lambda: sl.evaluate(c, s))
    def bad_D(d):
        d["selected"]["T"] = [2, 2, 2]  # D left unchanged -> mismatch
    c, s = sandbox_paths(bad_D)
    refused("R1b T edited without its D", lambda: sl.evaluate(c, s))
    c, s = sandbox_paths(drop_selector=True)
    refused("R1c SELECTOR.md missing", lambda: sl.evaluate(c, s))

    print("C2 condition 2 reader")
    st, _ = sl.condition_2_status("## 1. x\n## 2. Control arm\nArm template: NOT POSABLE\n## 3. y\n")
    check("C2a NOT POSABLE in §2 -> non évaluable", st == "non évaluable", st)
    st, _ = sl.condition_2_status("## 1. x\n## 2. Control arm\nArm template: written\n## 3. NOT POSABLE elsewhere\n")
    check("C2b template written -> non évaluée (not silently 'passed')", st == "non évaluée", st)

    print()
    if failures:
        print(f"FAILED: {len(failures)} control(s): {failures}")
        return 1
    print("all SEL-L1 structural-separation controls passed")
    return 0


def test_controls():
    assert main() == 0


if __name__ == "__main__":
    sys.exit(main())
