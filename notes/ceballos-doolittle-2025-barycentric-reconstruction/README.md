---
title: "Uncolored facet-ridge reconstruction of barycentric subdivisions and their joins"
date: "2027-01-02"
---

**Research note.** Partial progress on the Blind--Mani--Kalai
reconstruction conjecture in the formulation of Ceballos--Doolittle,
Discrete & Computational Geometry (2025), Conjecture 1.2. The
results apply to nonshellable flag and balanced spheres and
do not assume that both comparison spheres have the same
subdivision structure. This note has independent internal
mathematical and reproducibility reviews, not external peer
review.

## 1. Statement and earlier results

For a pure finite simplicial complex $K$ of dimension $d$,
the facet-ridge graph $FR(K)$ has as vertices the facets
(the maximal simplices), with adjacency when two facets share
a ridge (a $(d-1)$-face). A complex is balanced if its vertices
have a proper coloring by $d+1$ colors, so each facet contains
exactly one vertex of each color. A complex is flag if every
clique in its vertex-edge graph is a simplex.

The barycentric subdivision $\operatorname{sd} K$ is the order
complex of the nonempty faces of $K$. Its vertices are those
faces, and its simplices are chains of faces under inclusion.
In particular, its facets are full flags of faces of ranks
$0,\ldots,d$, where rank is face dimension. Barycentric
subdivision does not change the geometric realization up to
homeomorphism, and it is both balanced (by rank) and flag.

We use the following explicit closed normal pseudomanifold
hypotheses: $K$ is pure, every ridge belongs to exactly
two facets, $FR(K)$ is connected, and the facet-ridge graphs
of links of all nonempty nonmaximal faces are connected.
A zero-dimensional link with two vertices has connected
facet-ridge graph, using its empty face as ridge. The normality
condition is stated in this facet-connectivity form for precision.
It follows from the usual link-connectedness definition of
normal pseudomanifold: induct on the dimension of a link,
using connectivity of its vertex-edge graph and of the facet
graphs of its vertex links to connect the stars of adjacent
vertices. The zero-dimensional and one-dimensional cases
follow from the two-facets-per-ridge property and connectedness,
respectively. In particular, the conditions do not require
shellability.

**Theorem 1.** Let $K$ be a finite closed normal simplicial
pseudomanifold of dimension $d\geq1$, and let $Q$ be any
balanced finite closed normal simplicial pseudomanifold of
the same dimension. Every isomorphism
$$
f:FR(\operatorname{sd}K)\longrightarrow FR(Q)
$$
extends uniquely to a simplicial isomorphism
$$
g:\operatorname{sd}K\longrightarrow Q.
$$
Here the graph isomorphism is uncolored; it is not given
a rank system or a correspondence between the vertex
colors. In particular, the theorem does not assume that
$Q$ is a barycentric subdivision.

**Theorem 2.** Let $X$ be a join of a finite nonempty list of
factors, each either $\operatorname{sd}K_i$ for a finite closed
normal simplicial pseudomanifold $K_i$ of positive dimension,
or a zero-dimensional sphere (two isolated vertices).
An uncolored facet-ridge graph isomorphism from $X$ to any
balanced finite closed normal simplicial pseudomanifold
extends uniquely to a simplicial isomorphism. The dimension
of the target is automatically the same, by graph regularity.

**Corollary 3 (sphere case).** If $K$ is any finite simplicial
triangulation of a topological sphere of dimension $d\geq1$,
then $\operatorname{sd} K$ is determined among all finite
simplicial triangulations of topological spheres by its
uncolored facet-ridge graph, in the stronger sense that
every graph isomorphism extends uniquely. The same result
holds when the source is a join as in Theorem 2 with each
factor a sphere.

The corollary uses a classical balance-recognition result:
for simplicial spheres, balancedness is equivalent to the
facet-ridge graph being bipartite. We use it in the
topological-sphere formulation of Holleben [6, Theorem 2.1].
Theorem 1 and Theorem 2 themselves only need balancedness
of the target, and are proved directly below. We give the
link-connectivity verification for the topological sphere
case in Section 5.

These facts address a genuine unresolved class, rather
than just the older polytopal or shellable cases. The
original question about simplicial spheres was raised by
Blind--Mani [1, Question 1], following their reconstruction
of simple polytopes (dually simplicial polytopes). Kalai
[2] gave a constructive proof of the polytopal result,
and later stated the sphere conjecture. Ceballos--Doolittle
[3, Conjecture 1.2] ask for unique extension of every
facet-ridge graph isomorphism between $d$-dimensional
simplicial spheres; their Section 2 defines a simplicial
sphere by geometric realization homeomorphic to a sphere.
Their Theorem 3.4 proves the conclusion for strongly
shellable spheres, and Theorem 5.1 for finite-type
spherical subword complexes. Their Section 6 counterexamples
on the torus and projective plane do not refute the sphere
conjecture. In dimensions at most two the sphere problem
is classical.

In a major subsequent improvement, Yang [4, Theorem 1.2]
proves reconstruction for shellable simplicial spheres.
We take the entire shellable class as prior, not just the
strongly shellable case. In particular, spherical subword
complexes, including the infinite-type case, are shellable
by the Knutson--Miller theorem cited in [3, Theorem 2.3].
We do not claim progress on [3, Conjecture 5.4] in that
already-covered reconstruction sector. The stronger deletion
and strong vertex-decomposability questions [3, Conjectures
4.17 and 4.18] are distinct. Yang's 2025 AMS lecture [5]
explicitly lists flag spheres and balanced spheres as
possible next reconstruction classes.

In every dimension $d\geq3$ and for every integer $r\geq1$,
Ehrenborg--Hachimori [7, Proposition 4.4] give a PL
simplicial sphere whose $r$-fold barycentric subdivision
is nonconstructible, hence nonshellable. Thus Corollary 3
includes nonshellable flag and balanced spheres of every
such dimension, with unbounded numbers of facets as $r$
increases (each barycentric subdivision multiplies the
facet count by $(d+1)!$). We additionally obtain
non-barycentric nonshellable flag and balanced spheres
by joining such a sphere with a zero-dimensional sphere,
as shown in Section 6. The general nonshellable balanced
or flag sphere problem remains open; no general
reconstruction of all spheres is claimed.

## 2. Colored edges and an uncolored-graph rigidity lemma

In a balanced closed normal $d$-dimensional pseudomanifold,
each facet has exactly $d+1$ distinct adjacent facets,
one across each ridge. Indeed, any two distinct facets
sharing a ridge cannot share a second ridge. Each edge of
the facet-ridge graph may be colored by the color of the
unique vertex missing from the common ridge. These edge
colors are well defined at both ends; they are distinct
on the edges incident to one facet.

The missing-color construction and recovery of faces from
colored residues are standard in chamber graphs (for
example, Björner--Vorwerk [8, Section 2.2]).
Our issue is that these edge colors are not supplied with
the graph.

Call an edge labeling of a finite connected regular graph
**admissible** if:

1. the size of the palette equals the degree of the graph
   and the labels at each vertex are all different;
2. on any closed walk, each label that occurs occurs at
   least twice, counting occurrences of edges along the walk.

The missing-color labeling of a balanced closed
pseudomanifold is admissible. In traversing a graph edge,
exactly one coordinate of the facet's list of vertices
ordered by color changes; on returning to the starting
facet, no coordinate can have changed exactly once.

In particular, in any admissible labeling, a simple
four-cycle has exactly two distinct labels, alternating.
The second property allows at most two labels, while
the first property excludes a four-cycle with only one.
Thus opposite edges of every square have the same label.

This basic no-singleton observation and quotient
representations related to products of complete graphs
have appeared before, for example in Klavžar--Peterin
[9, Lemma 3.1 and Theorem 3.3]. Their uniqueness
statement for irredundant isometric Hamming embeddings
(Corollary 4.2, with Condition D) assumes isometry,
which is not assumed here. In particular, the face-rank
tuple embedding of barycentric chamber graphs is generally
not isometric: opposite vertices of an internal
adjacent-transposition hexagon differ in just two rank
coordinates, but are at graph distance three: any two-step
path would have to change each of those ranks exactly once,
which cannot realize the reversal of three successive entries
using adjacent transpositions. The
proof below uses specific squares and hexagons to recover
the labels without that hypothesis.

**Lemma 4 (uncolored rigidity).** Let $G$ be a finite
connected $(d+1)$-regular graph with a reference edge
labeling by the ranks $0,\ldots,d$, with every rank
appearing exactly once at each vertex. Assume:

(a) for any two incident edges of ranks $i,j$ with
$|i-j|>1$, there is a simple square containing those
edges whose reference ranks alternate $i,j$;

(b) for each $i=1,\ldots,d-1$, every edge of rank $i$
lies in a simple hexagon whose reference ranks alternate
$i-1,i$.

Then every admissible labeling of the same *uncolored*
graph is equal to the reference labeling up to one global
permutation of its labels.

*Proof.* Let $c$ be any admissible labeling. At a graph
vertex $v$, let
$$
\pi_v:\{0,\ldots,d\}\longrightarrow \mathcal C
$$
be the bijection taking each reference rank to the
$c$-label of the incident edge of that rank, with
$\mathcal C$ the palette of $c$. If $v,w$ are joined
by an edge of rank $i$, then
$$
\pi_v(i)=\pi_w(i).
\tag{2.1}
$$
Moreover, by (a), the colors assigned to the opposite
rank-$j$ edges of the square through that edge agree
for every $j$ with $|j-i|>1$. Thus
$$
\pi_v(j)=\pi_w(j)\quad (|j-i|>1).
\tag{2.2}
$$
The only possibly changed entries of the local
permutation along that edge are therefore $i-1,i+1$,
when both exist. Since the maps are bijections, either
they agree everywhere or they interchange the two
entries. In particular, along rank-$0$ and rank-$d$
edges the bijections agree everywhere, since at most
one entry remains.

We prove by induction for $i=1,\ldots,d-1$ that
$\pi_v=\pi_w$ along every edge of rank $i$.
The rank-$0$ assertion is already proved. Assume the
rank-$(i-1)$ assertion. By (b), a given rank-$i$
edge lies in a hexagon alternating ranks $i-1,i$.
Along the rank-$(i-1)$ edges of that hexagon the local
permutation never changes, by induction. Along the
rank-$i$ edges the only possible change is the swap of
the entries at ranks $i-1,i+1$, as just established.

Consequently the three rank-$i$ edges have the same
$c$-label, and the three rank-$(i-1)$ edges have
labels among at most two distinct possibilities, neither
of which is the label of rank $i$. If any rank-$i$
edge on the hexagon performed the swap, the
rank-$(i-1)$ edges immediately before and after that
edge would have different $c$-labels. Among three such
edges using two labels, one label would then occur
exactly once on the entire hexagon. This contradicts
admissibility. Thus no such swap occurs, including on
the given rank-$i$ edge. The induction proves the
assertion. Since $G$ is connected, all $\pi_v$ are the
same bijection. This proves the lemma. $\square$

The proof is independent of how the admissible label
was obtained, and in particular does not require a
shelling or that a second complex is also a flag
complex of an ordered set. It works as well for
$d=1$, when there are no inner ranks.

## 3. Why barycentric chamber graphs meet the lemma

Let $K$ satisfy the hypotheses of Theorem 1 and put
$X=\operatorname{sd} K$. A chamber is a full flag
$$
F_0\subset F_1\subset\cdots\subset F_d ,
\qquad |F_i|=i+1 .
$$
The edge of rank $i$ changes only $F_i$ to the
other possible face of that rank. For $i<d$, this
is an adjacent transposition of an ordered listing
$(x_0,\ldots,x_d)$ of the vertices of the original
facet $F_d$, where $F_i=\{x_0,\ldots,x_i\}$:
the transposition interchanges $x_i,x_{i+1}$.
For $i=d$, the move replaces the original facet
by the unique other facet containing the ridge
$F_{d-1}$. In either case the neighbor is unique.

The flag graph is connected: inside any original facet,
all full flags are connected by adjacent
transpositions; between adjacent original facets we
can arrange that the common ridge is the penultimate
face of the flag and then make a rank-$d$ move.
Connectivity of $FR(K)$ completes the argument.

Changes at nonconsecutive ranks commute. For two
ranks below $d$, these are disjoint adjacent
transpositions. For a rank $i\leq d-2$ and rank $d$,
the transposition lies in the common ridge
$F_{d-1}$, and changing the top facet leaves that
ridge and all its faces unchanged. The two orders
lead to the same flag, and the four flags are
distinct because the two changed ranks are
different. These are exactly the commuting squares
needed in Lemma 4(a).

For $1\leq i\leq d-1$, the two ranks $i-1,i$
are below $d$. Inside the fixed original facet,
their adjacent transpositions act on the three
positions $i-1,i,i+1$. Holding every other
position fixed, the six permutations of those
three distinct vertices give a simple hexagon
with alternating ranks $i-1,i$. Every rank-$i$
edge lies in such a hexagon. This verifies
Lemma 4(b).

We also record a converse useful in the join example.
No pair of incident edges at consecutive ranks lies
in any square. Indeed, the reference rank labeling
is admissible, so any square through those edges
would have to alternate the two ranks. Two consecutive
ranks below $d$ do not commute, since the corresponding
adjacent transpositions on three distinct elements
give different results in the two orders. For the
last two ranks, write the original facet as
$F_d=E\cup\{a,b\}$, with
$E=F_{d-2}$ (empty when $d=1$) and
$F_{d-1}=E\cup\{a\}$. Changing rank $d-1$
then rank $d$ crosses the ridge $E\cup\{b\}$,
and the resulting top facet contains $b$
but not $a$. Doing the moves in the other
order crosses $E\cup\{a\}$ first; the resulting
top facet contains $a$ but not $b$, and is
unchanged by the next rank-$d-1$ move. The
results are distinct. Thus for any chamber the
graph on its incident edges, joining two when
they do *not* belong to a common square, is
the path on ranks $0,\ldots,d$. In particular
that local graph is connected.

This proves the hypotheses of Lemma 4 and the
local assertion without any assumption that
$K$ is polytopal or shellable.

## 4. Face recovery and proof of Theorem 1

We recall the simple colored-component reconstruction
in a balanced closed normal pseudomanifold $Y$.
For every vertex $u$ of color $c$, the facets
containing $u$ form a connected subgraph of $FR(Y)$
because their adjacencies through ridges containing
$u$ are exactly the facet-ridge graph of the link
of $u$. No edge of color $c$ joins two such
facets, since that edge changes the unique vertex
of that color. Conversely, on a walk not using
edges of color $c$, the vertex of color $c$
does not change. It follows that
$$
\{\text{facets of }Y\text{ containing }u\}
$$
is exactly one component of the graph after
deleting all edges of color $c$. The components
in this deletion are in bijection with the vertices
of color $c$. A facet is then determined by its
membership in the one component for each color.
This is the standard colored residue recovery
identified in Section 2.

For $X=\operatorname{sd}K$ the same connectivity
property holds for the facets containing a given
vertex of rank $i$, corresponding to some face
$F$ of $K$. The flags containing $F$ can be
parametrized by a full chain of faces up to $F$
and a full chain above $F$. The first set of
chains is connected by adjacent transpositions
in the simplex $F$. The second is the set
of full flags of the link of $F$, and is
connected by adjacent transpositions within a
link facet and crossing between adjacent link
facets, just as proved in Section 3. If $F$
is a facet, there is nothing above it. If its
link consists of two vertices, the rank-$d$
move connects the two choices directly. These
moves leave $F$ unchanged. Thus every class
of flags containing $F$ is a single component
of the rank-$i$-deleted graph.

Now take the isomorphism of Theorem 1.
Pull the missing-color labeling from $FR(Q)$
back along $f$ to the graph $FR(X)$. It is
admissible, and by Lemma 4 and Section 3 it
equals the rank labeling up to one global
permutation of colors. Therefore $f$ maps the
components of each rank-deleted graph in $FR(X)$
exactly to the corresponding color-deleted
components in $FR(Q)$. The component
identifications give a bijection of vertices of
$X$ and $Q$, and membership in those components
shows that it sends each facet $F'$ of $X$
to the facet $f(F')$ of $Q$. It is consequently
a simplicial isomorphism.

There is only one extension. In any closed pure
pseudomanifold of the dimensions considered, distinct
vertices cannot have equal sets of containing facets:
if $u\ne v$ share a facet $D$, the other facet
through the ridge $D\setminus\{u\}$ contains
$v$ but not $u$; if they do not share a facet,
their containing-facet sets are already different.
As a result any simplicial isomorphism extending
the same $f$ must give the same image to each
vertex. Theorem 1 is proved.

## 5. Topological simplicial spheres

We give the details of how the preceding hypotheses
are available for the topological-sphere formulation
in [3], including non-PL triangulations.

Suppose $Y$ is a finite simplicial triangulation
of a topological $d$-sphere. It is pure of dimension
$d$. For any face $F$ of dimension $s<d$, local
homology at a point of the relative interior of
$F$ gives
$$
\widetilde H_j(\operatorname{lk}_Y F;\mathbb F_2)
 \ \cong\ 
\widetilde H_j(S^{\,d-s-1};\mathbb F_2).
\tag{5.1}
$$
Here the local homology of the sphere at that
point is the homology of a Euclidean $d$-ball
relative to its puncturing: it is one-dimensional
in degree $d$ and zero in all other degrees.
In a simplicial triangulation the local star of
the face decomposes, at a relative-interior point,
as a neighborhood in the open $s$-simplex
times the cone on its link. Excision and the
cone formula for relative homology give the
degree shift by $s+1$ in (5.1).

For a ridge, its link is zero-dimensional and
(5.1) says that it has exactly two vertices.
This gives the two-facets-per-ridge condition.
The same condition holds for ridges of every
link, since they correspond to ridges of $Y$.
For a positive-dimensional link, the sum over
$\mathbb F_2$ of the facets in each component
of its facet-ridge graph is a nonzero top cycle:
each ridge in the component appears twice.
The cycles from different graph components are
independent because their facet supports are
disjoint and there are no simplices of larger
dimension, hence no top boundaries. By (5.1)
the top homology has dimension one. Therefore
the link facet-ridge graph has one component.
The same top-cycle argument applies to $Y$
itself. Zero-dimensional links were already
covered. These are precisely our link-connectivity
hypotheses, with no PL assumption.

The graph of $X=\operatorname{sd} K$ is bipartite.
For example, $X$ is balanced and is a simplicial
sphere whenever $K$ is, and the standard
balance-recognition result gives bipartiteness.
For a graph-isomorphic target sphere $Q$, the
same graph is bipartite. Holleben [6, Theorem 2.1]
states explicitly that a simplicial sphere is
balanced if and only if its facet-ridge graph is
bipartite. The proof there uses the homeomorphic
topological sphere definition and cites earlier
projectivity and parity results of Joswig [10]
and Klee--Novik (Mathematika 62 (2016), 441--477,
Lemma 6.2.1). We use the published statement
in exactly that form, rather than assuming in
advance that an uncolored graph isomorphism
preserves colors.

Thus both source and target satisfy the hypotheses
of Theorem 1; the target dimension is determined
by its graph degree. Corollary 3 for a barycentric
subdivision follows. The other part follows after
the join argument. Without the recognition
result, the direct conclusion of Theorem 1
still holds for any balanced target, including
balanced triangulations of PL spheres.

## 6. Closure under joins and non-barycentric examples

We first prove a general graph observation. Suppose
$G$ and $H$ each have an admissible reference
labeling rigid in the sense of Lemma 4 (all other
admissible labelings agree up to a global
permutation). Their Cartesian product $G\square H$
has an admissible reference labeling with disjoint
palettes: each edge changes one factor and
inherits its reference label.

Every admissible labeling of the product is rigid.
Indeed, fixing an edge of $G$, its corresponding edges
in the different $H$-fibers are linked by opposite
edges of cross-factor squares. Hence their labels
are equal, by the square property. Connectivity
of $H$ propagates the equality to every fiber.
Similarly, the label of each fixed edge of $H$
is independent of the $G$-fiber.

Consequently, at a vertex $(g,h)$, the set
$\mathcal C_g$ of labels used in the $G$-direction
depends only on $g$, and the set $\mathcal D_h$
of labels used in the $H$-direction depends
only on $h$. These two sets are disjoint and
complementary in the full palette at every
$(g,h)$, because the labels there are all
distinct and exhaust the palette. Holding $h$
fixed shows that $\mathcal C_g$ is independent
of $g$; holding $g$ fixed similarly shows that
$\mathcal D_h$ is independent of $h$. The
restriction to a factor fiber is now an admissible
labeling of that factor with its own fixed
palette: every closed walk in the factor lifts
to one in the product. By the assumed rigidity
of each factor, the labeling globally equals the
product reference labeling up to a single
permutation. Iteration gives the same conclusion
for any finite number of factors. A graph
consisting of a single edge is trivially rigid.

Now if $X_1,X_2$ are simplicial complexes on
disjoint vertex sets, their join consists of
the unions of one face from each factor.
The facets of the join are the unions of two
facets. For pure complexes, two such facets
share a ridge exactly when one factor is
unchanged and the other changes across a ridge.
Consequently
$$
FR(X_1*X_2)\cong FR(X_1)\square FR(X_2).
\tag{6.1}
$$
When both factors are closed normal
pseudomanifolds (allowing a zero-dimensional
sphere), so is their join. Indeed, each ridge
changes only one factor and belongs to exactly
two facets; the facet graph is connected by
(6.1). Links of faces are joins of the
corresponding links in the factors, whose
facet graphs are connected by the same
product description (a factor link with
only the empty face contributes a single
facet, and no adjacency). The join is balanced
if both factors are, using disjoint color
palettes.

For the factors in Theorem 2, rigidity of
the reference labeling follows from Sections
2--3 and the single-edge observation (the
zero-dimensional sphere has a single edge
as its facet-ridge graph). By product
closure, the join's facet-ridge graph is
rigid. The proof of Theorem 1 in Section 4
now applies without change: pull back an
admissible missing-color labeling of the
target, recover matching labels up to a global
permutation, and recover the vertices and
facets through the corresponding
deleted-color components. This proves
Theorem 2.

If all factors are spheres, their join is
a sphere (the join of spheres of dimensions
$p,q$ is a sphere of dimension $p+q+1$).
The balance-recognition and link-connectivity
arguments in Section 5 then apply to the
source and any graph-isomorphic simplicial
sphere. This completes Corollary 3.

The join result also produces examples genuinely
outside the single-subdivision class. Pick a
nonshellable barycentric sphere $S$ from
[7, Proposition 4.4]. Let $S^0$ denote a
zero-dimensional sphere and consider its
suspension $S*S^0$. The suspension is flag
and balanced since the two factors are flag
and balanced (use disjoint color sets), and
it is nonshellable: the link of either
suspension vertex is $S$, while links of
faces of a pure shellable complex are
shellable. For the latter elementary
implication, restrict a shelling to the facets
containing the face; the ridge-intersection
condition for each pair in that restricted
order follows from the original shelling,
since the pairwise intersection contains the
fixed face. Removing that face gives a
shelling of its link.

Moreover, $S*S^0$ is not the barycentric
subdivision of any closed normal simplicial
pseudomanifold of its dimension. In its
facet-ridge graph, every incident edge in
one Cartesian factor lies in a square with
every incident edge in the other factor,
and both directions occur. The local graph
on incident edges defined in Section 3 by
non-membership in a common square is
therefore disconnected. But for every
barycentric subdivision of a closed normal
simplicial pseudomanifold it is the connected
path proved in Section 3. This is a graph
obstruction, independent of the labeling.
Thus Theorem 2 adds nonshellable
non-barycentric balanced and flag spheres
in all dimensions at least four to the
one-subdivision class. The general flag or
balanced sphere problem remains unresolved.

## 7. A concrete known nonshellable input and the verifier

The nonshellable existence statement in Section 1
uses the old Ehrenborg--Hachimori Proposition 4.4,
not a new nonshellability construction. For a
specific known example, Benedetti--Lutz [11]
construct the 18-vertex PL 3-sphere
$S_{18,125}$ with a triple-trefoil knot on
three edges. Its barycentric subdivision
contains the triple-trefoil knot on six edges.
The bridge number is four, by the classical
connected-sum formula and the trefoil's
bridge number two (see [7, pp. 479--480]).
Venturello [12, Theorem 33 and Section 5.4]
states the nonconstructibility obstruction for
this example. There is an important recent
source correction: Benedetti--Menara
[13, Main Theorem E and Theorem 9.11] refute
the general constructibility bound $e\geq 2b$
claimed by Hachimori--Shimokawa, where $e$
and $b$ are the edge count and bridge number
of a knot. Their Theorem 9.7 establishes the
bound for links in constructible 3-spheres
or 3-balls when $e\leq8$ or $b\leq4$.
The present $e=6$, $b=4$ example therefore
remains nonconstructible, independently
of the general bound's failure. Nonshellability
also follows separately from the older
Ehrenborg--Hachimori [7, Theorem 5.1]
shellability bound $2b\leq e$.
Venturello's Table 4 gives the subdivision's
$f$-vector (including the empty face)
$$
(1,536,3536,6000,3000).
$$
This particular barycentric sphere is
nonconstructible and hence nonshellable.
Our theorem reconstructs it among all
simplicial spheres from the uncolored
facet-ridge graph. Venturello also obtains a
smaller balanced nonconstructible sphere
with 28 vertices and 176 facets in
Proposition 34; we do not assert the
reconstruction of that cross-flipped sphere
by this result.

The accompanying standard-library Python
verifier illustrates the local statements on
actual finite flag graphs for the boundaries
of simplices in dimensions one through four,
as well as a torus triangulation and a
suspension. It constructs the chambers and
adjacencies, checks square incidences,
alternating hexagons and the deleted-rank
components, and exhausts the eight local
binary swap patterns in the braid argument.
These are illustrative checks rather than
a finite enumeration purporting to prove
the unbounded-dimensional theorems.
The mathematical proof above gives the
general result. No prior proof code or
third-party triangulation dataset is used
in the verifier.

```python
#!/usr/bin/env python3
"""Illustrative finite checks for the uncolored chamber-graph proof."""
from collections import defaultdict, deque
from itertools import combinations, permutations, product


def component_sets(vertices, adj, skip=None):
    unseen = set(vertices)
    ans = []
    while unseen:
        start = min(unseen)
        stack = [start]
        unseen.remove(start)
        found = {start}
        while stack:
            v = stack.pop()
            for color, w in adj[v].items():
                if color != skip and w in unseen:
                    unseen.remove(w)
                    found.add(w)
                    stack.append(w)
        ans.append(frozenset(found))
    return set(ans)


def sd_facets(facets):
    return sorted({tuple(tuple(sorted(p[:i]))
                         for i in range(1, len(p)+1))
                   for f in facets for p in permutations(f)})


def chamber_graph(chambers):
    # Chambers are tuples whose slots give the vertex colors.
    k = len(chambers[0])
    panels = defaultdict(list)
    for u, flag in enumerate(chambers):
        assert len(flag) == k
        for i in range(k):
            panels[(i, flag[:i]+flag[i+1:])].append(u)
    adj = [dict() for _ in chambers]
    for (i, _), ends in panels.items():
        assert len(ends) == 2
        u, v = ends
        assert u != v and i not in adj[u] and i not in adj[v]
        adj[u][i] = v
        adj[v][i] = u
    assert all(len(a) == k and len(set(a.values())) == k for a in adj)
    assert len(component_sets(range(len(adj)), adj)) == 1
    return adj


def check_star_components(chambers, adj):
    for i in range(len(chambers[0])):
        stars = defaultdict(set)
        for u, flag in enumerate(chambers):
            stars[flag[i]].add(u)
        assert component_sets(range(len(adj)), adj, i) == {
            frozenset(x) for x in stars.values()}


def square_at(adj, u, i, j):
    vi, vj = adj[u][i], adj[u][j]
    return (set(adj[vi].values()) & set(adj[vj].values())) - {u}


def check_sd(facets):
    chambers = sd_facets(facets)
    adj = chamber_graph(chambers)
    k = len(chambers[0])
    squares = hexagons = 0
    for u in range(len(chambers)):
        for i, j in combinations(range(k), 2):
            square = square_at(adj, u, i, j)
            assert bool(square) == (j-i > 1)
            if square:
                assert square == {adj[adj[u][i]][j]}
                assert square == {adj[adj[u][j]][i]}
                squares += 1
        for i in range(1, k-1):
            cur = u
            walk = [u]
            for rank in (i, i-1)*3:
                cur = adj[cur][rank]
                walk.append(cur)
            assert cur == u and len(set(walk[:-1])) == 6
            hexagons += 1
    check_star_components(chambers, adj)
    return chambers, adj, squares, hexagons


def boundary(d):
    return list(combinations(range(d+2), d+1))


for d in range(1, 5):
    ch, adj, nsq, nhex = check_sd(boundary(d))
    print("Boundary simplex dimension", d, ": chambers", len(ch),
          "square incidences", nsq, "braid incidences", nhex)


# A closed triangulated torus, not a sphere: the mixed theorem's
# balanced normal-pseudomanifold setting also covers this example.
def torus_grid(m):
    def v(i, j):
        return (i % m)*m+(j % m)
    fs = []
    for i, j in product(range(m), repeat=2):
        a, b, c, d = v(i,j), v(i+1,j), v(i+1,j+1), v(i,j+1)
        fs.extend([tuple(sorted((a,b,c))), tuple(sorted((a,c,d)))])
    assert len(set(fs)) == 2*m*m
    return fs


ch, adj, nsq, nhex = check_sd(torus_grid(4))
print("Torus subdivision: chambers", len(ch),
      "square incidences", nsq, "braid incidences", nhex)


# Check the hexagon obstruction for all eight choices of swaps.
# Color 0 belongs to edges of the preceding rank; color 1 is a
# separate alternative for that rank; color 2 labels the other
# three edges. A closed walk must not use a color exactly once.
accepted = []
for switches in product(range(2), repeat=3):
    state = 0
    colors = []
    for s in switches:
        colors.append(state)
        colors.append(2)
        state ^= s
    closed_labels = state == 0
    no_singletons = all(colors.count(c) != 1 for c in set(colors))
    if closed_labels and no_singletons:
        accepted.append(switches)
assert accepted == [(0, 0, 0)]
print("Braid swap patterns: 8 tested, only zero switches admissible")


# A suspension: the chamber graph is the Cartesian product with K2.
ch, adj, _, _ = check_sd(boundary(3))
join = [flag+(("apex", side),) for flag in ch for side in range(2)]
jadj = chamber_graph(join)
k = len(ch[0])
for u in range(len(join)):
    for i in range(k):
        sq = square_at(jadj, u, i, k)
        assert sq == {jadj[jadj[u][i]][k]}
        assert sq == {jadj[jadj[u][k]][i]}
        # Every incident square has two distinct alternating labels.
        for j in range(i+1, k):
            assert bool(square_at(jadj, u, i, j)) == (j-i > 1)
check_star_components(join, jadj)
print("Suspension: chambers", len(join),
      "all cross squares and star components exact")
print("All illustrative exact checks passed.")
```

## References

[1] R. Blind and P. Mani-Levitska,
*Puzzles and polytope isomorphisms*,
Aequationes Mathematicae 34 (1987), 287--297.
DOI <https://doi.org/10.1007/BF01830678>.
Question 1 is cited for the sphere extension
in [3, Introduction].

[2] G. Kalai, *A simple way to tell a simple
polytope from its graph*, Journal of Combinatorial
Theory, Series A 49 (1988), 381--383,
DOI <https://doi.org/10.1016/0097-3165(88)90064-7>; and
*Telling a simple polytope from its graph*
(2009), <https://gilkalai.wordpress.com/2009/01/16/telling-a-simple-polytope-from-its-graph/>
(the conjecture is quoted in [3, Conjecture 1.2]).
Kalai also acknowledges Yang's complete
shellable-sphere sector in his 29 November 2024
update, <https://gilkalai.wordpress.com/2024/11/29/some-mathematical-news/>.

[3] C. Ceballos and J. Doolittle,
*Subword Complexes and Kalai's Conjecture on
Reconstruction of Spheres*,
Discrete & Computational Geometry 74 (2025),
23--48. DOI <https://doi.org/10.1007/s00454-025-00733-6>.
Conjecture 1.2, Section 2, Theorems 2.3, 3.4
and 5.1, Conjectures 4.17, 4.18 and 5.4,
and Section 6.
<https://link.springer.com/article/10.1007/s00454-025-00733-6>.

[4] Y. Yang, *Reconstructing a shellable sphere
from its facet-ridge graph*, arXiv:2401.04220v2,
4 July 2025 revision, Theorem 1.2.
<https://arxiv.org/abs/2401.04220v2>,
<https://arxiv.org/pdf/2401.04220v2>.
The author also discussed the all-shellable result
in her April 2026 Fields Institute lecture,
<https://www.fieldsinstitute.ca/talks/Solving-puzzles-shellable-simplicial-spheres>.

[5] Y. Yang, *Solving puzzles of shellable
simplicial spheres*, AMS Central Spring Sectional
Meeting, 2025, slides, "What's next?".
<https://jlmartin.ku.edu/AMS2025Spring/AMSCentralYirongYang.pdf#page=40>.
The slide explicitly asks about the flag and
balanced sphere cases.

[6] T. Holleben, *From points to complexes:
A concept of unexpectedness for simplicial
complexes*, Journal of the London Mathematical
Society 114(1) (2026), e70632,
Theorem 2.1 and its subsequent explanation
of the topological sphere definition.
DOI <https://doi.org/10.1112/jlms.70632>.

[7] R. Ehrenborg and M. Hachimori,
*Non-constructible Complexes and the Bridge Index*,
European Journal of Combinatorics 22 (2001),
475--489, Proposition 4.4, pp. 482--483.
DOI <https://doi.org/10.1006/eujc.2000.0477>.
<https://www.ms.uky.edu/~jrge/papers/knots.pdf>.

[8] A. Björner and K. Vorwerk,
*Connectivity of chamber graphs of buildings and
related complexes*, European Journal of
Combinatorics 31(8) (2010), 2149--2160,
Section 2.2 on missing-color edge labels
and residues. DOI
<https://doi.org/10.1016/j.ejc.2010.06.005>.

[9] S. Klavžar and I. Peterin,
*Characterizing Subgraphs of Hamming Graphs*,
Journal of Graph Theory 49 (2005), 302--312,
Lemma 3.1, Theorem 3.3 and Corollary 4.2.
DOI <https://doi.org/10.1002/jgt.20084>.
<https://users.fmf.uni-lj.si/klavzar/preprints/20084-scan.pdf>.

[10] M. Joswig, *Projectivities in Simplicial
Complexes and Colorings of Simple Polytopes*,
Mathematische Zeitschrift 240 (2002), 243--259.
DOI <https://doi.org/10.1007/s002090100381>.
<https://arxiv.org/abs/math/0102186>.
This is the older projectivity framework; for
the explicit topological-sphere bipartite
criterion we use [6, Theorem 2.1].

[11] B. Benedetti and F. H. Lutz,
*Knots in Collapsible and Non-Collapsible Balls*,
Electronic Journal of Combinatorics 20(3)
(2013), #P3.31.
<https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i3p31>.

[12] L. Venturello, *Balanced Triangulations
on few Vertices and an Implementation of
Cross-Flips*, Electronic Journal of
Combinatorics 26(3) (2019), #P3.61,
Table 4, Section 5.4, Theorem 33 and
Proposition 34 (p. 20).
DOI <https://doi.org/10.37236/8394>.
<https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i3p61/pdf/>.

[13] B. Benedetti and G. Menara,
*Constructible unshellable spheres*,
arXiv:2611.39748v3 (30 December 2026 revision),
Main Theorem E, Remark 2.3, Theorems 9.7
and 9.11.
<https://arxiv.org/abs/2611.39748v3>,
<https://arxiv.org/html/2611.39748v3>.

The source and priority screening used actual
primary or author versions of the cited works,
bounded current academic searches and a bounded
GitHub search. The older colored chamber
constructions, shellable reconstruction and
the known triangulation examples are credited.
No same-core assertion of the one-subdivision
versus arbitrary balanced target result was
found in that bounded screening. This does
not establish absolute priority or external
acceptance of the note.
