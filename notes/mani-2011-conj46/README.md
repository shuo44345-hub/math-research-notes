# Incident-edge rank domination in two classes of graphs

Research note responding to Arun P. Mani, *An extension of matroid rank submodularity and the Z-Rayleigh property*, Electronic Journal of Combinatorics 18(1), 2011, Conjecture 46 ([original article](https://doi.org/10.37236/600)).

The note establishes the conjecture for two distinct classes: (1) deleting the common endpoint of the marked edges leaves a cactus forest, and (2) cyclomatic number at most six. The first proof is purely mathematical; the second combines a finite-core reduction with exhaustive exact computation. The general conjecture is not claimed to be solved. These are rank-tail / rank-bijection results, not a new claim about the already established ordinary negative-correlation inequality for incident edges.

- `PROOF.md` and `proof.tex`: full proof, references, precise scope.
- `verify/a_core_check.cpp`: fixed-cardinality edge-set enumeration and component flood fills.
- `verify/b_core_check.cpp`: independent adjacency-row enumeration and connectivity-partition rank dynamic programming.
- `verify/blind_wheel.js`: finite independent transfer-matrix regression (not relied on for the mathematical proof).
- The matching `.log` files are actual runs.

## Reproduce

Run the following with a C++17 compiler and Node.js; no external dependencies are used. Do not disable assertions.

```
cd verify
c++ -O3 -std=c++17 a_core_check.cpp -o a_core_check
./a_core_check > a.replay
cmp a.replay a_core_check.log
c++ -O3 -std=c++17 b_core_check.cpp -o b_core_check
./b_core_check > b.replay
cmp b.replay b_core_check.log
node blind_wheel.js > wheel.replay
cmp wheel.replay blind_wheel.log
```

Both independently implemented exact core verifications check 8,203 normalized cores and 25,857,728 colorings. The wheel regression checks 1,050 cases. The proof explains why the finite cores suffice for arbitrarily large original graphs within the stated cyclomatic bound.

## Status and provenance

This is an AI-assisted research note developed through collaborative ChatGPT mathematical reasoning, verification code, and two independent internal AI source reviews. The human account owner directed and authorized the project and publication of this note. The manuscript is not peer-reviewed, formally verified, or represented as a public journal submission; independent human scrutiny and corrections are welcome. Literature checks distinguish results already appearing in the cited sources. No absolute priority claim is made.
