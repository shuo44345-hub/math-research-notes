# The EPPA number of a long cycle is \(\binom n2\)

**Theorem.** For every integer $n\geq 46$, the EPPA number of the cycle $C_n$ is

\[
\boxed{\operatorname{eppa}(C_n)=\binom n2.}
\]

In particular,

\[
\lim_{n\longrightarrow\infty}\frac{\operatorname{eppa}(C_n)}{n^2}=\frac12.
\]

This answers Problem 4.8 of Bradley-Williams, Cameron, Hubička and Konečný [1] and proves their Conjecture 4.9 for all sufficiently long cycles, with the explicit threshold $46$. The proof gives a uniform lower bound on the number of vertices of an arbitrary finite EPPA witness. It does not enumerate candidate witness graphs. We make no new assertion for the remaining finite orders $8\leq n\leq45$.

## 1. Background and the known upper bound

All graphs here are finite, simple and undirected. For a graph $G$, an EPPA witness is a graph $H$ containing $G$ as an induced subgraph, such that every isomorphism between induced subgraphs of $G$ is the restriction of some automorphism of $H$. The least possible $|V(H)|$ is the EPPA number $\operatorname{eppa}(G)$.

Bradley-Williams, Cameron, Hubička and Konečný [1, Corollary 3.7] proved the bounds

\[
\begin{aligned}
\frac{n(n+2)}8&\leq\operatorname{eppa}(C_n)\leq\binom n2
&&\text{if \(n\) is even},\\
\frac{(n-1)(n+5)}8&\leq\operatorname{eppa}(C_n)\leq\binom n2
&&\text{if \(n\) is odd},
\end{aligned}
\]

in the cycle range relevant here. They stated the problem of determining the leading quadratic coefficient (Problem 4.8), and conjectured equality with the upper bound for $n\geq7$ (Conjecture 4.9). The homogeneous cycles of orders three through five, and the orders six and seven, are already discussed in [1, Corollary 3.7]: the numbers at orders six and seven are $9$ and $21$, respectively.

The upper bound $\binom n2$ is an instance of the older Herwig–Lascar construction, as stated in [1, Theorem 2.3], which gives a witness on at most $\binom{dn-e}{d}$ vertices for a graph with $n$ vertices, $e$ edges and maximum degree $d\geq2$. For a cycle, $e=n$ and $d=2$. Equivalently, in the cycle case the witness is the intersection graph of all two-element subsets of the set of edges of the cycle, and the copy of the cycle uses its incident-edge pairs. We use only this known upper bound, not a new construction of witnesses.

A more recent preprint [2, Theorem 1.3] classifies vertex-transitive EPPA witnesses of order at most twice that of their distinguished induced subgraph. Its counterexamples from rook graphs [2, Corollary 4.5] concern the different, general Conjecture 4.15 in [1]. That paper also distributes a finite computational catalogue, including an accompanying file named `eppa-catalogue-31.zip`. Our objective is the uniform cycle result and not a finite-order catalogue calculation. We did not recompute that catalogue.

## 2. Restriction on neighbourhoods in a small witness

Fix $n\geq46$ and suppose for a contradiction that the minimum size of an EPPA witness of $C=C_n$ is strictly smaller than $\binom n2$. Choose such a minimum witness $H$ and identify $C$ with its induced copy in $H$. Write the vertices of $C$ as the residues modulo $n$, adjacent when they differ by $\pm1$. For every vertex $v$ of $H$, set

\[
N_C(v)=N_H(v)\cap V(C),\qquad
\overline N_C(v)=V(C)\setminus N_C(v).
\]

Here $N_H(v)$ is the open neighbourhood; in particular if $v\in V(C)$ then $v\notin N_C(v)$ and $v\in\overline N_C(v)$. The notation $\alpha(X)$ below means the independence number of the graph induced by $C$ on $X\subseteq V(C)$.

We have

\[
|V(H)|<\binom n2.\tag{1}
\]

Choose a maximum independent set $A$ in $C$, of cardinality $m=\lfloor n/2\rfloor$. For every independent set $I$ in $C$, all permutations of $I$ are partial automorphisms and extend to automorphisms of $H$. Consequently, if a vertex $v$ has exactly $k$ neighbours in $I$, the images of $v$ under these extensions realize every $k$-subset of $I$ as their exact neighbourhood in $I$. Distinct such subsets require distinct images. Thus

\[
|V(H)|\geq\binom{|I|}{k}.\tag{2}
\]

The same bound applies when $k$ counts nonneighbours in $I$, as these are the complements of the neighbourhoods. This observation does not require $v$ to lie outside $I$, nor does it require any coherent choice of extensions.

We will use the numerical inequality

\[
\binom{m-3}{3}>\binom{2m+1}{2}\geq\binom n2
\qquad(m\geq23).\tag{3}
\]

For the first inequality, at $m=23$ the two sides are $1140$ and $1081$. On increasing $m$ by one, their difference increases by $\binom{m-3}{2}-(4m+3)>0$ for $m\geq23$. This last expression is positive at $23$ and strictly increasing thereafter. The second inequality follows from $n\leq2m+1$.

Taking $I=A$ in (2), if $3\leq |N_C(v)\cap A|\leq m-3$ then the binomial coefficient in (2) is at least $\binom m3$, in contradiction with (1) and (3). Hence every vertex $v$ belongs to precisely one of the following two classes:

- **Sparse:** $|N_C(v)\cap A|\leq2$.
- **Dense:** $|\overline N_C(v)\cap A|\leq2$.

The classes are disjoint because $m\geq23$.

**Lemma 1 (small neighbourhoods or small nonneighbourhoods).** If $v$ is sparse, then $\alpha(N_C(v))\leq2$ and $|N_C(v)|\leq4$. If $v$ is dense, then $\alpha(\overline N_C(v))\leq2$ and $|\overline N_C(v)|\leq4$.

**Proof.** Consider a sparse vertex $v$. Suppose $X\subseteq N_C(v)$ is an independent set of size three. Make an independent set $I$ in $C$ by deleting from $A$ all cycle neighbours of the vertices of $X\setminus A$, and inserting the vertices of $X\setminus A$. Since a cycle vertex has two neighbours in the cycle, this gives an independent set containing $X$ of size at least $m-|X\setminus A|\geq m-3$. The number of neighbours of $v$ in $I$ is between three and five: all three vertices of $X$ are neighbours, and the only other possible neighbours belong to the original $A$, where there are at most two. Since $|I|\geq m-3\geq20$, the number $k=|N_C(v)\cap I|$ satisfies $3\leq k\leq |I|-3$. It follows from (2) and (3) that

\[
|V(H)|\geq\binom{|I|}{k}\geq\binom{m-3}3>\binom n2,
\]

a contradiction. The dense assertion for independence number follows verbatim by counting nonneighbours in place of neighbours.

An induced subgraph on a proper subset of cycle vertices is a disjoint union of paths, including isolated vertices, and has independence number at least half its number of vertices, rounded up. The full cycle has independence number $m\geq23$. Thus any subset of at least five cycle vertices contains an independent triple. Both size bounds follow. \(\square\)

Every original cycle vertex is sparse. In general, each sparse cycle-neighbourhood has size at most four. The two possible induced graphs of order four with independence number at most two in a proper subset of a cycle are the path $P_4$ and the union $2K_2$ of two disjoint edges. This follows by listing the partitions of four into path-component orders: $4$ and $2+2$ have independence number two, while $3+1$, $2+1+1$ and $1+1+1+1$ have independence number at least three.

## 3. Transport of patterns inside the cycle

The next argument strengthens the use of permutations of an independent set. It permits a small adjacency or nonadjacency pattern of a vertex of $H$ to be transported along an arbitrary isomorphism between copies of that pattern in the cycle, while remaining sparse or dense.

For a subset $S\subseteq V(C)$, let $N_C^{\rm cl}(S)$ denote the union of $S$ with its neighbours in the cycle. It has size at most $3|S|$. Every subset $U$ of cycle vertices has an independent subset of size at least $|U|/3$, rounded up, by the greedy procedure of selecting a vertex and deleting it and its at most two remaining neighbours.

**Lemma 2 (transport).** Suppose $v$ is sparse and $S\subseteq N_C(v)$, with $|S|\leq4$. If $S'\subseteq V(C)$ induces a graph isomorphic to $C[S]$, then there is a sparse vertex $v'$ with $S'\subseteq N_C(v')$. Dually, suppose $v$ is dense and $S\subseteq\overline N_C(v)$ with $|S|\leq4$. Then for every such $S'$ there is a dense vertex $v'$ with $S'\subseteq\overline N_C(v')$.

**Proof.** Fix an isomorphism from $S$ to $S'$. In the sparse case select three independent vertices $J$ outside $N_C^{\rm cl}(S)\cup N_C(v)$. At most $12+4=16$ vertices have been excluded, by Lemma 1, so at least $30$ vertices remain. They include three independent vertices by the greedy observation. Similarly select three independent vertices $J'$ outside $N_C^{\rm cl}(S')$, so the chosen isomorphism extends to an isomorphism $C[S\cup J]\cong C[S'\cup J']$ by mapping the isolated vertices of $J$ to those of $J'$.

By EPPA extend this partial isomorphism to an automorphism $g$ of $H$. Its image $v'=g(v)$ is adjacent to all of $S'$ and is nonadjacent to the independent triple $J'$. The latter excludes the dense case of Lemma 1. Thus it is sparse.

In the dense case choose $J$ outside $N_C^{\rm cl}(S)\cup\overline N_C(v)$, and $J'$ as before. Then $v'=g(v)$ is nonadjacent to $S'$ and adjacent to the independent triple $J'$, which excludes the sparse case of Lemma 1. Thus it is dense. \(\square\)

We will also use the following small variant of the same construction. Suppose a sparse vertex $v$ is known to be adjacent to some specified vertices of a set $S$ of size at most four and nonadjacent to the rest. Map $S$ by an induced isomorphism to $S'$ in the cycle, and add three isolated anchors $J,J'$ exactly as in the sparse proof. Then the image is sparse and has exactly the prescribed adjacency and nonadjacency status on $S'$. The fact that $S$ need not consist entirely of neighbours makes no difference: the partial isomorphism preserves adjacency from the transported vertex, and $J'$ again supplies three independent nonneighbours.

Let

\[
M=\binom n2-n=\frac{n(n-3)}2
\]

be the number of unordered nonadjacent pairs of distinct vertices in $C$. Every such pair $P$ is contained in the cycle-neighbourhood of a sparse vertex: an original cycle vertex has two nonadjacent neighbours, is sparse (it has only two cycle neighbours in all), and Lemma 2 transports the pattern consisting of this independent pair to $P$.

We now examine the possibilities for sparse cycle-neighbourhoods.

## 4. If a sparse vertex sees two disjoint edges

Suppose some sparse $v$ has a subset of cycle-neighbours inducing $2K_2$. By Lemma 1 its entire cycle-neighbourhood is exactly those four vertices. Lemma 2 then yields a vertex with exact cycle-neighbourhood equal to every induced two-edge matching of the cycle.

There are

\[
\binom n2-2n\tag{4}
\]

such matchings. Indeed there are $n$ edges in the cycle, with $\binom n2$ unordered pairs of distinct edges. Of these, exactly $n$ share a vertex; exactly $n$ more are disjoint but linked by one intervening cycle edge, in which case the four endpoints do not induce two disjoint edges. These two kinds are disjoint and exhaust the invalid pairs, since $n\geq46$.

These witnesses are all distinct by their exact cycle-neighbourhoods. None is an original cycle vertex, whose cycle-neighbourhood has only two elements.

We construct a further $n$ distinct vertices, beyond (4) and the $n$ original cycle vertices. First, transport the initial $2K_2$ to the separated edges $\{0,1\}$ and $\{5,6\}$. Obtain a sparse vertex $w$ whose exact cycle-neighbourhood is $\{0,1,5,6\}$. (The four neighbours are the entire neighbourhood by Lemma 1.) Thus $w$ is adjacent to $0,1,5$ and not to $4$. The induced graph on $\{0,1,5,4\}$ is $2K_2$.

For each $i$ modulo $n$, apply the variant of Lemma 2 to the map

\[
0\mapsto i,\quad 1\mapsto i+1,\quad
5\mapsto i+3,\quad 4\mapsto i+4 .
\]

Its target is also an induced $2K_2$. It yields a sparse vertex $w_i$ adjacent to the three vertices

\[
T_i=\{i,i+1,i+3\}
\]

and nonadjacent to $i+4$. Lemma 1 says that $N_C(w_i)$ has size at most four and contains no independent triple. If there is a fourth neighbour $z$, it must be adjacent to $i$ or $i+3$, and also to $i+1$ or $i+3$, because $\{i,i+3\}$ and $\{i+1,i+3\}$ are independent pairs. If $z$ is not adjacent to $i+3$, it must be adjacent to both $i$ and $i+1$, impossible in a triangle-free cycle. Otherwise $z$ is $i+2$ or $i+4$. The latter is excluded by construction. Hence

\[
N_C(w_i)=T_i\quad\text{or}\quad
N_C(w_i)=\{i,i+1,i+2,i+3\}.\tag{5}
\]

In particular the second possibility induces a $P_4$, not a $2K_2$.

The possible neighbourhoods in (5) are disjoint between distinct indices $i$. For the three-element set $T_i$, the only cycle edge in it is $\{i,i+1\}$, which determines its oriented starting index $i$ in the fixed cyclic ordering. For the four-element set, it is a run of four consecutive vertices with its unique starting position in the fixed cyclic ordering (the complement is nonempty); in such a run only $T_i$ of the displayed orientation can be contained. Sizes three and four do not coincide. Thus the $n$ vertices $w_i$ are distinct. By (5), none is among the (4) witnesses or among the original cycle vertices.

We have proved in this case that

\[
|V(H)|\geq \left(\binom n2-2n\right)+n+n=\binom n2,
\]

contrary to (1).

## 5. If there is no such \(2K_2\)

We may now assume that no sparse cycle-neighbourhood contains an induced $2K_2$.

### 5.1. Excluding an edge and an isolated vertex

Suppose that a sparse cycle-neighbourhood contains a three-element subset inducing $K_2\cup K_1$, that is, an edge and an isolated vertex. It is the containment of this subset that we require, not that the entire cycle-neighbourhood is of that shape. Transport this subset by Lemma 2 to every induced $K_2\cup K_1$ in $C$.

There are $n(n-4)$ such triples: choose the unique edge $\{i,i+1\}$ in $n$ ways, and then the isolated vertex in any of the other $n-4$ positions except $i-1,i,i+1,i+2$. Of these triples, at most $2n$ are contained in an induced $P_4$. There are precisely $n$ induced copies of $P_4$ (runs of four consecutive vertices), each containing just two triples with one edge and an isolated vertex.

For each of the at least $n(n-6)$ remaining triples, the transported sparse vertex has that triple as its entire cycle-neighbourhood. In fact if it had a fourth neighbour, its four-element neighbourhood would induce either $P_4$ or $2K_2$ by Lemma 1. Both possibilities have been excluded, the first by the choice of triple and the second by our case assumption.

Consequently $|V(H)|\geq n(n-6)>\binom n2$ when $n\geq46$. This is a contradiction. No sparse cycle-neighbourhood can therefore contain an edge and an isolated vertex.

### 5.2. The remaining sparse shapes

By Lemma 1 the sparse cycle-neighbourhoods now have size at most three, since both possible four-element shapes have just been excluded (a $P_4$ contains an induced edge and isolated vertex). If the size is three, it must induce $P_3$: three independent vertices and an edge plus an isolated vertex are both excluded, and a triangle is impossible in the cycle. Thus the remaining shapes have size zero, one, or two (with either adjacency status), or size three inducing $P_3$.

Every independent pair is contained in some sparse cycle-neighbourhood, as observed after Lemma 2. Each of these remaining shapes contains at most one independent pair of distinct vertices. We therefore obtain at least $M$ distinct sparse vertices, one for every independent pair.

If a sparse cycle-neighbourhood is a singleton or an adjacent pair, its rotations around the cycle give $n$ distinct exact neighbourhoods of the same type. Indeed each rotation of $C$ extends to an automorphism of $H$ preserving $C$ as a set, and the rotation of a singleton or an edge of a cycle of length at least three has an orbit of size $n$. None of these $n$ vertices contains an independent pair in its neighbourhood, so they are all additional to the $M$ counted above.

If a sparse cycle-neighbourhood is a $P_3$, its rotations give $n$ distinct $P_3$ neighbourhoods. The only independent pair in each of these triples has distance two in the cycle. For all distance-two pairs, choose the original cycle vertex at the middle of the corresponding path of length two as the counted witness for that pair. These choices are distinct and have two-element neighbourhoods. For any other independent pair, the counted witness cannot have the $P_3$ shape, which has only a distance-two independent pair. Thus the rotated $P_3$ witnesses are all additional in this case also.

In each of these alternatives we obtain $|V(H)|\geq M+n=\binom n2$, contrary to (1). It follows that every sparse vertex has either the empty cycle-neighbourhood or an exact two-element independent cycle-neighbourhood. In particular, for every independent pair $P$ there exists a sparse vertex with $N_C(v)=P$.

## 6. All dense vertices must see the whole cycle

We are under the preceding restrictions on sparse vertices and thus already have at least $M$ sparse vertices.

Suppose there is a dense vertex $v$ such that $\overline N_C(v)$ contains an independent pair. By the dense form of Lemma 2, every independent pair is contained in the nonneighbourhood of some dense vertex. Each such nonneighbourhood has size at most four by Lemma 1 and hence contains at most $\binom42=6$ independent pairs. The total number of dense vertices is therefore at least $M/6$, which is strictly larger than $n$ for $n\geq46$. Together with the $M$ sparse vertices this contradicts (1).

Thus every dense cycle-nonneighbourhood is a clique in the cycle. Since $C$ is triangle-free, each has size zero, one, or two; in the last case it is an edge. If one is a singleton or an edge, rotations again give $n$ distinct dense vertices, in addition to the $M$ sparse vertices. This too contradicts (1).

We conclude that every dense vertex has $\overline N_C(v)=\varnothing$, or equivalently is adjacent to every vertex of the cycle.

## 7. The final pair-witness obstruction

At this point there are only three types of vertices:

- Sparse vertices having an exact independent pair of distinct cycle vertices as their cycle-neighbourhood.
- Sparse vertices in a set $E_0$ having no cycle-neighbours.
- Dense vertices in a set $U$ adjacent to every vertex of the cycle.

Write $r=|U|$.

### 7.1. One witness per independent pair and the degree

For any independent pair $P$ in $C$, let $b_P$ be the number of sparse vertices with exact cycle-neighbourhood $P$. We know $b_P\geq1$ by §5.2. Every independent pair has exactly $r+b_P$ common neighbours in $H$, since a common neighbour is either dense and adjacent to all cycle vertices, or sparse with precisely the cycle-neighbourhood $P$. By EPPA, any bijection from one independent pair to another extends to an automorphism of $H$, preserving their numbers of common neighbours. Thus $b_P$ is a constant, say $b$, independent of the pair.

If $b\geq2$ then there are at least $2M>\binom n2$ vertices, contradicting (1). So $b=1$. Denote the unique sparse vertex with cycle-neighbourhood $P$ by $x_P$, and set

\[
F=\{x_P:P\subseteq V(C),\ |P|=2,\ P\text{ independent}\}.
\]

Then $|F|=M$ and

\[
|E_0|+r<n.\tag{6}
\]

The graph $H$ is vertex-transitive, because it has minimum order: the automorphism group of $H$ has all the vertices of $C$ in a single orbit by EPPA applied to singleton maps, and if that orbit were proper, its induced subgraph would itself be a smaller EPPA witness (restrict all the extending automorphisms to the invariant orbit). This is the standard minimum-witness observation also used in [1, proof of Theorem 1.2]. In particular $H$ is regular; let $D$ be its degree.

A cycle vertex $a$ is adjacent to $x_P$ if and only if $a\in P$. There are exactly $n-3$ independent pairs of the cycle containing $a$. In addition $a$ is adjacent to every vertex of $U$, and to no vertex of $E_0$. This counts every vertex of $H$, including the original cycle vertices (each of the latter belongs to $F$). There is no self-loop, and the neighbourhood of $a$ in the cycle consists of its two distinct neighbours. Hence

\[
D=n-3+r.\tag{7}
\]

### 7.2. Transporting two pair witnesses simultaneously

We next prove three nonadjacency assertions concerning distinct vertices $x_P,x_Q$ in $F$:

1. If $P$ and $Q$ share exactly one vertex, and $P\cup Q$ is independent in $C$, then $x_P$ and $x_Q$ are nonadjacent.
2. If $P$ and $Q$ are disjoint and $P\cup Q$ is independent, then $x_P$ and $x_Q$ are nonadjacent.
3. If $P$ and $Q$ are disjoint and the induced graph on $P\cup Q$ has exactly one edge, then $x_P$ and $x_Q$ are nonadjacent.

For the proof in these three cases choose respectively the following two original cycle vertices $a,b$:

\[
(a,b)=(0,2),\qquad (0,5),\qquad (0,3).
\]

They are all pairs of nonadjacent vertices. Their own exact two-neighbour sets in $C$ induce precisely the required configurations:

- For $(0,2)$ the sets $\{-1,1\},\{1,3\}$ share one vertex, with independent union.
- For $(0,5)$ the sets $\{-1,1\},\{4,6\}$ are disjoint, with independent union.
- For $(0,3)$ the sets $\{-1,1\},\{2,4\}$ are disjoint; the induced graph on their union has exactly the edge $\{1,2\}$.

Here $-1$ is interpreted modulo $n$, and $n\geq46$ ensures that all the stated distinctness and wraparound nonadjacencies hold.

In each case there exists an isomorphism of these induced unions mapping the first neighbour set to $P$ and the second to $Q$. In the third case, simply match the endpoints of the unique cross edge and map the other endpoint of each pair to the corresponding remaining vertex. The first two cases are independent-set bijections with the indicated intersection constraints.

Add one isolated anchor to the source union and one to the target union (outside the closed cycle-neighbourhood of the respective unions). Such anchors exist as each union has at most four members and its closed neighbourhood has size at most twelve. The source anchor is in particular nonadjacent to $a$ and $b$ in $H$: these are original cycle vertices whose only cycle-neighbours lie in the source union. The mapping of the anchors, together with the chosen isomorphism on the neighbour sets, is a partial automorphism of $C$.

Extend it to $g\in\operatorname{Aut}(H)$. Now $g(a)$ is adjacent to both vertices of $P$ and is nonadjacent to the target anchor. Therefore $g(a)$ is not a universal-to-the-cycle vertex in $U$; it must have exact cycle-neighbourhood $P$ by our exhaustive restrictions on sparse vertices. By uniqueness, $g(a)=x_P$. Similarly $g(b)=x_Q$. Since $a$ and $b$ are nonadjacent, their images are nonadjacent. This proves the three assertions.

### 7.3. Counting edges out of far-pair witnesses

Call an independent pair $P=\{u,v\}$ **far** if the circular distance between $u$ and $v$ in $C$ is at least four. For each cycle vertex exactly six other vertices are at distances one, two or three. Therefore the number of far pairs is

\[
M_{\rm far}=\frac{n(n-7)}2.\tag{8}
\]

Fix a far $P=\{u,v\}$. We bound the number of neighbours of $x_P$ within $F$.

If $Q$ shares one member of $P$, then the preceding assertions rule out adjacency unless the two unshared vertices are adjacent in the cycle. For each of the two choices of shared vertex there are at most two choices for the unshared member of $Q$ (the two cycle-neighbours of the unshared member of $P$). Hence at most four such $Q$ remain.

If $Q$ is disjoint from $P$, the preceding assertions rule out adjacency unless there are at least two cycle edges across from $P$ to $Q$. A vertex of $C$ cannot be adjacent to both $u$ and $v$, since their distance is at least four. Therefore each of the two members of $Q$ must be a cycle-neighbour of one of the members of $P$. The four cycle-neighbours of $u,v$ are distinct, so at most $\binom42=6$ choices for $Q$ remain. This is an upper bound: some of these choices may be inadmissible or actually give nonedges.

A vertex is not its own neighbour. In total we have proved

\[
|N_H(x_P)\cap F|\leq 4+6=10
\qquad(P\text{ far}).\tag{9}
\]

Regularity (7) implies that every such $x_P$ has at least $D-10=n-13+r\geq n-13$ neighbours in $E_0\cup U$. The far-pair witnesses are distinct, all in $F$. Thus the number of edges between $F$ and $E_0\cup U$ is at least

\[
\frac{n(n-7)(n-13)}2.\tag{10}
\]

On the other hand the sum of degrees of the vertices in $E_0\cup U$ bounds this number from above. By (6) and (7),

\[
|E_0\cup U|D < n\cdot 2n=2n^2,
\]

since $r<n$. This contradicts (10): for $n\geq46$,

\[
(n-7)(n-13)>4n,
\]

as is seen from $n^2-24n+91>0$ in that range.

This last contradiction completes the proof of the lower bound. We have exhausted all possible sparse and dense neighbourhoods in any hypothetical minimum witness of order below $\binom n2$. Combining the lower bound with the known Herwig–Lascar upper bound proves the stated theorem. \(\square\)

## 8. Verification and exact scope

The complete proof uses only permutations and isomorphisms of induced cycle subgraphs, the restrictions on small neighbourhoods, and an elementary degree count. It covers every integer $n\geq46$, both parities, and every finite simple-graph witness; no construction of a large automorphism group or coherence property is assumed.

The accompanying `verify.py` is an auxiliary exact arithmetic and combinatorial regression. It checks the threshold inequalities, the small induced-cycle patterns used in the transport argument, the number of far pairs, the induced two-edge matchings and edge-plus-isolate triples, the injectivity of the special rotated neighbourhood types, and the three source pair configurations and local at-most-ten exceptional-pair bound in representative cycle orders. The recorded output is `verification.txt`. These tests are not a search for EPPA witnesses and are not an assumption about the untested orders; the proof above supplies all the universal deductions.

The result gives precisely the coefficient $1/2$ requested in [1, Problem 4.8], and indeed an exact eventual formula rather than only the leading term. It proves [1, Conjecture 4.9] in the explicit infinite domain $n\geq46$. It does **not** establish that conjecture at every proposed order $n\geq7$, nor classify all minimum witnesses, nor prove a general result for other bounded-degree graphs.

A bounded prior-work review of the original article, current mathematical literature, and relevant public repository statements did not identify an earlier proof of the eventual cycle formula. This is not an exhaustive priority claim. In particular, a publicly posted parity-valuation construction [3] claims a factor-two improvement of an exponential general EPPA upper bound (also a coherent-EPPA version); it is directed at another question in [1] and does not give the quadratic cycle lower bound. We did not use or independently re-prove that claim. The finite catalogue and graph classes of [2] are credited separately. The present proof has received internal mathematical and source review and an auxiliary exact regression, not external journal review.

## References

[1] David Bradley-Williams, Peter J. Cameron, Jan Hubička and Matěj Konečný, *EPPA numbers of graphs*, Journal of Combinatorial Theory, Series B **170** (2025), 203–224. DOI: [10.1016/j.jctb.2024.09.003](https://doi.org/10.1016/j.jctb.2024.09.003); [arXiv:2311.07995v3](https://arxiv.org/pdf/2311.07995v3). See Theorem 2.3 and its attribution to Herwig and Lascar (p. 4 of the preprint), Corollary 3.7 (p. 6), proof of Theorem 1.2 (pp. 6–7), and Problem 4.8 and Conjecture 4.9 (p. 10).

[2] David Bradley-Williams, Sofia Brenner, Peter J. Cameron and Jan Hubička, *Graphs with small EPPA witnesses*, [arXiv:2612.19397v1](https://arxiv.org/abs/2612.19397v1) (11 December 2026); [preprint PDF](https://arxiv.org/pdf/2612.19397v1). See Theorem 1.3 (p. 5), §2.6 and description of the ancillary catalogue (pp. 18–20), Corollary 4.5 and Conjecture 4.6 (p. 22). Its reference to Conjecture 4.15 of [1] is distinct from the cycle conjecture.

[3] Public repository note, *A factor-two universal improvement of graph EPPA and coherent EPPA witnesses*, [fixed source](https://github.com/Infinilux/xiaoti-kuangzuo/blob/e9cec9a2bab6e9b4a3d1b1bdf747656acc62b17d/adjacent-math/graph-eppa/paper/ParityValuationWitness.md). Read as a related public claim in the prior-work review, not as a proof dependency.
