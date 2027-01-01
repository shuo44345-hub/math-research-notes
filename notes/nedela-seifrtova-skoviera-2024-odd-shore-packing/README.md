---
title: "Coherent decycling with at most two disjoint odd cut shores"
subtitle: "A structural case of Nedela--Seifrtová--Škoviera's Conjecture 1.5"
---

# Abstract

Let \(G\) be a finite simple 3-connected cubic graph on \(n\equiv0\pmod4\) vertices. Call a shore of a cyclic 3-edge-cut odd when its induced subgraph has odd Betti number. We prove that, if \(G\) has no three pairwise vertex-disjoint odd shores, its vertices partition into an induced tree and a minimum decycling set inducing just one edge. In fact, we give an edge-local sufficient condition under which the edge of this near-independent set can be prescribed. The proof combines the classical upper-embeddability criterion of Nebeský with noncrossing of odd minimum cuts and a pair decomposition of an even cotree. A consequence is coherence for every path of cyclically 4-edge-connected cubic factors with an odd number of odd-Betti factors, without a bound on their number or on the placement of the gluing roots. This is a partial result toward Conjecture 1.5 of Nedela, Seifrtová and Škoviera (2024), not a solution for arbitrary factor trees or arbitrary upper-embeddable cubic graphs.

# 1. Problem and scope

All graphs in the new statements are finite, undirected and simple. A cubic graph has degree three at every vertex. We use 3-connected to mean vertex-3-connected, with at least four vertices. In particular such a graph is 3-edge-connected.

For a graph \(L\), write
\[
\beta(L)=|E(L)|-|V(L)|+c(L),
\]
where \(c(L)\) is its number of connected components. A connected graph is upper-embeddable if its maximum orientable genus equals \(\lfloor\beta(L)/2\rfloor\). Thus a connected graph of even Betti number is upper-embeddable precisely when it has a cellular orientable one-face embedding. For a connected cubic graph on \(n\) vertices,
\[
\beta(G)=n/2+1 .
\]

A decycling set \(J\subseteq V(G)\) is one for which \(G-J\) is a forest. In the terminology of [1], the coherent decycling partitions of a connected upper-embeddable cubic graph have an induced tree as the complement of a minimum decycling set. On \(n\equiv0\pmod4\) vertices, the coherent type considered here has \(G[J]\) consisting of exactly one edge and isolated vertices. On \(n\equiv2\pmod4\) vertices the set \(J\) instead is independent.

**Problem in the literature.** Nedela, Seifrtová and Škoviera [1, Conjecture 1.5] ask whether a 3-connected cubic graph has a coherent decycling partition exactly when it is upper-embeddable. The authors prove the equivalence of stable decycling partitions and upper-embeddability (Theorem 1.3), coherence for cyclically 4-edge-connected cubic graphs (Theorem 1.4), and coherence for 3-connected cubic graphs with at most one odd-Betti factor in their canonical decomposition (Theorem 7.2). Their Theorem 4.7 settles the order-\(2\bmod4\) case for upper-embeddable graphs; Theorem 5.3 characterizes the order-\(0\bmod4\) coherent type by ample two-face embeddability. The related arXiv manuscript [2] has different numbering: see Theorems 3.5, 3.6, 4.3, 5.4 and 6.2, and Corollary 3.8. Foreshadowing the use of cuts, [1, Remark 9.2] ([2, Remark 8.2]) asks for a characterization of ample upper-embeddability via a function resembling Nebeský's criterion.

Here we treat the order-\(0\bmod4\) case under a packing hypothesis on odd shores. The previous cyclic connectivity and at-most-one-odd-factor theorems, the ample/upper-embeddability equivalences, the general lower bound on the decycling number, and the classical cut and cotree theorems are not claimed as new.

For \(S\subseteq V(G)\), let \(\delta_G(S)\) be the edge set with exactly one endpoint in \(S\). A cyclic 3-edge-cut has three edges and both induced shores contain a cycle. An **odd shore** in this note is a set \(S\) with
\[
|\delta_G(S)|=3,\qquad
G[S]\text{ and }G[V(G)\setminus S]\text{ both contain a cycle},
\qquad \beta(G[S])\text{ odd}.
\]
In a 3-edge-connected graph, both shores of a 3-edge-cut are connected: otherwise two components on one shore already require at least six boundary edges. In a connected cubic graph with odd Betti number, exactly one shore of any cyclic 3-edge-cut is odd, because
\[
\beta(G)=\beta(G[S])+\beta(G[V(G)\setminus S])+2 .
\]
Here and below, an isolated vertex has Betti number zero, not one. The term odd shore refers to the parity of the cycle rank, not the parity of the number of vertices or the length of a circuit.

# 2. Main theorem

**Theorem 1 (odd-shore packing).** Let \(G\) be a finite simple 3-connected cubic graph of order \(n\equiv0\pmod4\). Suppose there are no three pairwise vertex-disjoint odd shores of cyclic 3-edge-cuts. Then there is a partition \(V(G)=A\sqcup J\) such that \(G[A]\) is a tree and \(G[J]\) has exactly one edge. Moreover,
\[
|J|=n/4+1=\left\lceil(n+2)/4\right\rceil ,
\]
so \(J\) is a minimum decycling set. In particular this class consists of upper-embeddable graphs and satisfies the positive conclusion of [1, Conjecture 1.5] without an additional upper-embeddability assumption.

The edge-local form used in the proof is the following.

**Lemma 2 (prescribing the sole edge).** Under the same order and connectivity assumptions as Theorem 1, let \(xy\in E(G)\). Suppose there do not exist two vertex-disjoint odd shores each avoiding both \(x\) and \(y\). Then there is a coherent decycling partition whose unique edge in \(G[J]\) is \(xy\).

## 2.1. Two classical embedding tools

We use the following established results in precisely their graph-theoretic forms.

* **Nebeský's criterion.** For an arbitrary connected graph \(L\), and \(X\subseteq E(L)\), let \(e(X)\) and \(o(X)\) count the components of \(L-X\) with even and odd Betti numbers. Then \(L\) is upper-embeddable if and only if, for every \(X\),
  \[
  e(X)+2o(X)-2\le |X|.
  \]
  This is Nebeský's characterization [3], in the form recorded in [2, Theorem 3.3].
* **Jungerman--Xuong criterion.** A connected graph of even Betti number is one-face embeddable if and only if it has a spanning tree whose cotree (all edges not in the tree) has only even-edge components [2, Theorem 3.2]. An even-edge component can be decomposed into pairs of adjacent edges (Kotzig's pairing theorem, [2, Lemma 3.1]).

The proof below uses the first criterion on a graph obtained by deleting two vertices, which need not be cubic. This is why the arbitrary connected graph version is important.

## 2.2. The exposed edge and the cut inequality

Set \(H=G-\{x,y\}\). It is connected by 3-connectivity, and has at least two vertices. Exactly five edges were removed from \(G\): three at each endpoint, minus their common edge. Consequently
\[
\beta(H)=\beta(G)-3=n/2-2,
\]
an even number. Exactly four edges of \(G\) connect \(\{x,y\}\) to \(V(H)\).

We prove the stronger (one-face) cut inequality
\[
|X|\ge e(X)+2o(X)-1
\qquad(X\subseteq E(H)).
\qquad\text{(1)}
\]

First it suffices to consider edge sets \(X\) which contain no edges internal to a component of \(H-X\). In fact, if a deleted edge has both endpoints in one component, restore that edge. The component set does not change, but its Betti number increases by one. Restoring the edge decreases \(|X|\) by one and changes \(e(X)+2o(X)\) by either \(+1\) (even to odd) or \(-1\) (odd to even). In either case
\[
e(X)+2o(X)-|X|-1
\]
does not decrease. Repeating until every deleted edge joins different components shows that proving (1) for these restored edge sets suffices for all \(X\). In particular, for the remainder of the cut argument every component with vertex set \(C\) is the induced graph \(H[C]=G[C]\). Without this reduction an odd component of \(H-X\) could have even induced Betti number in \(G\).

Write \(t=|X|\), \(e=e(X)\), \(o=o(X)\) for such a restored deletion. Each component is nonempty and lies in \(V(H)\), so its boundary in \(G\) has size at least three. Consider an odd component \(G[C]\) with boundary size three. It contains a cycle, since its Betti number is positive. Its complementary induced graph contains \(x\) and \(y\). If the complementary graph were a forest with \(s\) vertices and \(q\) components, cubicity would give
\[
|\delta_G(C)|=3s-2(s-q)=s+2q\ge4
\]
because \(s\ge2\) and \(q\ge1\). This is impossible for a cut of size three. Thus its complement also contains a cycle and \(C\) is an odd shore in the sense of Section 1.

Let \(b\) be the number of odd components of \(H-X\) whose boundary in \(G\) has size three. Their vertex sets are disjoint odd shores avoiding \(x,y\), so the hypothesis of Lemma 2 gives \(b\le1\). Every other odd component has boundary size at least four, and every even component boundary size at least three.

Sum the boundary sizes over all components. Each edge of \(X\) is counted twice (it crosses between components), and each of the four edges from the deleted pair to \(H\) is counted once. Therefore
\[
2t+4=\sum_C|\delta_G(C)|\ge3e+4o-b.
\qquad\text{(2)}
\]
It follows that
\[
t\ge 2o+e-2+\frac{e-b}{2}
  \ge 2o+e-2-\frac12 .
\]
As \(t\) is an integer, \(t\ge2o+e-2\). We now use the even Betti number of \(H\). The sum of the Betti numbers of the components is
\[
\sum_C\beta(H[C])=\beta(H)-t+e+o-1 .
\]
Modulo two the left side equals \(o\); hence
\[
t\equiv e-1\pmod2.
\]
The integer \(2o+e-2\) has the other parity, so \(t\ge2o+e-1\), proving (1), first for restored edge sets and therefore for all \(X\).

In particular \(H\) satisfies Nebeský's criterion, and its even Betti number implies that it is one-face embeddable.

## 2.3. From the even cotree to a prescribed surplus edge

Choose a spanning tree \(T\) of \(H\) whose cotree has all components even-edge. Partition the cotree edges into adjacent pairs by the classical theorem above. In this application every vertex has degree at most three in \(H\) and at least one tree edge incident to it, so cotree maximum degree is at most two. We could equivalently pair successive edges on each even cotree path or even cycle.

For each pair, take its common vertex as its center. Let \(J_H\) be the set of all centers. Each center has degree exactly three in \(H\), two cotree edges (its pair) and one tree edge. In particular no center was adjacent in \(G\) to \(x\) or \(y\), since such a vertex has degree at most two in \(H\).

The centers are distinct, because their pairs are edge-disjoint and each center accounts for both cotree incidences there. Two centers cannot be adjacent by a cotree edge: that edge would belong to both of their distinct pairs. They cannot be adjacent by a tree edge either: adjacent leaves in a connected tree force that tree to have only two vertices, and in that case \(H\) is simple and there are no cotree centers. Thus \(J_H\) is independent. Deleting these tree leaves from \(T\) leaves a nonempty tree. All cotree edges touch a center, so
\[
H[V(H)\setminus J_H]=T-J_H
\]
is an induced tree.

Now set \(J=J_H\cup\{x,y\}\) and \(A=V(G)\setminus J\). The only edge of \(G[J]\) is \(xy\), since \(J_H\) is independent and disjoint from the neighborhoods in \(H\) of the two deleted vertices. The induced graph \(G[A]\) is exactly the tree just constructed.

There are \(\beta(H)/2\) cotree pairs and distinct centers, giving
\[
|J|=\beta(H)/2+2=n/4+1 .
\]
For any decycling set \(D\) whose complement is nonempty, there are at most \(n-|D|-1\) edges in \(G-D\). Counting its boundary in the cubic graph shows
\[
3|D|\ge |\delta_G(D)|
=3(n-|D|)-2|E(G-D)|
\ge n-|D|+2 .
\]
Thus \(|D|\ge\lceil(n+2)/4\rceil\); if its complement is empty this bound also holds directly. Our constructed set is therefore minimum. This proves Lemma 2, including the prescribed-edge assertion.

The construction uses the same classical pairing principle as the older results in [2, Sections 3--4]. Its new input here is the sufficient cut condition guaranteeing that the prescribed adjacent deletion is one-face embeddable, rather than the previously established general equivalences.

# 3. Choosing the edge: noncrossing and odd shores

We recall the elementary noncrossing property of odd minimum cuts, proving the version needed here. In a 3-edge-connected graph, two shores \(U,V\) of 3-edge-cuts cannot cross, where crossing means that all four sets
\[
P=U\cap V,\quad Q=U\setminus V,\quad R=V\setminus U,
\quad S=V(G)\setminus(U\cup V)
\]
are nonempty.

Suppose all four are nonempty. Write \(d(W)=|\delta_G(W)|\), and let \(m(W,Z)\) count edges joining disjoint sets \(W,Z\). Direct edge counting gives
\[
\begin{aligned}
6=d(U)+d(V)&=d(P)+d(S)+2m(Q,R),\\
6=d(U)+d(V)&=d(Q)+d(R)+2m(P,S).
\end{aligned}
\]
All four \(d\)-values are at least three. Hence they are all three and both diagonal edge counts \(m(Q,R),m(P,S)\) vanish. Put
\[
a=m(P,Q),\quad b=m(P,R),\quad c=m(Q,S),\quad d=m(R,S).
\]
The equality of the four quadrant cuts gives \(a+b=a+c=b+d=c+d=3\). Thus \(b=c\), whereas \(d(U)=b+c=3\), an impossibility. This direct proof also covers cuts sharing an edge.

To prove Theorem 1, first suppose there are no odd shores at all. Then any edge \(xy\) satisfies Lemma 2 and we are done.

Otherwise choose an inclusion-minimal odd shore \(C\). Select any \(x\in C\) and any edge \(xy\) incident with \(x\). Suppose for contradiction there are two disjoint odd shores \(B_1,B_2\) that avoid \(x\). For any odd shore \(B\) avoiding \(x\), noncrossing implies one of the following:
\[
B\cap C=\varnothing,\qquad B\subseteq C,\qquad
C\subseteq B,\qquad B\cup C=V(G).
\]
The second option is impossible by minimality of \(C\), since \(x\notin B\) makes that containment proper. The third is impossible because \(x\in C\). If \(B_1\cup C=V(G)\), then disjointness implies
\[
B_2\subseteq V(G)\setminus B_1\subseteq C .
\]
Again this is proper containment because \(x\notin B_2\), contradicting minimality. The symmetric argument excludes \(B_2\cup C=V(G)\). Both shores \(B_1,B_2\) must therefore be disjoint from \(C\). These three pairwise disjoint odd shores violate the hypothesis of Theorem 1.

Thus there do not even exist two disjoint odd shores avoiding the single vertex \(x\); in particular there are not two avoiding the endpoints of \(xy\). Lemma 2 applies and gives the desired coherent minimum decycling partition. By [1, Theorem 1.1] or [2, Theorem 3.10] its attainment of the natural lower bound also implies upper-embeddability. This completes the proof of Theorem 1.

# 4. Consequence for a path of canonical factors

The canonical decomposition of 3-connected cubic graphs by cyclic 3-edge-cuts is established work of Fouquet and Thuillier [4, Section 3] and is also recalled in [2, Theorem 6.1]. We use a path case of this decomposition, for which it is helpful to give a precise construction.

For two disjoint simple 3-connected cubic graphs \(L,M\), choose roots \(u\in V(L)\), \(v\in V(M)\). Their 3-sum deletes \(u,v\) and joins the three neighbors of \(u\) bijectively to the three neighbors of \(v\) by three new edges. These edges form its principal 3-edge-cut. The resulting graph is simple cubic and 3-connected, as in the standard operation in [2, Section 6]. For completeness, after deleting any at most two vertices of the sum, if there is at most one deletion per shore, each shore stays connected by 3-connectivity of its capped factor, and at least one matching edge survives. If both deletions are in one shore, every remaining component of that shore contains a surviving neighbor of the corresponding root: otherwise the capped factor minus those two vertices would be disconnected. All such components attach to the other, undeleted connected shore. This proves vertex-3-connectivity.

A **path of cyclically 4-edge-connected factors** here means a 3-sum along a list \(G_1,\ldots,G_r\) of disjoint simple 3-connected cubic graphs with no cyclic 3-edge-cut. For \(1<i<r\), specify two distinct roots of \(G_i\), its left and right root, and for the end factors only the root facing into the list. Glue consecutive factors successively, always using the facing roots and an arbitrary bijection of their three neighbors in the current graph. The roots at the two ends of each interface are removed. For \(r=1\) no roots or gluings are needed. We call these canonical factor paths; the cut correspondence below identifies their interfaces with the cyclic 3-edge-cuts. We do not require the two internal roots to be nonadjacent. We use the absence of a cyclic 3-edge-cut as the defining connectivity condition on the factors, so that graphs such as \(K_4\) with no cyclic cut are included.

**Corollary 3 (factor paths).** Every such path of factors whose resulting cubic graph has order divisible by four admits a coherent decycling partition. Equivalently, the number of factors with odd Betti number can be any odd positive integer; the remaining factors can have even Betti number. No separate upper-embeddability assumption is needed.

**Proof.** We justify the full cut structure of this composition, including gluing roots that are adjacent. For a 3-sum \(F=L*M\), any cyclic 3-edge-cut other than the principal cut is noncrossing with that cut by Section 3. Therefore one of its shores is properly contained in \(V(L)\setminus\{u\}\) or in \(V(M)\setminus\{v\}\). Suppose the former, with shore \(D\). Capping the side by restoring \(u\) replaces the matching edges at that side by the original root edges. It preserves the number of edges in the boundary of \(D\), so \(|\delta_L(D)|=3\). Its induced subgraph contains a cycle, and \(V(L)\setminus D\) has at least two vertices because \(D\) is a proper subset of the root-deleted shore. Both shores in \(L\) are connected by its 3-edge-connectivity. Moreover, in a cubic graph a connected shore of a 3-edge-cut on \(s\) vertices has \(s\) odd and Betti number
\[
(3s-3)/2-s+1=(s-1)/2 .
\]
Hence the complementary shore, having at least two and thus at least three vertices, also contains a cycle. The cut projects to a cyclic 3-edge-cut of \(L\). The argument on the \(M\) side is identical. Conversely, a cyclic 3-edge-cut of a factor lifts to one of the sum by replacing its root on the side containing that root by the complete other root-deleted factor. The boundary still has size three and both shores have at least three vertices, so both are cyclic. The principal interface likewise has two connected shores of at least three vertices.

Apply this cut correspondence inductively to the path construction. Let \(R_i\) be the surviving vertices originally belonging to factor \(G_i\), after its one or two roots have been removed (with none removed for the single-factor case). Each \(R_i\) is nonempty. At stage \(j+1\) the new factor has no cyclic 3-edge-cut of its own, and the surviving next gluing root of the old graph belongs to the last factor \(G_j\). Thus every earlier cut, which separates an initial segment of the factors from the final segment, lifts to the corresponding cut with the new factor attached on its final side. The new principal cut separates all earlier remaining vertices from the new factor. Therefore all cyclic 3-edge-cuts in the final graph are precisely the \(r-1\) interfaces, with shores
\[
R_1\cup\cdots\cup R_i
\quad\text{and}\quad
R_{i+1}\cup\cdots\cup R_r
\qquad(1\le i<r).
\]
This argument uses vertex shores rather than assuming the sets of cut edges are disjoint; adjacent roots can indeed cause two of the cuts to share an edge. The cut correspondence and canonical decomposition are classical [4, Lemmas 3.2--3.4 and Theorem 3.5]; the short proof here deals explicitly with this path case.

All initial-segment shores contain \(R_1\) and all final-segment shores contain \(R_r\). Hence a family of pairwise disjoint cyclic 3-edge-cut shores contains at most two members, regardless of their parities. In particular there cannot be three disjoint odd shores. Theorem 1 applies when the total order is divisible by four. Finally,
\[
\beta(L*M)=\beta(L)+\beta(M)-2
\]
by counting vertices and edges. It follows inductively that the parity of the final Betti number equals the parity of the number of odd-Betti factors. Since the order is divisible by four precisely when this Betti number is odd, the stated equivalence follows. This proves Corollary 3.

For example, take an arbitrary odd number at least three of disjoint 3-cubes as the factors, with arbitrary distinct internal roots and arbitrary port bijections. Each cube is 3-connected and has no cyclic 3-edge-cut: both cyclic shores of such a cut in the triangle-free cubic cube would need odd size at least five, more than its eight vertices. Each cube has odd Betti number five. These paths have arbitrarily many odd factors. They are not covered by the at-most-one-odd-factor condition of [1, Theorem 7.2]. They also have no triangles, because a 3-sum of triangle-free graphs across a matching cannot create a triangle crossing that matching. This illustrates that the conclusion is not confined to triangle-inflation constructions.

The corollary covers the 3-sum path of three odd factors for every choice of the two roots in its middle factor; no adjacency or distance restriction on the roots is used. It does not assert the same for arbitrary branched configurations of odd factors.

# 5. Checks, limitations and provenance

The accompanying Python program uses only the standard library. It checks the discrete inequality and parity used in Section 2, constructs fixed-seed examples from \(K_4\), \(K_{3,3}\) and the cube, enumerates their cyclic 3-edge-cut shores and compares them with the predicted path cuts. It enumerates near-independent complements of induced trees to verify the prescribed-edge conclusion on those examples, and on the smaller graphs it directly enumerates edge-deletion subsets of the exposed graph to check both (1) and the internal-edge restoration step. The output is in the accompanying verification log.

These finite checks are regression tests and do not establish either unbounded theorem. The mathematical proofs are the arguments in Sections 2--4.

The present note proves a sufficient odd-shore packing condition for simple 3-connected cubic graphs at order \(0\bmod4\), and the path consequence above. It neither proves that the packing condition is necessary nor decides Conjecture 1.5 for graphs with three or more pairwise disjoint odd shores. The old order-\(2\bmod4\) result for upper-embeddable cubic graphs is unchanged. We make no claim about the unresolved random-graph question of [1].

This is an AI-assisted research note subjected to internal independent mathematical and reproducibility review. That is not external peer review. Bounded searches of the mathematical literature and public code repositories located the cited stable-partition, ample-embedding and canonical-factor results, but not the particular packing criterion proved here. They do not establish absolute bibliographic priority.

# References

[1] R. Nedela, M. Seifrtová and M. Škoviera, *Decycling cubic graphs*, Discrete Mathematics **347** (2024), issue 8, article 114039. DOI: [10.1016/j.disc.2024.114039](https://doi.org/10.1016/j.disc.2024.114039). Published Conjecture 1.5; Theorems 1.1, 1.3, 1.4, 4.7, 5.3, 7.2; Remark 9.2.

[2] R. Nedela, M. Seifrtová and M. Škoviera, author manuscript *Decycling cubic graphs*, [arXiv:2309.11606v1](https://arxiv.org/pdf/2309.11606v1), 20 September 2023. Conjecture 1.5, printed p. 7; classical embedding/pairing tools in Section 3, Theorems 3.2--3.3 and Lemma 3.1; stable partitions Theorems 3.5--3.6, Corollary 3.8 and lower bound Theorem 3.10; ample embedding Theorem 4.3, printed pp. 19--20; cyclic connectivity Theorem 5.4; canonical factors and old gluing Theorems 6.1--6.2; Remark 8.2. This is a version of [1], not a separate independent result; the numbering here refers to this manuscript.

[3] L. Nebeský, *A new characterization of the maximum genus of a graph*, Czechoslovak Mathematical Journal **31** (1981), 604--613. DOI: [10.21136/CMJ.1981.101776](https://doi.org/10.21136/CMJ.1981.101776). [DML-CZ record](https://dml.cz/handle/10338.dmlcz/101776). We use the criterion as explicitly restated in [2, Theorem 3.3].

[4] J. L. Fouquet and H. Thuillier, *Decomposition of 3-connected cubic graphs*, Discrete Mathematics **114** (1993), 181--198. DOI: [10.1016/0012-365X(93)90365-Z](https://doi.org/10.1016/0012-365X(93)90365-Z). In particular Section 3, Lemmas 3.2--3.4 and Theorem 3.5, printed pp. 184--186, establish the cyclic-3 decomposition framework and uniqueness.
