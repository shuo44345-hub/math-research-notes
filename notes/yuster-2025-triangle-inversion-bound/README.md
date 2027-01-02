---
title: "A source-subtournament improvement for triangle inversions"
---

# Abstract

A tournament is an abstract orientation of a complete graph. Let
$\operatorname{inv}_3(n)$ be the maximum, over all $n$-vertex
tournaments, of the minimum number of subset inversions of size
at most three required to obtain a transitive tournament. Yuster's
Conjecture 1.2 (Journal of Graph Theory, 2025) predicts leading
constant $1/12$. We prove the strict improvement

$$
\limsup_{n\to\infty}\frac{\operatorname{inv}_3(n)}{n^2}
\leq \frac{32887}{331776}
=0.099124107831790\ldots,
$$

from the earlier bound $257/2592=0.099151234567901\ldots$.
The gain is exactly $1/36864$. We weight Yuster's local
orthogonal-permutation construction by the density of induced
nine-vertex tournaments with a source. An exhaustive, exact
integer certificate for the $6880$ isomorphism classes of such
tournaments gives a stronger local packing bound, and a degree
moment inequality gives a positive uniform density of this
class in every large tournament. The conversion to an asymptotic
bound uses the established Haxell--Rödl fractional-packing
theorem and Yuster's four-cycle finishing argument.
This is a partial result on the first assertion of Conjecture 1.2,
not a proof of the conjectured constant or an extremizer
classification.

# 1. Setting and previous bound

For a tournament $T$ and a subset $S$ of its vertices, inverting
$S$ reverses every arc whose two endpoints lie in $S$. A family of
subsets of size at most $k$ is $k$-decycling if its inversions turn
$T$ into a transitive tournament, i.e. the arcs all point consistently
with a total order. Write $\operatorname{inv}_k(T)$ for the minimum
size of such a family and

$$
\operatorname{inv}_k(n)=
\max_{|V(T)|=n}\operatorname{inv}_k(T).
$$

Only $k=3$ is considered here. For a rank map
$\pi:V(T)\to\{0,\ldots,n-1\}$, let $G(T,\pi)$ be the undirected
graph of arcs pointing backward in the order $\pi$. Reversing
exactly those arcs yields a transitive tournament. The forward
graph in Yuster's convention is $G(T,\pi^{\mathrm{rev}})$, where
$\pi^{\mathrm{rev}}(v)=n-1-\pi(v)$. Thus every packing statement
can be translated by reversing the rank maps.

For an undirected graph $G$, let $\nu_3(G)$ be the maximum
number of pairwise edge-disjoint triangles. A fractional triangle
packing assigns a nonnegative weight to each triangle, with
total weight on any one edge at most one. Its maximum total
weight is denoted by $\nu_3^*(G)$.

Yuster's published first assertion of Conjecture 1.2 [1] is

$$
\operatorname{inv}_3(n)=(1+o(1))\frac{n^2}{12}.
$$

His Proposition 1.1 already establishes this asymptotic
behavior for a random tournament, with probability tending
to one. Theorem 1.3 gives the universal upper bound

$$
\operatorname{inv}_3(n)\leq
\left(\frac{257}{2592}+o(1)\right)n^2.
$$

We improve this bound, retaining the existing lower bound
$(1+o(1))n^2/12$. The separate assertion of Conjecture 1.2
characterizing the asymptotic extremizers by quasirandomness
is not addressed.

We use one specific established computational result in [1].
For a $q$-vertex tournament $Q$, call a family
$\mathcal P$ of rank maps orthogonal if, for each ordered
pair of distinct vertices and each ordered pair of distinct
ranks, precisely one map in the family sends that vertex
pair to that rank pair. Thus $|\mathcal P|=q(q-1)$.
This is equivalent to Definition 3.5 in [1], which specifies
the increasing rank pairs and allows both orders of the vertex
pair. Define

$$
a_{\mathcal P}(Q)=
\frac{1}{q(q-1)}
\sum_{\pi\in\mathcal P}\nu_3^*(G(Q,\pi)).
$$

Table 2 of [1], together with the construction of orthogonal
families and the computation preceding it, establishes that
for $q=9$ every tournament $Q$ has an orthogonal family with

$$
a_{\mathcal P}(Q)\geq \zeta_0=\frac{67}{18}.
$$

The earlier Corollary 3.11 takes the minimum local average
over all $Q$; its resulting asymptotic coefficient is

$$
\frac18-\frac{\zeta_0}{2q(q-1)}
=\frac18-\frac{67}{2592}
=\frac{257}{2592}.
$$

We use this general local assertion as a prior theorem.
We do not independently repeat the full nine-vertex
tournament computation from [1]. Instead we give an
independent exhaustive certificate for a special class, then
prove a weighted version of the finite-to-asymptotic
argument to use the guaranteed density of that class.

# 2. A stronger local bound for tournaments with a source

A source in a tournament is a vertex all of whose incident
arcs point outwards. A tournament on at least two vertices
has at most one source.

**Proposition 1 (finite certificate).**
For every nine-vertex tournament $Q$ with a source, there
is an orthogonal family $\mathcal P$ of $72$ rank maps such
that

$$
\frac{1}{72}\sum_{\pi\in\mathcal P}\nu_3(G(Q,\pi))
\geq \frac{276}{72}=\frac{23}{6}.
$$

In particular the same statement holds with $\nu_3^*$ in
place of $\nu_3$. The verification below is exhaustive for
the source class, not a random sample of tournaments.

## 2.1. Complete enumeration

Removing the source produces an arbitrary eight-vertex
tournament. Conversely adjoining a source to any eight-vertex
tournament gives a unique nine-vertex isomorphism class, and
two extensions are isomorphic if and only if their
eight-vertex remainders are isomorphic.

For each $m=1,\ldots,8$ we generate the tournament classes
inductively. On the labeled set $\{0,\ldots,m-1\}$, encode
a tournament by a mask on the lexicographically ordered pairs
$(i,j)$ with $i<j$; a bit is one exactly when the arc is
$j\to i$. Use the same convention when representing the
extension.

We use an exact isomorphism-invariant canonicalization.
Starting with vertex colors equal to their outdegrees,
repeatedly refine a color by the tuple consisting of its
previous color and its outneighbor counts in each existing
color class, listed in increasing color order. The distinct
tuples are assigned new consecutive colors in lexicographic
order. Refinement never merges classes. If the number of
classes does not increase, stop. The final ordered color
classes are invariant under isomorphisms. Consider all
permutations of the vertices *within each* color class,
concatenate the resulting lists in increasing color order,
and compute the orientation mask in that relabeling.
The minimum of these masks is the canonical representative.

Two isomorphic tournaments have equal canonical masks,
because an isomorphism identifies the refinement colors
and induces a bijection of the candidate relabelings.
Conversely, equal masks give actual relabelings exhibiting
an isomorphism. It is therefore unnecessary to consider
permutations between different final color classes.

Begin with the single one-vertex tournament. From one
representative of each $(m-1)$-vertex class generate all
$2^{m-1}$ choices of arcs incident with a new vertex,
canonicalize, and take the set of distinct masks. Every
$m$-vertex tournament arises: delete any vertex, use an
isomorphism of its remainder to a previously retained
representative, and choose precisely the transported arcs
incident with the new vertex. The canonicalization removes
only isomorphic duplicates. Induction proves completeness
and absence of distinct representatives of one class.

The actual class counts for $m=1,\ldots,8$ are

$$
1,\ 1,\ 2,\ 4,\ 12,\ 56,\ 456,\ 6880.
$$

Each eight-vertex representative is relabeled on
$\{1,\ldots,8\}$ and extended by a source at vertex $0$.
The arcs $0\to i$ correspond to zero bits in our convention.

## 2.2. Exact orthogonal families and integral packings

Identify the nine rank labels with the elements of
$\mathbb F_9=\mathbb F_3[\iota]/(\iota^2+1)$, encoding
$a+b\iota$ by $a+3b$. The polynomial $X^2+1$ has no
root in $\mathbb F_3$, so this is a field.
The $72$ affine bijections are

$$
p_{a,b}(x)=ax+b,\qquad
a\in\mathbb F_9\setminus\{0\},\quad b\in\mathbb F_9.
$$

For any two distinct inputs $u,v$ and distinct prescribed
outputs $c,d$, there is exactly one choice of $(a,b)$:
solve $a=(c-d)/(u-v)$ and $b=c-au$. They therefore form
an orthogonal family. Composing all these maps with any
fixed permutation $s$ of the nine rank labels preserves
this property.

The verifier uses a list of $100$ such fixed postmaps,
recorded explicitly as nine-digit tuples. These are
search candidates, not a restriction on which families
may exist. The verifier checks that every listed family
has exactly the stated pair-rank coverage.

Given a rank map $\pi$ and orientation mask $M$, form
the rank-reversal mask $R_\pi$, with a one on $(i,j)$
if $\pi(i)>\pi(j)$. The bitwise exclusive-or
$M\mathbin{\mathrm{xor}}R_\pi$ is the undirected edge
mask of $G(Q,\pi)$: for an arc given by a one in $M$,
it is backward exactly when the corresponding rank
bit is zero, and conversely for a zero in $M$. This
uses the rank convention from Section 1.

In any resulting undirected graph, enumerate the
$84=\binom93$ possible triangles in increasing
lexicographic order of their three vertices. Keep precisely
the triangles whose three edges are present.
Repeatedly select an active triangle meeting the fewest
active triangles in an edge, counting itself in the
number; break ties by its lexicographic index. Delete
all active triangles sharing an edge with the selected
triangle. The selected triangles are pairwise edge-disjoint
by construction. The verifier additionally checks both
edge containment and absence of overlap at each selection.
This is an integral feasible packing, not an assumption
of optimality or a floating-point optimization.

For a fixed source tournament and a postmap $s$, sum
these certified packing sizes over all $72$ affine maps
composed with $s$. The verifier tests the postmaps in
their recorded order. To give a slightly more informative
certificate, it stops for a tournament at the first
family attaining a total of at least $278$, if there
is one among these candidates; otherwise it uses the
largest total found. It records the minimum achieved
total over all classes. Computation gives:

- $6879$ tournaments have a tested family attaining
  at least $278$;
- the one remaining representative has eight-vertex
  canonical mask $74832341$, and a tested family
  attaining $276$;
- the minimum of the certified totals is $276$.

All $6880$ classes are covered. The program is in
Appendix A and separately supplied as `verify.py`.
It requires only Python 3 integer arithmetic and
standard-library routines. Its actual output is in
`verification.txt`. No external enumeration database,
linear-programming solver, random draw during verification,
or numerical comparison is required.

The integral packings just described prove Proposition 1.
The fact that these lower bounds suffice is independent
of whether any of the greedy packings, or any of the
families, are best possible.

# 3. A weighted local-to-global packing estimate

We give the weighted form of the local averaging
argument, using the orthogonality idea of [1, Section 3].
The proof works directly with fractional triangle packs,
rather than first choosing a family of edge-disjoint
induced tournaments.

**Lemma 2.** Fix $q\geq3$. For each $q$-vertex induced
subtournament $Q=T[X]$ of an $n$-vertex tournament $T$,
suppose there is an orthogonal family $\mathcal P_X$
with $a_{\mathcal P_X}(Q)\geq a_X$. All $a_X$ are
nonnegative. Set

$$
\overline a(T)=\frac{1}{\binom nq}
\sum_{X\in\binom{V(T)}q}a_X.
$$

For some rank order $\pi$ of $V(T)$,

$$
|E(G(T,\pi))|=\frac{n^2}{4}+o(n^2),\qquad
\nu_3^*(G(T,\pi))
\geq\frac{\overline a(T)}{q(q-1)}n^2-o(n^2).
$$

For fixed $q$ the error terms are uniform in $T$ and
in the choices of the families.

**Proof.** For each $X$, choose one such family and
for each of its rank maps choose a fractional triangle
packing achieving its packing number. These choices
are fixed before taking the random ranks. A uniformly
random rank order of $V(T)$ is obtained by attaching
independent continuous uniform keys to its vertices,
with smaller key giving smaller rank. Ties have
probability zero. Write $\sigma_X$ for the rank map
on $X$ induced by the keys.

Call $X$ successful if $\sigma_X\in\mathcal P_X$.
For an unsuccessful $X$ set $W_X=0$; for a successful
one take $W_X$ to be the value of the corresponding
chosen fractional triangle packing. Because the
induced order on $X$ is uniform over $q!$ maps,

$$
\mathbb E W_X =
\frac{1}{q!}\sum_{\sigma\in\mathcal P_X}
\nu_3^*(G(T[X],\sigma))
\geq\frac{a_X}{(q-2)!}.
$$

Set $W=\sum_XW_X$. Each summand is bounded by a
constant depending only on $q$: it is at most
$\binom q2/3$, since the packing consumes three
edges per unit of weight. For disjoint $X,Y$ the
summands are independent. There are at most
$O(n^{2q-1})$ ordered pairs of intersecting
$q$-sets. Hence

$$
\mathbb E W\geq\frac{\binom nq}{(q-2)!}\overline a(T),
\qquad
\operatorname{Var}(W)=O(n^{2q-1}).
$$

For example, Chebyshev's inequality with deviation
$n^{q-1/8}$ shows that, with probability tending
to one,

$$
W\geq\frac{\binom nq}{(q-2)!}\overline a(T)-o(n^q).
$$

We next control edge loads. For an unordered pair
$e=\{u,v\}$ let $N_e$ count successful $q$-sets
containing $e$, and set

$$
D=\frac{\binom{n-2}{q-2}}{(q-2)!}.
$$

Condition on the keys of $u,v$. In each fixed
$q$-set containing them, additionally expose the
unordered set of the other $q-2$ keys. The positions
of $u,v$ within the local rank order are now fixed,
and the assignment of the other keys to their
vertices is uniformly random over $(q-2)!$ possibilities.
By orthogonality exactly one assignment gives a
successful rank map. Consequently, even conditioning
only on the endpoint keys,

$$
\mathbb E(N_e\mid\text{endpoint keys})=D.
$$

For two $q$-sets containing $e$ which share no
additional vertex, the success indicators are
conditionally independent given the endpoint keys.
The number of pairs sharing an additional vertex
is $O(n^{2q-5})$, and the summands are indicators.
Also the conditional mean is constant. It follows
that the unconditional variance is

$$
\operatorname{Var}(N_e)=O(n^{2q-5}).
$$

With the choice $\delta_n=n^{-1/8}$, Chebyshev's
inequality gives

$$
\Pr(N_e>(1+\delta_n)D)=O(n^{-3/4}).
$$

The expected number of such bad pairs is
$O(n^{5/4})$. By Markov's inequality there are
at most $n^{3/2}=o(n^2)$ bad pairs with probability
tending to one. Deterministically, even for a bad
pair we have

$$
N_e\leq\binom{n-2}{q-2}=(q-2)!\,D.
$$

Every local packing for a successful set is a
packing of triangles in the same global graph
$G(T,\pi)$, since the induced order is the restriction
of $\pi$. Add all their weights, divided by $D$.
The result is a nonnegative triangle weighting
of total value $W/D$ and edge load at most $N_e/D$.
Discard every triangle weight touching a bad
pair. This loses at most the sum of their loads,
which is $o(n^2)$ by the deterministic bound just
proved. Every remaining edge load is at most
$1+\delta_n$. Divide the remaining weights by
$1+\delta_n$ to obtain a genuine fractional
triangle packing, of value at least

$$
\begin{aligned}
\frac{W/D-o(n^2)}{1+\delta_n}
&\geq
\frac{\binom nq}{\binom{n-2}{q-2}}\overline a(T)-o(n^2)\\
&=\frac{\overline a(T)}{q(q-1)}n^2-o(n^2).
\end{aligned}
$$

Here the class averages are bounded by $\binom q2/3$,
so the final errors are uniform.

Finally the backward-edge count has mean
$\binom n2/2$, and variance $O(n^3)$, since the
indicators of distinct pairs with disjoint endpoints
are independent. Thus with probability tending to
one it equals $n^2/4+o(n^2)$. The three high-probability
events may be imposed simultaneously. This proves
the lemma. $\square$

# 4. Density of the stronger local class

For an $n$-vertex tournament $T$, denote its outdegrees
by $d^+(v)$, and let $S_9(T)$ count the nine-element
vertex sets inducing a tournament with a source.
The source, if present, is unique. Thus

$$
S_9(T)=\sum_{v\in V(T)}\binom{d^+(v)}8.
$$

The average outdegree is $(n-1)/2$. Uniformly for
integer $0\leq d<n$ we have
$\binom d8=d^8/8!+O(n^7)$; summation gives an
additive $O(n^8)$ error. By convexity of $x^8$,

$$
\begin{aligned}
S_9(T)&\geq
\frac{n}{8!}\left(\frac{n-1}{2}\right)^8-O(n^8),\\
\frac{S_9(T)}{\binom n9}&\geq
\frac{9}{2^8}-o(1).
\end{aligned}
$$

The error is uniform in the tournament. This lower bound
does not assert that sources exist in the global tournament;
it concerns the induced nine-vertex subtournaments.

Apply Lemma 2 with $q=9$. Use the established local
bound $\zeta_0=67/18$ for every tournament from [1],
and Proposition 1 with $\zeta_1=23/6$ on the
source class. Since $\zeta_1-\zeta_0=1/9$, they give

$$
\overline a(T)\geq
\frac{67}{18}+\frac19\frac9{256}-o(1)
=\frac{67}{18}+\frac1{256}-o(1).
$$

In particular there is an order $\pi$ for which

$$
\begin{aligned}
|E(G(T,\pi))|&=\frac{n^2}4+o(n^2),\\
\nu_3^*(G(T,\pi))
&\geq
\left(\frac{67/18+1/256}{72}-o(1)\right)n^2.
\end{aligned}
$$

This is a strictly improved lower bound for the size
of a fractional triangle packing in a suitable
backward-edge graph, for every large tournament.

# 5. Conversion to triangle inversions

We use the Haxell--Rödl theorem [2], stated in
Yuster's Lemma 2.2, that for a fixed graph to be
packed, integral and fractional packing numbers
in an $n$-vertex graph differ by $o(n^2)$,
uniformly in the host graph. Applied to triangles,
it gives

$$
\nu_3(G(T,\pi))
\geq \nu_3^*(G(T,\pi))-o(n^2).
$$

Consequently choose an integral packing of $b$
edge-disjoint triangles in the graph of backward
arcs, with

$$
b\geq
\left(\frac{67/18+1/256}{72}-o(1)\right)n^2.
$$

Invert all three vertices of each packed triangle.
Because each triangle has exactly three backward arcs
and the triangles are edge-disjoint, each inversion
eliminates its three backward arcs and changes
no other arc. This costs $b$ inversions.
The remaining backward graph has
$m=|E(G(T,\pi))|-3b$ edges.

For completeness, the established four-cycle
finishing step in [1, Lemma 3.1 and Corollary 3.2]
works as follows. In a four-cycle $u,v,w,z,u$
of the backward graph, invert the two triples
$\{u,v,w\}$ and $\{u,w,z\}$. Their common
diagonal $uw$ is reversed twice and the four
cycle edges are reversed once. No other arc
changes. Hence two inversions eliminate four
backward edges. Repeating until the backward
graph is four-cycle-free leaves $O(n^{3/2})$
edges: in a four-cycle-free graph with degrees
$d(v)$, every pair of vertices has at most one
common neighbor, so

$$
\sum_v\binom{d(v)}2\leq \binom n2,
$$

which implies the claimed edge bound by
Cauchy--Schwarz. Invert each remaining edge
individually. The finishing cost is at most
$m/2+O(n^{3/2})$.

Combining the triangle and finishing stages
yields, uniformly in $T$,

$$
\begin{aligned}
\operatorname{inv}_3(T)
&\leq b+\frac{|E(G(T,\pi))|-3b}{2}+O(n^{3/2})\\
&=\frac{|E(G(T,\pi))|}{2}-\frac b2+O(n^{3/2})\\
&\leq
\left(\frac18-\frac{67/18+1/256}{144}+o(1)\right)n^2\\
&=
\left(\frac{257}{2592}-\frac1{36864}+o(1)\right)n^2\\
&=
\left(\frac{32887}{331776}+o(1)\right)n^2.
\end{aligned}
$$

Taking the maximum over all tournaments proves
the asserted universal asymptotic upper bound.

# 6. Scope and sources

The improvement is modest but applies in the
unbounded order parameter; it is not an assertion
about only nine-vertex tournaments. Its finite
component is the complete certificate of
Proposition 1 for a special induced class, not a
recomputation of the general finite packing result
in [1]. The weighted averaging, density estimate,
and established packing conversion provide the
all-large-order conclusion. The conjectured value
$1/12$ and the separate quasirandom extremizer
assertion remain unresolved here.

The note was developed with collaborative AI-assisted
mathematical and computational work. The finite
certificate has independently reproduced implementations.
This is an internal research note with reproducible
checks, not an externally peer-reviewed paper. Targeted
academic title/abstract searches and a bounded repository
metadata search did not reveal the same improved
coefficient; this is a limited priority check and
not a claim of absolute priority.

[1] R. Yuster, *On Tournament Inversion*, Journal of
Graph Theory 110(1) (2025), 82--91.
[DOI](https://doi.org/10.1002/jgt.23251).
[Author's full PDF](https://math.haifa.ac.il/raphy/papers/inversion.pdf)
and [arXiv:2312.01910](https://arxiv.org/abs/2312.01910).
In the author PDF: Proposition 1.1, Conjecture 1.2
and Theorem 1.3, p. 2; Lemma 2.2 and Corollary 3.2,
p. 4; Definitions 3.4--3.5 and the orthogonal-family
argument, pp. 6--10; Corollary 3.11, p. 10; the
computational method and Table 2, pp. 11--12.
We explicitly use the previously established local
average $67/18$ on general nine-vertex tournaments,
as well as the orthogonality method and finishing bound.

[2] P. E. Haxell and V. Rödl, *Integer and Fractional
Packings in Dense Graphs*, Combinatorica 21(1)
(2001), 13--38.
[DOI](https://doi.org/10.1007/s004930170003).
Fractional-to-integral graph packing theorem.

[3] K. Lum, *Extremal Structural Results for Feedback Arc
Sets and Graph Inversions*, MIT PRIMES preprint,
12 January 2026.
[Institutional PDF](https://math.mit.edu/research/highschool/primes/materials/2025/Lum.pdf).
Theorems 1.9--1.11 concern the improved
$\operatorname{inv}_4$ and general-$k$ bounds; they
do not give a smaller coefficient here for $k=3$.

# Appendix A. Exact verifier

The following standalone verifier regenerates the complete
canonical source class and checks the claimed packing
totals using fixed integer recodings. It ends with exact
rational arithmetic for the asymptotic coefficient. The
program verifies the finite part of the proof; the
asymptotic argument is in Sections 3--5.

```python
#!/usr/bin/env python3
"""Exact finite source-tournament certificate for the weighted q=9 bound."""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction


def decode(mask, n):
    """Orientation bit 1 on lex pair (a,b) means b -> a."""
    row = [0] * n
    for j, (a, b) in enumerate(combinations(range(n), 2)):
        if mask >> j & 1:
            row[b] |= 1 << a
        else:
            row[a] |= 1 << b
    return row


def canonical(row):
    """Isomorphism-invariant color refinement and exact residual search."""
    n = len(row)
    pairs = tuple(combinations(range(n), 2))
    colors = [x.bit_count() for x in row]
    while True:
        palette = sorted(set(colors))
        classes = [
            sum(1 << i for i in range(n) if colors[i] == k)
            for k in palette
        ]
        sig = [
            (colors[i], tuple((row[i] & s).bit_count() for s in classes))
            for i in range(n)
        ]
        d = {s: i for i, s in enumerate(sorted(set(sig)))}
        colors = [d[s] for s in sig]
        if len(d) == len(palette):
            break
    groups = [
        tuple(i for i, c in enumerate(colors) if c == k)
        for k in sorted(set(colors))
    ]
    best = None
    for ps in product(*(permutations(g) for g in groups)):
        p = sum(ps, ())
        m = sum(
            ((row[p[b]] >> p[a]) & 1) << j
            for j, (a, b) in enumerate(pairs)
        )
        if best is None or m < best:
            best = m
    return best


def tournament_classes():
    C = {0}
    counts = [1]
    for n in range(2, 9):
        R = set()
        for m in C:
            row = decode(m, n - 1)
            for s in range(1 << (n - 1)):
                # s encodes arcs from the new vertex to old vertices.
                ext = [
                    r | ((1 - (s >> i & 1)) << (n - 1))
                    for i, r in enumerate(row)
                ] + [s]
                R.add(canonical(ext))
        C = R
        counts.append(len(C))
    assert counts == [1, 1, 2, 4, 12, 56, 456, 6880]
    print("Tournament isomorphism classes n=1..8:", counts)
    return C


def add(a, b):
    return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)


def mul(a, b):
    # a = a0 + a1*i, b = b0 + b1*i, i^2 = -1 in GF(3).
    return ((a % 3) * (b % 3) - (a // 3) * (b // 3)) % 3 + 3 * (
        ((a // 3) * (b % 3) + (a % 3) * (b // 3)) % 3
    )


E = tuple(combinations(range(9), 2))
EI = {e: j for j, e in enumerate(E)}
P = [
    tuple(add(mul(a, i), b) for i in range(9))
    for a in range(1, 9) for b in range(9)
]
# Fixed recodings from the constructive search, recorded explicitly
# rather than relying on the shuffle behavior of any Python version.
RECODINGS = """
751342086
203861457
203865741
768204351
165024873
248307561
230864715
567034281
307284651
380721456
627158340
803245761
015782463
867230451
376215840
432851706
236847510
328764015
142860537
356820714
215364870
320814675
167308452
816243570
852307146
783612405
032167854
132405786
087436125
182345760
645318072
561423708
278105436
732481056
806275413
528403671
630275841
583216704
712348605
023714856
386457120
638412705
738021465
536287140
521387064
278460315
607348125
234065781
508327461
403587216
742368015
456082371
450826731
018437562
230416587
763214085
127038546
746520831
014735682
312567408
201586743
376421580
501832647
463057182
578104326
251486370
357216480
512408763
370246815
625307814
618405273
327165804
753102468
724650381
421803567
348726051
534781602
826475103
248751630
837260145
306125784
250763841
705426138
486157302
027341568
648025731
874132560
634520817
240853167
614803725
265183470
817065324
781405263
281657340
863017254
356102784
308517246
401372586
678430512
610735842
""".split()


def families():
    assert len(RECODINGS) == 100
    fam = []
    for text in RECODINGS:
        s = tuple(map(int, text))
        assert sorted(s) == list(range(9))
        maps = [tuple(s[p[a]] for a in range(9)) for p in P]
        assert len(set(maps)) == 72
        assert all(sorted(p) == list(range(9)) for p in maps)
        for i, j in E:
            # Each of the 72 distinct ordered rank pairs exactly once.
            assert len({(p[i], p[j]) for p in maps}) == 72
        fam.append([
            sum(1 << j for j, (a, b) in enumerate(E) if p[a] > p[b])
            for p in maps
        ])
    print("Orthogonal families:", len(fam), "of 72 ranks each")
    return fam


T = [
    sum(1 << EI[e] for e in combinations(t, 2))
    for t in combinations(range(9), 3)
]
CON = [sum(1 << j for j, u in enumerate(T) if t & u) for t in T]


def score(g):
    """Greedy integral triangle packing of the undirected edge mask g."""
    M = sum(1 << i for i, t in enumerate(T) if t & g == t)
    count = 0
    used = 0
    while M:
        m = M
        i_best = None
        val = len(T) + 1
        while m:
            b = m & -m
            i = b.bit_length() - 1
            m ^= b
            c = (M & CON[i]).bit_count()
            if c < val:
                val = c
                i_best = i
        t = T[i_best]
        # Explicitly verify each selected triangle and pairwise disjointness.
        assert t & g == t and t & used == 0
        used |= t
        M &= ~CON[i_best]
        count += 1
    return count


def add_source(mask):
    return sum(
        ((mask >> j) & 1) << EI[(a + 1, b + 1)]
        for j, (a, b) in enumerate(combinations(range(8), 2))
    )


def main():
    C = tournament_classes()
    fam = families()
    H = Counter()
    exceptional = []
    minimum = 1000
    for m in sorted(C):
        g = add_source(m)
        best = 0
        for r, ff in enumerate(fam):
            v = sum(score(g ^ s) for s in ff)
            best = max(best, v)
            if v >= 278:
                H[r] += 1
                break
        else:
            exceptional.append((m, best))
        minimum = min(minimum, best)
    assert exceptional == [(74832341, 276)]
    assert sum(H.values()) == 6879 and minimum == 276
    print("Source tournament classes checked:", len(C))
    print("First family attaining 278, histogram:", sorted(H.items()))
    print("Exceptional mask and best total:", exceptional)
    print("Certified minimum of achieved totals:", minimum)
    z0 = Fraction(67, 18)
    z1 = Fraction(minimum, 72)
    source_density = Fraction(9, 256)
    old = Fraction(1, 8) - z0 / 144
    new = Fraction(1, 8) - (z0 + source_density * (z1 - z0)) / 144
    assert z1 == Fraction(23, 6)
    assert old == Fraction(257, 2592)
    assert old - new == Fraction(1, 36864)
    assert new == Fraction(32887, 331776)
    print("Source family average:", z1)
    print("Coefficient old:", old, "new:", new, "gain:", old - new)
    print("All exact checks passed.")


if __name__ == "__main__":
    main()
```
