# A square-root upper bound for the remaining local rainbow graph

## Statement and scope

For a finite simple graph $H$, let $g(n,H)$ denote the local rainbow coloring number in the sense of Alon and Ben-Eliezer. For every vertex $v$ of the complete graph $K_n$, choose an edge coloring $f_v:E(K_n)\to[k]$. These colorings need not be proper. The collection is local for $H$ if, for every copy $T$ of $H$ in $K_n$, some vertex $v\in V(T)$ has the property that the values $f_v(e)$, $e\in E(T)$, are pairwise distinct. Copies need not be induced. The number $g(n,H)$ is the least positive integer $k$ permitting such a collection.

We use $P_\ell$ for the path of $\ell$ **edges**. Set $H_0=P_3\sqcup P_1$, which has six distinct vertices and four edges. We label its vertices $a,b,c,d,e,f$, and its edges $ab,bc,cd,ef$.

**Theorem.** For all positive integers $n$,
$$
g(n,H_0)=O(\sqrt n).
\tag{1}
$$
The constant is absolute. The same upper bound holds for $H_0$ together with any number of isolated vertices, with no increase in the constant.

This is a partial result for Problem 1.3 (specifically its remaining case identified in Section 5) of Barnabás Janzer and Oliver Janzer, *On locally rainbow colourings*, Journal of Combinatorial Theory, Series B 169 (2024), 134–149, [DOI 10.1016/j.jctb.2024.06.003](https://doi.org/10.1016/j.jctb.2024.06.003). We refer to the numbering and pages of their [arXiv:2304.12260v1](https://arxiv.org/pdf/2304.12260v1). Their Definition 1.2 and Problem 1.3 (p. 2) give the formulation above. Theorem 1.10 (p. 3) classifies all graphs for the property $g(n,H)=\Omega(n^{b(H)})$ for some $b(H)>0$, except for $H_0$ and its isolated-vertex extensions. The remaining question is explicitly stated in Section 5 (p. 11).

The general upper bound in Alon–Ben-Eliezer, Theorem 1.3, is $O(r^4 n^{1-2/r})$ for a fixed graph with $r$ vertices (quoted as Theorem 1.5 in Janzer–Janzer). For $H_0$, this gives $O(n^{2/3})$. Thus (1) improves the exponent of this upper bound from $2/3$ to $1/2$. The original bounded-versus-unbounded classification of Alon–Ben-Eliezer implies that $g(n,H_0)$ is unbounded. We do **not** determine whether $g(n,H_0)$ grows polynomially, that is, whether it has a lower bound $\Omega(n^b)$ for a fixed $b>0$. We also do not prove $g(n,H_0)=n^{o(1)}$. The new upper bound does not complete the classification.

The proof uses a finite-field distance table for incident edges and a two-bit local profile for nonincident edges. A bad copy can be specified by one collision at each of its six vertices. Classifying such specifications according to the number of collisions between two incident edges yields sharper dependency counts for the asymmetric Lovász local lemma.

## 1. The distance table

For $n\geq1$, take the least odd positive integer $j$ such that $q=3^j\geq\sqrt n$. Then $q<9\sqrt n$ (this also holds when $j=1$), so we may identify the vertices of $K_n$ with distinct points of the two-dimensional affine space $\mathbb F_q^2$ over the finite field of order $q$.

Write
$$
N(x)=x_1^2+x_2^2\qquad(x=(x_1,x_2)\in\mathbb F_q^2)
$$
and, for distinct vertices $z,u$, put
$$
I_z(u)=N(u-z).
\tag{2}
$$
The table is symmetric, although the argument will use its row notation. Because $q\equiv3\pmod 4$, $-1$ is not a square in $\mathbb F_q$: if a square root existed, the multiplicative group would have an element of order four, whereas its order is $q-1\equiv2\pmod4$. Hence $N(h)\ne0$ for every nonzero $h\in\mathbb F_q^2$.

We will use the following three bounds, valid also on the subset of $n$ chosen points. The distinguished vertices in them are fixed; only $x$ is free, and expressions involving $I_x(x)$ are never needed.

- **(A) A row color class:** for a fixed $z$ and field element $t$,
$$
|\{x\ne z:I_z(x)=t\}|\le 2q.
\tag{3}
$$
Indeed, the equation is quadratic with leading coefficient one in the second coordinate for each value of the first coordinate.
- **(B) An equality with moving center:** for distinct fixed points $p,r$,
$$
|\{x\notin\{p,r\}:I_x(p)=I_x(r)\}|\le q.
\tag{4}
$$
Expanding the equality gives a nonzero affine linear equation in $x$, because the characteristic is three and $p\ne r$. Its full affine line has $q$ points.
- **(C) A row class together with a moving-center equality:** for $z\ne w$ and $p\ne r$,
$$
|\{x\notin\{z,p,r\}:I_z(x)=I_z(w),\ I_x(p)=I_x(r)\}|\le 2.
\tag{5}
$$
By (B) the second equation defines an affine line. Parameterize it as $x=x_0+t h$, with $h\ne0$ and $t\in\mathbb F_q$. Substitution in the first equation gives a quadratic in $t$ whose leading coefficient is $N(h)\ne0$. Thus it has at most two roots. We do not require the four fixed points of (C) to be pairwise different, beyond the inequalities stated.

For notational convenience set
$$
D=2q,\qquad Q=2.
\tag{6}
$$
Both (A) and (B) have upper bound $D$, and (C) has upper bound $Q$. In particular, $D<18\sqrt n$ and $Q=2$.

## 2. The random local coloring and specified collisions

Fix a total ordering of the $n$ vertices. Independently for every vertex $v$ and every unordered edge $xy$ with $v\notin\{x,y\}$ choose a uniform random variable $R_v(xy)$ in $[k]$, where $k$ will be chosen below. For each such edge write its endpoints in the fixed order $x<y$, and define the deterministic two-bit profile
$$
M_v(xy)=
\bigl(\mathbf 1\{I_x(v)=I_x(y)\},
      \mathbf 1\{I_y(v)=I_y(x)\}\bigr).
\tag{7}
$$
Define the coloring at $v$ by
$$
f_v(uv)=(0,I_v(u))\quad(u\ne v),\qquad
f_v(xy)=(1,M_v(xy),R_v(xy))\quad(v\notin\{x,y\}).
\tag{8}
$$
The incident and nonincident palettes are disjoint, and the total number of colors is at most $q+4k$.

Consider an injective embedding of the labeled graph $H_0$ into $K_n$. When we discuss a copy, the symbols $a,b,c,d,e,f$ denote its images. If it is not local-rainbow for our collection, then at every vertex of the copy one can select a pair of distinct edges of the copy with the same color at that vertex. Call a specification of these six selected pairs a collision pattern. We form a bad event for the embedding and pattern; impossible patterns, in which some selected equality is inconsistent with the deterministic parts of (8), are omitted. Thus every remaining equality is either an incident equality of $I$-values, or a nonincident equality of $R$-values whose two profiles agree.

Because the palettes in (8) are disjoint, no selected collision can compare an incident and a nonincident edge. The only two vertices of degree two in $H_0$ are $b,c$. Hence the only possible incident equalities are
$$
I_b(a)=I_b(c),\qquad I_c(b)=I_c(d),
\tag{9}
$$
at $b$ and $c$ respectively. Let $s\in\{0,1,2\}$ be the number of these incident equalities selected by the pattern. At every other selected pair, both edges are nonincident at the vertex choosing the pair.

For a retained bad event $A$, write $s(A)=s$. Its probability is
$$
\Pr(A)=k^{-(6-s)}.
\tag{10}
$$
To see this, every selected nonincident equality requires two distinct independent uniform random variables, with the same first index $v$, to coincide. The probability is $1/k$ for each such vertex. Different vertices have different first indices, so the $6-s$ equality conditions are independent. The $s$ deterministic conditions already hold in every retained embedding and pattern.

The variables of such an event are exactly the two variables used at each of the $6-s$ nonincident collisions, so there are at most twelve. Two events will be neighbors in our dependency graph if their sets of $R$-variables intersect. Mutual independence from any set of nonneighbors follows from the product probability space. The profile and incident table are fixed before this probability space is used.

The key observation about the profile is this: if two nonincident edges at $v$ are selected as a collision, their ordered bits must be equal. Consequently each true bit associated with an endpoint of one edge is matched to a true bit at one of the endpoints of the other edge, according to their positions in the fixed endpoint order. We always allow either endpoint correspondence when bounding the possibilities. In particular, a true bit at endpoint $x$ of $xy$ asserts $I_x(v)=I_x(y)$. Once $v,x$ are fixed, this restricts $y$ by (A); once $v,y$ are fixed, it restricts $x$ by (B).

## 3. Counting events containing a specified random variable

Fix any variable $R_v(xy)$. It fixes three distinct vertices, which must occur among the six vertices of any bad event using it. Its root vertex $v$ and its edge $xy$ occur in one of the pattern's selected nonincident pairs. The three fixed vertices can receive their distinct labels in at most $6\cdot5\cdot4=120$ ways. There are at most $6^6$ collision patterns, since there are at most $\binom42=6$ pairs at each of six vertices. Thus it suffices to bound the number of choices of the other three vertices for each fixed placement and pattern. In the cases where the three fixed vertices form an entire selected incident triple (the rich-support cases below), we further subdivide by the ordered endpoint correspondence in the comparison containing the fixed random variable. There are at most two such correspondences. The following bounds count choices within a single fixed correspondence whenever this subdivision is needed. Multiplication by two covers their union.

We show that the following bounds hold, before multiplying by the constant $C_0=240\cdot6^6$:
$$
\begin{array}{c|c}
s&\text{number of choices of the three remaining vertices}\\
\hline
0&n^3\\
1&n^2 D\\
2&nD^2+n^2Q.
\end{array}
\tag{11}
$$
All counts can ignore additional distinctness constraints, except that the indicated equations are applied to distinct vertices. We can discard any choices violating the embedding condition. The first line has no constraints and is immediate.

### 3.1. Exactly one incident collision

By reversing the path if needed, suppose that the selected incident collision is $I_b(a)=I_b(c)$. The three vertices $a,b,c$ support this equation.

If the three fixed vertices do not include all of $a,b,c$, choose one free vertex from these three. Fix the other free vertices arbitrarily, in at most $n^2$ ways. If the chosen free vertex is $a$ or $c$, its choices are bounded by (A); if it is $b$, they are bounded by (B). Thus there are at most $n^2D$ choices.

If the three fixed vertices include all of $a,b,c$, they are precisely these three vertices. Since we are fixing a variable of a nonincident collision, its root cannot be $b$, where the selected collision is incident. There are exactly two possibilities.

- The root is $a$, and the fixed variable is $R_a(bc)$. Its comparison partner is either $cd$ or $ef$, the other nonincident edges at $a$. The profile at the endpoint $b$ of $bc$ is true because $I_b(a)=I_b(c)$. If the comparison is with $cd$, this true bit maps to the endpoint $c$ or $d$. In the first case we need $I_c(a)=I_c(d)$, restricting the free vertex $d$ by (A). In the second case we need $I_d(a)=I_d(c)$, restricting $d$ by (B). If the comparison is instead with $ef$, some endpoint of $ef$ has a true profile bit. Fix that endpoint and the other free vertex $d$ first; the remaining endpoint lies in its row class for the distance to $a$, so (A) bounds its choices by $D$.
- The root is $c$, and the fixed variable is $R_c(ab)$. Since $c$ uses a nonincident collision (there is exactly one incident collision, at $b$), its comparison partner has to be $ef$. The true bit at $b$ given by $I_b(c)=I_b(a)$ maps to one endpoint of $ef$. Fix that endpoint and the remaining vertex $d$ first, then apply (A) at that endpoint to restrict the other.

Both possibilities have at most $n^2D$ choices. Reversing the path also proves this bound if the incident collision occurs at $c$ instead.

### 3.2. Two incident collisions: fixed support contains an incident triple

Now assume both equations in (9) hold. First suppose the three fixed vertices are $a,b,c$. This time neither $b$ nor $c$ can be the root of a selected nonincident collision. Thus the root is $a$, the fixed variable is $R_a(bc)$, and its comparison partner is $cd$ or $ef$.

If the partner is $ef$, the true bit at endpoint $b$ maps to an endpoint of $ef$. Fix that endpoint arbitrarily. The other endpoint is restricted by (A). Independently $I_c(d)=I_c(b)$ restricts $d$ by (A), with $b,c$ fixed. This gives at most $nD^2$ possibilities.

If the partner is $cd$, the true bit at $b$ on the edge $bc$ must match a true bit at $c$ or $d$ on the edge $cd$. If it matches $d$, we have $I_d(a)=I_d(c)$. If it matches $c$, then $I_c(a)=I_c(d)$; as the second incident equality in (9) holds, this implies $I_c(a)=I_c(b)$. Consequently the bit at $c$ on $bc$ is true as well. The endpoint correspondence is a bijection, so this second true bit must match the endpoint $d$ on $cd$. Again $I_d(a)=I_d(c)$.

Thus in either correspondence the two equations
$$
I_c(d)=I_c(b),\qquad I_d(a)=I_d(c)
\tag{12}
$$
hold. In (C), take $z=c,w=b,p=a,r=c$; the free variable is $x=d$. There are at most $Q$ choices for $d$, and at most $n^2Q$ choices in total, allowing $e,f$ arbitrary.

If the three fixed vertices are $b,c,d$, reverse the path and use the same argument. This completes the case where one of the two incident triples is fully fixed.

### 3.3. Two incident collisions: neither incident triple fully fixed

Suppose neither $\{a,b,c\}$ nor $\{b,c,d\}$ is contained in the fixed three vertices. If exactly three path vertices $a,b,c,d$ are fixed, the remaining path vertex is $b$ or $c$; otherwise one incident triple would have been fully fixed. If it is $b$, we have
$$
I_c(b)=I_c(d),\qquad I_b(a)=I_b(c).
$$
Bound its choices by (C) at $z=c,w=d,p=a,r=c$. If the missing vertex is $c$, use the mirror image. Thus at most $Q$ choices for that path vertex and at most $n^2Q$ choices in total.

It remains to consider the case that at least two path vertices are free. Choose any two free path vertices and fix the third free vertex of the entire copy, in at most $n$ ways. The task is now to count the choices of those two selected path vertices with the other two path vertices fixed. The six possible pairs of free path vertices are covered as follows; the order of the two choices matters.

- Free $a,b$: first choose $b$ by (A) in the row of $c$ using $I_c(b)=I_c(d)$, then choose $a$ by (A) in the row of the now fixed $b$.
- Free $a,c$: first choose $c$ by (B) using $I_c(b)=I_c(d)$, then choose $a$ by (A) in the row of $b$.
- Free $a,d$: choose $a$ by (A) in the row of $b$, and choose $d$ by (A) in the row of $c$.
- Free $b,d$: first choose $b$ by (B) using $I_b(a)=I_b(c)$, then choose $d$ by (A) in the row of $c$.
- Free $c,d$: first choose $c$ by (A) in the row of $b$, then choose $d$ by (A) in the row of the now fixed $c$.
- Free $b,c$: choose $b$ arbitrarily. Once $b$ is fixed, $c$ must satisfy
$$
I_b(c)=I_b(a),\qquad I_c(b)=I_c(d).
$$
Apply (C) with $z=b,w=a,p=b,r=d$, and $x=c$. At most $Q$ choices remain for $c$.

In the first five pairs there are at most $D^2$ choices, and in the last pair at most $nQ$ choices. The additional factor of $n$ for the third free vertex of the full copy gives at most $nD^2+n^2Q$ choices. This does not require all three fixed vertices to be path vertices; if only one path vertex was fixed originally, we first fix one of the remaining free path vertices as the third free vertex of the full copy. The argument covers all possible placements of the fixed support.

Combining Sections 3.1–3.3 proves (11). In particular, even if one of the incident equalities is forced on the three fixed vertices, the two-bit profile forces an additional restriction on a vertex outside that support. In the overlapping case (12) the row class and the moving-center equality simultaneously restrict the same vertex. This is the reason for retaining the ordered profile instead of using merely disjoint incident and nonincident palettes.

## 4. The asymmetric local lemma

For a fixed random variable, let $N_s$ count the retained bad events with $s$ incident collisions that use it, counting different ordered embeddings and patterns separately. By (11), and $D<18\sqrt n$ and $Q=2$,
$$
N_0\le C_0 n^3,\qquad
N_1\le 18 C_0 n^{5/2},\qquad
N_2\le326 C_0 n^2,
\tag{13}
$$
where $C_0=240\cdot6^6$. These constants are deliberately generous.

Use the dependency graph defined in Section 2, and assign weight
$$
x_A=2 k^{-(6-s(A))}
\tag{14}
$$
to each retained event. Take $k=\lceil C\sqrt n\rceil$, where $C$ is an absolute constant chosen sufficiently large, for example $C=1000$. Since each event uses at most twelve variables, the sum of the weights of its neighbors is at most
$$
\begin{aligned}
12\sum_{s=0}^2 N_s\cdot 2 k^{-(6-s)}
&\le24 C_0\left(\frac{1}{C^6}+\frac{18}{C^5}+\frac{326}{C^4}\right)\\
&<\frac12 .
\end{aligned}
\tag{15}
$$
For each event, $0<x_A<1$, and
$$
\prod_{B\sim A}(1-x_B)\ge1-\sum_{B\sim A} x_B\ge\frac12 .
$$
The product bound follows by induction on the number of factors. Together with (10) we obtain
$$
\Pr(A)=\frac{x_A}{2}\le x_A\prod_{B\sim A}(1-x_B).
\tag{16}
$$
The familiar asymmetric Lovász local lemma therefore gives positive probability of avoiding every retained bad event.

If a copy of $H_0$ had no rainbow coloring at any of its vertices, choosing any one same-color edge pair at each vertex would produce a retained bad event. Avoiding all those events means that the colorings are local for $H_0$.

The size $q+4k$ of the palette in (8) is at most $9\sqrt n+4\lceil1000\sqrt n\rceil$, which is $O(\sqrt n)$. For $n<6$ the condition on copies is vacuous and $g(n,H_0)=1$ under our convention; the same bound continues to hold. Finally a copy of $H_0$ with isolated vertices added contains a copy of $H_0$ on its nonisolated vertices with exactly the same edges. Its rainbow witness from this smaller copy is a vertex of the larger copy. Thus the same coloring works unchanged for every isolated-vertex extension, proving the theorem.

## 5. Relation to earlier work

Noga Alon and Ido Ben-Eliezer, *Local rainbow colorings*, Journal of Combinatorics 2(2) (2011), 293–304, [DOI 10.4310/JOC.2011.v2.n2.a6](https://doi.org/10.4310/JOC.2011.v2.n2.a6), [author preprint](https://www.tau.ac.il/~nogaa/PDFS/localrain10.pdf), introduced the parameter in a project motivated by a problem of Karchmer and Wigderson on span programs. Their Theorem 1.2 characterizes the bounded cases, and Theorem 1.3 gives the general $O(r^4n^{1-2/r})$ local-lemma upper bound. Their Proposition 1.4 and its proof give a square-root upper bound for the smaller graph $P_3$ via splitting the colors of a proper edge coloring. The separation of incident and nonincident palettes is already present there. We do not claim that construction as new; it is for a different graph, whose subpolynomial upper bound was subsequently proved by Janzer–Janzer.

Xinbu Cheng and Zixiang Xu, *Local Rainbow Colorings for Various Graphs*, Electronic Journal of Combinatorics 31(2) (2024), P2.55, [DOI 10.37236/11911](https://doi.org/10.37236/11911), [arXiv:2207.07532v2](https://arxiv.org/pdf/2207.07532v2), strengthened the polynomial lower bounds, including their general result for at least six edges (Theorem 1.9 of the preprint, Theorem 9 in the journal version). Their work does not settle the remaining four-edge graph $H_0$.

Janzer–Janzer, cited above, show subpolynomial upper bounds for several small graphs using constructions related to the Erdős–Gyárfás function. Their Theorem 1.7 treats the three-edge path itself, and Theorems 2.2 and 2.3 treat four-edge graphs containing a triangle. The proof of their Theorem 1.10 gives polynomial lower bounds in the other stated cases, with precisely the exception $H_0$ and its isolated-vertex extensions. The present result concerns that exception; the general local-lemma method, palette separation and the remaining question are properly attributed to the earlier work.

Zhenyu Li, Weichan Liu, Guowei Sun, Xia Wang and Shunan Wei, *Local rainbow colorings of hypergraphs*, [arXiv:2505.07025](https://arxiv.org/abs/2505.07025), generalize the coloring problem to $r$-uniform hypergraphs. Their Theorem 1.9 and Section 2.1 retain the general exponent $(h-r)/h$ for a fixed $h$-vertex $r$-graph. For $(h,r)=(6,2)$ this is again $2/3$. The stronger specialized constructions there concern other hypergraphs; this does not supply (1) for $H_0$.

The contribution here is the distance table with bounded circle–line intersections, the incident-equality profile, and the resulting type-sensitive count of random-variable occurrences in (11). This changes the exponent in the upper bound for precisely the remaining graph, without asserting the exact growth rate or an answer to its polynomial-versus-subpolynomial question. Targeted checks of the cited literature and public repositories did not identify an earlier specialized square-root bound for this graph; this is not a claim of absolute priority.

## Auxiliary checks and provenance

The standard-library script `verify.py` checks the finite-field geometry for two small fields, all choices of collision-pattern roles and supports, the true-bit implications in the rich-support cases under both endpoint correspondences, and the numerical local-lemma constant. It also tests realized local colorings on small examples. These checks are auxiliary finite regressions, not part of the proof of the all-$n$ theorem. The TeX file is a second source representation of this mathematical text.

This note was developed through collaborative AI mathematical research followed by independent internal AI review. It is not external peer review or formal proof-assistant certification.
