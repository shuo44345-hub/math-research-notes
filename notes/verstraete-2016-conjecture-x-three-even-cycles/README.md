---
title: "A nine-halves edge bound for three consecutive even cycle lengths"
date: "2027-01-01"
---

## Abstract

For every finite simple graph \(G\) of order \(n\geq1\) with no three cycles of consecutive even lengths, we prove

\[
 e(G)\leq
 \max\left\{\left\lfloor\frac{7(n-1)}2\right\rfloor,
              \left\lfloor\frac{9(n-1)}2-15\right\rfloor\right\}.
 \tag{1}
\]

In particular, the asymptotic coefficient \(6\) in Lin's general bound for three consecutive even lengths is reduced to \(9/2\). Our main structural assertion is that every 2-connected graph on at least eight vertices with minimum degree at least five and with no adjacent vertices both of degree five has three consecutive even cycle lengths. We also show that for any \(k\geq3\) for which the sharp conjecture remains unresolved, a smallest counterexample would be 3-connected with minimum degree at least \(k+1\), and its vertices of degree \(k+1\) would be independent. The proof uses rooted path theorems and a finite collection of small configurations in an arbitrary host graph. Exact finite path-length certificates and a companion checker are included.

## 1. Scope and notation

Verstraëte's Conjecture X [1, Section 1.4.1, p. 9 of the author's manuscript] proposes the edge bound \((2k+1)(n-1)/2\) for an \(n\)-vertex graph containing no \(k\) cycles of consecutive even lengths, with equality only in the clique-block construction. We use the ordinary convention: a cycle has at least three edges; the even lengths under consideration are \(2a,2a+2,\ldots,2a+2(k-1)\), with \(a\geq2\). Cycles or paths in a family need not be mutually disjoint. Each individual path and cycle is simple.

The conjecture is known for \(k=1,2\), the latter by [2, Theorem 3]. Chen, Liu, Wang, Wei and Yang [3, Theorem 1.1, arXiv v2] prove it for all sufficiently large \(k\), a stronger result using an edge as a formal 2-cycle. It does not assert a threshold covering \(k=3\). Lin [4, Theorem 4, arXiv v2] proves a stronger threshold when \(2k+2\leq n\leq4k+1\); Theorem 5 there guarantees \(k\) consecutive even lengths from \(e(G)\geq2k(n-k-1/2)\), for \(n\geq2k+2\). At \(k=3\) this gives the general bound \(e(G)\leq6n-22\) for graphs without the three lengths. The known minimum-degree theorems of Liu and Ma [5, Theorems 1.2--1.3] give three consecutive even lengths in every bipartite graph of minimum degree at least four and every graph of minimum degree at least seven. The six-consecutive-length theorem of Lin, Wang and Zhou [6, Theorem 1.2] also deals with the 3-connected nonbipartite minimum-degree-six case, apart from \(K_7\). We do not claim these cases, the sufficiently-large-\(k\) result, or modular cycle-length results as new.

Equation (1) is a partial quantitative result on the conjecture for \(k=3\), not the conjectured coefficient \(7/2\) for all orders. The final structural reduction applies conditionally to remaining values of \(k\); it does not prove the conjecture for those other values. No absolute priority or external peer-review claim is made.

Write \(d_G(v)\), \(\delta(G)\), and \(c(G)\) for vertex degree, minimum degree, and circumference (largest cycle length when cycles exist). A block is a maximal 2-connected subgraph, an edge, or an isolated vertex, as appropriate. We use 2-connectivity on at least three vertices and 3-connectivity on at least four. Block decomposition partitions the edges, every cycle belongs to one block, and for a connected graph the sum of \(|V(B)|-1\) over the blocks is \(n-1\). Call a graph *triple-free* if it contains no three consecutive even cycle lengths. This property is inherited by all subgraphs.

## 2. Rooted path tools and the two-cut case

We use four published results in the cited formulations. An admissible family of \(r\) paths between specified roots has lengths at least two forming an arithmetic progression with \(r\) terms of common difference one or two.

* Gao--Huo--Liu--Ma [7, Theorem 3.1; also 6, Theorem 2.1]: if \(J+xy\) is 2-connected and every nonroot has degree at least \(r+1\) in \(J\), then \(J-xy\) has \(r\) admissible \(x,y\)-paths.
* Chiba--Ota--Yamashita [8, Theorem 3, arXiv v1]: the same holds with one further exceptional vertex \(z\), provided \(V(J)\setminus\{x,y,z\}\) is nonempty and the remaining vertices have degree at least \(r+1\). Their Theorem 2 gives \(r\) admissible cycles in a graph of order at least three with at most two vertices of degree less than \(r+1\), for \(r\geq2\).
* Gao--Li--Ma--Xie [2, Theorem 5, arXiv v1]: if \(J+xy\) is 2-connected, every nonroot has degree at least three, and every edge between nonroots has endpoint degree sum at least seven, then \(J-xy\) has two \(x,y\)-paths of lengths differing by two.
* More generally, [2, Theorem 13, Section 4.1, arXiv v1] states that if the respective bounds are \(r+1\) and \(2r+3\), then \(J-xy\) has either \(r+1\) consecutive \(x,y\)-path lengths (step one) or \(r\) path lengths with step two. We use the stated theorem, whose proof sketch is supplied in [2], not an extrapolation of Theorem 5.

An artificial edge between roots in these results is used only for the connectivity condition, never in the output paths. An extra exception is never used if all vertices would be exceptional.

Two paths with the same roots and internally disjoint vertex sets have lengths adding to a cycle length, provided their edges are distinct. An interval of \(a\geq2\) consecutive lengths plus an admissible progression of \(b\) lengths gives an interval of \(a+b-1\) if the latter has step one, and an interval of \(a+2(b-1)\) if it has step two: the translates abut or overlap. Six consecutive cycle lengths include three consecutive even lengths, and \(2k\) consecutive cycle lengths include \(k\) consecutive even lengths. Two step-two progressions of \(a,b\) terms sum to a step-two progression of \(a+b-1\) terms. We always use paths one at a time from each family.

**Parity lemma.** If \(J+xy\) is 2-connected and \(J\) contains an odd cycle, there are two \(x,y\)-paths of opposite parities in \(J\).

Indeed the two-link version of Menger's theorem gives disjoint links from \(x,y\) to distinct vertices of the odd cycle in \(J+xy\), with interiors avoiding the cycle after truncation. If a root is on the cycle its link can be trivial. Neither link can use the artificial edge \(xy\), because the links have disjoint roots. Combining with the two arcs of the odd cycle gives opposite parities.

For a two-cut \(x,y\) in a 2-connected graph \(G\), split the components of \(G-\{x,y\}\) into two nonempty groups, and use the two subgraphs \(J_1,J_2\) on the groups and the roots, omitting \(xy\). Each \(J_i+xy\) is 2-connected. Each component attaches to both roots, or one root would be a cut-vertex. After deleting any internal vertex, every remaining component on that side touches a root by 2-connectivity of \(G\); the root edge joins them. Deleting one root leaves all components attached to the other. Interior degrees and interior edge degree sums agree with those in \(G\).

**Lemma 1.** A 2-connected triple-free graph of minimum degree at least five is 3-connected.

Suppose it has a two-cut. The first rooted theorem gives four admissible paths on each side. If either family has step one, sums give at least seven consecutive lengths. If both have step two and equal parity, their sums give seven consecutive even lengths. If both have step two with opposite parities, a path of parity opposite to that side's family on either side closes the other family's paths to four consecutive even lengths. If there is no such path, the parity lemma implies both sides are bipartite. Either side has order at least three and at most its two roots below degree five. Apply [8, Theorem 2] with \(r=3\); in a bipartite graph the admissible cycles must have consecutive even lengths. Each possibility contradicts triple-freeness.

## 3. A degree-five structural theorem

**Theorem 2.** Every 2-connected graph of order at least eight with minimum degree at least five whose set of degree-five vertices is independent contains three consecutive even cycle lengths.

By Lemma 1 we can restrict to 3-connected graphs. For every edge,

\[
 d_G(u)+d_G(v)\geq11.
 \tag{2}
\]

The bipartite case is old [5, Theorem 1.2].

### 3.1. Triangle-free graphs

Use the nonseparating induced odd cycle lemma: a 3-connected nonbipartite graph contains such an odd cycle; if \(C\) is a shortest such cycle and has length at least five, every non-cut-vertex of \(G-V(C)\) has at most two neighbors on \(C\), and when there are two, they are at distance two along \(C\). These are [6, Lemmas 2.4--2.5], the latter recalling [5, Lemma 5.1] under minimum degree at least four. All hypotheses hold. Write \(C=v_0,v_1,\ldots,v_{2s},v_0\) with \(s\geq2\) and put \(D=G-V(C)\). The graph \(D\) is connected and has at least three vertices, since each vertex of the induced cycle has at least three neighbors off it.

First suppose \(D\) is not 2-connected. In an end-block \(B\), every interior vertex (other than its cut-vertex) loses at most two neighbors on \(C\) and has no other neighbors in \(D\); hence the interior has degree at least three in \(B\). In particular an end-block cannot be a bridge. Adjacent interior vertices have degree sum at least seven in \(B\), by (2).

Choose two distinct end-blocks \(B_i\) with cut-vertices \(x_i\). Each interior attaches to at least two distinct vertices of \(C\), or removing \(x_i\) and a sole attachment vertex (or just \(x_i\)) separates it, against 3-connectivity. Choose \(u_i\in B_i-x_i\) adjacent to distinct \(p_i\in C\). Theorem 5 of [2], rooted at \(u_i,x_i\), gives two paths with lengths differing by two inside each block. Join their cut-vertices by a fixed path outside the two interiors, using the block-cut tree (the path is trivial if \(x_1=x_2\)); add the two attachment edges. The resulting paths from \(p_1\) to \(p_2\) off \(C\) have a three-term step-two length progression. One of the odd cycle's two arcs between \(p_1,p_2\) matches their parity and closes them to three consecutive even cycles.

Now suppose \(D\) is 2-connected. If a vertex \(v\in D\) has two neighbors on \(C\), relabel them \(v_{2s},v_1\). Choose \(u\ne v\) in \(D\) adjacent to \(v_s\), possible since \(v_s\) has at least three neighbors outside \(C\). Four paths from \(v\) to \(u\), internally in \(C\), have lengths \(s+1,s+2,s+3,s+4\); their portions along \(C\) are

\[
\begin{split}
 &v_1,v_2,\ldots,v_s,\\
 &v_{2s},v_{2s-1},\ldots,v_s,\\
 &v_{2s},v_0,v_1,\ldots,v_s,\\
 &v_1,v_0,v_{2s},v_{2s-1},\ldots,v_s.
\end{split}
\]

Every vertex in \(D\) has degree at least three and each adjacent pair has sum at least seven, since at most four total incidences were lost to \(C\). Apply [2, Theorem 5] to roots \(v,u\) in \(D\), giving two lengths differing by two. Adding the four consecutive external lengths gives six consecutive cycle lengths.

Otherwise every vertex of \(D\) has at most one neighbor on \(C\), so \(\delta(D)\geq4\). Pick distinct \(v,u\in D\) adjacent to \(v_0,v_{s-1}\), respectively; either cycle vertex has at least three off-cycle neighbors. The two paths between \(v,u\) around the cycle's two arcs have lengths \(s+1,s+4\). In \(D\), [7] gives three admissible \(v,u\)-paths. If their progression has step two, close by the external path of matching parity. If step one, the two translates differing by three give six consecutive lengths. Either way the required three even lengths occur.

### 3.2. A triangle but no diamond

Here a diamond means \(K_4\) with one edge deleted, as a subgraph, not necessarily induced. Suppose \(G\) has a triangle \(abc\) but no diamond. No vertex off the triangle is adjacent to both \(b,c\), or the two triangles sharing \(bc\) would form a diamond. Contract \(bc\) to a vertex \(w\) in a simple graph \(J\), treating \(a,w\) as roots. This graph is 2-connected (edge contraction in a 3-connected graph preserves 2-connectivity). Nonroot degrees are unchanged since no off-triangle vertex neighbors both contracted vertices. They are therefore at least five, and their edge degree sums at least eleven. By [2, Theorem 13] with \(r=4\), \(J-aw\) contains five consecutive path lengths or four of step two from \(a\) to \(w\). Lift a path back to a path from \(a\) to either \(b\) or \(c\), according to which has the final edge represented in the contraction. Its interior avoids the triangle. It can be closed using either the length-one or the length-two triangle path, giving at least six consecutive cycle lengths. The triangle contraction idea is from [7, Lemma 5.2], also cited as [9, Lemma 2.2].

### 3.3. The basic diamond core

Suppose there is a diamond, labeled \(v_1,v_2,a,b\) so that \(av_1,av_2,bv_2,v_1v_2,ab\) are edges. Following the setup of [9, Section 4], choose a maximal clique \(K\) in \(G-\{v_1,v_2\}\) containing \(a,b\), of size \(t\geq2\). Use the subgraph

\[
 H_t=K_t\ \cup\ \{av_1,av_2,bv_2,v_1v_2\}
\]

on these \(t+2\) vertices, ignoring any additional host edges. Importantly, the minimal core need not contain the edge \(bv_1\). By maximality of \(K\) in \(G-\{v_1,v_2\}\), every other vertex outside \(K\) has at most \(t-1\) neighbors in \(K\). The core gives \(v_1,v_2\)-paths of every length \(1,\ldots,t+1\): use the edge \(v_1v_2\), the route \(v_1av_2\), or routes \(v_1a\cdots bv_2\) through any number of distinct clique vertices.

If \(t\geq6\), select six clique vertices including \(a,b\). The clique gives cycles of lengths four and six. The route \(v_1,v_2,b\), then the remaining four selected clique vertices, then \(a,v_1\), gives length eight.

If \(t=5\), every triple of the seven core vertices contains a pair supporting all paths of lengths \(1,\ldots,6\) between them. Indeed every adjacent pair except \(ab,av_2\) supports these lengths (Section 4), and every triple contains one of the remaining adjacent pairs. The host has at least eight vertices, so choose a vertex outside the core. By Menger's fan lemma it has three internally disjoint arms to three distinct core vertices, with interiors avoiding the core. The arms ending at the guaranteed pair form an external path; adding the six core paths produces six consecutive cycle lengths.

It remains to consider \(t=2,3,4\).

### 3.4. Clique size two or three

For \(t=2,3\) let \(F\) be the component of \(G-K\) containing the edge \(v_1v_2\). Each nonroot \(v\in F-\{v_1,v_2\}\) loses at most \(t-1\) incidences, so has degree at least \(6-t\) in \(F\). Adjacent nonroots have degree sum at least \(13-2t\) by (2). If \(F\) is 2-connected, [2, Theorem 13] with \(r=5-t\) gives \(6-t\) consecutive lengths or \(5-t\) lengths of step two for \(v_1,v_2\)-paths in \(F-v_1v_2\). They are internally disjoint from the core, and closing with core lengths \(1,\ldots,t+1\) gives at least

\[
 (6-t)+(t+1)-1=6
 \quad\text{or}\quad
 (t+1)+2(4-t)=9-t\geq6
\]

consecutive cycle lengths.

Otherwise \(F\) is not 2-connected. It has no bridge end-block: a leaf has degree one in \(F\) and at most \(t\leq3\) other neighbors in \(K\), contradicting minimum degree five. Choose a 2-connected end-block \(B\) with neither \(v_1\) nor \(v_2\) in its interior (the edge \(v_1v_2\) lies in one block, and there are at least two end-blocks). Let \(w\) be its cut-vertex. The interior \(B-w\) attaches to at least two distinct vertices of \(K\) via at least two distinct interior vertices. Otherwise removing \(w\) together with the unique clique attachment (or just \(w\) if none), or removing \(w\) together with the sole attached interior vertex, disconnects \(G\). In the latter case the remaining interior is nonempty since \(B\) is 2-connected, and there are vertices outside \(B\) in \(K\).

Partition the contacted clique vertices into two nonempty groups. Retain \(B\) and introduce two new roots \(x,y\), connected to each vertex in \(B-w\) having a neighbor in the corresponding group, ignoring multiple edges and any attachments at \(w\). Call the graph \(J\). The graph \(J+xy\) is 2-connected: deleting either root leaves connected \(B\) with the other root attached; deleting a vertex of \(B\) leaves connected \(B\) minus that vertex with at least one root still attached, because there are two distinct attached interior vertices. The root edge then joins the roots. Only \(w\) can be an exceptional nonroot, and \(B-w\) is nonempty.

If \(t=2\), or \(t=3\) with just \(a,b\) contacted, separate \(a,b\); no interior degree is lost. [8, Theorem 3], allowing exception \(w\), gives four admissible root paths, since each other nonroot degree is at least five. Lift the endpoint edges to actual attachments at \(a,b\) and close with core paths of lengths \(1,2,3\) between \(a,b\) (the length-three route goes through \(v_1,v_2\)). At least six consecutive lengths result.

If \(t=3\) and the third clique vertex \(c\) is contacted, use the partition \(\{a,b\}\mid\{c\}\). Each interior vertex loses at most one incidence, so the nonroots other than \(w\) have degree at least four. [8, Theorem 3] gives three admissible root paths. Lift their endpoint edges to actual opposite-group contacts, and close with lengths \(1,2,3,4\), which are supported by each of \(a,c\) and \(b,c\) in \(H_3\) (Section 4). Again there are six consecutive cycle lengths. This argument does not assume that a route from \(w\) reaches one particular one of \(v_1,v_2\) first.

### 3.5. Clique size four: partitioning the attachments

Label the minimal six-vertex core \(H=H_4\) by \(a=0,b=1,c=2,d=3,v_1=4,v_2=5\). Its edges are all pairs of \(0,1,2,3\), together with \(04,05,15,45\). It contains cycles of lengths four and six, the latter \(4,5,1,2,3,0,4\).

We use four exact local facts, certified in Section 4.

1. Every pair in \(H\) except \(01,05\) supports all path lengths \(2,3,4,5\). The pairs \(05,15\) support all lengths \(1,2,3,4\).
2. If a seventh vertex \(z\) is adjacent to any four distinct vertices of \(H\), then for any three distinct vertices of the enlarged core and any assignment of two parity labels to them, there is a pair of either kind: equal labels and core paths of lengths \(2,4,6\), or unequal labels and paths of lengths \(1,3,5\).
3. For \(A=\{0,1,5\}\), \(B_0=\{2,3,4\}\), distinct exterior vertices \(z,z'\) both adjacent to all of \(B_0\) yield the cycle \(0,1,2,z,3,z',4,5,0\) of length eight.
4. Enlarge \(H\) to \(H'\) by adding vertex \(6\) adjacent to \(A\). Every pair except \(01\) in \(H'\) supports lengths \(2,3,4,5\). Set \(A'=\{0,1\}\), \(B'=\{2,3,4,5,6\}\). An eighth vertex adjacent to either three vertices of \(B'\) or any four vertices of \(H'\) gives a cycle of length eight in this subgraph.

Assume triple-freeness. Fact 2 excludes an exterior vertex \(z\) having at least four neighbors in \(H\). Choose four of those neighbors and use the seven-vertex subgraph in that fact. Since \(n\geq8\), a vertex outside this subgraph has a three-fan into it by 3-connectivity. Label the arm ends by the parity of the arm lengths. The pair guaranteed in fact 2 supplies three internal paths of the parity of the exterior path formed by the two arms. Closing it yields three consecutive even cycles. Thus each exterior vertex has at most three neighbors in \(H\).

For either core \(L=H,H'\), a component \(Q\) of \(G-V(L)\) has at least three distinct neighbors in \(L\); otherwise at most two neighbors separate it from the rest of the core, contrary to 3-connectivity. For any partition of those contacts into two nonempty groups, construct \(J\) on \(Q\) and roots \(x,y\), with each vertex of \(Q\) attached to a root if it had a neighbor in that root's group. Keep the edges of \(Q\) and discard multiple edges. Then \(J+xy\) is 2-connected. After deletion of a vertex in \(Q\), each remaining component touches \(L\) by 2-connectivity of \(G\), hence a root, and the root edge connects them. After deletion of one root the connected \(Q\) touches the other root. A nonroot loses from its host degree only the incidences identified within the two groups. A path in \(J-xy\) lifts by choosing actual attachment edges at its endpoints to an exterior path between opposite-group core vertices. A shared interval of core path lengths therefore adds to every length in a rooted admissible family.

First suppose no exterior vertex has neighbor set in \(H\) exactly \(A\). At most one exterior vertex has neighbor set exactly \(B_0\), by fact 3 and the cycles of lengths four and six in \(H\). Choose any component \(Q\) outside \(H\). If it attaches to both \(A,B_0\), use them as the groups intersected with its contacts. Any exterior vertex with at most two core neighbors loses at most one incidence; a vertex with three neighbors meets both groups except for a possible unique \(B_0\)-type vertex. Thus every nonroot other than this possible exception has degree at least four. There is at least one nonexceptional nonroot: \(Q\) has internal minimum degree at least two since each exterior vertex has at most three core neighbors and degree at least five. Apply [7] or [8, Theorem 3] as appropriate, giving three admissible paths. Opposite-group pairs support \(2,3,4,5\) by fact 1.

If \(Q\) attaches only to \(B_0\), split its three contacts into any two groups. All vertices lose at most one incidence, even a vertex contacting all three, and the common core interval is \(2,3,4,5\). If \(Q\) attaches only to \(A\), it contacts all three vertices of \(A\), and none of its vertices contacts all three in the current case. Split \(\{5\}\mid\{0,1\}\), losing at most one incidence and using the common core interval \(1,2,3,4\). In these cases [7] gives three admissible paths. The four-term core interval produces at least six consecutive cycle lengths in every case.

Finally, if some exterior vertex has neighbor set exactly \(A\), use it as vertex \(6\) in \(H'\). By fact 4 and the already present cycles of lengths four and six, no further exterior vertex can have four neighbors in \(H'\) or three neighbors all in \(B'\). Choose any component \(Q\) outside \(H'\), which exists since \(n\geq8\). If it attaches to both \(A',B'\), partition its contacts accordingly; every vertex loses at most one incidence because three contacts cannot be confined to either group. The common core interval is \(2,3,4,5\). If it attaches only to \(B'\), form any nontrivial partition of its contacts. Any vertex has at most two such neighbors and loses at most one incidence; the common core interval is again \(2,3,4,5\). It cannot attach solely to \(A'\), which has size two. In each case [7] gives three admissible paths, closing with the four-term interval to give six consecutive cycle lengths. The proof of Theorem 2 is complete.

## 4. Exact finite local certificates

All computations in this section concern fixed cores on at most eight vertices. They certify configurations in an arbitrary host, not a finite-size claim about the host. For a finite simple graph \(L\), vertices \(i,j\), and a visited set \(S\) containing \(i\) but not \(j\) unless \(i=j\), define

\[
 {\cal P}_L(i,j,S)=
 \begin{cases}
 \{0\},&i=j,\\
 \displaystyle\bigcup_{\substack{u\in N_L(i)\\u\notin S}}
 (1+{\cal P}_L(u,j,S\cup\{u\})),&i\ne j.
 \end{cases}
 \tag{3}
\]

Induction on the number of unvisited vertices proves that \({\cal P}_L(i,j,\{i\})\) is precisely the simple \(i,j\)-path length spectrum: take the first step and never revisit a vertex, stopping at the target. This exact terminating recurrence yields the tables below. The companion standard-library checker computes every relevant spectrum using (3), checks the given tables and all fan parity choices, and checks every explicitly given cycle. No randomness or numerical approximation is involved.

For \(H_2,H_3,H_5\), label the clique \(0,\ldots,t-1\) and the outer vertices \(t,t+1\), with additional edges \(0t,0(t+1),1(t+1),t(t+1)\). In \(H_2,H_3\), \(01\) supports \(1,2,3\); in \(H_3\) both \(02,12\) support \(1,2,3,4\). In \(H_5\), among adjacent pairs exactly \(01,06\) fail to support \(1,\ldots,6\); their spectra are \(1,2,3,4\) and \(1,2,3,4,5\), respectively. Every triple contains a good pair: two clique vertices other than the pair \(01\) suffice; a triple consisting of \(0,1\) and an outer vertex has pair \(05\) or \(16\); a triple with both outer vertices has \(56\).

For \(H=H_4\), the sole pairs failing to contain \(2,3,4,5\) are \(01:\{1,2,3\}\) and \(05:\{1,2,3,4\}\). The pair \(15\) has spectrum \(1,2,3,4,5\).

Let \(H_Z\) be the graph adjoining vertex \(6\) adjacent to a four-set \(Z\subseteq V(H)\). Call a pair E-bad if its spectrum lacks some member of \(\{2,4,6\}\), and O-bad if it lacks some member of \(\{1,3,5\}\). Here are all seven four-sets with a nonempty E-bad set (for the other eight four-sets no E-bad pair exists), together with their full O-bad sets. Digit strings denote unordered pairs or sets.

| \(Z\) | E-bad pairs | O-bad pairs |
|:--|:--|:--|
| 0123 | 01,05 | 01,14,24,25,34,35,46,56 |
| 0125 | 05 | 14,24,25,34,35,36,46 |
| 0135 | 05 | 14,24,25,26,34,35,46 |
| 0145 | 01 | 01,14,24,25,26,34,35,36 |
| 0235 | 05 | 14,16,24,25,34,35,46 |
| 1234 | 46 | 06,14,24,25,34,35,56 |
| 1235 | 05 | 06,14,24,25,34,35,46 |

No E-bad triangle occurs. For each listed E-bad pair, its endpoints have no common O-bad neighbor. For three arm ends of the same parity, at least one pair is E-good. If two arms have the same parity and one the opposite parity, either that same-parity pair is E-good or some endpoint of the E-bad pair makes an O-good pair with the third vertex. This proves fact 2 of Section 3.5.

For \(H'=H+\{60,61,65\}\), the sole pair lacking the full interval \(2,3,4,5\) is \(01\), with spectrum \(1,2,3,4\). The following are explicit length-eight cycles in \(H'\) with vertex \(7\) adjoined to the set \(W\). Each digit string is a cyclic order of eight distinct vertices, implicitly returning to the first. The first ten sets are the triples of \(B'\), and the last ten are the four-sets containing both members of \(A'\). Every four-set contains one of these triples of \(B'\) or is one of the listed four-sets. Thus the table proves fact 4 for every stipulated attachment pattern by edge monotonicity.

| \(W\) | Cycle | \(W\) | Cycle |
|:--|:--|:--|:--|
| 234 | 01237456 | 0123 | 02371654 |
| 235 | 02731654 | 0124 | 01327456 |
| 236 | 01237654 | 0125 | 03271654 |
| 245 | 01327456 | 0126 | 01327654 |
| 246 | 01327456 | 0134 | 01237456 |
| 256 | 01327654 | 0135 | 02371654 |
| 345 | 01237456 | 0136 | 01237654 |
| 346 | 01237456 | 0145 | 02316547 |
| 356 | 01237654 | 0146 | 02315476 |
| 456 | 02315476 | 0156 | 02316754 |

In the first row, for example, the two neighbors of \(7\) on the listed cycle are \(3,4\), both in \(W=\{2,3,4\}\); all remaining edges lie in the declared core. The checker confirms all twenty explicit cycles and all forty-five required attachment sets.

## 5. Refined global edge bound

Put \(L(s)=\lfloor10s/3\rfloor\) for nonnegative integers \(s\).

**Lemma 3.** Every triple-free \(K_7\)-free graph on \(1\leq n\leq14\) vertices has \(e(G)\leq L(n-1)\).

The cases \(n=1,2\) are trivial. Put \(s=n-1\), with \(2\leq s\leq13\). If the graph is bipartite, no subgraph has minimum degree at least four by [5, Theorem 1.2]. Repeated deletion of vertices of degree at most three gives \(e(G)\leq3(n-1)\). If the graph is nonbipartite and \(e(G)>10s/3\), then

\[
 e(G)>\frac{s^2}{4}+1,
\]

since \(10s/3-s^2/4-1\) is concave and positive at both \(s=2,13\). Brandt [10] supplies every cycle length from three through the circumference. Triple-freeness forces circumference at most seven. Each block of order \(m\leq7\) has at most \(10(m-1)/3\) edges, by \(\binom m2\) for \(m\leq6\), and by at most twenty edges for \(m=7\) since there is no \(K_7\). A 2-connected block of order \(m\geq8\) and circumference at most seven has by Kopylov's theorem [11], as stated in [4, Lemma 11],

\[
 e(B)\leq\max\{\binom62+2(m-6),\binom52+3(m-5)\}
 =3m-5<\frac{10(m-1)}3.
\]

Sum over blocks and components: the result \(e(G)\leq10s/3\) contradicts the assumed edge count. Integrality gives the lemma.

Define

\[
 F_5(s)=\max\{L(s),5s-22\},\qquad
 F_{9/2}(s)=\max\{L(s),\lfloor9s/2-15\rfloor\}.
 \tag{4}
\]

Each is nondecreasing, zero at zero, and superadditive. Indeed it is the floor of a maximum of two linear functions having nonnegative slopes, zero intercept on the smaller slope and negative intercept on the larger. For a sum of two arguments both choosing smaller slopes, use that branch at the sum. If either argument chooses the larger slope, use the larger slope at the sum: it dominates the smaller and pays the negative intercept only once. Flooring preserves the inequality since \(\lfloor u+v\rfloor\geq\lfloor u\rfloor+\lfloor v\rfloor\).

**Lemma 4.** Every triple-free \(K_7\)-free graph has \(e(G)\leq F_5(n-1)\).

For \(n\leq14\) this follows from Lemma 3. Take a counterexample of smallest order. Superadditivity and monotonicity applied to the component edge counts and then the block counts imply it is connected and 2-connected. Here \(s=n-1\geq14\). For all \(s\geq13\), \(F_5(s)=5s-22\) (including the tie at 13 after flooring), so the decrement from \(s\) to \(s-1\) is five. Deleting a vertex of degree at most five preserves triple-freeness and \(K_7\)-freeness and yields a smaller counterexample because \(e(G-v)>F_5(s)-5=F_5(s-1)\). Hence \(\delta(G)\geq6\) and the degree-five set is empty. Theorem 2 contradicts triple-freeness.

**Lemma 5.** Every triple-free \(K_7\)-free graph has \(e(G)\leq F_{9/2}(n-1)\).

For all \(s=n-1\leq14\), \(F_{9/2}(s)=F_5(s)\), which is checked directly from (4); the values at \(s=13,14\) are respectively 43 and 48. This gives the base by Lemma 4. A smallest counterexample is connected and 2-connected as before, now with \(s\geq15\). The second branch of \(F_{9/2}\) attains the maximum for all \(s\geq13\) (tie at 13). Therefore

\[
 F_{9/2}(s)-F_{9/2}(s-1)\geq4,\qquad
 F_{9/2}(s)-F_{9/2}(s-2)=9.
\]

Deletion of a vertex of degree at most four would yield a smaller counterexample. If two adjacent vertices both had degree five, deleting both removes \(5+5-1=9\) edges and also yields a smaller counterexample. Theorem 2 now contradicts triple-freeness.

For the general case, a clique of order \(2k+1\) in a graph with no \(k\) consecutive even lengths cannot be properly contained in a larger 2-connected block. A vertex outside the clique in that block has a two-fan into the clique by Menger's theorem; the union forms an ear of length at least two. Combining it with the clique paths of lengths \(1,2,\ldots,2k\) between its endpoints gives \(2k\) consecutive cycle lengths, including \(k\) consecutive even lengths. In particular every \(K_7\) subgraph of a triple-free graph is itself a block, and every other block is \(K_7\)-free.

The function

\[
 F(s)=\max\{\lfloor7s/2\rfloor,\lfloor9s/2-15\rfloor\}
\]

is again nondecreasing and superadditive, and zero at zero. A \(K_7\) block has \(21=7(|B|-1)/2\) edges; every other block satisfies Lemma 5, and \(F_{9/2}(|B|-1)\leq F(|B|-1)\) because \(10/3<7/2\). Summing over blocks and components proves (1), including disconnected graphs and the single vertex. The strict sufficient condition for the cycles is \(e(G)>F(n-1)\).

As a small-order corollary, the rounded sharp bound \(e(G)\leq\lfloor7(n-1)/2\rfloor\) follows through \(n=16\). The classical argument noted in Section 6 already gives the bound and equality classification through \(n=14\). At \(n=15\), equality at 49 edges is impossible: a block of order 15 must be \(K_7\)-free and has at most 48 edges by Lemma 5; otherwise all blocks have order at most 14 and any non-\(K_7\) block has strictly less than \(7(|B|-1)/2\) by Lemma 3 (all such blocks are \(K_7\)-free). Equality would require connectedness and exclusively \(K_7\) blocks, impossible since \(6\) does not divide \(14\). At \(n=16\) the conjectured threshold is a half-integer, so equality cannot occur.

## 6. Reduction at the sharp threshold

**Theorem 6.** Fix \(k\geq3\). If the conjectured inequality and equality classification fail for this \(k\), a graph of smallest order witnessing failure (no \(k\) consecutive even lengths, and either too many edges or equality without the clique-block structure) is 3-connected, \(K_{2k+1}\)-free and nonbipartite, has minimum degree at least \(k+1\), and its vertices of degree exactly \(k+1\) form an independent set.

For \(n\leq2k+1\) the assertion of the conjecture follows from \(e(G)\leq\binom n2\), with the single vertex having no nontrivial blocks. For \(2k+2\leq n\leq4k+2\), the conjecture follows from classical results: a bipartite graph with no such cycles has \(e(G)\leq k(n-1)\) by [5, Theorem 1.2] and vertex deletion. For a nonbipartite graph with \(e(G)\geq(k+1/2)(n-1)\) in this order range, \(e(G)>(n-1)^2/4+1\) (the concave difference is positive at both endpoints \(n-1=2k+1,4k+1\)). By Brandt [10] all lengths from three to the circumference occur. The absence of the desired cycles precludes any cycle of length at least \(2k+2\); The Erdős--Gallai inequality (the bound in [4, Lemma 10]) then gives \(e(G)\leq(k+1/2)(n-1)\). For the equality classification, apply this inequality block by block: equality forces connectedness and equality in every nontrivial block. A block of order \(m\leq2k+1\) can attain equality only if it is \(K_{2k+1}\), by the binomial edge bound. An equality block \(D\) of order \(m\geq2k+2\) has minimum degree at least \(k+1\); otherwise deleting a vertex of degree at most \(k\) leaves a graph with no cycle of length at least \(2k+2\) that exceeds the Erdős--Gallai inequality. But Dirac's circumference theorem (recalled in [5, Introduction, p. 2 of arXiv v1]) gives \(c(D)\geq\min\{m,2\delta(D)\}\geq2k+2\), which is impossible. Thus equality allows arbitrary connected arrangements of \(K_{2k+1}\) blocks, not only blocks meeting at a single common vertex. This explicitly records the old small-order scope. A smallest counterexample has \(n\geq4k+3\).

The standard connectedness, 2-connectivity and minimum-degree reduction below is analogous to [3, Proposition 2.14], which treats the strengthened convention admitting an edge as a formal 2-cycle. We give it for the ordinary cycle convention before deriving the independence and 3-connectivity conclusions. Summing the conjectured bound over smaller components forces the smallest counterexample \(G\) to be connected. Summing over proper blocks forces it to be 2-connected, since equality would otherwise make every nontrivial block a \(K_{2k+1}\). Deleting a vertex of degree at most \(k\) would give a strictly over-threshold smaller graph, so \(\delta(G)\geq k+1\). The clique-ear argument from Section 5 excludes \(K_{2k+1}\) as a subgraph, because \(G\) is 2-connected and larger than this clique. Bipartiteness is excluded by the preceding old bound.

If adjacent vertices \(u,v\) both have degree \(k+1\), their deletion loses \(2k+1\) edges, so the resulting smaller graph would still meet or exceed the sharp threshold \((k+1/2)(n-3)\). Minimality forces equality with the clique-block structure for this smaller graph (its order is at least two). This implies the presence of \(K_{2k+1}\) in \(G\), a contradiction. Hence the degree-\((k+1)\) vertices are independent and every edge has degree sum at least \(2k+3\).

Suppose there is a two-cut \(x,y\). Use the two rooted sides \(J_1,J_2\) of Section 2. All nonroots have degree at least \(k+1\), and the internal edge degree sums are at least \(2k+3\). By [2, Theorem 13] each side has either \(k+1\) consecutive \(x,y\)-path lengths or \(k\) such lengths of step two. If both are consecutive, sums give \(2k+1\) consecutive cycle lengths; if exactly one is consecutive, sums give an interval of \(3k-1\) lengths. Both yield \(k\) consecutive even lengths. If both are step two with equal parity, sums give \(2k-1\) consecutive even lengths. If their parities are opposite, a path of parity opposite to either side's own family closes the other family into \(k\) even lengths. If neither side offers such a path, the parity lemma implies both sides are bipartite. Apply [8, Theorem 2] to either with \(r=k\); only its two roots can have degree less than \(k+1\), and admissible cycles in a bipartite graph have consecutive even lengths. All cases are contradictions. Thus \(G\) is 3-connected.

For \(k=3\), this places any smallest counterexample at the original sharp threshold in the nonbipartite 3-connected domain with minimum degree at least four and the degree-four vertices independent. Theorem 2 handles the higher degree threshold with the analogous independence condition. We do not infer that degree-four and degree-five possibilities at the original sharp threshold have all been eliminated. For the sufficiently large \(k\) covered by [3] there is no counterexample in the first place.

## 7. Verification and provenance

Run **python3 -B verify.py** in this directory. The checker uses the standard library only. It computes exact simple-path spectra by the visited-set recurrence, verifies every listed E/O-bad table and all fan parity choices, validates the listed cycles and covering attachment patterns, and checks finite arithmetic instances of the integer-bound identities. The fixed-size checks certify only the core facts used in the arbitrary-host argument. The analytic superadditivity and minimal-counterexample arguments supply the infinite conclusions. The adjacent log records the actual executable checks.

## References

[1] Jacques Verstraëte, *Extremal problems for cycles in graphs*, in *Recent Trends in Combinatorics*, IMA Volumes in Mathematics and its Applications **159** (2016), 83--116, [DOI 10.1007/978-3-319-24298-9_4](https://doi.org/10.1007/978-3-319-24298-9_4). [Author manuscript](https://mathweb.ucsd.edu/~jverstra/cycles-survey-final-revision.pdf), Section 1.4.1, Conjecture X, manuscript p. 9.

[2] Jun Gao, Binlong Li, Jie Ma and Tianying Xie, *On two cycles of consecutive even lengths*, Journal of Graph Theory **106** (2024), 225--238, [DOI 10.1002/jgt.23074](https://doi.org/10.1002/jgt.23074). [arXiv:2210.03959v1](https://arxiv.org/pdf/2210.03959v1), Theorems 3, 5, 13 (last in Section 4.1).

[3] Yaobin Chen, Hong Liu, Xia Wang, Xin Wei and Fan Yang, *The Erdős--Gallai bound for consecutive even cycle lengths*, [arXiv:2608.27404v2](https://arxiv.org/pdf/2608.27404v2), September 7, 2026, Theorem 1.1.

[4] Jifu Lin, *Size conditions for admissible or consecutive even cycles in graphs*, [arXiv:2603.27975v2](https://arxiv.org/pdf/2603.27975v2), April 2, 2026, Theorems 4--5, Lemmas 9--11.

[5] Chun-Hung Liu and Jie Ma, *Cycle lengths and minimum degree of graphs*, Journal of Combinatorial Theory, Series B **128** (2018), 66--95, [DOI 10.1016/j.jctb.2017.08.002](https://doi.org/10.1016/j.jctb.2017.08.002). [arXiv:1508.07912v1](https://arxiv.org/pdf/1508.07912v1), Theorems 1.2--1.3, Lemma 5.1.

[6] Hao Lin, Guanghui Wang and Wenling Zhou, *A strengthening on consecutive odd cycles in graphs of given minimum degree*, [arXiv:2410.00648v1](https://arxiv.org/pdf/2410.00648v1), October 1, 2024, Theorems 1.2, 2.1--2.2, Lemmas 2.4--2.5, and the induced odd cycle approach in Section 3.

[7] Jun Gao, Qingyi Huo, Chun-Hung Liu and Jie Ma, *A unified proof of conjectures on cycle lengths in graphs*, International Mathematics Research Notices **2022** (2022), 7615--7653, [DOI 10.1093/imrn/rnaa324](https://doi.org/10.1093/imrn/rnaa324). [arXiv:1904.08126v3](https://arxiv.org/pdf/1904.08126v3), Theorem 3.1, Lemma 5.2.

[8] Shuya Chiba, Katsuhiro Ota and Tomoki Yamashita, *Minimum degree conditions for the existence of a sequence of cycles whose lengths differ by one or two*, Journal of Graph Theory **103** (2023), [DOI 10.1002/jgt.22921](https://doi.org/10.1002/jgt.22921). [arXiv:2008.09783v1](https://arxiv.org/pdf/2008.09783v1), Theorem 2 (p. 2), Theorem 3 (p. 3).

[9] Jun Gao, Qingyi Huo and Jie Ma, *A strengthening on odd cycles in graphs of given chromatic number*, SIAM Journal on Discrete Mathematics **35** (2021), 2317--2327, [DOI 10.1137/20M1387882](https://doi.org/10.1137/20M1387882). [arXiv:2012.10624v2](https://arxiv.org/pdf/2012.10624v2), Section 4, Theorem 4.1 and Lemma 2.2. We adapt the diamond-clique setup, rather than applying its minimum-degree theorem as if it guaranteed six lengths at minimum degree five.

[10] Stephan Brandt, *A sufficient condition for all short cycles*, Discrete Applied Mathematics **79** (1997), 63--66, [DOI 10.1016/S0166-218X(97)00032-2](https://doi.org/10.1016/S0166-218X(97)00032-2). The publisher abstract states the precise threshold and interval used above.

[11] G. N. Kopylov, *On maximal paths and cycles in a graph*, Doklady Akademii Nauk SSSR **234** (1977), 19--21, [Math-Net record](https://www.mathnet.ru/eng/dan40958), translated in Soviet Mathematics Doklady **18** (1977), 593--596. The classical 2-connected circumference extremal formula is used in the explicit modern statement [4, Lemma 11].
