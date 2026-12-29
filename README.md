# Affinity - Affine Mapper.

[Enter.](https://signal-y-observatory.github.io/affinity-affine-mapper/)

**Map the entire space first.**

Start with what moves and what stays fixed. Begin at the intended result and recover the strongest checked midpoint. Prove a shared relationship once; carry each problem's own conditions and witnesses with it. Work on what differs.

Language proposes the movement. Lean checks the relation, exact membership and residue compatibility. When evidence stops, the checked record stops.

## Example

Let $B-A=2$ with $A=-1$, $B=1$. Translate both by $-4$: $(-5,-3)$. Both points moved. The relation did not.

For any common translation $t$, $(B+t)-(A+t)=B-A$. [Prove the operation once](SignalY/AffineTranslationMovement.lean).

A correct proof for a difference of $3$ does not answer this question.

## Why affine work is faster

Fewer different problems need to be solved.

An affine map has the form $f(x)=Mx+t$. It sends displacement $B-A$ to $M(B-A)$ and preserves affine combinations. The offset cancels. Recognize the same mathematical work under different origins, labels and representations.

### 1. Remove the origin from the search

In a translation-invariant ternary plane, 81 ordered pairs reduce to nine relative displacements. In dimension $n$, $3^{2n}$ pairs reduce to $3^n$ displacements. Recover any original pair from its anchor and difference. An absolute boundary must travel too.

[Locked affine transport](SignalY/AffineTranslationMovement.lean) · [Discrete balls](BALL-GRAPH.md)

### 2. Solve in one frame, recover every other frame

An invertible affine map sends any noncollinear triangle to $(0,0),(1,0),(0,1)$. Prove midpoint, collinearity, convex membership or area ratios there; carry the witnesses back. Lengths and angles are not generally preserved.

[Affine combinations](proofs/README.md#affine-combinations-and-new-sites) · [Lattice volume and barycentric recovery](reports/left-to-solve/problems/entries/c/3/counting-lattice-polytopes-by-volume--30bb25bf90cd/README.md)

### 3. Recover the source, not just the reading

The total $s=x+y=3$ cannot distinguish $(2,1)$ from $(1,2)$. Add $w=x-2y$: $x=(2s+w)/3$, $y=(s-w)/3$. For integers, require $s\equiv w\pmod 3$.

The same inverse serves geometry, calibrated sensors, composition measurements, imaging and data recovery when the readings obey that model. In language and AI, retaining the original evidence plays a comparable role, not a numerical coordinate model of words.

[Projection boundary](SignalY/ProjectionBoundary.lean) · [Linear reconstruction](SignalY/AffineLinearReconstruction.lean) · [Exact residue lift](SignalY/ExactResidueLift.lean) · [Broadcast projection](BROADCAST-PROJECTION.md) · [Cage families](CAGE-FAMILIES.md) · [AI through language](guides/AI-WITH-LANGUAGE.md) · [Agent instruction](SIGNAL-Y.md#agent-instruction)

These are reductions in repeated work, not universal runtime claims. Mapping and recovery have costs; the original hypotheses must match.

## One operation, many problems

| Shared operation | Where it transfers |
| --- | --- |
| Displacement | Geometry, mechanics, robotics, graphics, surveying: [common translation](SignalY/AffineTranslationMovement.lean). |
| Affine combinations | Interpolate parent edges in [C60](BUCKYBALL.md) and [Gaudiene C72](GAUDIENE-PROJECTION.md); verify each graph's actual incidence. |
| Projection and recovery | [C20](C20-FOLD.md): 20 sites → 12 readings; [Cubene](CUBENE-FOLD.md): 8 → 4; [E8](E8-FOLD.md): 240 → 183; [1,7-quadricyclene](QUADRICYCLENE-FOLD.md). Preserve the fiber and side witness. |
| Observation | [Broadcast channel](BROADCAST-PROJECTION.md): 16 inputs → eight observed states, three bits per use for this channel. |
| Reachability | [Discrete balls](BALL-GRAPH.md) and [lattice paths](reports/left-to-solve/problems/entries/l/e/lattice-paths-in-polytopes--eaf13208f384/README.md): carry the step alphabet; radius $m-1$ recovers a connected component of $m$ sites. |
| Incidence and closure | [Finite incidence](reports/left-to-solve/finite-incidence/README.md), [exact covers](reports/left-to-solve/problems/entries/c/5/covering-all-but-k-points-with-affine-subspaces--5b0fb4f55882/README.md), [half-partitions](reports/left-to-solve/problems/entries/d/7/disjoint-union-of-affine-subspaces-contains-a-la--73b4b9d4d24a/README.md). Two disjoint binary $d$-flats merge exactly when their directions agree. |
| Lattice change | [Polytope counting](reports/left-to-solve/problems/entries/c/3/counting-lattice-polytopes-by-volume--30bb25bf90cd/README.md), [minimum-area parallelograms](reports/left-to-solve/problems/entries/l/7/lattice-parallelogram-of-minimal-area-containing--77300c49aaf0/README.md), [24-cell](24-CELL-RECOVERY.md), [symmetric polytope](reports/left-to-solve/problems/entries/p/4/points-of-a-centrally-symmetric-lattice-polytope--4685db3401a3/README.md). Unimodular maps retain lattice membership and normalized volume; the 24-cell chart instead retains its common-parity lattice. |
| Iterated movement | [Ramanujan](RAMANUJAN.md), [Collatz finite receipts](reports/affine/iterated-transport/collatz/README.md), [AI conversations](guides/AI-WITH-LANGUAGE.md): carry the original witness through successive movements. This is not a proof of Collatz convergence or AI understanding. |

<a name="apply"></a>

## Fields of application

| Field | Areas |
| --- | --- |
| Mathematics | Affine and Euclidean geometry, linear algebra, convex geometry, number theory, combinatorics, graph theory, topology, analysis, probability, statistics, optimization |
| Physical sciences | Classical mechanics, electromagnetism, optics, acoustics, thermodynamics, quantum information, astronomy, geophysics |
| Matter and life | Chemistry, crystallography, molecular geometry, materials science, biophysics, bioinformatics, ecology, systems biology |
| Engineering and space | Robotics, control systems, signal processing, communications, imaging, computer vision, computer graphics, CAD, architecture, surveying, geographic information systems |
| Computation and information | Algorithms, data structures, databases, coding theory, information theory, formal verification, software engineering, machine learning, AI agents, natural language processing |
| Human and social systems | Linguistics, education, philosophy, history, psychology, social networks, economics, econometrics, finance, logistics, decision science |
| Creative work | Visual art, design, photography, music analysis, movement analysis, animation, game design |

These are potential applications; not every object or problem in them is affine.

<a name="transfer"></a>

### How the fields connect

- **Translation and coordinate change:** geometry → physics → robotics → graphics → surveying.
- **Affine combinations and new sites:** convex geometry → optimization → statistical mixtures → molecular geometry → materials and CAD.
- **Projection, fibers and residues:** geometry → optics and sensing → communications → imaging → data and AI.
- **Iterated and conditional transport:** dynamical systems → control → algorithms → software tests → agent workflows.
- **Incidence and intersection:** combinatorics → graph theory → cage models → network analysis → spatial planning.
- **Additive relations and spectral counts:** number theory → combinatorics → Fourier analysis → coding theory → statistics.



<a name="model"></a>

## How the work moves

1. **Map** the whole problem space.
2. **Bound** the eventuality: constraints, preconditions and success conditions (CPS).
3. **Recover** the strongest checked midpoint.
4. **Orbit** toward the intended result; open the missing relation as an exact leaf and retain its required return.
5. **Return** the exact evidence to its parent gate.

<a name="three-readings"></a>

### Three readings of the same movement

| Lattice | Gate |
| --- | --- |
| Affine | What stays fixed? Preserve or explicitly transport the original relationship through changes in representation. |
| Exact subset | What connects the step? Establish actual membership with the witness for that specific movement, not merely a matching endpoint. |
| Residue cylinder | What remains unresolved? Check residue compatibility and retain alternatives after projection until the original source is distinguished. |

All three refer to the same construction. See the [formal architecture](ARCHITECTURE.md#3-three-lattices).

A blocked step becomes a smaller problem, not a different goal. Audit the first unsupported movement; carry its witness back to the original gate. Other routes may remain open.

<details>
<summary>Follow a nested replay</summary>

The [finite ternary replay](tools/proof-view/LAYER-EVIDENCE.md) keeps two histories distinct: $202 \to 40 \to 13 \to 1$ and $202 \to 40 \to 1$. Both terminate at $1$. When the witness for $40 \to 13$ is withheld on the first route, that replay retains $202 \to 40$ and stops. Reaching $1$ by the second route does not supply the missing witness.

In the workflow the smaller problem is to establish the exact step $40 \to 13$. If its evidence satisfies the original gate, the first route continues from $40$. A statement that merely reaches $1$ does not perform that work.

The [nested-gate Lean proof](SignalY/ProofViewNestedGate.lean) checks that each step consumes the actual prior output and retains its origin. This checks the stated model, not an implementation of the entire workflow.

</details>

## Math working language

<a name="working-language"></a>

A word directs movement from the present referent while retaining its relationship to the past referent. **C** continues from the last checked position, not the last attempted step.

**Past and present.** A is the past (held) referent and B is the present (observed or proposed) referent; R is their relationship. Where they are points of the same affine carrier, $B-A=r$ gives the signed displacement. When a movement is admitted, its present can become the past of the next movement without losing the original referent. An address identifies an obligation; the version of that obligation depends on the present: its exact statement, hypotheses, available proofs and evidence at the held revision. A changed statement or carrier needs an explicit connection, not just the same address.

### Read the state

- **Map**. Bound the whole problem space relative to the eventuality. Retain each original address, carrier and condition; separate established relationships, candidate connections and unresolved differences.
- **Lock**. Hold the relation R between the past and present referents. Under a common translation the displacement $B-A$ stays fixed; under an affine map with linear part $M$, carry the displacement to $M(B-A)$. Do not identify different sources because their projections agree.
- **Midpoint**. Recover an established relationship between the original conditions and the eventuality. State exactly what it proves and under which hypotheses; expose the remaining connection. A midpoint need not be halfway or solve the root.
- **Depth**. Move inward by distinguishing compatible sources, or outward by admitting new directions or composing established movements. Name the past and present carriers, the held relation and the exact gain or loss. If the carrier did not change, the step adds no new carrier distinction; proof dependency depth is a separate reading.
- **Leaf**. Open an exact obligation at the frontier of the present proof route. Keep its root, parent, address, statement version, hypotheses, checked siblings and required return. A leaf can be open or checked; a further reduction may expose children, making it an internal node on that route. Close it only by proving its exact statement (including its quantifiers and conditions), then return its evidence to the applicable parent reduction. C starts from the last checked position.

### Move through the relation

- **Project**. Move through a specified map. Record its image and the information it suppresses.
- **Fiber**. Fix a reading $y$ and return the exact preimage of $y$ in the permitted carrier. For an affine observation with linear part $M$, the nonempty ambient fiber is $x_0+\ker M$.
- **Bundle**. Carry a family of fibers indexed by readings, multiple observations of a common source, or addressed obligations indexed by shared mathematical work. Keep the individual conditions and witnesses. A shared operation is a candidate bridge until its applicability to each member is established; grouping does not prove those members or make their obligations identical.
- **Lift**. Exhibit a source in the permitted fiber with exact membership and residue compatibility. Claim recovery of the original source only if the retained witness identifies it; existence and uniqueness are different.
- **Align**. Compare the exact statement, hypotheses and conclusion of a retained proof against the present gate. Retain the match and identify the exact unmatched condition.
- **Join**. Compose movements through the same intermediate witness; in a proof tree apply the checked parent reduction to its required premises. Shared endpoints or sibling addresses alone do not join proofs.
- **Carry**. Transfer a checked relationship through a proved correspondence, restriction or substitution to the next carrier or parent gate. Carry the hypotheses and witnesses with it; do not generalize beyond them.

**Fiber and bundle.** For the reading $x+y=10$, the fiber contains all permitted pairs with sum 10. A bundle carries the fibers for sums 10, 12 and 14 together, without losing which sum each pair belongs to.

Three bundle operations must remain distinct:

- **Successive readings.** Given $p:X\to Y$ and $q:Y\to Z$, a source $x$ with $q(p(x))=z$ retains the intermediate address $p(x)$. The composite fiber is the disjoint union of the fibers $p^{-1}(y)$ over $y\in q^{-1}(z)$ ([`bundle_compose`](SignalY/AffinePathComposition.lean)). This is a family of fibers, not a claim of a topological fiber bundle.
- **Joint readings.** Several maps read the same source. Their joint reading has common kernel $\bigcap_i\ker F_i$ in the linear case; a nonempty joint fiber is a translate of that kernel. Unique recovery requires a trivial common kernel on the ambient carrier (or a separate uniqueness witness on the restricted carrier). See [`joint_fiber_iff`, `fiber_is_translate` and `unique_iff_trivial_common_kernel`](SignalY/GlobalAffineFiber.lean).
- **Proof obligations.** Hold each exact proposition $L_i$ at its original address. If a shared result $T$ can be proved once, establish the connections $T\to C_i\to L_i$ with remaining conditions $C_i$ for each member. Return each proof through its own parent reduction. This is a logical bundle; it is affine only where a carrier and map have been established.

### Retain continuity

- **Audit**. Compare the present to the held past and trace the first unsupported connection. Separate a mathematical obstruction, missing evidence, changed statement and execution failure.
- **Recover**. Reconstruct the referent and its actual relation from retained evidence. Recover the last checked statement and its witnesses; resume only where continuity is established.
- **Return**. Supply the exact result required by the parent gate, then apply its reduction if all premises are available. A checked leaf is not automatically a checked parent or root.
- **Eventuality**. Hold the original success condition, including all quantifiers and hypotheses. A local closure or an equivalence is a checkpoint unless it establishes that condition (or its exact negation when the task is to resolve a conjecture).
- **C**. Perform the next justified movement from the present checkpoint. If a gate remains open, work on that missing relation or an explicitly aligned alternative route.

**More depth.** Continue inward or outward from the present carrier. For a linear carrier, inward, add a reading $F$ and narrow the compatible directions from $K$ to $K\cap\ker F$. Outward, admit a generator $G$ and expand the reachable directions from $D$ to $D+\operatorname{im}G$. Retain the same origin and relationship; return the exact new distinction or direction. If the carrier is unchanged, the move is redundant at this depth. For example, after $x+y=10$, the reading $2x+2y=20$ adds nothing; $x-y=-4$ recovers $(3,7)$. Outward, admitting $(1,-1)$ from that point recovers the fixed-sum line. Deeper is not another explanation; it is a witnessed change in the carrier.

Depth here belongs to the affine arc. It is not the indentation of a proof tree. In a ternary truncation from width $m$ to $n$ to $l$, each movement changes the observed carrier while retaining the original address. The difference in widths specifies the projected coordinates. The fiber specifies the original members that survive the reading.

For consecutive maps $p$ and $q$, the original fiber over $z$ is the bundle of the fibers of $p$ over the intermediate readings $y$ with $q(y)=z$. Each member retains its own intermediate witness. This is the [bundle composition checked in Lean](SignalY/AffinePathComposition.lean). The [nested gate](SignalY/ProofViewNestedGate.lean) requires the second movement to consume the exact first output.

### Universal leaf closure

**Recover the whole leaf, not just its shape.** Hold each original address and the actual source witness. If an indexed family of leaf predicates is represented exactly by affine equations in a carrier of dimension $d$, an independent family of at most $d+1$ original equations recovers all of them, including their offsets. The exact parent reduction must still be established. From a closed past referent, the present is closed precisely when its displacement is annihilated by the selected readings.

[Universal Leaf Closure](reports/affine/leaf-closure/README.md) · [Recovery and geometric closure (Lean)](reports/affine/leaf-closure/UniversalLeafClosure.lean) · [Transfer and minimum address count (Lean)](reports/affine/leaf-closure/UniversalLeafTransfer.lean).

<details>
<summary>Application: 48 full finite Černý witnesses</summary>

One [checked dependent bundle](reports/affine/leaf-closure/applications/cerny/CernyWitnessBundle48.lean) holds 48 original systems, their legal reset words and exact quadratic budgets. Every address and witness remains in the [case index](reports/affine/leaf-closure/applications/cerny/CERNY-48-WITNESS-INDEX.json). The theorem closes those finite instances under the stated legal-letter hypotheses. It does not close the unrestricted grand conjecture, and these 48 instances are not the 48 Grand Challenge roots citing shared kernels.

</details>

<details>
<summary>Worked examples</summary>

**Fiber — Goldbach.** Fix the even total $n=2m$. Write $p=m-s$ and $q=m+s$. The midpoint stays at $m$, the signed displacement is $2s$, and $p+q=2m$ throughout the fiber. Restrict the carrier to actual prime endpoints to obtain the original question.

**Bundle — Lang–Trotter.** Index matrices by trace $\tau$. Each trace fiber has $a+d=\tau$, so $d=\tau-a$. Carry the fixed-sum relation from the Goldbach fiber into the family of trace fibers. The actual Frobenius membership and prime frequency belong to Lang–Trotter; prime endpoint membership belongs to Goldbach.

**Depth — Goldbach.** At the finite Möbius-bound gate, retain the partial sum $A(k)$ and the smoothed residual $R(k)$. The next movement obeys $R(k+1)-R(k)=A(k)\log((k+1)/k)$. Carry that displacement through the successive cells rather than reconstructing both prefixes. The checked finite bounds return to the weighted-divisor gate.

**Leaf, carry and return — Goldbach.** The [H1 proof](https://github.com/lefttosolve2/open-math-agents/pull/384410) establishes the exact finite Möbius estimates for all real $0<y\le49152$. The [H2 proof](https://github.com/lefttosolve2/open-math-agents/pull/384411) consumes that premise, retaining its logarithmic bound, coprimality and $D\ge1048576$ cutoff. The [parent reduction](https://github.com/lefttosolve2/open-math-agents/blob/09fb0d9dac35a5d9b7b606d125f97d9a76c355a1/reductions/GoldbachConjecture.goldbach.R2.H2.R1.H1.R3.H3.R1.lean) is `H1 → H2 → H3`: it specializes `cap` to `D` and aligns the interval sets. Both leaf submissions were merged; the source reduction supplies the logical return to H3, not a proof of Goldbach. C must find the next unresolved gate in the present tree, not repeat those leaves.

**Bundle and closure — neural codes.** In the [merged disproof](https://github.com/lefttosolve2/open-math-agents/pull/390210), `trunk_recovery` maps every subset of six neurons into 13 trunk representatives (64 subsets total). `region_trunk_iff` reconnects equal trunks with actual regions of a realization; `no_wheel` uses the recovered representative and realization. `OMA.disproof` negates the exact catalog statement using the nonconvex code, four-facet bound, no local obstruction and no wheel. The counterexample is due to Henry Chan Jung; the submission formalizes it. The bundle reduces repeated work, while the final negation establishes root-level disproof.

**Bundle and exact return — finite weighted sieve.** The [merged Goldbach leaf](https://github.com/lefttosolve2/open-math-agents/pull/381261) proves the finite weighted-sieve bound (with its cutoff hypothesis) on $25001\le m\le26000$. Its 1,000 inputs recover 231 table addresses: each input has a cutoff $D$ and coprimality key $\gcd(2m,P(D))$, where $P$ is the source's modulus divisible by every prime at most $D$. `key_coprime` proves that the key preserves coprimality for each positive $a\le D\le60$. The checked `matchBlockAll` identifies the original input's address; `intBlockAll` proves the integer bounds on the 231 addresses; `finite_proof` returns the bound to every original $m$. Compression is not closure until that exact return is established; this is a finite leaf, not the Goldbach root.

**Leaf — Union-closed.** The R3.H2 leaf asks for a coordinate whose unmatched upper fibers are at least as numerous as its unmatched lower fibers. Erase that coordinate to identify the carrier; doubleton fibers cancel exactly. Find a distinct upper target for each lower source, or prove the same count inequality directly. Verify the universal claim, join it with the checked sibling and carry it back through the parent. A single balanced example or partial matching does not close the leaf.

**Fiber — Hadamard.** Fix a sign row $u$. For the next row $v$, hold $\langle u,v\rangle=0$ fixed. Intersect that linear fiber with the actual sign carrier. Bundle the compatible rows; the leaf is the missing construction at the required order.

**Join — a path.** The checked replay $202\to40\to13$ retains $40$ as its intermediate witness. Another address, $67$, projects to $13$ as well. The next arc must consume $40$; the shared reading does not authorize substituting $67$.

**Recover — execution.** If the verifier loses its connection, keep the checked source and its receipt. Restore the same source, same target and same conditions. Continue in a new execution carrier if required. A connection failure changes the route; it supplies neither a mathematical contradiction nor a proof.

</details>

<details>
<summary>Bundle the 50</summary>

The command **bundle the 50** applies to the entire [Grand Challenges midpoint map](reports/left-to-solve/grand-challenges/MIDPOINTS.md), not a difficulty list. The result is six working areas grouped by mathematical shape. Each root keeps its original address and its own remaining gate. These are a map of candidate shared operations, not six proved universal connections. The [connection audit](reports/left-to-solve/grand-challenges/MIDPOINTS.md) records 48 roots citing kernels: 39 shared-kernel-only, nine with root-specific work and an open gate. Two have no demonstrated bridge. Its 18 distinct cited Lean source paths and 87 root-to-source citations are not counts of closed leaves or proved transfers.

| Bundle | Depth to open next |
| --- | --- |
| Coordinate change and displacement (7) | Recover the invariant under the actual change of representation. At Jacobian, separate the linear inverse from the global polynomial inverse. At Cramér, hold the prime anchor and examine the gap. |
| Affine combinations and generation (3) | Move inward from a span to an actual generator. In Hodge, Tate and Fujita, recover the required algebraic cycle or section. |
| Projection, fibers and residues (9) | Hold a reading and expose its exact candidate sources. For Littlewood, retain both residues; for Lang–Trotter, retain the fixed trace; for Elliott–Halberstam, retain the congruence and prime discrepancy. |
| Iterated and conditional transport (11) | Compose the admitted paths with their intermediate witnesses. For Černý, open the synchronizing word; for Babai–Seress, the diameter bound; for splay trees, compare the accumulated costs. |
| Incidence, intersection and coverage (8) | Carry the original incidences through the move. For list edge-colouring, do not drop the original lists; for Lovász, retain each visited vertex; for Vizing, retain the actual dominating sets. |
| Additive relations and spectral counts (12) | Hold the sum or spectral reading and open its remaining count, limit or bound. Goldbach, Hadamard, entropy–influence, log-rank, Lehmer and the other roots retain distinct gates. |

Where no affine arc has been established, keep the question visible with its connection unresolved.

</details>

[Working with AI through language](guides/AI-WITH-LANGUAGE.md) · [Architecture](ARCHITECTURE.md) · [Proofs by affine shape](proofs/README.md)

## Proofs and examples by affine shape

**Proof audit.** [796 source files](proofs/PROOF-AUDIT.md) matched to their Git blobs; 7,547 theorem/lemma declaration lines. Source inventory is not a fresh kernel verdict.

**Midpoint audit.** [All 50 Grand Challenges](reports/left-to-solve/grand-challenges/MIDPOINTS.md): 49 open, one catalog-labeled known without a solution record. 40 named source references checked; two questions lack a demonstrated bridge. [Repository-wide map](proofs/MIDPOINTS.md).

| Shape | Shared midpoint | Remaining gate |
| --- | --- | --- |
| [Translation and coordinate change](proofs/README.md#translation-and-change-of-coordinates) | Move the carrier while preserving or transporting the directed difference. | Establish the extra conditions of the original problem. |
| [Affine combinations and new sites](proofs/README.md#affine-combinations-and-new-sites) | Form new points from existing points, retaining the parent construction. | Prove the new sites exist in the required carrier. |
| [Projection, fibers and residues](proofs/README.md#projection-fibers-and-residues) | Reduce a reading and retain the witness needed to recover its source. | Recover what the projection lost. |
| [Iterated and conditional transport](proofs/README.md#iterated-and-conditional-transport) | Compose movements and recover the path through its intermediate witnesses. | Prove the requested reach, termination or cost bound. |
| [Incidence, intersection and bounded configurations](proofs/README.md#incidence-intersection-and-bounded-configurations) | Join, intersect or extend exact configurations without losing their incidence. | Construct a configuration satisfying all required incidences. |
| [Additive relations and spectral counts](proofs/README.md#additive-relations-and-spectral-counts) | Count original sums, differences and translated pieces without losing multiplicity. | Establish the actual count, uniform bound or limit. |

A discrete ball records which anchors are reachable under a specified movement budget. The witness records how an anchor was reached. [Discrete balls](BALL-GRAPH.md) · [Cage families by affine operation](CAGE-FAMILIES.md) · [Examples](EXAMPLES.md)

[Additional metric, probabilistic, algebraic and analytic conditions](proofs/README.md#additional-structure-metric-algebraic-and-analytic-conditions)

[Full proof area](proofs/README.md) · [Lean source index](proofs/FILES.md) · [Verification record](VERIFICATION.md)

<details>
<summary>Build the Lean proofs</summary>

From the repository root:

```sh
lake build
```

</details>

<details>
<summary>Windows viewer (jank)</summary>

The [viewer](tools/proof-view/DISCRETE-REFERENT-BALLS.md) takes `A B r shift`. Lean accepts `-1 1 2 -4` and rejects `-1 1 3 -4`. The shift is the same. The claim about the difference is not.

Run from the repository root (requires Rust and the repository’s Lean toolchain):

```powershell
cargo run --manifest-path rust/Cargo.toml --locked --bin proof_view -- --referent-balls
```

</details>

## Left to Solve

[Left to Solve](https://lefttosolve.com/) lists math problems: some need a proof, some need a faithful Lean statement, and some are known results that still need a checked proof.

[Browse all 49,602 tracking pages](reports/left-to-solve/problems/README.md) or [open the map by affine structure](reports/left-to-solve/PROBLEMS.md). Each page retains the statement, checked work and next gate. The [working record](reports/left-to-solve/README.md) explains how that evidence is tracked.

[Left to Solve proofs by shape](proofs/LEFT-TO-SOLVE.md) shows what Lean checked and what remains open. The [full proof area](proofs/README.md) also includes work outside the catalog.

**Latest submissions:** [H1 — finite Möbius estimates](https://github.com/lefttosolve2/open-math-agents/pull/384410) · [H2 — complementary weighted-divisor bound](https://github.com/lefttosolve2/open-math-agents/pull/384411) (native guards passed; external verification pending).

**Eventuality: nothing left to solve.** The immediate commitment is to resolve the entire [Pending proofs register](reports/left-to-solve/PENDING.md), submit every eligible source-faithful Lean proof, and retain its review outcome. A checkpoint published here is not a submission to Left to Solve.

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

[Manuscript (PDF)](publications/SignalY.pdf) | [Direct download](https://raw.githubusercontent.com/signal-y-observatory/affinity-affine-mapper/main/publications/SignalY.pdf)  
[Ramanujan - The Shape of Mathematical Thought](RAMANUJAN.md)  
[Technical notes](README-TECHNICAL.md) · [Architecture](ARCHITECTURE.md) · [SIGNAL-Y](SIGNAL-Y.md) · [License](LICENSE)
