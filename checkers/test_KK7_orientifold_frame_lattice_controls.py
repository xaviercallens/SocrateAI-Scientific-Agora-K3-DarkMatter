#!/usr/bin/env python3
"""Controls for check_KK7_orientifold_frame_lattice.py (standing rule 1).

The result (neutral lattice U(2)+U(2), factor 2 on the Kaehler modulus, shift by 1) must come from the Wilson lines: without
them, or with only one, the checker must NOT report it.
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk7", HERE / "check_KK7_orientifold_frame_lattice.py")
kk7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk7)

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


ZERO = tuple([Fr(0)] * 16)
res, ok = kk7.run()
check("P0 with Sen's Wilson lines: 96 roots = D4^4, even windings only, N = U(2)+U(2), plane standard with E_eff = 2E + J", ok)

r0, ok0 = kk7.run(a8=ZERO, a9=ZERO)
check("C1 without Wilson lines the roots are the 480 roots of D16, every winding parity is allowed, and the verdict is negative",
      r0["n_roots"] == 480 and len(r0["windings_mod_2_allowed_in_N"]) == 4 and not ok0)
r1, ok1 = kk7.run(a9=ZERO)
check("C2 with only the first Wilson line the root count is 224 (D8^2), not 96, and the verdict is negative",
      r1["n_roots"] == 224 and not ok1)

half = [Fr(1, 2)] * 16
check("C3 Gamma_16 membership: (1/2)^16 is in; flipping one sign (odd sum) is out; e_1 is out; e_1 + e_2 is in",
      kk7.in_gamma16(half) and not kk7.in_gamma16(half[:15] + [Fr(-1, 2)])
      and not kk7.in_gamma16([1] + [0] * 15) and kk7.in_gamma16([1, 1] + [0] * 14))

e8, e9 = kk7.vec((1, 0)), kk7.vec((0, 1))
g8 = kk7.vec((0, 0), (2, 0), [2 * x for x in kk7.A8])
g9 = kk7.vec((0, 0), (0, 2), [2 * x for x in kk7.A9])
g8p = kk7.add(g8, kk7.scale(e8, 2))
naive = kk7.add(g9, kk7.scale(e9, 2))
check("C4 the shift B_eff = 2B + 1 is forced: g9 + 2 eps^9 is null but NOT orthogonal to g8' (pairing -4); adding 2 eps^8 repairs it",
      kk7.form(naive, naive) == 0 and kk7.form(naive, g8p) == -4
      and kk7.form(kk7.add(naive, kk7.scale(e8, 2)), g8p) == 0)
check("C5 the factor 2 is forced: odd windings are excluded, e.g. w = (1, 0) gives q = A8, which is not in Gamma_16",
      not kk7.in_gamma16(kk7.A8) and not kk7.in_gamma16(kk7.A9)
      and not kk7.in_gamma16([x + y for x, y in zip(kk7.A8, kk7.A9)]))
E = ((Fr(1), Fr(0)), (Fr(0), Fr(1)))
u = kk7.plane(E)
check("C6 the plane really meets the Wilson lines: u_8 . u_9 = 2 G_89 = 0 holds only because of the A_8.A_9/2 term (A_8.A_9 = 1)",
      kk7.form(u[0], u[1]) == 0 and kk7.dot16(kk7.A8, kk7.A9) == 1)

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
