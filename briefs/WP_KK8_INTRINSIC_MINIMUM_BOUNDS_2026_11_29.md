# WP-KK8 — bounds on the intrinsic minimum D*(T) (2026-11-29)

Status: under D36′, recorded in D42′ (`T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`). **A record, not a gate; never scored.**
It takes up item 2 of WP-KK5 (D*(T) for primitive T) and sharpens WP-KK5's S3. Checker
`checkers/check_KK8_intrinsic_minimum_bounds.py`, certificate `data/certificates/KK8_INTRINSIC_MINIMUM_BOUNDS.json`, controls
`checkers/test_KK8_intrinsic_minimum_bounds_controls.py` (13, all behave as required).

**Tier.** Theorems A–D below have written proofs, produced by one agent, refereed by the orchestrator (A and B line by line;
C and D are short), and tested by an independent implementation on all 350 lattices with det T ≤ 200. They are not
kernel-checked: Tier B with proofs. They rest, like WP-KK6, on the Tier L description of the Narain points of T. The statements
of §5 are data.

Setting (WP-KK4): D*(T) is the minimum of tr H = d(τ₁)d(τ₂) over the products E₁×E₂ of CM curves with T(E₁×E₂) = T. For a curve
with reduced form (A, B, C) of determinant D put S = A + C and e = S² − D = (C − A)² + B², so that d² = 4 + 4e/D; e = 0 only for
(1, 0, 1).

## 1. Theorem A — the sharp lower bound

**For every T ≠ (1,0,1): D*(T) ≥ 4 + 4/det T, with equality if and only if T = (1, 0, k(k+1)) or T = (1, 1, k²), k ≥ 1.**

*Proof.* On a point, (tr H)² = 16(1 + e₁/D₁)(1 + e₂/D₂) with D_i = f_i²|d_K| ≤ lcm(f₁,f₂)²|d_K| = det T.
If e₁, e₂ ≥ 1, each factor is ≥ 1 + 1/det T, so tr H ≥ 4 + 4/det T, with equality only if e₁ = e₂ = 1 and D₁ = D₂ = det T.
If e₁ = 0, the first curve is (1,0,1), K = ℚ(i), f₁ = 1 and det T = 4f₂² = D₂ with f₂ ≥ 2. For the second curve (A, B, C), B is
even; if B = 0 then AC = f₂² with A, C coprime squares, so |C − A| ≥ 2; hence e₂ ≥ 4 and (tr H)² ≥ 16 + 64/D₂ > (4 + 4/D₂)².
*Equality.* A form with e = 1 is (k, 0, k+1) (D = 4k(k+1)) or (k, 1, k) (D = 4k² − 1); each is the only such class of its
determinant and has order ≤ 2. So both curves are that class a, m = 1, and T = a² is principal: T = (1, 0, k(k+1)) or
(1, 1, k²). Conversely the point (a, a) exists for these T. ∎

This replaces WP-KK5's "4 < D* ≤ 4 + 1/(k(k+1)) for k ≤ 40": the family value is exactly D*, for every k, and 4/det T is the
smallest excess any lattice can have.

## 2. Theorem B — a bound independent of the determinant

Let ε(N) = min{p² + q² + r² + s² : ps − qr = N, gcd(p, q, r, s) = 1} − 2N ≥ 0. **If T represents N primitively, every Narain point
of T has tr H ≥ 4 + ε(N)/N.** ε(N) = 0 iff N is a sum of two coprime squares; ε = 1 for N = 3, 4, 6, 7, 9, 11, 12; ε(8) = 2,
ε(19) = 4, ε(23) = 5.

*Proof.* T is the degree form on Λ = Hom(Ē₁, E₂). A primitive λ ∈ Λ of degree N gives a sublattice L′ = λ·L̄₁ ⊂ L₂ of index N
with cyclic quotient, homothetic to the conjugate of L₁, so d(L′) = d(τ₁). Let G be the determinant-one Gram matrix of a
reduced basis of L₂ and M the integer matrix (primitive, det ±N) expressing a reduced basis of L′. Then d(τ₂) = tr G and
d(τ₁) = tr(GP) with P = MᵀM/N of determinant one, and tr H = tr(G)·tr(GP).
*Lemma.* For symmetric positive definite G, P of determinant one, tr(G)tr(GP) ≥ 2 + tr P. (Diagonalize P = diag(λ, 1/λ); with
G = ((x, y), (y, z)), xz ≥ 1: (x + z)(λx + z/λ) = λx² + z²/λ + (λ + 1/λ)xz ≥ (2 + λ + 1/λ)xz.)
So tr H ≥ 2 + ‖M‖²/N ≥ 4 + ε(N)/N. ∎

Reading: a point of T is a pair of curves joined by a cyclic isogeny of each degree N that T represents; both can sit at i only
if such an isogeny is a rotation-dilation, i.e. N = p² + q². The bound is attained with ε > 0 on 7 lattices of the window.

## 3. Theorem C — primitive lattices

For T primitive of determinant D, **D*(T) ≥ 4·S_min(D)²/D**, where S_min(D) is the least S among primitive forms of determinant
D; equality iff [T] is a product of two classes attaining S_min, and always for the principal form. (For m = 1 both curves have
determinant D; for the principal form the points are the pairs (a, a⁻¹).)

Closed forms that follow, for all k in the stated range (checked in the window, and by the proving agent for k ≤ 400):

| T | D*(T) | range |
|---|---|---|
| (1, 0, k(k+1)) | 4 + 1/(k(k+1)) | k ≥ 1 |
| (1, 1, k²) | 4 + 4/(4k² − 1) | k ≥ 1 |
| (1, 0, k² − 1) | 4 + 4/(k² − 1) | k ≥ 2 |
| (1, 1, k(k+1)) | 4 + 8/(4k(k+1) − 1) | k ≥ 1 |
| (1, 1, k² − 1) | 4 + 20/(4k² − 5) | k ≥ 2 |

## 4. Theorem D — class number one, and D* does not tend to 4

If Q₀ has class number one (determinant D₀), the class condition is empty and
**D*(m·Q₀) = min over coprime g₁g₂ = m of 4·S_min(g₁²D₀)·S_min(g₂²D₀)/(m·D₀).**
For p prime the only split is (1, p). With Q₀ = (1, 1, 41) (D₀ = 163, S = 42) and S_min ≥ √D:
D*(p·(1,1,41)) = 168·S_min(163p²)/(163p) > 168/√163 ≈ 13.158. So infinitely many lattices have D* > 13.15: **D* does not tend to
4 as det T grows.** The formula is wrong when the class number is not one (control D1).

## 5. Data (not theorems)

- The largest D* in the window is 7056/163 ≈ 43.29 at (1, 1, 41), a lattice with a single Narain point. The proving agent
  reports the same maximum over all 83 097 lattices with det ≤ 9000, with decreasing window maxima, and conjectures that it is
  the supremum. Whether D* is bounded above is open.
- The agent tested natural descriptions of the minimizer on 67 930 primitive lattices and found each of them false in a sizeable
  fraction of cases ("contains the class nearest to i": false in 34 %; "the most balanced conductor split": true and false about
  equally often). No structural rule for the minimizer is claimed beyond Theorems A–D.

## 6. What this changes in earlier briefs

- WP-KK5 S3: the family (1, 0, k(k+1)) attains D* exactly, for all k, and realises the minimal possible excess 4/det T.
- WP-KK3/KK4: "(1,0,1) is the only lattice at the bound" stands; "D* → 4 along a family" stands; neither "D* is close to 4 for
  large lattices" nor "D* grows" is true in general.

## 7. What this does not do

No closed formula for a general T; no bound from above; nothing about Wilson lines; no selection, no physics, no observable.
F5b is not lifted.

*Generated-by: Claude (Fable 5.2) with one proving agent, Stream 2, 2026-11-29 | Verified-by: orchestrator referee;
`check_KK8_intrinsic_minimum_bounds.py` and its controls (independent implementation) | Reviewed-by: N*
