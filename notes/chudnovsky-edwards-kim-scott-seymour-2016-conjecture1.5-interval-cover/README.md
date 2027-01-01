---
title: Packing specified-edge dijoins when their support meets a reachability interval
author: AI-assisted research note
date: 2027-01-01
---

## Abstract

Chudnovsky, Edwards, Kim, Scott and Seymour conjectured that if a designated spanning connected set of arcs meets every directed cut of a digraph at least $k$ times, then it contains $k$ disjoint dijoins. The case $k=2$ was proved by Abdi, Dalirrooyfard and Neuwohner. We give an all-$k$ result under a different structural condition: after contracting the strongly connected components of the full digraph, there is a reachability interval $[a,b]$ containing at least one endpoint of each designated arc. A single integral maximum flow from $b$ to $a$, followed by local coloring at sources and sinks, yields the required packing. We provide a family of examples with unbounded discrepancy, a bridge in the designated support, and neither a chordal nor a series-parallel nor a source-sink-connected condensation. These examples can be realized with designated support a spanning tree. The unrestricted conjecture remains open.

## 1. Setting and the new result

All digraphs in this note are finite; distinguishable parallel and opposite arcs are allowed. Loops do not cross cuts. For a digraph $D=(V,A)$ and a vertex set $U$, let $\delta_D^+(U)$ be the arcs leaving $U$ and $\delta_D^-(U)$ the arcs entering $U$. Call a nonempty proper subset $U$ an ideal if no arc enters it. Its outgoing cut $\delta_D^+(U)$ is called a dicut. A dijoin is a set of arcs intersecting every dicut. We follow [1] in including the empty outgoing set if a nonempty proper ideal has no outgoing arc. Our positive lower bound on cut sizes excludes that possibility.

Let $R\subseteq A$ be a set of designated arcs, which we call red; the other arcs are called black. We are interested in the packing condition
$$
|\delta_D^+(U)\cap R|\ge k
\quad\text{for every nonempty proper ideal }U.
\tag{1}
$$
The desired conclusion is a partition of $R$ into $k$ indexed dijoin classes. Packing into pairwise disjoint subsets suffices, since leftover designated arcs may be put into any class. In the no-dicut case classes may be empty.

Chudnovsky--Edwards--Kim--Scott--Seymour [1, Conjecture 1.5] proposed this conclusion when the undirected graph of the red arcs is spanning and connected (in their compatible-digraph formulation, $D=S\cup T$ and $R=E(S)$). Abdi--Dalirrooyfard--Neuwohner [2, Theorem 2] proved the case $k=2$ and in fact a more general result for weakly bridge-connected positive support; their Conjecture 5 in Section 6 includes the original Conjecture 1.5 as a special case. The planar and caterpillar cases for two colors in [1] and the subsequent planar argument in [3] are prior results.

Let $\overline D$ denote the condensation of $D$, retaining every arc between distinct strongly connected components with its original label and designation. Thus $\overline D$ is a directed acyclic multigraph. Reachability is reflexive, and if $a,b$ are vertices of $\overline D$ with $a$ reaching $b$, define
$$
[a,b]=\{v:\ a\text{ reaches }v\text{ and }v\text{ reaches }b\}.
$$
We say an interval covers the red edges if every red arc in $\overline D$ has at least one endpoint in that interval. This is a vertex-cover condition on the red condensation, not on the black arcs. In particular, the interval need not be a chain of comparable vertices.

**Theorem 1 (interval cover).** Let $k\ge1$ be an integer and let $D,R$ satisfy (1). If there is a reachability interval $[a,b]$ in $\overline D$ covering the red edges, then $R$ can be partitioned into $k$ dijoins of $D$.

If there are no dicuts, the conclusion is automatic without an interval hypothesis. The theorem needs no additional connectivity condition on the red graph beyond its stated interval-cover condition. For the connected red supports in [1] it gives an all-$k$ sufficient condition, and its new scope relative to the general two-color result of [2] is of interest for $k\ge3$.

## 2. Proof of the interval-cover theorem

First, every ideal of $D$ is a union of strongly connected components: if an ideal contains $v$, it must contain every vertex reaching $v$. Thus the nonempty proper ideals of $D$ and of $\overline D$ correspond bijectively. The sets of crossing arcs, with their individual labels, are identical under this correspondence. A red arc internal to a component occurs in no dicut and may receive any color at the end. Hence it suffices to prove the theorem for an acyclic digraph. The case of no dicuts is immediate; in particular a one-component digraph is harmless. Work from now on in the condensation and write $I=[a,b]$.

We use the standard reverse-arc augmentation for dijoins (see [4] and [5, Proposition 2]). Form a capacitated auxiliary digraph on the same vertices. Give every original arc of $D$ capacity $k$, whether red or black, and for each red arc $e=(x,y)$ introduce a separate additional copy $(y,x)$ of capacity one, labelled by $e$. Original arcs and these new copies are distinct even if they have identical ends. Only the new copies will carry color information.

**Step 1: paths.** If $a\ne b$, consider any vertex set $W$ containing $b$ but not $a$. If an original arc leaves $W$, the outgoing auxiliary capacity is at least $k$. Otherwise no original arc leaves $W$, so its complement is a nonempty proper ideal of $D$. Condition (1) gives at least $k$ red arcs leaving the complement and entering $W$. Their new reverse copies leave $W$ and have total capacity at least $k$. By the integral maximum-flow minimum-cut theorem there is an integer flow of value $k$ from $b$ to $a$. Decompose its path part into $k$ unit simple directed paths $P_1,\ldots,P_k$ from $b$ to $a$ (cycles can be discarded). Each added reverse copy has capacity one and therefore is used by at most one of the paths.

Precolor an original red arc by color $i$ if its reverse copy is used by $P_i$. We never color an arc merely because its original-direction copy occurs on a path. Consequently there is no conflict, although paths are allowed to share the original arcs. When $a=b$, omit Step 1 and initially leave every red arc uncolored.

**Step 2: source and sink stars.** For every source $x$ outside $I$, its outgoing red star (the set of all red arcs leaving $x$) has at least $k$ arcs by applying (1) to $\{x\}$. Because the interval covers the red edges, all those arcs end in $I$. If $a\ne b$, every simple auxiliary path uses at most one reverse copy of a red arc incident to $x$: all such copies enter $x$, the original arcs incident to a source leave it, and $x$ is not a path endpoint. Thus on this star the precolored arcs have distinct colors. There are enough uncolored arcs to assign each missing color to at least one arc. When $a=b$, the same assignment is possible directly. Do this for every source outside $I$.

For a sink $y$ outside $I$, apply (1) to the complement of $\{y\}$. Every red arc entering $y$ originates in $I$. A simple auxiliary path uses at most one of its new reverse copies, which leave $y$. Complete the colors of each such incoming star in the same manner. The red stars processed in this step are pairwise disjoint as sets of arcs: two distinct outside vertices cannot share a red arc since every red edge has an endpoint in $I$. A vertex which were both a source and a sink would be isolated and would contradict (1) in a digraph on at least two vertices. Thus no subsequent assignment conflicts with an earlier one. Color every remaining red arc arbitrarily.

**Step 3: verification of every dicut.** Let $U$ be any nonempty proper ideal.

If $a\notin U$, no vertex of $I$ belongs to $U$, since $a$ reaches every vertex in $I$. The finite acyclic digraph induced by $U$ contains a source that is also a source of $D$: otherwise some entering arc would contradict the ideal condition. The red star of this source, which is outside $I$, has all its endpoints other than the source in $I$. It therefore leaves $U$ in its entirety, and Step 2 ensures that it contains every color.

If $b\in U$, every vertex of $I$ belongs to $U$ since each reaches $b$. The complement of $U$ is closed under successors. It contains a sink of $D$ outside $I$, and all red arcs entering that sink originate in $I$. Its entire incoming red star crosses the dicut and sees every color.

The remaining case is $a\in U$ and $b\notin U$. Necessarily $a\ne b$. Each $P_i$ starts outside $U$ and ends inside $U$. The path must have an arc entering $U$; no original arc enters this ideal, so that arc is an added reverse copy. Its corresponding red arc leaves $U$, and Step 1 gave it color $i$. Every color thus occurs in the dicut.

These cases cover all nonempty proper ideals, including $a=b$ when only the first two cases are needed. Each color class is a dijoin in the condensation. The initial correspondence of cut shores lifts the classes to $D$; adding the remaining internal red arcs arbitrarily completes a partition of $R$. $\square$

This construction is algorithmic: strong components, reachability, a capacitated integral maximum flow with distinct arc identities, path decomposition, and local assignments are sufficient. The theorem's hypothesis can be checked by trying ordered pairs of condensation vertices and testing whether their interval covers the red edges. We have not claimed that finding $k$ dijoins for the unrestricted problem reduces to just a single flow.

The interval-cover condition is stronger than the condition of having a source reaching every sink and a sink reachable from every source. Indeed, when dicuts exist, take a source reaching $a$ and a sink reachable from $b$. Every outside source has a red arc to $I$, and every outside sink receives a red arc from $I$, by (1). Sources and sinks in $I$ also have the required reachability. Thus the chosen source and sink have the indicated properties. Williams and Guenin [6, Conjecture 1.5] proposed a packing theorem for that broader condition. Our theorem does not resolve their conjecture either.

## 3. Infinite examples outside several earlier sufficient conditions

The following construction illustrates why Theorem 1 is not restricted to the previously known conditions of source-sink connectivity, chordality, series-parallel structure, or small discrepancy.

Let $k\ge3$, $q\ge2k+2$, and $r\ge3$ be arbitrary integers. Form a digraph with the hub vertices $h_1,\ldots,h_q$, the outer sources $x_1,\ldots,x_r,z$, the outer sinks $y_1,\ldots,y_r,w$, and one more vertex $v$. All arcs are listed below; each is a separate arc, and all arcs in this particular digraph have multiplicity one.

- Put a red arc $h_i\to h_j$ for each $i<j$.
- Each $x_i$ sends red arcs to the last $k+1$ hubs, and $z$ sends red arcs to the last $k$ hubs.
- Each $y_i$ receives red arcs from the first $k+1$ hubs, and $w$ receives red arcs from the first $k$ hubs.
- Add the six black arcs $x_1\to y_1,y_2$, $x_2\to y_2,y_3$, and $x_3\to y_3,y_1$.
- Add the red arc $h_1\to v$ and the black arcs $h_2\to v$ and $v\to h_q$.

The digraph is acyclic. Its red graph is spanning and connected. The interval $[h_1,h_q]$ contains all hubs and $v$, and every red arc meets it. We now verify (1).

If a nonempty proper ideal contains some but not all hubs, its intersection with them is an initial segment of size $j$, where $1\le j<q$. There are $j(q-j)\ge q-1>k$ red arcs of the hub clique crossing its boundary.

If an ideal contains no hubs, it can contain neither an outer sink nor $v$, since each of these has an incoming hub arc. It therefore contains an outer source, whose entire outgoing red star goes to hubs outside the ideal and has size at least $k$.

If the ideal contains all hubs, it must also contain $v$ since $v\to h_q$. Every outer source is forced into the ideal by its red arcs to hubs. As the ideal is proper, some outer sink lies outside it, and that sink's incoming red star has at least $k$ arcs, all crossing the dicut.

In fact the minimum red dicut size is exactly $k$, by the singleton ideal $\{z\}$. By Theorem 1 the red arcs admit $k$ disjoint dijoins, and the singleton ideal shows that no more can exist. The parameters are unbounded.

Here are explicit checks against known sufficient conditions.

1. **Source-sink connectivity.** The old source-sink-connected packing theorem of Schrijver and Feofiloff--Younger is recalled in [4] and [6]. In our digraph, $z$ does not reach $w$: the hubs that $z$ can reach are all later than the incoming neighbors of $w$, and the only black arcs out of the named outer sources involve the $x_i$, not $z$. In particular, the reachability relation is not source-sink connected. More precisely, no red-route path from the $x_i$ can reach any $y_j$ through the hubs, since the first and last $k+1$ hub groups are disjoint. Neither $h_1$ nor $h_2$ nor $v$ can be reached from the late group. The black outer arcs are the only reachability relations between the listed outer sources and outer sinks.

2. **Chordality and series-parallel structure.** In the underlying graph of the (already acyclic) digraph, the six vertices $x_1,x_2,x_3,y_1,y_2,y_3$ induce a cycle of length six, even after taking the transitive closure. Thus the weighted chordal theorem of Cornuéjols--Liu--Ravi [7, Theorem 1] does not apply; this example is also not a graph in which induced cycles have length at most five. The clique on the $q$ hubs contains $K_4$, excluding series-parallel structure. The outer six arcs are cover relations in the reachability order (there is no alternate directed path between the respective endpoints), so that order is not the transitive closure of a directed tree, another old class recalled in [6].

3. **Discrepancy.** For weight one on red arcs and zero on black arcs, put
$$
\rho(k,D)=\frac1k\sum_{u\in V}
 \bigl((d_R^+(u)-d_R^-(u))\bmod k\bigr),
$$
with residues in $\{0,\ldots,k-1\}$. This is the parameter used by Abdi--Cornuéjols--Zlatin [8]. The $r$ vertices $x_i$ have residue $1$, and the $r$ vertices $y_i$ have residue $k-1$. Their contribution is $rk$ to the numerator, so $\rho(k,D)\ge r$. Reversing the digraph interchanges these two residues, and gives the same bound for the reversed discrepancy. Thus neither discrepancy is at most two, the weighted sufficient range in [8].

   Moreover, no vertex is a pseudo-cut-vertex as defined in [8, Definition A.1 in the cited author version]: deletion of any one vertex leaves no dicut of red weight zero. If the deleted vertex is not $h_1$, the remaining red graph is connected. If the deleted vertex is $h_1$, the only red-isolated vertex is $v$ and the rest of the red graph is connected. A zero-weight cut would then separate $v$ from the rest, which cannot be a dicut because $h_2\to v$ and $v\to h_q$ give opposite crossing black arcs. The cut of weight $k$ used above is a singleton shore, and the only other minimum-cut shore is the complement of $\{w\}$: a shore splitting the hubs has weight strictly greater than $k$, and a shore not splitting the hubs crosses complete outer stars. Consequently the example does not get its packing by splitting at a nontrivial minimum dicut.

4. **All-cut connectivity and tree peeling.** The red edge $h_1v$ is a bridge in the underlying red graph. In particular the red graph does not contain two edge-disjoint spanning trees. At the shore $\{v\}$, the total red size of the cut is one, with just one nonzero directional red count. Thus the all-cut hypotheses in the weighted splitting results [9, Theorems 18 and 19] fail. The ordinary tree-peeling sufficient condition using $k-1$ spanning trees, as recorded in [10], cannot be applied to this red graph for $k\ge3$. Nor can an ordinary approximation theorem producing dijoins which may use black arcs supply the required designated packing.

These checks assert failure of the specified sufficient conditions, not a complete classification of all previously studied packable instances.

## 4. Spanning-tree realizations

For clarity, the requirement that the designated support be a spanning tree alone, without any additional structural condition, is equivalent to the full connected-support Conjecture 1.5. This elementary reduction is useful when describing the scope of our result.

Indeed, take a connected red graph, fix a red spanning tree, and keep its arcs. For each remaining red arc, replace one endpoint by a separate new leaf vertex. Keep its direction and its label, and add two black arcs, one in each direction, between the new vertex and the endpoint it replaced. A red loop can simply be ignored for packing and reinserted at the end. The new red graph is a spanning tree, consisting of the retained tree and one red leaf edge for each non-tree arc. It is allowed to use opposite black arcs because the compatible-digraph definition in [1] distinguishes edges and their directions rather than restricting to orientations of a simple graph.

Every ideal must put each new leaf and its original endpoint on the same side, due to the two black arcs. Hence nonempty proper ideals correspond bijectively before and after splitting. Each original red arc is crossed by a shore exactly when its replacement is crossed by the corresponding shore. The red minimum cut size and every packing into color classes therefore agree. If a solution for spanning red trees held without additional restrictions, this reduction would give a solution for arbitrary connected red supports.

Apply the reduction to the examples of Section 3. Each non-tree red edge has at least one hub endpoint, so we can keep a hub endpoint and make the other endpoint into the new leaf. The black two-way arcs attach each clone to its original strongly connected component. The condensation of the new full digraph is exactly the acyclic digraph in Section 3, with the same individually labelled arcs between components. In particular $[h_1,h_q]$ still covers its red support, and all the condensation-level checks of Section 3 still hold. Thus the examples give an infinite family of connected spanning-tree supports in the actual setting of [1]. We make no assertion that all such trees satisfy the interval-cover hypothesis.

## 5. Reproduction, scope and provenance

The proof of Theorem 1 is entirely mathematical, using the classical integral max-flow minimum-cut theorem. The reverse-arc augmentation is an established tool; the contribution here is the sufficient reachability-interval condition and the completion of path colors by red source and sink stars. We do not claim a new max-flow or reversal theorem, the known two-color connected-support theorem, a resolution of the broader super-source/super-sink conjecture, or unrestricted Woodall or CEKSS.

A bounded search of academic sources and public research repositories found several recent unweighted improvements, computational studies, and structural reductions for other settings, as well as the older weighted results discussed above; it did not identify the same interval-cover result. This is a scope comparison, not an assertion of absolute priority.

Run the companion standard-library checker:
`python3 -B verify.py`
The frozen output is in `verification.txt`. It implements the coloring construction on arc-labelled multigraphs and checks every ideal of modest regression instances exactly. It also checks the explicitly described family, its minimum cuts, discrepancy, absence of a pseudo-cut-vertex in the condensation, and its spanning-tree lift. These computations are regression tests; the conclusions for all parameters follow from the proof and example construction, not from enumeration.

## References

[1] M. Chudnovsky, K. Edwards, R. Kim, A. Scott and P. Seymour, *Disjoint dijoins*, Journal of Combinatorial Theory, Series B 120 (2016), 18--35. [DOI 10.1016/j.jctb.2016.04.002](https://doi.org/10.1016/j.jctb.2016.04.002); [author version](https://web.math.princeton.edu/~mchudnov/Woodall.pdf), Conjectures 1.4 and 1.5, Theorem 1.6.

[2] A. Abdi, M. Dalirrooyfard and M. Neuwohner, *Strong orientation of a connected graph for a crossing family*, Operations Research Letters 62 (2025), 107333. [DOI 10.1016/j.orl.2025.107333](https://doi.org/10.1016/j.orl.2025.107333); [author version](https://ahmadabdi.com/papers/tree-orientation.pdf), Theorems 1 and 2, Sections 5 and 6.

[3] A. Abdi, M. Dalirrooyfard and M. Neuwohner, *Cosigning Crossing Families and Outer-Planar Gadgets*, [arXiv:2602.24124v2](https://arxiv.org/abs/2602.24124v2), Theorem 1.4.

[4] F. B. Shepherd and A. Vetta, *Visualizing, finding and packing dijoins*, in Graph Theory and Combinatorial Optimization, Springer (2005), 219--254. [DOI 10.1007/0-387-25592-3_8](https://doi.org/10.1007/0-387-25592-3_8).

[5] G. Cornuéjols, S. Liu and R. Ravi, *Approximately packing dijoins via nowhere-zero flows*, Combinatorica (2025). [DOI 10.1007/s00493-025-00159-x](https://doi.org/10.1007/s00493-025-00159-x); [author version](https://www.andrew.cmu.edu/user/gc0v/webpub/Approx_dijoin.pdf), Proposition 2.

[6] A. M. Williams and B. Guenin, *Advances in packing directed joins*, Electronic Notes in Discrete Mathematics 19 (2005), 249--255. [DOI 10.1016/j.endm.2005.05.034](https://doi.org/10.1016/j.endm.2005.05.034); [author-uploaded version](https://www.researchgate.net/publication/220081912_Advances_in_packing_directed_joins), Theorem 1.2 and Conjecture 1.5 (the uploaded version lists the authors in reverse order).

[7] G. Cornuéjols, S. Liu and R. Ravi, *A min-max relation on dicuts and dijoins in weighted chordal digraphs*, Journal of Graph Theory 113 (2026), 462--469. [DOI 10.1002/jgt.70076](https://doi.org/10.1002/jgt.70076); [author version](https://www.andrew.cmu.edu/user/gc0v/webpub/Edmonds_Giles_in_Chordal_Graphs.pdf), Theorem 1.

[8] A. Abdi, G. Cornuéjols and M. Zlatin, *On packing dijoins in digraphs and weighted digraphs*, SIAM Journal on Discrete Mathematics 37(4) (2023), 2417--2461. [DOI 10.1137/22M1506511](https://doi.org/10.1137/22M1506511); [author version, 12 June 2023](https://ahmadabdi.com/papers/dijoins.pdf), Theorem 5.18 and Definitions A.1 and A.4 (numbering refers to this version).

[9] A. Abdi, G. Cornuéjols and G. Zambelli, *Arc connectivity and submodular flows in digraphs*, Combinatorica 44 (2024), 1069--1090. [DOI 10.1007/s00493-024-00108-0](https://doi.org/10.1007/s00493-024-00108-0), Theorems 18 and 19.

[10] T. Correia, *A strict quarter bound for packing dijoins and tree-peeling strengthenings*, research preprint and author report, December 2026. [Author's result statement and links](https://www.tomdco.com/research/woodall-strict-quarter-bound), companion tree-peeling result. The author's claims are for the unweighted setting; we do not rely on the claimed new approximation bound.
