# The balanced bipartite saturation number of $K_{2,5}$

## Abstract

We prove that the unordered saturation number of $K_{2,5}$ in the balanced complete bipartite host is $5n-6$ for all sufficiently large $n$. The upper bound is the previously known Moshkovitz–Shapira construction. For the lower bound we handle minimum degree at most three directly, and use the nice-core reduction of Chakraborti, Chen and Hasabnis for minimum degree at least four. The new argument eliminates all possible near-extremal cores. This settles the $s=2,t=5$ instance of the Moshkovitz–Shapira conjecture (2015), also formulated as Conjecture 1.1 by Chakraborti, Chen and Hasabnis (2021). We make no assertion about $t\ge6$ or general $s,t$.

## 1. Statement and notation

All graphs in this note are finite and simple. A graph $G=(L,R;E)$, with $|L|=|R|=n$, is **$K_{2,5}$-saturated** if it has no $K_{2,5}$ subgraph (in either orientation of the bipartition) and adding any missing cross edge creates a $K_{2,5}$. Let $\operatorname{sat}(K_{n,n},K_{2,5})$ be the minimum possible number of edges.

**Theorem.** There exists an integer $N$ such that for every $n\ge N$,
$$
\operatorname{sat}(K_{n,n},K_{2,5})=5n-6.
$$
One may take $N=\max\{253,N_{\rm core}\}$, where $N_{\rm core}$ is a sufficiently-large-$n$ threshold for the $s=2,t=5$ instance of [CCH, Lemma 3.1]. We do not extract a numerical value for $N_{\rm core}$.

For a vertex $v$, let $N(v)$ and $d(v)$ denote its neighbors and degree, and write $d_T(v)=|N(v)\cap T|$. Two distinct vertices on the same side have at most four common neighbors, because $G$ is $K_{2,5}$-free. For a missing edge $uv$, with $u\in L,v\in R$, saturation is equivalent to the existence of at least one of the following:
- a **row witness**, a vertex $w\in L\setminus\{u\}$ adjacent to $v$ and with $|N(u)\cap N(w)|=4$;
- a **column witness**, a vertex $z\in R\setminus\{v\}$ adjacent to $u$ and with $|N(v)\cap N(z)|=4$.

This follows by considering the two-vertex side of the new $K_{2,5}$. In particular, a witness outside the original two-vertex pair must have at least five neighbors if it is adjacent to the missing endpoint and has four old common neighbors.

The stated theorem is the new case of the formula $(s+t-2)n-\lfloor(s+t-2)^2/4\rfloor$ in [MS, Conjecture 1] and [CCH, Conjecture 1.1]. MS uses the term strong saturation with the forbidden-subgraph condition (Section 1.1); CCH also discusses a distinct convention in Section 6 allowing the initial graph to contain the forbidden graph. We use the forbidden-subgraph condition throughout and do not claim the result under the latter convention.

## 2. Minimum degree at most three

**Lemma 1.** If $n\ge253$ and the minimum degree $\delta$ of $G$ is at most three, then $e(G)\ge5n-6$.

**Proof.** Suppose $e(G)\le5n-7$. The minimum degree is at least one (an isolated vertex cannot gain a copy of $K_{2,5}$ by adding just one edge). Choose $x\in L$ with $d(x)=\delta$, interchanging the sides if needed, and put $A=N(x)\subset R$. For $u\in L$ put
$$
S(u)=N(u)\cap A,\quad V=\{u:S(u)\ne\varnothing\},\quad Z=L\setminus V,\quad p=|Z|.
$$
Set
$$
h=\sum_{u\in V}(|S(u)|-1),\quad
q=\sum_{y\in R\setminus A}(d_V(y)-4),\quad
r=\sum_{u\in Z}(d(u)-\delta).
$$
For each $y\in R\setminus A$, the nonedge $xy$ cannot have a row witness, since $d(x)\le3$. Its column witness is some $a\in A$, so $y$ has at least four neighbors sharing a neighbor $a$ in $A$. In particular $d_V(y)\ge4$. Thus $h\ge\delta-1$ (from $x$), and $q,r\ge0$. The three disjoint edge types, into $A$, from $V$ into $R\setminus A$, and from $Z$, give
$$
e(G)=(n-p)+h+4(n-\delta)+q+\delta p+r
=5n-4\delta+h+(\delta-1)p+q+r. \tag{1}
$$
This is the edge-counting mechanism of [CCH, Proposition 2.1], with its slack retained.

Call $u\in V$ ordinary if $|S(u)|=1$ and multiple otherwise. Its unique member of $S(u)$ is its **label** when ordinary. Call $y\in R\setminus A$ good if $d_V(y)=4$ and $d_Z(y)=0$. A good vertex has degree four and all its neighbors have a shared member of $A$, by the column-witness argument for $xy$. Thus if a good vertex is adjacent to an ordinary vertex, every neighbor of that good vertex has the ordinary vertex's label in its set $S$.

If $\delta=1$, (1) already contradicts our assumption. If $\delta=2$, (1) forces $h=1$ and $p=q=r=0$. The only multiple vertex is $x$, and every exterior vertex is good. Take any ordinary $u\ne x$ with label $a_i$ and let $a_j$ be the other vertex of $A$. Consider the missing $u a_j$. Its column witness cannot be $a_i$, since the common neighborhood of $a_i,a_j$ is $\{x\}$; nor can it be an exterior good vertex containing $u$, since its degree is four and $u\notin N(a_j)$. A row witness cannot be $x$ (degree two), nor any ordinary vertex of label $a_j$: such a vertex shares no $A$-neighbor with $u$, and cannot share a good exterior neighbor. This contradicts saturation.

It remains to take $\delta=3$, so $A=\{a_1,a_2,a_3\}$, and (1) implies
$$
h+2p+q+r\le5. \tag{2}
$$

### 2.1. No other triple

Assume $x$ is the only vertex whose set $S$ has size three. There are at most three other multiple vertices, each with $|S|=2$, because $h\ge2$ and (2). Also $p\le1$.

The number $b$ of exterior vertices that are not good is at most $q+3p+r\le4$; their sum of degrees is at most $4b+q+3p+r\le20$. The last inequalities follow from (2), $h\ge2$ and $p\le1$. A good exterior vertex having at least two multiple neighbors must have two of the at most three multiple vertices other than $x$, because $x$ has no exterior neighbor. Each pair of such vertices has at most four common neighbors. Thus there are at most $4\binom32=12$ good exterior vertices of this kind, of total degree at most 48.

Call an ordinary vertex typical if it avoids both sets of exterior vertices just described. Excluding at most 68 vertices incident with those sets and at most five nonordinary vertices (the multiple vertices and $Z$), there are at least $n-73$ typical vertices.

For a typical $u$ labeled $a_i$, the nonedge $u a_j$, $j\ne i$, can have a column witness only if $a_i,a_j$ have four common neighbors: every exterior neighbor of $u$ is good and hence, having degree four and containing $u\notin N(a_j)$, cannot be a column witness. A row witness for $u a_j$ must be a double with labels $a_i,a_j$. Indeed $x$ has degree three, and the row witness must share an exterior good neighbor of $u$ (at most one common neighbor lies in $A$); such a good neighbor forces the label $a_i$ to belong to the row witness's set $S$. The row witness is adjacent to $a_j$, so it must be the specified double. It shares at least three exterior neighbors with $u$.

If some pair of $A$ has four common neighbors, those must be $x$ and all three other multiple vertices, and these doubles all have exactly that pair of labels. For every label $a_i$, there exists a different $a_j$ for which $a_i,a_j$ have fewer than four common neighbors and no double has both labels. This makes $u a_j$ impossible to saturate for a typical $u$, and typical vertices exist.

Otherwise no pair of $A$ has four common neighbors. Both missing edges from $u$ to the other two $A$-vertices require distinct double row witnesses. The two sets of at least three exterior common neighbors with the respective doubles are disjoint: otherwise a typical $u$ has a good neighbor with two multiple neighbors. Hence $d(u)\ge7$ for at least $n-73$ vertices of $L$. But
$$
e(G)\ge7(n-73)>5n-7 \qquad(n\ge253),
$$
a contradiction.

### 2.2. A second triple

Now there is another vertex $w\ne x$ with $S(w)=A$. Equation (2) implies $p=0$; either $h=5$ and there is exactly one double $d$ besides $x,w$ and $q=0$, or $h=4$ and there is no double and $q\le1$.

If $h=5$, every exterior vertex is good. For an ordinary $u$ with label $a_i$, choose another $a_j$ such that the double $d$ does not contain both $a_i,a_j$. Such a choice exists. Each pair of $A$ has at most three common neighbors. The column-witness obstruction from Section 2.1 applies, and any row witness other than $w$ is excluded: it cannot be $x$ (degree three) or an ordinary vertex of a different label, and $d$ does not have the required labels. Hence $w$ shares at least three exterior neighbors with each ordinary $u$.

There are $n-3$ ordinary vertices and $n-3$ exterior vertices, each of degree four. Each exterior vertex adjacent to $w$ can have at most three ordinary neighbors. Equality in this capacity count forces every exterior vertex to be adjacent to $w$ and to three ordinary vertices; no exterior vertex can be adjacent to $d$. But $d$ has only two neighbors in $A$, contradicting minimum degree three.

If $h=4$, at most one exterior vertex $y_*$ is not good; if it exists it has degree five. The only multiple vertices are $x,w$, and every pair of $A$ has common neighborhood exactly $\{x,w\}$. For an ordinary $u$ labeled $a_i$, write $a_j,a_k$ for the other two vertices of $A$. At least one of the nonedges $u a_j,u a_k$ lacks a column witness. The only candidate not already excluded is $y_*$; if adjacent to $u$, it cannot have four common neighbors with both $a_j$ and $a_k$, as then all of its four neighbors other than $u$ would belong to $\{x,w\}$. For a missing edge without a column witness, $x$ cannot be a row witness and another ordinary vertex of the destination label can share at most $y_*$ with $u$. Thus $w$ is a row witness and every one of the $n-2$ ordinary vertices has at least three exterior neighbors adjacent to $w$. The capacity for these incidences is at most $3(n-3)$ when $q=0$, and at most $3(n-4)+4$ when $q=1$. Both are strictly less than $3(n-2)$. This finishes Lemma 1. $\square$

## 3. The nice core at high minimum degree

Suppose now that the minimum degree is at least four, $n\ge N_{\rm core}$, and nevertheless $e(G)\le5n-7$. We use the existing [CCH, Lemma 3.1], whose hypotheses are $n$ sufficiently large, minimum degree at least $t-1$, and
$$
e(G)\le(s+t-2)n-(s-1)(t-1).
$$
Here the last upper bound is $5n-4$. The lemma says that either there is a nice core or the graph is in the family $\mathcal F_{2,5}^n$, which has exactly $5n-4$ edges. The latter is incompatible with the assumed edge count.

Consequently there are $A\subset L,A'\subset R$, $|A|=|A'|=4$, and anchors $a_0\in A,b_0\in A'$, with
$$
N(a_0)=A',\qquad N(b_0)=A,
$$
such that the induced core contains a $K_{2,4}$. Orient the bipartition so that at least two rows of the core are full, one of them necessarily $a_0$. A full core row (column) means adjacent to all four vertices of the opposite core part, not necessarily to all vertices of the whole graph. Write $X=L\setminus A,Y=R\setminus A'$ and $e_0=e(A,A')$; in particular $e_0\ge10$.

We recall the partition used in [CCH, Section 4, Claim 4.8]. Let $B\subset X$ consist of exterior rows with at least one neighbor in $A'$, and put $C=X\setminus B$. Let $B_1\subset B$ consist of those with at least four neighbors in $A'\cup B'$, where $B'\subset Y$ is defined by having at least one neighbor in $A$, $C'=Y\setminus B'$; let $B_2=B\setminus B_1$. Define $B_1',B_2'$ in the reflected way. Split $C$ into $C_1$ (at least one neighbor outside $B_2'$) and $C_2$ (all neighbors in $B_2'$); define $C_1',C_2'$ symmetrically.

Here are the needed consequences, including their short specialization to the present parameters:
1. Every $x\in C$ has at least four neighbors in $B'$, and every $y\in C'$ has at least four neighbors in $B$. For $x\in C$, consider the missing $xb_0$. A column witness would need to be adjacent to all four members of $A=N(b_0)$, including $a_0$, hence would be in $A'$, which contains no neighbor of $x$. A row witness must be in $A$; the four old common neighbors are therefore outside $A'$ and each belongs to $B'$. The mirror argument proves the other assertion. This is [CCH, Observation 4.2].
2. There cannot be vertices $x\in C_2,y\in C_2'$ simultaneously. Such vertices are nonadjacent since their neighbors lie in $B_2',B_2$, respectively. Any row witness belongs to $B_2$ and would need four neighbors in $N(x)\subset B_2'\subset B'$, violating the definition of $B_2$; a column witness is impossible by reflection. This is the indicated specialization of [CCH, Observation 4.3].

If $C_2=\varnothing$, disjoint edge counting gives the following **identity**, not just a lower bound:
$$
e(G)=5(n-4)+e_0+D, \tag{3}
$$
where
$$
\begin{aligned}
D={}&\sum_{y\in B_1'\cup C'}(d_{A\cup B}(y)-4)
+\sum_{y\in B_2'}(d(y)-4)\\
&+\sum_{x\in B}(d_{A'}(x)-1)
+\sum_{x\in C}(d_{R\setminus B_2'}(x)-1).
\end{aligned}
$$
To see this, the first two sums, plus $4|Y|$, count all edges into $Y$ except those from $C$ to $B_1'\cup C'$; the last two sums, plus $|X|$, count these excluded edges together with all edges from $X$ into $A'$. Indeed $C$ has no neighbors in $A'$. The $A,A'$ edges contribute $e_0$. All summands in $D$ are nonnegative by the definitions, observation 1 and minimum degree four. If $C_2'=\varnothing$, we also have the reflected identity with reflected slack. At least one orientation is always available by observation 2. In either orientation it gives the same value $D=e(G)-5(n-4)-e_0$. Hence
$$
10\le e_0\le13,\qquad 0\le D\le13-e_0. \tag{4}
$$
The inequality underlying (3) is [CCH, Claim 4.8]; retaining the exact slack is useful here.

Let $c$ be the number of full columns of the core, including $b_0$. There are at least two full rows (including $a_0$). Three full columns together with two full rows would give at least $14$ core edges, which (4) excludes. Thus $c=1$ or $2$. We eliminate them in turn.

## 4. Exactly one full core column

Suppose $c=1$, so $b_0$ is the only full core column. For **every** $u\in X$, saturating the nonedge $ub_0$ requires a row witness $f(u)\in A\setminus\{a_0\}$. Indeed a column witness would need to be adjacent to all of $A=N(b_0)$ and so, by adjacency to $a_0$, would be another full core column. Also $a_0$ cannot itself be a row witness since $u$ has no adjacency to $b_0$ and $N(a_0)=A'$. Every such row witness shares four neighbors in $A'\cup B'$ with $u$, where $B',C'$ retain the preceding definitions. Therefore $d_{A'\cup B'}(u)\ge4$.

In this case another disjoint edge count gives
$$
e(G)=5(n-4)+e_0+3|C'|+S, \tag{5}
$$
where
$$
S=\sum_{u\in X}(d_{A'\cup B'}(u)-4)
+\sum_{y\in B'}(d_A(y)-1)
+\sum_{y\in C'}(d(y)-4).
$$
The summands are nonnegative. To derive (5), count $e_0$, the edges from $X$ to $A'\cup B'$, from $A$ to $B'$, and all edges into $C'$, with no overlap. Thus
$$
3|C'|+S\le13-e_0\le3. \tag{6}
$$
Call $u\in X$ normal when $d_{A'\cup B'}(u)=4$; then all these four neighbors lie in $N(f(u))$ for some row witness $f(u)$, which we call a template. Call $y\in B'$ single-labeled when $d_A(y)=1$, with that unique core neighbor its label. Whenever a normal row is adjacent to a single-labeled exterior column, its template must be the label of that column.

### 4.1. A core row of core degree one

Suppose a core row $a$ has $N_{A'}(a)=\{b_0\}$. By minimum degree four it has at least three exterior neighbors. Any such exterior column $y$ belongs to $B'$. We claim it cannot be single-labeled, with label $a$.

In fact, for a single-labeled $y$ of this kind, saturating $a_0y$ cannot use a row witness, since the only core row adjacent to $y$ is $a$, which has just one common neighbor with $a_0$. A column witness must be in $A'=N(a_0)$. The column $b_0$, whose neighbors are exactly $A$, shares only $a$ with $y$. Any other $b\in A'$ is not adjacent to $a$, and is not adjacent to any normal exterior row that neighbors $y$: all such rows have template $a$ and no neighbors in $A'$, since $b_0$ cannot neighbor an exterior vertex. There are at most three nonnormal rows by (6). Hence no such $b$ has four common neighbors with $y$, contrary to saturation.

Every one of the at least three exterior neighbors of $a$ therefore contributes at least one to the middle sum in $S$. If $e_0\ge11$, this contradicts (6). When $e_0=10$, exactly two rows of the core are full, and the other two have core degree one. Each of the latter needs at least three exterior neighbors. The budget $S\le3$ forces their sets of exterior neighbors to be the same three columns, each adjacent in $A$ to precisely those two low rows. Moreover $C'=\varnothing$, all exterior rows are normal, and all the budget is used in the middle sum. For such a column $y$, neither of its two core neighbors can be a row witness for $a_0y$. Each exterior row neighboring $y$ has a template among those two low rows, and so has no neighbors in $A'$. The column $b_0$ shares only the two core neighbors with $y$, and the other columns of $A'$ share none. There is no column witness either. This eliminates all cases of core degree one.

### 4.2. The other possibilities

With no core degree one and $e_0\le13$, there are exactly two full rows $a_0,w$, and two other rows $a,b$. Their sets of neighbors in $A'\setminus\{b_0\}$ are nonempty and disjoint, since $b_0$ is the only full column. Denote these sets by $P,Q$, respectively. If $e_0=12$, $|P|=|Q|=1$; if $e_0=13$, one of the two sizes is one and the other is two. In both cases $C'=\varnothing$ by (6), and $S\le1$. Thus either all exterior columns are single-labeled and at most one exterior row is nonnormal (of degree five), or there is exactly one exterior column $z$ with two core neighbors and every exterior row is normal (of degree four). The latter possibility occurs only at $e_0=12$.

There exist single-labeled exterior columns $y_a,y_b$ with labels $a,b$, respectively. For $e_0=13$ the budget is zero, and each nonfull row needs at least one exterior neighbor. For $e_0=12$ each of $a,b$ has core degree two, so needs at least two exterior neighbors, at most one of which is not single-labeled.

Consider $a_0 y_a$. Its row witness cannot be $a$, which is not full; it therefore needs a column witness in $A'$. This column witness must lie in $P$: $b_0$ has just one common neighbor with $y_a$, and any column other than $b_0$ outside $P$ has no common neighbor with $y_a$ in $A$ or among normal exterior rows, since each normal row adjacent to $y_a$ has template $a$. There is at most one other exterior row. Four common neighbors with the column witness in $P$ require at least three exterior neighbors of $y_a$, of whom at least two are normal. Choose one such normal neighbor $u_a$, with template $a$. Likewise choose a normal neighbor $u_b$ of $y_b$, with template $b$. These rows have degree four.

First suppose all exterior columns are single-labeled. Every normal exterior row has at least one exterior neighbor (it cannot be adjacent to $b_0$), so its template is uniquely determined by the label of any such neighbor. For the missing $u_a y_b$, a row witness in $A$ could only be $b$, which does not neighbor $y_a$; an exterior row witness needs degree at least five since it must contain all four neighbors of $u_a$ and also $y_b$. A column witness in $N(u_a)$ is either a member of $P$, or an exterior column labeled $a$. Neither kind has a common neighbor with $y_b$ in $A$ or among normal rows: the core label of $y_b$ is $b$, its normal exterior neighbors have template $b$, and $P,Q$ and the exterior columns of the distinct labels are disjoint. At most the single nonnormal row is a common neighbor. Thus only a nonnormal exterior row could be a row witness. The symmetric missing edge $u_b y_a$ likewise requires such a row witness. It would have to contain four neighbors of $u_a$ and four of $u_b$. These sets are disjoint, since $N(a)\cap N(b)=\{b_0\}$ and the exterior rows are not adjacent to $b_0$. There is at most one nonnormal row and its degree is at most five. This is impossible (also when no nonnormal row exists).

It remains to consider the one column $z$ with two core neighbors. Here $P=\{c_1\}$, $Q=\{c_2\}$ with $c_1\ne c_2$, and write $c_3$ for the remaining member of $A'\setminus\{b_0,c_1,c_2\}$. Every exterior row has degree four. The missing $u_a y_b$, with $u_a$ adjacent to $y_a$, has no row witness (an exterior row witness needs degree five; the sole possible core row partner $b$ lacks $y_a$). The previous column-witness argument excludes every candidate except $z$. Therefore $u_a$ neighbors $z$, so $a$ is a core neighbor of $z$. Also $b$ is a core neighbor of $z$, since otherwise $z$ has no common neighbor with $y_b$: every exterior neighbor of $y_b$ has template $b$, and $b$ itself is the only core neighbor of $y_b$. Consequently
$$
N_A(z)=\{a,b\}.
$$

Every exterior row now has a single-labeled exterior neighbor. Otherwise it either has no exterior neighbor (at most three core neighbors would then be available), or its only exterior neighbor is $z$; in that event its template is $a$ or $b$, and it has at most one possible other neighbor in $A'$, also contradicting degree four. Partition $X$ by the uniquely determined templates $a,b,w$, denoting the classes by $U_a,U_b,U_w$.

For every $u\in U_a$, the same saturation argument for $u y_b$ forces adjacency to $z$: $u$ has a single-labeled exterior neighbor with label $a$, and none of its other possible neighbors can be a column witness. Symmetrically every member of $U_b$ neighbors $z$. Now $u\in U_a$ is not adjacent to $c_3$. A row witness for $uc_3$ cannot be exterior because all exterior rows have degree four. It cannot be a core row because the only core rows adjacent to $c_3$ are $a_0,w$, which cannot share the single-labeled $a$-neighbor of $u$. A column witness cannot be a single-labeled exterior neighbor of $u$, since that column and all its exterior neighbors have label/template $a$, none adjacent to $c_3$; nor can it be $z$, since the templates of all its exterior neighbors are $a,b$, and its two core neighbors are $a,b$, none adjacent to $c_3$. The only remaining possible column witness is the core neighbor $c_1$. Thus every member of $U_a$ is adjacent to $c_1$, and symmetrically every member of $U_b$ is adjacent to $c_2$. By the codegree bound for $z,c_1$, which already have the core neighbor $a$, we have $|U_a|\le3$; similarly $|U_b|\le3$.

Finally every $u\in U_w$ is nonadjacent to $y_a$ and $y_b$. For $u y_a$ there is no row witness (the core partner $a$ lacks the single-labeled exterior $w$-neighbor of $u$, and exterior rows have degree four). No single-labeled exterior $w$-neighbor of $u$ has a common neighbor with $y_a$, and $z$ is not in $N(w)$, hence not in $N(u)$. A core column witness must be $c_1$, since $b_0\notin N(u)$ and among the other columns only $c_1$ can have common neighbors with $y_a$. The analogous argument for $u y_b$ forces adjacency to $c_2$. Since $c_1,c_2$ have the two full core rows $a_0,w$ as common neighbors, $|U_w|\le2$. We obtain
$$
n=4+|U_a|+|U_b|+|U_w|\le12,
$$
contrary to $n\ge253$. This completes the case $c=1$.

## 5. Exactly two full core columns

Suppose $c=2$. Now precisely two core rows are full; otherwise there are at least 14 core edges. Denote the full rows by $a_0,a_1$, the full columns by $b_0,b_1$, the remaining rows by $a_2,a_3$ and the remaining columns by $b_2,b_3$. The forced full rows and columns supply 12 edges; by (4), either $e_0=12$ (all four edges in the remaining two-by-two block are absent) or $e_0=13$ (exactly three of them are absent). In the first case $D\le1$; in the second $D=0$. We can interchange the sides, preserving the form of this core, to arrange $C_2=\varnothing$.

Every row $v\in B_2$ must be adjacent to $b_1$: otherwise saturation of $vb_0$ cannot use a column witness, since $b_1$ is the only possible other column adjacent to all of $A$. A row witness would be in $A$, with four old common neighbors in $A'\cup B'$, contrary to $v\in B_2$. In particular every row of $B$ which has just one core neighbor in $\{b_2,b_3\}$ (and no other core neighbor) lies in $B_1$.

### 5.1. Both exceptional parts are empty

We prove $C_2'=\varnothing$. If $y\in C_2'$, then $N(y)\subset B_2\subset N(b_1)$. Since $y\ne b_1$, the codegree bound and minimum degree four give $d(y)=4$.

By (3), at most one vertex of $B$ has more than one core neighbor, and when such a vertex exists it has precisely two, since $D\le1$. Choose a vertex $x\in B$ with its sole core neighbor $b_j\in\{b_2,b_3\}$, such that no vertex of $B_2$ neighbors $b_j$. This is possible as follows. If $e_0=13$, $D=0$, every $B$-vertex has exactly one core neighbor, and at least one of the deficient columns (the one with core degree two) has exterior neighbors. If $e_0=12$, each of $b_2,b_3$ needs at least two exterior neighbors. Any uniquely multiple-core vertex in $B_2$ is adjacent to $b_1$ and can be adjacent to at most one of $b_2,b_3$. Avoid that column if necessary; at most one exterior neighbor of the other column is multiple-core, so a singly labeled $x$ exists. In all cases $x\in B_1$, so $xy$ is missing.

Suppose first $xy$ has a row witness $v\in N(y)\subset B_2$. The core neighborhoods of $v$ and $x$ are disjoint; $v$ has at least one core neighbor and at most three neighbors in $A'\cup B'$. Thus at most two of their common neighbors are in $A'\cup B'$. They must share at least two columns $q\in C'$. Every $q\in C'$ has at least four neighbors in $B$ sharing some core column (by the witness argument in observation 1). If $q$ neighbors both $x$ and $v$, these two $B$-vertices have disjoint core neighborhoods, so $q$ must have at least five neighbors in $B$. Each such $q$ charges at least one to the first sum of $D$ in (3). Two distinct such columns contradict $D\le1$.

Suppose instead $xy$ has a column witness $q\in N(x)$. Because $d(y)=4$, it must be adjacent to all four members of $N(y)\subset B_2$. If $q\in A'$, it is $b_j$, where by choice no $B_2$-vertex is adjacent. If $q\in B'$, then $q,b_1$ would have five common neighbors: the four members of $N(y)$ and a core row neighbor of $q$ (since $b_1$ is full). Thus $q\in C'$. It is adjacent to $x\in B_1$ and the four distinct $B_2$-neighbors of $y$; hence $d_B(q)\ge5$, charging at least one to $D$.

If $D=0$ this is impossible. If $D=1$, then $e_0=12$, every $B$-vertex has exactly one core neighbor, and there is a unique column $q\in C'$ with $d_B(q)>4$, necessarily with exactly five $B$-neighbors. It has only one neighbor in $B_1$, namely $x$, among those five. But there are at least four distinct exterior rows with sole labels in $\{b_2,b_3\}$, because each deficient column needs at least two. Choose another such $x'$ not adjacent to $q$. For the missing $x'y$, the preceding row-witness exclusion applies again (all $B_2$-vertices now have only core neighbor $b_1$); and any possible column witness would have to be the unique $q$, which is not adjacent to $x'$. This contradicts saturation. We have shown $C_2'=C_2=\varnothing$.

Both the identity (3) and its reflected version are now available with the same $D$. In particular, the sum of extra core neighbors of exterior rows in $B$ is at most $D$, and that of exterior columns in $B'$ is also at most $D$. In the reflected identity, the sum of $d_{A'\cup B'}(v)-4$ over $v\in B_1$, as well as the sum of $d(v)-4$ over $v\in B_2$, is at most $D$; the analogous column bounds hold in (3).

### 5.2. The missing core edges

If $e_0=13$, then $D=0$, and no exterior row or column has more than one core neighbor. Consider any missing core edge $ab$ (row $a\in A$, column $b\in A'$). A row witness in the core would share at most three core neighbors with $a$ (which is missing $b$), and could have no common exterior neighbor with $a$ because those are single-core-labeled. An exterior row witness $v$ would have four old common neighbors with $a$, all in $A'\cup B'$, and additionally neighbor $b$, which is not a neighbor of $a$. Thus $v\in B_1$ and $d_{A'\cup B'}(v)\ge5$, contradicting zero slack. By reflection a column witness is impossible too.

If $e_0=12$, all four edges between $\{a_2,a_3\}$ and $\{b_2,b_3\}$ are missing. For any one of these edges, a core row witness can share at most two core neighbors with that deficient row; it needs at least two common neighbors in $B'$, each with two core row neighbors. This contradicts the bound $D\le1$ on the sum of extra core neighbors of exterior columns.

An exterior row witness $v$ for any one of these edges must have at least five neighbors in $A'\cup B'$, by the same four-common-neighbors-plus-missing-endpoint count. If any such witness exists, the reflected slack identity implies it is a unique vertex $v\in B_1$ with $d_{A'\cup B'}(v)=5$. It cannot witness both missing edges in the same deficient row $a_i$: four old common neighbors and two endpoints missing from $N(a_i)$ would require six counted neighbors. Nor can it witness a missing edge in each of the two deficient rows. The corresponding two four-element sets of old common neighbors inside its five counted neighbors would intersect in at least three vertices. Of these, at most one can be inside $A'$, since both deficient rows have core neighborhood $\{b_0,b_1\}$ and the anchor $b_0$ has no exterior row neighbor. At least two exterior columns in the intersection would be adjacent to both deficient rows, again contradicting the bound $D\le1$ on their extra core neighbors.

It follows that at most one of the four missing core edges has a row witness, and by symmetry at most one has a column witness. Saturation of all four is impossible. This eliminates $c=2$.

Together, Sections 3–5 prove the required lower bound for minimum degree at least four when $n\ge N_{\rm core}$. Lemma 1 proves the lower bound in the other cases.

## 6. The known upper bound

For completeness we give a specialization of the construction in [MS, Section 4] and [GKS, Section 3]. Let $n\ge5$. Choose two core vertices on each side, denoted $a,a'$ and $b,b'$, and put in the complete two-by-two core. On the remaining $n-2$ vertices of each side choose a simple 3-regular bipartite graph (for example, cyclic shifts $0,1,2$ on indices modulo $n-2$). Connect $a$ to every exterior column, and $b$ to every exterior row. Then the number of edges is
$$
4+2(n-2)+3(n-2)=5n-6.
$$
Any pair of vertices on the same side has at most four common neighbors: the two core vertices share just two opposite core vertices; an exterior vertex has degree four; and these facts cover every pair. Thus this graph is $K_{2,5}$-free.

For any missing edge incident with an exterior row, that row has four old neighbors and the full row $a$ is adjacent to every column, so adding the missing edge creates a $K_{2,5}$ with the exterior row and $a$ as its two-vertex side. Any remaining missing edge is incident with an exterior column and is handled by the full column $b$ in the same way. This gives the matching upper bound and proves the theorem. $\square$

## 7. Literature and scope

- **[MS]** G. Moshkovitz and A. Shapira, *Exact bounds for some hypergraph saturation problems*, Journal of Combinatorial Theory, Series B **111** (2015), 242–248, [DOI 10.1016/j.jctb.2014.08.004](https://doi.org/10.1016/j.jctb.2014.08.004), [arXiv:1209.3598v2](https://arxiv.org/abs/1209.3598v2), Section 4, Conjecture 1. The preprint states the precise unordered strong-saturation formula, equal to the ordered formula minus $\lfloor(t-s)^2/4\rfloor$. Section 1.1 requires the initial graph to be forbidden-subgraph-free.
- **[GKS]** W. Gan, D. Korándi and B. Sudakov, *$K_{s,t}$-saturated bipartite graphs*, European Journal of Combinatorics **45** (2015), 12–20, [arXiv:1402.2471v3](https://arxiv.org/abs/1402.2471v3). The authors proved the leading-term lower bound for general $s,t$, the $K_{2,3}$ case, and supplied extremal constructions.
- **[CCH]** D. Chakraborti, D. Q. Chen and M. Hasabnis, *Minimizing the number of edges in $K_{s,t}$-saturated bipartite graphs*, SIAM Journal on Discrete Mathematics **35** (2021), [DOI 10.1137/20M1368835](https://doi.org/10.1137/20M1368835), [arXiv:2009.07651v2](https://arxiv.org/abs/2009.07651v2). Conjecture 1.1 is the target formula. Theorem 1.2 covers $s=t-1$; Theorem 1.3 gives the general lower bound $(s+t-2)n-(t-1)(t-2)-\lfloor(s-1)^2/4\rfloor$, which is $5n-12$ at $s=2,t=5$. Proposition 5.1 covers $K_{2,4}$. Section 6 explicitly suggests investigating $K_{2,t}$ saturation. We use the genuine Lemma 3.1 as an external proved result; the edge-counting and partitions are based on Proposition 2.1 and Section 4. The new arguments are the slack-driven eliminations in Lemma 1 and Sections 4–5.
- Y. Xu, Z. He and M. Lu, *Partite saturation number of cycles*, Discrete Mathematics **349** (2026), 114802, [article](https://www.sciencedirect.com/science/article/abs/pii/S0012365X25004108). This related work cites the Moshkovitz–Shapira conjecture but treats cycle saturation, not this missing biclique case. The citation is only a status cross-check.

As of our search on 31 December 2026, targeted public literature, GitHub code/commit/issue, and Diderot/Hexagon searches did not locate a prior proof of this $K_{2,5}$ case. This is a bounded search result, not a proof of priority. No new claim is made about the old upper construction or nice-core reduction, and we do not extend the lower bound to the convention that permits copies of $K_{2,5}$ initially. This note was generated and checked by an AI research group under project direction. Internal checking does not constitute human peer review or formal journal publication.

The companion Python file independently checks finite combinatorial and arithmetic details in the proof, including all possible four-by-four core profiles under the necessary hypotheses and the old explicit upper construction. These checks are regression tests, not inputs to the proof. The proof does not rely on a finite enumeration of possible large graphs.

