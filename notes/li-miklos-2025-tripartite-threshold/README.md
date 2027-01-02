---
title: "The sharp asymptotic degree interval for balanced tripartite 3-uniform hypergraphs"
date: "2 January 2027"
---

# Abstract

We prove both assertions of Conjecture 1 of Li and Miklós
[1, p. 16] on balanced tripartite $3$-uniform hypergraph degree
sequences. Their predicted interval threshold is the unique number
$c\in(0,1)$ satisfying $(1+c)^3=27c^2$, approximately $0.278066$.
More quantitatively, for every positive integer $n$, three lists of
$n$ nonnegative integers with identical sums and every entry in
$[cn^2+3,(1-c)n^2-3]$ have a simultaneous realization by a simple
tripartite hypergraph. Hence the sufficient part of the conjecture
holds with $n_0=\lceil\sqrt{3/\varepsilon}\rceil$. The sharpness part
follows by making explicit the high-versus-low degree obstruction
suggested by the authors' equation (5).

The sufficient result uses a two-type fractional kernel at the exact
algebraic threshold, averages over products of equal intervals to
obtain a finite tensor of fractional edge indicators, and then rounds
these indicators while preserving the total edge count. The rounding
changes each degree by strictly less than three. The resulting degree
lists majorize the prescribed ones, allowing balancing hinge flips
within the parts.

This is an AI-assisted mathematical research note, not an externally
peer-reviewed paper or a claim of absolute priority. The all-parameter
conclusions are proved analytically. The companion standard-library
Python verifier gives independent exact rational illustrations and
does not replace the proof.

# 1. Statement and scope

Let $A,B,C$ be three disjoint vertex classes, each of cardinality $n$.
Every allowed edge consists of one vertex from each of the three
classes. We require simplicity: an allowed triple can be used at
most once. The degree of a vertex counts its incident edges.
Given lists
$$
D_A=(d_{A,1},\ldots,d_{A,n}),\quad
D_B=(d_{B,1},\ldots,d_{B,n}),\quad
D_C=(d_{C,1},\ldots,d_{C,n})
$$
of nonnegative integers, the degree-sequence problem is to realize
these lists simultaneously. Equal sums in the three lists are
necessary, because each edge contributes one to each of the sums.
Write $M$ for that common sum.

Li and Miklós [1, Theorem 3.1] prove realizability for all equal-sum
lists on $n+n+n$ vertices with every entry in
$[(2/7)n^2,(5/7)n^2]$. Their Conjecture 1 asks for the
following stronger asymptotic statement, with $c$ defined in
[1, equations (5)--(6)]:

- For every $\varepsilon>0$, all sufficiently large $n$ admit
  realizations of every equal-sum triple of lists whose entries
  lie in $[(c+\varepsilon)n^2,(1-c-\varepsilon)n^2]$.
- For every $\varepsilon>0$ and every sufficiently large $n$,
  some equal-sum triple of lists with entries in
  $[(c-\varepsilon)n^2,(1-c+\varepsilon)n^2]$ is not realizable.

Here $c$ is determined by a double root of
$$
z^3-(1+c)z+2c=0.
$$
Equivalently,
$$
(1+c)^3=27c^2,\qquad c\in(0,1).
$$

**Theorem 1.** For every positive integer $n$, every triple of
equal-sum lists of nonnegative integers on $n+n+n$ vertices is
realizable as a simple tripartite $3$-uniform hypergraph if each
degree satisfies
$$
cn^2+3\leq d_{P,i}\leq(1-c)n^2-3\qquad
(P\in\{A,B,C\},\ 1\leq i\leq n).
$$
In particular the sufficient assertion of Conjecture 1 follows
for $n\geq\lceil\sqrt{3/\varepsilon}\rceil$.

**Theorem 2.** For any $\varepsilon>0$, for all sufficiently large
$n$ there are equal-sum lists on $n+n+n$ vertices with degrees in
$[(c-\varepsilon)n^2,(1-c+\varepsilon)n^2]$ that are not
realizable.

Together these prove both assertions of Conjecture 1. Our claim
does not remove the additive three in the finite-size sufficient
interval. Conjectures 2 and 3 of the same paper address other settings
and are not claimed here.

For context, [1, Lemma 2.1(2) and Theorem 2.2(2)] already develop
the hinge-flip and least-balanced reduction that we use at the
end of the construction. The underlying obstruction for Theorem 2 is
already motivated in [1, equations (3) and (5)]. The earlier
half-density sufficient case with $n$ even is [1, Observation 5].
The new sufficient argument below avoids the integer-block casework
of the proof of [1, Theorem 3.1] by separating fractional feasibility,
rounding with bounded degree error, and balancing.

# 2. The algebraic threshold

For positive $t$ define
$$
f_t(z)=z^3-(1+t)z+2t,\qquad Q(t)=\frac{(1+t)^3}{t^2}.
$$
The function $Q$ is strictly decreasing for $0<t<1$, as
its logarithmic derivative is
$$
\frac{3}{1+t}-\frac2t=\frac{t-2}{t(1+t)}<0 .
$$
Since $Q(1/4)>27$ and $Q(2/7)<27$, there is a unique $c$ in
$(0,1)$ with $Q(c)=27$, and
$$
\frac14<c<\frac27<\frac12 .
$$
Let $z_*=\sqrt{(1+c)/3}$. The defining equation yields
$z_*^3=c$, and we have
$$
\frac12<z_*<1,\qquad
f_c(z)=(z-z_*)^2(z+2z_*) .
$$
In particular $f_c(z)\geq0$ for every $z\geq0$.
This proves the equivalence with the double-root definition:
$f_c'(z_*)=0$ and $f_c(z_*)=0$. Conversely, if $f_t$ has a double
root for $0<t<1$, its derivative equation gives a real root
of magnitude $\sqrt{(1+t)/3}$; the double-root equation then
forces its cube to be $t>0$, so the root is positive
and $(1+t)^3=27t^2$.

# 3. A fractional construction at the threshold

We first build a bounded measurable kernel on three copies of the
unit interval with two prescribed marginal degree levels.
For any given $0<z<1$, call the points of $[0,z)$ high and
the other points low. We seek a symmetric function $W$ on
$[0,1]^3$ with values in $[0,1]$, constant on each of the
eight high/low blocks. Its one-variable marginal, obtained by
integrating over the other two variables, should be
$$
D(x)=\begin{cases}
1-c & 0\leq x<z,\\
c & z\leq x\leq1 .
\end{cases}
$$
Symmetry means this is the marginal in all three parts.

**Lemma 3.** Such a kernel exists for every $z\in(0,1)$.

*Proof.* First assume $1/2\leq z<1$ and put $w=1-z$.
For $j=0,1,2,3$, let $p_j$ be the value of $W$ on a block
containing exactly $j$ high coordinates. Set
$$
p_1=0,\qquad p_2=\min\{1,c/z^2\},
$$
$$
p_0=\frac{c-z^2p_2}{w^2},\qquad
p_3=\frac{1-c-2zwp_2}{z^2}.
$$
These definitions give the required marginal values directly:
$$
\begin{aligned}
d_{\mathrm{high}}&=z^2p_3+2zwp_2+w^2p_1=1-c,\\
d_{\mathrm{low}}&=z^2p_2+2zwp_1+w^2p_0=c .
\end{aligned}
$$
We verify that all four probabilities lie in $[0,1]$.

The values $p_1,p_2$ clearly do. Also $p_0\geq0$ by the choice
of $p_2$. If $p_2=c/z^2$, then $p_0=0$.
Otherwise $p_2=1$, and $p_0\leq1$ is equivalent to
$c\leq z^2+w^2$, which holds since $c<1/2$ and
$z^2+w^2\geq1/2$.

For $p_3$, note that $2zwp_2\leq2zw\leq1/2<1-c$,
so $p_3\geq0$. If $p_2=1$, then $p_3\leq1$ is equivalent to
$$
1-c\leq z^2+2zw=2z-z^2 .
$$
The right hand side is at least $3/4$ for $z\in[1/2,1]$,
and $c>1/4$. If $p_2=c/z^2$, then the needed inequality is
$$
1-c\leq z^2+\frac{2wc}{z}.
$$
Multiplication by $z>0$ gives exactly $f_c(z)\geq0$,
already proved in Section 2.

This settles $z\geq1/2$. If $0<z<1/2$, apply the construction
to the parameter $1-z$ and exchange the high and low labels in
each part while replacing the kernel by its complement $1-W$.
The original low fraction is $z$ and its marginal is $c$,
so after complementation and relabeling this is the new high
class and has marginal $1-c$; the new low class has marginal $c$.
Equivalently the new probability on a block with $j$ highs is
$1-p_{3-j}$, with the old probabilities evaluated at $1-z$.
Thus the required kernel exists. 

## 3.1. Passing to a finite fractional edge tensor

Suppose now that the hypotheses of Theorem 1 hold. The common sum
$M$ satisfies
$$
cn^3+3n\leq M\leq(1-c)n^3-3n .
$$
In particular
$$
z=\frac{M/n^3-c}{1-2c}
$$
lies strictly between zero and one. If the sufficient interval
contains no integers, the theorem is vacuous and there is nothing
to construct.

Divide each copy of $[0,1]$ into $n$ equal intervals $I_i$ in
increasing order; their endpoints are immaterial. For each allowed
triple of indices define
$$
x_{ijk}=n^3\int_{I_i\times I_j\times I_k}W .
$$
The integrals are ordinary Lebesgue integrals of a bounded step
function. Every $x_{ijk}\in[0,1]$. Their total is exactly $M$:
indeed, integrating any one-variable marginal gives
$$
\sum_{i,j,k}x_{ijk}
=n^3\big(z(1-c)+(1-z)c\big)=M.
$$
The fractional degree for index $i$ in the first part is
$$
\sum_{j,k}x_{ijk}=n^3\int_{I_i}D(x)\,dx,
$$
and symmetry gives the identical degree list in the other parts.

Let $r=\lfloor nz\rfloor$. The first $r$ intervals lie entirely
in the high class except for endpoints, and the last intervals
after the high/low boundary lie entirely in the low class. If
$nz$ is not integral, the single interval $I_{r+1}$ is mixed.
Thus every fractional degree list contains $r$ entries
$(1-c)n^2$ and $n-r-1$ entries $cn^2$, with one intermediate
entry, when $nz$ is not integral. If $nz$ is integral, it contains
$r$ high and $n-r$ low entries, without any intermediate.
In either case the total is the integer $M$.

# 4. Exact total rounding with degree error less than three

The construction so far allows fractional edges. We prove a rounding
lemma in a slightly more general setting; this is the classical
Beck--Fiala style of floating-variable argument [2], here with an
extra exact cardinality equation. We give the argument rather than
rely on an unverified rounding assertion.

**Lemma 4.** Given a finite simple $3$-uniform hypergraph of allowed
edges $\mathcal E$ on a finite vertex set $V$, let
$x\in[0,1]^{\mathcal E}$ have integer total $M$. There exists
$y\in\{0,1\}^{\mathcal E}$ such that
$$
\sum_{e\in\mathcal E}y_e=M,\qquad
\left|\sum_{e\ni v}(y_e-x_e)\right|<3
\quad(v\in V).
$$

*Proof.* Start with the total equation
$\sum_e z_e=M$ and one active equation for each vertex $v$,
requiring its current fractional degree to equal its original
value $\sum_{e\ni v}x_e$. Impose the box constraints $0\leq z_e\leq1$.
The feasible set is nonempty because it contains $x$.

Choose an extreme point of this bounded feasible polytope.
Fix every coordinate that is already zero or one at that
point permanently. Write $F$ for the number of remaining
strictly fractional coordinates, and $C$ for the number of active
vertex equations (besides the exact total). The original
equations on the unfixed coordinates are still the equations
satisfied at this point. Because the total remains an integer
and fixed entries are integers, $F=1$ is impossible.
If $F=0$, stop.

For $F>0$, the constraint columns restricted to the $F$
unfixed coordinates must have rank $F$; otherwise a nonzero
vector in their nullspace gives both small positive and negative
perturbations within the box, contradicting extremality.
In particular $F\leq C+1$.

We claim that some active vertex equation has at most three
unfixed variables in its support. Suppose not. Each of the $C$
active rows then has at least four such variables, and each
fractional edge appears in at most three of the active rows
because it has exactly three vertices. Double counting gives
$$
4(F-1)\leq4C\leq3F,
\qquad\text{so}\qquad F\leq4.
$$
Since $F\geq2$, also $C\geq1$. The values $F=2,3$ are impossible
if every active row contains at least four fractional variables.
For $F=4$, both inequalities force $C=3$; every one of the
three active rows contains all four fractional variables.
Restricted to those variables these incidence rows are
all-ones rows, identical to the total equation. Their combined
rank is one, not four, again contradicting extremality. This
proves the claim.

Drop one active vertex equation with at most three remaining
fractional entries. Keep the total equation and all other active
vertex equations, as well as all fixed coordinates. The previous
point remains feasible. Choose a new extreme point and repeat.
Every iteration with remaining fractional entries drops an
equation, so this process terminates after finitely many iterations
with a binary vector $y$. In particular if no vertex equations
are active, the rank condition permits at most one fractional
entry, which is ruled out by the integer total.

For a vertex whose constraint is never dropped the final degree
error is zero. At the moment that a vertex equation is dropped,
its degree still equals its original prescribed fractional degree,
and only the at most three unfixed variables can subsequently
affect it. Each of these is strictly between zero and one at that
moment and finishes in $\{0,1\}$; its change has absolute value
strictly less than one. Hence the final degree error of a dropped
vertex has absolute value strictly less than three.
The total equation is never dropped. This proves the lemma.

The role of exact total is important here. A generic bounded
degree-discrepancy estimate by itself would not necessarily
preserve the sum $M$, which is needed for the next step.

# 5. From the rounded degree lists to the prescribed lists

Apply Lemma 4 with $\mathcal E=A\times B\times C$ to the fractional
tensor of Section 3.1. The binary vector $y$ is the edge indicator
of a simple tripartite hypergraph with exactly $M$ edges. Each
vertex of a full high interval has rounded degree strictly greater
than $(1-c)n^2-3$, and each vertex of a full low interval has
rounded degree strictly less than $cn^2+3$.

Consider one part. Let $a_1,\ldots,a_n$ be its actual rounded
degrees in nonincreasing order and let $b_1,\ldots,b_n$ be its
prescribed degrees in nonincreasing order. We claim that
$$
\sum_{i=1}^{j}a_i\geq\sum_{i=1}^{j}b_i
\quad(1\leq j\leq n),\qquad
\sum_{i=1}^{n}a_i=\sum_{i=1}^{n}b_i=M .
$$
This is the standard majorization relation.

For $j\leq r$ there are at least $j$ rounded high vertices
each of degree greater than the maximum prescribed degree.
The sum of the $j$ largest actual degrees is thus at least
the corresponding prescribed prefix sum. For $j\geq r+1$,
there are at least $n-j$ rounded low vertices each of degree
less than the minimum prescribed degree. The sum of the $n-j$
smallest actual degrees is therefore at most the corresponding
prescribed suffix sum. Subtracting this inequality from the
common total $M$ gives the desired prefix inequality. When
$n z$ is an integer the same argument works, since there are
$n-r$ low vertices instead of $n-r-1$. Cases with an empty
prefix or suffix require no additional inequality.
The claim holds separately for all three parts.

For completeness, we recall why this majorization is sufficient
by the balancing hinge operations of [1, Lemma 2.1(2)].
If two vertices in the same part have degrees $a_i>a_j$,
some pair of vertices in the other two parts is adjacent
to the first vertex in an edge but not to the second vertex.
Otherwise the incident-pair set of the first vertex would be
a subset of that of the second, contradicting the degree
inequality. Replace that edge by the triple containing the
second vertex and the same other pair. This decreases $a_i$ by
one, increases $a_j$ by one, and changes no other degrees.
It preserves simplicity because the new triple was absent.

Initially order the actual vertices by their degrees, assigning
the target lists in the indicated nonincreasing order. Suppose
the current degree list $a$ in that fixed order differs from $b$
but has the displayed prefix inequalities and the same total.
At the first mismatch $i$ we have $a_i>b_i$, since all earlier
degrees agree and the prefix difference is nonnegative.
There must be a later deficit by equality of the totals;
choose the first index $j>i$ with $a_j<b_j$. The target
list is nonincreasing, so
$$
a_i>b_i\geq b_j>a_j,
$$
and the two degrees differ by at least two. The hinge
transfer of one unit from $i$ to $j$ is possible.
All prefixes from $i$ through $j-1$ had difference at least
one (there are no negative coordinate differences between
$i$ and $j$), so subtracting one on these prefixes preserves
majorization. Prefixes outside this range are unchanged.
This operation decreases the integer distance
$\sum_i|a_i-b_i|$ by two. Thus finitely many such transfers
reach $b$. We do not need to re-sort after each transfer;
the fixed target order and the preserved prefix inequalities
suffice.

Perform these transfers within each of the three parts in
turn. Transfers in one part do not change the degrees in
the other two, so the previously established realizations
of their lists are preserved. Relabeling vertices within a
part if necessary realizes the original ordering of each
prescribed list. This proves Theorem 1.

To deduce the first assertion of Conjecture 1, fix
$\varepsilon>0$ and take $n\geq\lceil\sqrt{3/\varepsilon}\rceil$.
Then $\varepsilon n^2\geq3$, hence the conjectured sufficient
interval is a subset of the interval in Theorem 1. This holds
also when either interval is empty, in which case the statement
is vacuous.

# 6. Sharpness and the lower assertion

There is a simple incidence obstruction, already suggested by
the high/low construction and equation (3) in [1].
Suppose a simple tripartite hypergraph on $n+n+n$ vertices
has exactly $x$ vertices of degree $H$ and $n-x$ vertices of
degree $L$ in each part. Call those of the first listed group
high and the others low. Its total number of high endpoint
incidences is $3xH$, and low endpoint incidences total
$3(n-x)L$.

There are at most $x^3$ edges containing three high endpoints,
since all their allowed triples are distinct. Every remaining
edge contains at most two high endpoints and at least one
low endpoint. Thus its high incidences are no greater than
twice its low incidences. Summing yields the necessary condition
$$
3xH\leq3x^3+6(n-x)L,
\qquad\text{or}\qquad
xH\leq x^3+2(n-x)L.
$$
The cubic in [1, equation (5)] is precisely the limiting
equality in this inequality for the symmetric endpoint
densities.

Fix $\varepsilon>0$ and choose a real number $t$ strictly between
$\max\{0,c-\varepsilon\}$ and $c$. At the positive double root
$z_*$ of $f_c$, we have
$$
f_t(z_*)=f_c(z_*)+(t-c)(2-z_*)=(t-c)(2-z_*)<0.
$$
For each positive integer $n$, set
$$
x_n=\lfloor z_* n\rfloor,\quad
L_n=\lceil t n^2\rceil,\quad H_n=n^2-L_n.
$$
For all sufficiently large $n$ we have $0<x_n<n$ and
$0\leq L_n\leq H_n\leq n^2$. Use in each of the three parts
the identical list consisting of $x_n$ entries $H_n$ and
$n-x_n$ entries $L_n$. The three sums are equal by construction.
The normalized degree limits are $t$ and $1-t$, strictly
inside the desired wider interval
$[c-\varepsilon,1-c+\varepsilon]$, since $t>c-\varepsilon$
and $t<c<1/2$. Therefore all entries of the lists satisfy
the required degree bounds for every sufficiently large $n$.

On the other hand
$$
\begin{aligned}
\lim_{n\to\infty}\frac{x_nH_n-x_n^3-2(n-x_n)L_n}{n^3}
 &=z_*(1-t)-z_*^3-2(1-z_*)t\\
 &=-f_t(z_*)>0 .
\end{aligned}
$$
The necessary incidence inequality fails for every sufficiently
large $n$, so none of these lists can be realized.

This proves Theorem 2 for the full quantifiers in the source
conjecture, rather than only for a subsequence of part sizes.
The obstruction and double-root prediction are credited to the
original paper; the main new contribution is sufficiency
at the same constant, established above through fractional
feasibility and exact rounding.

# 7. Context and references

The general problem of deciding realizability of tripartite
$3$-uniform degree sequences is NP-complete; the earlier work
[3, Theorems 3 and 10] gives a polynomial-time decision and
construction algorithm when one of the three lists is almost
regular. The equal-sum interval in Theorem 1 does not impose such
an almost-regularity assumption. The ordinary, nonpartite
hypergraphicality dichotomy [4] and the further sparse
$t$-uniform hypergraphicality dichotomy [5] concern different
degree-sequence domains without the three prescribed parts.
We do not attribute a solution of those problems to this note.

Our proof is constructive as an existence procedure involving
finite polytopes and hinge transfers, but we do not make a
running-time or complexity novelty claim. Bounded searches of
current academic and public repository sources through
2 January 2027 did not identify an earlier same-scope solution
of the tripartite threshold conjecture; this is a limited
priority check.

[1] R. Li and I. Miklós, *Dense, irregular, yet always-graphic
3-uniform hypergraph degree sequences*, Discrete Mathematics
348(9) (2025), 114498.
[DOI](https://doi.org/10.1016/j.disc.2025.114498).
[Final publisher PDF at the authors' institutional archive](https://eprints.sztaki.hu/10899/1/Li_1_36073445_ny.pdf),
Lemma 2.1 and Theorem 2.2, pp. 3--4; Theorem 3.1, p. 7;
equation (3), p. 11; equations (5)--(6), p. 15;
Conjecture 1 and Observation 5, p. 16.

[2] J. Beck and T. Fiala, *"Integer-making" theorems*, Discrete
Applied Mathematics 3(1) (1981), 1--8.
[DOI](https://doi.org/10.1016/0166-218X(81)90022-6).
Classical floating-variable bounded-incidence rounding framework.

[3] A. Hubai, T. R. Mezei, F. Béres, A. Benczúr and I. Miklós,
*Constructing and sampling partite, 3-uniform hypergraphs with
given degree sequence*, PLOS ONE 19(5) (2024), e0303155.
[DOI](https://doi.org/10.1371/journal.pone.0303155).
Theorems 3 and 10.

[4] S. Logsdon, A. Maheshwari, I. Miklós and A. Zhang,
*A dichotomy theorem on the complexity of 3-uniform hypergraphic
degree sequence graphicality*,
[arXiv:2411.19049v1](https://arxiv.org/abs/2411.19049v1), 2024.

[5] I. Miklós, M. Ruszinkó and B. Zavalnij,
*A complete dichotomy theorem on the sparse t-Uniform
Hypergraphicality Problem*,
[arXiv:2512.15356](https://arxiv.org/abs/2512.15356), 2025
preprint; the subsequent journal article is indexed in
Discrete Mathematics 350(2), 115435.

# Appendix A. Exact rational illustration

The verifier below first isolates the constant $c$ between
the rationals $0.278065$ and $0.278067$ by the discriminant
equation. It checks the fractional block identities at $999$
rational values of $z$ using $t=7/25>c$ in place of $c$.
The same formulas are valid for this rational $t$, as the
cubic is nonnegative by
$f_t(z)=f_c(z)+(t-c)(2-z)$ for $0\leq z\leq1$.

For a small finite tensor it calculates the fractional
edge indicators exactly using the high proportion in each
of its equal intervals. Instead of an external linear-programming
solver, the floating-variable routine uses rational reduced
row echelon form on the active incidence rows and the exact
total equation. When a nonzero null vector exists, it moves
along it until a fractional coordinate becomes integral; otherwise
the restricted rows have full column rank, so one active degree
row with at most three remaining fractional coordinates is
dropped, exactly as in Lemma 4. This realizes the rounding
procedure with all intermediate arithmetic rational. It also
illustrates majorization and balancing hinges for five choices
of $(n,M)$ and distinct prescribed list distributions, and
checks three explicit high/low capacity obstructions using
$t=277/1000<c$ and $z=653/1000$.

These are finite illustrative tests of the analytic argument,
not an exhaustive verification over all $n$ or a proof by
numerical approximation. The program is supplied as
`verify.py` and uses only the Python 3 standard library.

```python
#!/usr/bin/env python3
"""Exact rational illustrations of the analytic construction."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor


def cubic(t, z):
    return z**3 - (1 + t) * z + 2 * t


def discriminant_equation(t):
    return (1 + t)**3 - 27 * t**2


def block_probs(t, z):
    assert Q(1, 4) <= t < Q(1, 2) and 0 < z < 1
    if z < Q(1, 2):
        return tuple(1 - p for p in reversed(block_probs(t, 1 - z)))
    w = 1 - z
    p2 = min(Q(1), t / z**2)
    p = ((t - z**2 * p2) / w**2, Q(0), p2,
         (1 - t - 2 * z * w * p2) / z**2)
    assert all(0 <= x <= 1 for x in p)
    assert z**2 * p[3] + 2 * z * w * p[2] + w**2 * p[1] == 1 - t
    assert z**2 * p[2] + 2 * z * w * p[1] + w**2 * p[0] == t
    return p


def degrees(n, values):
    d = [[Q(0)] * n for _ in range(3)]
    for e, x in values.items():
        for k, v in enumerate(e):
            d[k][v] += x
    return d


def fractional_edges(n, M, t):
    z = (Q(M, n**3) - t) / (1 - 2 * t)
    p = block_probs(t, z)
    f = [min(Q(1), max(Q(0), n * z - i)) for i in range(n)]
    x = {}
    for e in product(range(n), repeat=3):
        v = Q(0)
        for bits in product((0, 1), repeat=3):
            w = Q(1)
            for j, a in enumerate(e):
                w *= f[a] if bits[j] else 1 - f[a]
            v += w * p[sum(bits)]
        assert 0 <= v <= 1
        x[e] = v
    assert sum(x.values()) == M
    d = degrees(n, x)
    assert d == [[n*n*(t+(1-2*t)*s) for s in f] for _ in range(3)]
    return x


def null_direction(A, F):
    # Exact RREF; produce one null vector or certify full column rank.
    A = [[Q(v) for v in row] for row in A]
    pivots = []
    k = 0
    for j in range(F):
        r = next((i for i in range(k, len(A)) if A[i][j]), None)
        if r is None:
            continue
        A[k], A[r] = A[r], A[k]
        q = A[k][j]
        A[k] = [v / q for v in A[k]]
        for i in range(len(A)):
            if i != k and A[i][j]:
                q = A[i][j]
                A[i] = [v - q*w for v, w in zip(A[i], A[k])]
        pivots.append(j)
        k += 1
        if k == len(A):
            break
    if len(pivots) == F:
        return None
    j = next(i for i in range(F) if i not in pivots)
    v = [Q(0)] * F
    v[j] = 1
    for i, p in enumerate(pivots):
        v[p] = -A[i][j]
    return v


def round_tensor(n, values):
    # Exact floating-variable implementation of the rounding lemma.
    x = dict(values)
    target = degrees(n, x)
    total = sum(x.values())
    assert total.denominator == 1
    active = [(k, v) for k in range(3) for v in range(n)]
    moves = drops = 0
    while True:
        F = [e for e in x if 0 < x[e] < 1]
        if not F:
            break
        assert len(F) >= 2
        A = [[1]*len(F)] + [[int(e[k] == v) for e in F]
                            for k, v in active]
        d = null_direction(A, len(F))
        if d is None:
            i = next(i for i, row in enumerate(A[1:]) if sum(row) <= 3)
            active.pop(i)
            drops += 1
            continue
        assert all(sum(v*w for v, w in zip(row, d)) == 0 for row in A)
        a = min((1-x[e])/v if v>0 else -x[e]/v
                for e, v in zip(F, d) if v)
        assert a > 0
        for e, v in zip(F, d):
            x[e] += a * v
            assert 0 <= x[e] <= 1
        assert any(x[e] in (0, 1) for e in F)
        moves += 1
    assert all(v in (0, 1) for v in x.values()) and sum(x.values()) == total
    rounded = degrees(n, x)
    error = max(abs(rounded[k][v]-target[k][v])
                for k in range(3) for v in range(n))
    assert error < 3
    return {e for e, v in x.items() if v == 1}, error, moves, drops


def make_target(n, M, lo, hi, kind):
    if kind == 0:
        # Least balanced permitted list.
        q, r = divmod(M - n*lo, hi-lo)
        a = [hi]*q + ([lo+r] if r else [])
        a += [lo]*(n-len(a))
    elif kind == 1:
        q, r = divmod(M, n)
        a = [q+1]*r + [q]*(n-r)
    else:
        # A different intermediate target by balancing the extreme.
        a = make_target(n, M, lo, hi, 0)
        if a[0] - a[-1] >= 2:
            a[0] -= 1
            a[-1] += 1
    assert len(a) == n and sum(a) == M and all(lo <= d <= hi for d in a)
    return sorted(a, reverse=True)


def hinge_to_targets(n, edges, targets):
    E = set(edges)
    flips = 0
    for k in range(3):
        a = [sum(e[k] == i for e in E) for i in range(n)]
        order = sorted(range(n), key=lambda i: (-a[i], i))
        a = [a[i] for i in order]
        b = targets[k]
        assert sum(a) == sum(b)
        assert all(sum(a[:i]) >= sum(b[:i]) for i in range(n+1))
        while a != b:
            i = next(i for i in range(n) if a[i] != b[i])
            assert a[i] > b[i]
            j = next(j for j in range(i+1, n) if a[j] < b[j])
            assert a[i] - a[j] >= 2
            for e in sorted(E):
                if e[k] != order[i]:
                    continue
                f = list(e)
                f[k] = order[j]
                f = tuple(f)
                if f not in E:
                    E.remove(e)
                    E.add(f)
                    break
            else:
                raise AssertionError("missing balancing hinge")
            a[i] -= 1
            a[j] += 1
            flips += 1
            assert all(sum(a[:r]) >= sum(b[:r]) for r in range(n+1))
    for k in range(3):
        assert sorted((sum(e[k] == i for e in E) for i in range(n)),
                      reverse=True) == targets[k]
    assert len(E) == len(edges)
    return flips


def main():
    lo, hi = Q(278065, 10**6), Q(278067, 10**6)
    assert discriminant_equation(lo) > 0 > discriminant_equation(hi)
    assert Q(1, 4) < lo < hi < Q(2, 7)
    print("Root isolated between", lo, "and", hi)
    t = Q(7, 25)  # Exact rational above c.
    assert t > hi
    count = 0
    for j in range(1, 1000):
        z = Q(j, 1000)
        assert cubic(t, z) > 0
        p = block_probs(t, z)
        w = 1 - z
        assert z*z*p[3]+2*z*w*p[2]+w*w*p[1] == 1-t
        assert z*z*p[2]+2*z*w*p[1]+w*w*p[0] == t
        count += 1
    print("Exact fractional block checks:", count)
    for n, M in [(3, 11), (3, 16), (4, 21), (4, 42),
                 (5, 54), (5, 61), (5, 69), (6, 89), (6, 119)]:
        x = fractional_edges(n, M, t)
        E, err, moves, drops = round_tensor(n, x)
        assert len(E) == M
        L, H = ceil(t*n*n+3), floor((1-t)*n*n-3)
        if L < H and n*L <= M <= n*H:
            targets = [make_target(n, M, L, H, i) for i in range(3)]
            flips = hinge_to_targets(n, E, targets)
            print(f"n={n} M={M}: rounding error={err}, "
                  f"moves={moves}, drops={drops}, hinges={flips}")
        else:
            print(f"n={n} M={M}: rounding error={err}, "
                  f"moves={moves}, drops={drops}")
    t = Q(277, 1000)
    z = Q(653, 1000)
    assert t < lo and cubic(t, z) < 0
    for n in [1000, 10000, 100000]:
        x = floor(z*n)
        L = ceil(t*n*n)
        H = n*n-L
        assert x*H-x**3-2*(n-x)*L > 0
        print(f"Non-graphic example n={n}: high count={x}, "
              f"capacity deficit={x*H-x**3-2*(n-x)*L}")
    print("All finite illustrative checks passed (exact arithmetic).")


if __name__ == "__main__":
    main()
```
