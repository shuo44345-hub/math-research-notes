---
title: "Eight-cycles in degree-three-critical graphs"
author: "Independent AI-assisted research note"
date: "2027-01-02"
---

## Abstract

We prove that every finite simple degree-three-critical graph of order at least eight contains a simple cycle of length eight. Here degree-three-critical means that the graph has exactly $2n-2$ edges and that none of its nonempty proper induced subgraphs has minimum degree at least three. This establishes the first previously unresolved even length in the problem of Narins, Pokrovskiy and Szabó [2, Problem 6.1], restated in [3, Problem F]. The proof uses the classical degree-removal ordering, a bounded-height reduction, and a complete exact finite branching certificate. Two separately implemented enumerations of the resulting rooted directed graphs independently exclude all possible counterexamples. The certificate is offline, uses only integer and set operations, and is supplied as executable source. The order threshold is best possible. We do not solve the full problem concerning all prescribed even lengths.

## 1. Statement and scope

Throughout, graphs are finite, simple and undirected unless an orientation is explicitly specified. A cycle of length $k$ means a simple cycle with exactly $k$ distinct vertices, not necessarily induced. Write $C_k$ for such a cycle.

A graph $G$ on $n$ vertices is **degree-three-critical** if $|E(G)|=2n-2$ and every nonempty proper induced subgraph has minimum degree at most two. The distinction between induced subgraphs and arbitrary subgraphs matters. The latter, stronger condition gives a class that is already known to be pancyclic [2, Theorems 1.4 and 4.1].

**Theorem 1.** Every degree-three-critical graph of order $n\ge 8$ contains a $C_8$.

Erdős, Faudree, Gyárfás and Schelp [1] initiated the question of prescribed short cycle lengths in this class. Narins, Pokrovskiy and Szabó [2] clarify the induced-subgraph interpretation of that original question. They show that the general assertion about all short lengths is false: there are arbitrarily large degree-three-critical graphs without $C_{23}$. In the positive direction, the classical short lengths three through five are treated in [1], and [2, Proposition 5.1] proves that every degree-three-critical graph of order at least six contains $C_6$. The constructions using even $1$-$3$ trees in [2, Lemma 2.1 and Theorem 1.3] also give $C_8$ in their relevant large-order subfamily. Those are prior results, not assertions of novelty here.

For arbitrary degree-three-critical graphs, [2, Problem 6.1] asks whether there is a function $C(n)\to\infty$ such that every graph of order $n$ in the class contains every even cycle length from four to $2C(n)$. This is explicitly restated as Problem F in the 2026 work of Di Braccio, Katsamaktsis, Ma, Malekshahian and Zhao [3]. Their Theorem 1 gives a logarithmic lower bound on the number of distinct cycle lengths, which does not specify these lengths. Theorem 1 above addresses precisely length eight, the first even length beyond the known general guarantees. It does not assert anything about the still-open longer even lengths.

The result is computer-assisted in the following precise sense: Sections 2 and 3 prove a reduction of the infinite family of graphs to a finite search with bounded ranks and branching. Section 4 specifies the exhaustive search and its invariant, including its termination and the exact test of degree-criticality. Section 5 reports two independently implemented exact enumerations. A finite search over graphs of orders up to some arbitrary cutoff would not suffice; the reduction below supplies an explicit, proved finite domain.

## 2. A directed ordering and its heights

We reproduce the portion of the classical degree-removal argument needed here, as in [1] and [2, Lemma 4.3].

**Lemma 2.** If a simple graph on $m\ge 2$ vertices has at least $2m-2$ edges, it has a nonempty induced subgraph of minimum degree at least three.

Indeed, as long as a vertex has degree at most two, deleting it preserves the inequality for the remaining vertex count, provided that there are at least two remaining vertices. If no such induced subgraph existed, deletion could continue until only two vertices remained, with at least two edges. This contradicts simplicity.

Now suppose that $G$ is degree-three-critical of order $n\ge 8$. Lemma 2 implies that every proper induced subgraph on $m\ge 2$ vertices contains at most $2m-3$ edges. It also implies that $G$ itself has minimum degree at least three. Since the average degree of $G$ is $4-4/n<4$, its minimum degree is exactly three.

Delete a minimum-degree vertex $x_1$ of degree three. The graph remaining on $n-1$ vertices has exactly $2(n-1)-3$ edges. At each subsequent step, when $m\ge 3$ vertices remain, the current graph is a proper induced subgraph and hence has a vertex of degree at most two. No degree at most one is possible: its deletion would leave a proper induced subgraph on $m-1\ge 2$ vertices with at least $2(m-1)-2$ edges. Thus a minimum-degree vertex has degree exactly two. Delete it, preserving the equality $2(m-1)-3$ for the remaining edges. The last two vertices are joined by one edge.

The resulting order $x_1,\ldots,x_n$ has forward degrees

$$
d^+(x_1)=3,\qquad d^+(x_i)=2\ (2\le i\le n-2),\qquad
d^+(x_{n-1})=1,\qquad d^+(x_n)=0.
$$

Orient every edge from its earlier vertex to its later vertex. Denote the resulting directed acyclic graph by $D$. It has a unique sink $x_n$. As every vertex has undirected degree at least three, each vertex other than $x_1$ has at least one incoming edge. Following incoming edges backwards must terminate at $x_1$. Consequently $x_1$ reaches every vertex via a directed path.

For a vertex $v$, define its **height** $h(v)$ to be the maximum length in edges of a directed path from $v$ to the sink. Heights are nonnegative integers. Every arc $v\to w$ satisfies $h(w)<h(v)$; if $h(v)>0$, at least one of the outgoing neighbors has height $h(v)-1$. For such a vertex, designate one outgoing neighbor of height precisely $h(v)-1$ as its parent. The word parent here refers to the designated neighbor in the direction of the sink.

The unique height-zero vertex is the sink. There is also a unique height-one vertex: $x_{n-1}$. Indeed, this vertex has just the sink as its outgoing neighbor. Any other vertex has at least two distinct outgoing neighbors and cannot have all its outgoing neighbors at height zero. Finally, the source $x_1$ has maximal height, since it reaches every vertex.

## 3. Rooted cones and the finite reduction

We use a directed graph of the following form, called a rooted cone for this note. All its vertices are reachable from a distinguished root $r$; their heights strictly decrease along arcs. It has one vertex of height zero and one of height one, with respectively zero and one outgoing edge. Each other vertex has two outgoing edges, except the root, which has $a$ outgoing edges, where $a=2$ or $a=3$. The root has height $H\ge 2$. Every positive-height vertex has a designated outgoing parent of height one less. The graph is simple when regarded as undirected. This is a search domain, not an additional assumption on $G$.

Suppose a degree-three-critical graph $G$ has no $C_8$. We distinguish two possibilities in its orientation $D$.

1. If the source height is at least seven, following designated parents from $x_1$ reaches a vertex of height exactly seven. If this vertex is $x_1$, retain two of its three outgoing edges, including a designated-parent edge. Otherwise it already has two outgoing edges. Take the directed subgraph reachable from the chosen height-seven vertex using these edges and every outgoing edge of its descendants. This is a rooted cone of height $H=7$ and root outdegree $a=2$. Each vertex keeps the required outgoing edge to a vertex of height one less, so its height agrees with that in $D$; the unique height-zero and height-one vertices are present. The other retained arcs also descend strictly in height. The underlying undirected graph is a subgraph of $G$, so has no $C_8$.

2. Otherwise the source has height at most six. The entire directed graph $D$ is a rooted cone with root outdegree $a=3$, of height $H$ between two and six. The height cannot be zero or one since the source has three distinct outgoing neighbors. Every vertex of $D$ is reachable from the source.

For each of these two possibilities it suffices to enumerate all rooted cones of the specified height and root outdegree without a $C_8$, up to possible repeated labelled generation. Such enumeration is finite even before the cycle restrictions. Unfold directed paths starting from the root into a rooted tree: each node of this tree is a directed path from the root, and its children are the paths extended by one arc. Heights strictly decrease, so the depth is at most $H$. The root has at most $a$ children and every other node has at most two children. Every reachable vertex is the endpoint of some such path. It follows that the number of vertices is at most

$$
1+a\sum_{i=0}^{H-1}2^i.
$$

For $(H,a)=(7,2)$ this bound is 255; for $2\le H\le 6$ and $a=3$ it is at most 190. The same bounds apply to partial rooted cones in our search, since their outdegrees never exceed the prescribed capacities, every named vertex is reachable and heights decrease along existing arcs. Each recursion step will add at least one edge. There are therefore only finitely many states along every recursion branch, and every state has finitely many possible next steps.

## 4. Complete finite enumeration

A longest directed path from the root has $H$ edges and visits heights $H,H-1,\ldots,0$ in order. Name its vertices $0,1,\ldots,H$, with vertex $i$ having height $i$, and put in the edges $i\to i-1$ for $1\le i\le H$. This is the initial partial cone. The root is label $H$. The unique vertices of heights zero and one are now named. All future appended vertices have height at least two.

The two enumerators in the supplied verifier both start this way. The labels introduced afterwards are just consecutive integers recording the order of introduction. Assigned heights are part of the state and are not determined by these labels. A vertex needing more outgoing edges is unresolved. Choose the unresolved vertex whose pair (height, label) is lexicographically smallest; any deterministic choice would suffice. A complete state is one with no unresolved vertex. The required number of outgoing edges is two at heights at least two, except for the root where it is $a$. The outgoing edges at heights zero and one are already complete.

### 4.1. One-edge enumeration

In the first enumeration, fill one outgoing edge of the selected unresolved vertex $u$ of height $h$. If $u$ has no outgoing edge yet, its first child must have height $h-1$; in particular, all vertices on the initial path already have this first child. If it already has an outgoing edge, its next child can have any height strictly less than $h$. It must differ from all previously chosen children of $u$.

The child is either one of the already named vertices satisfying these requirements, or a previously unnamed vertex of an admissible height $j\ge 2$. In the latter case introduce one fresh label for that height, add the edge to it, and declare the new vertex unresolved. Take all these alternatives, without assuming that different branches give nonisomorphic graphs.

If a proposed edge joins two already named vertices, reject this extension exactly when the existing undirected graph contains a simple path of length seven between them. Adding an edge creates a $C_8$ if and only if it closes such a path, provided that the old graph had no $C_8$. This test is implemented using bit masks and a depth-limited search: at every step the next vertex is unused, the target is allowed only on the final edge, and the prescribed path length is exactly seven. Introducing a new vertex with its first incident edge cannot create a cycle, so no rejection is necessary on such an extension. The initial path contains no cycles. Every surviving partial or complete state therefore has no $C_8$.

**Completeness.** Fix an actual rooted cone without a $C_8$, choose its designated parents and a longest path from its root, and map the initial labels injectively to the vertices of that path. Suppose the partial search state has been injected into the actual cone respecting heights and every recorded arc; also the first recorded child, when present, is the designated parent. If the selected vertex needs its first child, choose that parent; otherwise select any of its as yet unrecorded children. The actual child is either already named, which gives an old-label alternative, or not named, which gives a fresh-label alternative of the actual height. The height-zero and height-one vertices are already named. Since the actual cone has no $C_8$, a proposed actual edge cannot close a simple seven-edge path within the recorded subgraph. Thus a compatible branch always survives. Termination and the outdegree requirements imply that the resulting complete state contains every vertex of the actual cone, because every actual vertex is reachable from the root. Every outgoing edge is recorded at completion. This proves exhaustive coverage, irrespective of possible duplicate representations.

### 4.2. Independent parent-chain enumeration

The second enumeration does not fill all missing parent edges one by one. Instead, every named positive-height vertex already has its designated parent recorded. Initially this invariant holds along the path. Each unresolved vertex needs one extra outgoing edge (or possibly two, for a root of outdegree three). For a selected unresolved vertex $u$ of height $h$, the next extra outgoing edge can join it to an already named vertex of smaller height not yet joined to it, or to a fresh vertex of height $k<h$.

In the latter case follow the prospective child's designated-parent chain. By the invariant on unique low heights it first meets an already named vertex, say $z$, of height $r\ge 1$, and all vertices from the fresh child down to the child of $z$ are unnamed. Thus for some $r<k<h$ the search introduces fresh vertices of ranks $r+1,\ldots,k$, with consecutive designated-parent arcs ending at $z$, and joins $u$ to the new vertex of rank $k$. There is one branch for each named $z$ with $r\ge 1$ and each such $k$. Every newly introduced chain vertex has its designated parent recorded and needs one extra outgoing edge. This handles every possible first named vertex of the parent chain. The selected vertex's remaining number of extra edges decreases by one, including when it is the root and needs a further extra edge.

This algorithm forms each proposed extended undirected graph and tests directly for a simple $C_8$, rather than testing for a length-seven path when adding each old-label edge. To detect a $C_8$, traverse simple paths starting at each possible least-labelled vertex, using only larger labels thereafter, and check for an edge back to the starting vertex when exactly eight vertices have been visited. Reject exactly when such a cycle is found. The resulting partial states are precisely extensions of the earlier state that create no $C_8$.

For completeness, fix designated parents in an actual rooted cone as in the first proof. When the next extra child is already named, choose that edge. When it is not, its designated-parent path has a first already named vertex of height at least one because the unique height-one vertex is named. The newly introduced chain exactly realizes the corresponding first named vertex and rank option. All its vertices can be injected into the actual cone, and all added edges belong to the cone. A rejection is therefore impossible for this branch. As before, a completed compatible state includes the entire actual cone by reachability. The bound of Section 3 proves termination; equivalently, every missing extra edge of a processed vertex is replaced only by missing extra edges at strictly smaller heights. This gives an independent exhaustive enumeration.

### 4.3. Testing the completed cones

A binary cone of height seven from Case 1 of Section 3 need not itself be degree-three-critical. For this case it suffices to show that there is no completed cone without a $C_8$.

In Case 2 of Section 3, any completed cone must be the entire graph under consideration. Its order is $N$, say, and its prescribed outdegrees imply that its edge count is $2N-2$. We first test whether its undirected minimum degree is at least three. To check that every proper induced subgraph has minimum degree at most two, it suffices to delete each single vertex in turn and repeatedly remove all vertices whose remaining degree is less than three. If the process terminates in a nonempty graph, that induced subgraph has minimum degree at least three and violates criticality. Conversely, a proper induced subgraph of minimum degree at least three omits some vertex and its vertices cannot be removed by peeling after that deletion: at every step they still have their three or more neighbors within the subgraph. Thus reaching the empty graph after every deletion is exactly the required test.

The first enumerator uses this deletion-and-peeling test with bit masks. The second, independently, checks the minimum degree on every nonempty proper vertex subset directly using adjacency sets; this is also an exact test of the defining condition. In the latter enumeration only the very small completed cones reported below reach the subset test.

## 5. Exact certificate and conclusion

The accompanying plain Python 3 program uses only the standard library, bit operations, integer comparisons, sets, tuples and finite branching. There is no solver, numerical tolerance, random sampling, external graph database, or graph-isomorphism assumption. The two implementations are intentionally different in their branching and cycle checks. Their counts of intermediate states need not agree; their counts of complete states and degree-three-critical states do agree. We count labelled branch completions, not isomorphism classes. For each height, all reported counts refer to the precise deterministic label and branch choices in the supplied code.

The following table records the numbers of recursive calls, rejected extensions, and complete states indexed by vertex count. The number of rejected extensions agrees in the two implementations. In the final column, an entry of the form $N:c$ denotes $c$ complete branch states on $N$ vertices, irrespective of minimum degree, and an empty entry means no complete state.

| Height | Root outdegree | One-edge calls | Parent-chain calls | Rejected | Completed by order |
|---:|---:|---:|---:|---:|:---|
| 7 | 2 | 4393 | 627 | 5751 | none |
| 2 | 3 | 2 | 2 | 0 | none |
| 3 | 3 | 20 | 16 | 0 | 4:2, 5:4, 6:1 |
| 4 | 3 | 455 | 314 | 106 | 5:12, 6:48, 7:138, 8:4 |
| 5 | 3 | 1911 | 863 | 1245 | 6:72, 7:488, 8:22 |
| 6 | 3 | 3848 | 924 | 3983 | 7:480, 8:44 |

For the height-seven binary cone, the one-edge enumeration chooses unresolved heights two through seven respectively 1668, 1112, 738, 455, 268, and 152 times. The independent parent-chain enumeration chooses them respectively 238, 71, 15, 35, 116, and 152 times. Neither has a complete state. Thus Case 1 of Section 3 is impossible.

For the source cones, the following table gives the numbers of complete states with undirected minimum degree at least three, and the numbers passing the exact induced-criticality test, again indexed by vertex count. Both distinct criticality tests give the same output.

| Height | Minimum degree at least 3 | Degree-three-critical |
|---:|:---|:---|
| 2 | none | none |
| 3 | 4:2, 5:4, 6:1 | 4:2, 5:4, 6:1 |
| 4 | 5:8, 6:40, 7:136, 8:4 | 5:8, 6:40, 7:112 |
| 5 | 6:48, 7:392, 8:6 | 6:48, 7:324 |
| 6 | 7:336, 8:4 | 7:272 |

In particular, no complete state has more than eight vertices, and every order-eight state fails degree-three-criticality. No degree-three-critical state in the finite search has order at least eight. Case 2 of Section 3 is impossible for a counterexample of order $n\ge 8$.

The exhaustive alternatives prove Theorem 1. The threshold cannot be lowered: the wheel on seven vertices, formed by adjoining a center to every vertex of a six-cycle, has $12=2\cdot 7-2$ edges. Any induced subgraph of minimum degree at least three that contains a rim vertex must contain its two rim neighbors and the center, since the rim vertex has degree three in the wheel. Repeatedly using the rim neighbors forces the entire wheel. The singleton center has degree zero. Hence the wheel is degree-three-critical, but its order is too small to contain $C_8$.

To reproduce the finite part, run from the directory containing the supplied program:

~~~
python3 -B verify.py
~~~

The recorded output is in verification.txt. The program explicitly asserts the complete-state counts and their agreement across the two implementations, including zero critical completions of order at least eight, and prints PASS only after all checks have succeeded. The infinite-family conclusion also requires the mathematical reduction and completeness proofs given above. The supplied code is not a formal proof in a proof assistant.

## 6. Provenance and limitations

The scope is a first step in Problem 6.1 of [2] and Problem F of [3], for the induced-subgraph definition and the precise edge count $2n-2$. It is not a claim about all graphs of minimum degree three, the general Erdős--Gyárfás power-of-two cycle conjecture, arbitrary sparse graphs, or the full problem of even lengths tending to infinity.

The initial bounded GitHub search for the exact authors and topic returned 20 results. Twelve directly relevant files were read at fixed commits. These consisted of source summaries of [1,2], the Erdős Problem 815 catalogue and its 2014 NPS claim record [4], formal problem definitions and implications [5,6], and related annotations. The catalogue explicitly marks even lengths at least eight open; the formal developments distinguish the old logarithmic distinct-length theorem from the open consecutive-even-length question. In particular, the linked formalizations formulate the problem without claiming its solution. A targeted academic and current public-title/abstract search, including the exact C8 subproblem, found no identical result. This is a bounded search report, not a guarantee of absolute priority. The proof and executable finite certificate received independent internal checks. They have not been externally peer reviewed.

## References

[1] P. Erdős, R. J. Faudree, A. Gyárfás and R. H. Schelp, Cycles in graphs without proper subgraphs of minimum degree 3, Ars Combinatoria 25(B) (1988), 195--201. [Author archive, especially Theorem 2 and the degree-removal argument](https://users.renyi.hu/~p_erdos/1988-06.pdf).

[2] L. Narins, A. Pokrovskiy and T. Szabó, Graphs without proper subgraphs of minimum degree 3 and short cycles, Combinatorica 37 (2017), 495--519. [DOI 10.1007/s00493-015-3310-9](https://doi.org/10.1007/s00493-015-3310-9); [author preprint arXiv:1408.5289v1](https://arxiv.org/pdf/1408.5289v1), especially pp. 2--3 (definition and historical distinction), Lemma 2.1 and Theorem 1.3, Lemma 4.3, Proposition 5.1 (p. 19), Problem 6.1 (p. 21).

[3] F. Di Braccio, K. Katsamaktsis, J. Ma, A. Malekshahian and Z. Zhao, Leaf-to-leaf paths and cycles in degree-critical graphs, Combinatorica 46 (2026), Article 11. [DOI 10.1007/s00493-026-00205-2](https://doi.org/10.1007/s00493-026-00205-2); [arXiv:2504.11656v2](https://arxiv.org/pdf/2504.11656v2), Theorem 1 (p. 2) and Problem F (p. 22).

[4] Erdős Problems, Problem 815 catalogue, [pinned index at commit 14395a4a7365b2a9884b34bd8436f879cf6b9974](https://github.com/plasma-ai/erdos/blob/14395a4a7365b2a9884b34bd8436f879cf6b9974/wiki/problems/extremal_graph_theory/E0815/_index.md). Used for prior-status crosschecking, not as a mathematical premise.

[5] Google DeepMind, formal-papers, [pinned DegreeCritical.lean at commit 8391c739c56881e15eedc60678b787bd7d558f9f](https://github.com/google-deepmind/formal-papers/blob/8391c739c56881e15eedc60678b787bd7d558f9f/PaperLib/Combinatorics/SimpleGraph/DegreeCritical.lean), definition NarinsPokrovskiySzaboEvenCyclesConjecture. Used for prior-status crosschecking only.

[6] Google DeepMind, formal-papers-2025, [pinned arXiv:2504.11656 formalization README at commit 2b76adaaed316373e74e4d8467083fc1f8d8b6c7](https://github.com/google-deepmind/formal-papers-2025/blob/2b76adaaed316373e74e4d8467083fc1f8d8b6c7/arxiv/2504.11656/README.md), explicit scope of open problems. Used for prior-status crosschecking only.
