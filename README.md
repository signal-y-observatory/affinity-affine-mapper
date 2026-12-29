# Affinity - Affine Mapper.

[Enter.](https://signal-y-observatory.github.io/affinity-affine-mapper/)

**Map the entire space first.**

Hold the past referent `A` fixed. The present `B` moves relative to it. Lock the directed displacement `r = B − A` before transporting the pair.

An affine map has the form `f(x) = Mx + t`.

**`B − A = r ⇒ f(B) − f(A) = Mr`**

The offset cancels; affine combinations are preserved. Prove a shared relationship once, keeping its conditions and witnesses.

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

From the repository root: `lake build`. [Windows viewer](tools/proof-view/DISCRETE-REFERENT-BALLS.md).

</details>

## Left to Solve

[Pending proofs and review status](reports/left-to-solve/PENDING.md) · [Grand Challenges by midpoint](reports/left-to-solve/grand-challenges/MIDPOINTS.md) · [Proofs by affine shape](proofs/LEFT-TO-SOLVE.md) · [Problem map](reports/left-to-solve/PROBLEMS.md)

### Grand Challenge breakdown

**50 original roots mapped.** The Pages audit lists 48 open roots, one catalog label marked known with scope unconfirmed, and one catalog page not rechecked. No full-root closure is claimed in this breakdown.

Open an affine family for the original addressed questions and remaining obligations.

<details>
<summary>Coordinate change and displacement — 7 (1 direct; 6 mixed)</summary>

| Original question | Root status / affine bridge | Shared midpoint | Remaining gate |
| --- | --- | --- | --- |
| [Resolution of singularities in positive characteristic.](reports/left-to-solve/problems/entries/r/9/resolution-of-singularities-in-positive-characte--94de7ce4d0b7/README.md) | Open root · mixed structure | [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean) | Affine coordinate recovery is local linear algebra, not resolution by birational modifications. |
| [Inverse Galois problem](reports/left-to-solve/problems/entries/i/2/inverse-galois-problem--20d5184679cd/README.md) | Open root · mixed structure | [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean); [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) | Representing a group or preserving its multiplication does not produce a field extension. |
| [Novikov conjecture](reports/left-to-solve/problems/entries/n/f/novikov-conjecture--fe46480fd7bd/README.md) | Open root · mixed structure | [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) | Metric or affine-action equivalence is a different relation from homotopy and does not supply characteristic-class invariance. |
| [Jacobian conjecture](reports/left-to-solve/problems/entries/j/a/jacobian-conjecture--a9c43eec0567/README.md) | Open root · mixed structure | [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) | Linear left-inverse recovery covers the genuinely affine subcase only; polynomial local Jacobian is not a global inverse. |
| [Weak cosmic censorship conjecture](reports/left-to-solve/problems/entries/w/a/weak-cosmic-censorship-conjecture--a44637c5186e/README.md) | Open root · mixed structure | [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) | Affine/metric action controls only coordinate examples; no Einstein evolution, causal or genericity theorem. |
| [Mumford–Tate conjecture](reports/left-to-solve/problems/entries/m/7/mumfordtate-conjecture--7228bc4f4039/README.md) | Open root · mixed structure | [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean); [AffineRankCertificate](SignalY/AffineRankCertificate.lean) | Finite matrix group and rank facts do not identify the arithmetic Galois/period groups. |
| [Cramér's Conjecture](reports/left-to-solve/problems/entries/c/c/cramer-s-conjecture--c1c96a7a6529/README.md) | Open root · direct operation | [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean); [SetspacePrime](SignalY/SetspacePrime.lean) | Displacement is affine but shifting need not preserve primality or consecutiveness; no prime-gap upper bound. |

[Full family on Pages](https://signal-y-observatory.github.io/affinity-affine-mapper/#coordinate-displacement)

</details>

<details>
<summary>Affine combinations and generation — 3 (3 mixed)</summary>

| Original question | Root status / affine bridge | Shared midpoint | Remaining gate |
| --- | --- | --- | --- |
| [Hodge conjecture](reports/left-to-solve/problems/entries/h/0/hodge-conjecture--086faceaf209/README.md) | Open root · mixed structure | [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean); [AffineRankCertificate](SignalY/AffineRankCertificate.lean) | Linear span recovery does not construct algebraic cycles; compare the Lean chain formulation with the classical cohomological statement. |
| [Tate conjecture](reports/left-to-solve/problems/entries/t/a/tate-conjecture--a8ee6dad227e/README.md) | Open root · mixed structure | [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean); [AffineRankCertificate](SignalY/AffineRankCertificate.lean) | Exact vector span is only the linear layer; algebraicity and étale comparison remain. |
| [Fujita conjecture](reports/left-to-solve/problems/entries/f/7/fujita-conjecture--78ac3902229c/README.md) | Open root · mixed structure | [AffineGlueRecovery](SignalY/AffineGlueRecovery.lean); [AffineRankCertificate](SignalY/AffineRankCertificate.lean) | A checked affine interpolation span does not produce global holomorphic sections or separate points and tangents. |

[Full family on Pages](https://signal-y-observatory.github.io/affinity-affine-mapper/#combinations-generation)

</details>

<details>
<summary>Projection, fibers and residues — 9 (2 direct; 7 mixed)</summary>

| Original question | Root status / affine bridge | Shared midpoint | Remaining gate |
| --- | --- | --- | --- |
| [Do one-way functions exist?](reports/left-to-solve/problems/entries/d/d/do-one-way-functions-exist--d2514b127698/README.md) | Open root · mixed structure | [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) | An information-loss fiber is not a computational hardness certificate. Injective functions may also be hard to invert. |
| [Elliott–Halberstam conjecture](reports/left-to-solve/problems/entries/e/c/elliotthalberstam-conjecture--c24339a1a815/README.md) | Open root · direct operation | [ExactResidueLift](SignalY/ExactResidueLift.lean); [SetspacePrime](SignalY/SetspacePrime.lean) | Congruence lifting does not imply uniform analytic prime distribution. |
| [Grothendieck–Katz p-curvature conjecture](reports/left-to-solve/problems/entries/g/a/grothendieckkatz-p-curvature-conjecture--ac87e816467b/README.md) | Open root · mixed structure | [ExactResidueLift](SignalY/ExactResidueLift.lean); [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) | Finite modular lifts do not give algebraicity of differential solutions; audit exact formulation before reuse. |
| [The Bateman-Horn Conjecture](reports/left-to-solve/problems/entries/t/6/the-bateman-horn-conjecture--68370e17745a/README.md) | Open root · mixed structure | [ExactResidueLift](SignalY/ExactResidueLift.lean); [SetspacePrime](SignalY/SetspacePrime.lean) | Exact local roots are ingredients, not prime-value asymptotics or convergence of the predicted density. |
| [Cohen–Lenstra Heuristic (Imaginary Quadratic Case, `u = 0`)](reports/left-to-solve/problems/entries/c/b/cohenlenstra-heuristic-imaginary-quadratic-case--b541a4339804/README.md) | Open root · mixed structure | [ExactResidueLift](SignalY/ExactResidueLift.lean); [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) | Finite residue and group structure do not count number fields or determine the distribution. |
| [Littlewood conjectures](reports/left-to-solve/problems/entries/l/d/littlewood-conjectures--d35c40d149fd/README.md) | Open root · direct operation | [AffineApproximationChart](reports/left-to-solve/problems/entries/a/f/a-khintchine-type-theorem-for-affine-subspaces--fce2358122ae/AffineApproximationChart.lean); [ExactResidueLift](SignalY/ExactResidueLift.lean) | Existing integer-translation invariance and approximation charts are genuine shared operations; the multiplicative uniform-in-α,β limit remains. The staged canonical residue/wedge and clipped strip calculations are checked; universal covering remains at the exact residue-cover step. |
| [Weight monodromy conjecture](reports/left-to-solve/problems/entries/w/7/weight-monodromy-conjecture--713803a688e0/README.md) | Open root · mixed structure | [ExactResidueLift](SignalY/ExactResidueLift.lean); [TernarySpectrumQuotient](reports/left-to-solve/problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) | Residue and quotient rank accounting do not prove the arithmetic weight statement. |
| [Lang–Trotter conjecture (fixed trace)](reports/left-to-solve/problems/entries/l/7/langtrotter-conjecture-fixed-trace--74f10f119e18/README.md) | Open root · mixed structure | [ExactResidueLift](SignalY/ExactResidueLift.lean); [AffineRankCertificate](SignalY/AffineRankCertificate.lean) | Residue and coordinate reconstruction are local; global Frobenius equidistribution at fixed trace and the asymptotic are missing. The direct Hasse-coefficient attempt recovered the exact centered trace for p>16 and agreed with 89 independent point counts, but does not establish its frequency. H1 actual bounded index is a classical theorem still needing formalization; H2 submitted; H3 parked. Hasse invariant source. |
| [The integer factorization problem](reports/left-to-solve/problems/entries/t/8/the-integer-factorization-problem--844579473b4c/README.md) | Open root · mixed structure | [SetspacePrime](SignalY/SetspacePrime.lean); [ExactResidueLift](SignalY/ExactResidueLift.lean) | Least-missing irreducibility and modular witnesses guarantee neither efficient factor recovery nor the complexity bound. |

[Full family on Pages](https://signal-y-observatory.github.io/affinity-affine-mapper/#projection-fibers)

</details>

<details>
<summary>Iterated and conditional transport — 11 (10 mixed; 1 no bridge)</summary>

| Original question | Root status / affine bridge | Shared midpoint | Remaining gate |
| --- | --- | --- | --- |
| [P ≠ NP](reports/left-to-solve/problems/entries/p/6/p-np--6267fd5fcb92/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean) | Composition of a certified path is not a polynomial-time algorithm or a class separation. |
| [P = BPP](reports/left-to-solve/problems/entries/p/f/p-bpp--f71223ca870a/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean) | Composition or replay of one execution does not eliminate randomness within polynomial cost. |
| [Tarski's exponential function problem.](reports/left-to-solve/problems/entries/t/0/tarski-s-exponential-function-problem--0772dda13c8f/README.md) | Open root · no demonstrated bridge | No demonstrated existing affine bridge. | No demonstrated affine carrier for arbitrary exponential quantifiers, and no decision procedure. |
| [Conjectures about the Mandelbrot and Multibrot sets — MLC](reports/left-to-solve/problems/entries/c/5/conjectures-about-the-mandelbrot-and-multibrot-s--50b85de7d820/README.md) | Open root · mixed structure | [CollatzAffineReceipt](reports/affine/iterated-transport/collatz/CollatzAffineReceipt.lean) | Branchwise affine orbit receipts for integers do not control nonlinear complex parameter topology. |
| [Dynamic optimality conjecture for splay trees](reports/left-to-solve/problems/entries/d/5/dynamic-optimality-conjecture-for-splay-trees--51ef3620ce0c/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean); [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) | Reachability and legal composition do not compare the accumulated online and offline costs. |
| [NP ≠ coNP](reports/left-to-solve/problems/entries/n/6/np-conp--630bae82324f/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean) | A legal certificate transfer does not separate the complexity classes. |
| [Sarnak conjecture](reports/left-to-solve/problems/entries/s/e/sarnak-conjecture--ed89e7b00d79/README.md) | Current catalog page not rechecked · mixed structure | [CollatzAffineReceipt](reports/affine/iterated-transport/collatz/CollatzAffineReceipt.lean); [SetspaceSpectral](SignalY/SetspaceSpectral.lean) | Finite orbit recovery and algebraic cancellation identities do not imply Möbius disjointness. |
| [Černý Conjecture](reports/left-to-solve/problems/entries/c/0/cerny-conjecture--075d611ff24d/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean); [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean); [AffineLinearReconstruction](SignalY/AffineLinearReconstruction.lean) | Compose maps and count budget, but a noninjective subset-image reset is not the existing translated ball; universal quadratic bound remains. The staged compatible affine-carrier reset bound is checked; arbitrary DFA maps do not descend automatically; see the hard-pair step. |
| [Babai–Seress Conjecture (Conjecture 1.7)](reports/left-to-solve/problems/entries/b/2/babaiseress-conjecture-conjecture-1-7--2fb886ac918f/README.md) | Open root · mixed structure | [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean); [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) | An additive translation ball and a commutator residue identity do not bound all noncommutative Cayley diameters. The checked conditional escape witness requires an actual ball with enough distinct elements; general polylogarithmic radius missing at the escape step. |
| [The Andrews-Curtis conjecture.](reports/left-to-solve/problems/entries/t/6/the-andrews-curtis-conjecture--623c6fe72133/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean); [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) | Composition and group residues do not establish orbit completeness in a free group. |
| [Does the Jones polynomial detect the unknot?](reports/left-to-solve/problems/entries/d/d/does-the-jones-polynomial-detect-the-unknot--d7135f6c279b/README.md) | Open root · mixed structure | [AffinePathComposition](SignalY/AffinePathComposition.lean) | A preserved invariant need not distinguish equivalence classes; no completeness theorem. |

[Full family on Pages](https://signal-y-observatory.github.io/affinity-affine-mapper/#conditional-transport)

</details>

<details>
<summary>Incidence, intersection and coverage — 8 (5 direct; 2 mixed; 1 no bridge)</summary>

| Original question | Root status / affine bridge | Shared midpoint | Remaining gate |
| --- | --- | --- | --- |
| [Is graph isomorphism in P?](reports/left-to-solve/problems/entries/i/6/is-graph-isomorphism-in-p--6b092e5464e6/README.md) | Open root · direct operation | [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) | Graph reachability is not an isomorphism test or a polynomial-time complexity guarantee. |
| [Union-closed sets conjecture](reports/left-to-solve/problems/entries/u/7/union-closed-sets-conjecture--7969f7cb2416/README.md) | Open root · mixed structure | [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) | Union is OR, not affine XOR. Binary flat closure is not a union-closed frequency theorem. |
| [Vaught conjecture](reports/left-to-solve/problems/entries/v/d/vaught-conjecture--deb576637aaf/README.md) | Open root · no demonstrated bridge | No demonstrated existing affine bridge. | Isomorphism is not generally affine; no demonstrated bridge to the model-spectrum dichotomy. |
| [Evasiveness (Aanderaa–Karp–Rosenberg) conjecture](reports/left-to-solve/problems/entries/e/4/evasiveness-aanderaakarprosenberg-conjecture--4e82496e4097/README.md) | Open root · direct operation | [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean); [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) | Exact edge/incidence bookkeeping does not imply the adversarial decision-tree lower bound. |
| [GNRS conjecture](reports/left-to-solve/problems/entries/g/b/gnrs-conjecture--bbb03acc1e1e/README.md) | Open root · mixed structure | [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean); [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) | Exact translation-ball geometry or compact-action isometry does not guarantee a uniformly bounded ℓ¹ distortion embedding. |
| [List edge-colouring conjecture](reports/left-to-solve/problems/entries/l/f/list-edge-colouring-conjecture--f4e130317a67/README.md) | Open root · direct operation | [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean); [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean) | Incidence and exact membership accounting do not construct a globally compatible coloring. |
| [Lovász's conjecture (1970).](reports/left-to-solve/problems/entries/l/7/lovasz-s-conjecture-1970--7ddbe16672ae/README.md) | Open root · direct operation | [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean); [ConvexActionUniformity](reports/left-to-solve/problems/entries/a/9/affine-endomaps-and-isometries-of-convex-bodies--96b6496f337e/ConvexActionUniformity.lean) | Connectivity and exact balls give reach, not a spanning path without repetition. |
| [Vizing's conjecture (1968).](reports/left-to-solve/problems/entries/v/4/vizing-s-conjecture-1968--493970c8c229/README.md) | Open root · direct operation | [SignalYGraphBall](verification/mathlib/SignalYGraphBall.lean); [AffineCoverRankTwo](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/AffineCoverRankTwo.lean) | Cover witnesses and coordinate projection do not prove the multiplicative domination bound. The staged product-slab counterexample falsifies projection-only domination, not the conjecture; see the critical-product step. |

[Full family on Pages](https://signal-y-observatory.github.io/affinity-affine-mapper/#incidence-coverage)

</details>

<details>
<summary>Additive relations and spectral counts — 12 (5 direct; 7 mixed)</summary>

| Original question | Root status / affine bridge | Shared midpoint | Remaining gate |
| --- | --- | --- | --- |
| [The Birch and Swinnerton-Dyer (BSD) Conjecture — weakBSD](reports/left-to-solve/problems/entries/t/9/the-birch-and-swinnerton-dyer-bsd-conjecture-wea--9b59c70762d1/README.md) | Open root · mixed structure | [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean); [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean) | Finite rank and group displacement do not link rational points to analytic vanishing. |
| [Yang–Mills existence and mass gap](reports/left-to-solve/problems/entries/y/8/yangmills-existence-and-mass-gap--8b5e8701af2d/README.md) | Open root · mixed structure | [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean); [AtomicConservation](SignalY/AtomicConservation.lean) | Finite positive semidefinite matrices and conservation laws do not construct a continuum quantum field or establish the gap. |
| [Friedgut–Kalai entropy–influence conjecture](reports/left-to-solve/problems/entries/f/9/friedgutkalai-entropyinfluence-conjecture--95c5aeed29fa/README.md) | Open root · direct operation | [TernarySpectrumQuotient](reports/left-to-solve/problems/entries/h/7/how-is-the-structure-of-spectrum-in-cap-sets-wit--78f44589a70c/TernarySpectrumQuotient.lean) | Ternary character quotients preserve labels and rank, not the binary entropy–influence inequality. The live within-level entropy step remains open; entropy of levels is already proved upstream. |
| [Hadamard's conjecture](reports/left-to-solve/problems/entries/h/8/hadamard-s-conjecture--89ca2ff798ce/README.md) | Open root · direct operation | [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) | Gram positivity and symmetry are available; existence of an orthogonal sign matrix for every order is not. The earlier signed correlation branch and the balanced-block completion branch are distinct. A row-support size of 2k and pair intersection k give sign orthogonality; constructing 4k−10 or 4k−9 actual rows with the required parity is not yet established. |
| [Log-rank conjecture](reports/left-to-solve/problems/entries/l/2/log-rank-conjecture--2905ef89dbbc/README.md) | Open root · direct operation | [AffineRankCertificate](SignalY/AffineRankCertificate.lean) | Rank recovery is linear; protocol partition and communication-cost upper bound must be proved separately. The existing overlap-rank gate is exact; it does not imply the needed large monochromatic rectangles. The catalog's transfer step is already proved. |
| [Quantum unique ergodicity conjecture](reports/left-to-solve/problems/entries/q/6/quantum-unique-ergodicity-conjecture--67b23eae1dbd/README.md) | Open root · mixed structure | [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) | Finite Gram and adjoint certificates do not establish high-energy equidistribution. |
| [Generalized Ramanujan conjecture for GL(n)](reports/left-to-solve/problems/entries/g/9/generalized-ramanujan-conjecture-for-gl-n--99d6bdc458d7/README.md) | Open root · mixed structure | [RamanujanIntake](RamanujanIntake.lean); [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) | Classical Ramanujan identities share a name, not the conjecture. No automorphic temperedness bridge. |
| [Online Boolean matrix–vector (OMv) conjecture](reports/left-to-solve/problems/entries/o/9/online-boolean-matrixvector-omv-conjecture--9bb5c0d69823/README.md) | Open root · mixed structure | [AffineRankCertificate](SignalY/AffineRankCertificate.lean); [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean) | Boolean OR/AND is not field matrix multiplication; no word-RAM lower bound follows. |
| [Chowla's Conjecture](reports/left-to-solve/problems/entries/c/f/chowla-s-conjecture--f36db4e6603b/README.md) | Catalog labels known; scope unconfirmed · direct operation | [SetspaceSpectral](SignalY/SetspaceSpectral.lean); [SetspacePrime](SignalY/SetspacePrime.lean) | Shared translation is genuine; no Liouville cancellation proof. Live catalog labels this known without a solution record; verify status and scope separately. |
| [Selberg's 1/4 conjecture](reports/left-to-solve/problems/entries/s/1/selberg-s-1-4-conjecture--1cfddcae3267/README.md) | Open root · mixed structure | [SetspaceGramMatrix](verification/mathlib/SetspaceGramMatrix.lean); [SetspaceGramSpectral](verification/mathlib/SetspaceGramSpectral.lean); [SetspaceSpectral](SignalY/SetspaceSpectral.lean) | Finite matrix positivity and root identities are not a hyperbolic spectral lower bound. |
| [Goldbach's conjecture](reports/left-to-solve/problems/entries/g/f/goldbach-s-conjecture--f0632260ee99/README.md) | Open root · direct operation | [ExactGroupCommutator](SignalY/ExactGroupCommutator.lean); [SetspacePrime](SignalY/SetspacePrime.lean) | Exact difference and least-missing irreducible lemma exist; neither guarantees a prime pair at every even displacement. H1 covers the finite range and H2 the complementary tail. H1 merged, H2 accepted locally and awaiting external review; frequency cancellation and other Goldbach obligations remain. |
| [Lehmer's Mahler measure problem](reports/left-to-solve/problems/entries/l/d/lehmer-s-mahler-measure-problem--ddc345cf020a/README.md) | Open root · mixed structure | [SetspaceSpectral](SignalY/SetspaceSpectral.lean) | Root-power and norm-transfer identities do not establish a universal lower bound over all polynomials. |

[Full family on Pages](https://signal-y-observatory.github.io/affinity-affine-mapper/#additive-spectral)

</details>


[Browse the 49,602 tracking pages](reports/left-to-solve/problems/README.md). Each original question retains its statement, verified work and next obligation. [Submission record](reports/left-to-solve/README.md) distinguishes Lean verification, external review and unresolved roots.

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
