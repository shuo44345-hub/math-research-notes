# Mathematical research notes

This repository collects AI-assisted mathematical research notes responding to explicitly stated questions in the mathematical literature. Each note records the original problem, precise proved scope, proof source, and reproducible verification where applicable. Results are internally independently checked but are not externally peer-reviewed or formalized unless a note explicitly says so. Publication here is not a journal submission or a claim of absolute priority. Corrections and independent checks are welcome.

## Research index

| Original question | Result | Verification |
|---|---|---|
| Arun P. Mani (2011), Conjecture 46, [EJC 18(1), P113](https://doi.org/10.37236/600) | [Incident-edge rank domination in two classes](notes/mani-2011-conj46/README.md): cactus after deleting the common vertex; cyclomatic number at most six. Not the full conjecture. | Mathematical proof for the cactus class; finite-core reduction and two independent exact programs checking 8,203 graphs and 25,857,728 colorings for the second class. |
| Xin and Zhong (2020), Conjecture 1.4, [EJC 27(1), P1.3](https://doi.org/10.37236/8870) | [Rational q-Catalan parity-unimodality: fixed-parameter results](notes/xin-zhong-2020-conj1.4/README.md): eventual parity-unimodality at each fixed m; eventual ordinary unimodality in the stated noncoprime ranges; exact m=6 and m=8 for all n. Not the full conjecture. | Mathematical asymptotic proof; complete infinite residue/chamber coverage with exact Newton-basis certificates for m=6 and m=8. |
| Csikvári and Lin (2014), Conjecture 1.7, [EJC 21(4), P4.9](https://doi.org/10.37236/4096) | [Two source-diameter ranges for tree homomorphisms](notes/csikvari-lin-2014-conj1.7/README.md): all source trees of diameter at most n−1 and the quantitative radius/leaf-count range. Not the full conjecture. | Mathematical proofs; two exact finite regression programs, not a computational dependency. |
| Gurvich, Krnc, Milanič and Vyalyi (2025), Conjecture 1.2, [EJC 32(2), P2.27](https://doi.org/10.37236/13023) | [A forbidden seven-vertex obstruction for adjacent-rooted paths](notes/gurvich-krnc-milanic-vyalyi-2025-conj1.2/README.md): the conjecture holds for all induced-F-free graphs, including induced-banner-free and induced-C4-free graphs. Not the full conjecture. | Self-contained mathematical proof extending the original avoiding-bag method; exact regression on the displayed examples, including 63,000 fork extensions of the Hoffman–Singleton graph. |

## Provenance and checks

The notes are developed with collaborative ChatGPT research and independent internal AI mathematical and source review. The account owner directs the research and authorizes publication. The repository distinguishes partial results, full resolutions, and previously known tools. Where computer assistance is used, sources and actual logs are included. No third-party publication files are included.
