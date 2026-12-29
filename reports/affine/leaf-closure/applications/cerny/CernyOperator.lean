import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

open BigOperators
namespace AffinityCernyOperator

variable {α : Type*} [Fintype α] [DecidableEq α]
abbrev D (o : α) := {x : α // x ≠ o}
def coord (o x : α) (i : D o) : ℚ := if x = i.val then 1 else 0

theorem coord_injective (o : α) : Function.Injective (coord o) := by
  intro x y h
  by_contra hxy
  by_cases hx : x = o
  · have hy : y ≠ o := by intro hy; exact hxy (hx.trans hy.symm)
    have hh := congrFun h ⟨y, hy⟩
    simp [coord, hxy] at hh
  · have hh := congrFun h ⟨x, hx⟩
    simp [coord, Ne.symm hxy] at hh

def op (o : α) (f : α → α) : Matrix (D o) (D o) ℚ :=
  fun i j => coord o (f j.val) i - coord o (f o) i

theorem coord_mul (o : α) (f : α → α) (x : α) (i : D o) :
    (∑ j : D o, op o f i j * coord o x j) =
      coord o (f x) i - coord o (f o) i := by
  by_cases hx : x = o
  · subst x
    have hz : ∀ j : D o, coord o o j = 0 := by
      intro j
      simp [coord, Ne.symm j.property]
    simp [hz]
  · let j : D o := ⟨x,hx⟩
    have h : ∀ k : D o, coord o x k = if k = j then 1 else 0 := by
      intro k
      by_cases hk : k = j
      · subst k
        simp [coord, j]
      · have hne : x ≠ k.val := by
          intro e
          apply hk
          apply Subtype.ext
          exact e.symm
        simp [coord,hk,hne]
    simp [h, mul_ite, op, j]

theorem op_comp (o : α) (f g : α → α) :
    op o (g ∘ f) = op o g * op o f := by
  ext i j
  rw [Matrix.mul_apply]
  change coord o (g (f j.val)) i - coord o (g (f o)) i =
    ∑ k : D o, op o g i k * (coord o (f j.val) k - coord o (f o) k)
  simp_rw [mul_sub]
  rw [Finset.sum_sub_distrib, coord_mul, coord_mul]
  ring

theorem op_zero_iff (o : α) (f : α → α) :
    op o f = 0 ↔ ∀ x, f x = f o := by
  constructor
  · intro h x
    by_cases hx : x = o
    · subst x; rfl
    · apply coord_injective o
      funext i
      have hi := congrArg (fun A : Matrix (D o) (D o) ℚ => A i ⟨x,hx⟩) h
      change coord o (f x) i - coord o (f o) i = 0 at hi
      exact sub_eq_zero.mp hi
  · intro h
    ext i j
    simp [op,h]

theorem direction_card (o : α) : Fintype.card (D o) = Fintype.card α - 1 := by
  change Fintype.card {x : α // ¬ x = o} = _
  rw [Fintype.card_subtype_compl]
  have hc : Fintype.card {x : α // x = o} = 1 := by
    rw [Fintype.card_eq_one_iff]
    refine ⟨⟨o,rfl⟩,?_⟩
    intro a
    apply Subtype.ext
    exact a.property
  rw [hc]

theorem operator_dimension (o : α) :
    Module.finrank ℚ (Matrix (D o) (D o) ℚ) = (Fintype.card α - 1)^2 := by
  rw [Module.finrank_matrix, direction_card]
  simp [pow_two]

#print axioms coord_injective
#print axioms coord_mul
#print axioms op_comp
#print axioms op_zero_iff
#print axioms direction_card
#print axioms operator_dimension
end AffinityCernyOperator
