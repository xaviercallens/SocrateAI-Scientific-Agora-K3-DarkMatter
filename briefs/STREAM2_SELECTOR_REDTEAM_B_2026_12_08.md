# REDTEAM B — adversarial review of the designs in the selector proposal v2

**Date:** 2026-12-08 · **Reviewed:** `briefs/STREAM2_SELECTOR_PROPOSAL_V2_2026_12_08.md` §3, §4, §5, §6, §8 decision 5,
and `briefs/STREAM2_SELECTOR_R2_ARITHMETIC_IDENTIFICATION_2026_12_08.md` §2–§4, in worktree
`~/K3-DarkMatter-wt-selector-v2`.
**Method:** reasoning from the printed equations and the cited source texts. **No point count was run on any surface, and
the protocol was not run.** The only script executed (`/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/redteam_b_scratch/arith.py`, outside the repository) evaluates printed
closed formulas (Schütt 0804.1558v3 eq. (9), (14)) on integers; it touches no surface. Nothing in the repository was edited.

Abbreviations: W₃ = A3 = Shioda F⁽¹⁾₀,₁, W₄ = A4 = Shioda F⁽¹⁾₁,₀, B3/B4 = Schütt Lemma 26/25, E3/E4 = Takatsu sextics,
C3 = Schütt math/0605560 eq. (3). `ES` = 0809.0830v4, `S08` = 0804.1558v3, `S06` = math/0605560v3, `S05` = math/0511228v5,
`Sh` = `docs/literature/shioda_2007_mpim_137_k3_sphere_packings.txt`. Line numbers are those of the `paper.txt` files.

---

## 0. Verdict in five lines

1. The statistic S_p is sound **on the six arm models**, but the claim as written lacks its hypotheses, and those
   hypotheses fail on every surface proposed for the blindness control B1. As designed, B1 fails where the note says it
   must pass, so by the note's own verdict rule P-ID returns "inconclusive" on both arms with certainty.
2. Control N4 is inverted on the X₄ side: a quadratic twist of B4 passes R4 by the very lemma cited.
3. Rule R1 cannot fail on any of the six arm models: it holds by a two-line symmetry of the character sum, for
   positive-dimensional families that include non-CM surfaces.
4. R1–R3 together test one proposition only ("the motive is the weight-3 CM motive of K, some twist, some
   discriminant d_K·m²"). For a correctly transcribed Shioda model the pass is forced by theorem. P-ID is a regression
   test of an equation parser, and it is blind to the transcription errors that stay inside the CM-by-K class.
5. The §3 classification, the §5 screen clause (b) and the decision-5 checker are each either undecidable as written
   or a test whose outcome is already printed.

---

## 1. Derivation: what S_p = N_W(p) − (p+1)² is

**Setting.** W → P¹ a Weierstrass fibration over ℚ, X its minimal resolution, a K3 surface. Let p be a prime that is
*good for the fibration*: W mod p is a Weierstrass fibration, minimal at every place of P¹ over F̄_p (the place at
infinity included), with the same singular fibres as in characteristic 0 (same vanishing orders of c₄, c₆, Δ at the same
number of geometric points). Then X_p, the resolution of W_p, is the good reduction of X.

**Step 1, fibre by fibre.** For v ∈ P¹(F_p), let X_v be the Kodaira fibre and W_v the Weierstrass cubic. For any
connected curve whose components are rational curves, #(F_p-points) = 1 − Tr(Frob | H¹) + p·(number of Frobenius-fixed
components). H¹ of X_v and of W_v are the same Frobenius module (rank 1 with eigenvalue ε_v = ±1 in the multiplicative
case, split or non-split; rank 0 in the additive case; H¹ of the smooth cubic otherwise), because X_v → W_v contracts
trees of rational curves. Hence

    #X_v(F_p) − #W_v(F_p) = p · c_v,   c_v := number of Frobenius-fixed components of X_v not meeting the zero section.

Fibres over non-rational points of P¹ contribute to neither count. So, exactly,

    N_W(p) = #X_p(F_p) − p · c_p,   c_p := Σ_{v ∈ P¹(F_p)} c_v = Tr(Frob_p | span of all non-identity fibre components)

(the trace of a permutation representation is its number of fixed points; components over conjugate points, or conjugate
components inside one fibre, contribute 0 to both sides).

**Step 2, Lefschetz on X_p.** #X_p(F_p) = 1 + p² + Tr(Frob_p | H²). Write Triv for the trivial lattice (zero section,
fibre class, non-identity components). Frobenius has trace p·(2 + c_p) on Triv ⊗ ℚ_ℓ(−1). Therefore

    S_p = N_W(p) − (p+1)² = Tr(Frob_p | Triv^⊥ ⊂ H²_ét(X̄_p, ℚ_ℓ)) = − Σ_{v ∈ P¹(F_p)} a_v(p),

with a_v = p + 1 − #W_v(F_p) (so a_v = ε_v for a nodal fibre, 0 for a cuspidal one).

**Step 3, Shioda–Tate.** NS ⊗ ℚ = Triv ⊗ ℚ ⊕ (MW ⊗ ℚ) as Galois modules, with MW the Mordell–Weil group over ℚ̄(t).
Hence, for p good for the fibration,

    **S_p = t_p + p · Tr(Frob_p | MW(X_ℚ̄) ⊗ ℚ)**,   t_p := Tr(Frob_p | T_ℓ), T_ℓ of dimension 22 − ρ(X_ℚ̄).

**Consequences.**
- S_p = t_p **if and only if** Tr(Frob_p | MW ⊗ ℚ) = 0; in particular when the **geometric** Mordell–Weil rank is 0
  (rank of Triv = ρ). Finiteness of MW over ℚ(t) is not enough.
- The identity does **not** depend on how Frobenius permutes fibre components, on fibre types, on split versus
  non-split multiplicative fibres, on torsion sections, or on the Picard rank over ℚ. All of that cancels between
  Step 1 and Step 2. So R2's worry G4 ("Picard rank 19 over ℚ") is irrelevant to S_p.
- With geometric MW rank r > 0 the correction is p times the trace of a finite-image Galois representation of dimension
  r: for r = 1 it is ±p (the quadratic character of the field of definition of the section); at a prime that splits
  completely in the field of definition of MW it is r·p.
- At a prime not good for the fibration (fibres collide mod p, or the model stops being minimal), Triv(X_p) is larger
  than the specialisation of Triv(X) and S_p = t_p − p·(trace on the new components). Such primes must be excluded
  explicitly; they are not only the primes of bad reduction of X.
- At an inert prime of a CM surface with geometric MW rank 0 and unchanged fibre configuration, the two extra algebraic
  classes of the supersingular reduction are sections of X_p (ES l. 889–895), they stay in Triv^⊥, and S_p = p − p = 0.
  So R1 is not falsified by the supersingular jump.

**Same derivation for the double planes.** For w² = f₆ with ADE singularities, #Y(F_p) = p² + p + 1 + S′_p and
#X_p = #Y + p·e_p (e_p = Frobenius-fixed exceptional curves), so S′_p = Tr(Frob_p | ⟨h, exceptional curves⟩^⊥). It is
t_p exactly when h and the exceptional curves span NS ⊗ ℚ. For E3 (one D₄ and three A₅, Takatsu l. 464–467) and E4
(four triple points and three nodes of six lines) the count is 1 + 19 = 20, so S′_p = t_p of the model w² = +f₆.

**Check against the sources (formula against formula, no count).**
- ES (6) (l. 540) is Lefschetz on the smooth X; (7) (l. 551) is stated "for the right choice of sign in the third
  eigenvalue" (l. 549–550): ES themselves carry a ±p term in a ρ ≥ 19 family. That is Step 3 with r = 1 or a 3-dimensional
  T. They do not print a Weierstrass-model formula.
- Schütt 1202.1066v4 (20) (l. 1018): "#X_p(F_p) = 1 + b_p + h_p + p²", h "encodes the action of Frob on NS". For the
  Fermat quartic (l. 1029–1031) h = 5 + 3χ₋₁ + 6(χ₂ + χ₋₂), which sums to 20: the NS term is p·h. The printed (20) omits
  the factor p; a checker must not parse it literally.
- S06 l. 135–137: "Gal(ℚ̄/ℚ) operates trivially on NS(X). Hence … #X(F_p) = 1 + 20p + tr ρ(Frob_p) + p²", on the smooth
  surface, trivial lattice A₁₁ ⊕ D₇ ⊕ U, |MW| = 4 (l. 96–113). There are 18 non-identity components, all rational, so
  N_W = #X − 18p and S_p = tr ρ. The formula agrees with the way the eleven traces were obtained.

**Status of the claim in R2 §3.3.** Right for A3, A4, B3, B4, C3, and (double-plane version) E3, E4. Stated without
three hypotheses it needs (geometric MW rank 0; prime good for the fibration; minimal model at every place). **Wrong for
every surface listed for B1 and for every CM member of the N3 family other than the two arms** (findings F1, F6).
It is provable, so "validated or refuted by P1" (v2 §4 limit 4) is the wrong status: one model with MW rank 0 cannot
validate the claim, and cannot reveal the correction term.

**Corrected statement to pre-register.** "For a Weierstrass fibration over ℚ with K3 resolution X and a prime p ≥ 5
good for the fibration, S_p := N_W(p) − (p+1)² equals the trace of Frob_p on the orthogonal complement of the trivial
lattice in H², that is t_p + p·Tr(Frob_p | MW(X_ℚ̄) ⊗ ℚ). It equals the transcendental trace t_p when the geometric
Mordell–Weil rank is 0. The rank of the trivial lattice of each model (20 for every arm model) is an input of the
registration, with its source."

---

## 2. Findings

| id | sev. | target | what is wrong | argument / source lines | minimal fix |
|---|---|---|---|---|---|
| F1 | **BLOCKER** | B1 (R2 §3.5; v2 §4 "aveuglement") | Every surface proposed for B1 has geometric MW rank > 0, so S_p ≠ t_p and B1 **fails R2** where the note says it "must pass R1–R3". By the verdict rule (§3.4: "inconclusive if a control does not behave as announced") both arms come out inconclusive; or the failure is read as "P-ID separates −3 from −27", which is false | −27: S08 l. 613–616 print, at the cited lines, "the Mordell–Weil group over ℚ̄ has rank two". −12, −16, Fermat: Sh (1.5), l. 88–92, with h = 2, j₁ = j₂ ∈ {0, 1}: r⁽ⁿ⁾ = 2 + min{4(n−1), 16} − 2n = 2, 4, 6 for n = 2, 3, 4. For the two ℚ(√−3) options the order-3 automorphism makes MW ⊗ ℚ a 1-dimensional K-space, G_K acts by a μ₆-valued character, so at **every** good split prime S_p − t_p ∈ {±p, ±2p}; the six allowed values are pairwise incongruent mod p (a_j ≡ ζʲπ² mod π̄), so S_p is outside the allowed set at every split prime | Take B1 from models of geometric MW rank 0: S08 table §10 (l. 640–650) lists d = −12 and d = −16 with MW = {0} and ℤ/4. Or keep the Shioda models and register the corrected statistic of §1 with the MW term derived in advance. State in the registration the rank of the trivial lattice of every model used |
| F2 | **BLOCKER** | N4 (R2 §3.5) on the X₄ side | "A quadratic twist of B3 or B4 … must fail R4 only." A quadratic twist of B4 **passes** R4. The control cannot fail, so arm X₄ is inconclusive by rule | S08 Lemma 17 (ii), l. 474–476: with Picard rank 20 over ℚ and d_K = −4, "f is a quadratic twist of f_K"; Lemma 25 l. 728–745: such surfaces are exactly the quadratic twists of (19). Arithmetic: a_p = ±2(x² − 4y²) gives 2p − a_p = 16y² or 4x², both 4·square (scratch script, p = 5, 13, 17, 29: both signs pass, ±8xy fail). For d = −3 the three cubic-twist values pass and their negatives fail | N4(X₃): quadratic twist δy² = x³ − t⁵(t+1)², δ a declared non-square. N4(X₄): a **biquadratic** twist X_δ of (19) with δ a declared non-square (S08 l. 737–745). Register that R4 can only fail at split primes where the twist character is non-trivial, and require 𝒫 to contain at least three such primes |
| F3 | MAJOR | R1 on all arm models | R1 cannot fail on W₃, W₄, B3, B4, E3, E4. It is an elementary identity that holds for families containing non-CM surfaces (ρ = 18). Standing rule 1 | (i) y² = x³ + B(t), p ≡ 2 mod 3: x ↦ x³ is a bijection, Σ_x χ(x³ + B) = 0 for every t, so S_p = 0 **for every B** (W₃ = B3). (ii) y² = x³ + A(t)x, p ≡ 3 mod 4: x ↦ −x gives 0 for every A (B4). (iii) W₄: y² = x³ − 3αx + t + 1/t: (x, t) ↦ (−x, −t) changes the sign of the right side, so S_p = 0 for p ≡ 3 mod 4 **for every α**. (iv) E4: the transposition x₀ ↔ x₁ sends f₆ to −f₆. (v) E3: f₆ = Δ·(s³ + Δ) with Δ free of s; sum over s first. Consequence: the note's own example for N2, (α, β) = (0, 2), passes R1 for certain (j₁ = 0, j₂ = −3: not isogenous, ρ = 18) | Say in the registration that R1 is a symmetry check on these models and carries no evidential weight; all discrimination sits at split primes. If a non-trivial R1 is wanted, use a model without a fibrewise symmetry (C3 is one for X₃) |
| F4 | MAJOR | R2 + R3 (and the phrase "admitted twist class") | The allowed set of R2 is the full set of sextic (resp. quartic) twists, so **every** singular K3 over ℚ with CM by K passes R2, and by Livné a twist that fits always exists: R3 always succeeds for such a surface. R1–R3 therefore test one proposition, "CM by K"; "in an admitted twist class" has no content. R3 as written is a fit with an unbounded family: the character family is not enumerated, "character" is not said to be a Hecke character of K (cubic and quartic residue symbols are not Dirichlet characters), n₀ and P_max are free | S05 Prop. 7.1 l. 642–658; S05 l. 179–184; S08 l. 486–499. Size of the family if bad primes are {2, 3}: at most 72 sextic twists by δ = ±2ᵃ3ᵇ (X₃), 32 quartic (X₄), fewer as characters of K (−27 = (√−3)⁶ and −4 = (1+i)⁴ are trivial). A split prime separates 6 (resp. 4) classes: n₀ ≥ 2 to 3 if the evaluation map is injective on 𝒫₀, which can be checked from the character table before any count. Chance pass of a non-CM value at one split prime: 6/(4p+1) (X₃), 4/(4p+1) (X₄): about 21 % at p = 7 and 19 % at p = 5, then negligible in product | Register the finite character list, the proof that 𝒫₀ separates it, n₀ and P_max. Better, replace the fit by a prediction: W₃ and W₄ have Picard rank 20 over ℚ (F8), so S08 Lemma 17 restricts them to cubic (resp. quadratic) twists: allowed set of size 3 (resp. 2), family of 9 (resp. 4 on split primes) characters, fixed by two primes. Delete "admitted twist class" from the question posed |
| F5 | MAJOR | R5 ("two models agree") | No constraint beyond running R1–R3 on the second model: if both pass, their forms differ by an admitted twist automatically. It gives no evidence that the two equations are the same surface (a discriminant-12 or −27 surface would "agree" too). The second model is not a model over ℚ: a sextic "= 0" defines w² = c·f₆ only up to c ∈ ℚ*/squares. S′_p has no positive control (no source prints a trace for a double plane) | Takatsu l. 464–473 print the curves, not the double covers. Torelli (cited as support) is a statement over ℂ | Demote R5 to a record ("twist relating the two models: …"), or fix c = 1 and register the predicted twist relation before counting. Add a double-plane positive control or state that S′_p is uncontrolled |
| F6 | MAJOR | N3 (non-CM neighbour) | The sub-family is right, but the control is forced for **every** rational c ∉ {0, 1}, CM or not, at **every** good prime. It says nothing about CM detection. "Outside the CM values" is not what makes it fail | Sh (1.4) l. 79: (α, β) = (c², 1 − c³) gives α³ = c⁶ = j², β² = (1 − j)² with j₁ = j₂ = c³; c = 0, 1 are the arms. This is Dolgachev's M₁ family. Non-CM c: Triv has rank 19, MW rank 0 (Sh (1.5): r = h − 1 = 0), Triv^⊥ ≅ Sym²H¹(E) up to a quadratic character, S_p = ±(a_p(E)² − p) ≠ 0 since p is not a square. CM c ≠ 0, 1: MW rank 1 (Sh (1.5); S08 l. 628–630 "the Mordell-Weil rank is one"), S_p = t_p ± p ≠ 0. Rational CM values, from the 13 rational CM j-invariants with j/1728 = c³: c ∈ {0, 1, −5/4, 5/3, −8/3, 11/2, −8, 85/4, −80, −440, −53360} (D = −12 and −27 give no rational c) | Relabel N3 "rank-of-trivial-lattice control". Add, as a control of the §1 correction term, one declared CM member with another field (c = −5/4, D = −7): predicted S_p = t_p ± p, and ±p at its inert primes |
| F7 | MAJOR | R4, and v2 §1 row 7 | R4 keeps only "is a square", which every admitted twist passes, and throws away M_p. The note's "cannot separate −3 from −12 or −27, nor −4 from −16 or −64" overstates its source. Observation 18 says the opposite in general: N divides gcd of the y_p, and "if … there was one y_p = 1 resp. ½ occurring, then d = d_K … would follow"; the ambiguity −3 / −27 is printed for the form of level 27 itself | S08 l. 510–527. For d_K = −4: f_K has all y_p even, so d ∈ {−4, −16}; a quadratic twist with a_p = −2(x² − 4y²) at one good split prime has y_p odd and forces d = −4. For d_K = −3: a non-trivial cubic twist has some y_p not divisible by 3 and excludes −27. Hypotheses of (9): Picard rank 20 over ℚ, p good and split, embeddings (5) primitive "for almost all p" (S08 l. 316–322; the exceptional set is not printed) | Register R4′: from 2p − S_p = 12y_p² (resp. 4y_p²) record g = gcd y_p over good split primes and report "N divides g". Then B1 becomes two-sided: a rank-20-over-ℚ surface with N > 1 must show N | g. Reword row 7: "R1–R3 cannot separate …; R4′ can, depending on the twist of the model" |
| F8 | MAJOR | inputs table R2 §3.2; gap G4 | (a) A3 and B3 are the **same equation**: x → x/t², y → y/t³ turns y² = x³ + t + 1/t − 2 into y² = x³ + t⁵(t−1)², and t → −t gives Lemma 26's y² = x³ − t⁵(t+1)². The "rank-20 model" of arm X₃ is the main model; listed as "unverified" in R2 §5. (b) G4 ("Picard rank of A4 over ℚ is 19 because two reducible fibres are conjugate over ℚ(i)") contradicts the equation: Δ(x³ − 3x + c) = 27(4 − c²)·const and 4 − (t + 1/t)² = −(t² − 1)²/t², so the two extra reducible fibres sit at t = ±1, rational points, each with a single non-identity component | Substitution; discriminant of a cubic. With MW trivial, NS(A4) is defined over ℚ, so by S08 Lemma 25 A4 is ℚ-isomorphic to a quadratic twist of B4 | Correct G4. Apply R4/R4′ to W₃ and W₄ directly (the registration must then cite this derivation, since no source prints "rank 20 over ℚ" for A4). The two arms become symmetric again |
| F9 | MAJOR | P3 (Fermat quartic) | Not runnable with the protocol's statistics. The Fermat quartic is neither a Weierstrass model nor a double plane; its count needs the NS correction p·(5 + 3χ₋₁ + 6(χ₂ + χ₋₂)), a third code path that no arm uses. It validates nothing on the X₄ side. Arm X₄ has no positive control | 1202.1066v4 l. 1025–1031 | Drop P3 or name it "quartic counter control, unrelated to the arms". State plainly: no positive control exists for the ℚ(i) side |
| F10 | MAJOR | P-ID verdict (v2 §4) | The pass verdict is forced by theorem for a correctly transcribed Shioda model (Sh Examples 8.1, 8.2 with Livné). It can fail only on a transcription, parsing or code error, and it is blind to errors that stay in the CM-by-K class: any three-fibre model y² = x³ + c·tᵃ(t−1)ᵇ that is K3 is again singular with CM by ℚ(√−3) (three additive fibres force Σ(m_v − 1) = 18). v2 §4 says more than this twice: "dans une classe de torsion admise" and "un contrôle de la chaîne « surface nommée → équation »" | F3, F4; Euler number 24 = Σ e_v with e_v = m_v + 1 for additive fibres | One sentence for the registration: "A pass is evidence that the equation defines a K3 surface whose Frobenius traces off the trivial lattice match, at the listed primes, some twist of the weight-3 CM newform of K; it does not identify the surface among the singular K3 surfaces with CM by K, and it does not link the equation to a cooper family." Call the package a parser regression test |
| F11 | MAJOR | v2 §3, "What the control arm is for" | (a) "shared / differs as a reading of the discriminant / differs otherwise" is not decidable. X₃ and X₄ are fixed up to isomorphism by D (Torelli, class number one), so every intrinsic property is a reading of D and the third bin is empty by theorem; it can only be filled by artefacts of extra choices (twist of a ℚ-model, choice of fibration, partner surface). The last sentence ("would be the first datum not decided by the integers 3 and 4") invites reading such an artefact as a discovery. P-ID itself would produce one: the twist class. (b) No decider and no rule are named. (c) The text contradicts `SELECTOR.md` §3 level 2, where Δ = E(X₃) − E(X₄) and "X₄ is preferred to X₃" is the **failed** verdict: there X₄ does test the rule, against data. (d) UNPAIRED is checkable only for certificates, not for prose ("in the same sentence") | `SELECTOR.md` l. 131–136; F1 dossier l. 42–50 already mixes "not computed" with "has no counterpart" (`v_is_reflective`, the M₇ model) | Define by declared inputs: each certificate lists its candidate-dependent inputs. *shared* = equal values. *differs, function of T only* = the only candidate-dependent input is the Gram matrix of T. *differs, uses further inputs* = anything else, each input named. Split UNPAIRED (counterpart not computed) from NOT-APPLICABLE (counterpart undefined). Scope the paragraph: "outside a registered level-2 campaign". A script can check pairing over certificates carrying `arm`, `checker_sha`, `pair_key`; it cannot check prose |
| F12 | MAJOR | v2 §5, admission screen | (b) is incoherent: a quantity that passes (a) is, for a fixed surface, fixed in advance by the arithmetic whether it is discrete or real-valued (an L-value is). As written (b) rejects the best kind of hypothesis, a parameter-free discrete prediction with a judge (R3 §B2's own gauge-group line), and admits a continuous quantity with no derivation. (c) is not "answered from a pinned source": it is a fact about the loop's register and changes with it. (d): "field" is undefined (number field or physical modulus?), and it overlaps (a): it is the link clause between the variable the source prints and T(X). The status sentence evaluates "(a), (b) and (c)" and is silent on (d). The screen is applied by the proposer before T0 and can only keep level 2 at "inconclusive", which never activates the fallback: a one-sided filter on a criterion T0 decided on 12-07 (it amends D45′ in effect, not only "precedes" it). No log of screened-out hypotheses is required. "71 papers" is a typed number with two possible derivations (43 + 28, 47 + 24) | `SELECTOR.md` l. 83–85, 118–133; R3 §B2 l. 291–311 | (b′) "the quantity is defined on the family, at the arm-P and arm-0 members, and the source prints how it varies there" (this is what level-2 conditions 3 and 4 need). (c′) "names a judge id of REGISTER.md, or states that none exists". (d′) "the variable on which the source prints the dependence is identified in the source with data of T(X)". Add: every screened hypothesis is logged in band with the failing clause; the screen is necessary, not sufficient; T0 may waive it. Present it to T0 as an amendment to level 2 |
| F13 | MAJOR | decision 5 and v2 §6 | A test that cannot fail. Dolgachev **prints** both Picard lattices (l. 1677–1681: U ⊥ E₈ ⊥ E₈ ⊥ A₂ at the orbit of e^{2πi/3}, U ⊥ E₈ ⊥ E₈ ⊥ ⟨−2⟩ ⊥ ⟨−2⟩ at the orbit of i). T is then even, positive definite, of rank 2 and determinant 3 resp. 4, and each determinant has one reduced form: the fact already in the dossier (`most_attractive`, F1 dossier l. 37). Shioda's pinned Examples 8.1 and 8.2 state the same for j₁ = j₂ = 0 and 1, and N3's own family is this family. Period check: for T = U ⊕ ⟨2⟩ and ω_τ = e − τ²f + τv, τ = i gives the algebraic class e − f (square −2) with complement ⟨2⟩ ⊕ ⟨2⟩; τ = e^{2πi/3} gives a class of square −6 with complement A₂. Second defect: "Fricke point at level 1" is undefined, W₁ is the identity on X₀(1); what Dolgachev singles out at n = 1 is the **non-ample** point (l. 1447, 1669–1670) | Dolgachev l. 1616–1681; Sh l. 936–951 | Record it as a derived line (tier B) citing Dolgachev and the reduced-form enumeration, with a negative control where the determinant does not fix the form (determinant 12: two classes). Do not announce "confirms or infirms". Replace "Fricke point" by "non-ample point (Dolgachev)" in §6 |
| F14 | MINOR | N1 | Forced, and it needs no new count: it is the arm's own S_p re-read with the other Legendre symbol. Fails for certain at p = 5 (W₄ under X₃ rules) and p = 7 (W₃ under X₄ rules), because a_p ≠ 0 at every split prime | x² = 4y² and X² = 27Y² are impossible for a prime | Keep as a code control; drop "the most informative" |
| F15 | MINOR | P1 | The printed list contains p = 2, outside 𝒫 (p ≥ 5), and C3 is in long Weierstrass form (a₁ = s²): a Legendre-symbol counter does not apply as is. P1 has MW rank 0 and all components rational, so it cannot exercise the correction term | S06 l. 75, 139–140 | Compare at the ten primes p ≥ 5, or count the long form directly. Add the F6 control for the correction term |
| F16 | MINOR | bad primes | "Computed from the discriminant of the model" is not a definition. Needed: primes where Δ(t) changes its root pattern or the model loses minimality (discriminant of the radical of Δ, resultants, leading coefficients), plus 2, 3. For W₃ and W₄ this gives {2, 3} | §1 | Write the definition; print the list per model before counting |
| F17 | MINOR | gap G3 | Not a discrepancy between sources: formula (14) with D′ = 4 reproduces row 16 of Table 1 (p = 5, 13, 17, 29, 37, 41, 53 → −6, 10, −30, 42, −70, 18, 90) and with D′ = 27 row 27 (p = 7, 13, 19, 31, 37, 43 → −13, −1, 11, −46, 47, −22). "Level D′" is loose wording for d_K = −4 | scratch script on printed formulas; S05 l. 706, 710 | Close G3 with this note |
| F18 | MINOR | "no fibre type is used" (v2 §4; decision 6) | True of the computation, not of its justification: the validity condition of S_p is "rank of the trivial lattice = 20", which is fibre-component data (root-lattice ranks). Allowed under ledger item 10 as practised, but T0 should see it | §1 | Say "no fibre type; root-lattice ranks are used as a validity condition" |

---

## 3. Point 8: every item that is a test that cannot fail (or a control that cannot do what is announced)

1. **R1** on W₃, W₄, B3, B4, E3, E4: holds by symmetry for any B(t), A(t), α (F3).
2. **N1**: cannot pass; same counts re-read (F14).
3. **N3**: cannot pass for any c ∉ {0, 1}, CM or not (F6).
4. **N4 on B4**: cannot fail (F2).
5. **R5**: cannot fail once each model passes R1–R3 (F5).
6. **R3**, for any true singular K3 over ℚ: a fitting twist exists by theorem (F4). With R2, the whole arm verdict is
   forced for a correctly transcribed model (F10).
7. **B1**: designed as a control that must pass; as specified it must fail (F1).
8. **P3**: cannot be run with the protocol's statistics (F9).
9. **The decision-5 checker**: outcome printed in the source it reads (F13).
10. **The bin "differs otherwise"** of §3: empty by Torelli for intrinsic properties (F11).
11. **The admission screen today**: with no judge registered beyond (w₀, w_a) and ledger items 4 and 14, clauses (c) and
    (d) fail for everything; the screen is at present a constant function (F12).

Real tests in the design: R2 at split primes against non-CM errors (N2 would fail there, not at R1); R4 against the
wrong twist on a rank-20-over-ℚ model, once N4 is repaired; P1 and P2 as code controls.

---

## 4. Verified as sound

- S_p = t_p on A3, A4, B3, B4, C3, and S′_p = t_p on E3, E4 (derivation of §1; trivial-lattice ranks from the printed
  equations).
- The N3 sub-family (c², 1 − c³) is j₁ = j₂ = c³ and contains both arms (Sh (1.4)).
- R4 quotes (9) correctly and restricts it to rank 20 over ℚ; integrality is right for d = −3 and d = −4.
- R2's allowed sets are the printed ones (S08 l. 486–499); the eleven traces of S06 match row 27; formula (14) matches
  rows 16 and 27.
- B1's premise is right for R1–R3 in principle (S05 Prop. 7.1): a CM-by-K surface of discriminant d_K·m² passes them,
  provided the statistic really is t_p.
- The note's own limits 1–3 of §4 (literature asymmetry, G2, weakness of N3) are correctly stated, and "P-ID is not a
  selection test" is right.
- Dolgachev's two Picard lattices are printed as R1 says.

## 5. Could not decide without computing, or without a source not on disk

- Which cubic twist W₃ = B3 carries, and which quadratic twist W₄ and B4 carry: this decides whether R4′ pins d = −3
  (resp. −4) or leaves {−3, −27} (resp. {−4, −16}). It is a Jacobi-sum evaluation, deliberately not done.
- The twist class of Takatsu's double planes w² = +f₆ relative to W_S.
- How fast N2-type wrong models fail R2 at small primes.
- The star placement in the d = −3 row of S08's table §10 (R2 reports an incoherence; the text layer is ambiguous
  between [1³, 3, 12*] and [1³, 12, 3*], and the second would match S06 and Shimada–Zhang no. 166). Needs the page image.
- Primitivity of NS(X) → NS(X_p) at each p ≥ 5 (needed by R4 at every prime, printed only "for almost all p"). I recall
  a theorem of Elsenhans–Jahnel giving it for p > 2; not in the corpus, not checked.
- T_ℓ(X_c) ≅ Sym²H¹(E) ⊗ (quadratic character) for the non-CM neighbour: derived from the Shioda–Inose structure, not
  read in a source. The weaker source-free statement (a 3-dimensional orthogonal piece has an eigenvalue ±p, so S_p = 0
  needs a supersingular prime) gives the same practical conclusion.

*Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: derivations by hand; source lines re-read in the
`paper.txt` files and the pinned texts; arithmetic on printed formulas by `redteam_b_scratch/arith.py`; no point count,
no protocol run, no repository edit; producer = verifier | Reviewed-by: T0 N*
