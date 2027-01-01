# A girth-dependent singleton-removability criterion for nearly bipartite cubic graphs

**Partial progress on Hoffmann-Ostenhof's 2020 3-edge-colouring conjecture (Open Problem Garden 60046; Mattiolo, Conjecture 1.6; Luo--Hao--Zhang, Conjecture 1.1).**

Research note, 1 January 2027.

## Abstract

A conjecture of Arthur Hoffmann-Ostenhof asks whether a connected cubic graph with a proper 3-edge-colouring has an edge whose deletion followed by suppression of its degree-two endpoints preserves 3-edge-colourability. Let \(G\) be simple, connected and cubic, of girth \(g\ge5\), and let \(X\) be contained in a perfect matching of \(G\), with \(G-X\) bipartite. Write \(k=|X|\). We prove that \(G\) has an individually 4-removable edge if either \(2k<g\) or

\[
 k<\frac{\mathcal B(3-2/g,g)}{3g},
\]

where \(\mathcal B(d,g)\) is the average-degree Moore bound. In particular \(k<2^{\lfloor(g-1)/2\rfloor}/(3g)\) suffices. The exponential criterion follows from a structural obstruction: in the absence of an individually removable edge, a suitable ordering of the matching pairs has at most \(6b\) edges across every pair-prefix, where \(b\le k\) is the number of matching edges internal to a bipartition of \(G-X\). We establish this using a modulo-four flow, a directed ear ordering, and the irregular Moore bound. An illustrative infinite family has large girth, is non-Hamiltonian, contains a Petersen minor, and has minimum bipartizing edge-deletion number \(100\). The unrestricted conjecture remains open.

## 1. Problem and scope

The original problem was posted by Arthur Hoffmann-Ostenhof on 28 April 2020 [1]. For a connected cubic graph with more than two vertices and a proper 3-edge-colouring, it asks for an edge \(e\) such that suppressing the degree-two vertices in \(G-e\) gives a cubic graph that is still properly 3-edge-colourable. This is also formulated as the existence of a 4-removable edge in a cubic graph admitting a nowhere-zero 4-flow. Here an individually 4-removable edge means an edge \(e\) for which \(G-e\), without removing any other edge, has a nowhere-zero 4-flow. The two forms use the classical equivalence between proper 3-edge-colourability of a cubic graph and existence of a nowhere-zero 4-flow. We shall verify both formulations directly in our construction.

The problem is Conjecture 1.6 in Mattiolo [2, p. 3] and Conjecture 1.1 in Luo--Hao--Zhang [3]. There is important earlier work. Mattiolo [2, Theorem 1.2 and Corollary 1.7] obtains a nonempty removable set of at most one sixth of the edges, and proves singleton removability in bipartite cubic graphs. In fact his general removable-set construction leaves a nowhere-zero 3-flow, which is stronger than merely leaving a nowhere-zero 4-flow but is not a singleton conclusion. Luo--Hao--Zhang [3] distinguish the stronger sufficient condition that a bicoloured circuit has a chord, and prove their Conjecture 1.2, hence the individual-edge conclusion, for Petersen-minor-free graphs (Theorem 1.6) and for properly 3-edge-colourable cubic graphs of girth at most seven (Theorem 4.1). The paper also records the old planar and Hamiltonian cases. We use only the statements visible in the official publisher preview of [3], not inaccessible details of its proofs. Throughout, the Petersen graph is denoted by \(P_{10}\), not a path with ten vertices.

A bounded search of publicly available GitHub research notes found a closely relevant earlier AI-generated report [4]. Its full pinned output claims, among other things, the existence of an individually removable edge when at most six edges of a perfect matching can be deleted to make the graph bipartite. It also claims a nonempty 4-removable matching of size \(O(\sqrt{\log n/\log\log n})\) in the general case, using a different double-Moore-bound argument. Its associated search-result excerpt reports a previous claimed short-cycle result that every circuit of length at most nine contains an individually removable edge. These are acknowledged as prior claims, not described as independently reproduced or peer-reviewed results. We make no claim to these scopes. The same pinned output contains the modulo-four bypass and strongly connected component ear-count observations on which our proof builds. We provide self-contained proofs of these preliminary observations. The new step here is control of **every prefix of an ear ordering**, which converts the absence of a bypass into a global cut bound and hence a growing near-bipartite range. The resulting criterion permits an unbounded number of bipartizing edges as the girth increases.

Our theorem neither identifies all individually removable edges nor claims the stronger bicoloured-chord assertion of [3], nor the later Black and White Cycle Conjecture posted by Hoffmann-Ostenhof in September 2026. It is a sufficient condition for one edge. We restrict to simple finite graphs of girth \(g\ge5\), which includes the high-girth residual range. Our hypotheses imply proper 3-edge-colourability: indeed \(G-M\), where \(M\) is the given perfect matching, is a spanning 2-regular subgraph of the bipartite graph \(G-X\), so its circuits are all even. Colour these circuits alternately with two colours and the matching with the third.

## 2. Main statements

For real \(d\ge2\) set

\[
\begin{aligned}
 \mathcal B(d,2r)&=2\sum_{i=0}^{r-1}(d-1)^i,\\
 \mathcal B(d,2r+1)&=1+d\sum_{i=0}^{r-1}(d-1)^i
 \qquad (r\ge1).
\end{aligned}
\]

These are the Moore expressions appearing in the theorem of Alon, Hoory and Linial for irregular graphs [5, Theorem 1].

**Theorem 1.** Let \(G\) be a finite simple connected cubic graph of girth \(g\ge5\). Suppose \(M\) is a perfect matching and \(X\subseteq M\) is such that \(G-X\) is bipartite, with \(k=|X|\). If at least one of the conditions

\[
 2k<g,\qquad
 k<\frac{\mathcal B(3-2/g,g)}{3g}
\]

holds, then there exists an edge \(e\in E(G)\setminus M\) such that \(G-e\) has a nowhere-zero 4-flow, and the cubic graph obtained by suppressing the degree-two endpoints of \(e\) is properly 3-edge-colourable.

In particular, a sufficient condition is

\[
 k<\frac{2^{\lfloor(g-1)/2\rfloor}}{3g}.
\]

All three inequalities are strict as stated. The first is an additional simple estimate. The second is useful for sufficiently large girth and exponentially enlarges the number of exceptional matching edges allowed by a constant-size criterion.

Here is the underlying structural assertion. A matching-pair prefix is the union of the endpoints of an initial segment of an ordering of \(M\). The edge boundary of a vertex set \(S\), denoted by \(\partial_G S\), consists of the edges with exactly one endpoint in \(S\).

**Theorem 2 (layout obstruction).** Adopt the hypotheses of Theorem 1, and fix any bipartition \(A,B\) of \(G-X\). Let

\[
 b=\bigl|\{uv\in M:\{u,v\}\subseteq A
                    \text{ or }\{u,v\}\subseteq B\}\bigr|.
\]

Then \(b\) is even and \(b\le k\). If there is no individually 4-removable edge of \(G\) outside \(M\), then \(b>0\) and the matching pairs can be ordered in such a way that every pair-prefix \(S\) satisfies

\[
 |\partial_G S|\le6b.
\]

Consequently, ordering the vertices within each pair consecutively gives a vertex ordering of cutwidth at most \(6b+3\), where cutwidth of an ordering is the maximum number of crossing edges over all its vertex-prefixes.

We prove Theorem 2 first, including the flow and ear-count ingredients, and then derive both estimates of Theorem 1.

## 3. The directed graph associated to a bipartizing matching

Let \(F=G-M\). All \(F\)-edges join \(A\) to \(B\), and \(F\) is a spanning 2-factor. Since each \(F\)-circuit has the same number of vertices in \(A\) and \(B\), we have \(|A|=|B|\). If \(s_A\) matching edges lie entirely in \(A\), \(s_B\) lie entirely in \(B\), and \(c\) matching edges cross, then

\[
 |A|=2s_A+c,\qquad |B|=2s_B+c.
\]

Thus \(s_A=s_B=:s\), so \(b=2s\). Every internal matching edge must belong to \(X\), since all edges of \(G-X\) cross the bipartition. In particular \(b\le k\). Edges of \(X\) which already cross need not be counted in \(b\).

Orient every \(F\)-edge from \(A\) to \(B\). Contract each edge of \(M\) to a vertex, retaining the orientations of \(F\)-edges. Call the directed graph \(D\), and let \(Q\) be its underlying undirected graph. Its vertices represent the matching pairs. There are \(s\) vertices of outdegree four and indegree zero (the \(A\)-pairs), \(s\) vertices of indegree four and outdegree zero (the \(B\)-pairs), and all other vertices have indegree two and outdegree two. We call the last vertices balanced. The underlying graph is 4-regular; the matching edges themselves are contracted and are not edges of \(D\).

The graph \(Q\) is simple. A loop would correspond to a second edge with the same endpoints as a matching edge, impossible in \(G\). Two parallel edges between distinct matching pairs would lift to a cycle of length at most four in \(G\): at each pair, join their endpoints along the matching edge if they are different, and do not use that matching edge if their endpoints coincide. Two distinct original edges cannot coincide at both pairs. Girth at least five therefore excludes parallel edges.

More generally, any simple undirected cycle of length \(j\) in \(Q\) lifts to a simple cycle of length at most \(2j\) in \(G\). Use the original \(F\)-edge corresponding to each cycle edge and connect consecutive \(F\)-edges within each matching pair, using its matching edge just when necessary. Each matching pair is visited once, distinct pairs have disjoint endpoints, and the resulting closed walk has no repeated vertices except its start and finish. Hence it is a cycle. In particular

\[
 \operatorname{girth}(Q)\ge\lceil g/2\rceil.
\]

This applies to directed cycles in \(D\) as well.

## 4. A directed bypass gives one individually removable edge

Call an arc \(a:u\longrightarrow v\) of \(D\) bypassable if there is a directed \(u\)-\(v\) path using only arcs other than \(a\). Such a path may be chosen simple.

**Lemma 3 (bypass).** If \(D\) has a bypassable arc \(a\), then the corresponding edge \(e\in F\) of \(G\) is individually 4-removable.

**Proof.** Keep the \(A\)-to-\(B\) orientation of \(F\) and orient each edge of \(M\) arbitrarily. Assign residue \(1\) modulo four to each oriented \(F\)-edge and residue \(2\) to each oriented matching edge. This is a nowhere-zero \(\mathbb Z_4\)-flow on \(G\). At a vertex in \(A\), the two outgoing \(F\)-edges contribute \(2\) to the outward sum, and at a vertex in \(B\) the two incoming \(F\)-edges contribute \(-2\). The matching edge contributes either \(2\) or \(-2\), which cancels either sum modulo four.

Choose an alternative simple directed path from the tail of \(a\) to its head. It lifts to a path in \(G\) using the corresponding \(F\)-edges in their forward directions. At each internal matching pair it enters its \(B\)-endpoint and leaves its \(A\)-endpoint; this pair must be balanced, and the connecting matching edge is used once. At the initial and terminal pairs, insert the matching edge if needed to connect to the respective endpoints of the original edge \(e\). Since the contracted path was simple, the lifted path together with \(e\) traversed backwards is a simple cycle of \(G\). It does not use any matching edge twice.

Add one unit of flow around this cycle. Forward \(F\)-edges on the alternative path change from \(1\) to \(2\); a used matching edge changes from \(2\) to \(1\) or \(3\), according to orientation. Only \(e\), traversed backwards, changes from \(1\) to \(0\). All remaining edges retain nonzero residues, and conservation still holds. Thus the restriction to \(G-e\) is a nowhere-zero \(\mathbb Z_4\)-flow.

The edge \(e\) belongs to the cycle just constructed, so \(G-e\) remains connected. Suppress its two degree-two endpoints, keeping the nonzero residues along each suppressed path with the path given a consistent orientation. Conservation at degree-two vertices gives an induced nowhere-zero \(\mathbb Z_4\)-flow on the resulting cubic graph. Girth at least five excludes a loop originating from a two-edge or three-edge cycle; any parallel edges in the suppressed graph do not affect the following argument.

At a cubic vertex of a nowhere-zero \(\mathbb Z_4\)-flow, an even number of incident edges have odd residues, by reduction modulo two. There cannot be zero: three residues equal to \(2\) give nonzero sum \(2\) modulo four regardless of orientation. Thus exactly two edges have odd residues and the third has residue \(2\). The odd-residue edges form a 2-factor. Its cycles are even. Indeed the two signed outward odd residues at a vertex must coincide, both \(1\) or both \(3\), to cancel the outward residue \(2\) of the third edge. Traversing an odd-residue cycle, its edge residue with sign in the direction of traversal must therefore change sign at every successive vertex. An odd residue cannot equal its own negative modulo four. The cycle length is even. Assign two alternating edge colours on this 2-factor and the third colour on the remaining perfect matching. This is a proper 3-edge-colouring.

For completeness, a proper 3-edge-colouring of the suppressed cubic graph gives a nowhere-zero integral 4-flow: orient each cycle in each of two bicoloured 2-factors and sum their integer cycle flows with respective coefficients \(1\) and \(2\). Common edges carry one of the values \(\pm1,\pm3\), other edges carry \(\pm1\) or \(\pm2\), and the sum is nowhere zero. Subdividing back the suppressed edges preserves the flow. Hence \(G-e\) has a nowhere-zero 4-flow in either formulation. \(\square\)

This bypass observation is used in [4]. The preceding proof verifies it directly, including the matching-pair lifting and the passage to a proper 3-edge-colouring.

## 5. Ear orderings in the absence of a bypass

For the rest of the argument, suppose that every edge of \(F\) is nonremovable. By Lemma 3 no arc of \(D\) is bypassable.

A strongly connected component is a maximal vertex set on which there are directed paths in both directions between every pair of vertices. Contracting such components gives the condensation directed acyclic graph. Because no arc is bypassable, there is at most one condensation arc between any specified ordered pair of components: if two distinct arcs join the same ordered pair, strong connectivity inside the first and the second provides an alternate path for either arc using the other. All paths inside the components avoid the arc being bypassed. The condensation therefore has no parallel arcs. Being acyclic, it has no oppositely oriented arcs between the same two components either.

Any nontrivial strongly connected component \(C\) consists of balanced vertices: a vertex of indegree zero or outdegree zero cannot belong to one. Put \(t=|C|\), let \(a(C)\) be its number of internal arcs, and let \(\kappa(C)\) be its number of incoming arcs from outside. Since all its vertices are balanced with indegree and outdegree two,

\[
 a(C)=2t-\kappa(C),\qquad
 |\{uv\in E(D):u\in C,\ v\notin C\}|=\kappa(C).
\]

**Lemma 4 (all-arc ear decomposition and prefix bound).** Suppose \(C\) is a nontrivial strongly connected component and no arc of \(D\) is bypassable. There is an ordering of \(C\) such that each initial set \(W\subseteq C\) satisfies

\[
 2|W|-a_C(W)\le\kappa(C),
\]

where \(a_C(W)\) is the number of arcs with both endpoints in \(W\). Moreover,

\[
 \kappa(C)\ge\lceil g/2\rceil.
\]

**Proof.** Start with any simple directed cycle in \(C\), of length \(\ell\). It has length at least \(\lceil g/2\rceil\) by Section 3. In a strongly connected directed graph, a proper strongly connected subgraph can be enlarged by a directed ear having both endpoints in the current subgraph and at least one internal vertex outside it, with all internal vertices distinct and outside the current subgraph. Indeed choose an outgoing arc from the current set to the outside, and then a shortest path from its outside endpoint back to the current set. That arc and path form the ear; the two endpoints in the old set may coincide. The enlargement remains strongly connected.

Choose ears until all vertices have been included. If any arc of \(D[C]\) were omitted from the resulting spanning strongly connected subgraph, it would have an alternate directed path in that subgraph and hence be bypassable. Thus no arc is omitted. The same holds at every completed stage for every arc with both endpoints already present, since the strongly connected subgraph at that stage provides an alternate path for any missing internal arc.

Let the ears add \(m_1,\ldots,m_q\) new internal vertices respectively. Each \(m_i\ge1\), and its ear adds \(m_i+1\) arcs. The initial cycle has \(\ell\) vertices and \(\ell\) arcs, so

\[
 t=\ell+\sum_{i=1}^q m_i,\qquad
 a(C)=\ell+\sum_{i=1}^q(m_i+1).
\]

Using \(a(C)=2t-\kappa(C)\) gives

\[
 \kappa(C)=\ell+\sum_{i=1}^q(m_i-1)\ge\ell .
\]

This proves the asserted lower bound on the external incoming arcs.

Now put the vertices of the initial cycle in directed cyclic order, starting at an arbitrary vertex. In the order the ears were added, append their internal vertices in directed path order. Define the deficit of a prefix \(W\) to be \(2|W|-a_C(W)\).

At a completed stage, the subgraph is strongly connected and contains every arc between its vertices, so its deficit is exactly

\[
 \ell+\sum_{i\text{ already completed}}(m_i-1).
\]

The deficit is nondecreasing over completed stages, with final value \(\kappa(C)\).

We also need partial stages. On a proper nonempty prefix of \(j<\ell\) vertices of the initial cycle, at least \(j-1\) cycle arcs are present. Its deficit is at most \(j+1\le\ell\). The empty prefix has deficit zero. On a partially appended ear with \(j<m_i\) of its new vertices, there are at least \(j\) new arcs with both endpoints in the enlarged set, namely the initial segment of the ear from its old endpoint. If the preceding completed deficit is \(\delta\), the enlarged deficit is at most \(\delta+j\le\delta+(m_i-1)\), the next completed deficit. The full ear is covered by the completed-stage formula. This covers an ear returning to its starting vertex, and an ear with \(m_i=1\) has no nonempty proper partial stage.

All prefix deficits are therefore at most \(\kappa(C)\). \(\square\)

The bound on the number of incoming arcs in Lemma 4 is the ear-count observation already used in [4]. The prefix part is stronger than a bound on the length of the initial circuit. The ear-count formula alone does not bound the total number of vertices by the external indegree, because an ear with exactly one new internal vertex contributes zero to the completed deficit. We control partial prefixes instead of incorrectly bounding component order.

## 6. Proof of the layout obstruction

Choose a topological order of the condensation. For a union \(P\) of a prefix of complete components, every boundary arc points out of \(P\). Summing outdegree minus indegree over the vertices of \(P\), the number of boundary arcs is four times the difference between the number of pure sources and pure sinks it contains. All other vertices are balanced. There are \(s=b/2\) pure sources altogether, so

\[
 |\partial_Q P|\le4s=2b .
\]

This applies to every complete-component prefix, including the empty one. In particular, before any nontrivial component \(C\) is appended, all its incoming external arcs are in the boundary of the preceding prefix. Thus

\[
 \kappa(C)\le2b.
\]

If \(b=0\), all vertices are balanced and every complete-component prefix has zero boundary. Since \(D\) then has vertices of outdegree two, it contains a directed cycle: follow arcs until a vertex repeats. The cycle's nontrivial component would have positive \(\kappa(C)\) by Lemma 4, a contradiction. Hence \(b>0\).

Within each nontrivial component use the vertex ordering of Lemma 4. Within a singleton component use its only vertex. Concatenate these orders according to the chosen topological order. Let \(P\) be the completed components preceding the current one, and let \(W\) be an initial vertex set in that component. A singleton component has no nonempty proper partial stage. Otherwise \(Q\) is 4-regular, and its edges internal to \(W\) are exactly the arcs counted by \(a_C(W)\). Lemma 4 gives

\[
 |\partial_Q W|=4|W|-2a_C(W)
 \le2\kappa(C)\le4b .
\]

Consequently every prefix of the concatenated order, including one ending inside a component, has

\[
 |\partial_Q(P\cup W)|
 \le|\partial_Q P|+|\partial_Q W|
 \le2b+4b=6b .
\]

A prefix of contracted vertices corresponds to a union \(S\) of matching pairs of \(G\). Every inter-pair edge is an \(F\)-edge, and all matching edges have both endpoints inside or both outside \(S\). Hence its boundary size in \(G\) is exactly its boundary size in \(Q\). Expanding the ordered vertices of \(Q\) into their matching pairs proves Theorem 2. If the two vertices within each pair are put consecutively in a vertex ordering of \(G\), a prefix ending partway through a pair differs from a completed pair-prefix by one vertex, so its number of crossing edges increases by at most three. This proves the cutwidth assertion. \(\square\)

The proof does not require the condensation to be strongly connected or its components to have bounded order. Precisely the latter potential difficulty is resolved by the ear-prefix deficit.

## 7. Proof of Theorem 1

Continue to suppose, for contradiction, that no edge outside \(M\) is individually removable.

### 7.1. Linear girth criterion

Suppose \(g>2k\). Since \(b\le k\) and \(b=2s>0\) in the no-bypass case, we have \(\lceil g/2\rceil>2s\).

The only components of indegree zero in the condensation are the \(s\) singleton pure sources: a balanced singleton has indegree two, a pure sink has indegree four, and a nontrivial component has indegree at least \(\lceil g/2\rceil>0\) by Lemma 4. There are no loops in \(D\), so the stated singleton indegrees are external to their components. Start a topological order with all \(s\) pure sources. Following them, take the first \(s\) nonsource components. There are at least \(s\) such components because the \(s\) pure sinks are distinct singleton components. Every one of these first \(s\) nonsource components must be a singleton. Indeed a nontrivial component appearing among them would have at least \(\lceil g/2\rceil>2s\) incoming arcs, whereas it has at most \(2s-1\) preceding components, with at most one arc from each such component into it.

The resulting prefix has exactly \(2s=b\) contracted vertices. Each of its \(s\) nonsource vertices has at least two incoming arcs, all from within the prefix. Counting arcs by head, the induced subgraph has at least \(2s=b\) arcs. Its underlying undirected graph is simple, so it has a cycle of length at most \(b\), as a forest on \(b\) vertices has at most \(b-1\) edges. Lifting gives a cycle of \(G\) of length at most \(2b\le2k<g\), a contradiction.

This proves the first condition in Theorem 1.

### 7.2. Exponential criterion from the pair-prefix

By Theorem 2, \(b>0\), \(b\) is even, and we have an ordering of matching pairs with boundary at most \(6b\) for each pair-prefix. If \(N=|M|\) is the total number of matching pairs, choose a prefix of length

\[
 L=\min\{N,3gb/2\}.
\]

The second entry is an integer because \(b\) is even. Let \(S\) be the union of these matching pairs. Then \(S\ne\varnothing\), \(|S|=2L\le3gb\), and \(|\partial_G S|\le6b\). If \(L=N\), then \(G[S]=G\) has average degree three. Otherwise \(2L=3gb\), and degree counting in the cubic graph gives

\[
 2|E(G[S])|=3|S|-|\partial_G S|.
\]

Thus the average degree of \(G[S]\) is at least

\[
 \frac{2|E(G[S])|}{|S|}
 \ge3-\frac{6b}{3gb}
 =3-\frac2g .
\]

In either case \(G[S]\) has average degree at least \(3-2/g>2\), so it has a cycle. It has no cycles of length less than \(g\).

Apply the theorem of Alon, Hoory and Linial [5, Theorem 1]: a graph of girth \(g_0\) and average degree at least \(d\ge2\) has at least \(\mathcal B(d,g_0)\) vertices. It does not require regularity; their proof explicitly removes vertices of degree less than two if needed. The theorem applies to the induced graph here whether or not it is connected. The Moore expressions are nondecreasing in the girth for \(d\ge2\): the difference between the even and following odd expression is \((d-1)^r\), and between the odd and following even expression it is also \((d-1)^r\), for the displayed expressions with \(r\ge1\). Thus

\[
 3gb\ge|S|\ge\mathcal B(3-2/g,g).
\]

Since \(k\ge b\), in the absence of an individually removable edge outside \(M\) it is necessary that

\[
 \boxed{\displaystyle
 k\ge b\ge\frac{\mathcal B(3-2/g,g)}{3g}.}
\]

This contradicts the second strict hypothesis of Theorem 1. The Moore bound has been applied to the graph induced by whole matching pairs in the **original cubic graph**, not the contracted 4-regular graph. This distinction improves the exponential dependence on the original girth.

### 7.3. Simpler explicit estimate

Let \(d=3-2/g\), so \(2\le d\le3\), and set \(h=\lfloor(g-1)/2\rfloor\). We claim

\[
 \mathcal B(d,g)\ge2(d-1)^h.
\]

For \(g=2r\), this follows from the final term in the defining sum (\(h=r-1\)). For \(g=2r+1\) put \(B_r=1+d\sum_{i=0}^{r-1}(d-1)^i\); here \(h=r\). For \(r=1\), \(B_1=1+d\ge2(d-1)\) because \(d\le3\). If \(B_{r-1}\ge2(d-1)^{r-1}\), then

\[
 B_r=B_{r-1}+d(d-1)^{r-1}
 \ge(d+2)(d-1)^{r-1}
 \ge2(d-1)^r,
\]

where the last inequality uses \(d\le4\). This proves the claim for both parities.

Bernoulli's inequality gives

\[
 (1-1/g)^h\ge1-h/g\ge\frac12 .
\]

It follows that

\[
 \mathcal B(3-2/g,g)
 \ge2(2-2/g)^h
 =2^{h+1}(1-1/g)^h
 \ge2^h .
\]

Thus if there is no removable edge outside \(M\), necessarily \(k\ge b\ge2^h/(3g)\). This proves the simpler sufficient condition and completes Theorem 1. \(\square\)

The quantity \(2^{\lfloor(g-1)/2\rfloor}/(3g)\) tends to infinity exponentially with \(g\), divided by a linear factor. The exact Moore expression is stronger still. No restriction on the order of \(G\) is needed beyond the graph-theoretic hypotheses, and \(X\) need not be a minimum bipartizing set.

## 8. Illustrative high-girth family beyond the stated older parameter cases

We describe one infinite family outside the named bipartite, Hamiltonian, Petersen-minor-free and bounded-girth cases, and outside the earlier reported range of six bipartizing matching edges. This illustrates the parameter range, not an assertion that other arguments (for example using smaller edge-cuts) could not handle particular examples.

Let \(H_0\) be the 50-vertex connected cubic bipartite non-Hamiltonian Georges--Kelmans graph [6, Theorem 1.1 and Figure 1(b)]. Construct another cubic bipartite graph \(B\) from two disjoint copies of the once-subdivided Petersen graph. Each copy has \(10+15=25\) vertices: ten original Petersen vertices of degree three and fifteen subdivision vertices of degree two. Join every subdivision vertex in the first copy to its corresponding subdivision vertex in the second. These fifteen new edges make all degrees cubic. Use opposite bipartition labels on the two copies, so the new matching crosses. The graph is connected and contains either intact Petersen subdivision, hence a Petersen minor.

Choose one of the fifteen new matching edges in \(B\) and any edge of \(H_0\), delete both chosen edges, and reconnect the four endpoints by two edges, crossing the bipartition classes. This is possible since each deleted edge has endpoints of opposite classes. The two old graphs remain connected after these deletions: in \(B\) the two subdivisions remain connected by the other fourteen new edges, and a connected cubic bipartite graph has no bridge (as also verified below). Denote by \(H\) the resulting connected cubic bipartite graph on \(100\) vertices. The first Petersen subdivision in \(B\) is intact. If \(H\) had a Hamilton cycle, it would use both edges of its two-edge-cut separating the old graphs. Its restriction to the \(H_0\) side would be a spanning path between the endpoints of the deleted edge, which would close to a Hamilton cycle of \(H_0\). Thus \(H\) is non-Hamiltonian.

Every cubic bipartite graph admits a proper 3-edge-colouring: the two classes have equal size, and for any set in one class its \(3|S|\) incident edges enter neighbours of degree three, giving Hall's inequality. There is a perfect matching, and its complement is a union of even cycles, alternately coloured with two other colours. In a properly 3-edge-colourable cubic graph every edge belongs to a bicoloured 2-factor, hence to a cycle, and cannot be a bridge. In a connected cubic graph, a cut vertex would have a component of its deletion joined to it by only one of its three incident edges, which would be a bridge. Therefore deleting any vertex from a connected simple cubic bipartite graph leaves a connected graph.

Fix a proper red, green and blue 3-edge-colouring of \(H\). Replace every vertex \(v\) by a triangle whose vertices are the red, green and blue ports according to the colour of the old incident edge they receive. Retain each external edge with its old colour. Inside each triangle colour the edge between two ports with the third colour. This is a proper 3-edge-colouring of the triangle-expanded graph \(G_0\), of order \(300\). Let \(X_0\) be the red internal edge of each triangle, namely the edge joining its green and blue ports. It consists of \(100\) edges of the red perfect matching.

The graph \(G_0-X_0\) is bipartite. Give the green and blue ports at \(v\) the original bipartition label of \(v\) in \(H\), and give its red port the opposite label. Each retained internal triangle edge crosses. Green or blue external edges join distinct original labels, while red external edges have both labels reversed and also cross. The vertex-disjoint triangles force every bipartizing deletion set to contain at least \(100\) edges, whether or not it is contained in a matching, and \(X_0\) attains this value.

The triangle-expanded graph remains non-Hamiltonian: a Hamilton cycle would cross the three-edge-cut around every triangle exactly twice and restrict within each triangle to a spanning path. Contracting these paths would yield a Hamilton cycle of \(H\), already excluded. Contracting all the connected triangles also retains a Petersen minor.

For an integer \(g'\) as large as desired, choose a connected simple cubic bipartite graph \(J\) of girth at least \(g'\). Existence follows from the classical existence of cubic graphs of arbitrarily large girth by Erdős--Sachs [7]. To make one bipartite, take its bipartite double cover and, if necessary, a connected component; the cover is cubic and simple and has no smaller girth. A simple cycle in the cover projects to a nonbacktracking closed walk in the original graph, which contains a cycle of no greater length. The connected component remains cubic and bipartite.

Remove a vertex \(w\) from \(J\) to form the connected fragment \(J-w\). Its three distinct neighbours of \(w\) are the only degree-two ports, all in one bipartition class. Fix a proper 3-edge-colouring of \(J\). A different colour is missing at each port, so index each port by its missing colour.

Replace every vertex \(v\) of \(G_0\) by a disjoint copy of \(J-w\); connect the ports in accordance with the incident edges of \(G_0\), matching missing colours to the external edge colours. The resulting graph \(G'\) is connected, simple, cubic and properly 3-edge-colourable. Assign the bipartition of each copy so that all its ports have the label that \(v\) had in \(G_0-X_0\). All internal edges cross, and all external edges cross except the set \(X'\) corresponding to \(X_0\). Therefore

\[
 X'\subseteq M_{\mathrm{red}},\qquad
 |X'|=100,\qquad G'-X'\ \text{is bipartite}.
\]

There are still \(100\) vertex-disjoint odd cycles. For each original triangle follow its three corresponding external edges in \(G'\); at each of its three fragments join the two required ports by a simple internal path. The paths exist and have even length, because the fragment is connected and its ports all belong to the same bipartition class. The resulting cycle has odd length (three external edges plus three even-length paths). Distinct triangles use disjoint fragments. Hence no bipartizing edge-deletion set of \(G'\) can have fewer than \(100\) edges; \(X'\) attains the bound.

High girth is preserved: a cycle contained in a fragment has length at least \(g'\). A cycle using external edges uses at least two of them and includes an internal path between two distinct ports of some fragment. Its port-to-port path has length at least \(g'-2\), since adding the removed vertex \(w\) and its two edges to the chosen ports gives a cycle of \(J\). Consequently every cycle has length at least \(g'\).

Contracting the connected fragments recovers \(G_0\), so \(G'\) retains a Petersen minor. A Hamilton cycle in \(G'\) would cross the three-edge-cut around each fragment exactly twice: it must visit both sides of this cut, crosses it evenly, and only three exterior edges are available. Its restriction to a fragment would be a connected spanning path between the two used ports, since a second component cannot occur in a single Hamilton cycle. Contracting these paths yields a Hamilton cycle of \(G_0\), a contradiction. Thus \(G'\) is non-Hamiltonian.

Taking \(g'\) arbitrarily large yields the claimed illustrative family. Theorem 1 applies for sufficiently large \(g'\), since its exponential threshold tends to infinity. These examples are outside the explicitly named older assumptions and the earlier six-edge range; we make no exhaustive assertion about all possible gluing arguments for particular examples.

## 9. Reproducible elementary checks

The accompanying file verify.py uses only the Python standard library. It independently checks finite instances supporting the calculations above:

- For graphs with two small even rim cycles and a matching between the rims, it tests both relative bipartition phases and verifies the lifted modulo-four flow operation for found bypasses, checking conservation at each vertex and that the only zero-valued edge is the intended one. It reports whether any of these instances has no bypass and checks the layout in that case. It also checks two explicit directed graphs with the allowed degree patterns and no bypass, one of which has nontrivial strongly connected components.
- It constructs ear orderings on all strongly connected simple directed graphs on two, three and four vertices with internal indegrees and outdegrees at most two and no bypassable arcs, and tests the prefix deficits.
- It checks exact rational Moore expressions and the simpler exponential bound over a finite range of girths, and verifies the degree, edge-colour, bipartization and odd-cycle properties of small versions of the illustrative replacement operations.

Running python3 -B verify.py reproduces verification.txt. None of these finite tests constitutes a proof of a theorem for unbounded graph order or girth; Sections 3--7 prove the theorems and Section 8 proves the example construction without such a cutoff.

## 10. References and provenance

[1] A. Hoffmann-Ostenhof, *3-Edge-Coloring Conjecture*, Open Problem Garden, problem 60046, posted 28 April 2020. [Original problem](https://openproblemgarden.org/op/3_edge_coloring_conjecture/).

[2] D. Mattiolo, *On removable edge subsets in graphs with a nowhere-zero 4-flow*, arXiv:2511.01556v1, 2025, pp. 3--4, Conjecture 1.6 and Corollary 1.7; also Theorem 1.2. [Author preprint](https://arxiv.org/pdf/2511.01556v1).

[3] Y. Luo, R.-X. Hao and C.-Q. Zhang, *Removable edges and stability of 4-flow*, Discrete Mathematics 349(10) (2026), 115233. DOI: [10.1016/j.disc.2026.115233](https://doi.org/10.1016/j.disc.2026.115233). Conjectures 1.1 and 1.2, Lemma 1.3, Theorems 1.6 and 4.1. [Official publisher preview](https://www.sciencedirect.com/science/article/pii/S0012365X26002578), where these statements and the previously known scope are visible. We did not obtain the paywalled full article and do not attribute unobserved details to it.

[4] Graph-Theory-AI, *Graph-Theory-LLM-Proofs*, research report on the 3-edge-colouring conjecture, 30 November 2026, pinned revision 346c3b2a7166fac13e12bda4bea4f7588f4ec9f7, [output.md](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks_landmark/3_edge_coloring_conjecture/output.md) (full file read; blob fbc5f279ee990cf1053b8947f41f6821d425a321). The associated [prompt.md](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks_landmark/3_edge_coloring_conjecture/prompt.md) search excerpt reports the earlier unverified short-cycle assertion. This is a prior public AI-generated research note, not asserted to be an independently validated or published theorem. It is credited for the bypass and initial directed-ear count; its claimed six-edge and sublogarithmic-set scopes are excluded from the new claims.

[5] N. Alon, S. Hoory and N. Linial, *The Moore bound for irregular graphs*, Graphs and Combinatorics 18(1) (2002), 53--57. DOI: [10.1007/s003730200002](https://doi.org/10.1007/s003730200002). [Author PDF](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf), p. 1 for the expressions and p. 2, Theorem 1 for arbitrary average degree at least \(d\ge2\).

[6] G. Brinkmann, J. Goedgebeur and B. D. McKay, *The minimality of the Georges--Kelmans graph*, Mathematics of Computation 91(335) (2022), 1483--1500. DOI: [10.1090/mcom/3701](https://doi.org/10.1090/mcom/3701). [Author manuscript](https://lirias.kuleuven.be/retrieve/6674211c-268f-4b33-8d65-d50c78af57ea), pp. 1--2, Theorem 1.1 and Figure 1(b).

[7] P. Erdős and H. Sachs, *Reguläre Graphen gegebener Taillenweite mit minimaler Knotenzahl*, Wissenschaftliche Zeitschrift der Martin-Luther-Universität Halle-Wittenberg, Math.-Naturwiss. Reihe 12 (1963), 251--258. [Original article](https://www.renyi.hu/~p_erdos/1963-16.pdf). This classical existence theorem supplies arbitrarily large-girth cubic graphs.

This note presents a proof developed by AI-assisted mathematical research with independent internal checks. The cited prior approaches and results were identified through bounded searches of primary academic sources and publicly available repository files. This is not an assertion of universal novelty, external peer review, or a resolution of the entire conjecture. The new claims are the matching-pair layout obstruction and its linear and exponential sufficient conditions, together with the illustrative family. The existence of an individually 4-removable edge in every connected properly 3-edge-colourable cubic graph remains unresolved here.
