# Literature review — product decompositions of singular abelian surfaces, and the Kähler side of K3×K3 (2026-11-29)

Status: a reading of sources (Tier L), requested by T0 ("continue la partie mathématique avec de la littérature review"),
recorded under D38′ of `T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`. Two reading agents read the PDFs as page images; the
orchestrator then re-read the four load-bearing statements itself (marked **[re-read]**). Sources are pinned in
`docs/literature/MANIFEST.md` (addendum of this date). Page numbers are printed page numbers. Statements marked *(agent)* were
read by an agent only.

## Part A — which products C×C′ give one singular abelian surface

**A1. The discrepancy of WP-KK2 is settled by a published count.** Laface, *Decompositions of singular abelian surfaces*,
arXiv:1508.02057v3:

- Theorem 6.1, p.26 **[re-read]**: for T(A) = (2n 0; 0 2n), the number of decompositions into a product of two mutually
  isogenous CM curves, up to isomorphism of the factors, is δ̃(A) = (1 + 2^{τ(n)−1})·h(O_{K,n}); A is isomorphic to every product
  (E₁, E₂) with [E_i] of conductor f_i, gcd(f₁, f₂) = 1, f₁f₂ = n.
- Theorem 6.2, p.27 **[re-read]**: for T(A) = (2n n; n 2n), δ̃(A) = (2/3)(2 + 2^{τ(n)−1})·h(O_{K,n}), same description.
- δ̃ counts ordered pairs. For (6 0; 0 6) and (8 4; 4 8) both formulas give 4 ordered, hence 2 unordered, decompositions: the
  WP-KK2 values. For (12 6; 6 12) they give 8 ordered, 4 unordered; WP-KK2 reports 3 because it identifies a pair with its
  complex conjugate, and two of the four are conjugate. *(evaluation of the formulas: agent; the WP-KK2 certificate lists the pairs)*
- So Aspinwall–Kallosh's remark (hep-th/0506014 p.12) that no ambiguity occurs in their Table 1 does not hold for the two
  entries (12 0; 0 12) and (16 8; 8 16) when a factorization means a pair of isomorphism classes of curves. A reading under which
  it holds: counting only the **pair of conductors**. Every Kummer half in Table 1 has n ∈ {1, 2, 3, 4}, a prime power, so the
  coprime factorization of n is unique; their own example (12 6; 6 12), n = 6, differs in the conductor pair, (1, 6) against
  (2, 3). That reading is an inference; the paper does not state it. *(agent, and consistent with the WP-KK2 certificate)*
- Consequence in A–K's own model: for those two surfaces the second curve — their axio-dilaton — takes two values that are not
  SL(2,ℤ)-equivalent. No later correction was found in the pages of Braun–Kimura–Watari that were read. *(agent)*

**A2. The identity that WP-KK2 asserted is a published statement.** Laface Prop. 4.3, p.18 **[re-read]**: for E, E′ with CM by
orders of conductors f₀, f₀′ in K, f = lcm(f₀, f₀′), d = f/f₀, d′ = f/f₀′, one has [T(E×E′)] = [dQ₀] ∗ [d′Q₀′] = dd′[Q₀ ⊛ Q₀′], forms
of discriminant f²d_K, with ⊛ the generalized Dirichlet composition (ideal multiplication into the class group of the order of
conductor gcd). Hence det T = lcm(f₀, f₀′)²·|d_K|, the identity WP-KK2 checks on every pair. The proof is printed as an outline
(p.19). WP-KK2's second method — T(E₁×E₂) equals the degree form on Hom(Ē₁, E₂), a product of classes and not a quotient — is
the same statement seen from the homomorphism side, verified here on 270 pairs.

**A3. The classical frame.** Shioda–Mitani (1974, not on arXiv, not read), as quoted by Laface §2.3, pp.7–8 *(agent)*:
singular abelian surfaces ↔ proper classes of positive definite (not necessarily primitive) forms, with the standard product
A_Q = E_τ × E_{aτ+b}, τ = (−b + √D)/(2a). Ma, arXiv:0906.0412v1 *(agent)*, counts decompositions by genus and discriminant-group
data; his Example 5.15 lists the non-primitive cases with a unique decomposition, and neither (6 0; 0 6) nor (8 4; 4 8) is among
them. **One item reported by the agent and not re-checked here:** Ma's printed closed formula in Theorem 1.2(4), case n even,
gives 6 for (12 6; 6 12) where his own Prop. 3.11 and Laface give 4. Treat as unverified.

**A4. The same arithmetic in conformal field theory.** Hosono–Lian–Oguiso–Yau, hep-th/0211230v3 *(agent)*: rational toroidal
c = 2 theories Γ(τ, ρ) have left and right lattices given by Gauss products of the classes of τ and ρ (Lemmas 4.6, 5.1,
Summary 5.12). The agent's reading: the same computation as A2, with (τ, ρ) of a torus in place of (E, E′). The paper is about
Narain lattices, not abelian surfaces.

## Part B — the Kähler / metric side of K3×K3

**B1. The G₁ flux fixes no Kähler modulus. Every source read agrees.**

- A–K p.10, p.12, p.17 (read by the orchestrator earlier today): after G₁ flux the complex structures are fixed; "20+1 complex
  moduli unfixed by fluxes"; "at least in the supergravity approximation, one cannot remove all of these Kähler moduli by fluxes".
- Tripathy–Trivedi hep-th/0301139, p.16 *(agent)*: "there are no constraints on g_{zz̄}, so the Kähler modulus of the T² is not
  fixed"; pp.3–4: the overall volume is not lifted, because primitivity is unchanged under J → λJ.
- Braun–Hebecker–Lüdeling–Valandro 0811.2416, pp.9, 13, 17 *(agent)*: the volumes of the two K3 surfaces are flat directions of
  the flux potential; the fibre size is not stabilised by Poincaré-invariant fluxes.
- A–K's "all moduli are fixed" (Theorem 5, pp.13–15) is a **genericity expectation** about M5-instanton terms ("If the
  superpotential is a suitably generic function then we therefore expect…"). No superpotential is computed there, and no value of
  a Kähler modulus is given anywhere in the sources read.
- Non-perturbative results that were found: a potential for the K3 volume (Görlich–Kachru–Tripathy–Trivedi hep-th/0407130,
  eq. (5.7)); instanton sums modular in a **complex-structure** modulus (Berglund–Mayr hep-th/0504058, eq. (5.5)). *(agent)*
  **No published statement was found that a torus Kähler modulus is fixed at a T-duality self-dual value.**

**B2. Through heterotic duality, the flux-fixed complex structure of the elliptic K3 becomes a torus Kähler modulus.** Two
dictionaries, both for the duality **without** flux:

- Sen, hep-th/9605150, p.15 **[re-read]** (orientifold limit, SO(32) heterotic string with Wilson lines to SO(8)⁴): "τ gets
  mapped to the Kahler modulus of the heterotic string theory on T², and hence the S-duality group SL(2,Z) of the orientifold
  theory gets mapped to the SL(2,Z) T-duality symmetry of the SO(32) heterotic string theory compactified on T²."
- Braun–Kimura–Watari 1401.5908, pp.35–36 **[re-read]** (both E8 unbroken): eq. (95) τ_H ↔ τ_X, ρ_H ↔ c τ_X, with ρ_H = (B + iJ)/ℓ_s²
  the complexified Kähler modulus of the heterotic T²; eq. (96) vol(T²)/ℓ_s² = √Q_X/2 and |ρ_H| = √(ac). On p.33 they state the
  duality for F-theory on K3×K3 "(without a four-form background)".
- The two frames attach different pairs (τ, ρ) to one surface; what is frame-independent is T_X.

**B3. What follows for the program, and what was done with it.** The program's Tier A inequality is about torus metrics. Part
B1 says the K3×K3 flux literature fixes none. Part B2 gives, for each attractive K3 surface, a Narain point of the dual
fluxless heterotic torus, so the inequality can be **evaluated** there. That evaluation is WP-KK3
(`briefs/WP_KK3_HETEROTIC_NARAIN_DUAL_SCALE_2026_11_29.md`). It is an evaluation at a point supplied by a dictionary; it is not a
stabilization result, and B1 is the reason it cannot be read as one.

## Corrections to what was assumed before reading

- arXiv:0811.2416 is titled "Fixing D7 Brane Positions by F-Theory Fluxes"; its eqs. (4.17)–(4.19) reproduce one A–K solution
  and conclude that all Kähler moduli are left unfixed there. *(agent)*
- The Bianchi–Collinucci–Martucci instanton papers do not treat K3×K3. *(agent)*
- hep-th/0211230 is about Narain lattices of T², not abelian surfaces. *(agent)*

## Not read

Shioda–Mitani 1974; Kani's papers on products of CM curves; Tripathy–Trivedi §5–§8 (the heterotic duals with flux);
Berglund–Mayr §7; BKW's companion paper and pp.13–14, 48 onward.

*Generated-by: Claude (Fable 5.2) with two general-purpose reading agents, Stream 2, 2026-11-29 | Verified-by: the four
statements marked [re-read], read by the orchestrator as page images; sha256 pins in docs/literature/MANIFEST.md | Reviewed-by: N*
