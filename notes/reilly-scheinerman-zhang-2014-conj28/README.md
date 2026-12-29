# Universal vertices in random threshold digraphs

Original question: Reilly, Scheinerman and Zhang, Conjecture 28, [Electronic Journal of Combinatorics 21(2), P2.48 (2014)](https://doi.org/10.37236/4050).

In the original iid uniform two-coordinate threshold model, take the underlying undirected OR graph: two distinct vertices are adjacent if either directed arc is present. For its number U_n of universal vertices, P(U_n=0)=Θ(n^{-1/2}), E[U_n]=H_n exactly, and U_n/log n→1 in probability. The theorem includes explicit upper and lower probability bounds. It proves the conjecture and identifies the sharp order of the exceptional probability, not the exact leading constant. This is neither directed out-domination nor a result about uniform sampling of distinct threshold digraphs.

The original paper’s directed out-domination and connectivity results are not claimed as new.

## Proof and verification

- [Full proof (Markdown)](PROOF.md) and [LaTeX source](proof.tex).
- [Exact finite regression program](verify/check.py) and [recorded output](verify/check.log). The theorem is proved mathematically; finite checks are corroboration only.
- Reproduce using Python 3: `python3 verify/check.py`. No third-party packages are required.
- Public file integrity: `sha256sum -c SHA256SUMS`.

## Provenance

Developed with collaborative AI mathematical work and independently reviewed by two AI reviewers. This note is not peer reviewed or formally verified. Literature and public-source searches were targeted, not an absolute priority guarantee. The public source contains the complete proof and reproducible regression, without private review records.
