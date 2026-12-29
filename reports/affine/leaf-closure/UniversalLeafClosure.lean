import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic

/-!
Universal leaf closure. Closure is indexed by the original leaf address.
The logical carrier is independent of the number of leaves; the geometric
specialization selects an exact spanning family of augmented affine rows.
No unrelated parent is inferred from mere conjunction.
-/
namespace AffinityUniversalLeafClosure

section LogicalCarrier
universe u v w
variable {X : Type u} {I : Type v}

/-- One present reading for every original leaf address. -/
def Readings (P : I → X → Prop) (x : X) : I → Prop := fun i => P i x

/-- The smallest observational carrier retains exactly the attainable readings. -/
def Carrier (P : I → X → Prop) := Set.range (Readings P)

def pack (P : I → X → Prop) (x : X) : Carrier P :=
  ⟨Readings P x,⟨x,rfl⟩⟩

def Closed (P : I → X → Prop) (x : X) : Prop := ∀ i, P i x

def CarrierClosed (P : I → X → Prop) (c : Carrier P) : Prop := ∀ i, c.val i

theorem exact_recovery (P : I → X → Prop) (x : X) (i : I) :
    (pack P x).val i ↔ P i x := Iff.rfl

theorem pack_eq_iff (P : I → X → Prop) (x y : X) :
    pack P x=pack P y ↔ ∀ i, P i x ↔ P i y := by
  constructor
  · intro H i
    exact Iff.of_eq (congrFun (congrArg Subtype.val H) i)
  · intro H
    apply Subtype.ext
    exact funext fun i => propext (H i)

theorem closed_iff (P : I → X → Prop) (x : X) :
    CarrierClosed P (pack P x) ↔ Closed P x := Iff.rfl

theorem closure_witness_iff (P : I → X → Prop) :
    (∃ c : Carrier P, CarrierClosed P c) ↔ ∃ x, Closed P x := by
  constructor
  · rintro ⟨⟨c,x,rfl⟩,H⟩
    exact ⟨x,H⟩
  · rintro ⟨x,H⟩
    exact ⟨pack P x,H⟩

/-- A representation is faithful to these leaves, not automatically to every
property of the source. Every other faithful representation factors onto
the minimal attainable reading carrier. -/
def Faithful {Y : Type w} (P : I → X → Prop) (g : X → Y) : Prop :=
  ∀ x y, g x=g y → ∀ i, P i x ↔ P i y

noncomputable def recover {Y : Type w} (P : I → X → Prop) (g : X → Y)
    (y : Set.range g) : Carrier P :=
  pack P (Classical.choose y.property)

theorem recovered_source {Y : Type w} (P : I → X → Prop) (g : X → Y)
    (h : Faithful P g) (x : X) :
    recover P g ⟨g x,⟨x,rfl⟩⟩=pack P x := by
  apply (pack_eq_iff P _ _).2
  exact h _ _ (Classical.choose_spec (show g x ∈ Set.range g from ⟨x,rfl⟩))

theorem recovery_unique {Y : Type w} (P : I → X → Prop) (g : X → Y)
    (h : Faithful P g) (R : Set.range g → Carrier P)
    (hR : ∀ x, R ⟨g x,⟨x,rfl⟩⟩=pack P x) :
    R=recover P g := by
  funext y
  obtain ⟨y,x,rfl⟩ := y
  exact (hR x).trans (recovered_source P g h x).symm

theorem return_parent (P : I → X → Prop) (Parent : X → Prop)
    (join : ∀ x, Closed P x → Parent x)
    (x : X) (h : CarrierClosed P (pack P x)) : Parent x :=
  join x ((closed_iff P x).1 h)

theorem exact_parent (P : I → X → Prop) (Parent : X → Prop)
    (join : ∀ x, Closed P x ↔ Parent x) (x : X) :
    CarrierClosed P (pack P x) ↔ Parent x :=
  (closed_iff P x).trans (join x)

/-- Separate local witnesses do not establish simultaneous closure. -/
theorem separate_not_joint :
    (∀ i : Bool, ∃ x : Bool, x=i) ∧ ¬ (∃ x : Bool, ∀ i : Bool, x=i) := by decide

end LogicalCarrier

section Geometry
variable {K E W I : Type*} [Field K] [AddCommGroup E] [Module K E]
  [FiniteDimensional K E] [AddCommGroup W] [Module K W]

noncomputable abbrev rowRank (rows : I → E) : ℕ := Module.finrank K (Submodule.span K (Set.range rows))

/-- Choose actual leaf addresses, not synthetic rows, spanning every reading. -/
theorem exists_address_basis (rows : I → E) :
    ∃ pick : Fin (rowRank (K:=K) rows) → I,
      Submodule.span K (Set.range (rows ∘ pick))=Submodule.span K (Set.range rows) ∧
      LinearIndependent K (rows ∘ pick) := by
  classical
  obtain ⟨f,hf,hs,hi⟩ := Submodule.exists_fun_fin_finrank_span_eq K (Set.range rows)
  let pick : Fin (rowRank (K:=K) rows) → I := fun j => Classical.choose (hf j)
  have he : rows ∘ pick=f := by
    funext j
    exact Classical.choose_spec (hf j)
  exact ⟨pick,by rw [he]; exact hs,by rw [he]; exact hi⟩

theorem geometric_zero_iff (rows : I → E) {J : Type*} (pick : J → I)
    (hspan : Submodule.span K (Set.range (rows ∘ pick))=Submodule.span K (Set.range rows))
    (L : E →ₗ[K] W) :
    (∀ i, L (rows i)=0) ↔ (∀ j, L (rows (pick j))=0) := by
  constructor
  · intro H j
    exact H (pick j)
  · intro H i
    have hs : Submodule.span K (Set.range (rows ∘ pick))≤LinearMap.ker L := by
      apply Submodule.span_le.mpr
      rintro v ⟨j,rfl⟩
      exact H j
    rw [hspan] at hs
    exact LinearMap.mem_ker.mp (hs (Submodule.subset_span ⟨i,rfl⟩))

theorem universal_linear_closure (rows : I → E) :
    ∃ pick : Fin (rowRank (K:=K) rows) → I,
      LinearIndependent K (rows ∘ pick) ∧
      ∀ L : E →ₗ[K] W, (∀ i, L (rows i)=0) ↔ (∀ j, L (rows (pick j))=0) := by
  obtain ⟨pick,hs,hi⟩ := exists_address_basis (K:=K) rows
  exact ⟨pick,hi,geometric_zero_iff rows pick hs⟩

theorem rank_within_carrier (rows : I → E) :
    rowRank (K:=K) rows≤Module.finrank K E := Submodule.finrank_le _

end Geometry

section Affine
variable {K V I : Type*} [Field K] [AddCommGroup V] [Module K V]
  [FiniteDimensional K V]

/-- Homogenize the whole equation, including its offset. Omitting the second
coordinate could falsely identify inconsistent obligations. -/
def affineRow (f : I → V →ₗ[K] K) (b : I → K) (i : I) :
    Module.Dual K (V × K) :=
  (f i).comp (LinearMap.fst K V K) - b i • LinearMap.snd K V K

def evaluation (x : V) : Module.Dual K (V × K) →ₗ[K] K where
  toFun r := r (x,1)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem affine_row_exact (f : I → V →ₗ[K] K) (b : I → K) (i : I) (x : V) :
    evaluation (K:=K) x (affineRow f b i)=0 ↔ f i x=b i := by
  simp [evaluation,affineRow,sub_eq_zero]

noncomputable abbrev affineRank (f : I → V →ₗ[K] K) (b : I → K) : ℕ :=
  rowRank (K:=K) (affineRow f b)

theorem affine_rank_limit (f : I → V →ₗ[K] K) (b : I → K) :
    affineRank f b≤Module.finrank K V+1 := by
  have H := rank_within_carrier (K:=K) (affineRow f b)
  rw [Subspace.dual_finrank_eq,Module.finrank_prod,Module.finrank_self] at H
  exact H

/-- A single geometric leaf: the selected actual addresses recover every
original affine obligation at every possible present point. -/
theorem universal_affine_leaf (f : I → V →ₗ[K] K) (b : I → K) :
    ∃ pick : Fin (affineRank f b) → I,
      LinearIndependent K (affineRow f b ∘ pick) ∧
      ∀ x : V, (∀ i, f i x=b i) ↔ (∀ j, f (pick j) x=b (pick j)) := by
  obtain ⟨pick,hi,H⟩ := universal_linear_closure (K:=K) (W:=K) (affineRow f b)
  refine ⟨pick,hi,?_⟩
  intro x
  simpa only [affine_row_exact] using H (evaluation (K:=K) x)

/-- No solution is assumed. Feasibility, infeasibility and each exact witness
are preserved when a family is closed through the smaller leaf. -/
theorem affine_closure_witness (f : I → V →ₗ[K] K) (b : I → K) :
    ∃ pick : Fin (affineRank f b) → I,
      (∃ x, ∀ i, f i x=b i) ↔ (∃ x, ∀ j, f (pick j) x=b (pick j)) := by
  obtain ⟨pick,_,H⟩ := universal_affine_leaf f b
  exact ⟨pick,exists_congr H⟩

theorem affine_parent_return (f : I → V →ₗ[K] K) (b : I → K)
    (Parent : V → Prop) (join : ∀ x, (∀ i, f i x=b i) → Parent x) :
    ∃ pick : Fin (affineRank f b) → I,
      ∀ x, (∀ j, f (pick j) x=b (pick j)) → Parent x := by
  obtain ⟨pick,_,H⟩ := universal_affine_leaf f b
  exact ⟨pick,fun x h => join x ((H x).2 h)⟩

theorem affine_exact_parent (f : I → V →ₗ[K] K) (b : I → K)
    (Parent : V → Prop) (join : ∀ x, (∀ i, f i x=b i) ↔ Parent x) :
    ∃ pick : Fin (affineRank f b) → I,
      ∀ x, (∀ j, f (pick j) x=b (pick j)) ↔ Parent x := by
  obtain ⟨pick,_,H⟩ := universal_affine_leaf f b
  exact ⟨pick,fun x => (H x).symm.trans (join x)⟩

/-- The past is a closed referent. The present stays closed exactly when
the common displacement is in the selected kernel. -/
theorem past_present_closure (f : I → V →ₗ[K] K) (b : I → K) :
    ∃ pick : Fin (affineRank f b) → I,
      ∀ A B : V, (∀ i, f i A=b i) →
        ((∀ i, f i B=b i) ↔ ∀ j, f (pick j) (B-A)=0) := by
  obtain ⟨pick,_,H⟩ := universal_affine_leaf f b
  refine ⟨pick,?_⟩
  intro A B hA
  rw [H B]
  constructor
  · intro hB j
    rw [map_sub,hB j,hA (pick j),sub_self]
  · intro hr j
    have h := hr j
    rw [map_sub,hA (pick j),sub_eq_zero] at h
    exact h

/-- Every addressed equation transported across past-present movement
has exactly the same closed meaning when the given equivalence is proved. -/
theorem exact_version_return {X : Type*} (P Q : I → X → Prop)
    (exact : ∀ i x, P i x ↔ Q i x) (x : X) :
    Closed P x ↔ Closed Q x := by
  constructor
  · intro h i; exact (exact i x).1 (h i)
  · intro h i; exact (exact i x).2 (h i)

end Affine

#print axioms pack_eq_iff
#print axioms closure_witness_iff
#print axioms recovery_unique
#print axioms exact_parent
#print axioms separate_not_joint
#print axioms exists_address_basis
#print axioms universal_linear_closure
#print axioms rank_within_carrier
#print axioms affine_rank_limit
#print axioms universal_affine_leaf
#print axioms affine_closure_witness
#print axioms affine_parent_return
#print axioms affine_exact_parent
#print axioms past_present_closure
#print axioms exact_version_return
end AffinityUniversalLeafClosure
