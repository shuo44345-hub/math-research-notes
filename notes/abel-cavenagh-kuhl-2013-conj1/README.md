# Good pair partitions of sufficiently large Latin squares

This research note addresses **Conjecture 1** of Abel, Cavenagh and Kuhl, *Induced subarrays of Latin squares without repeated symbols*, EJC 20(1) (2013), P44, DOI [10.37236/2372](https://doi.org/10.37236/2372).

## Proved

For every Latin square of even order \(n\ge10^6\), pair the rows and columns into two-element sets so that each induced \(2\times2\) block has four distinct symbols. More strongly, a uniformly random row pairing can be completed with probability at least \(1-4n\exp(-n/50176)\), uniformly over the Latin square.

The proof uses a switching bound for random perfect matchings, Tropp's matrix Azuma inequality for an allowed-column-pair graph, and a short augmenting-path argument. It also verifies the original conjecture for group tables of even order at least four (and their isotopes/transposes), and for order \(2m\) squares with an order \(m\) subsquare when \(m\) is even or \(m\ge5\) is odd.

**Not the full conjecture:** the general finite range of even orders from 10 through 999998 remains unresolved in this note. The original paper already covers orders 4, 6 and 8, with the stated five transposition-class exceptions at order 6.

## Verification

Read [PROOF.md](PROOF.md) or [proof.tex](proof.tex). These are mathematical proofs; no finite enumeration is needed for the theorems.

    python3 verify/a_check.py

The deterministic regression checks structural examples, exact small-order compatibility counts and switching inequalities, and transposition-coupling bounds. Its output is in [verify/a_check.log](verify/a_check.log). The [SHA256SUMS](SHA256SUMS) file records the public files' hashes.

## Provenance

This AI-assisted research note was developed collaboratively and independently reviewed twice by AI reviewers. Its frozen sources and reproducibility files were independently checked. It has not undergone human peer review and is not an accepted journal article or an absolute priority claim. It does not claim a new matrix concentration theorem.
