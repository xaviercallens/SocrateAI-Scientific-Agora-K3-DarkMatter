/-
Charge bookkeeping for mirror-electron stability (Lean 4 core, no Mathlib).
Units: 3 x mirror electric charge. e' = -3, nu' = 0, u' = 2, d' = -1.
A scalar S of charge N (3N in these units) gets a vev; operators contain a copies of S and b of S*.
SCOPE: arithmetic of charges only. No dynamics, no chirality, no spectrum, no cosmology.
-/
namespace MirrorElectron

/-- After S gets a vev, the other fields of an operator may carry total charge q iff q is compensated by S. -/
def Allowed (N q : Int) : Prop := ∃ a b : Int, 0 ≤ a ∧ 0 ≤ b ∧ q + (3 * N) * (a - b) = 0

/-- N = 1 (the field eta' of arXiv:2502.14981): e' -> neutral states is allowed by charge. -/
theorem charge1_opens_decay : Allowed 1 (-3) := ⟨1, 0, by decide, by decide, by decide⟩

/-- N = 2: whatever final state of TOTAL charge S with S % 6 = 0, e' cannot decay to it, in any dimension. -/
theorem charge2_closes_decay (S : Int) (hS : S % 6 = 0) : ¬ Allowed 2 (-3 - S) := by
  rintro ⟨a, b, _, _, h⟩; omega

/-- N = 2 still allows a pair e' e' to disappear into the vacuum by charge alone. -/
theorem charge2_allows_pair : Allowed 2 (-6) := ⟨1, 0, by decide, by decide, by decide⟩

/-- Lepton number modulo 4 (Phi carries -2, S carries 0). l: other fields; c, d: copies of Phi, Phi*. -/
def LeptonOK (l c d : Int) : Prop := (l - 2 * (c - d)) % 4 = 0

/-- e' e' with no Phi is forbidden: no Majorana mass once the Phi condensate is gone. -/
theorem no_majorana_without_Phi : ¬ LeptonOK 2 0 0 := by unfold LeptonOK; decide

/-- One Phi is enough to allow it: the statement above is NOT true to all orders with Phi. -/
theorem majorana_with_one_Phi : LeptonOK 2 1 0 := by unfold LeptonOK; decide

/-- Exactly odd net powers of Phi open the channel. -/
theorem majorana_iff_odd_Phi (c d : Int) : LeptonOK 2 c d ↔ (c - d) % 2 = 1 := by
  unfold LeptonOK; omega

/-- Odd total charge final states stay allowed: the hypothesis on S is needed (spectrum input). -/
theorem odd_final_state_allowed : Allowed 2 (-3 - (-3)) := ⟨0, 0, by decide, by decide, by decide⟩

end MirrorElectron
#print axioms MirrorElectron.charge2_closes_decay
#print axioms MirrorElectron.majorana_iff_odd_Phi
