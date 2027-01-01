---
title: "Two-label additive colorings of bipartite graphs with controlled high-degree vertices"
date: "1 January 2027"
---

## Abstract

The additive coloring conjecture of Czerwiński, Grytczuk and Żelazny asks whether the additive chromatic number of every graph is at most its chromatic number. We give two sufficient conditions for a bipartite graph to have an additive coloring using only the labels 1 and 2. The first is a condition on the degrees and adjacencies of vertices of degree at least three. It uses explicit consistently gluable labelings of the intervening paths of vertices of degree at most two. In particular, every bipartite graph in which the vertices of degree at least three form an independent set satisfies the conjecture; this includes mixed-length subdivisions of arbitrary graphs whenever the subdivided graph is bipartite. The same criterion covers the degree set \(\{1,2,D\}\), for any fixed \(D\ge4\), including the mixed degree-two/degree-four case. The second condition is that one of the bipartition classes has maximum degree at most three, with no restriction on degrees in the other class. We give direct proofs and reproducible finite regression tests.

**Status and scope.** This is an AI-assisted research note, subject to independent internal checks, not a peer-reviewed publication. The results are sufficient conditions for the original integer-valued additive coloring problem. They do not settle the general conjecture, arbitrary bipartite graphs, arbitrary bipartite graphs of maximum degree four, or even a uniform bound over all bipartite graphs. The earlier orientation bound, degree-comparison arguments, trees, cycles, regular and other known cases are credited below. The priority discussion is based on a bounded search of accessible sources, not a claim of absolute priority.

## 1. Background and statements

All graphs are finite, undirected and simple. For a vertex \(v\) of a graph \(G\), let \(N(v)\) be its open neighborhood and \(d(v)=|N(v)|\) its degree. An additive coloring (also called a lucky labeling) is a function \(f:V(G)\to\{1,2,\ldots\}\) for which the sums
\[
S_f(v)=\sum_{w\in N(v)}f(w)
\]
satisfy \(S_f(u)\ne S_f(v)\) at every edge \(uv\). The additive chromatic number \(\eta(G)\) is the least positive integer \(k\) for which such a coloring exists with values in \(\{1,\ldots,k\}\). The labels \(f(u)\) and \(f(v)\) themselves need not be different across an edge; the sums, rather than the labels, must form a proper coloring.

Czerwiński, Grytczuk and Żelazny [1] introduced this problem and conjectured \(\eta(G)\le\chi(G)\), where \(\chi(G)\) is the ordinary chromatic number. The author-attributed problem list of the 2009 Research Experiences for Graduate Students (REGS) [2, Conjecture 1] states this conjecture explicitly. Bartnicki et al. [3, Conjecture 12 in the linked arXiv version] also state it and note that even boundedness of \(\eta\) on bipartite graphs is unknown. The recent paper of Gossett [4, Conjecture 1 and the subsequent introduction] likewise records open the general question, including whether \(\eta\) is bounded by a function of \(\chi\). This note seeks further sufficient conditions on bipartite graphs, for which the conjectured bound on nonempty edge sets is two.

Several basic boundaries should be kept in mind.

- A graph is additively 1-colored if and only if the endpoints of every edge have different degrees; this is Severín [5, Observation 1].
- Severín's comparison condition [5, Lemma 1] gives the desired bound for a bipartite graph with parts \(A,B\) if \(d(a)<2d(b)\) at every edge \(ab\) with \(a\in A,b\in B\); label \(A\) by 2, \(B\) by 1. In particular, nonempty regular bipartite graphs satisfy the conjecture. The symmetric condition with the two parts exchanged is equally sufficient. More simply, for the two constant part labelings, the only potential equality is an edge with an exact degree ratio of two in the corresponding direction.
- The original algebraic result [1–2] gives a list bound of \(k+1\) for bipartite graphs admitting an orientation of maximum outdegree \(k\). This establishes the bound two for trees and, more generally, bipartite pseudoforests (every component has at most one cycle) by orientations of maximum outdegree one. It gives the bound three for planar bipartite graphs, as also recorded in [1–3]. A balanced orientation of an arbitrary finite graph, obtained by adding edges to pair odd-degree vertices and orienting Euler tours, has outdegree at most \(\lceil\Delta/2\rceil\), where \(\Delta\) is its original maximum degree. Thus the corresponding bipartite list bound \(\lceil\Delta/2\rceil+1\) is already a consequence of the old result; we do not claim it here.
- Severín [5, Sections 2–5] treats complete multipartite graphs, split graphs, joins with a clique, and several other families. For general graphs, the consecutive-integer-list theorem of Koutsoutis and Koutsoutis [6, Theorem 2.1] gives \(\eta(G)\le\Delta(G)+1\). Gossett's [4] current result on proper additive edge colorings of regular graphs concerns their line graphs. None of these statements gives the two-labeling claimed here for the entire structural classes below.

We are interested in the following conditions. The statements apply componentwise; isolated vertices and edgeless graphs cause no difficulty.

**Theorem 1 (high-degree criterion).** Let \(G\) be bipartite, with a bipartition \(A,B\). Put
\[
H=\{v\in V(G):d(v)\ge3\},\qquad h(v)=|N(v)\cap H|.
\]
Suppose that

1. for every edge \(ab\) with \(a\in A\cap H\), \(b\in B\cap H\),
   \[
   2d(a)\ne 2d(b)-h(b);
   \qquad (1)
   \]
2. for every \(b\in B\cap H\) having at least one neighbor outside \(H\),
   \[
   2d(b)-h(b)>4.
   \qquad (2)
   \]

Then \(\eta(G)\le2\). The two parts may be exchanged independently in each component before checking these conditions.

The conditions involve only degrees and the incidences among the high-degree vertices. For example:

**Corollary 1.** If the vertices of degree at least three of a bipartite graph form an independent set, then \(\eta(G)\le2\). In particular, take any finite simple graph and replace each edge by a path of length at least two, allowing the lengths to vary from edge to edge. If the resulting graph is bipartite, then it has an additive coloring with labels 1 and 2.

**Corollary 2.** Let \(D\ge4\) be an integer. If all positive degrees of a bipartite graph belong to \(\{1,2,D\}\), then \(\eta(G)\le2\).

**Theorem 2 (bounded degree on one side).** If \(G\) is bipartite with parts \(A,B\) and \(d(b)\le3\) for every \(b\in B\), then \(\eta(G)\le2\), without any bound on the degrees of vertices of \(A\).

Theorems 1 and 2 need not be used together. Their proofs are explicit, with only binary choices of labels. For graphs with an edge, the upper bound two means that the conjectural inequality holds; the result need not be an equality if a graph is already additively 1-colored.

## 2. Proof of the high-degree criterion

### 2.1. High vertices and the low chains

Assume first that a connected component contains at least one vertex of \(H\). Call its vertices in \(H\) high and its other vertices low. Assign
\[
f(a)=1\quad(a\in A\cap H),\qquad
f(b)=2\quad(b\in B\cap H).
\]
We will label the low vertices so that every low vertex adjacent to a high vertex is assigned the label 2, and so that every edge between low vertices has unequal neighborhood sums. Once this is done, the sums at high vertices will be
\[
 S_f(a)=2d(a)\quad(a\in A\cap H),
 \qquad S_f(b)=2d(b)-h(b)\quad(b\in B\cap H).
 \qquad (3)
\]
Indeed, each high vertex in \(A\) has a neighbor of label 2 at every incident edge, whether that neighbor is high or low. A high vertex in \(B\) has \(h(b)\) high neighbors in \(A\) of label 1, and \(d(b)-h(b)\) low neighbors of label 2.

Every low vertex has degree at most two and hence a sum at most four, regardless of how the labels 1 and 2 are assigned. Condition (1) makes the sums at adjacent high vertices unequal. A high vertex \(a\in A\) always has \(S_f(a)\ge6\). Condition (2) gives \(S_f(b)\ge5\) for a high vertex \(b\in B\) having low neighbors. Thus the sums are automatically unequal at edges between high and low vertices. It remains to assign the low labels consistently so that edges between them are also satisfied.

Remove the high vertices temporarily and consider the components of the graph induced by the low vertices. Their maximum degree is at most two. In a connected component of the original graph containing a high vertex, no such component can be a cycle: every vertex on that cycle would already have degree two and no edge to a high vertex, so the cycle would be an entire connected component of the original graph. Every component of the low induced graph is therefore a path (including a one-vertex path).

Each end of a nontrivial low path can have at most one additional edge to a high vertex, and no internal vertex can have such an edge. A singleton component may have one or two such additional incident edges. Because the original component is connected and contains \(H\), each low path has at least one attachment to a high vertex. Precisely one of the following descriptions holds after adjoining those attachment edges and their high endpoints:

- a chain \((v_0,\ldots,v_\ell)\) between two high vertices, with all internal vertices low of degree two, and length \(\ell\ge2\);
- a chain \((v_0,\ldots,v_\ell)\) from a high vertex to a leaf, with all internal vertices low of degree two, and length \(\ell\ge1\).

The high endpoints in the first description may coincide, in which case the chain is a cycle through that high vertex. In a simple graph it has length at least three, and bipartiteness makes it even. The low internal vertices are still distinct. These chain descriptions account for all low vertices in components meeting \(H\); the chains have disjoint sets of low vertices and may intersect only at their high endpoints. Thus independent compatible labelings of these chains will give a global labeling. The edges directly between high vertices have already been accounted for by (1).

### 2.2. Chains between high vertices

Write the length of the chain as \(\ell\), and abbreviate \(f(v_i)\) by \(f_i\). Its low internal vertices have precisely the two chain neighbors, so
\[
S_f(v_i)=f_{i-1}+f_{i+1}\quad(1\le i<\ell).
\qquad (4)
\]
We only need to check these neighboring low sums and ensure that \(f_1=f_{\ell-1}=2\) at both high attachments. The high sums will be separated by (1)–(3).

**Even chain length.** If \(\ell\) is even, the high endpoints lie in the same bipartition class and therefore have the same prescribed label \(c\in\{1,2\}\), even when they coincide. Set \(f_0=f_\ell=c\), and at low internal positions put
\[
 f_i=\begin{cases}
 2,&i\text{ odd},\\
 1,&i\text{ even}.
 \end{cases}
\qquad(1\le i<\ell).
\qquad (5)
\]
If \(\ell=2\), the only internal vertex has sum \(2c\le4\); there is no low-low edge to check. Otherwise \(\ell\ge4\). Every even internal position has two odd internal neighbors and has sum 4. Every odd internal position has sum 2 if both neighbors are low, and sum \(c+1\le3\) if a neighbor is high. This verifies all edges between consecutive low positions, which alternate between a sum of 4 and a sum at most 3. Both high attachments have label 2. A returning chain, with the same high endpoint twice, obeys exactly the same rule; the two low neighbors of that high vertex are distinct in a simple graph.

**Odd chain length.** If \(\ell\) is odd, orient the chain from its high endpoint in \(A\) to its high endpoint in \(B\). Its endpoints then have prescribed labels \(f_0=1\), \(f_\ell=2\). Here \(\ell\ge3\), since the chain has at least one low internal vertex. Use the alternating pattern (5) at internal positions, except change the last even internal position to 2:
\[
f_{\ell-1}=2.
\qquad (6)
\]
Thus the first and last attachment labels are both 2. For \(\ell=3\), the full sequence is \((1,2,2,2)\). The two internal sums are 3 and 4 by (4), so their edge is satisfied.

For \(\ell\ge5\), every even internal position has sum 4, including the changed position \(\ell-1\) whose neighbors are the odd position \(\ell-2\) of label 2 and the high endpoint of label 2. Every odd internal position before \(\ell-2\) has sum 2, since its two neighbors have label 1 (allowing \(v_0\), of label 1). The odd position \(\ell-2\) instead has sum \(1+2=3\). Hence all consecutive low sums differ. This checks every odd chain length.

### 2.3. Chains from a high vertex to a leaf

Let \(v_0\) be high, of prescribed label \(c\in\{1,2\}\), and \(v_\ell\) be a leaf. Give the leaf label 2. Give the low internal vertices \(v_i\) for \(1\le i<\ell\) the alternating pattern (5). In particular, if \(\ell=1\), the high attachment is itself the leaf and has label 2. In this direct case there is no low-low edge. Otherwise the first internal vertex has label 2 as required. A low internal vertex has the two-neighbor sum (4), while the leaf has the sum
\[
 S_f(v_\ell)=f_{\ell-1}.
\qquad (7)
\]

If \(\ell=2\), the three labels are \((c,2,2)\). The single internal vertex has sum \(c+2\ge3\), whereas the leaf has sum 2. Their edge is satisfied.

If \(\ell\ge4\) is even, then the terminal leaf, at the even position \(\ell\), has label 2 instead of the label 1 used at even internal positions. The last internal (odd) position has sum \(1+2=3\), whereas the leaf has sum 2. Other odd internal positions have sums at most 3 (including \(v_1\), with sum \(c+1\le3\)), and every even internal position has sum 4. Thus every edge between low vertices is satisfied.

If \(\ell\ge3\) is odd, the leaf has label 2 as in the alternating pattern for its parity. The last internal (even) position has sum 4 and the leaf has sum 1. Other even internal positions also have sum 4, and odd internal positions have sum at most 3. Again every low-low edge is satisfied. This includes the short length \(\ell=3\).

The neighboring low sums in all these cases are distinct by the explicit formulas, and all low labels adjacent to high vertices are 2.

### 2.4. Completing the proof

Apply these rules separately on every chain. Their only shared vertices can be high endpoints, whose labels were all prescribed in Section 2.1. Each chain uses label 2 at every high attachment. It follows from the description of the low components that this defines the labels of all low vertices consistently, and gives exactly (3) for all high vertices. All low-low edges are satisfied by Sections 2.2–2.3, all high-low edges by the bound on low sums and hypothesis (2), and all high-high edges by hypothesis (1).

Any component with no high vertex has maximum degree at most two. It is an isolated vertex, a path, or an even cycle. The bound two in these cases already follows from the old orientation result [1–2] (alternatively use the proof of Theorem 2 below), and an isolated vertex can be given label 1. Labeling separate components independently therefore proves Theorem 1.

### 2.5. Consequences and limits of the scope

If \(H\) is independent, then (1) is empty and \(h(b)=0\) for every high vertex \(b\). In particular \(2d(b)\ge6\), so (2) holds. Corollary 1 follows. If each original edge is replaced by a path of length at least two, any high vertices of the resulting graph are among the original vertices; no two of them are adjacent. In the bipartite case the independent-high condition applies. The edge lengths need not have the same parity, provided the resulting graph is bipartite. In particular, the construction is not limited to a single uniform subdivision operation.

For Corollary 2, every high vertex has degree \(D\). If \(a,b\) are adjacent high vertices, then \(h(b)\ge1\), giving \(2d(b)-h(b)<2D=2d(a)\). If a high \(b\) has a low neighbor, \(h(b)\le D-1\), so \(2d(b)-h(b)\ge D+1\ge5\). Thus (1) and (2) both hold. This covers graphs where degree one may also occur and where degree-two/degree-four adjacencies appear in both directions of the chosen bipartition. For the special two-degree set \(\{2,D\}\) with \(D\ne4\), a simpler constant-partition labeling already suffices because no relevant degree ratio is exactly two; we do not claim that subcase as a new difficult instance. The criterion (1)–(2) also permits genuinely different high degrees when the specified high-degree comparisons hold. For example it suffices that on each high-high edge \(ab\), \(d(a)\ge d(b)\), and that each high \(b\) adjacent to a low vertex has degree at least four; branch-independent graphs use neither restriction on high-high edges nor a minimum high degree of four.

A concrete illustration outside both orientations of the old degree-comparison hypothesis is obtained from \(K_{4,4}\) by replacing every edge by a path of odd length at least three (for instance length three, with one path of length five). The result is bipartite, with all original degree-four vertices pairwise nonadjacent, and with degree-two internal vertices. Each side contains degree-four vertices adjacent to degree-two vertices of the other side. Thus neither constant part-labeling separates all the sums: for one orientation of labels one direction of the degree-four/degree-two edges gives equal sums, and exchanging the assignments merely switches which direction causes equality. In particular, neither orientation of the strict sufficient ratio in [5, Lemma 1] applies. Yet the present construction gives a two-labeling.

This example is not required for the proof, and no claim is made that the degree-comparison lemma is the only prior sufficient condition. Simple even subdivisions with all original vertices on one side are often already covered by the older comparison or by other elementary observations. The strength here is a single explicit criterion across arbitrary mixed chains with high vertices on either side. We do not infer the conjecture for all graphs of maximum degree four, since (1) or (2) can fail for such graphs.

## 3. Proof when one side has maximum degree three

We now prove Theorem 2 independently of the high-degree conditions. Let \(A,B\) be the bipartition with \(d(b)\le3\) for each \(b\in B\).

Assign label 2 to **every** vertex of \(B\). Assign label 1 to every vertex of \(A\), except that a leaf of \(A\) whose unique neighbor has degree two is assigned label 2 instead. This exception is well-defined and changes only the sum at that unique neighbor. Each \(a\in A\) has the sum
\[
S_f(a)=2d(a),
\]
which is even and independent of its own label. For each \(b\in B\), distinguish its positive degree.

- If \(d(b)=1\), its sole neighbor has label 1: the exception applies only to leaves with a degree-two neighbor. Hence \(S_f(b)=1\), different from its neighbor's positive even sum.
- If \(d(b)=3\), none of its neighbors can be a leaf to which the exception applies, since a leaf adjacent to \(b\) has degree-three neighbor. All its neighbors have label 1 and thus \(S_f(b)=3\), again different from the even sums at its neighbors.
- If \(d(b)=2\), write \(j\in\{0,1,2\}\) for the number of its neighbors that are leaves in \(A\). In this case precisely those leaf neighbors have label 2, and
  \[
  S_f(b)=2+j.
  \]
  If \(j=0\), both neighbors have degree at least two and sums at least four, different from 2. If \(j=1\), the sum 3 is odd, and if \(j=2\), the sum 4 is different from the sum 2 of both its leaf neighbors.

Isolated vertices have no incident edges to check. Every edge has an endpoint in \(B\) of one of these positive degrees, so the three cases prove the desired inequalities at all edges. The labels are in \(\{1,2\}\), proving Theorem 2.

When all nonisolated vertices of \(A\) have degree at least two, the older strict degree-comparison condition, with parts appropriately exchanged, already proves the bound because \(d(b)\le3<2d(a)\). The argument here handles the unrestricted degrees in \(A\), including leaves. In particular, it contains the subcubic bipartite case with leaves, without relying on its maximum degree on the other part.

## 4. Reproducibility and prior work

The accompanying `verify.py` implements exactly the two constructions. It tests the internal and endpoint sum formulas on both types of chains for several finite lengths, including the shortest cases. It also implements the graph-level high-degree labeling, treating components consisting only of degree-at-most-two vertices using the elementary one-side construction; the code traverses each low chain once, including those returning to the same high vertex. The graph-level checks compare actual sums across every edge, not just the high-degree formulas. Finally the program enumerates a finite collection of bipartite graphs and checks every graph satisfying each hypothesis, and tests finite deterministically generated examples with mixed subdivisions and larger degrees. The transcript `verification.txt` is a record of those regression tests. None of these computations substitutes for a proof of an infinite class; every chain length and every eligible graph is covered by the preceding arguments.

To reproduce the finite checks in the source directory, run

```sh
python3 -B verify.py
```

The source only requires Python's standard library.

For priority, the original integer conjecture and the orientation method are in [1–3]. We explicitly use the definition and deduct the earlier exact-degree and ratio observation from [5]; the bound for trees, bipartite pseudoforests (including even cycles), regular graphs, complete multipartite graphs, and the prior list bound are not new here. The current general consecutive-list/degree bound [6] is a different estimate; the class of graphs in Theorems 1 and 2 has no uniform bound on maximum degree.

We distinguish the original neighbor-sum notion from variants in which one adds the degree to the sum, demands a proper coloring from the labels themselves, sums edge labels, requests arbitrary lists, or uses a finite Abelian group instead of the positive integers. For instance, [3, Section 5] describes obstructions to additive colorings over finite groups of size equal to the chromatic number. They do not give counterexamples to the original integer conjecture. The group variant's modulo-\(\chi(G)+1\) conjecture is also explicitly separate in [3, Conjecture 13].

The bounded scholarly search for these specific path-based and asymmetric degree criteria found references to special graph families, the previously known degree comparisons, and several subdivision-labeling results for different definitions (particularly degree-added and edge variants). No matching general statement of the high-degree criterion with arbitrary chain lengths was located in that search. This does not establish an absolute priority claim. The contribution here is the explicit sufficient conditions and their proofs, not additional claims about unrelated variants or the unresolved full conjecture.

## References

[1] Sebastian Czerwiński, Jarosław Grytczuk and Wiktor Żelazny, *Lucky labelings of graphs*, Information Processing Letters **109** (2009), no. 18, 1078–1081. DOI: [10.1016/j.ipl.2009.05.011](https://doi.org/10.1016/j.ipl.2009.05.011). [Original publisher abstract](https://www.sciencedirect.com/science/article/pii/S0020019009002117) and [coauthor conference abstract](https://2pcc.tcs.uj.edu.pl/abstracts/Zelazny.pdf) record the defining notion and bipartite orientation bound.

[2] Douglas B. West, *Proper Weightings and Lucky Labelings*, REGS 2009, [author-attributed problem list](https://dwest.web.illinois.edu/regs/lucklab.html), Conjecture 1 and explanatory comments. The conjecture is attributed there to Czerwiński, Grytczuk and Żelazny.

[3] Tomasz Bartnicki, Bartłomiej Bosek, Sebastian Czerwiński, Jarosław Grytczuk, Grzegorz Matecki and Wiktor Żelazny, *Additive colorings of planar graphs*, Graphs and Combinatorics **30** (2014), 1087–1098. DOI: [10.1007/s00373-013-1331-y](https://doi.org/10.1007/s00373-013-1331-y). [arXiv:1202.0667v2](https://arxiv.org/pdf/1202.0667v2), especially the opening discussion, Theorem 5 (bipartite orientation/list bound), Section 5 (finite groups) and Conjectures 12–13 (numbering in that arXiv version).

[4] Ian Gossett, *Proper additive edge colorings of regular graphs*, Discrete Mathematics **350** (2027), no. 3, article 115527 (DOI assigned 2026). DOI: [10.1016/j.disc.2026.115527](https://doi.org/10.1016/j.disc.2026.115527). [Publisher introduction](https://www.sciencedirect.com/science/article/abs/pii/S0012365X26005510), Conjecture 1 and discussion of the lack of a known general chromatic-number bound. See also [arXiv:2605.27624](https://arxiv.org/abs/2605.27624).

[5] Daniel Severín, *On the additive chromatic number of several families of graphs*, Information Processing Letters **158** (2020), article 105937. DOI: [10.1016/j.ipl.2020.105937](https://doi.org/10.1016/j.ipl.2020.105937). [arXiv:1602.07675v3](https://arxiv.org/pdf/1602.07675v3), Section 2, Observation 1, Lemma 1 and Corollary 1, and the further family results.

[6] Alex Koutsoutis and Joseph Koutsoutis, *An elementary proof of a tight \(\Delta+1\) bound for the additive chromatic number*, [arXiv:2610.30174v1](https://arxiv.org/pdf/2610.30174v1), 19 October 2026, Theorem 2.1 and Corollary 2.2.
