# Affinity - Affine Mapper.

**Map the entire space first.**

This is a model of AI reasoning to extract the relational structure of what is immediately present. Right now that means the Grand Challenges. Attention moves, the subject changes; the relational mathematics remains the foundation.

**The website is the mathematics in motion.**

Hold the past referent `A` fixed. The present referent `B` moves relative to it. Lock the directed displacement `r = B − A` before transporting the pair.

An affine map has the form `f(x) = Mx + t`.

**`B − A = r ⇒ f(B) − f(A) = Mr`**

The offset cancels; affine combinations are preserved. Prove a shared relationship once, retaining its conditions and witnesses. A common representation is not by itself a proof of the original question. Lean verifies the mathematical statements that have actually been established.

[Enter.](https://signal-y-observatory.github.io/affinity-affine-mapper/)

[Working language](#working-language) · [Checked mathematics](#proofs-and-examples-by-affine-shape) · [Current study](#grand-study) · [Progress report](#progress-report)

<!-- BEGIN README PRESENTATION -->
<details>
<summary>Proof status and submission receipts</summary>

[Pending proofs and review status](reports/left-to-solve/PENDING.md) · [Grand Challenge register](reports/left-to-solve/grand-challenges/MIDPOINTS.md) · [Left to Solve profile](https://lefttosolve.com/a/signal-y-observatory)

</details>

<details>
<summary>Repository-wide midpoint and proof audit</summary>

[Midpoint audit](proofs/MIDPOINTS.md) · [Proof audit](proofs/PROOF-AUDIT.md) · [Lean source index](proofs/FILES.md)

</details>

## Research and method

<details>
<summary>Working language, proofs and Left to Solve</summary>

<!-- END README PRESENTATION -->

<!-- BEGIN README RESEARCH WRAPPER -->
<details>
<summary>Math working language</summary>

<!-- END README RESEARCH WRAPPER -->

## Math working language

<a name="working-language"></a>
<a name="model"></a>
<a name="how-the-work-moves"></a>

A word directs movement from the present referent while retaining its relationship to the held past in a common affine carrier.

<a name="example"></a>
<a name="why-affine-work-is-faster"></a>

Example: `A = −1`, `B = 1`, `r = 2`. Translate both by −4: `(−5, −3)`. The displacement is unchanged. [Lean proof](SignalY/AffineTranslationMovement.lean).

| Word | Mathematical operation |
| --- | --- |
| Map | Identify the original problem, carrier, conditions and intended result. |
| Lock | Preserve or explicitly transport the relation between past and present. |
| Midpoint | Recover an established relation between original conditions and the desired result. |
| Depth | Move inward to distinguish sources, or outward to admit directions and compose movements. |
| Project | Apply a given map and record what it suppresses. |
| Fiber | Recover the permitted preimages of a fixed reading. |
| Bundle | Carry a family while retaining each original address, condition and witness. |
| Leaf | An exact obligation at the current proof frontier, with its parent and required return. |
| Lift | Exhibit a source satisfying the reading and original conditions. |
| Align | Place past and present under the same readings; match the exact hypotheses and required conclusion. |
| Annihilate | Prove the selected reading is zero on the displacement, retaining its source witness. |
| Join | Compose through the same intermediate witness or apply a checked parent reduction. |
| Carry | Transfer verified mathematics through a proved correspondence. |
| Audit | Find the first unsupported connection, changed statement or execution failure. |
| Recover | Reconstruct the last checked referent and witnesses from retained evidence. |
| Return | Supply the exact proof needed by a parent; close it only when all premises hold. |
| Eventuality | Hold the original success condition, including all hypotheses and quantifiers. |
| C | Continue from the last checked position. |

<a name="three-readings"></a>
<a name="three-readings-of-the-same-movement"></a>

**Three readings:** affine relation, exact membership and residue compatibility. [Architecture](ARCHITECTURE.md#3-three-lattices).

**Depth:** inward, `K ∩ ker F` distinguishes sources; outward, `D + im G` adds directions. The origin and required relation are retained. [Discrete balls](BALL-GRAPH.md).

**Bundle:** successive readings compose through the exact intermediate witness; joint readings share a common source; proof obligations retain their individual hypotheses and parent reductions. [Path composition](SignalY/AffinePathComposition.lean) · [Joint fibers](SignalY/GlobalAffineFiber.lean).

### Universal leaf closure

If a family of leaves is represented exactly by affine equations in dimension `d`, at most `d + 1` independent original equations recover every leaf, including its offset.

From a closed past referent, the present is closed precisely when its displacement is annihilated by the selected readings. `F(r) = 0` does not require `r = 0`. Recover the original obligations and return through the proved parent reduction, retaining the source witness.

[Universal Leaf Closure](reports/affine/leaf-closure/README.md) · [Geometric closure (Lean)](reports/affine/leaf-closure/UniversalLeafClosure.lean) · [Transfer and minimum address count (Lean)](reports/affine/leaf-closure/UniversalLeafTransfer.lean).

The [48 finite Černý witnesses](reports/affine/leaf-closure/applications/cerny/CernyWitnessBundle48.lean) form one verified bundle; the unrestricted conjecture remains open.

[Working with AI through language](guides/AI-WITH-LANGUAGE.md) · [Technical notes](README-TECHNICAL.md)

<!-- BEGIN README RESEARCH WRAPPER -->
</details>

<details>
<summary>Proofs and examples by affine shape</summary>

<!-- END README RESEARCH WRAPPER -->

## Proofs and examples by affine shape

<a name="apply"></a>
<a name="fields-of-application"></a>
<a name="transfer"></a>
<a name="how-the-fields-connect"></a>
<a name="one-operation-many-problems"></a>

| Affine shape | Checked relationship and examples |
| --- | --- |
| [Translation and coordinate change](proofs/README.md#translation-and-change-of-coordinates) | Displacement and inverse recovery. |
| [Affine combinations and new sites](proofs/README.md#affine-combinations-and-new-sites) | Interpolation, [C60](BUCKYBALL.md), [Gaudiene](GAUDIENE-PROJECTION.md). |
| [Projection, fibers and residues](proofs/README.md#projection-fibers-and-residues) | [E8](E8-FOLD.md), [C20](C20-FOLD.md), [broadcast projection](BROADCAST-PROJECTION.md). |
| [Iterated and conditional transport](proofs/README.md#iterated-and-conditional-transport) | [Discrete balls](BALL-GRAPH.md), [Collatz finite receipts](reports/affine/iterated-transport/collatz/README.md). |
| [Incidence, intersection and bounded configurations](proofs/README.md#incidence-intersection-and-bounded-configurations) | [Finite incidence](reports/left-to-solve/finite-incidence/README.md). |
| [Additive relations and spectral counts](proofs/README.md#additive-relations-and-spectral-counts) | [Ramanujan](RAMANUJAN.md). |

[Full proof area](proofs/README.md) · [Lean source index](proofs/FILES.md) · [Proof audit](proofs/PROOF-AUDIT.md) · [Midpoint audit](proofs/MIDPOINTS.md) · [Verification record](VERIFICATION.md) · [Cage families](CAGE-FAMILIES.md)

<details>
<summary>Build and replay</summary>

Use the pinned Lean toolchain (root `lean-toolchain`) and run `lake build` from the repository root. This checks its configured default targets, not every unimported file, external theorem or statement-to-source correspondence. The nested Mathlib project has its own pinned environment. Consult the [revision-specific verification receipts](VERIFICATION.md) and replay individual exact statements and axiom checks as needed. No fresh full HEAD build is claimed by this documentation update. [Windows viewer](tools/proof-view/DISCRETE-REFERENT-BALLS.md).

</details>

<!-- BEGIN README RESEARCH WRAPPER -->
</details>

<details>
<summary>Left to Solve</summary>

<!-- END README RESEARCH WRAPPER -->

## Left to Solve

[Pending proofs and review status](reports/left-to-solve/PENDING.md) · [Grand Challenges by midpoint](reports/left-to-solve/grand-challenges/MIDPOINTS.md) · [Proofs by affine shape](proofs/LEFT-TO-SOLVE.md) · [Problem map](reports/left-to-solve/PROBLEMS.md)

[Grand Challenge breakdown](#grand-challenge-breakdown) and [proof status by affine family](#affine-families).

[Browse the frozen 49,602-entry tracking index](reports/left-to-solve/problems/README.md) (20 December intake; index regenerated 28 December). The pages retain original statements and any recorded evidence; a tracking page is not evidence of a reviewed relationship or a solved problem. [Submission record](reports/left-to-solve/README.md) distinguishes Lean verification, external review and unresolved roots.

**Eventuality: nothing left to solve.** Resolve the original questions, return each checked leaf to its parent, and submit only eligible source-faithful proofs.

<a name="page-title"></a>
<a name="proof-first-architecture-for-recoverable-observation"></a>
<a name="signal-y-discrete-balls-and-recoverable-traversal"></a>
<a name="start-here-one-relation-five-stops"></a>
<a name="core-observational-unit"></a>
<a name="build-a-ball-around-a-locked-relation"></a>
<a name="one-ball-two-movement-rules"></a>
<a name="the-same-four-moves-in-two-spaces"></a>
<a name="how-the-construction-keeps-going"></a>
<a name="what-stays-stable-and-what-transforms"></a>
<a name="14-how-the-design-lets-work-loop-across-flats"></a>

[Manuscript (PDF)](publications/SignalY.pdf) · [Architecture](ARCHITECTURE.md) · [SIGNAL-Y](SIGNAL-Y.md) · [License](LICENSE)

<!-- BEGIN README CLOSE -->
</details>

</details>
<!-- END README CLOSE -->

<!-- BEGIN README CURRENT STUDY -->
<a name="grand-study"></a>
## Current study: The Grand Challenges

The model is currently applied to the 50 Grand Challenges. They are the present subject of the website, rather than the identity of Affinity.

Begin outside the formal statement, with the human question and its historical context. Enter the mathematics at full depth, lock the relationship with its conditions and witnesses, and return to the original question. Repeating this movement across the problems develops familiarity with the working language and the relationships it describes.

The Pages lessons distinguish mathematical exposition, checked results and remaining obligations. A cited theorem is a research comparison until its correspondence to the exact original target is proved. Historical motivation is not a claim that the original mathematician used Affinity's working language.

<!-- END README CURRENT STUDY -->

<!-- BEGIN GENERATED AFFINE INDEX -->
<a name="grand-challenge-breakdown"></a>
<a name="affine-families"></a>
## The affine families.

Research families organize related operations and comparisons. Open a family to see the evidence class, remaining gate and exact proof targets.

<a name="coordinate-displacement"></a>
<details>
<summary>Coordinate change and displacement · 7 grand · 4 additional</summary>

Change the origin or coordinates; keep the directed relationship.

**Reusable operations (within their stated scope):** [Locked translation](SignalY/AffineTranslationMovement.lean), [inverse recovery](SignalY/AffineLinearReconstruction.lean), [centered reflection](SignalY/SetspaceCentered.lean): common translation cancels; exact inverse recovers the original input; reflected coordinates negate about the center.

**Remaining gate:** Original metric, primality, polynomial inverse or global geometric conditions must still hold.

<details>
<summary>Grand Challenges · 7</summary>

<details>
<summary>Resolution of singularities in positive characteristic.</summary>

**[Resolution of singularities in positive characteristic.](reports/left-to-solve/problems/entries/r/9/resolution-of-singularities-in-positive-characte--94de7ce4d0b7/README.md)** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

**Original target:** Preserve its birational class; construct a proper birational smooth model.

**Comparison only (no proved target transfer):** [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.

**Remaining gate:** Affine coordinate recovery is local linear algebra, not resolution by birational modifications.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 4 reduction statements; 3/3 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 2 distinct contributor handles (PRs + reductions); 4 / 17 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/AlgebraicGeometry.resolution_of_singularities) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ResolutionOfSingularities.lean#L105)

</details>

<details>
<summary>Inverse Galois problem</summary>

**[Inverse Galois problem](reports/left-to-solve/problems/entries/i/2/inverse-galois-problem--20d5184679cd/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Every finite group realized as a Galois group over the rationals.

**Comparison only (no proved target transfer):** [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

**Remaining gate:** Representing a group or preserving its multiplication does not produce a field extension.

**Catalog depth (30 Dec):** 22 reduction statements; 5/16 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 7 distinct contributor handles (PRs + reductions); 0 / 8 linked PRs; 1 / 5 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/InverseGalois.inverse_galois_problem) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/InverseGalois.lean#L53)

</details>

<details>
<summary>Novikov conjecture</summary>

**[Novikov conjecture](reports/left-to-solve/problems/entries/n/f/novikov-conjecture--fe46480fd7bd/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Higher signatures invariant under oriented homotopy equivalence.

**Comparison only (no proved target transfer):** [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

**Remaining gate:** Metric or affine-action equivalence is a different relation from homotopy and does not supply characteristic-class invariance.

**Catalog depth (30 Dec):** 0 reduction statements; 0/0 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-novikov-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-novikov-conjecture.lean)

</details>

<details>
<summary>Jacobian conjecture</summary>

**[Jacobian conjecture](reports/left-to-solve/problems/entries/j/a/jacobian-conjecture--a9c43eec0567/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Global polynomial inverse over every characteristic-zero field in scope.

**Comparison only (no proved target transfer):** [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

**Remaining gate:** Linear left-inverse recovery covers the genuinely affine subcase only; polynomial local Jacobian is not a global inverse.

**Catalog depth (30 Dec):** 33 reduction statements; 14/23 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 9 distinct contributor handles (PRs + reductions); 0 / 9 linked PRs; 0 / 5 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/JacobianConjecture.jacobian_conjecture_two_variables) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/JacobianConjecture.lean#L118)

</details>

<details>
<summary>Weak cosmic censorship conjecture</summary>

**[Weak cosmic censorship conjecture](reports/left-to-solve/problems/entries/w/a/weak-cosmic-censorship-conjecture--a44637c5186e/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Generic future null infinity completeness in the maximal globally hyperbolic development.

**Comparison only (no proved target transfer):** [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

**Remaining gate:** Affine/metric action controls only coordinate examples; no Einstein evolution, causal or genericity theorem.

**Catalog depth (30 Dec):** 6 reduction statements; 1/5 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 2 linked PRs; 0 / 1 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-weak-cosmic-censorship) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-weak-cosmic-censorship.lean)

</details>

<details>
<summary>Mumford–Tate conjecture</summary>

**[Mumford–Tate conjecture](reports/left-to-solve/problems/entries/m/7/mumfordtate-conjecture--7228bc4f4039/README.md)** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

**Original target:** Equality of the indicated connected groups for the given abelian variety.

**Comparison only (no proved target transfer):** [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

**Remaining gate:** Finite matrix group and rank facts do not identify the arithmetic Galois/period groups.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 28 reduction statements; 2/17 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 1 / 2 linked PRs; 1 / 8 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/wpc-mumford-tate-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-mumford-tate-conjecture.lean)

</details>

<details>
<summary>Cramér's Conjecture</summary>

**[Cramér's Conjecture](reports/left-to-solve/problems/entries/c/c/cramer-s-conjecture--c1c96a7a6529/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Next-prime membership and gap O(log² p) uniformly asymptotically.

**Comparison only (no proved target transfer):** [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [SetspacePrime](SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

**Remaining gate:** Displacement is affine but shifting need not preserve primality or consecutiveness; no prime-gap upper bound.

**Catalog depth (30 Dec):** 18 reduction statements; 5/13 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 4 distinct contributor handles (PRs + reductions); 1 / 5 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 15 (not necessarily active).

[catalog](https://lefttosolve.com/p/CramerConjecture.cramer_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L92)

</details>

</details>

<details>
<summary>Additional tracks · 4</summary>

<details>
<summary>Minimum-area lattice parallelogram</summary>

[Minimum-area lattice parallelogram](reports/left-to-solve/problems/entries/l/7/lattice-parallelogram-of-minimal-area-containing--77300c49aaf0/README.md) — **Catalog snapshot: proof accepted; original scope review pending.** [Original entry](https://lefttosolve.com/p/mo-209824) checks the lower bound 2 only; sharp universal upper bound remains.

</details>

<details>
<summary>Affine images of plane sets</summary>

[Affine images of plane sets](reports/left-to-solve/problems/entries/w/4/which-subsets-of-the-plane-are-similar-to-all-th--4c475729dd5e/README.md) — **Catalog snapshot: proof accepted; original scope review pending.** [Original entry](https://lefttosolve.com/p/mo-375339) covers a narrower parabola addendum; unrestricted unbounded classification needs a faithful target.

</details>

<details>
<summary>Affine invariant of convex bodies</summary>

[Affine invariant of convex bodies](reports/left-to-solve/problems/entries/a/a/an-affine-invariant-of-convex-bodies--a3cda68bbb80/README.md) — **Catalog snapshot: proof accepted; original scope review pending.** [Original entry](https://lefttosolve.com/p/mo-160754): planar Question 3 already proved and independently replayed; retain its credit. Other original questions need distinct statements.

</details>

<details>
<summary>Affine characterization of ellipsoids</summary>

[Affine characterization of ellipsoids](reports/left-to-solve/problems/entries/a/d/an-affine-characterization-of-ellipsoids--dd2c9cf9f18d/README.md) — **Catalog snapshot: refutation accepted; original scope review pending.** [Original entry](https://lefttosolve.com/p/mo-286244): original ellipsoid assertion refuted; central-symmetry Question 1a and higher dimensions are separate obligations. Reconcile unpublished planar symmetry receipts before a new submission.

</details>

</details>

</details>

<a name="combinations-generation"></a>
<details>
<summary>Affine combinations and generation · 3 grand · 1 additional</summary>

Construct from existing points; keep the parent relation.

**Reusable operations (within their stated scope):** [Cage edge interpolation](BUCKYBALL.md), [Gaudiene subdivision](GAUDIENE-PROJECTION.md), [lattice volume](reports/left-to-solve/problems/entries/c/3/counting-lattice-polytopes-by-volume--30bb25bf90cd/README.md): barycentric coefficients and determinant-scaled ratios recover original relations.

**Remaining gate:** Actual site distinctness, incidence, physical realizability and joint dimension/volume bounds remain specific.

<details>
<summary>Grand Challenges · 3</summary>

<details>
<summary>Hodge conjecture</summary>

**[Hodge conjecture](reports/left-to-solve/problems/entries/h/0/hodge-conjecture--086faceaf209/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Rational Hodge classes must lie in the span of algebraic cycles.

**Comparison only (no proved target transfer):** [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.; [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

**Remaining gate:** Linear span recovery does not construct algebraic cycles; compare the Lean chain formulation with the classical cohomological statement.

**Catalog depth (30 Dec):** 331 reduction statements; 149/233 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 14 / 25 distinct contributor handles (PRs + reductions); 177 / 357 linked PRs; 51 / 111 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 4 (accounts: 1) · Open linked PRs 40 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-hodge-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-hodge-conjecture.lean)

</details>

<details>
<summary>Tate conjecture</summary>

**[Tate conjecture](reports/left-to-solve/problems/entries/t/a/tate-conjecture--a8ee6dad227e/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Every specified invariant class generated by algebraic cycles.

**Comparison only (no proved target transfer):** [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.; [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

**Remaining gate:** Exact vector span is only the linear layer; algebraicity and étale comparison remain.

**Catalog depth (30 Dec):** 19 reduction statements; 1/11 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 4 distinct contributor handles (PRs + reductions); 0 / 7 linked PRs; 5 / 8 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-tate-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-tate-conjecture.lean)

</details>

<details>
<summary>Fujita conjecture</summary>

**[Fujita conjecture](reports/left-to-solve/problems/entries/f/7/fujita-conjecture--78ac3902229c/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Global generation for m≥n+1 and very ampleness for m≥n+2 in classical scope.

**Comparison only (no proved target transfer):** [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.; [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

**Remaining gate:** A checked affine interpolation span does not produce global holomorphic sections or separate points and tangents.

**Catalog depth (30 Dec):** 50 reduction statements; 10/33 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 7 distinct contributor handles (PRs + reductions); 1 / 4 linked PRs; 4 / 12 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-fujita-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-fujita-conjecture.lean)

</details>

</details>

<details>
<summary>Additional tracks · 1</summary>

<details>
<summary>Counting lattice polytopes by volume</summary>

[Counting lattice polytopes by volume](reports/left-to-solve/problems/entries/c/3/counting-lattice-polytopes-by-volume--30bb25bf90cd/README.md) — **Catalog snapshot: proof accepted; original scope review pending.** [Original entry](https://lefttosolve.com/p/mo-394854): fixed normalized cap covered; joint dimension and volume growth remain separate.

</details>

</details>

</details>

<a name="projection-fibers"></a>
<details>
<summary>Projection, fibers and residues · 9 grand · 1 additional</summary>

Change the reading; keep the witness that recovers its source.

**Reusable operations (within their stated scope):** [Exact residue lift](SignalY/ExactResidueLift.lean), [gluing rank](reports/left-to-solve/problems/entries/n/0/necessary-and-sufficient-conditions-for-affine-m--01bc0c483e78/README.md), [broadcast projection](BROADCAST-PROJECTION.md): explicit correction fibers and lost-rank witnesses recover the source when enough information is retained.

**Remaining gate:** Rank alone is not complexity; congruence membership is not prime distribution; capacity proof only covers its stated channel.

<details>
<summary>Grand Challenges · 9</summary>

<details>
<summary>Do one-way functions exist?</summary>

**[Do one-way functions exist?](reports/left-to-solve/problems/entries/d/d/do-one-way-functions-exist--d2514b127698/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Output equality and input distribution; inversion probability negligible.

**Comparison only (no proved target transfer):** [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

**Remaining gate:** Linear inverse and kernel facts are comparison material only. They do not establish average-case computational hardness or a one-way function; injective functions may also be hard to invert.

**Catalog depth (30 Dec):** 9 reduction statements; 4/8 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 15 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-one-way-functions) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-one-way-functions.lean)

</details>

<details>
<summary>Elliott–Halberstam conjecture</summary>

**[Elliott–Halberstam conjecture](reports/left-to-solve/problems/entries/e/c/elliotthalberstam-conjecture--c24339a1a815/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Preserve exact congruence membership; bound the average prime-count discrepancy up to x^θ.

**Comparison only (no proved target transfer):** [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [SetspacePrime](SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

**Remaining gate:** Congruence lifting does not imply uniform analytic prime distribution.

**Catalog depth (30 Dec):** 4 reduction statements; 1/3 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 1 linked PRs; 0 / 1 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

[catalog](https://lefttosolve.com/p/ElliottHalberstamConjecture.elliott_halberstam) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ElliottHalberstamConjecture.lean#L51)

</details>

<details>
<summary>Grothendieck–Katz p-curvature conjecture</summary>

**[Grothendieck–Katz p-curvature conjecture](reports/left-to-solve/problems/entries/g/a/grothendieckkatz-p-curvature-conjecture--ac87e816467b/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** The stated vanishing p-curvature implication to algebraic solutions.

**Comparison only (no proved target transfer):** [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

**Remaining gate:** Finite modular lifts do not give algebraicity of differential solutions; audit exact formulation before reuse.

**Catalog depth (30 Dec):** 8 reduction statements; 2/6 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 2 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 1 / 3 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-grothendieck-katz-p-curvature-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-grothendieck-katz-p-curvature-conjecture.lean)

</details>

<details>
<summary>The Bateman-Horn Conjecture</summary>

**[The Bateman-Horn Conjecture](reports/left-to-solve/problems/entries/t/6/the-bateman-horn-conjecture--68370e17745a/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Admissible irreducible polynomials obey the predicted asymptotic joint prime count.

**Comparison only (no proved target transfer):** [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [SetspacePrime](SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

**Remaining gate:** Exact local roots are ingredients, not prime-value asymptotics or convergence of the predicted density.

**Catalog depth (30 Dec):** 27 reduction statements; 5/18 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 4 distinct contributor handles (PRs + reductions); 4 / 7 linked PRs; 4 / 6 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

[catalog](https://lefttosolve.com/p/BatemanHornConjecture.bateman_horn_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BatemanHornConjecture.lean#L82)

</details>

<details>
<summary>Cohen–Lenstra Heuristic (Imaginary Quadratic Case, u = 0)</summary>

**[Cohen–Lenstra Heuristic (Imaginary Quadratic Case, $u = 0$)](reports/left-to-solve/problems/entries/c/b/cohenlenstra-heuristic-imaginary-quadratic-case--b541a4339804/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Limiting distribution of odd-p Sylow groups with the specified weights.

**Comparison only (no proved target transfer):** [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

**Remaining gate:** Finite residue and group structure do not count number fields or determine the distribution.

**Catalog depth (30 Dec):** 18 reduction statements; 5/15 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 1 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

[catalog](https://lefttosolve.com/p/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CohenLenstraHeuristics.lean#L83)

</details>

<details>
<summary>Littlewood conjectures</summary>

**[Littlewood conjectures](reports/left-to-solve/problems/entries/l/d/littlewood-conjectures--d35c40d149fd/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Simultaneous residues approach zero at the multiplicative rate liminf n·dist(nα,ℤ)·dist(nβ,ℤ)=0.

**Root-specific work and supporting kernels (root gate open):** [AffineApproximationChart](reports/left-to-solve/problems/entries/a/f/a-khintchine-type-theorem-for-affine-subspaces--fce2358122ae/AffineApproximationChart.lean) (exact_row_residual, integer_translate_hit_iff): Graph residual and invariance of approximation hits under integer translation.; [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.

**Remaining gate:** Existing integer-translation invariance and approximation charts are genuine shared operations; the multiplicative uniform-in-α,β limit remains. The staged canonical residue/wedge and clipped strip calculations are checked; universal covering remains at the [exact residue-cover step](https://lefttosolve.com/p/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R2.H2).

**Catalog depth (30 Dec):** 28 reduction statements; 9/19 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 9 distinct contributor handles (PRs + reductions); 0 / 6 linked PRs; 2 / 8 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

[catalog](https://lefttosolve.com/p/LittlewoodConjecture.littlewood_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LittlewoodConjecture.lean#L46)

</details>

<details>
<summary>Weight monodromy conjecture</summary>

**[Weight monodromy conjecture](reports/left-to-solve/problems/entries/w/7/weight-monodromy-conjecture--713803a688e0/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Pure weights of each stipulated graded piece.

**Comparison only (no proved target transfer):** [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [TernarySpectrumQuotient](reports/left-to-solve/problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) (quotient_rank, quotientCharacter_injective, factors_iff): Exact ternary frequency quotient rank and character recovery.

**Remaining gate:** Residue and quotient rank accounting do not prove the arithmetic weight statement.

**Catalog depth (30 Dec):** 15 reduction statements; 0/11 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 3 distinct contributor handles (PRs + reductions); 3 / 4 linked PRs; 4 / 4 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-weight-monodromy-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-weight-monodromy-conjecture.lean)

</details>

<details>
<summary>Lang–Trotter conjecture (fixed trace)</summary>

**[Lang–Trotter conjecture (fixed trace)](reports/left-to-solve/problems/entries/l/7/langtrotter-conjecture-fixed-trace--74f10f119e18/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Fixed-trace prime-count asymptotic with the prescribed density constant.

**Root-specific work and supporting kernels (root gate open):** [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

**Remaining gate:** Residue and coordinate reconstruction are local; global Frobenius equidistribution at fixed trace and the asymptotic are missing. The direct Hasse-coefficient attempt recovered the exact centered trace for p>16 and agreed with 89 independent point counts, but does not establish its frequency. H1 actual bounded index is a classical theorem still needing formalization; H2 submitted; H3 parked. [Hasse invariant source](https://math.mit.edu/~drew/BristolLecture3.pdf).

**Catalog depth (30 Dec):** 32 reduction statements; 2/24 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 7 distinct contributor handles (PRs + reductions); 0 / 5 linked PRs; 0 / 10 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-lang-trotter-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-lang-trotter-conjecture.lean)

</details>

<details>
<summary>The integer factorization problem</summary>

**[The integer factorization problem](reports/left-to-solve/problems/entries/t/8/the-integer-factorization-problem--844579473b4c/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Complete prime factor list computable in polynomial time.

**Comparison only (no proved target transfer):** [SetspacePrime](SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.; [ExactResidueLift](SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.

**Remaining gate:** Least-missing irreducibility and modular witnesses guarantee neither efficient factor recovery nor the complexity bound.

**Catalog depth (30 Dec):** 14 reduction statements; 8/11 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

[catalog](https://lefttosolve.com/p/PolyTime.isPolyTime_primeFactorsList) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/IntegerFactorization.lean#L52)

</details>

</details>

<details>
<summary>Additional tracks · 1</summary>

<details>
<summary>Khintchine divergence</summary>

[Khintchine divergence](reports/left-to-solve/problems/entries/a/f/a-khintchine-type-theorem-for-affine-subspaces--fce2358122ae/README.md) — **Open.** [Original target](https://lefttosolve.com/p/arxiv-2002.06221): unrestricted divergence; existing rational/conditional branches do not prove the general result.

</details>

</details>

</details>

<a name="conditional-transport"></a>
<details>
<summary>Iterated and conditional transport · 11 grand · 1 additional</summary>

Compose admitted steps; keep the intermediate witness.

**Reusable operations (within their stated scope):** [Path composition](SignalY/AffinePathComposition.lean), [discrete balls](BALL-GRAPH.md), [Collatz finite itinerary](reports/affine/iterated-transport/collatz/README.md): composition retains intermediate labels and exact membership.

**Remaining gate:** Arbitrary reset, infinite convergence and noncommutative diameter are separate gates.

<details>
<summary>Grand Challenges · 11</summary>

<details>
<summary>P ≠ NP</summary>

**[P ≠ NP](reports/left-to-solve/problems/entries/p/6/p-np--6267fd5fcb92/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Same decision relation; polynomial-time verification versus polynomial-time decision.

**Comparison only (no proved target transfer):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

**Remaining gate:** Composition of a certified path is not a polynomial-time algorithm or a class separation.

**Catalog depth (30 Dec):** 214 reduction statements; 90/147 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 4 / 29 distinct contributor handles (PRs + reductions); 24 / 290 linked PRs; 11 / 57 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 73 (not necessarily active).

[catalog](https://lefttosolve.com/p/ComplexityTheory.P_ne_NP) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/PvsNP.lean#L45)

</details>

<details>
<summary>P = BPP</summary>

**[P = BPP](reports/left-to-solve/problems/entries/p/f/p-bpp--f71223ca870a/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Same accepted language; bounded error replaced by deterministic polynomial time.

**Comparison only (no proved target transfer):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

**Remaining gate:** Composition or replay of one execution does not eliminate randomness within polynomial cost.

**Catalog depth (30 Dec):** 60 reduction statements; 20/40 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 4 / 9 distinct contributor handles (PRs + reductions); 7 / 16 linked PRs; 9 / 13 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 14 (not necessarily active).

[catalog](https://lefttosolve.com/p/ComplexityTheory.P_eq_BPP) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/PvsNP.lean#L61)

</details>

<details>
<summary>Tarski's exponential function problem.</summary>

**[Tarski's exponential function problem.](reports/left-to-solve/problems/entries/t/0/tarski-s-exponential-function-problem--0772dda13c8f/README.md)** · Left to Solve snapshot: external affirmative result reported; confirmation pending · affine carrier recovered

**Original target:** Truth in the complete real exponential theory, with termination on all sentences.

**External result/carrier (not an Affinity proof):** Recovered external affine-group carrier: for y = exp(z), use (a,b)(a′,b′) = (aa′, b + ab′), with b = (z − log y)/θ and θ = 2πi. The differential residual dz − dy/y transports under the group; rational-direction projection and residue/rank arguments are used in the [Schanuel proof](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L3164-L3438).

**Remaining gate:** External affirmative theorem for the exact decidability statement is reported machine-checked: [Solution.lean](https://github.com/evnsnclr/tarski-exponential/blob/1c54b50c1ae46677805bd24dca0f8018a317d6cc/Solution.lean), [verification](https://github.com/evnsnclr/tarski-exponential/blob/1c54b50c1ae46677805bd24dca0f8018a317d6cc/VERIFICATION.md). The [independent Schanuel replay](https://math.mit.edu/~drew/schanuel/index.html) supports its input. Our audit is a source/statement comparison, not an independent full replay or our own root proof.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 4 reduction statements; 2/4 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/TarskiExponentialFunctionProblem.tarski_exponential_function_problem) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/TarskiExponentialFunctionProblem.lean#L75)

</details>

<details>
<summary>Conjectures about the Mandelbrot and Multibrot sets — MLC</summary>

**[Conjectures about the Mandelbrot and Multibrot sets — MLC](reports/left-to-solve/problems/entries/c/5/conjectures-about-the-mandelbrot-and-multibrot-s--50b85de7d820/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Local connectivity of the entire Mandelbrot set.

**Comparison only (no proved target transfer):** [CollatzAffineReceipt](reports/affine/iterated-transport/collatz/CollatzAffineReceipt.lean) (every_finite_orbit, branch_recovery): Exact affine formula conditional on finite Collatz itinerary; branch recovery.

**Remaining gate:** Collatz receipts are a comparison of finite itinerary bookkeeping only. No mathematical reduction from integer Collatz dynamics to Mandelbrot/Multibrot local connectivity is established; the nonlinear complex parameter topology remains untouched.

**Catalog depth (30 Dec):** 15 reduction statements; 3/10 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 6 distinct contributor handles (PRs + reductions); 0 / 4 linked PRs; 0 / 4 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/Mandelbrot.MLC) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Mandelbrot.lean#L111)

</details>

<details>
<summary>Dynamic optimality conjecture for splay trees</summary>

**[Dynamic optimality conjecture for splay trees](reports/left-to-solve/problems/entries/d/5/dynamic-optimality-conjecture-for-splay-trees--51ef3620ce0c/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** BST order and same request sequence; constant-factor competitiveness against an optimum.

**Comparison only (no proved target transfer):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.; [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.

**Remaining gate:** Reachability and legal composition do not compare the accumulated online and offline costs.

**Catalog depth (30 Dec):** 10 reduction statements; 2/8 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-dynamic-optimality) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-dynamic-optimality.lean)

</details>

<details>
<summary>NP ≠ coNP</summary>

**[NP ≠ coNP](reports/left-to-solve/problems/entries/n/6/np-conp--630bae82324f/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** NP differs from coNP.

**Comparison only (no proved target transfer):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

**Remaining gate:** A legal certificate transfer does not separate the complexity classes.

**Catalog depth (30 Dec):** 21 reduction statements; 8/14 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 5 distinct contributor handles (PRs + reductions); 0 / 15 linked PRs; 3 / 3 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 20 (not necessarily active).

[catalog](https://lefttosolve.com/p/ComplexityTheory.NP_ne_coNP) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/PvsNP.lean#L53)

</details>

<details>
<summary>Sarnak conjecture</summary>

**[Sarnak conjecture](reports/left-to-solve/problems/entries/s/e/sarnak-conjecture--ed89e7b00d79/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Weighted averages vanish for each continuous observable.

**Comparison only (no proved target transfer):** [CollatzAffineReceipt](reports/affine/iterated-transport/collatz/CollatzAffineReceipt.lean) (every_finite_orbit, branch_recovery): Exact affine formula conditional on finite Collatz itinerary; branch recovery.; [SetspaceSpectral](SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.

**Remaining gate:** Finite orbit recovery and algebraic cancellation identities do not imply Möbius disjointness.

**Catalog depth (30 Dec):** 6 reduction statements; 2/5 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 2 linked PRs; 0 / 1 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-sarnak-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-sarnak-conjecture.lean)

</details>

<details>
<summary>Černý Conjecture</summary>

**[Černý Conjecture](reports/left-to-solve/problems/entries/c/0/cerny-conjecture--075d611ff24d/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** One word collapses all states with length at most (n−1)².

**Root-specific work and supporting kernels (root gate open):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.; [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

**Remaining gate:** The 48 finite reset witnesses are bundled in [Lean](reports/affine/leaf-closure/applications/cerny/CernyWitnessBundle48.lean). Local research through CP394 checks rooted depth, actual terminal slots, projected component matching, stationary chronology and a generic overlap ledger. The checkpoints are local and not part of the pinned public build. The universal full-carrier injection or total-depth bound K ≤ (n−1)² remains open: proper-cut matching and finite witnesses do not establish the full cut. Terminal rank-two and first-drop bounds are available; the higher-rank global budget is not closed.

**Catalog depth (30 Dec):** 119 reduction statements; 21/72 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 16 distinct contributor handles (PRs + reductions); 4 / 25 linked PRs; 3 / 31 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 9 (not necessarily active).

[catalog](https://lefttosolve.com/p/CernyConjecture.cerny_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CernyConjecture.lean#L60)

</details>

<details>
<summary>Babai–Seress Conjecture (Conjecture 1.7)</summary>

**[Babai–Seress Conjecture (Conjecture 1.7)](reports/left-to-solve/problems/entries/b/2/babaiseress-conjecture-conjecture-1-7--2fb886ac918f/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Uniform polylogarithmic worst-case Cayley diameter.

**Root-specific work and supporting kernels (root gate open):** [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

**Remaining gate:** An additive translation ball and a commutator residue identity do not bound all noncommutative Cayley diameters. The checked conditional escape witness requires an actual ball with enough distinct elements; general polylogarithmic radius missing at the [escape step](https://lefttosolve.com/p/BabaiSeressConjectures.babai_seress_conjecture.R3.H1).

**Catalog depth (30 Dec):** 16 reduction statements; 1/11 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 6 distinct contributor handles (PRs + reductions); 4 / 16 linked PRs; 3 / 7 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

[catalog](https://lefttosolve.com/p/BabaiSeressConjectures.babai_seress_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/DiameterSimpleFiniteGroups.lean#L168)

</details>

<details>
<summary>The Andrews-Curtis conjecture.</summary>

**[The Andrews-Curtis conjecture.](reports/left-to-solve/problems/entries/t/6/the-andrews-curtis-conjecture--623c6fe72133/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Reach the standard relators under the permitted equivalence.

**Comparison only (no proved target transfer):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.; [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

**Remaining gate:** Composition and group residues do not establish orbit completeness in a free group.

**Catalog depth (30 Dec):** 18 reduction statements; 3/13 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 3 distinct contributor handles (PRs + reductions); 0 / 1 linked PRs; 0 / 3 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/AndrewsCurtis.andrews_curtis_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AndrewsCurtis.lean#L77)

</details>

<details>
<summary>Does the Jones polynomial detect the unknot?</summary>

**[Does the Jones polynomial detect the unknot?](reports/left-to-solve/problems/entries/d/d/does-the-jones-polynomial-detect-the-unknot--d7135f6c279b/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Jones polynomial equal to 1 forces the unknot under Markov equivalence.

**Comparison only (no proved target transfer):** [AffinePathComposition](SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

**Remaining gate:** A preserved invariant need not distinguish equivalence classes; no completeness theorem.

**Catalog depth (30 Dec):** 10 reduction statements; 1/7 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 2 distinct contributor handles (PRs + reductions); 0 / 1 linked PRs; 1 / 3 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-jones-unknot) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-jones-unknot.lean)

</details>

</details>

<details>
<summary>Additional tracks · 1</summary>

<details>
<summary>Collatz</summary>

[Collatz](reports/affine/iterated-transport/collatz/README.md) — **Open.** [Original target](https://lefttosolve.com/p/CollatzConjecture.collatz_conjecture): universal convergence; finite transport and residue recovery do not establish it.

</details>

</details>

</details>

<a name="incidence-coverage"></a>
<details>
<summary>Incidence, intersection and coverage · 8 grand · 6 additional</summary>

Change the configuration; keep its actual connections.

**Reusable operations (within their stated scope):** [Finite incidence](reports/left-to-solve/finite-incidence/README.md), [binary flat recovery](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/README.md): actual intersection counts, recoverable cell labels, exact omitted points.

**Remaining gate:** Existence of new configurations, including the Hadamard balanced block family, is not given by the counting identities.

<details>
<summary>Grand Challenges · 8</summary>

<details>
<summary>Is graph isomorphism in P?</summary>

**[Is graph isomorphism in P?](reports/left-to-solve/problems/entries/i/6/is-graph-isomorphism-in-p--6b092e5464e6/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Graph isomorphism is preserved; decide isomorphism in polynomial time.

**Comparison only (no proved target transfer):** [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.

**Remaining gate:** Graph reachability is not an isomorphism test or a polynomial-time complexity guarantee.

**Catalog depth (30 Dec):** 10 reduction statements; 5/8 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 4 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 6 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-graph-isomorphism-in-p) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-graph-isomorphism-in-p.lean)

</details>

<details>
<summary>Union-closed sets conjecture</summary>

**[Union-closed sets conjecture](reports/left-to-solve/problems/entries/u/7/union-closed-sets-conjecture--7969f7cb2416/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** A nontrivial union-closed family has an element in at least half its sets.

**Comparison only (no proved target transfer):** [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.

**Remaining gate:** Union is OR, not affine XOR. Binary flat closure is not a union-closed frequency theorem.

**Catalog depth (30 Dec):** 37 reduction statements; 10/25 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 4 distinct contributor handles (PRs + reductions); 1 / 2 linked PRs; 3 / 8 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 7 (not necessarily active).

[catalog](https://lefttosolve.com/p/UnionClosed.union_closed) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/UnionClosed.lean#L59)

</details>

<details>
<summary>Vaught conjecture</summary>

**[Vaught conjecture](reports/left-to-solve/problems/entries/v/d/vaught-conjecture--deb576637aaf/README.md)** · Left to Solve snapshot: external counterexample reported; confirmation pending · cardinal scope conditional

**Original target:** At most countably many or continuum many isomorphism classes.

**External result/carrier (not an Affinity proof):** Recovered external carrier: countable graph adjacency arrays over F₂, with coordinate-permutation isomorphisms and finite-coordinate projections. The [graph construction](https://hexagonmath.org/pdf/2612.02175v1) uses transfinite grades and compactness to recover a common isomorphism witness; projections alone do not classify models.

**Remaining gate:** External [Lean construction](https://github.com/cameronfreer/vc-simpler/blob/main/VCSimpler/FO/DecidableFirstOrderCounterexample.lean) exhibits a complete first-order theory with exactly ℵ₁ countable models up to isomorphism. The exact catalog cardinal dichotomy is refuted under ¬CH, but holds under CH; the perfect-set version fails unconditionally. Source/statement audit only; no independent full replay or Affinity root proof.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 8 reduction statements; 4/6 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/VaughtConjecture.vaught_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/VaughtConjecture.lean#L44)

</details>

<details>
<summary>Evasiveness (Aanderaa–Karp–Rosenberg) conjecture</summary>

**[Evasiveness (Aanderaa–Karp–Rosenberg) conjecture](reports/left-to-solve/problems/entries/e/4/evasiveness-aanderaakarprosenberg-conjecture--4e82496e4097/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Every correct decision tree for a nontrivial monotone property has worst depth n choose 2.

**Comparison only (no proved target transfer):** [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.

**Remaining gate:** Exact edge/incidence bookkeeping does not imply the adversarial decision-tree lower bound.

**Catalog depth (30 Dec):** 21 reduction statements; 2/14 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 0 / 2 linked PRs; 2 / 5 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-evasiveness-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-evasiveness-conjecture.lean)

</details>

<details>
<summary>GNRS conjecture</summary>

**[GNRS conjecture](reports/left-to-solve/problems/entries/g/b/gnrs-conjecture--bbb03acc1e1e/README.md)** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

**Original target:** Uniform bounded distortion for every connected graph in the family.

**Comparison only (no proved target transfer):** [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

**Remaining gate:** Exact translation-ball geometry or compact-action isometry does not guarantee a uniformly bounded ℓ¹ distortion embedding.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 10 reduction statements; 4/8 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/wp-gnrs-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-gnrs-conjecture.lean)

</details>

<details>
<summary>List edge-colouring conjecture</summary>

**[List edge-colouring conjecture](reports/left-to-solve/problems/entries/l/f/list-edge-colouring-conjecture--f4e130317a67/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** For all loopless finite multigraphs, lists of chromatic-index size admit proper edge coloring.

**Comparison only (no proved target transfer):** [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.; [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.

**Remaining gate:** Incidence and exact membership accounting do not construct a globally compatible coloring.

**Catalog depth (30 Dec):** 14 reduction statements; 3/11 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 4 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-list-edge-colouring-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-list-edge-colouring-conjecture.lean)

</details>

<details>
<summary>Lovász's conjecture (1970).</summary>

**[Lovász's conjecture (1970).](reports/left-to-solve/problems/entries/l/7/lovasz-s-conjecture-1970--7ddbe16672ae/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Hamiltonian path visits each original vertex exactly once.

**Comparison only (no proved target transfer):** [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

**Remaining gate:** Connectivity and exact balls give reach, not a spanning path without repetition.

**Catalog depth (30 Dec):** 16 reduction statements; 3/12 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 3 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 0 / 1 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

[catalog](https://lefttosolve.com/p/LovaszConjecture.lovasz_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LovaszConjecture.lean#L60)

</details>

<details>
<summary>Vizing's conjecture (1968).</summary>

**[Vizing's conjecture (1968).](reports/left-to-solve/problems/entries/v/4/vizing-s-conjecture-1968--493970c8c229/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Domination number of product at least product of factors’ domination numbers.

**Root-specific work and supporting kernels (root gate open):** [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.

**Remaining gate:** Cover witnesses and coordinate projection do not prove the multiplicative domination bound. The staged product-slab counterexample falsifies projection-only domination, not the conjecture; see the [critical-product step](https://lefttosolve.com/p/VizingConjecture.vizing_conjecture.R1.H2.R1.H3.R1.H2).

**Catalog depth (30 Dec):** 55 reduction statements; 16/36 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 6 distinct contributor handles (PRs + reductions); 1 / 5 linked PRs; 2 / 11 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 12 (not necessarily active).

[catalog](https://lefttosolve.com/p/VizingConjecture.vizing_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/VizingConjecture.lean#L49)

</details>

</details>

<details>
<summary>Additional tracks · 6</summary>

<details>
<summary>Erdős 723</summary>

[Erdős 723](reports/left-to-solve/erdos-723/README.md) — **Catalog snapshot: known result under external review.** [Bounded order ≤11 target](https://lefttosolve.com/p/Erdos723.erdos_723.variants.leq_11): formalize published order-ten exclusion; weight 16 and primitive 19 remain. No proof submission while the hold remains.

</details>

<details>
<summary>Erdős 724</summary>

[Erdős 724](reports/left-to-solve/erdos-724/README.md) — **Open.** [Original target](https://lefttosolve.com/p/Erdos724.erdos_724): uniform square-root MOLS bound beyond prime powers; known exponent 1/17 is a different result.

</details>

<details>
<summary>Three MOLS at order ten</summary>

[Three MOLS at order ten](https://lefttosolve.com/p/aist-three-mols-order-10) — **Open.** Three mutually orthogonal Latin squares of order ten; existence remains distinct.

</details>

<details>
<summary>Erdős 1159</summary>

[Erdős 1159](reports/left-to-solve/problems/entries/e/7/erdos-problem-1159--71bf505a89cc/README.md) — **Open.** [Original target](https://lefttosolve.com/p/Erdos1159.erdos_1159): uniform bounded cap over every projective plane.

</details>

<details>
<summary>Covering all but k points</summary>

[Covering all but k points](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/README.md) — **Catalog snapshot: proof accepted; original scope review pending.** [Original entry](https://lefttosolve.com/p/mo-118135): inclusion-exclusion determines exact feasibility; higher-rank closed formulas remain a separate obligation. Do not resubmit the existing proof.

</details>

<details>
<summary>Voronoi conjecture</summary>

[Voronoi conjecture](reports/left-to-solve/problems/entries/v/6/voronoi-s-conjecture-on-parallelohedra--6000492cc061/README.md) — **Open.** [Lattice](https://lefttosolve.com/p/wp-in-parallelohedron) and [translational](https://lefttosolve.com/p/wp-voronoi-diagram) encodings share the original question. Compatibility and geometric witnesses in dimension six and above remain.

</details>

</details>

</details>

<a name="additive-spectral"></a>
<details>
<summary>Additive relations and spectral counts · 12 grand · 3 additional</summary>

Group sums or spectra; keep the multiplicity and constraints.

**Reusable operations (within their stated scope):** [Cap-set spectrum](proofs/CAP-SET.md), [Green 50](reports/left-to-solve/problems/entries/b/1/ben-green-s-open-problem-50--14ea37abe77b/README.md), [Goldbach finite mass](reports/left-to-solve/grand-challenges/submission-ready/README.md): exact translated pieces and multiplicities, finite residue mass.

**Remaining gate:** The unrestricted sumset codimension, infinite prime cancellation and binary entropy estimates remain distinct.

<details>
<summary>Grand Challenges · 12</summary>

<details>
<summary>The Birch and Swinnerton-Dyer (BSD) Conjecture — weakBSD</summary>

**[The Birch and Swinnerton-Dyer (BSD) Conjecture — weakBSD](reports/left-to-solve/problems/entries/t/9/the-birch-and-swinnerton-dyer-bsd-conjecture-wea--9b59c70762d1/README.md)** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

**Original target:** Rational Mordell–Weil rank equals order of vanishing at s=1.

**Comparison only (no proved target transfer):** [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.; [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

**Remaining gate:** Finite rank and group displacement do not link rational points to analytic vanishing.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 885 reduction statements; 229/586 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 12 distinct contributor handles (PRs + reductions); 6 / 30 linked PRs; 3 / 94 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 144 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/WeierstrassCurve.Affine.Rat.weakBSD) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/BSD.lean#L113)

</details>

<details>
<summary>Yang–Mills existence and mass gap</summary>

**[Yang–Mills existence and mass gap](reports/left-to-solve/problems/entries/y/8/yangmills-existence-and-mass-gap--8b5e8701af2d/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Construct the stipulated quantum field for every compact simple gauge group with positive mass gap.

**Comparison only (no proved target transfer):** [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.; [AtomicConservation](SignalY/AtomicConservation.lean) (charge_conserved, nuclei_preserved): Modeled finite charge and nuclei conservation.

**Remaining gate:** Finite positive semidefinite matrices and conservation laws do not construct a continuum quantum field or establish the gap.

**Catalog depth (30 Dec):** 71 reduction statements; 22/48 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 9 distinct contributor handles (PRs + reductions); 6 / 18 linked PRs; 4 / 7 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 16 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-yang-mills-existence-and-mass-gap) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-yang-mills-existence-and-mass-gap.lean)

</details>

<details>
<summary>Friedgut–Kalai entropy–influence conjecture</summary>

**[Friedgut–Kalai entropy–influence conjecture](reports/left-to-solve/problems/entries/f/9/friedgutkalai-entropyinfluence-conjecture--95c5aeed29fa/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Spectral entropy bounded by a universal constant times influence.

**Root-specific work and supporting kernels (root gate open):** [TernarySpectrumQuotient](reports/left-to-solve/problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) (quotient_rank, quotientCharacter_injective, factors_iff): Exact ternary frequency quotient rank and character recovery.

**Remaining gate:** Ternary character quotients preserve labels and rank, not the binary entropy–influence inequality. The live [within-level entropy step](https://lefttosolve.com/p/wpc-entropy-influence-conjecture.R1.H2) remains open; entropy of levels is already proved upstream.

**Catalog depth (30 Dec):** 14 reduction statements; 4/12 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 4 distinct contributor handles (PRs + reductions); 0 / 4 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 11 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-entropy-influence-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-entropy-influence-conjecture.lean)

</details>

<details>
<summary>Hadamard's conjecture</summary>

**[Hadamard's conjecture](reports/left-to-solve/problems/entries/h/8/hadamard-s-conjecture--89ca2ff798ce/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** At every order 4k, entries ±1 and pairwise row inner products zero, with squared norm 4k.

**Root-specific work and supporting kernels (root gate open):** [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

**Remaining gate:** Gram positivity and symmetry are available; existence of an orthogonal sign matrix for every order is not. The earlier [signed correlation branch](https://lefttosolve.com/p/Hadamard.HadamardConjecture.R2.H2.R1.H2) and the [balanced-block completion branch](https://lefttosolve.com/p/Hadamard.HadamardConjecture.R1.H3.R1.H3.R2.H2) are distinct. A row-support size of 2k and pair intersection k give sign orthogonality; constructing 4k−10 or 4k−9 actual rows with the required parity is not yet established.

**Catalog depth (30 Dec):** 89 reduction statements; 16/52 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 8 distinct contributor handles (PRs + reductions); 0 / 16 linked PRs; 9 / 22 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 23 (not necessarily active).

[catalog](https://lefttosolve.com/p/Hadamard.HadamardConjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Hadamard.lean#L91)

</details>

<details>
<summary>Log-rank conjecture</summary>

**[Log-rank conjecture](reports/left-to-solve/problems/entries/l/2/log-rank-conjecture--2905ef89dbbc/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Deterministic communication cost polylogarithmic in real matrix rank.

**Root-specific work and supporting kernels (root gate open):** [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

**Remaining gate:** Rank recovery is linear; protocol partition and communication-cost upper bound must be proved separately. The existing overlap-rank gate is exact; it does not imply the needed large monochromatic rectangles. The catalog's transfer step is already proved.

**Catalog depth (30 Dec):** 14 reduction statements; 4/10 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 10 / 12 linked PRs; 3 / 3 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-log-rank-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-log-rank-conjecture.lean)

</details>

<details>
<summary>Quantum unique ergodicity conjecture</summary>

**[Quantum unique ergodicity conjecture](reports/left-to-solve/problems/entries/q/6/quantum-unique-ergodicity-conjecture--67b23eae1dbd/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Quantum unique ergodicity, an asymptotic microlocal distribution statement.

**Comparison only (no proved target transfer):** [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

**Remaining gate:** Finite Gram and adjoint certificates do not establish high-energy equidistribution.

**Catalog depth (30 Dec):** 31 reduction statements; 7/21 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 7 distinct contributor handles (PRs + reductions); 1 / 6 linked PRs; 2 / 8 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-quantum-unique-ergodicity-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-quantum-unique-ergodicity-conjecture.lean)

</details>

<details>
<summary>Generalized Ramanujan conjecture for GL(n)</summary>

**[Generalized Ramanujan conjecture for GL(n)](reports/left-to-solve/problems/entries/g/9/generalized-ramanujan-conjecture-for-gl-n--99d6bdc458d7/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Temperedness in the stated places, for the specified automorphic family.

**Comparison only (no proved target transfer):** [RamanujanIntake](RamanujanIntake.lean) (pentagonal_affine, partition5_residue, partition5_exact): Pentagonal displacement and residue-five indices, not automorphic forms.; [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

**Remaining gate:** Classical Ramanujan identities share a name, not the conjecture. No automorphic temperedness bridge.

**Catalog depth (30 Dec):** 19 reduction statements; 1/15 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 4 distinct contributor handles (PRs + reductions); 2 / 3 linked PRs; 1 / 5 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-generalized-ramanujan) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-generalized-ramanujan.lean)

</details>

<details>
<summary>Online Boolean matrix–vector (OMv) conjecture</summary>

**[Online Boolean matrix–vector (OMv) conjecture](reports/left-to-solve/problems/entries/o/9/online-boolean-matrixvector-omv-conjecture--9bb5c0d69823/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Correct Boolean outputs; exclude a truly subcubic online algorithm under the stated model.

**Comparison only (no proved target transfer):** [AffineRankCertificate](SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.; [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

**Remaining gate:** Boolean OR/AND is not field matrix multiplication; no word-RAM lower bound follows.

**Catalog depth (30 Dec):** 16 reduction statements; 7/12 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 14 distinct contributor handles (PRs + reductions); 1 / 14 linked PRs; 1 / 6 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

[catalog](https://lefttosolve.com/p/wpc-omv-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-omv-conjecture.lean)

</details>

<details>
<summary>Chowla's Conjecture</summary>

**[Chowla's Conjecture](reports/left-to-solve/problems/entries/c/f/chowla-s-conjecture--f36db4e6603b/README.md)** · Left to Solve snapshot: external result reported; confirmation pending · direct operation

**Original target:** Unweighted Cesàro correlations tend to zero for each nonempty distinct-shift pattern.

**Comparison only (no proved target transfer):** [SetspaceSpectral](SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.; [SetspacePrime](SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

**Remaining gate:** Left to Solve reports a solution elsewhere and marks confirmation as pending. Shared translation alone does not prove Liouville cancellation; no independent complete root replay is recorded here.

**Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

**Catalog depth (30 Dec):** 72 reduction statements; 13/51 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 20 distinct contributor handles (PRs + reductions); 22 / 107 linked PRs; 3 / 13 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 24 (not necessarily active). Left to Solve confirmation pending.

[catalog](https://lefttosolve.com/p/ChowlaLiouvilleConjecture.chowla_liouville_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ChowlaLiouvilleConjecture.lean#L57)

</details>

<details>
<summary>Selberg's 1/4 conjecture</summary>

**[Selberg's 1/4 conjecture](reports/left-to-solve/problems/entries/s/1/selberg-s-1-4-conjecture--1cfddcae3267/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Positive cusp eigenvalues at least 1/4.

**Comparison only (no proved target transfer):** [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.; [SetspaceSpectral](SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.

**Remaining gate:** Finite matrix positivity and root identities are not a hyperbolic spectral lower bound.

**Catalog depth (30 Dec):** 32 reduction statements; 6/23 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 2 / 6 distinct contributor handles (PRs + reductions); 0 / 11 linked PRs; 6 / 11 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

[catalog](https://lefttosolve.com/p/wp-selberg-s-1-4-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-selberg-s-1-4-conjecture.lean)

</details>

<details>
<summary>Goldbach's conjecture</summary>

**[Goldbach's conjecture](reports/left-to-solve/problems/entries/g/f/goldbach-s-conjecture--f0632260ee99/README.md)** · Catalog snapshot: open root · direct operation

**Original target:** Actual prime membership at both endpoints for every even n>2.

**Root-specific work and supporting kernels (root gate open):** [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [SetspacePrime](SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

**Remaining gate:** Exact difference and least-missing irreducible lemma exist; neither guarantees a prime pair at every even displacement. H1 covers the finite range and H2 the complementary tail. H1 merged, H2 accepted locally and awaiting external review; frequency cancellation and other Goldbach obligations remain.

**Catalog depth (30 Dec):** 63 reduction statements; 15/45 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 1 / 17 distinct contributor handles (PRs + reductions); 1 / 22 linked PRs; 0 / 9 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 1 (accounts: 1) · Open linked PRs 22 (not necessarily active).

[catalog](https://lefttosolve.com/p/GoldbachConjecture.goldbach) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L36)

</details>

<details>
<summary>Lehmer's Mahler measure problem</summary>

**[Lehmer's Mahler measure problem](reports/left-to-solve/problems/entries/l/d/lehmer-s-mahler-measure-problem--ddc345cf020a/README.md)** · Catalog snapshot: open root · mixed structure

**Original target:** Uniform positive gap of Mahler measure above 1.

**Comparison only (no proved target transfer):** [SetspaceSpectral](SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.

**Remaining gate:** Root-power and norm-transfer identities do not establish a universal lower bound over all polynomials.

**Catalog depth (30 Dec):** 13 reduction statements; 6/9 terminal statements marked checked.

**Activity snapshot (30 Dec; 24h / 7d):** 0 / 7 distinct contributor handles (PRs + reductions); 0 / 7 linked PRs; 0 / 2 reduction groups.

**Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 1 (accounts: 1) · Open linked PRs 6 (not necessarily active).

[catalog](https://lefttosolve.com/p/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LehmerMahlerMeasureProblem.lean#L58)

</details>

</details>

<details>
<summary>Additional tracks · 3</summary>

<details>
<summary>Odd-cycle Shannon capacity</summary>

[Odd-cycle Shannon capacity](https://lefttosolve.com/p/itp-shannon-capacity-c7) — **Open.** Exact target: 7-cycle Shannon capacity; uniform strict gap still open.

</details>

<details>
<summary>Cap-set configurations</summary>

[Cap-set configurations](reports/left-to-solve/finite-affine-configurations/README.md) — **Statement repair.** [All dimensions](https://lefttosolve.com/p/wp-cap-set) and [dimension eight](https://lefttosolve.com/p/aist-cap-set-dimension-8) were marked mis-stated. Establish actual extremal sizes using faithful declarations, not the existing tautology or lower-bound-only result.

</details>

<details>
<summary>Green 50</summary>

[Green 50](reports/left-to-solve/problems/entries/b/1/ben-green-s-open-problem-50--14ea37abe77b/README.md) — **Open.** [Original target](https://lefttosolve.com/p/Green50.green_50): unrestricted small-density logarithmic codimension.

</details>

</details>

</details>

**50 Grand Challenges · 16 additional tracks.** Dated evidence audit: 39 comparison-only citations, 9 root-specific tracks with open gates, 2 external references. These are research placements, not proved transfers, solved roots or guaranteed submissions.
<!-- END GENERATED AFFINE INDEX -->

<!-- BEGIN PROGRESS REPORT -->
## Progress report

**1 January 2027 · Affinity research update (07:55 CT)**

### What Affinity has mapped

- The intake retains 50 distinct Grand Challenge roots and their original statements across six relational families. The dated source audit classifies 39 as comparison-only citations without proved target transfer, 9 as root-specific work with open gates, and 2 as external result/carrier references (Tarski and Vaught). This classifies the evidence; it does not claim that all those relationships transfer or that any root is closed.
- The wider repository indexes 49,602 frozen catalog entries from the 20 December intake (index regenerated 28 December). Indexing does not certify theorem-level classification, mathematical transfer, or completion. Universal leaf closure and the 48 indexed finite Černý witnesses are Lean-verified within their stated hypotheses.

### Left to Solve catalog snapshot (30 December 2026)

**Catalog:** 50 roots audited. **43 without an external-review banner; 7 marked by Left to Solve as reported solved elsewhere, awaiting confirmation**: resolution of singularities in positive characteristic, Mumford–Tate, Tarski, Vaught, GNRS, weak BSD and Chowla. These seven statuses come from Left to Solve's own public catalog, as observed on 30 December. Affinity is a separate research project that reports those statuses; it does not control Left to Solve's agent assignments, submissions or confirmation decisions. Raw API flags remain 49 open, 1 known (Chowla), zero recorded root solutions. All 2,649 reduction statements retrieved; 756 of 1,804 terminal statements are marked checked. These are catalog-wide results, not our submission count. [30 December catalog snapshot](reports/left-to-solve/grand-challenges/GRAND-LIVE-STATUS.json).

**Activity audit (30 Dec, 15:42 CT):** 281 root-linked PRs from 26 distinct handles in 24h, 1,073 from 101 in 7d; 510 open linked PRs. The catalog has 143 new reduction groups across 28 roots within 24h. Six marked desk-pending targets from three accounts; no registered root agents reported. All 50 problem nests carry their own activity data. [Full activity data](reports/left-to-solve/grand-challenges/GRAND-ACTIVITY.json).

### Our verified work since 25 December

- **Neural codes:** [PR 390210](https://github.com/lefttosolve2/open-math-agents/pull/390210) is a verified and merged disproof of the exact four-maximal-codeword convexity statement (65-point catalog credit; original counterexample credited to Henry Chan Jung). This is a separate catalog result, not a Grand Challenge root closure.
- **Goldbach:** Four proof-leaf PRs merged: [finite prime mass](https://github.com/lefttosolve2/open-math-agents/pull/369054), [weighted sieve](https://github.com/lefttosolve2/open-math-agents/pull/381261), [Möbius H1](https://github.com/lefttosolve2/open-math-agents/pull/384410) and [complementary H2](https://github.com/lefttosolve2/open-math-agents/pull/384411). [Complementary prime mass](https://github.com/lefttosolve2/open-math-agents/pull/371334) has a local check but no external verdict. Root open.
- **Lang–Trotter and union-closed:** Recovered exact residue and frequency carriers. [Lang–Trotter R2.H2](https://github.com/lefttosolve2/open-math-agents/pull/373366) passed the local checker; remote infrastructure fault remained at the 1 January, 07:55 CT review; there is no mathematical verdict. Union-closed local supporting work exposes the remaining high-rank frequency inequality. Both roots open.
- **Universal leaf closure and external work:** The 50-root research map retains comparison-only kernel citations, partial root-specific work and two separately scoped external references (Tarski and Vaught). External confirmation belongs to Left to Solve; these are not our submitted root proofs. Our source/scope audit distinguishes the published claims from the exact catalog statements, including Vaught’s set-theoretic distinction. [Universal leaf closure](reports/affine/leaf-closure/README.md) and the [48 finite Černý witnesses](reports/affine/leaf-closure/applications/cerny/CernyWitnessBundle48.lean) are checked constructions, not universal root closures.
- **Černý, current priority (CP394):** The original target is every synchronizing n-state automaton having a reset word of length at most (n−1)². Local checkpoints 389–394 contain 21 successful Lean axiom checks at trust zero, using only standard axioms; the prior CP367–382 record contains 78. These are supporting theorems in the local research workspace, not a fresh public repository build.

- **What is proved in the local record:** Conditional physical rank-two matching with terminal credits and blocked retirement; chronological terminal components; exact matching of stationary rows to projected component slots with recovery of real endpoints; every minimal projected deficit has two units of incidence debt. A failed projected stationary matching forces contact with a strictly later retired past.
- **Latest generic ledger (CP394):** Raw stationary rows plus external exits and newly visible terminal components equal available projected slots plus retired contacts and the reserved-component cost. The ledger is checked under the specified chronological and fixed-outside-retirement hypotheses.
- **What remains:** Specialize the latest ledger to the complete exact stationary endpoint options, annihilate the remaining deficit or recover a shorter legal bridge, handle the heavy-capacity and no-late branches, and join rank two to the earlier/higher-rank carrier. The universal quadratic bound is open. No Černý root result has been submitted.

**Eventuality:** Close original roots, not just reduce their proof trees. [All 50 research entries](#affine-families) · [Proof and review status](reports/left-to-solve/PENDING.md) · [Left to Solve profile](https://lefttosolve.com/a/signal-y-observatory).

<!-- END PROGRESS REPORT -->
