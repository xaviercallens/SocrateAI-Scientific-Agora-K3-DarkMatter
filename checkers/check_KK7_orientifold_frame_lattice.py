#!/usr/bin/env python3
"""check_KK7_orientifold_frame_lattice.py -- WP-KK7 (under D36', 2026-11-29): the normalization of the orientifold frame.

QUESTION (left open by WP-KK4 section 4). For a Kummer surface Km(C x C'), can the pair (tau_C, tau_C') be used as the moduli
(U, T) of a heterotic torus, and in which units is T = i the self-dual point?

INPUTS (Tier L; none of them is re-derived here)
  - Sen, hep-th/9605150, p.15-16 (re-read as page images): in the orientifold limit the type IIB axio-dilaton maps to the heterotic
    Kaehler modulus; the SO(32) heterotic string carries the Wilson lines U8 = diag(-I8, -I8, I8, I8), U9 = diag(-I8, I8, -I8, I8)
    (eq. (3.18)), breaking SO(32) to SO(8)^4. On the 16-dimensional Cartan torus these are the shifts
    A8 = (1/2^8, 0^8), A9 = (1/2^4, 0^4, 1/2^4, 0^4).
  - The Narain lattice Gamma_{2,18} = U + U + Gamma_16(-1), Gamma_16 = D16 union (D16 + (1/2)^16), and the standard form of the
    positive 2-plane with Wilson lines: u_i = eps_i + (E_ij + A_i.A_j / 2) eps^j + A_i, E = G + B  (so that u_i.u_k = 2 G_ik;
    this identity is CHECKED here, the parametrization itself is taken from the literature).
  - No source read states the factor 2 found below; it was derived by hand by a reading agent, re-derived by the orchestrator, and
    is machine-checked here.

WHAT IS COMPUTED (exact integers / Fractions)
  1. The lattice vectors of norm -2 orthogonal to the plane for every E: exactly 96, forming D4^4 (the roots of SO(8)^4).
  2. Their orthogonal complement N in Gamma_{2,18}: N = { n in Z^2, (w8, w9) in (2Z)^2, q = w8 A8 + w9 A9 }; odd windings are
     excluded because w8 A8 + w9 A9 is then not in Gamma_16.
  3. N has the basis (eps^8, g8', eps^9, g9') with Gram U(2) + U(2), g_i = 2 eps_i + 2 A_i, g8' = g8 + 2 eps^8,
     g9' = g9 + 2 eps^9 + 2 eps^8 (a unimodular change of basis of N).
  4. In N(1/2) = U + U the plane is the standard Narain plane of a Gamma_{2,2} with E_eff = 2 E + ((0, 1), (-1, 0)):
     G_eff = 2 G, B_eff = 2 B + 1. Hence U_eff = U and T_eff = 2 T + 1 (equivalent to 2 T under T -> T + 1).

CONSEQUENCE (a reading; the physical identification stays Tier C)
  The SO(8)^4-neutral charges form a Gamma_{2,2} whose self-dual point is T_eff = i, i.e. T = (B + i sqrt(det G)) of the
  physical torus equal to i/2 up to a shift. A Kummer surface has T_X = 2R with R = T(C x C'), and T_X sits in N = U(2) + U(2);
  so R is the positive-plane lattice of that neutral Gamma_{2,2}, and (tau_C, tau_C') are its (U_eff, T_eff) up to the
  duality group and the exchange. The "orientifold-frame record" of WP-KK4 (tr H over the products of R) is therefore the
  generalized-metric trace of the NEUTRAL Gamma_{2,2}; in the conventional units of the physical torus the Kaehler modulus is
  half of it.

Usage: python3 checkers/check_KK7_orientifold_frame_lattice.py [--emit]
Controls: checkers/test_KK7_orientifold_frame_lattice_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls | Reviewed-by: N
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "data" / "certificates" / "KK7_ORIENTIFOLD_FRAME_LATTICE.json"
H = Fr(1, 2)
A8 = tuple([H] * 8 + [Fr(0)] * 8)
A9 = tuple([H] * 4 + [Fr(0)] * 4 + [H] * 4 + [Fr(0)] * 4)


class Refuse(RuntimeError):
    pass


def dot16(x, y):
    return sum(a * b for a, b in zip(x, y))


def in_gamma16(q):
    q = [Fr(x) for x in q]
    integral = all(x.denominator == 1 for x in q)
    half = all(x.denominator == 2 for x in q)
    return (integral or half) and sum(q) % 2 == 0


def vec(n=(0, 0), w=(0, 0), q=None):
    """a vector of Gamma_{2,18} (x) Q: (n8, n9 | w8, w9 | q) = n_i eps^i + w^i eps_i + q."""
    return (tuple(Fr(x) for x in n), tuple(Fr(x) for x in w), tuple(Fr(x) for x in (q or [0] * 16)))


def form(v, u):
    """eps^i . eps_j = delta_ij, q negative definite."""
    return sum(a * b for a, b in zip(v[0], u[1])) + sum(a * b for a, b in zip(v[1], u[0])) - dot16(v[2], u[2])


def add(v, u, c=1):
    return tuple(tuple(a + c * b for a, b in zip(x, y)) for x, y in zip(v, u))


def scale(v, c):
    return tuple(tuple(c * a for a in x) for x in v)


def in_lattice(v):
    return all(x.denominator == 1 for x in v[0] + v[1]) and in_gamma16(v[2])


def plane(E, a8=A8, a9=A9):
    """u_8, u_9 for E = ((E88, E89), (E98, E99))."""
    A = (a8, a9)
    us = []
    for i in range(2):
        n = tuple(E[i][j] + dot16(A[i], A[j]) / 2 for j in range(2))
        w = tuple(1 if j == i else 0 for j in range(2))
        us.append(vec(n, w, A[i]))
    return us


def roots(a8=A8, a9=A9):
    """norm -2 lattice vectors with w = 0 orthogonal to the plane for every E: (q.A8, q.A9 | 0 | q), q = +-e_a +-e_b."""
    out = []
    for a, b in itertools.combinations(range(16), 2):
        for sa, sb in itertools.product((1, -1), repeat=2):
            q = [0] * 16
            q[a], q[b] = sa, sb
            r = vec((dot16(q, a8), dot16(q, a9)), (0, 0), q)
            if in_lattice(r):
                out.append(r)
    return out


def run(emit=False, a8=A8, a9=A9):
    E_samples = [((Fr(3, 7), Fr(1, 5)), (Fr(-2, 9), Fr(5, 4))), ((Fr(2), Fr(1, 3)), (Fr(1, 11), Fr(7, 2))),
                 ((Fr(1), Fr(0)), (Fr(0), Fr(1)))]
    # 0. the parametrization is a positive plane with metric 2G
    for E in E_samples:
        u = plane(E, a8, a9)
        for i in range(2):
            for k in range(2):
                if form(u[i], u[k]) != E[i][k] + E[k][i]:
                    raise Refuse("u_i . u_k != 2 G_ik")
    # 1. the roots
    R = roots(a8, a9)
    for r in R:
        if form(r, r) != -2:
            raise Refuse("a root does not have norm -2")
        for E in E_samples:
            if any(form(r, u) != 0 for u in plane(E, a8, a9)):
                raise Refuse("a root is not orthogonal to the plane")
    blocks = [range(0, 4), range(4, 8), range(8, 12), range(12, 16)]
    per_block = [sum(1 for r in R if all(r[2][i] == 0 for i in range(16) if i not in blk)) for blk in blocks]
    # 2. the complement: q' = w8 A8 + w9 A9, allowed windings
    allowed = [(w8, w9) for w8 in (0, 1) for w9 in (0, 1)
               if in_gamma16([w8 * x + w9 * y for x, y in zip(a8, a9)])]
    periodic = in_gamma16([2 * x for x in a8]) and in_gamma16([2 * x for x in a9])
    # 3. basis of N and its Gram
    e8, e9 = vec((1, 0)), vec((0, 1))
    g8 = vec((0, 0), (2, 0), [2 * x for x in a8])
    g9 = vec((0, 0), (0, 2), [2 * x for x in a9])
    g8p = add(g8, scale(e8, 2))
    g9p = add(add(g9, scale(e9, 2)), scale(e8, 2))
    basis = [e8, g8p, e9, g9p]
    if not all(in_lattice(b) for b in basis):
        raise Refuse("a basis vector of N is not in the lattice")
    if any(form(b, r) != 0 for b in basis for r in R):
        raise Refuse("a basis vector of N is not orthogonal to the roots")
    gram = [[int(form(x, y)) for y in basis] for x in basis]
    # 4. the plane inside N: 2 u_i = g_i' + (2E')_ij eps^j, E' = E + (1/2) ((0, 1), (-1, 0))
    plane_ok = True
    for E in E_samples:
        u = plane(E, a8, a9)
        Ep = ((E[0][0], E[0][1] + H), (E[1][0] - H, E[1][1]))
        want8 = add(add(g8p, scale(e8, 2 * Ep[0][0])), scale(e9, 2 * Ep[0][1]))
        want9 = add(add(g9p, scale(e8, 2 * Ep[1][0])), scale(e9, 2 * Ep[1][1]))
        plane_ok &= scale(u[0], 2) == want8 and scale(u[1], 2) == want9
    res = {"wilson_lines": {"A8": [str(x) for x in a8], "A9": [str(x) for x in a9]},
           "plane_metric_is_2G": True,
           "n_roots": len(R), "roots_per_block_of_four": per_block, "root_system": "D4^4" if per_block == [24] * 4 and len(R) == 96 else "other",
           "windings_mod_2_allowed_in_N": allowed, "membership_is_periodic_mod_2": periodic,
           "gram_of_N_in_basis_eps8_g8p_eps9_g9p": gram,
           "N_is_U2_plus_U2": gram == [[0, 2, 0, 0], [2, 0, 0, 0], [0, 0, 0, 2], [0, 0, 2, 0]],
           "plane_in_N_is_standard_with_E_eff_equal_2E_plus_J": plane_ok,
           "G_eff": "2 G", "B_eff": "2 B + 1", "U_eff": "U", "T_eff": "2 T + 1  (equivalent to 2 T)",
           "self_dual_point": "T_eff = i, i.e. T = (i - 1)/2, equivalent to i/2 up to the shift, in the units of the physical torus"}
    ok = (res["root_system"] == "D4^4" and allowed == [(0, 0)] and periodic and res["N_is_U2_plus_U2"] and plane_ok)
    res["verdict"] = ("NEUTRAL LATTICE IS U(2)+U(2); ITS HALF IS A STANDARD GAMMA_{2,2} WITH T_eff = 2T + 1, U_eff = U" if ok else "FAIL")
    if emit and ok:
        c = {"certificate": "KK7_ORIENTIFOLD_FRAME_LATTICE",
             "work_package": "WP-KK7 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK7_orientifold_frame_lattice.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "tier": "B for the lattice arithmetic; L for its inputs (Sen's Wilson lines; the standard Narain parametrization); the "
                     "factor 2 is NOT stated in any source read -- it is this computation; every physical reading is C",
             "result": res,
             "not_claimed": [
                 "that a source states T_eff = 2T: none read does (Sen gives no units; BKW and LMRS only say the orientifold-frame "
                 "basis is a non-integral rescaling)",
                 "that the heterotic complex structure equals tau_C: an inference, not a quoted statement",
                 "anything about the full Gamma_{2,18} generalized metric: only the SO(8)^4-neutral rank-4 block is treated",
                 "the dictionary with flux: as in WP-KK3, the duality statements are for the fluxless theories",
                 "any selection or observable; F5b is not lifted"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK7_orientifold_frame_lattice_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    res, ok = run(a.emit)
    print("roots:", res["n_roots"], res["roots_per_block_of_four"], res["root_system"])
    print("allowed windings mod 2:", res["windings_mod_2_allowed_in_N"])
    print("Gram of N:", res["gram_of_N_in_basis_eps8_g8p_eps9_g9p"], "| U(2)+U(2):", res["N_is_U2_plus_U2"])
    print("plane in N standard with E_eff = 2E + J:", res["plane_in_N_is_standard_with_E_eff_equal_2E_plus_J"])
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
