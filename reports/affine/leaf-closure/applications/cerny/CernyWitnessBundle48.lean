import CernyOperatorRoute
import Mathlib.Tactic

namespace AffinityCernyWitnessBundle
open AffinityCerny AffinityCernyOperator
/-- Full finite reset witness, not a claim about all synchronizing systems. -/
structure FullLeaf where
  n : ℕ
  alphabet : List (Fin n → Fin n)
  word : List (Fin n → Fin n)
  word_legal : ∀ f ∈ word, f ∈ alphabet
  reset : ∀ x y : Fin n, runMap word x=runMap word y
  cost : word.length ≤ (n-1)^2

/-- The complete finite word establishes the same quadratic conclusion for
every height function admitting these letters. No height table is assumed. -/
theorem leaf_closes (c : FullLeaf) (h : Carrier c.n → ℕ)
    (hz : ∀ S, h S=0 ↔ S.card≤1)
    (ha : ∀ f∈c.alphabet, Allowed h f) :
    h Finset.univ ≤ (c.n-1)^2 := by
  classical
  let T : Carrier c.n := Finset.univ.image (runMap c.word)
  have ht : T.card≤1 := by
    apply Finset.card_le_one.mpr
    intro x hx y hy
    obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨b,_,rfl⟩ := Finset.mem_image.mp hy
    exact c.reset a b
  have hr : Reach h c.word.length Finset.univ T :=
    (word_reach h _ _ _).2 ⟨c.word,rfl,fun f hf => ha f (c.word_legal f hf),rfl⟩
  have H := reach_height h _ _ _ hr
  have hzero := (hz T).2 ht
  rw [hzero,zero_add] at H
  exact H.trans c.cost

/-- Arbitrarily many complete leaves form one recoverable dependent bundle. -/
theorem universal_bundle_closure {I : Type*} (B : I → FullLeaf) :
    ∀ i (h : Carrier (B i).n → ℕ),
      (∀ S, h S=0 ↔ S.card≤1) →
      (∀ f∈(B i).alphabet, Allowed h f) →
      h Finset.univ ≤ ((B i).n-1)^2 :=
  fun i h hz ha => leaf_closes (B i) h hz ha

#print axioms leaf_closes
#print axioms universal_bundle_closure
end AffinityCernyWitnessBundle



namespace AffinityCernyWitnessBundle
open AffinityCerny AffinityCernyOperator
def fromIndexed (n : Nat) (A : List (Fin n → Fin n)) (w : List (Fin A.length))
    (hr : ∀ x y : Fin n, runMap (w.map A.get) x=runMap (w.map A.get) y)
    (hc : w.length≤(n-1)^2) : FullLeaf := by
  refine ⟨n,A,w.map A.get,?_,hr,by simpa using hc⟩
  intro f hf
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp hf
  exact List.get_mem A i
end AffinityCernyWitnessBundle


namespace AffinityCernyWitnessBundle
set_option maxRecDepth 20000
set_option maxHeartbeats 6000000
def a0_0 : Fin 7 -> Fin 7 := ![1, 4, 2, 3, 5, 0, 6]
def a0_1 : Fin 7 -> Fin 7 := ![1, 0, 5, 6, 3, 3, 2]
abbrev alphabet0 : List (Fin 7 -> Fin 7) := [a0_0, a0_1]
def indices0 : List (Fin 2) := [1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1]
def leaf0 : FullLeaf := fromIndexed 7 alphabet0 indices0 (by decide) (by decide)
def a1_0 : Fin 7 -> Fin 7 := ![2, 5, 0, 4, 6, 1, 3]
def a1_1 : Fin 7 -> Fin 7 := ![4, 6, 1, 3, 0, 5, 1]
abbrev alphabet1 : List (Fin 7 -> Fin 7) := [a1_0, a1_1]
def indices1 : List (Fin 2) := [1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]
def leaf1 : FullLeaf := fromIndexed 7 alphabet1 indices1 (by decide) (by decide)
def a2_0 : Fin 7 -> Fin 7 := ![1, 0, 5, 6, 3, 3, 2]
def a2_1 : Fin 7 -> Fin 7 := ![1, 4, 2, 6, 5, 0, 3]
abbrev alphabet2 : List (Fin 7 -> Fin 7) := [a2_0, a2_1]
def indices2 : List (Fin 2) := [0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 1, 0]
def leaf2 : FullLeaf := fromIndexed 7 alphabet2 indices2 (by decide) (by decide)
def a3_0 : Fin 7 -> Fin 7 := ![1, 0, 5, 6, 3, 3, 2]
def a3_1 : Fin 7 -> Fin 7 := ![1, 2, 4, 6, 5, 0, 3]
abbrev alphabet3 : List (Fin 7 -> Fin 7) := [a3_0, a3_1]
def indices3 : List (Fin 2) := [0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0]
def leaf3 : FullLeaf := fromIndexed 7 alphabet3 indices3 (by decide) (by decide)
def a4_0 : Fin 7 -> Fin 7 := ![6, 4, 1, 1, 0, 5, 3]
def a4_1 : Fin 7 -> Fin 7 := ![5, 2, 4, 6, 1, 0, 4]
abbrev alphabet4 : List (Fin 7 -> Fin 7) := [a4_0, a4_1]
def indices4 : List (Fin 2) := [0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1]
def leaf4 : FullLeaf := fromIndexed 7 alphabet4 indices4 (by decide) (by decide)
def a5_0 : Fin 7 -> Fin 7 := ![6, 4, 1, 1, 0, 5, 3]
def a5_1 : Fin 7 -> Fin 7 := ![1, 2, 4, 6, 5, 0, 4]
abbrev alphabet5 : List (Fin 7 -> Fin 7) := [a5_0, a5_1]
def indices5 : List (Fin 2) := [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 0]
def leaf5 : FullLeaf := fromIndexed 7 alphabet5 indices5 (by decide) (by decide)
def a6_0 : Fin 7 -> Fin 7 := ![5, 4, 1, 1, 0, 6, 3]
def a6_1 : Fin 7 -> Fin 7 := ![5, 2, 4, 6, 1, 0, 4]
abbrev alphabet6 : List (Fin 7 -> Fin 7) := [a6_0, a6_1]
def indices6 : List (Fin 2) := [1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1]
def leaf6 : FullLeaf := fromIndexed 7 alphabet6 indices6 (by decide) (by decide)
def a7_0 : Fin 7 -> Fin 7 := ![4, 5, 1, 1, 0, 6, 3]
def a7_1 : Fin 7 -> Fin 7 := ![5, 2, 4, 6, 1, 0, 4]
abbrev alphabet7 : List (Fin 7 -> Fin 7) := [a7_0, a7_1]
def indices7 : List (Fin 2) := [1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1]
def leaf7 : FullLeaf := fromIndexed 7 alphabet7 indices7 (by decide) (by decide)
def a8_0 : Fin 7 -> Fin 7 := ![1, 0, 5, 6, 3, 3, 2]
def a8_1 : Fin 7 -> Fin 7 := ![4, 2, 1, 6, 5, 0, 3]
abbrev alphabet8 : List (Fin 7 -> Fin 7) := [a8_0, a8_1]
def indices8 : List (Fin 2) := [0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 1, 0]
def leaf8 : FullLeaf := fromIndexed 7 alphabet8 indices8 (by decide) (by decide)
def a9_0 : Fin 7 -> Fin 7 := ![2, 5, 0, 4, 6, 1, 3]
def a9_1 : Fin 7 -> Fin 7 := ![4, 2, 1, 3, 0, 5, 1]
abbrev alphabet9 : List (Fin 7 -> Fin 7) := [a9_0, a9_1]
def indices9 : List (Fin 2) := [1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1]
def leaf9 : FullLeaf := fromIndexed 7 alphabet9 indices9 (by decide) (by decide)
def a10_0 : Fin 7 -> Fin 7 := ![1, 0, 5, 6, 3, 3, 2]
def a10_1 : Fin 7 -> Fin 7 := ![2, 1, 4, 6, 5, 0, 3]
abbrev alphabet10 : List (Fin 7 -> Fin 7) := [a10_0, a10_1]
def indices10 : List (Fin 2) := [0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0]
def leaf10 : FullLeaf := fromIndexed 7 alphabet10 indices10 (by decide) (by decide)
def a11_0 : Fin 7 -> Fin 7 := ![1, 2, 4, 3, 5, 0, 6]
def a11_1 : Fin 7 -> Fin 7 := ![1, 0, 5, 6, 3, 3, 2]
abbrev alphabet11 : List (Fin 7 -> Fin 7) := [a11_0, a11_1]
def indices11 : List (Fin 2) := [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
def leaf11 : FullLeaf := fromIndexed 7 alphabet11 indices11 (by decide) (by decide)
end AffinityCernyWitnessBundle


namespace AffinityCernyWitnessBundle
set_option maxRecDepth 20000
set_option maxHeartbeats 6000000
def a12_0 : Fin 8 -> Fin 8 := ![5, 4, 2, 7, 0, 1, 7, 3]
def a12_1 : Fin 8 -> Fin 8 := ![7, 2, 0, 6, 1, 5, 1, 4]
abbrev alphabet12 : List (Fin 8 -> Fin 8) := [a12_0, a12_1]
def indices12 : List (Fin 2) := [1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1]
def leaf12 : FullLeaf := fromIndexed 8 alphabet12 indices12 (by decide) (by decide)
def a13_0 : Fin 8 -> Fin 8 := ![6, 6, 0, 2, 3, 4, 5, 7]
def a13_1 : Fin 8 -> Fin 8 := ![7, 0, 3, 2, 5, 4, 6, 1]
abbrev alphabet13 : List (Fin 8 -> Fin 8) := [a13_0, a13_1]
def indices13 : List (Fin 2) := [1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0]
def leaf13 : FullLeaf := fromIndexed 8 alphabet13 indices13 (by decide) (by decide)
def a14_0 : Fin 8 -> Fin 8 := ![5, 4, 2, 7, 0, 1, 7, 3]
def a14_1 : Fin 8 -> Fin 8 := ![7, 2, 5, 6, 1, 0, 1, 4]
abbrev alphabet14 : List (Fin 8 -> Fin 8) := [a14_0, a14_1]
def indices14 : List (Fin 2) := [0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0]
def leaf14 : FullLeaf := fromIndexed 8 alphabet14 indices14 (by decide) (by decide)
def a15_0 : Fin 8 -> Fin 8 := ![6, 6, 0, 2, 3, 4, 5, 7]
def a15_1 : Fin 8 -> Fin 8 := ![7, 0, 6, 2, 5, 4, 3, 1]
abbrev alphabet15 : List (Fin 8 -> Fin 8) := [a15_0, a15_1]
def indices15 : List (Fin 2) := [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0]
def leaf15 : FullLeaf := fromIndexed 8 alphabet15 indices15 (by decide) (by decide)
def a16_0 : Fin 8 -> Fin 8 := ![6, 6, 2, 0, 3, 4, 5, 7]
def a16_1 : Fin 8 -> Fin 8 := ![7, 0, 3, 2, 5, 4, 6, 1]
abbrev alphabet16 : List (Fin 8 -> Fin 8) := [a16_0, a16_1]
def indices16 : List (Fin 2) := [0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0]
def leaf16 : FullLeaf := fromIndexed 8 alphabet16 indices16 (by decide) (by decide)
def a17_0 : Fin 8 -> Fin 8 := ![6, 6, 0, 4, 3, 2, 5, 7]
def a17_1 : Fin 8 -> Fin 8 := ![7, 0, 3, 2, 5, 4, 6, 1]
abbrev alphabet17 : List (Fin 8 -> Fin 8) := [a17_0, a17_1]
def indices17 : List (Fin 2) := [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0]
def leaf17 : FullLeaf := fromIndexed 8 alphabet17 indices17 (by decide) (by decide)
def a18_0 : Fin 8 -> Fin 8 := ![6, 6, 0, 3, 2, 4, 5, 7]
def a18_1 : Fin 8 -> Fin 8 := ![7, 0, 3, 2, 5, 4, 6, 1]
abbrev alphabet18 : List (Fin 8 -> Fin 8) := [a18_0, a18_1]
def indices18 : List (Fin 2) := [0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0]
def leaf18 : FullLeaf := fromIndexed 8 alphabet18 indices18 (by decide) (by decide)
def a19_0 : Fin 8 -> Fin 8 := ![7, 2, 5, 6, 1, 0, 1, 4]
def a19_1 : Fin 8 -> Fin 8 := ![5, 4, 2, 7, 1, 0, 7, 3]
abbrev alphabet19 : List (Fin 8 -> Fin 8) := [a19_0, a19_1]
def indices19 : List (Fin 2) := [0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0]
def leaf19 : FullLeaf := fromIndexed 8 alphabet19 indices19 (by decide) (by decide)
def a20_0 : Fin 8 -> Fin 8 := ![7, 2, 0, 6, 1, 5, 1, 4]
def a20_1 : Fin 8 -> Fin 8 := ![5, 4, 2, 7, 1, 0, 7, 3]
abbrev alphabet20 : List (Fin 8 -> Fin 8) := [a20_0, a20_1]
def indices20 : List (Fin 2) := [1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0]
def leaf20 : FullLeaf := fromIndexed 8 alphabet20 indices20 (by decide) (by decide)
def a21_0 : Fin 8 -> Fin 8 := ![6, 6, 0, 2, 3, 4, 5, 7]
def a21_1 : Fin 8 -> Fin 8 := ![7, 0, 3, 5, 2, 4, 6, 1]
abbrev alphabet21 : List (Fin 8 -> Fin 8) := [a21_0, a21_1]
def indices21 : List (Fin 2) := [0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0]
def leaf21 : FullLeaf := fromIndexed 8 alphabet21 indices21 (by decide) (by decide)
def a22_0 : Fin 8 -> Fin 8 := ![6, 6, 0, 2, 3, 4, 5, 7]
def a22_1 : Fin 8 -> Fin 8 := ![7, 0, 3, 2, 4, 5, 6, 1]
abbrev alphabet22 : List (Fin 8 -> Fin 8) := [a22_0, a22_1]
def indices22 : List (Fin 2) := [0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0]
def leaf22 : FullLeaf := fromIndexed 8 alphabet22 indices22 (by decide) (by decide)
def a23_0 : Fin 8 -> Fin 8 := ![5, 0, 7, 6, 4, 3, 1, 2]
def a23_1 : Fin 8 -> Fin 8 := ![6, 7, 1, 6, 2, 7, 0, 4]
abbrev alphabet23 : List (Fin 8 -> Fin 8) := [a23_0, a23_1]
def indices23 : List (Fin 2) := [1, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1]
def leaf23 : FullLeaf := fromIndexed 8 alphabet23 indices23 (by decide) (by decide)
end AffinityCernyWitnessBundle


namespace AffinityCernyWitnessBundle
set_option maxRecDepth 20000
set_option maxHeartbeats 6000000
def a24_0 : Fin 9 -> Fin 9 := ![0, 7, 4, 3, 1, 2, 6, 5, 8]
def a24_1 : Fin 9 -> Fin 9 := ![8, 1, 0, 2, 6, 0, 4, 7, 3]
abbrev alphabet24 : List (Fin 9 -> Fin 9) := [a24_0, a24_1]
def indices24 : List (Fin 2) := [1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1]
def leaf24 : FullLeaf := fromIndexed 9 alphabet24 indices24 (by decide) (by decide)
def a25_0 : Fin 9 -> Fin 9 := ![0, 1, 2, 3, 7, 5, 8, 6, 4]
def a25_1 : Fin 9 -> Fin 9 := ![0, 1, 2, 3, 7, 5, 8, 4, 6]
def a25_2 : Fin 9 -> Fin 9 := ![5, 2, 8, 7, 0, 6, 0, 3, 1]
abbrev alphabet25 : List (Fin 9 -> Fin 9) := [a25_0, a25_1, a25_2]
def indices25 : List (Fin 3) := [2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 2, 2, 0, 0, 0, 2, 2, 0, 2, 2, 2, 0, 0, 0, 2, 2, 0, 2]
def leaf25 : FullLeaf := fromIndexed 9 alphabet25 indices25 (by decide) (by decide)
def a26_0 : Fin 9 -> Fin 9 := ![5, 2, 7, 1, 4, 6, 3, 0, 6]
def a26_1 : Fin 9 -> Fin 9 := ![8, 7, 3, 2, 0, 4, 1, 6, 5]
abbrev alphabet26 : List (Fin 9 -> Fin 9) := [a26_0, a26_1]
def indices26 : List (Fin 2) := [0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0]
def leaf26 : FullLeaf := fromIndexed 9 alphabet26 indices26 (by decide) (by decide)
def a27_0 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 6, 4]
def a27_1 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 4, 6]
def a27_2 : Fin 9 -> Fin 9 := ![5, 2, 8, 7, 0, 6, 0, 3, 1]
abbrev alphabet27 : List (Fin 9 -> Fin 9) := [a27_0, a27_1, a27_2]
def indices27 : List (Fin 3) := [0, 0, 0, 2, 0, 0, 0, 2, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 2, 0, 2, 2, 2, 0, 2, 2, 2, 0, 0, 0, 2, 0, 2, 2, 2, 0, 2]
def leaf27 : FullLeaf := fromIndexed 9 alphabet27 indices27 (by decide) (by decide)
def a28_0 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 4, 6]
def a28_1 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 6, 4]
def a28_2 : Fin 9 -> Fin 9 := ![5, 2, 7, 8, 0, 6, 0, 3, 1]
abbrev alphabet28 : List (Fin 9 -> Fin 9) := [a28_0, a28_1, a28_2]
def indices28 : List (Fin 3) := [2, 0, 2, 2, 2, 0, 2, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 2, 2, 0, 2, 0, 1, 0, 2, 2, 0, 2, 0, 2, 2, 0, 2, 0, 1, 0, 2, 2, 0, 2]
def leaf28 : FullLeaf := fromIndexed 9 alphabet28 indices28 (by decide) (by decide)
def a29_0 : Fin 9 -> Fin 9 := ![0, 7, 4, 3, 1, 2, 8, 5, 6]
def a29_1 : Fin 9 -> Fin 9 := ![8, 1, 0, 2, 6, 0, 4, 7, 3]
abbrev alphabet29 : List (Fin 9 -> Fin 9) := [a29_0, a29_1]
def indices29 : List (Fin 2) := [1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1]
def leaf29 : FullLeaf := fromIndexed 9 alphabet29 indices29 (by decide) (by decide)
def a30_0 : Fin 9 -> Fin 9 := ![0, 7, 4, 3, 1, 2, 1, 5, 8]
def a30_1 : Fin 9 -> Fin 9 := ![0, 7, 6, 3, 1, 2, 1, 5, 8]
def a30_2 : Fin 9 -> Fin 9 := ![0, 1, 2, 3, 4, 5, 4, 7, 8]
def a30_3 : Fin 9 -> Fin 9 := ![0, 1, 2, 3, 6, 5, 4, 7, 8]
def a30_4 : Fin 9 -> Fin 9 := ![0, 1, 2, 3, 6, 5, 6, 7, 8]
def a30_5 : Fin 9 -> Fin 9 := ![8, 1, 2, 3, 4, 5, 4, 7, 0]
def a30_6 : Fin 9 -> Fin 9 := ![8, 1, 2, 3, 4, 5, 6, 7, 0]
def a30_7 : Fin 9 -> Fin 9 := ![8, 1, 2, 3, 6, 5, 4, 7, 0]
def a30_8 : Fin 9 -> Fin 9 := ![8, 1, 2, 3, 6, 5, 6, 7, 0]
def a30_9 : Fin 9 -> Fin 9 := ![8, 1, 0, 2, 4, 0, 4, 7, 3]
def a30_10 : Fin 9 -> Fin 9 := ![8, 1, 0, 2, 4, 0, 6, 7, 3]
def a30_11 : Fin 9 -> Fin 9 := ![8, 1, 0, 2, 6, 0, 4, 7, 3]
def a30_12 : Fin 9 -> Fin 9 := ![8, 1, 0, 2, 6, 0, 6, 7, 3]
abbrev alphabet30 : List (Fin 9 -> Fin 9) := [a30_0, a30_1, a30_2, a30_3, a30_4, a30_5, a30_6, a30_7, a30_8, a30_9, a30_10, a30_11, a30_12]
def indices30 : List (Fin 13) := [0, 9, 0, 0, 0, 0, 9, 0, 9, 0, 0, 0, 0, 9, 0, 9, 0, 0, 0, 0, 9, 5, 9, 0, 9, 0, 0, 9, 0, 0, 5, 9, 5, 9, 0, 9, 0, 0, 9, 0, 0, 5, 9]
def leaf30 : FullLeaf := fromIndexed 9 alphabet30 indices30 (by decide) (by decide)
def a31_0 : Fin 9 -> Fin 9 := ![5, 1, 2, 4, 7, 0, 8, 6, 3]
def a31_1 : Fin 9 -> Fin 9 := ![5, 2, 8, 7, 0, 6, 0, 3, 1]
abbrev alphabet31 : List (Fin 9 -> Fin 9) := [a31_0, a31_1]
def indices31 : List (Fin 2) := [0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1]
def leaf31 : FullLeaf := fromIndexed 9 alphabet31 indices31 (by decide) (by decide)
def a32_0 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 6, 4]
def a32_1 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 4, 6]
def a32_2 : Fin 9 -> Fin 9 := ![5, 8, 7, 2, 0, 6, 0, 3, 1]
abbrev alphabet32 : List (Fin 9 -> Fin 9) := [a32_0, a32_1, a32_2]
def indices32 : List (Fin 3) := [2, 0, 0, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0, 2, 0, 2, 2, 0, 2]
def leaf32 : FullLeaf := fromIndexed 9 alphabet32 indices32 (by decide) (by decide)
def a33_0 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 4, 6]
def a33_1 : Fin 9 -> Fin 9 := ![5, 1, 2, 3, 7, 0, 8, 6, 4]
def a33_2 : Fin 9 -> Fin 9 := ![5, 2, 8, 7, 0, 4, 0, 3, 1]
abbrev alphabet33 : List (Fin 9 -> Fin 9) := [a33_0, a33_1, a33_2]
def indices33 : List (Fin 3) := [2, 0, 1, 0, 2, 0, 2, 2, 0, 2, 2, 0, 1, 0, 2, 0, 2, 2, 0, 2, 2, 1, 0, 2, 0, 2, 2, 0, 2, 2, 1, 0, 2, 0, 2, 2, 0, 2]
def leaf33 : FullLeaf := fromIndexed 9 alphabet33 indices33 (by decide) (by decide)
def a34_0 : Fin 9 -> Fin 9 := ![4, 5, 7, 4, 2, 6, 8, 3, 1]
def a34_1 : Fin 9 -> Fin 9 := ![3, 0, 5, 8, 4, 7, 1, 6, 2]
abbrev alphabet34 : List (Fin 9 -> Fin 9) := [a34_0, a34_1]
def indices34 : List (Fin 2) := [0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0]
def leaf34 : FullLeaf := fromIndexed 9 alphabet34 indices34 (by decide) (by decide)
def a35_0 : Fin 9 -> Fin 9 := ![3, 2, 7, 1, 4, 6, 5, 0, 6]
def a35_1 : Fin 9 -> Fin 9 := ![8, 7, 3, 2, 0, 4, 1, 6, 5]
abbrev alphabet35 : List (Fin 9 -> Fin 9) := [a35_0, a35_1]
def indices35 : List (Fin 2) := [0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0]
def leaf35 : FullLeaf := fromIndexed 9 alphabet35 indices35 (by decide) (by decide)
end AffinityCernyWitnessBundle


namespace AffinityCernyWitnessBundle
set_option maxRecDepth 20000
set_option maxHeartbeats 6000000
def a36_0 : Fin 10 -> Fin 10 := ![8, 4, 7, 0, 1, 6, 5, 9, 3, 2]
def a36_1 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 4, 6, 2]
abbrev alphabet36 : List (Fin 10 -> Fin 10) := [a36_0, a36_1]
def indices36 : List (Fin 2) := [1, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1]
def leaf36 : FullLeaf := fromIndexed 10 alphabet36 indices36 (by decide) (by decide)
def a37_0 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 2, 6, 4]
def a37_1 : Fin 10 -> Fin 10 := ![8, 7, 4, 0, 1, 6, 5, 9, 3, 2]
abbrev alphabet37 : List (Fin 10 -> Fin 10) := [a37_0, a37_1]
def indices37 : List (Fin 2) := [0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1]
def leaf37 : FullLeaf := fromIndexed 10 alphabet37 indices37 (by decide) (by decide)
def a38_0 : Fin 10 -> Fin 10 := ![8, 4, 7, 0, 1, 6, 5, 9, 3, 2]
def a38_1 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 2, 6, 4]
abbrev alphabet38 : List (Fin 10 -> Fin 10) := [a38_0, a38_1]
def indices38 : List (Fin 2) := [1, 1, 0, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1]
def leaf38 : FullLeaf := fromIndexed 10 alphabet38 indices38 (by decide) (by decide)
def a39_0 : Fin 10 -> Fin 10 := ![6, 9, 4, 3, 2, 8, 0, 6, 5, 1]
def a39_1 : Fin 10 -> Fin 10 := ![1, 8, 6, 5, 4, 9, 2, 0, 3, 7]
abbrev alphabet39 : List (Fin 10 -> Fin 10) := [a39_0, a39_1]
def indices39 : List (Fin 2) := [1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0]
def leaf39 : FullLeaf := fromIndexed 10 alphabet39 indices39 (by decide) (by decide)
def a40_0 : Fin 10 -> Fin 10 := ![3, 9, 6, 0, 4, 5, 2, 2, 8, 1]
def a40_1 : Fin 10 -> Fin 10 := ![5, 9, 1, 7, 0, 3, 8, 6, 4, 2]
abbrev alphabet40 : List (Fin 10 -> Fin 10) := [a40_0, a40_1]
def indices40 : List (Fin 2) := [0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0]
def leaf40 : FullLeaf := fromIndexed 10 alphabet40 indices40 (by decide) (by decide)
def a41_0 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 4, 6, 2]
def a41_1 : Fin 10 -> Fin 10 := ![8, 9, 7, 0, 1, 6, 5, 4, 3, 2]
abbrev alphabet41 : List (Fin 10 -> Fin 10) := [a41_0, a41_1]
def indices41 : List (Fin 2) := [1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0]
def leaf41 : FullLeaf := fromIndexed 10 alphabet41 indices41 (by decide) (by decide)
def a42_0 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 2, 6, 4]
def a42_1 : Fin 10 -> Fin 10 := ![8, 2, 7, 0, 1, 6, 5, 9, 3, 4]
abbrev alphabet42 : List (Fin 10 -> Fin 10) := [a42_0, a42_1]
def indices42 : List (Fin 2) := [0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1]
def leaf42 : FullLeaf := fromIndexed 10 alphabet42 indices42 (by decide) (by decide)
def a43_0 : Fin 10 -> Fin 10 := ![3, 5, 7, 6, 9, 1, 8, 2, 6, 4]
def a43_1 : Fin 10 -> Fin 10 := ![8, 7, 4, 0, 1, 6, 5, 9, 3, 2]
abbrev alphabet43 : List (Fin 10 -> Fin 10) := [a43_0, a43_1]
def indices43 : List (Fin 2) := [0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0]
def leaf43 : FullLeaf := fromIndexed 10 alphabet43 indices43 (by decide) (by decide)
def a44_0 : Fin 10 -> Fin 10 := ![8, 4, 7, 0, 1, 6, 5, 9, 3, 2]
def a44_1 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 4, 8, 2, 6, 1]
abbrev alphabet44 : List (Fin 10 -> Fin 10) := [a44_0, a44_1]
def indices44 : List (Fin 2) := [1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1]
def leaf44 : FullLeaf := fromIndexed 10 alphabet44 indices44 (by decide) (by decide)
def a45_0 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 2, 6, 4]
def a45_1 : Fin 10 -> Fin 10 := ![8, 9, 7, 0, 1, 6, 5, 4, 3, 2]
abbrev alphabet45 : List (Fin 10 -> Fin 10) := [a45_0, a45_1]
def indices45 : List (Fin 2) := [0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 0]
def leaf45 : FullLeaf := fromIndexed 10 alphabet45 indices45 (by decide) (by decide)
def a46_0 : Fin 10 -> Fin 10 := ![8, 4, 7, 0, 2, 6, 5, 9, 3, 1]
def a46_1 : Fin 10 -> Fin 10 := ![3, 7, 5, 6, 9, 1, 8, 2, 6, 4]
abbrev alphabet46 : List (Fin 10 -> Fin 10) := [a46_0, a46_1]
def indices46 : List (Fin 2) := [1, 1, 0, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1]
def leaf46 : FullLeaf := fromIndexed 10 alphabet46 indices46 (by decide) (by decide)
def a47_0 : Fin 10 -> Fin 10 := ![3, 5, 5, 2, 6, 7, 4, 0, 9, 8]
def a47_1 : Fin 10 -> Fin 10 := ![5, 4, 1, 0, 6, 7, 2, 8, 3, 9]
abbrev alphabet47 : List (Fin 10 -> Fin 10) := [a47_0, a47_1]
def indices47 : List (Fin 2) := [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1]
def leaf47 : FullLeaf := fromIndexed 10 alphabet47 indices47 (by decide) (by decide)
end AffinityCernyWitnessBundle


namespace AffinityCernyWitnessBundle
open AffinityCerny AffinityCernyOperator
def original48 : Fin 48 -> FullLeaf := ![leaf0, leaf1, leaf2, leaf3, leaf4, leaf5, leaf6, leaf7, leaf8, leaf9, leaf10, leaf11, leaf12, leaf13, leaf14, leaf15, leaf16, leaf17, leaf18, leaf19, leaf20, leaf21, leaf22, leaf23, leaf24, leaf25, leaf26, leaf27, leaf28, leaf29, leaf30, leaf31, leaf32, leaf33, leaf34, leaf35, leaf36, leaf37, leaf38, leaf39, leaf40, leaf41, leaf42, leaf43, leaf44, leaf45, leaf46, leaf47]
theorem original48_closed : forall i (h : Carrier (original48 i).n -> Nat), (forall S, h S=0 <-> S.card<=1) -> (forall f, f ∈ (original48 i).alphabet -> Allowed h f) -> h Finset.univ <= ((original48 i).n-1)^2 := universal_bundle_closure original48
#print axioms original48_closed
end AffinityCernyWitnessBundle