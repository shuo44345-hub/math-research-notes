# Csikvári–Lin tree homomorphism conjecture: two source-diameter ranges

**Status:** AI-assisted research note, not peer reviewed. The unrestricted conjecture is not resolved.

## Results

[Csikvári and Lin, EJC 21(4), P4.9 (2014), Conjecture 1.7](https://doi.org/10.37236/4096) asks whether the path minimizes the number of homomorphisms from every source tree T among all trees of a fixed order n ≥ 5. Their Theorem 1.6 reduces the unresolved case to even n ≥ 6 and the exceptional tree Dₙ = Y_{1,1,n−3}. This note proves the desired inequality for that target in the following two ranges:

- All source trees of diameter at most n−1. The new boundary is diameter exactly n−1, with arbitrary branching and no source-order restriction.
- Any source tree with at least three vertices, ℓ leaves and radius R satisfying R ≤ (n−1)²/[8 log(8ℓ)], where log is natural. At fixed leaf count this reaches radius of order n², including non-starlike sources.

The original reduction, old source classes, and standard probabilistic bounds are attributed in the proof. The new arguments are the central-edge half-tree moment inequalities for the critical diameter and the factor-three surplus charging bound for the probabilistic range. Both are mathematical proofs independent of the finite regression checks.

## Files and reproduction

- [PROOF.md](PROOF.md) and [proof.tex](proof.tex): equivalent complete arguments and citations.
- [verify/height_regression.py](verify/height_regression.py) and [recorded output](verify/height_regression.log): exact deterministic checks of the height identity, critical-diameter cases, half-tree moments and minimum-lifting charge bounds.
- [verify/independent_regression.py](verify/independent_regression.py) and [recorded output](verify/independent_regression.log): independently implemented finite regression checks of the height identity, charge groups and central-edge case contributions.
- MANIFEST.sha256: checksums of the distributed files, excluding the manifest itself.

From this directory, run:

```sh
python3 verify/height_regression.py
python3 verify/independent_regression.py
```

Both use the Python standard library and fixed random seeds. Compare standard output with the corresponding logs; leave assertions enabled. These are regression checks only, not an exhaustive tree census or a computational assumption of either theorem.

**Disclosure.** This note was developed with OpenAI AI-assistant collaboration, including mathematical exploration, verification and drafting. Multiple AI-assisted checks are not a substitute for independent human refereeing. The note has not undergone journal peer review, and its scoped literature comparison does not certify worldwide priority.
