---
title: Three regimes of the hereditary Erdős–Ko–Rado problem
date: 2027-01-02
---

## Abstract

For a finite hereditary family with minimum facet size at least eight, we prove that every intersecting family of four-element faces of cardinality at most 64 is no larger than a largest four-star. The bound is strict for nontrivial families if the minimum facet size exceeds eight. Together with the stated bound of Frankl and Wang on four-uniform intersecting families of covering number four, this handles the entire covering-number-four case of Borg's conjecture at rank four. At minimum facet size ten, we also prove the strict star bound for every intersecting family of four-faces with covering number at least three and cardinality at least 11,697. Finally we prove the conjecture at every rank when distinct facets intersect in at most one point. These results use facet-overlap counts, an elementary weighted allocation to heavy three-element covers, and a minimum-transversal argument, respectively. The proofs do not settle the general conjecture, even at rank four.

## 1. Statement, notation and scope

A finite hereditary family $\mathcal H$ is a nonempty collection of finite sets closed under taking subsets. Its inclusion-maximal members are its **facets**. Every member is contained in a facet. Write

$$
\mu=\mu(\mathcal H)=\min\{|M|:M\text{ a facet of }\mathcal H\},\qquad
\mathcal H^{(r)}=\{H\in\mathcal H:|H|=r\}.
$$

For a point $x$, let $\mathcal H^{(r)}(x)=\{H\in\mathcal H^{(r)}:x\in H\}$, and let $\Delta_r=\max_x|\mathcal H^{(r)}(x)|$. An intersecting family is one in which every two members intersect. Its covering number $\tau(\mathcal A)$ (for $\mathcal A\ne\varnothing$) is the minimum cardinality of a subset of the ground set meeting every member. For a nonempty intersecting $r$-uniform family, $1\le\tau(\mathcal A)\le r$. A family is trivial if some point belongs to every member, in which case the star bound is immediate. We use “strict” in its usual sense: a nontrivial family has size strictly less than $\Delta_r$; any family attaining $\Delta_r$ is then a full largest star.

Borg proposed the hereditary uniform version of the Erdős–Ko–Rado problem in his 2007 thesis [1, Conjecture 1.3.5, printed p. 12] and restated it in [2, Conjecture 1.7, p. 169]: if $\mu\ge2r$, then $\mathcal H^{(r)}$ has the EKR property, strictly if $\mu>2r$. This generalizes the Holroyd–Talbot conjecture [3] for the independence complex of a graph. It is distinct from the nonuniform Chvátal conjecture and from Borg's stronger conjecture about unions of levels.

**Theorem A (small rank-four families).** Let $\mu\ge8$ and let $\mathcal A\subseteq\mathcal H^{(4)}$ be intersecting with $|\mathcal A|\le64$. Then $|\mathcal A|\le\Delta_4$, strictly if $\mu>8$ and $\mathcal A$ is nontrivial. In particular these conclusions hold for every rank-four intersecting family with $\tau(\mathcal A)=4$.

**Theorem B (large rank-four families).** Let $\mu\ge10$, let $\mathcal A\subseteq\mathcal H^{(4)}$ be intersecting with $\tau(\mathcal A)\ge3$, and suppose $|\mathcal A|\ge11697$. Then $|\mathcal A|<\Delta_4$. The proof is uniform in the size of the ground set and the number of facets.

**Theorem C (linear facets).** Let $r\ge2$, let $\mu\ge2r$, and suppose that any two distinct facets of $\mathcal H$ intersect in at most one point. Then $\mathcal H^{(r)}$ is EKR, strictly if $\mu>2r$. Moreover, a nontrivial intersecting family using members of two or more facets is strictly smaller than a largest star even when $\mu=2r$.

Theorem A uses the reported bound $m(4)\le64$ only to deduce its final covering-number corollary, not to establish the cardinality-limited assertion. Theorem B uses the independent, classical-host extremal theorem of Frankl and Wang [7, Theorem 1.9]; the threshold here is a sufficient one, not a sharp threshold. Theorems A–C do not assert the missing medium-cardinality covering-number-three cases, and Theorem B has its residual scope relative to the declared general threshold $\mu\ge11$ at rank four only in the residual value $\mu=10$. Theorem C also applies to unbounded ranks.

## 2. The small-family regime

In this section put $\Delta=\Delta_4$. We need only consider $\Delta\le64$, since otherwise $|\mathcal A|<\Delta$. A facet of size at least ten alone gives a star with $\binom{9}{3}=84$ members; so all facets have size eight or nine.

For two distinct intersecting facets $F,G$ and $x\in F\cap G$, the union of their four-stars at $x$ has cardinality

$$
\binom{|F|-1}{3}+\binom{|G|-1}{3}-\binom{|F\cap G|-1}{3}.
\qquad (1)
$$

Throughout we set a binomial coefficient with nonnegative upper integer and larger lower integer equal to zero. Since neither facet contains the other, two nine-facets meeting in a point give at least $2\binom83-\binom73=77$ faces at that point. A meeting of an eight-facet and a nine-facet gives at least $\binom83+\binom73-\binom63=71$. Both are impossible. Thus every nine-facet is disjoint from every other facet.

Two intersecting eight-facets have intersection size at least six: if the size is at most five, (1) gives at least $2\binom73-\binom43=66$. The relation of nonempty intersection on the eight-facets is transitive. Indeed, if $F$ and $G$ meet, and $G$ and $J$ meet, then both intersections have size at least six in the eight-set $G$, hence $F\cap J$ is nonempty. Consequently each overlap component of eight-facets is a clique under intersection, and every two distinct members of it intersect in six or seven points. The unions of distinct overlap components are disjoint.

An intersecting nonempty family of four-faces lies in one such component or one isolated facet. To see this, choose a containing facet for each of its members. Every pair of the chosen facets meet because the corresponding faces meet. A face cannot belong to facets in two different overlap components.

We classify the overlap components of eight-facets when $\Delta\le64$.

### 2.1. A six-point intersection forces a two-facet component

Suppose $F,G$ are eight-facets with $|F\cap G|=6$. If there were a third facet $J$ in the same component, then $|F\cap J|,|G\cap J|\ge6$, so within $J$ some $x$ lies in $F\cap G\cap J$. At this point the triples in the links $F\setminus\{x\}$ and $G\setminus\{x\}$ number

$$
2\binom73-\binom53=60.
$$

Their common part $I$ has five points; their respective private parts $P,Q$ each have two points. If $J\setminus\{x\}$ contains a point outside their union, at least $\binom62=15$ more triples in the link of $x$ arise just by including that point in triples of $J\setminus\{x\}$. If $J\setminus\{x\}$ is contained in $I\cup P\cup Q$, it meets both $P$ and $Q$, since it has seven points and is distinct from the two original links. Put $p=|P\cap J|$ and $q=|Q\cap J|$. The number of its triples meeting both private parts is

$$
pq(7-p-q)+\binom p2q+p\binom q2
=pq\left(6-\frac{p+q}{2}\right)\ge5
\quad(1\le p,q\le2).
$$

These triples are absent from both original links. In either case the link has at least 65 triples, contrary to $\Delta\le64$. Thus the entire component consists of $F,G$.

The downset generated by $F,G$ is exactly the independence complex of the disjoint union of a complete bipartite graph $K_{2,2}$ (between the two private two-point parts) and six isolated vertices. Its minimum maximal-independent-set size is eight. The old EKR result of Borg and Holroyd on complete multipartite components with singletons applies with $r=4$ [4, Theorem 1.5]; the bound is in fact strict in this example, though only the weak bound is needed here. The stars counted in that restricted component are contained in the stars of $\mathcal H$. We do not claim this two-facet EKR theorem as new.

### 2.2. Seven-point intersections give compressed components

Suppose every pair of distinct eight-facets in a component meet in seven points. A component with one facet is a power set, so the classical EKR theorem applies. Otherwise fix $F,G$ and let $S=F\cap G$, $F=S\cup\{a\}$, $G=S\cup\{b\}$ with $|S|=7$.

For any other facet $J$ in the component, either $S\subseteq J$, or $J$ omits exactly one element of $S$ and contains both $a,b$. This follows from its intersections of size seven with $F,G$. If some $J$ does not contain $S$, every facet containing $S$ must add $a$ or $b$ in order to meet $J$ in seven points. Every facet not containing $S$ is contained in $F\cup G$. Thus either all facets contain the fixed seven-set $S$, or all facets are eight-subsets of the fixed nine-set $F\cup G$.

Both cases are compressed downsets on a suitably ordered ground set. Here compressed means closed under replacing any present point by a smaller absent point. In the first case order the common seven-set before the other points; the downset consists of sets using at most one point outside that seven-set. In the second case let $D\subseteq F\cup G$ be the set of omitted singleton labels of the facets. The downset consists of subsets not containing $D$; order all labels outside $D$ before those in $D$. A downward replacement cannot turn a set missing a label of $D$ into a set containing all of $D$. The compressed hereditary EKR theorem [2, Theorem 2.7, applied with $t=1$ and a single rank] proves the desired bound on the component.

### 2.3. Conclusion and covering number four

Every intersecting family in the small-star case is in a single component handled above. For $\mu>8$ all facets in this case are nine-facets and disjoint from the others, so the classical strict EKR theorem on one such facet [5, 6] gives strictness for a nontrivial family. If a facet of size at least ten exists or $\Delta>64$, strictness is already immediate. This proves the cardinality-limited assertion of Theorem A.

Frankl and Wang report the bound $m(4)\le64$ on the maximum cardinality of an intersecting four-uniform family of covering number four, in [7, equation (1.4), p. 2]; the same bound is stated in [8, p. 2]. Both texts credit “Intersecting $k$-graphs and pseudo sunflowers,” listed as forthcoming, for the upper bound. We cite the upper bound as stated by the authors in these public mathematical sources; we have not separately obtained that forthcoming work. Applying it to $\mathcal A$ gives the final corollary of Theorem A. This is an application to an arbitrary hereditary host, not an improvement to $m(4)$ itself.

## 3. The large-family regime at rank four

In this section $\mu\ge10$ and $\mathcal A$ is an intersecting family of four-faces with $\tau(\mathcal A)\ge3$. The cardinality threshold will follow from a uniformly bounded set of exceptional faces and a positive surplus on the remaining faces.

### 3.1. Heavy triples and exceptions

Call a triple heavy if it occurs in at least five distinct members of $\mathcal A$. Let $\mathcal B$ be the family of heavy triples, and let $b=|\mathcal B|$. Every heavy triple $T$ meets every member $A$ of $\mathcal A$: if $A\cap T$ were empty, the five distinct fourth points of the five members containing $T$ would all have to belong to the four-set $A$. Furthermore, two heavy triples cannot be disjoint. If $T,U$ were disjoint, every member containing $T$ would need a fourth point in $U$, which has just three points. Thus the triples in $\mathcal B$ are themselves pairwise intersecting.

Frankl and Wang [7, Theorem 1.9] show that an intersecting four-uniform family on $n\ge9$ points with covering number at least three has size at most

$$
13n-69.
\qquad (2)
$$

This is their exact classical-host extremal theorem, not a statement about hereditary hosts. To apply it here, adjoin $M$ new points and add to $\mathcal A$ every four-set $T\cup\{y\}$ with $T\in\mathcal B$ and $y$ one of the new points. All the added sets meet every original member, and pairwise meet each other, by the heavy-triple observations. The enlarged family still has covering number at least three, because it contains $\mathcal A$. If the original ground set has $n$ points, (2) gives $|\mathcal A|+bM\le13(n+M)-69$ for sufficiently large $M$. Taking $M$ arbitrarily large proves

$$
b\le13.
\qquad (3)
$$

For completeness, the number of members of $\mathcal A$ that contain no heavy triple is bounded by a short branching argument. Start with any member $A_0\in\mathcal A$. Each member meets $A_0$, so branch on its choice of a point there. For each selected single point, fix a member of $\mathcal A$ disjoint from that point, and branch on a point of this member. For every selected two-set, fix a member disjoint from both of its points and branch once more. The witnesses exist by $\tau(\mathcal A)\ge3$. Each branch has at most four choices, and the selected points are distinct. Every member of $\mathcal A$ contains some leaf triple, giving a family of at most $4^3=64$ distinct leaf triples. Every heavy triple itself meets every branching witness, so a path can be followed inside that triple, proving that every heavy triple is a leaf. Each nonheavy leaf is contained in at most four members. In particular

$$
\big|\{A\in\mathcal A: A\text{ contains no heavy triple}\}\big|
\le4(64-b).
\qquad (4)
$$

If $b=0$, (4) gives $|\mathcal A|\le256$, outside the regime in Theorem B. Assume henceforth that $1\le b\le13$. Put $S=\bigcup_{T\in\mathcal B}T$. Every heavy triple intersects the first one, and each further triple adds at most two points; hence $|S|\le2b+1$. A member containing a heavy triple and wholly in $S$ is counted by some choice of that triple and one extra point in $S$. Thus the number of members not counted as heavy triples plus a point outside $S$ is at most

$$
N_b=4(64-b)+2b(b-1)\le516
\quad(1\le b\le13).
\qquad (5)
$$

In particular only a constant number of faces are left unpaid by the following outside-point allocation.

### 3.2. Allocating the stars to outside points

For $x\in S$, let $d_{\mathcal B}(x)$ denote its degree in $\mathcal B$, and use the probability weights

$$
w_x=\frac{d_{\mathcal B}(x)}{3b}.
$$

For an outside point $y\notin S$, let

$$
\mathcal C=\mathcal C_y=\{T\in\mathcal B:T\cup\{y\}\in\mathcal A\},\qquad c=|\mathcal C|.
$$

We only need $y$ with $c\ge1$. Put $U=\bigcup_{T\in\mathcal C}T$. For $x\in S$, define

$$
W_{x,y}=\sum_{\substack{H\in\mathcal H^{(4)}\\x,y\in H}}
\frac1{|H\setminus S|}.
\qquad (6)
$$

This is not the ordinary size of a star; it is the part of the star allocated to the particular outside point $y$. Summing over all outside points counts every star member with at least one such point exactly once. Summing over only the outside points with $\mathcal C_y\ne\varnothing$ can only decrease this sum. Thus

$$
\Delta_4\ge\sum_{x\in S}w_x|\mathcal H^{(4)}(x)|
\ge\sum_{\substack{y\notin S\\\mathcal C_y\ne\varnothing}}\sum_{x\in S}w_xW_{x,y}.
\qquad (7)
$$

We show that each outside point pays for every member of $\mathcal A$ of the form $T\cup\{y\}$ with $T\in\mathcal B$, with a margin of at least $3/5$.

Fix $y$, and a point $x\in U$. Let $d=d_{\mathcal C}(x)\ge1$. Choose a triple $T\in\mathcal C$ containing $x$. The face $T\cup\{y\}$ extends to a facet of size at least ten, and we may choose ten points of that facet containing $T\cup\{y\}$. If this ten-set has $a$ points in $S$, where $a\ge3$, the eight points other than $x,y$ consist of $a-1$ core points and $9-a$ outside points. All pairs from these eight points give four-faces containing $x,y$, with respective weights $1,1/2,1/3$ according to whether zero, one or two of the pair are outside $S$. The contribution to (6) is therefore

$$
f(a)=\binom{a-1}{2}+\frac{(a-1)(9-a)}2+\frac{\binom{9-a}{2}}3.
\qquad (8)
$$

This is at least $f(3)=12$: replacing an outside point among the eight by a core point can only increase the weights of the pairs containing it. Similarly $f(a)\ge f(4)=83/6$ if $a\ge4$.

If $d\ge2$, the triples of $\mathcal C$ through $x$ involve at least three distinct other core points. If the ten-set chosen above has four or more core points, (8) gives $W_{x,y}\ge83/6$. Otherwise one of the other core points, say $z$, is not in that ten-set. There is a face of $\mathcal A$ containing $x,y,z$, obtained from a triple of $\mathcal C$ through $x,z$. A ten-set in a containing facet of that face supplies at least seven further pairs $\{z,v\}$ after $x,y$ are fixed. They are absent from the first ten-set's contribution, and each has weight at least $1/2$ because $z$ is a core point. So again $W_{x,y}\ge83/6$.

A separate useful lower bound involves the number $q$ of distinct other core points that occur in triples of $\mathcal C$ through $x$. Let $Q$ denote this set of points. Each of its points $z$ occurs in some face of $\mathcal A$ with $x,y$, so a ten-set in a containing facet shows that $z$ has at least seven partners $v$ for which $\{x,y,z,v\}\in\mathcal H^{(4)}$. For such a pair $\{z,v\}$ of points other than $x,y$, its weight in (6) is at least one-half its number of incidences with $Q$: if both are in $Q$ the weight is one, if only one is in $Q$ the weight is at least one-half, and pairs disjoint from $Q$ contribute nonnegatively. Summing all pairs gives

$$
W_{x,y}\ge \frac{7q}{2},\qquad d\le\binom q2.
\qquad (9)
$$

Combining (8), the additional bound for $d\ge2$, and (9) gives

$$
W_{x,y}\ge12+\frac25(d-1),\qquad 1\le d\le13.
\qquad (10)
$$

Indeed for $d=1$ use 12, for $d=2,3$ use $83/6$, and for $4\le d\le6$, $7\le d\le10$, and $11\le d\le13$ use (9) with $q\ge4,5,6$ respectively, giving lower bounds $14,35/2,21$. All of these dominate the right side of (10).

### 3.3. Uniform surplus and threshold

All $c$ triples of $\mathcal C$ lie inside $U$ and each heavy triple outside $\mathcal C$ intersects $U$. Hence

$$
\sum_{x\in U}d_{\mathcal B}(x)\ge3c+(b-c)=2c+b.
\qquad (11)
$$

Every ordered pair of distinct triples in $\mathcal C$ contributes at least one to the sum of their vertex incidences counted as ordered-pair intersections. Since $d_{\mathcal B}(x)\ge d_{\mathcal C}(x)$ and $d_{\mathcal C}(x)-1\ge0$ on $U$, it follows that

$$
\sum_{x\in U}d_{\mathcal B}(x)(d_{\mathcal C}(x)-1)
\ge
\sum_{x\in U}d_{\mathcal C}(x)(d_{\mathcal C}(x)-1)
\ge c(c-1).
\qquad (12)
$$

Multiply (10) by the weights $w_x$ and use (11)–(12). We get

$$
\sum_{x\in S}w_xW_{x,y}
\ge 4+\frac{8c}{b}+\frac{2c(c-1)}{15b}.
$$

For $1\le c\le b\le13$, subtracting $c$ from this expression gives at least $3/5$. To check this, fix $c$ and replace $b$ by 13, which cannot increase the expression. At $b=13$ the difference of consecutive values of the resulting surplus is $(4c-75)/195<0$ for $c=1,\ldots,12$. The minimum is therefore at $c=13$, and is precisely $3/5$.

Let $L=|\{y\notin S:\mathcal C_y\ne\varnothing\}|$. Each face of $\mathcal A$ containing a heavy triple and one outside point is counted by exactly one pair $(y,T)$ with $T\in\mathcal C_y$. Equations (5) and (7) consequently give

$$
|\mathcal A|\le516+\sum_y|\mathcal C_y|,\qquad
\Delta_4\ge\sum_y|\mathcal C_y|+\frac35 L.
\qquad (13)
$$

If $L>860$, the second inequality strictly exceeds the first since $(3/5)860=516$. If $L\le860$, then $|\mathcal C_y|\le13$ for each $y$, so the first inequality gives $|\mathcal A|\le516+13\cdot860=11696$. This proves Theorem B. Notice that neither a bound on the total number of vertices of $\mathcal H$ nor a finite host enumeration was used.

## 4. Every rank for linear facets

Let $r\ge2$, $\mu\ge2r$, and assume distinct facets intersect in at most one point. A face of size $r$ is in exactly one facet. Let $\mathcal A$ be a nonempty nontrivial intersecting family of $r$-faces; let $t=\tau(\mathcal A)$ so $2\le t\le r$. If its members all lie in one facet, the ordinary EKR theorem on that facet proves the result, including strictness when $\mu>2r$.

Otherwise let $F_1,\ldots,F_k$, $k\ge2$, be the distinct facets carrying members of $\mathcal A$, and put $\mathcal A_i=\mathcal A\cap\binom{F_i}{r}$ and $m_i=|F_i|$. Every pair of these facets meets in exactly one point, say $x_{ij}$; all members in either $\mathcal A_i$ or $\mathcal A_j$ contain $x_{ij}$ since they must meet one another. In particular the set

$$
R_i=\{x_{ij}:j\ne i\}
$$

is contained in each member of $\mathcal A_i$ and meets every member of each other $\mathcal A_j$. Because $k\ge2$, it is nonempty and also meets $\mathcal A_i$. Thus $R_i$ is a cover of $\mathcal A$ and $|R_i|\ge t$. Consequently

$$
|\mathcal A_i|\le\binom{m_i-t}{r-t}.
\qquad (14)
$$

Fix a minimum cover $C$ of $\mathcal A$ with $|C|=t$. Since $C$ meets at least one member of every $\mathcal A_i$, it meets every $F_i$. Choose one point $z_i\in C\cap F_i$. The full star at $z_i$ within the power set of $F_i$ has $\binom{m_i-1}{r-1}$ members of rank $r$. All these members belong to $\mathcal H^{(r)}(z_i)$. Members from different chosen facets are distinct, since $r\ge2$ and distinct facets meet in at most one point, even if some of the selected centres coincide. Summing the full stars of $\mathcal H$ over $C$ therefore gives

$$
t\Delta_r\ \ge\ \sum_{z\in C}|\mathcal H^{(r)}(z)|
\ \ge\ \sum_{i=1}^k\binom{m_i-1}{r-1}.
\qquad (15)
$$

Because $m_i\ge2r$ and $2\le t\le r$,

$$
\frac{\binom{m_i-1}{r-1}}{\binom{m_i-t}{r-t}}
=\prod_{j=1}^{t-1}\frac{m_i-j}{r-j}>2^{t-1}\ge t.
$$

Combine with (14)–(15) to get $t\Delta_r>t\sum_i|\mathcal A_i|=t|\mathcal A|$. This proves the strict spanning-facets assertion of Theorem C, and the other parts follow as above. Empty or trivial families satisfy the weak bound without the cover argument. The case $r=1$ is immediate in every hereditary family.

### 4.1. An affine-line family with unbounded parameters

For $q=2^s\ge8$ and $d\ge2$, consider the hereditary family on the points of affine space $\mathbb F_q^d$ with all its affine lines as facets. These facets have cardinality $q$, meet in at most one point, and every point lies in $(q^d-1)/(q-1)>2$ facets. No point is in all facets. Theorem C applies in particular to $r=q/2$, at the exact boundary $\mu=2r$. Both $r$ and the dimension can be arbitrarily large.

There are nontrivial intersecting families of faces in these hosts beyond the elementary small-diversity or two-point-cover situations. Here is an explicit family. Inside the projective plane over $\mathbb F_q$, take the seven points and seven lines of its subplane over $\mathbb F_2$ (the Fano plane). Choose a line at infinity with equation

$$
X+\alpha Y+\beta Z=0,
$$

where $1,\alpha,\beta$ are linearly independent over $\mathbb F_2$, possible since $s\ge3$. The line contains no Fano point. In its affine complement, the seven Fano lines become seven distinct affine lines, each with exactly three Fano points and all pairwise intersections at Fano points. Identify this affine plane with an affine two-flat of $\mathbb F_q^d$.

On each selected line, take every $r$-set containing its three Fano points, and let $\mathcal A$ be their union. With $N=\binom{q-3}{r-3}$, the family has $7N$ members and is intersecting: distinct selected lines meet at the Fano point included in both respective faces. Any Fano line's three points form a cover. Two points meet at most five of the seven Fano line cores; if either is outside the Fano set it meets no core. For an uncovered core, an allowed tail avoiding those two points can be chosen because $q-5\ge r-3$. Thus $\tau(\mathcal A)=3$. A Fano point is in three selected cores and has degree $3N$; any other point is on at most one selected line and has degree at most $N$. Therefore the diversity $|\mathcal A|-\max_x d_{\mathcal A}(x)$ is $4N>r$ (since $1\le r-3<q-3$, $N\ge q-3$).

The host does not have bounded vertex-facet multiplicity two or a common facet vertex, and this example uses covering number three and diversity exceeding the rank. At $q=8$ its rank is four and its minimum facet size is eight. At larger $q$ it illustrates the unbounded-rank scope at the exact boundary. The seven-point trace is not a two-point cover. We do not infer that no other known argument could cover a particular example.

## 5. Earlier results and priority boundaries

The original uniform conjecture [1, 2] concerns the full hereditary uniform layer. The classical EKR theorem on power sets and its strict form [5, 6], the compressed case of Borg [2], and the EKR theorem for graph-independent-set families with complete multipartite components and isolated vertices [4] are used as earlier results in Section 2. The two numerical intersecting-family results credited to Frankl and Wang [7, 8] are about all four-sets of an ordinary ground set: here their role is respectively to handle the bounded-size maximum-covering-number case and to bound the number of heavy triples. Neither classical-host result is claimed as new. The arithmetic in Section 3 is a separate weighted count of actual star members in a hereditary host.

The original paper [2, Theorem 2.1 and Corollary 2.2] supplied a larger sufficient minimum facet size, equal to 112 at rank four. It also established the compressed case already cited. Kupavskii [9] improved the asymptotic general sufficient threshold, and Hurlbert's survey [10] documents extensive graph-specific progress on Holroyd–Talbot. Near-cone, shifted-complex and associated graph results are also part of the earlier literature; see [11]. They are not being redescribed as new.

Several December 2026 publicly posted claims are particularly relevant. We credit their declared scopes, whether or not subsequently independently verified:

* Liu [12] asserts a strict single-layer bound for minimum facet size at least $\lceil133r/50\rceil$, including all rank-four instances from minimum facet size eleven. The associated problem record [13] also declares the rank-at-most-three and two-point-cover branches at minimum facet size $2r$, strict above that boundary. Thus the general $\mu\ge11$ portion of Theorem B is already claimed; the remaining assertion here is at $\mu=10$.
* Peng and Wu [14] declare the hereditary triple case, families having a two-point cover, independent exception wedges including diversity at most $r$, unions of $2r$-facets with vertex multiplicity at most two, the common-facet-vertex case under their stated overlap bound, and certain bounded-core trace criteria (at the stated size-dependent threshold). We do not claim any of these scopes as new. Their declared results do not assert the theorem for unrestricted linear facets with arbitrary vertex-facet multiplicity, nor the rank-four cardinality regimes considered here.
* The earlier December preprint [15] claims a general linear threshold of $(2+\sqrt2)r$ for unions of levels and further stability and truncation results. Those are separate bounds. The scope here is neither weighted unions of levels nor the nonuniform hereditary EKR problem. The graph-specific claims surveyed in [10], including complete multipartite union cases and more recent graph subclasses, do not establish the arbitrary hereditary-host assertions proved here.

These comparisons use primary statements, the public title/abstract and problem-scope records of the recent overlapping claims, and a bounded repository and literature screen. The proofs of the recent overlapping AI-assisted submissions were not used. The comparisons are not a claim of absolute priority. In particular the medium-cardinality rank-four, covering-number-three range, as well as the general unstructured hereditary conjecture, is not resolved here.

## 6. Exact finite illustration

The companion program uses only standard-library integer and rational arithmetic. It verifies the numerical overlap-six step for the local representative configurations, checks the Johnson-clique dichotomy on a finite example, checks the weight and surplus arithmetic for every integer pair in the stated finite range, tests the binomial inequality on a range of parameters, and constructs the Fano example over the field with eight elements. The full unbounded arguments are in Sections 2–4; the program is an illustration and a regression check, not a substitute for those proofs. Run the program with Python 3. The saved verification log is its actual stdout.

~~~
from fractions import Fraction as Q
from itertools import combinations
from math import comb

def choose_set(s,k):
    return {frozenset(c) for c in combinations(sorted(s),k)}

def star_union(facets,x,r=4):
    return set().union(*(choose_set(f-{x},r-1) for f in facets if x in f))

# Overlap bounds and exact third-facet supplement.
assert min(2*comb(7,3)-comb(s-1,3) for s in range(1,6)) == 66
assert 2*comb(8,3)-comb(7,3)==77
assert comb(8,3)+comb(7,3)-comb(6,3)==71
F=frozenset(range(8)); G=frozenset([0,1,2,3,4,5,8,9])
assert len(star_union([F,G],0))==60
vals=[]
for H in choose_set(range(12),8)-{F,G}:
    if 0 in H and len(H&F)>=6 and len(H&G)>=6:
        vals.append(len(star_union([F,G,H],0)))
assert vals and min(vals)==65
print("overlap-six supplement:",len(vals),"third facets; minimum star",min(vals))

# Johnson clique dichotomy tested for all candidates relative to the first pair.
A=frozenset(range(8)); B=frozenset([0,1,2,3,4,5,6,8]); S=A&B
cand=[C for C in choose_set(range(11),8)-{A,B}
      if len(C&A)==len(C&B)==7]
assert all(S<=C or C<=A|B for C in cand)
for C,D in combinations(cand,2):
    if len(C&D)==7 and not S<=C:
        assert D<=A|B
print("Johnson-clique local cases:",len(cand))

# Exact weights, degree estimates, and surplus arithmetic.
def fw(a):
    return Q(comb(a-1,2))+Q((a-1)*(9-a),2)+Q(comb(9-a,2),3)
assert min(fw(a) for a in range(3,10))==12
assert min(fw(a) for a in range(4,10))==Q(83,6)
for d in range(1,14):
    q=next(q for q in range(2,14) if comb(q,2)>=d)
    w=max(Q(12),Q(7*q,2),Q(83,6) if d>=2 else Q(0))
    assert w>=12+Q(2,5)*(d-1)
margins=[(Q(4)+Q(8*c,b)+Q(2*c*(c-1),15*b)-c,b,c)
         for b in range(1,14) for c in range(1,b+1)]
assert min(margins)==(Q(3,5),13,13)
unpaid=max(4*(64-b)+2*b*(b-1) for b in range(1,14))
assert unpaid==516 and 516+13*860==11696
print("large-family constants: surplus",min(margins)[0],
      "unpaid",unpaid,"strict size >=",11697)

# Exact factorial inequalities used for the linear-facet theorem.
for r in range(2,25):
    for t in range(2,r+1):
        for m in range(2*r,2*r+13):
            assert comb(m-1,r-1)>t*comb(m-t,r-t)
print("linear-facet binomial regression: PASS")

# A Fano configuration in the affine plane over F_8, polynomial t^3+t+1.
def mul(a,b):
    s=0
    while b:
        if b&1: s^=a
        b>>=1; a<<=1
        if a&8: a^=0b1011
    return s
def inv(a):
    return next(b for b in range(1,8) if mul(a,b)==1)
def div(a,b): return mul(a,inv(b))
bits=[(i>>2&1,i>>1&1,i&1) for i in range(1,8)]
core=set()
for x,y,z in bits:
    h=x^mul(2,y)^mul(4,z)
    assert h
    core.add((div(y,h),div(z,h)))
assert len(core)==7
lines=[]
points={(x,y) for x in range(8) for y in range(8)}
for a,b,c in bits:
    line=frozenset((x,y) for x,y in points
         if (a^mul(mul(a,2)^b,x)^mul(mul(a,4)^c,y))==0)
    assert len(line)==8 and len(line&core)==3
    lines.append(line)
assert len(set(lines))==7
assert all(len(A&B)==1 and A&B<=core for A,B in combinations(lines,2))
fam=set()
for L in lines:
    C=L&core
    for y in L-C:
        fam.add(frozenset(C|{y}))
assert len(fam)==35 and all(A&B for A,B in combinations(fam,2))
support=set().union(*fam)
assert all(any(not (A&set(T)) for A in fam)
           for T in combinations(support,2))
assert all(A&(lines[0]&core) for A in fam)
max_degree=max(sum(x in A for A in fam) for x in support)
assert max_degree==15 and len(fam)-max_degree==20
print("Fano F8 witness: edges",len(fam),"cover 3; diversity",20)
print("All illustrative exact checks passed.")
~~~

## References

[1] P. Borg, *Some set intersection theorems of extremal type*, PhD thesis, The Open University, 2007, Conjecture 1.3.5, printed p. 12. [Author thesis](https://oro.open.ac.uk/64072/1/13890019.pdf#page=24).

[2] P. Borg, *Extremal t-intersecting sub-families of hereditary families*, Journal of the London Mathematical Society 79(1) (2009), 167–185, especially Conjectures 1.7 and 2.6, Theorems 2.1 and 2.7, Corollary 2.2. [DOI](https://doi.org/10.1112/jlms/jdn062); [author copy](https://staff.um.edu.mt/peter.borg/publications/jdn062.pdf).

[3] F. C. Holroyd and J. Talbot, *Graphs with the Erdős–Ko–Rado property*, Discrete Mathematics 293 (2005), 165–176. [DOI](https://doi.org/10.1016/j.disc.2004.08.028).

[4] P. Borg and F. Holroyd, *The Erdős–Ko–Rado properties of various graphs containing singletons*, Discrete Mathematics 309(9) (2009), 2877–2885, especially Theorem 1.5 in the [author manuscript, p. 3](https://oro.open.ac.uk/17514/1/P_Borg_and_F_Holroyd.pdf#page=3), recalling their earlier double-partition theorem. [DOI](https://doi.org/10.1016/j.disc.2008.07.021).

[5] P. Erdős, C. Ko and R. Rado, *Intersection theorems for systems of finite sets*, Quarterly Journal of Mathematics 12 (1961), 313–320. [DOI](https://doi.org/10.1093/qmath/12.1.313).

[6] A. J. W. Hilton and E. C. Milner, *Some intersection theorems for systems of finite sets*, Quarterly Journal of Mathematics 18 (1967), 369–384. [DOI](https://doi.org/10.1093/qmath/18.1.369).

[7] P. Frankl and J. Wang, *Intersecting families with covering number three II*, arXiv:2605.08603v1 (2026), equation (1.4), Theorem 1.9, and the specialization of its sharp bound to $k=4$, $n\ge9$. [Preprint](https://arxiv.org/abs/2605.08603v1).

[8] P. Frankl, J. Wang, Y. Yang and Y. Zhang, *The maximum size of intersecting k-graphs with covering number k*, arXiv:2610.37315v1 (2026), p. 2. [Preprint](https://arxiv.org/abs/2610.37315v1).

[9] A. Kupavskii, *Intersection theorems for uniform subfamilies of hereditary families*, arXiv:2311.02246v1 (2023). [Preprint](https://arxiv.org/abs/2311.02246v1).

[10] G. Hurlbert, *A Survey of the Holroyd-Talbot Conjecture*, arXiv:2501.16144v4 (2026). [Preprint](https://arxiv.org/abs/2501.16144v4).

[11] D. Bulavka and R. Woodroofe, *Strict Erdős–Ko–Rado theorems for simplicial complexes*, arXiv:2503.15608v2 (2025), near-cone theorem. [Preprint](https://arxiv.org/abs/2503.15608v2).

[12] Q. Liu, *Intersecting Uniform Layers of Hereditary Families: A Strict Star Bound at 2.66r*, aiXiv:2612.07691 (20 December 2026), [public abstract](https://aixiv.online/abs/2612.07691). Declared overlapping scope, not used as a proved lemma here.

[13] aiXiv, *Borg's hereditary EKR conjecture*, [public problem-scope record](https://aixiv.online/problems/borgs-hereditary-ekr-conjecture), checked 2 January 2027.

[14] Q. Peng and P. Wu, *Exterior-rank sampling, cross-intersecting hereditary families, and the Holroyd–Talbot conjecture*, aiXiv:2612.03338 (10 December 2026), [public abstract](https://aixiv.online/abs/2612.03338). Declared overlapping scope, not used as a proved lemma here.

[15] Q. Peng and P. Wu, *A universal linear threshold for hereditary Erdős–Ko–Rado theorems*, aiXiv:2612.03253 (9 December 2026), [public abstract](https://aixiv.online/abs/2612.03253). Declared overlapping scope, not used as a proved lemma here.

---

AI-assisted mathematical research, with independent internal AI mathematical and source review and exact illustrative verification. Not externally peer reviewed.
