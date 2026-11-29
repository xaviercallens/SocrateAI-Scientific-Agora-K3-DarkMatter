# T0 decisions 2026-11-29 — taken by Stream 2 on T0's behalf under explicit delegation (D33′–D35′)

**Date:** 2026-11-29 · **Owner of every decision below:** T0 (Xavier Callens) · **Taken by:** Stream 2, on T0's behalf.
**T0's instruction, verbatim (in session):** *"take the best decision from your knowledge and continue the work. go for R1
and in parallel investigage R2."* It answered a restart brief written the same day outside this repository
(`~/K3T2_RESTART_BRIEF_2026_11_29.md`), which proposed **R1** = "G-flux vacua on K3×K3" and **R2** = "a modular-invariant
threshold potential, heterotic". Precedent for the form: D11′, D14′–D18′, D19′–D32′. Each decision is the conservative reading,
is **reversible by one T0 sentence**, and is marked as taken *on T0's behalf*.

**Correction to the restart brief, stated first (standing rule 4).** That brief presented R1 as a new route. It is not. It is
task B4 of 2026-09-21, `briefs/T0_DECISION_REQUEST_FLUX_BOUND_ON_D_2026_09_21.md`, which fetched the same sources, put two
questions to T0 (Q1, Q2), recommended parking, and was never ruled on. The restart brief was written without reading it. Its
sentence that R1 would give "a physical reason for AM-8's selection" does not survive that brief's §2.5 and §6, nor today's
computation (D33′, "What the census shows"). T0's "go for R1" is therefore read as the ruling on Q1 and Q2, narrowly.

---

## D33′ — the 2026-09-21 flux questions: Q2 = yes (math-only, a record); Q1 = "for the K3×K3 model only". WP-KK1 opened.

**Ruling.** Option B of the 2026-09-21 request.

- **Q1.** In the K3×K3 model of the sources, χ/24 = 24 is defined and the tadpole is posable **for that model**. That does
  **not** count as a specified base for this program. Ledger item 4 is unchanged: WP S3-00b stays BLOCKED, F5b stays, the
  cooper families have no threefold base and no tadpole. The `unblock-tier-c` Step 3 preconditions are not claimed met.
- **Q2.** An exact, math-only census is authorised as a **record**: not a gate, never scored, in no status table.
- **Option C is not taken** (treating K3×P¹ as the program's B₃, re-opening S3-00 §2(b)). "Go for R1" names no such
  re-opening, and the 2026-09-21 brief says it is not something Stream 2 can assess alone.

**What was fixed before the certificate was emitted (the pre-registration the 2026-09-21 brief asks for), and one admission.**
List: the G₀ = 0 problem, in both published versions (n_M2 = 0: A–K Table 1; n_M2 ≥ 0: BKW Table 2). Role: either factor.
Identifications: BKW §2.1 (exchange of the factors; simultaneous conjugation). Controls: both tables as positive controls, plus
the negative controls of the controls file, plus a base-rate block. **Admission:** a scratch prototype was run and compared
with A–K Table 1 before these choices were written down. Nothing in the result is a comparison with data or a selection, and no
choice was changed after seeing output; the admission is recorded so the order of events is not misdescribed.

**Executed.** `checkers/check_KK1_k3xk3_flux_census.py`, controls `checkers/test_KK1_k3xk3_flux_census_controls.py` (18/18
behave as required), certificate `data/certificates/KK1_K3xK3_FLUX_CENSUS.json`, reference transcription
`refs/k3xk3_flux_tables_ak_bkw.json` (page images of the two pinned PDFs; the downloads of 2026-11-29 have the sha256 values
already pinned in `docs/literature/MANIFEST.md` on 2026-09-21). Opening brief: `briefs/WP_KK1_OPENING_2026_11_29.md`.

**What the census shows (Tier B for the enumeration, Tier L for its meaning; numbers from the certificate).**

1. Both published tables are reproduced by an independent exact enumeration with a derived completeness bound: 13 pairs at
   flux 24, and 56 (flux, pair) rows for flux ≤ 24, with no row at flux 1, 2, 5, 10, 13, 17.
2. **Base rate: 19 of 19** reduced classes with D ≤ 24 occur in the census. "This transcendental lattice occurs in the flux
   list" therefore carries no information for small D. This is the base-rate warning of the 2026-09-21 brief, now measured.
3. The record for the two C6-selected forms is in the certificate (15 rows for T = A₂, 12 for T = ⟨2⟩⊕⟨2⟩). It is a list of
   partners. **Nothing in the program specifies a partner surface**, so no row is a statement about the program.
4. What the literature (not this computation) supplies is A–K Theorem 2: in that model a flux with a G₁ component forces both
   surfaces to have ρ = 20. That is a property of the K3×K3 model. Whether it bears on the program's ρ = 20 cut (ledger item 8)
   depends on Option C, which is not taken.

**Not decided, not changed.** The ledger; `K3_CRITERIA.md`; any ranking (items 8, 9, 13); any fibre type (items 3, 10); any
physical statement; the G₀ ≠ 0 problem (BKW §5: the list changes and finiteness of the set of surfaces can be lost).

## D34′ — R2 (heterotic modular threshold potential): investigated from primary sources; NOT opened as a work package.

**Reading of "in parallel investigate R2":** a literature investigation, no checker, no certificate, no claim. Record:
`briefs/R2_HETEROTIC_THRESHOLD_INVESTIGATION_2026_11_29.md`.

**Outcome (Tier L, each statement with its source in that brief).** On heterotic K3×T² the moduli-dependent threshold sees
the K3 only through topological data; K3 moduli are hypermultiplets and do not appear. So R2 cannot make the K3 an output: it
is a statement about the torus moduli and the dilaton. The simplest modular-invariant condensation potential has its minimum
near T ≈ 1.235 i, not at a self-dual point, and it is AdS; published theorems exclude dS minima in that class without unknown
corrections. No N=1 toroidal orbifold in the sources read has thresholds invariant under Γ₀(n) for n = 7, 10 or 12. One lead
is recorded and **not** pursued without a T0 sentence: N=2 CHL orbifolds of K3×T², where functions of η(T)η(7T) appear.

**Decision.** R2 stays an investigation. Opening it would need a T0 text naming the model, because the one lead changes the
compactification again and has no N=1 completion in the literature read.

## D35′ — what the restart parks, and what it leaves with T0

- **Parked, resumable:** WP-TW2 at z = −1; WP-TW3 gate G3. Neither is touched by this branch.
- **Still wanted under every route:** an independent attestation of the Reading S Lean statement (Stream 1 PR #10) by a session
  other than the one that wrote it.
- **For T0:** merge or decline this branch's PR; say whether Option C is wanted (it is the only reading under which R1 could
  bear on F5b, and it would adopt a second compactification); say whether the CHL lead of D34′ is wanted.
- **Not done here:** no ledger edit, no `TODO.md` restructuring beyond one dated line, no release tag (standing rule 6).

---

*Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: the certificate and controls named in D33′; the sources named in the
R2 brief | Reviewed-by: T0 confirmation pending (countermand window open)*
