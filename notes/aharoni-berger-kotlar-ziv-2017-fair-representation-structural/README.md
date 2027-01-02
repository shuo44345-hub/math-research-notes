---
title: "Fair representation from short polytope edges, rank defects and pseudoforest blocks"
date: "2 January 2027"
---

# Abstract

For the almost-fair representation conjecture of Aharoni, Berger, Kotlar
and Ziv [1, Conjecture 2.2], we give three structural sufficient conditions.
The first is a more general convex-geometric rounding theorem: if each edge
of a binary polytope changes at most $k$ selected coordinates in either
direction, then any prescribed fractional point can be rounded with
one-sided additive error strictly less than $k\Delta$ for every row of a
nonnegative matrix of maximum column sum $\Delta$. The rounding preserves
any chosen linear objective in the desired direction; there is also a
distribution supported on good integral vertices with the prescribed
marginals. With $k=2$ and disjoint color classes this gives exactly the
conjectured floor-minus-one bound. It applies, for example, to matching
polytopes of forests whose longest path has at most four edges, including
connected trees of unbounded matching rank and maximum degree.

The other conditions are a rank-defect bound on unions of active color
classes and a pseudoforest condition on the interaction of common
direct-sum blocks with colors. The latter permits arbitrary fractional
covering parameters, even when the expected cardinality within a block
is not an integer. Explicit unbounded examples illustrate the scope.
These results are partial: the unrestricted conjecture is not resolved.

This is an AI-assisted mathematical research note, with exact illustrative
checks supplied in Appendix A and the accompanying Python file. The
general conclusions follow from the proofs, not finite experiments.
No external peer review or absolute priority is asserted.

# 1. Statement and previously known results

Let $E$ be a nonempty finite set and $M,N$ two matroids on $E$.
Throughout, unless explicitly stated otherwise, the matroids are
loopless, so the following numbers are finite:
$$
\zeta(M)=\max_{\varnothing\ne X\subseteq E}\frac{|X|}{r_M(X)},
\qquad
\zeta=\max\{\zeta(M),\zeta(N)\},
\qquad
\alpha=\frac1\zeta .
$$
Here $r_M$ is the rank function. A loop would make the covering
parameter infinite; with the convention $\alpha=0$, the desired bound
would be vacuous.

Write $D=\mathcal I(M)\cap\mathcal I(N)$ for the common independent
sets, and let $E=A_1\sqcup\cdots\sqcup A_m$ be a partition. In the final
published paper [1], the definition on p. 4 and Conjecture 2.2 on p. 5
give the following precise question.

**Conjecture (ABKZ, fractional form).** There exists $S\in D$ with
$$
|S\cap A_i|\ge \lfloor\alpha|A_i|\rfloor-1
\quad(1\le i\le m).                                           \tag{1}
$$

The earlier integer-cover form, Conjecture 1.11 in [1], replaces
$\zeta$ by the maximum of the two integer matroid covering numbers.
The floor is part of the formal definition; the abstract of [1] states
a stronger-looking unrounded expression. Our target is (1), not that
stronger real-valued expression. We use the final numbered
conjectures. Theorem 1.10 of [1] identifies $\zeta$ with the fractional
covering number of $D$.

Theorem 2.1 of [1] already gives $\lfloor |A_i|/\zeta(M)\rfloor$
simultaneously for one matroid. The path and two partition matroids
with parts of size two are known (indeed [1, Theorems 2.3--2.4] gives
a stronger path result using unrounded bounds). The complete
bipartite graph case with a partition into at most three parts is
also credited there. Theorem 2.5 concerns two complementary
spanning trees and one designated set. In [2, Theorem 1.1,
Corollary 1.2 and Section 1.2], the related integer-cover conjecture
is proved when the two matroids are duals of one another, the ground
set is the disjoint union of two bases, and the color partition has at
most three parts. The 2024 paper of Othman and Berger [3] treats
integer color targets in a single complete bipartite graph and gives a
bound of eleven on the spread of deviations for four colors.

Theorem 2.7 of [1] states a two-part result with the weakened
parameter $1/\zeta-1/|E|$. We do **not** claim the exact floor
version for two parts as a new result: it follows directly from
the truncation and one-hole argument already in its proof, as
explained in Section 4. Luo [12, Conjecture 5.5] records a stronger
unrounded two-part statement for the integer-cover parameter two;
this note does not claim that stronger statement.

Recent work of Balasubramanian, Kalyanasundaram and Velauthapillai [4]
gives deterministic logarithmic additive rounding in the general
weighted colored intersection of two matroids. Related subsequent
public repository work [11] claims a logarithmic algorithmic bound for general
multigraph b-matching from a feasible hull point, per-color loss
at most six for matching, and constant existential loss for two
strongly base-orderable matroids. Neither statement is the unrestricted floor-minus-one
conclusion. Our first theorem uses a different structural hypothesis,
and the two further conditions concern matroid ranks and direct-sum
color incidences.

We use standard matroid intersection, including its polyhedral form:
the convex hull of common independent-set indicators is
$$
P_D=\{x\ge0:\ x(X)\le r_M(X),\ x(X)\le r_N(X)
                          \text{ for every }X\subseteq E\},
\qquad x(X)=\sum_{e\in X}x_e .                                 \tag{2}
$$
In particular $\alpha\mathbf 1\in P_D$, directly by the definition
of $\zeta$. This is also the fractional-cover observation used in
[1, Theorem 1.10]. We do not introduce a new matroid intersection
min-max theorem.

# 2. A one-sided rounding theorem for binary polytopes

## 2.1. Statement

Let $P\subseteq [0,1]^n$ be a nonempty polytope all of whose
vertices belong to $\{0,1\}^n$. Suppose $k\ge1$ is an integer such
that each edge $[u,v]$ of $P$ satisfies
$$
|\{e:u_e=1,\ v_e=0\}|\le k,\qquad
|\{e:v_e=1,\ u_e=0\}|\le k.                                  \tag{3}
$$
Let $W=(w_{ie})$ be any nonnegative real matrix with column sums
at most $\Delta>0$. Fix $x^0\in P$, and set
$t_i=\sum_e w_{ie}x^0_e$. The rows need not have disjoint support.

**Theorem 1.** For every $c\in\mathbb R^n$, there is a vertex $v$ of
$P$ satisfying
$$
\sum_e w_{ie}v_e>t_i-k\Delta
                   \quad\text{for every row }i,
\qquad
c\cdot v\ge c\cdot x^0 .                                    \tag{4}
$$
Moreover $x^0$ belongs to the convex hull of
vertices satisfying the row inequalities in (4). Thus a distribution
on such vertices has mean $x^0$.

In particular, for the indicator rows of disjoint sets $A_i$ we may
take $\Delta=1$. When $k=2$ the integer bound in (4) is precisely
$$
v(A_i)\ge\lfloor x^0(A_i)\rfloor-1 .                          \tag{5}
$$
For $k=1$, the corresponding floor bound is the familiar one
available for matroid polytopes. The new sufficient condition here
allows edge exchanges deleting two (or, in the general statement,
$k$) elements, and does not assume the feasible sets form a matroid.

## 2.2. A face bound

Let $F$ be a nonempty face of $P$, of dimension $d$, and write
$U(F)$ for the set of coordinates that are not constant on $F$.
All remaining coordinates are fixed at zero or one.

For every vertex $v$ of $F$ we claim
$$
\sum_{e\in U(F)}v_e\le kd.                                    \tag{6}
$$
Indeed, the directions from $v$ along the incident edges of $F$
span the $d$-dimensional linear space parallel to its affine hull.
This is the elementary tangent-cone property at a polytope vertex:
the cone is generated by its edge directions, and its linear span
is the affine-hull direction space. Select $d$ linearly independent
such directions. If $e\in U(F)$ and $v_e=1$, then the $e$-coordinate
linear functional does not vanish on that space. At least one
selected direction therefore has a nonzero $e$-coordinate, and
because its other endpoint is binary, that coordinate decreases
from one to zero. Each direction deletes at most $k$ such
coordinates by (3), proving (6). Edges of a face are also edges of
the original polytope. By convexity, (6) holds for every point
of $F$.

This is a one-sided bound on the selected coordinates that can
vary in a face, not just a bound on the number of all varying
coordinates. The closely related Hamming-support face-dimension
observation appears in Ercan [10, Proposition 16.5] in the context
of Gaussian rounding. The cost and marginal preservation
techniques have numerous precedents; see the discussion below.

## 2.3. Iterated relaxation on nested faces

Start with the face $P$ itself and with every row active.
At each step, maximize $c\cdot x$ over the current face subject to
the active equalities $W_i x=t_i$, choosing an extreme point
$x$ of this feasible polytope. Initially $x^0$ is feasible.
Replace the current face by its minimal face $F$ containing $x$.
This restriction retains $x$ and therefore does not reduce the
current objective value. We always have $x\in\operatorname{relint}F$.

If $d=\dim F=0$, the selected point is a vertex of $P$ and we are
done. Otherwise let $C$ be the number of active rows. Extreme
point optimality implies that their restrictions to the direction
space of $F$ have rank at least $d$, and hence
$$
C\ge d .                                                      \tag{7}
$$
To see this, a nonzero direction in that space annihilated by
all active rows would permit sufficiently small moves in both
directions inside $F$ from its relative interior point $x$,
contradicting extremality.

For an active row define its still-variable mass to be
$$
R_i=t_i-\sum_{e\notin U(F)}w_{ie}x_e
   =\sum_{e\in U(F)}w_{ie}x_e .
$$
The fixed-coordinate contribution is permanent as we descend
through faces. If $R_i<k\Delta$, drop this row from the system of
active equalities. At any later integral vertex in the current
face its row sum is at least the fixed-coordinate contribution,
by nonnegativity of the weights, so it meets (4).

Such a row must exist. Otherwise, using (6), the column-sum
hypothesis and (7), we would have
$$
Ck\Delta
 \le \sum_{i\ \mathrm{active}}R_i
 = \sum_{e\in U(F)}\biggl(\sum_{i\ \mathrm{active}}w_{ie}\biggr)x_e
 \le \Delta\sum_{e\in U(F)}x_e
 \le \Delta kd
 \le \Delta kC .
$$
All inequalities would then be equalities and $C=d$.
The linear function
$$
y\longmapsto
\sum_{e\in U(F)}\biggl(\sum_{i\ \mathrm{active}}w_{ie}\biggr)y_e
$$
is at most $\Delta kd$ at every point of $F$ and attains
this value at $x\in\operatorname{relint}F$. It is consequently
constant throughout $F$. Adding the fixed-coordinate contributions
shows that the sum of the active row functionals is constant on
$F$. Their restrictions to the direction space have a nontrivial
linear dependence, so their rank is at most $C-1=d-1$.
This contradicts (7).

Dropping a row leaves the previous point feasible. Every
subsequent maximization therefore has objective value at least
that at the previous step. Each nonterminal step drops a row;
after all rows have been dropped, an extreme point of the face
without extra equalities is a vertex. The process terminates
with a vertex of $P$, with all still-active rows exact and all
dropped rows meeting (4), and $c\cdot v\ge c\cdot x^0$.

Finally let $\mathcal G$ be the finite collection of vertices
satisfying the row inequalities in (4). If $x^0$ were outside
$\operatorname{conv}\mathcal G$, strict separation would give a
vector $c$ with $c\cdot v<c\cdot x^0$ for every $v\in\mathcal G$,
contradicting the just-proved statement for this objective.
This proves the distribution assertion; the usual Carathéodory
bound on its support is at most $\dim P+1$.

The algorithmic description is an existence proof based on
exact polytope optimization; no assumption about a computationally
efficient description of an arbitrary $P$ is made. It is a
one-sided discrepancy bound, not a two-sided guarantee. Classical
iterative degree dropping for a single matroid and sparse degree
constraints is due to earlier work including Bansal, Khandekar
and Nagarajan and Király, Lau and Singh; see [5] and Bansal's
discussion in [6, Section 4.3]. More recent cost-preserving
dependent rounding and weighted discrepancy work includes
[7--9]. Our argument is specifically the selected-coordinate
face bound (6), its equality-case rank contradiction, and the
consequent strict one-sided bound for polytopes satisfying (3).
Neither objective-preserving rounding nor separation for exact
marginals is asserted to be a new technique.

## 2.4. Application to matroid intersection

**Corollary 2.** If the common independent-set polytope $P_D$
satisfies (3) with $k=2$, then ABKZ (1) holds, for every
partition of $E$ and every fractional parameter $\zeta$.
More strongly, there is a distribution on almost-fair common
independent sets with every marginal equal to $\alpha$.

This follows by applying Theorem 1 to (2), $x^0=\alpha\mathbf1$
and the color indicators.

For example, suppose that $M,N$ have a common direct-sum
decomposition (both are direct sums over the same blocks),
and in each block the maximum common independent-set size is
at most two. Then $P_D$ is a Cartesian product of binary
polytopes whose vertices in each factor have at most two
ones. An edge of a Cartesian product changes just one
factor, so (3) holds. This application does not depend on
the rank of either constituent matroid in isolation.
Matroid polytope factors, with their usual one-element
exchange directions, may also be included.

## 2.5. A connected high-rank matching example

Take a graph $G$ whose simple paths have at most four edges
and whose even cycles have at most four edges. In its
matching polytope, any two adjacent matching vertices $S,T$
have a connected symmetric difference, which is an
alternating path or even cycle. Here is the necessary
adjacency fact directly: if the difference had two or more
components, switching on one component in both matchings
would give two other feasible vertices with the same midpoint
as $S,T$. That midpoint could not lie in the relative interior
of the edge $[\mathbf1_S,\mathbf1_T]$, because a convex
representation of a point in a face uses only vertices
of that face. Thus the difference is connected, and the
length assumption implies at most two deletions in either
direction. For bipartite $G$ the matching family is the
intersection of its two star partition matroids, so Corollary 2
applies.

For a concrete connected family, let $b\ge6$ and let $T_b$ be
the tree with one center, $b$ children of the center, and
$b-1$ private leaves joined to each child. Its maximum
degree is $b$, it has $b^2$ edges, and its matching number
is $b$ (choose one private leaf edge at each child).
The star partition matroids have $\zeta=b$.
Every simple path has at most four edges. Consequently (1)
holds for every partition of its edges, with arbitrary
numbers of colors, and the stronger arbitrary-fractional-point
Theorem 1 holds on the matching polytope.

The matching family here is not a matroid: a center edge
at one child is incompatible with both a private leaf
edge at that child and a center edge at another, while
those latter two edges form a matching. This violates
independence augmentation. For even $b$, one may use
$b/2$ color classes, each consisting of the edges incident
with two distinct children. Each then has $2b$ edges
and its demand in (1) is one, so the family has unboundedly
many positive demands.

This colored example does not require the other two
criteria developed below. In fact it lies outside them:
the children form one side of the bipartition and the
center and private leaves the other. On the $b-1$ private
leaf edges at one child, all in one color, the rank in
the child-star matroid is one and in the other matroid
it is $b-1$. In the reversed direction, on all $b$ center
edges the ranks are $b$ and one, respectively, while
there are only $b/2$ active colors. Both directions
therefore violate the rank condition of Theorem 3.
Moreover any common direct-sum decomposition into
blocks would have to keep the edges at each vertex
together, since every pair of such edges is parallel in
one of the two matroids. The connected tree forces a
single block, meeting more than two colors, so Theorem 4's
condition fails for this partition.

# 3. A rank-defect criterion on the active colors

We retain the notation of Section 1. Set
$$
q_i=\max\{0,\lfloor\alpha|A_i|\rfloor-1\},
\qquad
C=\{i:q_i>0\},
\qquad
U_J=\bigcup_{i\in J}A_i .
$$
The colors in $C$ have positive demands. Those outside $C$
can be ignored.

**Theorem 3.** Suppose that for all nonempty $J\subseteq C$
and all $X\subseteq U_J$,
$$
r_M(X)\ge r_N(X)-|J| .                                       \tag{8}
$$
Then (1) holds. In particular this is true for every partition
whenever, on the whole ground set,
$$
r_M(X)\ge r_N(X)-1\quad\text{for every }X\subseteq E.           \tag{9}
$$
The roles of the two matroids may of course be interchanged.

**Proof.** If $C$ is empty take $S=\varnothing$. Otherwise use
the single-matroid result [1, Theorem 2.1] for $N$.
It gives an $N$-independent $I$ meeting each active class
in at least $q_i+1$ elements, since $\zeta(N)\le\zeta$.
Trim $I$ to exactly $q_i+1$ in each active class and
discard the inactive colors. Since $I$ is $N$-independent,
(8) gives
$$
r_M(I\cap U_J)\ge |I\cap U_J|-|J|
                    =\sum_{i\in J}q_i
                   \quad(J\subseteq C).                      \tag{10}
$$
The empty $J$ presents no condition. The rank test (10)
is the standard Rado condition for finding an $M$-independent
subset of $I$ with exactly $q_i$ elements of each active
color. For completeness, equip $I$ with a partition matroid
of capacities $q_i$. For any $T\subseteq I$ let $J$ consist
of active colors with $|(I\setminus T)\cap A_i|<q_i$.
Then (10) implies
$$
r_M(T)\ge \sum_{i\in J}q_i
                 -\sum_{i\in J}|(I\setminus T)\cap A_i|.
$$
The partition matroid's rank on $I\setminus T$ is
$$
\sum_{i\in J}|(I\setminus T)\cap A_i|
                         +\sum_{i\in C\setminus J}q_i .
$$
Hence every split in the matroid intersection min-max
formula has value at least $\sum_{i\in C}q_i$. There is
a common independent set of this size, necessarily
attaining every capacity. As a subset of $I$ it is still
independent in $N$. This proves (1).

The condition (8) is color dependent and allows a larger
rank defect where a subset meets several active classes.
The uniform condition (9), which in particular allows
noncomparable pairs, is a simple all-partitions corollary.
This argument uses the rank condition and the classical
Rado or matroid intersection theorem; the latter is not
a new result.

## 3.1. Noncomparable graphic matroids, noninteger parameter

Let $H$ be the complete graph on $s\ge9$ vertices except
for two disjoint missing edges $ab$ and $cd$, with
$a,b,c,d$ distinct. Label the remaining edges by themselves.
Let $G_M$ be obtained by identifying $a,b$, and $G_N$ by
identifying $c,d$ (parallel edges are retained).
Take $M,N$ to be the respective graphic matroids on the
same edge labels.

An identification of two vertices decreases the rank
of any edge subset of a graph by either zero or one:
on the spanning subgraph using that subset it decreases
the number of vertices by one, and decreases the number
of components by one if and only if the identified
vertices were in different components. Thus
$|r_M(X)-r_N(X)|\le1$ for every $X$. Theorem 3 applies.

The parameter is exactly
$$
n=\binom{s}{2}-2,\qquad
\zeta=\frac{n}{s-2}=\frac{s+1}{2}-\frac1{s-2}.                 \tag{11}
$$
Here is a direct density proof. In the first quotient,
a connected edge-subgraph that uses the merged vertex
and $t$ ordinary vertices has at most
$2t+\binom t2$ edges and rank $t$. For
$1\le t\le s-3$ its density is at most $(t+3)/2\le s/2$.
If it uses all $s-2$ ordinary vertices the number of edges
is at most $n$ and its rank is $s-2$. A connected
edge-subgraph avoiding the merged vertex has density
at most $(s-2)/2$ by the complete simple graph bound.
The density of any nonempty edge subset is a
rank-weighted average of its nonempty connected
components. The full quotient is connected, so its
density $n/(s-2)>s/2$ is the maximum. The second quotient
is symmetric. This proves (11), which is noninteger
for $s\ge9$.

The matroids are neither equal nor comparable. Indeed,
on the three edges $e=ac,\ f=bc,\ g=ad$, the set
$\{e,f\}$ is dependent in $M$ and independent in $N$;
$\{e,g\}$ is dependent in $N$ and independent in $M$;
and $\{f,g\}$ is independent in both. The singleton
$\{e\}$ and the two-element set $\{f,g\}$ also show
that the common family is not a matroid, by failed
augmentation. Both matroids have rank $s-2$, while the
ground-set size is $n$, so these are not the
two-complementary-base dual pairs discussed in [2].
Moreover $\lceil2\zeta\rceil=s+1$, and
$n\ge3(s+1)$ for $s\ge9$, so one may partition the
edge set into at least three positive-demand classes
(for example, three classes of size at least
$\lceil2\zeta\rceil$). The theorem gives (1) for all
partitions, not just these choices. This illustrates
a high-rank family with a genuinely fractional
covering parameter and nonmatroid common independence.

# 4. Pseudoforest interaction of common direct-sum blocks

Suppose $E$ is partitioned into nonempty blocks $V_b$,
and both $M$ and $N$ are direct sums of their respective
restrictions to these blocks. Assume that every block
meets at most two colors. Make a multigraph on the
colors: each block meeting two colors is one edge
between those colors; a block meeting a single color
is omitted from the multigraph. A pseudoforest is
a graph in which every connected component has at most
one cycle, with a pair of parallel edges counted as a
cycle of length two. Equivalently each component has
at most as many edges as vertices. These conditions
allow arbitrary rank and arbitrary block sizes.

**Theorem 4.** If this color multigraph is a pseudoforest,
then ABKZ (1) holds. In particular there is no requirement
that $\alpha|V_b|$ or the expected count
$\alpha|A_i\cap V_b|$ be integral.

We first prove the local ingredients, then the global
rounding.

## 4.1. A one-hole chain

The following is the old common-independent-set
interpolation mechanism [1, Lemma 3.2], with its
size-one extension spelled out. Suppose there is a
common independent set $T$ of size $h\ge1$. Any common
independent set $R$ of size $h$ or $h-1$ can be joined
to $T$ by a sequence of common independent sets
of those sizes, in which the count in any fixed color
changes by at most one at each step.

Indeed, if a size-$h$ current set differs from $T$,
remove an element outside $T$. At a size-$(h-1)$
current set $R$, augment in $M$ by an element
$t\in T\setminus R$. If $R+t$ is also independent in
$N$, take it. Otherwise its unique $N$-circuit contains
an element of $R\setminus T$: if not, that circuit
would be contained in the $N$-independent set $T$.
Delete this element, simultaneously making the swap
from $R$ to another size-$(h-1)$ common independent
set. Each such augmentation step increases $|R\cap T|$
by one, while any preparatory deletion was outside $T$.
Eventually the sequence reaches $T$. A deletion,
addition, or single swap changes a color count by at
most one. This argument makes no claim about reconfiguration
through size-$h$ sets alone.

## 4.2. Rounding the total size of one block

Fix a block $V_b$, and let
$$
F_b=\lfloor\alpha|V_b|\rfloor,\qquad
G_b=\lceil\alpha|V_b|\rceil .
$$
The restriction of $\alpha\mathbf1$ is in the local
common independent polytope $P_b$ by (2). We claim that
it is a convex combination of local common independent
sets whose sizes belong to $\{F_b,G_b\}$.

Indeed, intersecting $P_b$ with the upper cardinality
bound $x(V_b)\le G_b$ gives the common independent
polytope of the two matroids truncated at $G_b$, hence
an integral polytope by (2). Intersect it further with
$x(V_b)\ge F_b$. Every vertex of the resulting slice
strictly above the lower plane is already a vertex
of the first polytope. A vertex on the lower plane
is a vertex of its section $x(V_b)=F_b$. This section
is also the upper-cardinality face of $P_b$ truncated
at $F_b$, and is therefore integral. (If a section
is empty it contributes no vertices.) Thus the whole
slice is integral, and contains the restricted uniform
point. Since $G_b-F_b$ is zero or one, the claimed
convex combination follows.

Suppose the block meets two colors, with expected
counts $t_1,t_2$ and $t_1+t_2=\alpha|V_b|$.
Let integer quotas $p_1,p_2$ be chosen so that
$$
p_i\in\{\lfloor t_i\rfloor,\lceil t_i\rceil\},\qquad
h=p_1+p_2\in\{F_b,G_b\}.                                    \tag{12}
$$
For either designated endpoint color, there is a
local common independent set meeting its quota minus
one, and meeting the other quota exactly or better.
To prove the assertion, assume it is the second
color that may lose one, and aim to meet the first
quota $p_1$. If $h=0$ the empty set suffices. Otherwise
the preceding convex combination provides endpoint-heavy
sets $S_1,S_2$ with at least $p_1,p_2$ elements in
their respective colors: the maximum integer count
on a support of mean $t_i$ is at least $\lceil t_i\rceil$.

If $h=F_b$, trim each of these sets to size $h$
while preserving its indicated lower quota. This is
possible since $p_i\le h$. If $h=G_b>F_b$, the two
sets already have sizes $h-1$ or $h$, and there exists
a size-$h$ set because the convex combination has
mean cardinality $\alpha|V_b|>h-1$. If $F_b=G_b$ use the equal-size
case. In all cases we may use Section 4.1 to join the
two endpoint-heavy sets by a chain of sets of sizes
$h-1$ or $h$ (joining through a size-$h$ set if
necessary). The first endpoint has first-color
count at least $p_1$, and the second at most
$h-p_2=p_1$. At some point the first-color count is
exactly $p_1$. The size there is at least $h-1$, so
its other-color count is at least $p_2-1$. Interchanging
colors proves the other designation.

If a block meets one color, there is simply a common
independent set meeting any integer local quota
$\lfloor\alpha|V_b|\rfloor$ or
$\lceil\alpha|V_b|\rceil$, by the same convex combination.
No loss is necessary.

The original two-part bound (1) is already implicit
in the old proof of Theorem 2.7 of [1]. Indeed, in
its truncation to size $g=\lfloor\alpha|E|\rfloor$
the uniform fractional support of size-$g$ sets has
mean color counts $g|A_i|/|E|$.
For each of the two colors
$$
\left\lceil g|A_i|/|E|\right\rceil
                 \ge \lfloor\alpha|A_i|\rfloor ,
$$
since the difference before rounding is less than
one. Endpoint-heavy sets for these two integer
targets exist, their targets sum to at most $g$,
and the one-hole chain gives a representative meeting
both targets minus one. In particular the local chain
reasoning above is not claimed as new for a single
two-color block. The further ingredient here is the
coordinated accounting of the losses across overlapping
colors in many blocks.

## 4.3. Global flow and orientation

For each nonempty incidence of color $i$ with block
$V_b$ put $t_{bi}=\alpha|V_b\cap A_i|$. We choose
integer quotas $p_{bi}$ simultaneously with
$$
\begin{split}
\lfloor t_{bi}\rfloor &\le p_{bi}\le\lceil t_{bi}\rceil,\\
F_b&\le \sum_i p_{bi}\le G_b,\\
\lfloor\alpha|A_i|\rfloor
 &\le \sum_b p_{bi}\le \lceil\alpha|A_i|\rceil .
\end{split}                                                  \tag{13}
$$
This is an integral network flow problem. Use directed
arcs from a source to each block with capacity interval
$[F_b,G_b]$, arcs from blocks to their incident colors
with intervals $[\lfloor t_{bi}\rfloor,\lceil t_{bi}\rceil]$,
and arcs from colors to a sink with intervals given by
the last line of (13). An additional arc from the sink
to the source with interval $[0,|E|]$ closes a circulation.
The actual values $t_{bi}$ give a feasible fractional
circulation since $\alpha\le1$. All bounds are integers,
so the integral circulation theorem gives (13).
Equivalently, this is integrality of the node-arc incidence
matrix with integral upper and lower bounds.

Orient the multigraph of two-color blocks so that each
color has indegree at most one. For every tree component
choose a root and orient away from it. In each unicyclic
component orient the cycle cyclically and direct each
attached tree away from the cycle; this works also for
a two-edge parallel cycle. Thus the pseudoforest hypothesis
ensures this orientation.

For a two-color block corresponding to a directed edge,
use Section 4.2 with its head as the designated color
that may lose one. Its tail meets its quota. For a
one-color block the quota is met. Since each color is
a head at most once, the union $S$ of all these local
common independent sets satisfies
$$
|S\cap A_i|\ge\sum_b p_{bi}-1
                     \ge\lfloor\alpha|A_i|\rfloor-1 .
$$
Both matroids are direct sums over the blocks, so their
local common independent sets unite to a global common
independent set. This proves Theorem 4, including
noninteger local expected cardinalities.

## 4.4. Examples with unbounded local ranks and many colors

Let $m\ge4$ colors form a cycle. For each successive
pair $i,i+1$ (indices modulo $m$), take a disjoint
complete bipartite graph $K_{r,r}$, where $r$ is even
and $r\ge6$. Color its edges by checkerboard parity
of the two endpoint indices: assign even parity to
color $i$ and odd parity to color $i+1$. Take the
two star partition matroids on the disjoint union
of these graphs. The parameter is $\zeta=r$, and
each color receives half the edges of each of two
blocks, hence $r^2$ edges in all. Its target in (1)
is $r-1$. The color multigraph is a cycle, so
Theorem 4 applies. The example has arbitrary
numbers of active colors and unbounded local ranks.

Neither Corollary 2 nor Theorem 3 covers this partition.
A single $K_{r,r}$ has two alternating perfect matchings
whose union is a single $2r$-cycle. Their indicator
segment is an edge of its matching polytope: restrict
coordinates to that cycle and maximize cardinality
at $r$; the only two vertices on the resulting
face are those matchings. The edge deletes $r>2$
elements on either side. In a product with the other
blocks this remains an edge. Also, in one color
a row star comprises $r/2$ edges; their ranks in
the two matroids are one and $r/2$. A column star
gives the reversed ranks. The defect $r/2-1>1$
violates (8) for a single active color in either
direction. These examples are not the already
known path case or the single $K_{n,n}$ instance
with at most three colors.

Noninteger local totals can be illustrated separately
by taking cycle blocks $K_{3,3}$, each split into
four and five edges (the assignment can alternate),
and adding a single-color $K_{4,4}$ block in a new
color. The global parameter is four. Every cycle
block has fractional expected size $9/4$, not an
integer, but the same flow and one-hole proof
applies. Appendix A checks concrete choices of
integer flow quotas and resulting local matchings
for several such cycles, as well as integer-size
cycle examples.

# 5. Scope of the results

The three sufficient conditions have different origins.
Theorem 1 is formulated for arbitrary binary polytopes and
gives a prescribed-mean, objective-preserving, one-sided
rounding result under a local edge condition. Theorem 3
depends on inequalities for ranks on active color unions.
Theorem 4 allows unrestricted common-independent behavior
within each block, but controls how their loss budgets
interact across colors. In particular none requires the
global partition to have only two or three parts. We
make no assertion that every matroid intersection satisfies
any of these conditions, and do not claim (1) in full
generality. The note does not address the separate
balancing-of-two-common-sets conjecture, Conjecture 3.5
of [1], or the general covering-number conjectures.

The prior-art screen comprised the original paper,
current academic titles and abstracts and a bounded
GitHub code search. Relevant earlier results and
closely related rounding techniques are explicitly
credited. No matching general short-edge selected-mass
bound, active-color rank-defect condition or pseudoforest
block theorem was found in the material screened; this
is not a certification of absolute priority.

# References

[1] R. Aharoni, E. Berger, D. Kotlar and R. Ziv,
*Fair representation in the intersection of two matroids*,
Electronic Journal of Combinatorics 24(4) (2017), P4.10.
Final journal PDF, pp. 4--7, Conjectures 1.11 and 2.2,
Theorems 1.10, 2.1, 2.3--2.7, Lemmas 3.1--3.2 and the
proof of Theorem 2.7.
[DOI](https://doi.org/10.37236/6946);
[PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v24i4p10/pdf/).

[2] H. Akrami, S. Liu, R. Raj and L. A. Végh,
*Matroids are equitable*, Combinatorica 46 (2026), article 22.
Theorem 1.1, Corollary 1.2 and Section 1.2, Conjecture 1.15.
[DOI](https://doi.org/10.1007/s00493-026-00217-y).

[3] A. Othman and E. Berger, *Almost fair perfect matchings in
complete bipartite graphs*, Discrete Mathematics 347(4) (2024),
113865. [DOI](https://doi.org/10.1016/j.disc.2023.113865).

[4] S. Balasubramanian, B. Kalyanasundaram and M. Velauthapillai,
*Achieving fairness with hard constraints in scheduling, matching,
and matroid intersection*, arXiv:2612.47190v1
(29 December 2026), abstract.
[arXiv](https://arxiv.org/abs/2612.47190v1).

[5] T. Király, L. C. Lau and M. Singh, *Degree bounded matroids
and submodular flows*, Combinatorica 32(6) (2012), 703--720.
[DOI](https://doi.org/10.1007/s00493-012-2760-6).

[6] N. Bansal, *On a generalization of iterated and randomized
rounding*, Theory of Computing 20(6) (2024), 1--23, Section 4.3.
[DOI](https://doi.org/10.4086/toc.2024.v020a006).

[7] L. Rohwedder, A. Rouhani and L. Wennmann,
*Cost preserving dependent rounding for allocation problems*,
ICALP 2025, LIPIcs 334, 127:1--127:20.
[DOI](https://doi.org/10.4230/LIPIcs.ICALP.2025.127).

[8] K. Bérczi, S. Liu, V. Reis and J. Tarnawski,
*Weighted equitability and matroid-constrained discrepancy*,
arXiv:2608.13983v1 (14 August 2026), abstract.
[arXiv](https://arxiv.org/abs/2608.13983v1).

[9] M. Cherniavskii, A. Kupavskii, S. Moiseev and
A. Shekhovtsov, *Approximation algorithms via discrepancy
with hard constraints*, arXiv:2610.16079v1 (12 October
2026), abstract.
[arXiv](https://arxiv.org/abs/2610.16079v1).

[10] E. Ercan, *Matrix balancing in every norm: positive
multipliers and sharp Schatten discrepancy*, Hexagon preprint
2612.02167v1 (December 2026), Proposition 16.5 and the
related Gaussian rounding discussion.
[Versioned record](https://hexagonmath.org/2612.02167v1).

[11] Public repository note, *Fair rounding beyond bipartite
matching and the linear obstruction for three matroids*,
30 December 2026. Abstract/status only was checked, not
its proofs.
[Pinned repository file](https://github.com/blakestone-x/math/blob/2b9a6f8ab9e9b8405199469d38f562b806859057/Combinatorics/BalasubramanianKalyanasundaramVelauthapillai-FairRounding-GeneralBMatching-ThreeMatroidSharpBoundary-20261230/manuscript.tex).
The abstract claims logarithmic rounding for general multigraph
b-matchings in the integral hull, per-color loss at most six for
matching, constant existential loss for two strongly base-orderable
matroids, and a linear obstruction for three partition matroids. It has a
different scope from our floor-minus-one condition.

[12] R. Luo, *Cyclic base orderings of matroids*, MIT PRIMES
manuscript, 18 March 2024, p. 11, Conjecture 5.5.
[PDF](https://math.mit.edu/research/highschool/primes/materials/2023/Luo.pdf).

# Appendix A. Exact illustrative verification

The following standalone Python 3 program uses only the
standard library. All numerical comparisons are integral
or rational; no numerical LP tolerance is used. It enumerates
the matchings of two small depth-two trees, checks the
connected symmetric differences, tests weighted one-sided
loss and cost comparisons for finite objective examples,
checks the rank-gap and density examples, exhausts the two-color
local matching quotas for $K_{3,3}$ at parameters $1/3$
and $1/4$, constructs quota assignments and matchings for
several cycles, and checks the checkerboard witnesses.
The checks illustrate the formulas and constructions; they
are not an exhaustive proof of the general rounding theorem,
nor a claim that all possible weighted objectives have been
enumerated. Run:

`python3 -B verify.py`

The standalone file is exactly the code below; its actual
output is stored separately in `verification.txt`.

```python
#!/usr/bin/env python3
"""Exact illustrative checks for the structural theorems; not the proofs."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor


def members(mask, n):
    return [i for i in range(n) if mask >> i & 1]


def matching_masks(edges):
    def visit(i, used, mask):
        if i == len(edges):
            yield mask
            return
        yield from visit(i + 1, used, mask)
        u, v = edges[i]
        if u not in used and v not in used:
            yield from visit(i + 1, used | {u, v}, mask | (1 << i))
    return list(visit(0, set(), 0))


def connected_edges(edges, mask):
    remaining = set(members(mask, len(edges)))
    if not remaining:
        return False
    i = remaining.pop()
    seen = set(edges[i])
    while remaining:
        hits = {j for j in remaining if seen.intersection(edges[j])}
        if not hits:
            return False
        for j in hits:
            seen.update(edges[j])
        remaining -= hits
    return True


def depth_two_tree(b):
    return [(0, i) for i in range(1, b + 1)] + [
        (i, b + 1 + (i - 1) * (b - 1) + j)
        for i in range(1, b + 1) for j in range(b - 1)
    ]


def weighted_objective_checks(edges, masks, b):
    # Uniform fractional point 1/b lies in the matching polytope.
    # Check exact strict losses and objective comparisons by enumeration.
    n = len(edges)
    x = [F(1, b)] * n
    objective_cases = 0
    minimum_good = len(masks)
    chosen = [members(v, n) for v in masks]
    for t in range(10):
        rows = [[F((7 * j + 5 * t + i * (j + 3)) % 3, 2)
                 for j in range(n)] for i in range(2)]
        delta = max(sum(row[j] for row in rows) for j in range(n))
        assert delta > 0
        targets = [sum(row[j] * x[j] for j in range(n)) for row in rows]
        good = [S for S in chosen if all(
            sum(rows[i][j] for j in S) > targets[i] - 2 * delta
            for i in range(len(rows))
        )]
        assert good
        minimum_good = min(minimum_good, len(good))
        for h in range(15):
            c = [((17 * j + 11 * h + 3 * j * h + t) % 13) - 6
                 for j in range(n)]
            assert max(sum(c[j] for j in S) for S in good) >= sum(
                c[j] * x[j] for j in range(n))
            objective_cases += 1
    return objective_cases, minimum_good


def tree_checks():
    for b in (3, 4):
        edges = depth_two_tree(b)
        masks = matching_masks(edges)
        assert len(edges) == b * b
        assert len(masks) == 2 * b ** b
        assert max(v.bit_count() for v in masks) == b
        connected_pairs = 0
        for u, v in combinations(masks, 2):
            if connected_edges(edges, u ^ v):
                assert (u & ~v).bit_count() <= 2
                assert (v & ~u).bit_count() <= 2
                connected_pairs += 1
        cases, good = weighted_objective_checks(edges, masks, b)
        print(f"T_{b}: matchings={len(masks)}, "
              f"connected-difference pairs={connected_pairs}, "
              f"weighted objective cases={cases}, min good={good}")


def graphic_edges(s):
    # a,b,c,d are 0,1,2,3. The common edge labels exclude ab and cd.
    H = [e for e in combinations(range(s), 2)
         if e not in ((0, 1), (2, 3))]
    P = [(0 if u == 1 else u, 0 if v == 1 else v) for u, v in H]
    Q = [(2 if u == 3 else u, 2 if v == 3 else v) for u, v in H]
    return H, P, Q


def graphic_rank(edges, mask, n):
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    r = 0
    for i in members(mask, len(edges)):
        u, v = edges[i]
        u, v = find(u), find(v)
        if u != v:
            parent[u] = v
            r += 1
    return r


def vertex_density(edges):
    V = sorted({u for e in edges for u in e})
    best = F(0)
    for size in range(2, len(V) + 1):
        for W in combinations(V, size):
            W = set(W)
            count = sum(u in W and v in W for u, v in edges)
            best = max(best, F(count, size - 1))
    return best


def graphic_checks():
    for s in (4, 5, 6):
        H, P, Q = graphic_edges(s)
        gap = max(abs(graphic_rank(P, mask, s) -
                      graphic_rank(Q, mask, s))
                  for mask in range(1 << len(H)))
        assert gap == 1
        print(f"graphic s={s}: all {1 << len(H)} subsets, rank gap={gap}")
    for s in (9, 10, 11, 12):
        H, P, Q = graphic_edges(s)
        n = len(H)
        assert n == s * (s - 1) // 2 - 2
        zeta = F(s + 1, 2) - F(1, s - 2)
        assert zeta == F(n, s - 2)
        assert zeta.denominator > 1
        assert vertex_density(P) == vertex_density(Q) == zeta
        assert n >= 3 * ceil(2 * zeta)
        e, f, g = (H.index(pair) for pair in ((0, 2), (1, 2), (0, 3)))
        assert graphic_rank(P, (1 << e) | (1 << f), s) == 1
        assert graphic_rank(Q, (1 << e) | (1 << g), s) == 1
        assert graphic_rank(P, (1 << f) | (1 << g), s) == 2
        assert graphic_rank(Q, (1 << f) | (1 << g), s) == 2
        print(f"graphic s={s}: n={n}, zeta={zeta}, "
              f"three active classes possible, exchange fails")


def complete_bipartite(r):
    return [(u, r + v) for u in range(r) for v in range(r)]


def local_options(A, n, denom):
    t1, t2 = F(A.bit_count(), denom), F(n - A.bit_count(), denom)
    return [(q, q2) for q in sorted({floor(t1), ceil(t1)})
            for q2 in sorted({floor(t2), ceil(t2)})
            if floor(t1 + t2) <= q + q2 <= ceil(t1 + t2)]


def local_checks():
    edges = complete_bipartite(3)
    masks = matching_masks(edges)
    full = (1 << len(edges)) - 1
    for denom in (3, 4):
        checks = 0
        for A in range(full + 1):
            for q, q2 in local_options(A, len(edges), denom):
                h = q + q2
                for tail_first in (True, False):
                    need1 = q - (not tail_first)
                    need2 = q2 - tail_first
                    assert any(max(0, h - 1) <= S.bit_count() <= h and
                               (S & A).bit_count() >= need1 and
                               (S & (full ^ A)).bit_count() >= need2
                               for S in masks)
                    checks += 1
        print(f"K_3,3 alpha=1/{denom}: exhaustive local checks={checks}")


def fractional_cycle_checks():
    # K_3,3 blocks; denominator 4 is realized by an additional
    # one-color K_4,4 block, not part of the cycle.
    edges = complete_bipartite(3)
    masks = matching_masks(edges)
    full = (1 << len(edges)) - 1
    for denom in (3, 4):
        for m in (4, 5, 7, 8):
            As = []
            for e in range(m):
                size = 4 + e % 2
                As.append(sum(1 << j for j in range(9)
                              if (j + 2 * e) % 9 < size))
            ts = [F(A.bit_count(), denom) for A in As]
            total_block = F(9, denom)
            totals = [ts[i] + total_block - ts[(i - 1) % m]
                      for i in range(m)]
            options = [local_options(A, 9, denom) for A in As]
            qs = next(q for q in product(*options) if all(
                floor(totals[i]) <= q[i][0] + q[(i - 1) % m][1]
                <= ceil(totals[i]) for i in range(m)))
            left, right = [], []
            for i, A in enumerate(As):
                h = sum(qs[i])
                S = next(S for S in masks
                         if max(0, h - 1) <= S.bit_count() <= h
                         and (S & A).bit_count() >= qs[i][0]
                         and (S & (full ^ A)).bit_count() >= qs[i][1] - 1)
                left.append((S & A).bit_count())
                right.append((S & (full ^ A)).bit_count())
            counts = [left[i] + right[(i - 1) % m] for i in range(m)]
            assert all(counts[i] >= floor(totals[i]) - 1 for i in range(m))
            print(f"cycle alpha=1/{denom}, m={m}: "
                  f"rounded={qs}, final={counts}")


def checkerboard_checks():
    for r in (6, 8, 10):
        edges = complete_bipartite(r)
        # Alternating 2r-cycle: two adjacent full matching vertices.
        a = sum(1 << (i * r + i) for i in range(r))
        b = sum(1 << (i * r + (i + 1) % r) for i in range(r))
        assert connected_edges(edges, a ^ b)
        assert (a & ~b).bit_count() == (b & ~a).bit_count() == r
        # Checkerboard color class in a single row or column is half a star.
        assert sum(v % 2 == 0 for v in range(r)) == r // 2
        assert r // 2 - 1 >= 2
        # Explicit locally fair or one-hole matching, tail color even.
        q = r // 2
        pi = list(range(r))
        for j in range(q // 2):
            pi[2 * j], pi[2 * j + 1] = pi[2 * j + 1], pi[2 * j]
        S = [(i, pi[i]) for i in range(r)]
        if q % 2:
            i = next(i for i, (u, v) in enumerate(S) if (u + v) % 2 == 0)
            S.pop(i)
        assert len({u for u, v in S}) == len({v for u, v in S}) == len(S)
        even = sum((u + v) % 2 == 0 for u, v in S)
        odd = len(S) - even
        assert even == q and odd >= q - 1
        assert even + odd >= r - 1
        print(f"checkerboard r={r}: local=({even},{odd}), "
              f"global per color={even + odd}, long edge deletion={r}")


if __name__ == "__main__":
    tree_checks()
    graphic_checks()
    local_checks()
    fractional_cycle_checks()
    checkerboard_checks()
    print("All finite illustrative checks passed (exact arithmetic).")
```
