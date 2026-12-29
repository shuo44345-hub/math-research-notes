# Xin–Zhong rational q-Catalan parity-unimodality: fixed-parameter results

**Status:** AI-assisted research note, not peer reviewed. This gives two partial results for the published conjecture, not a proof of the unrestricted conjecture.

## Results

For the gcd-corrected Gaussian polynomial of Xin and Zhong ([EJC 27(1), P1.3, 2020, Conjecture 1.4](https://doi.org/10.37236/8870)):

- For each fixed positive integer m, parity-unimodality holds for all sufficiently large n. Ordinary unimodality also holds eventually for fixed m ≥ 7 when gcd(m,n) ≥ 2, and for m = 6 with even gcd.
- Parity-unimodality holds for every positive integer n when m = 6 or m = 8. The newly addressed exact gcd ranges are 2,3 for m = 6 and 2,4 for m = 8. The prior coprime, divisible, and small-m cases are attributed in the proof.

The eventual theorem is proved without computation. The exact m = 6 and m = 8 results are computer-assisted: the coefficient expressions are polynomials on finitely many unbounded residue/chamber regions, and exact nonnegative Newton coefficients prove positivity throughout each region. They are not extrapolations from a finite scan. The eventual statement gives no uniform bound for both parameters growing and no explicit threshold N₀(m).

## Files and reproduction

- [PROOF.md](PROOF.md) and [proof.tex](proof.tex): equivalent complete arguments and citations.
- [verify/m6_check.py](verify/m6_check.py) and [recorded output](verify/m6_check.log): exact integer certificate (111,232 Newton coefficients).
- [verify/m8_check.cpp](verify/m8_check.cpp) and [recorded output](verify/m8_check.log): exact signed-128-bit certificate (133,352,100 Newton coefficients).
- MANIFEST.sha256: checksums of the distributed files, excluding the manifest itself.

From this directory, run:

```sh
python3 verify/m6_check.py
g++ -std=c++17 -O3 verify/m8_check.cpp -o m8_check
./m8_check
```

Compare standard output with the corresponding logs; leave assertions enabled. Python requires only its standard library. The C++ checker uses the GCC/Clang signed 128-bit integer extension; its arithmetic bound and coverage proof are in the manuscript.

**Disclosure.** This note was developed with OpenAI AI-assistant collaboration, including mathematical exploration, verification and drafting. Multiple AI-assisted checks are not a substitute for independent human refereeing. The note has not undergone journal peer review, and its scoped literature comparison does not certify worldwide priority.
