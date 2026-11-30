# WP-KK3 — the dual-scale quantity at the heterotic Narain point of each attractive K3 surface (2026-11-29)

Status: under D36′, recorded in D38′ (`T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`). **A record, not a gate; never scored.**
Tier B for the arithmetic, Tier L for the dictionary, Tier A (cited) for the inequality; the physical reading of any number here
is Tier C. Checker `checkers/check_KK3_heterotic_narain_dual_scale.py`, certificate
`data/certificates/KK3_HETEROTIC_NARAIN_DUAL_SCALE.json`, controls `checkers/test_KK3_heterotic_narain_dual_scale_controls.py`
(14, all behave as required). Read with `LITERATURE_REVIEW_K3xK3_PRODUCTS_AND_KAEHLER_SIDE_2026_11_29.md`, Part B.

## 1. Why this is a different computation from the one declined on 2026-10-10

`STREAM2_K3xT2_DUAL_SCALE_SCOPING_2026_10_10.md` declined to evaluate tr G + tr G⁻¹ on CM tori for four reasons. Two of them are
removed by a published dictionary and two are kept:

| Reason given on 2026-10-10 | Now |
|---|---|
| "The Kähler modulus has no value, so any number needs one typed in" | Braun–Kimura–Watari eq. (95) supplies it: ρ_H = c·τ_X. Nothing is typed in |
| "tr G is not GL(2,ℤ)-invariant, so a number needs an orbit minimum" | The orbit minimum under SL(2,ℤ)_τ × SL(2,ℤ)_ρ is computed, and checked by brute force |
| "It would put the torus of the elliptic curve in the role of a physical T², which D29′ declines" | **Kept.** The torus here is the heterotic T² of a published duality, not E or E′ of Reading S, and its physical reading stays Tier C |
| "Placing the two families' values side by side is a cross-family ordering" | **Kept.** The two numbers are recorded and not compared |

## 2. Inputs

- **Dictionary (Tier L)**, BKW 1401.5908 pp.33–36, re-read as page images: for X = X_[a b c], T_X = (2a b; b 2c), in the elliptic
  fibration with both E8 unbroken, τ_H ↔ τ_X = (−b + i√Q)/(2c) and ρ_H ↔ c τ_X, Q = 4ac − b²; ρ_H = (B + iJ)/ℓ_s². Stated for
  F-theory on K3×K3 **without** a four-form background.
- **Inequality (Tier A, cited by name, not re-proved)**: LeanMaster `DualScaleStream2.DualScale`: tr G + tr G⁻¹ ≥ 2d, equality
  iff G = 1. Here d = 2, and the B-field enters through the O(2,2) generalized metric H(G, B).

## 3. Computation (exact arithmetic in ℚ(√Q))

With G = (Im ρ / Im τ)·((1, Re τ), (Re τ, |τ|²)) and B = Re ρ·ε, in units where the self-dual point is τ = ρ = i:

    tr H = tr G + tr G⁻¹ − tr(B G⁻¹ B) = d(τ)·d(ρ),   d(z) = (1 + |z|²)/Im z = 2 cosh dist(z, i).

So tr H ≥ 4 with equality iff τ = ρ = i. The value depends on the duality frame; its minimum over both SL(2,ℤ) orbits is taken at
the reduced representatives. In the coefficients of the form, with β = b mod 2:

    (tr H)_min = (a + c)(4 + β² + Q)/Q.

The checker computes tr H from the matrices, compares with d(τ)d(ρ) and with the last formula on every class, and checks the
paper's own eq. (96) (Im ρ_H = √Q/2, |ρ_H|² = ac) and the third identification of eq. (95) as guards on the transcription.

## 4. Result (from the certificate; 34 classes of the KK1 census)

- The inequality holds on every class, as it must.
- **It is saturated on exactly one class: T_X = ⟨2⟩⊕⟨2⟩ = (1,0,1), where τ_H = ρ_H = i.** By the formula this is the only
  attractive K3 surface at all for which this frame gives equality: equality needs τ = ρ = i, that is a = c = 1, b = 0.
- Smallest values: (1,0,1): 4; (1,0,2): 9/2; (2,0,2): 5; (1,1,2): 36/7; then four classes at 16/3, among them A₂ = (1,1,1),
  where τ_H = ρ_H = e^{iπ/3} (the other orbifold point of the modular curve).
- For the two C6-selected forms the certificate records 4 and 16/3. **They are recorded side by side and not compared**
  (ledger items 8, 9, 13): the first is the surface selected in the cooper_s10 family, the second in the cooper_s7 family.

## 5. What this is, and what it is not

It is the first place in the program where the Tier A inequality is evaluated at a point that a published string-duality
dictionary supplies, with no modulus typed in. As a statement: *in the E8×E8 frame of the fluxless F-theory/heterotic duality,
the heterotic torus dual to an attractive K3 surface X is T-duality self-dual with B = 0 if and only if T_X = ⟨2⟩⊕⟨2⟩.*

It is not:

- a statement about the flux vacua: the dictionary is the fluxless one, and with flux the heterotic duals are not of this form
  (Tripathy–Trivedi, abstract; their §7 was not read);
- frame-independent: another elliptic fibration of the same surface gives another (τ, ρ); Sen's orientifold frame (literature
  review B2) is one such, and it was not evaluated here;
- a selection: the K3×K3 flux census contains every class of small discriminant, and the saturating class is one of them;
- a dynamical statement: no potential, no energy, no stabilization. The literature review (B1) found no source in which a torus
  Kähler modulus is fixed at a self-dual value;
- a ranking of cooper_s7 against cooper_s10;
- an observable. F5b is not lifted.

## 6. Next mathematical items

1. **The second frame.** For the Kummer rows, Sen's dictionary (IIB axio-dilaton ↔ heterotic Kähler modulus) with the curve
   pairs of WP-KK2 gives a second Narain point per row. Evaluating the same quantity there measures the frame dependence. The
   α′ normalization with the SO(8)⁴ Wilson lines must be read from the source first.
2. **The frame-independent version.** tr H is one function on the Narain moduli space; the lattice T_X is the invariant datum.
   A statement purely in terms of T_X (for example through the minimal vectors of the Narain lattice) would remove the frame.
3. **A kernel statement for Stream 1:** tr H(G, B) = d(τ)d(ρ) and d(z) ≥ 2 with equality iff z = i — a two-line extension of
   the existing `dualScale_ge` to the B-field.

*Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: the certificate and its 14 controls; BKW pp.35–36 re-read
as page images | Reviewed-by: N*
