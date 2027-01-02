---
title: "Eventual exact maximality of the signless Laplacian energy"
subtitle: "Pinheiro–Trevisan (2018), Conjecture 1, for every n at least 250000"
date: "2027-01-02"
---

# Abstract

Pinheiro and Trevisan conjectured that, among all simple graphs on $n\geq6$ vertices, the maximum signless Laplacian energy is attained by the complete split graph with clique size $\lfloor(n+1)/3\rfloor$. We prove this conjecture for **every $n\geq250000$**, including uniqueness up to isomorphism. A variational formula over symmetric positive contractions converts the extremal graph problem into a sum of positive edge scores. A quantitative single-coordinate rounding argument makes the diagonal of an extremal spectral projection close to binary; the edge scores then force the graph to be either a complete split graph or a clique with isolated vertices. A strict two-coordinate rotation rules out the latter. The resulting exact sufficiently-large-order theorem does not settle the original conjecture for all orders $6\leq n<250000$.

# 1. Problem, provenance and result

All graphs below are simple, finite, undirected and have a specified vertex set of size $n$. No connectedness assumption is imposed. Let $A_G$ be the adjacency matrix, $D_G$ the diagonal degree matrix, $Q_G=D_G+A_G$ the signless Laplacian matrix, $m=|E(G)|$, and $\mu_G=2m/n$. Its energy is

$$
\mathcal E_Q(G)=\sum_{i=1}^n |q_i(G)-\mu_G|,
$$

where $q_i(G)$ are the eigenvalues of $Q_G$ counted with multiplicity. This is the energy centered at the mean degree, not adjacency energy, not ordinary Laplacian energy, and not the sum of the largest signless Laplacian eigenvalues alone.

In Conjecture 1 of [1], the proposed maximizing graph is

$$
S_{h,b}=K_h\vee\overline{K_b},\qquad
h=\left\lfloor\frac{n+1}{3}\right\rfloor,\qquad
b=\left\lceil\frac{2n-1}{3}\right\rceil=n-h.
$$

The authors had previously studied the same problem at CNMAC 2016 [2]. Both the earlier proceedings paper [2, p. 2] and the final journal version [1] give the same rounding convention: the independent-set size uses the ceiling, and the clique size uses the floor. In particular, this is the all-simple-graphs conjecture, not a conjecture restricted to threshold graphs.

**Theorem 1 (explicit eventual exact maximality).** For every integer $n\geq250000$, every simple graph $G$ on $n$ vertices satisfies

$$
\mathcal E_Q(G)\leq
\frac{2hb(b-1)}{n}
+\sqrt{(n-2)^2+4hb}-n+2,
\qquad h=\left\lfloor\frac{n+1}{3}\right\rfloor,\quad b=n-h.
$$

Equality holds if and only if $G$ is isomorphic to $S_{h,b}$.

This is an exact result at every order in the stated infinite range, rather than just a leading asymptotic term. The numerical threshold is sufficient and not claimed sharp. The earlier computation in [1] covers threshold graphs up to order 31 only, and is not used to fill any gap in the present range.

# 2. Variational reduction to edge scores

Write $[z]_+=\max\{z,0\}$. We use real symmetric matrices. For convenience write

$$
F(P,G)=\operatorname{tr}\bigl(P(Q_G-\mu_G I)\bigr),
\qquad
\Phi(P)=\sum_{1\leq i<j\leq n}
\left[p_i+p_j+2P_{ij}-2a\right]_+,
$$

where $0\preceq P\preceq I$ is a symmetric positive contraction, $p_i=P_{ii}$, and $a=\operatorname{tr}(P)/n$. The order symbols mean that $P$ and $I-P$ are positive semidefinite.

Since $\operatorname{tr}(Q_G-\mu_G I)=0$, diagonalizing this centered matrix shows directly that

$$
\frac{\mathcal E_Q(G)}2=\max_{0\preceq P\preceq I} F(P,G).
$$

Indeed, in an orthonormal eigenbasis, the diagonal coefficients of $P$ lie in $[0,1]$, and choosing the orthogonal projection onto the strictly positive eigenspace attains the sum of positive eigenvalues. For a fixed contraction $P$, each graph edge $ij$ contributes exactly $p_i+p_j+2P_{ij}-2a$ to $F(P,G)$, because $Q_G$ is the sum over edges of $(e_i+e_j)(e_i+e_j)^T$, and each edge contributes $2/n$ to $\mu_G$.

Let $M_n=\max_G\mathcal E_Q(G)/2$, where the maximum is over all simple graphs on the fixed vertex set. The maximum over graphs of $F(P,G)$ is $\Phi(P)$: each possible edge can be chosen independently. Consequently

$$
M_n=\max_{0\preceq P\preceq I}\Phi(P).
$$

Now fix an arbitrary maximizing graph $G$ and let $P$ be its strictly positive spectral projection. Then $P^2=P$, $k=\operatorname{tr}(P)$ is an integer, and

$$
F(P,G)=M_n=\Phi(P),\qquad a=\frac{k}{n}.
\qquad (1)
$$

In particular, every pair of positive score is an edge of $G$, and every pair of negative score is a nonedge; otherwise the graph would not attain $\Phi(P)$. Pairs of score zero are not constrained by this observation.

The use of all positive contractions, not only integer-rank projections, in the defining maximization of $\Phi$ is important. The rounding in Section 4 will change the trace and may produce nonprojections, which are nevertheless admissible competitors for this same maximum.

# 3. Locating the trace fraction

We first locate $a$ in one of two intervals. Set

$$
\Phi_0(p)=\sum_{i<j}[p_i+p_j-2a]_+,
\qquad
f(a)=
\begin{cases}
a(1-a)^2,&0\leq a\leq 1/2,\\
(1-a)a^2,&1/2\leq a\leq1.
\end{cases}
$$

On the polytope $0\leq p_i\leq1$, $\sum_i p_i=k$, the function $\Phi_0$ is convex, with $a=k/n$ fixed. Every extreme point of the polytope is binary: two fractional coordinates can be changed by small opposite amounts, and exactly one fractional coordinate is impossible since the sum is integral. Thus its maximum occurs at a binary vector with $k$ ones. All such vectors yield the same value, namely

$$
B_{n,k}=
\begin{cases}
\displaystyle \frac{k(n-k)(n-k-1)}{n},& k\leq n/2,\\[4pt]
\displaystyle \frac{k(k-1)(n-k)}{n},& k\geq n/2.
\end{cases}
\qquad (2)
$$

For $k\leq n/2$, this formula follows by adding the score $2-2a$ on pairs of ones and $1-2a$ on mixed pairs. For $k\geq n/2$, only pairs of ones have positive score. The two formulas agree at $k=n/2$. In particular, $\Phi_0(p)\leq B_{n,k}\leq n^2 f(a)$.

Because $P^2=P$,

$$
\sum_{i\ne j}P_{ij}^2=\sum_i p_i(1-p_i)\leq n/4.
$$

The map $z\mapsto [z]_+$ is 1-Lipschitz, so Cauchy–Schwarz and (1) give

$$
M_n\leq \Phi_0(p)+2\sum_{i<j}|P_{ij}|
\leq n^2 f(a)+\frac{n\sqrt n}{2}.
\qquad (3)
$$

For a lower bound, let $k_0=\lfloor(n+1)/3\rfloor$, the nearest integer to $n/3$. A binary projection with $k_0$ ones is admissible and gives $M_n\geq B_{n,k_0}$. Put $a_0=k_0/n$. On $[0,1/2]$, the cubic $a(1-a)^2$ has its maximum $4/27$ at $1/3$, and its second derivative has absolute value at most 4. Since $|a_0-1/3|\leq1/(2n)$, Taylor's theorem and $a_0(1-a_0)\leq1/4$ give the conservative lower bound

$$
M_n\geq \frac4{27}n^2-\frac n4-1.
\qquad (4)
$$

For $n\geq N:=250000$, write

$$
I_-=[3/10,37/100],\qquad I_+=[63/100,7/10].
$$

On $[0,1/2]$, $f$ increases up to $1/3$ and decreases thereafter. Its values at $3/10$ and $37/100$ are $147/1000$ and $146853/1000000$, respectively. The other half is symmetric. Therefore, outside $I_-\cup I_+$, $f(a)\leq147/1000$. But (3) and (4) would then imply

$$
\frac4{27}-\frac{147}{1000}
\leq \frac1{2\sqrt n}+\frac1{4n}+\frac1{n^2},
$$

which is false already at $n=N$ and remains false for larger $n$ because the right-hand side is decreasing. The comparison at $N$ is rational, since $\sqrt N=500$. We have proved

$$
a\in I_-\cup I_+.
\qquad (5)
$$

This coarse analytic estimate is included to make the argument self-contained. It is not a novelty claim about the leading $8/27$ energy coefficient or the previously claimed dual-basin asymptotics of [4].

# 4. Rounding a single diagonal entry

Fix a vertex $v$, write $x=P_{vv}$, and let $R$ be the principal submatrix on the other $n-1$ coordinates. For $s\in\{0,1\}$, consider the block-diagonal contraction $P^{(s)}=s\oplus R$, with the first coordinate in this notation being $v$. The compression $R$ is a positive contraction because both $P$ and $I-P$ are positive semidefinite. Select $s=1$ with probability $x$ and $s=0$ with probability $1-x$, and put $\bar P=\mathbb E P^{(s)}=x\oplus R$.

The matrix $\bar P$ differs from $P$ only in the off-diagonal entries of row and column $v$, and has the same trace. Since $P^2=P$, Lipschitz continuity and Cauchy–Schwarz give

$$
\begin{aligned}
\Phi(P)-\Phi(\bar P)
&\leq 2\sum_{j\ne v}|P_{vj}|\\
&\leq 2\sqrt{(n-1)x(1-x)}.
\end{aligned}
\qquad (6)
$$

All edge scores are affine functions of the entries of the contraction, including its trace. Thus convexity of the positive part gives a nonnegative Jensen gain for every pair when passing from $\Phi(\bar P)$ to $\mathbb E\Phi(P^{(s)})$. For many pairs incident with $v$, this gain is quantitatively positive.

For $j\ne v$, the two scores on $vj$ in the rounded contractions are

$$
c_0=p_j-2a+\frac{2x}{n},\qquad
c_1=1+p_j-2a-\frac{2(1-x)}{n}.
\qquad (7)
$$

The score for $\bar P$ is their weighted mean $(1-x)c_0+xc_1$. Let $c=7/50$. If $a\in I_-$, the number of indices $j$ with $p_j>3a/2$ is at most $2n/3$, since the mean of the $p_j$ is $a$. On all other indices, the inequalities in (5) and (7) imply

$$
c_0\leq-\frac3{20}+\frac2n<-c,
\qquad
c_1\geq\frac{13}{50}-\frac2n>c.
$$

If $a\in I_+$, apply the same counting argument to $1-p_j$, whose mean is $1-a$. For at least $n/3$ indices we have $p_j\geq1-3(1-a)/2$. On these indices the bounds become

$$
c_0\leq-\frac{13}{50}+\frac2n<-c,
\qquad
c_1\geq\frac3{20}-\frac2n>c.
$$

In either case we exclude the possible index $j=v$, leaving at least $n/3-1\geq33n/100$ eligible distinct incident pairs at the orders under consideration.

Whenever $c_0\leq-c$ and $c_1\geq c$, the exact Jensen gain for the positive part is

$$
\begin{aligned}
(1-x)[c_0]_++x[c_1]_+
 -[(1-x)c_0+xc_1]_+
&=\min\{x c_1,(1-x)(-c_0)\}\\
&\geq c\min\{x,1-x\}\\
&\geq c x(1-x).
\end{aligned}
\qquad (8)
$$

The other pairs contribute nonnegative gain, even when their individual scores change sign. As $P$ globally maximizes $\Phi$ over all admissible contractions, $\mathbb E\Phi(P^{(s)})\leq\Phi(P)$. Combining (6)–(8) yields

$$
\frac{33n}{100}\frac7{50}x(1-x)
\leq 2\sqrt{(n-1)x(1-x)}.
\qquad (9)
$$

If $x(1-x)>0$, division and squaring give

$$
x(1-x)\leq
\frac{4}{n((33/100)(7/50))^2}
\leq\frac{4}{N((33/100)(7/50))^2}
<\frac{99}{10000}.
\qquad (10)
$$

The same strict final bound holds if $x(1-x)=0$. All constants are exact, and the last inequality can be checked by cross multiplication. Because $v$ was arbitrary, each diagonal entry satisfies

$$
p_i<1/100 \quad\text{or}\quad p_i>99/100.
\qquad (11)
$$

This is the structural step: it is a pointwise consequence of optimality, not just a bound on average diagonal variance.

# 5. The two candidate structures

Let $H=\{i:p_i>99/100\}$ and $L=\{i:p_i<1/100\}$. By (11) they partition the vertices. Set $h=|H|$. The trace implies

$$
|h-k|<n/100.
\qquad (12)
$$

For distinct $i,j$, positivity of $P$ and $I-P$ gives

$$
|P_{ij}|^2\leq p_i p_j,\qquad
|P_{ij}|^2\leq (1-p_i)(1-p_j).
$$

One of these estimates gives $|P_{ij}|<1/10$ for every pair. Together with (5) and (11), it determines the edge scores strictly:

- On $H$–$H$ pairs the score exceeds $198/100-14/10-1/5>0$.
- On $L$–$L$ pairs it is less than $2/100-6/10+1/5<0$.
- If $a\in I_-$, on $H$–$L$ pairs it exceeds $99/100-74/100-1/5=1/20>0$.
- If $a\in I_+$, on $H$–$L$ pairs it is less than $101/100-126/100+1/5=-1/20<0$.

By the edge criterion after (1), a maximizing graph is consequently either $K_h\vee\overline{K_{n-h}}$ in the first case, or $K_h\sqcup\overline{K_{n-h}}$ in the second. Both parts are nonempty by (5) and (12).

We now exclude the second case. When $a\in I_+$, we have $62/100<h/n<71/100$. The nonzero signless Laplacian eigenvalues of the clique are $2h-2$ once and $h-2$ with multiplicity $h-1$, and those of the isolated vertices are zero. Since $h-2>h(h-1)/n=\mu_G$ at these orders (for instance $h(1-h/n)> (62/100)(29/100)n>2$),

$$
\frac{\mathcal E_Q(G)}2
=h(h-1)\frac{n-h}{n}.
\qquad (13)
$$

Consider its complement $G'$: it is the complete split graph whose clique is $L$ and independent set is $H$. Its mean degree is $\mu_{G'}=n-1-\mu_G$. For the coordinate projection $T$ onto the clique $L$, the trace objective is exactly

$$
F(T,G')=(n-h)(n-1-\mu_{G'})
=(n-h)\mu_G=\frac{\mathcal E_Q(G)}2.
$$

It is not optimal even for $G'$. Select any $i\in L$ and $j\in H$ and replace the selected basis vector $e_i$ in $T$ by $(n e_i+e_j)/\sqrt{n^2+1}$, leaving the other selected basis vectors intact. This gives an orthogonal projection $T'$ of the same rank. As $ij$ is an edge, $(Q_{G'})_{ij}=1$. The change of the trace, with the centering term unchanged, is

$$
F(T',G')-F(T,G')
=\frac{2n+d_{G'}(j)-d_{G'}(i)}{n^2+1}>0
$$

because both degrees are in $[0,n-1]$. This exact strict comparison contradicts maximality of $G$. Therefore every globally maximizing graph on $n\geq N$ vertices is a complete split graph with $29/100<h/n<38/100$.

# 6. Exact size and value

The maximum among complete split graphs was already determined in [1, Theorems 2 and 6]. We give the short integer comparison in our basin as well, to state equality without relying on any ambiguity about strictness in the earlier formulation.

For $S_{h,b}=K_h\vee\overline{K_b}$, write $b=n-h$. The mean degree is $\mu=h(2n-h-1)/n$. The signless Laplacian acts by $n-2$ on the $(h-1)$-dimensional subspace of vectors supported on the clique and summing to zero, and by $h$ on the $(b-1)$-dimensional subspace of vectors supported on the independent set and summing to zero. On the remaining two-dimensional space of vectors constant on each part it has the quotient matrix

$$
\begin{pmatrix}n+h-2&b\\ h&h\end{pmatrix},
$$

which is similar to a real symmetric matrix with off-diagonal entry $\sqrt{hb}$. Its two eigenvalues are

$$
q_\pm=\frac{n+2h-2\pm\sqrt{\Delta_h}}2,\qquad
\Delta_h=(n-2)^2+4h(n-h).
$$

Here $q_-< h$ and $q_+>n+h-2$, since the off-diagonal entry is nonzero. In our basin $h<\mu<n-2$: the first inequality uses $n-h>1$ and the second follows from $\mu\leq2h<76n/100<n-2$. Thus the strictly positive centered eigenvalues come exactly from $q_+$ and the $h-1$ copies of $n-2$. The half-energy is

$$
U(h)=\frac{h(n-h)(n-h-1)}{n}
 +\frac{\sqrt{\Delta_h}-(n-2)}2.
\qquad (14)
$$

For consecutive integer clique sizes $h,h+1$ in the basin $29/100<h/n<38/100$, rationalization of the radical difference gives

$$
U(h+1)-U(h)=
\frac{(n-h-1)(n-3h-2)}n+
\frac{2(n-2h-1)}{\sqrt{\Delta_{h+1}}+\sqrt{\Delta_h}}.
\qquad (15)
$$

The second term is positive and at most $(42/100)n/(n-2)<43/100$, using $h/n>29/100$. If $n-3h-2\geq0$, the difference is strictly positive. Otherwise this integer is at most $-1$, and the first term is less than $-61/100$ since $(n-h-1)/n>62/100-1/n>61/100$. Hence (15) is then strictly negative.

The integer at which the change of sign occurs is precisely $h_*=\lfloor(n+1)/3\rfloor$: when $n=3r,3r+1,3r+2$ it is respectively $r,r,r+1$. This integer lies strictly inside the basin for $n\geq N$. For any other integer in the basin, moving step by step toward $h_*$ gives strictly larger half-energy, by (15). Therefore the only maximizing clique size is $h_*$, giving the exact value in Theorem 1 by doubling (14). There is only one complete split graph up to isomorphism at a prescribed clique size. This proves the equality characterization and Theorem 1.

# 7. Relation to earlier results and scope

The original paper [1] proved its conjectured maximum within the complete split class (Theorems 2 and 6); it also gave sufficient conditions on the edge count and the number of small signless Laplacian eigenvalues (Theorems 12 and 14), proved the tree case (Theorem 16), and gave bounds for connected graphs with prescribed cycle excess (Theorem 17, including Corollaries 18–19 for unicyclic and bicyclic graphs). Its threshold-graph computation was for orders at most 31. We do not claim any of these established results as new.

Chen, Liu and Wang [3] studied sharp bounds in terms of graph and spectral parameters and cited the original conjecture. In a publicly available manuscript, Eriksson [4, abstract and stated Theorems 1.1–1.2] claims a universal $8n^2/27+n^{3/2}$ energy upper bound across ordinary, signless, signed and Hermitian weighted Laplacian classes and a quantitative dual-basin stability estimate. We credit these declared asymptotic results, not the exact finite-order conclusion proved here. Our argument is self-contained and does not invoke or reproduce that manuscript's proof. Likewise, the signless version of Brouwer's eigenvalue-sum conjecture is a different problem: see the threshold-graph paper [5, Theorem 19] and the general resolution claimed in the preprint [6]. No eigenvalue-sum conjecture is proved or used in this note.

The new part of the argument is the single-coordinate convex rounding which, with explicit constants, forces every extremizer for the original energy objective to have an exact two-part structure, followed by an exact comparison of the two structures. The leading-order estimate in Section 3 and the exact optimization within complete splits are not presented as new results. A bounded exact-name and topic search, including public code repositories, found no matching prior claim of eventual exact maximality in the original signless graph model. This is not a guarantee of absolute priority.

The problem remains unresolved by this note for unrestricted graphs at orders $6\leq n<250000$, except for already-established classes. We make no claim about the least possible threshold, about the analogous general weighted or signed problem, or about external peer review.

# References

[1] L. K. Pinheiro and V. Trevisan, “Maximality of the signless Laplacian energy,” *Discrete Mathematics* 341(1) (2018), 33–41. DOI: [10.1016/j.disc.2017.06.021](https://doi.org/10.1016/j.disc.2017.06.021). [Publisher full HTML](https://www.sciencedirect.com/science/article/pii/S0012365X17301991): Conjecture 1, Theorems 2, 6, 12, 14, 16, 17, Corollaries 18–19; the authors report the threshold-graph computation.

[2] L. K. Pinheiro and V. Trevisan, “Grafos split completos com energia laplaciana sem sinal máxima,” *Proceeding Series of the Brazilian Society of Computational and Applied Mathematics* 5(1) (2017), 010227, presented at CNMAC 2016. DOI: [10.5540/03.2017.005.01.0227](https://doi.org/10.5540/03.2017.005.01.0227). [Author paper, pp. 2, 7](https://proceedings.sbmac.org.br/sbmac/article/download/1425/1438/2867). The rendered formula on p. 2 agrees with the final journal version [1].

[3] Y. Chen, S. Liu and Z. Wang, “Signless Laplacian energy and spectral radius of a graph,” *Discrete Applied Mathematics* 378 (2026), 216–225. DOI: [10.1016/j.dam.2025.07.015](https://doi.org/10.1016/j.dam.2025.07.015). [Publisher abstract and introduction](https://www.sciencedirect.com/science/article/abs/pii/S0166218X25004044).

[4] L. Eriksson, “The Exact Universal Weighted Hermitian Laplacian Energy Law $8/27\,n^2$, Dual-Basin Stability, and Three-Tier Finite-Order Separation,” AIRR, v1, 1 December 2026, ARR-2026-0YM7E8W5AE8DJ952. [Fixed-version public record](https://airr.science/papers/ARR-2026-0YM7E8W5AE8DJ952/versions/v1/). Public preprint claims and declared AI assistance; not treated as journal peer review.

[5] C. Helmberg, G. Porto, G. Torres and V. Trevisan, “An Interlacing Property of the Signless Laplacian of Threshold Graphs,” *Electronic Journal of Combinatorics* 32(1) (2025), #P1.32, Theorem 19. DOI: [10.37236/12332](https://doi.org/10.37236/12332). [Author journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i1p32/pdf/).

[6] R. Yuan and X.-D. Zhang, “On the Brouwer-type Conjecture for Signless Laplacian Eigenvalues of Graphs,” arXiv:2609.31355v1, 25 September 2026. [Public preprint abstract](https://arxiv.org/abs/2609.31355).

# 8. Reproducibility and provenance

The proof is analytic, with no finite graph-enumeration step needed at large orders. The accompanying `verify.py` uses exact rational arithmetic to check the explicit constants, binary-diagonal formula on small ranges, sampled Jensen inequalities, rational-projection identities and the split adjacent-size formulas. The saved `verification.txt` is its actual output. These checks illustrate the proof and are not substitutes for its universal steps. This note was developed by collaborative AI-assisted mathematical research with independent internal mathematical review; neither journal publication nor external peer review is claimed.

The full verifier follows.

```python
#!/usr/bin/env python3
"""Exact finite checks for constants and algebra in the eventual PT proof."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

N = 250_000
lo, hi = F(3, 10), F(37, 100)
c, fraction = F(7, 50), F(33, 100)
delta = F(1, 100)


def f(t):
    return t * (1 - t)**2 if t <= F(1, 2) else (1 - t) * t**2


def pos(t):
    return max(0, t)


gap = F(4, 27) - F(147, 1000)
assert isqrt(N)**2 == N
assert f(lo) == F(147, 1000)
assert f(hi) == F(146853, 1000000)
assert gap > F(1, 2 * isqrt(N)) + F(1, 4 * N) + F(1, N**2)
assert F(1, 3) - F(1, N) >= fraction
assert lo / 2 - F(2, N) >= c
assert 1 - 2 * hi - F(2, N) >= c
variance_bound = F(4, N) / (c * fraction)**2
assert variance_bound < delta * (1 - delta)
assert (1 - delta) - 2 * hi - F(1, 5) > 0
assert 1 + delta - 2 * (1 - hi) + F(1, 5) < 0
assert 2 * (1 - delta) - 2 * (1 - lo) - F(1, 5) > 0
assert 2 * delta - 2 * lo + F(1, 5) < 0
assert F(62, 100) * F(29, 100) * N > 2
assert F(24, 100) * N > 2
assert F(42, 100) * N / (N - 2) < F(43, 100)
assert F(62, 100) - F(1, N) > F(61, 100)
print("Rank-basin, purification, sign and split-comparison constants: PASS")
print("N =", N, "; variance bound =", variance_bound)


def binary_value(n, k):
    if 2 * k <= n:
        return F(k * (n-k) * (n-k-1), n)
    return F(k * (k-1) * (n-k), n)


checks = 0
for n in range(2, 81):
    for k in range(n + 1):
        t = F(k, n)
        p = [1] * k + [0] * (n-k)
        v = sum(pos(p[i] + p[j] - 2*t) for i, j in combinations(range(n), 2))
        assert v == binary_value(n, k) <= n*n*f(t)
        checks += 1
    nearest = (n + 1) // 3
    assert binary_value(n, nearest) >= F(4*n*n, 27) - F(n, 4) - 1
print("Binary-diagonal exact checks:", checks)


def jensen(c0, c1, x):
    return (1-x)*pos(c0) + x*pos(c1) - pos((1-x)*c0 + x*c1)


checks = 0
for a in [F(i, 100) for i in range(30, 38)] + [F(i, 100) for i in range(63, 71)]:
    for p in [F(i, 20) for i in range(21)]:
        if (a <= F(1, 2) and p <= F(3, 2)*a) or (
            a >= F(1, 2) and p >= 1 - F(3, 2)*(1-a)
        ):
            for x in [F(i, 20) for i in range(21)]:
                c0 = p - 2*a + 2*x/N
                c1 = c0 + 1 - F(2, N)
                assert c0 <= -c and c1 >= c
                assert jensen(c0,c1,x) >= c*x*(1-x)
                checks += 1
print("Exact sampled incident Jensen checks:", checks)


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def multiply(A,B):
    return [[dot(row,col) for col in zip(*B)] for row in A]


def phi(P):
    n = len(P)
    a = sum(P[i][i] for i in range(n))/n
    return sum(pos(P[i][i]+P[j][j]+2*P[i][j]-2*a)
               for i,j in combinations(range(n),2))


checks = 0
for n in range(3, 11):
    # Rational orthogonal reflection; its first k columns define P.
    v = list(map(F, range(1, n+1)))
    s = dot(v,v)
    R = [[F(i==j)-2*v[i]*v[j]/s for j in range(n)] for i in range(n)]
    assert multiply(R,R) == [[F(i==j) for j in range(n)] for i in range(n)]
    for k in range(1,n):
        P = [[dot(R[i][:k],R[j][:k]) for j in range(n)] for i in range(n)]
        assert multiply(P,P)==P and sum(P[i][i] for i in range(n))==k
        for i in range(n):
            x=P[i][i]
            B=[row[:] for row in P]
            for j in range(n):
                if j != i:
                    B[i][j]=B[j][i]=F(0)
            P0=[row[:] for row in B]; P1=[row[:] for row in B]
            P0[i][i]=F(0); P1[i][i]=F(1)
            assert (1-x)*phi(P0)+x*phi(P1) >= phi(B)
            assert phi(P)-phi(B) <= 2*sum(abs(P[i][j]) for j in range(n) if j!=i)
            assert sum(P[i][j]**2 for j in range(n) if j!=i)==x*(1-x)
            checks+=1
print("Rational projection and rounding identity checks:", checks)


checks = 0
for n in range(N, N+9):
    hstar=(n+1)//3
    for h in range(hstar-3,hstar+4):
        b=n-h
        D=(n-2)**2+4*h*b
        assert D==(n+2*h-2)**2-8*h*(h-1)
        assert (n+h-2)*h-(n-h)*h==2*h*(h-1)
        # Compare the split objective for consecutive h: rational polynomial
        # difference plus a positive radical term < .43 in this basin.
        assert binary_value(n,h+1)-binary_value(n,h)==F((n-h-1)*(n-3*h-2),n)
        assert ((n-3*h-2)>=0)==(h<hstar)
        assert (D+4*(n-2*h-1))==(n-2)**2+4*(h+1)*(n-h-1)
        assert h < F(h*(2*n-h-1),n) < n-2
        # Exact improvement from a rational two-coordinate projection rotation.
        dc = h*(h-1)/F(n)
        assert F(2*n+b-(n-1), n*n+1)>0
        assert F(h*(h-1)*(n-h),n)==(n-h)*dc
        checks+=1
print("Exact split formula and neighbor-size checks:", checks)
print("Finite checks illustrate the proof; no enumeration of large graphs claimed.")
```
