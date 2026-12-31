---
title: "Corner eccentricity of lattice polytopes and an unrestricted-coordinate face bound"
---

# Abstract

For every integer $k\ge3$, every lattice polytope $P\subseteq[0,k]^d$, and every vertex $u$ of $P$ that is a corner of the containing cube, we prove
$$\operatorname{dist}_P(u,v)\le (k-1)d+\left\lfloor\frac{d}{3k-3}\right\rfloor$$
for every vertex $v$ of $P$. In particular, for $k=3$ the eccentricity of any such corner is at most $\lfloor13d/6\rfloor$, compared with the slope $7/3$ in the previously known unrestricted-diameter bound. We also treat vertices that have exactly one noncorner coordinate, equal to $1$ or $k-1$, with an additional additive constant of at most one. Separately, we remove the cardinality restriction from Deza and Pournin's coordinate-sum face lemma, with an additional quantitative saving depending on the minimum of the coordinate sum. These results concern particular endpoint classes and a general auxiliary inequality: they do **not** resolve the conjecture on the unrestricted diameter of all lattice $(d,3)$-polytopes.

# 1. Background and conventions

A lattice polytope is the convex hull of a finite nonempty set of integer points. We use its ordinary undirected edge graph, whose vertices and edges are the zero- and one-dimensional faces of the polytope. Write $\operatorname{dist}_P(a,b)$ for the shortest-path distance between vertices, and $\delta(P)$ for the diameter of this graph. Paths in this note are unrestricted, not paths that must be monotone for a prescribed objective.

Let $\Delta(d,k)$ be the maximum diameter over lattice polytopes in $[0,k]^d$, where $d\ge0$ and $k\ge1$ is integral. Set $\Delta(0,k)=0$. We allow polytopes of lower affine dimension than the ambient dimension. This does not change the maximum for $d\ge1$ when compared to the convention requiring full affine dimension: an $r$-dimensional affine span admits an injective coordinate projection onto $r$ suitably chosen coordinates, so its face lattice and edge graph are unchanged by this projection. The projected lattice polytope still lies in $[0,k]^r$. Taking its Cartesian product with a unit cube of dimension $d-r$ realizes at least its diameter in a full-dimensional lattice polytope in $[0,k]^d$. In particular, the familiar upper bounds stated for full-dimensional lattice polytopes apply here as well. We use $\Delta$ for the same quantity often denoted $\delta(d,k)$ in the cited papers.

The conjecture of Deza, Manoussakis and Onn [1, Conjecture 3.3], concerned with the existence of zonotopal extremizers and the bound $\Delta(d,k)\le\lfloor(k+1)d/2\rfloor$, in particular asks whether $\Delta(d,3)=2d$ for $d\ge2$. The published [2, Conjecture 1.2] retains the upper bound and the assertion about zonotopes; the equality range $k<2d$ is explicit in [3, Conjecture 1]. The lower bound $2d$ in the case $k=3$, $d\ge2$, is already available from [1, Theorem 3.2]. We do not contribute a new lower bound.

The upper bounds needed here are established by Deza and Pournin [2, Theorem 1.1(iii) in the published version, Theorem 1.2(i) of the cited preprint]:
$$\Delta(s,k)\le ks-\left\lceil\frac{2s}{3}\right\rceil-(k-2)
\qquad(k\ge4,\ s\ge1). \tag{1}$$
We use the theorem as printed, rather than the weaker constant subtraction in the published abstract. For $k=3$, the previously established exact small-dimensional values, including the result of Deza, Deza, Guan and Pournin [3, Theorem 1], are
$$\Delta(0,3)=0,\quad \Delta(1,3)=1,\quad
\Delta(s,3)=2s\quad(2\le s\le5). \tag{2}$$
The correction [4] to [3] concerns the table, figure and typographical details identified there; we rely on the value $\Delta(5,3)=10$ established in [3].

For context, [2, Theorem 3.3] gives a dimension-reducing recurrence
$$\Delta(d,3)\le\max\{\Delta(d-1,3)+2,\,
\Delta(d-2,3)+4,\,\Delta(d-3,3)+7\}\quad(d\ge3). \tag{3}$$
Combining (2) with (3) yields the previously available upper bound $\Delta(d,3)\le\lfloor7d/3\rfloor-1$ for $d\ge3$. Indeed the claimed bound is valid in dimensions $3,4,5$ and satisfies all three terms in (3) for $d\ge6$. Our comparison with the older ordinary-diameter estimates includes this propagation of the newer five-dimensional base case.

The recent work of Black [5] distinguishes the unrestricted combinatorial diameter from the monotone diameter, and establishes exponential lower bounds for the latter even in boxes of side length three. Those constructions do not imply an exponential lower bound for the unrestricted diameter, and the bounds proved here are not bounds on that monotone parameter.

We establish the following results. All dimensions in their statements are ambient dimensions.

**Theorem 1 (corner eccentricity).** Let $k\ge3$ and $d\ge0$ be integers. Let $P\subseteq[0,k]^d$ be a lattice polytope. If $u\in\{0,k\}^d$ is a vertex of $P$, then every vertex $v$ of $P$ satisfies
$$\operatorname{dist}_P(u,v)\le (k-1)d+
\left\lfloor\frac{d}{3k-3}\right\rfloor. \tag{4}$$
More precisely, reflect coordinates so that $u=0$, and let $r$ denote the number of coordinates $i$ with $v_i<k$. Then
$$\operatorname{dist}_P(u,v)\le (k-1)d+
\left\lfloor\frac{d-r}{3k-3}\right\rfloor. \tag{5}$$

The same (4) holds when $u$ is a corner of the smallest axis-aligned bounding box of $P$, with all side lengths of that box at most $k$.

**Theorem 2 (one noncorner coordinate).** Under the same hypotheses, suppose instead that $u$ has exactly one coordinate in $\{1,k-1\}$ and all its other coordinates in $\{0,k\}$. Then every vertex $v$ satisfies
$$\operatorname{dist}_P(u,v)\le (k-1)d+
\left\lfloor\frac{d}{3k-3}\right\rfloor+1. \tag{6}$$
In particular, for $k=3$ we obtain $\lfloor13d/6\rfloor+1$ for any vertex lying on an edge of the containing cube, including its noncorner lattice points.

**Theorem 3 (coordinate-sum lemma).** Let $P\subseteq[0,k]^d$ be any lattice polytope, with $k\ge1$, and let $a,b$ be any two vertices. If $I\subseteq\{1,\ldots,d\}$ has cardinality $s\ge1$, put
$$\gamma=\min_{x\in P}\sum_{i\in I}x_i.$$
Then
$$\operatorname{dist}_P(a,b)\le
\Delta(d-s,k)+\sum_{i\in I}(a_i+b_i)
-\left\lceil\frac{2\gamma}{s}\right\rceil. \tag{7}$$
There is no restriction on $s$ other than $s\le d$, nor on the individual coordinate sums $a_i+b_i$. Coordinate reflections may be applied before using the inequality. In particular, (7) extends [2, Lemma 2.3], which assumes $|I|\le3$. The discussion in [2, Section 4 of the published version / Section 5 of the preprint] explicitly identifies this cardinality restriction as one limitation of the older method.

# 2. Preliminaries

For an integral linear functional $c$ on a lattice polytope $P$, a vertex $x$ outside the minimizing face has an adjacent vertex with strictly smaller value of $c$. One justification is that the edge directions at a vertex generate its tangent cone. If no incident edge decreases $c$, then no feasible direction decreases it, so $x$ is a minimizer. As the objective values at vertices are integers, the path following strictly decreasing edges can be stopped at the minimizing face after at most $c\cdot x-\min_{z\in P}c\cdot z$ edges. This standard distance-to-a-face argument is used by Del Pia and Michini [6] and appears as [2, Lemma 2.1]. The corresponding statement for maximizing faces follows by replacing $c$ with $-c$.

The same argument applies within any nonempty face $F$ of $P$: $F$ is a lattice polytope, and every vertex and edge of $F$ is a vertex or edge of $P$. We may replace some coordinates by their reflections $x_i\mapsto k-x_i$ without changing the edge graph. Further, when a face has specified coordinates fixed, deleting those coordinates identifies the face affinely with a lattice polytope in the remaining box. Its graph is unchanged under this affine isomorphism. No projection that might identify distinct points is used below.

Write
$$T=3k-3\qquad(k\ge3).$$
We first record the useful consequence of (1) and (2):
$$\Delta(s,k)\le(k-1)s\qquad(0\le s<T). \tag{8}$$
For $k=3$, $T=6$ and this is precisely the known small-dimensional upper bound (2). For $k\ge4$ and $1\le s\le3k-4$, we have
$$ks-\left\lceil\frac{2s}{3}\right\rceil-(k-2)
=(k-1)s+\left\lfloor\frac{s}{3}\right\rfloor-(k-2)
\le(k-1)s,$$
since $\lfloor s/3\rfloor\le k-2$. The case $s=0$ is immediate. This is the only place where we need the unrestricted-diameter estimates (1) and (2) in proving Theorem 1.

# 3. Proof of the corner eccentricity bound

First suppose $u=0$ and $v=(k,\ldots,k)$. We prove (4) by induction on $d$, with the zero-dimensional case immediate.

For $d>0$, the vertices $u$ and $v$ are distinct. Start at $v$ and take any incident edge, ending at a vertex $x$. Let $I$ be the nonempty set of coordinates on which $x$ differs from $v$. Since all coordinates were $k$ at $v$, every changed coordinate has decreased by at least one. We maintain the following rule. At any stage with current vertex $x$, if $\sum_{i\in I}x_i>0$, take an edge strictly decreasing this sum. Such an edge exists because $u=0$ belongs to $P$. Add to $I$ every coordinate outside $I$ that changed on the edge. Coordinates outside the old $I$ still equal $k$ at the old vertex, so all these newly changed coordinates decrease by at least one.

Let $t$ be the number of edges traversed so far, and set
$$D_I(x)=\sum_{i\in I}(k-x_i).$$
After the first edge, $D_I(x)\ge|I|$, and $t=1$. On each succeeding edge the contribution to the deficit from the old $I$ increases by at least one. In addition, each newly included coordinate contributes at least one to the deficit. Consequently, throughout the process,
$$D_I(x)\ge t+|I|-1. \tag{9}$$
In particular, $D_I(x)\le kd$, so the process must terminate after finitely many edges: if the current sum were positive we could take another edge as above, increasing the nonnegative integer deficit by at least one. When it terminates, the current vertex $w$ has $w_i=0$ for $i\in I$, since the sum of selected nonnegative coordinates is zero, and $w_j=k$ for $j\notin I$, since these coordinates have never moved.

Put $s=|I|$. Applying (9) at termination gives
$$t\le(k-1)s+1. \tag{10}$$
If $s<T$, the vertices $v$ and $w$ are both in the genuine coordinate face obtained by fixing every coordinate outside $I$ at its maximum value $k$. This face projects injectively onto the $s$ selected coordinates and has diameter at most $\Delta(s,k)$. By (8) we may replace the constructed walk from $v$ to $w$ by a path inside this face of length at most $(k-1)s$. If $s\ge T$, (10) already gives the length bound $(k-1)s+1$. Thus in both cases
$$\operatorname{dist}_P(v,w)\le(k-1)s+\left\lfloor\frac{s}{T}\right\rfloor. \tag{11}$$

The vertices $u$ and $w$ lie in the face defined by $x_i=0$ for all $i\in I$. After deleting those fixed coordinates, they are opposite corners of the remaining $(d-s)$-dimensional cube. This is a true face, even when its affine dimension is lower than $d-s$. The inductive hypothesis gives a path in it of length at most $(k-1)(d-s)+\lfloor(d-s)/T\rfloor$. Combining with (11) and the elementary inequality
$$\left\lfloor\frac{s}{T}\right\rfloor+
\left\lfloor\frac{d-s}{T}\right\rfloor
\le\left\lfloor\frac{d}{T}\right\rfloor$$
completes the induction for opposite corner pairs.

Next take any pair in Theorem 1. Reflect so that $u=0$. The opposite corner case has already been proved. If $v=(0,\ldots,0)$ then the vertices coincide. Otherwise consider the nonempty initial set $I=\{i:v_i<k\}$, of size $r$, and start at $x=v$ with $t=0$. Because each initial selected coordinate has deficit at least one, $D_I(x)\ge |I|$. Carry out the same growing-set descent as before, adding any newly changed coordinate. Its invariant now reads
$$D_I(x)\ge t+|I|. \tag{12}$$
At termination we have a cube corner $w$, with zero coordinates in the final $I$ of size $s\ge r$ and $k$ elsewhere. This time the path length is at most $(k-1)s$. The face fixing the selected coordinates at zero contains $u$ and $w$, and their projections are opposite cube corners (if $s=d$ they coincide). The result for opposite corners proven above supplies the remaining path in this face. The total length is at most
$$
(k-1)s+(k-1)(d-s)+\left\lfloor\frac{d-s}{T}\right\rfloor
\le(k-1)d+\left\lfloor\frac{d-r}{T}\right\rfloor.
$$
This proves (5), including the case of an initial coordinate equal to zero, where it is permissible for the constructed descent to have no steps. Formula (4) follows.

Finally, if $u$ is a corner of the smallest axis-aligned bounding box of $P$, reflect and translate the coordinates individually so that this corner becomes the origin. The translations are integral since the coordinate minima and maxima of a lattice polytope are integers. The resulting box has nonnegative coordinates and side lengths at most $k$, hence is contained in $[0,k]^d$. The affine transformations preserve the graph and Theorem 1 applies.

# 4. One coordinate at distance one from a corner

We prove Theorem 2, again using ambient dimension in all reductions. Let $i_0$ be the exceptional coordinate of $u$, in $\{1,k-1\}$. Reflect each other coordinate so that $u_j=0$ for $j\ne i_0$.

If there is a coordinate $j\ne i_0$ with $v_j<k$, then the distance-to-a-face bound moves $v$ into the face $x_j=0$ in at most $v_j\le k-1$ steps, leaving $u$ fixed. Delete that coordinate, and continue in the resulting genuine face. This does not change the exceptional coordinate or the property that all the other coordinates of $u$ are corners. Repeating, we have paid at most $k-1$ for each of the deleted coordinates. It therefore suffices to prove the claimed bound in the remaining ambient dimension, which we again denote by $d$, and under the assumption that $v_j=k$ whenever $j\ne i_0$. The deleted-coordinate costs respect (6) because $(k-1)+\lfloor(d-1)/T\rfloor\le(k-1)+\lfloor d/T\rfloor$ in the additive part of the bound.

Reflect the exceptional coordinate, if necessary, so that
$$u_{i_0}+v_{i_0}\le k,qquad
\min\{u_{i_0},v_{i_0}\}\le1. \tag{13}$$
To see this is always possible, first reflect to make $u_{i_0}=1$. If $v_{i_0}\le k-1$, (13) holds; if $v_{i_0}=k$, reflect once more to get values $k-1$ and zero.

Rename the endpoints $a,b$ so that $b_{i_0}\le1$ (ties can be settled arbitrarily). Initially let $I=\{i_0\}$. We again grow $I$ during paths but now perform the construction in two stages, moving only one endpoint at a time. No coordinate outside $I$ has ever changed at either endpoint; before such a coordinate is added the two endpoint values on it are opposite cube extremes.

First move $a$ along edges decreasing $\sum_{i\in I}x_i$, until $a$ is at a minimizer of the current sum. Whenever a step moves a coordinate outside $I$, immediately add that coordinate to $I$, reflecting that coordinate if necessary so that its value at the moving endpoint before the step was $k$ and its new value is less than $k$. Its value at the other endpoint is then zero. The reflection can be made just once, when the coordinate enters $I$: it does not alter the objective previously used on the old $I$, and we identify the reflected graph with the old one via the affine symmetry. Throughout this first stage $b$ is unchanged as a vertex, so in the current coordinate orientations its selected sum is its initial value $b_{i_0}\le1$. At termination, the minimum $\gamma$ of the selected sum satisfies $0\le\gamma\le1$.

Next leave $a$ at the attained minimizer and move $b$ by the same rule, adding each new changed coordinate with the orientation making the moving endpoint decrease from $k$. Each time such a coordinate is added, the already stopped endpoint $a$ is zero in it: neither endpoint previously moved in that unselected coordinate, and the new orientation makes the moving endpoint's former value $k$. Hence the minimum of the enlarged sum remains exactly $\gamma$. Indeed the new summands are nonnegative and $a$ attains $\gamma$ with all of them zero. In particular the first endpoint remains a minimizer while the second endpoint moves.

For completeness, both stages terminate and have a common length bound. Use the potential
$$D_I(a,b)=\sum_{i\in I}(k-a_i-b_i).$$
This is computed in the coordinate orientations currently chosen for $I$. Initially it is nonnegative by (13). Each step increases the contribution from the old $I$ by at least one, and every newly added coordinate contributes at least one because the other endpoint is zero in it and the moving endpoint has value at most $k-1$. Thus after $t$ total steps,
$$D_I(a,b)\ge t+|I|-1.$$
The potential is at most $kd$, so no infinite sequence of improving steps is possible. The integral objective rule ensures that a stage stops only at a minimizer. At the end, writing $s=|I|$, both selected sums equal the same $\gamma\in\{0,1\}$. Therefore
$$t\le ks-2\gamma-(s-1)=(k-1)s+1-2\gamma. \tag{14}$$

When $\gamma=0$, both endpoints belong to the face on which all selected coordinates are zero. Their remaining coordinates are still opposite cube extremes. We can project away the selected coordinates and use Theorem 1 on this face.

When $\gamma=1$, let $F$ be the common minimizing face of the selected sum. All vertices of $F$ have exactly one coordinate equal to one in $I$ and the remaining selected coordinates zero, by integrality and nonnegativity. Choose the positive selected coordinate of the stopped endpoint $a$. Its maximum on $F$ is one. Within $F$ move $b$ to the face where this coordinate is one, in at most one edge, using the maximizing version of the integral objective bound. The endpoint $a$ has not moved in this operation and its coordinates outside $I$ are still cube corners. On this smaller face all of $I$ is fixed, and after their deletion Theorem 1 connects the resulting endpoints, one of which is a cube corner and the other need no longer be a corner.

By (14), including the additional step when $\gamma=1$, our expense before applying Theorem 1 is at most $(k-1)s+1$ in either case (and at most $(k-1)s$ if $\gamma=1$). The remaining distance is at most $(k-1)(d-s)+\lfloor(d-s)/T\rfloor$. The sum is bounded by (6); putting back the earlier peeled-coordinate expenses proves the stated theorem.

# 5. The arbitrary-coordinate-sum lemma

We give an independent short strengthening of the dimension-reducing face inequality from [2]. Define
$$F=\left\{x\in P:\sum_{i\in I}x_i=\gamma\right\}.$$
By the integral objective bound both $a$ and $b$ can reach vertices $a',b'$ of $F$ in a total of at most
$$\sum_{i\in I}(a_i+b_i)-2\gamma$$
edges. All selected coordinates of any vertex of $F$ are nonnegative and sum to $\gamma$.

We claim that for any two vertices $x,y$ of $F$,
$$\operatorname{dist}_F(x,y)\le
\Delta(d-s,k)+2\gamma-\left\lceil\frac{2\gamma}{s}\right\rceil. \tag{15}$$
Choose a first index $i_1\in I$ with $x_{i_1}+y_{i_1}\ge\lceil2\gamma/s\rceil$; such an index exists because these sums total $2\gamma$. Order the remaining indices arbitrarily as $i_2,\ldots,i_s$. Starting with $F_0=F$, take successively the faces $F_j$ of $F_{j-1}$ maximizing coordinate $i_j$, and let $m_j$ be that maximum. The faces are nonempty, nested, and every $F_j$ is a face of $P$. On the last face all selected coordinates are fixed at their respective $m_j$, so
$$m_1+\cdots+m_s=\gamma.$$

For a vertex of $F_{j-1}$ the number of steps needed to reach $F_j$ is at most the difference between $m_j$ and its current $i_j$ coordinate. Follow this rule successively for each of $x$ and $y$. In stage one the combined movement costs at most $2m_1-x_{i_1}-y_{i_1}$. In subsequent stages the combined expense is at most $2m_j$ because the coordinates of every vertex are nonnegative. The total movement to $F_s$ is consequently at most
$$2\sum_{j=1}^s m_j-x_{i_1}-y_{i_1}
\le2\gamma-\left\lceil\frac{2\gamma}{s}\right\rceil.$$
Deleting the $s$ fixed coordinates of $F_s$ is injective and gives a lattice polytope in $[0,k]^{d-s}$. Its diameter is bounded by $\Delta(d-s,k)$, which proves (15).

Apply (15) to $x=a'$ and $y=b'$ and add the initial distance-to-$F$ costs. The $2\gamma$ terms cancel and yield (7).

In particular even without the final ceiling term, the argument extends the coordinate-sum upper bound to every number of coordinates. When $\gamma>0$ the ceiling term gives a strict saving of at least one. As one example, if $a_i+b_i=k$ for all coordinates and an edge from $a$ changes $s$ coordinates, reflect those coordinates so that they decrease on this edge. Let $a_1$ be its other endpoint. The selected sum of $a_1+b$ is at most $(k-1)s$, so (7) gives
$$\operatorname{dist}_P(a,b)\le
\Delta(d-s,k)+(k-1)s+1.$$
This illustrates how the unrestricted-cardinality statement can be used even when $s>3$. It does not guarantee such a large-support edge for arbitrary endpoints.

# 6. Scope and verification

The unrestricted ordinary diameter conjecture remains open here. A polytope's diametric pair may consist of two vertices that do not belong to either endpoint class of Theorems 1 and 2. Our proof does not establish that a diametric pair can be chosen in those classes.

For $k=3$ the bounds (4) and (6) replace the previously available unrestricted slope $7/3$ by $13/6$ on their specified endpoint classes; for general $k\ge3$ the corresponding slope in (4) is $k-1+1/(3k-3)$, strictly below $k-2/3$. The small-dimensional input (8) is credited to [2–4]; the result is obtained by accumulating and then fixing growing groups of coordinates while retaining a cube-corner endpoint. In particular this improvement is not merely the old unrestricted recurrence from a changed initial value. For the minimum-sum face inequality, the new argument is the successive coordinate maximizing procedure, which replaces the older additive bound proportional to $(s-1)\gamma$ by the estimate (15).

The supplementary standard-library script `verify.py` constructs exact low-dimensional edge graphs from integral supporting facets, plus explicitly described higher-dimensional products and parallelotopes. It checks the growing-coordinate algorithms, objective-step costs, true-face restrictions, the one-hot case in Theorem 2, the lexicographic face procedure in Theorem 3, and the numerical inequalities used in the proof. The recorded output is `verification.txt`. These finite tests are regression checks, not a substitute for the arguments above and not a formal proof.

# References

1. A. Deza, G. Manoussakis and S. Onn, *Primitive zonotopes*, Discrete & Computational Geometry 60 (2018), 27–39. [DOI 10.1007/s00454-017-9873-z](https://doi.org/10.1007/s00454-017-9873-z). [Author preprint arXiv:1512.08018v4](https://arxiv.org/pdf/1512.08018v4), Conjecture 3.3 and Theorem 3.2.
2. A. Deza and L. Pournin, *Improved bounds on the diameter of lattice polytopes*, Acta Mathematica Hungarica 154 (2018), 457–469. [DOI 10.1007/s10474-017-0777-4](https://doi.org/10.1007/s10474-017-0777-4). [Published author copy](https://www.cas.mcmaster.ca/~deza/amh2018.pdf), especially pp. 458, 466–468, and [preprint arXiv:1610.00341](https://arxiv.org/pdf/1610.00341), Lemmas 2.1–2.4, Theorems 1.2 and 3.3, and Section 5.
3. A. Deza, A. Deza, Z. Guan and L. Pournin, *Distance between vertices of lattice polytopes*, Optimization Letters 14 (2020), 309–326. [DOI 10.1007/s11590-018-1338-7](https://doi.org/10.1007/s11590-018-1338-7). [Published author copy](https://www.cas.mcmaster.ca/~deza/ol2020a.pdf), Conjecture 1 and Theorem 1.
4. A. Deza, A. Deza, Z. Guan, L. Pournin and C. A. Suárez, *Correction to: Distance between vertices of lattice polytopes*, Optimization Letters 14 (2020), 327–328. [DOI 10.1007/s11590-020-01534-x](https://doi.org/10.1007/s11590-020-01534-x). [Published author copy](https://www.cas.mcmaster.ca/~deza/ol2020b.pdf).
5. A. E. Black, *Monotone diameters of lattice polytopes*, 2026 preprint. [arXiv:2609.08647v1](https://arxiv.org/pdf/2609.08647v1), especially Section 1.
6. A. Del Pia and C. Michini, *On the diameter of lattice polytopes*, Discrete & Computational Geometry 55 (2016), 681–687. [Author preprint arXiv:1512.07872](https://arxiv.org/abs/1512.07872) (the integral objective argument is also reproduced and explicitly attributed in [2, Lemma 2.1]).

