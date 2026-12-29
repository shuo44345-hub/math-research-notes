# Eventual coefficient signs of the Seo–Yee signed products

**Status:** Partial result on [Conjecture 21](https://doi.org/10.37236/9054) of Seo and Yee, Electronic Journal of Combinatorics 27(1) (2020), P1.47.

For each fixed integer m ≥ 5, the coefficients of the reciprocal infinite product

\[
 \frac{1}{(q,-q^{m-1};q^m)_\infty}
\]

are strictly positive for all sufficiently large indices, with an explicit leading asymptotic. More generally, for fixed coprime integers 1 ≤ a < m/2, replacing the exponents 1 and m−1 by a and m−a gives eventually positive coefficients for odd a and eventually alternating signs for even a. The original all-coefficients conjecture remains unresolved here; no effective onset is asserted. The already-established m = 4 result and the separate monotonicity conjecture are not claimed.

The mathematical proof combines known single-product expansions with a uniform minor-arc estimate, then compares the two real-axis contributions. It requires no numerical computation.

* Full mathematical argument, coefficient asymptotics, exact scope, and references: [PROOF.md](PROOF.md).
* Matching source: [proof.tex](proof.tex).
* Optional exact coefficient consistency checks: run

      python3 verify/a_check.py

  See the [actual log](verify/a_check.log). The finite checks are not used to prove the asymptotic or infer positivity beyond the tested range.

This research note was developed through AI collaboration and independently checked by two AI reviewers. It is not peer reviewed and does not assert absolute priority.
