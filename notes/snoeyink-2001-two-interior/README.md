# Signed noncrossing-graph polynomials and the two-interior-point case of Snoeyink's Problem 40

**Research note, 2 January 2027.** A partial result on the problem posed by Jack Snoeyink at the 2001 Canadian Conference on Computational Geometry (TOPP Problem 40).

## Abstract

For a planar point set in general position we assign a factor $t$ to each edge of a noncrossing straight-line graph, and a factor $z_v/t$ to each nonpointed vertex $v$. We prove that the resulting generating polynomial is unchanged by a single collinearity crossing whenever $z_v=-1$ at the middle vertex of the collinear triple. In particular, with all vertex weights equal to $-1$, the polynomial depends only on the number of points, not on their order type. Its highest-degree coefficient gives an alternating Catalan identity for pseudo-triangulations with prescribed pointed vertices.

We use the stronger, one-vertex form of the invariance to solve the case of exactly two interior points of Snoeyink's problem, for arbitrarily many hull vertices. In fact all four prescribed-pointedness counts are strictly increasing in each interior pointedness coordinate; their differences have exact interpretations in terms of two auxiliary wheels. This does not assert the general monotonicity conjecture or solve Problem 40 for three or more interior points.

## 1. The question and the preceding results

Let $S$ be a finite set of $n\geq 3$ distinct points in the plane, with no three collinear. All geometric graphs below have vertex set exactly $S$ and straight edges whose relative interiors do not intersect; edges may meet at a common endpoint. A vertex of a graph is *pointed* if its incident rays lie in some open halfplane through that vertex. In particular an isolated vertex is pointed. A pseudo-triangulation of $S$ is a noncrossing graph decomposing the convex hull of $S$ into pseudo-triangles (simple polygons having exactly three convex corners), including all hull edges and using all the points. A pointed pseudo-triangulation has all vertices pointed. Hull vertices are always pointed.

Write $I$ for the set of interior points, and let $P_S(W)$ be the number of pseudo-triangulations whose set of pointed interior vertices is **exactly** $W$, for $W\subseteq I$. Thus $P_S(\varnothing)$ is the number of ordinary triangulations, denoted $T(S)$, and $P_S(I)$ is the number of pointed pseudo-triangulations, denoted $U(S)$.

Snoeyink asked whether $U(S)\geq T(S)$ always holds, with equality only in convex position: see the 2001 problem in [1], the current TOPP Problem 40 [2], and the wheel paper [3]. The stronger monotonicity assertion that $P_S(W)\leq P_S(W\cup\{v\})$ for every interior $v\notin W$ appears in [4, Conjecture 1] and [5, Section 3.4]. The two assertions should not be confused.

The one-interior-point case is known, including the exact difference $U(S)-T(S)=C_{n-2}$, where

$$
C_j=\frac{1}{j+1}\binom{2j}{j}
$$

is the $j$th Catalan number [3]. Other established cases include all point sets of at most ten points [4,6], almost-convex sets (including the double circle), and the single- and double-chain families [4,5]. In particular the old almost-convex result already covers certain sets with two interior points, when the interior points lie suitably close to distinct hull edges. Our unrestricted two-interior-point statement below has none of these geometric closeness conditions. The old general Catalan lower bound on the number of pointed pseudo-triangulations [7] is a lower bound on $U(S)$ alone, not on $U(S)-T(S)$.

We also note a recent public preprint claim [8] against the stronger monotonicity assertion, on an 85-point configuration. Its stated comparison concerns two particular prescribed-pointedness counts, not the all-pointed versus all-nonpointed comparison of Problem 40. We use only the public statement of that claim for scope, not its argument. Neither that claim nor the present theorem settles the larger-interior-point case of Problem 40.

## 2. A polynomial on all noncrossing graphs

All graph counts in this section include the empty graph and all choices of hull edges, not only graphs containing those edges. For a noncrossing graph $G$ on $S$, let $M(G)$ be its set of nonpointed vertices, $m(G)=|M(G)|$, and $e(G)$ its number of edges. Define

$$
F_S(t;\boldsymbol z)=
\sum_{G\text{ noncrossing on }S}
 t^{e(G)-m(G)}\prod_{v\in M(G)}z_v.
$$

The exponent is nonnegative, since each nonpointed vertex has degree at least three, so $3m(G)\leq 2e(G)$. The variables are indexed by the point labels, which persist under a motion. The construction allows their values to be formal variables or constants. Hull vertex labels make no contribution whenever they are on the hull.

**Theorem 1 (local invariance).** Suppose two labelled general-position configurations are sufficiently close to a common configuration with exactly one collinear triple $a,v,b$, where $v$ is strictly between $a$ and $b$, and the two configurations lie on opposite sides of that one collinearity. All other triples retain their orientations. If $z_v=-1$, then their polynomials $F_S(t;\boldsymbol z)$ coincide, with all the other variables arbitrary.

In particular this is a weighted polynomial identity, not just an equality for the sum of the highest-degree terms.

### 2.1. Geometry of a single collinearity crossing

Use the limiting line $ab$ to label its two open sides $A$ and $B$. The two nearby configurations will be called the $A$-state and the $B$-state, according to the side of the line through the current $a,b$ on which $v$ lies. Side labels of all other vertices are stable.

Group graphs by their fixed set $E_0$ of edges other than the three edges $av,vb,ab$. An edge set $E_0$ that crosses itself is inadmissible on both sides: any change of proper crossing of disjoint-endpoint edges requires an orientation change of a triple of their endpoints, which here could only be the triple $a,v,b$. Such a pair would include an edge between two of the three vertices, which $E_0$ does not contain. Edges with a common endpoint have no other intersection in general position.

We compare the permitted subsets of the three remaining edges. The following facts apply in sufficiently small neighbourhoods of the limiting configuration.

1. The compatibility of each spoke $av,vb$ with $E_0$ is the same on both sides. Indeed, a nonincident edge cannot meet the interior of either limiting spoke at a degenerate intersection unless one of its endpoints is on the limiting line of the spoke or one of the spoke endpoints lies on that edge. The only possible third point on that line belongs to the collinear triple. For $av$, an edge from $b$ to another vertex is disjoint from the limiting $av$ (as $b$ is outside that segment); likewise for $vb$ and an edge from $a$. Incident edges cannot cause a proper crossing. Every other possible crossing is a stable proper crossing.
2. If a spoke is blocked by an edge of $E_0$, that edge also blocks $ab$ on both sides. More precisely, for an edge of $E_0$ not incident with $v$, crossing the limiting segment $ab$ properly is equivalent to crossing one of its two spoke subsegments properly. The proper intersection cannot be at $v$, since this would be a second collinear triple. The only unstable compatibility of $ab$ with $E_0$ therefore occurs with an edge from $v$ to another vertex. When $v$ is in side $A$, such a spoke to side $B$ crosses $ab$ in its interior, and a spoke to side $A$ does not. The analogous statement holds in the $B$-state. If no spoke is blocked by $E_0$, this describes all the possible crossings of $ab$ with $E_0$.
3. Changes at vertices other than $a,v,b$ are impossible: none has a pair of rays becoming antipodal. At $a$, the directions of $av$ and $ab$ approach the same ray, not opposite rays; no other incident ray is collinear with that limiting ray. Thus, for fixed $E_0$, adding either $av$ or $ab$, or both, has the same effect on the pointedness indicator at $a$, independently of the state. The increment of its nonpointed indicator is some $i\in\{0,1\}$ (adding rays cannot turn a nonpointed vertex into a pointed one). Similarly there is an increment $j\in\{0,1\}$ at $b$ whenever at least one of $vb,ab$ is added. These statements follow by considering cyclic angular gaps: a change of whether some gap exceeds $\pi$ requires a pair of opposite rays. In a small neighbourhood no such opposition can occur at either endpoint, and splitting a ray into two sufficiently close rays leaves the indicator unchanged.
4. At $v$ a change of pointedness is possible only when both spokes $av,vb$ are present, because only they can become antipodal there. If $E_0$ has no ray at $v$, the two spokes alone are pointed on either side. If $E_0$ has rays at $v$ strictly on both sides, then with both spokes the vertex is nonpointed on either side: the limiting opposite rays are supplemented strictly on both sides, so neither open halfplane can contain all of them, also after a small perturbation. If $E_0$ has a nonempty set of rays at $v$ all on side $A$, then the possibilities with at most one spoke are pointed in both states. With both spokes, $v$ is nonpointed in the $A$-state and pointed in the $B$-state. For the latter, the angle less than $\pi$ between the two near-opposite spokes contains all the other rays strictly for configurations sufficiently close to the wall. For the former the other rays lie on the other side of that smaller angle: the small angle between the spokes toward the line $ab$, together with the strict rays on the opposite side of that angle, leaves no angular gap greater than $\pi$. The reversed statement holds when the other rays all lie on side $B$.

These assertions are local. Since there are finitely many edges and edge sets, the neighbourhood may be chosen simultaneously for all the comparisons.

If at least one spoke is blocked, then $ab$ is blocked on both sides as well, and the two allowed sets of graphs and their weights are unchanged (both spokes cannot occur). If neither is blocked and the additional $v$-rays are absent, or occur on both sides, the weights again agree term by term. In the absent case $ab$ is allowed on both sides, and in the both-sides case it is blocked on both.

It remains to consider the case of nonempty additional $v$-rays only on side $A$, with neither spoke blocked. The side-$B$ case is its reverse.

### 2.2. Cancellation of the changing terms

Put $c=|E_0|-m(E_0)$. The graph $E_0$ has $v$ pointed. By the previous discussion the endpoint increments $i,j$ are well defined. Let

$$
R=\prod_{\substack{u\ne v\\
 u\ \text{nonpointed after supplying both endpoints}}} z_u,
$$

where supplying both endpoints means adding the two spokes, or adding $ab$ (possibly with either or both spokes). This product is the same in all these possibilities and in both states, since the additions affect only the endpoints outside $v$.

When $ab$ is absent, all terms are unchanged except for the term with both spokes. Its $A$-state value is $-Rt^{c+1-i-j}$ because $v$ is nonpointed there and $z_v=-1$; its $B$-state value is $Rt^{c+2-i-j}$. The difference is

$$
-Rt^{c+1-i-j}-Rt^{c+2-i-j}.
$$

The edge $ab$ is allowed only in the $A$-state. Its four possibilities (no spokes, either single spoke, both spokes) contribute, in that state,

$$
Rt^{c+1-i-j}+
2Rt^{c+2-i-j}-Rt^{c+2-i-j}.
$$

The last term has the minus sign and one fewer exponent because $v$ is nonpointed. The two displayed expressions add to zero. All remaining terms were unchanged. This proves Theorem 1. The identities may equivalently be manipulated in the Laurent polynomial ring; all terms for actual graphs have nonnegative exponents.

## 3. The global signed invariant and its highest coefficient

**Theorem 2.** For every $n\geq3$, the polynomial $F_S(t;-\boldsymbol 1)$ is the same for all general-position labelled $n$-point sets $S$. In particular,

$$
\sum_{W\subseteq I}(-1)^{|I|-|W|}P_S(W)=C_{n-2}.
$$

To see global invariance, move the points one at a time to a general-position convex configuration. The targets can be chosen in small disjoint neighbourhoods of the vertices of a strictly convex polygon, generically so that the union of original and target points is in general position. Indeed there are only finitely many forbidden collinearities to avoid when selecting the targets successively. While moving one point, the other points form a fixed general-position set. A polygonal path between its initial and target positions can avoid all fixed points and all intersection points of the distinct lines determined by pairs of fixed points; it can have its own vertices off those lines and meet them transversely. This follows by choosing intermediate path vertices generically, avoiding finitely many lines and points. The only degeneracies along the path are then isolated unique triple collinearities. The moving vertex need not be the middle vertex of the triple. In every case its middle vertex has weight $-1$, so Theorem 1 applies. Consequently $F_S(t;-\boldsymbol 1)$ equals the usual edge-number generating polynomial of noncrossing graphs on a convex $n$-gon, all of whose vertices are pointed. This proves the first assertion.

For the highest coefficient we use the established geometric completion and counting results [5, Theorems 2.5 and 2.6]: a pseudo-triangulation on $n$ points having $r$ nonpointed vertices has $2n-3+r$ edges, and a noncrossing graph maximal under edge additions that preserve its pointedness set is a pseudo-triangulation. In particular, starting with any noncrossing graph on $S$, add edges preserving the pointedness set until no such addition is possible. This is a finite process; the maximality theorem shows that it ends at a pseudo-triangulation with the same $r$ nonpointed vertices. Thus

$$
e(G)-m(G)\leq 2n-3
$$

for every graph in our sum, with equality precisely for pseudo-triangulations: if equality held and another edge had to be added in the completion, the resulting pseudo-triangulation would exceed its edge count. Conversely every pseudo-triangulation attains equality by that count.

It follows that the coefficient $[t^{2n-3}]F_S(t;\boldsymbol z)$ is exactly the prescribed-pointedness generating polynomial

$$
\sum_{W\subseteq I}P_S(W)\prod_{v\in I\setminus W}z_v.
$$

At a convex configuration every pseudo-triangulation is a triangulation and there are $C_{n-2}$ triangulations. Specializing all $z_v=-1$ and using the global invariant proves the alternating Catalan identity. The use of the completion theorem here is essential: the polynomial itself runs over graphs with all possible hull-edge choices, including graphs with isolated vertices.

For one interior point the alternating formula recovers the old wheel difference. For more interior points it is an alternating formula, not a termwise inequality.

## 4. Exactly two interior points: strict comparisons and an exact formula

Now suppose $I=\{p,q\}$. Set

$$
T=P_S(\varnothing),\qquad
N_p=P_S(\{p\}),\qquad
N_q=P_S(\{q\}),\qquad
N_{pq}=P_S(\{p,q\}).
$$

Denote by $S_p^+$ a point set obtained by the following motion: keep all hull points and $q$ fixed, move $p$ on the ray from $q$ through $p$ up to and a sufficiently small distance beyond its first intersection with the boundary of the original convex hull. If necessary first perturb $p$ within its original order type so that the ray avoids simultaneous intersections of lines through pairs of hull vertices. Define $S_q^+$ by interchanging $p,q$.

**Theorem 3.** Both promoted point sets $S_p^+,S_q^+$ have precisely one interior point. For the original set $S$,

$$
N_p-T=T(S_p^+)>0,
$$

$$
N_q-T=T(S_q^+)>0,
$$

and

$$
N_{pq}-T=T(S_p^+)+T(S_q^+)+C_{n-2}.
$$

Also $N_{pq}-N_q=T(S_p^+)+C_{n-2}>0$ and $N_{pq}-N_p=T(S_q^+)+C_{n-2}>0$. In particular $U(S)>T(S)$ for every point set with exactly two interior points, and all four comparisons obtained by adding one prescribed pointed interior vertex are strict.

### 4.1. The promotion motion

Let $H$ denote the hull polygon of $S$. Because $p,q$ and each hull vertex are noncollinear, the ray from $q$ through $p$ exits $H$ through the relative interior of an edge, rather than through a vertex. It does not meet any line through $q$ and a hull vertex beyond its start: two distinct lines through $q$ meet only at $q$.

While the ray is inside $H$, its only possible collinearity crossings are therefore with lines through two hull vertices. The segment in $H$ on such a line is exactly the segment between the two hull vertices, since they are distinct extreme vertices and no third hull vertex is collinear. At each crossing in the interior, $p$ is strictly between the two fixed endpoints. We may first perturb $p$ slightly inside its original order type to avoid the finite set of intersections of distinct lines through pairs of hull vertices along the ray. Formally, the directions from fixed $q$ to any of those finitely many intersection points other than $q$ form a finite forbidden set, and an open neighbourhood of $p$ contains points outside all those rays. Such a perturbation changes none of the original graph counts or their pointedness: crossing and angular-gap tests are determined by the triple orientations.

Thus each crossing, including the actual exit, is a unique triple collinearity whose middle vertex is $p$. Choose the stopping point just past the exit, before any further collinearity. The original hull vertices remain extreme: the exit point lies in the relative interior of one hull edge, so every original hull vertex still has a supporting direction in which its support is strictly larger than that of the exit point and all the other vertices; the strict inequalities persist for a sufficiently small outward displacement. The moved $p$ is outside the old hull and hence extreme in the new set. The fixed $q$ stays strictly interior, since the old hull is contained in the new one. The promoted set is therefore a wheel, i.e. has one interior point. The same construction works with $p,q$ interchanged. This argument does not assume the two original interior points are near distinct edges, or near any hull edge.

### 4.2. Extraction of the two differences

Assign $z_p=-1$ and leave $z_q=z$ formal in Theorem 1; weights on the other labels may be arbitrary. The promotion motion crosses only walls with middle point $p$, so the complete polynomial is invariant along this motion. Its coefficient of $t^{2n-3}$, by Section 3, starts as

$$
-Tz+N_pz-N_q+N_{pq}
=(N_p-T)z+(N_{pq}-N_q).
$$

After the motion only $q$ can be nonpointed. The same coefficient equals

$$
T(S_p^+)z+U(S_p^+).
$$

Comparison of coefficients gives the two exact identities

$$
N_p-T=T(S_p^+),\qquad
N_{pq}-N_q=U(S_p^+).
$$

A wheel has a triangulation, so the first difference is strictly positive. Swapping $p,q$ gives the other two identities. Substitution in the all-signed identity of Theorem 2,

$$
N_{pq}-N_p-N_q+T=C_{n-2},
$$

now gives the asserted formula for $N_{pq}-T$ and the remaining strict comparisons. Equivalently one may use the old wheel difference $U(S_p^+)-T(S_p^+)=C_{n-2}$ at this step.

This proves Theorem 3 for every possible order type with exactly two interior points. In particular the inequality is strict even when both points are far from the hull, and even when the two opposite outward rays exit through different edges or through edges sharing a vertex. No induction on hull size or enumeration of the order types is required.

## 5. Reproducible exact checks

The preceding results are mathematical proofs for arbitrary finite sets in their stated domains. The accompanying standard-library Python program provides independent finite checks of the cancellation and the coefficient extraction:

- all four possible increments at the endpoints of the collinear triple in the formal local cancellation;
- full noncrossing-graph polynomial enumeration, including the empty graph, on rational/integer configurations with four to seven vertices, compared with the same polynomial for the convex set of points $(i,i^2)$;
- all four prescribed-pointedness counts of seven eight-point configurations with two interior points, also checking the actual promoted wheels by rational arithmetic.

For the final checks, it suffices to enumerate noncrossing graphs containing all the hull edges, because any graph attaining the top exponent must be a pseudo-triangulation. Pointedness is tested with exact oriented-area signs: a nonempty set of rays lies in an open halfplane if and only if some incident ray has every other incident ray strictly on the same counterclockwise side of it. The empty set of rays is declared pointed. This test is equivalent to the angular-gap definition in general position. No floating-point geometry, package dependency, randomized search or solver is used.

For example, for the hull

$$
(0,0),(30,0),(50,20),(40,50),(0,40),(-10,20)
$$

and the interior points $(8,7)$ and $(34,37)$, exact enumeration gives

$$
(T,N_p,N_q,N_{pq})=(82,186,186,422).
$$

The two promoted wheel triangulation counts are both $104$, so

$$
422-82=104+104+132,
$$

where $132=C_6$. The finite checks include further noncoincident interior placements and a seven-point set with four interior points for the all-signed identity. These checks illustrate the assertions; they are not substitutes for Theorems 1–3.

Run from the directory containing the companion source:

~~~
python3 -B verify.py
~~~

The captured output is in **verification.txt**.

## 6. Scope, prior work and references

The main application here is the unrestricted two-interior-point case of the 2001 problem, including exact strict comparisons and the difference formula. The single-interior, almost-convex, chain-family and small-cardinality results listed in Section 1 are old and are not claimed as new. The graph completion and edge-count steps are also established results due to the pseudo-triangulation literature. Moving-point arguments are not new as a general technique; see, for example, [3] and [9]. The present argument uses a weighted cancellation at a collinearity wall for *all* noncrossing edge sets, retaining the other vertex weights, and applies it to the promotion of one of two interior points. The fully signed polynomial and the alternating Catalan formula are consequences of that same cancellation, not of an assumption of global monotonicity.

A bounded search of the cited literature and public title/abstract records, including a focused check for signed or alternating pseudo-triangulation identities and for arbitrary two-interior-point sets, did not identify the exact combined statement proved here. That is a report on the scope of the search, not a guarantee of absolute priority. In particular we do not claim that all point sets with three or more interior points satisfy either the full Problem 40 inequality or its stronger monotonicity version. The document is an independently checked research note, not a peer-reviewed publication.

[1] E. D. Demaine and J. O'Rourke, *Open problems from CCCG 2001*, Proceedings of the 14th Canadian Conference on Computational Geometry (2002), named question of Jack Snoeyink, p. 2. [Author PDF](https://erikdemaine.org/papers/CCCG2001Open/paper.pdf).

[2] *The Open Problems Project*, [Problem 40: Number of Pointed Pseudo-Triangulations](https://topp.openproblem.net/p40), statement and history of the named question.

[3] D. Randall, G. Rote, F. Santos and J. Snoeyink, *Counting triangulations and pseudo-triangulations of wheels*, Proceedings of the 13th Canadian Conference on Computational Geometry (2001), pp. 149–152. The exact wheel difference and the general question are discussed there. [Author PDF](https://page.mi.fu-berlin.de/rote/Papers/pdf/Counting%2Btriangulations%2Band%2Bpseudo-triangulations%2Bof%2Bwheels.pdf).

[4] O. Aichholzer, D. Orden, F. Santos and B. Speckmann, *On the number of pseudo-triangulations of certain point sets*, Journal of Combinatorial Theory, Series A 115 (2008), 254–278. [DOI](https://doi.org/10.1016/j.jcta.2007.06.002); [author preprint](https://arxiv.org/abs/math/0601747), Conjecture 1, Section 2 and subsequent chain-family sections.

[5] G. Rote, F. Santos and I. Streinu, *Pseudo-triangulations — a survey*, [arXiv:math/0612672](https://arxiv.org/abs/math/0612672), Theorems 2.5–2.7 (edge counts, maximality and pointedness), Section 3.4 (enumeration problems).

[6] H. Brönnimann, L. Kettner, M. Pocchiola and J. Snoeyink, *Counting and enumerating pointed pseudotriangulations with the greedy flip algorithm*, SIAM Journal on Computing 36 (2006), 721–739. [DOI](https://doi.org/10.1137/050631008).

[7] O. Aichholzer, F. Aurenhammer, H. Krasser and B. Speckmann, *Convexity minimizes pseudo-triangulations*, Computational Geometry 28 (2004), 3–10. [DOI](https://doi.org/10.1016/j.comgeo.2004.01.002).

[8] *Hexagon*, public preprint [2612.12658v1](https://hexagonmath.org/pdf/2612.12658v1), abstract-level claim on the stronger prescribed-pointedness monotonicity. Cited only to delimit the question, not as a source for any mathematical step or as an independently validated result.

[9] A. Pilz, E. Welzl and M. Wettstein, *From Crossing-Free Graphs on Wheel Sets to Embracing Simplices and Polytopes with Few Vertices*, 33rd International Symposium on Computational Geometry (SoCG 2017), article 54, [author paper](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.54/LIPIcs.SoCG.2017.54.pdf). See the wheel discussion on p. 3. This is distinct from the weighted graph-count identity used here.
