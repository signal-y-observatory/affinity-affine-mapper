# Vaught conjecture

## Original question

- [Original source](https://en.wikipedia.org/wiki/Vaught_conjecture)
- [Catalog statement and evidence](https://lefttosolve.com/p/VaughtConjecture.vaught_conjecture)
- [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/VaughtConjecture.lean#L44)

## Affine shape

Recovered external carrier: countable graph adjacency arrays over F₂, with coordinate-permutation isomorphisms and finite-coordinate projections. The [graph construction](https://hexagonmath.org/pdf/2612.02175v1) uses transfinite grades and compactness to recover a common isomorphism witness; projections alone do not classify models.

## Current checkpoint

External [Lean construction](https://github.com/cameronfreer/vc-simpler/blob/main/VCSimpler/FO/DecidableFirstOrderCounterexample.lean) exhibits a complete first-order theory with exactly ℵ₁ countable models up to isomorphism. The exact catalog cardinal dichotomy is refuted under ¬CH, but holds under CH; the perfect-set version fails unconditionally. Source/statement audit only; no independent full replay or Affinity root proof.

## Next checkpoint

Keep the cardinal statement and the perfect-set statement distinct; do not claim unconditional refutation of the catalog statement.
