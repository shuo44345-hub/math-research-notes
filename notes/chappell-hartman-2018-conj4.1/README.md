# Path list multicoloring: sharp degree threshold and stacked triangulations

Research note responding in part to Conjecture 4.1 of Chappell–Hartman, *Path Choosability of Planar Graphs*, EJC 25(4) (2018), P4.33, DOI [10.37236/7139](https://doi.org/10.37236/7139).

## Results

- Local sufficient condition: lists with \(|L(v)|\ge r\) and \(2|L(v)|\ge(d(v)+1)r\) admit an \(r\)-fold path list multicoloring.
- Sharp universal bound over all graphs of maximum degree at most \(D\ge2\): path \((q,r)\)-choosability holds for every graph in the class exactly when \(2q\ge(D+1)r\). The necessity example \(K_{D+1}\) is unrestricted, not a planar counterexample. In particular the conjecture holds for planar graphs of maximum degree at most five.
- Every subgraph of a rooted stacked triangulation has path \((3r,r)\)-choosability for every positive \(r\), using a triangular-face token invariant.

The proofs concern induced linear forests, not proper list multicoloring or edge coloring. They do not settle the full planar conjecture. The earlier single-selection bound and the original paper's outerplanar and infinitely-many-multiplicity results are credited in the sources.

## Verification

The arguments are mathematical proofs with no finite-search premise. The deterministic Python regression checks examples of both results:

    python3 verify/a_check.py

Expected output is in [verify/a_check.log](verify/a_check.log). See also [PROOF.md](PROOF.md), [proof.tex](proof.tex) and [SHA256SUMS](SHA256SUMS).

## Provenance

This AI-assisted research note was developed collaboratively and independently reviewed twice by AI reviewers. The manuscript and the reproducibility files were checked at their frozen versions. It has not undergone human peer review, and is not presented as an accepted journal article or an absolute priority claim.
