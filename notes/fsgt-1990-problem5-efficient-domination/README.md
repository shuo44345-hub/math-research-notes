---
title: "Strong edge-colouring bounds for cubic bipartite graphs with an efficient dominating set"
author: "Collaborative AI-assisted research note"
date: "1 January 2027"
---

## Abstract

An efficient dominating set is an independent vertex set such that each vertex outside the set has exactly one neighbour in it. We prove that a finite simple cubic bipartite graph with an efficient dominating set \(D\) has strong chromatic index at most eight, and at most seven if all cycles of \(G-D\) have length divisible by six. The proof separates the edges of \(G-D\) from the edges incident with \(D\). Their conflict graphs are, respectively, disjoint cycle squares and the union of those cycles with disjoint triangles lying within the two bipartition classes. Brooks' theorem supplies four colours for the second graph. Both bounds give partial results relevant to Faudree, Schelp, Gyárfás and Tuza's 1990 Problem (5). We construct two infinite connected nonplanar example classes of girth at least six to demonstrate the hypotheses, including cases where not all residual cycle lengths are divisible by six. The unrestricted problem is not resolved. No lower bound of eight is asserted.

## 1. Problem and previous results

A strong edge-colouring of a finite simple graph \(G\) assigns colours to its edges so that two distinct edges sharing an endpoint, or joined by an edge of \(G\), receive distinct colours. Equivalently, every colour class is an induced matching. Its minimum number of colours is denoted \(\chi'_s(G)\). For a set \(X\subseteq E(G)\), let \(J_G(X)\) denote the simple graph with vertex set \(X\) in which two edges are adjacent precisely when they conflict in this sense. Importantly, conflicts in \(J_G(X)\) are determined by the **whole** graph \(G\), not merely the subgraph with edges \(X\).

Faudree, Schelp, Gyárfás and Tuza [1, Section 4, Problem (5), p. 211] ask whether a bipartite graph of maximum degree three with no four-cycle always has strong chromatic index at most seven. Their general conventions allow parallel edges; this note concerns finite simple graphs, in accordance with the usual girth-at-least-six formulation of the bipartite problem. Their table on p. 210 already gives seven for the Heawood graph, so the target seven cannot be improved for the full class. Steger and Yu [2] established the general bound of nine for bipartite subcubic graphs.

Lužar, Mačajová, Škoviera and Soták [3, Conjecture 1.2(5)] restate the seven-colour problem and distinguish it from the false assertion that five colours suffice at sufficiently large girth. Their Theorem 2.2 gives a covering characterization for regular graphs attaining the minimum possible \(2k-1\) colours, and their Conjecture 5.2 concerns the stronger girth-at-least-five problem without the bipartite assumption. Their finite computational cases in Section 5 do not resolve the general problem. Cranston [4, Conjecture 1(5), arXiv v4, p. 1] explicitly records the seven-colour problem as open and provides another refutation of the large-girth five-colour claim. His updated survey [5, Conjecture 35(e)] also lists the former problem.

Sparse and planar results are important but do not apply to all cubic graphs. For example, Hocquard, Montassier, Raspaud and Valicov [6, Theorem 2] proved strong upper bounds of seven and eight when the maximum average degree is strictly less than \(5/2\) and \(8/3\), respectively. A cubic graph has maximum average degree three. Their planar consequences, in particular the seven-colour result for planar subcubic graphs of girth at least ten, do not cover the nonplanar cubic examples below.

The hypothesis in this note uses efficient domination rather than girth to make the conflict graphs tractable. The decomposition argument is elementary, and its two genuine inputs are the exact conflict identities and the classical Brooks theorem [7]. The older cycle-plus-triangles theorem of Fleischner and Stiebitz [8] concerns a related auxiliary graph when its cycle factor is a single Hamiltonian cycle. We do not assert a new theorem about vertex-colouring general unions of triangles and cycles, nor do we extrapolate that three-colour result to disjoint unions of cycles.

## 2. A decomposition for efficient dominating sets

**Theorem 1.** Let \(G\) be a finite simple cubic bipartite graph, and let \(D\subseteq V(G)\) be an efficient dominating set, meaning that \(D\) is independent and every vertex of \(W=V(G)\setminus D\) has exactly one neighbour in \(D\). Then

\[
\chi'_s(G)\leq 8.
\]

If in addition every component of \(G[W]\) is a cycle of length divisible by six, then

\[
\chi'_s(G)\leq 7.
\]

In particular, these are bounds in the girth-at-least-six domain of [1, Problem (5)] for the stated cubic subclass. The theorem does not require the absence of four-cycles itself.

**Proof.** Each vertex of \(W\) has two neighbours in \(W\), since its degree is three and it has precisely one neighbour in \(D\). Thus \(G[W]\) is a disjoint union of even cycles. Write

\[
F=E(G[W]),\qquad S=E_G(D,W),\qquad E(G)=F\mathbin{\dot\cup}S.
\]

There are no edges inside \(D\). We first colour \(F\) and then \(S\), using disjoint palettes. This automatically takes care of all conflicts between the two sets.

**The cycle-edge conflict graph.** Both endpoints of each edge in \(F\) lie in \(W\). Two such edges conflict if they share a vertex, or if an edge of \(G\) joins their endpoints. Any such joining edge necessarily has both endpoints in \(W\), and hence belongs to \(F\). Therefore no conflict between two edges of \(F\) depends on an edge in \(S\). If \(G[W]\) has components \(C_{\ell_1},\ldots,C_{\ell_r}\), with even \(\ell_i\geq4\), then

\[
J_G(F)\cong \coprod_{i=1}^r C_{\ell_i}^2.
\tag{1}
\]

Here \(C_\ell^2\) is the graph on the vertices of a cyclic order of length \(\ell\), with two distinct vertices adjacent if their cyclic distance is at most two. Indeed, we have identified the edges of each residual cycle with its cyclic order of edge positions.

For \(\ell=4\), this square is \(K_4\), so four colours suffice. For even \(\ell\geq6\), the square is connected, has degree four at every vertex, and is not complete, since two positions at cyclic distance three are not adjacent. It is not an odd cycle either. Brooks' theorem gives four colours. If \(3\mid\ell\), assigning the three colours \(0,1,2\) periodically around the cyclic edge order gives a valid colouring of the square, including the closing adjacencies. Consequently

\[
\chi(J_G(F))\leq4,
\quad
\chi(J_G(F))\leq3\ \text{if every }\ell_i\text{ is divisible by }3.
\tag{2}
\]

Because the cycles are even, the second condition is equivalent to divisibility by six.

**The star-edge conflict graph.** For \(w\in W\), denote its unique neighbour in \(D\) by \(d(w)\). Each edge of \(S\) is uniquely of the form \(wd(w)\). Identify it with \(w\).

For distinct \(w,z\in W\), the edges \(wd(w)\) and \(zd(z)\) share an endpoint if and only if \(d(w)=d(z)\). If they are disjoint, a joining edge between their endpoints can only be \(wz\): there is no edge between two vertices of \(D\), and an edge from \(w\) to \(d(z)\) or from \(z\) to \(d(w)\) would contradict the uniqueness of the neighbour in \(D\). Conversely, adjacency of \(w,z\) in \(G[W]\) gives a conflict. Thus

\[
J_G(S)\cong J,\qquad
E(J)=E(G[W])\cup
\bigcup_{d\in D}\binom{N_G(d)}{2}.
\tag{3}
\]

The neighbourhoods \(N_G(d)\) are pairwise disjoint triples partitioning \(W\). Each triple becomes a triangle in \(J\); these triangle edges are disjoint from the cycle edges because all three neighbours of \(d\) lie in the same bipartition class of \(G\). In particular every vertex of \(J\) has degree four, with exactly two neighbours of its own original bipartition class and two neighbours of the other class.

No component of \(J\) can be a complete graph on five vertices. Indeed, if all five vertices lay in one bipartition class, each would need four neighbours of its own class, contrary to the stated degree split. If both classes occurred, the number from either class would be at most two, because every vertex in the opposite class has just two neighbours across the classes. The total would then be at most four. All components of \(J\) are four-regular and so none is an odd cycle. Applying Brooks' theorem componentwise yields

\[
\chi(J_G(S))=\chi(J)\leq4.
\tag{4}
\]

Equations (1)--(4), with disjoint palettes on \(F\) and \(S\), prove both assertions. If \(G\) is empty the bounds are immediate; otherwise the argument covers disconnected graphs componentwise. \(\square\)

## 3. Infinite nonplanar examples in the original girth domain

We demonstrate that the hypotheses apply to arbitrarily large connected cubic bipartite graphs with no four-cycles, not only to sparse or planar examples. All colour statements below are upper bounds supplied by Theorem 1, not claims of the exact strong chromatic index.

### 3.1. All residual cycles have length divisible by six

For an integer \(m\geq2\), start with the cycle \(C_{6m}\) with vertices \(0,\ldots,6m-1\) in cyclic order. For each parity \(p\in\{0,1\}\), use the parametrization \(2j+p\), \(j\in\mathbb{Z}/(3m)\). Partition these \(3m\) vertices into triples indexed by \(0\leq r<m\):

\[
T_{p,r}=\{2r+p,\ 2(r+m)+p,\ 2(r+2m)+p\}.
\]

For each triple add a new hub adjacent exactly to its three vertices. Give the hub the opposite bipartition class to the triple. The hubs form an independent set \(D\), and every original cycle vertex has exactly one hub neighbour. All vertices have degree three, the graph is simple, bipartite, and connected, and its order is \(8m\).

There is no four-cycle. A four-cycle without a hub would lie in the original cycle, whose length is at least twelve. A four-cycle with precisely one hub would require two members of that hub's triple at distance two along the cycle, corresponding to consecutive parity indices modulo \(3m\); their cyclic separation is instead \(m\geq2\). A four-cycle with two hubs would require common neighbours of two distinct hubs, which are impossible because the triples partition \(W\). Independence of the hubs excludes any four-cycle with more hubs. Thus the girth is at least six. The residual graph is \(C_{6m}\), and Theorem 1 proves the desired bound of seven.

### 3.2. Residual cycles are not divisible by six

For an integer \(m\geq2\), start with disjoint cycles of lengths \(6m+2\) and \(6m+4\). For each of the two bipartition classes, concatenate the parity-index orders of the two cycles into one list of length \(6m+3\); the first segment has length \(3m+1\) and the second \(3m+2\). Index the concatenated list by \(0,\ldots,6m+2\). Partition it into triples

\[
\{r,\ r+2m+1,\ r+4m+2\},
\qquad 0\leq r<2m+1.
\]

As before, create one hub for each triple in each bipartition class, adjacent only to its three listed vertices and in the opposite class. The construction gives a simple cubic bipartite graph of order \(16m+8\) with efficient dominating set the hubs. A triple with \(r=0\) meets both cycles, so the graph is connected.

Any two indices in a triple which belong to the same cycle segment differ by \(2m+1\), because the larger possible difference exceeds either segment length. Their cyclic separation in the parity order is at least \(m\) in the first segment and at least \(m+1\) in the second. Therefore no such pair is consecutive in its parity order. The same four-cycle argument as in Section 3.1 applies, with both original cycle lengths exceeding four. The graph has girth at least six. Neither residual cycle length is divisible by six. Theorem 1 gives the bound of eight for this family; we do not conclude that seven colours are insufficient.

### 3.3. Nonplanarity of both families

A connected cubic bipartite graph has no bridge: if a bridge is removed, the component containing one endpoint has exactly one missing incidence on one side of its bipartition. Equality of the two degree sums of this component would require the integer \(3(|A|-|B|)\) to be \(1\) or \(-1\), a contradiction. Here \(A,B\) denote that component's two bipartition classes.

A connected simple bridgeless planar graph of girth at least six satisfies \(2|E|\geq6f\), where \(f\) is the number of faces; each face boundary contains a cycle and has length at least six. Euler's formula then gives \(|E|\leq3(|V|-2)/2\). This contradicts \(|E|=3|V|/2\) in a cubic graph. Both families are nonplanar.

These examples provide unbounded cubic subclasses outside the above strict maximum-average-degree and planar bounds. The first meets the seven-colour target of the original conjecture; the second exhibits the genuinely broader eight-colour hypothesis. They do not establish lower bounds on their chromatic indices other than those already implied by general arguments.

## 4. Reproducibility and scope

The companion `check.py` (Python 3 standard library) constructs both explicit families for \(2\leq m\leq12\). For each graph, it checks simplicity, cubicity, bipartiteness, connectivity, the efficient domination condition, absence of a four-cycle, and both conflict graph identities by independently testing conflicts in the whole graph. Deterministic graph-colouring search constructs colourings meeting the stated palette bounds, which are then checked against every conflicting edge pair in the original graph. The recorded output is `check.log`. These finite tests are regression checks of the constructions and proof identities; the proofs in Sections 2 and 3 hold for arbitrary admissible sizes and do not rely on the tests.

The contribution is the efficient-domination strong-colouring bound as a partial result on [1, Problem (5)], not Brooks' theorem, the established five-colour covering characterization, or the old cycle-plus-triangles result. Bounded targeted searches of scholarly sources and GitHub did not reveal the same efficient-domination bound; this is not a claim of absolute priority. This AI-assisted note has had independent internal mathematical checks, not external peer review. Neither the unrestricted seven-colour conjecture for bipartite subcubic graphs of girth at least six nor the stronger nonbipartite conjecture of [3] is resolved here.

## References

[1] R. J. Faudree, R. H. Schelp, A. Gyárfás and Zs. Tuza, The strong chromatic index of graphs, *Ars Combinatoria* **29B** (1990), 205--211. Author-hosted published scan: <https://users.renyi.hu/~gyarfas/Cikkek/52_FaudreeSchelpGyarfasTuza_TheStrongChromaticIindexOfGraphs.pdf>. Section 4, Problem (5), p. 211.

[2] A. Steger and M.-L. Yu, On induced matchings, *Discrete Mathematics* **120** (1993), 291--295. Publisher record: <https://www.sciencedirect.com/science/article/pii/0012365X9390590P>.

[3] B. Lužar, E. Mačajová, M. Škoviera and R. Soták, Strong edge colorings of graphs and the covers of Kneser graphs, arXiv:2101.04768v1 (2021), <https://arxiv.org/abs/2101.04768v1>. Conjecture 1.2, Theorem 2.2 and Section 5.

[4] D. W. Cranston, Strong edge-coloring of cubic bipartite graphs: A counterexample, *Discrete Applied Mathematics* **321** (2022), 258--260. <https://doi.org/10.1016/j.dam.2022.07.008>. Author version arXiv:2112.01443v4, <https://arxiv.org/abs/2112.01443v4>.

[5] D. W. Cranston, Coloring, list coloring, and painting squares of graphs (and other related problems), *Electronic Journal of Combinatorics*, Dynamic Survey #DS25, first published 2023, version 3 July 2026. <https://doi.org/10.37236/10898>. Conjecture 35(e).

[6] H. Hocquard, M. Montassier, A. Raspaud and P. Valicov, On strong edge-colouring of subcubic graphs, *Discrete Applied Mathematics* **161** (2013), 2467--2479. <https://doi.org/10.1016/j.dam.2013.05.021>. Author PDF <https://www.labri.fr/perso/hocquard/Files/strongC4C5.pdf>, Theorem 2 and Corollary 2.

[7] R. L. Brooks, On colouring the nodes of a network, *Proceedings of the Cambridge Philosophical Society* **37** (1941), 194--197. <https://doi.org/10.1017/S030500410002168X>.

[8] H. Fleischner and M. Stiebitz, A solution to a colouring problem of P. Erdős, *Discrete Mathematics* **101** (1992), 39--48. <https://doi.org/10.1016/0012-365X(92)90588-7>.
