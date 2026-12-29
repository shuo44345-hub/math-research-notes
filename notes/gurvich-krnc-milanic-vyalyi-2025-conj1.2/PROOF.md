# A forbidden seven-vertex obstruction for adjacent-rooted paths

**A research note on Gurvich–Krnc–Milanič–Vyalyi, Conjecture 1.2 (2025).**

## 1. Statement

All graphs are finite and simple. An ordered induced path \(a,b,c\) of length two has roots \(a,b\). An extension consists of two additional vertices \(x,y\) such that the five vertices induce precisely the four edges \(xa,ab,bc,by\). It is closable if \(x,y\) can be joined by a path whose internal vertices lie outside the closed neighborhood of \(\{a,b,c\}\). The rooted path is avoidable if every extension is closable. In particular, a path admitting no extension is avoidable. We use the explicit reformulation of Conjecture 1.2 in [1], p. 4: the neighborhood removed for closure is that of the original three path vertices, not the whole extension.

Let \(F\) be the seven-vertex graph obtained from a chordless cycle \(x,a,b,c,d,x\) by adding a vertex \(y\) adjacent to exactly \(b,d\) on the cycle, and a pendant vertex \(z\) adjacent to \(y\). Thus the complete edge list of \(F\) is
\[
 xa,\ ab,\ bc,\ cd,\ dx,\ by,\ dy,\ yz.
\]

**Theorem.** Every graph containing an induced \(P_3\), but containing no avoidable \(P_3\) rooted at its first two vertices, contains an induced copy of \(F\). Consequently, Conjecture 1.2 holds for all induced-\(F\)-free graphs.

In particular the conclusion holds for every induced-banner-free or induced-\(C_4\)-free graph. The claw-free and line-graph cases are immediate even without this theorem: an induced fork contains an induced claw, so none of their rooted paths admits an extension. This is a partial solution; it does not settle the conjecture on general graphs.

## 2. Proof

We use the avoiding-bag method introduced by Gurvich, Krnc, Milanič and Vyalyi [1, §5.2]. We recall and verify the particular properties needed here; these are their Lemmas 5.3–5.6 and the associated maximality argument. The choice of the actual nonclosable extension, and the forced induced seven-vertex configuration, are the additional steps.

Suppose \(G\) contains an induced \(P_3\) but no avoidable copy with these roots. Write \(N[S]\) for the closed neighborhood of a vertex set. An avoiding-bag sequence is a list of nonempty connected vertex sets \(B_1,\dots,B_m\), pairwise disjoint and anticomplete, such that its core
\[
 C=G-\bigcup_{i=1}^m N[B_i]
\]
contains an induced \(P_3\). At least one nonempty such sequence exists: choose a nonclosable extension \(x,a,b,c,y\) of some ordered \(P_3\), and use the single bag \(\{x\}\); the path \(y,b,c\) survives outside \(N[x]\). Fix a sequence of lexicographically maximum size vector \((|B_1|,\dots,|B_m|)\), with proper extensions of a vector considered larger. This is possible because the graph is finite. In the proof below we identify the core with its vertex set where convenient.

**Core property.** For any \(w\in C\), the induced graph \(C-N_C[w]\) is a disjoint union of cliques. Otherwise it contains an induced \(P_3\), and appending the singleton bag \(\{w\}\) increases the size vector.

**Boundary property.** If \(w\notin C\) has a neighbor in \(C\), then \(C-N_G[w]\) is also a disjoint union of cliques. Indeed, \(w\) lies in no bag, since it has a neighbor in \(C\); it has a neighbor in at least one bag. Let \(i\) be the first such bag. Replacing \(B_i\) with \(B_i\cup\{w\}\), and discarding the bags after \(i\), would preserve connectivity and mutual anticompleteness, and increase the size vector. If \(C-N_G[w]\) contained a \(P_3\), that path would remain in the new core, contradicting maximality.

**Common-bag property.** Suppose \(p,q\in C\), \(u,v\notin C\), \(pu,qv\in E(G)\) but \(pv,qu,uv\notin E(G)\). Then \(u,v\) have neighbors in some common bag. To see this, let \(i,j\) be the first bags adjacent to \(u,v\) respectively; interchange the pairs if necessary to arrange \(i\le j\). If \(u\) has a neighbor in \(B_j\), the assertion holds. Otherwise \(j>i\), and \(v\) has no neighbor in \(B_i\). Choose a neighbor \(v'\in B_j\) of \(v\). The induced path \(q,v,v'\) is disjoint from and anticomplete to \(B_i\cup\{u\}\) and all earlier bags: this follows from the first-bag indices, the anticompleteness of the bags, \(q\in C\), and \(qu,uv\notin E(G)\). Thus replacing \(B_i\) by \(B_i\cup\{u\}\) and truncating the sequence leaves this \(P_3\) in the resulting core, again contradicting maximality. This proves the property.

Now fix any ordered induced \(P_3\), \(a,b,c\), inside \(C\), and choose a nonclosable extension with \(x\) attached to \(a\) and \(y\) attached to \(b\). We claim
\[
 x\in C,\qquad y\notin C.
\]
If \(x\notin C\) and \(y\in C\), then \(y,b,c\) is an induced \(P_3\) anticomplete to \(x\), violating the boundary property. If both are outside \(C\), the common-bag property gives a bag adjacent to both, and a shortest path through that connected bag closes the extension because the bag is anticomplete to \(C\). Finally if both are inside \(C\), the path \(y,b,c\) is anticomplete to \(x\), violating the core property. The claim follows.

Apply the same claim to a nonclosable extension of the reversed ordered path \(c,b,a\). Its new endpoint \(d\) adjacent to \(c\) belongs to \(C\), and \(d\) is nonadjacent to \(a,b\). It is distinct from \(x\) since \(x\) is nonadjacent to \(c\). If \(xd\) were absent, the induced path \(x,a,b\) in \(C\) would be anticomplete to \(d\), which contradicts the core property. Hence \(x,a,b,c,d\) induce a chordless five-cycle.

In the original extension, \(y\) is adjacent to \(b\), and not adjacent to \(x,a,c\). It has a neighbor in \(C\), so the boundary property applies. If \(yd\) were absent, the induced path \(c,d,x\) would survive in \(C-N_G[y]\), impossible. Therefore \(yd\) is present, and \(y\) has exactly the two required cycle neighbors \(b,d\).

Since \(y\notin C\) and has a neighbor in \(C\), it lies in no bag and has a neighbor \(z\) in some bag. That bag is anticomplete to \(C\). The induced subgraph on \(x,a,b,c,d,y,z\) is precisely \(F\), proving the theorem. \(\square\)

## 3. Scope and examples

The graph \(F\) itself contains the following induced graphs:

- \(C_5+K_1\) (the five-cycle and \(z\));
- \(P_5\) (the path \(z,y,b,a,x\));
- a banner (a chordless four-cycle \(y,b,c,d,y\) and its pendant \(z\));
- a claw (center \(y\), leaves \(b,d,z\)).

Thus the \(F\)-free theorem contains the previously known \((C_5+K_1)\)-free and \(P_5\)-free cases and also gives the entire banner-free class. The inclusion of the claw-free class is evident from the fork definition and is not claimed as an additional advance. The subcubic theorem in [1] is separate, not subsumed by \(F\)-freeness (indeed \(F\) is subcubic).

For a connected example outside all three previously stated classes, take the disjoint chordless cycles \(0,1,2,3,4,0\) and \(5,6,7,8,5\), add the bridge \(05\), and a new leaf \(9\) adjacent to \(5\). This cactus is \(F\)-free: in \(F\), the displayed five-cycle and four-cycle share the two edges \(bc,cd\), whereas in a cactus each edge is on at most one simple cycle. The example has maximum degree four, an induced \(C_5+K_1\) using vertex \(6\), and the induced path \(2,1,0,5,6\). It also contains a banner and a claw, so the new class is strictly broader than the latter two classes as well.

A nontrivial example is the classical Hoffman--Singleton graph, for which the conjecture is not vacuous even at the level of individual rooted paths. For completeness use the pentagon/pentagram construction: the vertices are \(R(i,j)\) and \(B(i,j)\) for \(i,j\in\mathbb F_5\). Within each fixed \(i\), join red vertices at differences \(\pm1\) and blue vertices at differences \(\pm2\) of the second index. Cross-color edges are \(R(i,j)B(k,l)\) exactly when \(l=ik+j\). This is a 7-regular graph. There are no triangles: the two vertices of any same-color edge have no common opposite-color neighbor. There are also no four-cycles. A monochromatic four-cycle is impossible within a five-cycle; a four-cycle with one vertex of one color and three of the other would require the ends of a same-color two-edge path to have a common opposite-color neighbor, but they have distinct second indices and the same first index. An alternating four-cycle would require two distinct red vertices to have two common blue neighbors, contradicting the linear equation \(ik+j=i'k+j'\), which has at most one solution \(k\) for distinct red vertices. Finally a four-cycle with a red edge and a blue edge would require the second-index difference \(\pm1\) on the red edge to equal \(\pm2\) on the blue edge, since both first indices are fixed; impossible in \(\mathbb F_5\).

Thus this graph is \(F\)-free. A red five-cycle has at most 25 outside neighbors, so at least 20 vertices are anticomplete to it and it contains an induced \(C_5+K_1\). The vertices \(R(0,0),R(0,1),R(0,2),B(0,2),B(0,4)\), in that order, induce \(P_5\). Furthermore for *every* ordered induced \(P_3=a,b,c\), choose \(x\in N(a)\setminus\{b\}\) and \(y\in N(b)\setminus\{a,c\}\). These choices are available by regularity, and the absence of triangles and four-cycles guarantees the five vertices induce the desired fork. In particular no rooted \(P_3\) is simplicial. This example witnesses a genuine new range of the theorem beyond the previously stated graph classes and the trivial no-extension condition.

## 4. Prior scope and provenance

The original conjecture is Conjecture 1.2 in [1], p. 4. Its Theorem 1.10 and §5.2 (especially Lemmas 5.3–5.7 and the discussion on pp. 33–35) establish the earlier cases for subcubic and \((C_5+K_1)\)-free graphs. The \(P_5\)-free case is discussed in [1] in connection with [2]. The related later work [3] explicitly distinguishes the still-open induced adjacent-rooted path case from the non-induced setting.

The proof above extends the avoiding-bag arguments in [1]. It claims only the indicated forbidden-induced-subgraph sufficient condition, not the entire conjecture, not a new proof of the original established cases, and not an absolute priority assertion. Targeted searches of the original title, question identifier, two-rooted path and claw-free/banner-free variants, and public code repositories found no prior statement of this same sufficient condition. The work was developed with AI assistance and checked independently by two AI reviewers; it has not been peer reviewed.

### References

1. V. Gurvich, M. Krnc, M. Milanič, M. Vyalyi, *Avoidability beyond paths*, Electronic Journal of Combinatorics 32(2) (2025), #P2.27. [doi:10.37236/13023](https://doi.org/10.37236/13023), [publisher PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i2p27/pdf/).
2. M. Chudnovsky, S. Norin, P. Seymour, S. Turcotte, *Cops and robbers on P5-free graphs*, SIAM Journal on Discrete Mathematics 38(1) (2024), 845–856, [doi:10.1137/23M1549912](https://doi.org/10.1137/23M1549912).
3. V. Gurvich, M. Krnc, M. Milanič, M. Vyalyi, *Non-induced inherent graphs*, [arXiv:2611.06636v1](https://arxiv.org/abs/2611.06636v1), 5 November 2026, p. 3.
