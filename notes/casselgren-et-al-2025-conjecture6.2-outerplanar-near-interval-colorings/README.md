---
title: "Near-interval colorings of outerplanar graphs from fan strips and marked ears"
date: "2 January 2027"
---

## Abstract

Casselgren, Małafiejski, Pastuszak and Petrosyan ask whether every outerplanar graph admits a proper edge coloring in which the spectrum at each vertex misses at most one integer between its minimum and maximum (Discrete Applied Mathematics 372 (2025), 23–36, Conjecture 6.2). We prove three related partial results. First, there is a local extension that preserves existing deficiencies and certifies a recursive class built from faces of arbitrary lengths at least four and strips of at least three triangles, with arbitrary degrees and suitable specified continuation edges. Second, explicit constructions give Eulerian maximal outerplanar graphs of unbounded even maximum degree which have near-interval colorings but cannot have interval colorings. Third, every 2-connected outerplanar bipartite base whose bounded faces have lengths at least six can be extended by attaching triangular ears to a matching of suitable boundary edges in each face; if at most $s-2$ edges are marked in a face of length $2s$, a proper coloring exists which is interval at every base vertex and has precisely one missing color at each new ear. This includes examples with arbitrarily many triangular faces in one block and arbitrarily large maximum degree. These are restricted positive results for Conjecture 6.2, not a proof or disproof of the unrestricted conjecture.

## 1. Definitions and known scope

All graphs here are finite, simple and undirected. An outerplane graph has a fixed plane drawing with all vertices on the outer face. An outerplanar graph is one admitting such a drawing. The boundary of the outer face of a 2-connected outerplane graph is a simple cycle through every vertex. A triangular bounded face is called separating if all three of its edges are internal (not on the outer face); this is the usage of [2, p. 24] and [4, Section 1]. It does not mean that its interior contains a vertex.

We temporarily allow colors from $\mathbb Z$. For a proper edge coloring $c$, write

$$S_c(v)=\{c(e):e\text{ is incident with }v\},$$

and for nonempty $S_c(v)$ put

$$h_c(v)=\max S_c(v)-\min S_c(v)+1-|S_c(v)|.$$

For isolated vertices put $h_c(v)=0$. A coloring is interval if $h_c(v)=0$ everywhere, and near-interval if $h_c(v)\leq1$ everywhere. Translation of all colors makes them positive. If a global definition requires every color between $1$ and the largest color to be used, delete unused colors by an increasing compression of the palette: properness persists and no local missing-color count increases.

The exact conjecture C6.2 of [1, p. 35] asks for a near-interval coloring of every outerplanar graph. Theorem 3.5 of [1] proves this for maximum degree at most six; its Theorem 3.6 proves the stronger property for a 2-connected outerplanar graph of maximum degree at most six that all degree-two vertices can have interval spectra, except for an odd cycle. Their Section 3 discusses gluing blocks under the degree restriction.

We record additional prior results since they limit the novelty of special outerplanar examples. Khachatrian [2, Definition 6, Lemma, Theorem 1 and Corollary 2] considers the same invariant, called the gap number (the minimum over proper colorings of the largest total number of missing integers at a vertex). His construction colors every triangle-free outerplanar graph with at most one missing integer at each vertex. More generally, for a 2-connected outerplane graph, his lemma gives a proper coloring interval at any prescribed root vertex, with maximum local deficiency bounded by

$$f_3+\operatorname{sgn}\left(\sum_{\substack{j\geq5\\ j\text{ odd}}}f_j\right),$$

where $f_j$ counts bounded faces of length $j$. The construction in his Theorem 1 combines such colorings over blocks with the corresponding maximum of block bounds. In particular, one triangular face and otherwise even bounded faces per block is already covered. The total-deficiency bound in [2] is a different quantity. The earlier results of Axenovich and Giaro–Kubale, recorded in [2, Theorems A3–A4] and [4, Section 1], give interval colorings for outerplanar triangulations without separating triangles (with more than three vertices) and bipartite outerplanar graphs, respectively. Petrosyan [4, Theorem 5 and Corollary 6] gives interval colorings of an unbounded special class of triangular fan graphs with separating triangles.

The distinction between a single missing integer and multiple separated gaps matters. Casselgren and Petrosyan [3, Sections 1–2] describe weak local deficiency as the length of a largest consecutive run of missing colors. They credit the method of [2] for weak local deficiency at most one for all outerplanar graphs. This permits several separate missing integers at the same vertex, unlike Conjecture 6.2. We prove the strong condition in our classes. Their recent work does not remove that distinction.

## 2. Two local extension lemmas

In an already near-interval colored 2-connected outerplane graph, call an outer boundary edge $uv$ **eligible** if its color is an extreme (minimum or maximum) of both $S_c(u)$ and $S_c(v)$. This is a property of the specified coloring, not an intrinsic property of the uncolored graph. The minimum and maximum at each vertex are distinct, since all degrees are at least two.

We will attach new vertices on the exterior side of an eligible boundary edge, retaining that edge in the graph as an internal edge. At each endpoint we will enlarge the existing spectrum by a consecutive interval immediately outside the extreme at the old edge. Thus we will preserve its number of missing colors. To prove the lemmas, translation and reflection of the integer palette allow us to normalize the color of $uv$ to zero and to suppose that zero is the maximum at $u$. At $v$ there are two cases: zero is a maximum (the same-extreme case) or a minimum (the opposite-extreme case). If the original color was $k$ and the appropriate sign was $\epsilon\in\{1,-1\}$, convert every relative color $a$ below to $k+\epsilon a$. Consequently no assumptions about the absolute values or lengths of the old spectra are needed.

### Lemma 1 (general polygon attachment)

Let $r\geq4$. Attach an $r$-gon along the eligible edge $uv$, that is, add a new $u$–$v$ path of $r-1$ edges with $r-2$ fresh internal vertices and retain $uv$. There is an extension of the coloring which preserves all old local deficiencies, is near-interval on the new vertices, and makes every newly created outer boundary edge eligible.

**Proof.** In the normalization above, color the new path from $u$ to $v$ with first color $1$ and last color $1$ in the same-extreme case or $-1$ in the opposite-extreme case. This adds an adjacent unused color at each old endpoint. Put $L=r-1$. For a pair $(a,b)$, the notation $(a,b)^j$ means a list consisting of $j$ copies of the two-entry list $(a,b)$; a zero power is the empty list. The four path color lists are

$$
\begin{array}{c|c|l}
r&\text{extremes}&\text{ordered list of path colors}\\
\hline
2s&\text{same}&(1,2)^{s-1},1\\
2s&\text{opposite}&1,0,-1,(0,-1)^{s-2}\\
2s+1&\text{same}&(1,2)^{s-2},1,2,3,1\\
2s+1&\text{opposite}&1,2,0,-1,(0,-1)^{s-2}
\end{array}
$$

with $s\geq2$ in each case. For $r=2s$ each list has $2s-1=L$ entries; for $r=2s+1$ it has $2s=L$ entries. The first and last entries have the required values. Consecutive entries are distinct and their absolute differences are at most two. Every new vertex has degree two at the time of attachment, so its spectrum has at most one missing integer. Every edge of the new boundary path is extreme at its new endpoint or endpoints, since each such vertex has degree two. At $u$ and $v$ the newly assigned colors are the new extremes. This proves all assertions. $\square$

### Lemma 2 (fan strip attachment)

Let $t\geq3$. Along the eligible boundary edge $uv$, attach a strip of $t$ triangles with common center $u$. Introduce fresh vertices $x_1,\ldots,x_t$, all edges $ux_i$, and the edges of the path

$$v,x_1,x_2,\ldots,x_t.$$

The old edge $uv$ is retained; the bounded faces of the added strip are the triangle $uvx_1$ and the triangles $ux_ix_{i+1}$ for $1\leq i<t$. The new outer boundary path from $v$ to $u$ goes through $x_1,\ldots,x_t$ in that order. Then there is a near-interval extension which preserves all old local deficiencies and makes the terminal spoke $ux_t$ eligible.

**Proof.** Write $a_i=c(ux_i)$, $b_0=c(vx_1)$, and $b_i=c(x_ix_{i+1})$ for $1\leq i<t$, in normalized colors. In the opposite-extreme case take

$$a_i=i\quad(1\leq i\leq t),\qquad b_i=i-1\quad(0\leq i<t).$$

Then $S_c(u)$ acquires exactly $1,\ldots,t$ and $S_c(v)$ acquires $-1$. At every $x_i$ with $1\leq i<t$ the spectrum is

$$\{i-2,i-1,i\};$$

the terminal vertex $x_t$ has spectrum $\{t-2,t\}$. These are proper near-interval spectra, and the terminal color $t$ is the maximum at both $u$ and $x_t$.

In the same-extreme case take

$$
a_1=2,\quad a_2=1,\quad a_i=i\quad(3\leq i\leq t),
$$

and the first $t$ entries of the following list for the path colors:

$$
(b_0,b_1,b_2,b_3,b_4,b_5,\ldots)
=(1,0,2,5,3,4,\ldots),
\qquad b_i=i-1\quad(i\geq4).
$$

Now $u$ again acquires all of $1,\ldots,t$, and $v$ acquires $1$. For $t\geq3$ the vertices $x_1,x_2$ have spectra $\{0,1,2\}$. If $x_3$ is internal ($t\geq4$), its spectrum is $\{2,3,5\}$. If $x_4$ is internal ($t\geq5$), its spectrum is $\{3,4,5\}$. Every further internal vertex $x_i$ with $5\leq i<t$ has $\{i-2,i-1,i\}$. The terminal spectra are, in the three possible ranges,

$$S_c(x_t)=
\begin{cases}
\{2,3\},&t=3,\\
\{4,5\},&t=4,\\
\{t-2,t\},&t\geq5.
\end{cases}$$

All these spectra are proper and near-interval. The largest new spoke color at $u$ is $a_t=t$, and $t$ is either a minimum or maximum at $x_t$ in every case. This proves eligibility of the terminal spoke. For completeness, the same formulas also give a near-interval extension for $t=2$; in the same-extreme case the terminal spoke then need not be eligible at $u$, so the continuation statement is deliberately restricted to $t\geq3$.

In both cases all old local deficiencies are unchanged: the enlarged portion of each old spectrum is consecutive immediately outside the corresponding extreme, and other old vertices are untouched. Reflection and translation return the colors to the original setting. $\square$

### Persistence of other boundary edges

Suppose a different boundary edge was already eligible before either attachment. If it shares an endpoint with $uv$, then there are just two edges of the current outer boundary at that endpoint. Since the coloring is proper and both boundary edges are extreme there, they occupy opposite extremes. Enlarging the spectrum on the side of $uv$ therefore cannot destroy the extreme property at the other boundary edge. An eligible boundary edge disjoint from $uv$ is entirely untouched. It follows that **all previously eligible unconsumed boundary edges remain eligible**. This is important for repeatedly using the two lemmas, and does not assume that every new edge from a fan strip is eligible.

## 3. A recursive class and its exact guarantee

Define a class of marked outerplane constructions, as follows. Start with a single cycle of length at least three, and declare every boundary edge available. Repeatedly choose an available boundary edge; perform one of the following two operations outside it. In either operation remove the consumed edge from the available list.

1. Glue a face of length $r\geq4$ using Lemma 1, and declare every edge of the newly created boundary path available.
2. Glue a fan strip with $t\geq3$ triangles using Lemma 2, with a specified center at one endpoint of the consumed edge, and declare the terminal spoke available. All other newly created boundary edges of that strip remain unmarked in the guaranteed construction.

All other available edges are retained. The class consists of uncolored graphs obtained by forgetting the marks after any finite number of operations. One may also use further boundary edges that are independently checked to be eligible in the constructed coloring, but the uncolored class just defined needs no such additional check.

**Theorem 1.** Every graph in this recursive class has a near-interval coloring. The constructive statement holds for all lengths and strip sizes specified above, with no bound on maximum degree, number of faces, or number of operations.

**Proof.** An even starting cycle has alternating colors $1,2$; an odd one has alternating colors $1,2$ along all but its final edge, which gets color $3$. Both colorings are proper and near-interval. All boundary edges are eligible because every vertex has degree two. By Lemmas 1 and 2 each operation preserves near-intervality and certifies the availability of the newly declared boundary edges. The preceding persistence observation proves that the other declared edges still have the required property. Induction proves the theorem. $\square$

Each operation preserves 2-connectedness and the outerplane embedding: the old boundary edge is replaced, as part of the outer boundary, by a simple path through fresh vertices, leaving the old edge in the interior. In a fan strip all added chords run from the specified center to vertices on that new path and do not cross. Thus the construction is genuinely outerplanar.

In particular, nontriangular face attachments may branch along all their new boundary edges, and fan strips can be arbitrarily long, can continue through further nontriangular faces, and can be inserted into a branching construction. If such strips recur, their center can acquire arbitrarily many neighbors. Starting with a triangle and attaching strips to all three of its original boundary edges also puts a separating triangle in the same 2-connected graph. This last operation alone does not prove that the resulting graphs fail interval colorability. The next theorem gives a family where that stronger property is guaranteed.

## 4. Eulerian examples of unbounded maximum degree

**Theorem 2.** For every triple of odd integers $t_1,t_2,t_3\geq5$, there is an Eulerian maximal outerplanar graph $G(t_1,t_2,t_3)$ with

$$
|V(G)|=3+\sum_{j=1}^3\left(t_j+\frac{t_j-1}{2}\right),
\qquad \Delta(G)=3+\max_j t_j,
$$

which is near-interval colorable but not interval colorable.

**Construction.** Start with the triangle $v_1v_2v_3$ colored with distinct colors $1,2,3$. For cyclic indices $j=1,2,3$, attach a strip of $t_j$ triangles to the original edge $v_jv_{j+1}$ with center $v_j$. Use Lemma 2. Its hypotheses hold on each of these old edges because the first coloring makes every old edge eligible and the persistence observation applies. In each strip, use the notation of Lemma 2, including its relative color system. The old triangle is now separating, since every one of its edges has a bounded face on its other side.

For each strip separately, add one triangular ear on each of the pairwise vertex-disjoint current boundary edges

$$x_1x_2,\ x_3x_4,\ \ldots,\ x_{t_j-2}x_{t_j-1}.$$

An ear on $x_ix_{i+1}$ adds a fresh vertex $z$ and edges $x_i z,z x_{i+1}$, leaving $x_ix_{i+1}$ in the graph. We now show that all these ears can be colored, even when their base edges are not eligible in the earlier sense.

In the opposite-extreme strip, at an odd index $i\leq t_j-2$ the spectra at the paired vertices are

$$\{i-2,i-1,i\},\qquad\{i-1,i,i+1\}.$$

Give the new edge incident with $x_i$ the relative color $i-3$, and that incident with $x_{i+1}$ the relative color $i-2$. These are fresh adjacent lower extremes at the old endpoints, and distinct consecutive colors at $z$.

For the same-extreme strip the pairs with $i=1$ and $i=3$ need different assignments. For $i=1$ the two endpoint spectra are both $\{0,1,2\}$; add colors $-1,-2$, respectively. One endpoint remains interval and the other has precisely one missing integer, while the ear has two consecutive colors. For $i=3$ the spectra are $\{2,3,5\}$ and $\{3,4,5\}$; add $4,6$, respectively. The first gap is filled, the second spectrum remains interval, and the ear spectrum $\{4,6\}$ has one missing integer. All later pairs, at odd indices $i\geq5$, use the same formula as the opposite-extreme strip and the same consecutive old spectra. There is no ambiguity when $t_j=5$: the pairs are exactly $i=1,3$.

The affine palette transform in Lemma 2 applies to these extra assignments as well. The paired edges have no common vertices, and different strips have disjoint new vertices, so none of these additions changes another old endpoint under consideration. All central vertices remain unchanged. We have obtained an actual near-interval coloring.

**Degrees and obstruction.** Each central vertex $v_j$ has its two original incident edges, $t_j$ spokes from the strip it centers, and one path edge from the preceding strip. Its degree is therefore $t_j+3$, even. The nonterminal strip vertices originally have degree three and acquire exactly one new incident edge each in the disjoint ear step, so now have degree four. The terminal strip vertices and every newly added ear vertex have degree two. In particular all degrees are even and the maximum is $3+\max_j t_j\geq8$.

Every step adds triangular bounded faces along an outer boundary edge and retains an outerplane embedding. The resulting graph is a triangulation of a polygon, hence maximal outerplanar. Its edge count is $2|V(G)|-3$: this follows either from Euler's formula or by counting two extra edges for each added vertex. It is odd. The graph is connected and all degrees are even, so it is Eulerian.

The obstruction to ordinary interval colorability is classical (Petrosyan [5, Theorem 2]; see also the parity arguments and examples in [2,4]). For clarity, if an interval coloring existed on a graph all of whose degrees are even, then precisely half the incident colors at each vertex would be odd. Let $o$ be the number of edges colored by odd integers. Counting incidences of odd-colored edges would give

$$2o=\frac12\sum_{v\in V(G)}d_G(v)=|E(G)|.$$

The left side is even and the right side is odd. This contradiction proves that our graphs cannot be interval colored. The explicit near-interval coloring, not this known obstruction, is the positive assertion of the construction. $\square$

Taking $t_1=t_2=t_3=t$ with arbitrary odd $t\geq5$ gives examples of every even maximum degree at least eight in this family. Besides the central separating triangle, some triangles of the strips become separating after adding the paired ears: for a base edge $x_ix_{i+1}$ both its endpoint spokes are internal when $i+1<t_j$, and after adding its ear that base edge is internal as well. In particular the construction can have unboundedly many separating triangles. These are not simply high-degree trees attached to a bounded-degree block; the entire graph is one 2-connected block. They lie outside the hypotheses of the previously known maximum-degree-six and triangle-free results. The interval-coloring results for triangulations without separating triangles, or for [4]'s special interval-colorable triangular fan family, cannot establish their near-interval colorability because these examples do not have an interval coloring at all.

## 5. A complementary marked-ear theorem

The second general class does not require the eligible-edge grammar. It provides exact interval spectra at all original vertices even after adding arbitrarily many triangles. Let $B$ be a 2-connected outerplane graph, all of whose bounded faces have even length at least six. (Equivalently, we can include bipartiteness in the hypotheses; the absence of odd bounded faces implies it here.) In each bounded face $F$ of length $2s_F$, mark some of its edges on the **outer boundary of $B$**, requiring that they form a matching within $F$ and that their number is at most $s_F-2$. Marks on different faces are not required to be disjoint as sets of endpoints. Every marked boundary edge belongs to one bounded face. Define $G$ by gluing one triangular ear to each marked edge. The base edge remains in the graph, and the fresh degree-two ear vertices are all distinct.

**Theorem 3.** The graph $G$ has a proper edge coloring interval at every vertex of $B$ and with precisely one missing integer in the spectrum at each fresh ear vertex. Moreover this assertion places no bound on the maximum degree of $B$ or on the total number of marked edges.

**Proof.** We first choose signs $\sigma_v\in\{+1,-1\}$ at the base vertices such that

- each bounded face $F$ of $B$ has $s_F$ plus signs and $s_F$ minus signs;
- the endpoints of each marked edge have the same sign.

The bounded faces of a 2-connected outerplane graph are the cells of a dissection of its outer polygon by noncrossing chords. Their adjacency tree, whose edges correspond to shared internal edges, is the weak dual tree. Root this tree at any bounded face. Start with that face and traverse the tree, coloring the signs of new vertices when processing a face. A child face shares precisely its parent edge's endpoints with the previously processed union: one can obtain the dissection by successively gluing its faces along one edge, for instance by reversing leaf deletions in the rooted dual tree. This also follows directly by cutting along the parent chord, which separates all of the child's other vertices into its yet-unprocessed subpolygon. Hence at most two signs are prescribed when a face is processed.

To find a sign assignment for one face $F$ of length $2s$, collapse every marked matching edge to a group of two vertices and treat each other vertex as a singleton group. All signs in any one group must coincide. There are at least four singleton groups because the marked matching has at most $s-2$ edges. Since the prescribed parent edge is internal and the marked edges are outer boundary edges, its two endpoints cannot form a marked pair. At most two groups thus have fixed signs; if there are two fixed signs, each group has consistent prescribed sign. When $s\geq4$, at most four vertices have been forced to either one sign, so neither sign exceeds its required total $s$. When $s=3$ there is at most one marked pair, hence at most three vertices have been forced to either sign, again sufficient. The root face has no fixed signs and satisfies these conditions automatically.

After fixing those groups, at least two singleton groups remain unassigned. The free groups have weights one or two (their sizes). Every integer from zero to the sum of their weights is a sum of some of these weights: one free singleton gives the two choices zero and one, and successive groups of weight one or two extend the interval of achievable sums without leaving gaps. Because neither forced sign already exceeds $s$, the number of still-needed plus vertices lies between zero and the total free weight. Choose free groups with that total weight and declare those plus, the rest minus. This finishes the face without contradiction and proves the existence of all required signs inductively.

Now assign to each ear vertex $z$, on an edge with endpoints $u,v$, the sign $\sigma_z=-\sigma_u=-\sigma_v$. We explain how to convert these signs to integer edge colors. Construct an auxiliary graph $A$ with one vertex for every edge of $G$. At each vertex $v$ of $G$, list incident edges in their order through the bounded side of the outerplane embedding, from one outer boundary edge to the other, excluding the exterior wedge. Join each pair of consecutive edges of this list in $A$. Each such pair corresponds to one wedge of one bounded face. Orient the cyclic traversal of all bounded faces consistently (all clockwise, say); for the pair of edges incoming to and outgoing from $v$ on a bounded face, prescribe a difference in colors, outgoing minus incoming, equal to

$$\sigma_v\quad(v\in V(B)),\qquad 2\sigma_v\quad(v\in V(G)\setminus V(B)).$$

This is a system of differences attached to oriented edges of $A$; traversing the other way reverses the sign. At a fixed vertex of $G$, all wedges in its interior list are traversed in the same direction relative to that list by the chosen face orientation. Thus these differences will make its list of incident colors monotone, with consecutive absolute difference one at a base vertex and two at an ear vertex.

For a bounded face originally in $B$ the prescribed differences sum to zero, by equality of its sign counts. For an added triangular ear they also sum to zero since the three signed increments are

$$\sigma_u,\quad \sigma_v=\sigma_u,\quad 2\sigma_z=-2\sigma_u.$$

It remains to justify that these face conditions guarantee existence of integer colors simultaneously. The auxiliary graph $A$ is connected: for every vertex of $G$ its incident edges form a path in $A$, so any walk in the connected line graph can be replaced by a walk in $A$. Write $n=|V(G)|$ and $m=|E(G)|$. Then $A$ has $m$ vertices and

$$\sum_{v\in V(G)}(d_G(v)-1)=2m-n$$

edges. Here every vertex has degree at least two, and two distinct incident edges of the simple graph $G$ cannot share two endpoints, so these wedge adjacencies are counted once. Each bounded face of $G$ defines a cycle in $A$ by going around its boundary. Each edge of $A$ belongs to exactly one of these cycles, the one for its bounded face. In particular the oriented face cycles are linearly independent over $\mathbb R$. Their count, by Euler's formula, is $m-n+1$, which is the dimension of the cycle space of $A$ (connected, with $2m-n$ edges and $m$ vertices). Thus they span its cycle space.

The vector of prescribed integer differences has zero circulation on this basis and hence on every cycle. Fix one edge of $G$ to have color zero. For every other edge use the sum of signed differences along any path from the first edge's vertex of $A$ to that edge's vertex. Path independence follows from zero circulation on closed walks and the cycle-space basis. This defines the required integer edge colors.

At every base vertex the consecutive edges in its interior list have differences of absolute value one with a constant sign; the incident colors are therefore distinct and constitute an interval. Each ear has two edges with absolute difference two, hence one missing integer. This is properness and the claimed near-interval property. Finally the colors can be translated to be positive. In fact every integer between the global extreme colors is used: along a missing-color gap of an ear, the base edge of that triangle has the intermediate color, by the three prescribed differences. All edge differences in $A$ have absolute value one or two, so the connectivity of $A$ shows that every integer between the global extremes is used. Alternatively, global palette compression always suffices for the near-interval conclusion. This completes the proof. $\square$

For an explicit unbounded example, start with a hexagon containing a vertex $v$, and successively attach more hexagons to exposed boundary edges at $v$, each time using the new boundary edge at $v$ as the next attachment site. In every hexagon mark one of its boundary edges not incident with $v$ that will not be consumed by later attachments. There is such an edge in each face, and the per-face condition is exactly one permitted mark when $s_F=3$. With $k$ hexagons this construction has degree $k+1$ at $v$ before and after adding ears, and $k$ triangles in the same 2-connected block. For unbounded $k$ these graphs do not fall under [1]'s maximum-degree restriction, the triangle-free theorem, or the previously stated block-local one-triangle bound; nor are they triangulations. The stronger feature is that the proof covers all base dissections and marked boundary matchings as specified, not just these examples. We do not assert that every graph in this class requires a nonzero local deficiency, since a different coloring might be interval.

## 6. Position relative to prior work

The new results use local formulas that preserve a previously constructed near-interval spectrum, and a signed face-balance construction. The use of the weak dual and the accumulation of a missing color at particular vertices are not new in themselves: they are important ingredients in Khachatrian [2]. The new marked-ear assertion restricts the face sizes and marking patterns to make that accumulation exactly controlled at the level of individual vertices. The fan strip result is a relative extension with boundary eligibility; it should not be confused with an interval-coloring theorem for a fan graph by itself. In particular, Petrosyan's triangular fan graphs [4] explicitly admit ordinary interval colorings, whereas Theorem 2 produces maximal outerplanar graphs not admitting any such coloring. The parity obstruction used in that theorem is the old theorem [5].

The three results address genuinely different sufficient conditions in the residual region with triangles and unbounded maximum degree. They are not claimed to be exhaustive. One reason the recursive class is restricted is that a fan strip need not leave every outer boundary edge eligible. Saying that every arbitrary further triangular face can be inserted while maintaining the invariant would not follow from these lemmas. Similarly the sign-balancing proof deliberately imposes a matching and a face-length bound on the marked edges; we have not derived such a sign assignment for every outerplane graph.

A bounded search of current academic sources and relevant GitHub-indexed files, using the original authors and terms for outerplanar near-interval coloring, local deficiency, gap number, fan attachments and triangular ears, found the original conjecture, the older constructions cited here, and subsequent results about weak local deficiency and complete bipartite graphs. It did not identify the precise strong extension or marked-matching theorems above. This is a limited priority check, not a claim of absolute precedence. The general Conjecture 6.2 remains unresolved by this note.

## 7. Exact finite checks

The attached standard-library Python program implements the normalized color formulas, graph-level recursive attachments, the Eulerian examples, and the sign-subset-sum and circulation construction for the marked-ear theorem. It checks the properness and the total count of missing integers, not just the size of individual gap runs. It also checks actual eligibility and its persistence, the vertex-degree and edge-count claims of the Eulerian examples, and that the marked-ear examples are interval at every base vertex. The finite tests illustrate and audit the formulas; the proofs above cover unbounded parameters, and do not depend on extrapolation from the tests.

Run:

    python3 verify.py

The following is the full verifier:

```python
#!/usr/bin/env python3
"""Exact finite checks for the attachment and signed-face constructions."""
from collections import defaultdict, deque
from itertools import product
from random import Random


def edge(u, v):
    return tuple(sorted((u, v)))


def spectra(colors):
    s = defaultdict(list)
    for (u, v), c in colors.items():
        s[u].append(c)
        s[v].append(c)
    return s


def holes(values):
    a = set(values)
    assert len(a) == len(values)
    return max(a) - min(a) + 1 - len(a)


def check(colors):
    s = spectra(colors)
    assert all(holes(a) <= 1 for a in s.values())
    return s


def is_extreme(s, u, v, c):
    return all(c in (min(s[x]), max(s[x])) for x in (u, v))


def face_colors(r, same):
    assert r >= 4
    if r % 2 == 0:
        if same:
            return [1, 2] * ((r - 2) // 2) + [1]
        return [1, 0, -1] + [0, -1] * ((r - 4) // 2)
    if same:
        return [1, 2] * ((r - 5) // 2) + [1, 2, 3, 1]
    return [1, 2, 0, -1] + [0, -1] * ((r - 5) // 2)


def strip_colors(t, same):
    assert t >= 2
    if not same:
        return list(range(1, t + 1)), list(range(-1, t - 1))
    a = [2, 1] + list(range(3, t + 1))
    b = ([1, 0, 2, 5] + list(range(3, t - 1)))[:t]
    assert len(a) == len(b) == t
    return a, b


def apply(colors, boundary, u, v, parameter, strip):
    """Attach one unit to boundary edge uv and return new chain and transform."""
    s0 = check(colors)
    q = edge(u, v)
    assert q in boundary and is_extreme(s0, u, v, colors[q])
    k = colors[q]
    sign = 1 if k == max(s0[u]) else -1
    same = k == (max(s0[v]) if sign == 1 else min(s0[v]))
    f = lambda x: k + sign * x
    count = parameter if strip else parameter - 2
    start = max(s0) + 1
    X = list(range(start, start + count))
    chain = [v] + X + [u]
    added_boundary = [edge(a, b) for a, b in zip(chain, chain[1:])]
    assert len(set(added_boundary)) == len(added_boundary)
    if strip:
        a, b = strip_colors(parameter, same)
        for x, c in zip(X, a):
            colors[edge(u, x)] = f(c)
        for e, c in zip(added_boundary[:-1], b):
            colors[e] = f(c)
    else:
        # face_colors describes the path from u to v, not from v to u.
        path = list(reversed(chain))
        for (a, b), c in zip(zip(path, path[1:]), face_colors(parameter, same)):
            colors[edge(a, b)] = f(c)
    boundary.remove(q)
    boundary.update(added_boundary)
    s1 = check(colors)
    assert holes(s1[u]) == holes(s0[u]) and holes(s1[v]) == holes(s0[v])
    assert all(s1[w] == s0[w] for w in s0 if w not in (u, v))
    if strip and parameter >= 3:
        z = X[-1]
        assert is_extreme(s1, u, z, colors[edge(u, z)])
    if not strip:
        assert all(is_extreme(s1, a, b, colors[edge(a, b)])
                   for a, b in zip(chain, chain[1:]))
    return X, added_boundary, f, same


def cycle(r):
    c = [1 + (i % 2) for i in range(r)]
    if r % 2:
        c[-1] = 3
    colors = {edge(i, (i + 1) % r): c[i] for i in range(r)}
    return colors, set(colors)


def local_tests():
    count = 0
    for same, sg in product((True, False), (1, -1)):
        for a, b in product(range(2, 7), repeat=2):
            for ga, gb in product((None, 1), repeat=2):
                U = [sg * (-j) for j in range(a + 1) if j != ga]
                V = [(sg if same else -sg) * (-j)
                     for j in range(b + 1) if j != gb]
                d = {(0, 1): 0}
                nxt = 2
                for u, S in ((0, U), (1, V)):
                    for c in S:
                        if c:
                            d[edge(u, nxt)] = c
                            nxt += 1
                for strip, param in [(False, r) for r in range(4, 20)] + [
                        (True, t) for t in range(2, 21)]:
                    apply(d.copy(), {(0, 1)}, 0, 1, param, strip)
                    count += 1
    return count


def random_grammar():
    rng = Random(20270102)
    count = 0
    for r in range(3, 10):
        for _ in range(12):
            C, B = cycle(r)
            eligible = set(B)
            for _ in range(25):
                u, v = rng.choice(sorted(eligible))
                if rng.randrange(2):
                    u, v = v, u
                is_strip = bool(rng.randrange(2))
                param = rng.randrange(3, 14) if is_strip else rng.randrange(4, 14)
                X, E, _, _ = apply(C, B, u, v, param, is_strip)
                eligible.remove(edge(u, v))
                eligible.update([edge(u, X[-1])] if is_strip else E)
                s = check(C)
                assert all(is_extreme(s, *e, C[e]) for e in eligible)
                assert eligible <= B and len(B) == len(s)
                count += 1
    return count


def eulerian_witness(T):
    C, B = cycle(3)
    strips = []
    for u, v, t in zip((0, 1, 2), (1, 2, 0), T):
        X, _, f, same = apply(C, B, u, v, t, True)
        strips.append((X, f, same))
    for X, f, same in strips:
        for i in range(1, len(X), 2):
            u, v = X[i-1:i+1]
            if same and i == 1:
                a, b = -1, -2
            elif same and i == 3:
                a, b = 4, 6
            else:
                a, b = i-3, i-2
            z = max(spectra(C)) + 1
            C[edge(u, z)], C[edge(v, z)] = f(a), f(b)
            B.remove(edge(u, v))
            B.update((edge(u, z), edge(v, z)))
            check(C)
    S = check(C)
    n = len(S)
    assert len(B) == n and len(C) == 2*n - 3
    assert all(len(a) % 2 == 0 for a in S.values())
    assert len(C) % 2 == 1
    assert max(map(len, S.values())) == max(T) + 3
    assert not all(holes(a) == 0 for a in S.values())
    return n


def sign_choices(face, marked, assigned):
    """Partition face vertices into matching pairs and singletons."""
    assert len(face) % 2 == 0
    s = len(face) // 2
    pairs = [tuple(e) for e in sorted(marked)]
    used = {v for e in pairs for v in e}
    assert len(used) == 2*len(pairs) and len(pairs) <= s-2
    groups = pairs + [(v,) for v in face if v not in used]
    forced_plus = 0
    free = []
    out = dict(assigned)
    for G in groups:
        vals = {assigned[v] for v in G if v in assigned}
        assert len(vals) <= 1
        if vals:
            a = vals.pop()
            out.update({v: a for v in G})
            forced_plus += len(G) * (a == 1)
        else:
            free.append(G)
    # finite subset-sum for the constructive existence proof
    target = s-forced_plus
    dp = {0: ()}
    for i, G in enumerate(free):
        dp.update({j+len(G): I+(i,) for j,I in list(dp.items())})
    assert target in dp
    chosen = set(dp[target])
    for i, G in enumerate(free):
        out.update({v: 1 if i in chosen else -1 for v in G})
    assert sum(out[v] for v in face) == 0
    assert all(out[u] == out[v] for u, v in marked)
    return out


def signed_coloring(faces, marks):
    signs = {}
    for F, M in zip(faces, marks):
        signs = sign_choices(F, M, signs)
    base = set(signs)
    all_faces = list(faces)
    new = max(base) + 1
    gap_faces = []
    for F, M in zip(faces, marks):
        for u, v in M:
            # orient ear opposite the shared base-face edge
            if F[(F.index(u)+1) % len(F)] != v:
                u, v = v, u
            assert F[(F.index(u)+1) % len(F)] == v
            signs[new] = -signs[u]
            all_faces.append([v, u, new])
            gap_faces.append(new)
            new += 1
    A = defaultdict(list)
    for F in all_faces:
        total = 0
        for i, v in enumerate(F):
            e, g = edge(F[i-1], v), edge(v, F[(i+1) % len(F)])
            d = signs[v] * (2 if v not in base else 1)
            total += d
            A[e].append((g, d))
            A[g].append((e, -d))
        assert total == 0
    root = next(iter(A))
    C = {root: 0}
    Q = deque([root])
    while Q:
        e = Q.popleft()
        for f, d in A[e]:
            if f not in C:
                C[f] = C[e]+d
                Q.append(f)
            else:
                assert C[f] == C[e]+d
    assert len(C) == len(A)
    assert set(C.values()) == set(range(min(C.values()), max(C.values())+1))
    S = check(C)
    assert all(holes(S[v]) == 0 for v in base)
    assert all(holes(S[v]) == 1 for v in gap_faces)
    return len(gap_faces), max(map(len, S.values()))


def marked_tests():
    rng = Random(8675309)
    count = ears = 0
    max_degree = 0
    for _ in range(120):
        r = 2*rng.randrange(3, 9)
        F = [list(range(r))]
        B = set(edge(i, (i+1) % r) for i in range(r))
        nxt = r
        for j in range(12):
            u, v = rng.choice(sorted(B))
            # Orient the chosen edge as it is oriented in its unique old face.
            old = next(Q for Q in F if u in Q and v in Q and (
                Q[(Q.index(u)+1) % len(Q)] == v or Q[(Q.index(v)+1) % len(Q)] == u))
            if old[(old.index(u)+1) % len(old)] != v:
                u, v = v, u
            r = 2*rng.randrange(3, 9)
            Q = [u] + list(range(nxt, nxt+r-2)) + [v]
            nxt += r-2
            B.remove(edge(u, v))
            B.update(edge(a,b) for a,b in zip(Q,Q[1:]))
            F.append(Q)
        marks = []
        for Q in F:
            possible = [edge(a,b) for a,b in zip(Q,Q[1:]+Q[:1]) if edge(a,b) in B]
            rng.shuffle(possible)
            M = set()
            used = set()
            for e in possible:
                if len(M) < len(Q)//2-2 and not (set(e) & used):
                    M.add(e)
                    used.update(e)
            marks.append(M)
        a,b = signed_coloring(F, marks)
        ears += a
        max_degree = max(max_degree, b)
        count += 1
    return count, ears, max_degree


def main():
    print("Exact finite checks; the general proofs are in the note.")
    print("Local attachment formula cases:", local_tests())
    print("Recursive grammar attachments:", random_grammar())
    profiles = list(product((5, 7, 9, 15, 31), repeat=3))
    orders = [eulerian_witness(T) for T in profiles]
    print("Eulerian non-interval witnesses:", len(profiles),
          "order range", min(orders), max(orders))
    a,b,c = marked_tests()
    print("Marked-ear examples:", a, "ears total", b, "largest degree", c)
    print("PASS")


if __name__ == "__main__":
    main()
```

## References

[1] Carl Johan Casselgren, Michał Małafiejski, Krzysztof Pastuszak and Petros A. Petrosyan, "Near-interval edge colorings of graphs", *Discrete Applied Mathematics* **372** (2025), 23–36. Definition on p. 24, Theorems 3.5–3.6 on pp. 26–27 and Conjecture 6.2 on p. 35. DOI: [10.1016/j.dam.2025.03.011](https://doi.org/10.1016/j.dam.2025.03.011). [Institutional final PDF](https://liu.diva-portal.org/smash/get/diva2%3A1953559/FULLTEXT01.pdf).

[2] Hrant H. Khachatrian, "Deficiency of outerplanar graphs", *Proceedings of the Yerevan State University, Physical and Mathematical Sciences* **51**(1) (2017), 22–28. Definitions 4–6, Theorems A3–A4, lemma on p. 24, Theorem 1 and Corollaries 1–3 on p. 27. [Primary journal PDF](https://journals.ysu.am/index.php/proceedings-phys-math/article/download/vol51_no1_2017_pp022-028/pdf/8217).

[3] Carl Johan Casselgren and Petros A. Petrosyan, "Local measures of interval edge-uncolorability", [arXiv:2609.15873v1](https://arxiv.org/abs/2609.15873v1), 14 September 2026. Sections 1–2 distinguish local and weak local deficiency and credit the weak result for outerplanar graphs to [2].

[4] Petros A. Petrosyan, "On interval edge-colorings of outerplanar graphs", *Ars Combinatoria* **132** (2017), 127–135; [arXiv:1303.1039v1](https://arxiv.org/abs/1303.1039v1), 5 March 2013. Sections 1 and 3, Theorem 5 and Corollary 6. [Journal article](https://combinatorialpress.com/ars-articles/volume-132-ars-articles/on-interval-edge-colorings-of-outerplanar-graphs/).

[5] Petros A. Petrosyan, "On Interval Non-Edge-Colorable Eulerian Multigraphs", [arXiv:1311.2210v2](https://arxiv.org/abs/1311.2210v2), 17 November 2013. Theorem 2.

[6] Petros A. Petrosyan and Vahagn D. Tsirunyan, "Near-interval edge-colorings of complete bipartite graphs", *Proceedings of the YSU A: Physical and Mathematical Sciences* **60**(1) (2026), 5–13. DOI: [10.46991/PYSUA.2026.60.1.005](https://doi.org/10.46991/PYSUA.2026.60.1.005). This concerns a different minimum-palette question, not the outerplanar conjecture.
