# Tarski's exponential function problem.

## Original question

- [Original source](https://en.wikipedia.org/wiki/Tarski%27s_exponential_function_problem)
- [Catalog statement and evidence](https://lefttosolve.com/p/TarskiExponentialFunctionProblem.tarski_exponential_function_problem)
- [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/TarskiExponentialFunctionProblem.lean#L75)

## Affine shape

Recovered external affine-group carrier: for y = exp(z), use (a,b)(a′,b′) = (aa′, b + ab′), with b = (z − log y)/θ and θ = 2πi. The differential residual dz − dy/y transports under the group; rational-direction projection and residue/rank arguments are used in the [Schanuel proof](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L3164-L3438).

## Current checkpoint

External affirmative theorem for the exact decidability statement is reported machine-checked: [Solution.lean](https://github.com/evnsnclr/tarski-exponential/blob/1c54b50c1ae46677805bd24dca0f8018a317d6cc/Solution.lean), [verification](https://github.com/evnsnclr/tarski-exponential/blob/1c54b50c1ae46677805bd24dca0f8018a317d6cc/VERIFICATION.md). The [independent Schanuel replay](https://math.mit.edu/~drew/schanuel/index.html) supports its input. Our audit is a source/statement comparison, not an independent full replay or our own root proof.

## Next checkpoint

Record any independent replay separately; do not submit the already reported external result as new work.
