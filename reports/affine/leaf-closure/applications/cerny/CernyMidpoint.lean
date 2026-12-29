import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Tactic

namespace AffinityCerny
variable {n : ℕ}
abbrev Carrier (n : ℕ) := Finset (Fin n)
def Allowed (h : Carrier n → ℕ) (f : Fin n → Fin n) : Prop :=
  ∀ T, h T ≤ h (T.image f) + 1
def Reach (h : Carrier n → ℕ) : ℕ → Carrier n → Carrier n → Prop
  | 0, S, T => S = T
  | k+1, S, T => ∃ f : Fin n → Fin n, Allowed h f ∧ Reach h k (S.image f) T

theorem reach_height (h : Carrier n → ℕ) (k : ℕ) (S T : Carrier n)
    (hr : Reach h k S T) : h S ≤ h T + k := by
  induction k generalizing S with
  | zero =>
    change S = T at hr
    subst S
    omega
  | succ k ih =>
    change ∃ f, Allowed h f ∧ Reach h k (S.image f) T at hr
    obtain ⟨f, hf, hr⟩ := hr
    have h1 := hf S
    have h2 := ih (S.image f) hr
    omega

theorem exact_depth (h : Carrier n → ℕ)
    (hz : ∀ S, h S = 0 ↔ S.card ≤ 1)
    (hd : ∀ S, 1 < S.card → ∃ f : Fin n → Fin n,
      Allowed h f ∧ h (S.image f) < h S)
    (p q : ℕ) (S : Carrier n) :
    h S ≤ q + p ↔ ∃ T, Reach h p S T ∧ h T ≤ q := by
  constructor
  · intro hs
    induction p generalizing S with
    | zero =>
      exact ⟨S, rfl, by omega⟩
    | succ p ih =>
      by_cases H : h S = 0
      · have ha : Allowed h id := by
          intro T
          simp
        obtain ⟨T, hr, ht⟩ := ih S (by omega)
        refine ⟨T, ?_, ht⟩
        change ∃ f, Allowed h f ∧ Reach h p (S.image f) T
        exact ⟨id, ha, by simpa using hr⟩
      · have hc : 1 < S.card := by
          by_contra hnc
          have : h S = 0 := (hz S).2 (by omega)
          contradiction
        obtain ⟨f, hf, hlt⟩ := hd S hc
        obtain ⟨T, hr, ht⟩ := ih (S.image f) (by omega)
        exact ⟨T, ⟨f, hf, hr⟩, ht⟩
  · rintro ⟨T, hr, ht⟩
    have := reach_height h p S T hr
    omega

theorem midpoint_exact (h : Carrier n → ℕ)
    (hz : ∀ S, h S = 0 ↔ S.card ≤ 1)
    (hd : ∀ S, 1 < S.card → ∃ f : Fin n → Fin n,
      Allowed h f ∧ h (S.image f) < h S)
    (p q : ℕ) :
    h Finset.univ ≤ p + q ↔
      ∃ T U, Reach h p Finset.univ T ∧ Reach h q T U ∧ U.card ≤ 1 := by
  constructor
  · intro hh
    obtain ⟨T, ht, htq⟩ := (exact_depth h hz hd p q Finset.univ).1 (by omega)
    obtain ⟨U, hu, huz⟩ := (exact_depth h hz hd q 0 T).1 (by omega)
    exact ⟨T, U, ht, hu, (hz U).1 (by omega)⟩
  · rintro ⟨T, U, ht, hu, hc⟩
    have h1 := reach_height h p Finset.univ T ht
    have h2 := reach_height h q T U hu
    have h0 := (hz U).2 hc
    omega

#print axioms reach_height
#print axioms exact_depth
#print axioms midpoint_exact
end AffinityCerny
