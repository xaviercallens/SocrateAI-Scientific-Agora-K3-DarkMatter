# T0 decisions 2026-12-08 — D46′: fibre types allowed for the level-10 Inose model W_x; three further choices; a second round of three answers

**Date:** 2026-12-08 · **Owner:** T0 (Xavier Callens) · **Taken by:** T0, by choosing among written options in session
(`AskUserQuestion`). Not delegated: the session only executes.

Four questions were put, each with a recommended option. The answers are recorded verbatim (French, as chosen).

| # | Question (short) | T0's choice, verbatim | Was it the session's recommendation? |
|---|---|---|---|
| 1 | Paste the three texts of proposal v3 into `SELECTOR.md` on the branch of PR #107? | « Oui, coller (Recommandé) » | yes |
| 2 | Leave the P-ID route closed? | « La rouvrir avec un nouveau protocole » | **no** (the session recommended leaving it closed) |
| 3 | Lift D14′ for the model W_x? | « Lever D14′ pour W_x par l'algorithme de Tate » | **no** (the session recommended orders only) |
| 4 | Which next step on cooper_s10? | « Raccord géométrique (Recommandé) » | yes |

## D46′ — Kodaira fibre types may be written for the model W_x, by Tate's algorithm

**Ruling.** Ledger item 10 (D14′) says its prohibition is "reversible by one T0 sentence; a reversal must name the
fibre-type derivation it accepts". T0's sentence is the choice above. The derivation it names is **Tate's algorithm
applied to the explicit Weierstrass equation** of the level-10 model
`W_x : y² = X³ − 3N(x)t⁴X + t⁵(t² − 2M(x)t + 12⁶(x+1)⁷)` (`data/certificates/INOSE_MODEL_M10.json`).

**Scope, read narrowly.**
- It covers **W_x only**: the fibres of that one elliptic fibration, on the surface W_x, for x a point of the J₁₀⁺ line.
- **Item 3 stands.** No fibre type is read from an exponent of L₂ or L₃, at any locus, under any normalisation. The loci
  z = −1/4 and z = 1/16 of the cooper_s10 operator are still not "Kodaira degenerations".
- **Item 10 stands for level 7.** `INOSE_MODEL_M7.json` and `INOSE_FIBRATION_MULTIPLICITIES.json` keep orders only. Extending
  the lift to them needs its own T0 sentence.
- No physical reading (item 4). Nothing about the selector.

**Executed.** `checkers/check_inose_model_M10_fibre_types.py` (exit 0) emits
`data/certificates/INOSE_MODEL_M10_FIBRE_TYPES.json`. In characteristic 0 the algorithm reduces to the table of vanishing
orders (v(a), v(b), v(Δ)); the table is read from `refs/kodaira_table_schuett_shioda.json` (Schütt–Shioda,
arXiv:0907.0298, §4.5, Table 1, pinned text l. 578–594; Tier L). Types are geometric: split or non-split forms over ℚ(x)
are not computed. The values are in the certificate and in `docs/COOPER_S10_K3_AUDIT.md` §5.5, which is rendered from it;
none is typed here. `checkers/test_inose_model_M10_fibre_types_controls.py`: 10 controls, all behave as designed (two
textbook rational elliptic surfaces as positive controls; a non-minimal variant, an inconsistent triple, a non-uniform
vanishing order and a reducible modulus are refused; the output changes when two rows of the table are exchanged).

**Kept separate on purpose.** The types are in their own certificate. `INOSE_MODEL_M10.json` still carries orders only,
so a reversal of D46′ withdraws one file and leaves the rest valid.

**Limits.** Producer = verifier: no second system computed the types. The table was read on the text layer of the pinned
PDF, whose layout puts braces across rows; the reading is stated in the refs file.

**Owed by T0 (the session may not edit `CLAUDE.md`).** A dated note under ledger item 10. Proposed text:

> *(Dated note 2026-12-08, D46′, T0's own choice: for the level-10 Inose–Weierstrass model W_x of
> `INOSE_MODEL_M10.json`, fibre types computed by Tate's algorithm on the explicit equation may be written
> (`INOSE_MODEL_M10_FIBRE_TYPES.json`). Item 3 is unchanged, and item 10 still holds for the level-7 model. Reversible by
> one T0 sentence.)*

**Reversible by one T0 sentence** (withdraws the certificate, §5.5 of the audit and this ruling).

## Choice 1 — `SELECTOR.md`

Executed on the branch of PR #107 (commit `dae3626`), then merged into the branch of PR #108 (no force-push). Three dated
additions; nothing removed; the file stays a DRAFT with no tag. Not a ledger change.

## Choice 2 — P-ID reopened with a new protocol

The session had withdrawn its recommendation because the test "zero at inert primes" is a symmetry identity and cannot
fail. T0 asks for a corrected protocol. What follows from the choice: a new protocol is written with a negative control
that can fail, and it goes through an adversarial review **before** anything is executed. No computation on a candidate
is authorised by this choice alone. Tracked on the selector branch (PR #108).

## Choice 4 — geometric junction for cooper_s10

Go-ahead to look, on the Laurent pencil pulled back to the J₁₀⁺ line, for an elliptic fibration with two fibres of
order 10, and to compare it with W_x. Outcome reported in `docs/COOPER_S10_K3_AUDIT.md`, whatever it is.

**Executed the same day** (`checkers/check_s10_laurent_junction.py` → `data/certificates/S10_LAURENT_JUNCTION.json`,
controls `checkers/test_s10_laurent_junction_controls.py`; audit §6). The numbers below are copied from the certificate
by script.

- *Found (Tier B, exact, at the probes h = 3, 5/2, -5).* With L = h²/(1+h) the pencil member carries
  39 explicit classes of curves spanning an even lattice of rank 19, determinant
  20, signature (1, 18); an explicit pair of nine-curve configurations in
  the extended E8 diagram, with a section, exhibits it as U ⊕ E8(−1)² ⊕ ⟨-20⟩.
  Without the conics, which are defined over the J₁₀⁺ line and exchanged over the cooper line, the rank is
  18.
- *Compared with W_x (finite, `PASS(368 pairs, 14 primes) + held-out PASS(330 pairs, 5 primes)`).* The Weierstrass equation of the exhibited fibration was **not**
  computed, so the comparison is not at the level of equations. A rule on Frobenius traces holds on every tested pair
  (p, h); its twist and its exclusion rule were fitted on the first block and then run on held-out primes. With the wrong
  parameter x = h + 1 the sign-agnostic rule holds on 65 of
  370 pairs: that is the base rate.
- *Not established.* An isomorphism between the pencil member and W_h; the Picard number of a member; which of h and
  −h/(h+1) the exhibited fibration corresponds to. Lock 3 is reduced a second time, not lifted.

**Wording.** Superseded by the third answer below: T0 extended D46′ to the pencil member.

## Second round of answers (2026-12-08, later the same day, via `AskUserQuestion`)

Three questions were put to T0 with a recommendation each. The answers, verbatim:

1. P-ID: **« Réparer en test de non-régression »** (not the session's recommendation). Recorded and executed on the
   selector branch (PR #108), not here.
2. Junction: **« Oui, calculer l'équation (Recommandé) »**.
3. Vocabulary: **« Étendre D46′ au pinceau »** (not the session's recommendation).

### Answer 2 — the equation-level comparison, executed

`checkers/check_s10_laurent_weierstrass.py` (SageMath leg `checkers/s10_laurent_weierstrass_leg.sage`) →
`data/certificates/S10_LAURENT_WEIERSTRASS.json`, controls `checkers/test_s10_laurent_weierstrass_controls.py`; audit
§6.5. The numbers below are copied from the certificate by script.

- *Found (Tier B, exact, at the probes h = 3, -3/4, 5/2, -5).* On the pencil member, an explicit elliptic parameter
  u = A/B of tri-degree (1, 4, 7) with divisor F₁ − F₂ (two nine-curve fibres in the extended E8 diagram), of degree 1
  on a section. The two normal-form invariants of that fibration are **equal, exactly, to those of W_x at
  x = −h/(h+1)**, and not to those at x = h.
- *Consequence at those probes.* The pencil member and W_x, x = −h/(h+1), are isomorphic over an algebraic closure.
  Two probes reach the same member; that member carries two such fibrations, with the invariants of W at both points.
- *Then, the same day, on the generic member (h symbolic).* The forms A, B over ℤ[h] and the four critical points of
  u, written (X(t), Y(t), Z(t)) for Q(t) = 0 over ℚ(h), are registered in
  `data/certificates/S10_LAURENT_WEIERSTRASS_QH_WITNESS.json` and verified exactly: orders of vanishing with h and the
  curve parameter symbolic; substitution in ℚ(h)[t]/(Q); and, from Q alone, `c² = (h + 1)/h**2` = 1/L and the two
  invariants **equal to those of W_x at x = −h/(h+1) as rational functions of h** (sympy), not at x = h. At each
  probe the specialised Q is the eliminant found by elimination. Verdict `S10_LAURENT_WEIERSTRASS_GENERIC_MEMBER_EXACT+PROBES_PASS(4)`.
- *What that is, and is not.* An identity over ℚ(h): a statement on the generic member, Tier B. It specialises to a
  given h outside a finite set this module does not determine. The witness was found by interpolation (not
  versioned); nothing rests on how. The symbolic orders and the substitution over ℚ(h) are computed by SageMath only;
  exact fractions redo the substitution at 8 numeric values of h. The intersection
  numbers are read at three values of h; that they are those of the generic member is an argument, not a computation.
  No isomorphism over ℚ; the twist by −3h seen on the Frobenius traces is not explained. Lock 3 is lifted at the
  generic member under those reservations; it is not a kernel proof and no third party has read it.
- *Not done as worded in the option.* The option said "puis la forme de Weierstrass". The Weierstrass equation of the
  pencil member was **not** written by an explicit change of coordinates. Its two invariants are read from the positions
  of the four other singular fibres, given the two extended-E8 fibres (Kodaira's classification, then a normal form
  derived in the audit, not sourced). One relation on the eliminant is a test that can fail; it holds at every probe.
- *Limits.* Producer = verifier. The orders of vanishing above 1, the exceptional curves and the elimination are
  computed by SageMath only; a sympy leg re-checks the vanishing of A and B on the lines and conics and the degree on
  the section. The registered configuration was found by an integer programme that is not versioned; every property
  of it is re-verified by the checker.

### Answer 3 — D46′ extended to the pencil member

**T0's choice.** The option chosen reads: « Autoriser le symbole de Kodaira pour les fibres de la fibration exhibée sur
le membre du pinceau. Je l'ajoute au brief de décision ; la note datée dans CLAUDE.md reste à écrire par vous. »

**Scope, as the session reads it (narrow).** Fibre types may be written for the fibres of the elliptic fibration
exhibited on a member S_L of the Laurent pencil of cooper_s10 (audit §6.3, §6.5), when they are computed from the
vanishing orders of its Weierstrass normal form and the pinned table `refs/kodaira_table_schuett_shioda.json`. Nothing
else is covered: no type for a locus of the cooper line or of the J₁₀⁺ line (item 3 stands), none for the level-7
model (item 10 stands), none read from an exponent of L₂ or L₃.

**What was written under it.** `II*` at u = 0 and u = ∞ (orders (4, 5, 10)) and
`I1` at the four simple roots of the discriminant, in the certificate block `V4_fibre_types` and in audit §6.5.
The types sit in one block of one certificate; a reversal removes that block and one paragraph of the audit.

**Owed by T0 (the session may not edit `CLAUDE.md`).** A second dated note under ledger item 10. Proposed text:

> *(Dated note 2026-12-08, D46′ extended, T0's own choice: fibre types may also be written for the elliptic fibration
> exhibited on a member of the Laurent pencil of cooper_s10 (`S10_LAURENT_WEIERSTRASS.json`, block `V4_fibre_types`),
> computed from its Weierstrass normal form. Item 3 is unchanged: no type is attached to a locus of the cooper line.
> Reversible by one T0 sentence.)*

**Reversible by one T0 sentence.**

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: the checkers named above | Reviewed-by: T0 pending (the choices are T0's; the wording of this brief is the session's)
