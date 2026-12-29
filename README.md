# Affinity - Affine Mapper.

[Enter.](https://signal-y-observatory.github.io/affinity-affine-mapper/)

**Map the entire space first.** Start with what moves and what stays fixed. Find the strongest checked midpoint; prove a shared relationship once and retain each problem's original conditions and witnesses.

An affine map has the form $f(x)=Mx+t$. If $B-A=r$, then $f(B)-f(A)=Mr$. The common offset cancels. Affine combinations are also preserved.

<a name="example"></a>
<a name="why-affine-work-is-faster"></a>

For example, $A=-1$, $B=1$ gives $r=2$. Translating both by $-4$ gives $(-5,-3)$ with the same displacement. [Lean proof](SignalY/AffineTranslationMovement.lean).

## Math working language

<a name="working-language"></a>
<a name="model"></a>
<a name="how-the-work-moves"></a>

A word directs mathematical movement from a present referent while retaining its relationship to the past. $A$ is the held referent, $B$ the present, and $r=B-A$ their directed difference in a common affine carrier.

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
| Align | Match the exact hypotheses and conclusion of a proof to the next obligation. |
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

**Depth:** inward, $K\cap\ker F$ distinguishes sources; outward, $D+\operatorname{im}G$ adds directions. The origin and required relation are retained. [Discrete balls](BALL-GRAPH.md).

**Bundle:** successive readings compose through the exact intermediate witness; joint readings share a common source; proof obligations retain their individual hypotheses and parent reductions. [Path composition](SignalY/AffinePathComposition.lean) · [Joint fibers](SignalY/GlobalAffineFiber.lean).

### Universal leaf closure

If a family of leaf predicates is represented exactly by affine equations in a carrier of dimension $d$, at most $d+1$ independent original equations recover all of them, including their offsets. The original source witness and the parent reduction must be retained.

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
