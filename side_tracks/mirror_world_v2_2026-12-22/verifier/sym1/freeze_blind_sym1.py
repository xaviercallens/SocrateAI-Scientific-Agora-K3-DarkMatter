"""
Blind exact enumeration & freeze of ALL dim <= 5 operators containing >= 1 eta' (or eta'^dag)
from Table I and Eqs. (1)-(2) of Mohapatra & Okada (arXiv:2502.14981).
Executed strictly BEFORE opening Miroir_SYM1_2026-12-22_(1).zip.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
import json, hashlib, datetime, pathlib

BASE_FIELDS = [
    # Visible fermions: (name, lor, dim, s3v, s2v, Yv, s3m, s2m, Ym, Bv, Bm, L, Lp)
    ("Q_L",  "L", Fraction(3,2), +1, 1, Fraction(1,3),   0, 0, Fraction(0),  Fraction(1,3), Fraction(0),  0, 0),
    ("u_R",  "R", Fraction(3,2), +1, 0, Fraction(4,3),   0, 0, Fraction(0),  Fraction(1,3), Fraction(0),  0, 0),
    ("d_R",  "R", Fraction(3,2), +1, 0, Fraction(-2,3),  0, 0, Fraction(0),  Fraction(1,3), Fraction(0),  0, 0),
    ("l_L",  "L", Fraction(3,2),  0, 1, Fraction(-1),    0, 0, Fraction(0),  Fraction(0),   Fraction(0), +1, 0),
    ("e_R",  "R", Fraction(3,2),  0, 0, Fraction(-2),    0, 0, Fraction(0),  Fraction(0),   Fraction(0), +1, 0),
    ("N_R",  "R", Fraction(3,2),  0, 0, Fraction(0),     0, 0, Fraction(0),  Fraction(0),   Fraction(0), +1, 0),
    ("S_R",  "R", Fraction(3,2),  0, 0, Fraction(0),     0, 0, Fraction(0),  Fraction(0),   Fraction(0), +1, 0),
    # Mirror fermions (chirality flipped!)
    ("Q'_R", "R", Fraction(3,2),  0, 0, Fraction(0),    +1, 1, Fraction(1,3),  Fraction(0), Fraction(1,3),  0, 0),
    ("u'_L", "L", Fraction(3,2),  0, 0, Fraction(0),    +1, 0, Fraction(4,3),  Fraction(0), Fraction(1,3),  0, 0),
    ("d'_L", "L", Fraction(3,2),  0, 0, Fraction(0),    +1, 0, Fraction(-2,3), Fraction(0), Fraction(1,3),  0, 0),
    ("l'_R", "R", Fraction(3,2),  0, 0, Fraction(0),     0, 1, Fraction(-1),   Fraction(0), Fraction(0),    0, +1),
    ("e'_L", "L", Fraction(3,2),  0, 0, Fraction(0),     0, 0, Fraction(-2),   Fraction(0), Fraction(0),    0, +1),
    ("N'_L", "L", Fraction(3,2),  0, 0, Fraction(0),     0, 0, Fraction(0),    Fraction(0), Fraction(0),    0, +1),
    ("S'_L", "L", Fraction(3,2),  0, 0, Fraction(0),     0, 0, Fraction(0),    Fraction(0), Fraction(0),    0, +1),
    # Scalars (Phi has L+L' = -2 per Eq. (2): Phi(N_R N_R + N'_L N'_L))
    ("H",    "S", Fraction(1),    0, 1, Fraction(+1),    0, 0, Fraction(0),  Fraction(0), Fraction(0),  0, 0),
    ("eta",  "S", Fraction(1),    0, 0, Fraction(+2),    0, 0, Fraction(0),  Fraction(0), Fraction(0),  0, 0),
    ("H'",   "S", Fraction(1),    0, 0, Fraction(0),     0, 1, Fraction(+1), Fraction(0), Fraction(0),  0, 0),
    ("eta'", "S", Fraction(1),    0, 0, Fraction(0),     0, 0, Fraction(+2), Fraction(0), Fraction(0),  0, 0),
    ("Phi",  "S", Fraction(1),    0, 0, Fraction(0),     0, 0, Fraction(0),  Fraction(0), Fraction(0), -2, 0), # L_tot = L+L' = -2
]

def conj_name(name, lor):
    return name + "^dag" if lor == "S" else "bar(" + name + ")"

FIELDS = []
for name, lor, dim, s3v, s2v, yv, s3m, s2m, ym, bv, bm, lv, lm in BASE_FIELDS:
    ltot = lv + lm
    FIELDS.append({
        "name": name, "lor": lor, "dim": dim,
        "s3v": s3v, "s2v": s2v, "yv": yv,
        "s3m": s3m, "s2m": s2m, "ym": ym,
        "bv": bv, "bm": bm, "ltot": ltot,
        "conj_of": conj_name(name, lor),
        "etap_net": 1 if name == "eta'" else 0,
        "has_etap": name == "eta'",
    })
    clor = "S" if lor == "S" else ("R" if lor == "L" else "L")
    cname = conj_name(name, lor)
    FIELDS.append({
        "name": cname, "lor": clor, "dim": dim,
        "s3v": -s3v, "s2v": s2v, "yv": -yv,
        "s3m": -s3m, "s2m": s2m, "ym": -ym,
        "bv": -bv, "bm": -bm, "ltot": -ltot,
        "conj_of": name,
        "etap_net": -1 if name == "eta'" else 0,
        "has_etap": name == "eta'",
    })

F_BY_NAME = {f["name"]: f for f in FIELDS}
FERMS = [f for f in FIELDS if f["lor"] in ("L", "R")]
SCALS = [f for f in FIELDS if f["lor"] == "S"]

def can_make_su3_singlet(s3_list):
    nz = [x for x in s3_list if x != 0]
    return len(nz) == 0 or (len(nz) == 2 and sum(nz) == 0)

def su2_bosonic_singlet_possible(names, doublet_name):
    # Exact Bose symmetry for a single SU(2) doublet field X and its conjugate X^dag (no derivatives):
    # Sym^{n+}(2) x Sym^{n-}(2) = (n+ + 1) x (n- + 1) contains singlet 1 iff n+ == n-!
    n_pos = sum(1 for n in names if n == doublet_name)
    n_neg = sum(1 for n in names if n == doublet_name + "^dag")
    return n_pos == n_neg

def is_gauge_invariant(fs):
    if sum(f["ym"] for f in fs) != 0 or sum(f["yv"] for f in fs) != 0: return False
    if not can_make_su3_singlet([f["s3m"] for f in fs]): return False
    if not can_make_su3_singlet([f["s3v"] for f in fs]): return False
    if sum(f["s2m"] for f in fs) % 2 != 0: return False
    if sum(f["s2v"] for f in fs) % 2 != 0: return False
    return True

def canonical_key(names):
    t1 = tuple(sorted(names))
    t2 = tuple(sorted(F_BY_NAME[n]["conj_of"] for n in names))
    return min(t1, t2)

def orient_names(names):
    en = sum(F_BY_NAME[x]["etap_net"] for x in names)
    if en < 0:
        return [F_BY_NAME[x]["conj_of"] for x in names]
    if en == 0:
        lt = sum(F_BY_NAME[x]["ltot"] for x in names)
        if lt < 0:
            return [F_BY_NAME[x]["conj_of"] for x in names]
    return list(names)

out = {
    "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "source": "arXiv:2502.14981 Table I & Eqs. (1)-(2), strictly blind before opening Miroir_SYM1_2026-12-22_(1).zip",
    "convention_L_plus_Lp": "l_L, e_R, N_R, S_R, l'_R, e'_L, N'_L, S'_L have L+L'=+1; Phi has L+L'=-2; H, H', Q, u, d, Q', u', d', eta, eta' have L+L'=0 (add etap_net * q_eta' if assigning nonzero L+L' to eta').",
    "dim4_fermion": [],
    "dim5_fermion_scalar": [],
    "dim5_fermion_deriv_eom_reducible": [],
    "dim_le5_scalar_nonderiv": [],
    "dim_le5_boson_deriv": [],
}

seen = set()
# 1. Pure scalar nonderivative dim 2..5
for n in range(1, 6):
    for comb in combinations_with_replacement(SCALS, n):
        if not any(f["has_etap"] for f in comb): continue
        if not is_gauge_invariant(comb): continue
        names = [f["name"] for f in comb]
        if not (su2_bosonic_singlet_possible(names, "H") and su2_bosonic_singlet_possible(names, "H'")):
            continue
        ck = canonical_key(names)
        if ck in seen: continue
        seen.add(ck)
        dn = orient_names(names)
        out["dim_le5_scalar_nonderiv"].append({
            "op": " * ".join(dn), "dim": n,
            "L_plus_Lp": sum(F_BY_NAME[x]["ltot"] for x in dn),
            "etap_net": sum(F_BY_NAME[x]["etap_net"] for x in dn),
            "self_conj": tuple(sorted(dn)) == tuple(sorted(F_BY_NAME[x]["conj_of"] for x in dn)),
        })

# 2. Dim-4 fermion-scalar (2F + eta')
seen.clear()
for f1, f2 in combinations_with_replacement(FERMS, 2):
    if f1["lor"] != f2["lor"]: continue
    for s1 in SCALS:
        if not s1["has_etap"]: continue
        fs = (f1, f2, s1)
        if not is_gauge_invariant(fs): continue
        names = [f1["name"], f2["name"], s1["name"]]
        ck = canonical_key(names)
        if ck in seen: continue
        seen.add(ck)
        dn = orient_names(names)
        note = "flavor-antisym (i != j)" if (f1["name"] == f2["name"] and f1["s2m"] == 1) else ""
        out["dim4_fermion"].append({
            "op": " ".join(dn), "dim": 4,
            "L_plus_Lp": sum(F_BY_NAME[x]["ltot"] for x in dn),
            "etap_net": sum(F_BY_NAME[x]["etap_net"] for x in dn),
            "e_prime_decay_leak": True,
            "note": note,
        })

# 3. Dim-5 fermion + 2 scalars (2F + 2S, >=1 eta'/eta'^dag)
seen.clear()
for f1, f2 in combinations_with_replacement(FERMS, 2):
    if f1["lor"] != f2["lor"]: continue
    for s1, s2 in combinations_with_replacement(SCALS, 2):
        if not (s1["has_etap"] or s2["has_etap"]): continue
        fs = (f1, f2, s1, s2)
        if not is_gauge_invariant(fs): continue
        # If neither fermion is an SU(2) doublet in a sector, scalar doublets must contract to singlet -> n+ == n-
        snames = [s1["name"], s2["name"]]
        if (f1["s2v"] + f2["s2v"] == 0) and not su2_bosonic_singlet_possible(snames, "H"): continue
        if (f1["s2m"] + f2["s2m"] == 0) and not su2_bosonic_singlet_possible(snames, "H'"): continue
        names = [f1["name"], f2["name"], s1["name"], s2["name"]]
        ck = canonical_key(names)
        if ck in seen: continue
        seen.add(ck)
        dn = orient_names(names)
        note = ""
        if f1["name"] == f2["name"]:
            note = "flavor-antisym (i != j)" if (f1["s2m"] == 1 or f1["s2v"] == 1) else "flavor-sym (i, j)"
        out["dim5_fermion_scalar"].append({
            "op": " ".join(dn), "dim": 5,
            "L_plus_Lp": sum(F_BY_NAME[x]["ltot"] for x in dn),
            "etap_net": sum(F_BY_NAME[x]["etap_net"] for x in dn),
            "note": note,
        })

# 4. Dim-5 fermion vector current * D_mu eta' (EOM-reducible)
seen.clear()
for f1, f2 in combinations_with_replacement(FERMS, 2):
    if f1["lor"] == f2["lor"]: continue
    for s1 in SCALS:
        if not s1["has_etap"]: continue
        fs = (f1, f2, s1)
        if not is_gauge_invariant(fs): continue
        names = [f1["name"], f2["name"], s1["name"]]
        ck = canonical_key(names)
        if ck in seen: continue
        seen.add(ck)
        dn = orient_names(names)
        out["dim5_fermion_deriv_eom_reducible"].append({
            "op": f"({dn[0]} sigma^mu {dn[1]}) D_mu {dn[2]}", "dim": 5,
            "L_plus_Lp": sum(F_BY_NAME[x]["ltot"] for x in dn),
            "etap_net": sum(F_BY_NAME[x]["etap_net"] for x in dn),
            "note": "EOM-reducible via IBP",
        })

# 5. Bosonic derivative operators dim <= 5
out["dim_le5_boson_deriv"] = [
    {"op": "(D_mu eta')^dag (D^mu eta')", "dim": 4, "L_plus_Lp": 0, "etap_net": 0, "note": "kinetic term"},
    {"op": "Phi (D_mu eta')^dag (D^mu eta')", "dim": 5, "L_plus_Lp": -2, "etap_net": 0, "note": "+h.c.; IBP/EOM-reducible"},
    {"op": "(eps^{ab} H'^dag_a D_mu H'^dag_b) (D^mu eta')", "dim": 5, "L_plus_Lp": 0, "etap_net": +1, "note": "+h.c.; non-zero off-shell, EOM-reducible to dim-5 fermion H'^dag eta' ops"},
]

# Sort nicely
out["dim4_fermion"].sort(key=lambda x: (x["L_plus_Lp"], x["op"]))
out["dim5_fermion_scalar"].sort(key=lambda x: (x["etap_net"], x["L_plus_Lp"], x["op"]))
out["dim5_fermion_deriv_eom_reducible"].sort(key=lambda x: (x["L_plus_Lp"], x["op"]))
out["dim_le5_scalar_nonderiv"].sort(key=lambda x: (x["dim"], x["L_plus_Lp"], x["op"]))

base = pathlib.Path("/home/antigravity/miroir_v2_sym1/aveugle")
jpath = base / "BLIND_SYM1_OPS.json"
jpath.write_text(json.dumps(out, indent=2) + "\n")

# Write human-readable MD freeze
md = [
    f"# BLIND FREEZE SYM1 — Opérateurs de dimension <= 5 avec au moins un eta'",
    f"- Horodatage UTC : `{out['timestamp_utc']}`",
    f"- Source : `arXiv:2502.14981`, Table I et éq. (1)–(2). Archive `Miroir_SYM1_2026-12-22_(1).zip` NON ouverte.",
    f"- Convention `L + L'` : +1 pour tous les leptons/neutrinos singlets (`l_L, e_R, N_R, S_R, l'_R, e'_L, N'_L, S'_L`), -2 pour `Phi`, 0 pour `H, H', Q, u, d, Q', u', d', eta, eta'` (ajouter `etap_net * q_eta'` si on attribue une charge `q_eta'` à `eta'`). Tous ont `B = B' = 0`.",
    "",
    f"## 1. Dimension 4 — Fermions + eta' ({len(out['dim4_fermion'])} opérateurs + h.c.)",
]
for x in out["dim4_fermion"]:
    md.append(f"- `{x['op']}` | `L+L' = {x['L_plus_Lp']:+d}` (`+{x['etap_net']} q_eta'`) {x['note']}")
md += ["", f"## 2. Dimension 5 — 2 Fermions + 2 Scalaires ({len(out['dim5_fermion_scalar'])} opérateurs + h.c.)"]
for x in out["dim5_fermion_scalar"]:
    md.append(f"- `{x['op']}` | `L+L' = {x['L_plus_Lp']:+d}` (`{x['etap_net']:+d} q_eta'`) {x['note']}")
md += ["", f"## 3. Dimension 5 — Courants fermioniques * D_mu eta' (EOM-réductibles, {len(out['dim5_fermion_deriv_eom_reducible'])} opérateurs + h.c.)"]
for x in out["dim5_fermion_deriv_eom_reducible"]:
    md.append(f"- `{x['op']}` | `L+L' = {x['L_plus_Lp']:+d}` (`{x['etap_net']:+d} q_eta'`)")
md += ["", f"## 4. Scalaires purs dim <= 5 ({len(out['dim_le5_scalar_nonderiv'])} opérateurs)"]
for x in out["dim_le5_scalar_nonderiv"]:
    md.append(f"- `[d={x['dim']}]` `{x['op']}` | `L+L' = {x['L_plus_Lp']:+d}` (`{x['etap_net']:+d} q_eta'`) {'(auto-conj)' if x['self_conj'] else '(+ h.c.)'}")
md += ["", f"## 5. Bosons dérivatifs dim <= 5 ({len(out['dim_le5_boson_deriv'])} opérateurs)"]
for x in out["dim_le5_boson_deriv"]:
    md.append(f"- `[d={x['dim']}]` `{x['op']}` | `L+L' = {x['L_plus_Lp']:+d}` (`{x['etap_net']:+d} q_eta'`) — {x['note']}")

mpath = base / "BLIND_SYM1_OPS.md"
mpath.write_text("\n".join(md) + "\n")

sha_lines = [
    f"# Frozen BEFORE opening Miroir_SYM1_2026-12-22_(1).zip at {out['timestamp_utc']}",
    f"{hashlib.sha256(jpath.read_bytes()).hexdigest()}  BLIND_SYM1_OPS.json",
    f"{hashlib.sha256(mpath.read_bytes()).hexdigest()}  BLIND_SYM1_OPS.md",
]
(base / "BLIND_SYM1_OPS.sha256").write_text("\n".join(sha_lines) + "\n")
print("\n".join(sha_lines))
print(f"COUNTS: d4_F={len(out['dim4_fermion'])}, d5_FS={len(out['dim5_fermion_scalar'])}, d5_FD={len(out['dim5_fermion_deriv_eom_reducible'])}, scal={len(out['dim_le5_scalar_nonderiv'])}, bderiv={len(out['dim_le5_boson_deriv'])}")
