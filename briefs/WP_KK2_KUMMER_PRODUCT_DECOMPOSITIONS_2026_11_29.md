# WP-KK2 — the elliptic curves behind the Kummer factors of the K3×K3 census (2026-11-29)

> **Update, same day, after the literature review (`LITERATURE_REVIEW_K3xK3_PRODUCTS_AND_KAEHLER_SIDE_2026_11_29.md`, Part A).**
> (1) The discrepancy recorded in §3 is **settled by a published count**: Laface, arXiv:1508.02057, Theorems 6.1 and 6.2, give
> exactly two unordered decompositions for (6 0; 0 6) and for (8 4; 4 8), and four for (12 6; 6 12) before conjugates are
> identified (three after, as here). (2) The identity det T = lcm(f₁, f₂)²·|d_K|, asserted in §2, is Laface's Prop. 4.3 (proof
> printed as an outline). (3) A second, unrelated method was added to the controls: T(E₁×E₂) equals the degree form on
> Hom(Ē₁, E₂) on all 270 pairs tested. Controls are now 20. (4) The isomorphism matrix quoted in §3 is one valid choice; the
> certificate's search may return another, and control I4 verifies a fixed hand-checkable one.

Status: opened under D36′ (item (i) of its "next" list; `T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`, D37′). **A record,
not a gate; never scored.** Tier B for the computation, Tier L for the model statement that gives it a meaning.
Checker `checkers/check_KK2_kummer_product_decompositions.py`, certificate
`data/certificates/KK2_KUMMER_PRODUCT_DECOMPOSITIONS.json`, controls
`checkers/test_KK2_kummer_product_decompositions_controls.py` (17, all behave as required).

## 1. The model statement (Tier L; Aspinwall–Kallosh hep-th/0506014 §2.3, pp.10–12, pinned)

An attractive Kummer surface is Km(A) with A = C×C′, C and C′ isogenous elliptic curves with complex multiplication, and its
form is Q = 2R, R the form of A (eq. (36)). F-theory on S₁×Km(C×C′) is the type IIB orientifold on S₁×(C/ℤ₂) with axio-dilaton
the τ-parameter of C′. One A may factor in several inequivalent ways. Printed example: R = (12 6; 6 12) factors as (ω, 6ω) or
(2ω, 3ω). Printed remark: "In our cases, listed in table 1, such an ambiguity never occurs."

## 2. What is computed (Tier B; exact; the factorization formula is not cited — the factorizations are searched)

- For two CM curves ℂ/⟨1, τ₁⟩, ℂ/⟨1, τ₂⟩ in the same field, the periods of dz₁∧dz₂ on Λ²ℤ⁴ are 1, τ₂, τ₁, τ₁τ₂. The saturated
  rank-2 lattice they span, with the wedge pairing, is T(C×C′). Its Gram form is reduced and compared with R.
- All pairs of primitive reduced forms of discriminant −f²|d_K| up to |disc| ≤ det R are examined.
- On every pair examined, det T(C×C′) = lcm(f₁, f₂)²·|d_K|. The identity is **asserted, not proved**; if it holds in general,
  the window is complete. Controls repeat three searches with a window four times larger and find nothing more.
- Every multiple factorization is certified independently of T by an explicit matrix M ∈ GL₂(K) carrying one period lattice
  onto the other (image contained, norm of det M equal to the ratio of covolumes).

## 3. Results (from the certificate)

**Eleven abelian-surface forms** occur as Kummer halves in the census. Nine have exactly one factorization. Two have two:

| R | det R | factorizations (forms [A, B, C], τ = (−B + √(B² − 4AC))/(2A)) |
|---|---|---|
| (3,0,3) | 36 | [1,0,1]×[1,0,9] (τ = i, 3i); [1,0,1]×[2,2,5] (τ = i, (−1+3i)/2) |
| (4,4,4) | 48 | [1,1,1]×[1,0,12] (τ = ω, 2√−3); [1,1,1]×[3,0,4] (τ = ω, 2√−3/3) |

**The printed example is found, and one more.** For R = (6,6,6) both printed factorizations are found — [1,1,1]×[1,0,27]
(ω, 6ω) and [1,0,3]×[1,1,7] (2ω, 3ω) — together with a third, [1,1,1]×[4,−2,7], the same first curve with another class of
discriminant −108. A–K introduce their two with "for example", so this adds to the example and contradicts nothing.

**A discrepancy with a printed remark, recorded and not adjudicated.** (3,0,3) and (4,4,4) are Kummer halves of two ticked rows
of A–K Table 1 — (12 0; 0 12)×(2 0; 0 2) and (16 8; 8 16)×(2 1; 1 2). For each, two products with **non-isomorphic** second
curves (distinct reduced classes of discriminant −36, respectively −48) have the same transcendental lattice, and an explicit
isomorphism between the two products is in the certificate. For (3,0,3) it is M = ((−2−2i, −3−2i), (−(3+3i)/2, −(5+3i)/2));
control I4 re-verifies a second, hand-checkable matrix. Read as "unordered pairs of isomorphism classes of curves", the remark
that no ambiguity occurs in Table 1 is not reproduced. The remark may intend a narrower notion. Neither artifact is edited; this
is filed for a reader of the paper to settle, per the criteria-checkers rule on contradictions with the literature. It is a
remark in the paper, not one of its theorems, and nothing else in this repository depended on it.

**Record for the rows whose other factor is a C6-selected form** (two separate records, not compared; τ values of the two
curves; which of the two is the torus and which the axio-dilaton is not fixed — A–K's reading allows both):

| T = A₂ | | | T = ⟨2⟩⊕⟨2⟩ | | |
|---|---|---|---|---|---|
| **flux** | **Kummer partner = 2R** | **{τ, τ′}** | **flux** | **Kummer partner = 2R** | **{τ, τ′}** |
| 24 | 2·(1,1,1) | {ω, ω} | 24 | 2·(3,0,3) | {i, 3i} or {i, (−1+3i)/2} |
| 24 | 2·(1,0,3) | {√−3, √−3} | 16 | 2·(1,0,1) | {i, i} |
| 24 | 2·(4,4,4) | {ω, 2√−3} or {ω, 2√−3/3} | 16 | 2·(2,0,2) | {i, 2i} |
| 18 | 2·(1,1,1) | {ω, ω} | 8 | 2·(1,0,1) | {i, i} |
| 18 | 2·(3,3,3) | {ω, (−1+3√−3)/2} | | | |
| 12 | 2·(2,2,2) | {√−3, ω} | | | |
| 6 | 2·(1,1,1) | {ω, ω} | | | |

A fact visible in the table, stated without interpretation: in rows whose Kummer half is R = (1,1,1), respectively (1,0,1),
both curves are the curve with τ = ω, respectively τ = i — the two orbifold points of the modular curve of SL(2,ℤ).

## 4. What this does not do

- It fixes no Kähler modulus, radius or metric. Only complex structures appear. **The dual-scale bound tr G + tr G⁻¹ ≥ 2d is a
  statement about metrics and is not evaluated by anything here.** That τ = i or ω is a fixed point of the modular group
  acting on complex structures is a different statement from G = 1 for a metric.
- It does not say which curve is the torus. It selects no row. By the KK1 base-rate block, occurrence is not a selection.
- A torus of this model is not the E or E′ of Reading S (D29′ stands).
- It does not track the orientation of T; pairs are reported up to simultaneous conjugation.
- No observable; F5b is not lifted (ledger items 4, 14).

## 5. Next mathematical items under D36′ (not started)

1. A proof, or a pinned source, for det T(C×C′) = lcm(f₁, f₂)²|d_K| — it is what makes the search window complete. A natural
   Lean statement for Stream 1.
2. A–K §3: for a given flux with G₀ ≠ 0, which Kähler moduli are fixed (their Theorem 5 is a lattice condition: the spaces
   V_j⁰ must be spanned by vectors of square −2). That is where a metric modulus first enters this model.
3. The G₀ ≠ 0 census for a fixed first factor (BKW §5).

*Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: the certificate, 17 controls, the printed A–K example |
Reviewed-by: N*
