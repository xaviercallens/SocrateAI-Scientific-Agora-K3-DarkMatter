# WP-KK7 — the orientifold frame: which lattice, which units (2026-11-29)

Status: under D36′, recorded in D42′. **A record, not a gate; never scored.** It answers WP-KK4 §4 ("the orientifold frame:
recorded, not normalized"). Checker `checkers/check_KK7_orientifold_frame_lattice.py`, certificate
`data/certificates/KK7_ORIENTIFOLD_FRAME_LATTICE.json`, controls `checkers/test_KK7_orientifold_frame_lattice_controls.py` (7).

**Tier.** B for the lattice arithmetic; L for its inputs; **the factor 2 below is stated in no source that was read** — it is a
computation (first done by hand by a reading agent, re-derived by the orchestrator, then machine-checked). Every physical
reading is Tier C.

## 1. Inputs (Tier L)

- Sen, hep-th/9605150, pp.15–16 (re-read): in the orientifold limit the type IIB axio-dilaton "gets mapped to the Kahler modulus
  of the heterotic string theory on T²"; the SO(32) heterotic string carries the Wilson lines U₈ = diag(−I₈, −I₈, I₈, I₈),
  U₉ = diag(−I₈, I₈, −I₈, I₈) (eq. (3.18)), i.e. the shifts A₈ = (½⁸, 0⁸), A₉ = (½⁴, 0⁴, ½⁴, 0⁴) of the Cartan torus.
- Aspinwall–Kallosh p.11 (re-read): for S₂ = Km(C×C′) the axio-dilaton is the modulus of C′ and the base is C/ℤ₂.
- The Narain lattice Γ₂,₁₈ = U⊕U⊕Γ₁₆(−1) and the standard positive plane with Wilson lines,
  u_i = ε_i + (E_ij + ½A_i·A_j)ε^j + A_i, E = G + B. The checker verifies u_i·u_k = 2G_ik; the parametrization is literature.
- Read by the agent only: Braun–Kimura–Watari p.61 and p.64 ("T_X^{ρ=18} = U[2]⊕U[2]" for the Kummer frame), and
  Lüst–Mayr–Reffert–Stieberger hep-th/0501139 (the orientifold-point period basis "does not span the integral lattice").

## 2. Computation (exact)

1. The lattice vectors of norm −2 orthogonal to the plane for every E are exactly 96 and form D₄⁴: the roots of SO(8)⁴.
2. Their orthogonal complement is N = {n ∈ ℤ², (w⁸, w⁹) ∈ (2ℤ)², q = w⁸A₈ + w⁹A₉}; odd windings drop out because w⁸A₈ + w⁹A₉
   is then not in Γ₁₆.
3. N has a basis with Gram matrix U(2)⊕U(2).
4. In N(½) ≅ U⊕U the plane is the standard Narain plane of a Γ₂,₂ with E_eff = 2E + ((0, 1), (−1, 0)). Hence
   **G_eff = 2G, B_eff = 2B + 1, U_eff = U, T_eff = 2T + 1 ≅ 2T.**

Controls: without Wilson lines the roots are the 480 of D₁₆ and all windings are allowed; with one Wilson line there are 224
roots (D₈²); the shift by 1 and the factor 2 are each shown to be forced.

## 3. Reading

- The SO(8)⁴-neutral charges form a Γ₂,₂ whose self-dual point is T_eff = i. In the conventional units of the physical torus,
  T = (B + i√det G), that is T ≅ i/2: the physical torus has half the self-dual area.
- A Kummer surface has T_X = 2R with R = T(C×C′), and T_X ⊂ N ≅ U(2)⊕U(2). So R is the positive-plane lattice of the neutral
  Γ₂,₂, and (τ_C, τ_C′) are its (U_eff, T_eff) up to duality and exchange. **The "orientifold-frame record" of WP-KK4 — tr H
  over the products of R — is the generalized-metric trace of the neutral Γ₂,₂.** It is no longer "unnormalized"; it is
  normalized to the neutral lattice, by a computation and not by a quoted statement.
- That the heterotic complex structure is τ_C is an inference; no source read states it.

## 4. Which surface sits at the self-dual point depends on the frame

The Narain point τ = ρ = i always has positive-plane lattice R = (1, 0, 1). The K3 surface attached to it is not the same in
the two frames:

| Frame | lattice of the torus sector | surface at the self-dual point |
|---|---|---|
| both E₈ unbroken, no Wilson lines (Braun–Kimura–Watari eq. (95); WP-KK3) | T_X = R | T_X = ⟨2⟩⊕⟨2⟩ — not a Kummer surface |
| SO(8)⁴ Wilson lines, neutral lattice (Sen; this note) | T_X = 2R | T_X = ⟨4⟩⊕⟨4⟩ = Km(E_i×E_i) |

So "the bound is saturated only for ⟨2⟩⊕⟨2⟩" (WP-KK3, WP-KK4) is a statement **in the first frame**. In the orientifold frame
the surface whose neutral torus sector is self-dual is Km(E_i×E_i). WP-KK4's orientifold record already lists it (R = (1,0,1),
value 4). No frame is preferred by anything in this repository. *(A third identification, from the reading agent and not
checked here: the "square self-dual torus with Wilson lines" example of Görlich–Kachru–Tripathy–Trivedi would be
T_X = ⟨8⟩⊕⟨8⟩ = Km(E_i×E_{2i}), the same construction in the bare units T = i.)*

## 5. What this does not do

It does not treat the full Γ₂,₁₈ generalized metric, only its neutral rank-4 block. The dictionary is the fluxless one, as in
WP-KK3. Nothing is selected, and nothing here is an observable. F5b is not lifted.

*Generated-by: Claude (Fable 5.2) with one reading agent, Stream 2, 2026-11-29 | Verified-by: orchestrator re-derivation;
`check_KK7_orientifold_frame_lattice.py` and its controls | Reviewed-by: N*
