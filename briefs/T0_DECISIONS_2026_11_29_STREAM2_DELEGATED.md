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

## D36′ — 2026-11-29, later: Option C ADOPTED by T0. K3×K3 is a second compactification model of the program.

**T0, verbatim (in session, in reply to the three numbered items "1. open the PR; 2. do you want to adopt K3×K3 as a second
compactification for the programme (Option C)?; 3. the level-7 orbifold lead, or contract to the mathematics"):**
*"go for 2 and publish already what is proven and good contribution and we will continue"*.

**Ruling (T0's own, recorded by Stream 2).** This supersedes the "Option C is not taken" clauses of D33′ and D35′, which are
left as written and dated by this entry. Q1 of the 2026-09-21 request is now answered **yes**: M-theory on K3×K3 — in its
F-theory limit, by A–K §2.3, type IIB on K3×(T²/ℤ₂) — is adopted as a **second** compactification model, beside the
Twisted-Weierstrass route, which stays PRIMARY for the cooper families (ledger item 6).

**Read narrowly; what the sentence does and does not carry.**

- **Carried:** for the K3×K3 model the tadpole n_M2 + ½G² = 24 is posable (precondition 2 of `unblock-tier-c` Step 3, for
  this model only), and work packages on it may be opened in Stream 2. Ledger item 14 added.
- **Not carried — each needs its own T0 text:** F5b is **not** lifted (that needs a written ruling on a worked EFT matching;
  none exists); S3-00 §2(b) is not re-opened for the cooper fourfold; no observable, mass or coupling may be written; no
  fibre type is attached to a cooper locus (items 3, 10); nothing ranks s7 against s10 (items 8, 9, 13); the partner surface
  of a selected candidate is **not** chosen; D29′ stands (a compactification's T² is not E or E′ of Reading S).
- **Item 3 of the list (the CHL lead, or contraction) is not answered** by "go for 2" and stays open.
- **"Publish":** read as the forms Stream 2 can execute without a further gate — the branch pushed, a notice to all streams
  (`briefs/STREAM2_TO_ALL_STREAMS_RESTART_RESULTS_2026_11_29.md`), the pull request for T0 to open. **Not** read as a version
  tag (standing rule 6: only on a green post-merge run) or as a Zenodo deposit (records cannot be withdrawn; needs a T0
  sentence naming the deposit).

**First step executed under D36′ (same certificate, re-emitted).** The orientifold reading of A–K §2.3, eq. (36): a row has a
type IIB reading on S×(T²/ℤ₂) iff one factor is a Kummer surface, iff its form is twice an even form. The checker computes
this per row and must reproduce A–K's printed "O?" column row by row (it does: 8 of 13). From the certificate: 21 of the 56
rows have such a reading; neither C6-selected form is itself Kummer; with T = A₂ as the non-Kummer factor, 7 of its 15 rows have
a Kummer partner, among them all three rows at flux 24. Controls are now 21/21. This is Tier B on Tier L statements. It is a
list of rows of a model, and by the base-rate block it is not a selection.

**Next under D36′ (not started; each a work package of its own).** (i) The elliptic curves C, C′ of each Kummer partner
(Shioda–Mitani; source to fetch and pin first), which A–K identify with the torus and the axio-dilaton. (ii) The G₀ ≠ 0
problem for a fixed first factor (BKW §5). (iii) A–K §3: which Kähler moduli the M5-instanton argument fixes for a given flux.

## D37′ — 2026-11-29, later: WP-KK2 executed under D36′ (T0: "continue and focus on the mathematics for the moment")

Item (i) of D36′'s list, done by computation instead of by citation (the D29′ precedent: computed, not cited):
`briefs/WP_KK2_KUMMER_PRODUCT_DECOMPOSITIONS_2026_11_29.md`, certificate `KK2_KUMMER_PRODUCT_DECOMPOSITIONS.json`, 17 controls.
For each of the eleven Kummer halves of the census, the pairs of CM curves {C, C′} with T(C×C′) ≅ R. **One finding is filed
as a discrepancy with a printed remark of the source and is not adjudicated:** two abelian surfaces behind ticked rows of A–K
Table 1 factor in two ways with non-isomorphic second curves, each certified by an explicit isomorphism, where the paper remarks
that no such ambiguity occurs. No decision is taken on it; no theorem of the paper is affected; nothing else here depended on it.
CI: the Agora CI Gate run 46251565926 on PR #102 (commit `f854ece`, before WP-KK2) reported Gates A–D green.

## D38′ — 2026-11-29, later: literature review, and WP-KK3 (T0: "continue la partie mathématique avec de la littérature review")

**Literature review** (`briefs/LITERATURE_REVIEW_K3xK3_PRODUCTS_AND_KAEHLER_SIDE_2026_11_29.md`; sources pinned in
`docs/literature/MANIFEST.md`). (A) The WP-KK2 discrepancy with A–K's remark is settled by Laface's published counts, and
WP-KK2's asserted determinant identity is a published proposition. (B) No source read fixes a torus Kähler modulus by flux; via
the fluxless heterotic dictionary the flux-fixed complex structure of the elliptic K3 becomes a heterotic torus Kähler modulus.

**WP-KK3** (`briefs/WP_KK3_HETEROTIC_NARAIN_DUAL_SCALE_2026_11_29.md`, certificate `KK3_HETEROTIC_NARAIN_DUAL_SCALE.json`, 14
controls). The program's Tier A inequality, with B-field, evaluated at the Narain point that BKW eq. (95) attaches to each
attractive K3 surface of the census. It holds everywhere and is saturated on exactly one class, T_X = ⟨2⟩⊕⟨2⟩.

**Decisions taken with it, conservative readings, each reversible by one T0 sentence.**
1. The evaluation is admitted as a **record**. It revisits a computation that the 2026-10-10 scoping brief declined; two of that
   brief's four reasons are removed by the published dictionary (no modulus is typed in; the orbit minimum is computed) and two
   are kept (D29′; no cross-family comparison). The WP-KK3 brief sets them side by side.
2. **The two C6-selected candidates' values are recorded and not compared.** That the saturating class is the form selected in
   the cooper_s10 family is a fact of the certificate; it is not a ranking, it does not touch ledger items 8, 9, 13, and no
   document may present it as a preference for one family. A T0 sentence is needed to say anything more.
3. No ledger edit. The physical reading of every number in WP-KK3 is Tier C: fluxless dictionary, one duality frame.

## D39′ — 2026-11-29, later: Zenodo deposit ordered by T0

**T0, verbatim:** *"Continue et publish les résultats sur zenodo"*. This is the T0 sentence that D36′ said a deposit needed.

**Reading.** A **new** Zenodo record (not a new version of the Stream 1 or Simulator records, which are other projects) for the
report `papers/stream2_k3xk3_flux_census_narain_2026_11_29.pdf` and a reproducibility archive of WP-KK1, WP-KK2, WP-KK3.
Deposited from the branch commit named in the archive's MANIFEST, while PR #102 is open; **no version tag** is created (standing
rule 6 is about tags and is untouched). Metadata: `papers/zenodo/kk_2026_11_29.zenodo.json`. Tool:
`scripts/publish_kk_to_zenodo.py` (dry run → draft → publish; it refuses on stale fragments, uncommitted deposited files or a
non-positive control). The record's DOI is added to this brief and to `TODO.md` in the commit that follows the deposit, since a
published record cannot be amended to contain its own DOI.

**EXECUTED 2026-11-29.** Record **24651646**, DOI **10.5281/zenodo.24651646** (concept DOI 10.5281/zenodo.24651645),
https://zenodo.org/record/24651646, version `1.0.0-2026-11-29`, three files (the report PDF, the reproducibility archive, its
MANIFEST), built from commit `6ded3e64d7b14e6f1ee6141c676682a87120c26f`. Published only after the Agora CI Gate run 46262463718
on that commit reported Gates A–D green. The record cannot be deleted; any correction is a new version under the concept DOI.
The public API returned HTTP 403 to an unauthenticated read immediately after publication, so the record page was not re-read
by this session; the DOI and record id are those returned by the publish call.

**What the deposit says and does not say** is the report's own "What does not follow" section: no selection, no stabilization,
no observable, fluxless dictionary in one duality frame, the two selected candidates' values not compared.

## D40′ — 2026-11-29, later: WP-KK4 (T0: "Continue sur la partie mathématique")

`briefs/WP_KK4_NARAIN_POINTS_OF_A_LATTICE_2026_11_29.md`, certificate `KK4_NARAIN_POINTS_OF_A_LATTICE.json`, 15 controls. The
Narain points of T² (no Wilson lines) with positive-plane lattice T are exactly the products of CM curves of WP-KK2; tr H is
evaluated on all of them. The frame dependence named in WP-KK3 is measured (19 of 34 classes; the BKW frame is the maximum on
every class), and the intrinsic minimum is 4 only for T = ⟨2⟩⊕⟨2⟩. The two C6-selected forms have one point each; their
values are unchanged and still not compared. A record; no ledger edit; not in the Zenodo record of D39′ — a later version under
the concept DOI would carry it, on a T0 sentence.

## D41′ — 2026-11-29, later: WP-KK5 (T0: "Continue")

`briefs/WP_KK5_DUAL_SCALE_RANGE_SCAN_2026_11_29.md`, certificate `KK5_DUAL_SCALE_RANGE_SCAN.json`, 12 controls. All lattices with
det T ≤ 300: (S1) tr H ∝ S₁S₂ on the points of one lattice, exact; (S2) the standard product is the maximum, PASS(300), not
proved; (S3) an explicit family with tr H = 4 + 1/(k(k+1)), so the bound is attained only by ⟨2⟩⊕⟨2⟩ **and has no gap above
it**. S3 is recorded as a correction of a possible over-reading of WP-KK3/KK4 and of the deposited report ("the next value is
9/2" is about the census only). No decision beyond the record; a new Zenodo version would need a T0 sentence.

## D42′ — 2026-11-29, later: a goal set by the session, a workflow, and WP-KK6 / KK7 / KK8

**T0, verbatim:** *"continue et creee un workflow et goal en autonomie"*, then *"let the mathemetics work complete and wth agent
and worflow"*.

**Goal set (by the session, under that instruction):** settle S2 of WP-KK5 by a verified proof or a counterexample; determine
the intrinsic minimum D*(T); read the orientifold-frame normalization.

**Workflow.** Written as `scripts/workflows/settle-dual-scale-s2.js`. The session's permission mode refused the Workflow tool
and writing under `.claude/`; neither refusal was worked around. The same plan ran as five ordinary agents (two provers, a
counterexample hunter, a D* agent, a source reader), each with exact-arithmetic scripts outside the repository. The orchestrator
refereed every proof and re-verified every result with an independent implementation before recording it.

**Results recorded (each a record, never scored; none is a selection).**

| WP | Result | Tier |
|---|---|---|
| KK6 | **Theorem S2**: on the admissible set of a lattice T, S₁S₂ ≤ S(Q₀)S(P), with equality only at the Shioda–Mitani standard product; hence the standard (BKW) frame is the unique maximizer of tr H. Sharp constant | B, written proof, finite remainder closed by exact computation; not kernel-checked |
| KK7 | The SO(8)⁴-neutral lattice of the orientifold frame is U(2)⊕U(2); its half is a standard Γ₂,₂ with T_eff = 2T + 1, U_eff = U. The orientifold record of WP-KK4 is the trace on that neutral Γ₂,₂. The factor 2 is in no source read | B arithmetic on L inputs |
| KK8 | D*(T) ≥ 4 + 4/det T with equality exactly on two families; an isogeny bound 4 + ε(N)/N; closed forms; D* does not tend to 4 | B, written proofs; not kernel-checked |

**Two readings that change earlier wording.** (1) Which K3 surface sits at the self-dual point depends on the frame:
T_X = ⟨2⟩⊕⟨2⟩ with both E₈ unbroken, T_X = ⟨4⟩⊕⟨4⟩ = Km(E_i×E_i) in the orientifold frame (WP-KK7 §4). The statements of
WP-KK3/KK4 are statements in the first frame. (2) The standard frame is the least favourable one for this quantity (WP-KK6),
so a value quoted in that frame is an upper bound over frames, not a typical value.

**Not decided.** No ledger edit. No new Zenodo version (the deposited v1 predates WP-KK4–KK8; a v2 needs a T0 sentence). The
C6-selected candidates' values remain recorded side by side and not compared. Nothing physical. F5b is not lifted.

**For Stream 1 (a request, not blocking).** WP-KK6 is a natural kernel target: L1, LB, LA are inequalities on integers; PRIM for
D ≥ 256 given L2; the finite remainder by enumeration.

## D43′ — Zenodo version 2 published (2026-11-30, T0's own words)

T0's sentence, 2026-11-30: "publish on Zenodo and complete the certification". Read as: publish the pending v2 (the "Not decided"
line above) under the existing concept DOI. **Done.** Record **10.5281/zenodo.24677302** (version `2.0.0-2026-11-30`; concept DOI
10.5281/zenodo.24651645 unchanged; version 1, 10.5281/zenodo.24651646, remains). Contents: Part I with one corrected sentence
("the next value is 9/2" is a statement about the 34 census classes, not a gap above 4 — WP-KK5 §3), **Part II** (WP-KK4 to KK8:
frame dependence, Theorem S2, the orientifold frame, bounds on D*), and a reproducibility archive. Source commit named in the
archive MANIFEST: `daf0896`; the Agora CI Gate was green on it (run 46380775221, PR #103) before the deposit. Publisher:
`scripts/publish_kk2_to_zenodo.py` (new-version flow: draft, inspect, publish); the draft's four files were compared by md5 with
the local files before publication. Nothing else changes: no ledger edit, no selection, F5b is not lifted.


---

*Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: the certificate and controls named in D33′ and D36′; the sources named in the
R2 brief | Reviewed-by: T0 confirmation pending (countermand window open)*
