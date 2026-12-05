#!/usr/bin/env python3
"""
check_D3_fricke_fallback.py -- D3 of the owner's memo of 2026-12-02 (SELECTOR.md section 4): the Gauss-Bonnet arithmetic of
the two family curves, and the fixed points of the Fricke involution W_N among their elliptic points. These are the candidates
the symmetric (fallback) selector would have to choose between. RECORD, NOT A GATE; Tier B; nothing is scored or ranked, and
the fallback is not frozen (SELECTOR.md section 3 stays TBD-AT-FREEZE).

Inputs, all existing certificates (no value typed):
- ELLIPTIC_POINTS_ARE_CM.json: each family's elliptic points, with the exact stabiliser elements and their determinants;
- CM_COMPLETENESS.json: points on X_0(n)* and Gamma_0(n)-classes per discriminant.

What it computes:
1. Gauss-Bonnet: the exact orbifold identity, with the function of check_external_review_fable_2026_09_21.py (audit clause
   F6), for the quotient each family's group names (s7: Gamma_0(7)*, quotient order 2; s10: Gamma_0(10)*, quotient order 4).
   The memo's "Gamma_0(10)+" is Conway-Norton notation for Gamma_0(10)*. This repository writes Gamma_0(n)+ for the
   Fricke extension, so the Fricke-only quotient Gamma_0(10)+10 (order 2) is kept as a control: it must FAIL with s10's
   elliptic orders.
2. Fricke fixed points: an elliptic point is fixed by W_N on the family curve iff its stabiliser contains an element of
   determinant N. That element must be an involution: trace 0, order 2 in PSL2.
3. Each such point's D0, z, v, points_on_X0n_star and gamma0_classes. The fallback's candidate set per family is ambiguous iff
   it has more than one point.
4. The result is compared with the statements of briefs/STREAM2_D3_FRICKE_FALLBACK_2026_12_05.md (CLAIMED below); a drift
   fails.

Controls: checkers/test_D3_fricke_fallback_controls.py.

Generated-by: Claude (Opus 5.5), Stream 2, 2026-12-05 | Verified-by: checkers/test_D3_fricke_fallback_controls.py |
Reviewed-by: T0 N
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
from check_external_review_fable_2026_09_21 import gauss_bonnet_matches  # noqa: E402

DATE = "2026-12-05"
FAMILIES = {"cooper_s7": {"n": 7, "quotient_order": 2, "group": "Gamma_0(7)*"},
            "cooper_s10": {"n": 10, "quotient_order": 4, "group": "Gamma_0(10)*"}}

# What the brief states, quoted for comparison only.
CLAIMED = {
    "cooper_s7": {"fricke_D0": [-28, -7], "ambiguous": True, "selector_point_is_fricke": False},
    "cooper_s10": {"fricke_D0": [-40], "ambiguous": False, "selector_point_is_fricke": False},
    "gamma0_10_plus_10_fails": True,
}


class Refuse(Exception):
    pass


def chk(c, msg):
    if not c:
        raise Refuse(msg)


def run(certs_dir, families=FAMILIES):
    ep = json.loads((certs_dir / "ELLIPTIC_POINTS_ARE_CM.json").read_text())
    cc = json.loads((certs_dir / "CM_COMPLETENESS.json").read_text())
    out = {}
    for fam, spec in families.items():
        n, q = spec["n"], spec["quotient_order"]
        F = ep["families"][fam]
        chk(F["group"].startswith(spec["group"]), f"{fam}: certificate group {F['group']!r} is not {spec['group']}")
        orders = sorted(F["orders_found"])
        gb_ok, gb = gauss_bonnet_matches(n, q, orders)
        chk(gb_ok, f"{fam}: Gauss-Bonnet fails for {spec['group']} with elliptic orders {orders}: {gb}")
        per_d = {r["D"]: r for r in cc["families"][fam]["per_D"]}
        fixed, selector_point_is_fricke = [], None
        for L in F["loci"]:
            dets = [e["det"] for e in L["elements_up_to_sign"]]
            fr = [e for e in L["elements_up_to_sign"] if e["det"] == n]
            for e in fr:
                chk(e["trace"] == 0 and e["order_in_PSL2"] == 2,
                    f"{fam} z={L['locus_z']}: a determinant-{n} stabiliser element is not an involution ({e})")
            if L["locus_z"] == "infinity":
                selector_point_is_fricke = bool(fr)
            if fr:
                row = per_d.get(L["D0"], {})
                fixed.append({"z": L["locus_z"], "D0": L["D0"], "v": L["v"], "stabiliser_order": L["stabilizer_order_exact"],
                              "stabiliser_dets": sorted(set(dets)),
                              "points_on_X0n_star": row.get("points_on_X0n_star"),
                              "gamma0_classes": row.get("gamma0_classes"), "completeness": row.get("verdict")})
        fixed.sort(key=lambda r: r["D0"])
        out[fam] = {"n": n, "group": spec["group"], "elliptic_orders": orders, "gauss_bonnet": gb,
                    "fricke_fixed_elliptic_points": fixed, "count": len(fixed), "ambiguous": len(fixed) > 1,
                    "selector_point_is_fricke": selector_point_is_fricke}
    plus10_ok, plus10 = gauss_bonnet_matches(10, 2, out["cooper_s10"]["elliptic_orders"])
    out["gamma0_10_plus_10"] = {"gauss_bonnet": plus10, "fails": not plus10_ok}
    return out


def verify(certs_dir, families=FAMILIES):
    r = run(certs_dir, families)
    for fam in ("cooper_s7", "cooper_s10"):
        want, got = CLAIMED[fam], r[fam]
        D0s = [p["D0"] for p in got["fricke_fixed_elliptic_points"]]
        chk(D0s == want["fricke_D0"] and got["ambiguous"] == want["ambiguous"]
            and got["selector_point_is_fricke"] == want["selector_point_is_fricke"],
            f"{fam}: brief says {want}, recomputation gives D0={D0s}, ambiguous={got['ambiguous']}, "
            f"selector_point_is_fricke={got['selector_point_is_fricke']} (matches_claim=False)")
        for p in got["fricke_fixed_elliptic_points"]:
            chk(p["points_on_X0n_star"] == 1 and p["completeness"] == "COMPLETE",
                f"{fam} D0={p['D0']}: not a single, complete point on X_0(n)*")
    chk(r["gamma0_10_plus_10"]["fails"] == CLAIMED["gamma0_10_plus_10_fails"],
        "Gamma_0(10)+10 unexpectedly satisfies Gauss-Bonnet with s10's elliptic orders (matches_claim=False)")
    return r


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--certs-dir", default=REPO / "data" / "certificates", type=Path)
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    try:
        r = verify(a.certs_dir)
    except Refuse as e:
        print("REFUSED:", e)
        return 2
    for fam in ("cooper_s7", "cooper_s10"):
        f = r[fam]
        print(f"  {fam}: {f['group']}, elliptic orders {f['elliptic_orders']}, Gauss-Bonnet area/2pi = "
              f"{f['gauss_bonnet']['area_over_2pi']} = {f['gauss_bonnet']['orbifold_euler_rhs']}")
        for p in f["fricke_fixed_elliptic_points"]:
            print(f"    W_{f['n']}-fixed: z={p['z']}, D0={p['D0']}, v={p['v']}, points on X0(n)*={p['points_on_X0n_star']}, "
                  f"Gamma0-classes={p['gamma0_classes']}")
        print(f"    fallback candidates: {f['count']} ({'AMBIGUOUS' if f['ambiguous'] else 'unique'}); "
              f"selector point z=inf fixed by W_{f['n']}: {f['selector_point_is_fricke']}")
    g = r["gamma0_10_plus_10"]["gauss_bonnet"]
    print(f"  Gamma_0(10)+10 with s10's orders: area/2pi = {g['area_over_2pi']} vs {g['orbifold_euler_rhs']} -> fails: "
          f"{r['gamma0_10_plus_10']['fails']}")
    print("D3 record verified against the brief: True")
    if a.emit:
        cert = {
            "certificate": "D3_FRICKE_FALLBACK", "checker": "checkers/check_D3_fricke_fallback.py", "checker_version": "1.0.0",
            "date": DATE, "tier": "B",
            "status": "RECORD, NOT A GATE. D3 of the owner's memo of 2026-12-02, run before SELECTOR.md is frozen (its section 4 "
                      "allows it). Lists the candidates of the symmetric fallback selector; does not freeze the fallback, its "
                      "failure criterion or any tiebreak. Nothing is scored or ranked.",
            "result": r,
            "inputs": {"sha256": {n: sha(a.certs_dir / n) for n in ("ELLIPTIC_POINTS_ARE_CM.json", "CM_COMPLETENESS.json")}},
            "not_claimed": ["a definition of the fallback selector at N = 7 (two candidates; a tiebreak would need a T0 text)",
                            "that the fallback is or is not triggered (its failure criterion is TBD-AT-FREEZE)",
                            "any physical reading (ledger item 4; F5b)",
                            "fixed points of W_N on X_0(N) itself, beyond the Gamma0-class counts read from CM_COMPLETENESS.json"],
            "controls": "checkers/test_D3_fricke_fallback_controls.py",
            "provenance": "Generated-by: Claude (Opus 5.5), Stream 2 | Verified-by: checkers/test_D3_fricke_fallback_controls.py "
                          "| Reviewed-by: T0 N",
        }
        out = a.certs_dir / "D3_FRICKE_FALLBACK.json"
        out.write_text(json.dumps(cert, indent=2, ensure_ascii=False) + "\n")
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
