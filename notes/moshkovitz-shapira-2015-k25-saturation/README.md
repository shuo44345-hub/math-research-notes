# The balanced bipartite saturation number of K₂,₅

This research note proves the $s=2,t=5$ instance of Moshkovitz–Shapira, *Exact bounds for some hypergraph saturation problems*, Journal of Combinatorial Theory, Series B 111 (2015), Conjecture 1 ([arXiv:1209.3598v2](https://arxiv.org/abs/1209.3598v2)), also stated as Conjecture 1.1 by Chakraborti–Chen–Hasabnis ([arXiv:2009.07651v2](https://arxiv.org/abs/2009.07651v2)).

For all sufficiently large $n$, $\operatorname{sat}(K_{n,n},K_{2,5})=5n-6$, with unordered, $K_{2,5}$-free saturation. The lower bound uses the published CCH nice-core lemma and new exact-slack arguments covering all remaining configurations. The threshold is $n\ge\max\{253,N_{\rm core}\}$; the old structural lemma's threshold is not numerically extracted. The previously known upper construction is credited to MS and GKS.

This does not settle the general conjecture, $t\ge6$, or the variant permitting forbidden copies before saturation.

- [Proof (Markdown)](proof.md)
- [Proof (LaTeX)](proof.tex)
- [Regression program](check.py) and [actual log](check.log)
- [SHA-256 manifest](SHA256SUMS.txt)

Two independent internal AI mathematical reviews of the identical frozen sources passed. The regression program reproduced the log byte for byte. The two manuscript formats contain the same 653 mathematical expressions and six hyperlinks in order. The finite checks are not inputs to the proof. TeX source is supplied; no successfully compiled PDF, Lean verification, human peer review, or absolute priority is claimed.
