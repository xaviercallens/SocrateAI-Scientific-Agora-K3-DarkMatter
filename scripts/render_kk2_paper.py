#!/usr/bin/env python3
"""render_kk2_paper.py -- every number of papers/stream2_k3xk3_narain_frames_range_2026_11_30.tex (Part II), read from certificates.

Writes papers/tables/kk2_facts.tex (LaTeX macros for the numbers used in prose) and table fragments, from the certificates
KK4_NARAIN_POINTS_OF_A_LATTICE, KK5_DUAL_SCALE_RANGE_SCAN, KK6_S2_THEOREM, KK7_ORIENTIFOLD_FRAME_LATTICE,
KK8_INTRINSIC_MINIMUM_BOUNDS. Nothing is typed in as a result value (standing rule 5). The number of control statements of each
suite is counted from its file.

Usage:
  python3 scripts/render_kk2_paper.py            # write the fragments
  python3 scripts/render_kk2_paper.py --check    # exit 1 if any fragment is stale or a recorded verdict is not positive
  python3 scripts/render_kk2_paper.py --build    # write, then run pdflatex three times on the paper (needs a TeX installation)

Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-11-30 | Verified-by: --check | Reviewed-by: N
"""
import argparse
import re
import subprocess
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_kk_paper as R1  # noqa: E402

REPO = R1.REPO
OUT = R1.OUT
PAPER = "stream2_k3xk3_narain_frames_range_2026_11_30"
load, form, frac = R1.load, R1.form, R1.frac


def n_controls(stem):
    text = (REPO / "checkers" / f"test_{stem}_controls.py").read_text()
    return len(re.findall(r"^\s*check\(", text, flags=re.M))


def dec(s, digits=1):
    return f"{float(Fr(s)):.{digits}f}"


def facts():
    k4, k5, k6, k7, k8 = (load("KK4_NARAIN_POINTS_OF_A_LATTICE.json"), load("KK5_DUAL_SCALE_RANGE_SCAN.json"),
                          load("KK6_S2_THEOREM.json"), load("KK7_ORIENTIFOLD_FRAME_LATTICE.json"),
                          load("KK8_INTRINSIC_MINIMUM_BOUNDS.json"))
    if not (k4["bkw_frame_is_the_maximum_on_every_class"] and k5["S1_common_denominator_on_every_lattice"]
            and k5["S2_standard_product_is_max_on_every_lattice"] and not k5["S2_counterexamples"]
            and k6["S2_standard_point_is_the_unique_maximizer_on_every_lattice"] and k6["PRIM_violations"] == 0
            and k6["finite_remainder_D_below_256_covered_exhaustively"] and k6["admissible_set_description_confirmed_on_every_point"]
            and k7["plane_metric_is_2G"] and k7["N_is_U2_plus_U2"] and k7["plane_in_N_is_standard_with_E_eff_equal_2E_plus_J"]
            and k8["A_lower_bound_4_plus_4_over_det_holds"] and k8["A_equality_set_is_the_two_families"]
            and k8["eps_zero_iff_sum_of_two_coprime_squares_on_all_N_met"]):
        raise SystemExit("a verdict recorded in the certificates is not positive: refusing to render Part II's numbers")
    ratio_pair, ratio = k5["largest_max_over_min"][0]
    m = {
        "KKfourClasses": k4["n_classes"], "KKfourMulti": k4["n_classes_with_several_narain_points"],
        "KKfourNotMin": k4["n_classes_where_bkw_frame_is_not_minimal"], "KKfourBound": k4["bound"],
        "KKfourSaturating": ", ".join(form(q) for q in k4["classes_saturating_the_bound"]),
        "KKfiveWindow": k5["window_det_T_max"], "KKfiveLattices": k5["n_lattices"], "KKfiveMulti": k5["n_lattices_with_several_points"],
        "KKfiveMaxRatio": frac(ratio), "KKfiveMaxRatioDec": dec(ratio), "KKfiveMaxRatioAt": form(ratio_pair),
        "KKfiveSIdMaxK": k5["S3_family"]["k_max"],
        "KKsixLone": k6["L1_forms_checked"], "KKsixLoneD": k6["windows"]["l1"], "KKsixPrim": k6["PRIM_pairs_checked"],
        "KKsixPrimD": k6["windows"]["prim"], "KKsixCaseOne": k6["case1_inequalities_checked"],
        "KKsixCaseTwo": k6["case2_inequalities_checked"], "KKsixCasesD": k6["windows"]["cases"],
        "KKsixLA": k6["LA_pairs_checked"], "KKsixLAwin": k6["windows"]["la"], "KKsixLB": k6["LB_triples_checked"],
        "KKsixLBx": k6["windows"]["lb_x"], "KKsixLBg": k6["windows"]["lb_g"],
        "KKsixLattices": k6["S2_lattices_checked"], "KKsixPoints": k6["S2_points_checked"], "KKsixFull": k6["windows"]["full"],
        "KKsixNonPrim": k6["S2_non_primitive_lattices"], "KKsixSharp": k6["sharpness_family_rows"],
        "KKsixSharpD": k6["windows"]["sharp"], "KKsixThreshold": k6["analytic_part_of_PRIM_covers_D_from"],
        "KKsixTightD": k6["PRIM_tightest_non_trivial"]["D"], "KKsixTightRatio": k6["PRIM_tightest_non_trivial"]["ratio"],
        "KKsevenRoots": k7["n_roots"], "KKsevenRootSystem": k7["root_system"].replace("^", "^{") + "}" if "^" in k7["root_system"] else k7["root_system"],
        "KKeightLattices": k8["n_lattices"], "KKeightWindow": k8["window_det_T_max"], "KKeightEq": k8["A_equalities"],
        "KKeightBChecks": k8["B_checks"], "KKeightBSharp": k8["B_sharp_cases_with_positive_eps"],
        "KKeightCPrim": k8["C_primitive_lattices"], "KKeightCPrincipal": k8["C_principal_forms_with_equality"],
        "KKeightCClosed": k8["C_prime_closed_forms_checked"], "KKeightD": k8["D_class_number_one_multiples_checked"],
        "KKeightLemmaGrid": k8["lemma_grid_checks"],
        "KKeightMaxDstar": frac(k8["DATA_largest_Dstar_in_window"][0][1]), "KKeightMaxDstarDec": dec(k8["DATA_largest_Dstar_in_window"][0][1], 2),
        "KKeightMaxDstarAt": form(k8["DATA_largest_Dstar_in_window"][0][0]),
        "KKcontrolsFour": n_controls("KK4_narain_points_of_a_lattice"), "KKcontrolsFive": n_controls("KK5_dual_scale_range_scan"),
        "KKcontrolsSix": n_controls("KK6_s2_theorem"), "KKcontrolsSeven": n_controls("KK7_orientifold_frame_lattice"),
        "KKcontrolsEight": n_controls("KK8_intrinsic_minimum_bounds"),
    }
    # the census value that Part I called "the next value"
    k3 = load("KK3_HETEROTIC_NARAIN_DUAL_SCALE.json")
    m["KKcensusSecond"] = frac(sorted(Fr(t["trH_orbit_minimum"]) for t in k3["table"])[1])
    lines = ["% generated by scripts/render_kk2_paper.py from certificates -- do not edit"]
    lines += [f"\\newcommand{{\\{k}}}{{{v}}}" for k, v in m.items()]
    return "\n".join(lines) + "\n"


def table_frames():
    """Census classes where the standard (BKW) frame and the intrinsic minimum differ most."""
    k4 = load("KK4_NARAIN_POINTS_OF_A_LATTICE.json")
    rows = [t for t in k4["table"] if t["n_points"] > 1]
    rows.sort(key=lambda t: (-Fr(t["max"]) / Fr(t["intrinsic_min"]), t["T"]))
    lines = [r"\begin{tabular}{lrrll}", r"\toprule", r"$T$ & $\det T$ & points & $D^*(T)$ & standard frame (maximum) \\", r"\midrule"]
    for t in rows[:6]:
        lines.append(" & ".join(["$" + form(t["T"]) + "$", f"${t['det_T']}$", f"${t['n_points']}$", "$" + frac(t["intrinsic_min"]) + "$",
                                 "$" + frac(t["bkw_frame_value"]) + "$"]) + " \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


def table_minima():
    k5 = load("KK5_DUAL_SCALE_RANGE_SCAN.json")
    k4 = load("KK4_NARAIN_POINTS_OF_A_LATTICE.json")
    lines = [r"\begin{tabular}{lrl}", r"\toprule", r"$T$ & $\det T$ & $D^*(T)$ \\", r"\midrule"]
    for t, v in k5["smallest_intrinsic_minima"][:6]:
        lines.append(f"${form(t)}$ & ${t[0] * 4 * t[2] - t[1] ** 2}$ & ${frac(v)}$ \\\\")
    lines += [r"\midrule", r"\multicolumn{3}{l}{\emph{inside the tadpole-bounded census (" + str(k4["n_classes"]) + r" classes):}} \\"]
    for t, v in k4["smallest_intrinsic_minima"][:4]:
        lines.append(f"${form(t)}$ & ${t[0] * 4 * t[2] - t[1] ** 2}$ & ${frac(v)}$ \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


def table_family():
    k5 = load("KK5_DUAL_SCALE_RANGE_SCAN.json")
    s3 = k5["S3_family"]
    lines = [r"\begin{tabular}{rlll}", r"\toprule", r"$k$ & $T=(1,0,k(k+1))$ & $\operatorname{tr}\mathcal{H}$ at $(a,a)$ & excess over $4$ \\", r"\midrule"]
    for r in s3["first_rows"][:4] + [s3["last_row"]]:
        lines.append(f"${r['k']}$ & ${form(r['T'])}$ & ${frac(r['trH'])}$ & ${frac(r['excess_over_4'])}$ \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    return "\n".join(lines) + "\n"


FRAGMENTS = {"kk2_facts.tex": facts, "kk2_frames.tex": table_frames, "kk2_minima.tex": table_minima, "kk2_family.tex": table_family}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--build", action="store_true")
    a = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    stale = []
    for name, fn in FRAGMENTS.items():
        content, path = fn(), OUT / name
        if a.check:
            if not path.exists() or path.read_text() != content:
                stale.append(name)
        else:
            path.write_text(content)
            print("wrote", path)
    if a.check:
        if stale:
            print("STALE:", stale, file=sys.stderr)
            return 1
        print("OK: the Part II paper's fragments match the certificates")
        return 0
    if a.build:
        for _ in range(3):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", PAPER + ".tex"], cwd=REPO / "papers",
                               capture_output=True, text=True)
            if r.returncode:
                print(r.stdout[-3000:])
                return r.returncode
        print("built", REPO / "papers" / (PAPER + ".pdf"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
