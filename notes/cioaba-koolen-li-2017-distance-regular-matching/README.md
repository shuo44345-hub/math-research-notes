---
title: "Optimal even vertex deletion in three classes of distance-regular graphs"
date: "2 January 2027"
---

# 1. Statement and scope

Throughout, graphs are finite, simple and undirected. A perfect matching covers every vertex. A graph of even order $v$ is $t$-extendable if it has a perfect matching, $2t<v$, and every matching of $t$ edges extends to a perfect matching. For an even integer $h$ with $0\le h\le v-2$, call a graph $h$-factor-critical if deletion of any $h$ vertices leaves a perfect matching. In particular, this is a statement about arbitrary vertex sets, not just the endpoints of matchings.

For a connected distance-regular graph $G$, let $D$ be its diameter, $k$ its valency, and let $\lambda=a_1$ and $\mu=c_2$ denote the common-neighbor counts at distances one and two, respectively. Write $\theta_2$ for the second-largest **adjacency** eigenvalue (with multiplicities), and $\theta_{\min}$ for the smallest. The largest adjacency eigenvalue is $k$. Distance-regularity means that the number of neighbors of a vertex at a given distance from another vertex depends only on the distance of the two vertices; its intersection array is written $\{b_0,\ldots,b_{D-1};c_1,\ldots,c_D\}$.

Cioabă, Koolen and Li [1, Conjecture 4.1, p. 243 in the published version] conjectured that a distance-regular graph of even order and diameter $D\ge3$ is at least $(\lceil k/2\rceil-1)$-extendable. We prove a stronger vertex-deletion assertion in three domains.

**Theorem.** Let $G$ be a connected distance-regular graph of even order $v$, valency $k\ge3$ and diameter $D\ge3$. Each of the following hypotheses is sufficient for $G$ to be $h$-factor-critical for every even $h$ with $0\le h<k$.

1. $G$ is a non-bipartite Taylor graph, that is, a distance-regular graph with intersection array $\{k,\mu,1;1,\mu,k\}$. Moreover, any vertex set $S$ whose deletion leaves $c\ge3$ connected components satisfies
   $$|S|\ge k+c-1.$$
2. $G$ is the odd graph $O_k=KG(2k-1,k-1)$, for $k\ge7$. Its vertices are the $(k-1)$-element subsets of a $(2k-1)$-element set, adjacent exactly when disjoint. Only even-order odd graphs are asserted to have the above even-deletion property.
3. Both spectral inequalities hold:
   $$\theta_2+\mu\le \frac{k}{2},\qquad \theta_2-\theta_{\min}+2\mu\le k.\tag{1}$$
   In particular, every even-order Grassmann graph $J_q(N,d)$ with $q\ge3$ a prime power and $N\ge2d\ge6$ satisfies the conclusion.

In each case the largest possible even deletion parameter is
$$
h_* = 2\left\lceil\frac{k}{2}\right\rceil-2=
\begin{cases}
 k-2,&k\text{ even},\\
 k-1,&k\text{ odd}.
\end{cases}
$$
After deletion of the endpoints of any matching of $h_*/2$ edges, the residual perfect matching extends the original one. The empty deletion gives a perfect matching to begin with, so such matchings exist. Thus the theorem establishes the conjectured extendability on these domains. Optimality here refers to arbitrary even deletion, **not** to a determination of the exact matching extendability.

Indeed, the next even number after $h_*$ is $k$ if $k$ is even and $k+1$ if $k$ is odd. Deleting all neighbors of a vertex $x$, together with additional vertices other than $x$ to obtain any of these larger admissible even deletion sizes (at most $v-2$), leaves $x$ isolated and at least one other vertex. There is no perfect matching. The diameter assumption ensures there are vertices at distance two and three from $x$, so even the first such larger size is admissible.

## Prior results and precise contribution

The original paper [1] proves two-extendability for diameter at least three (Section 3.3), settling the matching target when $k\le6$; Theorem 3.17 gives a stronger matching bound on bipartite distance-regular graphs. These cases are not being counted as new. Corollary 3.13 and Theorems 3.14–3.16 give other parameter bounds when $\lambda\ge1$. In particular, Brouwer–Koolen's result reproduced as Lemma 3.11 in [1] says that a non-bipartite distance-regular graph of diameter at least three with $2\mu>k$ must be Taylor; their Theorem 3.16 gives $\lfloor k/3\rfloor$-extendability in that domain. Part 1 strengthens that bound to the conjectured one and proves the arbitrary-deletion statement and a stronger cut inequality for all non-bipartite Taylor graphs.

For odd graphs, Sun's vertex-transitive large-girth theorem [2] already establishes some of the assertion, including the largest even deletion when $7\le k\le12$. Section 4 below records the exact threshold and exhibits an unbounded remaining family. Neither that older result nor the older general two-extendability theorem is claimed here. The cyclic odd-girth averaging argument used in Section 4 is also the standard device underlying [1, Corollary 2.2].

There are already substantial results about the diameter-two problem. In particular, Romaniello [3] determines the matching extension parameters of strongly regular graphs; Li and Zhao [4, Theorem 1.6] independently prove the optimal factor-criticality assertion for primitive strongly regular graphs. Those results are for diameter two, not the diameter-at-least-three problem here. Our spectral proof is explicitly an adaptation of the far-graph component-counting method of [4, Section 3], together with the recent Laplacian toughness theorem of Greaves and Zhu [5, Theorem 1.1]. Their theorems are credited as inputs; neither is being claimed as new.

Known Cartesian-product matching bounds (Győri–Plummer [6]) and known strong matching preclusion of folded hypercubes [7] also give relevant older families (including Hamming and Doob products using the corresponding bounds on factors). They are excluded from a novelty claim. The explicit Taylor and Grassmann families below demonstrate that the three domains are not restricted to these old product or high-girth classes. The Grassmann parameters and sign-matrix construction of Taylor graphs are classical; we give the needed calculations rather than claim new graph constructions.

A bounded, targeted priority check of the named conjecture and the three domains, including recent scholarly records and public mathematical-result metadata, found no exact matching prior claim on the new scope. The initial code-repository search ("distance-regular", "extendability", "matching") returned 30 results examined at the returned-page level; the two relevant pinned files actually read concerned a diameter-two Moore graph matching citation and a diameter-two McLaughlin max-cut citation, not these results. Such searches are not exhaustive and do not establish absolute priority. This is an independently internally checked research note, not an externally peer-reviewed result. **The unrestricted conjecture of [1] at diameter at least three is not proved here.** The supplied exact finite regression is supplementary, not an assumption of any of the infinite-domain proofs.

# 2. Common tools

Let $N(x)$ be the open neighborhood and $N[x]=N(x)\cup\{x\}$. For $S\subseteq V(G)$, let $o(G-S)$ count the components of odd order. We use three classical distance-regular connectivity facts as presented in [1]: Theorem 3.1 (Brouwer–Haemers) establishes edge connectivity $k$; Theorem 3.2 (Brouwer–Koolen) establishes vertex connectivity $k$ and, for $k>2$, that every minimum vertex cut is the neighborhood of a vertex. Lemma 3.7 states that $G-N[x]$ is connected for $D\ge3$. Only these stated facts will be needed.

Tutte's perfect matching theorem [10] says that a graph $H$ of even order has a perfect matching precisely when $o(H-T)\le |T|$ for all vertex sets $T$. Thus for an arbitrary even-sized set $W$ of $h<k$ vertices, failure of a perfect matching in $G-W$ implies a set $S\supseteq W$ with
$$
s=|S|,
\qquad r=o(G-S)\ge s-h+2.
\tag{2}
$$
The additional unit beyond strict inequality follows from parity: $o(G-S)\equiv v-s\equiv s\equiv s-h\pmod 2$. In particular $r\ge2$, so $s\ge k$. When convenient choose $S$ maximal by inclusion subject to (2). Then all components of $G-S$ have odd order: moving one vertex of any even-order component to $S$ increases $s$ by one and creates at least one odd-order component, while preserving other components. For such a maximal $S$, every nonsingleton component is non-bipartite. An odd-order connected bipartite component of order at least three has color classes of sizes $b>a\ge1$. Moving its smaller class into $S$ leaves its $b$ isolated vertices as odd components, in place of one odd component, and $b-1\ge a$; (2) is again preserved, contrary to maximality.

# 3. Taylor graphs: a rank bound for all large component cuts

## 3.1. The antipodal-pair sign matrix

Suppose $G$ is a non-bipartite Taylor graph. The distance layer sizes about a vertex are $1,k,k,1$, from the intersection array, so $v=2(k+1)$. The unique vertex $x'$ at distance three from $x$ is its antipode. This gives a fixed-point-free involution. All $k=c_3$ neighbors of $x'$ are at distance two from $x$, and these are precisely its $k$ distance-two vertices. Consequently, across two distinct antipodal pairs there is exactly a matching of size two, with no other edges. To see this, if $y$ is a neighbor of $x$, it is at distance two from $x'$, and conversely; applying the same observation to the pair of $y$ and $y'$ shows that $x$ is adjacent to exactly one of them. There are no edges inside antipodal pairs.

Here $\lambda=k-\mu-1$ and $\mu\ge1$. Also $\lambda>0$: if $\lambda=0$, each of $N(x)$ and $N(x')$ is independent, and the two sets $\{x\}\cup N(x')$ and $\{x'\}\cup N(x)$ give a bipartition. This is excluded.

Choose one representative from each of the $m=k+1$ antipodal pairs. Let $M$ be the symmetric $m$ by $m$ matrix with zero diagonal and off-diagonal entries $+1$ for adjacent representatives, $-1$ otherwise. Then
$$
M^2=(\lambda-\mu)M+kI.
\tag{3}
$$
The diagonal entries of $M^2$ equal $k$. For distinct representatives indexed by $i,j$, examine another antipodal pair indexed by $\ell$. This pair has one common neighbor of the two representatives precisely when $M_{i\ell}M_{\ell j}=+1$, and no common neighbor otherwise. The antipodal pairs of $i$ and $j$ themselves contribute none. There are $k-1$ other pairs. The off-diagonal sum is $2\lambda-(k-1)=\lambda-\mu$ if $M_{ij}=1$ and $2\mu-(k-1)=\mu-\lambda$ if $M_{ij}=-1$, since $\lambda+\mu=k-1$. This proves (3).

## 3.2. Principal sections and component ranks

Let $S$ be any set for which $R=V(G)\setminus S$ induces $c\ge3$ components. If $R$ contained both vertices of an antipodal pair, every other surviving vertex would be adjacent to one of them, so there could be at most two components. Thus $R$ contains at most one vertex from each pair. Choose the above representatives to include $R$. Let $a=m-|R|$ be the number of omitted pairs. Since $v=2m$,
$$s=|S|=m+a=k+1+a.$$

Write $M_R$ for the corresponding principal submatrix and $X$ for the block with rows in $R$ and columns in the omitted pairs. Set
$$P(z)=z^2-(\lambda-\mu)z-k.$$
By taking the principal block of (3),
$$P(M_R)=-XX^{\mathsf T},\qquad \operatorname{rank} P(M_R)\le a.$$
If $A_R$ is the adjacency matrix of $G[R]$ and $J$ the all-ones matrix of this size, then $M_R=2A_R+I-J$. Put $Q=M_R+J=2A_R+I$. The change in the matrix polynomial is
$$
P(Q)-P(M_R)=M_RJ+JM_R+J^2-(\lambda-\mu)J.
$$
Its column space lies in the span of the all-ones vector and its image under $M_R$, so its rank is at most two. Hence
$$\operatorname{rank} P(Q)\le a+2.$$

But $Q$ and $P(Q)$ are block diagonal by the connected components of $G[R]$. Every such block $P(Q_C)$ is nonzero. In fact, if a component block were zero, its diagonal entries would give
$$4\deg_C(x)-2\lambda=0$$
for all its vertices. For distinct nonadjacent vertices of $C$, the off-diagonal entry is four times their number of common neighbors in $C$. Their having none forces the connected component $C$ to be a clique: otherwise a shortest path between nonadjacent vertices contains two vertices at distance two with a common neighbor. A singleton cannot have zero block, since its diagonal entry is $-2\lambda\ne0$. In a clique of degree $\lambda/2>0$, an adjacent pair has $\lambda/2-1$ common neighbors inside the clique. Its entry in $P(Q_C)$ is
$$
4(\lambda/2-1)+4-2(\lambda-\mu)=2\mu>0,
$$
again impossible. The sum of ranks of the nonzero component blocks is at least $c$. We obtain
$$c\le a+2,\qquad s=k+1+a\ge k+c-1.$$
This proves the claimed cut inequality without assuming anything about the parity of the components.

To prove the matching statement, assume a deletion failure and choose $S$ as in (2). We already know $s\ge k$ and $h\le k-1$, so (2) gives $r\ge3$. In particular $c\ge r\ge3$. The cut inequality just proved yields
$$r\le c\le s-k+1\le s-h,$$
contradicting (2). This completes Part 1. The result automatically includes the whole non-bipartite high-$\mu$ domain $2\mu>k$ from the Brouwer–Koolen Taylor-graph criterion [1, Lemma 3.11].

## 3.3. An explicit infinite illustrative Taylor family

For an integer $b\ge2$, let $V$ be the $2b$-dimensional vector space over the field of order two, with any nondegenerate alternating bilinear form $\beta$. Set $M_0=|V|=2^{2b}$. The symmetric matrix $H$ indexed by $V$, with $H_{xy}=(-1)^{\beta(x,y)}$, satisfies $H^2=M_0 I$ by orthogonality of additive characters. Its diagonal is all ones. Thus $M=H-I$ satisfies
$$M^2=-2M+(M_0-1)I.$$
On the $2M_0$ vertices $(x,\epsilon)$ for $x\in V$ and $\epsilon\in\{1,-1\}$, make $(x,\epsilon)$ and $(y,\eta)$ adjacent exactly when $x\ne y$ and $\epsilon\eta=M_{xy}$.

Between distinct pairs there is a matching of size two, and the common-neighbor count, by the same sign counting as in (3), is
$$
k=M_0-1,\qquad \lambda=M_0/2-2,\qquad \mu=M_0/2
$$
for adjacent and nonadjacent vertices in distinct pairs. Antipodal partners share no neighbor, and have distance three: a neighbor of one is a distance-two vertex of the other since $\mu>0$. Distance two consists exactly of nonadjacent vertices in distinct pairs. These counts give $b_1=k-1-\lambda=\mu$, $b_2=1$, $c_2=\mu$, $c_3=k$ and hence the Taylor array. The graphs are non-bipartite as $\lambda>0$, and $2\mu>k$. This is the classical symplectic regular two-graph construction (see [8], [9]); the graphs themselves are not new.

They have arbitrarily large valency and contain triangles. At $(0,+1)$ the neighbors correspond to nonzero vectors $y$ of $V$ with sign $+1$; two such neighbors are adjacent exactly when $\beta(y,z)=0$. If $\beta(y,z)\ne0$, there is a nonzero vector in their common orthogonal complement of dimension $2b-2$, necessarily distinct from $y,z$. Their local graph is connected. In a Cartesian product of two connected nontrivial graphs, the local graph splits into nonempty parts by factor and is disconnected. Thus these examples are not nontrivial Cartesian products; high-girth results likewise do not apply. This demonstrates a genuinely unbounded instance of the Taylor conclusion beyond the earlier weaker high-$\mu$ matching bound.

# 4. Odd graphs

Fix $k\ge7$ and assume the odd graph $O_k$ has even order $v=\binom{2k-1}{k-1}$. We first establish the necessary parameters, bounds and spectrum.

## 4.1. Distances, girth, independence and a spectral gap

For two vertices $A,B$, write $i=|A\cap B|$. The distance is
$$
d(A,B)=\min\{2(k-1-i),\,2i+1\}.
\tag{4}
$$
Indeed, two vertices joined by a two-step walk differ in at most one element, since their union is disjoint from a $(k-1)$-set and has size at most $k$. Conversely, two $(k-1)$-sets differing in one element have a common neighbor (the complement of their union). Thus an even-length walk from $A$ to $B$ has length at least $2(k-1-i)$, which is achievable by successive one-element exchanges. In an odd walk of length $2j+1$, the vertex before $B$ is disjoint from $B$ and differs from $A$ in at most $j$ elements, so $j\ge i$. There exists a $(k-1)$-set disjoint from $B$ containing all $k-1-i$ elements in $A\setminus B$; exchanging $i$ elements reaches it in $2i$ steps, then one more reaches $B$. This proves (4). As $i$ ranges from zero to $k-1$, the distance values in (4) are exactly the distinct integers from zero to $k-1$. Ground-set permutations act transitively on pairs with a fixed intersection size, so the graph is distance-regular of diameter $k-1$. Each complement to a vertex has $k$ elements; choosing $k-1$ elements within it gives $k$ neighbors.

There is no triangle, since three pairwise disjoint $(k-1)$-sets would require more than $2k-1$ elements. Any two distinct vertices have at most one common neighbor: their union has size at least $k$, so its complement has size at most $k-1$. In particular, there is no four-cycle.

An odd cycle of length $2j+1$ uses each ground element in at most $j$ of its vertices, because consecutive vertices are disjoint and the stability number of a cycle of length $2j+1$ is $j$. Counting element occurrences gives
$$
(2j+1)(k-1)\le j(2k-1),
$$
so its length is at least $2k-1$. A cycle of exactly this length exists: on the cyclic ground set of order $2k-1$, take $(k-1)$-element consecutive intervals starting at successive multiples of $k-1$ modulo $2k-1$. The starts are distinct since $\gcd(k-1,2k-1)=1$, the intervals are distinct, and successive intervals (including the last and first) are disjoint. Hence this is a non-bipartite graph. Averaging this cycle over ground-set permutations gives an independence bound: every independent set contains at most $k-1$ vertices of each permuted cycle, and every position of the cycle is uniformly distributed over the whole vertex set. Thus
$$
\alpha(O_k)\le \frac{(k-1)v}{2k-1}.
\tag{5}
$$
This is the classical odd-cycle averaging argument (compare [1, Corollary 2.2]).

For a self-contained spectral-gap bound, use the real vector space of functions on the vertices. For a ground subset $T$, put $f_T(A)=1$ if $T\subseteq A$ and zero otherwise. Let $U_j$ be the span of $f_T$ for $|T|=j$. Then $U_0$ is the constants, $U_{k-1}$ the entire space, and $U_{j-1}\subseteq U_j$, since, for $|T|=j-1$,
$$
\sum_{\substack{T'\supseteq T\\|T'|=j}} f_{T'}=(k-j)f_T.
$$
For the adjacency operator $L$,
$$
Lf_T(A)=(k-j)1_{\{A\cap T=\varnothing\}}=
(k-j)\sum_{T'\subseteq T}(-1)^{|T'|}f_{T'}(A).
$$
(The coefficient counts $(k-1)$-sets in the $k$-element complement containing $T$.) Thus the action on $U_j/U_{j-1}$ is scalar $(-1)^j(k-j)$. A basis respecting this filtration makes the operator block upper triangular, so every eigenvalue occurs among these scalars for $0\le j\le k-1$. The graph is connected by (4); on the constant space the eigenvalue is $k$, and all others are at most $k-2$. This proves the spectral gap $k-\theta_2\ge2$ without requiring multiplicities.

For a vertex set $A$ of size $a$, write $\partial A$ for the number of edges from $A$ to its complement. The centered characteristic vector $1_A-(a/v)\mathbf 1$ is orthogonal to the constants. Its quadratic form under $kI-L$ is $\partial A$, and its squared norm is $a(v-a)/v$. The spectral gap gives
$$
\partial A\ge \frac{2a(v-a)}{v}\ge \min(a,v-a).
\tag{6}
$$

## 4.2. Excluding all vertex-deletion barriers

Assume deletion of some $h<k$ vertices, $h$ even, leaves no perfect matching. Take an inclusion-maximal $S$ satisfying (2). All $r$ components are odd and each nonsingleton is non-bipartite, by Section 2. Write
$$M=k(k-2),\qquad g=2k-1.$$
If all $r$ components were singletons, their vertices form an independent set of size $v-s$. Inequality (2) says $v-s\ge s-h+2$ and thus $v-s\ge v/2-h/2+1$. But
$$
\frac{v}{2(2k-1)}\ge\frac{k-1}{2}\ge\frac h2
$$
since $v=\binom{2k-1}{k-1}\ge\binom{2k-1}{2}$ and $h\le k-1$. This and (5) would give $v-s\le v/2-h/2$, a contradiction.

Now let $A$ be a nonsingleton component, with size $a$. It contains an odd cycle, so $a\ge g$. All the other $r-1$ components have at least $k$ edges to $S$ by the old edge-connectivity theorem [1, Theorem 3.1]; every edge leaving the components ends in $S$. Hence
$$
\partial A\le ks-k(r-1)\le k(h-1)\le M.
\tag{7}
$$
Together (6) and (7) imply $\min(a,v-a)\le M$. We show that $a>v/2$.

Otherwise $g\le a\le M$. Write $d_x$ for the degrees inside the subgraph induced by $A$. In a graph with no triangles and no four-cycles, at a fixed vertex $x$ its neighbors and their neighbors other than $x$ are all distinct, excluding $x$. Counting them shows
$$
\sum_{y\sim x,\ y\in A}d_y\le a-1.
$$
Summing over $x$ gives $\sum_{x\in A}d_x^2\le a(a-1)$, and Cauchy–Schwarz gives $\sum_{x\in A}d_x\le a\sqrt{a-1}$. Therefore
$$
\partial A \ge f(a),\qquad
f(x)=x(k-\sqrt{x-1}).
$$
On the interval $[g,M]$ this function is concave (its second derivative equals $-(3x-4)/(4(x-1)^{3/2})$). The endpoint values satisfy
$$
\begin{aligned}
 f(g)&=(2k-1)(k-\sqrt{2k-2})\\
     &\ge (2k-1)(k-1)/2>M,\\
 f(M)&=M(k-\sqrt{M-1})>M.
\end{aligned}
$$
Here $\sqrt{2k-2}\le(k+1)/2$ follows by squaring and using $(k-3)^2\ge0$, and $(2k-1)(k-1)/2-M=(k+1)/2>0$. Also $M-1<(k-1)^2$. By concavity $f(a)>M$, contrary to (7). So any nonsingleton component has more than half the vertices of $G$.

It follows that there is precisely one such component $A$, and all other components are isolated vertices $I$. By (6)–(7), its complement $S\cup I$ has size at most $M$, so $k\le s\le M$. Write $b=|I|=r-1\ge s-h+1\ge s-k+2>0$. All $kb$ edges from $I$ end in its neighborhood $N(I)\subseteq S$. Since each pair of vertices of $I$ has at most one common neighbor, for the numbers $u_z=|N(z)\cap I|$ we have
$$
\sum_{z\in N(I)}u_z=kb,\qquad
\sum_{z\in N(I)}u_z^2\le kb+b(b-1).
$$
A second application of Cauchy–Schwarz yields
$$
s\ \ge\ |N(I)|\ \ge\ \frac{k^2 b}{k+b-1}
 \ \ge\ \frac{k^2(s-k+2)}{s+1}
 \ >\ s.
\tag{8}
$$
The penultimate inequality uses the monotonicity in $b$ of $b/(k+b-1)$. For the last, the quadratic $k^2(s-k+2)-s(s+1)$ is concave in $s$. Its endpoint values at $s=k$ and $s=M$ are $k(k-1)$ and $k(k-1)(k-2)$ respectively, both strictly positive. This proves (8) and the final contradiction. No barrier (2) exists, so Part 2 follows from Tutte's theorem.

## 4.3. Even order, and the previous large-girth theorem

There are unbounded valencies in the stated domain. By the binary expansion of $(1+x)^n$ over the field of order two, $\binom{2k-1}{k-1}$ is odd exactly when there is no carry in the binary addition of $k-1$ and $k$, equivalently when $k$ is a power of two. Thus $k=2^b+1$ and $k=2^b+2$ for $b\ge3$ give even orders, among many others.

For precision about Sun's earlier theorem [2], these odd graphs have girth exactly six: they have no cycle of length three, four or five by the observations above. To construct a six-cycle, fix a $(k-2)$-set $T$ and choose three distinct elements $u,w,z$ outside $T$. Use the three vertices $T+u,T+w,T+z$, inserting between each successive pair the complement of their union. The six vertices are distinct, and consecutive ones are disjoint. Thus the girth is six.

Sun proves $p$-factor-criticality for connected non-bipartite vertex-transitive graphs of degree $k\ge6$ when $p$ is positive, $p<k$, its parity matches the order, and the girth is at least
$$
\max\left\{6,\frac{k(p-1)+8}{2(k-2)}\right\}.
$$
The ground-set permutation action makes $O_k$ vertex-transitive, so we must debit exactly this overlap. For $p=h_*=k-1$ when $k$ is odd, the fraction is $\bigl(k(k-2)+8\bigr)/(2(k-2))$, at most six for $7\le k\le11$ odd and greater than six for $k\ge13$ odd. For $p=h_*=k-2$ when $k$ is even, it is $\bigl(k(k-3)+8\bigr)/(2(k-2))$, at most six for $8\le k\le12$ even and greater than six for $k\ge14$ even. Our conclusion includes all the covered parameters, but those are old; for the even-order graphs with larger $k$ just specified, the optimal deletion statement does not follow from [2]. Taking for example $b\ge4$ in the two infinite sequences above shows an unbounded remaining domain. The graphs are neither bipartite nor nontrivial Cartesian products (the latter would contain a four-cycle), and their diameter is at least three, so the standard older families and diameter-two results do not account for this domain.

# 5. A spectral sufficient condition

The component comparison in this section explicitly follows the far-neighborhood approach of Li and Zhao [4, Section 3], who work with primitive strongly regular graphs. There the far-neighborhood induced graph is regular. For diameter at least three it need not be regular; the role of the second inequality in (1) is to handle the singleton-component case via the Greaves–Zhu toughness bound.

Suppose (1) holds and let $S$ be an inclusion-maximal barrier as in (2). All components are odd. Write $r$ for their number. We have $s\ge k$ and
$$r\ge s-h+2\ge s-k+3.$$
If $s=k$, the old theorem on minimum vertex cuts [1, Theorem 3.2] implies that $S=N(x)$ for some vertex $x$. By [1, Lemma 3.7], $G-N[x]$ is connected, so $G-S$ has exactly two components, contradicting $r\ge3$. Consequently
$$s\ge k+1,\qquad r\ge4.$$

Choose a smallest component $C_*$ of $G-S$, of size $m$, and choose $x\in C_*$. Put $J=G-N[x]$ (here $J$ denotes a graph, not the all-ones matrix of Section 3) and $T=S\cap V(J)$. The graph $J$ is connected by [1, Lemma 3.7]. Vertices at distance two from $x$ have exactly $\mu$ neighbors in $N(x)$; those farther away have none. Hence its minimum degree is at least $k-\mu$, and maximum degree at most $k$. At most $m-1$ neighbors of $x$ are in $C_*$, and every other neighbor is in $S$. Thus
$$|T|\le s-k+m-1.$$
All other $r-1$ components of $G-S$ are contained in $J$.

## 5.1. No singleton component

If $m\ge3$, choose from the $r-1$ other components one $C_0$ of largest adjacency spectral radius. For each of the remaining $r-2$ components $C$, the induced graph on $V(C_0)\cup V(C)$ is a disjoint union. Its second-largest eigenvalue is at least the largest eigenvalue of $C$, because the latter is no larger than the largest eigenvalue of $C_0$. By adjacency eigenvalue interlacing, the largest eigenvalue of $C$ is therefore at most $\theta_2$. The average internal degree of $C$ is bounded by its largest eigenvalue, using the all-ones Rayleigh quotient. All its edges in $J$ to vertices outside $C$ end in $T$. Consequently
$$
e_J(C,T)\ge (k-\mu-\theta_2)|C|\ge k|C|/2\ge km/2
$$
by the first inequality of (1). The component $C_0$ has at least one edge of $J$ to $T$, since $J$ is connected and there are other components in $J$. Summing edge counts and using maximum degree $k$ on $T$,
$$
k(s-k+m-1)\ge k|T|
 \ge 1 + \frac{km(r-2)}{2}.
\tag{9}
$$
But $s-k\le r-3$, and
$$
1 + \frac{km(r-2)}{2}-k(r+m-4)
 =1+\frac{k(m-2)(r-4)}{2}>0.
$$
This contradicts (9).

## 5.2. A singleton component and Laplacian toughness

The remaining possibility is $m=1$, so $x$ itself is isolated in $G-S$ and $N(x)\subseteq S$. Then $|T|=s-k$ and $J-T$ has exactly $r-1\ge3$ components. We show this cannot occur.

For a graph $H$, $L_H$ denotes its Laplacian matrix, the degree diagonal minus the adjacency matrix. Write $\ell_2(J)$ for its second-smallest eigenvalue and $\ell_{\max}(J)$ for its largest. The principal submatrix of $L_G$ on $V(J)$ has diagonal entries $k$. The Laplacian of $J$ is this principal submatrix minus $\mu E$, where $E$ is the diagonal indicator matrix of the vertices at distance two from $x$. Since $0\le E\le I$, extending a vector on $J$ by zero at the other vertices gives the Rayleigh bounds
$$
\ell_2(J)\ge k-\theta_2-\mu,
\qquad
\ell_{\max}(J)\le k-\theta_{\min}.
\tag{10}
$$
In the first bound the vector is taken orthogonal to the ones vector on $J$, so its zero extension is orthogonal to the ones vector on $G$, and the smallest relevant Laplacian eigenvalue of $G$ is $k-\theta_2$. In the second bound we may use any vector. This explains the bounds also when $J$ is not regular. Its minimum degree $\delta_J$ is at least $k-\mu$, as already noted.

The toughness of a connected noncomplete graph is the minimum of $|U|/c(H-U)$ over sets $U$ whose deletion leaves at least two connected components. Greaves and Zhu [5, Theorem 1.1] proved Haemers' conjectured bound
$$
\operatorname{tough}(J)\ \ge\
\frac{\ell_2(J)}{\ell_{\max}(J)-\delta_J}.
\tag{11}
$$
Here $J$ is noncomplete, since it has a cut $T$ leaving at least three components; it is connected with an edge, so the denominator is positive (for example the Laplacian Rayleigh quotient at a centered maximum-degree vertex is strictly larger than its degree). The denominator is at most $\mu-\theta_{\min}$ by (10). The second inequality of (1) gives
$$
k-\theta_2-\mu\ge \mu-\theta_{\min}.
$$
It follows from (10)–(11) that $J$ is at least 1-tough. Applied to $T$, this gives $r-1\le|T|=s-k$, whereas (2) gives $r-1\ge s-k+2$. Contradiction. This proves the spectral assertion in Part 3 using both (1) and the existing toughness theorem.

# 6. Applying the spectral criterion to Grassmann graphs

For a prime power $q\ge3$ and integers $N\ge2d\ge6$, let $J_q(N,d)$ be the graph of $d$-subspaces of an $N$-dimensional vector space over the field of $q$ elements, adjacent when their intersection has dimension $d-1$. Let
$$[j]=[j]_q=(q^j-1)/(q-1),\qquad [0]=0.$$
There are $[j]$ lines and $[j]$ hyperplanes in a vector space of dimension $j$. The distance between $X,Y$ is $d-\dim(X\cap Y)$: a single exchange can change that dimension by at most one and successive basis exchanges achieve the asserted distance. Also the general linear group is transitive on pairs of subspaces with fixed intersection dimension, by a basis extension. Thus this graph is connected, distance-regular and of diameter $d$.

A neighbor of $X$ is specified by a hyperplane $H<X$ (the intersection) and then a $d$-space containing $H$ distinct from $X$ (choose a line of the quotient by $H$ other than $X/H$). Hence
$$k=[d]([N-d+1]-1)=q[d][N-d].$$
For vertices $X,Y$ at distance two, with intersection $I$ of dimension $d-2$, any common neighbor $Z$ contains $I$: its hyperplanes $Z\cap X$ and $Z\cap Y$ have intersection of dimension at least $d-2$, which must be $I$. To specify $Z/I$, choose one line in each of the disjoint two-dimensional spaces $X/I$ and $Y/I$ and take their direct sum. Thus
$$\mu=[2]^2.$$
These are the usual classical Grassmann parameters.

## 6.1. Eigenvalue bounds from incidence functions

We include the adjacency eigenvalue derivation for clarity. For each $i$-subspace $T$, let $f_T(X)=1$ when $T\subseteq X$ and zero otherwise, and $U_i$ their real linear span. They form a nested filtration, since for an $(i-1)$-subspace $T$ the sum of $f_{T'}$ over all $i$-subspaces containing $T$ equals $[d-i+1]f_T$. The endpoints are constants and the whole space of functions on the vertices. Let $A_G$ denote the adjacency operator. For $1\le i\le d$,
$$
A_G f_T(X)=
\begin{cases}
 q[d-i][N-d],& T\subseteq X,\\
 [d-i+1],& \dim(T\cap X)=i-1,\\
 0,&\dim(T\cap X)<i-1.
\end{cases}
$$
In the first case choose the hyperplane of $X$ containing $T$, with $[d-i]$ choices, and then the outside line as above. In the second case, for a hyperplane $H<X$ containing $T\cap X$, the only possible neighbor containing $T$ is $H+T$. There are $[d-i+1]$ such hyperplanes, each giving a distinct neighbor. The third case is impossible for an adjacent $d$-space containing $T$.

The sum of $f_W(X)$ over hyperplanes $W<T$ equals $[i]$ in the first case, one in the second, and zero in the third. Accordingly on the quotient $U_i/U_{i-1}$ the adjacency operator acts by the scalar
$$
\begin{aligned}
\eta_i
&=q[d-i][N-d]-[i][d-i+1]\\
&=q^{i+1}[d-i][N-d-i]-[i]
\qquad(1\le i\le d).
\end{aligned}
\tag{12}
$$
For the second equality, use $[N-d]=[i]+q^i[N-d-i]$ and $[d-i+1]=q[d-i]+1$. The constant-space eigenvalue is $\eta_0=k$. These quotient scalars account for all eigenvalues, as in Section 4.1; no multiplicity hypothesis is needed. They strictly decrease with $i$: the positive-product part of (12) decreases since, for positive integers $j,l$, $[j][l]>q[j-1][l-1]$, and the subtracted $[i]$ increases. Consequently $\theta_2\le\eta_1$ and $\theta_{\min}\ge\eta_d=-[d]$. These are bounds in the ordering used in Section 1, rather than an identification of the spectral indices with multiplicities.

## 6.2. Uniform inequalities and even-order examples

We have
$$
\frac{\theta_2}{k} \le \frac{q^2[d-1][N-d-1]-1}{q[d][N-d]}<\frac1q,
$$
because $[j]>q[j-1]$ for $j\ge1$. Also, since $N-d\ge d\ge3$ and $q\ge3$,
$$
\frac{\mu}{k}\le \frac{[2]^2}{q[3]^2}\le\frac{1}{4q}\le\frac1{12},
\qquad
-\frac{\theta_{\min}}k\le\frac{1}{q[N-d]}\le\frac1{39}.
$$
Here $[3]\ge2[2]$ for $q\ge2$, and $q[3]\ge3(1+3+9)=39$. Therefore
$$
\frac{\theta_2+\mu}{k}<\frac13+\frac1{12}<\frac12,\qquad
\frac{\theta_2-\theta_{\min}+2\mu}{k}
 <\frac13+\frac1{39}+\frac16<1.
$$
Both hypotheses of (1) hold. Whenever the order of this Grassmann graph is even, Part 3 applies, yielding optimal even deletion and the conjectured extendability for the full stated Grassmann domain.

In particular $J_q(6,3)$ for all odd prime powers $q\ge3$ has even order. The order is the Gaussian binomial coefficient $\binom{N}{d}_q$, satisfying the recursion
$$
\binom{N}{d}_q
=\binom{N-1}{d-1}_q
+q^d\binom{N-1}{d}_q.
$$
This follows by counting $d$-subspaces containing a fixed line and, for the others, counting their lifts from the quotient by that line (there are $q^d$ lifts for each $d$-subspace of the quotient). For odd $q$, reducing modulo two gives the ordinary binomial recursion with the same initial conditions, so the order has parity $\binom{N}{d}$, even for $(N,d)=(6,3)$. The valency is unbounded with $q$.

These graphs contain triangles: any distinct neighbors sharing a fixed hyperplane $H<X$ are adjacent. The local graph at $X$ is connected, since for a neighbor $Y$ its hyperplane $X\cap Y$ and the line $(X+Y)/X$ specify two clique families. Any pair consisting of a hyperplane of $X$ and a line of the quotient by $X$ arises from a neighbor (take a vector outside $X$ lifting that line and span it with the hyperplane). Two neighbors with the same hyperplane are adjacent, and two distinct neighbors with the same quotient line are adjacent because both are $d$-subspaces of the same $(d+1)$-space. Given two neighbors, one can thus link them through a neighbor having the first hyperplane and the second quotient line. This connectivity rules out a nontrivial Cartesian product, while triangles rule out high-girth and bipartite cases. The Grassmann examples are not new graph constructions but exhibit another unbounded nonproduct, diameter-at-least-three domain of the theorem.

# 7. Exact finite regressions accompanying the proofs

Run the accompanying standalone Python 3 program from this directory:

~~~
python3 -B verify.py
~~~

The program uses only the standard library, exact integer arithmetic and rational comparisons. It tests sign-matrix identities and Taylor parameters for the symplectic examples of dimensions four and six, and checks every partial-section deletion (absent, positive sign, or negative sign independently in each of the six pairs) for the small sign-matrix cover obtained from quadratic residues modulo five. It tests the odd-graph distance formula, degree, pair codegree, short explicit cycles and incidence-operator identities on small examples, together with the exact endpoint and parity inequalities over a finite valency range. For Grassmann graphs it checks the incidence formulas on small explicit finite-field subspace graphs and the spectral and parity calculations on a finite parameter set. The actual deterministic counts and results are in verification.txt. The small test cases include parameters outside the theorem where the checked algebraic identities also hold. These finite checks are **regressions of the constructions and estimates**, not computational enumeration of all matchings or all distance-regular graphs, nor a substitute for the proofs above. In particular they do not establish priority or external peer review.

# References

[1] S. M. Cioabă, J. Koolen and W. Li, *Max-cut and extendability of matchings in distance-regular graphs*, European J. Combin. 62 (2017), 232–244. DOI [10.1016/j.ejc.2017.01.001](https://doi.org/10.1016/j.ejc.2017.01.001); [published author-hosted PDF](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/d/5653/files/2017/02/17EURJC-13xij7c.pdf); [arXiv:1507.06254v2](https://arxiv.org/abs/1507.06254v2). Conjecture 4.1, Section 4, printed p. 243 (use the ceiling in the final version); the cited connectivity, neighborhood and partial matching results are in Section 3.

[2] W. Sun, *p-Factor-Criticality of Vertex-Transitive Graphs with Large Girth*, Ars Combinatoria 127 (2016), 89–100. [Publisher's article and theorem abstract](https://combinatorialpress.com/ars-articles/volume-127-ars-articles/p-factor-criticality-of-vertex-transitive-graphs-with-large-girth/). The displayed large-girth criterion is stated explicitly in the abstract.

[3] F. Romaniello, *Matching extensions and vertex cuts in strongly regular graphs*, [arXiv:2612.29559v1](https://arxiv.org/abs/2612.29559v1), 17 December 2026. The abstract states the full strongly-regular extension and cut results.

[4] Q. Li and W. Zhao, *Matching extendability and factor-criticality of primitive strongly regular graphs*, [arXiv:2612.49565v1](https://arxiv.org/html/2612.49565v1), 31 December 2026, Theorem 1.6 and Section 3. This diameter-two result and its component-counting method are explicit prior inputs.

[5] G. Greaves and H. Zhu, *A proof of Haemers' toughness conjecture*, [arXiv:2605.15738v1](https://arxiv.org/html/2605.15738v1), 15 May 2026, Theorem 1.1. This gives (11).

[6] E. Győri and M. D. Plummer, *The Cartesian product of a k-extendable and an l-extendable graph is (k + l + 1)-extendable*, Discrete Math. 101 (1992), 87–96. DOI [10.1016/0012-365X(92)90593-5](https://doi.org/10.1016/0012-365X%2892%2990593-5). The author-posted article and bibliographic records identify the product bound.

[7] Z. Lin and R. Lin, *Strong matching preclusion for folded hypercubes*, Discrete Appl. Math. 378 (2026), 594–601, DOI [10.1016/j.dam.2025.08.045](https://doi.org/10.1016/j.dam.2025.08.045) (publisher abstract: strong matching preclusion number $n+1$ of $FQ_n$ for even $n\ge4$, under its folded-cube dimension convention). Cited to separate that old family from our scope.

[8] D. E. Taylor, *Regular 2-graphs*, Proc. London Math. Soc. (3) 35 (1977), 257–274. DOI [10.1112/plms/s3-35.2.257](https://doi.org/10.1112/plms/s3-35.2.257). Classical two-graph background for Section 3.

[9] C. Tonesi, *Distance-regular geometries and some group theoretical characterisations of (0,2)-geometries*, doctoral thesis, Ghent University (2005), Section 2.2.3, printed p. 39. [Institutional thesis PDF](https://cage.ugent.be/geometry/Theses/38/brontesi.pdf#page=45). Symplectic regular two-graph background. The needed cover parameters in this note were derived directly.

[10] W. T. Tutte, *The factorization of linear graphs*, J. London Math. Soc. 22 (1947), 107–111. Classical perfect matching criterion used throughout.

