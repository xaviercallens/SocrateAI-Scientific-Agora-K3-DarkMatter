# WP-KK5 — the range of tr H over the Narain points of a lattice, for all lattices up to det 300 (2026-11-29)

Status: under D36′, recorded in D41′ (`T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`). **A record, not a gate; never scored.**
Tier B. Checker `checkers/check_KK5_dual_scale_range_scan.py`, certificate `data/certificates/KK5_DUAL_SCALE_RANGE_SCAN.json`,
controls `checkers/test_KK5_dual_scale_range_scan_controls.py` (12, all behave as required). It takes up items 1 and 2 of
WP-KK4's "next" list, and it **corrects a possible over-reading of WP-KK3 and WP-KK4** (§3). Not part of the Zenodo record
10.5281/zenodo.24651646.

Setting, from WP-KK4: the Narain points of T² (no Wilson lines) with positive-plane lattice T are the products E₁×E₂ of CM
curves with T(E₁×E₂) = T, and on such a point tr H = d(τ₁)d(τ₂).

## 1. S1 — a common denominator (exact)

For a fixed T = m·Q₀, every product has conductors with f₁f₂ = m·f₀² (Shioda–Mitani Prop. 4.5, as quoted by Laface). Hence

    tr H = 4·S₁S₂ / (f₁f₂|d_K|),    S = A + C of the curve's reduced form,

has the same denominator at all Narain points of T, and tr H is proportional to S₁S₂. Asserted on all 619 lattices of the window.

## 2. S2 — the standard product gives the maximum: PASS(300), not a theorem

On each of the 619 lattices with det T ≤ 300 (575 of them with several points), the Shioda–Mitani standard product — the point
of the Braun–Kimura–Watari dictionary — gives the **largest** tr H. No counterexample in the window. The ratio max/min grows
with the determinant; the largest in the window is 5329/289 ≈ 18.4, at (1,0,72) and (1,1,72).

This is a finding in a finite window. A heuristic reason, which is not a proof: S ≈ |D|/(4A) when the leading coefficient A is
small, and the reduced leading coefficient of a product class is at most the product of the leading coefficients, so
S(a)S(b) ≲ S(ab)·S(principal). The regime A ≈ √|D| is where a proof would have to work.

## 3. S3 — the bound is attained once, and there is no gap above it (exact)

For k ≥ 1 let τ_k = i√((k+1)/k), the curve of the form [k, 0, k+1]. Then

    d(τ_k)² = (2k+1)² / (k(k+1)) = 4 + 1/(k(k+1)),

and T(E_{τ_k}×E_{τ_k}) = (1, 0, k(k+1)) (the class [k, 0, k+1] is of order 2). The identity is exact; the lattice identification is
computed for k ≤ 40. In the window the family value is the intrinsic minimum of its lattice (k ≤ 8). Therefore

    4 < D*((1, 0, k(k+1))) ≤ 4 + 1/(k(k+1))    for every k ≥ 1 checked,

and the smallest intrinsic minima in the window are 4 at (1,0,1), then 289/72, 1024/255, 225/56, 784/195, 169/42, …

**Reading, and the correction it carries.** WP-KK3 and WP-KK4 say that the bound tr H ≥ 4 is attained only for
T = ⟨2⟩⊕⟨2⟩, and that inside the flux census the next value is 9/2. Both statements stand. But **⟨2⟩⊕⟨2⟩ is not isolated**: other
lattices come arbitrarily close to 4. This is what continuity demands — rational Narain points are dense and tr H is continuous —
and the family makes it explicit. "The next value is 9/2" is a statement about the 34 classes of the tadpole-bounded census, not
about lattices in general. The report deposited on Zenodo says "on the classes of the census" at that place; a reader should not
take it as a gap. Any later version of the report should say so in words.

## 4. What this does not do

- S2 is not proved. It is PASS(300).
- No closed formula for D*(T) is given; only the bounds above for one family.
- Narain points with Wilson lines are not treated.
- Nothing here is a selection, a stabilization or an observable; the two C6-selected candidates are not compared. F5b is not lifted.

## 5. Next mathematical items

1. Prove or refute S2. In the language of forms: for classes a, b of the orders of conductors f₁, f₂ with product class c,
   S(a)·S(b) ≤ S(c₀)·S(principal of conductor m·f₀). A clean target for Stream 1 once stated for a fixed discriminant.
2. D*(T) for primitive T: the minimum of S(a)S(b) over a·b = [T] in one class group.
3. The orientifold-frame normalization (WP-KK4 §4).

*Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: the certificate and its 12 controls (one control was first
mis-specified and was rewritten; noted in the controls file) | Reviewed-by: N*
