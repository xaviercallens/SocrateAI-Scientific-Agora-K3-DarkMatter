# WP-KK6 — Theorem S2: the standard product is the unique maximizer of tr H over the Narain points of a lattice (2026-11-29)

Status: under D36′, recorded in D42′ (`T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`). **A record, not a gate; never scored.**
It closes item 1 of WP-KK5 ("prove or refute S2"). Checker `checkers/check_KK6_s2_theorem.py`, certificate
`data/certificates/KK6_S2_THEOREM.json`, controls `checkers/test_KK6_s2_theorem_controls.py`.

**Tier.** The inequality below is **proved** — a written proof, refereed line by line, with its finite remainder closed by exact
computation. It is **not kernel-checked**, so it is Tier B with a proof, not Tier A. That the set on which it is proved is the
set of Narain points of T is Tier L (Shioda–Mitani Prop. 4.5 and Laface Prop. 4.3), confirmed by computation in a window.

**How it was obtained** (T0: "continue et crée un workflow et goal en autonomie"). Goal set by the session: settle S2. A workflow
was written (`scripts/workflows/settle-dual-scale-s2.js`); the Workflow tool was refused by the session's permission mode, so the
same plan ran as five ordinary agents. Two prover agents returned the two halves below; the orchestrator refereed both proofs
line by line and re-computed every inequality; an independent checker (period lattices, not Dirichlet composition) closed the
finite remainder and tested every lemma; a third agent hunted counterexamples (§7).

## 1. Statement

Forms (A, B, C) = A x² + B xy + C y², D = 4AC − B² > 0; reduced: |B| ≤ A ≤ C. For a proper class of primitive forms, S = A + C of
its reduced form. P_D is the principal form of determinant D. A CM curve is such a class, of determinant f²|d_K|.

Let T = m·Q₀ with Q₀ primitive of determinant D₀ = f₀²|d_K|, and c = [Q₀]. The **admissible set** A(T) is the set of pairs
(a₁, a₂) of primitive classes of conductors f₀g₁, f₀g₂ with g₁g₂ = m, gcd(g₁, g₂) = 1, and π(a₁)·π(a₂) ∈ {c, c⁻¹} in the class
group of conductor f₀, where π is the natural map L ↦ L·O_{f₀}.

**Theorem S2.** For every (a₁, a₂) ∈ A(T):

    S(a₁)·S(a₂) ≤ S(Q₀)·S(P_{m²D₀}),

with equality if and only if {a₁, a₂} = {c^{±1}, P_{m²D₀}}, the Shioda–Mitani standard product.

**Corollary (given the Tier L description of the points).** Among the Narain points of T² (no Wilson lines) with
positive-plane lattice T, tr H = 4·S₁S₂/(f₁f₂|d_K|) is maximal exactly at the standard product — the point of the
Braun–Kimura–Watari dictionary — where it equals (a + c)(4 + β² + Q)/Q in their convention (WP-KK3).

## 2. Lemmas on reduced forms

Let (A, B, C) be reduced of determinant D, S = A + C, f(t) = t + D/(4t), g(t) = 5t/4 + D/(4t).

**L1.** (a) A is the least non-zero value of the form. (b) 3A² ≤ D. (c) f(A) ≤ S ≤ g(A). (d) S ≥ √D. (e) A = 1 iff the class is
principal. (f) 4·S(P_D) = 4 + D + β, β = 1 iff D is odd.
*Proof.* (b) 4A² ≤ 4AC = D + B² ≤ D + A². (c) S = A + (D + B²)/(4A) and 0 ≤ B² ≤ A². (d) A + C ≥ 2√(AC) = √(D + B²).
(e) if A = 1 then B ∈ {0, 1} is fixed by the parity of D. (f) P_D = (1, 0, D/4) or (1, 1, (D+1)/4). ∎

**L2.** For classes a, b of one determinant, the least value of a·b is at most the product of the least values: A_{ab} ≤ A_a·A_b.
*Proof.* Primitive forms of determinant D are the forms N(ξ)/N(I) on invertible ideals I of the order, and composition is ideal
multiplication. If ξ ∈ I_a, η ∈ I_b realise A_a, A_b, then ξη ∈ I_aI_b is non-zero and N(I_aI_b) = N(I_a)N(I_b), so a·b
represents A_aA_b; conclude by L1(a). ∎

## 3. The primitive case

**Proposition PRIM.** For classes a, b of one determinant D: S(a)·S(b) ≤ S(ab)·S(P), with equality iff a = P or b = P.

*Proof.* If a or b is principal both sides are equal. Otherwise α := A_a ≥ 2 and β := A_b ≥ 2 by L1(e), and α, β ≤ √(D/3) by
L1(b), so D ≥ 12. By L1(c),

    S(a)S(b) ≤ g(α)g(β) = 25αβ/16 + (5D/16)(α/β + β/α) + D²/(16αβ).      (∗)

*Case 1: αβ ≤ √D/2.* f decreases on (0, √D/2] and A_{ab} ≤ αβ (L2), so S(ab) ≥ f(A_{ab}) ≥ f(αβ), and with L1(f)
S(ab)S(P) ≥ f(αβ)(D + 4)/4 = αβD/4 + αβ + D²/(16αβ) + D/(4αβ). Since α, β ≥ 2, α/β + β/α = αβ(1/α² + 1/β²) ≤ αβ/2, so
(∗) ≤ 25αβ/16 + 5Dαβ/32 + D²/(16αβ). The difference is at least αβ(3D/32 − 9/16) + D/(4αβ) > 0.

*Case 2: αβ > √D/2.* By L1(d), (f): S(ab)S(P) ≥ √D(D + 4)/4 = x³/4 + x with x = √D. In (∗): 25αβ/16 ≤ 25x²/48 because
αβ ≤ D/3; D²/(16αβ) < x³/8; and α/β ∈ [2/M, M/2] with M = √(D/3), where t + 1/t is largest at the ends, so
(5D/16)(α/β + β/α) ≤ 5x³/(32√3) + (5√3/8)x. It suffices that

    q(x) = x²(1/8 − 5/(32√3)) − 25x/48 − (5√3/8 − 1) > 0.

With 1.732 < √3 < 1.7321 one gets q(16) > 0, and q increases for x ≥ 7.5. So Case 2 holds for D ≥ 256.

*Finite remainder.* For D < 256 the statement, with strictness for non-principal pairs, is verified by exhaustive exact
enumeration (§6). ∎

**Sharpness.** For D ≡ 15 (mod 16) and a = b = (2, 1, (D+1)/8): a² = (4, 1, (D+1)/16) and the ratio of the two sides is
(D + 17)²/((D + 65)(D + 5)) < 1, tending to 1. The constant S(P) cannot be improved.

## 4. Two lemmas across conductors

**LA.** Let g ≥ 2, a reduced primitive of determinant g²D, ā reduced primitive of determinant D, with A_ā ≤ A_a. Then
S(a)·S(P_D) ≤ S(ā)·S(P_{g²D}), with equality iff A_a = A_ā = 1.

*Proof.* Put X = 4S(P_D) = 4 + D + β, Y = 4S(P_{g²D}) = 4 + g²D + β′ (β′ ≤ β), A = A_a, Ā = A_ā.
*Case A = Ā.* Multiplying the claim by A it reads (4A² + B² + g²D)(4 + β + D) ≤ (4A² + B̄² + D)(4 + β′ + g²D), and
RHS − LHS = D·[g²(4A² + B̄² − 4 − β) − (4A² + B² − 4 − β′)] + (4A² + B̄²)(4 + β′) − (4A² + B²)(4 + β). If A = 1, B̄² = β and
B² = β′, and everything vanishes. If A ≥ 2: the bracket is ≥ 11A² − 12, the last two terms are ≥ −9A², and D ≥ 3A², so
RHS − LHS ≥ A²(33A² − 45) > 0.
*Case A ≥ Ā + 1.* 4S(a) ≤ u(A) := 5A + g²D/A, convex, with A ∈ [Ā + 1, g√(D/3)]; so 4S(a) ≤ max of u at the two ends.
Top end: u = (8/√3)g√D, and 4S(ā) ≥ 4√D, so it suffices that Y/X ≥ 2g/√3; Y/X ≥ (4 + g²D)/(5 + D), increasing in D; this
holds for g = 2, D ≥ 7 and for g ≥ 3, D ≥ 3; for g = 2, D ∈ {3, 4} the only primitive reduced forms of determinant 12 and 16
have A = 1, so the case is empty. Bottom end: with X ≤ 5 + D, Y ≥ 4 + g²D, 4S(ā) ≥ 4Ā + D/Ā one finds
RHS − LHS ≥ g²D²/(Ā(Ā+1)) + g²D(4Ā − 5/(Ā+1)) − 5(Ā+1)D + 4D/Ā − 9Ā − 25, which is > 0 for Ā ≥ 2 (≥ 30Ā² − 9Ā − 25), for
Ā = 1 and D ≥ 7 (≥ 2D² − 34), and by direct evaluation for Ā = 1, D ∈ {3, 4}. ∎

**The hypothesis of LA holds for the conductor map.** If L is an invertible ideal of the order of conductor f₀g and
L′ = L·O_{f₀}, then L ⊂ L′ with index g and N(L′) = N(L), so the form of L is the restriction of the form of L′ to a
sublattice; hence A_{π(a)} ≤ A_a by L1(a).

**LB.** For coprime g₁, g₂ and x = D₀: S(P_{g₁²x})·S(P_{g₂²x}) ≤ S(P_x)·S(P_{(g₁g₂)²x}), with equality iff g₁ = 1 or g₂ = 1.
*Proof.* By L1(f) the claim is (g₁² − 1)(g₂² − 1) ≥ 0 when x is even or g₁, g₂ are both odd, and (5g₁² − 4)(g₂² − 1) ≥ 0 when x
is odd, g₁ even, g₂ odd. ∎

## 5. Proof of Theorem S2

Let (a₁, a₂) ∈ A(T), ā_i = π(a_i), so ā₁ā₂ ∈ {c, c⁻¹} and S(c⁻¹) = S(c).

1. LA (an identity when g_i = 1): S(a_i) ≤ S(ā_i)·S(P_{g_i²D₀})/S(P_{D₀}).
2. PRIM in the class group of conductor f₀: S(ā₁)S(ā₂) ≤ S(c)·S(P_{D₀}).
3. LB: S(P_{g₁²D₀})·S(P_{g₂²D₀}) ≤ S(P_{D₀})·S(P_{m²D₀}).

Multiplying: S(a₁)S(a₂) ≤ S(c)·S(P_{g₁²D₀})S(P_{g₂²D₀})/S(P_{D₀}) ≤ S(c)·S(P_{m²D₀}).

*Equality.* All three steps must be equalities. Step 3 forces g₁ = 1 (say), g₂ = m. If m = 1, step 2 forces a₁ or a₂ principal.
If m ≥ 2, step 1 forces a₂ = P_{m²D₀}; then ā₂ is principal and a₁ = ā₁ = c^{±1}. In both cases the pair is the standard one. ∎

## 6. What the checker does (independent implementation; exact)

| Item | Window | Count | Result |
|---|---|---|---|
| L1 on every reduced primitive form | D ≤ 6000 | 66 627 forms | holds |
| PRIM and L2, product classes from period lattices | D ≤ 400 (covers the remainder D < 256) | 4 968 pairs | 0 violations; 0 equalities without a principal factor |
| Case 1 / Case 2 inequalities as used | D ≤ 3000 | 19 225 / 323 604 | hold |
| Closing inequality q(16) > 0, q increasing | rational bounds on √3 | — | holds |
| LA, every pair with A_ā ≤ A_a | g²D ≤ 2500 | 45 123 pairs | holds; equalities only at A = Ā = 1 |
| LB | x ≤ 400, g ≤ 12 | 9 200 | holds |
| Theorem on all lattices, admissible-set shape, uniqueness of the maximizer | det T ≤ 200 | 350 lattices, 1 016 points | holds |
| Sharpness family | D ≤ 5999 | 374 | ratio formula exact; last ratio 565504/568879 |

Controls (15): the finite remainder is refused if the window stops short; Case 2 is false at D = 12 and the closing polynomial is
negative at x = 15, so the split at 256 is where this bound puts it; LA is false without its hypothesis; L2 and PRIM are strict
where they should be; the constant cannot be lowered to 0.99; the maximizer is the standard pair and the other point is strictly
below. One control was first written as a comparison of a quantity with itself and was rewritten.

The provers' own checks, with their own Dirichlet-composition code: PRIM for D ≤ 6000 (1 154 768 pairs), LA for g²D ≤ 4000
(117 677 pairs), the theorem for det T ≤ 2500, and the admissible set against `all_points(300)` on all 619 lattices (0 mismatches).

## 7. Counterexample hunt

A third agent searched for a counterexample with its own fast class-group enumerators, independent of the provers and of this
checker. The proof does not depend on this search; it is a consistency record. Everything in this section is **the agent's
report**, not re-run by the orchestrator, except the family identity, which this checker verifies up to D = 5999.

- **Result:** no counterexample, and no tie, across 76 164 919 lattices.
- **Coverage (exhaustive inside each range):** every lattice with det T ≤ 300 000 (primitive and not); every primitive lattice
  with det T ≤ 1 000 000. Non-primitive lattices with a large primitive part and m ≤ 12 beyond that range, and a dedicated
  targeted search, were **not** run (the orchestrator stopped the hunt once the proof was in hand).
- **Cross-validation:** its enumerator reproduces `all_points(300)` (619 lattices, 2 169 points) and `all_points(1200)`
  (4 492 lattices, 32 259 points) with no mismatch; its two engines agree on 60 875 lattices.
- **The margin closes, as the proof says it must.** The largest ratio seen is 3906375001/3906515626 ≈ 0.999964 at det 999 999,
  on the sharpness family of §3. With δ = (1 − ratio)·det T, δ increases to 36 along that family, and no lattice outside it has
  δ < 36 above det 100 000. A second family (D ≡ 7 mod 16, T = (4, 3, (D+9)/16)) has δ → 44. Non-primitive families also tend
  to ratio 1, more slowly (δ → 92, 96); two of their closed forms are the agent's hand derivations.
- **A geometric restatement** (immediate from S/√D = cosh dist(τ, i) for reduced τ): tr H = 4·cosh d(i, τ₁)·cosh d(i, τ₂), so
  the theorem says the pair containing the highest CM point — the principal class of the largest conductor — maximizes the
  product of the hyperbolic cosines of the distances to i.

## 8. What this does and does not establish

- It turns S2 of WP-KK5 from PASS(300) into a theorem, and adds uniqueness and the sharp constant.
- It does not re-prove the description of the Narain points of T (Tier L, confirmed for det ≤ 300).
- It is not formalized. A natural Lean target for Stream 1, in this order: L1, LB, LA (pure inequalities on integers), then PRIM
  for D ≥ 256 given L2, then the finite remainder by `decide`-style enumeration.
- It says nothing about the minimum D*(T), about Wilson lines, or about physics. The standard product being the maximum means
  that the frame of the published dictionary is, for this quantity, the least favourable one; it is not a selection. F5b is not
  lifted.

*Generated-by: Claude (Fable 5.2) with two prover agents, Stream 2, 2026-11-29 | Verified-by: orchestrator referee of both
proofs; `check_KK6_s2_theorem.py` and its controls (independent implementation) | Reviewed-by: N*
