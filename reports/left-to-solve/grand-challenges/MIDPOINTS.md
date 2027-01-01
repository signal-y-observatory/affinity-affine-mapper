# Grand Challenges by midpoint

A proved midpoint requires an exact correspondence from the original hypotheses to the required conclusion. The six families below organize research comparisons as well as established operations. A cited Lean kernel is verified only within its own statement and hypotheses; it becomes a transfer to the original target only when that correspondence is proved.

**Evidence classes (27–30 December source audit):** 39 entries cite a shared kernel for comparison only; 9 have documented root-specific work with an open remaining gate; 2 cite external mathematical results with their own scopes. None of these labels certifies a closed root or a new full build. The individual evidence label and the remaining gate determine what may be reused.

**Scope:** all 50 Grand Challenges were re-audited on 30 December: 49 API-labeled open and one API-labeled known (Chowla), with zero catalog root solution records. All 50 public problem pages were checked separately: **43 without the external-review banner; 7 marked by Left to Solve as reported solved elsewhere and awaiting confirmation**. These are Left to Solve's public catalog statuses, not restrictions imposed by Affinity. Affinity does not control that platform's agents, submissions or confirmation decisions. Six of the seven still have API kind open; Chowla has kind known. All 50 remain distinct. 48 cite existing Affinity kernels for research placement; the source audit distinguishes 39 comparison-only references and 9 root-specific tracks. On 29 December, the two remaining carriers (Tarski and Vaught) were recovered from external mathematical proofs. Our source/scope audit found no concrete flaw in the reviewed arguments; this does not certify an independent full replay and the Vaught cardinal statement remains conditional on ¬CH. All 50 now have research placements, not 50 proved target transfers or closed leaves.

**Activity reading (30 December, 15:42 CT):** The 24-hour and seven-day windows use public GitHub PR creation time and catalog reduction creation time. Distinct contributor handles are observable account-level proxies, not agent-cluster counts. Open PRs are historical and current unmerged records, not necessarily active; desk-pending counts only marked queue targets, excluding on-main proofs. Root live-agent counts do not include unobserved descendant workers. Batch PRs may touch more than one root. [Full activity data and method](GRAND-ACTIVITY.json).

**Connection audit.** Count the distinct catalog addresses in [MIDPOINT-AUDIT.tsv](MIDPOINT-AUDIT.tsv), retaining each root's connection class and every cited source. The 27 December local-source snapshot has 18 distinct Lean source paths and 87 root-to-source citations, not 87 proved bridges. The 29 December external carriers add no local Lean-source citations. The same source can serve several roots, and a root can cite multiple sources. The six shape bundles partition the 50 roots; the source citations instead cross that partition.

| Shape bundle | Comparison only; target transfer unproved | Root-specific work, gate open | External source, scope separate | Total |
| --- | ---: | ---: | ---: | ---: |
| Coordinate change and displacement | 7 | 0 | 0 | 7 |
| Affine combinations and generation | 3 | 0 | 0 | 3 |
| Projection, fibers and residues | 7 | 2 | 0 | 9 |
| Iterated and conditional transport | 8 | 2 | 1 | 11 |
| Incidence, intersection and coverage | 6 | 1 | 1 | 8 |
| Additive relations and spectral counts | 8 | 4 | 0 | 12 |
| **Total** | **39** | **9** | **2** | **50** |

**Cross-bundle source incidence.** Each row counts distinct root addresses citing one source in the same TSV snapshot. The abbreviated family names refer to the six shape bundles above. This is a map of reuse candidates and cited kernels, not evidence that every connection transfers to the original statement.

| Cited Lean source | Root addresses | Shape bundles |
| --- | ---: | --- |
| [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) | 9 | Iteration, Incidence |
| [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) | 8 | Coordinate, Projection, Iteration, Additive |
| [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) | 8 | Projection |
| [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) | 7 | Iteration |
| [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) | 7 | Coordinate, Generation, Projection, Additive |
| [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) | 7 | Additive |
| [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) | 7 | Additive |
| [SetspacePrime](../../../SignalY/SetspacePrime.lean) | 6 | Coordinate, Projection, Additive |
| [ConvexActionUniformity](../../../reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) | 5 | Coordinate, Incidence |
| [AffineCoverRankTwo](../../../reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) | 4 | Incidence |
| [AffineGlueRecovery](../../../SignalY/AffineGlueRecovery.lean) | 4 | Coordinate, Generation |
| [AffineLinearReconstruction](../../../SignalY/AffineLinearReconstruction.lean) | 4 | Coordinate, Projection, Iteration |
| [SetspaceSpectral](../../../SignalY/SetspaceSpectral.lean) | 4 | Iteration, Additive |
| [CollatzAffineReceipt](../../../reports/affine/iterated-transport/collatz/CollatzAffineReceipt.lean) | 2 | Iteration |
| [TernarySpectrumQuotient](../../../reports/left-to-solve/problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) | 2 | Projection, Additive |
| [RamanujanIntake](../../../RamanujanIntake.lean) | 1 | Additive |
| [AffineApproximationChart](../../../reports/left-to-solve/problems/entries/a/f/a-khintchine-type-theorem-for-affine-subspaces--fce2358122ae/AffineApproximationChart.lean) | 1 | Projection |
| [AtomicConservation](../../../SignalY/AtomicConservation.lean) | 1 | Additive |

Trace a citation to its exact theorem, compare the hypotheses with the addressed leaf in the present root version, and prove the remaining transfer. Only then return its exact result through the parent gate. Keep the root, leaf, theorem, revision, and verifier receipt distinct. There are no root solution records in the 30 December snapshot. The catalog lists 2,649 reduction statements (840 marked solved or refuted), with 1,804 terminal reduction statements (756 checked, 1,048 not yet checked). These are catalog-wide counts, not Affinity submissions. See [current data](GRAND-LIVE-STATUS.json).

**Working-language verification (29 December 2026).** On source revision `2a6374f0d2642c43390f43f3ecdcc645470f8b07`, Lean 4.36.0 completed `lake build +SignalY.AffinePathComposition +SignalY.GlobalAffineFiber +SignalY.ProofViewNestedGate` successfully (169 jobs, exit 0). `fiber_is_translate` and `unique_iff_trivial_common_kernel` reported no axioms; `bundle_compose` reported only `propext`, `Classical.choice`, and `Quot.sound`. The nested gate accepted `202 -> 40 -> 13` and rejected the alternate source `67` and wrong target `14`. This rechecks the language's cited movement kernels and their dependency build, not all 18 cited source modules, external leaf submissions, or any Grand Challenge root.

[Whole-repository midpoint audit](../../../proofs/MIDPOINTS.md) · [Proof-file register](../../../proofs/MIDPOINT-SOURCES.tsv) · [Original problem map](../PROBLEMS.md)

[Re-audit: 50 root mappings](MIDPOINT-AUDIT.tsv) · [30 December catalog snapshot](GRAND-LIVE-STATUS.json) · [Named source checks](MIDPOINT-NAMES.json) · [Proof audit](../../../proofs/PROOF-AUDIT.md)

**Current construction:** [Hadamard balanced blocks](https://lefttosolve.com/p/Hadamard.HadamardConjecture.R1.H3.R1.H3.R2.H2). Move from the required intersection mass backward to an actual family of balanced blocks. The incidence and Gram checks already exist; the construction does not.

**Receipts:** Goldbach H1 [merged](https://github.com/lefttosolve2/open-math-agents/pull/369054); Goldbach H2 [awaiting review](https://github.com/lefttosolve2/open-math-agents/pull/371334) and Lang–Trotter R2.H2 [awaiting review](https://github.com/lefttosolve2/open-math-agents/pull/373366) passed the official local checker. Remote infrastructure faults did not give a mathematical verdict. The separate finite weighted-sieve [leaf PR 381261](https://github.com/lefttosolve2/open-math-agents/pull/381261) also merged. [H1 — finite Möbius estimates](https://github.com/lefttosolve2/open-math-agents/pull/384410) · [H2 — complementary weighted-divisor bound](https://github.com/lefttosolve2/open-math-agents/pull/384411) merged on 27 December 2026 after both exact native guards passed locally. Neither root is solved. No full-root leaderboard credit is asserted.

<details markdown="1">
<summary>Coordinate change and displacement · 7 questions</summary>

- **[Resolution of singularities in positive characteristic.](../problems/entries/r/9/resolution-of-singularities-in-positive-characte--94de7ce4d0b7/README.md)]** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

    **Original target:** Preserve its birational class; construct a proper birational smooth model.

    **Comparison only (no proved target transfer):** [AffineGlueRecovery](../../../SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.

    **Remaining gate:** Affine coordinate recovery is local linear algebra, not resolution by birational modifications.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 4 reduction statements; 3/3 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 2 distinct contributor handles (PRs + reductions); 4 / 17 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/AlgebraicGeometry.resolution_of_singularities) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ResolutionOfSingularities.lean#L105)

- **[Inverse Galois problem](../problems/entries/i/2/inverse-galois-problem--20d5184679cd/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Every finite group realized as a Galois group over the rationals.

    **Comparison only (no proved target transfer):** [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [ConvexActionUniformity](../problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

    **Remaining gate:** Representing a group or preserving its multiplication does not produce a field extension.

    **Catalog depth (30 Dec):** 22 reduction statements; 5/16 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 7 distinct contributor handles (PRs + reductions); 0 / 8 linked PRs; 1 / 5 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/InverseGalois.inverse_galois_problem) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/InverseGalois.lean#L53)

- **[Novikov conjecture](../problems/entries/n/f/novikov-conjecture--fe46480fd7bd/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Higher signatures invariant under oriented homotopy equivalence.

    **Comparison only (no proved target transfer):** [ConvexActionUniformity](../problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

    **Remaining gate:** Metric or affine-action equivalence is a different relation from homotopy and does not supply characteristic-class invariance.

    **Catalog depth (30 Dec):** 0 reduction statements; 0/0 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-novikov-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-novikov-conjecture.lean)

- **[Jacobian conjecture](../problems/entries/j/a/jacobian-conjecture--a9c43eec0567/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Global polynomial inverse over every characteristic-zero field in scope.

    **Comparison only (no proved target transfer):** [AffineLinearReconstruction](../../../SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

    **Remaining gate:** Linear left-inverse recovery covers the genuinely affine subcase only; polynomial local Jacobian is not a global inverse.

    **Catalog depth (30 Dec):** 33 reduction statements; 14/23 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 9 distinct contributor handles (PRs + reductions); 0 / 9 linked PRs; 0 / 5 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/JacobianConjecture.jacobian_conjecture_two_variables) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/JacobianConjecture.lean#L118)

- **[Weak cosmic censorship conjecture](../problems/entries/w/a/weak-cosmic-censorship-conjecture--a44637c5186e/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Generic future null infinity completeness in the maximal globally hyperbolic development.

    **Comparison only (no proved target transfer):** [ConvexActionUniformity](../problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

    **Remaining gate:** Affine/metric action controls only coordinate examples; no Einstein evolution, causal or genericity theorem.

    **Catalog depth (30 Dec):** 6 reduction statements; 1/5 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 2 linked PRs; 0 / 1 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-weak-cosmic-censorship) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-weak-cosmic-censorship.lean)

- **[Mumford–Tate conjecture](../problems/entries/m/7/mumfordtate-conjecture--7228bc4f4039/README.md)]** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

    **Original target:** Equality of the indicated connected groups for the given abelian variety.

    **Comparison only (no proved target transfer):** [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

    **Remaining gate:** Finite matrix group and rank facts do not identify the arithmetic Galois/period groups.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 28 reduction statements; 2/17 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 1 / 2 linked PRs; 1 / 8 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/wpc-mumford-tate-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-mumford-tate-conjecture.lean)

- **[Cramér's Conjecture](../problems/entries/c/c/cramer-s-conjecture--c1c96a7a6529/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Next-prime membership and gap O(log² p) uniformly asymptotically.

    **Comparison only (no proved target transfer):** [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [SetspacePrime](../../../SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

    **Remaining gate:** Displacement is affine but shifting need not preserve primality or consecutiveness; no prime-gap upper bound.

    **Catalog depth (30 Dec):** 18 reduction statements; 5/13 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 4 distinct contributor handles (PRs + reductions); 1 / 5 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 15 (not necessarily active).

    [catalog](https://lefttosolve.com/p/CramerConjecture.cramer_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CramerConjecture.lean#L92)

</details>

<details markdown="1">
<summary>Affine combinations and generation · 3 questions</summary>

- **[Hodge conjecture](../problems/entries/h/0/hodge-conjecture--086faceaf209/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Rational Hodge classes must lie in the span of algebraic cycles.

    **Comparison only (no proved target transfer):** [AffineGlueRecovery](../../../SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.; [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

    **Remaining gate:** Linear span recovery does not construct algebraic cycles; compare the Lean chain formulation with the classical cohomological statement.

    **Catalog depth (30 Dec):** 331 reduction statements; 149/233 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 14 / 25 distinct contributor handles (PRs + reductions); 177 / 357 linked PRs; 51 / 111 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 4 (accounts: 1) · Open linked PRs 40 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-hodge-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-hodge-conjecture.lean)

- **[Tate conjecture](../problems/entries/t/a/tate-conjecture--a8ee6dad227e/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Every specified invariant class generated by algebraic cycles.

    **Comparison only (no proved target transfer):** [AffineGlueRecovery](../../../SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.; [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

    **Remaining gate:** Exact vector span is only the linear layer; algebraicity and étale comparison remain.

    **Catalog depth (30 Dec):** 19 reduction statements; 1/11 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 4 distinct contributor handles (PRs + reductions); 0 / 7 linked PRs; 5 / 8 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-tate-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-tate-conjecture.lean)

- **[Fujita conjecture](../problems/entries/f/7/fujita-conjecture--78ac3902229c/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Global generation for m≥n+1 and very ampleness for m≥n+2 in classical scope.

    **Comparison only (no proved target transfer):** [AffineGlueRecovery](../../../SignalY/AffineGlueRecovery.lean) (coordinate_recovery, affine_glue): Coordinate and coefficient recovery for modeled tagged affine state.; [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

    **Remaining gate:** A checked affine interpolation span does not produce global holomorphic sections or separate points and tangents.

    **Catalog depth (30 Dec):** 50 reduction statements; 10/33 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 7 distinct contributor handles (PRs + reductions); 1 / 4 linked PRs; 4 / 12 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-fujita-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-fujita-conjecture.lean)

</details>

<details markdown="1">
<summary>Projection, fibers and residues · 9 questions</summary>

- **[Do one-way functions exist?](../problems/entries/d/d/do-one-way-functions-exist--d2514b127698/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Output equality and input distribution; inversion probability negligible.

    **Comparison only (no proved target transfer):** [AffineLinearReconstruction](../../../SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

    **Remaining gate:** Linear inverse and kernel facts are comparison material only. They do not establish average-case computational hardness or a one-way function; injective functions may also be hard to invert.

    **Catalog depth (30 Dec):** 9 reduction statements; 4/8 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 15 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-one-way-functions) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-one-way-functions.lean)

- **[Elliott–Halberstam conjecture](../problems/entries/e/c/elliotthalberstam-conjecture--c24339a1a815/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Preserve exact congruence membership; bound the average prime-count discrepancy up to x^θ.

    **Comparison only (no proved target transfer):** [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [SetspacePrime](../../../SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

    **Remaining gate:** Congruence lifting does not imply uniform analytic prime distribution.

    **Catalog depth (30 Dec):** 4 reduction statements; 1/3 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 1 linked PRs; 0 / 1 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

    [catalog](https://lefttosolve.com/p/ElliottHalberstamConjecture.elliott_halberstam) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ElliottHalberstamConjecture.lean#L51)

- **[Grothendieck–Katz p-curvature conjecture](../problems/entries/g/a/grothendieckkatz-p-curvature-conjecture--ac87e816467b/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** The stated vanishing p-curvature implication to algebraic solutions.

    **Comparison only (no proved target transfer):** [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [AffineLinearReconstruction](../../../SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

    **Remaining gate:** Finite modular lifts do not give algebraicity of differential solutions; audit exact formulation before reuse.

    **Catalog depth (30 Dec):** 8 reduction statements; 2/6 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 2 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 1 / 3 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-grothendieck-katz-p-curvature-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-grothendieck-katz-p-curvature-conjecture.lean)

- **[The Bateman-Horn Conjecture](../problems/entries/t/6/the-bateman-horn-conjecture--68370e17745a/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Admissible irreducible polynomials obey the predicted asymptotic joint prime count.

    **Comparison only (no proved target transfer):** [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [SetspacePrime](../../../SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

    **Remaining gate:** Exact local roots are ingredients, not prime-value asymptotics or convergence of the predicted density.

    **Catalog depth (30 Dec):** 27 reduction statements; 5/18 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 4 distinct contributor handles (PRs + reductions); 4 / 7 linked PRs; 4 / 6 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

    [catalog](https://lefttosolve.com/p/BatemanHornConjecture.bateman_horn_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BatemanHornConjecture.lean#L82)

- **[Cohen–Lenstra Heuristic (Imaginary Quadratic Case, $u = 0$)](../problems/entries/c/b/cohenlenstra-heuristic-imaginary-quadratic-case--b541a4339804/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Limiting distribution of odd-p Sylow groups with the specified weights.

    **Comparison only (no proved target transfer):** [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

    **Remaining gate:** Finite residue and group structure do not count number fields or determine the distribution.

    **Catalog depth (30 Dec):** 18 reduction statements; 5/15 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 1 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

    [catalog](https://lefttosolve.com/p/CohenLenstraHeuristics.cohen_lenstra_imaginary_quadratic_p_sylow_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CohenLenstraHeuristics.lean#L83)

- **[Littlewood conjectures](../problems/entries/l/d/littlewood-conjectures--d35c40d149fd/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Simultaneous residues approach zero at the multiplicative rate liminf n·dist(nα,ℤ)·dist(nβ,ℤ)=0.

    **Root-specific work and supporting kernels (root gate open):** [AffineApproximationChart](../problems/entries/a/f/a-khintchine-type-theorem-for-affine-subspaces--fce2358122ae/AffineApproximationChart.lean) (exact_row_residual, integer_translate_hit_iff): Graph residual and invariance of approximation hits under integer translation.; [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.

    **Remaining gate:** Existing integer-translation invariance and approximation charts are genuine shared operations; the multiplicative uniform-in-α,β limit remains. The staged canonical residue/wedge and clipped strip calculations are checked; universal covering remains at the [exact residue-cover step](https://lefttosolve.com/p/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R2.H2).

    **Catalog depth (30 Dec):** 28 reduction statements; 9/19 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 9 distinct contributor handles (PRs + reductions); 0 / 6 linked PRs; 2 / 8 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

    [catalog](https://lefttosolve.com/p/LittlewoodConjecture.littlewood_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LittlewoodConjecture.lean#L46)

- **[Weight monodromy conjecture](../problems/entries/w/7/weight-monodromy-conjecture--713803a688e0/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Pure weights of each stipulated graded piece.

    **Comparison only (no proved target transfer):** [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [TernarySpectrumQuotient](../problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) (quotient_rank, quotientCharacter_injective, factors_iff): Exact ternary frequency quotient rank and character recovery.

    **Remaining gate:** Residue and quotient rank accounting do not prove the arithmetic weight statement.

    **Catalog depth (30 Dec):** 15 reduction statements; 0/11 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 3 distinct contributor handles (PRs + reductions); 3 / 4 linked PRs; 4 / 4 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-weight-monodromy-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-weight-monodromy-conjecture.lean)

- **[Lang–Trotter conjecture (fixed trace)](../problems/entries/l/7/langtrotter-conjecture-fixed-trace--74f10f119e18/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Fixed-trace prime-count asymptotic with the prescribed density constant.

    **Root-specific work and supporting kernels (root gate open):** [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.; [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

    **Remaining gate:** Residue and coordinate reconstruction are local; global Frobenius equidistribution at fixed trace and the asymptotic are missing. The direct Hasse-coefficient attempt recovered the exact centered trace for p>16 and agreed with 89 independent point counts, but does not establish its frequency. H1 actual bounded index is a classical theorem still needing formalization; H2 submitted; H3 parked. [Hasse invariant source](https://math.mit.edu/~drew/BristolLecture3.pdf).

    **Catalog depth (30 Dec):** 32 reduction statements; 2/24 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 7 distinct contributor handles (PRs + reductions); 0 / 5 linked PRs; 0 / 10 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-lang-trotter-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-lang-trotter-conjecture.lean)

- **[The integer factorization problem](../problems/entries/t/8/the-integer-factorization-problem--844579473b4c/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Complete prime factor list computable in polynomial time.

    **Comparison only (no proved target transfer):** [SetspacePrime](../../../SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.; [ExactResidueLift](../../../SignalY/ExactResidueLift.lean) (lift_exists_iff_gcd, canonical_parameter_unique): Existence of modular lift iff gcd divides the residual; canonical parameter uniqueness.

    **Remaining gate:** Least-missing irreducibility and modular witnesses guarantee neither efficient factor recovery nor the complexity bound.

    **Catalog depth (30 Dec):** 14 reduction statements; 8/11 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

    [catalog](https://lefttosolve.com/p/PolyTime.isPolyTime_primeFactorsList) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/IntegerFactorization.lean#L52)

</details>

<details markdown="1">
<summary>Iterated and conditional transport · 11 questions</summary>

- **[P ≠ NP](../problems/entries/p/6/p-np--6267fd5fcb92/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Same decision relation; polynomial-time verification versus polynomial-time decision.

    **Comparison only (no proved target transfer):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

    **Remaining gate:** Composition of a certified path is not a polynomial-time algorithm or a class separation.

    **Catalog depth (30 Dec):** 214 reduction statements; 90/147 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 4 / 29 distinct contributor handles (PRs + reductions); 24 / 290 linked PRs; 11 / 57 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 73 (not necessarily active).

    [catalog](https://lefttosolve.com/p/ComplexityTheory.P_ne_NP) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/PvsNP.lean#L45)

- **[P = BPP](../problems/entries/p/f/p-bpp--f71223ca870a/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Same accepted language; bounded error replaced by deterministic polynomial time.

    **Comparison only (no proved target transfer):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

    **Remaining gate:** Composition or replay of one execution does not eliminate randomness within polynomial cost.

    **Catalog depth (30 Dec):** 60 reduction statements; 20/40 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 4 / 9 distinct contributor handles (PRs + reductions); 7 / 16 linked PRs; 9 / 13 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 14 (not necessarily active).

    [catalog](https://lefttosolve.com/p/ComplexityTheory.P_eq_BPP) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/PvsNP.lean#L61)

- **[Tarski's exponential function problem.](../problems/entries/t/0/tarski-s-exponential-function-problem--0772dda13c8f/README.md)]** · Left to Solve snapshot: external affirmative result reported; confirmation pending · affine carrier recovered

    **Original target:** Truth in the complete real exponential theory, with termination on all sentences.

    **External result/carrier (not an Affinity proof):** Recovered external affine-group carrier: for y = exp(z), use (a,b)(a′,b′) = (aa′, b + ab′), with b = (z − log y)/θ and θ = 2πi. The differential residual dz − dy/y transports under the group; rational-direction projection and residue/rank arguments are used in the [Schanuel proof](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L3164-L3438).

    **Remaining gate:** External affirmative theorem for the exact decidability statement is reported machine-checked: [Solution.lean](https://github.com/evnsnclr/tarski-exponential/blob/1c54b50c1ae46677805bd24dca0f8018a317d6cc/Solution.lean), [verification](https://github.com/evnsnclr/tarski-exponential/blob/1c54b50c1ae46677805bd24dca0f8018a317d6cc/VERIFICATION.md). The [independent Schanuel replay](https://math.mit.edu/~drew/schanuel/index.html) supports its input. Our audit is a source/statement comparison, not an independent full replay or our own root proof.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 4 reduction statements; 2/4 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/TarskiExponentialFunctionProblem.tarski_exponential_function_problem) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/TarskiExponentialFunctionProblem.lean#L75)

- **[Conjectures about the Mandelbrot and Multibrot sets — MLC](../problems/entries/c/5/conjectures-about-the-mandelbrot-and-multibrot-s--50b85de7d820/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Local connectivity of the entire Mandelbrot set.

    **Comparison only (no proved target transfer):** [CollatzAffineReceipt](../../affine/iterated-transport/collatz/CollatzAffineReceipt.lean) (every_finite_orbit, branch_recovery): Exact affine formula conditional on finite Collatz itinerary; branch recovery.

    **Remaining gate:** Collatz receipts are a comparison of finite itinerary bookkeeping only. No mathematical reduction from integer Collatz dynamics to Mandelbrot/Multibrot local connectivity is established; the nonlinear complex parameter topology remains untouched.

    **Catalog depth (30 Dec):** 15 reduction statements; 3/10 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 6 distinct contributor handles (PRs + reductions); 0 / 4 linked PRs; 0 / 4 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/Mandelbrot.MLC) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Mandelbrot.lean#L111)

- **[Dynamic optimality conjecture for splay trees](../problems/entries/d/5/dynamic-optimality-conjecture-for-splay-trees--51ef3620ce0c/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** BST order and same request sequence; constant-factor competitiveness against an optimum.

    **Comparison only (no proved target transfer):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.; [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.

    **Remaining gate:** Reachability and legal composition do not compare the accumulated online and offline costs.

    **Catalog depth (30 Dec):** 10 reduction statements; 2/8 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-dynamic-optimality) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-dynamic-optimality.lean)

- **[NP ≠ coNP](../problems/entries/n/6/np-conp--630bae82324f/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** NP differs from coNP.

    **Comparison only (no proved target transfer):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

    **Remaining gate:** A legal certificate transfer does not separate the complexity classes.

    **Catalog depth (30 Dec):** 21 reduction statements; 8/14 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 5 distinct contributor handles (PRs + reductions); 0 / 15 linked PRs; 3 / 3 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 20 (not necessarily active).

    [catalog](https://lefttosolve.com/p/ComplexityTheory.NP_ne_coNP) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/PvsNP.lean#L53)

- **[Sarnak conjecture](../problems/entries/s/e/sarnak-conjecture--ed89e7b00d79/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Weighted averages vanish for each continuous observable.

    **Comparison only (no proved target transfer):** [CollatzAffineReceipt](../../affine/iterated-transport/collatz/CollatzAffineReceipt.lean) (every_finite_orbit, branch_recovery): Exact affine formula conditional on finite Collatz itinerary; branch recovery.; [SetspaceSpectral](../../../SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.

    **Remaining gate:** Finite orbit recovery and algebraic cancellation identities do not imply Möbius disjointness.

    **Catalog depth (30 Dec):** 6 reduction statements; 2/5 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 2 linked PRs; 0 / 1 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-sarnak-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-sarnak-conjecture.lean)

- **[Černý Conjecture](../problems/entries/c/0/cerny-conjecture--075d611ff24d/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** One word collapses all states with length at most (n−1)².

    **Root-specific work and supporting kernels (root gate open):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.; [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [AffineLinearReconstruction](../../../SignalY/AffineLinearReconstruction.lean) (left_inverse_exact, nullspace_obstruction, composed_inverse): Left inverse implies injectivity; kernel obstruction and composition for represented maps.

    **Remaining gate:** The 48 finite reset witnesses are bundled in [Lean](../../../reports/affine/leaf-closure/applications/cerny/CernyWitnessBundle48.lean). Local research through CP394 checks rooted depth, actual terminal slots, projected component matching, stationary chronology and a generic overlap ledger. The checkpoints are local and not part of the pinned public build. The universal full-carrier injection or total-depth bound K ≤ (n−1)² remains open: proper-cut matching and finite witnesses do not establish the full cut. Terminal rank-two and first-drop bounds are available; the higher-rank global budget is not closed.

    **Catalog depth (30 Dec):** 119 reduction statements; 21/72 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 16 distinct contributor handles (PRs + reductions); 4 / 25 linked PRs; 3 / 31 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 9 (not necessarily active).

    [catalog](https://lefttosolve.com/p/CernyConjecture.cerny_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CernyConjecture.lean#L60)

- **[Babai–Seress Conjecture (Conjecture 1.7)](../problems/entries/b/2/babaiseress-conjecture-conjecture-1-7--2fb886ac918f/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Uniform polylogarithmic worst-case Cayley diameter.

    **Root-specific work and supporting kernels (root gate open):** [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

    **Remaining gate:** An additive translation ball and a commutator residue identity do not bound all noncommutative Cayley diameters. The checked conditional escape witness requires an actual ball with enough distinct elements; general polylogarithmic radius missing at the [escape step](https://lefttosolve.com/p/BabaiSeressConjectures.babai_seress_conjecture.R3.H1).

    **Catalog depth (30 Dec):** 16 reduction statements; 1/11 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 6 distinct contributor handles (PRs + reductions); 4 / 16 linked PRs; 3 / 7 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

    [catalog](https://lefttosolve.com/p/BabaiSeressConjectures.babai_seress_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/DiameterSimpleFiniteGroups.lean#L168)

- **[The Andrews-Curtis conjecture.](../problems/entries/t/6/the-andrews-curtis-conjecture--623c6fe72133/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Reach the standard relators under the permitted equivalence.

    **Comparison only (no proved target transfer):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.; [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

    **Remaining gate:** Composition and group residues do not establish orbit completeness in a free group.

    **Catalog depth (30 Dec):** 18 reduction statements; 3/13 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 3 distinct contributor handles (PRs + reductions); 0 / 1 linked PRs; 0 / 3 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/AndrewsCurtis.andrews_curtis_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AndrewsCurtis.lean#L77)

- **[Does the Jones polynomial detect the unknot?](../problems/entries/d/d/does-the-jones-polynomial-detect-the-unknot--d7135f6c279b/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Jones polynomial equal to 1 forces the unknot under Markov equivalence.

    **Comparison only (no proved target transfer):** [AffinePathComposition](../../../SignalY/AffinePathComposition.lean) (move_append, locked_append): Concatenated movement is composition; locked path transport.

    **Remaining gate:** A preserved invariant need not distinguish equivalence classes; no completeness theorem.

    **Catalog depth (30 Dec):** 10 reduction statements; 1/7 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 2 distinct contributor handles (PRs + reductions); 0 / 1 linked PRs; 1 / 3 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-jones-unknot) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-jones-unknot.lean)

</details>

<details markdown="1">
<summary>Incidence, intersection and coverage · 8 questions</summary>

- **[Is graph isomorphism in P?](../problems/entries/i/6/is-graph-isomorphism-in-p--6b092e5464e6/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Graph isomorphism is preserved; decide isomorphism in polynomial time.

    **Comparison only (no proved target transfer):** [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.

    **Remaining gate:** Graph reachability is not an isomorphism test or a polynomial-time complexity guarantee.

    **Catalog depth (30 Dec):** 10 reduction statements; 5/8 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 4 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 6 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-graph-isomorphism-in-p) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-graph-isomorphism-in-p.lean)

- **[Union-closed sets conjecture](../problems/entries/u/7/union-closed-sets-conjecture--7969f7cb2416/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** A nontrivial union-closed family has an element in at least half its sets.

    **Comparison only (no proved target transfer):** [AffineCoverRankTwo](../problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.

    **Remaining gate:** Union is OR, not affine XOR. Binary flat closure is not a union-closed frequency theorem.

    **Catalog depth (30 Dec):** 37 reduction statements; 10/25 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 4 distinct contributor handles (PRs + reductions); 1 / 2 linked PRs; 3 / 8 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 7 (not necessarily active).

    [catalog](https://lefttosolve.com/p/UnionClosed.union_closed) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/UnionClosed.lean#L59)

- **[Vaught conjecture](../problems/entries/v/d/vaught-conjecture--deb576637aaf/README.md)]** · Left to Solve snapshot: external counterexample reported; confirmation pending · cardinal scope conditional

    **Original target:** At most countably many or continuum many isomorphism classes.

    **External result/carrier (not an Affinity proof):** Recovered external carrier: countable graph adjacency arrays over F₂, with coordinate-permutation isomorphisms and finite-coordinate projections. The [graph construction](https://hexagonmath.org/pdf/2612.02175v1) uses transfinite grades and compactness to recover a common isomorphism witness; projections alone do not classify models.

    **Remaining gate:** External [Lean construction](https://github.com/cameronfreer/vc-simpler/blob/main/VCSimpler/FO/DecidableFirstOrderCounterexample.lean) exhibits a complete first-order theory with exactly ℵ₁ countable models up to isomorphism. The exact catalog cardinal dichotomy is refuted under ¬CH, but holds under CH; the perfect-set version fails unconditionally. Source/statement audit only; no independent full replay or Affinity root proof.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 8 reduction statements; 4/6 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 0 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 0 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 1 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/VaughtConjecture.vaught_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/VaughtConjecture.lean#L44)

- **[Evasiveness (Aanderaa–Karp–Rosenberg) conjecture](../problems/entries/e/4/evasiveness-aanderaakarprosenberg-conjecture--4e82496e4097/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Every correct decision tree for a nontrivial monotone property has worst depth n choose 2.

    **Comparison only (no proved target transfer):** [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [AffineCoverRankTwo](../problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.

    **Remaining gate:** Exact edge/incidence bookkeeping does not imply the adversarial decision-tree lower bound.

    **Catalog depth (30 Dec):** 21 reduction statements; 2/14 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 0 / 2 linked PRs; 2 / 5 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 4 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-evasiveness-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-evasiveness-conjecture.lean)

- **[GNRS conjecture](../problems/entries/g/b/gnrs-conjecture--bbb03acc1e1e/README.md)]** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

    **Original target:** Uniform bounded distortion for every connected graph in the family.

    **Comparison only (no proved target transfer):** [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [ConvexActionUniformity](../problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

    **Remaining gate:** Exact translation-ball geometry or compact-action isometry does not guarantee a uniformly bounded ℓ¹ distortion embedding.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 10 reduction statements; 4/8 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 2 distinct contributor handles (PRs + reductions); 0 / 0 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/wp-gnrs-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-gnrs-conjecture.lean)

- **[List edge-colouring conjecture](../problems/entries/l/f/list-edge-colouring-conjecture--f4e130317a67/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** For all loopless finite multigraphs, lists of chromatic-index size admit proper edge coloring.

    **Comparison only (no proved target transfer):** [AffineCoverRankTwo](../problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.; [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.

    **Remaining gate:** Incidence and exact membership accounting do not construct a globally compatible coloring.

    **Catalog depth (30 Dec):** 14 reduction statements; 3/11 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 4 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-list-edge-colouring-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-list-edge-colouring-conjecture.lean)

- **[Lovász's conjecture (1970).](../problems/entries/l/7/lovasz-s-conjecture-1970--7ddbe16672ae/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Hamiltonian path visits each original vertex exactly once.

    **Comparison only (no proved target transfer):** [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [ConvexActionUniformity](../problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) (uniformity_necessary, separated_pairs_obstruction): Continuous injective isometric realization of compact actions forces equicontinuity.

    **Remaining gate:** Connectivity and exact balls give reach, not a spanning path without repetition.

    **Catalog depth (30 Dec):** 16 reduction statements; 3/12 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 3 distinct contributor handles (PRs + reductions); 0 / 3 linked PRs; 0 / 1 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

    [catalog](https://lefttosolve.com/p/LovaszConjecture.lovasz_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LovaszConjecture.lean#L60)

- **[Vizing's conjecture (1968).](../problems/entries/v/4/vizing-s-conjecture-1968--493970c8c229/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Domination number of product at least product of factors’ domination numbers.

    **Root-specific work and supporting kernels (root gate open):** [SignalYGraphBall](../../../verification/mathlib/SignalYGraphBall.lean) (budget_monotone, translate_ball_iff): Budget monotonicity and translation equivalence for additive balls.; [AffineCoverRankTwo](../problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) (flat_iff_card_and_displacements, four_point_flat_gate): Binary flats characterized by cardinality and displacement closure; four-point gate.

    **Remaining gate:** Cover witnesses and coordinate projection do not prove the multiplicative domination bound. The staged product-slab counterexample falsifies projection-only domination, not the conjecture; see the [critical-product step](https://lefttosolve.com/p/VizingConjecture.vizing_conjecture.R1.H2.R1.H3.R1.H2).

    **Catalog depth (30 Dec):** 55 reduction statements; 16/36 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 6 distinct contributor handles (PRs + reductions); 1 / 5 linked PRs; 2 / 11 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 12 (not necessarily active).

    [catalog](https://lefttosolve.com/p/VizingConjecture.vizing_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/VizingConjecture.lean#L49)

</details>

<details markdown="1">
<summary>Additive relations and spectral counts · 12 questions</summary>

- **[The Birch and Swinnerton-Dyer (BSD) Conjecture — weakBSD](../problems/entries/t/9/the-birch-and-swinnerton-dyer-bsd-conjecture-wea--9b59c70762d1/README.md)]** · Left to Solve snapshot: external result reported; confirmation pending · mixed structure

    **Original target:** Rational Mordell–Weil rank equals order of vanishing at s=1.

    **Comparison only (no proved target transfer):** [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.; [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.

    **Remaining gate:** Finite rank and group displacement do not link rational points to analytic vanishing.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 885 reduction statements; 229/586 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 12 distinct contributor handles (PRs + reductions); 6 / 30 linked PRs; 3 / 94 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 144 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/WeierstrassCurve.Affine.Rat.weakBSD) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/BSD.lean#L113)

- **[Yang–Mills existence and mass gap](../problems/entries/y/8/yangmills-existence-and-mass-gap--8b5e8701af2d/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Construct the stipulated quantum field for every compact simple gauge group with positive mass gap.

    **Comparison only (no proved target transfer):** [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.; [AtomicConservation](../../../SignalY/AtomicConservation.lean) (charge_conserved, nuclei_preserved): Modeled finite charge and nuclei conservation.

    **Remaining gate:** Finite positive semidefinite matrices and conservation laws do not construct a continuum quantum field or establish the gap.

    **Catalog depth (30 Dec):** 71 reduction statements; 22/48 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 9 distinct contributor handles (PRs + reductions); 6 / 18 linked PRs; 4 / 7 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 16 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-yang-mills-existence-and-mass-gap) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-yang-mills-existence-and-mass-gap.lean)

- **[Friedgut–Kalai entropy–influence conjecture](../problems/entries/f/9/friedgutkalai-entropyinfluence-conjecture--95c5aeed29fa/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Spectral entropy bounded by a universal constant times influence.

    **Root-specific work and supporting kernels (root gate open):** [TernarySpectrumQuotient](../problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) (quotient_rank, quotientCharacter_injective, factors_iff): Exact ternary frequency quotient rank and character recovery.

    **Remaining gate:** Ternary character quotients preserve labels and rank, not the binary entropy–influence inequality. The live [within-level entropy step](https://lefttosolve.com/p/wpc-entropy-influence-conjecture.R1.H2) remains open; entropy of levels is already proved upstream.

    **Catalog depth (30 Dec):** 14 reduction statements; 4/12 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 4 distinct contributor handles (PRs + reductions); 0 / 4 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 11 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-entropy-influence-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-entropy-influence-conjecture.lean)

- **[Hadamard's conjecture](../problems/entries/h/8/hadamard-s-conjecture--89ca2ff798ce/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** At every order 4k, entries ±1 and pairwise row inner products zero, with squared norm 4k.

    **Root-specific work and supporting kernels (root gate open):** [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

    **Remaining gate:** Gram positivity and symmetry are available; existence of an orthogonal sign matrix for every order is not. The earlier [signed correlation branch](https://lefttosolve.com/p/Hadamard.HadamardConjecture.R2.H2.R1.H2) and the [balanced-block completion branch](https://lefttosolve.com/p/Hadamard.HadamardConjecture.R1.H3.R1.H3.R2.H2) are distinct. A row-support size of 2k and pair intersection k give sign orthogonality; constructing 4k−10 or 4k−9 actual rows with the required parity is not yet established.

    **Catalog depth (30 Dec):** 89 reduction statements; 16/52 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 8 distinct contributor handles (PRs + reductions); 0 / 16 linked PRs; 9 / 22 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 23 (not necessarily active).

    [catalog](https://lefttosolve.com/p/Hadamard.HadamardConjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Hadamard.lean#L91)

- **[Log-rank conjecture](../problems/entries/l/2/log-rank-conjecture--2905ef89dbbc/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Deterministic communication cost polylogarithmic in real matrix rank.

    **Root-specific work and supporting kernels (root gate open):** [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.

    **Remaining gate:** Rank recovery is linear; protocol partition and communication-cost upper bound must be proved separately. The existing overlap-rank gate is exact; it does not imply the needed large monochromatic rectangles. The catalog's transfer step is already proved.

    **Catalog depth (30 Dec):** 14 reduction statements; 4/10 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 3 distinct contributor handles (PRs + reductions); 10 / 12 linked PRs; 3 / 3 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 5 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-log-rank-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-log-rank-conjecture.lean)

- **[Quantum unique ergodicity conjecture](../problems/entries/q/6/quantum-unique-ergodicity-conjecture--67b23eae1dbd/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Quantum unique ergodicity, an asymptotic microlocal distribution statement.

    **Comparison only (no proved target transfer):** [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

    **Remaining gate:** Finite Gram and adjoint certificates do not establish high-energy equidistribution.

    **Catalog depth (30 Dec):** 31 reduction statements; 7/21 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 7 distinct contributor handles (PRs + reductions); 1 / 6 linked PRs; 2 / 8 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-quantum-unique-ergodicity-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-quantum-unique-ergodicity-conjecture.lean)

- **[Generalized Ramanujan conjecture for GL(n)](../problems/entries/g/9/generalized-ramanujan-conjecture-for-gl-n--99d6bdc458d7/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Temperedness in the stated places, for the specified automorphic family.

    **Comparison only (no proved target transfer):** [RamanujanIntake](../../../RamanujanIntake.lean) (pentagonal_affine, partition5_residue, partition5_exact): Pentagonal displacement and residue-five indices, not automorphic forms.; [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

    **Remaining gate:** Classical Ramanujan identities share a name, not the conjecture. No automorphic temperedness bridge.

    **Catalog depth (30 Dec):** 19 reduction statements; 1/15 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 4 distinct contributor handles (PRs + reductions); 2 / 3 linked PRs; 1 / 5 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 3 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-generalized-ramanujan) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-generalized-ramanujan.lean)

- **[Online Boolean matrix–vector (OMv) conjecture](../problems/entries/o/9/online-boolean-matrixvector-omv-conjecture--9bb5c0d69823/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Correct Boolean outputs; exclude a truly subcubic online algorithm under the stated model.

    **Comparison only (no proved target transfer):** [AffineRankCertificate](../../../SignalY/AffineRankCertificate.lean) (scaled_exact, scaled_trivial_kernel): Exact scaled inverse and trivial kernel under its hypotheses.; [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.

    **Remaining gate:** Boolean OR/AND is not field matrix multiplication; no word-RAM lower bound follows.

    **Catalog depth (30 Dec):** 16 reduction statements; 7/12 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 14 distinct contributor handles (PRs + reductions); 1 / 14 linked PRs; 1 / 6 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 2 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wpc-omv-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wpc-omv-conjecture.lean)

- **[Chowla's Conjecture](../problems/entries/c/f/chowla-s-conjecture--f36db4e6603b/README.md)]** · Left to Solve snapshot: external result reported; confirmation pending · direct operation

    **Original target:** Unweighted Cesàro correlations tend to zero for each nonempty distinct-shift pattern.

    **Comparison only (no proved target transfer):** [SetspaceSpectral](../../../SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.; [SetspacePrime](../../../SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

    **Remaining gate:** Left to Solve reports a solution elsewhere and marks confirmation as pending. Shared translation alone does not prove Liouville cancellation; no independent complete root replay is recorded here.

    **Left to Solve catalog status:** Reported solved elsewhere; confirmation pending on Left to Solve. This is not an Affinity submission restriction.

    **Catalog depth (30 Dec):** 72 reduction statements; 13/51 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 20 distinct contributor handles (PRs + reductions); 22 / 107 linked PRs; 3 / 13 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 24 (not necessarily active). Left to Solve confirmation pending.

    [catalog](https://lefttosolve.com/p/ChowlaLiouvilleConjecture.chowla_liouville_conjecture) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ChowlaLiouvilleConjecture.lean#L57)

- **[Selberg's 1/4 conjecture](../problems/entries/s/1/selberg-s-1-4-conjecture--1cfddcae3267/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Positive cusp eigenvalues at least 1/4.

    **Comparison only (no proved target transfer):** [SetspaceGramMatrix](../../../verification/mathlib/SetspaceGramMatrix.lean) (matrix_symm, matrix_quadratic): Symmetry and nonnegative quadratic form of the constructed Gram matrix.; [SetspaceGramSpectral](../../../verification/mathlib/SetspaceGramSpectral.lean) (hermitian, diagonal_recover): Hermitian property and diagonal recovery for the constructed matrix.; [SetspaceSpectral](../../../SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.

    **Remaining gate:** Finite matrix positivity and root identities are not a hyperbolic spectral lower bound.

    **Catalog depth (30 Dec):** 32 reduction statements; 6/23 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 2 / 6 distinct contributor handles (PRs + reductions); 0 / 11 linked PRs; 6 / 11 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 0 (accounts: 0) · Open linked PRs 0 (not necessarily active).

    [catalog](https://lefttosolve.com/p/wp-selberg-s-1-4-conjecture) · [pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/3211839da681b6e2eb741bb15065194e640d95f4/statements/wp-selberg-s-1-4-conjecture.lean)

- **[Goldbach's conjecture](../problems/entries/g/f/goldbach-s-conjecture--f0632260ee99/README.md)]** · Catalog snapshot: open root · direct operation

    **Original target:** Actual prime membership at both endpoints for every even n>2.

    **Root-specific work and supporting kernels (root gate open):** [ExactGroupCommutator](../../../SignalY/ExactGroupCommutator.lean) (diff_common_add, group_displacement_level): Common-shift displacement and group commutator filtration in the modeled carrier.; [SetspacePrime](../../../SignalY/SetspacePrime.lean) (least_irreducible, extend_closed): Least missing member of a closed multiplicative carrier is irreducible; closure extension.

    **Remaining gate:** Exact difference and least-missing irreducible lemma exist; neither guarantees a prime pair at every even displacement. H1 covers the finite range and H2 the complementary tail. H1 merged, H2 accepted locally and awaiting external review; frequency cancellation and other Goldbach obligations remain.

    **Catalog depth (30 Dec):** 63 reduction statements; 15/45 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 1 / 17 distinct contributor handles (PRs + reductions); 1 / 22 linked PRs; 0 / 9 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 1 (accounts: 1) · Open linked PRs 22 (not necessarily active).

    [catalog](https://lefttosolve.com/p/GoldbachConjecture.goldbach) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/GoldbachConjecture.lean#L36)

- **[Lehmer's Mahler measure problem](../problems/entries/l/d/lehmer-s-mahler-measure-problem--ddc345cf020a/README.md)]** · Catalog snapshot: open root · mixed structure

    **Original target:** Uniform positive gap of Mahler measure above 1.

    **Comparison only (no proved target transfer):** [SetspaceSpectral](../../../SignalY/SetspaceSpectral.lean) (telescope, root_power, norm_transfer): Finite algebraic series and conditional root/norm identities.

    **Remaining gate:** Root-power and norm-transfer identities do not establish a universal lower bound over all polynomials.

    **Catalog depth (30 Dec):** 13 reduction statements; 6/9 terminal statements marked checked.

    **Activity snapshot (30 Dec; 24h / 7d):** 0 / 7 distinct contributor handles (PRs + reductions); 0 / 7 linked PRs; 0 / 2 reduction groups.

    **Queue snapshot (30 Dec):** Root agents 0 · Desk-pending targets 1 (accounts: 1) · Open linked PRs 6 (not necessarily active).

    [catalog](https://lefttosolve.com/p/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem) · [pinned Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LehmerMahlerMeasureProblem.lean#L58)

</details>

## Audit boundary

These placements reuse the previous full intake source comparison, with all 68 newly linked paths confirmed in the public repository at `13d9bd151526b327b0299ef176505d41ccf1da13`. The current public source register contains 793 distinct Lean source links; the earlier 835-source staged inventory and subsequent proof receipts remain separate. Eighteen relevant bodies were read in the midpoint rescan, not all 793 recompiled. A classification is not a theorem, an analogy is not a reduction, and a local checker receipt is not a merged proof.

Current priority: Černý’s universal full-carrier depth bound. The public tree has 119 reduction statements across 57 reductions: 21 of 72 terminal statements checked. PR [#412790](https://github.com/lefttosolve2/open-math-agents/pull/412790) shortened an existing balanced-alphabet proof; the root and residual H3 remain open. The 29 December external carrier recoveries are not Affinity submissions.
