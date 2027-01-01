---
title: "Two short-cycle criteria for Aravind's rainbow induced path conjecture"
date: 2027-01-01
---

# Abstract

Let $k\geq5$ and let $G$ be a triangle-free graph with $\chi(G)\geq k$. We give two complementary sufficient conditions for a proper vertex colouring of $G$ to contain an induced rainbow path on $k$ vertices. The first relaxes the girth hypothesis in the proof of Babu, Basavaraju, Chandran and Francis: there are no rainbow cycles of lengths 4 through $k-1$, and no three-coloured square shares a two-edge path with a rainbow $k$-cycle. The second is a graph-only condition, valid for every proper colouring: writing $h_\ell$ for the number of induced cycles of length $\ell$, it suffices that
\[
 \sum_{\ell=4}^{k}\frac{2h_\ell}{(\ell-1)!}<1.
\]
In particular this applies to graphs of chromatic number five having at most two induced squares and no induced pentagons. A construction using equality gadgets gives arbitrarily large graphs with chromatic number $k$ for which every induced subgraph of chromatic number $k$ contains a square and a $k$-cycle, and which satisfy both criteria (the first under a specified colouring having a three-coloured square and a rainbow $k$-cycle). These are partial results, not a resolution of the first unrestricted case $\chi(G)=5$ or of Aravind's full conjecture.

# 1. Problem and prior results

All graphs here are finite and simple. A proper vertex colouring $\beta$ assigns colours to vertices with unequal colours on adjacent vertices, and is not required to use the minimum number of colours. A path or cycle is rainbow if all of its vertices have distinct colours. We write $P_k$ for the path on $k$ vertices and $C_k$ for the cycle on $k$ vertices. A cycle is an induced cycle, or a hole when its length is at least four, if the subgraph on its vertices has no other edges. A square means a cycle of length four, which is necessarily induced in a triangle-free graph.

Aravind's conjecture asserts the existence of an induced rainbow $P_{\chi(G)}$ in every properly coloured triangle-free graph. Babu, Basavaraju, Chandran and Francis (BBCF) [1, Conjecture 2] attribute the question to Aravind (personal communication, 2013). Scott and Seymour give the same conjecture, explicitly allowing nonoptimal colourings, in [2, Conjecture 1.1].

BBCF [1, Theorem 7] proved the conjecture for graphs whose girth is at least their chromatic number (at least four). The chromatic numbers at most three follow directly from the Gallai--Roy--Vitaver theorem and triangle-freeness. Thus the first open case is chromatic number five with a square. Scott and Seymour [2, Conclusion] report a check of all colourings of the particular 23-vertex, 5-chromatic Mycielski graph; we do not claim that as new. Scott and Seymour [2, Theorem 1.3] also proved that every prescribed induced rainbow path order is forced by sufficiently large chromatic number under a fixed clique bound.

Basavaraju, Chandran, Francis and Murali (BCFM) [3, Theorem 3] prove a threshold $(r-1)(s-1)(s-2)/2+s$ for induced rainbow $P_s$ in $K_{2,r}$-free graphs, and a threshold $s^{1+4/(g-4)}$ in graphs of girth $g\geq5$. Their Lemma 10 treats decreasing induced trees for an arbitrary chosen total order on the colours. Aravind, Gupta and Mathew [4, Theorem 1] improve the general triangle-free quantitative bound to $(\log_2\chi(G))^{1/2-o(1)}$ vertices. Their Theorem 2 guarantees an induced path seeing at least $\chi(G)/2$ distinct colours, but not necessarily rainbow. The latter conclusion is different from the conjecture.

Our first criterion is an extension of the BBCF argument, using the same refined greedy colouring and forced-vertex method. We reproduce the required argument with the exact weaker hypotheses, rather than asserting that the girth assumption can simply be dropped. Our second criterion uses the old orientation idea (Gallai--Roy--Vitaver; also used in [1--3]) with a choice of colour order made by counting the small holes. Neither criterion assumes optimality of the prescribed proper colouring.

# 2. The colouring-dependent criterion

**Theorem 1.** Let $k\geq5$ be an integer. Let $G$ be triangle-free with $\chi(G)\geq k$, and let $\beta$ be any proper colouring. Assume:

1. no cycle of length $\ell$ with $4\leq\ell<k$ is rainbow; and
2. no square using exactly three colours shares a two-edge path with a rainbow $k$-cycle.

Then $G$ contains an induced rainbow $P_k$ under $\beta$.

Here a shared two-edge path means the same three consecutive vertices and the same two edges belong to both cycles. In particular, the second condition holds automatically if every square is bichromatic (uses exactly two colours).

**Corollary 2.** In a triangle-free properly coloured graph of chromatic number at least $k\geq5$, if every square is bichromatic and there are no rainbow cycles of lengths $5,\ldots,k-1$, then there exists an induced rainbow $P_k$. For $k=5$, the additional condition on cycle lengths is empty.

## 2.1. Reduction and two facts about rainbow cycles

The hypotheses of Theorem 1 are inherited by induced subgraphs. Choose an inclusion-minimal induced subgraph with chromatic number at least $k$ and restrict the colouring. Its chromatic number equals $k$, because deleting a vertex reduces the chromatic number by at most one. It has minimum degree at least $k-1$: otherwise a $(k-1)$-colouring after deleting a vertex of degree at most $k-2$ could be extended to that vertex. We keep the notation $G$ for this subgraph.

Suppose, towards a contradiction, that there is no induced rainbow $P_k$.

**Closure property.** Every rainbow path on $k$ vertices induces a $k$-cycle. Indeed, a chord other than the edge joining the two ends of the path would give, together with the intervening path segment, a rainbow cycle of length less than $k$. A length-three cycle is excluded by triangle-freeness, and the other possible lengths are excluded by hypothesis 1. As the path is not induced, its ends must be adjacent. No other chord is possible. In particular, every rainbow $k$-cycle is induced.

**Neighbour property.** If $C$ is a rainbow $k$-cycle with consecutive vertices $y_1,\ldots,y_k$ (indices are cyclic), and a vertex $z$ outside $C$ is adjacent to $y_i$, then
\[
 \beta(z)\ \in\ \{\beta(y_j):1\leq j\leq k\}
      \setminus\{\beta(y_{i-1}),\beta(y_i),\beta(y_{i+1})\}.       \qquad\text{(1)}
\]
To prove this, properness excludes $\beta(z)=\beta(y_i)$. Suppose that (1) fails. If $\beta(z)\neq\beta(y_{i+1})$, the path
\[
 z,y_i,y_{i+1},\ldots,y_{i-2}
\]
traversing the cycle forwards is rainbow and has $k$ vertices (it omits $y_{i-1}$). By the closure property its ends are adjacent. Thus
\[
 z,y_i,y_{i-1},y_{i-2},z
\]
is a square sharing two consecutive edges of $C$, and it sees at least three colours from the three distinct cycle vertices. If it is rainbow this violates hypothesis 1; if it is three-coloured it violates hypothesis 2. In the other case $\beta(z)=\beta(y_{i+1})$, the reverse traversal
\[
 z,y_i,y_{i-1},\ldots,y_{i+2}
\]
omits $y_{i+1}$ and is rainbow. Its closure gives the square $z,y_i,y_{i+1},y_{i+2},z$, forbidden for the same reason. This proves (1). In particular, any neighbour of a vertex on a rainbow $k$-cycle has a colour appearing on that cycle, whether the neighbour is on the cycle or outside it.

This is the key modification to [1, Lemma 17]: each offending square contains an actual two-edge path from the rainbow $k$-cycle and therefore has at least three colours. It is not necessary to prohibit all squares in the graph.

## 2.2. Refined greedy colouring and forced vertices

Choose a total order on the colours of $\beta$. Process all vertices in order of their $\beta$ colours, and give each vertex the least positive integer not yet used at a neighbour. Let $\alpha(u)$ be that integer. We call the $\alpha$ values labels to distinguish them from the given colours $\beta$. The new colouring is proper. Within a $\beta$-colour class the internal order has no effect on the argument because the vertices are independent.

If a vertex $u$ has label $j$, then for each $1\leq i<j$ it has a neighbour labelled $i$ with strictly smaller $\beta$ colour. This is because otherwise label $i$ would have been available when $u$ was processed. Consequently, from a vertex of label $j$ one can follow a path with any prescribed strictly decreasing sequence of labels from $\{1,\ldots,j-1\}$, and at the same time the $\beta$ colours strictly decrease. Such a path is called decreasing. It is a rainbow path, since its colours are distinct. This is the refined greedy procedure and descending-path property of [1, Section 2, Lemma 4].

The maximum label is at least $k$, because $\alpha$ is a proper colouring of a $k$-chromatic graph. It cannot exceed $k$. If it did, there would be a decreasing path $y_{k+1},y_k,\ldots,y_1$ on $k+1$ vertices. The two overlapping paths of length $k$ in vertices must close into rainbow $k$-cycles. Their new edges $y_{k+1}y_2$ and $y_ky_1$ would give the rainbow square $y_{k+1},y_2,y_1,y_k,y_{k+1}$, forbidden by hypothesis 1. Thus the maximum label is exactly $k$.

Take a vertex $v=v_k$ of label $k$ and a decreasing path
\[
 v_k,v_{k-1},\ldots,v_1,\qquad \alpha(v_i)=i.
\]
It closes into an induced rainbow $k$-cycle, which we call the primary cycle. Put $b_i=\beta(v_i)$, so $b_1<\cdots<b_k$. Call a vertex forced if it is reachable from $v$ along a decreasing path (including the length-zero path to $v$).

**Claim 3.** The neighbours of $v$ consist of exactly one vertex $u_i$ with each label $i\in\{1,\ldots,k-1\}$. Its colour is $b_i$, and the edge $vu_i$ belongs to a rainbow $k$-cycle of forced vertices.

For each $i$ choose a neighbour $u_i$ with label $i$ and colour smaller than $\beta(v)$. For $i=k-1$ choose $u_{k-1}=v_{k-1}$. Each $\beta(u_i)$ belongs to the primary palette, by the neighbour property. We prove the colour and cycle assertions by descending induction on $i$, starting at $k-1$, where the primary cycle suffices.

If $\beta(u_i)=b_j>b_i$, then the already established $u_j$ has colour $b_j$ and its edge with $v$ lies on a rainbow $k$-cycle. The vertex $u_i$ is not on that cycle (since $u_j$ is there with its colour and $u_i\neq u_j$ by their labels). It is a neighbour of $v$ with the colour of a consecutive cycle neighbour $u_j$, contradicting (1). Hence $\beta(u_i)\leq b_i$.

From $u_i$ take a decreasing path $y_i,y_{i-1},\ldots,y_1$ with $y_i=u_i$ and $\alpha(y_j)=j$. In the path
\[
 y_1,\ldots,y_i,v,v_{k-1},\ldots,v_{i+1}
\]
the first $i$ colours are at most $b_i$, and the others are the $k-i$ larger primary colours. Thus this path is rainbow, and closes into the required $k$-cycle. All its vertices are forced. The vertex $v_i$ is adjacent to $v_{i+1}$ on this cycle, so its colour $b_i$ appears somewhere on the cycle by the neighbour property (also if $v_i$ belongs to the cycle). It can occur only among $y_i,\ldots,y_1$; the colours decrease strictly from $y_i$ and $\beta(y_i)\leq b_i$. Therefore it occurs at $y_i=u_i$. This proves $\beta(u_i)=b_i$ and completes the induction.

To prove uniqueness, any other neighbour $u$ of $v$ has primary colour $b_j$ by the neighbour property. If $u\neq u_j$, the preceding argument with the cycle containing $vu_j$ and (1) is a contradiction. So the listed vertices exhaust the neighbours of $v$, giving the claim.

It follows also that any rainbow $k$-cycle through $v$ uses exactly the primary palette: every colour $b_i$ occurs at $v$ or a neighbour of $v$, and hence is in such a cycle's palette.

**Claim 4.** If $u$ is forced with label $i$, then $\beta(u)=b_i$. For every decreasing path $P$ from $v$ to $u$, there is a rainbow $k$-cycle containing $P$ as a subpath, consisting of forced vertices and using precisely the primary palette.

We prove this by descending induction on labels. There is only one forced vertex of label $k$, namely $v$. There is also only one of label $k-1$, namely $v_{k-1}$, by Claim 3. These cases hold using the primary cycle. Suppose the assertions hold for all labels larger than $i$, and take any decreasing path $P$ from $v$ to $u$ of label $i$. Let $z$ be the vertex immediately preceding $u$ on $P$, with label $j>i$, and let $P_z$ be the prefix of $P$ ending at $z$.

The induction hypothesis supplies a rainbow $k$-cycle containing $P_z$, with the primary palette. By the neighbour property, $\beta(u)$ is in that palette. It is smaller than $\beta(z)=b_j$. If $\beta(u)=b_l$ with $i<l<j$, the refined greedy property gives another neighbour $y$ of $z$ with label $l$ and smaller colour than $z$. It is forced along $P_z$ followed by $y$. The induction hypothesis gives $\beta(y)=b_l$ and a rainbow $k$-cycle containing $P_z$ followed by $y$. Since $u\neq y$, the colour $b_l$ of $u$ coincides with that of the consecutive cycle neighbour $y$ of $z$, contradicting (1). Thus $\beta(u)\leq b_i$.

Let $y_i,y_{i-1},\ldots,y_1$ be a decreasing path from $y_i=u$ with labels $i,i-1,\ldots,1$. Let $Q$ be a decreasing path from $v$ with the labels in $\{i+1,\ldots,k-1\}$ that do not occur on $P_z$, taken in decreasing order after $v$ (if there are none, $Q$ consists of $v$ alone). By the induction hypothesis, every vertex of $Q$ and $P_z$ has its label's primary colour. The two paths intersect only at $v$, since their other labels are disjoint. The reverse of $Q$ followed by $P_z$ and then by $y_i,y_{i-1},\ldots,y_1$, joining the paths at their common endpoints as appropriate, has exactly $k$ vertices. There is no repeated vertex: the low labels of its final segment do not occur on the high-label paths. Its colours are also distinct because the high-label part uses precisely $b_{i+1},\ldots,b_k$ and the low-label colours are strictly decreasing starting at a colour at most $b_i$.

The resulting rainbow path closes into a rainbow $k$-cycle containing $P$ as a subpath, and all its vertices are forced. As it contains $v$, its colours are exactly the primary palette by Claim 3. The $i$ strictly decreasing colours of the low-label segment must therefore be exactly $b_i,\ldots,b_1$. In particular $\beta(u)=b_i$. This proves the claim.

**Claim 5.** For a forced vertex $u$ of label $i$ and every $j<i$, exactly one forced neighbour of $u$ has label $j$. The edge to that neighbour belongs to a rainbow $k$-cycle of forced vertices and primary colours.

Take any decreasing path to $u$. The refined greedy property supplies a lower-labelled neighbour of label $j$ and smaller colour. It is forced by extending the path, and Claim 4 supplies the cycle containing the edge. If a second forced neighbour of $u$ had label $j$, Claim 4 would make its colour $b_j$, the same as the chosen neighbour on the cycle. It must be outside the cycle and is prohibited by (1). This proves Claim 5.

## 2.3. The final degree contradiction

Put $t=v_{k-2}$, so it is a forced vertex of label $k-2$. There are exactly $k-3$ lower-labelled forced neighbours by Claim 5. The only higher-labelled forced vertices are $v$ and $v_{k-1}$, of which just $v_{k-1}$ is adjacent to $t$: the primary cycle is induced. No equal-labelled vertex can be adjacent. Consequently $t$ has exactly $k-2$ forced neighbours.

Suppose $u$ is a neighbour of $t$ which is not forced. Applying (1) to the primary cycle shows that $\beta(u)$ belongs to the primary palette and is none of $b_{k-3},b_{k-2},b_{k-1}$. Applying (1) to the cycles supplied by Claim 5 for the lower-labelled neighbours of $t$ excludes every $b_j$ with $1\leq j\leq k-3$. The sole possibility is $\beta(u)=b_k$.

We now use the refined greedy property to choose three decreasing paths:

* $v_{k-1},a_{k-3},a_{k-4},\ldots,a_1$, with $a_i$ of label $i$;
* $v_{k-1},d_{k-4},d_{k-5},\ldots,d_1$, with $d_i$ of label $i$;
* $v,x_{k-2},x_{k-3}$, with the indicated labels.

All chosen vertices are forced (prepend $v$ to the first two paths); Claim 4 gives their primary colours. These paths may overlap, but the following four paths have distinct colours at all their vertices and therefore cannot repeat a vertex:
\[
 \begin{aligned}
 &u,t,v_{k-1},a_{k-3},\ldots,a_1,\\
 &d_1,\ldots,d_{k-4},v_{k-1},v,x_{k-2},x_{k-3},\\
 &u,t,v_{k-1},d_{k-4},\ldots,d_1,x_{k-3},\\
 &a_1,\ldots,a_{k-3},v_{k-1},v,x_{k-2}.
 \end{aligned}
\]
To be precise, the third line is used after the second has been closed, providing the edge $d_1x_{k-3}$. Each line uses exactly the $k$ primary colours; its other edges are from the chosen paths or the primary cycle or the edge $ut$. Hence by the closure property the first gives $ua_1$, the second gives $d_1x_{k-3}$, the third gives $ux_{k-3}$, and the fourth gives $a_1x_{k-2}$.

Together with $x_{k-2}x_{k-3}$ this produces the square $u,a_1,x_{k-2},x_{k-3},u$. Its colours are respectively $b_k,b_1,b_{k-2},b_{k-3}$, all distinct because $k\geq5$. This violates hypothesis 1. Thus all neighbours of $t$ are forced, so its degree is exactly $k-2$, contrary to the minimum degree of the critical graph.

The contradiction proves Theorem 1, and Corollary 2 follows immediately.

For comparison with [1, Section 3.2], the argument above uses the closing-path observation, the greedy colouring, the neighbour lemma, the forced-vertex assertions and the final degree argument. The auxiliary girth-based Corollary 22 there is not used. In the neighbour lemma each prohibited square has a specified two-edge overlap with a rainbow $k$-cycle. In the maximum-label and final-degree contradictions the squares are rainbow. These are all the short-cycle exclusions required apart from the rainbow chord exclusions in the closure property and triangle-freeness. In particular, a mere assumption of no rainbow squares without hypothesis 2 would not justify (1).

# 3. An induced-hole count criterion for all proper colourings

Here the hypotheses depend only on the graph, not on the given proper colouring.

**Theorem 6.** Let $k\geq5$ and let $G$ be triangle-free with $\chi(G)\geq k$. For $4\leq\ell\leq k$, let $h_\ell$ be the number of induced cycles of length $\ell$ in $G$ (counting each unoriented cycle once). If
\[
 \sum_{\ell=4}^{k}\frac{2h_\ell}{(\ell-1)!}<1,                    \qquad\text{(2)}
\]
then every proper vertex colouring of $G$ contains an induced rainbow $P_k$.

**Proof.** Fix a proper colouring $\beta$ and choose a uniformly random total order on the finite set of colours it uses. Orient each edge from its smaller to its larger colour. Every directed path under this orientation has strictly increasing colours.

Call a rainbow induced $\ell$-cycle bad for the chosen total order if there is a traversal of its vertices, starting anywhere and using one of the two cycle directions, for which the sequence of its $\ell$ colours is strictly increasing. These traversals give $2\ell$ distinct possible linear orders on its $\ell$ distinct colours. The relative order on those colours is uniform over their $\ell!$ possible orders. Therefore a specified rainbow $\ell$-cycle is bad with probability exactly
\[
 \frac{2\ell}{\ell!}=\frac{2}{(\ell-1)!}.
\]
An induced cycle that is not rainbow is never bad. By the union bound, (2) ensures that some total order has no bad induced cycle of length at most $k$. Triangle-freeness ensures there are no cycles of length three. Fix such an order and its acyclic orientation.

There is a directed path on at least $k$ vertices, by the Gallai--Roy--Vitaver theorem. In this acyclic situation it also follows directly: assign each vertex the maximum number of vertices in a directed path ending there; along every directed edge this number increases, giving a proper colouring whose maximum label is at least $\chi(G)$. Use a consecutive $k$-vertex segment $p_1,\ldots,p_k$ of such a directed path. It is rainbow.

If it is not induced, choose a chord $p_ip_j$ with $i<j$ for which $j-i$ is minimal among all chords of that path. Triangle-freeness gives $j-i\geq3$. The path segment $p_i,p_{i+1},\ldots,p_j$ together with the chord is an induced cycle of length $\ell=j-i+1\leq k$: any extra edge other than the chord among its vertices would be a chord of smaller gap, contrary to minimality. The segment is increasing in the chosen colour order. Thus this cycle is bad, contrary to the choice of order. No chord exists, completing the proof.

The minimum-gap argument is why only induced cycles are counted in (2); no assumptions concerning the colours of cycles are needed. If the graph has $\chi(G)=k$, the conclusion verifies Aravind's conjecture for the graph. For example, when $k=5$, the sufficient inequality reads
\[
 \frac{h_4}{3}+\frac{h_5}{12}<1,
\]
which includes the class $h_4\leq2,\ h_5=0$. This criterion is not a general bound in terms of $\chi(G)$ alone.

# 4. Nonvacuity in chromatic cores: short cycles with equality gadgets

We give examples for each fixed $k\geq5$ of unbounded order that satisfy Theorem 6 and admit a proper colouring satisfying Theorem 1 with a three-coloured square. Importantly, their $k$-chromatic induced subgraphs cannot eliminate these short cycles. The examples also have a rainbow $k$-cycle in that specified colouring, inside every such induced subgraph. They are therefore beyond both the original girth class and the simpler situation with no rainbow $k$-cycle.

By Erdős's high-girth, high-chromatic-number theorem [5], there exist finite simple graphs with girth arbitrarily large and chromatic number at least $k$. Choose such a graph with girth greater than $k+3$ and pass to a subgraph minimal under vertex and edge deletion with chromatic number at least $k$. Call it $H$. Necessarily $\chi(H)=k$ by vertex minimality, and for every edge $ab$ of $H$ the graph $E=H-ab$ is $(k-1)$-colourable by edge minimality. In every $(k-1)$-colouring of $E$ the terminals $a,b$ have the same colour: if they differed, restoring $ab$ would give a $(k-1)$-colouring of $H$. Conversely a $(k-1)$-colouring of $E$ with the common terminal colour can be relabelled to realize any specified common colour from a palette of at least $k-1$ colours. Any path joining the terminals in $E$ has length at least $g(H)-1>k+2$, because adjoining $ab$ produces a cycle of $H$. These properties are the equality gadget.

Construct a skeleton $S$ representing all edges of an abstract $K_k$ with labels $0,\ldots,k-1$. A physical vertex in $S$ is called a clone of its abstract label. All physical edges represent distinct abstract edges, except that the same physical edge will belong to two cycles. Specifically:

* Make a square on clones of labels $0,1,2,3$ in cyclic order.
* Make a $k$-cycle on clones of labels $0,2,1,3,4,5,\ldots,k-1$ in cyclic order. Identify precisely the two clones of labels $1,2$ with the corresponding square vertices, so the two cycles share their physical edge of labels $1,2$; all other clones are new, even when an abstract label repeats across the cycles.
* For every abstract edge not already represented in either cycle, make an isolated edge between two fresh clones of its abstract endpoints.

The two cycles share exactly one abstract edge, namely $1,2$. Thus every unordered pair of distinct abstract labels appears on exactly one physical edge of the skeleton. Every skeleton vertex is incident to at least one represented edge. The cyclic component of the skeleton is a theta graph consisting of the shared edge and two internally disjoint paths of lengths 3 and $k-1$. Its three cycles have lengths $4,k,k+2$; the two short cycles are induced. The other components are isolated edges.

For each abstract label, choose one of its physical clones as a centre. Join it to each other clone of that label by a separate copy of the equality gadget $E$, identifying the two terminals of that copy with the centre and the other clone, leaving all gadget interiors disjoint and otherwise adding no edges. When a label has just one clone, add no gadget for it. Denote the resulting graph by $G$.

The graph is finite and simple: different copies meet only at shared terminals, and no gadget has an edge directly between its terminals. A simple cycle involving gadget interior vertices either is entirely within the gadget containing one of those vertices, or contains a path through that gadget between its two distinct terminals. The former has length greater than $k+3$; the latter has length greater than $k+2$. This follows because a simple cycle which enters the interior from a terminal and leaves the gadget must leave through the other terminal, or it would repeat the first terminal. Consequently the only cycles in $G$ of length at most $k$ are the two short skeleton cycles, and they are still induced. In particular $G$ is triangle-free.

Colour all clones by their abstract labels using $k$ colours. Extend over every copy of $E$ with the specified common terminal colour, as above. This gives $\chi(G)\leq k$. If instead $G$ were $(k-1)$-colourable, every pair of terminals in every gadget would have to agree. Therefore all clones of each abstract label would have the same colour, through their star of equality gadgets. Every abstract edge is represented by a physical edge, so these colours would give a proper $(k-1)$-colouring of $K_k$, which is impossible. We conclude $\chi(G)=k$.

We also claim that deleting any one skeleton vertex $s$ leaves a $(k-1)$-colourable graph. Indeed at least one represented abstract edge $e$ disappears, as each edge of $K_k$ is represented uniquely and $s$ has a skeleton neighbour. Colour the abstract graph $K_k-e$ in $k-1$ colours, assign the resulting colour of each label to all its surviving clones, and extend across the equality gadgets. Even for a gadget with a deleted terminal, the extension is valid: regard the deleted terminal's intended colour as that of its abstract label, choose the appropriate colouring of the whole copy, and restrict to its surviving vertices. No surviving skeleton edge violates properness because all are represented edges of $K_k-e$. This proves the claim. Hence every induced subgraph of $G$ whose chromatic number equals $k$ contains every skeleton vertex, in particular both the square and the $k$-cycle.

There are exactly $h_4=h_k=1$ holes of lengths in the range $4$ through $k$, with all other such counts zero. Thus (2) holds, since
\[
 \frac13+\frac{2}{(k-1)!}\leq \frac{5}{12}<1 .
\]
So Theorem 6 applies to $G$ under every proper colouring. Yet every induced subgraph of chromatic number $k$ has girth four, preventing application of the BBCF girth theorem to a $k$-chromatic induced subgraph.

For a specific proper colouring for Theorem 1, give the opposite square vertices labelled $0$ and $2$ the same colour and give every other vertex a distinct colour, different from that shared colour. The repeated pair is nonadjacent (they are opposite on the square and belong to different abstract groups). The square uses exactly three colours and is not rainbow. The only other cycle of length at most $k$ is the $k$-cycle, which is rainbow because it contains the shared label-2 vertex but not the square's label-0 vertex. These two cycles share just their single common edge. Thus the hypotheses of Theorem 1 hold, and every induced subgraph of chromatic number $k$ still contains both of these cycles in the prescribed colouring. Alternatively, assigning the two other opposite square vertices a second common colour gives the bichromatic-square version in Corollary 2. In either colouring all other physical vertices receive private new colours; the colouring is permitted to be nonoptimal.

The girth of the input $H$ can be arbitrarily large. Since at least one equality gadget is used (there are distinct clones of labels $0$ and $3$), the orders of the graphs $G$ are unbounded for each fixed $k$. This is an existence construction using the classical theorem of Erdős, not a finite search for a high-girth, high-chromatic-number graph.

# 5. Conclusion and verification

The first result extends the BBCF girth proof to an explicit condition on colours of short cycles and on their two-edge overlaps with rainbow $k$-cycles. The second is a separate graph-only sufficient condition obtained by choosing the colour order to avoid short monotone holes; it guarantees the path for all proper colourings. The equality-gadget examples demonstrate that both have nontrivial scope even at the first open chromatic number, and extend to every $k\geq5$ without a high-girth induced subgraph of the full chromatic number. Neither theorem covers all triangle-free graphs of chromatic number five, and the full conjecture remains unresolved by this note.

The accompanying verification script checks the colour-order probability on small cycles by enumerating permutations, the minimum-gap chord argument on all small path-with-chords graphs, the finite colour-index patterns in the final forced-vertex argument, and the labelled skeleton and deletion colourings for small $k$. These are exact finite regression checks, not a replacement for either proof or for Erdős's existence theorem.

This is an AI-assisted research note, independently internally mathematically reviewed. It is not an external peer-reviewed publication or a formal kernel-checked proof. We credit [1] for the underlying forced-vertex argument, the classical orientation method for the second proof, [3] for the use of arbitrary total colour orders in decreasing-path arguments, and [5] for the high-girth input. No absolute priority is asserted.

# References

[1] J. Babu, M. Basavaraju, L. S. Chandran and M. C. Francis, *On induced colourful paths in triangle-free graphs*, Discrete Applied Mathematics **255** (2019), 109--116. DOI: [10.1016/j.dam.2018.08.004](https://doi.org/10.1016/j.dam.2018.08.004). [arXiv:1604.06070v2](https://arxiv.org/pdf/1604.06070v2), especially Conjecture 2, Theorem 1 (Gallai--Roy--Vitaver), Lemma 4, Theorem 7 and Section 3.2.

[2] A. Scott and P. Seymour, *Induced subgraphs of graphs with large chromatic number. IX. Rainbow paths*, Electronic Journal of Combinatorics **24**(2) (2017), P2.53. [arXiv:1702.01094v2](https://arxiv.org/pdf/1702.01094v2), Conjecture 1.1, Theorem 1.3 and Conclusion.

[3] M. Basavaraju, L. S. Chandran, M. C. Francis and K. Murali, *Variants of the Gyárfás--Sumner conjecture: oriented trees and rainbow paths*, Journal of Graph Theory **108**(1) (2025), 136--161. [arXiv:2111.13115v3](https://arxiv.org/html/2111.13115v3), Theorem 3 and Lemma 10.

[4] N. R. Aravind, S. Gupta and R. Mathew, *Towards a conjecture on long induced rainbow paths in triangle-free graphs*, [arXiv:2601.00602v1](https://arxiv.org/html/2601.00602v1), 2 January 2026, Conjecture 1 and Theorems 1--2.

[5] P. Erdős, *Graph theory and probability*, Canadian Journal of Mathematics **11** (1959), 34--38. DOI: [10.4153/CJM-1959-003-9](https://doi.org/10.4153/CJM-1959-003-9).
