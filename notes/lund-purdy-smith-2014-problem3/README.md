# Bounded-multiplicity pseudoline counterexamples

Original question: Lund, Purdy and Smith, Problem 3, [Electronic Journal of Combinatorics 21(2), P2.31 (2014)](https://doi.org/10.37236/4015).

For every integer j ≥ 1 there is a projective pseudoline arrangement on n=18j+7 pseudolines, maximum multiplicity at most 10 and at most 8j+7 vertices per pseudoline. For j≥8 this answers the stronger Problem 3 with ε=1/8 and bounded multiplicity. The old 4/9 asymptotic ratio itself was already attained by the original high-concurrency construction. The added feature is the bounded multiplicity, obtained by a refined exterior count and a local deltoid replacement. This does not assert a corresponding result for straight-line arrangements, optimality of 4/9, or every order.

The construction credits the published Berman–Lund–Purdy–Smith arrangement, the Dumitrescu deltoid, and the existing technique of disk replacement. A recent lower-bound result is separately cited.

## Proof and verification

- [Full proof (Markdown)](PROOF.md) and [LaTeX source](proof.tex).
- [Exact finite regression program](verify/check.py) and [recorded output](verify/check.log). The theorem is proved mathematically; finite checks are corroboration only.
- Reproduce using Python 3: `python3 verify/check.py`. No third-party packages are required.
- Public file integrity: `sha256sum -c SHA256SUMS`.

## Provenance

Developed with collaborative AI mathematical work and independently reviewed by two AI reviewers. This note is not peer reviewed or formally verified. Literature and public-source searches were targeted, not an absolute priority guarantee. The public source contains the complete proof and reproducible regression, without private review records.
