# WP-KK4 — all Narain points with a given positive-plane lattice, and the range of the dual-scale quantity (2026-11-29)

Status: under D36′, recorded in D40′ (`T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`). **A record, not a gate; never scored.**
Tier B. Checker `checkers/check_KK4_narain_points_of_a_lattice.py`, certificate
`data/certificates/KK4_NARAIN_POINTS_OF_A_LATTICE.json`, controls `checkers/test_KK4_narain_points_of_a_lattice_controls.py`
(15, all behave as required). It answers item 2 of WP-KK3's "next" list (a frame-independent version) and measures the frame
dependence that WP-KK3 only named. Not part of the Zenodo record 10.5281/zenodo.24651646, which predates it.

## 1. The observation that joins WP-KK2 and WP-KK3 (Tier B, computed)

A point (τ, ρ) of the Narain moduli space of T² without Wilson lines is the positive 2-plane spanned by the real and imaginary
parts of (1, ρ, τ, τρ) in U⊕U. Inside Λ²ℤ⁴ with the wedge pairing, U⊕U is ⟨e₁₃, e₁₄, e₂₃, e₂₄⟩ and that vector is the period of
dz₁∧dz₂ on E_τ×E_ρ. So the lattice of integral points of the positive plane is T(E_τ×E_ρ), and

    { Narain points with positive-plane lattice T } = { products E_τ×E_ρ with T(E_τ×E_ρ) = T }.

The right-hand side is what WP-KK2 enumerates (complete in its window by Laface's Prop. 4.3). The dictionary point of
Braun–Kimura–Watari, (τ_X, c·τ_X), is one element of the set: the Shioda–Mitani standard product. The other elements are the
other frames in which the same lattice T_X is the positive-plane lattice of the torus.

On a product of curves given by reduced forms [A_j, B_j, C_j], with conductors f_j, the quantity of WP-KK3 is

    tr H = d(τ)·d(ρ) = 4 (A₁ + C₁)(A₂ + C₂) / (f₁ f₂ |d_K|).

## 2. Cross-checks built in

- The closed form is compared with WP-KK3's generalized-metric matrices on every product.
- On each of the 34 classes, WP-KK3's value at the BKW point is required to be the value of one of the products found here. It
  is, on all 34: two unrelated routes (BKW's formula for (τ_H, ρ_H); the search over curve pairs) give the same number.
- tr H ≥ 4 on every product (the Tier A inequality, cited).

## 3. Result (from the certificate)

- **Frame dependence, measured.** 19 of the 34 classes have several Narain points. On exactly those 19 the BKW frame does not
  give the minimum; on every class of the census **the BKW frame gives the maximum**. Examples: T = (3,0,3): 14/3 against 20/3;
  T = (6,0,6): five points, 13/3 against 37/3; T = (8,8,8): four points, 14/3 against 49/3.
- **The intrinsic minimum** D*(T) := min of tr H over all Narain points with positive-plane lattice T depends on T alone.
  Smallest values: (1,0,1): 4; (1,0,6): 25/6; (1,1,4): 64/15; (6,0,6): 13/3; (1,1,6) and (2,−1,3): 100/23; (1,0,2) and (2,0,4): 9/2.
- **Equality.** D*(T) = 4 on exactly one class, T = ⟨2⟩⊕⟨2⟩ = (1,0,1), whose only point is E_i×E_i. This no longer depends on
  the frame: tr H = 4 forces τ = ρ = i, and T(E_i×E_i) = (1,0,1).
- **The two C6-selected forms each have a single Narain point**, so for them WP-KK3's numbers (4 and 16/3) are already
  intrinsic. They are recorded side by side and not compared (ledger items 8, 9, 13).

Statement, at its tier: *among the positive-plane lattices of rational Narain points of T² without Wilson lines, the dual-scale
bound tr H ≥ 4 is attained only by ⟨2⟩⊕⟨2⟩; for a general T the value depends on the frame, by a factor that reaches more than
3 in the census, and the standard-product frame is the least favourable one there.* The first clause is exact and general (it
follows from tr H = d(τ)d(ρ)); the second is a finding on the 34 classes of the census, not a theorem.

## 4. The orientifold frame: recorded, not normalized

For the Kummer classes T = 2R the certificate also lists tr H over the products of R, i.e. at the curve pairs {C, C′} of
WP-KK2. In Sen's orientifold frame the type IIB axio-dilaton — τ_{C′} in Aspinwall–Kallosh's reading — maps to the heterotic
Kähler modulus (hep-th/9605150 p.15, re-read). That τ_C is the heterotic complex structure, and the α′ normalization with the
SO(8)⁴ Wilson lines, were **not** read from a source. The record is labelled UNNORMALIZED in the certificate and enters no
verdict. Reading the normalization is the next step before anything is said in that frame.

## 5. What this does not do

- It does not treat Narain points with Wilson lines, where the positive-plane lattice of the torus is only part of T.
- It does not say which frame is the physical one for a given K3 surface.
- It selects nothing: D*(T) is the minimum of a function over a finite set.
- It says nothing about flux vacua, stabilization or observables. F5b is not lifted.

## 6. Next mathematical items

1. **Is the standard product always the maximum?** It is on the census. With tr H = 4(A₁+C₁)(A₂+C₂)/(f₁f₂|d_K|) and Laface's
   description of all products (twisting by classes R, R⁻¹), this is a statement about sums a + c of reduced forms in a class
   group: a candidate proposition, and a candidate Lean statement.
2. **A closed form for D*(T)** in terms of the class-group data of T.
3. The orientifold-frame normalization (§4).

*Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: the certificate and its 15 controls | Reviewed-by: N*
