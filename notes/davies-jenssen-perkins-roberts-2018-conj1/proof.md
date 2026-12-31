# Uniform high-colour and high-temperature bounds on antiferromagnetic Potts internal energy

## Abstract

Davies, Jenssen, Perkins and Roberts (2018) conjectured that among finite regular graphs the antiferromagnetic Potts internal energy per vertex is minimized by the complete bipartite graph and maximized by the complete graph of the same degree. We prove both comparisons for every degree $d\ge2$ and every integer number of colours $q\ge16(12d)^4$, at every positive inverse temperature, and for every $q\ge2$ in an explicit high-temperature interval independent of graph order and $q$. Both results have the expected equality characterizations and quantitative gaps. The proof uses the classical Fortuin--Kasteleyn expansion and Sokal's existing complex zero bound. The unrestricted conjecture is not settled.

## 1. Statement

Graphs are finite, simple, undirected and nonempty. For a graph $G$, let $n=|V(G)|$, $m=|E(G)|$ and $M_G(\sigma)$ be the number of monochromatic edges of a colouring $\sigma:V(G)\to[q]$. With [DJPR]'s conventions,
$$
 Z_G(q,\beta)=\sum_\sigma e^{-\beta M_G(\sigma)},\qquad
 U_G(q,\beta)=-\frac1n\frac{\partial}{\partial\beta}\log Z_G(q,\beta).
$$
Thus $U_G=n^{-1}\mathbb E_\beta[M_G]$. Let $B=K_{d,d}$, $L=K_{d+1}$; let $\rho_H(G)$ be the fraction of vertices whose connected component is not isomorphic to $H$.

**Theorem 1.** For every integer $d\ge2$, every nonempty $d$-regular graph $G$, every integer $q\ge Q(d):=16(12d)^4$, and every finite real $\beta>0$, put $x=1-e^{-\beta}$ and $w=1/q$. Then
$$
 U_G-U_B\ge \tfrac12\rho_B(G)(1-x)x^3w^3,\qquad
 U_L-U_G\ge \tfrac12\rho_L(G)(1-x)x^2w^2.
$$
In particular $U_B\le U_G\le U_L$, with equality in the respective comparison if and only if every component of $G$ is isomorphic to $B$, respectively $L$.

**Theorem 2.** For the same graphs and every integer $q\ge2$, set $r=(8d^2 2^d)^{-1}$. If $0<x=1-e^{-\beta}\le (1-w)w^3r^5/48$, then
$$
 U_G-U_B\ge\tfrac12\rho_B(G)(1-x)(1-w)w^3x^3,\qquad
 U_L-U_G\ge\tfrac12\rho_L(G)(1-x)(1-w)w^2x^2.
$$
The same equality characterizations hold. In particular, by combining the two theorems both comparisons hold, with these equality characterizations, for all $q\ge2$ whenever
$$
 0<x\le r^5/(96Q(d)^3).
$$

[DJPR], Conjecture 1, is the unrestricted statement for all $d$-regular graphs, integer $q\ge2$, and real $\beta>0$; the accompanying free-energy comparisons follow by integration. The $d\le3$ cases are known; Davies [D], Theorem 1, proves the $d=4,q\ge5$ case for every positive inverse temperature. Our main new range concerns $d\ge5$; the high-temperature theorem also covers the previously unresolved small-colour region. The thresholds are not claimed optimal. For $d=1$ every graph is a union of $K_2$'s and both comparisons coincide. Strictness is asserted only for finite $\beta>0$, not at zero or the zero-temperature limit.

## 2. First coefficients

The Fortuin--Kasteleyn expansion, obtained by expanding the product of $1-x\mathbf 1_{\sigma_u=\sigma_v}$ over edges and summing colourings, is
$$
 P_G(w,x)=q^{-n}Z_G(q,\beta)=\sum_{A\subseteq E(G)}(-x)^{|A|}w^{r(A)},\qquad r(A)=n-k(A),
$$
where $k(A)$ counts connected components of $(V(G),A)$, including isolated vertices. We regard the right side as a polynomial in $w,x$.

Let $T,C,D,K$ count triangles, unoriented four-cycles (not necessarily induced), five-edge subsets forming $K_4$ minus an edge, and $K_4$ copies, respectively. $D$ counts edge sets, not induced diamonds. Each $K_4$ contributes six distinct five-edge subsets; distinct four-vertex supports do not overlap as edge sets. Hence $D\ge6K$.

Write $p_j=[w^j]P_G$. Then
$$
 p_1=-mx,\qquad p_2=\binom m2 x^2-Tx^3.
$$
A three-edge subset has rank three unless it is a triangle. A four-edge subset has rank three precisely if it contains a four-cycle or a triangle with one further edge; it cannot contain two different triangles. Rank-three five- or six-edge subsets must be connected on four vertices, hence diamonds or four-cliques. No rank-three subset has more than six edges: its nontrivial components have sizes $s_i$ with $\sum_i(s_i-1)=3$ and at most $\sum_i\binom{s_i}{2}\le6$ edges. Therefore
$$
 p_3=-\left(\binom m3-T\right)x^3+
 (C+T(m-3))x^4-Dx^5+Kx^6.
$$
Write the formal logarithm at $w=0$ as $\log P_G=\sum_{j\ge1}a_{G,j}(x)w^j$. Using its first three coefficients $p_1,p_2-p_1^2/2,p_3-p_1p_2+p_1^3/3$, we obtain
$$
 \begin{aligned}
 a_{G,1}&=-mx,\\
 a_{G,2}&=-\tfrac m2 x^2-Tx^3,\\
 a_{G,3}&=(-\tfrac m3+T)x^3+(C-3T)x^4-Dx^5+Kx^6 .
 \end{aligned}
$$
All $a_{G,j}$ are polynomials in $x$, as finite expressions in coefficients of $P_G$.

## 3. Uniform complex derivative estimate

Sokal [S], Corollary 5.2 and Proposition 5.4 of the cited arXiv version, gives the following existing theorem. For a finite loopless graph of maximum degree at most $d\ge2$, with complex weights $v_e$ satisfying $|1+v_e|\le1$, all zeros in $Q$ of
$$
 {\cal Z}_G(Q,\{v_e\})=\sum_{A\subseteq E(G)}Q^{k(A)}\prod_{e\in A}v_e
$$
have modulus less than $C(d)\max_e|v_e|$, where $C(d)\le7.963907d<8d$. This is uniform in graph order.

Fix $0<x<1$ and complex $z$ with $|z-x|\le x/2$. Then $|1-z|\le1-x/2<1$, $|z|\le3x/2$. Apply Sokal's theorem with $v_e=-z$. The resulting polynomial in $Q$ is monic of degree $n$, with roots $\alpha_i$ (including multiplicities) satisfying $|\alpha_i|<12dx$. Consequently
$$
 P_G(w,z)=w^n{\cal Z}_G(1/w,\{-z\})=\prod_{i=1}^n(1-\alpha_i w).
$$
Zero roots give factors equal to one. The formal logarithm shows
$$
 a_{G,j}(z)=-\frac1j\sum_i\alpha_i^j,\qquad
 \frac{|a_{G,j}(z)|}{n}\le\frac{(12dx)^j}{j}.
$$
No analytic root selection is needed: $a_{G,j}$ itself is polynomial. Cauchy's derivative estimate on the circle of radius $x/2$ gives, with $R=12d$,
$$
 \frac{|a'_{G,j}(x)|}{n}\le\frac{2R^jx^{j-1}}{j}.
$$
For $Rw<1$, the logarithmic series converges locally uniformly in $z$ on the disc just used, which justifies differentiating termwise. On the real segment from $w=0$ to the specified positive $w$, the branch is the ordinary real logarithm since $P_G(0,x)=1$ and there are no zeros on that segment. For two nonempty graphs of maximum degree at most $d$, the difference of their normalized derivative tails starting at $w^h$ has absolute value bounded by
$$
 \frac{4R^hw^hx^{h-1}}{1-Rwx}\le8R^hw^hx^{h-1}
 \quad\text{if }Rw\le\tfrac12.
$$

## 4. Structural deficits

In a $d$-regular graph having no component $L$, every vertex has a missing edge among its neighbours; otherwise its closed neighbourhood is a $K_{d+1}$, with all degrees saturated inside it. Counting triangles at vertices gives
$$
 T(L)/|V(L)|-T(G)/n\ge1/3.
$$
At any vertex $v$, the number of four-cycles through it is
$$
 c(v)=\sum_{\{u_1,u_2\}\subseteq N(v)}(|N(u_1)\cap N(u_2)|-1)
 \le\binom d2(d-1).
$$
This formula holds even in the presence of triangles; the subtracted common neighbour is $v$. Equality forces all neighbours of $v$ to have the same neighbourhood $S$ of size $d$. It is disjoint from $N(v)$: a neighbour $u$ is not in its own neighbourhood $S$. The $d^2$ edges between the two sets are present and saturate every degree, so they form a $K_{d,d}$ component. Conversely the bound is attained at every vertex of $B$. In a graph with no $B$ component, the deficit of this integer count is at least one at every vertex, giving
$$
 C(B)/|V(B)|-C(G)/n\ge1/4.
$$

## 5. Proof of Theorem 1

Set $f_G(w,x)=n^{-1}\log P_G(w,x)$. Since $dx/d\beta=1-x$,
$$
 U_G=-(1-x)\partial_x f_G.
$$
The graphs compared have common edge density $m/n=d/2$. For $q\ge16R^4$ we have $Rw\le1/2$, $8R^4w\le1/2$, $8R^3w\le1/(2R)\le1/2$.

For the upper bound first suppose $G$ has no component $L$. The common edge-density terms cancel. By Section 2 the second-order term of $\partial_x f_G-\partial_x f_L$ is
$$
 3\big(T(L)/|V(L)|-T(G)/n\big)x^2w^2\ge x^2w^2 .
$$
The $h=3$ tail from Section 3 is at most $8R^3w^3x^2\le x^2w^2/2$. Thus $U_L-U_G\ge(1-x)x^2w^2/2$.

For the lower bound first suppose $G$ has no component $B$. Put $t=T(G)/n$, $c=C(G)/n$, $\delta=D(G)/n$, $\kappa=K(G)/n$, $c_B=C(B)/|V(B)|$. The bipartite graph $B$ has no triangles, diamonds or four-cliques. The common edge-density terms cancel. Section 2 gives the combined second- and third-order terms of $\partial_x f_B-\partial_x f_G$:
$$
 3t x^2 w^2(1-w)+w^3[4(c_B-c)x^3+12t x^3+5\delta x^4-6\kappa x^5].
$$
Here every term is nonnegative after grouping the last two, since $\delta\ge6\kappa$ and $0<x<1$. In particular the four-cycle contribution is at least $x^3w^3$ by Section 4. The $h=4$ tail is at most $8R^4w^4x^3\le x^3w^3/2$. Thus $U_G-U_B\ge(1-x)x^3w^3/2$.

The partition function is multiplicative over components, so the normalized energies average with vertex-count weights. Restoring the removed extremal components, whose gaps are zero, multiplies each lower bound by the corresponding $\rho_H(G)$. Because $0<x<1$ and $w>0$, each gap is strict unless all components have the corresponding extremal type. This proves Theorem 1.

## 6. Proof of Theorem 2

Now fix $w=1/q\le1/2$ and expand in $x$. The first four coefficients of $P_G$ in $x$ are
$$
 -mw,\ \binom m2w^2,\ -\binom m3w^3+T(w^3-w^2),\
 \binom m4w^4+(C+T(m-3))(w^3-w^4).
$$
Indeed every one- or two-edge subset is a forest; a three-edge nonforest is a triangle; and four-edge nonforests are exactly the four-cycles and triangle-plus-edge subsets counted in Section 2. Each of these nonforests has rank one less than its edge count. The logarithmic coefficients of degrees one and two are $-mw$ and $-mw^2/2$, while
$$
 [x^3]\log P_G=-\tfrac m3 w^3-T(1-w)w^2,\qquad
 [x^4]\log P_G=-\tfrac m4 w^4+(C-3T)(1-w)w^3.
$$
For instance the quartic correction is $(C+T(m-3))(w^3-w^4)-(-mw)T(w^3-w^2)=(C-3T)(1-w)w^3$.

We bound the remainder by a direct deletion argument. Let $r=(8d^22^d)^{-1}$. For a vertex set $S$ of size $s\ge2$, define
$$
 W(S)=w^{s-1}\sum_{\substack{F\subseteq E(G[S])\\(S,F)\ {\rm connected}}}(-x)^{|F|}.
$$
The expansion for $P_G$ groups nontrivial components of $A$ into vertex-disjoint polymers, with weights $W(S)$. For complex $|x|\le r<1$, every connected $F$ has at least $s-1$ edges, and $|E(G[S])|\le ds/2\le d(s-1)$. Since $w\le1$, this gives $|W(S)|\le(2^d|x|)^{s-1}$. At any given vertex there are at most $d^{2(s-1)}$ connected vertex sets of size $s$ containing it: choose a rooted spanning tree by a fixed rule and record its depth-first walk of length $2(s-1)$; the visited vertex set recovers $S$, and each step has at most $d$ choices.

For the induced graph on $U$ and a vertex $v\in U$, the polymer partition function satisfies
$$
 P_U=P_{U\setminus\{v\}}+
 \sum_{\substack{S\subseteq U,\ v\in S\\ |S|\ge2}}W(S)P_{U\setminus S}.
$$
By induction on $|U|$, all denominators are nonzero and
$$
 |P_U/P_{U\setminus\{v\}}-1|\le \sum_{k\ge1}(2d^22^dr)^k=1/3.
$$
Indeed the ratios from deleting the other $s-1$ vertices of $S$ have inverse moduli at most $2$ by the earlier steps; the connected-set bound and weights then give the geometric sum. The base is the empty graph. Deleting all vertices in an arbitrary order and summing the principal logarithms of those ratios defines an analytic logarithm equal to zero at $x=0$, with modulus at most $n\log2\le n$ on $|x|\le r$, since $|\log(1+u)|\le\log2$ for $|u|\le1/2$ by the power series bound. In particular $|[x^j]f_G|\le r^{-j}$ by Cauchy's formula. The same branch equals the real logarithm on the positive real interval.

Whenever $x\le r/2$, the difference of normalized derivative tails starting at degree $h$ of the logarithms is at most
$$
 2r^{-h}x^{h-1}\sum_{k\ge0}(h+k)(x/r)^k\le(4h+4)r^{-h}x^{h-1}.
$$
The sum is bounded by $2h+2$ by the geometric series.

Now $0<x\le(1-w)w^3r^5/48$ implies $x\le r/2$. First remove $L$ components. The leading cubic term in the logarithms gives a derivative gap of at least $(1-w)w^2x^2$ by the triangle deficit. The tail starting at $h=4$ is $\le20r^{-4}x^3\le(1-w)w^2x^2/2$: indeed $20r^{-4}x\le(20/48)(1-w)w^3r\le(1-w)w^2/2$. For the lower bound remove $B$ components, use the densities of Section 5, and combine the cubic and quartic terms in $\partial_x f_B-\partial_x f_G$ to obtain
$$
 3t(1-w)w^2x^2+4(c_B-c+3t)(1-w)w^3x^3\ge(1-w)w^3x^3.
$$
The $h=5$ tail is at most $24r^{-5}x^4\le(1-w)w^3x^3/2$. Multiply the gaps by $1-x$ to obtain the energy gaps, and restore the removed components exactly as in Section 5. This proves the two estimates and equality characterizations.

Finally, for $2\le q<Q(d)$, $(1-w)w^3\ge1/(2Q(d)^3)$, giving the claimed common interval; for $q\ge Q(d)$ apply Theorem 1.

## 7. Prior results and verification

The contributions are the simultaneous all-temperature large-$q$ internal-energy inequalities for arbitrary degree, an explicit sufficient $O(d^4)$ threshold, and the two comparisons for every $q\ge2$ in a uniform high-temperature interval. The Fortuin--Kasteleyn expansion is classical, Sokal's root bound is an existing result, and the elementary polymer deletion argument is a standard method. The short-cycle deficits and their combination with analytic remainder bounds are the substance of this note.

The full proper-colouring counting statement of Galvin and Tetali was proved by Sah, Sawhney, Stoner and Zhao [SSSZ], who also prove partition-function upper bounds for triangle-free graphs. Their Conjecture 1.16 concerns a broader partition-function upper bound. Lee and Seo [LS] prove the complementary partition-function lower bound for antiferromagnetic models. Neither pointwise free-energy comparison implies the derivative inequality by differentiation. The remaining temperature/colour parameter range of the original conjecture is open here. The accompanying finite computational regression checks coefficient identities, structural deficits, threshold arithmetic and representative energy comparisons, not the theorem itself. No assertion of external peer review, Lean verification or absolute priority is made.

## References

- [DJPR] Ewan Davies, Matthew Jenssen, Will Perkins, Barnaby Roberts, *Extremes of the internal energy of the Potts model on cubic graphs*, Random Structures & Algorithms 53(1) (2018), 59–75. [DOI 10.1002/rsa.20767](https://doi.org/10.1002/rsa.20767); [arXiv:1610.08496](https://arxiv.org/abs/1610.08496), Conjecture 1.
- [D] Ewan Davies, *Counting proper colourings in 4-regular graphs via the Potts model*, Electronic Journal of Combinatorics 25(4) (2018), P4.7. [arXiv:1801.07547](https://arxiv.org/abs/1801.07547), Theorem 1.
- [S] Alan D. Sokal, *Bounds on the complex zeros of (di)chromatic polynomials and Potts-model partition functions*, Combinatorics, Probability and Computing 10(1) (2001), 41–77. [DOI 10.1017/S0963548300004612](https://doi.org/10.1017/S0963548300004612); [arXiv:cond-mat/9904146v3](https://arxiv.org/pdf/cond-mat/9904146v3), Corollary 5.2 and Proposition 5.4 (preprint pp. 25–26).
- [SSSZ] Ashwin Sah, Mehtaab Sawhney, David Stoner, Yufei Zhao, *A reverse Sidorenko inequality*, Inventiones Mathematicae 221 (2020), 665–711. [DOI 10.1007/s00222-020-00956-9](https://doi.org/10.1007/s00222-020-00956-9); [arXiv:1809.09462](https://arxiv.org/abs/1809.09462).
- [LS] Joonkyung Lee, Jaehyeon Seo, *Antiferromagnetic models are clique-minimizing* (2026 preprint). [arXiv:2608.17920](https://arxiv.org/abs/2608.17920).
