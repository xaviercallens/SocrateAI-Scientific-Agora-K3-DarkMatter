# REDTEAM — adversarial review of P-ID v2 (`briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_2026_12_08.md`)

**Date:** 2026-12-08 · **For:** T0 (Xavier) · **Worktree:** `K3-DarkMatter-wt-selector-v2`, `507dea7`; nothing edited, nothing committed.
**Hard limit kept.** No point was counted, and no Frobenius trace computed, on any model of X₃ or X₄ or on any twist of
M₃, M₄. On the printed arm equations I did hand algebra only (vanishing orders; one blow-up at t = −1), the same kind the
author declares. Everything counted here is on non-candidates: K27, K12, K16, E1, E1m, E1m3, NC1–NC3, plus five I added
(K16 twisted by 2, K12 twisted by −1, E1m twisted by c = 2 and c = 6, and the d = −11 model printed at S08 l. 670).
**My scripts** (own code, other method: PARI traces fibre by fibre, brute force on singular fibres; characters from the CM
curves y² = x³ + D and y² = x³ − x and from Sage's weight-3 newforms): `/home/callensxavier_gmail_com/.claude/jobs/31f1e8de/tmp/pid2_redteam/`
`rt_count.sage`, `rt_chars.sage`, `rt_rules.py`, `rt_struct.sage`; outputs `rt_counts.json`, `rt_chars.log`, `rt_rules.log`, `rt_struct.log`.
Abbreviations as in the protocol (S08, S06, S05, L12, Shi, SZ, Sh, RB). "PV2 l. n" = line n of the protocol.

## 0. Verdict

**EXECUTABLE AFTER LISTED REPAIRS (after the tag).**
1. The statistic, the character tables and every control number the author reports are reproduced by independent code (§3).
2. Rule RC, as registered for the arms, cannot fail once RB has passed; its negative control CN-C runs a different rule (F1).
3. G0 is an equality test with the registered equation, not a test of H1; its controls never reach the clause that carries H1 (F2).
4. The equation reader and the checker, which are the objects under regression test, do not exist yet (F3).
5. After repair this is an honest regression test of a reader and a counter. It gives no evidence on d beyond the reading of the fibres.

## 1. Findings

**F1 — blocking — RC (arm form) is a table lookup after RB; CN-C does not test it.**
Evidence. g is a function of the character RB designates. The registered relation between the two twists is a shift by
(0, 2), resp. e → 2e (PV2 l. 111, 116). `rt_chars.log`: for 9 of the 9 characters of 𝓛₃ and 4 of the 4 of 𝓛₄, at least
one of the two twists has g = 1. So "g = 1 for at least one twist" is true whenever RB passes, whatever the surface.
Shown on non-candidates with the arm rule (`rt_rules.log`, last block): (K16, K16 twisted by 2), d = −16: RA 21/21 and
21/21, RB e = 1 and e = 2, g = 2 and 1, **RC passes**; (E1m, E1m3), T = [4,2,4]: g = 2 and 1, **RC passes**. CN-C
(PV2 l. 152) computes g on one model only, so it is not the rule applied to the arms. It is also not independent of CB:
once CB has named the forms of level 27, 12, 16, g = 3, 2, 2 follows ("by construction 3|y_p", S08 l. 526).
The twist c = 3 is the choice for which failure is impossible: with c = 2 the pair (E1m, E1m4), a₆ → 4a₆, gives g = 2
and 3 (`rt_rules.log`). The sentence "avec deux tordues, l'issue « non décidée » n'existe plus" (PV2 l. 118) is this fact.
Repair. Register RC as a **record**, not a rule: g(M), g(M′), and S08 Observation 18 applied to each model: "N divides gcd(g(M), g(M′))
under H0–H3". Remove "RC écarte |d| ≠ |d_K|" (PV2 l. 48) and column (b) of the RC row: what excludes |d| ≠ |d_K| is G0
with S08 Observation 18, and G0 is a reading of the fibres. Relabel CN-C "lookup after CB". Register the two pairs above
as the demonstration that counts and two twists pass on d = −16 and on T = [4,2,4].

**F2 — blocking — G0 is a whitelist of two equations; nothing controls the H1 clause; no code.**
Evidence. Short Weierstrass form, K3 weights and the registered signature force a₄ = 0, a₆ = k·t⁵(t+1)²; the rationality
clause forces k = −c². G0 therefore accepts exactly the cubic twists of the printed equation (X₄: X_δ with δ a square).
It rejects K12, K16, K27, where H1 holds, for the same reason it rejects E1m3, where H1 fails: another signature.
"G0 rejette" in CN-E and CL-H1 is forced by how E1, E1m, E1m3 were built (exponents changed). The rationality clause,
the only part that speaks of H1, is reached by no §5 control on the X₃ side; on the X₄ side only by N4′, at execution.
No function G0 exists in `pid2/*.sage` (grep "G0": no hit); "B : … rejet" (PV2 l. 109) is the author's reading of three
printed signatures. G0 cannot have a positive control outside the candidates. Its result on the four arm models is
already in the protocol (PV2 l. 66, by hand).
So the E1m3 hole is closed only in the sense that every equation other than the registered one is refused. The class of
holes is wider than one example: 7 of the 9 twists of E1m by 2ᵃ3ᵇ have g = 1 (E1m carries (1,0), and its twists reach
all nine characters: `rt_rules.log`, E1m3, E1m4, E1m36); on the ℚ(i) side K16 twisted by 2 is one, and the protocol has none.
Repair, one of two. (a) Say it: "G0 = equality with the registered equation up to c², resp. δ a square. H1 rests on a
reading: for M₃ and M₃′, x = (t+1)x₁, y = (t+1)y₁ gives y₁² = −c²t⁵ at t = −1, a square (C, three lines; S08 omits the
proof, l. 757–758); for M₄, S08 l. 740–745 (L). No control." (b) Replace G0 by a general fibre-rationality gate, coded,
with controls on both sides: accept K12, K16, the d = −11 model; refuse K12 twisted by −1, K16 twisted by 2, E1m, E1m3,
each for the rationality reason. (b) uses splitting data per fibre: T0 must rule on ledger item 10 first. Not prototyped here.

**F3 — blocking — the reader and the checker do not exist; "parsées, jamais tapées" is not possible as written.**
Evidence. S08 `paper.txt` l. 752 is `X:     y 2 = x3 − t5 (t + 1)2` and l. 729 is `y 2 = x3 − t3 (t − 1)2 x`: exponents
are flattened. A reader needs a rule ("a digit after a variable or a bracket is an exponent") that the protocol does not
state; the quoted equations in PV2 l. 62 are retyped with superscripts. The one printed control equation, K27 (l. 684–686),
is unusable in the text layer and was read from the page image (PV2 l. 137). No reader, no arm checker, no `checker_sha`
exist. RB "as registered" (calibrate, then predict) is not what `controls2.sage` l. 106 does (it matches all primes
against all characters; same outcome, other code). The author's scripts sit in a job tmp directory, outside the
repository, unpinned (sha256 prefixes today: `controls.sage` eac30ea3, `controls2.sage` dbf535c2, `controls_lib.sage`
539618a8). Five reported numbers exist on stdout only: the g table, the two separations, "0 sur 21", "21 sur 21" (old R2).
Repair. Write and commit the checker (reader with its stated rule, G0, 𝒫, S_p, RA, RB as registered, g); pin its hash;
run the §5 controls through it; then have the code read adversarially. Add a reader control on a printed non-candidate
line of the same file: S08 l. 670 (d = −11). I typed it and ran it (`rt_struct.log`): signature three (0,0,1), one
(0,0,11), one (4,5,10); S_p = −1, 35, −37, −25, 50, −70 at p = 5, 23, 31, 37, 47, 53, equal to S05 Table 1 row 11
(l. 704); S_p = 0 at the inert 7, 13, 17, 19, 29, on a model with no fibrewise symmetry. It also adds a third field.

**F4 — repair — the second twist and N4′ are count identities.** `rt_rules.log`: for E1m → E1m3, E1m4, E1m36 the
twisted S_p lies, at 21 of 21 split primes each, in the three-element set {S, (−S ± 3·n_p·X_p)/2}, X_p = √(2p + S_p),
fixed by the untwisted S_p; and K16 twisted by 2 equals (2/p)·S_p(K16) at 44 of 44 primes. Same mechanism for N4′
(my reading, not run): S(X₂) = 2 Re(χ̄₄(2)·z_p), so at p ≡ 5 mod 8, S(X₂)² = 4p² − S(M₄)². Each arm yields **one**
independent sequence of 21 integers. Repair: PV2 l. 165 and l. 182 should say "re-read up to a choice of root of unity".

**F5 — repair — what is known before the tag is under-declared.** (i) G0 and the 𝒫 filter are already evaluated, by
hand, on the four arm models (PV2 l. 66, l. 78). Whether that is "a computation on the candidates" under `SELECTOR.md`
l. 216–217 is T0's call; RB F8 and F3 did the same kind of algebra. (ii) S06 Theorem 8.1 (l. 600–601) with S08 Remark 27
(l. 760–763) puts in print every sequence the X₃ arm can return: ψ_f ⊗ (d/·)₃. For X₄, S08 Lemma 17 (ii) and Lemma 25,
with bad reduction at 2 only (Δ = 64·t⁹(t−1)⁶), leave e ∈ {1, 2}; e = 3, 6 of 𝓛₄ cannot occur. Both arms' verdicts are
forced; the unknown is a label (one of 9, one of 2) that PV2 l. 177 forbids to read. (iii) PV2 l. 51–54 evaluates RA and RC
on printed traces of two ℚ-models of X₃. Repair: extend "Connu d'avance" to RA and RB on both arms, and to G0.

**F6 — repair — undeclared asymmetries.** CL-H1 exists on the X₃ side only (K16 twisted by 2 is the ℚ(i) analogue).
The H1 clause of G0 is exercised at execution on X₄ (N4′) and never on X₃. RA has different power: on the ℚ(i) side
every quadratic twist passes RA (e = 7 and e = −1: 21/21, `rt_chars.log`), on the ℚ(√−3) side quadratic twists fail
(−1, 2, −2: 9, 10, 8 of 21). 𝓛₃ has 9 reachable members, 𝓛₄ has 2 of 4. P1, P2 are X₃-only (declared).

**F7 — repair — sentences that say more than is checked.** PV2 l. 48 and l. 118 (F1). PV2 l. 71 "jamais tapées" (F3).
PV2 l. 109 tier B for G0 (F2). PV2 l. 228: "minimal level" is said of Table 2, weight 4 (S05 l. 696–698); Table 1 is a
list "up to twisting" (S05 l. 29, l. 680–683), and the level-12 form is the cubic twist of row 27 by a character of 2
(`rt_chars.log`: Sage's level-12 newform equals a_p(y² = x³ + 64)² − 2p at 21 of 21 primes). That closes the item.
PV2 l. 154 "Seul G0 rejette les trois": forced (F2).

**F8 — note.** K12 and E1m have the same S_p at all 43 common primes (`rt_rules.log`), with T = [2,0,6] (SZ no. 324,
l. 1078; H1 holds) and T = [4,2,4] (SZ no. 323, l. 1077; no model of rank 20 over ℚ, S08 Lemma 22). CB and CL-H1 share data.
**F9 — note.** `derive_k12.sage` is headed "[2,3,III,IV]" and its output (re-run on a copy) has three solutions,
u = 1/2, 4/3, −4; only u = −4 has two multiplicative fibres. K12 is that solution scaled by λ² = 2 and twisted by t;
these three steps are in no script. K12 is confirmed all the same (§3).
**F10 — note.** 𝒫 is defined for the arms only; the controls silently drop p = 5 (K12) and p = 7 (NC3). The two primes
of 𝒫₀ carry no RB information: all 3 × 3 RA-admissible pairs at (7, 13), and all 2 × 2 at (5, 13), are in the lists
(`rt_chars.log`). RB's content is the 19 other split primes.
**F11 — note.** S08 table row d = −3 (l. 649; page image: "[1³, 3, 12*], ℤ/4") is a misprint by arithmetic:
det(A₂ ⊕ D₁₆)/16 = 12/16 is not an integer; "[1³, 12, 3*]" gives 48/16 = 3 and is S06's model (l. 104–115). Not used.
Quoting that string (PV2 l. 229) attaches a fibre configuration to X₃ in a repository document: ledger item 10, T0's call.
**F12 — note.** H2. Shi l. 362–369: the torsion of the cokernel is p-primary and the index divides disc NS. A failure
at p ≥ 5 would need p | d, excluded by d ∈ {−3, −12, −27}, {−4, −16}; but that list is itself proved with "almost all p"
(S08 l. 314). The protocol is honest that L12 l. 451–453 is second hand.

## 2. Can it fail?

| Item | Can fail on a wrong input? | Evidence |
|---|---|---|
| G0 | yes, on any equation other than the registered one up to c² / δ square; accepts no non-candidate; not an H1 test | F2 |
| RA | yes: NC1 1/21, NC3 1/21, E1 9/21, K12 twisted by −1 9/21. Blind to every quadratic twist on the ℚ(i) side. After G0: forced by S08 Lemma 17 | `rt_rules.log`, `rt_chars.log` |
| RB | yes on non-CM, on a quadratic twist (ℚ(√−3)), on ramification outside {2, 3}. Calibration cannot fail after RA. Passes for any d: K27, K12, E1m, E1m3, E1m4, E1m36, K16, K16 twisted by 2 | `rt_rules.log`; F10 |
| RC (arm form) | **no**, given RB | F1 |
| CP-27 | yes: 0/21 without the −p term; 21/21 with it; equals Sage's level-27 newform | `rt_rules.log`, `rt_chars.log` |
| CP-16 | yes (derived equation); 21/21; equals Sage's level-16 newform | same |
| CB | yes at first run; a deterministic re-run afterwards | — |
| CN-C | only if CB fails (g is a function of the character) | F1 |
| CN-A | yes; it tests "not CM" only | NC1, NC3: 1/21 |
| CN-E | G0 part forced by construction; RA part yes (E1 = (−1/p)·E1m, 44/44) | `rt_rules.log` |
| CL-H1 | G0 part forced by construction; the count part is the informative one | F2 |
| P1, P2 | yes (reader, long-form counter); X₃ only; at execution | not run |
| N4′ | G0 part yes (the one control of the H1 clause); RA part forced by identity | F4 |

## 3. Verified as sound

- **Counts.** All nine control surfaces recounted with other code: identical to `controls_counts.json` and
  `controls2_counts.json` at every good prime (44, or 43 for K12 and NC3); same excluded primes (`rt_rules.log`).
- **Rules on controls.** RA, RB (as registered), g and the inert zeros reproduce `controls_rules.json` line by line;
  "0 sur 21" (K27 without −p) and "21 sur 21" (E1, old R2 set) reproduced.
- **Character tables.** Nine distinct sequences, g = 3, 2, and 1 seven times; four sequences on the ℚ(i) side, g = 2
  for e = 1; {7, 13} and {5, 13} separate. S05 rows 27 and 16 equal Sage's newforms at the printed primes.
- **K12.** Signature (0,0,2), (0,0,3), (3,5,9), (4,5,10); SZ no. 324 (l. 1078): MW = (0), T = [2,0,6], primitive, d = −12.
  Fibre at t = 1: (x − 3)²(x + 6), slopes ±3: split. Traces equal Sage's level-12 newform (S08 Remark 21).
- **K16.** ℚ(t)-isomorphic to the base change b = −t²/(16(t² − 1)) of y² + xy − by = x³ − bx²; (0,0) of order 4;
  torsion ℤ/4 at t = 2, 3, 5, 7; tangent cone y(y − 4x) at t = 0; SZ no. 121 (l. 837): ℤ/4, T = [2,0,8], d = −16.
- **K27.** Equation as on the page image (`pid2/img/s08-12.png`). E1 family: SZ no. 323, (0), [4,2,4].
- **RC is stated correctly as a sufficient condition.** S08 (17) and Observation 18 read: n_p = N·M_p in both
  normalisations; "three outcomes on one model" agrees with S08 l. 524–527 and Remark 27.
- **Completeness of 𝓛₃ for cubic twists** unramified outside {2, 3}: K(∛c), c ∈ ⟨2, 3⟩ modulo cubes: 8 + 1 (my reading).
- **H1 for M₃, M₃′, M₄, M₄′** by hand (F2 (a)); Sh → M₃ change of variable; both registered signatures.
- **Citations opened (31 line ranges), all say what the protocol says** except the one in F7: S08 l. 43–45, 314, 391, 472–501,
  491–493, 508–527, 577–582, 596–621, 647–663, 665–667, 673–678, 680–698, 726–733, 738–745, 749–758; S06 l. 139–140,
  156–162, 590–591, 597–598; S05 l. 706, 710; L12 l. 451–453; Shi l. 368–369; SZ l. 1027, 1051; Sh l. 79, 936–951;
  `SELECTOR.md` l. 77–95, 216–217; v3 l. 236–239; RB l. 32–64. PDF sha256 `e77f7cd8…2295` matches.
- **No arm model in the author's scripts** (grep on both printed right-hand sides: no hit).

## 4. Could not decide

- Whether hand evaluation of G0 on the arm equations before the tag is within `SELECTOR.md` §4 (F5). T0.
- Whether a general fibre-rationality gate (F2 (b)) is compatible with ledger item 10. T0.
- Elsenhans–Jahnel's statement itself: not on disk. I recall "torsion-free cokernel for p > 2"; not checked.
- S08 Lemma 26 in the direction "every rank-20 model is a cubic twist of M₃" (proof omitted). Not needed by the rules.
- The identity behind N4′ (F4): derived, not run, since the only extremal model with j = 1728 is M₄ itself.
- Which character M₃ and M₄ carry: not computed, by the hard limit. No finding depends on it.
- Whether 44 primes are enough against an error nobody imagined: same answer as the author's.

Generated-by: Claude (Fable 5.2), subagent (adversarial review) | Verified-by: none | Reviewed-by: T0 N
