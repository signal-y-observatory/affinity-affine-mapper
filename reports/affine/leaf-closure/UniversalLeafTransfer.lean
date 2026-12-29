import UniversalLeafClosure
namespace AffinityUniversalLeafTransfer
open AffinityUniversalLeafClosure

section ExactRepresentation
variable {K V X I : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- The carrier may be a nonlinear feature encoding of the original domain.
Only the actual images of original sources count as witnesses. -/
theorem represented_closure (P : I → X → Prop) (encode : X → V)
    (f : I → V →ₗ[K] K) (b : I → K)
    (faithful : ∀ i x, P i x ↔ f i (encode x)=b i) :
    ∃ pick : Fin (affineRank f b) → I,
      ∀ x, (∀ i, P i x) ↔ (∀ j, P (pick j) x) := by
  obtain ⟨pick,_,H⟩ := universal_affine_leaf f b
  refine ⟨pick,?_⟩
  intro x
  constructor
  · intro H0 j
    exact H0 (pick j)
  · intro H0 i
    have Hsel : ∀ j, f (pick j) (encode x)=b (pick j) :=
      fun j => (faithful _ _).1 (H0 j)
    exact (faithful i x).2 ((H (encode x)).2 Hsel i)

theorem represented_witness (P : I → X → Prop) (encode : X → V)
    (f : I → V →ₗ[K] K) (b : I → K)
    (faithful : ∀ i x, P i x ↔ f i (encode x)=b i) :
    ∃ pick : Fin (affineRank f b) → I,
      (∃ x, ∀ i, P i x) ↔ ∃ x, ∀ j, P (pick j) x := by
  obtain ⟨pick,H⟩ := represented_closure P encode f b faithful
  exact ⟨pick,exists_congr H⟩

theorem represented_return (P : I → X → Prop) (encode : X → V)
    (f : I → V →ₗ[K] K) (b : I → K)
    (faithful : ∀ i x, P i x ↔ f i (encode x)=b i)
    (Parent : X → Prop) (join : ∀ x, (∀ i, P i x) → Parent x) :
    ∃ pick : Fin (affineRank f b) → I, ∀ x, (∀ j, P (pick j) x) → Parent x := by
  obtain ⟨pick,H⟩ := represented_closure P encode f b faithful
  exact ⟨pick,fun x hx => join x ((H x).2 hx)⟩

theorem represented_past_present (P : I → X → Prop) (encode : X → V)
    (f : I → V →ₗ[K] K) (b : I → K)
    (faithful : ∀ i x, P i x ↔ f i (encode x)=b i) :
    ∃ pick : Fin (affineRank f b) → I,
      ∀ A B : X, (∀ i, P i A) →
        ((∀ i, P i B) ↔ ∀ j, f (pick j) (encode B-encode A)=0) := by
  obtain ⟨pick,H⟩ := past_present_closure f b
  refine ⟨pick,?_⟩
  intro A B hA
  have hA' : ∀ i, f i (encode A)=b i := fun i => (faithful _ _).1 (hA i)
  constructor
  · intro hB
    exact (H (encode A) (encode B) hA').1 (fun i => (faithful _ _).1 (hB i))
  · intro hB i
    exact (faithful i B).2 ((H (encode A) (encode B) hA').2 hB i)
end ExactRepresentation

section Minimality
variable {K E I : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]
/-- Any spanning family of real leaf addresses needs at least the row rank. -/
theorem minimum_spanning_addresses (rows : I → E) (k : ℕ) (pick : Fin k → I)
    (hs : Submodule.span K (Set.range (rows ∘ pick))=Submodule.span K (Set.range rows)) :
    rowRank (K:=K) rows≤k := by
  classical
  unfold rowRank
  rw [←hs]
  simpa [Set.finrank] using (finrank_range_le_card (R:=K) (rows ∘ pick))

end Minimality
#print axioms represented_closure
#print axioms represented_witness
#print axioms represented_return
#print axioms represented_past_present
#print axioms minimum_spanning_addresses
end AffinityUniversalLeafTransfer
