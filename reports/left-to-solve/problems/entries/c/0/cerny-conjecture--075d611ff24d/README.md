# Černý Conjecture

## Original question

- [Original source](https://en.wikipedia.org/wiki/Synchronizing_word)
- [Catalog statement and evidence](https://lefttosolve.com/p/CernyConjecture.cerny_conjecture)
- [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/CernyConjecture.lean#L60)

## Affine shape

Iterated legal map composition on subset images, with rooted forward and backward depth, retained witnesses, and exact pair-gap recovery.

## Current checkpoint

The 48 finite reset witnesses are bundled in [Lean](https://github.com/signal-y-observatory/affinity-affine-mapper/blob/main/reports/affine/leaf-closure/applications/cerny/CernyWitnessBundle48.lean). Local checkpoint 69 checks rooted forward/backward depth and pair-gap recovery. The universal full-carrier injection or total-depth bound K ≤ (n−1)² remains open: proper-cut matching and finite witnesses do not establish the full cut. Terminal rank-two and first-drop bounds are available; the higher-rank global budget is not closed.

## Next checkpoint

Prove the complete injection or a genuine total-depth bound; no additional proper-cut checks count as full closure.
