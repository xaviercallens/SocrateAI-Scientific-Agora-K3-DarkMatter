#!/usr/bin/env python3
"""
check_s10_newton_polytope.py -- the Newton polytope of the Laurent polynomial
P = (1+x)(1+y)(1+z)(1 + 1/(xyz)) whose constant-term sequence is cooper_s10
(leg B1 of check_s10_dps_bridge.py; model s10_a of check_nodality_explicit_models.py).

STATUS: record, not a gate. Tier B for the polytope facts (exact integer
arithmetic). No physical reading, no Kodaira reading, nothing about the selector.

What is computed (integers only):
  T1  the 15 exponent vectors of P; their convex hull Delta: vertices, facets
      (primitive inner normals), edges, by exhaustive search over triples.
  T2  reflexivity, from the definition: the origin is interior and every facet
      lies at lattice distance 1 from it. The polar Delta^o is the hull of the
      facet normals; it is checked reflexive the same way, and (Delta^o)^o = Delta.
  T3  lattice points of Delta and Delta^o by enumeration; the origin is the only
      interior lattice point of each; interior lattice points of facets and edges.
  T4  the number of coefficients of a Laurent polynomial with Newton polytope
      Delta, minus 4 (torus and scale): the dimension of the linear system the
      pencil 1 - t P = 0 sits in.
  T5  OPTIONAL, second system (SageMath, if installed): reflexivity again, the PALP
      normal form, and the index of Delta in Sage's database of the 4319
      three-dimensional reflexive polytopes (Kreuzer-Skarke list in PALP normal
      form). Absent -> clause `sage_leg_not_run`; T1-T4 do not depend on it.

NOT claimed: the Picard rank or the transcendental lattice of the members of the
pencil (the polytope does not give them: the pencil is one line in the linear
system of T4); that the pencil is M_10-polarized; any statement about a
compactification of {1 - t P = 0} beyond the polytope itself.

Controls: checkers/test_s10_newton_polytope_controls.py.

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_s10_newton_polytope_controls.py | Reviewed-by: N
"""
import argparse
import json
import shutil
import subprocess
import sys
from itertools import combinations, product
from math import gcd
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "data" / "certificates" / "S10_NEWTON_POLYTOPE.json"
AUDIT_DATE = "2026-12-08"


class Refuse(Exception):
    pass


def chk(c, msg):
    if not c:
        raise Refuse(msg)


def exponents_of_P():
    """exponent vectors of (1+x)(1+y)(1+z)(1 + 1/(xyz)), with multiplicity dropped."""
    return sorted({(a - k, b - k, c - k) for a, b, c, k in product((0, 1), repeat=4)})


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v))


def hull(points):
    """facets as {(primitive normal n, c)}: n.p <= c on the hull, equality on the facet.
    Exhaustive over triples; exact."""
    pts = sorted(set(points))
    facets = {}
    for p, q, r in combinations(pts, 3):
        n = cross(sub(q, p), sub(r, p))
        if n == (0, 0, 0):
            continue
        g = gcd(gcd(abs(n[0]), abs(n[1])), abs(n[2]))
        n = tuple(a // g for a in n)
        c = dot(n, p)
        vals = [dot(n, s) - c for s in pts]
        if all(v <= 0 for v in vals):
            pass
        elif all(v >= 0 for v in vals):
            n, c = tuple(-a for a in n), -c
        else:
            continue
        facets.setdefault((n, c), set()).update(s for s in pts if dot(n, s) == c)
    chk(len(facets) >= 4, "hull: the points are not full-dimensional")
    verts = sorted({s for f in facets.values() for s in f
                    if sum(1 for g in facets.values() if s in g) >= 3})
    # a vertex lies on >= 3 facets with normals of rank 3
    verts = [v for v in verts if _rank3([n for (n, c), f in facets.items() if v in f])]
    edges = set()
    for (f1, s1), (f2, s2) in combinations(facets.items(), 2):
        common = [v for v in verts if v in s1 and v in s2]
        if len(common) == 2:
            edges.add(tuple(sorted(common)))
    return {"vertices": verts, "facets": facets, "edges": sorted(edges)}


def _rank3(normals):
    return any(dot(a, cross(b, c)) != 0 for a, b, c in combinations(normals, 3))


def lattice_points(h):
    vs = h["vertices"]
    lo = [min(v[i] for v in vs) for i in range(3)]
    hi = [max(v[i] for v in vs) for i in range(3)]
    return [p for p in product(*(range(lo[i], hi[i] + 1) for i in range(3)))
            if all(dot(n, p) <= c for (n, c) in h["facets"])]


def analyse(points):
    h = hull(points)
    V, E, F = len(h["vertices"]), len(h["edges"]), len(h["facets"])
    chk(V - E + F == 2, f"Euler relation fails: {V} - {E} + {F}")
    origin_interior = all(c > 0 for (n, c) in h["facets"])
    distances = sorted({c for (n, c) in h["facets"]})
    reflexive = origin_interior and distances == [1]
    pts = lattice_points(h)
    interior = [p for p in pts if all(dot(n, p) < c for (n, c) in h["facets"])]
    facet_interior = {}
    for (n, c), fv in h["facets"].items():
        on = [p for p in pts if dot(n, p) == c]
        # relative interior of the facet: on no other facet
        facet_interior[(n, c)] = [p for p in on if sum(1 for (m, d) in h["facets"] if dot(m, p) == d) == 1]
    edge_interior = {}
    for a, b in h["edges"]:
        d = sub(b, a)
        g = gcd(gcd(abs(d[0]), abs(d[1])), abs(d[2]))
        edge_interior[(a, b)] = g - 1
    return {"hull": h, "f_vector": [V, E, F], "origin_interior": origin_interior,
            "facet_distances": distances, "reflexive": reflexive, "lattice_points": pts,
            "interior_points": interior, "facet_interior_points": sum(len(v) for v in facet_interior.values()),
            "edge_interior_points": sum(edge_interior.values()),
            "facet_vertex_counts": sorted(len(v) for v in h["facets"].values())}


SAGE_SCRIPT = r'''
import json, sys
pts = json.loads(sys.argv[1])
P = LatticePolytope(pts)
out = {"reflexive": bool(P.is_reflexive()), "nvertices": int(P.nvertices()), "npoints": int(P.npoints())}
if out["reflexive"]:
    out["polar_nvertices"] = int(P.polar().nvertices()); out["polar_npoints"] = int(P.polar().npoints())
    out["normal_form"] = [[int(c) for c in v] for v in P.normal_form()]
    out["index"] = int(P.index())
    Q = ReflexivePolytope(3, out["index"])
    out["database_entry_same_normal_form"] = bool(Q.normal_form() == P.normal_form())
    out["database_size"] = int(4319)
print("JSON" + json.dumps(out))
'''


def sage_leg(points, tmpdir=None):
    exe = shutil.which("sage")
    if not exe:
        return {"clause": "sage_leg_not_run", "reason": "sage not installed"}
    import tempfile
    with tempfile.TemporaryDirectory(dir=tmpdir) as d:
        script = Path(d) / "polytope_leg.sage"
        script.write_text(SAGE_SCRIPT)
        try:
            r = subprocess.run([exe, str(script), json.dumps([list(p) for p in points])],
                               capture_output=True, text=True, timeout=600, cwd=d)
        except subprocess.TimeoutExpired:
            return {"clause": "sage_leg_not_run", "reason": "timeout"}
    line = [ln for ln in r.stdout.splitlines() if ln.startswith("JSON")]
    if r.returncode != 0 or not line:
        return {"clause": "sage_leg_not_run", "reason": (r.stderr or r.stdout)[-300:]}
    out = json.loads(line[0][4:])
    out["version"] = subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.strip()
    return out


def run(points=None, with_sage=True):
    points = exponents_of_P() if points is None else points
    A = analyse(points)
    chk(A["reflexive"], f"not reflexive: origin interior = {A['origin_interior']}, "
                        f"facet distances = {A['facet_distances']}")
    chk(A["interior_points"] == [(0, 0, 0)], "the origin is not the only interior lattice point")
    normals = sorted(n for (n, c) in A["hull"]["facets"])
    B = analyse(normals)
    chk(B["reflexive"], "the polar is not reflexive")
    back = sorted(n for (n, c) in B["hull"]["facets"])
    chk(back == sorted(A["hull"]["vertices"]), "the polar of the polar is not the polytope")
    out = {"certificate": "S10_NEWTON_POLYTOPE", "checker": "check_s10_newton_polytope.py", "date": AUDIT_DATE,
           "tier": "B", "status": "record, not a gate",
           "laurent_polynomial": "(1+x)(1+y)(1+z)(1 + 1/(xyz))",
           "exponent_vectors": [list(p) for p in points],
           "delta": {"vertices": [list(v) for v in A["hull"]["vertices"]], "f_vector": A["f_vector"],
                     "facet_vertex_counts": A["facet_vertex_counts"],
                     "lattice_points": len(A["lattice_points"]), "interior_lattice_points": len(A["interior_points"]),
                     "lattice_points_interior_to_facets": A["facet_interior_points"],
                     "lattice_points_interior_to_edges": A["edge_interior_points"],
                     "reflexive": True},
           "polar": {"vertices": [list(v) for v in B["hull"]["vertices"]], "f_vector": B["f_vector"],
                     "facet_vertex_counts": B["facet_vertex_counts"],
                     "lattice_points": len(B["lattice_points"]), "interior_lattice_points": len(B["interior_points"]),
                     "lattice_points_interior_to_facets": B["facet_interior_points"],
                     "lattice_points_interior_to_edges": B["edge_interior_points"],
                     "reflexive": True, "polar_of_polar_is_delta": True},
           "linear_system_parameters": {"coefficients": len(A["lattice_points"]),
                                        "minus_torus_and_scale": len(A["lattice_points"]) - 4,
                                        "note": "the pencil 1 - t P = 0 is one line in this linear system"},
           "every_monomial_of_P_is_a_lattice_point_and_conversely":
               sorted(points) == sorted(A["lattice_points"])}
    out["sage_leg"] = sage_leg(points) if with_sage else {"clause": "sage_leg_not_run", "reason": "disabled"}
    s = out["sage_leg"]
    if "clause" not in s:
        chk(s["reflexive"] and s["nvertices"] == A["f_vector"][0] and s["npoints"] == len(A["lattice_points"])
            and s["polar_nvertices"] == B["f_vector"][0] and s["polar_npoints"] == len(B["lattice_points"])
            and s["database_entry_same_normal_form"], "the Sage leg disagrees with the integer leg")
    out["verdict"] = "S10_NEWTON_POLYTOPE_REFLEXIVE"
    out["not_claimed"] = [
        "the Picard rank or the transcendental lattice of the members of the pencil",
        "that the pencil is M_10-polarized",
        "that Sage's index is the numbering of any other table of the Kreuzer-Skarke list",
        "any Kodaira reading; any physical reading; anything about the selector"]
    out["provenance"] = ("Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: "
                         "checkers/test_s10_newton_polytope_controls.py | Reviewed-by: N")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    ap.add_argument("--no-sage", action="store_true")
    a = ap.parse_args()
    try:
        out = run(with_sage=not a.no_sage)
    except Refuse as e:
        print(f"REFUSED: {e}")
        return 1
    print(out["verdict"])
    for k in ("delta", "polar", "linear_system_parameters", "sage_leg"):
        print(f"  {k}: {json.dumps(out[k])[:500]}")
    if a.emit:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
        print(f"wrote {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
