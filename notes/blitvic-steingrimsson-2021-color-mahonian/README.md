---
title: "The Mahonian color-encoding conjecture for k-arrangements fails in every size at least three"
date: "2027-01-02"
---

# Abstract

Blitvić and Steingrímsson conjectured that the inversion number and major index are equidistributed on their color encoding of $k$-arrangements (the first assertion of Conjecture 5 in [1]). With their color order and terminal sentinel, the assertion is false for every $n\geq3$ and every positive integer $k$: the inversion enumerator has no term of degree one, while the major-index enumerator has exactly one. We give exact expressions for both enumerators in every size, as a common Gaussian-binomial convolution of the respective ordinary derangement enumerators with the color-word enumerator. It follows in particular that the size-three difference is $q^2-q$, independently of $k$. Equality holds precisely in sizes $0,1,2$. Only the first assertion of Conjecture 5 is considered.

# 1. The question and conventions

In their paper *Permutations, Moments, Measures*, Blitvić and Steingrímsson [1, §3.6, Conjecture 5, arXiv v4 p. 20] ask whether inversion number and major index have the same distribution on color-encoded $k$-arrangements. We retain the comparison of colored letters and the sentinel from their Definitions 4 and 5 (v4 p. 14).

For nonnegative integers $n,k$, write $[n]=\{1,\ldots,n\}$. A $k$-arrangement of $[n]$ is a pair $(\pi,\phi)$, with $\pi\in S_n$ and $\phi:\operatorname{Fix}(\pi)\to[k]$ arbitrary. In particular, $k=0$ allows only derangements, and for $n=0$ the empty arrangement is permitted. Let $\mathcal A_n^k$ denote the set of these pairs. Define $c_i=\phi(i)$ if $\pi(i)=i$ and $c_i=0$ otherwise. The color-encoded word has distinct letters
\[
 w_i=(c_i,\pi(i)),\qquad
 1\leq i\leq n,
 \qquad w_{n+1}=(0,n+1).
\]
We use increasing lexicographic order on these pairs: color first, numerical value second. The last pair is only a comparison sentinel, not another position of the underlying permutation. We count
\[
 I(w)=\#\{(i,j):1\leq i<j\leq n+1,\ w_i>w_j\},
 \qquad
 M(w)=\sum_{\substack{1\leq i\leq n\\w_i>w_{i+1}}}i .
\]
In particular, every positively colored letter contributes an inversion with the sentinel. A positively colored final letter contributes the descent at index $n$.

The source calls the color encoding a $k$-colored permutation; by the explicit map into $[k]$ at the fixed points and color $0$ at other points it actually uses the alphabet of $k+1$ colors. We follow the explicit map, not the count in that phrase. The major index in the first assertion is the weighted sum of the descents from Definition 5, as explained for the major index on v4 p. 16. The comparison is not that of the permutation or derangement word forms in Definition 7. Define the two polynomials
\[
 \mathcal I_{n,k}(q)=\sum_{a\in\mathcal A_n^k}q^{I(w(a))},
 \qquad
 \mathcal M_{n,k}(q)=\sum_{a\in\mathcal A_n^k}q^{M(w(a))}.
\]
The first assertion of Conjecture 5 is their equality for all parameters.

**Theorem 1.** For all integers $n\geq3,\ k\geq0$,
\[
 [q]\mathcal I_{n,k}(q)=0,\qquad
 [q]\mathcal M_{n,k}(q)=1.
\]
Thus $\mathcal I_{n,k}=\mathcal M_{n,k}$ holds if and only if $n\leq2$ (for any $k\geq0$). In particular the first assertion of Conjecture 5 fails throughout the range $n\geq3,\ k\geq1$.

The proof of this uniform obstruction does not need a generating-function theorem.

# 2. A direct degree-one obstruction

Suppose $n\geq3$. If the underlying permutation has at least two fixed points, there are at least two inversions with the sentinel. If it has exactly one fixed point, delete that fixed point and reduce the other entries in their numerical order to a permutation on $n-1$ letters. The result is a derangement: the deleted position and value were the same, so order-preserving relabeling turns no nonfixed entry into a fixed point. A derangement of size at least two is not increasing, and hence has a numerical inversion. Such an inversion also occurs between zero-colored letters in the full encoded word. Along with the sentinel inversion, this gives at least two.

If the underlying permutation has no fixed points, all colors are zero. A permutation with exactly one ordinary inversion is the identity with two consecutive positions interchanged: swapping the adjacent descent reduces the inversion count by one and therefore produces the identity. Such a permutation has $n-2$ fixed points, a contradiction. These three cases exclude $I=1$.

For $M=1$, the only possible descent is at position $1$, and it must occur. Consequently the suffix from position $2$ through the sentinel is increasing in color order. Its letters before the sentinel must all have color zero. If position $1$ were positively colored, it would be a fixed point, and the suffix would have the numerical values $2,3,\ldots,n$ in increasing order, also making them fixed points. That contradicts their zero colors. Thus the whole word has color zero, and there are no fixed points. Write $j=\pi(1)$. If $j<n$, the increasing suffix ends in $n$, a fixed point. Hence $j=n$ and the only possibility is
\[
 \pi=(n,1,2,\ldots,n-1).
\]
This permutation is indeed a derangement and has only the first descent. It has a unique coloring (the empty map), so exactly one arrangement has $M=1$. This proves the two coefficient assertions of Theorem 1.

# 3. Two exact enumerator identities

The obstruction above reflects a general decomposition of both polynomials. For $m\geq0$ let $D_m$ be the ordinary derangements of $[m]$, with $D_0$ consisting of the empty permutation and $D_1=\varnothing$. Define
\[
 U_m(q)=\sum_{d\in D_m}q^{\operatorname{inv}(d)},\qquad
 V_m(q)=\sum_{d\in D_m}q^{\operatorname{maj}(d)},
\]
where ordinary inversion number and major index use no terminal descent. For a word $\gamma$ on $[k]$, use strict inversions and strict descents. Define
\[
 H_{r,k}(q)
   =\sum_{\gamma\in[k]^r}q^{\operatorname{inv}(\gamma)}
   =\sum_{\gamma\in[k]^r}q^{\operatorname{maj}(\gamma)}.
\]
The second equality is MacMahon's classical equidistribution on each multiset of letters; its common value for prescribed letter counts is the corresponding $q$-multinomial coefficient (see [4, §26.16]). In particular $H_{0,k}=1$, also for $k=0$, and $H_{r,0}=0$ if $r>0$.

Write $(q;q)_j=\prod_{i=1}^j(1-q^i)$ with empty product $1$, and let
\[
 G_{n,r}(q)=\frac{(q;q)_n}{(q;q)_r(q;q)_{n-r}}
\]
be the Gaussian binomial coefficient.

**Theorem 2.** For every $0\leq r\leq n$ and $k\geq0$, the contributions of arrangements with exactly $r$ fixed points to the two enumerators are respectively
\[
 q^r G_{n,r}(q) H_{r,k}(q) U_{n-r}(q),
 \qquad
 q^r G_{n,r}(q) H_{r,k}(q) V_{n-r}(q).
\]
In particular,
\[
 \mathcal I_{n,k}(q)
   =\sum_{r=0}^n q^rG_{n,r}(q) H_{r,k}(q) U_{n-r}(q),
\]
\[
 \mathcal M_{n,k}(q)
   =\sum_{r=0}^n q^rG_{n,r}(q) H_{r,k}(q) V_{n-r}(q).
\]

**Proof.** Set $m=n-r$. Fix a compressed derangement $d\in D_m$ and a color word $\gamma\in[k]^r$ listing the colors in order of increasing fixed-point position. Choosing the $r$ fixed-point positions uniquely reconstructs the arrangement: on their complement $C$ use the permutation $h\circ d\circ h^{-1}$ where $h:[m]\to C$ is the increasing bijection; the chosen positions are all fixed with the specified colors. Conversely, any arrangement with $r$ fixed points gives precisely this data.

At the level of pairwise comparisons, choosing fixed-point positions is the same as choosing a shuffle of two ordered sequences of distinct letters. The low sequence is $d$, using letters $1,\ldots,m$. The high sequence $b$ is the stable standardization of $\gamma$, using letters $m+2,\ldots,n+1$: different colors are ordered by color, and occurrences of the same color are ordered by their occurrence positions. This latter order agrees with the numerical values of the fixed points. Between the two alphabets lies a distinct sentinel $S=m+1$, which we append at the very end. Thus the relative order of all letters in the reconstructed shuffle, including $S$, agrees with that of its colored word. Stable standardization preserves the strict inversion count and strict descent set of $\gamma$, because equal colors increase after standardization.

The contribution to the inversion number of a shuffle followed by $S$ is
\[
 \operatorname{inv}(d)+\operatorname{inv}(\gamma)+r+X,
\]
where $X$ is the number of high letters preceding low letters. Indeed all high letters exceed $S$, while no low letter does. The binary shuffle distribution of $X$ is the Gaussian binomial: the sum over the shuffles of $q^X$ is $G_{n,r}(q)$. For example, splitting by the last letter, high or low, gives the recursion $G_{n,r}(q)=G_{n-1,r-1}(q)+q^rG_{n-1,r}(q)$, with the usual endpoints. Therefore the inversion contribution for this fixed $(d,\gamma)$ is the following expression (1):
\[
 q^{\operatorname{inv}(d)+\operatorname{inv}(\gamma)+r}G_{n,r}(q).
\]

For the major-index contribution, we use the classical decreasing-label argument of $P$-partitions, as in the ordinary shuffle theorem of Garsia and Gessel [3, Theorem 3.1], with a terminal sentinel constraint. We give the argument because the effect of the sentinel matters here.

For each shuffled word $v_1\cdots v_nS$, assign nonnegative integer labels $t_1,\ldots,t_n,t_{n+1}=0$, weakly decreasing, and strictly decreasing at every descent of the augmented word. The generating series with weight $q^{t_1+\cdots+t_n}$ is
\[
 \frac{q^{M(vS)}}{(q;q)_n}.
\]
Indeed the gaps $t_i-t_{i+1}$ are independently arbitrary nonnegative integers, except that at descent indices they must be at least $1$; their contributions to the sum of the labels are $i(t_i-t_{i+1})$.

All high letters must receive positive labels. If a high letter had label zero, the labels from it through $S$ would all be zero, requiring those distinct letters to be increasing, contrary to the high letter exceeding $S$. On restriction to the two chains, the low labels are weakly decreasing nonnegative integers, strict at descents of $d$; the high labels are weakly decreasing positive integers, strict at descents of $b$. To see the strictness after restriction, equality of two labels in the augmented word requires every intervening label to agree, and hence the letters throughout that segment to be increasing.

Conversely such label sequences on the two chains determine a unique augmented shuffle with the required labels: include $S$ with label zero, order all letters by decreasing label, breaking ties by increasing letter. This respects both chain orders (strictness at descents), and $S$ is the last letter because all high labels are positive and all low letters are smaller than $S$. The resulting word has strict decrease of labels at all its descents. Thus restriction and sorting are mutual inverses, preserving the sum of the labels.

Consequently the sum over shuffles of the preceding series factors as
\[
 \frac{q^{\operatorname{maj}(d)}}{(q;q)_m}
 \frac{q^{r+\operatorname{maj}(\gamma)}}{(q;q)_r}.
\]
The factor $q^r$ comes from subtracting one from each of the positive high labels. Multiplication by $(q;q)_n$ now gives the major-index contribution (2):
\[
 q^{\operatorname{maj}(d)+\operatorname{maj}(\gamma)+r}G_{n,r}(q).
\]
Summing (1) and (2) separately over $d$ and $\gamma$, and applying the old word equidistribution in the definition of $H_{r,k}$, proves Theorem 2. $\square$

# 4. Small sizes and the explicit size-three discrepancy

The identity $U_m=V_m$ holds for $m=0,1,2$, since $D_0$ contains just the empty permutation, $D_1$ is empty and $D_2=\{21\}$. By Theorem 2, the common polynomials for sizes zero, one and two are
\[
 1,\qquad kq,\qquad
 q+q^2\left(\binom{k+1}{2}+\binom{k}{2}q\right),
\]
respectively. Combined with the degree-one argument this completes the classification in Theorem 1.

In size three the two derangements are $231$ and $312$, both with two inversions but with major indices $2$ and $1$, respectively. Therefore $U_3-V_3=q^2-q$. The $r=0$ contribution in Theorem 2 has multiplier $1$, and all the other contributions have $m=n-r\leq2$ and cancel in the difference. We obtain the exact identity
\[
 \mathcal I_{3,k}(q)-\mathcal M_{3,k}(q)=q^2-q
 \qquad(k\geq0).
\]
For example, at $k=1$ (ordinary permutations as base permutations, with every fixed point given color $1$) the polynomials are $3q^2+2q^3+q^4$ and $q+2q^2+2q^3+q^4$. Thus even the one-positive-color instance of Conjecture 5 is false with its specified color encoding.

# 5. Relation to the existing literature and verification

The source's Proposition 5 (v4 p. 19) is the old positive inversion/major-index equidistribution for arrangements in their *permutation form*. This is a different word order and representation. It is not contradicted here. Fu, Han and Lin [2] proved the source's preceding Conjectures 1–4, including strengthened descent-distribution equivalences for the permutation and derangement word forms (Theorems 1.1 and 1.2), and enumerative pattern results (§4). Their work is explicitly credited in the footnote on v4 p. 19. It is not the color-encoding assertion in Conjecture 5. Likewise the classical statistics for unrestricted indexed permutations [5] concern the larger wreath-product setting, rather than restricting positive colors to the fixed points and requiring every fixed point to be positively colored.

We use the classical Gaussian shuffle and MacMahon word formulas, and the classical $P$-partition approach [3, 4], without claiming new general shuffle theory. The enumerator factorization here is the application to this specific fixed-point-only encoding with its terminal sentinel; the direct degree-one argument gives the uniform failure of the first assertion.

A targeted check of the original source, its related literature and public research titles through the date of this note did not locate a prior statement of the exact color-encoding refutation or these two specific enumerator identities. This does not establish absolute priority. No assertion is made about the separate descent-distribution clause of Conjecture 5, or Problem 1.

The companion standard-library Python verifier enumerates the original pairs $(\pi,\phi)$ directly, computes their lexicographic colored statistics with the sentinel, and compares each fixed-point-number stratum with both derived polynomials for $0\leq n\leq7$ and $0\leq k\leq4$. It also checks (1) and (2) separately for all fixed compressed derangements and two-color words for $n\leq6$, and compares the coefficients and cardinalities. These exact finite computations are illustrations; the general proof above does not rely on them. This is an AI-assisted research note with internal mathematical review, not an externally refereed publication.

# References

[1] N. Blitvić and E. Steingrímsson, *Permutations, Moments, Measures*, Transactions of the American Mathematical Society **374** (8), 5473–5508 (2021). [DOI](https://doi.org/10.1090/tran/8330), [arXiv:2001.00280v4](https://arxiv.org/abs/2001.00280v4), §3.5 Definitions 4–5, §3.6 Definitions 6–8, Proposition 5 and Conjecture 5. The publication page range is confirmed by the [author's institutional record](https://research.lancaster-university.uk/en/publications/permutations-moments-measures/).

[2] S. Fu, G.-N. Han and Z. Lin, *k-Arrangements, Statistics, and Patterns*, SIAM Journal on Discrete Mathematics **34** (3), 1830–1853 (2020). [DOI](https://doi.org/10.1137/20M1340538), [arXiv:2005.06354](https://arxiv.org/abs/2005.06354), Theorems 1.1–1.2 and §4.

[3] A. M. Garsia and I. Gessel, *Permutation Statistics and Partitions*, Advances in Mathematics **31** (3), 288–305 (1979). [DOI](https://doi.org/10.1016/0001-8708(79)90046-X), [author-hosted scan](https://people.brandeis.edu/~gessel/homepage/papers/perm-stats.pdf), §3, Theorem 3.1.

[4] NIST Digital Library of Mathematical Functions, [§26.16, Multiset Permutations](https://dlmf.nist.gov/26.16), formulas 26.16.2–3 (classical MacMahon multiset equidistribution).

[5] E. Steingrímsson, *Permutation Statistics of Indexed Permutations*, European Journal of Combinatorics **15** (2), 187–205 (1994). [DOI](https://doi.org/10.1006/EUJC.1994.1021).
