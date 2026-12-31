---
title: "Three structural cases of the adjacent vertex-distinguishing edge-colouring conjecture at maximum degree four"
---

## Abstract

The 2002 conjecture of Zhang, Liu and Wang asks for a proper edge-colouring with at most the maximum degree plus two colours that distinguishes adjacent vertices by their sets of incident edge colours. We establish the six-colour conclusion in three structural cases at maximum degree four: a grouped Hall condition on the neighbourhoods of the degree-four vertices, a proper three-vertex-colouring whose bichromatic subgraphs have maximum degree at most two (and minimum graph degree at least three), and a proper three-vertex-colourable four-regular graph with a Hamilton cycle whose complementary two-factor has at most one odd cycle shorter than seventeen. The second case includes the line graphs of three-edge-colourable simple cubic graphs; the third includes all three-colourable four-regular graphs admitting a decomposition into two Hamilton cycles. A separate two-plus-two cut-vertex gluing lemma is also given. We use the existing subcubic AVD theorem, a Klein-group construction adapted from the cubic Hamiltonian case, and the independent-transversal theorem. The arguments cover infinite nonbipartite, nonsparse families; they do not establish the conjecture for every graph of maximum degree four.

## 1. Notation and the question

All graphs in the main statements are finite, simple and undirected. For a proper edge-colouring $c:E(G)\to [k]$, where $[k]=\{1,\dots,k\}$, write

$$S_c(v)=\{c(e):v\in e\in E(G)\}.$$

Properness means that the incident edge colours at each vertex are all distinct. The colouring is *adjacent vertex-distinguishing* (AVD) if $S_c(u)\ne S_c(v)$ for every edge $uv$. Different-degree neighbours are distinguished automatically by cardinality. An isolated edge, that is a component isomorphic to $K_2$, makes AVD impossible. Isolated vertices cause no problem. We write $\chi'_a(G)$ for the minimum number of colours in such a colouring when one exists.

Zhang, Liu and Wang [1] formulated the conjecture that $\chi'_a(G)\le\Delta(G)+2$ when every component has at least six vertices. Balister, Győri, Lehel and Schelp [2, Conjecture 1] give the standard connected formulation for graphs of order at least three other than $C_5$ (the latter needs five colours). Joret and Lochet [3, Conjecture 1] give the formulation with maximum degree at least three and no isolated edge. Our conclusions at maximum degree four apply without an isolated-edge component; in particular they concern the original conjecture at maximum degree exactly four, rather than claiming the sharper degree-two bound for $C_5$.

The following already established results are used or delimit the present claims.

- Balister et al. [2, Theorems 1.1 and 1.2] prove the five-colour bound for maximum degree three without isolated edges, and the maximum-degree-plus-two bound for bipartite graphs without isolated edges.
- Greenhill and Ruciński [4, Theorem 1] show that, for fixed $d\ge4$, almost all $d$-regular graphs admit an AVD-colouring with at most $\lceil 3d/2\rceil$ colours. This includes almost all four-regular graphs. Their Lemma 2 concerns two random Hamilton cycles; Lemma 3(ii) gives the deterministic bound eight at degree four for a union of two Hamilton cycles. The deterministic six-colour result for such a union on a multiple of three vertices follows immediately from the three-periodic colouring of each cycle, as noted in their proof.
- Earlier results also cover two-degenerate graphs and various sparse or planar classes; see [3, Introduction] and [5]. For sufficiently large maximum degree, [3, Theorem 2] obtains an additive nineteen bound for arbitrary graphs without isolated edges.
- Total AVD colourings, which use both vertex colours and edge colours in a signature, are not the edge-only parameter here. In particular the known results for maximum degree four in [7] are about total colourings.

The remainder gives structural cases of the edge-only conjecture. The proof is not based on experiments with random graphs, and does not assert that every four-regular graph has one of these structures.

## 2. Matching the degree-four vertices to lower-degree vertices

Let $G$ have maximum degree at most four and no isolated edge. Set

$$D=\{v:d_G(v)=4\},\qquad L=V(G)\setminus D.$$

Partition $L$ into groups as follows. For every edge $xy$ with $d_G(x)=d_G(y)=2$ such that the other neighbour of each of $x,y$ is in $D$, put $x$ and $y$ in one group of size two. All vertices not so grouped form singleton groups. The two-vertex groups are vertex-disjoint: a vertex in one such group has exactly one neighbour in $L$. In forming a two-vertex group the other neighbours of $x$ and $y$ in $D$ are allowed to be the same vertex.

Let $\mathcal{P}$ be this partition. Define the bipartite group graph with left class $D$ and right class $\mathcal{P}$ by joining $u\in D$ to $P\in\mathcal{P}$ when $u$ has a neighbour in $P$ in $G$. For $X\subseteq D$ denote its neighbourhood among groups by $N_{\mathcal{P}}(X)$.

**Theorem 1.** Suppose that

$$|N_{\mathcal{P}}(X)|\ge |X|\qquad\text{for every }X\subseteq D.\tag{1}$$

Then $\chi'_a(G)\le6$.

*Proof.* By Hall's theorem, choose a matching from $D$ into its groups which covers $D$. From each matched pair $(u,P)$ choose one edge $ux$ of $G$ with $x\in P$. The resulting set $M$ of edges of $G$ is a matching: distinct left endpoints are in $D$, distinct right endpoints lie in distinct groups, and $D$ and $L$ are disjoint. It meets each degree-four vertex exactly once and covers at most one vertex from each two-vertex group. Each edge in $M$ has one degree-four endpoint and one endpoint of smaller degree.

Put $H=G-M$. Its maximum degree is at most three. The subcubic AVD theorem [2, Theorem 1.1] and the elementary degree-at-most-two cases give an AVD proper colouring with colours from $[5]$ on every component of $H$ that is not an isolated edge. For the latter exceptional components choose an arbitrary colour from $[5]$ on their single edge. This yields a proper edge-colouring of $H$ with five available colours under which adjacent vertices of $H$ are distinguished except possibly at isolated edges of $H$. (The five-colour theorem for maximum degree three applies in particular to disjoint unions after excluding isolated edges; a component of lower maximum degree can be coloured directly.)

Keep this colouring on $H$ and colour each edge of $M$ with colour $6$. This is proper, because $M$ is a matching and the sixth colour never appears on $H$.

For a retained edge $uv$ of $H$ that is not isolated in $H$, if both endpoints or neither endpoint are covered by $M$, we add the same singleton colour or add nothing to their two different old sets. The new sets are still different. If exactly one is covered, colour $6$ distinguishes them.

If a retained edge $uv$ is isolated in $H$, both its endpoints have degree one in $H$. If their degrees in $G$ differ, their new signatures differ. Otherwise either both are uncovered and both had degree one in $G$, contrary to the absence of isolated edges of $G$, or both are covered and both had degree two in $G$. In the second case each has its deleted edge to a degree-four vertex, and $u,v$ form one of the prescribed groups. This contradicts the choice of $M$ which covers at most one vertex per group.

Finally the endpoints of every deleted edge of $M$ have different degrees in $G$. This covers all edges and proves the theorem. $\square$

**Corollary 1.** In particular, if the subgraph $G[D]$ induced by the degree-four vertices has maximum degree at most one, then $\chi'_a(G)\le6$.

*Proof.* Each vertex of $D$ then has at least three neighbours in $L$. Every group receives at most three edges from $D$: for a singleton this is because its degree is at most three, and a two-vertex group receives exactly two such edges, counted with their endpoints. Count the edges of $G$ from any $X\subseteq D$ to $L$. There are at least $3|X|$ of them and at most $3|N_{\mathcal{P}}(X)|$. Thus (1) holds. $\square$

More generally this same counting proof applies whenever some positive integer $b$ is a lower bound on each vertex's number of neighbours from $D$ into $L$, and is an upper bound on the total number of $D$-to-group edges entering each group; the exact condition is (1).

The group version is strictly more general than requiring $G[D]$ to be a matching or an independent set. For example, take a connected cubic graph and attach one new leaf to each vertex. All old vertices have degree four and each has a private singleton group, so (1) holds even though $G[D]$ is cubic. Taking nonbipartite cubic graphs provides an infinite nonbipartite family with a cubic induced subgraph, not a two-degenerate graph. This theorem does not cover a nonempty four-regular graph itself, because such a graph has no lower-degree vertices available for the matching.

## 3. Balanced three-vertex-colourings

**Theorem 2.** Let $G$ have a proper vertex-colouring $f:V(G)\to\{1,2,3\}$ and suppose that every vertex has degree at least three and has at most two neighbours of either other vertex colour. Then $\chi'_a(G)\le6$.

*Proof.* For each unordered pair of distinct vertex colours $i,j$, let $G_{ij}$ be the bipartite subgraph comprising the edges with one endpoint of colour $i$ and one of colour $j$. Its maximum degree is at most two by hypothesis. Each component is an isolated vertex, a path, or an even cycle. Consequently it has a proper edge-colouring with a palette of two colours $P_{ij}$, by alternating colours along paths and even cycles. Use three pairwise disjoint two-colour palettes, one for each distinct unordered pair $\{i,j\}$. The union of these colourings is proper: two adjacent edges in the same bichromatic graph have different colours by construction, while edges in different graphs use disjoint palettes.

For an edge $uv$ with $f(u)=i$ and $f(v)=j$, let $k$ be the third vertex colour. As $v$ has at least three neighbours but at most two of colour $i$, it has a neighbour of colour $k$. Hence $S_c(v)$ meets $P_{jk}$. No edge at $u$ can be in $G_{jk}$, so $S_c(u)$ is disjoint from $P_{jk}$. Thus $uv$ is distinguished. The argument applies to all edges. $\square$

Since each vertex has only two other available vertex colours, the degree hypothesis implies $3\le d_G(v)\le4$. In a four-regular graph it means that each vertex has exactly two neighbours in each other vertex-colour class. No connectedness or Hamiltonicity is needed.

**Corollary 2.** If $H$ is a simple cubic graph with a proper three-edge-colouring, its simple line graph $G=L(H)$ is four-regular and has $\chi'_a(G)\le6$.

*Proof.* Vertices of $G$ are edges of $H$, and in a simple graph two distinct edges with a common endpoint are adjacent in the line graph. Use the given edge-colour of $H$ as the vertex-colour of $G$. For an edge $uv$ of $H$ of colour $i$, exactly one edge of either other colour is incident to $u$, and exactly one edge of that colour to $v$. These are distinct edges because $H$ is simple. Consequently the corresponding vertex of $G$ has degree four, with exactly two neighbours of each other colour. Apply Theorem 2. $\square$

The line graphs in this corollary contain triangles at cubic vertices of $H$, and are themselves four-regular. Examples of arbitrarily large order follow from simple cubic three-edge-colourable graphs, such as even prism graphs. Thus this implication does not merely invoke the older bipartite or two-degenerate cases for $G$.

## 4. Hamilton cycles and complementary two-factors

A two-factor is a spanning disjoint union of cycles. The decomposition in this section is an edge decomposition: the Hamilton cycle and the complementary two-factor are edge-disjoint, but use the same vertex set.

**Theorem 3.** Let $G$ be a four-regular graph admitting a proper three-vertex-colouring. Suppose there is a Hamilton cycle $C$ such that the complementary two-factor $F=G-E(C)$ has at most one odd cycle of length less than seventeen. Then $\chi'_a(G)\le6$.

In particular, every three-colourable four-regular graph whose edge set is a disjoint union of two Hamilton cycles satisfies the six-colour conjecture, with no parity condition on the number of vertices.

*Proof.* We use the Klein group $K=\mathbb{F}_2^2$, with nonzero elements denoted $a,b,c$; its four elements are our first four edge colours. The two extra colours are distinct symbols $5,6$ outside this group. The cumulative-sum idea and the single-edge correction adapt the cubic Hamiltonian construction of Balister et al. [2, Lemma 2.1]. The new feature is that several corrections or cycle-closing edges across a spanning two-factor are coordinated with one another.

Take a proper vertex-colouring $f:V(G)\to K\setminus\{0\}$. We may assume that all three values are used: if only two are used, a vertex of a colour class of size at least two can be changed to the unused colour, retaining properness and both previous colours. Such a class exists because a four-regular simple graph has at least five vertices. Put

$$s=\sum_{v\in V(G)} f(v)\quad\text{in }K.$$

### 4.1. Preparing marked edges

We will mark exactly one edge of each odd cycle of $F$, and possibly one edge of an even cycle of $F$. These marked edges are from distinct cycles. Their endpoints on different marked edges must not be adjacent along $C$. A *pin* is a marked edge which we choose before the other marked edges.

If there is an odd cycle of $F$ of length less than seventeen, it is unique by hypothesis. We pin an edge of it. If $s=0$ choose this edge arbitrarily. If $s\ne0$, note that the initial proper vertex-colouring on an odd cycle must use all three nonzero group elements. Thus there is a vertex $u$ on that short odd cycle with $f(u)=s$. Choose one of its neighbours $v$ along this cycle and pin the edge $uv$.

If there is no such short cycle, and $s\ne0$, choose a vertex $u$ of $G$ with $f(u)=s$, choose one of its neighbours $v$ in $F$, and pin $uv$. Its cycle in $F$ may be even or odd. If there is no short odd cycle and $s=0$, no pin is needed.

When $s\ne0$, use the endpoints $u,v$ of this pin as just specified; properness of $f$ ensures $f(v)\notin\{0,s\}$. Define modified vertex labels $f'$ by

$$f'(v)=f(v)+s,\qquad f'(w)=f(w)\quad(w\ne v).\tag{2}$$

All labels remain nonzero, $f'(u)=s\ne f'(v)$, and their total sum is zero because every group element is its own additive inverse. For $s=0$ simply put $f'=f$. In the corrected case the labels $f'$ need not be a proper vertex-colouring of the entire graph. The only altered label is at an endpoint of the pin, and $f'$ still takes different values at the two endpoints of that edge. This will be sufficient.

We now prove that the other marks can be chosen with the required nonadjacency along $C$. There is a candidate class for each odd cycle of $F$ other than the pinned cycle if that cycle is odd. A candidate is any edge in that cycle; the class has size at least seventeen. If there is a pin, remove candidates having at least one endpoint adjacent along $C$ to one of the two endpoints of the pin. The total number of removed candidates, summed over all the classes, is at most eight. Indeed these two endpoints have at most four neighbours along $C$ in all, and at each of those neighbours at most two edges of $F$ are incident.

On the remaining candidates form a simple conflict graph $J$. Its vertices are the candidate edges. Join candidates from different classes if an endpoint of one is adjacent along $C$ to an endpoint of the other. Every candidate has at most eight neighbours in $J$: each of its two endpoints has two $C$-neighbours, and each of those neighbours is incident to at most two candidate edges. Repetitions or exclusions only decrease this bound. There is no need to put edges inside a candidate class, since only one candidate of each class will be used.

We use the following standard form of the independent-transversal theorem, stated in Graf and Haxell [6, Theorem 2]. If the vertices of a graph are partitioned into classes and for each nonempty collection of $r$ classes the graph on their union, with edges within classes omitted, has no total dominating set of size at most $2(r-1)$, then there is an independent transversal (one vertex from each class). A set totally dominates a graph if every vertex, including those in the set, has a neighbour in the set.

For any $r\ge1$ remaining classes of our $J$, their union contains at least $17r-8$ vertices, because there were at least seventeen candidates in each class and the exclusion at the pin removed at most eight in total. Its maximum degree is at most eight. A set of at most $2(r-1)$ vertices can totally dominate at most $16(r-1)$ vertices, whereas

$$17r-8>16(r-1).\tag{3}$$

The graph contains no edges within the classes by construction. The independent-transversal theorem applies and chooses one candidate in each class with no conflict. If there are no remaining classes there is simply nothing more to choose. Together with the pin, if any, these are the marked edges. Vertices in different marked edges are not adjacent along $C$ by the transversal and the exclusion at the pin. The two endpoints of a single marked edge are not adjacent along $C$ either, because an edge of $F$ cannot also be an edge of the Hamilton cycle in the simple graph $G$.

### 4.2. Colouring the Hamilton cycle

Choose an orientation and a cyclic listing $v_1,\ldots,v_n$ of $C$. Let the colour of $v_nv_1$ be any element of $K$. Moving around the cycle, give $v_iv_{i+1}$ the sum of the colour of $v_{i-1}v_i$ and the label $f'(v_i)$, for $1\le i<n$ with cyclic subscripts. The relation also holds at $v_n$ because $\sum f'=0$. All labels are nonzero, so consecutive edges receive different colours. For each vertex $w$, let $A_w$ be the two-element set of colours of $K$ incident with $w$ along $C$. We then have

$$\sum_{z\in A_w} z=f'(w).\tag{4}$$

In particular two vertices with different labels have different sets $A_w$.

At each marked edge $xy$, the endpoints have different labels under $f'$: initially $f(x)\ne f(y)$, and the sole modified vertex, if present, occurs only on the pin where this different-label property was preserved. Thus $A_x$ and $A_y$ have different group sums by (4) and are distinct two-subsets of $K$. They cannot be disjoint: if disjoint their union is $K$ and their two sums would add up to the sum of all elements of $K$, which is zero. In this group that would force their sums to be equal. They therefore intersect in one element, and their union has size three. There is a unique element

$$\delta_{xy}\in K\setminus (A_x\cup A_y).\tag{5}$$

Colour the marked edge $xy$ with $\delta_{xy}$.

### 4.3. Colouring the remainder of the two-factor

On an unmarked cycle of $F$, the length is even; colour its edges alternately with $5,6$. On a marked cycle of $F$, delete its marked edge and colour the resulting path alternately with $5,6$. Use the colour from (5) for the marked edge itself. This applies both to the odd cycles and to an even cycle containing the pin, if there is such a cycle.

The resulting edge-colouring of $G=C\cup F$ is proper. At every vertex the two $C$-colours are distinct group elements. At a vertex not incident with a mark the two $F$-colours are $5,6$, disjoint from the group colours. At an endpoint of a marked edge there is a single incident extra colour and the group colour $\delta_{xy}$, which is missing from its two $C$-colours by (5).

Call an endpoint of a marked edge *special*; all other vertices are ordinary. Every ordinary vertex has both extra colours in its signature, and every special vertex has just one extra colour. Hence all edges between ordinary and special vertices are distinguished. An edge between two ordinary vertices is also distinguished: since both retain their original labels $f$ which is a proper vertex-colouring of the whole graph, their group pairs $A_w$ differ by (4); their sets of extra colours are the same.

Finally consider adjacent special vertices. They cannot be endpoints of distinct marked edges: these edges belong to distinct $F$-cycles and the choices in Section 4.1 forbid adjacency along $C$. Thus the only adjacent special pairs are the two endpoints $x,y$ of a marked edge itself. They have the respective group triples $A_x\cup\{\delta_{xy}\}$ and $A_y\cup\{\delta_{xy}\}$. These triples differ because their original pairs differ, and the common added group colour was in neither pair. Their complete colour sets consequently differ as well, regardless of whether their single extra colours agree (the latter depends on the parity of their cycle).

Every edge is now distinguished, and all colours lie in $K\cup\{5,6\}$. This proves Theorem 3. $\square$

If $F$ is another Hamilton cycle, there is at most one odd cycle in it of any length, so the stated two-Hamilton consequence follows. The short-odd-cycle case does not rely on an independent transversal with a short candidate class; the short cycle is handled by the pin, which can always be the correction edge if correction is needed.

This is a deterministic conditional result, not the random result of [4]. For example, on the vertex set $\mathbb Z_n$ take edges at circular steps $1$ and $4$, where $n\equiv5\pmod6$ and $n\ge17$. Each step gives a Hamilton cycle, since $n$ is odd and the step four is relatively prime to $n$. The cycles are edge-disjoint, and the vertex-colouring by the residues modulo three of the representatives $0,1,\ldots,n-1$ is proper: the absolute differences on the edges are $1,n-1,4,n-4$, none divisible by three under the stated congruence. The graph is four-regular, nonbipartite, and has order not divisible by three. This illustrates the scope beyond the multiple-of-three, bipartite, and balanced three-colouring cases; we make no separate priority claim for particular circulant graphs.

## 5. An auxiliary cut-vertex gluing observation

**Lemma 4.** Suppose $G_1,G_2$ are vertex-disjoint simple graphs of maximum degree at most four, each of which admits an AVD edge-colouring with colours from $[6]$. Choose a vertex $x_i$ of degree two in $G_i$, for $i=1,2$. The graph obtained by identifying $x_1$ and $x_2$ into a single vertex $x$ also admits an AVD edge-colouring with at most six colours.

*Proof.* Write $P_i=S_{c_i}(x_i)$, a two-element subset of the palette. Keep the first colouring fixed and choose a uniformly random permutation $\pi$ of the six colours of the second graph, conditional on $P_1\cap\pi(P_2)=\varnothing$. Such permutations exist. The merged vertex then sees the four-element set $P_1\cup\pi(P_2)$, properly, while all other properness constraints are preserved.

Only edges incident with $x$ need their distinguishing property reconsidered. A neighbour of $x$ of degree different from four cannot conflict with $x$. A degree-four neighbour in $G_1$ can conflict only if its old signature includes $P_1$ and its two remaining colours equal $\pi(P_2)$. The latter set is a uniform two-subset of the four colours outside $P_1$, so the conflict probability is at most $1/6$. A degree-four neighbour in $G_2$ is handled symmetrically using the inverse permutation: its conflict probability is at most $1/6$, since $\pi^{-1}(P_1)$ is a uniform two-subset outside $P_2$. There are just four neighbours in total. The union bound gives a probability of any conflict at most $4/6<1$. All other signatures are unchanged within the first graph or uniformly permuted within the second, so previously distinguished edges not incident with $x$ remain distinguished. A suitable permutation therefore exists. $\square$

This is an auxiliary closure operation for the six-colour statement, not a proof that all blocks of four-regular graphs satisfy the conjecture.

## 6. Scope, prior results, and finite verification

Theorems 1--3 and Lemma 4 are existence proofs for the specified structures. The five-colour subcubic theorem, the two-colour edge-colouring of even paths and cycles, Hall's theorem, the original Klein-group method and the independent-transversal theorem are established tools, not new results of this note. In the Hamiltonian argument, the adaptation of the Klein-group construction and the transversal coordinating multiple cycle closures are explicit; the graph need not be random. No earlier full deterministic six-colour result for the same three-colourable Hamiltonian/two-factor class or the stated Hall and balanced-colouring conditions was identified in the bounded literature and public-code searches. That is not a claim of exhaustive priority. In particular we neither claim a solution to the general four-regular conjecture nor a result for general larger maximum degree. Results on total or sum colourings are not substituted for proper edge-set colourings.

The accompanying Python script uses only the standard library and checks concrete instances and finite identities involved in the constructions. It (i) finds grouped Hall matchings and uses a small exact proper-edge-colour search for their subcubic residuals, including the exceptional isolated-edge case; (ii) constructs balanced-colouring witnesses for bipartite-pair subgraphs and line graphs of cubic three-edge-colourable graphs; (iii) constructs Hamilton/two-factor examples with long odd cycles, a single short odd cycle, pinned and unpinned configurations, zero and nonzero group sums, and checks the candidate conflict degrees, the chosen independent transversals and all final edge signatures; and (iv) checks the gluing permutations on examples. It also tests the finite group identities and the strict inequality (3) in a finite parameter range. The actual recorded output is in `verification.txt`. None of these finite tests supplies the universal mathematical proof, which is given above, and the script does not independently prove the cited subcubic or transversal theorems.

The manuscript was developed with AI assistance and received two independent internal mathematical checks; these are not external peer review or a claim of journal acceptance.

## References

[1] Z. Zhang, L. Liu and J. Wang, *Adjacent strong edge coloring of graphs*, Applied Mathematics Letters **15** (2002), 623--626. Original definition and conjecture. [DOI 10.1016/S0893-9659(02)80015-5](https://doi.org/10.1016/S0893-9659(02)80015-5).

[2] P. N. Balister, E. Győri, J. Lehel and R. H. Schelp, *Adjacent Vertex Distinguishing Edge-Colorings*, SIAM Journal on Discrete Mathematics **21** (2007), 237--250. Conjecture 1, Theorems 1.1--1.2, Lemma 2.1 (Klein group in the cubic Hamiltonian case). [DOI 10.1137/S0895480102414107](https://doi.org/10.1137/S0895480102414107); [author-hosted paper](https://www.memphis.edu/msci/people/pbalistr/avdec.pdf).

[3] G. Joret and W. Lochet, *Progress on the Adjacent Vertex Distinguishing Edge Coloring Conjecture*, SIAM Journal on Discrete Mathematics **34** (2020). Conjecture 1 and Theorem 2. [DOI 10.1137/18M1200427](https://doi.org/10.1137/18M1200427); [arXiv:1804.06104v2](https://arxiv.org/abs/1804.06104v2).

[4] C. Greenhill and A. Ruciński, *Neighbour-distinguishing edge colourings of random regular graphs*, Electronic Journal of Combinatorics **13** (2006), R77. Theorem 1 and Lemmas 2--3. [DOI 10.37236/1103](https://doi.org/10.37236/1103); [author-hosted paper](https://web.maths.unsw.edu.au/~csg/papers/nd-colourings-final.pdf).

[5] M. Bonamy, N. Bousquet and H. Hocquard, *Adjacent vertex-distinguishing edge coloring of graphs*, 2013 author manuscript. Results concerning maximum average degree and planar graphs. [Author-hosted paper](https://www.labri.fr/perso/mbonamy/avdcourt.pdf).

[6] A. Graf and P. Haxell, *Finding independent transversals efficiently*, Combinatorics, Probability and Computing **29** (2020), 780--806. Theorems 1--2, specifically the total-domination form of the earlier independent-transversal result. [DOI 10.1017/S0963548320000127](https://doi.org/10.1017/S0963548320000127); [arXiv:1811.02687v2](https://arxiv.org/abs/1811.02687v2).

[7] Y. Lu, J. Li, R. Luo and Z. Miao, *Adjacent vertex distinguishing total coloring of graphs with maximum degree 4*, Discrete Mathematics **340** (2017), 119--123. This result concerns the different total-colouring parameter. [DOI 10.1016/j.disc.2016.07.011](https://doi.org/10.1016/j.disc.2016.07.011).
