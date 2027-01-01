---
title: "A counterexample to the stated equality characterization in Soroko's Theorem 4.3(3)"
subtitle: "An explicit pair of rank-three free subgroups and the component-connectivity criterion"
author: "AI-assisted research note with independent internal mathematical checks"
date: "2027-01-01"
---

## Abstract

In the publicly available author version of Soroko's 2020 paper *Realizable ranks of joins and intersections of subgroups in free groups*, Theorem 4.3(3) bounds twice the reduced rank of a topological pushout by the number of connected components of a Dicks graph. The theorem also characterizes equality using cycles in the union of three Dicks subgraphs. We give two explicit folded rank-three core graphs for which the bound is attained, but a four-cycle of that union is not contained in any one of those three subgraphs. This disproves the stated equality characterization. The inequality remains valid, and the correct quotient-level characterization, already provided by the component-connectivity argument and Proposition 5.1 of the source, is recalled with a short rank proof. This does not refute Soroko's rank-realizability Conjecture 1.3 or establish a counterexample to any of the source's other theorems.

## 1. The statement at issue

We use the notation of I. Soroko [1], arXiv:1901.04463v3, Sections 2 and 4. In the author's publicly available PDF, Theorem 4.3(3) appears on page 16. The theorem asserts the inequality
\[
c(\Omega_{abc})\geq 2\operatorname{rr}(\mathcal T),\qquad
\operatorname{rr}(G)=\max(0,\operatorname{rk}(G)-1),
\tag{1}
\]
where \(c\) denotes the number of connected components, \(\mathcal T\) is the topological pushout of the core graphs, and \(\Omega_{abc}\) is the three-way Dicks intersection graph. The additional equality clause says that equality occurs precisely when each cycle in
\[
\Omega=\Omega_{ab}\cup\Omega_{ac}\cup\Omega_{bc}
\]
is contained in one of the three subgraphs \(\Omega_{ab},\Omega_{ac},\Omega_{bc}\).

Our counterexample is to the implication from equality in (1) to this assertion about cycles of \(\Omega\). The author's accessible PDF and the arXiv v3 theorem have the same clause. The bibliographic record of the journal article is Int. J. Algebra Comput. **30** (2020), no. 3, 625–666, DOI [10.1142/S0218196720500149](https://doi.org/10.1142/S0218196720500149). We use the accessible author sources for the exact statement; the separate publisher-typeset text was not accessible in our check.

## 2. Two core graphs and their intersection

Let \(X\) be the theta graph with vertices \(u,v\) and three oriented edges \(a,b,c\) from \(u\) to \(v\). Put \(F=\pi_1(X,u)\), a free group of rank two. As in [1, Section 2], a connected folded graph immersed in \(X\), based above \(u\), describes a subgroup of \(F\). A graph is folded here if at each vertex there is at most one incident edge of each label. All our graphs have no vertices of valence one, so they are in the normalized situation of [1, Remark 2.3].

Use distinct vertex names \(h_0,\ldots,h_7\) for the first graph and \(k_0,\ldots,k_5\) for the second. The vertices mapping to \(u\) are \(h_0,h_1,h_2,h_3\) and \(k_0,k_1,k_2\); the remaining vertices map to \(v\). The following table lists **all** edges, oriented from the first part to the second. In each cell \(ij\) denotes an edge from the vertex with index \(i\) to the vertex with index \(j\) in that graph; the subscripts are single digits.

| Label | \(\Gamma_H\) | \(\Gamma_K\) |
|:---:|:---|:---|
| \(a\) | \(25,\ 17,\ 36\) | \(03,\ 24\) |
| \(b\) | \(25,\ 14,\ 36,\ 07\) | \(14,\ 05,\ 23\) |
| \(c\) | \(16,\ 27,\ 04\) | \(13,\ 04,\ 25\) |

The basepoints are \(h_0,k_0\). These graphs are connected. For the first graph, the edges with index pairs 07, 04, 17, 27, 16, 25, 36 form a spanning tree. For the second, 03, 05, 04, 13, 23 form a spanning tree. The degrees of \(\Gamma_H\) in index order are \((2,3,3,2,2,2,3,3)\), and those of \(\Gamma_K\) are \((3,2,3,3,3,2)\). Each color forms a matching, so both graphs are folded immersions into \(X\) with no dangling trees. Their ranks are \(10-8+1=3\) and \(8-6+1=3\), respectively. Thus the subgroup images \(H,K\leq F\) have rank three.

The pullback over \(X\) has \(4\cdot3+4\cdot3=24\) vertices (pairs of vertices mapping to the same vertex of \(X\)) and \(3\cdot2+4\cdot3+3\cdot3=27\) edges. An edge of label \(d\in\{a,b,c\}\) is a pair of \(d\)-edges from the displayed table. The two leaf vertices of this pullback are \((h_3,k_1)\) and \((h_5,k_5)\), whose incident edges have label \(b\) and other endpoints \((h_6,k_4)\) and \((h_2,k_0)\), respectively. Removing these vertices and edges leaves the following exact graph. We abbreviate a pair \((h_i,k_j)\) by \(ij\), and a product edge \(ij\to pq\) has the indicated label.

| Label | Retained edges in the product |
|:---:|:---|
| \(a\) | \(10\to73,\ 12\to74,\ 20\to53,\ 22\to54,\ 30\to63,\ 32\to64\) |
| \(b\) | \(00\to75,\ 01\to74,\ 02\to73,\ 10\to45,\ 11\to44,\ 12\to43,\ 21\to54,\ 22\to53,\ 30\to65,\ 32\to63\) |
| \(c\) | \(00\to44,\ 01\to43,\ 02\to45,\ 10\to64,\ 11\to63,\ 12\to65,\ 20\to74,\ 21\to73,\ 22\to75\) |

For clarity, the distance layers from the basepoint \(00\) in this graph are
\[
\begin{array}{c|l}
0&00\\
1&44,\ 75\\
2&11,\ 22\\
3&53,\ 54,\ 63\\
4&20,\ 21,\ 30,\ 32\\
5&64,\ 65,\ 73,\ 74\\
6&01,\ 02,\ 10,\ 12\\
7&43,\ 45 .
\end{array}
\]
This accounts for all 22 retained vertices; each has degree at least two by the edge table. Both deleted leaves are attached to this connected graph. Hence the entire pullback was connected and this is its based core, containing \(00\). By the usual pullback description of free subgroup intersections [1, Section 2.3], it is precisely \(\Gamma_{H\cap K}\). In particular \(\operatorname{rk}(H\cap K)=25-22+1=4\).

## 3. The actual Dicks graphs and pushout

In the Dicks vertex graph \(\Omega_u\) a vertex originating from \(\Gamma_H\) is adjacent to a vertex originating from \(\Gamma_K\) when their pair is a vertex of the intersection core over \(u\). Similarly \(\Omega_v\) uses the other side of the theta graph. For such an edge \(h_i k_j\), write its **label set** for the set of labels incident at the corresponding pair vertex of the intersection core. This is either a two-element set or \(\{a,b,c\}\). Then \(\Omega_{ab}\) contains an edge precisely when its label set contains \(a,b\), and similarly for the other petals and the center \(\Omega_{abc}\); the vertex sets of the petals consist of vertices of the original core graphs incident to both named labels, as in [1, Section 4.1].

Here are the two Dicks vertex graphs in full, encoded as rectangular matrices of label sets. A dash means that the pair is absent.

| \(\Omega_u\) | \(k_0\) | \(k_1\) | \(k_2\) |
|:---:|:---:|:---:|:---:|
| \(h_0\) | \(bc\) | \(bc\) | \(bc\) |
| \(h_1\) | \(abc\) | \(bc\) | \(abc\) |
| \(h_2\) | \(ac\) | \(bc\) | \(abc\) |
| \(h_3\) | \(ab\) | – | \(ab\) |

| \(\Omega_v\) | \(k_3\) | \(k_4\) | \(k_5\) |
|:---:|:---:|:---:|:---:|
| \(h_4\) | \(bc\) | \(bc\) | \(bc\) |
| \(h_5\) | \(ab\) | \(ab\) | – |
| \(h_6\) | \(abc\) | \(ac\) | \(bc\) |
| \(h_7\) | \(abc\) | \(abc\) | \(bc\) |

The vertex set of \(\Omega_{abc}\) consists of all the trivalent vertices of the input graphs:
\[
\{h_1,h_2,h_6,h_7\}\sqcup\{k_0,k_2,k_3,k_4\}.
\]
The six center edges can be read from the two matrices. They form exactly the two paths
\[
k_0-h_1-k_2-h_2,\qquad h_6-k_3-h_7-k_4 .
\]
Thus \(c(\Omega_{abc})=2\).

The two graphs \(\Omega_u,\Omega_v\) are both connected, so the topological pushout \(\mathcal T\) has precisely two vertices by the defining equivalence relation [1, Section 2.4 and Proposition 4.2]. To count its edges of a given label \(d\), consider the graph \(\Omega_{u,d}\) of the origins of input edges of that label, with an adjacency when their two edges project from one retained product edge. Its vertices correspond bijectively to the input edges of label \(d\), since each input graph is folded. The connected components are their quotient edge classes in \(\mathcal T\). For \(a\), this origin graph is complete bipartite on \(\{h_1,h_2,h_3\}\) and \(\{k_0,k_2\}\). For \(b\), its first two rows \(h_0,h_1\) contain all three \(k_0,k_1,k_2\), and every other row meets these columns. For \(c\), it is complete bipartite on \(\{h_0,h_1,h_2\}\) and \(\{k_0,k_1,k_2\}\). Therefore there is exactly one edge class for each label. Consequently \(\mathcal T\) has the two vertices and three labeled edges of \(X\) itself. It is already folded and stemless, so the further folding to \(\Gamma_{H\vee K}\) changes nothing; \(\operatorname{rk}(H\vee K)=2\). In particular
\[
c(\Omega_{abc})=2=2(3-2)=2\operatorname{rr}(\mathcal T).
\tag{2}
\]

Nevertheless in \(\Omega_u\) the simple four-cycle
\[
h_2-k_0-h_0-k_2-h_2
\]
has successive edge label sets \(ac,bc,bc,abc\). Their intersection is \(\{c\}\), not a two-element label set. Equivalently, one edge belongs to \(\Omega_{ac}\) but not \(\Omega_{bc}\), and another belongs to \(\Omega_{bc}\) but not \(\Omega_{ac}\); neither of these edges belongs to \(\Omega_{ab}\). No single petal contains the entire cycle. Together with (2), this disproves the stated equality characterization.

This example is not a counterexample to (1). The rank tuple is \((\operatorname{rk}H,\operatorname{rk}K,\operatorname{rk}(H\vee K),\operatorname{rk}(H\cap K))=(3,3,2,4)\), which is within the region in [1, Conjecture 1.3]. We make no claim here about that conjecture or the validity of other conclusions of [1].

## 4. The quotient-level equality criterion

The component-connectivity graph (CCG) \(\Lambda\) used in [1, proof of Theorem 4.3 and Section 5] gives a correct equality criterion. We recall it and its short graphic-rank proof to distinguish the issue precisely from the valid inequality (1).

In the normalized Dicks setup, let \(B=\Omega_{abc}\), and call the three subgraphs \(\Omega_{ab},\Omega_{ac},\Omega_{bc}\) the petals \(P_1,P_2,P_3\), respectively. Their pairwise intersections are \(B\). The vertices of \(\Lambda\) correspond to the connected components of \(B\). Join two distinct such components by a color-\(j\) edge if there exists a path in \(P_j\) between them with no other vertices of \(B\) along its interior. Up to one edge of each color is retained for a given pair. This is Soroko's CCG.

Let \(n_0=c(B)\), and let \(c_{ij}\) denote the number of components of the spanning subgraph of \(\Lambda\) using colors \(i,j\). Let \(c_\Lambda\) denote the number for all three colors. We have
\[
2\operatorname{rr}(\mathcal T)=c_{12}+c_{13}+c_{23}-2c_\Lambda.
\tag{3}
\]
Indeed, a component of a union of petals meeting \(B\) corresponds to the component of the appropriate subgraph of \(\Lambda\), by breaking a path at its visits to \(B\). Paths change petals only at vertices of \(B\), and distinct visits within one connected component of \(B\) are equivalent for connectivity. Every vertex outside \(B\) belongs to exactly one petal, so a component of a pair-petal union that does not meet \(B\) is a whole component of \(\Omega\) lying in a single petal. It belongs to exactly two of the three pair unions. Such components cancel when the sum of the component counts of the three pair unions is reduced by twice the component count of \(\Omega\). By [1, Proposition 4.2], this difference is \(2|E(\mathcal T)|-2|V(\mathcal T)|\), which is \(2\operatorname{rr}(\mathcal T)\) in the connected, normalized setup. This proves (3).

For a graph on the \(n_0\) vertices of \(\Lambda\), use graphic rank \(r=n_0-c_\Lambda\), and similarly \(r_{ij}=n_0-c_{ij}\) for the two-color subgraphs. The difference between the two sides of (1) is, by (3),
\[
n_0-2\operatorname{rr}(\mathcal T)=r_{12}+r_{13}+r_{23}-2r.
\tag{4}
\]
Choose a spanning forest \(Q\) of \(\Lambda\). Every edge of \(Q\) occurs in exactly two of its two-color subforests. Their rank sum is \(2|E(Q)|=2r\). Adding the other edges can only increase these ranks, proving (1).

Moreover, suppose a nonforest edge of color \(j\) has a fundamental cycle whose forest path contains an edge of a different color \(l\). In the two-color subforest containing color \(j\) but omitting color \(l\), the endpoints of the nonforest edge are disconnected, because the unique path in \(Q\) between them uses color \(l\). Adding that edge increases the corresponding rank. Hence equality in (4) rules out such a fundamental cycle. Conversely, if every fundamental cycle is monochromatic, every nonforest edge has a path only of its own color in \(Q\); it cannot increase either of the two-color ranks containing its color. Equality follows. Every simple cycle in a finite multigraph is a sum over \(\mathbb F_2\) of fundamental cycles. If the latter are monochromatic, the restriction of any cycle to each color is an even-degree subgraph; a nonempty proper subset of the edges of a simple cycle cannot have even degrees. Thus all simple cycles are monochromatic, including length-two cycles from different-colored parallel edges. In the opposite direction this implies the same condition on fundamental cycles.

We have therefore recovered the correct criterion
\[
c(\Omega_{abc})=2\operatorname{rr}(\mathcal T)
\quad\Longleftrightarrow\quad
\text{every cycle of the CCG \(\Lambda\) is monochromatic}.
\tag{5}
\]
This is the quotient-level statement already supplied by the component-connectivity argument and Proposition 5.1 of [1]; it is not claimed as a new inequality or new theorem. In our counterexample, the CCG consists of two isolated vertices, one for each path in the center. There can be no path between them because they are on opposite sides \(u,v\). Its cycle condition is vacuous. The mixed four-cycle in \(\Omega_u\) is lost on passing to the CCG. In particular the equality criterion in \(\Lambda\) cannot simply be promoted to the cycle condition on \(\Omega\) stated in Theorem 4.3(3).

The accompanying exact checker reconstructs the labeled folded graphs, the based pullback and its trimmed core, both Dicks matrices, the center and pushout equivalence classes, and the mixed cycle. It also checks the graphic-rank/cycle equivalence on a small family of three-colored multigraphs as a finite regression, not as the proof of (5).

## Reference

[1] I. Soroko, *Realizable ranks of joins and intersections of subgroups in free groups*, International Journal of Algebra and Computation **30** (2020), no. 3, 625–666. DOI [10.1142/S0218196720500149](https://doi.org/10.1142/S0218196720500149). [arXiv:1901.04463v3](https://arxiv.org/abs/1901.04463v3), [author PDF](https://ignatsoroko.com/assets/publications/realizable.pdf), especially Remark 2.3, Sections 2.3–2.4, Propositions 4.1–4.2, Theorem 4.3(3) and Proposition 5.1.

*Research status:* AI-assisted and internally independently checked. This is a correction to the stated equality clause in the accessible author version of [1], not an announced external erratum, peer-reviewed publication, or claim of absolute priority. No other theorem or open conjecture in [1] is asserted false by this example.
