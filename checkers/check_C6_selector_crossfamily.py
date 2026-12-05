#!/usr/bin/env python3
"""
check_C6_selector_crossfamily.py -- verifies AM-10 (K3_CRITERIA.md C6; T0 decision D44', 2026-12-04) against an exact
recomputation, and emits data/certificates/C6_CROSSFAMILY_SELECTOR.json.

AM-10 widens AM-8's selector, minimal |disc T|, from "within a register family" to "across the Tier-A register". The
Tier-A register is read from K3_CRITERIA.md section 1, the TIER_A_POOL line of the D5 freeze, and not from the keys
of a certificate. K-s18 stays in TIER_B_QUARANTINE and is outside AM-10. The family with the smallest per-family
minimum is the SELECTED candidate; the family with the next value is the paired CONTROL ARM. That arm is named in
the owner's memo of 2026-12-02 and recorded in D44'.

Standing rule 5: numbers are computed, never typed.
- Each family's minimum is recomputed by check_C6_selector_comparison.sel_D, an exact search over the occurrence
  criterion.
- Each minimum must be realised in the certificate window, and it must be unique on the modular curve:
  CM_COMPLETENESS.json, points_on_X0n_star = 1 and COMPLETE.
- A tie between the two smallest |D| is refused: AM-10 names one surface, or none.
- The result is compared against the values quoted from AM-10's prose (CLAIMED below); any drift fails.

As AM-6 requires, the outputs of the other known selectors are listed beside the pick. Each is read from a
confirmed clause or recomputed, never typed:
- SEL-N, minimal |v^2|, recomputed per family;
- the Fricke fixed points, from audit clauses F8 (W_7) and F9 (W_10), which must read CONFIRMED;
- the lattice-height pick, from audit clause F11's s10 entry.

Ledger rule 3 (in-band retraction): every certificate in data/certificates/ whose not_claimed list or status string
excludes a ranking of cooper_s7 over cooper_s10 is listed under "supersedes_no_ranking_entries", with the field. Those
certificates are records dated before AM-10 and are not rewritten.

What this certifies: AM-10's prose matches the recomputed cross-family minimum and control arm.
What it does NOT certify:
- that |disc T| is the right quantity to extremise (T0's ruling);
- any physical reading of X3 or X4 (ledger item 4; F5b stands);
- any score, or any ranking run (D31' and section 4 are unchanged);
- any change to the candidate register (D5).

Controls: checkers/test_C6_selector_crossfamily_controls.py.

Generated-by: Claude (Opus 5.5), Stream 2, 2026-12-04 | Verified-by: checkers/test_C6_selector_crossfamily_controls.py
| Reviewed-by: T0 Y (the decision, D44'), record N
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_C6_selector_comparison as sc  # noqa: E402

AUDIT_DATE = "2026-12-04"

# What AM-10's prose in K3_CRITERIA.md asserts, quoted for comparison only.
CLAIMED = {
    "selected": {"family": "cooper_s7", "D": -3, "T": [1, 1, 1], "z": "infinity"},
    "control": {"family": "cooper_s10", "D": -4, "T": [1, 0, 1], "z": "infinity"},
}


class Refuse(Exception):
    pass


def chk(c, msg):
    if not c:
        raise Refuse(msg)


def tier_a_register(text):
    """The Tier-A register from K3_CRITERIA.md section 1 (D5 freeze): `TIER_A_POOL` = {K-s7, K-s10}."""
    m = re.search(r"`TIER_A_POOL` = \{([^}]*)\}", text)
    chk(m is not None, "K3_CRITERIA.md carries no TIER_A_POOL line (section 1, D5 freeze)")
    out = []
    for tok in (t.strip() for t in m.group(1).split(",")):
        mm = re.fullmatch(r"K-s(\d+)", tok)
        chk(mm is not None, f"unparsed register entry {tok!r}")
        out.append((f"cooper_s{mm.group(1)}", int(mm.group(1))))
    return out


def cross_family_pick(per_family, extremum="min"):
    """per_family: list of dicts with keys family, D. Returns (selected, control). Refuses ties and fewer than 2."""
    chk(len(per_family) >= 2, f"AM-10 needs at least two register families, got {len(per_family)}")
    key = (lambda r: abs(r["D"])) if extremum == "min" else (lambda r: -abs(r["D"]))
    ordered = sorted(per_family, key=key)
    chk(abs(ordered[0]["D"]) != abs(ordered[1]["D"]),
        f"tie at |D| = {abs(ordered[0]['D'])} between {ordered[0]['family']} and {ordered[1]['family']}: "
        "AM-10 names one surface or none")
    return ordered[0], ordered[1]


def audit_clause(audit, cid):
    c = next((c for c in audit["clauses"] if c.get("id") == cid), None)
    chk(c is not None and c.get("verdict") == "CONFIRMED", f"audit clause {cid} is not CONFIRMED")
    return c


def superseded_no_ranking(certs_dir):
    pat = re.compile(r"ranking (of|or comparison of) (cooper_)?s7 (over|against|and) (cooper_)?s10|"
                     r"any ranking of the two families|no ranking of cooper_s7|cross-family rank", re.I)
    out = []
    for f in sorted(certs_dir.glob("*.json")):
        if f.name == "C6_CROSSFAMILY_SELECTOR.json":
            continue
        try:
            d = json.loads(f.read_text())
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if not isinstance(d, dict):
            continue
        hits = []
        nc = d.get("not_claimed")
        if isinstance(nc, list):
            hits += [{"field": "not_claimed", "text": s} for s in nc if isinstance(s, str) and pat.search(s)]
        st = d.get("status")
        if isinstance(st, str) and pat.search(st):
            hits.append({"field": "status", "text": st})
        if hits:
            out.append({"certificate": f.name, "entries": hits})
    return out


def verify(criteria_file, certs_dir, extremum="min"):
    text = Path(criteria_file).read_text()
    chk("AM-10" in text, "K3_CRITERIA.md C6 does not carry the AM-10 clause text")
    register = tier_a_register(text)
    cm = json.loads((certs_dir / "CM_POINTS_RHO20.json").read_text())
    cc = json.loads((certs_dir / "CM_COMPLETENESS.json").read_text())
    per_family = []
    for fam, n in register:
        chk(fam in cm["families"] and fam in cc["families"], f"register family {fam} has no rho = 20 data")
        d = sc.sel_D(cm["families"][fam]["rows"], n)
        per_d = {row["D"]: row for row in cc["families"][fam]["per_D"]}
        cr = per_d.get(d["D"])
        unique = cr is not None and cr.get("points_on_X0n_star") == 1 and cr.get("verdict") == "COMPLETE"
        locus = cm["families"][fam]["locus_hits"].get("infinity", [{}])[0]
        chk(d["window_realizes_global_min"], f"{fam}: the certificate window does not realise the global minimum")
        chk(unique, f"{fam}: D = {d['D']} is not unique on the modular curve (unique_on_curve=False)")
        z = "infinity" if (locus.get("D") == d["D"] and locus.get("v") == d["picked_row"]["v"]) else None
        per_family.append({"family": fam, "n": n, "D": d["D"], "T": d["picked_row"]["T"], "v": d["picked_row"]["v"],
                           "z": z, "class_number_h_D": d["class_number_h_D"], "unique_on_curve": unique,
                           "SEL-N": sc.sel_N(cm["families"][fam]["rows"])})
    sel, ctl = cross_family_pick(per_family, extremum)
    for role, got in (("selected", sel), ("control", ctl)):
        want = CLAIMED[role]
        ok = (got["family"] == want["family"] and got["D"] == want["D"] and got["T"] == want["T"]
              and got["z"] == want["z"])
        chk(ok, f"{role}: AM-10 text says {want}, recomputation gives "
                f"{{family: {got['family']}, D: {got['D']}, T: {got['T']}, z: {got['z']}}} (matches_claim=False)")
    audit = json.loads((certs_dir / "EXTERNAL_REVIEW_FABLE_2026_09_21_AUDIT.json").read_text())
    f8, f9, f11 = (audit_clause(audit, c) for c in ("F8", "F9", "F11"))
    others = {
        "SEL-N (minimal |v^2|), recomputed": {r["family"]: {"unique": r["SEL-N"]["unique"],
                                                            "D_of_tied_rows": [t["D"] for t in r["SEL-N"]["tied_rows"]]}
                                              for r in per_family},
        "Fricke fixed points W_7 (audit F8)": {"count": f8["evidence"]["order2_loci"], "D": f8["evidence"]["their_D0"]},
        "Fricke point W_10 (audit F9)": {"D": f9["evidence"]["z=1/16"]["D"], "h": f9["evidence"]["h(-40)"]},
        "lattice-height pick as named in AM-6 (its lattice confirmed by audit F11, s10 entry)": {"family": "cooper_s10",
                                                            "D": f11["evidence"]["s10_z=oo"]["D"],
                                                            "T": f11["evidence"]["s10_z=oo"]["T_X_reduced_form_abc"]},
    }
    return {"register": [f for f, _ in register], "per_family": per_family, "selected": sel, "control": ctl,
            "other_selectors": others, "supersedes_no_ranking_entries": superseded_no_ranking(certs_dir)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--criteria-file", default=REPO / "K3_CRITERIA.md", type=Path)
    ap.add_argument("--certs-dir", default=REPO / "data" / "certificates", type=Path)
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    try:
        r = verify(a.criteria_file, a.certs_dir)
    except Refuse as e:
        print("REFUSED:", e)
        return 2
    print("  Tier-A register:", r["register"])
    for p in r["per_family"]:
        print(f"  {p['family']}: min |D| = {abs(p['D'])} (D={p['D']}, T={p['T']}, z={p['z']}), unique on curve")
    print(f"  SELECTED: {r['selected']['family']} D={r['selected']['D']} T={r['selected']['T']}")
    print(f"  CONTROL ARM: {r['control']['family']} D={r['control']['D']} T={r['control']['T']}")
    for k, v in r["other_selectors"].items():
        print(f"  beside it, {k}: {v}")
    print(f"  'no ranking' entries superseded in band: {len(r['supersedes_no_ranking_entries'])} certificate(s)")
    print("AM-10 text verified against recomputation: True")
    if a.emit:
        cert = {
            "certificate": "C6_CROSSFAMILY_SELECTOR", "checker": "checkers/check_C6_selector_crossfamily.py",
            "checker_version": "1.0.0", "date": AUDIT_DATE, "tier": "B",
            "status": "Selector WIDENED: AM-10, K3_CRITERIA.md C6, T0 decision D44' (2026-12-04, T0's own sentence "
                      "'va pour B considerant notre nouvelle capacite de tester plus avec notre boucle', answering "
                      "briefs/STREAM2_DEC2026_ATTRACTOR_SELECTOR_RECONCILIATION_2026_12_04.md option B). Minimal "
                      "|disc T| across the Tier-A register selects one surface; the next family's pick is its paired "
                      "control arm (owner's memo 2026-12-02). A selector rule, not a score and not a ranking run.",
            "selected": {k: r["selected"][k] for k in ("family", "D", "T", "v", "z")},
            "control_arm": {k: r["control"][k] for k in ("family", "D", "T", "v", "z")},
            "result": r,
            "inputs": {"sha256": {n: sha(a.certs_dir / n) for n in (
                "CM_POINTS_RHO20.json", "CM_COMPLETENESS.json", "EXTERNAL_REVIEW_FABLE_2026_09_21_AUDIT.json")}},
            "not_claimed": ["that |disc T| is intrinsically the right quantity to extremise (a T0 ruling)",
                            "any physical reading of the selected surface or the control arm (ledger item 4; F5b)",
                            "any score or ranking run (D31'; K3_CRITERIA.md section 4 unchanged)",
                            "any change to the candidate register (D5): cooper_s10 stays in TIER_A_POOL",
                            "the fallback's failure criterion and the arm template (SELECTOR.md, TBD-AT-FREEZE)"],
            "controls": "checkers/test_C6_selector_crossfamily_controls.py",
            "provenance": "Generated-by: Claude (Opus 5.5), Stream 2 | Verified-by: "
                          "checkers/test_C6_selector_crossfamily_controls.py | Reviewed-by: T0 Y (decision D44'), record N",
        }
        out = a.certs_dir / "C6_CROSSFAMILY_SELECTOR.json"
        out.write_text(json.dumps(cert, indent=2, ensure_ascii=False) + "\n")
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
