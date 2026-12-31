---
title: "Affine-plane counterexamples to Chowdhury’s auxiliary conjecture and the eventual Frankl–Füredi two-shadow theorem for intersection size two"
---

## Abstract

The Frankl–Füredi conjecture (1991) asks whether a nontrivial exact $\lambda$-intersecting family of $m$ sets always covers at least $\binom m2$ pairs of ground elements. For $\lambda=2$, Chowdhury (2011) proved that the inequality follows from the sufficient second-moment condition $\sum_{F}\binom{|F|}{2}\ge m(m-1)$, and conjectured that a known seven-block Ryser family is its only nontrivial exception. We give an infinite family of counterexamples to her auxiliary conjecture, using affine planes of order $q$ for every prime power $q\ge4$. They still satisfy the original two-shadow conjecture. We prove the original conjecture for all nontrivial exact 2-intersecting families with at least 10,000 members, without uniformity assumptions. We also prove it in the stated small-block, fixed-minimum-size and high-degree ranges. The small-block and fixed-minimum-size results satisfy Chowdhury's stronger sufficient condition, apart from the explicitly identified seven-block configuration; the eventual theorem and high-degree result do not impose that condition. For intersection parameter two, a finite range of smaller numbers of members remains unresolved; we do not claim the full conjecture, nor a result for every intersection parameter.

## 1. The two distinct conjectures

Let $\mathcal F$ be a finite family of distinct subsets of a finite set $X$, of size $m$. We may take $X=\bigcup_{F\in\mathcal F}F$ without loss of generality. A family is exact $\lambda$-intersecting if $|F\cap F'|=\lambda$ for any two distinct $F,F'\in\mathcal F$. It is nontrivial if $\bigcap_{F\in\mathcal F}F=\varnothing$. Its two-shadow is

$$
\partial^2\mathcal F=\bigcup_{F\in\mathcal F}\binom F2 .
$$

Frankl and Füredi [1, Section 4, p. 106] posed the question of proving $|\partial^2\mathcal F|\ge\binom m2$ for a nontrivial exact $\lambda$-intersecting family, for positive integer $\lambda$. They proved it for $\lambda=1$. Chowdhury [2, Conjecture 1.1] restated the problem, studied the small intersection parameters, and proved it in particular for uniform exact 2-intersecting families (Theorem 1.3(i), using Hall's earlier uniform-family bound). Regular families and the case $|\bigcup\mathcal F|=m$ were known earlier, as recorded in [2, p. 2]. We will deal only with $\lambda=2$. A family with at most one member has the required trivial shadow bound; a nontrivial exact 2-intersecting family with at least two members necessarily has $m\ge3$ and $|F|\ge3$ for all $F$, as a 2-element member would be contained in every other member.

Put

$$
S(\mathcal F)=\sum_{F\in\mathcal F}\binom{|F|}{2},\qquad M=\binom m2.
$$

Chowdhury [2, Theorem 1.2] established that

$$
S(\mathcal F)\ge 2M\quad\Longrightarrow\quad
|\partial^2\mathcal F|\ge M
\tag{1}
$$

in the exact 2-intersecting case. For clarity, this implication has a short direct proof. Let $a_j$ count pairs of elements contained in exactly $j$ members. Then

$$
S(\mathcal F)=\sum_{j\ge1}ja_j,\qquad
M=\sum_{j\ge1}\binom j2 a_j,\qquad
|\partial^2\mathcal F|=\sum_{j\ge1}a_j .
$$

The second identity uses the fact that each pair of distinct members has precisely one common pair of elements. Since $j-\binom j2\le1$ for all integers $j\ge1$, the shadow is at least $S(\mathcal F)-M$, proving (1). This is the $\lambda=2$ specialization of the older sufficient condition, not a new theorem.

The auxiliary Conjecture 1.4 of [2, p. 3] asserts that a nontrivial exact 2-intersecting family satisfies $S(\mathcal F)\ge 2M$ except for the known nonuniform Ryser seven-block family, understood up to relabelling. A workshop problem by Chowdhury [3, Problem (6), printed p. 13] explicitly asks the same inequality for $m<|X|$, and gives the same exceptional-family restatement. The 2012 REGS problem page [4, Conjecture 2] also states the auxiliary conjecture. The two conjectures are different; failure of (1)'s sufficient hypothesis does not imply failure of the two-shadow conclusion.

## 2. An infinite family refuting the auxiliary conjecture

**Theorem 1.** For every prime power $q\ge4$ there is a nontrivial nonuniform exact 2-intersecting family $\mathcal F_q$ with $m=q^2+1$ and $|X|=q(q+1)+1>m$, satisfying

$$
\begin{aligned}
S(\mathcal F_q)&=q^2\binom{q+2}{2}+\binom{2q}{2},\\
m(m-1)-S(\mathcal F_q)&=\frac{q(q^3-3q^2-4q+2)}{2}>0,\\
|\partial^2\mathcal F_q|&=q^2\binom{q+1}{2}+2q^2>\binom m2 .
\end{aligned}
\tag{2}
$$

In particular, this refutes [2, Conjecture 1.4], even in the $m<|X|$ formulation of [3]. It does not refute [1] or [2, Conjecture 1.1].

**Proof.** Work with the affine plane over the finite field of order $q$. Its points are the elements of $\mathbb F_q^2$. Its lines are the sets $x=a$ for $a\in\mathbb F_q$ and the sets $y=bx+c$ for $b,c\in\mathbb F_q$. Thus it has $q^2$ points, $q(q+1)$ lines, and $q+1$ parallel classes of $q$ lines each. Every point is on precisely one line of each class; two distinct points are on precisely one common line, and two nonparallel lines intersect at a unique point.

Here the ground elements are the **lines**, together with a new symbol $z$. For each affine point $P$ let $F_P$ consist of $z$ and the $q+1$ lines through $P$. Let $B$ consist of all lines from two distinct parallel classes, for example the vertical lines and the lines of slope zero. Form

$$
\mathcal F_q=\{F_P:P\in\mathbb F_q^2\}\cup\{B\}.
$$

For different affine points $P,Q$, their blocks intersect in $z$ and the line through both points. Each $F_P$ meets $B$ in exactly the line through $P$ from each of the chosen two classes. Distinct point blocks are distinct because they have size $q+2>2$ and pairwise intersection size two; $B$ differs from each point block because $z\notin B$. The entire common intersection is empty: the only symbol incident with every point block is $z$, since no line contains every affine point, and $z$ is absent from $B$. Each point block has size $q+2$, while $|B|=2q$, so the family is nonuniform for $q\ge4$. Every line is represented and $z$ is represented. This verifies all the hypotheses, with no padding of the ground set, and gives $m=q^2+1$ and $|X|=q(q+1)+1$.

The first two equalities in (2) follow by counting these block sizes. Strict positivity follows because

$$
q^3-3q^2-4q+2=q(q-4)(q+1)+2>0
$$

when $q\ge4$. In particular $m\ge17$, so this is not the Ryser exception.

To calculate the shadow, the pairs involving $z$ are precisely all $q(q+1)$ pairs of $z$ with a line. Every pair of nonparallel lines meets at a unique point, giving exactly $q^2\binom{q+1}{2}$ such pairs across the point blocks without duplication. These are all nonparallel pairs. The block $B$ additionally supplies all pairs of parallel lines within either of its two classes, for $2\binom q2$ additional pairs; its cross-class pairs were already counted. Summing gives the third equality in (2), since $q(q+1)+2\binom q2=2q^2$. The difference from $\binom{q^2+1}{2}$ is $(q^3+3q^2)/2>0$. Hence the original shadow inequality remains satisfied by these counterexamples. Since prime powers occur in arbitrarily large sizes, this supplies infinitely many nonisomorphic counterexamples to the auxiliary conjecture.

## 3. Families with a small block

We next prove positive results for the main conjecture and, apart from the known Ryser exception, for the stronger moment inequality.

**Theorem 2.** If a nontrivial exact 2-intersecting family contains a set of size three or four, then $|\partial^2\mathcal F|\ge\binom m2$. In fact, $S(\mathcal F)\ge m(m-1)$ unless $\mathcal F$ is isomorphic to the known seven-block Ryser family cited in [2, p. 3].

### 3.1. A three-element block

Let $A$ be a block of size three. Every other block contains exactly one of the three pairs in $A$. Partition the other blocks into these three types, relabelling their multiplicities so that $a\ge b\ge c$. All types must occur: otherwise the intersection of their core pairs contains an element of $A$ common to the entire family. Hence $a\ge b\ge c\ge1$ and $m=1+a+b+c$.

For any block $F\ne A$ call $F\setminus A$ its petal. Within a type petals are pairwise disjoint, since those members already share two elements of $A$. Between distinct types petals meet in exactly one element, since those members share precisely one element of $A$. Consequently each petal of the first type has size at least $b$, and each petal of either other type has size at least $a$. This gives the lower bound

$$
S(\mathcal F)\ge 3+a\binom{b+2}{2}+(b+c)\binom{a+2}{2}.
\tag{3}
$$

Let $D(a,b,c)$ denote the right side of (3) minus $(a+b+c+1)(a+b+c)$, the target value. For fixed $a,b$, this is concave in $c$, so its minimum on $1\le c\le b$ occurs at an endpoint. At $c=1$, its change when increasing $b$ by one is

$$
D(a,b+1,1)-D(a,b,1)=\frac{a^2+2ab+3a-4b-6}{2}.
$$

This is nonnegative when $a\ge2$, as is apparent by writing the numerator as $a^2+3a-6+2b(a-2)$. If $a=1$ then all three counts are one. Thus $D(a,b,1)\ge D(a,1,1)=a-1\ge0$. At $c=b$, the change on increasing $a$ is

$$
D(a+1,b,b)-D(a,b,b)=\binom{b+2}{2}+2a(b-1)-2>0.
$$

The value at $a=b$ is $D(b,b,b)=(3b^2(b-3)+6)/2$, which is nonnegative for $b=1$ or $b\ge3$. If $b=2$, the value at $a=b=2$ is $-3$, while the next value at $a=3$ is positive. It follows that the only possible deficiency in (3) is when $a=b=c=2$. (Here the interval in $c$ has just the two endpoints.)

In this exceptional multiplicity case, $S(\mathcal F)\ge39$ and $m(m-1)=42$. All six petals have size at least two, and increasing any petal to size at least three increases the right side by at least four. Thus if $S(\mathcal F)<42$, all six petals have size two.

The two petals of the first type and the two of the second type intersect each other across types in a 2-by-2 array of four distinct points. Each of these four petals contains two points of this array, so their unions are the same four points. Each of the two petals of the third type must meet each of those four petals in one point; being disjoint from its type partner and of size two, these are precisely the two diagonals of the array. This determines the family up to relabelling: the three types are the three different partitions of the same four points into pairs, attached to the three pairs of $A$. Together with $A$, this is isomorphic to the seven-block Ryser example explicitly listed in [2]. Its shadow contains all three pairs of $A$, all twelve pairs between $A$ and the four outside points, and all six pairs of outside points. Hence the shadow has size $21=\binom72$. Otherwise (3) and (1) give the required bound.

### 3.2. A general bound using the size of the smallest block

The following result will also reduce the four-element case to a bounded integer calculation.

**Proposition 3.** Let $k=\min_{F\in\mathcal F}|F|\ge4$, put $d=\binom k2$, and suppose

$$
m\ge d(2d+2)+1.
\tag{4}
$$

Then $S(\mathcal F)\ge m(m-1)$, and therefore the two-shadow conjecture holds.

**Proof.** Take a smallest block $A$ of size $k$. Partition the other $m-1$ blocks by their intersection pair with $A$, into at most $d$ types. Let $r$ be the largest type multiplicity. Its $r$ blocks together with $A$ form a sunflower with common pair $P$, disjoint petals, and $R=r+1$ members. By the pigeonhole principle $r\ge(m-1)/d$, and (4) ensures $R\ge 2d+3$. Write $L=m-R$ for the number of remaining blocks. No remaining block contains both elements of $P$, because containing both would put it in this type. Nontriviality ensures $L\ge1$. Also

$$
m\le d(R-1)+1,\qquad L\le(d-1)R.
$$

Each remaining block meets all $R$ sunflower members in exactly two elements. If it contains one element of $P$, it contains at least one element from each of the $R$ disjoint petals and therefore has size at least $R+1$. If it contains no element of $P$, its size is at least $2R$.

If $L=1$, the sole remaining block must miss both elements of $P$ (otherwise one is universal), so $S(\mathcal F)\ge\binom{2R}{2}\ge R(R+1)=m(m-1)$. The inequality here uses $R\ge2$. If $L=2$, the $R$ sunflower members of size at least $k$ and the two remaining blocks give
$S(\mathcal F)\ge Rd+2\binom{R+1}{2}=Rd+R(R+1)\ge(R+2)(R+1)$ because $R(d-2)-2\ge0$.

For $3\le L\le(d-1)R$, ignore the nonnegative sunflower contribution and consider

$$
f(L)=L\binom{R+1}{2}-(R+L)(R+L-1).
$$

The function is concave in $L$, so it suffices to check the two endpoints. We have

$$
f(3)=\frac{R^2-7R-12}{2}\ge0
$$

as $d\ge6$ and $R\ge2d+3\ge15$. At the other endpoint,

$$
f((d-1)R)=R^2\left(\frac{(d-1)(R+1)}{2}-d^2\right)+dR
\ge R^2(d-2)+dR\ge0.
$$

This proves the proposition. In fact the proof gives the sufficient condition $R\ge2d+3$ directly, even if the global size threshold (4) is not imposed. For a fixed value of $k$, (4) covers the large-$m$ range without a bound on the maximum block size.

### 3.3. A four-element smallest block

Assume now that the smallest block has size four, and choose such a block $A=\{1,2,3,4\}$. There are six possible types, one for each pair of $A$. Two types are called opposite if their pairs are disjoint. This partitions the six types into three opposite pairs. Write $r_1,\ldots,r_6$ for the multiplicities, allowing zero, with opposite types paired as $(1,2),(3,4),(5,6)$. Within a type the petals are disjoint. Across different nonopposite types they meet in one point, and across opposite types they meet in two points. Hence, for a block of type $i$, its petal has size at least

$$
d_i=\max\left\{2,\max_{j\ne i} w_{ij}r_j\right\},
\qquad
w_{ij}=\begin{cases}
2&\text{if }i,j\text{ are opposite},\\
1&\text{otherwise}.
\end{cases}
\tag{5}
$$

The first term two comes from the assumption on the smallest block. If $s=\sum_i r_i=m-1$, then

$$
S(\mathcal F)\ge L(r):=6+\sum_i r_i\binom{d_i+2}{2}.
\tag{6}
$$

Let $a=\max_i r_i$. If $a\ge14$, the largest type yields a sunflower of $R=a+1\ge15=2\binom42+3$ members. Proposition 3's proof applies and yields the moment inequality. It remains to handle $1\le a\le13$, as there is at least one other block.

We give an exact finite integer certificate for this remaining range. The expression (6) is invariant under permuting the three opposite pairs and swapping the two entries in any of them. Order each pair $(x,y)$ by $0\le y\le x\le13$, and sort the three resulting pairs in nonincreasing lexicographic order. This is only a reduction of the expression, not a claim that all these swaps arise from a permutation of the four points. As a necessary condition for a nontrivial family, at least one opposite pair has both entries positive or at least three entries of the multiplicity vector are positive. Indeed, if only one or two mutually nonopposite types occur, their core pairs have a common element of $A$; it would then belong to every block. We can keep a superset of the realizable multiplicities and apply this necessary condition only.

The finite calculation below examines every such triple of ordered pairs and finds exactly the two deficient lower-bound patterns shown here:

- The sorted opposite-pair multiplicities $(4,0),(2,2),(2,2)$ give $s=12$, $L(r)=150$ and target $s(s+1)=156$.
- The sorted opposite-pair multiplicities $(2,1),(2,1),(2,1)$ give $s=9$, $L(r)=87$ and target $s(s+1)=90$.

For reproducibility, the complete elementary integer certificate consists of the following loops; they are also executed in the accompanying verification script. The tuple indices in this code are zero-based, so the opposite of index $i$ is $i$ xor $1$.

```python
from itertools import combinations_with_replacement
from math import comb
pairs = [(x, y) for x in range(14) for y in range(x + 1)]
for triple in combinations_with_replacement(pairs, 3):
    r = tuple(v for pair in reversed(triple) for v in pair)
    if sum(r) == 0:
        continue
    if not any(x*y for x, y in triple) and sum(v > 0 for v in r) < 3:
        continue
    d = [max([2] + [(2 if j == (i ^ 1) else 1)*r[j]
                    for j in range(6) if j != i]) for i in range(6)]
    L = 6 + sum(r[i]*comb(d[i]+2, 2) for i in range(6))
    s = sum(r)
    if L < s*(s+1):
        print(r, s, L, s*(s+1))
```

Every actual family in the bounded multiplicity range has an ordered vector in these loops, irrespective of its ground-set size or its other block sizes. Thus only these two patterns require further analysis. We exclude a deficient moment in either pattern by geometry of the petals rather than by enumerating set systems.

In the first pattern let the type of multiplicity four be the main type. Its four petals have size at least two. The other four active types each have multiplicity two; each of their eight petals has size at least four, since it meets each of the four disjoint main petals in one point. There are no blocks of the opposite type to the main type. Suppose $S(\mathcal F)<156$. Increasing the size of any of the eight nonmain petals from four to five increases the lower bound (6) by six, so all eight must have size exactly four. Increasing two of the main petals from two to three would increase the lower bound by eight, and increasing even one from two to four would increase it by nine. Hence at least three of the four main petals have size two.

Choose two nonmain types that are not opposite to each other; such a choice exists among the four types. The two disjoint four-element petals in the first chosen type each meet the four main petals in one point, so their union contains both points of each main petal of size two. A petal of the second chosen type meets all four main petals in one point each, and hence meets that union in at least three distinct points. But since the chosen types are not opposite, it meets each of the first type's two disjoint petals in exactly one point, so the intersection with their union has size two. This is a contradiction.

In the second pattern the three types of multiplicity two are pairwise nonopposite. Their petals have size at least two. The three types of multiplicity one are their respective opposites, and each has a petal of size at least four. If $S(\mathcal F)<90$, then every petal has exactly its indicated minimum size, because increasing any such size increases (6) by at least four. Each of the three two-petal types consists of two disjoint 2-element petals. Every petal of any other two-petal type meets both petals of the first type in one point and is of size two; hence all three types partition the same four outside points, as three different pairings. The sole petal of the opposite type meets each of the two petals of its two-petal type in two elements, so is their full four-element union. This holds for all three singleton types, whose petals must then be identical 4-element sets. The singleton blocks cannot intersect in exactly two elements, a contradiction.

We have proved $S(\mathcal F)\ge m(m-1)$ for all families with smallest block four. Together with Section 3.1 and (1) this proves Theorem 2. A family with a four-element block but a smaller three-element block is already covered by Section 3.1. The finite certificate in this section concerns bounded integer multiplicities after an all-input structural reduction; it is not a claim that testing finitely many hypergraphs proves the general conjecture.

## 4. A direct two-shadow bound from an almost universal point

The next result is not an implication of the moment inequality (1). Indeed the affine-plane counterexamples from Theorem 1 have a point belonging to all but one block.

**Theorem 4.** Suppose $\mathcal F$ is a nontrivial exact 2-intersecting family, with $m\ge3$, and a point $x$ is contained in $s=m-p$ blocks where $p\ge1$ is the number of blocks omitting $x$. If $p=1$, then the two-shadow conjecture holds. More generally it holds if $p\ge2$, $s\ge1$, and

$$
s\ge p^2-\frac92p+\frac32p\sqrt{4s+5}.
\tag{7}
$$

In particular, for $p\ge2$, the bound holds whenever $p\le \rho\sqrt{s}$ with $\rho=(\sqrt{13}-3)/2$.

**Proof.** Write the $s$ blocks through $x$ as $\{x\}\cup A_1,\ldots,\{x\}\cup A_s$, and the $p$ other blocks as $B_1,\ldots,B_p$. The $A_i$ form an exact 1-intersecting family whenever $s\ge2$. For the claimed conditions, $s\ge2$ is automatic: if $p=1$, it follows from $m\ge3$; if $p\ge2$ and (7) holds, then $s\ge p^2$ because the coefficient $-9/2+(3/2)\sqrt{4s+5}$ is nonnegative for $s\ge1$. All $A_i$ have size at least two.

First suppose the family of $A_i$ is trivial, so they all contain a point $y$. The $s$ original blocks then form a sunflower with common pair $\{x,y\}$ and disjoint petals. Since the entire family is nontrivial, one of the blocks $B_j$ misses $y$ as well as $x$. Such a block meets all $s$ petals in two elements each, so has size at least $2s$. Under either of the hypotheses, $p\le s$ (as noted above, (7) implies $s\ge p^2$), so this block alone covers at least $\binom{2s}{2}\ge\binom{s+p}{2}$ pairs.

Otherwise, apply the earlier Frankl–Füredi theorem for $\lambda=1$ [1] to the $A_i$. The shadow of the $s$ blocks containing $x$ is at least $\binom s2+s$, by combining its part not containing $x$ (at least $\binom s2$ pairs) with the distinct pairs containing $x$. The union of the $A_i$ has size at least $s$, since a two-shadow of size at least $\binom s2$ requires that many ground elements. If $p=1$, this already proves the conjecture. Thus assume $p\ge2$.

Put $c_j=|B_j|$. Each $B_j$ meets each $A_i$ in exactly two elements, since $B_j$ does not contain $x$. The resulting pairs for different $i$ are distinct because two $A_i$ intersect in one element. These are exactly the pairs of $B_j$ that are already in the shadow of the blocks through $x$. Thus the new pairs contributed by $B_j$ form a set of size $\binom{c_j}{2}-s$. The new-pair sets for two different $B_j,B_\ell$ have intersection size at most one, as their corresponding blocks meet in exactly two elements. The union of the new-pair sets is therefore at least their sum minus $\binom p2$. We conclude

$$
|\partial^2\mathcal F|\ge
\binom s2+s+\sum_{j=1}^p\binom{c_j}{2}-ps-\binom p2 .
\tag{8}
$$

We now give a constraint on every two distinct outsider sizes. Let $j\ne\ell$, and for a ground point $y$ put $r(y)=|\{i:y\in A_i\}|$. If $y\in B_j\setminus B_\ell$, any sets $A_i$ containing $y$ intersect each other only at $y$. Their 2-element intersections with $B_\ell$ must consequently be pairwise disjoint. Thus $r(y)\le c_\ell/2$. If $y\in B_j\cap B_\ell$, each $A_i$ containing $y$ contains exactly one other element of $B_\ell$, and these other elements are distinct over $i$. Thus $r(y)\le c_\ell-1$. Double-counting incidences with the $A_i$ gives $\sum_{y\in B_j}r(y)=2s$, and because $|B_j\cap B_\ell|=2$ we have

$$
2s\le (c_j-2)c_\ell/2+2(c_\ell-1)=c_jc_\ell/2+c_\ell-2.
$$

Interchanging $j,\ell$ gives $2s\le c_jc_\ell/2+\min(c_j,c_\ell)-2$, which implies

$$
(c_j+1)(c_\ell+1)\ge 4s+5.
\tag{9}
$$

For every such pair, by the arithmetic-geometric mean inequality, $(c_j+1)+(c_\ell+1)\ge2\sqrt{4s+5}$. Summing over all unordered index pairs and dividing by $p(p-1)$ gives the mean $\overline c\ge\sqrt{4s+5}-1$. By convexity of $c(c-1)/2$ and its monotonicity for $c\ge1$, we obtain

$$
\sum_{j=1}^p\binom{c_j}{2}\ge
p\left(2s+\frac72-\frac32\sqrt{4s+5}\right).
$$

Combining with (8),

$$
|\partial^2\mathcal F|\ge
\binom s2+s+p\left(s+\frac72-\frac32\sqrt{4s+5}\right)-\binom p2.
\tag{10}
$$

Subtracting $\binom{s+p}{2}$ from the right-hand side gives
$s-p^2+\frac92p-\frac32 p\sqrt{4s+5}$, nonnegative exactly under (7).

Finally, for $s\ge1$ we have $\sqrt{4s+5}\le 2\sqrt s+5/(4\sqrt s)$, and therefore

$$
-\frac92+\frac32\sqrt{4s+5}
\le 3\sqrt s+\frac{15}{8\sqrt s}-\frac92\le 3\sqrt s.
$$

Thus $p^2+3p\sqrt s\le s$ suffices for (7). Solving this quadratic inequality in $p/\sqrt s$ gives $\rho=(\sqrt{13}-3)/2$, as claimed. This establishes the direct result for an infinite range of almost-universal point degrees without claiming the general $\lambda=2$ theorem.

## 5. The eventual two-shadow theorem for all exact 2-intersecting families

We now combine a weighted incidence-matrix estimate with the shadow counting in Section 4, and obtain the main positive conclusion.

**Theorem 5.** For every nontrivial exact 2-intersecting family $\mathcal F$ of distinct sets with $m\ge10000$ members, including nonuniform families, we have

$$
|\partial^2\mathcal F|\ge\binom m2 .
\tag{11}
$$

The cutoff in this result is an explicit sufficient bound; we make no claim that it is optimal. Unlike Proposition 3, the bound on $m$ does not depend on any block size or other structural parameter.

### 5.1. Weighted light and heavy points

Assume $m\ge10000$. If $S(\mathcal F)\ge m(m-1)$, the result follows from (1). We can therefore assume

$$
S(\mathcal F)<m(m-1).
\tag{12}
$$

By Theorem 2 we can assume the smallest block size $k$ is at least four. Enumerate the members as $F_1,\ldots,F_m$, put $k_i=|F_i|$, and write $K=m^{-1}\sum_i k_i$ for the mean. Jensen's inequality in (12) gives $K(K-1)<2(m-1)$. Define

$$
r_i=k_i-2,\qquad W=\sum_{i=1}^m \frac1{r_i},\qquad Q=1+2W .
$$

Each $r_i\ge2$ is positive. Let $A$ be the $m$ by $|X|$ zero-one incidence matrix with rows indexed by the $F_i$, and let $D=\operatorname{diag}(r_i)$ and $J$ denote the $m$ by $m$ all-ones matrix. By exact intersection size two, $AA^{\mathsf T}=D+2J$. This is positive definite, and the inverse is

$$
(D+2J)^{-1}
=D^{-1}-\frac{2}{1+2W}D^{-1}\mathbf{1}\mathbf{1}^{\mathsf T}D^{-1}.
\tag{13}
$$

The formula can also be checked directly by multiplication. Let $a_x=\sum_{i:x\in F_i}1/r_i$ for every point $x\in X$. The orthogonal projection onto the row space of $A$ is $A^{\mathsf T}(AA^{\mathsf T})^{-1}A$, so each diagonal entry belongs to $[0,1]$. Its $x$ entry, computed using (13), is $a_x-2a_x^2/Q$. Consequently

$$
a_x(Q-2a_x)\le Q.
\tag{14}
$$

The total weight in each block is also particularly simple:

$$
\sum_{x\in F_i}a_x
=\sum_{j=1}^m\frac{|F_i\cap F_j|}{k_j-2}
=1+2W=Q.
\tag{15}
$$

By convexity of reciprocals and $K(K-1)<2(m-1)$,

$$
W\ge \frac{m}{K-2}>\sqrt{m/2}\ge \sqrt{5000}.
$$

Indeed, $K-2<(\sqrt{8m-7}-3)/2<\sqrt{2m}$. In particular $Q>142$. Let $\alpha\le\beta$ be the two roots of $a(Q-2a)=Q$. They are positive, satisfy $\alpha+\beta=Q/2=W+1/2$, and $\alpha\beta=Q/2$. At $a=21/20$, the left side minus $Q$ is $Q/20-441/200>0$. Thus $\alpha<21/20$ and $\beta>W-11/20$.

Call a point light when $a_x\le\alpha$, and heavy when $a_x\ge\beta$. By (14), every point belongs to one of these two classes, which are disjoint since the roots are distinct. Every heavy point satisfies

$$
\sum_{i:x\notin F_i}\frac1{k_i-2}=W-a_x\le\frac{11}{20}.
\tag{16}
$$

There must exist a heavy point. To prove this, suppose all points are light. For a smallest block, (15) gives $\alpha\ge Q/k$. The function $a(Q-2a)$ is increasing for $0\le a\le\alpha$ (as $\alpha<Q/4$). Evaluating it at $Q/k$ and using the root identity yields $Q\le k^2/(k-2)$, and hence

$$
W\le \frac{k^2-k+2}{2(k-2)}.
$$

The function $z+1+4/(z-2)$ is nondecreasing for $z\ge4$, as its derivative is $1-4/(z-2)^2$. Since $K\ge k$, we find

$$
\frac{m}{K-2}\le W\le \frac{K^2-K+2}{2(K-2)},
$$

which contradicts $K(K-1)<2(m-1)$. This proves existence of a heavy point.

### 5.2. There cannot be two heavy points under (12)

Suppose that $x,y$ are two different heavy points. Let $s$ count the blocks containing both and let $p=m-s$ count the other blocks. By nontriviality $p\ge1$. Using (16) separately at $x$ and $y$, the sum of $1/(k_i-2)$ over the $p$ other blocks is at most $11/10$; any block missing at least one of the two points is counted at least once. Convexity of $z\mapsto1/z$ gives mean block size at least $2+10p/11$ in this group. Jensen's inequality for $\binom z2=z(z-1)/2$ then yields, for its contribution to $S(\mathcal F)$, the lower bound $p^3/(2(11/10)^2)$. If $p\ge m/2$ this is at least $m^3/(16(11/10)^2)=m^3/19.36>m^2$, contrary to (12) when $m\ge10000$. Hence $s>p$ and $s>m/2\ge5000$.

The $s$ blocks containing both points form a sunflower with core $\{x,y\}$ and disjoint petals. Each of the other $p$ blocks misses at least one core element, and has size at least $s+1$, or size at least $2s$ if it misses both. Count the smaller contribution $3s$ from the core sunflower members, since they each have at least three points. We will show $S(\mathcal F)\ge m(m-1)$, contradicting (12).

If $p=1$, the remaining block misses both core points, and $\binom{2s}{2}\ge(s+1)s$. If $p=2$, the contribution $3s+2\binom{s+1}{2}$ is at least $(s+2)(s+1)$ since $s\ge2$. If $p\ge3$, it suffices to verify

$$
G(s,p)=3s+p\binom{s+1}{2}-(s+p)(s+p-1)\ge0.
$$

For $p=3$ the expression is $(s^2-s-12)/2$, and for $p=4$ it is $s^2-2s-12$, both positive when $s>5000$. For $p\ge5$ we have

$$
G(p,p)=\frac{p(p-5)(p-2)}2\ge0,\qquad
\frac{\partial G}{\partial s}=(p-2)s+4-\frac32p>0\quad(s\ge p).
$$

Since $s>p$, this also proves the desired inequality. We conclude that under (12) there is exactly one heavy point.

### 5.3. The single heavy point and the link surplus

Let $x$ be that point, contained in $s=m-p$ blocks; there is at least one outsider because of nontriviality. We have $s\ge2$, since if $x$ were in just one block then $a_x\le 1/2$, contrary to $\beta>W-11/20$. Form the exact 1-intersecting link family $A_i=F_i\setminus\{x\}$ and the outsider blocks $B_j$, as in Section 4. This link is nontrivial: if some $y$ belonged to all $s$ sets $A_i$, its weight would be at least $a_x\ge\beta$, giving a second heavy point. Define

$$
L=|\partial^2\{A_i:1\le i\le s\}|-\binom{s}{2},\qquad
T=\sum_{j=1}^p\binom{c_j}{2},\qquad c_j=|B_j|.
$$

The original $\lambda=1$ theorem [1] implies $L\ge0$. Crucially, as two distinct link sets share precisely one element, their two-shadows are disjoint and we have the exact identity

$$
L=\sum_{i=1}^s\binom{|A_i|}{2}-\binom s2.
\tag{17}
$$

Thus it is legitimate to lower-bound this shadow surplus directly using the link block sizes, with no loss from duplicated pairs. The union of the link sets has at least $s$ elements as in Section 4.

If $p=1$, Theorem 4 already proves (11). From now on $p\ge2$. The proof of (8) with the surplus $L$ retained gives

$$
|\partial^2\mathcal F|-\binom{s+p}{2}
\ge L+s+T-2ps-p(p-1).
\tag{18}
$$

By (16) and convexity of reciprocals, the mean outsider size is at least $2+20p/11$. By convexity of the binomial polynomial we therefore have

$$
T\ge p\binom{2+20p/11}{2}
=\frac{200}{121}p^3+\frac{30}{11}p^2+p ,
\tag{19}
$$

where here and below the notation $\binom z2$ for real $z$ means $z(z-1)/2$. If $p\ge(11/10)\sqrt s$, the first term in (19) is at least $2ps$, and the remaining terms are at least $p(p-1)$. Then (18) gives (11).

It remains to assume $p<(11/10)\sqrt{s}$. Set $t=\sqrt s$. Since

$$
10000\le m=s+p<t^2+\frac{11}{10}t ,
$$

we have $t>99$, as the right side at $t=99$ is less than $10000$. Order the outsider sizes so that $c_1\le c_2\le\cdots\le c_p$. We will use $D_0=4s+5$ for the bound in (9) (not the diagonal matrix in Section 5.1), so that $(c_1+1)(c_2+1)\ge D_0$. We distinguish two cases.

### 5.4. If the second-smallest outsider is large

Suppose $c_2\ge 2t+3/4$. For real $y\ge 2t+3/4$ define

$$
\ell(y)=\max\{1,D_0/(y+1)-1\}.
$$

By (9), $c_1\ge\ell(c_2)$. For all such $y$ we have $1\le\ell(y)\le y$ and, on each differentiable part of this function, $-1\le\ell'(y)\le0$. Indeed $(y+1)^2\ge(2t+7/4)^2\ge D_0$ for $t>99$. Where it is not constant, $\ell'(y)=-D_0/(y+1)^2$. It follows that

$$
H(y)=\binom{\ell(y)}{2}+(p-1)\binom y2
$$

is nondecreasing on this interval. On a differentiable part its derivative is at least
$-(\ell(y)-1/2)+(p-1)(y-1/2)\ge0$, since $p\ge2$ and $\ell(y)\le y$, and the function is continuous at the possible junction. Therefore

$$
T\ge H(c_2)\ge H(2t+3/4).
$$

At the endpoint, dividing $D_0$ by $2t+7/4$ gives $\ell(2t+3/4)\ge 2t-11/4$. Both arguments exceed one, so monotonicity of the binomial polynomial yields

$$
\begin{aligned}
T&\ge \binom{2t-11/4}{2}+(p-1)\binom{2t+3/4}{2}\\
&=2ps+(p/2-7)t+\frac{168-3p}{32}.
\end{aligned}
\tag{20}
$$

Subtract the target in (18), omitting the nonnegative $L$. The result is at least

$$
s-p^2+(p/2)t-7t+\frac{29p+168}{32}\ge\frac{17}{50}s-7t>0.
$$

Here $1-z^2+z/2\ge17/50$ for $0\le z\le11/10$ by concavity and the values at the two endpoints; apply it to $z=p/t$. The last strict inequality follows from $t>99$. This proves (11) in this case.

### 5.5. If the second-smallest outsider is small

Now $c_2<2t+3/4$. For each ground point $y$ in the link union, put $d_y=|\{i:y\in A_i\}|$. Except for at most two points (those of $B_1\cap B_2$), every such point is absent from at least one of the two smallest outsider blocks. The intersections of that outsider with the link sets containing $y$ are disjoint pairs (as in Section 4), so $d_y\le c_2/2\le t+3/8$. For points in both outsiders the intersections containing $y$ each have one different other element, hence $d_y\le c_1-1<2t$. These are at most two exceptional points.

The exact 1-intersection identity is $\sum_y d_y(d_y-1)=s(s-1)$. For an ordinary point $d_y(d_y-1)\le(t-5/8)d_y$. For an exceptional point the excess over this quantity is

$$
d_y(d_y-t-3/8)\le 2t^2=2s ,
$$

using $0\le d_y<2t$. Thus

$$
s(s-1)\le (t-5/8)\sum_y d_y+4s.
$$

Since $\sum_y d_y=\sum_i |A_i|$, the mean link block size is at least

$$
\frac{t^2-5}{t-5/8}\ge t+\frac9{16}.
$$

The last inequality follows by multiplying by the positive denominator and using $t\ge595/8$, which follows from $t>99$. Now the exact identity (17) and Jensen's inequality imply

$$
L\ge s\binom{t+9/16}{2}-\binom{s}{2}
=s\left(\frac{t}{16}+\frac{193}{512}\right).
\tag{21}
$$

Independently, (9) summed over all outsider pairs and convexity gave in Section 4

$$
T\ge p\left(2s+\frac72-\frac32\sqrt{4s+5}\right)
\ge p(2s-3t+1).
\tag{22}
$$

For the second inequality, $\sqrt{4s+5}\le2t+5/(4t)$ and $t>99$, so $7/2-15/(8t)\ge1$. Combining (18), (21), and (22) gives

$$
|\partial^2\mathcal F|-\binom m2
\ge L+s-p^2-3pt
\ge s\left(\frac{t}{16}+1-\frac{121}{100}-\frac{33}{10}\right)>0.
$$

We used $p<(11/10)t$ and $t>99$, and dropped the positive term $193s/512$ as well as a nonnegative $2p$ from (18). This proves (11) in the remaining case, and completes the proof of Theorem 5.

The unresolved range of the exact 2-intersecting main conjecture is confined by this theorem to $m<10000$ (with additional subfamilies already covered above and in prior work). For a possible counterexample with fixed $m\ge3$, degree-one elements could be deleted without changing pair intersections or introducing a common element. The resulting members would still be distinct: if a reduced block had only two elements, both would occur in every block; if two larger reduced blocks coincided, their intersection would have had size at least three. Thus any counterexample in the residual range can be reduced to one with all point degrees at least two, and at most $2\binom m2$ points by the identity $\sum_x\binom{\deg(x)}2=2\binom m2$. This is a finite residual collection up to relabelling, not a finite calculation performed by this note.

## 6. Scope, prior results, and verification

The infinite negative answer in Section 2 concerns [2, Conjecture 1.4] and its workshop and REGS restatements, which assert the moment inequality. The examples satisfy the main two-shadow conjecture, so the latter remains a separate problem. The seven known Ryser blocks are not counted as new examples. For the main conjecture, Theorem 5 proves all nontrivial exact 2-intersecting families of at least 10,000 members, with no uniformity or block-size assumptions. Sections 3 and 4 prove complementary nonuniform structural ranges. The unresolved finite range of numbers of blocks is explicitly distinguished from the auxiliary conjecture refuted in Section 2 and from the general $lambda$ problem. All already known uniform, regular, equal-order cases, and the sufficient condition (1) are credited to the earlier works rather than counted as new. The 2025 paper [5, Section 6] studies order bounds and related uniform-family questions, a different parameter; its uniform setting does not imply the affine-plane counterexamples or the nonuniform conclusions here.

We made targeted searches in the literature and public repository records for these specific conjectures and constructions. No same affine-plane counterexample or the stated nonuniform results were located in that checked scope. This statement is not a comprehensive priority assertion.

The accompanying standalone standard-library Python script executes the full six-type integer certificate in Section 3.3 (a finite part of that proof), as well as exact finite checks of the geometric exceptions, the Ryser isomorphism and shadow, affine planes over selected prime and prime-power fields, and the auxiliary inequalities, including the constants in Theorem 5. The other mathematical arguments are independent of those finite regressions. The script records no external data and requires no package installation. Running

```text
python3 -B verify.py
```


reproduces the accompanying log. This note is an AI-assisted piece of mathematical research. The internal checks are not formal proof-assistant verification or independent human peer review. No claim about the unresolved general case is intended.

## References

1. P. Frankl and Z. Füredi, *A sharpening of Fisher's inequality*, Discrete Mathematics 90 (1991), 103–107, [DOI: 10.1016/0012-365X(91)90101-7](https://doi.org/10.1016/0012-365X(91)90101-7); [author's PDF](https://www.renyi.hu/~pfrankl/j65.pdf), Theorem and Section 4.
2. A. Chowdhury, *On a Conjecture of Frankl and Füredi*, Electronic Journal of Combinatorics 18(1) (2011), P56, [DOI: 10.37236/543](https://doi.org/10.37236/543); [journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p56/pdf/0), Conjectures 1.1 and 1.4 and Theorems 1.2–1.3.
3. A. Chowdhury, *An Inequality for 2-intersecting Families*, [1st Emléktábla Workshop problem booklet](https://users.renyi.hu/~emlektab/booklet_1Beta.pdf), printed p. 13, Problem (6) and restatement.
4. D. B. West (problem page), *The Frankl–Füredi Conjecture*, [REGS 2012](https://dwest.web.illinois.edu/regs/ff.html), presentation by A. Chowdhury, Conjectures 1 and 2.
5. S. Cambie, J. Kim, H. Lee, H. Liu, and T. Tran, *On the order of intersecting hypergraphs*, [arXiv:2504.05162v1](https://arxiv.org/abs/2504.05162v1) (2025), Section 6.
