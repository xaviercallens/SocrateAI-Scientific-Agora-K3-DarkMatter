/-
Regles de selection pour la stabilite de l'electron miroir. Lean 4 sans Mathlib.
Enonce COMPTABLE sur les charges : il ne contient ni dynamique, ni cosmologie.
Charges electriques miroir multipliees par 3 (entieres) : e' = -3, nu' = 0, u' = 2, d' = -1, eta' = +3.
Un operateur : charge q et nombre leptonique l de ses champs autres que eta', puis a facteurs eta' et b facteurs conjugues.
x = nombre leptonique attribue a eta'. L n'est exact que modulo 4 (terme Phi^2 de l'article).
Apres brisure, eta' est remplace par sa valeur moyenne : tout operateur permis agit sur les autres champs.
-/
namespace Miroir

/-- Permis par la charge et par L modulo 4 seulement. -/
def PermisQL (x q l a b : Int) : Prop :=
  0 ≤ a ∧ 0 ≤ b ∧ q + 3 * (a - b) = 0 ∧ (l + x * (a - b)) % 4 = 0

/-- On ajoute la parite eta' -> -eta', tous les autres champs etant pairs. -/
def PermisZ2 (x q l a b : Int) : Prop :=
  PermisQL x q l a b ∧ (a + b) % 2 = 0

/-! ### Le probleme : deux fuites de dimension 4 -/

/-- Avec L(eta') = -2, le terme l' l' eta' est permis (charge -3, L = 2, un eta'). -/
theorem fuite_llEta : PermisQL (-2) (-3) 2 1 0 := by unfold PermisQL; decide

/-- Avec L(eta') = 0, ce terme est interdit, mais Nbar e' eta' devient permis (charge -3, L = 0). -/
theorem fuite_NbarEEta : PermisQL 0 (-3) 0 1 0 := by unfold PermisQL; decide

theorem llEta_interdit_si_L0 : ¬ PermisQL 0 (-3) 2 1 0 := by unfold PermisQL; decide

/-- L(eta') impair ferme les deux termes de dimension 4... -/
theorem L_impair_ferme_dim4 (x : Int) (h : x % 2 = 1) :
    ¬ PermisQL x (-3) 2 1 0 ∧ ¬ PermisQL x (-3) 0 1 0 := by
  unfold PermisQL; constructor <;> omega

/-- ... mais L(eta') = 1 laisse e' e' eta' eta' : masse de Majorana, donc oscillation e' <-> anti-e'. -/
theorem L_impair_laisse_oscillation : PermisQL 1 (-6) 2 2 0 := by unfold PermisQL; decide

/-! ### La parite eta' -> -eta' -/

/-- Parite residuelle : tout operateur permis a une charge (hors eta') multiple de 6. -/
theorem parite_residuelle {x q l a b : Int} (h : PermisZ2 x q l a b) : q % 6 = 0 := by
  unfold PermisZ2 PermisQL at h; omega

theorem somme_paire (F : List Int) (h : ∀ c ∈ F, c % 6 = 0) : F.sum % 6 = 0 := by
  induction F with
  | nil => rfl
  | cons c t ih =>
    have h1 := h c (List.mem_cons_self c t)
    have h2 := ih (fun d hd => h d (List.mem_cons_of_mem c hd))
    rw [List.sum_cons]; omega

/-- Aucun operateur permis, de n'importe quelle dimension, ne change un e' en particules toutes paires
(nu', photon miroir, Z', Higgs miroir, et toutes nos particules). L'operateur detruit e' (charge -3)
et cree l'etat final F : charge q = -3 - somme(F). -/
theorem electron_miroir_stable (F : List Int) (hF : ∀ c ∈ F, c % 6 = 0) (x l a b : Int) :
    ¬ PermisZ2 x (-3 - F.sum) l a b := by
  intro h
  have h1 := parite_residuelle h
  have h2 := somme_paire F hF
  omega

/-- Avec la parite et L(eta') = 0, l'oscillation e' <-> anti-e' est interdite a tout ordre. -/
theorem pas_oscillation (a b : Int) : ¬ PermisZ2 0 (-6) 2 a b := by
  unfold PermisZ2 PermisQL; omega

/-! ### Variante : un scalaire k' de charge 2 (6 en unites tiers) remplace eta'
Aucune parite ajoutee : la charge electrique miroir suffit. -/

def PermisK (q a b : Int) : Prop := 0 ≤ a ∧ 0 ≤ b ∧ q + 6 * (a - b) = 0

theorem electron_miroir_stable_charge2 (F : List Int) (hF : ∀ c ∈ F, c % 6 = 0) (a b : Int) :
    ¬ PermisK (-3 - F.sum) a b := by
  intro h
  have h2 := somme_paire F hF
  unfold PermisK at h
  omega

/-- Mais e' e' k' est permis par la charge seule : il faut L (modulo 4), avec L(k') = 0, pour l'exclure. -/
theorem charge2_laisse_eek : PermisK (-6) 1 0 ∧ ¬ ((2 : Int) + 0 * (1 - 0)) % 4 = 0 := by
  unfold PermisK; decide

/-! ### Non-vacuite : la parite garde ce dont le modele a besoin -/

/-- Masse de Dirac de e' (charge 0, L 0) et masse du photon miroir (eta'* eta'). -/
theorem masses_permises : PermisZ2 0 0 0 0 0 ∧ PermisZ2 0 0 0 1 1 := by
  unfold PermisZ2 PermisQL; decide

/-- Un etat final impair reste permis : l'hypothese sur F est utile. -/
theorem etat_impair_permis : PermisZ2 0 (-3 - [(-3 : Int)].sum) 0 0 0 := by
  unfold PermisZ2 PermisQL; decide

/-- Sans la parite, la conclusion est fausse. -/
theorem parite_necessaire : ∃ x l a b : Int, PermisQL x (-3 - ([0] : List Int).sum) l a b :=
  ⟨0, 0, 1, 0, by unfold PermisQL; decide⟩

end Miroir

#print axioms Miroir.electron_miroir_stable
#print axioms Miroir.electron_miroir_stable_charge2
#print axioms Miroir.charge2_laisse_eek
#print axioms Miroir.pas_oscillation
#print axioms Miroir.L_impair_ferme_dim4
#print axioms Miroir.L_impair_laisse_oscillation
#print axioms Miroir.parite_necessaire
