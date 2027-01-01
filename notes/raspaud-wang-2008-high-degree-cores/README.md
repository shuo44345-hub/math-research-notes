---
title: "High-degree cores and near-bipartite partitions of triangle-free planar graphs"
date: "2027-01-02"
---

## 1. Statements and prior results

All graphs in this note are finite and simple. Write $\mathcal F$ for the class of forests and $\mathcal F_d$ for the class of forests of maximum degree at most $d$. Thus $\mathcal F_0$ is the class of independent sets and $\mathcal F_1$ consists of matchings together with isolated vertices. An $(\mathcal F_d,\mathcal F)$-partition of $G$ is a partition of its **vertices** into sets inducing graphs from these respective classes. A graph with such a partition for $d=0$ is called near-bipartite.

Raspaud and Wang [1, Conjecture 3, Section 6] conjectured that every triangle-free planar graph is near-bipartite. This is also the conjecture in the contemporaneous account [2, Conjecture 4]. The stronger general-purpose bound for planar graphs of girth at least five had already been established by Borodin and Glebov (2001), as credited in [1,2]; Kawarabayashi and Thomassen later gave another proof. Bipartite graphs are immediately near-bipartite. The subcubic case follows from older work of Catlin and Lai [3, Lemma 6] and the 2-degenerate case is elementary and explicitly recorded in [1, Lemma 14].

Dross, Montassier and Pinlou [4, Questions 1 and 2] asked for the least $d$ for which every triangle-free planar graph admits an $(\mathcal F_d,\mathcal F)$-partition, establishing $d\le5$. Feghali and Šámal [5, Problem 1 and Theorem 1] improved this to three. Liu and Xu [6, Conjecture 1 and Theorem 2] improved it to two, i.e. one induced forest may always be chosen to be a linear forest. Their result appeared in the European Journal of Combinatorics in September 2026. These are induced vertex partitions, not edge decompositions. For comparison, the matching plus 2-degenerate decomposition in [7] partitions edges and does not assert the vertex-partition conclusion.

Other relevant sufficient conditions concern sparsity. Cranston and Yancey [8] prove near-bipartiteness under two respective potential conditions, for all vertex subsets $W$:

$$
3|W|-2|E(G[W])|\ge-1,\qquad
8|W|-5|E(G[W])|\ge-4,
$$

with additional forbidden subgraphs as specified in their theorems. A loopless multigraph is $(a,b)$-sparse if each vertex subset $W$ of size at least two satisfies $|E(G[W])|\le a|W|+b$. Choi, Kostochka and Yancey [9, Theorem 1.1] give an $(\mathcal F_1,\mathcal F)$-partition for every $(7/4,1/4)$-sparse multigraph. Their concluding Section 8 specifically conjectures an extension to $(9/5,2/5)$-sparse simple graphs; it is not an established bound in that work.

We prove two restricted structural results:

* a sufficient condition for an $(\mathcal F_1,\mathcal F)$-partition, using a forest on most of the vertices of degree at least four. It applies to arbitrary finite simple graphs, with no assumption of planarity or bounded maximum degree;
* an $(\mathcal F_0,\mathcal F)$-partition for triangle-free planar graphs having an independent vertex set whose complementary graph consists of paths and cycles, and whose complementary vertices have at most one neighbor in the independent set.

In particular the second result applies with the independent set taken to be the vertices of degree at least four, under the stated additional conditions. We give explicit unbounded nonbipartite triangle-free planar examples with 4-cycles and minimum degree at least three, and verify that the global sparsity inequalities above need not hold. The examples do not claim to rule out every possible application of old theorems to smaller subgraphs or pieces of the graph.

Both proofs use classical ingredients, credited below. A targeted literature and public-repository screen did not identify these exact structural conclusions; related fractional vertex-arboricity and Barnette results address different quantities. We do not assert absolute priority, nor the universal $d\le1$ or $d=0$ answer to the original problem.

## 2. A seeded induced forest

For a graph $G$ define its high-degree vertex set and induced high-degree graph by

$$
H=\{v\in V(G):d_G(v)\ge4\},\qquad G[H].
$$

Thus $d_G(v)\le3$ for every $v\notin H$.

**Theorem 1 (seed criterion).** Suppose there is a set $R\subseteq H$ for which $G[H\setminus R]$ is a forest and

$$
|N_G(r)\setminus(H\setminus R)|\le1
\qquad\text{for every }r\in R.
$$

Then $G$ has an $(\mathcal F_1,\mathcal F)$-partition.

**Proof.** Start with the set $F_0=H\setminus R$, which induces a forest. Enlarge it by adding vertices outside $H$ one at a time so long as the enlarged set induces a forest. Let $F$ be the inclusion-maximal set thus obtained. In particular $F\subseteq V(G)\setminus R$ and $F_0\subseteq F$.

If $v\notin F\cup R$, then $v\notin H$ and $F\cup\{v\}$ does not induce a forest. Since $G[F]$ is a forest, this requires at least two distinct neighbors of $v$ in one of its components. This standard maximal-induced-forest observation is the same mechanism used by Catlin and Lai [3, Lemma 1 and Corollary 1]. Because $d_G(v)\le3$, it follows that

$$
|N_G(v)\setminus F|\le1.
$$

For $r\in R$, the same inequality holds because $H\setminus R\subseteq F$ and the hypothesis bounds the neighbors outside the smaller set. Thus each vertex in $V(G)\setminus F$ has at most one neighbor there. The graphs induced by $V(G)\setminus F$ and $F$ have the required types. This proves the theorem.

The new use of the classical maximal-forest observation is to begin with a prescribed portion of the high-degree graph and protect the remaining high-degree vertices with an explicit neighbor budget.

**Corollary 2.** If $G[H]$ is a forest, then $G$ admits an $(\mathcal F_1,\mathcal F)$-partition.

Take $R=\varnothing$. There is no triangle-free, planar or maximum-degree assumption in this corollary.

Here is another sufficient condition that allows cycles in the high-degree graph. The 2-core of a graph is obtained by repeatedly deleting vertices of degree less than two; it is the unique largest induced subgraph of minimum degree at least two, with the empty graph allowed. Every cycle of the original graph lies in the 2-core.

**Corollary 3 (cyclic high-degree cores).** Let $G$ be triangle-free. Suppose each component of the 2-core of $G[H]$ is of one of these types:

1. a cycle containing at least one vertex $r$ such that $|N_G(r)\setminus H|\le1$;
2. a subdivision of a finite connected simple cubic graph $Q$, in which each vertex corresponding to a vertex of $Q$ has at most one neighbor outside $H$ in $G$.

Then $G$ admits an $(\mathcal F_1,\mathcal F)$-partition.

**Proof.** In each component of type 1 choose one of the indicated vertices for $R$. Its deletion destroys that cycle.

In type 2, first suppose $Q\ne K_4$. The old subcubic near-bipartite theorem of Catlin and Lai [3, Lemma 6] gives an independent vertex set of $Q$ whose complement induces a forest. Select the corresponding branch vertices of the subdivision for $R$. They remain independent in the subdivision. Deleting them leaves a forest: the surviving branch-to-branch paths subdivide the forest in $Q$ after its selected vertices have been removed, and other subdivided paths are dangling paths or disconnected paths.

If $Q=K_4$, at least one edge has been subdivided nontrivially, since the high-degree graph is triangle-free. Choose the two branch endpoints of such an edge for $R$. They are nonadjacent in the subdivision. After their removal the only possible remaining branch-to-branch edge of $Q$ is between the two other vertices, so the surviving subdivided graph is a forest by the same reasoning.

The union $R$ of these selections is independent, since distinct components of the 2-core have no edges between them. All cycles of $G[H]$ lay in that 2-core, so $G[H\setminus R]$ is a forest. Each $r\in R$ has no neighbor in $R$ and at most one neighbor outside $H$, which is precisely the required neighbor budget of Theorem 1. This proves the corollary.

For example, the cyclic condition includes a high-degree graph whose components are forests or cubic graphs in which every vertex has degree four in $G$. The proof also covers genuinely subdivided cubic cores when the branch vertices satisfy the stated external-neighbor bound. The high-degree vertices of degree two in such a subdivision do not need to satisfy that bound. Neither this example nor Corollary 3 requires a uniform maximum degree for $G$.

## 3. Independent high vertices and paths or cycles

We next obtain the stronger $d=0$ conclusion on a different structural domain.

**Theorem 4.** Let $G$ be a triangle-free planar graph with an independent set $H$ such that

$$
\Delta(G-H)\le2,\qquad
|N_G(v)\cap H|\le1
\quad\text{for every }v\notin H.
$$

Then $G$ is near-bipartite.

The set $H$ here can be the set of all vertices of degree at least four, when it satisfies the hypotheses. In fact its role only requires the displayed properties, so it may also be any independent set with these properties.

### 3.1. Mixing the high labels on saturated cycles

Fix a drawing of $G$ on the sphere. A component of $G-H$ is a path (possibly a singleton) or a cycle. Call a cycle component $C$ saturated if every one of its vertices has a neighbor in $H$. On a saturated cycle, each vertex has exactly one such neighbor. Think of that neighbor as a label of the vertex. Adjacent vertices have different labels, because a shared neighbor in $H$ would form a triangle in $G$. In particular a saturated cycle has at least two distinct labels.

We first obtain a two-coloring, called red and blue, of $H$ such that every saturated cycle has both colors among its labels.

Contract each saturated cycle component to a vertex, retaining all $H$ vertices and their incidence with these components; discard other vertices and delete loops and duplicate edges. The result is a simple planar bipartite incidence graph, with one part consisting of the saturated cycle nodes. An edge from a cycle node to $h\in H$ means that the cycle has label $h$. The following fact will be important: a walk in the incidence graph between vertices of $H$ lifts to a walk in the original graph, by using paths inside each cycle encountered. If a given cycle node is avoided, its entire vertex set can be avoided in that lifted walk.

For a cycle node with at least three distinct neighbors retain exactly three incident edges, deleting the others, and replace the three-edge star with a triangle on these three vertices of $H$. This familiar planar operation preserves planarity: in a small disk around the node and narrow disjoint strips along its retained edges, draw the three sides linking consecutive neighbors. It may produce parallel edges, which can be suppressed. The use of these triangles to impose two-color mixing is an old planar incidence-coloring method. In particular Rotenberg, Rutschmann and Thomassen [10, Lemma 1] prove the corresponding half-two-total-domatic coloring assertion for planar bipartite graphs on the side of degree at least three, using the same triangle construction. We use the classical Four-Color Theorem (Appel--Haken, with a later proof in [11]), merging two proper colors into each of red and blue, so each triangle has both merged colors.

Two-label cycle nodes require a different argument. For each such node, with neighbors $x,y\in H$, replace the two-edge star by a single edge $xy$. We will show that **every such replacement edge is a bridge**, even after possible parallel edges from the triangle operations are suppressed.

Indeed, on its saturated cycle $C$ the two labels $x,y$ must alternate. Choose four vertices $p_1,p_2,p_3,p_4$ in their cyclic order, with labels $x,y,x,y$ respectively. The simple closed curve drawn by $C$ separates the sphere into two disks. If $x$ and $y$ lay in the same one of the two open disks, then the embedded path $p_1xp_3$, with interior inside that disk, would separate the disk into regions on opposite sides of this arc. The boundary points $p_2$ and $p_4$ lie on the two different arcs between $p_1$ and $p_3$. Thus the embedded path $p_2yp_4$ in the same closed disk would have to meet the first path. Such a meeting is impossible in the plane embedding of $G$, since the four boundary vertices and the two hubs are distinct. This is the standard arc consequence of the Jordan curve theorem. Hence $x$ and $y$ are on opposite sides of $C$.

No path in $G$ between $x$ and $y$ can avoid the vertex set of $C$, because it would have to meet the embedded curve $C$ and no edge crossing is allowed. By the lifting observation, the incidence graph with the node of $C$ deleted also contains no such path.

Let $A$ be the auxiliary simple planar graph on vertex set $H$ obtained by all the triangle and single-edge replacements and by suppression of duplicate edges. An edge of $A$ records at least one path of length two in the incidence graph through the corresponding cycle node. No other cycle node can contribute the same edge $xy$ as the replacement for the particular two-label node $C$: such a contribution would already give an incidence path from $x$ to $y$ avoiding $C$. Also, any alternative path from $x$ to $y$ in $A-xy$ would lift edge by edge to a walk in the incidence graph avoiding $C$, because that node contributed only the edge $xy$. This too is impossible. Thus $xy$ is indeed a bridge of $A$, and there cannot be a parallel copy of it from another replacement.

Remove the bridges of this specified two-label type. The triangles representing cycles with at least three labels all remain intact: an edge belonging to a triangle cannot be a bridge. Properly four-color each remaining connected component by [11] and merge two colors into each of red and blue. Every triangle then sees both merged colors. Contracting the connected components after the specified bridges have been removed gives a forest of components joined by those bridges. Otherwise a cycle of component connections would contradict the bridge property in $A$. For each tree of this forest, choose a root component and process its descendants in tree order. If necessary interchange red and blue on an entire child component so that the bridge connecting it to its parent has endpoints of different colors. This does not change any triangle's mixed-color property. All such bridges can be satisfied, because the component graph is a forest.

This gives the claimed coloring of $H$: a saturated cycle with at least three labels has a mixed triangle among its selected labels, and a saturated cycle with exactly two labels has a bichromatic bridge. Isolated vertices of $A$ also receive a color. The old half-two-total-domatic argument handles the triangle constraints; the two-label bridge reconciliation is justified here using the original embedded cycles, rather than an assumption on an arbitrary abstract incidence graph.

### 3.2. Extending over the low components

Keep this coloring on $H$. For each component of $G-H$, call a vertex eligible if it has a blue neighbor in $H$. Because there is at most one neighbor in $H$, every eligible vertex can be colored red without causing any red edge to $H$.

First consider a path component, orienting its vertices from one end to the other (a singleton is allowed). Color all noneligible vertices blue, and in each maximal consecutive run of eligible vertices color alternately red, blue, red, blue, and so on, starting with red. This gives no adjacent red vertices along the path. Every maximal consecutive blue path contains at most one eligible vertex: an eligible blue vertex inside an eligible run is isolated from other blue vertices in that run; a terminal blue vertex may meet the following noneligible block, but its next eligible run, if any, starts with red. This also covers the all-eligible and the all-noneligible paths.

For a cycle component with at least one eligible and at least one noneligible vertex, do the same in any fixed cyclic direction, again starting each eligible run with red. The cyclic blocks now alternate between nonempty runs of eligible vertices and nonempty blocks of noneligible ones. Every blue component is either an isolated eligible blue vertex or a noneligible block together with at most the last vertex of the immediately preceding eligible run. The run following the block starts with red. Therefore the blue components are paths each containing at most one eligible vertex, and the red vertices are independent. There is at least one red vertex, so the blue graph cannot be the full cycle.

Every saturated cycle falls in this case because its labels are mixed. On an unsaturated cycle (a cycle having at least one vertex without an $H$-neighbor), if there is an eligible vertex, this same rule applies since a vertex without an $H$-neighbor is noneligible. If an unsaturated cycle has no eligible vertices, choose any vertex without an $H$-neighbor and color it red, coloring the remaining cycle vertices blue. Its blue portion is a path with no attachment to a blue vertex in $H$, and its selected red vertex has no neighbor in $H$.

We have handled every component. Since $H$ is independent and red vertices outside $H$ either have a blue neighbor in $H$ or have no neighbor in $H$, the union of red vertices is an independent set.

The blue vertices outside $H$ induce a disjoint union of paths. Each such path contains at most one eligible vertex and every eligible vertex has exactly one blue neighbor in $H$. It follows that each of these paths is attached to the blue vertices of $H$ by at most one edge. The blue vertices of $H$ themselves are independent. The union of these independent vertices and the paths attached in this way is a forest: a cycle cannot lie in a path, and traveling out of and back into a path in a larger cycle would need two attachment edges. Consequently the two color classes form an $(\mathcal F_0,\mathcal F)$-partition. This completes the proof of Theorem 4.

## 4. Explicit families and their scope

The following examples establish that the hypotheses can apply to graphs of unbounded order and degree, with odd cycles, 4-cycles and a nonempty 3-core. The constructions give upper bounds only; no separate optimality assertion for these particular graphs is made.

### 4.1. A high-degree forest at density approaching the planar limit

For $m\ge4$, let $L=2m+1$. Draw the odd prism $C_L\square K_2$, consisting of two length-$L$ cycles joined at corresponding vertices by rungs. The subscripts within each cycle are taken modulo $L$. In the end face of the top cycle introduce a new hub adjacent to the vertices with indices $0,2,\ldots,2m-2$. In the end face of the bottom cycle introduce another hub adjacent to the vertices with indices $1,3,\ldots,2m-1$. Call the resulting graph $U_m$.

These insertions are planar, using stars placed inside the respective faces. In each end cycle the selected vertices are independent, including across the cyclic wrap; thus no triangle has been introduced. The two sets of indices are disjoint, so no rung joins two selected vertices. The high-degree graph is exactly two disjoint stars, each consisting of one new hub of degree $m$ and its selected cycle vertices of degree four. All other vertices have degree three. Corollary 2 therefore applies.

The exact counts are

$$
|V(U_m)|=4m+4,\qquad |E(U_m)|=8m+3,\qquad \Delta(U_m)=m.
$$

The bottom and top cycles are odd, the prism has quadrilateral side faces, and each vertex still has degree at least three. Its average degree tends to four. Its global sparsity differences include

$$
8|V|-5|E|=17-8m,\qquad
3|V|-2|E|=6-4m,\qquad
|E|-\tfrac74|V|=m-4.
$$

For $m\ge5$ none of the three sufficient global sparsity conditions recalled in Section 1 holds, since the whole vertex set already violates the relevant inequality. This family is neither subcubic, 2-degenerate, bipartite nor of girth at least five.

### 4.2. A cyclic high-degree graph

For any odd $L\ge5$, draw $T_L=C_L\square P_4$ as four nested length-$L$ cycles with rungs between consecutive cycle rows. This is triangle-free and planar. Its two outermost rows (the first and fourth of these four nested rows) have degree three; the two middle rows have degree four and induce a copy of the odd prism $C_L\square K_2$. Thus the high-degree graph is connected and cubic; every one of its vertices has one neighbor outside it. This is the cyclic case of Corollary 3. The exact order and size are $4L$ and $7L$.

The count $7L$ alone does not violate the $(7/4,1/4)$-sparseness bound. To illustrate both types of high-degree core in one connected graph outside that bound, take disjoint copies of $T_L$ and $U_m$ with $m\ge5$. In the former, subdivide an edge of an outermost row; in the latter, subdivide the top-cycle edge joining vertices with indices $2m-1$ and $2m$, which both have degree three. An incident face of each chosen edge may be taken as the outer face of its separate plane drawing. Join the two subdivision vertices by a new bridge between those drawings. The new vertices have degree three and all other degrees are unchanged. This gives a connected simple triangle-free planar graph $W_{L,m}$. Both high-degree graphs remain unchanged, since the subdivisions were of low-low edges. An odd middle row of $T_L$ and the bottom odd row of $U_m$ remain, as do quadrilateral side faces away from the modified edges.

We have

$$
|V(W_{L,m})|=4L+4m+6,\qquad |E(W_{L,m})|=7L+8m+6.
$$

In particular

$$
|E(W_{L,m})|-\tfrac74|V(W_{L,m})|=m-\tfrac92>\tfrac14.
$$

Thus this example has both forest and cubic cyclic high-degree components with unbounded possible maximum degree and violates the global sufficient sparsity bound of [9]. It also violates both potential conditions in [8]: the induced subgraph on the vertices inherited from $U_m$, including its subdivision vertex, has order $4m+5$, size $8m+4$, and hence potentials $20-8m<-4$ and $7-4m<-1$. This construction does not assert that the graph cannot be handled by some separate blockwise use of old theorems; it is an illustration of the structural scope and failure of the quoted global hypotheses.

### 4.3. Near-bipartite odd-cycle attachments at density approaching four

Take a cycle of odd length $L=2m+1\ge31$ on indices $0,1,\ldots,2m$. Add three independent hubs. Place one in the outside disk, adjacent to all the odd indices $1,3,\ldots,2m-1$. Split the even indices $0,2,\ldots,2m$ into two consecutive groups in their written order, with each group containing at least four indices. Place one hub inside the cycle for each group and join it to that group's vertices. The two interior stars can be drawn in disjoint regions of the inside disk, since the two groups occupy disjoint arcs of the boundary circle. The outside star can be drawn in the outside disk on the sphere.

Every hub's neighbors on the cycle are independent: consecutive evens differ by two, and the only adjacency between two evens across the cyclic wrap is between $2m$ and $0$, which belong to different groups. The odd indices are likewise independent. Thus the graph is simple, planar and triangle-free. The three hubs are precisely the vertices of degree at least four, they are independent, and all other vertices have degree three and induce the original odd cycle. There are 4-cycles, for instance the outside hub together with vertices $1,2,3$. The graph is neither bipartite, subcubic nor 2-degenerate. Theorem 4 applies.

Writing $V$ and $E$ for the vertex and edge sets, this example has

$$
|V|=L+3,\qquad |E|=2L,\qquad
\frac{2|E|}{|V|}=\frac{4L}{L+3}.
$$

It follows that the average degree tends to four as $L$ grows. For every indicated $L$, $8|V|-5|E|=24-2L<-4$, and $3|V|-2|E|=9-L<-1$. Even the conjectural simple-graph $(9/5,2/5)$-sparseness condition of [9] is violated for these examples, since $|E|-\tfrac95|V|=(L-27)/5>2/5$. We do not use that conjecture as a theorem.

Taken together, these examples and the preceding proofs establish concrete restricted advances in the original hierarchy. They do not establish the universal $\mathcal F_1$ upper bound or the full near-bipartite conjecture for all triangle-free planar graphs.

## 5. Verification materials

The accompanying Python 3 verifier uses only integer arithmetic and standard-library graph routines. It checks finite examples of the graph counts, degree conditions, high-degree cores, odd cycles and 4-cycles, and the seeded forest construction. It also independently tests the local alternating-run rule on finite path and cycle label strings, including no-neighbor labels, and verifies explicit partitions of the dense odd-cycle examples. The unbounded arguments and the planarity/Jordan separation assertions are analytic; the finite checks are regression tests, not substitutes for those proofs.

Run

~~~
python3 -B verify.py
~~~

to reproduce the included log. The TeX file is a standalone-form Pandoc rendering of this note. The texts and checks record an internally reviewed mathematical argument, not external peer review or a publication in a mathematical journal.

## References

[1] A. Raspaud and W. Wang, On the vertex-arboricity of planar graphs, European Journal of Combinatorics 29 (2008), 1064--1075, Section 6, Conjecture 3 and Lemma 14. [DOI](https://doi.org/10.1016/j.ejc.2007.11.022); [published-text reproduction](https://www.academia.edu/105070960/On_the_vertex_arboricity_of_planar_graphs).

[2] D. B. West's REGS archive, *On the vertex arboricity of planar graphs* (2008), presented by L. Özkahya, Conjecture 4; includes the Borodin--Glebov reference. [Archive](https://mail.dwest.web.illinois.edu/regs/vertarb.html).

[3] P. A. Catlin and H.-J. Lai, Vertex arboricity and maximum degree, Discrete Mathematics 141 (1995), 37--46, Lemma 1, Corollary 1 and Lemma 6. [DOI](https://doi.org/10.1016/0012-365X(93)E0205-I); [author-hosted copy](https://math.wvu.edu/~hlai2/Pdf/Catlin_Pdf/Catlin46.pdf).

[4] F. Dross, M. Montassier and A. Pinlou, Partitioning a triangle-free planar graph into a forest and a forest of bounded degree, European Journal of Combinatorics 66 (2017), 81--94, Questions 1 and 2, Theorem 3. [DOI](https://doi.org/10.1016/j.ejc.2017.06.014); [author preprint](https://arxiv.org/pdf/1601.01523v1).

[5] C. Feghali and R. Šámal, Decomposing a triangle-free planar graph into a forest and a subcubic forest, European Journal of Combinatorics 116 (2024), 103878, Problem 1 and Theorem 1. [DOI](https://doi.org/10.1016/j.ejc.2023.103878); [author preprint](https://arxiv.org/pdf/2012.15100v3).

[6] G. Liu and R. Xu, Partitioning triangle-free planar graphs into a forest and a linear forest, European Journal of Combinatorics 137 (2026), 104411, Conjecture 1 and Theorem 2. [DOI](https://doi.org/10.1016/j.ejc.2026.104411); [author preprint](https://arxiv.org/pdf/2510.02038v3).

[7] R. Xu and X. Zhu, Decomposition of triangle-free planar graphs, European Journal of Combinatorics 130 (2025), 104227. [DOI](https://doi.org/10.1016/j.ejc.2025.104227); [preprint](https://arxiv.org/abs/2207.09659).

[8] D. W. Cranston and M. P. Yancey, Sparse graphs are near-bipartite, SIAM Journal on Discrete Mathematics 34 (2020), 1725--1768. [DOI](https://doi.org/10.1137/19M1299712); [author preprint](https://arxiv.org/abs/1903.12570v2).

[9] I. Choi, A. V. Kostochka and M. P. Yancey, Partition of sparse multigraphs into a forest and a forest with restrictions (2025), Theorem 1.1 and Section 8. [arXiv:2505.17408v1](https://arxiv.org/pdf/2505.17408v1).

[10] E. Rotenberg, D. Rutschmann and C. Thomassen, Disjoint total dominating sets in planar graphs, Journal of Graph Theory (2026), Lemma 1. [DOI](https://doi.org/10.1002/jgt.70032); [publisher full text](https://onlinelibrary.wiley.com/doi/full/10.1002/jgt.70032). The degree-three planar half-two-total-domatic statement is also explicitly recalled by H. Kwon, B. Park and Y. Sano in *Disjoint total dominating sets in graphs on surfaces* (2026), p. 2, [arXiv:2612.30278v1](https://arxiv.org/pdf/2612.30278v1).

[11] N. Robertson, D. Sanders, P. Seymour and R. Thomas, The four-colour theorem, Journal of Combinatorial Theory, Series B 70 (1997), 2--44. [DOI](https://doi.org/10.1006/jctb.1997.1750).
