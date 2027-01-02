---
title: "Core extensions and bounded-triangle estimates for strong arboricity"
date: "2 January 2027"
---

## Abstract

Bartnicki, Czerwiński, Grytczuk and Miechowicz, Conjecture 2 of *Strong Arboricity of Graphs* (Graphs and Combinatorics 41 (2025), article 80), asks whether every finite simple graph $G$ satisfies $\zeta(G)\leq 2\operatorname{arb}(G)$. Their parameter is exactly the weak induced arboricity studied earlier by Axenovich, Dörr, Rollin and Ueckerdt. We prove two sufficient conditions for extending a properly edge-colored core by a vertex order with few preceding neighbors. They imply the conjectured bound on new infinite classes for each arboricity, including arbitrary two-neighbor extensions of a properly four-edge-colored core and arbitrary three-neighbor extensions of a core of maximum degree five. We obtain connected sharp examples by incorporating the earlier weak induced arboricity lower-bound construction.

Separately, for graphs in which every edge belongs to at most $\tau$ triangles, with $\tau$ fixed and positive, we give a recursive upper bound with leading coefficient $5/2$ rather than the general known coefficient $4$. For $\tau=1$ the explicit recurrence is $f(1)=3$ and

$$
f(a)=\min\{3a,\;2a+f(\lceil a/5\rceil)\}\quad(a\geq2).
$$

We prove the recurrence in a fixed ambient graph, so a recursively colored component is induced in the original graph, not merely in its remaining edge set. The proof uses orientations, a bipartite edge-coloring refinement, and an independent transversal of the odd directed cycles. None of these results settles Conjecture 2 for arbitrary graphs.

## 1. Definitions and earlier results

Write $\operatorname{arb}(G)$ for the least number of forests in an edge partition of a finite simple graph. The Nash–Williams characterization is

$$
\operatorname{arb}(G)=
\max_{\substack{W\subseteq V(G)\\|W|\geq2}}
\left\lceil\frac{|E(G[W])|}{|W|-1}\right\rceil
$$

for a graph with at least one edge. A strongly woody edge-coloring is one in which the deletion of any one edge of any simple cycle never leaves a monochromatic path [1, p. 2]. It is equivalent to a partition of the edges into forests each of whose connected components is an induced tree of $G$. Indeed, a monochromatic cycle would already give a forbidden path by deleting an edge. A chord of a monochromatic tree component likewise closes a monochromatic path into a cycle. Conversely, a forbidden path lies in one color component whose inducedness or acyclicity fails.

This is precisely the previously introduced weak induced arboricity $\operatorname{wia}(G)$ [2, Definition 2 and the discussion of partitions]. In the earlier definition one may start with an edge cover and allocate each edge to any one covering forest: deleting edges from an induced tree splits it into induced subtrees. Distinct components of the same color may have edges of other colors between them. In particular, this is not the induced arboricity requiring the entire color forest to be an induced subgraph, nor an ordered broken-circuit condition in the sense of Whitney.

The earlier theorem [2, Theorem 7] gives the stronger statement that a $d$-degenerate graph admits a partition into at most $2d$ weak induced star forests, meaning forests all of whose components are induced stars. Since every nonempty graph of arboricity $a$ is $(2a-1)$-degenerate, this gives the old universal bound

$$
\zeta(G)\leq 4a-2,\qquad a=\operatorname{arb}(G).
$$

We use that result as the benchmark, rather than only the quadratic bound in [1]. Also, [2, Theorem 8] already proves $\zeta(G)\leq \chi_{\mathrm a}(G)-1+(\chi_{\mathrm a}(G)\bmod 2)$, where $\chi_{\mathrm a}$ is the acyclic vertex chromatic number. The triangle-free part of [1, Theorem 4] establishes $\zeta(G)\leq 2a$ for every triangle-free graph. Those cases, the general $d\leq a$ case, and the bounded treewidth implications of [2] are not new results here. Our target is exactly Conjecture 2 of [1, p. 8]. We do not address its adjacent conjectures.

We use the standard fact that an edge partition into $a$ forests produces an orientation of outdegree at most $a$: root each tree and direct each edge toward its root. We also use Hall's matching theorem [3] and Vizing's theorem [4] in their usual finite-graph forms.

## 2. The mixed-core extension

Let $k\geq2$. Suppose that a graph $G$ has a specified induced subgraph $H$, followed by an ordering $v_1,\ldots,v_m$ of the other vertices. The preceding neighbors of $v_i$ are its neighbors in $H$ or in $\{v_1,\ldots,v_{i-1}\}$. Suppose that there are at most $k$ preceding neighbors at every step and $H$ has a proper edge-coloring with at most $2k$ colors. For an outside vertex $w$ let

$$
h(w)=|N_G(w)\cap V(H)|.
$$

For a given new vertex $v$, denote its preceding core neighbors by $A$ and other preceding neighbors by $B$, and put $t=|A|$, $s=|B|$. Thus $t+s\leq k$.

**Theorem 1.** In the setup above, suppose that each step with $t>0$ satisfies

$$
\sum_{w\in B}h(w)\leq 2k-2t+1. \tag{1}
$$

Then $\zeta(G)\leq2k$. If $\operatorname{arb}(H)\leq k$, the ordering also guarantees $\operatorname{arb}(G)\leq k$.

**Proof.** Use the same set of $2k$ colors for all steps. Initially the core has matching color classes. Maintain these properties:

* A monochromatic component meeting $H$ consists of either one core vertex or one core matching edge, with possible pendant vertices attached directly to the core vertex or to one of the endpoints. Its edges form an induced tree.
* Each outside vertex $w$ reserves a set $S(w)$ of $k$ colors not used on its own edges to preceding vertices. Every later edge entering $w$ uses a reserved color. In a reserved color the component of $w$ is an induced star centered at $w$ or an isolated vertex. In particular it contains no core vertex.
* Each noncore edge is given a color different from all the other edges from its later endpoint to preceding vertices.

Here and below one can speak of isolated vertices in the spanning subgraph of any individual color. The invariants hold initially. A core monochromatic component can only acquire direct pendant vertices: an outside vertex attached to the core in a color cannot use that color in its reserved set. No later edge can be added at that vertex in the same color. Since the edges to preceding vertices are colored distinctly, every outside vertex belongs to core-connected components in at most $h(w)$ colors.

At a step, first color the edges $vu$ with $u\in A$. A color is allowable at $u$ if no other preceding neighbor of $v$ belongs to the current component of $u$ in that color. Each other core neighbor forbids at most one color because the current core part of each component is a matching edge or singleton. An outside neighbor $w$ forbids at most $h(w)$ colors by the preceding invariant. Thus, when $t>0$, the number of allowable colors at every $u\in A$ is at least

$$
2k-(t-1)-\sum_{w\in B}h(w)\geq t.
$$

Choose distinct allowable colors on these $t$ edges, one at a time. These edges each append a pendant vertex to a core component without creating a chord.

Now order $B$ by its insertion times, say $w_1,\ldots,w_s$. For the edge $vw_i$ start with $S(w_i)$. Exclude the colors of edges $w_iw_j$ for $j>i$ whenever they exist. There are at most $s-i$ such exclusions. In a reserved color the component of $w_i$ contains only its later leaves, so this excludes every color in which another preceding outside neighbor of $v$ belongs to that component. A core neighbor cannot belong to this reserved-color component. Exclude also all the $t+i-1$ colors already chosen at $v$. At least

$$
k-(s-i)-(t+i-1)=k-t-s+1\geq1
$$

color is available. Each new edge therefore appends $v$ to an induced star without connecting another component or creating a chord. Since all colors used at $v$ are distinct, reserve any $k$ colors unused on its edges to preceding vertices. This proves all invariants, including the cases $t=0$ and $s=0$.

Finally, if an edge partition of the core into $k$ forests is given, insert each new vertex's at most $k$ preceding edges into distinct forests. Each edge then adds a leaf to its forest, so the ordinary $k$-forest partition extends. This proves both assertions. $\square$

There are several useful consequences.

**Corollary 2.** The conclusion of Theorem 1 holds under any of the following conditions.

1. All outside vertices have at most two core neighbors, with no further restrictions except the original preceding-neighbor bound.
2. The outside vertices form an independent set, each of degree at most $k$ into the core.
3. $k=2$, with an arbitrary preceding-neighbor order of bound two.

For condition 1, the sum in (1) is at most $2s\leq2k-2t$; for condition 2 it is zero. Condition 3 is a special case of condition 1. Thus, in particular, an arboricity-two graph whose 3-core has maximum degree at most three satisfies Conjecture 2. Here the 3-core is obtained by repeatedly deleting a vertex of current degree at most two; reversing the deletion order is the required insertion order. By Vizing's theorem the maximum-degree-three core is properly four-edge-colorable. More generally it suffices that this core admits a proper four-edge-coloring, not necessarily that it is subcubic.

**Corollary 3.** If $k=3$ and $\Delta(H)\leq5$, then arbitrary insertion with at most three preceding neighbors suffices, without condition (1).

**Proof.** Vizing's theorem provides the proper six-edge-coloring of the seed. Use the proof of Theorem 1. If $t\geq2$, then $s\leq1$, and the forbidden count for a core neighbor is at most $(t-1)+3s$; the available list has size at least $t$. If $t=0$ we need no core choice. Suppose $t=1$, with unique preceding core neighbor $u$. If an outside preceding neighbor $w$ is adjacent to $u$, then it shares a monochromatic component with $u$ in at most one color: inducedness would require the edge $uw$ to carry that color. A nonadjacent $w$ shares a component with $u$ in at most three colors and cannot share a component with $u$ in any color absent at $u$ in the original core edge-coloring. In such a color the core part containing $u$ is a singleton, and all its other vertices must be direct pendant neighbors of $u$. At least one of the six colors is absent at $u$ in the core. If both outside preceding neighbors are nonadjacent to $u$, that absent color is allowable. If at least one is adjacent, the total forbidden count is at most $1+3=4$, also leaving a color. This covers zero, one or two outside preceding neighbors. The star extension for them is unchanged. $\square$

In particular an arboricity-three graph whose 4-core has maximum degree at most five satisfies the conjectured bound. These statements allow arbitrary degrees in the parts subsequently inserted by the ordering.

## 3. A directional core extension

There is a complementary approach using a specified orientation of the core.

**Theorem 4.** Use the setup of Theorem 1 and assume $\operatorname{arb}(H)\leq k$. Orient $H$ with maximum outdegree at most $k$, and keep this orientation fixed. At each insertion, require that the directed subgraph on the preceding core neighbors is acyclic. Then $G$ has a partition into at most $2k$ weak induced star forests, in particular $\zeta(G)\leq2k$.

The hypothesis holds, for example, whenever there are at most two preceding core neighbors at each step, or the chosen core orientation has no directed cycle of length at most $k$.

**Proof.** Start with the proper $2k$-edge-coloring of $H$. Regard its matching components as directed stars using the specified orientation; the head is the center. At each vertex $w$ reserve a set $S(w)$ of $k$ colors not used by any outgoing arc of $w$, possible because the outdegree is at most $k$. For every color of $S(w)$ the current component of $w$ is an induced star centered at $w$ or an isolated vertex. Inductively insert every new edge directed from its new endpoint to the preceding endpoint. Require that all such arcs from the same new vertex have distinct colors and that an arc entering $w$ uses a color of $S(w)$.

For a new vertex $v$ let $N$ be its preceding-neighbor set. All arcs outside the original core point toward earlier vertices. Thus any directed cycle of the already oriented graph induced by $N$ lies wholly inside the core. By hypothesis the orientation on $N$ is acyclic.

For $w\in N$ define a list $L(w)$ by deleting from $S(w)$ the colors of all arcs $z\to w$ with $z\in N\setminus\{w\}$. For any nonempty $U\subseteq N$, a source $w$ in the directed acyclic graph on $U$ has no incoming arc from $U$. Hence at most $|N|-|U|$ colors have been deleted from its list,

$$
|L(w)|\geq k-|N|+|U|\geq|U|.
$$

It follows that the union of lists over $U$ has size at least $|U|$. Hall's theorem gives distinct representatives. Use them to color the arcs $v\to w$. A reserved-color star at $w$ cannot have another neighbor of $v$ as a leaf in the chosen color, because the corresponding incoming arc would have forbidden it. Therefore adding $v$ creates no chord. The distinct choices at $v$ ensure there are at least $k$ colors unused on outgoing arcs, and in these colors $v$ is initially isolated. Reserve $k$ of them for future steps. This preserves the oriented induced-star invariant. $\square$

This is a Hall-list extension of the earlier degeneracy-based weak induced star argument of [2, proof of Theorem 7], not a replacement claim for that earlier theorem. The two core criteria are alternatives: the mixed-core proof can use matching components with leaves on both sides, whereas the directional proof preserves actual star components and permits preceding sets with suitable acyclic orientations rather than requiring the numerical condition (1).

## 4. A connected sharp family for the core statements

Here is an explicit unbounded family not covered by the general degeneracy or acyclic-color numerical upper bounds. It also records that $2k$ is sharp on our extended class; the lower bound itself is the construction in [2, proof of Theorem 7].

Fix $k\geq2$. Take $k$ disjoint copies of $K_{2k}$ as the seed, and select one vertex from each copy, forming an independent set $A$ of size $k$. Add an independent set $B$ of size $M\geq k(2k)^k$, each of whose vertices is joined to all of $A$. For each $k$-element subset $D$ of $B$, add a disjoint independent set $B_D$ of size at least $M$, each of whose vertices is joined to all of $D$. Introduce no other new edges.

The seed has arboricity $k$ and chromatic index $2k-1$. First insert the vertices of $B$, then of all $B_D$. Each new vertex has exactly $k$ preceding neighbors, and each insertion is either wholly into the core or wholly outside it. Theorem 1 applies. The graph contains the earlier bipartite lower-bound construction as an induced subgraph on $A,B$ and all $B_D$. For clarity, in any putative coloring with fewer than $2k$ colors, pigeonhole at least $k$ members of $B$ with the same ordered tuple of colors toward $A$, then at least $k$ members of the corresponding $B_D$ with the same tuple toward $D$. In each resulting complete bipartite subgraph the $k$ repeated stars must have distinct colors to avoid monochromatic cycles. A color shared by a star centered in $A$ and one centered in $D$ would create a connected monochromatic component with an uncolored edge inside it: each star has all members of its leaf set as leaves, and $k\geq2$. Hence the two palettes must be disjoint. This is the earlier argument and gives the lower bound $2k$.

The resulting graph is connected, contains triangles, has arboricity exactly $k$, and has degeneracy exactly $2k-1$: the lower bound on degeneracy is supplied by a seed clique and the upper bound by arboricity. Its strong arboricity is exactly $2k$. Its acyclic chromatic number is unbounded as $M$ tends to infinity. Indeed, fix $k-2$ vertices of $B$; for each pair from the remaining vertices choose one member of the $B_D$ corresponding to that pair and the fixed $k-2$ vertices. Ignoring the fixed vertices leaves an induced one-subdivision of a complete graph on $M-k+2$ branch vertices.

For reference, an acyclic coloring of a one-subdivision of $K_r$ with $q\geq2$ vertex colors has at most $2(q-1)$ branch vertices of each color. If there are $j\geq2$ such branch vertices in one color, the subdivision vertices of their $\binom j2$ pair-edges have at most $q-1$ alternative colors. For each such color its corresponding edges on the $j$ branch vertices form a forest, since a cycle would yield a bicolored cycle in the subdivision. Thus $\binom j2\leq(q-1)(j-1)$ and $j\leq2(q-1)$. Consequently $r\leq2q(q-1)$. This proves the unboundedness assertion and explains why the old acyclic-chromatic bound does not imply the stated values uniformly in this family. The main new assertion here is the upper bound for the enlarged, triangular graph, not the older lower-bound gadget.

## 5. A fixed-ambient triangle multiplicity bound

We now turn to a different sufficient hypothesis. For an edge subset $S$ of a fixed finite simple graph $G$, let $a(S)$ denote the ordinary arboricity of $(V(G),S)$. We call an edge partition of $S$ *ambient-valid* if each monochromatic nontrivial component is an induced star in $G$, including the requirement that any ambient edge between vertices of that component belongs to it. Edges outside $S$ are not colored. This distinction is necessary when recursing on an edge subset.

Let $\tau\geq1$ be an integer. Assume that every edge of $S$ belongs to at most $\tau$ triangles in $G$, whether or not the other two edges belong to $S$. Define, for positive integers $a$,

$$
\begin{split}
q_\tau(a)&=
\begin{cases}
a,&\tau=1,\\
a+\tau,&\tau\geq2,
\end{cases}\\
f_\tau(1)&=\tau+2,\\
f_\tau(a)&=\min\{(\tau+2)a,\,
2q_\tau(a)+f_\tau(\lceil a/5\rceil)\}\quad(a\geq2).
\end{split} \tag{2}
$$

**Theorem 5.** Whenever $a(S)\leq a$, the set $S$ has an ambient-valid coloring with at most $f_\tau(a)$ colors. In particular, the entire graph satisfies $\zeta(G)\leq f_\tau(a)$ when its arboricity is $a$ and every one of its edges lies in at most $\tau$ triangles. For $\tau=1$ the recurrence specializes to

$$
f_1(1)=3,\qquad
f_1(a)=\min\{3a,\;2a+f_1(\lceil a/5\rceil)\}.
$$

The constant three in the ambient base case is deliberate: a forest edge subset need not itself be induced in the original graph.

### 5.1. The base case

Suppose the subset $S$ is a forest, and root and orient each tree toward its root. Assign a color to each arc in an order from root toward leaves. At each vertex $v$ color all arcs from its children to $v$ differently from the color of the outgoing arc of $v$, if present. In the ambient graph induced by its children every vertex has degree at most $\tau$, since an edge from a child to another child forms a triangle with the incoming edge to $v$. Greedily color those child arcs with $\tau+1$ colors excluding the outgoing one. This prevents monochromatic directed paths of length two and monochromatic pairs of incoming arcs whose tails are ambient-adjacent. Hence each color component is an induced star in $G$. There are $\tau+2$ colors, also sufficient at a root.

The same argument applied independently to each forest of an ordinary $a$-forest partition gives the first, $(\tau+2)a$, term in (2). It also proves the ambient base case. The empty edge set needs no colors.

### 5.2. First indices, general bounded multiplicity

Suppose $a\geq2$. Orient the $S$ edges to have outdegree at most $a$, using roots in an ordinary forest partition. We first assign indices to arcs such that

* arcs with the same tail receive distinct indices;
* two arcs with a common head and ambient-adjacent tails receive distinct indices;
* no directed triangle has all three arcs of the same index.

For $\tau\geq2$, use an auxiliary conflict graph whose vertices are the arcs. Join pairs of arcs of the first two kinds, and for each fully directed triangle choose one pair of its arcs to join. For any fixed arc, at most $a-1$ conflicts are due to the same-tail condition. For each of the at most $\tau$ ambient triangles containing that arc, it gains at most one further conflict: if both relevant arcs go into one vertex this may contribute the common-head conflict; if all three edges are present and form a directed triangle this may contribute the chosen pair instead; the two cases are mutually exclusive. A triangle with a missing $S$ edge has no directed-triangle requirement but may still contribute one common-head condition. Thus the conflict degree is at most $a-1+\tau$. Greedily coloring this finite graph supplies $a+\tau$ indices.

### 5.3. Sharper first indices when $\tau=1$

If every $S$ edge lies in at most one ambient triangle, at any vertex the components of the ambient graph on its incoming neighbors are singletons or pairs. Indeed, each incoming edge is in a triangle with at most one of the other incoming edges. Make a bipartite graph whose left vertices are the original tails and whose right vertices are the individual incoming-neighbor components, keeping components at different heads separate. Represent each arc by a bipartite edge from its tail to the component containing that arc's tail at its head. Every left degree is at most $a$ and every right degree at most two.

There is one refinement. For every directed triangle of the orientation choose two of its arcs and merge their two right slots into a single right vertex. Each such slot originally is a singleton: the other triangle neighbor of its head is outgoing, and the arc belongs to no other ambient triangle. Two distinct directed triangles share no arc, so these mergers are disjoint. The new right vertices have degree two. Since $a\geq2$, the resulting bipartite graph has maximum degree at most $a$.

Its edges have a proper $a$-edge-coloring by the bipartite edge-coloring theorem. One standard proof is to pad both sides to equal size and add edges, allowing parallel padding edges, to form an $a$-regular bipartite multigraph; Hall's theorem supplies one perfect matching, and induction partitions the padded graph into $a$ matchings. Restricting back gives the desired coloring. These $a$ indices meet all three requirements: arcs from the same tail differ, arcs to the same incoming-neighbor pair differ, and the two selected arcs from a directed triangle differ. Merging slots at distinct heads adds constraints but removes none.

### 5.4. Removing odd cycles and recurring

For each index, the oriented graph has outdegree at most one, and two arcs into the same head have nonadjacent tails in $G$. Every directed cycle therefore is in a separate weak component of that index graph, and cycles are edge-disjoint even across indices. This follows directly from outdegree at most one: following the forward arcs from each vertex either terminates or enters a unique directed cycle. There are no directed triangles in any index, and the simple graph has no directed cycles of lengths one or two. Thus every odd directed cycle in any index has length at least five.

Let $\mathcal C$ be the collection of these odd directed cycles, and set $b=\lceil a/5\rceil$. There is a set $R$ consisting of one edge from each such cycle and partitionable into $b$ forests. To verify this, use the independent-transversal theorem of Rado [5] on the direct sum of $b$ copies of the graphic matroid of $(V(G),S)$. Its ground elements are labeled pairs $(e,i)$ with $e\in S$, $1\leq i\leq b$. The set offered by a cycle $C$ is $E(C)\times\{1,\ldots,b\}$. For any subcollection $\mathcal I\subseteq\mathcal C$, let $U=\bigcup_{C\in\mathcal I}E(C)$. The rank of the union of the offered sets in the direct sum is $b r_{\mathrm g}(U)$, where $r_{\mathrm g}(U)$ is the maximum size of a forest in $U$. Restricting an $a$-forest partition of $S$ to $U$ gives $a r_{\mathrm g}(U)\geq|U|$. The cycles are edge-disjoint and have length at least five. Therefore

$$
b r_{\mathrm g}(U)
\geq \frac ba |U|
\geq \frac {5b}a |\mathcal I|
\geq |\mathcal I|.
$$

This is exactly Rado's rank condition. An independent transversal chooses one labeled edge from each cycle, and its copy labels partition the chosen edges into forests. Because the cycles are edge-disjoint, forgetting the labels cannot identify two chosen edges. This yields $R$ as claimed. The argument includes the empty collection, in which case $R$ may be empty.

Remove the arcs of $R$ from every index. In a functional directed graph (outdegree at most one), every remaining component terminates at a vertex with no outgoing arc or has an even directed cycle. In the first case assign two shades alternately toward the sink. In the second case alternate shades on the directed cycle, then assign each upstream arc the opposite shade from the outgoing arc of its head. Equivalently, each arc receives a shade different from the next arc along the forward direction whenever it exists. This is consistent because the directed cycles are even. In each shade there are no directed paths of length two, and outdegree remains at most one. Any nontrivial component is consequently a star directed toward its center. Its leaves are ambient-independent by the initial index constraint. These are induced stars even in the original graph $G$. Using different shade palettes for different indices colors $S\setminus R$ with at most $2q_\tau(a)$ colors.

Apply the induction hypothesis to $R$, keeping the same ambient graph $G$. Every edge of $R$ still lies in at most $\tau$ ambient triangles, and $a(R)\leq b<a$ for $a\geq2$. Its ambient-valid coloring with at most $f_\tau(b)$ new colors is disjoint in palette from the preceding shades. The result is an ambient-valid coloring of all of $S$. This proves the second term of (2), and finishes the induction. $\square$

### 5.5. Explicit asymptotics

Put $L=\lceil\log_5 a\rceil$ for $a\geq1$. If $a_0=a$ and $a_{j+1}=\lceil a_j/5\rceil$, then $a_j=\lceil a/5^j\rceil$ and $a_L=1$. Consequently

$$
\sum_{j=0}^{L-1}a_j
\leq\frac54a+L.
$$

Dropping the minimum in the second term of (2) and iterating gives

$$
\begin{split}
f_1(a)&\leq \frac52a+2L+3,\\
f_\tau(a)&\leq \frac52a+2(\tau+1)L+\tau+2
\quad(\tau\geq2).
\end{split} \tag{3}
$$

The formula is valid at $a=1$ as well. In particular for every fixed $\tau\geq1$ the asymptotic coefficient is at most $5/2$. For example, $f_1(3)=9$, $f_1(4)=11$, $f_1(5)=13$, $f_1(10)=26$; the recursive minimum is bounded above by $3a$ for all $a$, strictly improving the earlier general $4a-2$ bound for every $a\geq3$. For $\tau\geq2$ the coefficient improvement from (3) holds for sufficiently large $a$ with $\tau$ fixed. One may of course also use any better applicable old bound. We make no assertion that $f_\tau$ is optimal, that it gives coefficient two, or that the same leading coefficient holds without controlling triangle participation.

## 6. A triangle-sparse family outside the core hypotheses

The bounded-triangle estimate covers graphs that cannot have any of the properly colored peeling cores required in Sections 2–3. Here is one family with arbitrarily large maximum degree and acyclic chromatic number.

Fix $a\geq3$, put $d=2a-1$, and take $N>2a$ disjoint copies of $K_{d,d}$. Add two nonadjacent vertices $x,y$. In each block join $x$ to one vertex of a designated bipartition side and $y$ to a distinct vertex of that same side, with no other hub edges. Call the resulting bipartite graph $J$. Its minimum degree is at least $d$ and both hubs have degree $N$.

Each block has arboricity $a$. In fact for $1\leq r,s\leq d$ the ratio $rs/(r+s-1)$ is nondecreasing in both variables and its maximum $d^2/(2d-1)$ lies strictly between $a-1$ and $a$. If a vertex subset intersects a block in a nonempty set $W$, the internal edges there are at most $a(|W|-1)$. When at least one hub is present there are at most two extra hub incidences per intersected block, so the sum is at most $a\sum|W|$ and hence at most $a(|V'|-1)$ for the entire subset $V'$. If neither hub is present, sum the usual block arboricity inequalities. This proves $\operatorname{arb}(J)=a$. It is also $(2a-1)$-degenerate, as follows from its arboricity, and the lower bound on degeneracy follows from the minimum degree of the base.

Choose one existing edge of $J$ and add a new vertex joined exactly to its endpoints, making a triangle. Select one vertex from the opposite bipartition side in each block, forming an independent set $W_0$ of size $N$. For each pair in $W_0$ add a distinct vertex joined exactly to that pair. These insertions each use two preceding neighbors and preserve the ordinary arboricity bound. The final graph is connected and triangular. It has exactly one triangle, so every edge lies in at most one triangle. Arboricity is still $a$, degeneracy is exactly $2a-1$, and its acyclic chromatic number tends to infinity with $N$, by the same one-subdivision argument as in Section 4. The old triangle-free theorem is not directly applicable to the triangular graph, its acyclic-chromatic upper bound is unbounded in this family, and its known degeneracy bound is $4a-2$. This is a scope witness, not a sharpness example for (2): deleting the single triangle tip leaves a triangle-free graph, so its two incident edges can receive two fresh colors, giving the separate bound $2a+2$ for this particular family.

Moreover, any induced core from which the graph is obtained by adding vertices with at most $a$ preceding neighbors must contain all vertices of $J$. Otherwise the last inserted vertex of $J$ outside that core has all its at least $d>a$ neighbors in $J$ preceding it, a contradiction. Such a core has a vertex of degree at least $N>2a$, so it cannot admit a proper $2a$-edge-coloring. This separates the triangle-multiplicity result from both core hypotheses.

## 7. Scope, priority and finite verification

The results proved here are sufficient structural conditions for the specified conjecture and a distinct quantitative upper bound under a bounded ambient triangle multiplicity. They leave the general $2a$ upper bound open. The exact lower-bound gadget and the general degeneracy, acyclic-chromatic and triangle-free results credited in Sections 1 and 4 precede this note. The Hall matching, forest orientation, bipartite edge-coloring, and matroid transversal ingredients are standard; the claims concern their particular applications and combination for core extensions and the recursive ambient-valid coloring.

The numbered statement and definitions were checked against the final publisher version of [1] and the earlier preprint [2]. Bounded searches for these exact core-extension conditions and for weak induced arboricity with bounded edge triangle multiplicity, including the odd-cycle recursion, did not locate a prior statement of the results proved here. Related notions include induced forests with globally induced color classes, injective edge-coloring, and generalized cycle color counts; none is substituted for the weak-component definition here. This is a bounded priority check, not an assertion of absolute priority, formal peer review, or proof of an adjacent conjecture.

The accompanying Python 3 program uses only the standard library. It checks finite ordered extensions in both invariants, the special $k=3$ core case, small exact first-index and odd-cycle representatives, the fixed-ambient sibling chord issue, recurrence bounds by integer arithmetic, and graph invariants for finite two-hub witnesses. The backtracking and enumerations are illustrations, not the proof of any infinite statement. The complete mathematical arguments are above. Run:

    python3 verify.py

The expected stdout is in verification.txt. For reproducibility, the complete verifier follows.

```python
"""Exact finite checks for the structural strong-arboricity bounds."""
from itertools import combinations, product
from random import Random


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def neighbors(E, v):
    return {b if a == v else a for a, b in E if v in (a, b)}


def component(E, v):
    W, todo = {v}, [v]
    while todo:
        x = todo.pop()
        for y in neighbors(E, x) - W:
            W.add(y)
            todo.append(y)
    return W


def check(E, C, q, star=False, ambient=None):
    if ambient is None:
        ambient=E
    assert set(C) == E and all(0 <= c < q for c in C.values())
    for c in range(q):
        F = {e for e in E if C[e] == c}
        todo = set().union(*map(set, F)) if F else set()
        while todo:
            W = component(F, min(todo))
            todo -= W
            induced = {e for e in ambient if set(e) <= W}
            same = {e for e in F if set(e) <= W}
            assert induced == same and len(same) == len(W) - 1
            if star:
                assert max(len(neighbors(same, x)) for x in W) == len(W)-1


def clique_seed(k):
    # Round-robin matchings of K_(2k), and a balanced orientation.
    m = 2*k-1
    C, O = {}, {}
    for c in range(m):
        C[edge(c,m)] = c
        for j in range(1,k):
            C[edge((c+j)%m,(c-j)%m)] = c
    for u,v in C:
        if v == m:
            O[(u,v)] = (v,u) if u < k else (u,v)
        else:
            O[(u,v)] = (u,v) if (v-u)%m < k else (v,u)
    assert len(C) == k*(2*k-1)
    for u in range(2*k):
        assert sum(x==u for x,y in O.values()) <= k
        assert len({C[e] for e in C if u in e}) == 2*k-1
    return C,O


def distinct(lists):
    def rec(i, used):
        if i == len(lists):
            return []
        for c in sorted(lists[i]-used):
            tail = rec(i+1, used|{c})
            if tail is not None:
                return [c]+tail
        return None
    out=rec(0,set())
    assert out is not None, lists
    return out


def acyclic(arcs, W):
    W=set(W)
    while W:
        src=[v for v in W if not any(y==v and x in W for x,y in arcs)]
        if not src:
            return False
        W.remove(src[0])
    return True


def extend(k, Ns, oriented=False, allow_k3=False):
    C,O=clique_seed(k)
    H=set(range(2*k))
    P={}
    if oriented:
        for u in H:
            P[u]=set(range(2*k))-{C[e] for e in O if O[e][0]==u}
            assert len(P[u])>=k
    for x,N in enumerate(Ns,2*k):
        N=set(N)
        assert len(N)<=k and all(v<x for v in N)
        if oriented:
            assert acyclic(list(O.values()),N)
            W=sorted(N)
            L=[P[v]-{C[e] for e in O if O[e][1]==v and O[e][0] in N}
               for v in W]
            cols=distinct(L)
        else:
            A,B=sorted(N&H),sorted(N-H)
            t=len(A)
            h=sum(len(neighbors(set(C),w)&H) for w in B)
            assert not t or h<=2*k-2*t+1 or (allow_k3 and k==3)
            L=[]
            for v in A:
                ok=set(range(2*k))
                for c in range(2*k):
                    F={e for e in C if C[e]==c}
                    if component(F,v)&(N-{v}):
                        ok.discard(c)
                L.append(ok)
            cols=distinct(L)
            for i,w in enumerate(B):
                ban={C[edge(w,z)] for z in B[i+1:] if edge(w,z) in C}
                options=P[w]-ban-set(cols)
                assert options
                cols.append(min(options))
            W=A+B
        for v,c in zip(W,cols):
            e=edge(v,x)
            C[e]=c
            O[e]=(x,v)
        P[x]=set(range(2*k))-set(cols)
        assert len(P[x])>=k
        check(set(C),C,2*k,oriented)
    return len(Ns)


def slot_indices(arcs, G, a):
    # The merged-slot bipartite edge-coloring constraints, for tau=1.
    # Finite check by exact backtracking (the proof uses Konig's theorem).
    arcs=sorted(arcs)
    n=len(arcs)
    A=set(arcs)
    adj=[set() for _ in arcs]
    def conflict(i,j):
        if i!=j:
            adj[i].add(j); adj[j].add(i)
    for i,(x,y) in enumerate(arcs):
        for j,(z,w) in enumerate(arcs[:i]):
            if x==z or (y==w and edge(x,z) in G):
                conflict(i,j)
    seen=set()
    for x,y in arcs:
        for z,w in arcs:
            if z==y and w!=x and (w,x) in A:
                T=tuple(sorted(((x,y),(y,w),(w,x))))
                seen.add(T)
    for T in seen:
        i,j=map(arcs.index,T[:2])
        conflict(i,j)
    cols=[-1]*n
    def rec():
        if -1 not in cols:
            return True
        i=max((i for i in range(n) if cols[i]<0),
              key=lambda i:(len({cols[j] for j in adj[i] if cols[j]>=0}),
                            len(adj[i]),-i))
        for c in range(a):
            if all(cols[j]!=c for j in adj[i]):
                cols[i]=c
                if rec():
                    return True
                cols[i]=-1
        return False
    assert rec()
    return dict(zip(arcs,cols))


def general_indices(A,G,a,tau):
    arcs=sorted(A)
    C={e:set() for e in arcs}
    def pair(e,f):
        C[e].add(f); C[f].add(e)
    for (u,v),(w,z) in combinations(arcs,2):
        if u==w or (v==z and edge(u,w) in G):
            pair((u,v),(w,z))
    T=set()
    for u,v in arcs:
        for w,z in arcs:
            if w==v and z!=u and (z,u) in A:
                T.add(tuple(sorted(((u,v),(v,z),(z,u)))))
    for e,f,g in T:
        pair(e,f)
    assert max(map(len,C.values()))<=a-1+tau
    cols={}
    for e in arcs:
        cols[e]=min(set(range(a+tau))-{cols[f] for f in C[e] if f in cols})
    return cols


def odd_cycles(I):
    cycles=set()
    nxt=dict(I)
    assert len(nxt)==len(I)
    for x in nxt:
        path=[]
        while x in nxt and x not in path:
            path.append(x); x=nxt[x]
        if x in path:
            V=path[path.index(x):]
            if len(V)%2:
                cycles.add(tuple(sorted((v,nxt[v]) for v in V)))
    return sorted(cycles)


def is_forest(E):
    seen=set()
    for v in sorted(set().union(*map(set,E))) if E else []:
        if v not in seen:
            W=component(E,v);seen|=W
            if sum(set(e)<=W for e in E)!=len(W)-1:
                return False
    return True


def forest_shades(G,E,tau):
    assert is_forest(E)
    seen=set(); C={}
    for r in sorted(set().union(*map(set,E))) if E else []:
        if r in seen:
            continue
        seen.add(r)
        todo=[(r,None,None)]
        while todo:
            u,p,c=todo.pop()
            children=sorted(neighbors(E,u)-({p} if p is not None else set()))
            used={}
            for v in children:
                ban={c}|{used[w] for w in used if edge(v,w) in G}
                q=min(set(range(tau+2))-ban)
                C[edge(u,v)]=q
                used[v]=q
                seen.add(v)
                todo.append((v,u,q))
    return C


def functional_shades(A):
    nxt=dict(A)
    assert len(nxt)==len(A)
    D={}
    for u,v in sorted(A):
        if u in D:
            continue
        path=[]
        while u in nxt and u not in path and u not in D:
            path.append(u);u=nxt[u]
        if u in path:
            i=path.index(u)
            assert (len(path)-i)%2==0
            for j in range(i,len(path)):
                D[path[j]]=(j-i)%2
            path=path[:i]
        c=D.get(u,1)
        for w in reversed(path):
            c=1-c;D[w]=c
    assert all(v not in nxt or D[u]!=D[v] for u,v in A)
    return {(u,v):D[u] for u,v in A}


def triangle_test():
    # Two odd directed cycles, one directed triangle; one even cycle.
    V=[[0,1,2,3,4],[4,5,6,7,8],[8,9,10],[11,12,13,14]]
    A={(v[i],v[(i+1)%len(v)]) for v in V for i in range(len(v))}
    G={edge(*e) for e in A}
    Aidx=slot_indices(A,G,2)
    cycles=[]
    for i in range(2):
        I=[e for e in A if Aidx[e]==i]
        cy=odd_cycles(I)
        assert all(len(c)>=5 for c in cy)
        cycles.extend(cy)
    R=next(set(T) for T in product(*cycles)
           if is_forest({edge(*e) for e in T}))
    C={}
    for i in range(2):
        I=[e for e in A if Aidx[e]==i and e not in R]
        for e,c in functional_shades(I).items():
            C[edge(*e)]=2*i+c
    for e,c in forest_shades(G,{edge(*e) for e in R},1).items():
        C[e]=4+c
    check(G,C,7,True)
    assert cycles
    # A fixed-ambient forest: the missing edge is a chord.
    E={(0,1),(0,2),(0,3),(0,4)}
    G=E|{(1,2),(3,4)}
    C=forest_shades(G,E,1)
    assert C[(0,1)]!=C[(0,2)] and C[(0,3)]!=C[(0,4)]
    check(E,C,3,True,G)
    # General triangle-multiplicity conflict bound on K4, tau=2.
    E,O=clique_seed(2)
    G=set(E);A=set(O.values())
    I=general_indices(A,G,2,2)
    C={}
    for j in range(4):
        F=[e for e in A if I[e]==j]
        assert odd_cycles(F)==[]
        for e,c in functional_shades(F).items():
            C[edge(*e)]=2*j+c
    check(G,C,8,True)
    return len(cycles),len(R)


def cap(a,tau):
    if a==1:
        return tau+2
    q=a if tau==1 else a+tau
    return min(a*(tau+2),2*q+cap((a+4)//5,tau))


def log5ceil(a):
    l,p=0,1
    while p<a:
        l+=1;p*=5
    return l


def witness(k,N):
    d=2*k-1
    # The stronger two-hub triangle-sparse example.
    x,y=2*d*N,2*d*N+1
    E=set()
    for i in range(N):
        L=range(2*d*i,2*d*i+d)
        R=range(2*d*i+d,2*d*(i+1))
        E.update(edge(u,v) for u in L for v in R)
        E.update((edge(x,L[0]),edge(y,L[1])))
    assert min(len(neighbors(E,v)) for v in range(y+1))>=d
    assert len(neighbors(E,x))==len(neighbors(E,y))==N>2*k
    W=[2*d*i+d for i in range(N)]
    z=y+1;E|={edge(0,z),edge(d,z)}
    for u,v in combinations(W,2):
        z+=1;E|={edge(u,z),edge(v,z)}
    assert max(len(neighbors(E,u)&neighbors(E,v)) for u,v in E)==1
    for r in range(1,d+1):
        for s in range(1,d+1):
            assert r*s<=k*(r+s-1)
    assert d*d>(k-1)*(2*d-1)
    return len(E)


rng=Random(391)
total=0
for k in (2,3,4,5):
    for trial in range(10):
        Ns=[]
        C,O=clique_seed(k)
        for x in range(2*k,2*k+12):
            t=min(2,rng.randrange(k+1))
            A=rng.sample(range(2*k),t)
            s=rng.randrange(min(k-t,x-2*k)+1)
            B=rng.sample(range(2*k,x),s)
            Ns.append(A+B)
        total+=extend(k,Ns)
        total+=extend(k,Ns,oriented=True)
# k=3 special mixed step with two prior core-degree-three vertices.
total+=extend(3,[[1,2,3],[1,4,5],[0,6,7]],allow_k3=True)
# All-core attachment with acyclic predecessor orientation, then mixed
# high-core-degree neighbors (outside the uniform h<=2 sufficient case).
total+=extend(4,[[0,1,2],[0,1,2],[8,9,3]],oriented=True)
cycles,removed=triangle_test()
bounds=0
for tau in range(1,7):
    for a in range(1,501):
        l=log5ceil(a)
        c=cap(a,tau)
        assert c<=a*(tau+2)
        assert 2*c<=5*a+4*(tau+1)*l+2*(tau+2)
        if tau==1:
            assert 2*c<=5*a+4*l+6
        bounds+=1
for k in range(3,8):
    witness(k,2*k+3)
print("BCGM Conjecture 2: exact illustrative checks")
print("ordered extensions verified:",total)
print("odd directed cycles / representatives:",cycles,removed)
print("fixed-ambient sibling-chord and general conflict checks: PASS")
print("integer recurrence bounds:",bounds)
print("two-hub triangle-sparse examples:",5)
print("All checks passed; the general proofs are in the note.")
```

## References

[1] T. Bartnicki, S. Czerwiński, J. Grytczuk and Z. Miechowicz, *Strong Arboricity of Graphs*, Graphs and Combinatorics 41 (2025), article 80. DOI: <https://doi.org/10.1007/s00373-025-02934-5>. Final version, pp. 2–3, Theorem 4 p. 6, Conjecture 2 p. 8. Preprint: <https://arxiv.org/abs/2303.08771>.

[2] M. Axenovich, P. Dörr, J. Rollin and T. Ueckerdt, *Induced and weak induced arboricities*, Discrete Mathematics 342(2) (2019), 511–519. DOI: <https://doi.org/10.1016/j.disc.2018.10.018>. Preprint: <https://arxiv.org/abs/1803.02152>, Definition 2, the partition observation, Theorems 7 and 8, and proof of Theorem 7.

[3] P. Hall, *On Representatives of Subsets*, Journal of the London Mathematical Society s1-10(1) (1935), 26–30. DOI: <https://doi.org/10.1112/jlms/s1-10.37.26>.

[4] V. G. Vizing, *On an estimate of the chromatic class of a p-graph*, Diskretnyi Analiz 3 (1964), 25–30. Original bibliographic record: <https://cir.nii.ac.jp/crid/1571980075458819456>.

[5] R. Rado, *A Theorem on Independence Relations*, Quarterly Journal of Mathematics os-13(1) (1942), 83–89. DOI: <https://doi.org/10.1093/qmath/os-13.1.83>.

