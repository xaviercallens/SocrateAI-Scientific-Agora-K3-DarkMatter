#!/usr/bin/env python3
"""
check_SEL_D45_L1_integrity.py -- evaluator of D45' level 1 (integrity), the precondition of SELECTOR.md §3 (frozen by T0
on 2026-12-09, annotated tag selector-freeze-2026-12-09). SELECTOR.md §3, "Evaluator": « A dedicated checker with negative
controls, to be written from this text alone; it does not exist yet. »

The text it implements (SELECTOR.md §3, D45' level 1), checks run on both arms:
  (S) Separation. checkers/check_C6_selector_crossfamily.py exits 0, and its certificate names selected = cooper_s7
      (D = -3, z = infinity) and control_arm = cooper_s10 (D = -4, z = infinity), as in
      data/certificates/C6_CROSSFAMILY_SELECTOR.json (fields selected.D, control_arm.D).
  (H) Hard gates (K3_CRITERIA.md §4 as it stands at the tag, plus T3 under AM-9). For the arm's family: no certificate with
      a failing verdict for C1, C2 or C3-symbolic, and no T3_DISAGREE.
  failed: (S) refuses for a reason that names cooper_s7 (not unique on its curve; the window does not realise its minimum);
          or (S) refuses on a tie between the two arms; or (S) names a selected surface other than cooper_s7 / D = -3;
          or (H) fails for cooper_s7 while (H) passes for cooper_s10.
  passed: (S) exits 0 as stated and (H) passes on both arms.
  inconclusive: (H) fails for cooper_s10, or on both arms; or (S) refuses for a reason that does not single out cooper_s7;
          or a certificate that a check needs is absent or DRAFT (K3_CRITERIA.md §4: neither a pass nor a failure).

Implementation choices (declared; the precedence rule is flagged for T0):
  - Which certificate is "the" C1 / C2 / C3-symbolic / T3 certificate of a family is read from SOURCES in
    scripts/render_status_table.py (the generator of K3_CRITERIA.md §5), imported, not copied. C3-symbolic is certified
    by C3b_symsqrt_* (AM-2, T0 D8'). Each certificate is validated with the renderer's own cell checks.
  - K3_CRITERIA.md and scripts/render_status_table.py must be byte-identical to their copies at the tag; otherwise REFUSED.
  - Verdict vocabularies, read from the checkers that emit them: C1 PASS(n) / FAIL; C2 status LIVE / DRAFT (check_U1_lattice
    emits no failing token: (H) CANNOT fail through C2, declared in the certificate); C3b SYM2_OPERATOR_IDENTITY_PROVEN... /
    FAIL_BULK_MUM / NOT_SYMMETRIC_SQUARE / FAIL_PARTNER_VALIDATION; T3 T3_AGREE(n=..) / T3_DISAGREE. Any other string:
    REFUSED (never guessed). Absent or RETRACTED certificate: "neither" (as DRAFT).
  - (S) runs the real checker as a subprocess with the same interpreter, never --emit. Exit 0: as stated. Exit 2 with
    "REFUSED:": the reason is classified against the f-string templates of check_C6_selector_crossfamily.py. Any other
    exit: evaluator error, exit 3, no verdict.
  - Precedence: a "failed" bullet whose own condition is fully established wins; otherwise any "neither" input, any
    (S) reason that does not single out cooper_s7, or a lost control gives "inconclusive"; "(H) fails for cooper_s7"
    counts only if (H) is strictly "pass" for cooper_s10.

Output: data/certificates/SEL_D45_L1_INTEGRITY.json. Exit: 0 written; 2 refused; 3 evaluator error.
Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: checkers/test_SEL_D45_L1_integrity_controls.py | Reviewed-by: T0 N
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import render_status_table as rst  # noqa: E402

TAG = "selector-freeze-2026-12-09"
CRITERIA = REPO / "K3_CRITERIA.md"
CERTS = REPO / "data" / "certificates"
C6_CHECKER = REPO / "checkers" / "check_C6_selector_crossfamily.py"
OUTPUT = CERTS / "SEL_D45_L1_INTEGRITY.json"
VERSION = "1.0.0"
ARMS = ("cooper_s7", "cooper_s10")
WANT = {"selected": {"family": "cooper_s7", "D": -3, "z": "infinity"},
        "control_arm": {"family": "cooper_s10", "D": -4, "z": "infinity"}}

# refusal templates of check_C6_selector_crossfamily.py (f-strings at the tag), one regex each
S_TEMPLATES = [
    ("window", re.compile(r"^(?P<fam>\S+): the certificate window does not realise the global minimum$")),
    ("not_unique", re.compile(r"^(?P<fam>\S+): D = -?\d+ is not unique on the modular curve \(unique_on_curve=False\)$")),
    ("tie", re.compile(r"^tie at \|D\| = \d+ between \S+ and \S+: AM-10 names one surface or none$")),
    ("role_mismatch", re.compile(r"^(?P<role>selected|control): AM-10 text says .*, recomputation gives "
                                 r"\{family: (?P<fam>[^,]+), D: (?P<D>-?\d+), T: .*, z: (?P<z>[^}]+)\} \(matches_claim=False\)$")),
]

C1_PASS, C1_FAIL = re.compile(r"^PASS\(\d+\)$"), {"FAIL"}
C3_PASS_PREFIX, C3_FAIL = "SYM2_OPERATOR_IDENTITY_PROVEN", {"FAIL_BULK_MUM", "NOT_SYMMETRIC_SQUARE", "FAIL_PARTNER_VALIDATION"}
T3_PASS, T3_FAIL = re.compile(r"^T3_AGREE\(n=\d+\)$"), {"T3_DISAGREE"}


class Refused(Exception):
    pass


class EvaluatorError(Exception):
    pass


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def at_tag(rel):
    r = subprocess.run(["git", "-C", str(REPO), "show", f"{TAG}:{rel}"], capture_output=True)
    if r.returncode:
        raise Refused(f"cannot read {rel} at tag {TAG}")
    return r.stdout


def pin_check(criteria_file):
    if Path(criteria_file).read_bytes() != at_tag("K3_CRITERIA.md"):
        raise Refused("K3_CRITERIA.md differs from its copy at the freeze tag (§4 'as it stands at the tag')")
    if (REPO / "scripts" / "render_status_table.py").read_bytes() != at_tag("scripts/render_status_table.py"):
        raise Refused("scripts/render_status_table.py (the certificate map) differs from its copy at the freeze tag")


# ------------------------------------------------------------------ (H)
def gate(col, fam, certs_dir):
    """Returns (status, detail, cert_name, sha256) with status in pass / fail / neither."""
    spec = rst.SOURCES[col]
    entry = spec["certs"].get(fam)
    if entry is None:
        return "neither", "no certificate designated in the source map", None, None
    name = entry[0] if isinstance(entry, tuple) else entry
    f = Path(certs_dir) / name
    if not f.exists():
        return "neither", "certificate absent", name, None
    try:
        d = rst.load_cert(Path(certs_dir), name)
    except rst.RenderError as e:
        return "neither", f"not a source of record: {e}", name, sha(f)
    try:
        if col == "C1":
            rst.cell_c1(d, fam, name)
            v = d["verdict"]
            st = "pass" if C1_PASS.match(v) else "fail" if v in C1_FAIL else None
        elif col == "C2":
            rst.cell_c2(d, fam, name, Path(certs_dir))
            head = d["status"].split(" - ")[0].split(" ")[0].upper()
            v = d["status"][:60]
            st = "pass" if head == "LIVE" else "neither" if head == "DRAFT" else None
        elif col == "C3":
            rst.cell_c3(d, fam, name)
            v = d["verdict"]
            st = "pass" if v.startswith(C3_PASS_PREFIX) else "fail" if v in C3_FAIL else None
        elif col == "T3":
            rst.cell_t3(d, fam, name)
            v = d["results"][fam]["verdict"]
            st = "pass" if T3_PASS.match(v) else "fail" if v in T3_FAIL else None
        else:
            raise Refused(f"unknown gate {col}")
    except rst.RenderError as e:
        raise Refused(f"{name}: fails the renderer's validation: {e}")
    if st is None:
        raise Refused(f"{name}: verdict {v!r} is not in the vocabulary of its checker")
    return st, v, name, sha(f)


def hard_gates(fam, certs_dir):
    rows = {}
    for col in ("C1", "C2", "C3", "T3"):
        st, v, name, h = gate(col, fam, certs_dir)
        rows[col] = {"status": st, "verdict_or_status": v, "certificate": name, "sha256": h}
    sts = [r["status"] for r in rows.values()]
    overall = "fail" if "fail" in sts else "neither" if "neither" in sts else "pass"
    return overall, rows


# ------------------------------------------------------------------ (S)
def classify_refusal(reason):
    for kind, rx in S_TEMPLATES:
        m = rx.match(reason)
        if not m:
            continue
        if kind in ("window", "not_unique"):
            return ("failed" if m.group("fam") == "cooper_s7" else "inconclusive"), kind
        if kind == "tie":
            return "failed", kind
        if kind == "role_mismatch":
            if m.group("role") == "selected" and (m.group("fam").strip() != "cooper_s7" or int(m.group("D")) != -3):
                return "failed", kind
            return "inconclusive", kind
    return "inconclusive", "other"


def separation(criteria_file, certs_dir):
    r = subprocess.run([sys.executable, str(C6_CHECKER), "--criteria-file", str(criteria_file), "--certs-dir", str(certs_dir)],
                       capture_output=True, text=True)
    out = r.stdout.strip().splitlines()
    if r.returncode == 2:
        lines = [l for l in out if l.startswith("REFUSED:")]
        if not lines:
            raise EvaluatorError("C6 checker exited 2 without a REFUSED line")
        reason = lines[-1][len("REFUSED:"):].strip()
        cls, kind = classify_refusal(reason)
        return {"exit": 2, "reason": reason, "template": kind, "status": cls}
    if r.returncode != 0:
        raise EvaluatorError(f"C6 checker crashed (exit {r.returncode}): {r.stderr.strip()[-300:]}")
    f = Path(certs_dir) / "C6_CROSSFAMILY_SELECTOR.json"
    if not f.exists():
        return {"exit": 0, "status": "inconclusive", "reason": "C6_CROSSFAMILY_SELECTOR.json absent", "template": None}
    c = json.loads(f.read_text())
    got = {role: {k: c.get(role, {}).get(k) for k in ("family", "D", "z")} for role in WANT}
    if got["selected"] != WANT["selected"]:
        st = "failed" if (got["selected"]["family"] != "cooper_s7" or got["selected"]["D"] != -3) else "inconclusive"
        return {"exit": 0, "status": st, "reason": f"certificate names selected {got['selected']}", "template": None,
                "certificate_sha256": sha(f)}
    if got["control_arm"] != WANT["control_arm"]:
        return {"exit": 0, "status": "inconclusive", "reason": f"certificate names control_arm {got['control_arm']}",
                "template": None, "certificate_sha256": sha(f)}
    return {"exit": 0, "status": "as stated", "reason": None, "template": None, "certificate_sha256": sha(f)}


# ------------------------------------------------------------------ verdict
def verdict(S, H7, H10):
    if S["status"] == "failed":
        return "failed", "(S) " + (S["reason"] or "")
    if H7 == "fail" and H10 == "pass":
        return "failed", "(H) fails for cooper_s7 while (H) passes for cooper_s10"
    if S["status"] == "as stated" and H7 == "pass" and H10 == "pass":
        return "passed", "(S) exits 0 as stated and (H) passes on both arms"
    why = []
    if S["status"] != "as stated":
        why.append("(S): " + (S["reason"] or S["status"]))
    if H10 == "fail":
        why.append("(H) fails for cooper_s10 (control lost)")
    if H7 == "neither" or H10 == "neither":
        why.append("a certificate needed by (H) is absent, DRAFT or not a source of record")
    return "inconclusive", "; ".join(why) or "no bullet of the text applies"


def evaluate(criteria_file=CRITERIA, certs_dir=CERTS, pin=True):
    if pin:
        pin_check(criteria_file)
    S = separation(criteria_file, certs_dir)
    H = {fam: hard_gates(fam, certs_dir) for fam in ARMS}
    v, why = verdict(S, H["cooper_s7"][0], H["cooper_s10"][0])
    return {
        "certificate": "SEL_D45_L1_INTEGRITY",
        "checker": "checkers/check_SEL_D45_L1_integrity.py",
        "checker_version": VERSION,
        "tier": "B (mechanical reading of certified inputs)",
        "criterion": "SELECTOR.md §3, D45' level 1 (integrity), precondition of T0's criterion (frozen, tag selector-freeze-2026-12-09)",
        "inputs": {"K3_CRITERIA.md_sha256": sha(criteria_file),
                   "render_status_table.py_sha256": sha(REPO / "scripts" / "render_status_table.py"),
                   "pinned_to_tag": bool(pin)},
        "S": S,
        "H": {fam: {"overall": H[fam][0], "gates": H[fam][1]} for fam in ARMS},
        "verdict": v,
        "reason": why,
        "precedence_rule": "a fully established 'failed' bullet wins; otherwise any 'neither' input, an (S) reason that "
                           "does not single out cooper_s7, or a lost control gives 'inconclusive'; '(H) fails for "
                           "cooper_s7' counts only if (H) is strictly 'pass' for cooper_s10 (flagged for T0)",
        "not_covered": ["C2: check_U1_lattice.py emits no failing verdict (LIVE or DRAFT only), so (H) cannot fail through C2",
                        "the extension of check_D3_fricke_fallback.py that tells which arm was removed (SELECTOR.md §3)",
                        "T0's level 1 (see SEL_L1_STRUCTURAL_SEPARATION.json) and level 2"],
        "not_claimed": ["that the attractor selector is physically right (the text says level 1 does not test it)",
                        "any physical reading of either arm (ledger item 4; F5b)", "any score or ranking run (D31')",
                        "blindness: SELECTOR.md §3 discloses a hand reading of 2026-12-07 that gave 'passed'",
                        "validity after a re-emission of any input: rerun (the sha256 values identify the inputs read)"],
        "controls": "checkers/test_SEL_D45_L1_integrity_controls.py",
        "provenance": "Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: checkers/test_SEL_D45_L1_integrity_controls.py | Reviewed-by: T0 N",
    }


def main(argv=None):
    try:
        res = evaluate()
    except Refused as e:
        print("REFUSED:", e)
        return 2
    except EvaluatorError as e:
        print("EVALUATOR ERROR:", e)
        return 3
    OUTPUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    print("(S):", res["S"]["status"], "| exit", res["S"]["exit"])
    for fam in ARMS:
        g = res["H"][fam]
        print(f"(H) {fam}: {g['overall']} |", ", ".join(f"{k} {v['status']}" for k, v in g["gates"].items()))
    print("D45' level 1:", res["verdict"], "--", res["reason"])
    print("wrote", OUTPUT.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
