# Domination in quartic graphs with separated four-cycles

*Partial results for Henning's one-third conjecture (2022), in its 4-regular form stated by Henning and Yeo (2026, Conjecture 3).*

AI-assisted mathematical research note. This note contains deductive arguments using a published weighted domination theorem, and a separate finite regression program. It is not externally peer reviewed and does not assert absolute priority.

## 1. Statement and scope

All graphs here are finite, simple and undirected. A dominating set is a set of vertices such that every vertex outside it has a neighbor in it. Write $\gamma(G)$ for its minimum possible cardinality, $n=|V(G)|$, $N(v)$ for the open neighborhood, $N[v]=N(v)\cup\{v\}$, and $N[S]=\bigcup_{v\in S}N[v]$. Distances between vertex sets are minimum graph distances between their vertices; they are infinite if the sets lie in different components. A square means an **induced** four-cycle. In a triangle-free graph every four-cycle is induced.

Henning's survey [1], Problem 95 and Conjecture 97, conjectures that the supremum of $\gamma(G)/n$ over connected graphs of minimum degree at least four is $1/3$. Bujtás [3] had already raised the sufficiently-large connected 4-regular case. Henning and Yeo [2], Conjecture 3, state the 4-regular specialization for all orders. Their Theorem 4 reports Bujtás's upper bound $71n/200$ for 4-regular graphs, improving the earlier $4n/11$ result. Their Theorem 5 proves the conjectural $n/3$ bound when there is no induced four-cycle.

The following results address some graphs with induced squares.

**Theorem 1 (separated squares).** If $G$ is 4-regular and the vertex sets of any two distinct induced squares have distance at least five, then $\gamma(G)\le n/3$. Triangles are allowed.

**Theorem 2 (closer squares with limited crowding).** Let $G$ be triangle-free and 4-regular. Suppose the vertex sets of distinct squares have distance at least three, and every vertex outside the union of the squares is at distance at most two from at most two of them. Then $\gamma(G)\le n/3$.

**Theorem 3 (separated transversal).** Let $G$ be triangle-free and 4-regular. Suppose a vertex set $T$ meets every square and any two distinct vertices of $T$ have distance at least seven. Then $\gamma(G)\le n/3$. Squares themselves may intersect.

**Theorem 4 (quantitative bound without the crowding condition).** If $G$ is triangle-free and 4-regular and the vertex sets of distinct squares have distance at least three, then

$$
\gamma(G)\le \frac{1199}{3456}n<\frac{71}{200}n.
$$

This last conclusion does not assume the extra condition of Theorem 2. All of these assertions include disconnected graphs, with the stated distance convention. The empty graph is immediate. We neither prove the universal $n/3$ bound for all 4-regular graphs nor improve the universal $71n/200$ bound without additional hypotheses. The broader minimum-degree conjecture is not resolved.

The arguments make essential use of the weighted estimate of Henning and Yeo. We use its intended induced-square-free domain, not an unrestricted extension. The local selection and probabilistic estimates below specify the additional classes.

## 2. The weighted input and a neighborhood reduction

We first state exactly the special case of the published weighted result that is used. If $H$ has maximum degree at most four and contains no induced square, regard every vertex of $H$ as unmarked in [2, Section 3]. For $v$ of degree $i\in\{0,2,3,4\}$ its weight is

$$
w_H(v)=
\begin{cases}
18,&i=0,\\
8,&i=2,\\
7,&i=3,\\
6,&i=4.
\end{cases}
$$

For a vertex of degree one, let $u$ be its unique neighbor. If $u$ has degree one, the weight of $v$ is nine; otherwise its weight is $18-w_H(u)$. In this entirely unmarked case, $u$ then has degree $j\in\{2,3,4\}$, and the leaf weight is $8+j$. The special marked link-vertex weight conventions in [2] do not apply here.

The weighted conclusion of [2, Theorem 6] in its induced-square-free setting is

$$
18\gamma(H)\le w(H):=\sum_{v\in V(H)} w_H(v).
$$

**Domain clarification.** The online displayed wording of Theorem 6 (and its restatement at the start of Section 4) omits the exclusion of induced four-cycles. The unrestricted statement cannot be used: an unmarked square itself has weight 32 and domination number two. The proof explicitly uses the absence of induced four-cycles, for example in Claims 6 and 12.1, and the paper states its 4-regular consequence under precisely this exclusion. We use only the intended induced-square-free estimate. This qualification is necessary throughout the note. For disconnected $H$ the same estimate applies componentwise, including isolated vertices and isolated edges, with weights as above.

For later use define the excess at an unmarked vertex by

$$
\eta_H(v)=w_H(v)-(10-d_H(v)).
$$

The preceding weights give excess eight for degree zero, at most three and at least zero for degree one (zero for an end of an isolated edge), and zero for degrees two, three and four. Set $\operatorname{exc}(H)=\sum_v\eta_H(v)$. Thus

$$
w(H)=6|V(H)|+\sum_{v\in V(H)}(4-d_H(v))+\operatorname{exc}(H).
$$

**Neighborhood reduction.** Let $D$ be a set of vertices in a 4-regular graph $G$ with pairwise distance at least three. Write $k=|D|$, $S=N[D]$, $H=G-S$. Assume $H$ contains no induced square. Then

$$
18\gamma(G)\le 6n+\operatorname{exc}(H).
$$

Indeed the closed neighborhoods of the $k$ chosen vertices are pairwise disjoint, so $|S|=5k$. At least $4k$ edges lie inside $S$ (the four incident to each chosen vertex). By 4-regularity, the number $b$ of edges joining $S$ to its complement satisfies

$$
b=4|S|-2|E(G[S])|\le 12k.
$$

Each remaining vertex has lost exactly $4-d_H(v)$ edges, giving total deficit $b$. We obtain $w(H)\le 6(n-5k)+12k+\operatorname{exc}(H)$. The centers $D$ dominate $S$, and a dominating set of $H$ dominates all remaining vertices, so $\gamma(G)\le k+\gamma(H)$. The weighted estimate gives the result. If $H$ is empty the same formula holds with weight and excess zero.

In particular, if every remaining vertex has degree at least two, or none remains, the reduction proves $\gamma(G)\le n/3$.

## 3. The exact bounds

### 3.1. Separated induced squares, with triangles allowed

We prove Theorem 1. The separation hypothesis implies that distinct squares are disjoint and, in particular, no second induced square can meet a specified square $C$.

Write $C=(d,a,o,c,d)$ in cyclic order. Call a vertex $d$ of $C$ suitable if every vertex outside $N[d]$ has at most two neighbors in $N[d]$. We show that either every vertex of $C$ is suitable or a vertex $b$ outside $C$ is adjacent to all four vertices of $C$ and is itself suitable.

Suppose some vertex $d$ is not suitable. There is $x\notin N[d]$ with at least three neighbors in $N[d]$. These are all common neighbors of $x,d$, since $x$ is not adjacent to $d$. The two neighbors of $d$ on $C$ are $a,c$, and it has exactly two further neighbors $p,q$ off $C$. At least one of $a,c$ is among the common neighbors.

If exactly one, say $a$, is common, then $a,p,q$ are all common. Any nonadjacent pair among these three gives, together with the nonadjacent $d,x$, an induced square different from $C$ and meeting $d\in C$. Therefore $a,p,q$ are pairwise adjacent. The four neighbors of $a$ are now $d,o,p,q$. Since $x$ is adjacent to $a$, different from $d$ and from $p,q$ (which are in $N[d]$), it must be $o$. But $o$ is adjacent to $c$, making $c$ common as well, a contradiction.

Otherwise both $a,c$ are common. They are nonadjacent, so $d,a,x,c$ is an induced square. It must be $C$, giving $x=o$. An additional common neighbor $b$ then lies off $C$. If $b$ were nonadjacent to either $a$ or $c$, that pair of common neighbors would give another induced square through $d,o$. Hence $b$ is adjacent to all of $d,a,o,c$. By 4-regularity, $N(b)=V(C)$.

This $b$ is suitable. If $y$ outside $N[b]$ had at least three neighbors in $N[b]$, at least three vertices of $C$ would be adjacent to $y$. Among them are two opposite vertices of $C$, which are nonadjacent. Together with the nonadjacent $b,y$ they give another induced square meeting $C$, impossible.

For each square, choose one of its vertices when they are all suitable; otherwise choose a suitable hub $b$ as just proved. In either case the chosen center has its closed neighborhood meeting the square. A hub has no neighbors off its own square, so any path from it to another square or another chosen center outside its square and hub must first enter its own square. Distances between centers selected for different squares are therefore at least five, just as they are for centers chosen on the squares themselves. In particular the centers are distinct, and their closed neighborhoods are disjoint.

Let $D$ consist of all these centers and $H=G-N[D]$. No induced square remains, since every original one meets the removed set. A surviving vertex $y$ cannot be adjacent to a vertex in the closed neighborhood of two different centers: that would put the centers at distance at most four. Therefore it loses at most two neighbors, by suitability of its unique relevant center. It has degree at least two in $H$. The neighborhood reduction proves Theorem 1, including the case of no squares, where $D$ is empty.

### 3.2. Triangle-free squares at distance at least three

Assume the hypotheses on $G$ common to Theorems 2 and 4. For each of the $k$ squares select a center on it, in any fashion for now. These centers are at pairwise distance at least three. The removed set $S=N[D]$ meets every square, so $H=G-S$ has no induced square.

There are several useful local consequences of the hypotheses.

* A surviving vertex of a square is its vertex opposite the chosen center. It loses precisely its two neighbors on that square. Indeed a center on a different square cannot be within distance two of it. It cannot share a third neighbor with its own center, since in a triangle-free graph any two distinct common neighbors of nonadjacent vertices produce an induced square. Using the third neighbor would produce a distinct square meeting the original one.
* A vertex outside the union of the squares has at most one neighbor in that union. Two neighbors on different squares would put their distance at most two; two on the same square would either give a triangle (if consecutive) or a distinct square meeting that square (if opposite).
* If a surviving vertex $u$ outside the squares loses two neighbors to the closed neighborhood of the same center $v$, neither neighbor can be $v$ itself (since $u$ survives). The two neighbors are common neighbors of $u,v$. Triangle-freeness shows that they give a square containing $u,v$ and therefore intersecting the original square of $v$. Because $u$ is outside that square, this is a distinct square, impossible.

Now under the extra crowding hypothesis of Theorem 2, any surviving outside vertex is at distance at most two from at most two squares. Every lost neighbor comes from the closed neighborhood of a center on one of these squares, and there is at most one such loss per center by the third observation. Thus its residual degree is at least two. The first observation handles the surviving square vertices. Apply the neighborhood reduction with $\operatorname{exc}(H)=0$ to prove Theorem 2.

### 3.3. A separated transversal instead of separated squares

For Theorem 3 take the set $T$ meeting every square and choose any neighbor $v_t$ of each $t\in T$. Put $D=\{v_t:t\in T\}$. The centers are distinct and have pairwise distance at least five by the triangle inequality. Their closed neighborhoods contain $T$, so $H=G-N[D]$ has no induced square.

As before a surviving vertex $x$ can lose neighbors from at most one chosen closed neighborhood. Suppose it loses at least three to $N[v_t]$. It is not adjacent to $v_t$, so choose three distinct common neighbors $p,q,r$ of $x,v_t$. They are pairwise nonadjacent by triangle-freeness. The three pairs among $p,q,r$ yield three induced squares through $v_t,x$. Every vertex of these three squares is within distance at most three of $t$: the center $v_t$ is at distance one, its common neighbors at most two, and $x$ at most three. No vertex of $T$ other than $t$ can occur in any of them. As $T$ meets every square, all three squares must contain $t$. Their common vertex set is exactly $\{v_t,x\}$, however, and $t$ is neither vertex: $t\ne v_t$ by simplicity, and $t\in N[D]$ while $x$ survives. This contradiction bounds the loss at two. Hence $\operatorname{exc}(H)=0$ and the neighborhood reduction proves Theorem 3. If $T$ is empty the graph is already square-free and the argument uses the empty center set.

## 4. The probabilistic quantitative improvement

Return to the hypotheses common to Theorems 2 and 4, without any crowding bound. Independently for each of the $k$ squares choose its center uniformly from its four vertices. The reduction of Section 2 applies to every outcome. We estimate its excess term.

For a vertex $u$ outside the union of the squares, let $L(u)$ denote its number of neighbors in $S$. We will bound the events that $u$ survives (lies outside $S$) and $L(u)$ is at least three, or is four. Excess on a surviving degree-one vertex is at most three, and on a surviving degree-zero vertex is eight. Other surviving vertices have zero excess. Consequently its expected contribution is at most

$$
3\Pr(u\notin S,\ L(u)\ge3)+
5\Pr(u\notin S,\ L(u)=4).
$$

An important point is that these are **unconditional joint probabilities with survival**, not probabilities conditional on survival.

There are two cases.

**Case I.** The vertex $u$ has no neighbor on a square. Each of its four neighbors $w$ is also outside the squares. By the second observation in Section 3.2, $w$ has at most one neighbor on a square. Therefore $w\in S$ has probability at most $1/4$: it requires that that particular square vertex be chosen (or is impossible when there is no such vertex).

For any specified set of three or four neighbors, we bound the event that they are all lost while $u$ survives. Each lost neighbor must be attributable to a chosen center. The third observation in Section 3.2 shows that two losses in a surviving outside vertex cannot be attributable to the same center. If two required choices belong to the same square but specify different centers, they are mutually exclusive. Thus a nonzero joint loss event for the specified neighbors requires choices on distinct squares, and these choices are independent. Its probability is at most $(1/4)^j$ for $j$ specified losses. Taking the union over the four triples and using the single quartet event gives

$$
\Pr(u\notin S,L(u)\ge3)\le\frac1{16},\qquad
\Pr(u\notin S,L(u)=4)\le\frac1{256}.
$$

The expected excess contribution is at most $3/16+5/256=53/256$.

**Case II.** The vertex $u$ has one neighbor $a$ on a square. By the same observation this is its only square neighbor. If $u$ survives and $a$ is removed, the chosen center on the square of $a$ must be one of the two neighbors of $a$ on that square: choosing $a$ itself removes $u$, and choosing its opposite retains $a$. No other square can supply a center adjacent to $a$. Thus the event has probability at most $1/2$. Each of the other three neighbors is outside the squares, and as in Case I its removal requires a particular center choice of probability at most $1/4$.

For a nonzero simultaneous loss event with $u$ surviving, the required choices must again involve distinct squares. In particular if a nonsquare neighbor requires a center on the square of $a$, either the required choices cannot coincide or their coincidence would give two losses from the same center, already ruled out. Consequently a triple containing $a$ has joint probability at most $(1/2)(1/4)^2$, and the triple not containing $a$ has probability at most $(1/4)^3$. There are three triples of the first kind. The quartet has probability at most $(1/2)(1/4)^3$. We obtain

$$
\Pr(u\notin S,L(u)\ge3)\le\frac7{64},\qquad
\Pr(u\notin S,L(u)=4)\le\frac1{128}.
$$

The expected excess contribution is at most $21/64+5/128=47/128$.

There are exactly $8k$ Case II vertices: each square has four vertices and each of them has two neighbors off the square, and the second observation in Section 3.2 makes all of these outside neighbors distinct, even across squares. There are $4k$ square vertices and therefore $n-12k$ Case I vertices. This also proves $n\ge12k$. Surviving square vertices have degree two in $H$ by the first observation, so contribute no excess. Linearity of expectation, which does not require independence between different vertices' excesses, gives

$$
\begin{aligned}
\mathbb E[\operatorname{exc}(H)]
&\le \frac{53}{256}(n-12k)+\frac{47}{128}\,8k\\
&=\frac{53n+116k}{256}\\
&\le\frac{47}{192}n.
\end{aligned}
$$

At least one choice of centers has excess no greater than this expectation. For that choice the neighborhood reduction yields

$$
\gamma(G)\le
\left(\frac13+\frac{47}{3456}\right)n
=\frac{1199}{3456}n.
$$

The strict comparison of constants follows from $1199\cdot200=239800<245376=71\cdot3456$. This proves Theorem 4.

## 5. Unbounded examples outside the square-free class

The examples below show that the hypotheses are not limited to bounded orders or to graphs without induced squares. They can be chosen connected of odd order, so there cannot be a cubic spanning subgraph (the degree sum of a cubic graph would be odd), nor can the graph be bipartite and 4-regular. We first give a self-contained way to obtain odd-order connected 4-regular graphs of large girth and arbitrarily large order, used only for the examples.

Fix an integer $L\ge10$ and a prime $p>L$. Let $R$ be the associative noncommutative polynomial algebra over $\mathbb F_p$ on two letters $X,Y$, modulo the ideal generated by all words of length greater than $L$. Let $I$ be the ideal spanned by the nonempty words of lengths at most $L$. A product of $L+1$ elements of $I$ is zero. The set $1+I$ is a finite group under multiplication: the inverse of $1+u$ is the finite geometric series $1-u+u^2-\cdots+(-u)^L$. Its order is a power of the odd prime $p$.

In this group take $a=1+X$, $b=1+Y$, and let $\Gamma$ be the subgroup generated by $a,b$. No nonempty reduced word in $a^{\pm1},b^{\pm1}$ of length at most $L$ is the identity. To see this, compress such a word into its $r$ successive maximal runs of the same generator, with nonzero signed exponents $e_1,\ldots,e_r$. Reducedness ensures that within each run all signs agree. A run in $a$ uses only powers of $X$ in $(1+X)^{e_i}$, and similarly a run in $b$ only powers of $Y$. The coefficient of the degree-one letter of that run is $e_i$ in $\mathbb F_p$, including negative exponents by the finite inverse expansion.

Consider the degree-$r$ monomial formed by taking one letter from each run, in order; it consists of $r$ alternating letters $X,Y$. To obtain this particular monomial no run may contribute its constant term, since omitting a run gives fewer than $r$ alternating runs of letters. The total degree is $r$, so every run must contribute degree one. The coefficient is therefore uniquely the nonzero product $\prod_{i=1}^r e_i$ in $\mathbb F_p$ (each $0<|e_i|\le L<p$). It is a retained monomial, since $r\le L$. This proves the claim.

The undirected Cayley graph on $\Gamma$ with edges for multiplication by $a,a^{-1},b,b^{-1}$ is simple, connected, 4-regular, and has girth greater than $L$: the nonempty reduced words of lengths one and two exclude identity generators and duplicate neighbors, and a simple cycle of length at most $L$ would give a reduced word equal to the identity. Its order is odd, since it divides $|1+I|$. Also $a$ has order $p$: $(1+X)^p=1+X^p=1$ in the quotient, and a positive exponent smaller than $p$ gives a nonzero linear coefficient. Thus the order of the graph is at least $p$, and letting $p$ grow supplies arbitrarily large bases with the fixed girth requirement.

Let $B$ be such a base, with sufficiently large order $N$, and fix any positive integer $h$. Choose $4h$ edges of $B$ whose endpoint sets have pairwise distance at least ten. This is possible for arbitrarily large $N$: for each chosen edge in a maximum-degree-four graph, only a bounded number of other edges have an endpoint within distance nine of one of its two endpoints. The bound depends only on the degree and nine, not on $N$. Greedy selection thus succeeds for any prescribed finite number once $N$ is large enough.

For the first example subdivide each selected edge once, with distinct subdivision vertices. Partition these $4h$ new vertices into groups of four and join the four vertices of each group in a square. The old vertices retain degree four, and each new vertex has two old endpoints as neighbors and two square neighbors. The graph is simple and connected, of order $N+4h$ (odd).

The only four-cycles are the $h$ added squares, and there are no triangles. The subdivided old graph contains no short cycle, since subdivision cannot shorten a cycle. A simple cycle that uses old vertices and new square edges has a segment between new vertices with all internal vertices old. If the segment starts and ends at distinct subdivision vertices, their underlying selected edge endpoint sets were at distance at least ten, so the segment has length at least twelve. If a cycle visits just one new vertex and otherwise old vertices, the remaining path between the endpoints of its original selected edge avoids that edge; it has length at least the base girth minus one, so again no short cycle occurs. A cycle using only new vertices is one of the added squares. The same segment argument for a path between distinct groups shows that their square vertex sets are at distance at least ten (in fact at least twelve). Every added square is induced. Hence the graph satisfies Theorems 1–4, with a nonzero and arbitrarily prescribed number of squares. It is not a nontrivial Cartesian product of connected graphs: every vertex of such a product lies in a four-cycle, whereas no old vertex in this construction does.

For the second example choose an even positive number $h$ of groups of four of the mutually distant base edges. In each group, delete its first edge $uv$ and attach $u$ and $v$ respectively to two distinct new vertices $s,t$. Subdivide the other three edges once, with vertices $z_1,z_2,z_3$. Put all six edges of $K_{2,3}$ between $\{s,t\}$ and $\{z_1,z_2,z_3\}$ inside the gadget. Each of $s,t$ has three gadget neighbors and one old neighbor; each $z_i$ has two gadget neighbors and two old neighbors. The old degrees remain four. Connectivity follows because the deleted first edge is replaced by a path through the gadget, and all other modified edges are subdivided. The resulting simple connected graph has order $N+5h$, still odd. A cycle using any old segment between different selected endpoint sets is too long to be a triangle or square. If an old segment joins the two endpoints of the same original selected edge, it is an alternative path avoiding that edge and is likewise too long (this covers the two attachments of the deleted first edge and the two endpoints of a subdivision). Thus there are exactly the three induced squares inside each $K_{2,3}$, with no other triangles or squares. Distinct gadgets are separated by at least ten by the old-segment argument. The set consisting of $s$ in each gadget meets every square, and those vertices have pairwise distance at least seven. Theorem 3 applies even though the squares within a gadget intersect. Again the graph is not a nontrivial Cartesian product of connected graphs, since old vertices lie in no four-cycle. This is a witness for Theorem 3 only, not a claim of any general complete-bipartite-block theorem.

These constructions and theorems use arbitrary sizes, not just a small graph census. They do not assert exact domination numbers for the example families, or that no other more general results might ever apply to particular examples.

## 6. Reproducibility and position relative to prior work

The ordinary weighted estimate is entirely credited to Henning and Yeo [2]. The proof above does not attempt to reprove their marked-graph theorem. Its novelty claim is limited to the sufficient conditions and quantitative bound stated in Section 1, obtained by selecting neighborhoods and controlling the residual degree deficit or excess. The no-square case of every result is already [2, Theorem 5].

The earlier $4/11$ bound was proved for 4-regular graphs by Liu and Sun [4] and for minimum degree at least four by Sohn and Yuan (2009), as cited in [2,3,5]. Bujtás's 2022 conference abstract [5] reports the bound $(71n+5)/200$ for connected graphs of minimum degree at least four and the exact $71n/200$ bound there for sufficiently large order; we use the specific 4-regular bound reported by [2, Theorem 4], without equating those statements. Minimum degree at least five is already covered by [3]. Old finite-order domination data, including Clark and Dunning [6], are not new results of this note.

The recent cubic domination result of Cheng, Shen and Zhang [7] addresses girth at least six, and the publicly reported cubic results in [8] address 3-connected cubic graphs and cubic bipartite graphs. These are different domains; in particular we make no novelty claim for immediate deductions from a previously established dominating set of a spanning cubic subgraph, or for already-known product families. The examples in Section 5 exhibit connected odd orders to avoid the cubic spanning-subgraph condition. The public report [8] is credited at the level of its stated abstract, not assumed here as a proved premise.

A bounded title/abstract scholarly and public-claim search and a targeted GitHub query returned no same-scope result for the four assertions of Section 1. This is not an exhaustive priority determination. The arguments and finite checks have been developed for independent internal review; neither a repository upload nor an internal audit is an external referee report.

The accompanying standard-library Python program checks small unmarked residual weights, local square/hub configurations, exact arithmetic and probabilities, and finite illustrative graphs. It does not replace any general argument. Run

~~~
python3 -B verify.py
~~~

to reproduce its deterministic output in verification.txt. No network or optional libraries are needed.

## References

[1] M. A. Henning, *Bounds on domination parameters in graphs: A brief survey*, Discussiones Mathematicae Graph Theory **42** (2022), 665–708, [doi:10.7151/dmgt.2454](https://doi.org/10.7151/dmgt.2454), [author's survey PDF](https://bibliotekanauki.pl/articles/32313552.pdf), Section 11.1, Problem 95 and Conjecture 97, printed pp. 693–694.

[2] M. A. Henning and A. Yeo, *Domination in 4-regular graphs with no induced 4-cycles*, Journal of Graph Theory **112** (2026), 62–95, [doi:10.1002/jgt.70013](https://doi.org/10.1002/jgt.70013), [published full text](https://onlinelibrary.wiley.com/doi/10.1002/jgt.70013), Conjecture 3, Theorems 4–6, weight definitions in Section 3 and the proof in Section 4. Theorem 6 is used only in the intended induced-square-free domain, as explained in Section 2 of this note.

[3] C. Bujtás, *Domination number of graphs with minimum degree five*, Discussiones Mathematicae Graph Theory **41** (2021), 763–777, [arXiv:1912.13499v2](https://arxiv.org/abs/1912.13499v2), earlier connected 4-regular question in Section 4 and minimum-degree-five result.

[4] H. Liu and L. Sun, *On domination number of 4-regular graphs*, Czechoslovak Mathematical Journal **54** (2004), 889–898, [institutional full text](https://dml.cz/bitstream/handle/10338.dmlcz/127938/CzechMathJ_54-2004-4_6.pdf), abstract and theorem on the $4n/11$ bound.

[5] C. Bujtás, *Upper bound on the domination number of graphs with minimum degree four*, ninth Cracow Conference on Graph Theory, 2022, [author's conference abstract](https://www.9ccgt.agh.edu.pl/rytro2022/abstracts/2022/Bujtas.pdf).

[6] W. E. Clark and L. A. Dunning, *Tight upper bounds for the domination numbers of graphs with given order and minimum degree*, Electronic Journal of Combinatorics **4** (1997), R26, [doi:10.37236/1311](https://doi.org/10.37236/1311), Table 1.

[7] K. Cheng, C. Shen and L. Zhang, *A one-third bound for domination in cubic graphs of girth at least six*, [arXiv:2611.30512v1](https://arxiv.org/abs/2611.30512v1), 23 November 2026, abstract.

[8] *Two Conjectures on Domination in Cubic Graphs*, public preprint [Hexagon:2612.13306v1, abstract](https://hexagonmath.org/pdf/2612.13306v1#page=1), December 2026. We record only the reported scope of its cubic-graph claims.
