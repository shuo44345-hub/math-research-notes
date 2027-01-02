---
title: "Lexicographically truncated stretched skew Kostka counts are polynomial"
subtitle: "A proof of Alexandersson's Conjecture 21"
date: "2 January 2027"
---

## Abstract

We prove Conjecture 21 of Per Alexandersson, *A combinatorial proof of the skew K-saturation theorem*, Discrete Mathematics 338 (2015), 93--102 [1]. For every fixed integral skew Gelfand--Tsetlin pattern $G$ of shape $\lambda/\mu$ and content $\nu$, the number of stretched patterns at most $kG$ in the original bottom-up, row-major lexicographic order is a polynomial in the positive integer $k$. The proof decomposes the cutoff into first-difference pieces. Each piece has a nonintersecting-path determinant with a common restriction on the first horizontal level. Expanding that determinant reduces its coefficient to signed ordinary transportation counts with affine margins, which are eventually polynomial by established unimodular vector-partition theory. Rational Ehrhart theory removes the word "eventually." No coefficient-positivity assertion is made.

This note is an internally checked mathematical result, not a claim of external peer review or absolute priority.

## 1. Statement and conventions

Let $\lambda,\mu$ be partitions padded to the same width $n$, with $\mu\subseteq\lambda$, and let $\nu=(\nu_1,\ldots,\nu_{m-1})$ be a weak composition of $|\lambda|-|\mu|$. Write $\mathcal G(\lambda,\mu;\nu)$ for the integral arrays $X=(x^i_j)$ with $1\le i\le m$, $1\le j\le n$, satisfying

$$
x^1=\mu,\qquad x^m=\lambda,
\qquad x^i_j\ge0,
$$

$$
x^{i+1}_j\ge x^i_j\ge x^{i+1}_{j+1}
$$

whenever the indicated indices exist (the left inequality also holds at $j=n$), and

$$
\sum_{j=1}^n(x^{i+1}_j-x^i_j)=\nu_i
\quad (1\le i<m).
$$

Rows are partitions and are read from bottom to top, left to right within each row; equivalently, the order compares $(x^1_1,\ldots,x^1_n,x^2_1,\ldots,x^m_n)$ lexicographically. This is the order and the skew pattern convention of [1, Section 2.1 and Section 3; see also Remark 23]. Fix $G=(g^i_j)\in\mathcal G(\lambda,\mu;\nu)$. Define

$$
p_G(k)=\#\{X\in\mathcal G(k\lambda,k\mu;k\nu):
           X\le_{\mathrm{lex}} kG\}.
$$

**Theorem 1 (Alexandersson's Conjecture 21).** There is a polynomial $P_G(z)\in\mathbb Q[z]$ such that $p_G(k)=P_G(k)$ for every integer $k\ge1$. With the natural all-zero dilation at $k=0$, the equality also holds at zero, and $P_G(0)=1$.

Width zero (if allowed), width one, or at most two pattern rows give only the fixed array, so $p_G=1$. We may use padded zero parts, zero content entries, empty skew shapes and repeated parts throughout. The proof below does not require strictly decreasing partitions or positive content.

The lexicographic maximum and minimum cases are old: [1, Corollary 19] shows that extremal patterns scale, and the ordinary full skew Kostka stretching count is already polynomial. We treat an arbitrary integral cutoff, including strictly interior ones.

## 2. First-difference pieces

For $2\le i\le m-1$ and $1\le j\le n$, let $N_{i,j}(k)$ count patterns agreeing with $kG$ in rows $1,\ldots,i-1$, agreeing in row $i$ at coordinates $1,\ldots,j-1$, and satisfying

$$
x^i_j<kg^i_j.
$$

Every strict predecessor has a unique first differing coordinate, and the one equal pattern $kG$ always exists. Thus

$$
p_G(k)=1+\sum_{i=2}^{m-1}\sum_{j=1}^n N_{i,j}(k).
\tag{1}
$$

We prove eventual polynomiality of every summand. Fix $i,j$. Put

$$
\alpha=g^{i-1},\qquad \beta=g^i,\qquad
h=m-i+1,\qquad
\omega=(\nu_{i-1},\ldots,\nu_{m-1}).
$$

The earlier rows are prescribed and give no multiplicative choices. The remaining array, from $k\alpha$ to $k\lambda$, is equivalent to a semistandard skew Young tableau of shape $k\lambda/k\alpha$, on labels $1,\ldots,h$ with content $k\omega$. This is the standard chain-of-horizontal-strips bijection in [1, Section 2.1]. Denote the shape after the first label by $\eta=x^i$. We require

$$
\eta_r=k\beta_r\quad(r<j),\qquad
\eta_j\le k\beta_j-1.
\tag{2}
$$

In particular, only the first letter of this remaining tableau is constrained. This permits a common (rather than path-dependent) restriction on a lattice-path graph.

## 3. A common first-level gate determinant

For the moment fix $k\ge1$. Put

$$
s_r=k\alpha_r-r,\qquad t_r=k\lambda_r-r
\quad(1\le r\le n).
$$

Both sequences strictly decrease with $r$, and $s_r\le t_r$.

Use the finite rectangular grid with integer vertices $(x,y)$, $s_n\le x\le t_1$, $1\le y\le h+1$. East edges $(x,y)\to(x+1,y)$ at height $1\le y\le h$ have weight $z_y$; north edges have weight one. There are no east edges at height $h+1$. A path starts at $A_r=(s_r,1)$ and ends at $B_r=(t_r,h+1)$. Its east steps at height $\ell$ encode the number of entries $\ell$ in tableau row $r$. All rows, including empty rows, have their own paths. A collection of such identity-paired paths is vertex-disjoint precisely when the corresponding strip chain satisfies interlacing.

Indeed, at any height $\ell$ the east segment for row $r$ runs from $\gamma_r-r$ to $\gamma'_r-r$, where $\gamma,\gamma'$ are the shapes before and after adding that label. The rightmost endpoint for row $r+1$ must be strictly to the left of the leftmost endpoint for row $r$. This is exactly $\gamma'_{r+1}\le\gamma_r$. The individual east segments encode $\gamma'_r\ge\gamma_r$. These inequalities are necessary and sufficient for disjointness at each integer height; they also separate the intervening vertical edges. Thus the path weights record content exactly.

### 3.1 Disjoint intervals for the first north edge

The first north edge of path $r$ has horizontal coordinate $e_r=\eta_r-r$. Since at height one its east segment begins at $s_r$ and cannot contain the starting vertex of the path immediately to its right,

$$
e_r\in I_r,\qquad
I_1=[s_1,t_1]\cap\mathbb Z,\qquad
I_r=[s_r,s_{r-1}-1]\cap\mathbb Z\quad(r>1).
\tag{3}
$$

The intervals $I_1,\ldots,I_n$ are disjoint and cover the possible horizontal coordinates $s_n,\ldots,t_1$. Their use here depends on knowing the shape $\alpha$ before the first label, not on knowing the full shape $\eta$.

Define subintervals, allowing the empty interval,

$$
J_r=
\begin{cases}
 I_r\cap\{k\beta_r-r\},& r<j,\\
 I_r\cap(-\infty,k\beta_r-r-1],& r=j,\\
 I_r,&r>j .
\end{cases}
\tag{4}
$$

Retain the north edges from height one to two exactly at horizontal coordinates in $J=\bigcup_{r=1}^n J_r$; leave every other edge unchanged. This is one common directed acyclic weighted graph for all paths. In a vertex-disjoint identity-paired family, (3) ensures that $e_r\in J$ is equivalent to $e_r\in J_r$, so this deletion imposes exactly (2). It does not impose an unwarranted restriction on intersecting families in the determinant expansion.

### 3.2 The determinant

Let $M_{rs}(\mathbf z)$ be the generating polynomial of all directed paths from $A_r$ to $B_s$ in this modified graph, including paths that meet other paths. The weighted Lindström--Gessel--Viennot lemma [2] expands $\det M$ as a signed sum over vertex-disjoint families with arbitrary endpoint permutation. For clarity, the cancellation is the usual sign-reversing involution: fix a topological vertex order; in an intersecting family take its first shared vertex and a deterministic pair of path indices through that vertex, and exchange their tails there. Prefixes through the chosen vertex do not change, so the choice is involutive, and the total weight is unchanged while the endpoint permutation changes sign.

Only the identity permutation can occur among disjoint families. At height one the sources are strictly ordered. East segments at that height cannot intersect, so the segment exits preserve their strict order. The north edges carry that order to the next height. Repeating gives the same strict order at the final height, where the sinks are also strictly ordered. A disjoint family therefore maps each $r$ to $r$. Consequently,

$$
N_{i,j}(k)=[z_1^{k\omega_1}\cdots z_h^{k\omega_h}]
                     \det M(\mathbf z).
\tag{5}
$$

This reasoning does not rely on a flagged Jacobi--Trudi identity for path-specific restrictions. Such restrictions could spoil the cancellation; the common gate graph avoids that issue.

## 4. Eventual polynomiality of the determinant coefficient

### 4.1 Single-path generating polynomials

For a path from $A_r$ to $B_s$, the total number of east steps is $H_{rs}=t_s-s_r$. If negative, there is no such path. Otherwise the first north edge is at $s_r+a$, where $0\le a\le H_{rs}$, and, after this edge, the remaining $H_{rs}-a$ east steps are distributed freely among heights $2,\ldots,h$. Each weak composition of that number into $h-1$ parts gives exactly one path after the first edge. Thus, writing $h_d$ for a complete homogeneous polynomial (zero for $d<0$), we have

$$
M_{rs}(\mathbf z)=
\sum_{b=1}^n\ 
\sum_{\substack{0\le a\le H_{rs}\\s_r+a\in J_b}}
 z_1^a h_{H_{rs}-a}(z_2,\ldots,z_h).
\tag{6}
$$

The gate intervals are disjoint, so no path is counted twice in (6). Each inner sum ranges over an integer interval whose endpoints are maxima/minima of finitely many affine integer functions of $k$; its emptiness also is decided by affine comparisons after those choices stabilize.

Expand (5) over permutations $\sigma$ and expand the product using one gate interval choice $b_r$ for each factor $M_{r,\sigma(r)}$. The numbers of choices are fixed independently of $k$. For each such term, eventually the lower and upper endpoints of every inner interval are affine integer functions $l_r(k),u_r(k)$, with $0\le l_r(k)\le u_r(k)\le H_r(k)=t_{\sigma(r)}-s_r$; or the term is identically zero for all sufficiently large $k$. This is because signs of differences of finitely many affine functions eventually stabilize, including identically zero differences. There is no assertion that every term is given by the same formula at small $k$.

In a surviving term, the coefficient of $\mathbf z^{k\omega}$ is precisely the number of nonnegative integral $n\times h$ matrices $Y=(y_{r\ell})$ with margins and first-column bounds

$$
\sum_{\ell=1}^h y_{r\ell}=H_r(k),\qquad
\sum_{r=1}^n y_{r\ell}=k\omega_\ell,\qquad
l_r(k)\le y_{r1}\le u_r(k).
\tag{7}
$$

This follows just by reading the horizontal step counts from (6); all monomials of a complete homogeneous polynomial have coefficient one. Negative path lengths or empty intervals give zero. The total row and column sums in (7) agree since the permutation permutes all sinks, so $\sum_r H_r(k)=k(|\lambda|-|\alpha|)$.

### 4.2 Removing the cell bounds

Let $T(R,C)$ denote the number of ordinary rectangular nonnegative integer matrices with specified row and column margins $R,C$, respectively, and no cell bounds. It is zero if either margin has a negative entry or their totals disagree.

First shift $y_{r1}$ by $l_r(k)$. The new first-column cells must be between zero and $u_r(k)-l_r(k)$. By inclusion--exclusion on violating the upper bounds, the count in (7) equals

$$
\sum_{S\subseteq\{1,\ldots,n\}}(-1)^{|S|}
T\left((H_r(k)-d_r(k))_{r=1}^n,\
       (k\omega_1-\sum_r d_r(k),k\omega_2,\ldots,k\omega_h)\right),
\tag{8}
$$

where

$$
d_r(k)=
\begin{cases}
u_r(k)+1,&r\in S,\\
l_r(k),&r\notin S.
\end{cases}
$$

Indeed, in an upper-bound violation the original entry is at least $u_r(k)+1$, while in other rows it is at least $l_r(k)$. Subtract these lower bounds from the corresponding entries. This leaves an ordinary table, so each signed term is one ordinary transportation counting problem with margins affine in $k$.

### 4.3 Affine margins and unimodularity (established theory)

For clarity we specify the exact classical input. Form the signed incidence matrix $A$ of the complete bipartite graph on $n$ row vertices and $h$ column vertices, giving the cell $r,\ell$ the column $e_r-e_{n+\ell}$, and remove the last redundant vertex equation. Its rank is $n+h-1$ (a spanning tree yields that many independent incidence columns). It is totally unimodular: every square submatrix either has a zero or single-nonzero column, reducing its determinant inductively, or has two opposite entries in every column, in which case its rows sum to zero. Each spanning-tree square basis has determinant of absolute value one, so the column lattice is the full integer lattice in the reduced coordinates. Also $A y=0,\ y\ge0$ implies $y=0$: the original row equations say all row sums are zero. Thus the nonnegative solution polytopes are bounded when feasible.

For compatible margins, the omitted equation follows from the remaining equations and equality of the margin totals. The ordinary table count is the vector partition function of $A$ evaluated at the signed margin vector (with the omitted entry removed). A totally unimodular incidence system is exactly in the setting of classical piecewise polynomial vector-partition theory: Sturmfels [3], and De Loera--Sturmfels [4, Theorem 1.1 and Section 4 (contingency tables)]. The polynomials apply on closed chambers; the author version of [4, p. 10, paragraph before Section 4] explicitly addresses points on lower-dimensional chamber boundaries. The affine margins in (8) eventually lie in one fixed chamber (possibly on its boundary), or outside the generated cone. This follows by stabilizing signs of the finitely many linear forms defining the chamber fan along the affine ray. In the latter case the count is zero.

It follows that each term of (8) is eventually a polynomial in $k$. This affine-ray consequence is already stated and used by Alexandersson and Kantarcı Oğuz [5, Theorem 35 and following paragraph], in their work on stretched flagged and cylindric coefficients. It also follows directly from Alexandersson [6, Lemma 2.3 and Remark 2.4], because the unreduced incidence columns $e_r-e_{n+\ell}$ are positive type-A roots in the indicated vertex order, and the balances are affine integer vectors. We rely on this prior method; we do not claim to originate unimodular counting or eventual polynomiality along affine rays.

There are finitely many summands in (8) and finitely many permutation and gate choices in (6). Hence (5) is eventually polynomial. This proves eventual polynomiality of each first-difference count $N_{i,j}(k)$.

## 5. Removing the eventual qualification

Let $P$ denote the real skew Gelfand--Tsetlin polytope with top $\lambda$, bottom $\mu$ and row-sum differences $\nu$. It is a bounded rational polytope, by its integer-coefficient linear equalities and inequalities and the bounds $0\le x^i_j\le\lambda_j$.

For a fixed first-difference coordinate $(i,j)$, let $P_{\le}$ be the closed rational polytope obtained from $P$ by fixing every earlier coordinate to its value in $G$ and imposing $x^i_j\le g^i_j$. Let $P_=$ impose the same earlier equalities and $x^i_j=g^i_j$. Both contain $G$ and are nonempty. They need not be full-dimensional or integral. At positive integer $k$ we have

$$
N_{i,j}(k)=\#(kP_{\le}\cap\mathbb Z^{mn})
             -\#(kP_=\cap\mathbb Z^{mn}).
\tag{9}
$$

At $k=0$ both dilations are the zero array, so the difference is zero, also the correct strict-piece count at zero. Ehrhart's rational-polytope theorem [7] implies that both counts are quasipolynomials on nonnegative integers. Thus $N_{i,j}$ is a quasipolynomial on that domain. This argument uses a difference of two closed polytopes, and does not assume that the lexicographic truncation itself is a closed convex polytope.

An eventually polynomial quasipolynomial on $\mathbb Z_{\ge0}$ is polynomial there: on each residue class of a quasiperiod, its constituent polynomial agrees with the eventual polynomial at infinitely many integers, hence is identically that polynomial. By Sections 3--4, this observation applies to each $N_{i,j}$. Equation (1) proves Theorem 1, including $p_G(0)=1$.

All the steps are exact for arbitrary weak composition order and arbitrary fixed integral $G$. The rational-polytopal argument also covers lower-dimensional slices and degenerate shapes. No positivity property of polynomial coefficients follows from this signed determinant argument.

## 6. Relation to earlier results and scope

The numbered question is Conjecture 21 in the final journal article [1, Section 3], identical in numbering and content to the author version arXiv:1307.3999v3, p. 12. The ordinary full skew Kostka count and lexicographic endpoints were already known there; this note is about arbitrary cutoffs. The classical inputs are the nonintersecting-path determinant [2], vector partition polynomiality [3,4], and rational Ehrhart theory [7]. In particular, the 2023 flagged/cylindric results [5, Corollaries 36 and 41] and the 2026 affine key/Schubert work [6] already use eventual polynomiality methods; we credit those and use the same underlying counting machinery. What is needed for Conjecture 21 is a representation of an interior lexicographic cut. The new step in this note is the first-difference/common-gate decomposition, followed by (6)--(8). Uniform use of a common restricted graph is important because it preserves determinant cancellation.

The later author exposition [8] concerns rounding, saturation, lexicographic extrema and lattice-point connectivity; these are distinct from counting all predecessors of an arbitrary scaled integral cutoff. Jochemko--Menon [9, Theorem 3.5 and related discussion] prove positivity results for marked order polytopes including skew GT polytopes without the fixed-content slices considered here. We do not infer this result from their positivity theorem.

A bounded check of the original paper, these related sources, current scholarly title/abstract searches, and a targeted GitHub search did not locate a direct solution of the interior-cut counting problem. This is not an exhaustive literature search or a priority guarantee. No conclusion is drawn about the separate coefficient-positivity Conjecture 22, nor about general flags with noninterval restrictions. The theorem proved here is precisely the polynomiality asked by Conjecture 21.

## 7. Reproducible finite checks

Run the accompanying `verify.py` using Python 3 (standard library only): `python3 verify.py`.

The program independently enumerates horizontal-strip chains for nine fixed shape/content choices (including repeated parts, zero content, single rows and an empty content sequence). For every base cutoff in these instances and $k=1,2,3,4$, it compares each first-difference count with the signed common-gate determinant coefficient computed by enumerating its unconstrained path step counts. It also checks (8) by direct enumeration of bounded ordinary tables, and evaluates a genuinely interior cutoff for nine successive stretches. The illustrative finite differences are not a proof of the infinite assertion; the proof is Sections 2--5.

For example, for $\mu=(2,1)$, $\lambda=(5,3)$, $\nu=(1,2,2)$, the cutoff

$$
G=((2,1),(3,1),(4,2),(5,3))
$$

is strictly between the endpoints. The computed values for $k=0,\ldots,8$ are $1,3,7,13,21,31,43,57,73$, consistent with $k^2+k+1$ on this illustrative case.

## References

[1] P. Alexandersson, "A combinatorial proof of the skew K-saturation theorem," *Discrete Mathematics* **338**(1) (2015), 93--102. [DOI 10.1016/j.disc.2014.08.025](https://doi.org/10.1016/j.disc.2014.08.025); [author version arXiv:1307.3999v3](https://arxiv.org/pdf/1307.3999v3), pp. 3, 11--12, Corollary 19 and Conjecture 21.

[2] I. Gessel and G. Viennot, "Binomial determinants, paths, and hook length formulae," *Advances in Mathematics* **58**(3) (1985), 300--321. [DOI 10.1016/0001-8708(85)90121-5](https://doi.org/10.1016/0001-8708(85)90121-5). See also B. Lindström, "On the vector representations of induced matroids," *Bulletin of the London Mathematical Society* **5**(1) (1973), 85--90, [DOI 10.1112/blms/5.1.85](https://doi.org/10.1112/blms/5.1.85).

[3] B. Sturmfels, "On vector partition functions," *Journal of Combinatorial Theory, Series A* **72**(2) (1995), 302--309. [DOI 10.1016/0097-3165(95)90067-5](https://doi.org/10.1016/0097-3165(95)90067-5).

[4] J. A. De Loera and B. Sturmfels, "Algebraic unimodular counting," *Mathematical Programming* **96**(2) (2003), 183--203. [DOI 10.1007/s10107-003-0383-9](https://doi.org/10.1007/s10107-003-0383-9); [author version arXiv:math/0104286v1](https://arxiv.org/pdf/math/0104286v1), Theorem 1.1, p. 10 chamber-boundary discussion and Section 4.

[5] P. Alexandersson and E. Kantarcı Oğuz, "Cylindric Schur functions," [arXiv:2311.07382v1](https://arxiv.org/pdf/2311.07382v1) (2023), pp. 22--25, Theorem 35 and Corollaries 36, 41.

[6] P. Alexandersson, "Polynomiality of stretched Schubert structure constants and key coefficients," [arXiv:2607.18746v2](https://arxiv.org/pdf/2607.18746v2) (24 October 2026), p. 5, Lemma 2.3 and Remark 2.4.

[7] M. Beck and S. Robins, *Computing the Continuous Discretely*, Springer, 2nd ed. (2015), [author book PDF](https://matthbeck.github.io/papers/ccdnew.pdf), Theorem 3.23.

[8] P. Alexandersson, ["Saturation of flagged skew Kostka coefficients," SymCat](https://www.symmetricfunctions.com/gtSnakesProof.htm), in particular "Rounding and saturation" and "Lexicographic extrema and lattice-point connectivity" (accessed 2 January 2027).

[9] K. Jochemko and K. Menon, "Ehrhart positivity for marked order polytopes," [arXiv:2604.08394v2](https://arxiv.org/abs/2604.08394v2) (17 April 2026), Theorem 3.5.

## Appendix: exact verifier source

```python
#!/usr/bin/env python3
"""Finite exact checks of the common-gate determinant (not the proof)."""
from itertools import permutations, product
from functools import lru_cache
from collections import Counter


def scale(row, k):
    return tuple(k * a for a in row)


def compositions(total, caps):
    if total < 0 or any(c < 0 for c in caps) or total > sum(caps):
        return
    if not caps:
        if total == 0:
            yield ()
        return
    for x in range(max(0, total - sum(caps[1:])), min(total, caps[0]) + 1):
        for rest in compositions(total - x, caps[1:]):
            yield (x,) + rest


@lru_cache(None)
def patterns(mu, lam, content):
    if not content:
        return ((mu,),) if mu == lam else ()
    if sum(lam) - sum(mu) != sum(content):
        return ()
    caps = tuple(min(lam[i], mu[i - 1]) - mu[i] if i else
                 lam[0] - mu[0] for i in range(len(mu)))
    ans = []
    for inc in compositions(content[0], caps):
        new = tuple(x + y for x, y in zip(mu, inc))
        for tail in patterns(new, lam, content[1:]):
            ans.append((mu,) + tail)
    return tuple(ans)


def intervals(alpha, beta, lam, j):
    s = tuple(a - i - 1 for i, a in enumerate(alpha))
    t = tuple(a - i - 1 for i, a in enumerate(lam))
    gates = []
    for i in range(len(s)):
        lo, hi = s[i], s[i - 1] - 1 if i else t[0]
        b = beta[i] - i - 1
        if i < j:
            lo, hi = max(lo, b), min(hi, b)
        elif i == j:
            hi = min(hi, b - 1)
        if lo <= hi:
            gates.append((lo, hi))
    return s, t, tuple(gates)


def sign(perm):
    return (-1) ** sum(perm[i] > perm[j]
                       for i in range(len(perm)) for j in range(i + 1, len(perm)))


@lru_cache(None)
def gate_coefficient(alpha, beta, lam, content, j):
    """Signed determinant coefficient, no interlacing tests in the summands."""
    s, t, gates = intervals(alpha, beta, lam, j)
    total = 0
    for perm in permutations(range(len(s))):
        @lru_cache(None)
        def count(i, rem):
            if i == len(s):
                return int(not any(rem))
            length = t[perm[i]] - s[i]
            return sum(count(i + 1, tuple(a - b for a, b in zip(rem, v)))
                       for v in compositions(length, rem)
                       if any(a <= s[i] + v[0] <= b for a, b in gates))
        total += sign(perm) * count(0, content)
    return total


@lru_cache(None)
def ordinary_tables(rows, cols):
    if min(rows + cols, default=0) < 0 or sum(rows) != sum(cols):
        return 0
    if not rows:
        return int(not any(cols))
    return sum(ordinary_tables(rows[1:], tuple(a - b for a, b in zip(cols, v)))
               for v in compositions(rows[0], cols))


def bounded_ordinary(rows, cols, lower, upper):
    if any(a > b for a, b in zip(lower, upper)):
        return 0
    total = 0
    for mask in product((0, 1), repeat=len(rows)):
        shift = tuple(upper[i] + 1 if e else lower[i] for i, e in enumerate(mask))
        total += (-1) ** sum(mask) * ordinary_tables(
            tuple(a - b for a, b in zip(rows, shift)),
            (cols[0] - sum(shift),) + cols[1:])
    return total


def bounded_direct(rows, cols, lower, upper):
    if not rows:
        return int(not any(cols))
    return sum(bounded_direct(rows[1:], tuple(a - b for a, b in zip(cols, v)),
                              lower[1:], upper[1:])
               for v in compositions(rows[0], cols)
               if lower[0] <= v[0] <= upper[0])


def differences(seq):
    return [b - a for a, b in zip(seq, seq[1:])]


def main():
    cases = [
        ((0,), (4,), (1, 0, 3)),
        ((2, 1), (5, 3), (1, 2, 2)),
        ((2, 1, 0), (5, 3, 1), (2, 2, 2)),
        ((2, 1, 1), (4, 4, 2), (0, 2, 2, 2)),
        ((2, 1, 0, 0), (4, 3, 2, 1), (2, 1, 2, 2)),
        ((0, 0, 0), (4, 2, 1), (2, 2, 3)),
        ((1, 1), (1, 1), (0, 0)),
        ((1, 0), (2, 1), (2,)),
        ((1, 0), (1, 0), ()),
    ]
    cuts = pieces = interior = 0
    for mu, lam, nu in cases:
        base = sorted(patterns(mu, lam, nu))
        assert base
        interior += max(0, len(base) - 2)
        for k in range(1, 5):
            actual = patterns(scale(mu, k), scale(lam, k), scale(nu, k))
            for g in base:
                target = tuple(scale(row, k) for row in g)
                hist = Counter()
                for a in actual:
                    if a < target:
                        p = next((i, j) for i, row in enumerate(a)
                                 for j, x in enumerate(row) if x != target[i][j])
                        hist[p] += 1
                rhs = 1
                for i in range(1, len(g) - 1):
                    for j in range(len(mu)):
                        n = gate_coefficient(target[i - 1], target[i], scale(lam, k),
                                             scale(nu[i - 1:], k), j)
                        assert n == hist[i, j], (g, k, i, j, n, hist)
                        rhs += n
                        pieces += 1
                assert rhs == sum(a <= target for a in actual)
                cuts += 1
    print("Shapes/contents:", len(cases))
    print("Strictly interior base cuts:", interior)
    print("Stretched cuts checked:", cuts)
    print("First-difference determinant coefficients checked:", pieces)
    # Check shift/inclusion-exclusion independently.
    checks = 0
    for rows in product(range(4), repeat=2):
        for cols in compositions(sum(rows), (6, 6, 6)):
            for lo in product(range(2), repeat=2):
                for hi in product(range(3), repeat=2):
                    assert bounded_ordinary(rows, cols, lo, hi) == bounded_direct(rows, cols, lo, hi)
                    checks += 1
    print("Bounded-table inclusion-exclusion checks:", checks)
    # A genuinely interior cut, not an endpoint; check a finite stretch sequence.
    mu, lam, nu = cases[1]
    base = sorted(patterns(mu, lam, nu))
    print("Two-row illustrative base patterns:", len(base))
    g = base[len(base) // 2]
    assert base[0] < g < base[-1]
    vals = [sum(a <= tuple(scale(row, k) for row in g)
                for a in patterns(scale(mu, k), scale(lam, k), scale(nu, k)))
            for k in range(9)]
    print("Interior cut:", g)
    print("Stretch k=0..8:", vals)
    d = (len(nu) - 1) * (len(mu) - 1)
    rem = vals
    for _ in range(d + 1):
        rem = differences(rem)
    assert not any(rem)
    print("Finite difference check, order", d + 1, ":", rem)
    print("PASS (finite checks only)")


if __name__ == "__main__":
    main()
```
