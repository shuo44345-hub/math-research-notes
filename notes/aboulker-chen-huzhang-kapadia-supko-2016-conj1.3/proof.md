# The number of metric lines with three arbitrary distance values

## Statement

For a finite metric space $(X,d)$, the line $L(x,y)$ through two distinct points consists of $x,y$ and each $z$ for which the triangle on $x,y,z$ has equality in one of its triangle inequalities. Lines are counted as subsets of $X$, not as generating pairs. Write $\ell(X)$ for their number.

**Theorem.** There is an absolute $C>0$ such that every $n$-point metric space, $n\ge2$, with at most three distinct positive distances satisfies $\ell(X)\ge C n^{4/3}$. The three distances are arbitrary positive real numbers and may vary with $n$. Spaces with a line containing every point are included. The minimum over this class has order $\Theta(n^{4/3})$.

This establishes the three-distance case of Conjecture 1.3 of Aboulker, Chen, Huzhang, Kapadia and Supko [1], also Problem 19 in Chvátal's survey [2]. The general conjecture asks for $\Omega_k(n^{4/3})$ with any fixed number $k$ of distances. It is different from the all-orders Chen–Chvátal conjecture asking for a universal line or at least $n$ lines. We prove neither that general conjecture nor the all-orders alternative for arbitrary three-distance spaces.

## Reducing the distance values

For any subset $Y\subseteq X$ and $u,v\in Y$, the line in $Y$ is exactly $L(u,v)\cap Y$: triangle equalities on three points do not depend on the ambient space. In particular $\ell(X)\ge\ell(Y)$ whenever $|Y|\ge2$.

For one or two positive values there are no collinear triples unless the two values are $a,2a$. In that case scale to the binary metric with values $1,2$ and use the sharp-order lower bound of Chiniforooshan and Chvátal [3]. When there are no collinear triples, each pair is its own line.

For three distinct positive values $a<b<c$, the only possible equalities on side lengths are
$$
 b=2a,\qquad c=2a,\qquad c=a+b,\qquad c=2b.
$$
An equality here is a numerical possibility, not an assertion that a triangle of that type occurs. With two simultaneous equalities the only spectra, up to scaling, are $\{1,2,3\}$ and $\{1,2,4\}$: at most one equation with left side $c$ can hold, and if $b=2a$ then $c=2a$ is impossible. The first spectrum is already Theorem 5.3 of [1]; we treat the second below.

With no equality all lines have size two. If the only equality is a doubling $2u=v$, replace the values $u,v$ and the other value by $1,2,3/2$, respectively. The new distances define a metric (all are in $[1,2]$), and its only degenerate triangles, just as before, use the two labels $u,u,v$. Thus all lines are preserved exactly. The existing lower bound for aspect ratio at most two [4] gives the claimed exponent; this is an input, not a contribution of this note. If the only equality is $a+b=c$, then a triple is collinear exactly when its three edge lengths have three different colors. We treat this case next.

Consequently the bounds used below and the cited bounds have constants independent of the real values of the distances. For orientation, in the single-rainbow case with $b>2a$, relabelling $a,b,c$ as $1,2,3$ already preserves the metric and lines: the only extra equality would have original side labels $a,a,b$, forbidden by $b>2a$, and $a,a,c$ is also forbidden. The part with $a<b<2a$ has the same admissible and collinear triangle types as $\{2,3,5\}$ and is not covered by this ordered relabelling.

## The rainbow case

Suppose the only collinear triples are exactly the triangles in which all three colors occur. Set $m=\ell(X)$. Choose a color occurring on at least $\binom n2/3$ pairs. Some one line $L$ therefore has $s\ge\binom n2/(3m)$ generating pairs of that color.

These $s$ pairs form a matching. Indeed, two such generators sharing an endpoint would put their three vertices on each other's generating lines, although the triangle has a repeated color. Choose one representative endpoint from each pair to form $A$. For two different pairs, an endpoint of the second belongs to $L$ and hence makes a rainbow triangle with both endpoints of the first. Thus no distance between two representatives has the chosen color. There is no collinear triple in $A$; each pair in $A$ gives a different line, detected by its two-point intersection with $A$. We have
$$
  m\ge\binom{s}{2},\qquad
  \frac{\binom n2}{3}\le ms\le m(1+\sqrt{2m})\le (1+\sqrt2)m^{3/2}.
$$
This proves the required bound. This use of a monochromatic matching of equal-line generators adapts the argument in Case 2 of [1, Theorem 5.3]; we do not claim the counting method as new.

## The doubling-chain case

Scale the distances to $\{1,2,4\}$, and form the graph whose edges join points at distance one. Call its connected components blocks. If $d(x,y)=1$, then for any $z$ we have $d(x,z)=4$ if and only if $d(y,z)=4$: the reverse triangle inequality gives $|d(x,z)-d(y,z)|\le1$, while any value below four is at most two. Along a unit-edge path the predicate of being at distance four from $z$ is therefore constant.

A block has only distances one and two internally. Between different blocks the distance is constant and is either two or four. Indeed one is impossible across blocks, and the predicate for distance four can be propagated along paths first in one block and then the other.

Write $s$ for the number of singleton blocks. It suffices to argue for $n\ge8$; reducing the final constant covers smaller $n$. If $s\ge n/2$, the singleton points form a subspace whose distances are two or four. Its scaled binary bound [3] transfers by restriction. If some block has size at least $n/4$, the same binary bound applies inside it. Both cases give $\Omega(n^{4/3})$ with absolute constants.

Otherwise let $B_1,\ldots,B_t$ be the nonsingleton blocks, with sizes $b_i$, total $u=n-s>n/2$, and maximum $M<n/4\le u/2$. Take $x\in B_i$ and $y\in B_j$ with $i\ne j$. Then $L(x,y)$ meets $B_i$ in precisely $x$ and $B_j$ in precisely $y$: for any other point in either block, the side lengths are $e,D,D$ with $0<e\le2\le D$, hence all inequalities are strict. For every other block, membership in $L(x,y)$ is constant because its distances to $x$ and $y$ are constant. Consequently $B_i,B_j$ are exactly the two blocks met nontrivially but not completely by this line. Their singleton intersections recover $x,y$. This gives a different line for every such cross-block pair, at least
$$
 \frac12\sum_{i=1}^t b_i(u-b_i)\ \ge\ \frac12 u(u-M)\ \ge\ \frac14u^2\ >\ n^2/16.
$$
This finishes the lower bound for the doubling chain and exhausts all three-distance spectra.

The upper bound for the *minimum* over at most three distances is already attained to order by the binary examples of [3]: take about $n^{2/3}$ balanced parts, distance two within each part and one across. The lines from pairs in different parts are unions of the two parts; the number of such lines and the total number of pairs within parts are both $O(n^{4/3})$. There is no assertion that every three-distance space has this upper bound.

## Sources and scope

1. P. Aboulker, X. Chen, G. Huzhang, R. Kapadia and C. Supko, [*Lines, betweenness and metric spaces*](https://arxiv.org/abs/1412.8283), *Discrete & Computational Geometry* 56 (2016), [journal DOI](https://doi.org/10.1007/s00454-016-9806-2). Conjecture 1.3 is the fixed-number-of-values question. Their Theorem 5.3 treats the specific integer spectrum $\{1,2,3\}$, and their constant-diameter graph result concerns shortest-path metrics of unweighted graphs on the given points.
2. V. Chvátal, [*A de Bruijn–Erdős theorem in graphs?*](https://arxiv.org/abs/1812.06288), in *Graph Theory: Favorite Conjectures and Open Problems 2* (2018), Problem 19. For the separate original line-or-$n$ conjecture see X. Chen and V. Chvátal, [*Problems related to a de Bruijn–Erdős theorem*](https://doi.org/10.1016/j.dam.2007.05.036).
3. E. Chiniforooshan and V. Chvátal, [*A de Bruijn–Erdős theorem and metric spaces*](https://arxiv.org/abs/0906.0123), *Discrete Mathematics & Theoretical Computer Science* 13(1) (2011), Theorem 3; also [1, Theorem 5.2]. This supplies the binary lower bound and the asymptotically matching upper construction.
4. Clear1nsight, [*Sharp order of the number of lines at aspect ratio at most two*](https://github.com/Clear1nsight/solved-conjectures/blob/96b73b2796e2c72b3b313081e1e5b8af1cf81fc5/research/chen-chvatal/SHARP-ORDER.md), [Lean source](https://github.com/Clear1nsight/solved-conjectures/blob/96b73b2796e2c72b3b313081e1e5b8af1cf81fc5/research/chen-chvatal/MetricLinesSharp.lean), [public pull request](https://github.com/1337isnot1337/solved-conjectures/pull/2825). This previously posted, non-peer-reviewed result covers all distances in $[d,2d]$, including a middle inactive label. The write-up and formal statement were inspected; this note does not claim an independent Lean rebuild.
5. Theo7c, [*At least order $n^{12/11}$ lines when a metric space has boundedly many distances*](https://github.com/Theo7c/open-maths-results/blob/21adb573d9d82803986a39c623d52495d0f5291e/problems/chen-chvatal-bounded-distances-exponent/README.md). This public argument covers arbitrary fixed $k$ with a smaller exponent. The three-distance result above is not a replacement for its full range. J. A. Rodríguez-Velázquez, [*Solution of the Chen–Chvátal conjecture for specific classes of metric spaces*](https://doi.org/10.3934/math.2021452), treats, among other settings, lexicographic products; its fixed-fiber line-or-$n$ question is distinct from the present unequal-block sharp asymptotic bound.

This is an AI-generated research note, not a peer-reviewed publication. The finite code accompanying it tests the structural assertions on small examples; the proof does not rely on those computations. No absolute priority or general solution is asserted.
