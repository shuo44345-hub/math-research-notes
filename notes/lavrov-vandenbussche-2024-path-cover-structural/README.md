---
title: "Shadow path lifting and structural cases of the Lavrov--Vandenbussche path-cover conjecture"
---

# Abstract

Lavrov and Vandenbussche conjectured that an ordered
bipartite graph with parts $X,Y$ admits a vertex-disjoint
path cover of $X$ by at most
$\max_{S\subseteq X}(|S|-|\Lambda(S)|)$ paths, where
$\Lambda(S)$ consists of the vertices in $Y$ with at least
two neighbors in $S$. We prove several structural cases,
including ones with unbounded degrees in $X$ and with
degrees at most three in $Y$. First we characterize when
every linear forest of the pair shadow of a hypergraph of
rank at most three lifts using distinct hyperedge labels.
This gives a sufficient condition for the stronger
independence-number bound. A directed path partition
argument handles arbitrary-size hyperedges with private
vertices, provided the subhypergraph of edges without
private vertices has this linear-forest lifting property.
In the special case where those edges all have size at
most two, it also gives an exact formula for the
deficiency. We then prove the conjecture for a rank-three
hypergraph whose triples contain one fixed vertex and,
more generally under a clique-component condition, for an
independent set meeting all triples. A different
link-orientation criterion for independent sets meeting
the triples allows arbitrary pair shadows outside that
set and gives the stronger independence-number bound.
Explicit examples establish that these classes include
connected graphs of unbounded order outside the previously
established maximum-degree-three and complete-shadow cases.
We do not resolve the conjecture for all rank-three
hypergraphs.

# 1. Problem and notation

Let $G$ be a finite bipartite graph with specified parts
$X$ and $Y$. For $S\subseteq X$, put

$$
 \Lambda_G(S)=\{y\in Y:|N_G(y)\cap S|\geq2\},
 \qquad
 d(G)=\max_{S\subseteq X}(|S|-|\Lambda_G(S)|).
$$

Write $p(G)$ for the minimum number of pairwise
vertex-disjoint paths whose union covers $X$. The paths
are not required to cover $Y$. A singleton of $X$ is an
allowed path. We may trim every nontrivial path to have
both ends in $X$, and discard paths not intersecting $X$.

Conjecture 1 of Lavrov and Vandenbussche [1], p. 2,
asserts that

$$
 p(G)\leq d(G).
 \tag{1}
$$

For the hereditary problem of covering every specified
subset of $X$ without using the other vertices in $X$,
the deficiency is also a necessary bound: each path
uses at least one distinct internal vertex of $Y$ for
each of its $X$ vertices except the first. This necessity
does not assert equality between $p(G)$ and $d(G)$ for
an individual graph. In the converse discussion on
p. 2 of [1], the displayed inequality on the deficiency
should be $\leq k$, as follows from
$|\Lambda(S)|\geq |S|-k$ for every $S$.

We use the labeled hypergraph formulation in [1],
Section 1.3. Its vertex set is $X$ and its edge with
label $y\in Y$ has support $N_G(y)$. Equal supports with
different labels are allowed; indeed, they correspond to
different vertices in the simple incidence graph.
A Berge path is a sequence of distinct vertices
$x_0,\ldots,x_a$ and distinct labels $e_1,\ldots,e_a$
such that $\{x_{i-1},x_i\}\subseteq e_i$ for each $i$.
Here and below we write a label also for its support.
A cover uses mutually disjoint vertex sets and mutually
distinct labels across all its paths. It is equivalent to
a path $X$-cover in $G$.

For a labeled hypergraph $H$ we use $p(H)$ and $d(H)$ for
these same quantities. We may discard supports of size
zero or one: this changes neither quantity. Unless stated
otherwise we have made this deletion. The rank of a
hypergraph is the maximum size of an edge support.
The pair shadow $K(H)$ is the simple graph on $X$ with
edge $uv$ when some label contains both $u$ and $v$.
Its independence number is denoted by $\alpha(H)$.
An independent set in this graph has empty
$\Lambda_G(S)$, so

$$
 \alpha(H)\leq d(H).
 \tag{2}
$$

We will use the classical Gallai--Milgram theorem [2]:
the vertices of any finite digraph can be partitioned
into at most the independence number of its underlying
undirected graph many directed paths. In particular the
same bound holds for ordinary undirected graphs. Any
oppositely directed pair of arcs can be replaced by one
of its directions without changing the underlying graph,
so the standard theorem for orientations suffices here.
The novelty claimed below concerns the lifting and
deficiency arguments for the labeled hypergraph, not
Gallai--Milgram itself or the ordinary matching theorem.

# 2. Lifting forests of the pair shadow

A linear forest is an ordinary simple graph all of whose
components are paths, including singleton vertices.
We say that $H$ has the linear-forest lifting property
if every linear forest contained in $K(H)$ admits an
injective assignment of its edges to labels of $H$,
each containing the corresponding pair. This is a
condition on all linear forests, not merely on
individual paths.

For a shadow pair $q=\{u,v\}$ write

$$
 N(q)=\{e\in E(H):q\subseteq e\},
 \qquad c(q)=|N(q)|.
$$

## 2.1. General sufficient condition

If $H$ has the linear-forest lifting property, then

$$
 p(H)\leq\alpha(H)\leq d(H).
 \tag{3}
$$

Indeed, take an ordinary path partition of the shadow
with at most $\alpha(H)$ paths by Gallai--Milgram,
and assign distinct labels to all edges of that partition.

In particular, if $H$ has rank at most $r$, where $r\geq2$,
and every shadow pair has codegree at least $r-1$, it
has the lifting property. To see this, fix a linear
forest and any nonempty subset $Q$ of its edges.
Each edge label of $H$ contains at most $r-1$ pairs
from $Q$, because the restriction of a forest to at
most $r$ vertices is acyclic. Therefore, if
$N(Q)=\bigcup_{q\in Q}N(q)$, incidence counting gives

$$
 (r-1)|Q|\leq
 \sum_{q\in Q}|N(q)|
 \leq(r-1)|N(Q)|.
$$

Hall's matching theorem assigns distinct labels.
This high-codegree observation alone is elementary;
the next condition allows many pairs of codegree one.

## 2.2. An exact obstruction at rank three

**Theorem 1.** Suppose $H$ has rank at most three. Then
$H$ has the linear-forest lifting property if and only
if there is no ordinary shadow path

$$
 x_0,x_1,\ldots,x_k,\qquad k\geq2,
$$

whose consecutive pairs $q_i=\{x_{i-1},x_i\}$ have
label sets of the following form, for distinct labels
$f_1,\ldots,f_{k-1}$:

$$
 \begin{aligned}
 N(q_1)&=\{f_1\},\\
 N(q_i)&=\{f_{i-1},f_i\} &&(2\leq i\leq k-1),\\
 N(q_k)&=\{f_{k-1}\}.
 \end{aligned}
 \tag{4}
$$

In particular $f_i$ has the three-vertex support
$\{x_{i-1},x_i,x_{i+1}\}$. We call (4) a tight
label strip. The characterization concerns the lifting
property; a strip need not prevent the conjectured
path-cover bound.

**Proof.** A strip has $k$ pairs but only $k-1$
available labels, so is not liftable.

Conversely, suppose some linear forest is not liftable.
Hall's theorem gives a set $Q$ of its pairs with
$|N(Q)|<|Q|$. Form the bipartite incidence graph between
these pairs and their available labels. No pair is
isolated, by the definition of the shadow, and no
label is isolated, by the definition of $N(Q)$. Some
connected component has $a$ pair vertices and $b$
label vertices with $a>b$.

Every label has degree at most two in this graph:
three distinct forest edges on three vertices would
form a triangle. Connectedness implies that this
component has at least $a+b-1$ incidences, while the
degree bound gives at most $2b$. Consequently
$a=b+1$, the incidence graph of the component is a tree,
and every label vertex has degree exactly two.

Contract each of these degree-two label vertices to
an edge between its two pair neighbors. The result is
a simple tree on the $a$ distinct pairs. The joined
pairs must share an endpoint, since the label has at
most three vertices. Within an ordinary linear forest,
each edge has at most two other edges sharing an
endpoint with it. Thus this contracted tree has
maximum degree two: it is a path. More precisely it
is a consecutive segment of the edge sequence of a
component of the original linear forest. The tree
has at least two vertices since $b\geq1$.

Each incident label of every pair of this component is
included in the incidence graph and lies in that same
component. Hence the end pairs have *global* codegree
one and the internal pairs have global codegree two,
with the distinct connecting labels exactly as in
(4). This is the required strip. $\square$

## 2.3. A readily checked condition with rare pairs

On the set of shadow pairs of codegree one or two,
make an auxiliary simple graph by joining two
distinct pairs when they occur in a common label.
If each connected component of this auxiliary graph
has at most one pair of codegree one, then (4) is
impossible: the two end pairs of any strip would be
distinct codegree-one vertices in the same component.
Thus every such rank-three hypergraph satisfies
(3). This condition is sufficient, not necessary,
and is independent of any upper bound on the number
of labels containing a given vertex of $X$.

# 3. Hyperedges with private vertices

A private vertex means a vertex contained in exactly
one edge label after deletion of the supports of
size at most one. Let $L$ be the set of private
vertices and $U=X\setminus L$. Partition the labels
into $E_0,E_1,E_+$ according as they contain zero,
one, or at least two vertices of $L$.

Let $K_0$ be the pair shadow of the subhypergraph on
$U$ with label set $E_0$. For $I\subseteq U$ define

$$
 t(I)=|\{e\in E_1:e\cap I\ne\varnothing\}|.
$$

**Theorem 2.** Suppose the subhypergraph on $U$
with label set $E_0$ has the linear-forest lifting
property. No rank restriction is imposed on the
other labels. Then

$$
 \begin{split}
 p(H)&\leq B(H)\leq d(H),\\
 B(H)&=|L|-|E_+|
       +\max_{I\ \mathrm{independent\ in}\ K_0}
          (|I|-t(I)).
 \end{split}
 \tag{5}
$$

If every label in $E_0$ has size at most two,
then the property is automatic and furthermore
$B(H)=d(H)$.

**Proof.** For each $e\in E_1$ write $\ell_e$
for its unique private vertex. Form a digraph $D$
on $U$ together with these $\ell_e$. Put both
directions of every adjacency of $K_0$ in $D$.
For each $e\in E_1$ put arcs from $\ell_e$ to
all vertices of $e\cap U$. These are the only
arcs incident with $\ell_e$; in particular it has
no incoming arcs. Distinct such vertices are not
adjacent. For any independent $I$ of $K_0$, all
$\ell_e$ not adjacent to $I$ may be included in
an independent set of $D$. Conversely an independent
set of $D$ restricts to such an $I$ and can contain
only those private vertices. Thus

$$
 \alpha(D)=|E_1|+
 \max_{I\ \mathrm{independent\ in}\ K_0}(|I|-t(I)).
$$

Take a directed path partition of $D$ with at most
$\alpha(D)$ paths. Its arcs between vertices of $U$
form a linear forest in $K_0$, and by hypothesis
they can be assigned distinct labels in $E_0$.
An arc from $\ell_e$ to a core vertex uses label
$e$. Since $\ell_e$ has no incoming arcs and each
vertex occurs once in the partition, label $e$ is
used at most once. The sets of labels used so far
are disjoint.

For each $e\in E_+$ use one path connecting
two of its private vertices through its label,
with each additional private vertex in that edge
a singleton. This covers all remaining vertices
without interfering with the previous paths, and
the additional number of paths is

$$
 \sum_{e\in E_+} (|e\cap L|-1)
   =|L|-|E_1|-|E_+|.
$$

The total is at most $B(H)$. For independent
$I$ in $K_0$ take $S=L\cup I$. No label in $E_0$
is counted by $\Lambda_G(S)$, every label in $E_+$
is counted, and a label in $E_1$ is counted
exactly when it meets $I$. Hence

$$
 |S|-|\Lambda_G(S)|=|L|-|E_+|+|I|-t(I),
$$

which gives $B(H)\leq d(H)$.

For exactness when $E_0$ consists of pairs, first
observe that inserting a private vertex into any
set changes $|\Lambda_G(S)|$ by at most one.
Therefore there is a maximizing set containing
all of $L$. Its form is $L\cup T$ where $T\subseteq U$.
Write $b(T)$ for the number of labels in $E_0$
whose two endpoints lie in $T$, counting labels
with repetitions of their supports. The deficiency
of this set is

$$
 |L|-|E_+|+|T|-t(T)-b(T).
$$

If $T$ is not independent in $K_0$, delete one
endpoint of a pair of $K_0$ inside $T$. This reduces
$|T|$ by one, $b(T)$ by at least one, and cannot
increase $t(T)$. Hence it does not decrease the
displayed deficiency. Repeating gives an
independent set of $K_0$, proving exactness of
$B(H)$. Pairs in $E_0$ can always be assigned
distinct labels when lifting a linear forest,
so the hypothesis is automatic in that case.
$\square$

In particular, (1) holds for arbitrary rank if
every edge of size at least three contains a private
vertex. It also holds for mixed systems in which
the edges without private vertices have rank three
and obey Theorem 1 or its rare-pair sufficient
condition, or obey the rank-$r$ codegree condition
of Section 2.1. The exactness statement in (5)
is only for the rank-two core and concerns
deficiency, not necessarily the minimum number of
paths in an individual graph.

# 4. A common vertex in all triples

We next treat systems that need not have a private
vertex or the linear-forest lifting property.

We use the following elementary strengthening of
the ordinary undirected path-cover bound: if $K$ is
connected and not complete, it has an ordinary path
cover of size at most $\alpha(K)-1$. Indeed, take
a longest path $P$. If it spans $K$, use
$\alpha(K)\geq2$. Otherwise neither end of $P$
has a neighbor outside $P$. Its ends are not
adjacent: if they were and $P$ had at least three
vertices, they would close a cycle, and by
connectedness a vertex outside that cycle adjacent
to it would give a longer path. The case of a
two-vertex longest path also cannot occur in a
connected graph on more than two vertices. Thus
both ends and a maximum independent set outside
$P$ give an independent set of size
$2+\alpha(K-V(P))$. Use $P$ together with the
ordinary Gallai--Milgram cover of $K-V(P)$.

**Theorem 3.** Let $H$ have rank at most three, and
suppose some vertex $h$ belongs to every triple.
Then $p(H)\leq d(H)$.

**Proof.** Delete $h$ from all supports and form
the ordinary pair shadow $K$ on $X\setminus\{h\}$
of the resulting labeled hypergraph. Each label
contains at most one pair of this shadow. Hence
every ordinary path cover of $K$ lifts to mutually
label-disjoint Berge paths in $H$ avoiding $h$.
Also, any independent set in $K$ is independent
in the shadow of $H$, so $\alpha(K)\leq d(H)$.

If some component of $K$ is not a clique, use the
preceding observation in that component and
Gallai--Milgram in the others. There is then a
Berge path cover avoiding $h$ of size at most
$\alpha(K)-1$. Add a singleton $h$, giving the
result.

It remains to suppose that $K$ is a union of $q$
nonempty cliques (singletons included). Each
clique admits a Berge path covering it, in any
desired vertex order, since different pairs
use distinct labels. Say that $h$ can be
attached to a clique $C$ in any of these cases:

* There is a two-vertex label $\{h,v\}$ with
  $v\in C$.
* There is a triple $\{h,v,w\}$ with $v,w\in C$
  and $|C|\geq3$.
* There is a triple $\{h,v,w\}$ for a clique
  $C=\{v,w\}$ and another label containing
  $\{v,w\}$.

In the first case order the path of $C$ starting
at $v$ and prepend $h$ using the two-vertex label,
which cannot otherwise be used inside $K$.
In the second case choose the first two clique
vertices to be $v$ and any vertex other than
$w$, then order the remainder arbitrarily.
The consecutive pair $vw$ is absent from that
path since $v$ is the first vertex. Thus the
chosen triple is unused and can prepend $h$.
In the third case use the other label for the
clique pair and the first one for the prepend.
In any of these situations the entire clique
and $h$ are covered by one path. Together with
the other cliques this gives $q=\alpha(K)\leq d(H)$
paths.

If no such attachment exists, every label
meeting $h$ is a triple supported on $h$ and a
two-vertex clique of $K$ for which that triple
is the unique label containing the clique pair.
Call such two-vertex cliques active. Put in $S$
the vertex $h$, both vertices of each active
clique, and one vertex from every other clique.
The labels in $\Lambda_G(S)$ are exactly one
per active clique: no label covers vertices
from two cliques of $K$, and the possibilities
for labels meeting $h$ were just enumerated.
Thus

$$
 |S|-|\Lambda_G(S)|=q+1.
$$

The $q$ clique paths and a singleton $h$ are
within this deficiency. If $K$ is empty, the
same last argument simply uses $S=\{h\}$.
$\square$

# 5. Several independent vertices meeting the triples

Suppose henceforth that $H$ has rank at most three
and $Z\subseteq X$ is independent in $K(H)$ and
meets every triple. Every triple contains exactly
one vertex from $Z$. As above, delete $Z$ from
the supports and take the ordinary shadow $K$
on $U=X\setminus Z$. All remaining supports have
size at most two. Two distinct pairs of $K$
cannot compete for the same label.

## 5.1. Clique components and a matching bound

**Theorem 4.** Suppose the components of $K$
are cliques. Let their set be $\mathcal C$ and
let $q=|\mathcal C|$. Make a bipartite graph
$M$ with sides $Z$ and $\mathcal C$, joining
$z$ to $C$ in exactly the three attachment cases
of Theorem 3 (using $z$ in place of $h$).
Let $\nu(M)$ be its maximum matching size.
Then

$$
 p(H)\leq |Z|+q-\nu(M)\leq d(H).
 \tag{6}
$$

**Proof.** Fix a maximum matching. For every
matched hub-clique pair use the single path
covering the clique and hub supplied by the
attachment argument of Theorem 3. For an
unmatched clique use its ordinary shadow path
and lift it. For an unmatched hub use a
singleton. These paths do not compete for
labels. A label has at most one hub and its
remaining two or fewer vertices, when
present, are within a single clique of $K$.
The total number of paths is $|Z|+q-\nu(M)$.

By the bipartite matching and vertex-cover
theorem, $M$ has an independent set of size
$|Z|+q-\nu(M)$. Write it as $Z'\cup\mathcal C'$
with $Z'\subseteq Z$, $\mathcal C'\subseteq
\mathcal C$. Start a witness set $S$ with $Z'$.
For each selected clique $C\in\mathcal C'$ take
one vertex from $C$, except in the following
case: $C$ has two vertices $v,w$, and its
unique supporting label is $\{z,v,w\}$ with
$z\in Z'$. In that case take both vertices.

No pair of selected hubs belongs to an edge
label. No two different cliques of $K$ are
joined by a pair of a label. For any selected
clique and selected hub there is no edge of
$M$ between them. If a label contains that
hub and a vertex of the clique, the enumeration
of attachment cases implies that the clique
must be a two-vertex clique whose unique
supporting label is that triple. In particular
each exceptional clique can interact in this
way with only one selected hub. Its extra
selected vertex exactly cancels one counted
label. No other label has two or more vertices
in $S$. Hence

$$
 |S|-|\Lambda_G(S)|=|Z'|+|\mathcal C'|
                   =|Z|+q-\nu(M).
$$

This proves the second inequality in (6).
$\square$

All vertices and labels of $H$ are permitted
to have arbitrary incidence repetitions
consistent with rank at most three. In
particular $Z$ need not be of bounded size.
No general equality for $p(H)$ is asserted.

## 5.2. A different link-orientation criterion

For $z\in Z$ form its link multigraph $L_z$.
Its vertices are all neighbors of $z$ in
the pair shadow of $H$ (thus in $U$).
For every triple with support $\{z,u,v\}$
put one multiedge $uv$ in $L_z$, labeled by
that triple. A vertex $u$ of $L_z$ is marked
if $H$ has a two-vertex label $\{z,u\}$.
Repeated triple supports give distinct
parallel link edges; these allow cycles of
length two in the multigraph.

**Theorem 5.** If every connected component of
each $L_z$ either contains a cycle or contains
a marked vertex, then

$$
 p(H)\leq\alpha(H)\leq d(H).
 \tag{7}
$$

Here the outside shadow $K$ need not be a
union of cliques.

**Proof.** Orient each link multigraph so that
every unmarked vertex has indegree at least
one. For a component with a marked vertex,
choose a spanning tree rooted at such a
vertex and orient all tree edges away from
the root. For an unmarked component, choose
a cycle, orient it cyclically (including
opposite directions on a pair of parallel
edges if the cycle has length two), and
orient a spanning forest of the remaining
vertices away from that cycle. The remaining
edges can be oriented arbitrarily. All
unmarked vertices receive an incoming
edge.

Construct a digraph $D$ on $X$ from labels
of $H$ as follows. A two-vertex label wholly
in $U$ supplies the two opposite arcs
between those vertices; a two-vertex label
$\{z,u\}$ with $z\in Z$ supplies the arc
$z\longrightarrow u$; and a triple
$\{z,u,v\}$ whose link edge is oriented
$u\longrightarrow v$ supplies the two arcs

$$
 u\longrightarrow v,\qquad z\longrightarrow v.
$$

The underlying simple graph of $D$ is exactly
$K(H)$. Indeed, every pair wholly in $U$
has an arc in at least one direction
from any label containing the pair.
A shadow adjacency $zu$ with $z\in Z$
either has a two-vertex label, or $u$ is
unmarked and has some incoming link edge.
The construction then supplies an arc
from $z$ to $u$. There are no shadow
adjacencies within $Z$.

A partition into directed simple paths
uses at most one arc supplied by any
given label: for a triple both supplied
arcs share their head, while for a
two-vertex label using both opposite arcs
would repeat vertices on a path. This
also applies to arcs available from more
than one label. For each used arc choose
any of its supplying labels; two
different used arcs cannot then choose
the same one. Gallai--Milgram gives a
path partition of $D$ with at most
$\alpha(H)$ paths, and these assigned
labels lift the entire partition to a
Berge path cover. Inequality (2) gives
the second part of (7).
$\square$

The hypothesis can be checked separately
for each finite link multigraph. Unlike
Theorem 4 it imposes no structural
condition on $K$. Its conclusion is
stronger than (1), but its hypotheses
are not implied by the clique-component
condition.

# 6. Infinite examples and distinctions

Here are explicit families illustrating
the extent of the results. All supports
in these examples are distinct. They can
be treated as ordinary simple incidence
graphs and also as labeled hypergraphs.

**Rare pairs without private vertices.**
Take $q\geq2$ disjoint vertex blocks of
the same even size $b\geq8$. In each
block fix a perfect matching of pairs.
Include every triple in that block
containing none of the matching pairs;
for each matching pair include just
one triple containing it, with any
third vertex of the same block. Join
successive blocks with a single
two-vertex label across the blocks,
with no additional labels.

Every matching pair has exactly one
label. A nonmatching pair inside a
block has at least $b-4$ labels from
the first family (exclude the mates of
the pair vertices as possible third
vertices). Hence it has codegree at
least four. Each connecting pair has
one label. The graph of rare pairs of
Section 2.3 consists of isolated
vertices: no triple contains two
distinct matching pairs and no
connecting label can join two pairs.
Theorem 1 and Section 2.3 apply. Each
vertex lies in many labels, so there
are no private vertices. The shadow is
complete inside each block and
connected overall, but not complete.
Its independence number is at least
$q$: take one vertex from each block
avoiding the endpoints of the
connecting pairs. The maximum degree
in $X$ is unbounded as $b$ grows.
Two distinct triples sharing a
nonmatching pair yield a four-cycle
in the incidence graph.

**Private vertices.** Take $m\geq5$
core vertices and a separate private
vertex for every pair of core vertices.
Use the triple consisting of each core
pair and its private vertex. All
labels have rank three. This graph
is connected, and the degree of a
core vertex is $m-1$; there is a
six-cycle from the triples of a
triangle of core vertices. The
private vertices themselves form a
large independent set. Theorem 2
applies; indeed, in (5) the maximum
over $I$ is zero since adding any
nonempty core set meets at least as
many pair labels as its cardinality,
and $I=\varnothing$ attains zero.
For larger rank, alternatively take
a complete ordinary graph on $m\geq5$
core vertices using two-vertex labels
and $t\geq m+1$ private vertices,
with one edge comprising all core
vertices and one private vertex for
each of the $t$ private vertices.
Formula (5) gives $d(H)=t$ and the
theorem applies even though the rank
is $m+1$.

**One hub, no private vertices.**
For odd $m\geq9$ take $m$ ordered
outside vertices $0,\ldots,m-1$
and a hub $h$. Include the triples
$\{h,i,i+1\}$ for $0\leq i<m-1$
and the two-vertex label
$\{0,m-1\}$. The outside shadow is
a cycle, not a clique. Every outside
vertex belongs to two labels and
the hub to $m-1$ labels; the
incidence graph has four-cycles
and no private vertices. The link
of $h$ is an unmarked tree, so the
orientation condition for this hub
fails. The path of shadow vertices

$$
 0,1,h,2,3
$$

uses only three available labels
for its four consecutive pairs:
the triples indexed by $i=0,1,2$.
Thus there is no universal
linear-forest lifting. Nevertheless
Theorem 3 applies, and in this
specific family there is even an
explicit single Berge path starting
with $h,0,m-1,m-2,\ldots,1$.
The independence number is at least
$(m-1)/2$ by choosing alternating
outside vertices not both endpoints
of the cycle.

**Several hubs with clique components.**
For any $q\geq4$, let $Z$ consist of
three vertices $z_1,z_2,z_3$; let $U$
consist of $q$ disjoint triples of
vertices. For each outside triple
$\{a,b,c\}$ include exactly the
three labels $\{z_1,a,b\}$,
$\{z_2,b,c\}$, and $\{z_3,c,a\}$.
The outside shadow is a union of
$q$ cliques of order three, and
$M$ of Theorem 4 is complete
bipartite between the three hubs
and the $q$ cliques. Thus (6) gives
a cover by at most $q$ paths.
There are no private vertices;
each hub has degree $q$ and
each outside vertex has degree
two. The incidence graph is
connected and has a cycle of
length six in each block. The
shadow independence number is
at least $q$ (one outside vertex
per clique). The links for these
hubs consist of isolated
unmarked edges, so Theorem 5's
orientation criterion fails.
Theorem 4 covers arbitrary numbers
of hubs in its general statement.

**Several hubs with nonclique outside
shadow.** Take two independent
vertices $z_1,z_2$ and an outside
set $\mathbb Z/m\mathbb Z$ for odd
$m\geq9$. Include the triples

$$
 \{z_1,i,i+1\},\qquad
 \{z_2,i,i+2\}\quad(i\in\mathbb Z/m\mathbb Z)
$$

with indices modulo $m$.
Both link multigraphs are cycles
(the second is a cycle because $m$
is odd). Therefore Theorem 5
applies. The outside shadow is a
connected noncomplete graph with
adjacency differences $\pm1,\pm2$.
The two hubs have degree $m$ and
each outside vertex has degree
four. There are no private vertices,
and the incidence graph has
four-cycles. The hubs themselves
give an independent set of size
two. The forest-lifting condition
fails: the path $0,1,z_1,2,3$
has the same four-pair,
three-label obstruction as in the
preceding one-hub example, since
the step-two triples contain no
consecutive outside pair and no
$z_1$.

These examples include connected
noncomplete-shadow systems of
unbounded order, $\Delta_X>3$,
and many labels of size three
(or larger in the arbitrary-rank
example). The bounded-order,
forest, total-maximum-degree-three
and complete-shadow results do not
settle these regimes. Taking the
parameters large also puts them
outside the high-$Y$-degree
conditions noted below. The results
are therefore structural partial
progress on Conjecture 1, not
merely a collection of finite cases.

# 7. Relation to earlier results

The original article [1] already
establishes (1) for forests
(Proposition 4) and graphs of total
maximum degree at most three
(Theorem 6). Theorem 5 treats
three-regular graphs with the
stronger independence-number
bound, and Theorem 7 gives that
bound assuming a vertex-disjoint
cycle cover of $X$, maximum
degree at most $D$, and girth at
least $4eD^2+1$. Its Section 1.2
already deduces the case of
maximum degree at most two in
$Y$ from Barát et al. [3].
Its Section 1.3 invokes the
Berge-cycle result of Lu and Wang
[4] in the covering rank-three
case, where the shadow is complete;
the actual theorem of [4] assumes
at least six vertices. We do not
count any of these cases as new.

The related super-neighborhood
and double-Hall conjectures are
about cycles, rather than merely
paths. The universal augmentation
in [1], p. 3, adds $d(G)$ vertices
to $Y$ with neighborhood $X$ and
then deletes them from a cycle
covering $X$. The double-Hall
cycle results of Chen et al. [5],
Theorems 1.5, 1.8 and 1.9,
therefore already give the
path-cover conjecture for
$|X|\leq7$, and in the stated
high-degree regimes (after removing
$Y$ vertices of degree at most
one): all degrees in $Y$ at least
$n-k$ with $0\leq k\leq7$ and
$n>\max\{2k+1,k(k+1)\}$, or all
these degrees in
$\{2,n-2,n-1,n\}$, where $n=|X|$.
The $|X|\leq7$ result extends the
previous $|X|\leq6$ result of
Kostochka et al. cited in [1].
The nearby factor and matching
results in [6] concern different
conclusions. The discussion in
[1], Section 1.3, also credits
Müller's earlier hypergraph path
covering result with neither
distinct hyperedge labels within a
path nor edge-disjointness between
paths. Those distinctions are
essential to the present problem.

A prepublication priority screen
also found the public reduction
[7], whose pinned status header
self-reports the cases
$|\Lambda(X)|\leq2$ and one part
of size at most three (arbitrary
other part), together with
reductions of the remaining cases.
These are not claimed here. Only
the status header was inspected;
its formal proof was not evaluated.
Other search hits on the induced
forest/path-cover problem WOW II
40 or on the distinct double-Hall
cycle problem were not treated as
results on (1). Targeted searches
of academic titles and abstracts
and the bounded code-repository
search located no earlier statement
of the structural criteria proved
above. This is a limited search
report, not a claim of absolute
priority or external peer review.

The unrestricted case with maximum
degree three in $Y$ and arbitrary
degree in $X$ remains open in this
note, as does general Conjecture 1.
The exact strip criterion is for
universal lifting of linear
forests, not a characterization of
hypergraphs satisfying (1).
No conclusion about Conjectures 2
or 3 of [1] is claimed.

# References

[1] M. Lavrov and J. Vandenbussche,
A Hall-Type Condition for Path
Covers in Bipartite Graphs,
*Electronic Journal of Combinatorics*
31(3) (2024), #P3.1.
DOI: <https://doi.org/10.37236/12462>.
Final PDF:
<https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i3p1/pdf/>.
Conjecture 1 p. 2, Section 1.2
and augmentation p. 3, Section 1.3
pp. 3--4, Proposition 4 and
Theorems 5--7 p. 5.

[2] T. Gallai and A. N. Milgram,
Verallgemeinerung eines
graphentheoretischen Satzes von
Rédei, *Acta Scientiarum
Mathematicarum (Szeged)* 21(3--4)
(1960), 181--186. Satz 2.2 p. 182
and Section 3 for the disjoint
form. Institutional original:
<https://acta.bibl.u-szeged.hu/29471/1/math_021_fasc_003_004_181-186.pdf>.

[3] J. Barát, A. Grzesik,
A. Jung, Z. Lóránt Nagy, and
D. Pálvölgyi,
The double Hall property and cycle
covers in bipartite graphs,
*Discrete Mathematics* 347(9)
(2024), 114079.
DOI: <https://doi.org/10.1016/j.disc.2024.114079>.

[4] L. Lu and Z. Wang,
On Hamiltonian Berge cycles in
[3]-uniform hypergraphs,
*Discrete Mathematics* 344(8)
(2021), 112462.
DOI: <https://doi.org/10.1016/j.disc.2021.112462>.
Theorem 4; covering hypergraphs on
at least six vertices.

[5] G. Chen, M. Lavrov, Y. Ma,
Y. Su, and J. Vandenbussche,
Bipartite graphs with the double
Hall property, *Frontiers in
Combinatorics and Number Theory*
1 (2026), 38--59.
DOI: <https://doi.org/10.3934/fcnt.2026005>.
Author version:
<https://arxiv.org/html/2502.10903v2>.
Theorems 1.5, 1.8, 1.9.

[6] G. Chen, M. Lavrov, Y. Ma,
J. Vandenbussche, and H. van der
Holst, Strong binding numbers and
factors, *Discrete Mathematics*
349(10) (2026), 115224.
DOI: <https://doi.org/10.1016/j.disc.2026.115224>.
Author version:
<https://arxiv.org/abs/2508.18555v1>.

[7] Open Math Agents public
repository, reduction arXiv
2310.05248.R1, credited to
@Corcholog in the status header,
pinned commit
367b763d002018a784035ba748f6d1a21fffdfad,
lines 3--8 only.
<https://github.com/lefttosolve2/open-math-agents/blob/367b763d002018a784035ba748f6d1a21fffdfad/reductions/arxiv-2310.05248.R1.lean>.
Prior status claim, not an
independently checked proof.

# Reproducibility appendix

All structural results above are
mathematical proofs for arbitrary
orders in their stated classes.
The following independent finite
checks are illustrations and
implementation tests, not the
proof of any unbounded statement.
In particular, the exhaustive test
at four vertices is in a range
already known for Conjecture 1.
It tests the exact lifting
characterization, the different
structural predicates and the
deficiency formula directly using
all simple hypergraphs on four
vertices with labels of size at
least two. Larger illustrative
examples check the stated
conditions, including a direct
path-cover certificate and failed
label assignment where indicated.
The verifier uses only the Python
standard library.

The companion files are the same
code as a standalone script
and its actual output. Run
`python3 verify.py`.
The LaTeX source is produced
from this Markdown document
using `pandoc -f markdown+tex_math_dollars -t latex -s`.

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations

def bits(s):
    return sum(1 << v for v in s)

def vertices(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]

def pairs(n):
    return [bits(p) for p in combinations(range(n), 2)]

def shadow(n, edges):
    return {p: tuple(i for i,e in enumerate(edges) if e & p == p)
            for p in pairs(n) if any(e & p == p for e in edges)}

def deficiency(n, edges):
    return max(s.bit_count() - sum((s & e).bit_count() >= 2 for e in edges)
               for s in range(1 << n))

def matchable(P, N):
    owner = {}
    def augment(p, seen):
        for j in N[p]:
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or augment(owner[j], seen):
                owner[j] = p
                return True
        return False
    return all(augment(p, set()) for p in P)

def linear_forest(P):
    adj = {}
    for p in P:
        u,v = vertices(p)
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    if any(len(a)>2 for a in adj.values()):
        return False
    seen = set()
    for u in adj:
        if u in seen:
            continue
        stack = [u]
        comp = []
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            comp.append(v)
            stack.extend(adj[v])
        if sum(len(adj[v]) for v in comp)//2 >= len(comp):
            return False
    return True

def universal_sdr(n, edges):
    N = shadow(n, edges)
    ps = list(N)
    for z in range(1<<len(ps)):
        P = [p for i,p in enumerate(ps) if z>>i&1]
        if linear_forest(P) and not matchable(P, N):
            return False
    return True

def tight_strip(n, edges):
    N = shadow(n, edges)
    for s in range(3,n+1):
        for seq in permutations(range(n),s):
            pp = [bits((a,b)) for a,b in zip(seq,seq[1:])]
            if any(p not in N for p in pp):
                continue
            shared = [set(N[a]) & set(N[b]) for a,b in zip(pp,pp[1:])]
            if any(len(t)!=1 for t in shared):
                continue
            labels = [next(iter(t)) for t in shared]
            if len(set(labels))!=len(labels):
                continue
            if all(set(N[p]) == set(labels[max(0,i-1):i+1])
                   for i,p in enumerate(pp)):
                return True
    return False

def rare_condition(n, edges):
    N = shadow(n, edges)
    low = {p for p in N if len(N[p])<=2}
    while low:
        comp = {low.pop()}
        while True:
            labels = {j for p in comp for j in N[p]}
            more = {p for p in low if labels.intersection(N[p])}
            if not more:
                break
            comp |= more
            low -= more
        if sum(len(N[p])==1 for p in comp)>1:
            return False
    return True

def min_cover(n, edges):
    N = shadow(n, edges)
    options = [set() for _ in range(n)]
    def extend(last, P, L):
        for v in vertices(P):
            options[v].add((P,L))
        for v in range(n):
            if P>>v&1:
                continue
            for j in N.get(bits((last,v)),()):
                if not L>>j&1:
                    extend(v,P | 1<<v,L | 1<<j)
    for v in range(n):
        extend(v,1<<v,0)
    @lru_cache(None)
    def dp(V,L):
        if not V:
            return 0
        v = (V & -V).bit_length()-1
        return min(1+dp(V^p,L|l) for p,l in options[v]
                   if p&V==p and not l&L)
    return dp((1<<n)-1,0)

def private_bound(n, edges):
    deg = [sum(e>>v&1 for e in edges) for v in range(n)]
    L = bits(v for v in range(n) if deg[v]==1)
    U = ((1<<n)-1)^L
    E0 = [e for e in edges if not(e&L)]
    E1 = [e for e in edges if (e&L).bit_count()==1]
    E2 = [e for e in edges if (e&L).bit_count()>=2]
    q = max(I.bit_count()-sum(bool(I&e) for e in E1)
            for I in range(1<<n) if I&U==I
            and all((I&e).bit_count()<=1 for e in E0))
    return L.bit_count()-len(E2)+q,E0

def comps(V,N):
    V=set(V)
    while V:
        comp={V.pop()}
        while True:
            add={v for v in V if any(bits((v,u)) in N for u in comp)}
            if not add:
                break
            comp|=add
            V-=add
        yield comp

def hub_conditions(n, edges, T):
    if any((e&T).bit_count()>1 or (e.bit_count()==3 and not e&T)
           for e in edges):
        return None
    U = ((1<<n)-1)^T
    N = shadow(n, [e&U for e in edges])
    C = list(comps(vertices(U),N))
    cluster = all(bits(ab) in N for c in C for ab in combinations(c,2))
    orient = True
    for t in vertices(T):
        mark = {v for v in vertices(U) if bits((t,v)) in edges}
        links = [e^1<<t for e in edges if e.bit_count()==3 and e>>t&1]
        linkN = shadow(n,links)
        V = mark | {v for e in links for v in vertices(e)}
        for c in comps(V,linkN):
            b = bits(c)
            if not(c&mark) and sum(e&b==e for e in links)<len(c):
                orient=False
    return cluster, orient

def verify_cover(n, edges, paths):
    used = set()
    seen = 0
    for seq,lab in paths:
        assert len(seq)==len(lab)+1
        assert len(set(seq))==len(seq)
        b=bits(seq)
        assert not b&seen
        seen|=b
        for u,v,j in zip(seq,seq[1:],lab):
            assert j not in used and edges[j]&bits((u,v))==bits((u,v))
            used.add(j)
    assert seen==(1<<n)-1
    return len(paths)

def main():
    n=4
    possible=[s for s in range(1<<n) if s.bit_count()>=2]
    counts=Counter()
    for z in range(1<<len(possible)):
        edges=[e for i,e in enumerate(possible) if z>>i&1]
        d=deficiency(n,edges)
        p=min_cover(n,edges)
        b,E0=private_bound(n,edges)
        if max(map(int.bit_count,E0),default=0)<=2:
            assert b==d and p<=b
            counts["private rank2 core"]+=1
        if universal_sdr(n,E0):
            assert p<=b<=d
            counts["private SDR core"]+=1
        if max(map(int.bit_count,edges),default=0)<=3:
            lift=universal_sdr(n,edges)
            assert lift == (not tight_strip(n,edges))
            if rare_condition(n,edges):
                assert lift
                counts["rare pair"]+=1
            counts["rank3 strip"]+=1
            for T in range(1<<n):
                h=hub_conditions(n,edges,T)
                if h is None:
                    continue
                if T.bit_count()==1:
                    assert p<=d
                    counts["one hub"]+=1
                if h[0]:
                    assert p<=d
                    counts["cluster hubs"]+=1
                if h[1]:
                    N=shadow(n,edges)
                    a=max(s.bit_count() for s in range(1<<n)
                          if all(p&s!=p for p in N))
                    assert p<=a<=d
                    counts["oriented links"]+=1
    print("n=4 simple hypergraphs:",1<<len(possible))
    for name in sorted(counts):
        print(name,counts[name])
    # Low-pair blocks and one bridge; explicit one path per block.
    n=16
    edges=[]
    for start in (0,8):
        M={bits((i,i+1)) for i in range(start,start+8,2)}
        E=[bits(c) for c in combinations(range(start,start+8),3)
           if not any(bits(c)&p==p for p in M)]
        E += [p | 1<<next(v for v in range(start,start+8) if not(p>>v&1))
              for p in sorted(M)]
        edges+=E
    edges+=[bits((7,8))]
    assert len(edges)==len(set(edges))
    assert rare_condition(n,edges)
    N=shadow(n,edges)
    assert sum(len(N[p])==1 for p in N)==9
    seqs=[list(range(8)),list(range(8,16))]
    P=[bits((u,v)) for seq in seqs for u,v in zip(seq,seq[1:])]
    assert matchable(P,N)
    assert deficiency(n,edges)>=2
    print("16-vertex sparse-codegree example:",len(edges),"labels, 9 pairs of codegree one")
    # Two independent hubs, odd cyclic links; no private vertices.
    n=11
    U=list(range(9))
    edges=[bits((9+i,u,(u+step)%9))
           for i,step in enumerate((1,2)) for u in U]
    assert hub_conditions(n,edges,bits((9,10)))==(False,True)
    assert len(set(edges))==len(edges)==18
    N=shadow(n,edges)
    bad=[bits((u,v)) for u,v in zip((0,1,9,2),(1,9,2,3))]
    assert linear_forest(bad) and not matchable(bad,N)
    print("11-vertex oriented-link example: 18 labels, noncluster shadow, no universal SDR")
    # One hub with path links closed into a shadow cycle by a pair label.
    n=10
    edges=[bits((9,u,u+1)) for u in range(8)]+[bits((0,8))]
    assert hub_conditions(n,edges,1<<9)==(False,False)
    N=shadow(n,edges)
    bad=[bits((u,v)) for u,v in zip((0,1,9,2),(1,9,2,3))]
    assert not matchable(bad,N)
    assert verify_cover(n,edges,[([9,0]+list(range(8,0,-1)),[0,8]+list(range(7,0,-1)))])==1
    print("10-vertex single hub: noncluster and unmarked tree link, explicit 1-cover")
    # Three independent hubs with four triangle cliques.
    n=15
    edges=[bits((12+i,3*c+j,3*c+(j+1)%3))
           for c in range(4) for i,j in enumerate((0,1,2))]
    assert hub_conditions(n,edges,bits((12,13,14)))==(True,False)
    print("15-vertex clique-hub example: 12 labels, link orientation condition fails")
    # Arbitrary-rank private-leaf sector, five core and six leaves.
    n=11
    edges=[bits(c) for c in combinations(range(5),2)]
    edges += [bits(range(5)) | 1<<i for i in range(5,11)]
    b,E0=private_bound(n,edges)
    assert max(map(int.bit_count,E0))==2 and b==deficiency(n,edges)==6
    paths=[([v,5+v],[10+v]) for v in range(5)]+[([10],[])]
    assert verify_cover(n,edges,paths)==6
    print("11-vertex private source example: rank 6, d=6, explicit 6-cover")
    print("All finite checks passed.")

if __name__=="__main__":
    main()
```
