# The limiting directed diameter of random threshold digraphs

Original question: Reilly, Scheinerman and Zhang, Conjecture 32, [Electronic Journal of Combinatorics 21(2), P2.48 (2014)](https://doi.org/10.37236/4050).

Conditioned on strong connectivity in the original iid two-coordinate loopless directed model, the limiting masses at diameters 3 and 4 are respectively (12−8 log 2)/9 and (8 log 2−3)/9, with total variation error O(log n/n). The second value is about 0.28279749 and differs from the conjectured 1/4. This corrects the conjecture. Strong-connectivity probability tending to 1/4 and the conditional bound of diameter at most four with high probability are established results of the original paper, used but not claimed here. This is distinct from the universal-vertex theorem for the underlying undirected graph in Conjecture 28.

## Proof and verification

- [Full proof (Markdown)](PROOF.md) and [LaTeX source](proof.tex).
- [Exact finite regression program](verify/check.py) and [recorded output](verify/check.log). The theorem is proved mathematically; finite checks are corroboration only.
- Reproduce using Python 3: `python3 verify/check.py`. No third-party packages are required.
- Public file integrity: `sha256sum -c SHA256SUMS`.

## Provenance

Developed with collaborative AI mathematical work and independently reviewed by two AI reviewers. This note is not peer reviewed or formally verified. Literature and public-source searches were targeted, not an absolute priority guarantee. The public source contains the complete proof and reproducible regression, without private review records.
