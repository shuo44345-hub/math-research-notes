---
title: "Identifying codes in cubic graphs with a sparse non-triangle part"
---

## Abstract

We give partial results on the identifying-code conjecture of Foucaud, Klasing, Kosowski and Raspaud (2012), in the cubic case specifically highlighted by Chakraborty, Foucaud, Henning and Lehtilä (2026). Let $G$ be a finite connected identifiable simple cubic graph, with $t$ triangles, and let $U$ be the set of vertices in no triangle. Write $u=|U|$, $e_U=|E(G[U])|$, and let $i,p$ count, respectively, isolated vertices and components isomorphic to $K_2$ in $G[U]$. We prove

$$
\gamma_{\rm ID}(G)\le
\min\left\{2t+u,\ 2t+\left\lfloor \frac{2e_U}{3}+\frac{i+p}{2}\right\rfloor\right\}.
\tag{1}
$$

In particular, the conjectured bound $\gamma_{\rm ID}(G)\le 2|V(G)|/3$ holds when $e_U\le u-3(i+p)/4$, including whenever $G[U]$ is a pseudoforest. If $U$ is independent we show the stronger bound $\gamma_{\rm ID}(G)\le 2t+\lfloor u/3\rfloor$. When $U=\varnothing$ the exact value $2|V(G)|/3$ is already known from Foucaud and Perarnau's clique expansion; the matching construction recovers it. The proof uses perfect matchings in a regular bipartite multigraph and a resource-packing construction. It does not solve the conjecture for all cubic graphs.

## 1. Problem and scope

In a graph $G$, the closed neighborhood of a vertex $v$ is denoted by $N_G[v]$. A set $C\subseteq V(G)$ is an identifying code if the traces $I_C(v)=N_G[v]\cap C$ are all nonempty and pairwise different. Its minimum possible size is $\gamma_{\rm ID}(G)$. Identifiability is equivalent to the absence of distinct vertices with identical closed neighborhoods. In particular, open twins are not forbidden by this assumption.

Foucaud, Klasing, Kosowski and Raspaud [1, Conjecture 1] conjectured that there is an absolute constant $c$ such that any nontrivial connected identifiable graph on $n$ vertices and of maximum degree $\Delta$ satisfies $\gamma_{\rm ID}(G)\le n-n/\Delta+c$. Chakraborty, Foucaud, Henning and Lehtilä [2, Theorem 2 and Corollary 15(a)] proved the conjecture for triangle-free graphs, in particular with bound $2n/3$ for connected triangle-free cubic graphs. Their Section 5 explicitly identifies the extension to cubic graphs as an open direction. Their Corollary 16 bounds the identifying number after deleting $s$ edges to make a graph triangle-free, with an additive term $4s+1/\Delta$. We instead analyze cubic graphs in which triangles can occupy a linear number of the vertices. Throughout, cubic means that every vertex has degree three; subcubic graphs are not included merely on account of their maximum degree.

The following result gives a sufficient condition involving only the induced subgraph on the vertices outside triangles.

**Theorem 1.** Let $G$ be a finite connected identifiable simple cubic graph. Let $\mathcal T$ be its set of triangles, $t=|\mathcal T|$, and $U$ the set of vertices not in a triangle. Define $u,e_U,i,p$ as in the abstract, and

$$
h=3u-2e_U.
$$

Then $n=|V(G)|=3t+u$, and

$$
\gamma_{\rm ID}(G)\le 2t+u-
\max\left\{0,\left\lceil \frac h3-\frac{i+p}{2}\right\rceil\right\}.
\tag{2}
$$

Equivalently, (1) holds. Consequently, if $e_U\le u-3(i+p)/4$, then $\gamma_{\rm ID}(G)\le 2n/3$. This holds, in particular, if every connected component of $G[U]$ has at most one cycle (the pseudoforest condition).

If $U$ is independent, the stronger bound

$$
\gamma_{\rm ID}(G)\le 2t+\lfloor u/3\rfloor
\tag{3}
$$

holds. This includes the case $U=\varnothing$, in which equality $\gamma_{\rm ID}(G)=2n/3$ holds. The last equality is an old result, Foucaud and Perarnau [7, Construction 24], which we recover from the construction and double-counting.

When $t=0$, the hypothesis of (2) is allowed, but (2) alone gives just the trivial bound $n$. The stronger $2n/3$ bound in that case is the already established triangle-free theorem [2, Corollary 15(a)], not a new conclusion of this note. The proof below does not require $G[U]$ to have maximum degree two or to be connected. In particular the pseudoforest corollary allows degree-three vertices arbitrarily far from triangles.

## 2. Triangles and a matching construction

Two triangles sharing a vertex in a cubic graph would share an edge. The endpoints of that edge would have the same closed neighborhood, consisting of the endpoints and their two common neighbors. As $G$ is identifiable, the triangles of $G$ are pairwise vertex-disjoint. Each vertex of a triangle $T$ has exactly one neighbor outside $T$, called its external neighbor. No two vertices of $T$ have the same external neighbor: such a neighbor would form another triangle sharing an edge with $T$. In particular, every vertex outside $T$ is adjacent to at most one vertex of $T$.

Contract each triangle to a vertex and keep all vertices of $U$ uncontracted. Delete the edges inside the contracted triangles, but retain every edge between different blocks, with its original endpoints as labels. The resulting multigraph $M$ is loopless, connected and 3-regular, although parallel edges between triangle blocks are possible. An edge between an uncontracted vertex and a triangle block has multiplicity one, and edges with both endpoints in $U$ are the original simple edges. A port is a vertex of a triangle, labelled by its unique external edge.

Use two copies of $V(M)$, called left and right, to form a bipartite multigraph $B$. For each labelled edge of $M$ with ends $a,b$, put in $B$ one edge from the left copy of $a$ to the right copy of $b$, and one from the left copy of $b$ to the right copy of $a$, both retaining the edge label and its direction. The multigraph $B$ is 3-regular. It has a perfect matching: counting incidences from any subset $X$ of its left part gives $3|X|\le 3|N_B(X)|$, so Hall's condition holds. Removing a perfect matching leaves a 2-regular bipartite multigraph, which has another perfect matching by the same argument. Removing that one leaves a third. Thus the edges of $B$ are partitioned into three perfect matchings.

A matching picks exactly one labelled directed edge leaving each block and exactly one entering each block. Of the three perfect matchings choose one minimizing the number of edges directed from a triangle block to a vertex of $U$. The number of these directed edges across the three matchings is the number $h$ of edges between triangles and $U$ in $G$. Indeed, $3u=2e_U+h$. The chosen matching therefore contains at most $h/3$ such edges.

We make one normalization to this matching. If two triangle blocks $T,T'$ are matched to each other in opposite directions, use the same actual edge of $M$ in the two directions. This can be done by replacing one parallel-edge label by the label in the other direction, if necessary. It preserves the match of every left and right vertex and the number of chosen edges from triangles to $U$. No new directed block pair is created. The normalization can be made for all such pairs since these pairs of blocks are disjoint.

Define the initial omitted set $D_0$ by omitting in every triangle the port whose edge was chosen outgoing from that triangle. Do not omit any vertex of $U$. Write $C_0=V(G)\setminus D_0$. The set $C_0$ contains two vertices of every triangle and all of $U$. For each triangle there is at most one external neighbor in $D_0$, because the right-copy matching uses exactly one incoming edge at its block. This observation continues to hold if any additional omitted triangle ports have their external neighbors in $U$, and no vertex of $U$ is omitted. The two opposite matching arcs for any normalized pair of triangle blocks also correspond to the very same two omitted ports on their actual connecting edge.

A **candidate** is a port in $C_0$ whose external neighbor lies in $U$. Thus a candidate is a port which is eligible for additional omission. Let $q$ be the number of candidates. Exactly the initially chosen triangle-to-$U$ ports were omitted among the $h$ such ports, so

$$
q\ge \frac{2h}{3}.
\tag{4}
$$

There can be zero, one or two candidates in a triangle. An isolated vertex $x$ of $G[U]$ has exactly two candidate neighbors: its three incident edges go to distinct triangles and exactly one of the corresponding incoming matching arcs came from a triangle. For a component $P$ of $G[U]$ isomorphic to $K_2$, its two vertices together have four incident triangle ports. At most two of these ports were omitted by the matching, so the number $q_P$ of candidates adjacent to $P$ is at least two, even if the matching selected a directed edge between those two uncontracted vertices.

## 3. Resources and admissible extra omissions

We partition the candidates into resource groups of size at most two. Here the two ports in $C_0$ belonging to a triangle will be called its remaining ports.

- If a triangle has two candidates, place them together in one group.
- If a triangle has exactly one candidate, its other remaining port has its external neighbor in another triangle. If two such triangles have their respective other remaining ports joined by an edge, place their two candidates together in a group.
- All candidates not covered by these rules form singleton groups.

This is a partition. A triangle with one candidate has only one other remaining port, so it can participate in at most one pairing under the second rule. Triangles with two candidates participate only under the first rule. Every group has one or two candidates, counted as actual ports even if some corresponding block pairs have parallel edges.

We will choose a set $D_1$ of additional omitted ports from the candidates, subject to these rules:

1. At most one candidate of each resource group is chosen.
2. For each $K_2$ component $P$ of $G[U]$, at most $q_P-1$ candidates adjacent to $P$ are chosen.
3. For each isolated $x$ of $G[U]$, its two candidate neighbors, if in different groups, are chosen together or not at all. If they belong to the same group, at most one can be chosen (and either one may be chosen).

Apart from these restrictions, candidates adjacent to nonisolated vertices of $G[U]$ are freely selectable. For an arbitrary selection obeying the restrictions put $C=C_0\setminus D_1$ and $s=|D_1|$. Then

$$
|C|=2t+u-s.
\tag{5}
$$

The resource rules imply two important facts. Every triangle loses at most one additional port, and hence contains at least one vertex of $C$. Call it thin if it contains exactly one such vertex and thick if it contains two. If two thin triangles had their unique code ports joined by an edge, each of those ports would have been the noncandidate remaining port of its triangle. Indeed, the additionally omitted port was a candidate attached to $U$. Consequently each of those two triangles has exactly one candidate and rule 1 prevents both additional omissions by the second type of resource group. Thus the unique code ports in different thin triangles cannot be directly joined.

If the two candidates adjacent to an isolated $x\in U$ belong to the same resource group, they are in different triangles, since $x$ cannot be adjacent to two vertices of one triangle. Their group is therefore of the second type, not the first. Each of those two triangles has exactly one candidate. If one of the candidates is omitted, the other triangle stays thick, since its only candidate cannot be omitted. In this exceptional case $x$ retains exactly one code neighbor from a triangle, and it belongs to a thick triangle. In all other cases, an isolated $x$ has either zero or two retained code neighbors from triangles.

## 4. Verification of all identifying signatures

We show that every selection satisfying the rules yields an identifying code. This is a statement for the original simple graph $G$, not merely the contracted multigraph. In each triangle $T$ the number of external neighbors omitted is at most one, since the matching allowed at most one incoming omission and every additional omission points towards $U$, all of which stays in $C$.

For a vertex $v\in T$ its trace consists of the common set $C\cap T$ together with its external neighbor if the latter belongs to $C$. The common set is nonempty, and the three external neighbors of $T$ are distinct with at most one outside the code. Thus the three traces within one triangle are nonempty and distinct. Moreover, a trace in a thick triangle contains two of that triangle's vertices, whereas every vertex outside that triangle is adjacent to at most one of them. Hence no trace in a thick triangle equals any trace outside it.

Consider two thin triangles $T,T'$ with unique code ports $a,b$, respectively. If vertices $v\in T$ and $w\in T'$ have equal traces, the trace must be exactly $\{a,b\}$, since it contains the unique code port of each triangle and each vertex has at most one external neighbor. In particular the external neighbor of $v$ is $b$, and that of $w$ is $a$. If $v=a$, then $b$'s unique external neighbor is $a$, and the only possible $w$ is $b$. Likewise if $w=b$, then $v=a$. This would directly join the unique code ports of the two thin triangles, which resource rule 1 forbids. Otherwise $v\ne a$ and $w\ne b$ are both omitted. Neither can have been additionally omitted, because all additional omissions have their external neighbor in $U$. Thus $v,w$ are the initially omitted ports of the two triangles, and the matching directs the block $T$ to $T'$ and $T'$ to $T$. By normalization, the two outgoing arcs use the same actual bridge edge, which joins $v$ to $w$, not $v$ to $b$. This is a contradiction. This case is why the normalization was necessary even though the original graph is simple: the contracted multigraph can have parallel edges.

Every vertex of $U$ is in the code, so all those vertices are dominated. Distinct nonadjacent vertices of $U$ are separated by their own code labels. If adjacent $x,y\in U$ had equal traces, then $N_{G[U]}[x]=N_{G[U]}[y]$ because all of $U$ is in the code. The induced subgraph $G[U]$ is triangle-free. Two adjacent vertices in a triangle-free graph have equal closed neighborhoods only when both have degree one within that graph. Thus $x,y$ would form a $K_2$ component $P$. By rule 2 at least one candidate attached to $P$ remains in the code. This retained port is adjacent to exactly one of $x,y$, since every triangle vertex has only one external neighbor. It separates them.

It remains to compare a vertex $x\in U$ to a vertex in a thin triangle $T$ whose unique code port is $a$. Its trace could equal that of $x$ only if it contains both $a$ and $x$ (the latter is a code vertex). The first containment in $I_C(x)$ requires $x$ to be the external neighbor of $a$. Since $x$ is adjacent to at most one vertex of $T$, the only vertex of $T$ whose trace could contain $x$ is $a$ itself. If $x$ is nonisolated in $G[U]$, its trace includes $x$, another vertex of $U$, and $a$, hence at least three code vertices. This cannot equal the trace in a thin triangle, which has size at most two. If $x$ is isolated, the resource rules above say that it has zero or two code neighbors from triangles, or exactly one neighbor from a thick triangle. The existence of its code neighbor $a$ in a thin triangle implies that there must be two such code neighbors. Again its trace has size at least three. This excludes the final possible collision and proves the code property.

## 5. Counting the additional omissions

### 5.1. A general greedy packing

Choose $D_1$ inclusion-maximally among sets satisfying the three rules, with the following precise interpretation of maximality. For every nonisolated vertex of $G[U]$ its candidate ports are individual allowable additions, subject to rule 2 if it lies in a $K_2$ component. For an isolated vertex whose two candidates are in different groups the two-port bundle is one allowable addition. For an isolated vertex whose two candidates share a group each single candidate is an allowable addition. An allowable addition is feasible when all its groups are unused and, for a $K_2$ component, the capacity in rule 2 permits it. Start with the empty set and add feasible additions until none are possible. This gives a finite maximal packing because each addition chooses at least one new port. In the following count, each occupied resource group contains one chosen candidate.

The candidates consist of $s$ chosen candidates and $q-s$ unchosen candidates. An occupied resource group contributes at most one unchosen candidate because its size is at most two. Hence at most $s$ unchosen candidates lie in occupied groups.

What about unchosen candidates in unused groups?

- A candidate at a nonisolated vertex outside any $K_2$ component could be added individually. This would contradict maximality.
- If a candidate at a $K_2$ component $P$ has an unused group, it must be prevented by saturation of the capacity $q_P-1$. In that event at most one candidate at $P$ is unchosen. There are at most $p$ such candidates in total.
- For an isolated vertex with its two candidates in one group, an unchosen candidate in an unused group would itself form an allowable addition. This is impossible. For an isolated vertex whose two candidates are in different groups, an unchosen candidate in an unused group requires that the full two-port bundle was not chosen and its other group is occupied (otherwise the bundle could be added). Thus at most one candidate per isolated vertex can remain unchosen in unused groups, for a total at most $i$.

These categories account for every unchosen candidate, and yield

$$
q\le 2s+p+i.
\tag{6}
$$

By (4) we obtain

$$
s\ge \frac{q-p-i}{2}\ge \frac h3-\frac{i+p}{2}.
\tag{7}
$$

Since $s$ is a nonnegative integer, (5) and (7) give (2). Substituting $h=3u-2e_U$ gives (1) using $u-\lceil a\rceil=\lfloor u-a\rfloor$. The use of zero in the maximum ensures that the estimate remains valid even if the right side of (7) is negative.

If $e_U\le u-3(i+p)/4$, then

$$
2t+\frac{2e_U}{3}+\frac{i+p}{2}\le 2t+\frac{2u}{3}=\frac{2n}{3}.
$$

Every pseudoforest satisfies $e_U\le u-i-p$: a component with one cycle has as many edges as vertices, each tree component has one fewer, and the $i+p$ specified components are tree components. This implies the asserted sufficient condition. In particular the theorem covers every cubic graph with $\Delta(G[U])\le2$. No maximum-degree condition on $G[U]$ beyond its being an induced subgraph of $G$ was needed in the packing or trace arguments.

### 5.2. Stronger counting when all uncontracted vertices are independent

If $U$ is independent, every vertex of $U$ is an isolated vertex of $G[U]$ and $p=0$. There are exactly two candidates attached to each such vertex. Let $b$ count the vertices of $U$ whose two candidates share one resource group, and $g=u-b$ the other vertices. First choose one candidate for each of the $b$ vertices. Their two-port groups have no other candidates and are mutually different, so these selections do not affect any group of the $g$ vertices.

Build a simple auxiliary graph on the $g$ vertices, joining two when their candidate pairs use a common resource group. Every vertex uses two groups of size at most two, so has at most two neighbors. A greedy independent set $J$ of this graph has $|J|\ge g/3$: choosing any vertex and deleting itself and its neighbors removes at most three vertices per choice. Select both candidates for every $x\in J$. The total selection satisfies all three rules, since its used groups are disjoint, and its size is at least

$$
s\ge b+2g/3\ge 2u/3.
$$

Rounding up in (5) yields (3).

For example, let $H$ be a finite connected simple 3-regular bipartite graph with parts of equal size $t$, and replace every vertex of one part by a triangle, attaching its three original edges to different ports. The other part remains an independent set of size $t$. The new graph is connected identifiable simple cubic, with no additional triangles: each port lies in its own triangle, has a unique external neighbor, and an original unexpanded vertex is adjacent to at most one port of any expanded triangle. Thus $n=4t$ and (3) yields

$$
\gamma_{\rm ID}(G)\le \left\lfloor\frac{7n}{12}\right\rfloor .
$$

This is an upper bound, not a claim that its coefficient is attained by this whole class.

### 5.3. Exact value when every vertex is in a triangle

Now $U=\varnothing$. The construction in Section 2 already gives an identifying code of size $2t$ by the trace argument of Section 4 with no extra omissions. Conversely, for any identifying code $C$ in such a graph, take the three ports of a triangle $T$ and denote their distinct external neighbors by $x,y,z$. At least two of $x,y,z$ must belong to $C$, since otherwise two triangle vertices would have exactly the same trace. When all vertices lie in triangles, the map from each vertex to its external neighbor is an involution without fixed points, hence a bijection. Summing the requirement of at least two external code neighbors over all $t$ triangles gives $|C|\ge 2t$. This double-counting was already used for finite clique expansions in Foucaud's 2009 thesis [4, Proposition 5.2] and in [7, Construction 24]; Sampaio [3, Theorem 4] uses the corresponding discharging argument for slow-growth graphs. Both the upper bound and the lower bound for this finite class are already known from Foucaud and Perarnau [7, Construction 24], who treat regular loopless multigraphs expanded to cliques of the regular degree. We give the matching construction as a self-contained recovery and as the starting point for the genuinely mixed case, not as a new exact value.

This completes the proof of Theorem 1.

## 6. A separate edge-addition estimate

For completeness, we record a simple improvement of the additive error in [2, Corollary 16]. It does not require regularity or any triangle-packing hypothesis.

**Proposition 2.** If $G$ is a finite connected identifiable simple graph on $n\ge3$ vertices with maximum degree $\Delta\ge3$, and deletion of $k$ edges makes it triangle-free, then

$$
\gamma_{\rm ID}(G)\le \frac{\Delta-1}{\Delta}n+\frac{1}{\Delta}+2k .
\tag{8}
$$

To see this, choose a minimum set of at most $k$ edges whose deletion makes the graph triangle-free, and call the resulting graph $F$. It is connected: if a removed edge joined different components of $F$, restoring it would create no cycle and in particular no triangle, contrary to minimality. Hence $F$ is identifiable because a connected triangle-free graph of order at least three cannot have equal closed neighborhoods at two vertices. Let $\Delta_F$ be its maximum degree. If $\Delta_F\ge3$, Theorem 2 of [2] implies
$\gamma_{\rm ID}(F)\le n-(n-1)/\Delta_F\le n-(n-1)/\Delta$. If $\Delta_F=2$, the path and cycle bounds in [2, Corollary 7] give $\gamma_{\rm ID}(F)\le 2n/3$ except possibly for $n\in\{4,7\}$, for which $\gamma_{\rm ID}(F)\le (2n+1)/3$; in every case this is at most $n-(n-1)/\Delta$. These are precisely the starting cases in the proof of [2, Corollary 16].

Fix such an identifying code $C$ for $F$ and keep the code set fixed while the deleted edges are restored. Dominance is preserved under adding edges. Restoring one edge changes the trace $N[v]\cap C$ at at most two vertices, namely its two endpoints. The number of distinct traces can therefore decrease by at most two at that step: of the previous trace values, at most two could lose all their representatives. After all edges have been restored the number of distinct traces is at least $n-2k$.

In the final graph $G$, if two vertices still have equal traces, choose a code witness in the symmetric difference of their closed neighborhoods (nonempty by identifiability). This witness is not already in $C$ because the two traces were equal. Adding the witness to the code splits at least one class of coincident traces and cannot merge any other two classes, since restriction to the old code recovers the old traces. Thus each addition increases the number of trace classes by at least one. At most $2k$ additions suffice; together with the code bound for $F$ this gives (8). There is no need to suppose the intermediate graphs are identifiable. This changes the $4k$ term of [2, Corollary 16] to $2k$, without settling the conjecture for graphs requiring a linear number of edge deletions. The separate old general cubic bounds in [4] should not be counted as a new consequence of (8).

## 7. Related results, limitations, and checks

The conjecture for general cubic graphs containing triangles is not resolved here. The sufficient condition from (1) is a constraint on the edge density of the non-triangle induced subgraph, not a constraint on the number of triangles alone. A pseudoforest can have arbitrarily large components and can have vertices of degree three. The independent-set case permits arbitrary bridges and parallel edges between blocks in the contracted multigraph (the original graph remains simple). No Hamiltonicity, 3-edge-colourability of the original graph, or planarity assumption is used. Decomposition into perfect matchings takes place only in the bipartite multigraph of directed edge copies.

The earlier papers [1,2] and Sampaio [3] use the same closed-neighborhood definition. The exact finite triangle-covered case is also old: Foucaud and Perarnau [7, Construction 24, pp. 24–25] give the general regular clique expansion, including loopless multigraph bases. Sampaio's general triangle-covered lower bound and particular grid upper bound are further prior results. The construction here does not claim these as new. The principal mixed cases in this note are $U\ne\varnothing$, the sparse induced-subgraph criterion, and the independent-set refinement. Foucaud's 2009 thesis [4, Section 5.3] also studied general cubic upper bounds, including an improved bound for 2-connected cubic graphs; the present work does not replace those general-degree results by an unconditional $2n/3$ bound. A public computational collection [5] addresses equality in the *triangle-free* cubic bound, and another public note [6] addresses a separate question concerning vertices forced into every identifying code; they are not proofs of the mixed triangle upper bound. These public records are cited for scope, not as independently certified peer-reviewed work. The literature and public repository checks were targeted; no claim of exhaustive priority is made.

The accompanying `verify.py` is a standalone standard-library finite regression script, not a proof of Theorem 1. It constructs finite labelled cubic graphs by expanding selected blocks of connected loopless 3-regular multigraphs (allowing parallel edges only between expanded blocks). It checks the hypotheses on the actual expanded graph, the three bipartite matchings, normalization, resource partition, maximal packing and counting inequalities, and all identifying signatures. It also tests the independent-set refinement, the signature-count and witness-repair argument of Proposition 2 on the constructed cubic examples, named examples, and finite exhaustive and seeded random families. Running

```text
python3 -B verify.py
```

reproduces `verification.txt`. The all-input proof is the preceding argument; the script is only an additional independent means of testing the construction.

## References

1. F. Foucaud, R. Klasing, A. Kosowski, and A. Raspaud, *On the size of identifying codes in triangle-free graphs*, Discrete Applied Mathematics 160 (2012), 1532–1546, [DOI: 10.1016/j.dam.2012.02.009](https://doi.org/10.1016/j.dam.2012.02.009); [arXiv:1010.5975v3](https://arxiv.org/abs/1010.5975v3), Conjecture 1.
2. D. Chakraborty, F. Foucaud, M. A. Henning, and T. Lehtilä, *Identifying codes in triangle-free graphs of bounded maximum degree*, Journal of Graph Theory 112 (2026), 306–336, [DOI: 10.1002/jgt.70025](https://doi.org/10.1002/jgt.70025); [arXiv:2403.17877v4](https://arxiv.org/abs/2403.17877v4), Theorem 2, Corollaries 15–16 and Section 5.
3. R. M. Sampaio, *Identifying codes of Archimedean grids*, [arXiv:2610.32192v4](https://arxiv.org/abs/2610.32192v4) (2026), Theorems 4–5.
4. F. Foucaud, [*Les codes identifiants dans certaines classes de graphes*](https://perso.limos.fr/ffoucaud/Publications/MastersThesis/memoire_master2_florent_foucaud_codes_identifiants_2009.pdf), master's thesis (2009), Section 5.3.
5. P. Bogani, *Equality in the identifying-code bound for cubic graphs*, [pinned public note](https://github.com/pietrobogani/solved-conjectures/blob/1918b018fce406b50f2f0bcf27652deefdc9927b/results/identifying-code-equality/README.md) (2026), scope restricted to triangle-free cubic graphs.
6. `kolinhuang0427/open-math-results`, *Target: Non-Forced Vertex Equality Bound in Foucaud–Perarnau*, [pinned public note](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/foucaud-perarnau-1103.3756-nonforced-bound/TARGET.md) (2026).

7. F. Foucaud and G. Perarnau, *Bounds for identifying codes in terms of degree parameters*, Electronic Journal of Combinatorics 19(1) (2012), P32, [DOI: 10.37236/2036](https://doi.org/10.37236/2036); [journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v19i1p32/pdf/0), Construction 24, pp. 24–25.

**Provenance.** This is an AI-assisted research note. It distinguishes the results proved above from prior results and identifies the unresolved general case. Internal mathematical review and finite computational checks are not external peer review, formal proof-assistant verification, or journal publication.
