---
title: "The first remaining odd-forbidden case for counting paths"
author: "Independent research note (AI-assisted mathematical work)"
date: "2027-01-02"
---

## Abstract

Győri, Salia, Tompkins and Zamora conjectured in 2019 that an explicit four-part construction generalizes their exact extremal result for counting paths one edge shorter than a forbidden even-length path. We prove the first remaining case, in which the forbidden path has nine vertices and the counted path has eight vertices. With vertex-count path indices, for all sufficiently large $n$ the exact value of $\operatorname{ex}(n,P_8,P_9)$ is the maximum of $6b\,a(a-1)(a-2)$ over positive integers $a,b$ with $a+b=n-4$. In particular the sharp leading coefficient is $81/128$. Our proof separates paths according to large-degree vertices, uses a graph of large common neighborhoods, and shows a strict asymptotic gap unless a suitable four-vertex core is present. That core forces its connected component to be a subgraph of the conjectured construction. We do not obtain a numerical threshold for $n$, nor do we settle the conjecture for longer forbidden paths.

## 1. Statement, construction and context

Throughout this note $P_j$ denotes a path on **$j$ vertices**, and every copy of a path is noninduced and is counted up to reversal of its vertex sequence. All graphs are finite and simple. Put

$$
p(G)=N(P_8,G),\qquad
e_8(n)=\operatorname{ex}(n,P_8,P_9).
$$

In contrast, the original paper [1] uses **edge-count** path indices: our problem is $\operatorname{ex}(n,P_7,P_8)$ in its notation. This is the case $k=8$ of its Conjecture 1 (p. 18), equivalently the case $k=9$ of Conjecture 6.6 in the 2026 survey [2, p. 48], which uses vertex-count indices.

For $a,b\ge1$, define $H(a,b)$ on $a+b+4$ vertices. The core is a clique on four vertices $x,y,z,w$. A set $A$ of $a$ independent vertices is adjacent to each of $x,y,z$ and not to $w$; a set $B$ of $b$ independent vertices is adjacent just to $w$. There are no edges between $A$ and $B$. This is precisely $S^{(4)}_{a,b}$ in [1, p. 18]. For $n\ge8$ define

$$
f(n)=\max_{\substack{a+b=n-4\\a,b\ge1}}6b\,a(a-1)(a-2).
$$

**Theorem.** For all sufficiently large integers $n$, one has

$$
e_8(n)=f(n).
$$

Moreover, every maximizing graph at these orders is connected and is a subgraph of some $H(a,b)$ on the same vertex set. In particular, with

$$
a_n=\left\lfloor\frac{3(n-4)-1}{4}\right\rfloor+1,\qquad
b_n=n-4-a_n,
$$

the value is $6b_n a_n(a_n-1)(a_n-2)$, and

$$
e_8(n)=\frac{81}{128}n^4+O(n^3).
$$

The threshold in this statement is not evaluated. The result resolves the first remaining case in the sufficiently-large-order sense of the 2019 conjecture and the 2026 survey. The literal all-orders assertion cannot be intended: for example, $K_8$ is $P_9$-free with $8!/2$ copies of $P_8$. No finite exception of this kind is used as the advance here.

For convenience, we first verify the lower bound already recorded in [1, Remark 4]. Without using a vertex in $B$, a path lies in the graph obtained by joining the clique $xyz$ to the independent set $A\cup\{w\}$; it has at most seven vertices. If a path uses $B$ and has more than three vertices, it uses exactly one vertex of $B$, at an endpoint, followed by $w$. After this, at most three vertices of the trio and three vertices of $A$ can occur. Thus $H(a,b)$ is $P_9$-free, and every $P_8$ has the form

$$
b_0,w,x',a_1,y',a_2,z',a_3,
$$

where $(x',y',z')$ is a permutation of $(x,y,z)$, $b_0\in B$, and $(a_1,a_2,a_3)$ are distinct vertices of $A$. This gives exactly $6b\,a(a-1)(a-2)$ copies.

Write $N=n-4$. Maximization may be restricted to $3\le a\le N-1$ for $n\ge8$. For $3\le a<N-1$, comparing consecutive values of $(N-a)a(a-1)(a-2)$ gives

$$
(N-a-1)(a+1)\ge (N-a)(a-2)
\quad\Longleftrightarrow\quad 4a\le3N-1.
$$

The displayed $a_n$ is therefore a maximizer (with a tie with $a_n-1$ when $3N-1$ is divisible by four). Consequently

$$
a_n=\tfrac34 n+O(1),\quad b_n=\tfrac14 n+O(1),\quad
f(n)=c n^4+O(n^3),\quad c=\frac{81}{128}.
$$

This construction, the leading lower bound, and the solved cases of forbidden lengths four and six **in edges** belong to [1]. Its Section 2 includes estimates with the forbidden-length parameter tending to infinity after the graph order, which do not determine the fixed-length leading coefficient here. In [1, Theorem 20] the six-edge forbidden case is proved for sufficiently large orders. The adjacent 2026 paper of Han and Chen [4] concerns even **vertex-count** forbidden paths, not $P_9$. Other neighboring results are noted in Section 8 below.

## 2. Separating the leading paths

Fix a real $0<\epsilon<1$. We will prove a bound of the form

$$
p(G)\le c n^4+O(\epsilon n^4)+O_\epsilon(n^3)
\tag{1}
$$

for every $n$-vertex $P_9$-free graph $G$. The first implied constant will be absolute (in particular independent of $\epsilon$); the second is allowed to depend on $\epsilon$. We will also prove the same estimate with a strictly smaller leading constant if a particular large-degree configuration is absent. For these estimates $n$ is taken large enough in terms of $\epsilon$.

By the classical Erdős–Gallai theorem [3], also [1, Theorem 1],

$$
2|E(G)|\le7n.
$$

This holds for every subgraph as well, so $G$ is 7-degenerate. In particular its edges can be oriented with outdegree at most seven, by successively removing a vertex of degree at most seven and orienting its remaining edges outward.

Let $D(v)$ denote the degree in $G$, and define

$$
H=\{v:D(v)\ge\epsilon n\},\qquad L=V(G)\setminus H.
$$

We call vertices in $H$ high and vertices in $L$ low. We have $|H|\le7/\epsilon$, every vertex in $H$ has at least nine neighbors in $L$ when $n$ is sufficiently large in terms of $\epsilon$, and every vertex in $L$ has degree less than $\epsilon n$. Every endpoint of a $P_8$ has degree at most seven, since an additional neighbor outside that path would extend it to $P_9$. Thus both endpoints are low.

For a path with eight vertices in their path order, regard the four edges in positions $(1,2),(3,4),(5,6),(7,8)$ as matching-position edges. The other three edges, in positions $(2,3),(4,5),(6,7)$, are connector-position edges. There are at most $(7n)^4$ ordered choices for the four matched oriented edges. We may ignore all paths with a matched high-high edge at a cost of $O_\epsilon(n^3)$: there are at most $|H|^2$ oriented choices in that slot and $7n$ in each of the other three.

We may also ignore paths with a low-low connector-position edge, at cost $O(\epsilon n^4)$ with an absolute constant. For such an edge with endpoints $u,v\in L$, the adjacent two matching-position edges have at most $D(u)D(v)$ choices. On orienting the edges of $G[L]$ with outdegree at most seven we get

$$
\sum_{uv\in E(G[L])}D(u)D(v)
\le 7\epsilon n\sum_{u\in L}D(u)
\le49\epsilon n^2.
$$

The two possible directions of the connector and the two other matching-position edges cost only a fixed factor times $n^2$. There are three slots in question. All these upper bounds apply to oriented paths and hence also to paths counted up to reversal.

In every remaining path there are four or three high vertices. Indeed, the three connector-position edges occupy disjoint pairs of positions and each contains at least one high vertex; each matching-position edge contains at most one. If there are four high vertices, each matching-position edge is high-low and exactly one connector-position edge is high-high. Since both end vertices are low, there is exactly one high-high edge in the path and the rest alternate high and low. If there are three high vertices, exactly one matching-position edge is low-low and the other three are high-low. The connector-position edges are all high-low. In this second case one low-low edge either occurs in a terminal pair of vertices, or connects two low vertices between consecutive high vertices.

We use the term *singleton low vertex* of such a path to mean a low vertex not belonging to the low-low matching-position edge. A singleton is adjacent to its high matching-position partner.

## 3. The graph of large common neighborhoods

Define an auxiliary graph $F$ with vertex set $H$, putting an edge between two different high vertices if they have at least nine common low neighbors in $G$. This is not the subgraph of $G$ induced by $H$; an edge of $F$ need not be a high-high edge of $G$.

A path with four vertices in $F$ would produce a $P_9$ in $G$: insert three distinct common low neighbors between the four high vertices, and choose one additional distinct low neighbor of each terminal high vertex. All choices can be made distinct since each relevant set has size at least nine. Thus $F$ is $P_4$-free in vertex-count notation. Every component of $F$ is an isolated vertex, a star (including $K_2$), or a triangle. To see this, a component containing a triangle cannot have another vertex without creating a four-vertex path. Otherwise the component has no cycles of length at least three and is a tree of diameter at most two, so is a star.

Call a low vertex *good* if its set of high neighbors is a clique in $F$, including the possibilities of zero or one high neighbor. Since each nonedge of $F$ has fewer than nine common low neighbors, the number of nongood low vertices is at most $8\binom{|H|}{2}=O_\epsilon(1)$. We discard paths with a nongood singleton low vertex. Such a vertex has a high matching-position partner, so one matching-position edge has only $O_\epsilon(1)$ choices, costing $O_\epsilon(n^3)$. We do **not** discard nongood vertices which belong to a low-low matched edge merely because they are nongood; their incident low edges could be numerous.

For $x\in H$ and $xy\in E(F)$ set

$$
d_x=|\{v\in L:v\text{ is good and }v\sim_G x\}|,\qquad
\mu_{xy}=|\{v\in L:v\text{ is good and }v\sim_G x,y\}|.
$$

Every good low has at most three high neighbors because a clique of $F$ has at most three vertices. It follows that

$$
\sum_{x\in H}d_x\le3n,\qquad
\sum_{(x,y):xy\in E(F)}\mu_{xy}\le6n,
\tag{2}
$$

where the latter sum uses ordered pairs. Whenever a singleton low vertex has two high neighbors on the path, those two high vertices must be adjacent in $F$, and the number of choices for the singleton is at most $\mu_{xy}$. For a terminal singleton the bound is $d_x$. We will multiply these bounds independently, ignoring distinctness for upper estimates.

For each component $C$ of $F$, let $M_C$ be the number of **all** low vertices whose high-neighbor set is nonempty and contained in $C$ (not necessarily a clique). These sets of low vertices are pairwise disjoint. Good lows with nonempty high-neighbor sets always belong to one of them. If $C$ is an isolated high vertex $x$, then $M_C=d_x$. For a star component with center $h$ and leaves $i$, the good low-neighbor sets of different leaves are disjoint. Write $a_i=\mu_{hi}$ and retain the notation $d_i$ for the good low-neighbor count at the leaf. Then

$$
0\le a_i\le d_i,\qquad
\sum_{i\ \mathrm{leaf\ of}\ C}d_i\le M_C.
\tag{3}
$$

We can use (3) even though a nongood low vertex of the component may have several leaf neighbors.

### 3.1. Alternating arms and bridges

A rooted alternating arm is built by taking a path in $F$ starting at a specified high vertex, inserting common low neighbors, and appending a low neighbor at its far end. A path on $s$ high vertices in $F$ yields a $2s$-vertex arm including its high root. For the purpose of constructing forbidden paths, the low vertices need not be good. The availability of at least nine choices per relevant pool permits fresh selections, avoiding the other vertices of the desired path.

The largest possible number of high vertices of such an arm is three at any triangle vertex, three at a leaf of a star with at least two leaves, two at its center, two at either vertex of $K_2$, and one at an isolated high vertex. These assertions simply follow from the classification of the components of $F$.

If a high-high edge of $G$ joins two distinct components of $F$, and their arm sizes at its endpoints are $s,t$, then $s+t\le4$. Otherwise connecting large arms at this edge gives a path on at least ten vertices and hence a $P_9$, using fresh low vertices. For this argument one can choose arms of sizes with sum five (each size at most three), with just five low vertices to choose in total.

We also need a separation of the peripheral mass of triangles: an isolated high vertex $w$ of $F$ cannot be adjacent in $G$ to vertices of two distinct nontrivial components of $F$. Indeed, each of the two attachment vertices has an arm of two high vertices. Join these two arms via $w$, obtaining a nine-vertex path (four high vertices from the arms, their four lows and $w$). In particular an isolated high vertex attached by a high-high edge to a triangle component cannot contribute an attachment to another nontrivial component.

Define a **full bridge** to be a triangle component $T=\{x,y,z\}$ of $F$ and an isolated high vertex $w$ of $F$ such that $wx,wy,wz$ are all edges of $G$. The strict-gap part of our proof concerns graphs with no full bridge for the chosen $\epsilon$.

## 4. Three-high paths: the low-low edge

First consider a path in which the low-low edge is between consecutive high vertices rather than at the end. Orient the path so its high vertices are $x,y,z$ in order, with the low-low edge between $x,y$ and the singleton between $y,z$. We then have $yz\in E(F)$. Let $W_{xy}$ be the number of ordered low edges $(u,v)$ such that $xu,uv,vy$ are edges of $G$.

If the family of such low edges contains two vertex-disjoint edges, say $(u,v)$ and $(u',v')$, then

$$
v',u',x,u,v,y,q,z,r
$$

is a $P_9$, choosing $q$ a fresh common low neighbor of $y,z$ and $r$ a fresh low neighbor of $z$. Thus, for any pair $x,y$ participating in such a triple, all the undirected edges of this family meet any one chosen edge of the family. The maximum degree in $G[L]$ is less than $\epsilon n$. Including orientations, $W_{xy}\le4\epsilon n$. By (2), the total internal low-low contribution is at most

$$
4\epsilon n\sum_{x,y,z:\,yz\in E(F)}
d_x\mu_{yz}d_z
\le4\epsilon n\,(3n)(6n)n=O(\epsilon n^4).
\tag{4}
$$

The summation here and below can include more tuples than actually form paths, as it is an upper bound; the forbidden-path argument applies to distinct $x,y,z$ in each contributing tuple. Crucially (4) is uniform, not a separate $O(\epsilon n^4)$ term per high triple.

Now consider a terminal low-low edge. Orient the path from this edge, so the high order is $x,y,z$ with $xy,yz\in E(F)$. Call an ordered low edge $(u,v)$ a *tail at $x$* if $xu,uv$ are edges of $G$. Its path order is $v,u,x$. We only need tails at roots $x$ of three-high arms, namely triangle vertices and leaves of stars with at least two leaves. Let $t_x$ denote the number of such ordered tails, including those whose vertices are not good.

We next establish four properties of these tails.

1. For a rooted triple $x,y,z$ in $F$, every tail $(u,v)$ at $x$ has $D_{G[L]}(v)=1$. If $v$ had another low neighbor $v'$, the three-edge path $v',v,u,x$ could be followed by the five-edge alternating arm from $x$ through $y,z$ to a fresh endpoint, producing $P_9$. Thus the far vertex $v$ determines the entire ordered low edge, since its unique low neighbor is $u$.

2. Every high neighbor of either $u$ or $v$ is in $\{x,y,z\}$. In fact, if a high vertex $w'$ outside this triple is adjacent to $u$, a nine-vertex path starts at a fresh low neighbor of $w'$, continues $w',u,x$, and then follows the five-edge arm through $y,z$. If $w'$ is adjacent to $v$, start instead at $w',v,u,x$ and follow that same arm. In both cases enough fresh low vertices are available. In particular the high-neighbor sets of the two tail vertices are each contained in the same component of $F$, if nonempty.

3. Two distinct roots $x,z$ of three-high arms in the same component of $F$ cannot have vertex-disjoint tails. Such roots are joined by a two-edge path $x,y,z$ in $F$. Two tails at opposite ends, with two fresh common low neighbors along this $F$ path, would give a path on nine vertices. Thus if any such root of a component has a tail, choose one root $x$ and one fixed tail at $x$. At every other such root $z$, every tail edge meets the fixed edge. Including orientations, $t_z\le4\epsilon n$.

4. For the chosen roots from different components, the sets of far vertices charged by their tails are disjoint. By property 1 a far vertex has just one low neighbor. If it were charged by roots in two different components then that same low neighbor would have high neighbors in both, contradicting property 2. In addition, each far vertex either belongs to $M_C$ of its own root's component or has no high neighbors at all.

We henceforth retain only the tails at the chosen root, at most one per component (if there is no tail then none is chosen). The ignored tails contribute uniformly $O(\epsilon n^4)$, since their coefficients are bounded by $4\epsilon n$ times

$$
\sum_{(x,y,z):xy,yz\in E(F)}\mu_{xy}\mu_{yz}d_z
\le(6n)^2 n.
\tag{5}
$$

This argument deals also with a nongood near-tail vertex $u$ that might be adjacent to several leaves of a star: we never assume that tails at different roots have different far vertices within that star.

## 5. Components of the common-neighbor graph: counting all remaining paths

All remaining paths are either four-high paths or the terminal-tail three-high paths retained in Section 4. We partition the low-vertex resources and bound their contributions. Any high order together with chosen low vertices specifies at most one path in the indicated orientation.

### 5.1. Triangle components

Let $T=\{x,y,z\}$ be a triangle component of $F$. For four-high paths, split along the unique high-high edge of $G$ on the path. The two alternating arms have respectively three and one high vertices, or two and two. The high-high edge cannot itself be an edge of $F$, since inserting a fresh common low neighbor would give a $P_9$. In particular it cannot join two vertices of $T$.

By Section 3.1, the only possible four-high contribution involving $T$ is a three-high arm in $T$ joined to an isolated high vertex $w$ of $F$. (A bridge to another nontrivial component would have rooted arm sizes at least three and two.) Collect all isolated high vertices adjacent in $G$ to some vertex of $T$, and write $B_T$ for the sum of their masses $M_{\{w\}}$. These isolate-mass sets are disjoint for different triangles, and cannot also participate in a bridge to a nontriangle nontrivial component.

If no root in $T$ has a tail, the three-high arm in $T$ has at most six possible high orders for each $w$. Using the terminal low-choice bound $d_w$ at the isolate and at most $M_T$ choices for each of the other three low singleton positions gives

$$
6M_T^3 B_T.
\tag{6}
$$

If there is no full bridge, every isolate is adjacent in $G$ to at most two vertices of $T$. Each possible bridge root has two possible orders of the two other triangle vertices. Thus under this additional hypothesis (6) improves to $4M_T^3 B_T$.

If $T$ has a chosen tail root, call it $x$ and the other two vertices $y,z$. By the preceding section $t_y,t_z\le4\epsilon n$. Discard any tail at $x$ for which either low vertex is adjacent to $y$ or $z$. Such an ordered tail is either a tail in the same orientation at that other root, or its reversal is a tail there. For each other root at most $2t_y$ or $2t_z$ orientations are discarded. Thus at most $16\epsilon n$ tails at $x$ are discarded, and the weighted error is $O(\epsilon n^4)$ in total by (5). A retained (clean) tail has both low vertices with high-neighbor sets contained in $\{x\}$. Its far vertex is either a low vertex with high-neighbor set $\{x\}$ or a low vertex with no high neighbors.

Let $P_T$ be the number of clean tails at $x$, equivalently the number of their distinct far vertices. Let $A_T$ be the number of good low vertices adjacent to $y$ or $z$. This contains every usable common low neighbor of pairs in $T$, and every usable terminal neighbor of either $y$ or $z$. It is disjoint from the far vertices of the clean tails.

Every bridge from $T$ to an isolate in $G$ must now be incident to $x$ within $T$. Indeed, given a tail at $x$, a bridge $yw$ (for instance) would yield the nine-vertex path

$$
v,u,x,q,z,r,y,w,b,
$$

where $v,u$ is that tail, $q,r$ are fresh common low neighbors on the respective $F$ edges, and $b$ is a fresh low neighbor of $w$. The other vertex $z$ is treated identically. A four-high path using a bridge to an isolate must therefore have its three-high arm ending at $x$, and a retained terminal-tail path begins its high order at $x$. There are two orders of $y,z$ in either case, and three remaining low singleton choices, all from $A_T$. The joint contribution is at most

$$
2 A_T^3(B_T+P_T).
\tag{7}
$$

For each triangle define its resource group to consist of the $M_T$ low vertices of $T$, the $B_T$ low vertices of its attached isolates, and, in the tail case, the additional far vertices of its clean tails that have no high neighbors. Let its total size be $g_T$. These groups are disjoint: the $M_C$ sets for components are disjoint, isolate attachments are unique to one nontrivial component, and the additional no-high-neighbor far vertices belong to just one component by property 4 of tails. In the tail case disjointness of the useful mass, the far vertices and the isolate mass gives

$$
A_T+B_T+P_T\le g_T.
$$

In the no-tail case $M_T+B_T=g_T$.

For nonnegative $a,b$ with $a+b\le g$, the product $a^3 b$ is at most $27g^4/256$ (maximize at $a=3g/4,b=g/4$). Therefore every triangle group contributes at most $cg_T^4$, where $c=81/128$. In the tail case (7) is bounded in fact by $(c/3)g_T^4$. In the no-tail case with no full bridge, the improved (6) is bounded by $(2c/3)g_T^4$.

### 5.2. Remaining nontriangle components

Write

$$
R=n-\sum_T g_T.
$$

This is a nonnegative integer; it may include high vertices and other unused vertices, which only makes our bounds weaker. The masses of all star components (including $K_2$) and the remaining unattached-to-triangle isolates have total at most $R$. Let $B$ be the sum of the masses of these remaining isolates. For a star component $C$ write $M=M_C$ and use $d_i,a_i$ for its leaves as in (3). Let $S$ be the sum of the star masses, so $B+S\le R$.

First consider four-high paths. If both alternating arms have two high vertices, their $F$ edges must be vertex-disjoint. They cannot be in the same star component. For two distinct star components $C,C'$ the only possible bridge endpoints have maximum rooted arm size two, since the opposite component has an arm of at least two high vertices. The endpoints of $K_2$ are both eligible, and for a star with more than two vertices only its center is eligible. Thus there are at most four possible bridge edges for the two components. At the root $h$ of a larger star the total two-high arm weight is

$$
\sum_i a_i d_i\le M_C^2.
$$

The same bound holds at either root of a $K_2$. Counting each unordered component pair just once, the contribution is at most

$$
4\sum_{C<C'} M_C^2 M_{C'}^2\le\frac14 R^4.
\tag{8}
$$

Here and below $C<C'$ is any fixed total ordering of the star components. For the last inequality, if three or more positive masses remain, merge the two smallest $a\le b$. In the sum of pairwise products of their squares, the change is

$$
2ab\sum_{\mathrm{others}}M_D^2-a^2b^2\ge0
$$

because some other mass is at least $b$. Repeat until at most two masses remain; their pairwise squared product is at most $(R/2)^4$.

A three-high alternating arm in a nontriangle component has the high order $i,h,j$ for distinct leaves $i,j$ of a star with center $h$. If the high-high bridge from $j$ leads to a different component, that component is an isolate by the rooted arm restriction. Summing over all possible isolate attachments and over the high order from the three-high side to the isolate, the count for star $C$ is at most

$$
B\sum_{i\ne j}d_i a_i a_j
\le B\sum_i d_i^2(M-d_i)
\le\frac14 B M^3.
$$

The last step follows by $t(1-t)\le1/4$ for $0\le t\le1$, applied with $t=d_i/M$, and $\sum_i d_i\le M$; if $M=0$ the bound is trivial. Summing over the star components and using $B+S\le R$ gives at most

$$
\frac14 B S^3\le\frac{27}{1024} R^4.
\tag{9}
$$

If the bridge stays inside the same star component, the other high vertex is a third, distinct leaf $k$; the center and the first two leaves are already used. Bounding the choices with high order $i,h,j,k$, the count for $C$ is at most

$$
\sum_{i,j,k\ \mathrm{distinct}} d_i a_i a_j d_k
\le\sum_i d_i^2(M-d_i)^2
\le\frac4{27}M^4.
$$

For the last inequality write $t=d_i/M$ and use $t(1-t)^2\le4/27$ multiplied by $t$, then sum $t\le1$. Thus the internal-bridge contribution of all stars is at most $(4/27)R^4$.

Next consider terminal-tail three-high paths at a chosen root of a nontriangle component. The root is a leaf, say $x$, of a star with at least two leaves. Retain all tails at this chosen root. By the tail properties of Section 4, their far vertices are either in the $M_C$ set of their own star component or have no high neighbors. The latter cannot be any of the no-high-neighbor far vertices charged to a triangle group, again by uniqueness of the low neighbor and property 2. The far vertices of selected roots in different stars are disjoint. Consequently, if $t_C$ is the number of retained tails at the chosen root of $C$ (zero if no chosen root), then

$$
\sum_C t_C\le R.
\tag{10}
$$

This remains valid if near-tail vertices are nongood. Indeed each near vertex has high neighbors only within its own rooted triple by property 2, and disjointness between components uses the unique low neighbor of a far vertex, not the goodness of the near vertex.

The high order of a tail path is $x,h,i$ with $i\ne x$ a leaf. The low singleton choices, apart from the tail itself, are bounded by $a_x a_i d_i$. The contribution in $C$ is at most

$$
t_C a_x\sum_{i\ne x}a_i d_i
\le t_C d_x(M_C-d_x)^2
\le\frac4{27}t_C M_C^3.
$$

By (10) and $M_C\le R$, the total tail contribution is at most $(4/27)R^4$.

The lists above exhaust all four-high paths (the arm sizes sum to four) and all retained three-high paths in nontriangle components. We have not assumed that the different contributions attain their individual maxima together. Adding the separate upper bounds gives

$$
\rho R^4,\qquad
\rho=\frac8{27}+\frac14+\frac{27}{1024}<\frac{81}{128}=c.
\tag{11}
$$

For clarity, the orientations used in these counts do not omit an unoriented path: for arm sizes three and one the three-high side specifies the start; for arm sizes two and two a fixed component order specifies the direction; for a tail or an internal low-low edge its location specifies the direction used in Section 4. Within a type the ordered high sequence and the choices for the relevant low positions determine the ordered path uniquely. Overcounting from repeated lows or unused potential bridges only increases our upper estimates.

### 5.3. Uniform asymptotics and a strict gap

By disjointness of the triangle resource groups, $\sum_T g_T+R=n$. Combining (6), (7), (11) and the discarded contributions in Sections 2--4 proves (1); explicitly the leading contribution is at most

$$
c\sum_T g_T^4+\rho R^4\le c n^4.
$$

If there is no full bridge, replace $c$ for the triangle groups by at most $2c/3$. Since $2c/3<\rho<c$, the same proof gives

$$
p(G)\le\rho n^4+O(\epsilon n^4)+O_\epsilon(n^3)
\qquad(\text{no full bridge}).
\tag{12}
$$

We emphasize uniformity: the $O_\epsilon(n^3)$ terms arose only by fixing a high-high matched edge or a nongood singleton and its high matched partner, whose numbers depend only on $\epsilon$. The $O(\epsilon n^4)$ terms came from the degeneracy bound, (4), (5), and the triangle-tail deletions bounded by (5). Their constants are absolute, even if the number of high vertices grows as $\epsilon$ decreases. The leading resource inequalities are exact. No exceptional low vertex used in a low-low matching-position edge was silently removed in the leading estimates.

For every fixed $\epsilon>0$ these bounds apply to all $P_9$-free graphs of sufficiently large order, and we may then let $\epsilon$ tend to zero. By the construction of Section 1,

$$
\lim_{n\to\infty}\frac{e_8(n)}{n^4}=c.
\tag{13}
$$

The strict gap in (12) has the following consequence. Choose $\epsilon$ fixed and sufficiently small that the absolute $O(\epsilon)$ contribution in the normalized bound is less than $(c-\rho)/4$. Any sequence of $P_9$-free graphs with orders tending to infinity and normalized path counts tending to $c$ must contain a full bridge for this choice of $\epsilon$, for all sufficiently large orders.

## 6. A full bridge forces the conjectured component

Suppose that $G$ contains a full bridge: a triangle $xyz$ of $F$ and an isolated high vertex $w$ of $F$ joined in $G$ to all three triangle vertices. Put $K=\{x,y,z,w\}$. We show that the connected component of $G$ containing $K$ is a subgraph of $H(a,b)$ on its own vertex set.

The following forbidden paths suffice. In the displays $q,t$ can be chosen from the common-low sets for $xy,yz$, respectively, $b$ from the low neighbors of $w$, and $r$ from the low neighbors of $z$. These pools contain at least nine vertices. Choose all these additional vertices distinct from each other and from all already fixed vertices. The outside vertices $u,v$ need not be low.

* If $u\notin K$ is adjacent to both $w$ and $x$, then
  $b,w,u,x,q,y,t,z,r$ is a nine-vertex path.
  Relabeling the trio gives the same statement for adjacency to any of the three.
* If $u\notin K$ is adjacent to $x$ and to some $v\notin K$, then
  $v,u,x,q,y,t,z,w,b$ is a nine-vertex path.
  Again the same holds for any trio vertex.
* If $u\notin K$ is adjacent to $w$ and to some $v\notin K$, then
  $v,u,w,x,q,y,t,z,r$ is a nine-vertex path.

All fixed vertices in each forbidden path are distinct and all edges required by the displays are in $G$. There are at most four fresh choices in any display, and at most two fixed outside vertices that could forbid a low choice; pools of size nine suffice. This argument requires only the pairwise common-neighbor condition on the trio, not a condition on a triple intersection.

It follows that every outside vertex adjacent to the core is attached to a subset of the trio or to $w$, but not to both; it has no neighbor outside the core. Thus the connected component has no further vertices: any shortest path from the core to a further vertex would give an outside neighbor with another outside neighbor. Its edges are contained in those of $H(a,b)$, where $A$ consists of outside vertices attached to the trio and $B$ of outside vertices attached to $w$. We may complete the edges within the core, and complete the allowed attachments, without exceeding the edges of that construction.

The full-bridge condition gives $a\ge1,b\ge1$ (indeed the respective pools are large), so if this component has order $m$ then its path count is at most $f(m)$ by Section 1.

## 7. From the asymptotic bound to eventual exactness

We finish by a concentration and comparison argument. For every $n$ choose an extremal $P_9$-free graph $G_n$ on $n$ vertices. Let its component orders be $m_1,m_2,\ldots$ and let $m=\max_i m_i$, $s=n-m$.

We claim that $m/n\to1$. Indeed, given $\eta>0$, (13) guarantees $e_8(j)\le(c+\eta)j^4$ for every sufficiently large $j$. Components of order less than this fixed threshold have altogether $O_\eta(n)$ copies of $P_8$, since the crude bound $(7j)^4$ from matching-position edges applies to every order $j$. For the larger components we have

$$
\sum_i e_8(m_i)\le(c+\eta)\sum_i m_i^4+O_\eta(n)
\le(c+\eta)m^3 n+O_\eta(n).
$$

On any subsequence where $m\le(1-\delta)n$ for a fixed $\delta>0$, choose $\eta>0$ small enough that $(c+\eta)(1-\delta)^3<c$. This contradicts the lower bound $e_8(n)\ge f(n)=c n^4+O(n^3)$. Hence $s=o(n)$.

Let $G_0$ be a largest component. The other components together contain at most $7^4s^4$ copies of $P_8$ (zero when $s=0$), again by the matching-position bound and $\sum_{i\ne0}m_i^4\le s^4$. By (13) the normalized count $p(G_0)/m^4$ tends to $c$. Choose the fixed $\epsilon$ specified after (13); then (12) forces a full bridge inside $G_0$ for every sufficiently large $n$. We apply Section 6 to $G_0$ itself (with high and low vertices defined relative to its own order $m$). Thus

$$
p(G_n)\le f(m)+7^4s^4.
\tag{14}
$$

If $a$ is the maximizing integer for $f(m)$ given in Section 1, we can add $s$ new vertices to its special leaf set $B$. Therefore

$$
f(n)-f(m)\ge6s\,a(a-1)(a-2).
$$

Here $a\sim3m/4$, so the right side is at least a positive absolute constant times $sm^3$ when $m$ is large. If $s\ge1$ along an infinite sequence, then $s=o(m)$ implies $7^4s^4=o(sm^3)$. The right side of (14) is then strictly smaller than $f(n)$ for all sufficiently large orders on that sequence, contradicting extremality. Thus $s=0$ for every sufficiently large $n$.

Such an extremal graph is connected and has a full bridge; hence it is a subgraph of $H(a,b)$ on all its vertices. Its path count is at most $f(n)$, exactly the lower bound. This proves the theorem and the sharp error order claimed there. No numerical cutoff for the sufficiently-large-order result is calculated.

## 8. Scope, priority and verification

The exact conjecture and construction are due to Győri, Salia, Tompkins and Zamora [1]. The prior result for the six-edge forbidden path and the smaller four-edge case are not new here. The later survey [2] explicitly lists the remaining odd **vertex-count** forbidden cases starting with nine vertices. This note treats that first case only; it does not claim all even-edge forbidden lengths or all odd forbidden vertex counts. The Erdős–Gallai bound is a classical input, and the proof does not claim novelty for that bound or for the proposed extremal construction.

The neighboring result of Han and Chen [4] treats $P_{2r}$ in $P_{2\ell}$-free graphs, with vertex-count indices and both indices even. Its forbidden index is different. Zhao and Wang's withdrawn preprint [5] announced results for even-edge counted paths; the replacement [6] gives cycle-counting results, including with a long path forbidden. Neither statement is the odd-edge counted, even-edge forbidden pair considered here. A publicly posted adjacent result [7] uses vertex-count indices $P_6,P_8$; its stated problem is also different. We have inspected that statement for scope, not used its proof. A bounded direct search of current public claims and repository metadata did not identify an earlier assertion of the same eventual result. This is not a claim of absolute priority or of external peer review.

The mathematical proof above is independent of finite testing. The companion standard-library Python program checks sample candidate graphs by exact path enumeration, the integer optimizer over a finite range, examples of forbidden attachments, and the rational gap constant. These checks illustrate the argument, rather than certify the unbounded upper estimate by enumeration. Its recorded output is in `verification.txt` and the editable source in `verify.py`. The complete source follows for reproducibility.

~~~python
from fractions import Fraction as Q
from itertools import combinations

# Exact finite illustrations, not the proof of the eventual assertion.
def graph(a, b):
    n = a+b+4
    adj = [set() for _ in range(n)]
    def edge(u, v):
        adj[u].add(v)
        adj[v].add(u)
    for u, v in combinations(range(4), 2):
        edge(u, v)
    for u in range(4, 4+a):
        for v in range(3):
            edge(u, v)
    for u in range(4+a, n):
        edge(u, 3)
    return adj

def count_paths(adj, k):
    def visit(u, used, r):
        if r == 1:
            return 1
        return sum(visit(v, used | (1 << v), r-1)
                   for v in adj[u] if not used & (1 << v))
    ans = sum(visit(u, 1 << u, k) for u in range(len(adj)))
    assert ans % 2 == 0
    return ans//2

def has_path(adj, k):
    def visit(u, seen, r):
        if r == 1:
            return True
        return any(visit(v, seen | (1 << v), r-1)
                   for v in adj[u] if not seen & (1 << v))
    return any(visit(u, 1 << u, k) for u in range(len(adj)))

def falling(a):
    return a*(a-1)*(a-2)

def f(n, a):
    return 6*(n-4-a)*falling(a)

def opt(n):
    return (3*(n-4)-1)//4+1

cnt = 0
for a in range(3, 10):
    for b in range(1, 5):
        adj = graph(a, b)
        assert count_paths(adj, 8) == 6*b*falling(a)
        assert not has_path(adj, 9)
        cnt += 1
print("Complete candidate examples:", cnt)

# The maximizer follows from the algebraic ratio, not finite search.
for n in range(8, 1001):
    a = opt(n)
    values = [(f(n, j), j) for j in range(3, n-4)]
    vmax = max(v for v, j in values)
    assert f(n, a) == vmax
    ties = [j for v, j in values if v == vmax]
    assert ties == ([a-1, a] if (3*(n-4)-1) % 4 == 0 else [a])
print("Discrete optimizer checks, n=8..1000:", 993)

# Illustrate that forbidden additions outside the four-vertex core
# make a nine-vertex path when the available common pools are large.
a, b = 10, 10
base = graph(a, b)
assert not has_path(base, 9)
# AA, BB, AB, special center to A, ordinary core to B
for u, v in [(4, 5), (14, 15), (4, 14), (3, 4), (0, 14)]:
    adj = [set(s) for s in base]
    assert v not in adj[u]
    adj[u].add(v)
    adj[v].add(u)
    assert has_path(adj, 9)
print("Forbidden attachment examples:", 5)

c = Q(81, 128)
rho = Q(8, 27)+Q(1, 4)+Q(27, 1024)
assert 6*Q(3, 4)**3*Q(1, 4) == c
assert Q(4, 27)+Q(1, 4)+Q(27, 1024)+Q(4, 27) == rho
assert max(Q(2, 3)*c, Q(1, 3)*c, rho) == rho < c
print("Sharp coefficient:", c)
print("Strict-gap coefficient:", rho)
print("Coefficient gap:", c-rho)

# Check the merging inequality for the two smallest weights in
# small integer partitions; the proof is the direct identity.
def pairsquare(xs):
    return sum(x*x*y*y for x, y in combinations(xs, 2))
checked = 0
for a in range(1, 10):
    for b in range(a, 10):
        for c0 in range(b, 10):
            for d in range(c0, 10):
                xs = [a,b,c0,d]
                assert pairsquare([a+b,c0,d]) >= pairsquare(xs)
                assert 16*pairsquare(xs) <= sum(xs)**4
                checked += 1
print("Pair-mass merge examples:", checked)
print("All exact illustrative checks passed.")
~~~

## References

[1] E. Győri, N. Salia, C. Tompkins and O. Zamora, "The maximum number of $P_\ell$ copies in $P_k$-free graphs," *Discrete Mathematics & Theoretical Computer Science* 21(1) (2019), #14. [Journal page and DOI 10.23638/DMTCS-21-1-14](https://dmtcs.episciences.org/articles/5622). [Final PDF](https://arxiv.org/pdf/1803.03240v5), p. 1 (edge-count convention), Theorem 1 (p. 2), Section 2 (order of asymptotic limits), Conjecture 1 and Remarks 4--5 (p. 18), Theorem 20 (p. 19).

[2] D. Gerbner and C. Palmer, "Survey of Generalized Turán Problems -- Counting Subgraphs," *Electronic Journal of Combinatorics*, Dynamic Survey #DS27, 13 February 2026. [DOI 10.37236/14563](https://doi.org/10.37236/14563). [PDF, p. 48](https://www.combinatorics.org/ojs/index.php/eljc/article/download/ds27/pdf#page=48), Conjecture 6.6 (vertex-count convention).

[3] P. Erdős and T. Gallai, "On maximal paths and circuits of graphs," *Acta Mathematica Academiae Scientiarum Hungaricae* 10 (1959), 337--356. [DOI 10.1007/BF02024498](https://doi.org/10.1007/BF02024498). [Original paper](https://users.renyi.hu/~p_erdos/1959-10.pdf).

[4] Z. Han and Y. Chen, "The maximum number of $P_{2r}$ copies in $P_{2\ell}$-free graphs," [arXiv:2612.24292v1](https://arxiv.org/abs/2612.24292v1), 15 December 2026. Preprint, abstract scope.

[5] X. Zhao and Y. Wang, "Counting even cycles and even paths with bounded circumference," [arXiv:2607.04357v2](https://arxiv.org/abs/2607.04357v2), 4 August 2026, withdrawn. Abstract scope only.

[6] X. Zhao and Y. Wang, "Counting Cycles in Graphs with Bounded Circumference," [arXiv:2607.10779v2](https://arxiv.org/abs/2607.10779v2), 1 August 2026. Preprint, abstract scope.

[7] Mira Cult, "The exact number of six-vertex paths in $P_8$-free graphs," [public repository statement at fixed revision 585965d](https://github.com/Mira-Cult/math/blob/585965d071748bb2b472401203e72bc8a054d199/notes/combinatorics/six-vertex-paths-in-p8-free-graphs/README.md), lines 1--20 inspected for the neighboring vertex-count scope; neither its proof nor its claimed result is used.
