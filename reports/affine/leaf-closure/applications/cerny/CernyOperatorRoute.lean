import CernyOperator
import CernyMidpoint
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Tactic

namespace AffinityCernyOperator
open AffinityCerny

def runMap {α : Type*} : List (α → α) → α → α
  | [], x => x
  | f :: w, x => runMap w (f x)

theorem runMap_cons {α : Type*} (f : α → α) (w : List (α → α)) :
    runMap (f :: w) = runMap w ∘ f := rfl

theorem word_reach {n : ℕ} (h : Carrier n → ℕ) (k : ℕ) (S T : Carrier n) :
    Reach h k S T ↔ ∃ w : List (Fin n → Fin n), w.length = k ∧
      (∀ f ∈ w, Allowed h f) ∧ T = S.image (runMap w) := by
  induction k generalizing S with
  | zero =>
    constructor
    · intro hst
      change S = T at hst
      subst T
      exact ⟨[], rfl, by simp, by simp [runMap]⟩
    · rintro ⟨w, hw, _, ht⟩
      have : w = [] := List.length_eq_zero_iff.mp hw
      subst w
      change S = T
      simpa [runMap] using ht.symm
  | succ k ih =>
    constructor
    · intro hr
      change ∃ f, Allowed h f ∧ Reach h k (S.image f) T at hr
      obtain ⟨f, hf, hr⟩ := hr
      obtain ⟨w, hw, ha, ht⟩ := (ih (S.image f)).1 hr
      refine ⟨f::w, by simp [hw], ?_, ?_⟩
      · intro g hg
        rcases List.mem_cons.mp hg with rfl | hg
        · exact hf
        · exact ha g hg
      · rw [runMap_cons, ← Finset.image_image]
        exact ht
    · rintro ⟨w, hw, ha, ht⟩
      cases w with
      | nil => simp at hw
      | cons f w =>
        change ∃ f, Allowed h f ∧ Reach h k (S.image f) T
        refine ⟨f, ha f (by simp), (ih (S.image f)).2 ?_⟩
        refine ⟨w, by simpa using hw, fun g hg => ha g (by simp [hg]), ?_⟩
        rw [Finset.image_image, ← runMap_cons]
        exact ht

theorem op_sync_iff {n : ℕ} (o : Fin n) (f : Fin n → Fin n) :
    op o f = 0 ↔ (Finset.univ.image f).card ≤ 1 := by
  rw [op_zero_iff]
  constructor
  · intro h
    have hs : Finset.univ.image f ⊆ {f o} := by
      intro y hy
      obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp hy
      simp [h x]
    simpa using Finset.card_le_card hs
  · intro hc x
    apply Finset.card_le_one.mp hc
    · exact Finset.mem_image.mpr ⟨x,Finset.mem_univ _,rfl⟩
    · exact Finset.mem_image.mpr ⟨o,Finset.mem_univ _,rfl⟩

theorem exact_root_operator {n : ℕ} (o : Fin n) (h : Carrier n → ℕ)
    (hz : ∀ S, h S = 0 ↔ S.card ≤ 1)
    (hd : ∀ S, 1 < S.card → ∃ f : Fin n → Fin n,
      Allowed h f ∧ h (S.image f) < h S) (k : ℕ) :
    h Finset.univ ≤ k ↔
      ∃ w : List (Fin n → Fin n), w.length ≤ k ∧
        (∀ f ∈ w, Allowed h f) ∧ op o (runMap w) = 0 := by
  constructor
  · intro hh
    obtain ⟨T, hr, ht⟩ := (exact_depth h hz hd k 0 Finset.univ).1 (by omega)
    obtain ⟨w,hw,ha,he⟩ := (word_reach h k Finset.univ T).1 hr
    refine ⟨w, by omega, ha, (op_sync_iff o _).2 ?_⟩
    rw [← he]
    exact (hz T).1 (by omega)
  · rintro ⟨w,hw,ha,hzero⟩
    let T : Carrier n := Finset.univ.image (runMap w)
    have hr := (word_reach h w.length Finset.univ T).2 ⟨w,rfl,ha,rfl⟩
    have ht : h T = 0 := (hz T).2 ((op_sync_iff o _).1 hzero)
    have hb := reach_height h w.length Finset.univ T hr
    omega

noncomputable def combinedSpan {n : ℕ} (o : Fin n) (w : List (Fin n → Fin n)) :
    Submodule ℚ (Matrix (D o) (D o) ℚ) :=
  Submodule.span ℚ
    (Set.range (fun i : Fin w.length => op o (runMap (w.take i.val))) ∪
     Set.range (fun i : Fin w.length => op o (runMap (w.drop (i.val+1)))))

theorem rank_bound {n : ℕ} (o : Fin n) (w : List (Fin n → Fin n)) :
    Module.finrank ℚ (combinedSpan o w) ≤ (n-1)^2 := by
  have H := Submodule.finrank_le (combinedSpan o w)
  rw [operator_dimension] at H
  simpa using H

theorem root_from_combined_rank {n : ℕ} (o : Fin n) (h : Carrier n → ℕ)
    (hz : ∀ S, h S = 0 ↔ S.card ≤ 1)
    (hd : ∀ S, 1 < S.card → ∃ f : Fin n → Fin n,
      Allowed h f ∧ h (S.image f) < h S)
    (recoverRank : ∀ w : List (Fin n → Fin n),
      w.length = h Finset.univ → (∀ f ∈ w, Allowed h f) →
      op o (runMap w) = 0 → w.length ≤ Module.finrank ℚ (combinedSpan o w)) :
    h Finset.univ ≤ (n-1)^2 := by
  obtain ⟨w, hw, ha, hzero⟩ :=
    (exact_root_operator o h hz hd (h Finset.univ)).1 (le_refl _)
  have he : w.length = h Finset.univ := by
    have hh := (exact_root_operator o h hz hd w.length).2 ⟨w, le_refl _, ha, hzero⟩
    omega
  have hr := recoverRank w he ha hzero
  have hb := rank_bound o w
  omega

#print axioms word_reach
#print axioms op_sync_iff
#print axioms exact_root_operator
#print axioms rank_bound
#print axioms root_from_combined_rank
end AffinityCernyOperator
