# WP-KK1 opening — an exact census of G₁-type fluxes on K3×K3 (2026-11-29)

Status: opened by D33′ (`T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`) as **a record, not a gate; never scored**.
Tier B for the enumeration, Tier L for what gives it a meaning. Checker `checkers/check_KK1_k3xk3_flux_census.py`,
certificate `data/certificates/KK1_K3xK3_FLUX_CENSUS.json`, controls `checkers/test_KK1_k3xk3_flux_census_controls.py`.
Predecessor, to be read first: `briefs/T0_DECISION_REQUEST_FLUX_BOUND_ON_D_2026_09_21.md`.

**The model is K3×K3 of the cited literature, not the program's compactification.** Ledger item 4 is unchanged; F5b stays.

## 1. What is taken from the literature (Tier L; PDFs pinned in `docs/literature/MANIFEST.md`, read as page images)

| Statement | Source |
|---|---|
| n_M2 + ½G² = 24 on S₁×S₂ | Aspinwall–Kallosh (A–K) hep-th/0506014 eq. (2) |
| A supersymmetric G is primitive of type (2,2); G = G₀ + G₁ with G₁ = Re(γ Ω₁∧Ω̄₂) | A–K eqs. (3)–(4) |
| A flux with G₁ ≠ 0 forces both surfaces to be attractive (ρ = 20) | A–K Theorem 2 |
| Attractive K3 surfaces ↔ proper classes of positive even binary forms (2a b; b 2c) | A–K p.6 (Shioda–Inose) |
| With G₀ = 0, n_M2 = 0: 13 pairs | A–K Table 1 |
| With G₀ = 0, ½G₁² ≤ 24: 66 entries | Braun–Kimura–Watari (BKW) 1401.5908 Table 2 |

## 2. What is computed (Tier B; exact integers and fractions; nothing copied from the tables)

G is an integer 2×2 matrix N in the basis (p₁, q₁)⊗(p₂, q₂) of T₁⊗T₂.

- **Method A.** G has no (2,0)⊗(2,0) component iff ⟨G, Ω₁⊗Ω₂⟩ = 0, evaluated exactly in ℚ(√D₁, √D₂).
- **Method B.** G = Re(γ Ω₁⊗Ω̄₂): γ is recovered from (N₁₁, N₂₁) and the other two entries follow.
- The two methods agree on every flux found, and G² = tr(NᵀQ₁NQ₂) equals ½|γ|²(D₁/c₁)(D₂/c₂) on every flux found.
- **Completeness bound**, derived in the checker's docstring (the idea of A–K eqs. (26)–(31)): for reduced forms and G² ≤ 48,
  the larger diagonal coefficient satisfies c ≤ 10 and |N_ij| ≤ 3. The inequalities are asserted on every flux found. Control
  B1 repeats the search with c ≤ 13 and finds nothing more; control B2 shows that c ≤ 7 loses rows.

## 3. Result (all numbers from the certificate)

- **A–K Table 1 reproduced:** 13 pairs at flux 24. **BKW Table 2 reproduced** as a set of (flux, pair): 56 rows, the 66 printed
  entries after BKW's own identifications; no row at flux 1, 2, 5, 10, 13, 17 (the table prints 17, 13, 10, 5 as empty and ends
  at flux 3).
- **Base rate: 19 of 19** reduced classes with D ≤ 24 occur as a factor of at least one row. Occurrence in the list says
  nothing about a small-D class.
- **Record for the C6-selected forms** (read from `C6_SELECTED_CANDIDATE.json`; partner forms as (a, b, c) for a x² + b xy + c y²;
  flux = ½G²; the last column counts integer matrices N, with N and −N both counted):

| T = A₂ = (1,1,1), D = 3 | | | T = ⟨2⟩⊕⟨2⟩ = (1,0,1), D = 4 | | |
|---|---|---|---|---|---|
| **flux** | **partner** | **N** | **flux** | **partner** | **N** |
| 24 | (2,0,6), (2,2,2), (8,8,8) | 6 each | 24 | (3,0,3), (6,0,6) | 4 each |
| 21 | (1,1,1); (7,7,7) | 12; 6 | 20 | (1,0,1); (5,0,5) | 8; 4 |
| 18 | (2,2,2), (6,6,6) | 6 each | 16 | (1,0,1), (1,0,4), (2,0,2), (4,0,4) | 4 each |
| 15 | (5,5,5) | 6 | 12 | (3,0,3) | 4 |
| 12 | (1,0,3), (1,1,1), (4,4,4) | 6 each | 8 | (1,0,1), (2,0,2) | 4 each |
| 9 | (1,1,1), (3,3,3) | 6 each | 4 | (1,0,1) | 4 |
| 6 | (2,2,2) | 6 | | | |
| 3 | (1,1,1) | 6 | | | |

  The two columns are two separate records. They are not compared (ledger items 8, 9).

## 3a. The orientifold reading (added under D36′, same day)

A–K §2.3, eq. (36): the F-theory limit of a row is a type IIB orientifold on S×(T²/ℤ₂) iff one factor is a Kummer surface,
iff its form is twice an even form R (the form of the abelian surface). Computed per row; the control is A–K's printed "O?"
column, reproduced row by row (8 of 13 at flux 24). From the certificate: **21 of 56** rows have the reading. Neither selected
form is itself Kummer. With T = A₂ as the other factor, 7 of 15 rows have a Kummer partner:

| flux | n_M2 | Kummer partner | R (abelian surface) |
|---|---|---|---|
| 24 | 0 | (2,0,6) | (1,0,3) |
| 24 | 0 | (2,2,2) | (1,1,1) |
| 24 | 0 | (8,8,8) | (4,4,4) |
| 18 | 6 | (2,2,2) | (1,1,1) |
| 18 | 6 | (6,6,6) | (3,3,3) |
| 12 | 12 | (4,4,4) | (2,2,2) |
| 6 | 18 | (2,2,2) | (1,1,1) |

For T = ⟨2⟩⊕⟨2⟩ the certificate lists 4 of 12. The two records are not compared. The elliptic curves C, C′ with A = C×C′
(the torus and the axio-dilaton in A–K's reading) are **not** computed: that needs the Shioda–Mitani source, not yet fetched.

## 4. What this does not do

- It does not pose a tadpole for the cooper families or lift F5b. (Since D36′, K3×K3 is a second model of the program, read
  narrowly: ledger item 14.)
- It selects nothing. A row needs a partner surface, and nothing in the program specifies one.
- It says nothing for G₀ ≠ 0, where BKW §5 show that the list changes and that an infinite series with a flat direction exists.
- It does not show that the family member at a selected point is a smooth surface of the kind A–K assume.
- It attaches no fibre type, gauge group or elliptic fibration to anything (ledger items 3, 10).
- No observable, no moduli-stabilization claim for the program, nothing about the dark sector.

## 5. Two items for whoever continues

1. **A wording tension to resolve by reading, not by computing.** A–K p.10 quote Shioda–Inose: every attractive K3 surface is
   elliptic with a section. `TODO.md` records for the AM-8 surface "an A₂ root fibre and no section". The second statement is
   about one fibration (the M₇ model's, in Néron–Severi language); the first asserts that some fibration with a section exists.
   Both can hold. No source read today says which fibration A–K's F-theory limit would use for this surface.
2. **Option C of the 2026-09-21 request was adopted by T0 later the same day (D36′).** It does not lift F5b. Under it, the
   next computations are the curves C, C′ of the Kummer partners, the G₀ ≠ 0 problem for a fixed first factor and the Kähler-moduli count of A–K §3.
   Both are larger than this work package and change the compactification.

## 6. Controls (21, all behave as required)

Positive anchors (5); tampered tables refused or failing the comparison (5); the orientifold column (3: reproduced; a ninth
tick refused; a tick moved to a non-Kummer row fails); method A over the full 4-dimensional box equals
method B on all 28 square-determinant pairs with c ≤ 3, and finds no flux on the 125 non-square pairs there (so the
perfect-square filter of A–K Theorem 3 loses nothing where it was tested); a perturbed flux fails the type condition; the
conjugate-orientation pair is a different problem; the larger box adds nothing; the smaller box and the smaller budget lose rows.

*Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: the certificate, the controls, and the two published
tables | Reviewed-by: N*
