# Proof audit · 27 December 2026

**Scope:** published source revision [0e3605b3](https://github.com/signal-y-observatory/affinity-affine-mapper/tree/0e3605b3dbf3e1d3d09a4ace1275dc79376daabc). Every tracked Lean source was read and matched to its Git blob. This is a historical source audit, not a new full kernel build. For the current source inventory and canonical replacements, see [FILES.md](FILES.md).

| Source inventory | Result |
| --- | ---: |
| Tracked Lean files | 796 |
| Files containing theorem/lemma declaration lines | 778 |
| Theorem / lemma declaration lines (lexical) | 7,547 |
| Source bytes | 5,898,139 |
| Prior source-body reviews whose blobs still match | 18 of 18 |
| Named midpoint references checked against declaration signatures | 40 across 18 sources |

[Complete source register](PROOF-AUDIT.tsv) records each blob, SHA-256, lexical declaration counts and marker review. Counts are not proof counts. Lexical scanning removes comments and quoted strings; it cannot certify proof terms, imported axioms, statement fidelity or generated declarations.

## Flags reviewed

- [CottDistinctionsAxiomAudit.lean](../CottDistinctionsAxiomAudit.lean): the `sorryAx` occurrence is an axiom-auditor test, not a proof use.
- [AscendingAnnihilatorGate.lean](../SignalY/AscendingAnnihilatorGate.lean): `admit` names the explicitly defined admission predicate, not an unfinished tactic.
- [replay_exact.lean](../tools/proof-view/replay_exact.lean): `unsafe` is an IO checker entry point. Do not count tooling as theorem evidence.

No other selected direct `sorry`, `admit`, `sorryAx`, `axiom`, `native_decide`, `ofReduceBool`, `opaque` or `unsafe` lexical marker was found. Transitive dependencies still require kernel/axiom replay. The 5,208 `#print axioms` directives in sources are requests for evidence, not successful verdicts.

Three previously unindexed files are now routed under external correspondences: [Distinctions intake](../DistinctionsIntake.lean), [Cott replay](../CottDistinctionsReplay.lean), [Cott axiom audit](../CottDistinctionsAxiomAudit.lean). The latter two run in the upstream pinned environment, not the Signal Y aggregate.

## Exact proof receipts

- Goldbach finite prime mass [PR 369054](https://github.com/lefttosolve2/open-math-agents/pull/369054) and distinct finite weighted-sieve leaf [PR 381261](https://github.com/lefttosolve2/open-math-agents/pull/381261): merged.
- Goldbach complementary prime-mass [PR 371334](https://github.com/lefttosolve2/open-math-agents/pull/371334) and Lang–Trotter [PR 373366](https://github.com/lefttosolve2/open-math-agents/pull/373366): open, prior local checks passed, external infrastructure fault. No new mathematical rejection.
- Separate weighted-divisor reduction: [H1](https://lefttosolve.com/p/GoldbachConjecture.goldbach.R2.H2.R1.H1.R3.H3.R1.H1) passed the native exact statement guard and standard-axiom check; [H2](https://lefttosolve.com/p/GoldbachConjecture.goldbach.R2.H2.R1.H1.R3.H3.R1.H2) passed the linked theorem check at 04:07 CT, all 31 modules passed, standard axioms only. The exact single-file statement guard and standard-axiom check passed at 04:13:57 CT (355 seconds). H2 source SHA-256: `6c8f18bf4fe18d77b90165395cb5401246560e61380f69f897d203826e227d8a`. [H1 — finite Möbius estimates](https://github.com/lefttosolve2/open-math-agents/pull/384410) · [H2 — complementary weighted-divisor bound](https://github.com/lefttosolve2/open-math-agents/pull/384411) were submitted under @signal-y-observatory; exact submitted source hashes verified, both merged on 27 December and are marked checked in the 30 December root tree. They are not part of the audited 796 published source files.

[Historical verification receipts](../VERIFICATION.md) · [Midpoint audit](MIDPOINTS.md) · [Proof area](README.md)

Neither a source listing nor a locally checked reduction closes the original conjecture. The merged leaves are not evidence of the whole Goldbach conjecture or awarded full-root points.
