---
title: "A degree-independent undirected girth bound for Pullman's conjecture"
---

## Abstract

Pullman's conjecture asks whether every orientation $D$ of an odd-regular graph has a decomposition into exactly its excess $\operatorname{ex}(D)$ simple directed paths. Patel and Yıldız (2026) proved this for random regular graphs and for graphs of girth at least $200d^2$, where $d$ is the regular degree. We give a degree-independent sufficient undirected girth: every finite simple odd-regular graph of undirected girth at least $41$ is strongly consistent. The proof uses independent random local transition matchings, a weighted count of simple directed cycles by rooted random walks, and a remaining short path that is uniquely determined by its endpoints. More generally, for directed girth we obtain a bound of order $(d/\theta)\log(d/\theta)$, where $d$ is the maximum semidegree and every directed cycle has a proportion at least $\theta$ of vertices with nonzero imbalance. We also give a sufficient condition for consistency of all sufficiently large odd balanced bipartite tournaments with uniform absolute imbalance, using Granet's regular bipartite tournament Hamilton decomposition theorem. These are partial results toward Pullman's conjecture, not a proof for all odd-regular graphs or all odd balanced bipartite tournaments.

## 1. Problem and results

Throughout, a digraph is finite, has no loops and has at most one arc in each ordered direction. In general a digraph may have both opposite arcs between two vertices. An orientation of a simple graph has exactly one direction for every underlying edge and has no opposite pair of arcs. A directed path is simple: it visits each vertex at most once and has at least one arc. A path decomposition partitions the **arcs**, not the vertices; different paths may share vertices. Let $\operatorname{pn}(D)$ be the minimum number of paths in such a decomposition. Set

$$
b(v)=d^+(v)-d^-(v),\qquad
\operatorname{ex}(D)=\frac12\sum_{v\in V(D)}|b(v)|.
$$

Since the sum of all imbalances is zero, the excess equals both $\sum_{v:b(v)>0}b(v)$ and $\sum_{v:b(v)<0}-b(v)$. Every path decomposition satisfies $\operatorname{pn}(D)\ge\operatorname{ex}(D)$: at each vertex its number of path starts minus its number of path ends is $b(v)$. Call $D$ consistent if equality holds. An undirected graph is strongly consistent if all its orientations are consistent. Write $g_{\rm dir}(D)$ for the length of a shortest simple directed cycle, allowing a cycle of length two if opposite arcs are present, and $g_{\rm undir}(G)$ for the ordinary undirected girth of a simple graph. Either girth is infinite if there is no corresponding cycle.

Pullman's 1980 private communication was recorded by Reid and Wayland in 1987 [1]. They proved the cubic case; their formulation that a minimum decomposition has no vertex that is both a start and an end is equivalent to consistency. Patel and Yıldız restated the conjecture in [2, Conjecture 1.2, p. 2]: every $d$-regular graph for odd $d$ is strongly consistent. Their Theorems 1.3 and 1.4 prove the almost-all result for fixed odd $d$ and the undirected girth condition $g_{\rm undir}(G)\ge 200d^2$. Their Theorem 3.1 is more general: maximum semidegree at most $d$, directed girth at least $200d^2$, and nonzero imbalance at every vertex suffice for consistency. Their Theorem 3.2 permits some zero-imbalance vertices using directed girth at least $1000d^2$ and a $k$-sparse zero set for $k\ge20d^2+2$: every zero-imbalance vertex has at most one other zero-imbalance vertex within underlying distance $k$. Section 5 expressly discusses improving the girth dependence, the unresolved case of degree five, and strongly consistent complete balanced bipartite graphs with odd part sizes. The general nonregular analogue for all graphs with odd vertex degrees is false, as shown in [2, Proposition 5.1].

We prove the following.

**Theorem 1 (degree-independent undirected girth).** Let $G$ be any finite simple $d$-regular graph with $d$ a positive odd integer. If $g_{\rm undir}(G)\ge41$, then $G$ is strongly consistent.

**Theorem 2 (directed girth with imbalance on cycles).** Let $D$ be any digraph with maximum semidegree at most the integer $d\ge2$. Suppose that for some real $0<\theta\le1$, every simple directed cycle $C$ has at least $\theta|C|$ vertices $v$ with $b(v)\ne0$. If

$$
g_{\rm dir}(D)\ \ge\ \left\lceil \frac{24d}{\theta}\log\frac{2d}{\theta}\right\rceil,
\tag{1}
$$

then $D$ is consistent. Here and below $\log$ is the natural logarithm. The conclusion is also true for $d\le1$ with the same positive-density condition on directed cycles, without a girth hypothesis.

Thus with no zero-imbalance vertices the directed girth threshold becomes $\lceil24d\log(2d)\rceil$, improving the quadratic dependence in [2, Theorem 3.1]. A useful instance with zero-imbalance vertices is the following. If the zero-imbalance vertices induce an underlying simple graph of maximum degree at most one and $d\ge2$, then directed girth at least $\lceil72d\log(6d)\rceil$ suffices. This allows pairs of zero-imbalance vertices close to other such pairs, provided their induced graph still has maximum degree at most one. It does not require the distance separation in [2, Theorem 3.2]. These two zero-set conditions are not asserted to contain one another.

**Theorem 3 (a balanced bipartite tournament class).** Let $D$ be an orientation of the complete balanced bipartite graph $K_{q,q}$, with $q$ odd. Suppose all $2q$ vertices have absolute imbalance $h$ for the same positive integer $h$. Let $a$ be the number of positive-imbalance vertices on the first side, and put $s=2a-q$. If $|s|\le h$ and $q+h$ is sufficiently large, then $D$ is consistent, with

$$
\operatorname{pn}(D)=qh.
\tag{2}
$$

Both $h$ and $s$ are odd, and $1\le h\le q$. The size threshold here comes from the previous Hamilton decomposition theorem of Granet [3]; it does not depend on the orientation. In particular, this covers all sufficiently large odd balanced bipartite tournaments of absolute imbalance one for which each side has its positive- and negative-imbalance counts differing by one.

Theorem 1 makes the undirected girth requirement independent of the regular degree, and is stronger than the previous sufficient undirected girth $200d^2$. It does not settle the possible degree-independent **directed** girth threshold in the more general setting of [2, Theorem 3.1]. Theorem 3 is a restricted dense case, not strong consistency of $K_{q,q}$ against all orientations. We prove Theorems 1 and 2 together, by first deriving a general transition-matching criterion.

## 2. Random transition matchings

At a vertex $v$, pair as many incoming arcs bijectively with outgoing arcs as possible, using each arc at most once in this local pairing. Explicitly, if the number of incoming arcs is at most the number of outgoing arcs, choose a uniformly random injection of the incoming arcs into the outgoing arcs; in the other case, choose a uniformly random injection of the outgoing arcs into the incoming arcs and view its pairs in incoming-to-outgoing order. All vertices make these choices independently. Write

$$
m_v=\max(d^+(v),d^-(v)).
$$

If an incoming arc and an outgoing arc are specified at $v$, the probability of their being paired is $1/m_v$. The statement requires that both specified arcs exist, so $m_v\ge1$. At an isolated vertex the matching is empty.

Each paired incoming-to-outgoing transition declares an arc to have a successor. On the set of all arcs of $D$ this defines an auxiliary directed graph of indegree and outdegree at most one, with at most one predecessor and one successor for any arc. Its components are directed chains or directed cycles. Reading the arcs of a chain in order yields a directed trail in $D$. The first arc in a chain is precisely an arc unpaired with an incoming arc at its tail; the total number of these unpaired outgoing arcs is

$$
\sum_v \max(d^+(v)-d^-(v),0)=\operatorname{ex}(D).
\tag{3}
$$

It remains to ensure the chains are simple paths in the original digraph and that there are no closed components.

For every simple directed cycle $C$ of length $\ell$ and every marked vertex $z$ on it, let $E_{C,z}$ be the event that, at all vertices $v$ of $C$ other than $z$, its incoming arc on $C$ is paired with its outgoing arc on $C$. No pairing is specified at $z$. By independence of local matchings,

$$
p_{C,z}:=\mathbb P(E_{C,z})=\prod_{v\in V(C)\setminus\{z\}}\frac1{m_v}
= m_z\prod_{v\in V(C)}\frac1{m_v}.
\tag{4}
$$

Every directed cycle in the auxiliary transition graph corresponds to a closed trail in $D$. If an open auxiliary chain has a repeated vertex in $D$, it contains a nonempty closed subtrail. In either case, choose a shortest nonempty contiguous closed subtrail (cyclically for a closed component). Its interior vertices are distinct, and none equals its first and last vertex. Therefore it is a simple directed cycle of $D$ whose transitions at every vertex other than the first are paired. This is a bad event of the form in (4). Conversely, if a bad event occurs, its specified transitions concatenate the cycle arcs into a closed trail segment, or a closed component if the remaining transition is also paired, so the auxiliary components are not all simple paths in $D$.

Consequently, if there is a choice of local matchings avoiding every $E_{C,z}$, all auxiliary components are simple paths and (3) gives a perfect path decomposition. We will show that simultaneous avoidance occurs with positive probability. This treatment of marked cycles is important: merely forbidding fully paired directed cycles would not preclude repeated original vertices on an open chain.

### 2.1. A local lemma criterion

For real $\lambda>0$, assign to each event $E=E_{C,z}$ with cycle length $\ell(E)$ the weight

$$
x_E=p_{C,z}\exp(\lambda\ell(E)).
$$

Suppose that for every vertex $u$ we have

$$
\sum_{E:\,u\in V(C)}x_E\le U,\qquad U\le\frac12,\qquad 2U\le\lambda.
\tag{5}
$$

The sum in (5) includes events whose marked vertex is $u$, even though such events do not constrain the pairing at $u$. This is an overcount useful for bounding dependency. Join two distinct bad events in a dependency graph whenever their cycles intersect in a vertex. Nonneighbors of an event collectively use only random variables outside its cycle, so that event is independent of the joint collection of nonneighbors. For an event on a cycle of length $\ell$, the sum of neighboring weights is at most $\ell U$. Also $0<x_E\le U\le1/2$, using any vertex of its cycle in (5). The elementary inequality $\log(1-x)\ge-2x$ for $0\le x\le1/2$ yields

$$
x_E\prod_{E'\sim E}(1-x_{E'})
\ \ge\ p_E\exp(\lambda\ell-2\ell U)
\ \ge\ p_E.
$$

The asymmetric Lovász local lemma implies simultaneous avoidance of the finite family of events [4]. For completeness, in the version used here: given a dependency graph with joint independence of each event from its nonneighbors and numbers $0<x_i<1$ such that $\mathbb P(E_i)\le x_i\prod_{j\sim i}(1-x_j)$, one proves inductively on the size of a conditioning set $S$ not containing $i$ that $\mathbb P(E_i\mid\bigcap_{j\in S}\overline E_j)\le x_i$. Split $S$ into its nonneighbors and its neighbors of $i$. The conditional numerator after conditioning on nonneighbors is bounded by $\mathbb P(E_i)$, by independence, and the conditional probability of avoiding the neighbors is at least $\prod_{j\in S,\,j\sim i}(1-x_j)$ by the induction applied successively to these neighbors. The same inductive argument shows that all conditioning probabilities used are positive. This proves the bound, and multiplying the successive avoidance probabilities over the whole event family gives a strictly positive probability of avoiding every event. Thus (5) is sufficient for consistency. If there are no directed cycles there are no bad events and the conclusion follows directly from the local matchings.

## 3. A weighted directed-cycle count

Assume now maximum semidegree at most $d\ge2$. A nonzero-imbalance vertex is called positive or negative according to the sign of $b(v)$. On a directed cycle, every vertex has both an incoming and an outgoing arc. For a negative vertex on that cycle,

$$
\frac{d^+(v)}{m_v}\le1-\frac1d;
$$

and for a positive vertex one has the same inequality for $d^-(v)/m_v$. All other such ratios are at most one.

Fix a vertex $u$ and an integer $\ell\ge2$. Define the sum over simple directed cycles as unrooted cyclic objects (each rotation represents the same cycle):

$$
W_\ell(u)=
\sum_{\substack{C\ {\rm simple\ directed}\\ |C|=\ell,\ u\in V(C)}}
\prod_{v\in V(C)}\frac1{m_v}.
\tag{6}
$$

For cycles through $u$ we can start each cycle uniquely at $u$. Consider the random walk starting at $u$ and choosing an outgoing arc uniformly at each step, stopping if there is no outgoing arc. For a particular rooted simple directed cycle of length $\ell$, the probability of following its particular sequence of $\ell$ arcs is exactly $\prod_{v\in V(C)}1/d^+(v)$. The events specifying these different rooted sequences of the same length are disjoint, so their probabilities sum to at most one.

Assume the cycle condition of Theorem 2. Split the cycles summed in (6) into those having at least $\theta\ell/2$ negative vertices and all remaining cycles, which have at least $\theta\ell/2$ positive vertices. For a cycle in the first class,

$$
\prod_{v\in V(C)}\frac1{m_v}
=
\left(\prod_{v\in V(C)}\frac1{d^+(v)}\right)
\left(\prod_{v\in V(C)}\frac{d^+(v)}{m_v}\right)
\ \le\
\mathbb P(\text{follow this rooted cycle})\,e^{-\theta\ell/(2d)}.
$$

For the second class perform the same calculation in the digraph with all arcs reversed, starting at the same root $u$; the roles of positive and negative vertices switch. The estimate is on each fixed sequence and the sequences are disjoint, so no independence of the successive visited vertices is being assumed. Summing both classes gives

$$
W_\ell(u)\le 2e^{-\theta\ell/(2d)}.
\tag{7}
$$

For a given cycle $C$, summing the probabilities (4) over its possible marks gives $(\sum_{z\in V(C)}m_z)\prod_{v\in V(C)}1/m_v$. As $m_z\le d$, the sum over events of length $\ell$ whose cycles contain $u$ is at most $d\ell\,W_\ell(u)$. Combining this with (7), we obtain the uniform bound

$$
\sum_{\substack{E:\,u\in V(C)\\\ell(E)=\ell}}p_E
\le 2d\ell e^{-\theta\ell/(2d)}.
\tag{8}
$$

### 3.1. Proof of Theorem 2

If $D$ is acyclic the result has already been established. Otherwise let $g=g_{\rm dir}(D)$ and take $\lambda=\theta/(8d)$ in (5). Then (8) shows that we may use

$$
U=2d\sum_{\ell=g}^{\infty}\ell e^{-3\theta\ell/(8d)}.
\tag{9}
$$

We verify (5) explicitly. The elementary inequality $1-e^{-x}\ge x/2$ for $0\le x\le1$ follows, for example, by integrating $e^{-t}\ge1-t$ on this interval. Put $r=e^{-3\theta/(8d)}$ and $Q=3\theta g/(8d)$. The geometric tail identity and the inequality just stated yield

$$
\begin{aligned}
U&=2d\,r^g\left(\frac{g}{1-r}+\frac{r}{(1-r)^2}\right)\\
&\le \frac{256}{9}\frac{d^3}{\theta^2}(Q+2)e^{-Q}.
\end{aligned}
\tag{10}
$$

By (1), $Q\ge9\log(2d/\theta)$. The function $(Q+2)e^{-Q}$ is decreasing for $Q\ge0$. Hence

$$
\begin{aligned}
\frac{16d}{\theta}U
&\le\frac89\frac{\theta^6}{d^5}
\left(9\log\frac{2d}{\theta}+2\right)\\
&\le\frac{80}{9}\frac{\theta^5}{d^4}
\le\frac59<1.
\end{aligned}
\tag{11}
$$

For the middle inequality use $\log(2x)\le x$ for $x\ge2$ and $2\le x$, with $x=d/\theta$. Thus $U\le\theta/(16d)=\lambda/2$, and $U\le1/2$. The criterion (5) proves consistency.

If $d\le1$, a simple directed cycle would consist entirely of zero-imbalance vertices: at each of its vertices the unique incoming and outgoing arcs would be already accounted for by the cycle. The positive-density assumption excludes every such cycle, so the digraph is acyclic and consistent.

With $\theta=1$, (1) applies whenever all vertex imbalances are nonzero. In particular the new threshold has order $d\log d$, whereas the previous sufficient directed girth in [2, Theorem 3.1] has order $d^2$. It is strictly smaller for integers $d\ge2$.

To see the stated zero-set corollary, let $Z=\{v:b(v)=0\}$ and suppose the underlying graph induced by $Z$ has maximum degree at most one. Under its stated girth bound there are no directed cycles of length two. On any simple directed cycle $C$ of length at least three, no three consecutive vertices can all belong to $Z$, since the middle one would then have two distinct neighbors in $Z$. Thus every group of three cyclically consecutive vertices contains a nonzero-imbalance vertex. Counting these groups around $C$ shows that $C$ has at least $|C|/3$ vertices outside $Z$. Apply Theorem 2 with $\theta=1/3$.

The directed cycle condition, rather than a general claim about all graphs of odd degree, is used throughout. In particular the proof does not cover the counterexamples in [2, Proposition 5.1].

## 4. Proof of Theorem 1

Let $D$ be any orientation of the simple odd $d$-regular graph $G$, where $g_{\rm undir}(G)\ge41$. Every vertex has nonzero imbalance because its total degree is odd. For $d=1$ the result is immediate, and for $d=3$ it is the known result of Reid and Wayland [1]. We assume that $d\ge5$; thus $m_v\ge(d+1)/2>d/2$ at every vertex and maximum semidegree is at most $d$.

The key extra information supplied by the undirected girth condition is a uniqueness property for short paths. Put $H=20$. For any two specified vertices of $G$ there is at most one undirected simple path of length $H$ between them with the specified ordered endpoints. Indeed, two different simple paths of this length with the same endpoints would have a union containing an undirected cycle with at most $2H=40$ edges, contrary to the girth hypothesis. The same assertion holds with an orientation imposed, since a directed path determines such an undirected path.

Fix $u$ and $\ell\ge41$ in (6). Each simple directed cycle through $u$ has a unique rooted sequence $u=v_0,v_1,\ldots,v_\ell=u$. Its prefix of $\ell-H$ arcs, ending at $v_{\ell-H}$, can have at most one continuation back to $u$ along a simple $H$-arc path. In counting products in (6), the prefix accounts for the $\ell-H$ departure vertices $v_0,\ldots,v_{\ell-H-1}$; the remaining $H$ departure vertices $v_{\ell-H},\ldots,v_{\ell-1}$ belong to the suffix. Every suffix weight is at most

$$
\prod_{i=\ell-H}^{\ell-1}\frac1{m_{v_i}}\le (2/d)^H.
$$

As before split the cycles into those with at least $\ell/2$ negative vertices and the rest, with at least $\ell/2$ positive vertices. For a cycle of the first class, its prefix contains at least $\ell/2-H$ negative departure vertices. This number is positive since $\ell\ge41$ and $H=20$. Therefore the weight of the prefix is at most the probability of following that particular prefix in the forward random walk times

$$
(1-1/d)^{\ell/2-H}\le e^{-\ell/(2d)+H/d}.
$$

For every fixed prefix there is at most one cycle continuation, so each relevant prefix probability is counted only once in that class; the distinct prefix sequences give disjoint random-walk events of the same fixed length. In the second class use the reverse random walk and the same uniqueness argument. This proves the sharper inequality

$$
W_\ell(u)\le 2(2/d)^H e^{H/d-\ell/(2d)}.
\tag{12}
$$

The uniqueness of the suffix is an undirected-girth fact, and is the reason the new conclusion is specific to high undirected girth. The lower bound on $m_v$ uses regularity of the underlying graph.

Once again summing over the marks costs a factor at most $d\ell$. Use $\lambda=1/(8d)$ in the local lemma criterion. If there are directed cycles, let $g=g_{\rm dir}(D)$, which is at least $41$. From (12) we can take

$$
U=2d(2/d)^H e^{H/d}
\sum_{\ell=g}^{\infty}\ell e^{-3\ell/(8d)}.
$$

Apply the geometric estimate (10) with $\theta=1$. For $Q=3g/(8d)\ge0$, one has $(Q+2)e^{-Q}\le2$. It follows that

$$
U\le\frac{512}{9}d^3(2e^{1/d}/d)^H.
\tag{13}
$$

Since $d\ge5$, $e^{1/d}\le e^{1/5}<5/4$ (the latter follows by comparing the exponential series with the geometric series). With $H=20$, we have the strict numerical bound

$$
\begin{aligned}
16dU
&\le \frac{8192}{9}d^4(2e^{1/d}/d)^{20}\\
&<\frac{8192}{9}d^4(5/(2d))^{20}\\
&\le\frac{8192}{9}\,5^4\,2^{-20}\\
&=\frac{5120000}{9\cdot1048576}<1,
\end{aligned}
\tag{14}
$$

where the third inequality uses the decrease of $d^{4-20}$ for $d\ge5$. In particular $U\le1/(16d)=\lambda/2$ and $U\le1/2$. Apply (5) to obtain a perfect path decomposition. The acyclic case also follows from Section 2. Since the orientation was arbitrary, $G$ is strongly consistent. This completes the proof of Theorem 1.

## 5. Proof of Theorem 3

We use the preceding theorem of Granet, which solves Jackson's Hamilton decomposition conjecture for sufficiently large regular bipartite tournaments: there exists an absolute threshold $n_0$ such that every regular bipartite tournament on at least $n_0$ vertices has a decomposition into directed Hamilton cycles [3, Theorem 1.4, p. 2]. A regular bipartite tournament is an orientation of a complete balanced bipartite graph with even part size and equal indegree and outdegree at every vertex. No additional expansion or connectivity hypothesis is part of the statement of that theorem.

Let the original sides of $D$ be $A,B$ of cardinality $q$. By the uniform imbalance hypothesis there are exactly $q$ positive vertices and $q$ negative vertices in total. Consequently $A$ has $a$ positives and $q-a$ negatives, while $B$ has $q-a$ positives and $a$ negatives. Since $q$ is odd and $d^+(v)+d^-(v)=q$, the absolute imbalance $h$ is odd, and so is $s=2a-q$.

Add $h$ new vertices on each side, denoted by $A'$ and $B'$. For every original positive vertex, direct all arcs between that vertex and the new vertices of its opposite side into it. For every original negative vertex, direct all those arcs out of it. All original vertices now have imbalance zero and total degree $q+h$.

Each new vertex in $A'$ has $q-a$ outgoing and $a$ incoming arcs to the original side $B$, thus imbalance $-s$ on those arcs. Each new vertex in $B'$ has imbalance $s$ on its arcs to the original $A$. It remains to orient the complete bipartite graph on $A'$ and $B'$. Since $|s|\le h$, the integer

$$
r=(h+s)/2
$$

lies in $[0,h]$. Label the vertices of each new side by the residues modulo $h$; direct an arc from a vertex $i$ of $A'$ to a vertex $j$ of $B'$ precisely when $j-i$ belongs to any fixed set of $r$ residues, and direct it from $B'$ to $A'$ otherwise. Every new vertex of $A'$ then has exactly $r$ outgoing and $h-r$ incoming arcs in the new subgraph, giving imbalance $s$ there. Each new vertex of $B'$ has the opposite imbalance. It follows that the augmented orientation of $K_{q+h,q+h}$ is regular. Its part size is even, including the cases $r=0$ or $r=h$.

For sufficiently large $q+h$, apply Granet's theorem to obtain a Hamilton cycle decomposition of this augmented tournament. From each directed Hamilton cycle delete all new vertices and all arcs incident with them. Read each remaining maximal consecutive segment of original vertices as a path in the original digraph. Each such segment has at least two vertices: a singleton would have a new predecessor and a new successor in the Hamilton cycle, requiring its arcs to new vertices to go in both directions, which contradicts the construction at every original vertex. All these simple paths partition the original arcs.

Each surviving segment begins immediately after exactly one new-to-original arc of its Hamilton cycle. Conversely every new-to-original arc initiates a segment. Thus the total number of nonempty paths after deletion is the number of new-to-original arcs in the augmented digraph. They are precisely the $h$ added incoming arcs at each of the $q$ original positive vertices, giving $qh$ paths in total. Since $\operatorname{ex}(D)=qh$, the decomposition is perfect, proving (2).

This construction uses Granet's theorem for all sufficiently large regular bipartite tournaments and does not assume the result for small ones. It neither requires nor proves a Hamilton decomposition theorem beyond [3].

## 6. Scope and reproducibility

The proof of the degree-independent undirected girth bound and the directed-girth bounds is mathematical and applies uniformly to all finite orders in the stated ranges. In particular, no finite enumeration of odd-regular graphs or random sampling is used for their validity. The balanced bipartite tournament theorem has the sufficiently-large restriction inherited from Granet's result. The original general conjecture for all odd degrees and all underlying girths remains unresolved here, including unrestricted orientations of $K_{q,q}$ and the general degree-five case. No degree-independent directed-girth bound for arbitrary digraphs is claimed.

The older random-graph and girth-dependent results are credited to Patel and Yıldız. The random-transition argument here uses the standard asymmetric local lemma and a new application of the unique short tail for a weighted count in the regular undirected-girth setting. The use of Hamilton decompositions for Theorem 3 is explicitly a consequence of Granet's earlier theorem. The 2001 paper of Petrović [5] constructs balanced bipartite tournaments having prescribed possible values of path number, rather than resolving whether every odd balanced bipartite tournament is consistent.

The accompanying verify.py uses only the Python standard library. It provides finite regression tests of the event characterization, the exact probability in (4), the rooted forward and reverse walk bounds by rational arithmetic, uniqueness of short tails on graphs satisfying an analogous small-girth condition, the explicit numerical estimates in (11) and (14), and the bipartite regular extension and path counting on finite examples where Hamilton decompositions can be constructed. It does not prove the asymptotic Hamilton decomposition theorem, nor does it replace the uniform mathematical arguments above. Run python3 -B verify.py and compare its standard output to verification.txt.

This note was developed through collaborative AI mathematical research and two independent internal mathematical checks of the same final sources. That is not external or journal peer review. We do not assert absolute priority or a resolution beyond the precise statements above.

## References

[1] K. B. Reid and K. Wayland, *Minimum path decompositions of oriented cubic graphs*, Journal of Graph Theory 11 (1987), 113–118. DOI: [10.1002/jgt.3190110115](https://doi.org/10.1002/jgt.3190110115). The publisher's abstract records the conjecture and its cubic-case solution; its references credit N. Pullman, private communication (1980). The full 1987 article was not accessed in this research.

[2] V. Patel and M. A. Yıldız, *Path decompositions of oriented graphs*, European Journal of Combinatorics 134 (2026), 104346. DOI: [10.1016/j.ejc.2026.104346](https://doi.org/10.1016/j.ejc.2026.104346). Publisher-version open-access PDF at [CWI](https://ir.cwi.nl/pub/36262/36262.pdf). Conjecture 1.2 and Theorems 1.3–1.4, p. 2; terminology and excess, pp. 4–6; Theorems 3.1–3.2, p. 6; Proposition 5.1 and open directions, pp. 15–16.

[3] B. Granet, *Hamilton decompositions of regular bipartite tournaments*, [arXiv:2209.02988v1](https://arxiv.org/abs/2209.02988v1) (2022), Theorem 1.4, p. 2.

[4] N. Alon and J. H. Spencer, *The Probabilistic Method*, fourth edition, Wiley, 2016, Chapter 5, The Local Lemma. The asymmetric form used here is also proved in Section 2.1.

[5] V. Petrović, *Path numbers of balanced bipartite tournaments*, Discrete Mathematics 236 (2001), 281–285. DOI: [10.1016/S0012-365X(00)00448-9](https://doi.org/10.1016/S0012-365X(00)00448-9).
