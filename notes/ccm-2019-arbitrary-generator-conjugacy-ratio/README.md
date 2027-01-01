---
title: "Conjugacy ratios for arbitrary word metrics on abelian-by-cyclic and commutative-transitive groups"
date: "2027-01-02"
---

## Abstract

For a finitely generated group, the conjugacy ratio is the upper limiting proportion of ambient conjugacy classes meeting a word ball, relative to the size of that ball. The conjecture of Ciobanu, Cox and Martino (2019) predicts positivity exactly for virtually abelian groups. We prove that every finitely generated abelian-by-infinite-cyclic group of exponential growth has ball conjugacy ratio tending to zero at rate $O(1/n)$, for **every** finite symmetric generating set. The same bound holds for the ratio of the number of classes of minimum word length $n$ to the size of the sphere of radius $n$. Guo (2026) previously obtained $O(\log n/n)$ for split generating sets; we use his theorem on the polynomial relative growth of periodic points, but circumvent the split-geodesic restriction by counting bounded-height words through their multiplicities. We also prove $O(\log n/n)$ for both ratios in all finitely generated exponential-growth groups whose nonidentity elements have abelian centralizers, using finite labeled Schreier graphs. These resolve the conjecture on the indicated classes, not on arbitrary groups.

## 1. Problem, definitions and earlier work

Let $G$ be a group with a finite symmetric generating set $S$. We may include the identity in $S$ without changing its word metric. Write $B(n)$ for the word ball of radius $n$, $A(n)$ for its sphere of radius $n$, and $c(B(n))$ for the number of conjugacy classes of the **whole** group meeting $B(n)$. For $n\ge1$ put
\[
a(n)=c(B(n))-c(B(n-1)).
\]
Thus $a(n)$ counts classes of minimum word length exactly $n$. In particular, it is not the number of all classes meeting the sphere. The two ratios under consideration are
\[
R(n)=\frac{c(B(n))}{|B(n)|},\qquad
R_{\mathrm{sph}}(n)=\frac{a(n)}{|A(n)|}.
\tag{1}
\]

Ciobanu, Cox and Martino [1, equations (1), (3) and Conjecture 1.1] ask whether for every finitely generated group and every choice of finite generators, $\limsup_{n\to\infty}R(n)>0$ holds exactly for virtually abelian groups. The positive direction and the case of groups of polynomial growth are already established there. They also treat non-elementary hyperbolic groups for all generators, and lamplighter and right-angled Artin groups for the respective standard generators.

Guo [2, Theorem 1.2 and Theorem 4.3] proves a quantitative $O(\log n/n)$ bound for both ratios when $G=K\rtimes_\phi\mathbb Z$ has exponential growth, $K$ is abelian, and the generating set consists of generators from $K$ together with the two pure generators of the cyclic factor. His Corollaries 1.3--1.5 include the corresponding qualitative conclusions. Importantly, [2, section 4 and equation (12)] uses the structure of split conjugacy geodesics, and his Corollary 3.9 provides the more general periodic-point relative-growth result used below. Our proof keeps that algebraic input and the idea of counting cyclic permutations, but replaces the split-geodesic analysis by a count of words at bounded heights using the commutativity of $K$.

The standard-generator asymptotics of the soluble Baumslag--Solitar group $BS(1,k)$, $k\ge2$, were also determined by Ciobanu, Evetts and Ho [3]. Equality of exponential growth rates alone does not imply a zero ratio, and their questions about transcendence of growth series and equality of growth rates for arbitrary generating sets are different from the present statement. The two-sided Følner theorem of Tointon [4, Corollary 8.2 and Proposition 8.5] concerns different sets, not arbitrary word balls of exponential-growth groups. In the opposite direction, Guo [2, Theorem 1.6] gives one-sided Følner sequences with conjugacy ratio one in $BS(1,k)$. There is no contradiction with the word-ball results. We do not consider twisted conjugacy (see [5]).

## 2. A counting reduction valid for all radii

In an infinite finitely generated group, submultiplicativity of ball sizes gives
\[
\lambda=\lim_{n\to\infty}|B(n)|^{1/n}
       =\inf_{n\ge1}|B(n)|^{1/n}.
\]
In particular, exponential growth means $\lambda>1$ and
\[
|B(n)|\ge\lambda^n \quad(n\ge1).
\tag{2}
\]
This lower bound needs no assumption about the ratios of successive ball sizes.

For completeness, the sphere obeys a useful lower bound at every radius:
\[
|A(n)|\ge\frac{|B(n)|}{2n+1}.
\tag{3}
\]
Indeed, a locally finite infinite Cayley graph has a geodesic ray from the identity, by the finite-branching tree argument applied to geodesic words. Let its successive vertices be $r_0=1,r_1,r_2,\ldots$, so that $|r_j|_S=j$. For $g\in B(n)$, the path $gr_j$, $0\le j\le2n$, starts at distance at most $n$ from the identity and ends at distance at least $2n-|g|_S\ge n$. Successive distances change by at most one, so it meets $A(n)$. Choose one such index $j$. The pair $(gr_j,j)$ determines $g$, proving (3).

For a word $w=s_1\cdots s_\ell$ in $S$ representing $g$, write $p_i=s_1\cdots s_i$, $0\le i\le\ell$ (with $p_0=1$), and
\[
g_i=p_i^{-1}gp_i.
\tag{4}
\]
The element $g_i$ is represented by the cyclically rotated word $s_{i+1}\cdots s_\ell s_1\cdots s_i$, of length $\ell$. If $g\in B(n)$ we may take $\ell\le n$, and all $g_i$ lie in $B(n)$. If the conjugacy class has minimum word length $n$ and $\ell=n$, all $g_i$ lie in $A(n)$: any smaller length would contradict minimality. We allow the index $\ell$, which repeats the initial rotation.

We shall count classes with fewer than $f=f(n)$ elements in the set in the denominator of (1). All other classes contribute at most $|B(n)|/f$ to $c(B(n))$ or at most $|A(n)|/f$ to $a(n)$, respectively, because distinct classes have disjoint intersections. Therefore a bound $O(\rho^n)$, where $\rho<\lambda$, on the number of small classes implies
\[
R(n),R_{\mathrm{sph}}(n)\le\frac1{f(n)}+O\big((2n+1)(\rho/\lambda)^n\big).
\tag{5}
\]
The count below is valid separately for both kinds of small classes. In the spherical case only classes of minimum length $n$ are counted; classes that meet the sphere but have shorter representatives are irrelevant.

## 3. Abelian-by-cyclic groups: the bound $O(1/n)$

**Theorem 1.** Let $G=K\rtimes_\phi\mathbb Z$ be finitely generated, with $K$ abelian, $\phi$ an automorphism of $K$, and $G$ of exponential growth. For an arbitrary finite symmetric generating set $S$,
\[
R(n)=O(1/n),\qquad R_{\mathrm{sph}}(n)=O(1/n).
\tag{6}
\]
The constants may depend on the group and on $S$.

We write $K$ additively. An element of $G$ has a unique form $(x,h)$, with $x\in K$ and $h\in\mathbb Z$, and multiplication is
\[
(x,h)(y,j)=(x+\phi^h(y),h+j).
\tag{7}
\]
Call $h$ its height. Write a generator $s\in S$ as $(b_s,m_s)$, and set $q=|S|$ and $M=\max_{s\in S}|m_s|\ge1$. No restriction on the values of $m_s$ or on the number of mixed generators is imposed.

We use the following earlier result, in precisely its relative-growth form.

**Periodic-point input (Guo).** Define the subgroup
\[
P=\{x\in K:\ \phi^j(x)=x\text{ for some integer }j\ge1\}.
\]
Then $|P\cap B(n)|\le C(1+n)^D$ for some $C,D$ independent of $n$.

This is [2, Corollary 3.9, p. 355], which follows from its periodic-point polynomial-distortion result and the finite generation of $P$ as an abelian group. The subgroup is $\phi$-invariant, since periodicity is preserved by $\phi$ and its inverse. If the bound is first expressed in a split generating set, it applies also to $S$: each generator of $S$ has bounded length in that split metric, so that its radius-$n$ ball is contained in a split ball of radius $Ln$ for a fixed integer $L$. Such a split generating set exists, by adjoining the pure cyclic generator to the finitely many $K$-components of the original generators. We use no assumption that $K$ is a finitely generated abelian group.

### 3.1. A bounded-height count

For an integer $H\ge0$, consider all words of length at most $n$ whose prefix heights, including the initial and terminal heights, lie in $[-H,H]$. Their values form a set of cardinality at most
\[
N(n,H)=(2Mn+1)\binom{n+q(2H+1)}{q(2H+1)}.
\tag{8}
\]
Indeed, for $w=s_1\cdots s_\ell$, let $h_i=\sum_{j=1}^i m_{s_j}$ and $h_0=0$. By (7), its value has height $h_\ell$ and $K$-coordinate
\[
x=\sum_{i=1}^\ell\phi^{h_{i-1}}(b_{s_i})
  =\sum_{s\in S}\sum_{j=-H}^{H}c_{s,j}\phi^j(b_s),
\tag{9}
\]
where the $c_{s,j}$ are nonnegative integers summing to $\ell\le n$. The equality is valid because $K$ is abelian. There are $T=q(2H+1)$ types and exactly $\binom{n+T}{T}$ nonnegative vectors of length $T$ with total at most $n$ (add one slack variable). The possible terminal heights number at most $2Mn+1$. This bounds distinct elements, not the number of words.

If $H=M(f+1)$, with $f=\lfloor\varepsilon n\rfloor$ for fixed $\varepsilon>0$, then
\[
\limsup_{n\to\infty}\frac1n\log N(n,H)
\le F(2qM\varepsilon),\quad
F(t)=(1+t)\log(1+t)-t\log t \quad(t>0).
\tag{10}
\]
To see this without an asymptotic formula for factorials, for $T>0$ take $u=n/(n+T)$ in the binomial theorem. Then $\binom{n+T}{T}u^n(1-u)^T\le1$, giving $\log\binom{n+T}{T}\le nF(T/n)$. The height factor is polynomial, $T/n\to2qM\varepsilon$, and $F(t)\to0$ as $t\downarrow0$. Choose $0<\varepsilon<1$ so small that $F(2qM\varepsilon)<\frac12\log\lambda$. For all sufficiently large $n$, $f\ge2$, and there exists a fixed $\rho_0<\lambda$ such that $N(n,M(f+1))$ is $O(\rho_0^n)$. Multiplying it by any fixed polynomial in $n$ still gives $O(\rho^n)$ for some $\rho<\lambda$.

### 3.2. Small classes and a short height interval

Consider a class meeting $B(n)$ which has fewer than $f$ elements in that ball, and choose a word $w$ of length $\ell\le n$ representing one of its elements. For the spherical version use a class of minimum word length $n$ with fewer than $f$ elements at radius $n$, and choose $\ell=n$. In both cases (4) gives fewer than $f$ distinct rotated elements. Let $h_i$ be the prefix heights and let
\[
W=\max_{0\le i\le\ell}h_i-\min_{0\le i\le\ell}h_i.
\]
If $W\le Mf$, then since $h_0=0$, the whole path is in $[-Mf,Mf]$. All classes of this first type are counted by (8), with $H=M(f+1)$.

Suppose instead that $W>Mf$. Choose occurrences of the global minimum and maximum. If the selected minimum occurs before the selected maximum, start at that minimum, say $h_r$, and end at the first subsequent prefix whose height is at least $h_r+Mf$. Such a prefix exists, and the heights along this segment all belong to
\[
[h_r,h_r+Mf+M].
\]
The lower bound uses the global minimum, and the upper bound follows from the first-passage choice and the increment bound $M$. The case in which the maximum occurs first is obtained by reversing the signs of the heights: start at the maximum and use the first downward crossing. In either case the segment visits at least $f+1$ distinct heights, because its successive record heights in the chosen direction increase by at most $M$ and cover a distance at least $Mf$.

Pick one prefix for each of those distinct heights. Their rotations cannot all be different: there are fewer than $f$ possible rotated elements. Hence there are indices $i<j$ in the segment with $h_i\ne h_j$ and $g_i=g_j$. The intervening word
\[
u=s_{i+1}\cdots s_j=p_i^{-1}p_j
\]
has nonzero height $h=h_j-h_i$ and commutes with $g_i$, since $g_j=u^{-1}g_i u$. Its length is at most $n$. Its prefix heights measured from its own start are differences of heights in an interval of width at most $M(f+1)$, hence lie in $[-H,H]$, where $H=M(f+1)$. Consequently there are at most $N(n,H)$ possibilities for the **element** represented by $u$.

### 3.3. Counting the commuting rotated representatives

Write $u=(b,h)$ with $h\ne0$, and $g_i=(x,m)$. The commutation equation, by (7), is
\[
(1-\phi^h)x=(1-\phi^m)b.
\tag{11}
\]
There are at most $2Mn+1$ possible heights $m$ for representatives in $B(n)$. Fix $u$ and $m$. If $g_0'=(x_0,m)\in B(n)$ is a solution to (11), then for any other solution $g'=(x',m)\in B(n)$,
\[
x'-x_0\in\ker(1-\phi^h)\subset P,\qquad
(g_0')^{-1}g'=(\phi^{-m}(x'-x_0),0)\in P\cap B(2n).
\tag{12}
\]
Here $h$ may be negative, which is immaterial, since $\phi^h x=x$ also implies $\phi^{-h}x=x$. The map from solutions $g'$ to $(g_0')^{-1}g'$ is injective. The periodic-point input therefore bounds the number of solutions for the fixed pair $(u,m)$ by $C(1+2n)^D$; the same bound is valid if no solution exists or if we restrict to the sphere.

Every class of the second type has at least one such commuting representative in the original ball or sphere. A representative determines its conjugacy class, so overcounting those representatives gives an upper bound for the number of classes. With the first type included, we obtain
\[
\#\{\text{small classes}\}
\ \le\ N(n,H)\big(1+(2Mn+1)C(1+2n)^D\big).
\tag{13}
\]
By (10) this is $O(\rho^n)$ for some $\rho<\lambda$. Taking $f=\lfloor\varepsilon n\rfloor$ in (5) proves Theorem 1. In particular, the rate concerns every sufficiently large $n$, not a subsequence, and no asymptotic ratio of successive spheres or balls has been assumed. The argument treats zero, positive and negative terminal heights together.

**Corollary.** The Ciobanu--Cox--Martino conjecture holds for all finitely generated abelian-by-infinite-cyclic groups, with all finite generating sets.

Indeed, such groups are solvable, hence by the Milnor--Wolf dichotomy either of polynomial growth or of exponential growth. The polynomial-growth case and the virtually abelian positive direction are old [1, Theorem 3.7 and the discussion following it; 2, Corollary 1.3]. The exponential-growth case is Theorem 1. A virtually abelian finitely generated group has polynomial growth, so no exponential case is excluded. Finite cyclic quotient groups with an abelian kernel are virtually abelian, already covered by the positive direction.

This applies in particular to $BS(1,k)=\mathbb Z[1/k]\rtimes\mathbb Z$, $k\ge2$, with multiplication by $k$ as the automorphism, even when $S$ includes mixed generators or generators with height of magnitude greater than one. For example, the symmetric set generated by $a,t,at^2$ includes such a generator. The group $BS(1,k)$ grows exponentially: products of $r$ letters chosen from $t,at$ have distinct base-$k$ translation coordinates and length at most $2r$ in the standard metric. Comparison of finite generating sets transfers exponential growth to the displayed and all other generating sets.

## 4. Groups with abelian centralizers: a graph-counting theorem

The following independent compression argument needs no abelian normal subgroup.

**Theorem 2.** Let $G$ have exponential growth and suppose that for every $g\ne1$ the centralizer $C_G(g)$ is abelian (the commutative-transitive group condition). Then for every finite symmetric generating set $S$,
\[
R(n)=O(\log(n+1)/n),\qquad
R_{\mathrm{sph}}(n)=O(\log(n+1)/n).
\tag{14}
\]

Take a class of the small type in section 2, and a representing word $w$ of length $\ell\le n$ (of length $n$ in the spherical case). Exclude the identity class, which contributes at most one. Put $g=[w]$, the group element represented by $w$, and $C=C_G(g)$. Since
\[
p_i^{-1}gp_i=p_j^{-1}gp_j
\quad\Longleftrightarrow\quad Cp_i=Cp_j,
\tag{15}
\]
there are $t<f$ distinct right cosets in the prefix sequence. Consider the directed graph on these cosets. Whenever the word traverses a step from $Cp_i$ to $Cp_{i+1}=Cp_i s_{i+1}$ with label $s_{i+1}$, record the edge and its reverse with inverse label. Right multiplication by $S$ on the right cosets is well-defined; each vertex has at most one outgoing edge for any given label. The graph is connected from the root $C$, and the word gives a walk from it back to itself because $p_\ell=g\in C$.

Label the vertices $1,\ldots,t$, with the root numbered 1, for example by order of first visit. For fixed $t$, the partial transition table has at most
\[
(t+1)^{qt}
\tag{16}
\]
possibilities, where $q=|S|$; for each vertex and each label specify one of $t$ targets or absence. We need only count tables coming from actual walks, so allowing arbitrary additional tables is harmless.

Choose a rooted spanning tree by a fixed deterministic traversal of this table, with a fixed order on $S$ and on vertex labels. Because reverse edges have been recorded, directed paths from the root are available. Let $\ell_v$ be the word of tree labels from the root to $v$, and $\ell_1$ the empty word. For every recorded directed edge $e=(v,s,u)$ define the element of $G$
\[
z_e=[\ell_v]\,s\,[\ell_u]^{-1}.
\tag{17}
\]
The rooted tree word represents the associated right coset, so $C[\ell_v]s=C[\ell_u]$, and therefore $z_e\in C$. These elements are computed from the labeled transition table alone, without knowledge of the subgroup $C$. In the order traversed by $w$, their product telescopes to $g$ (the tree words at the initial and final vertices are empty). All $z_e$ commute because $C$ is abelian. It follows that their product, and thus $g$, is determined by the transition table and the nonnegative edge multiplicities $k_e$, each at most $n$, of the original walk:
\[
g=\prod_{e} z_e^{k_e}
\tag{18}
\]
in any fixed order of the directed edges. The counts concern the original walk; recording an inverse edge does not count an extra traversal of it. The table has at most $qt$ directed edges. Hence there are at most $(n+1)^{qt}$ possible multiplicity vectors.

Every such pair of a table and a multiplicity vector specifies at most one group element; this is true even when two words could have come from different centralizers, by (17)--(18). The number of small classes in either ratio is at most the number of possible representatives, which is bounded by
\[
1+\sum_{t=1}^{f}(t+1)^{qt}(n+1)^{qt}
\ \le\ 1+f(f+1)^{qf}(n+1)^{qf}.
\tag{19}
\]
Take $f=\lfloor\eta n/\log(n+1)\rfloor$ with $0<\eta<(\log\lambda)/(4q)$. Then $f\ge2$ eventually, and the logarithm of the right side of (19), divided by $n$, has upper limit at most $2q\eta<\frac12\log\lambda$. Thus the number of small classes is $O(\rho^n)$ with $\rho<\lambda$. Apply (5) to obtain (14). This completes the proof.

The centralizer hypothesis in Theorem 2 is not assumed for Theorem 1; they are complementary. Conversely, Theorem 2 applies beyond the abelian-by-cyclic setting, as the following example shows.

### 4.1. An exponential-growth example beyond abelian-by-cyclic

Consider
\[
G_2=\mathbb Z[1/6]\rtimes\mathbb Z^2,\qquad
(i,j)\cdot x=2^i3^j x.
\tag{20}
\]
Here elements have coordinates $(x,v)$ with $v=(i,j)\in\mathbb Z^2$, and we write $\chi(v)=2^i3^j$. It is generated by $(1,0),(0,(1,0)),(0,(0,1))$ and their inverses: the conjugates of the first translation by negative powers of the two cyclic generators supply every denominator $2^a3^b$.

The group has exponential growth. The distinct binary sequences of length $r$ produce $2^r$ distinct elements by multiplying the corresponding sequence of $(0,(1,0))$ and $(1,(1,0))$, all of standard length at most $2r$. The multiplicative independence of 2 and 3 gives $\chi(v)=1$ exactly for $v=0$. For a nonidentity $(x,0)$ the centralizer consists of the translations, which commute. For $(x,v)$ with $v\ne0$, an element $(y,w)$ commutes with it exactly when
\[
(1-\chi(v))y=(1-\chi(w))x .
\tag{21}
\]
For each $w$ there is at most one $y$ in $\mathbb Q$, so the projection of the centralizer to $\mathbb Z^2$ is injective; the centralizer is abelian.

In fact $G_2$ is not even virtually abelian-by-cyclic. Let $J$ be any subgroup of finite index. Its intersection with the translation group contains a nonzero translation $(b,0)$, since the powers of every element of $G_2$ have a positive power in $J$. Suppose $L$ is a normal abelian subgroup of $J$ containing $(x,v)$ with $v\ne0$. Conjugating this element by $(b,0)$ produces $(x+(1-\chi(v))b,v)\in L$. These two elements fail to commute by (21), since their translation coordinates differ by the nonzero quantity $(1-\chi(v))b$. This contradiction proves that $L$ is contained in the translation group. The image of $J$ in $\mathbb Z^2$ has finite index, so that $J/L$ surjects onto a rank-two free abelian group, and cannot be cyclic. This excludes a finite-index abelian-by-cyclic subgroup. The group also contains $\mathbb Z^2$, so is not hyperbolic. Theorem 2 applies to every finite symmetric generating set of (20). The example is solvable and exponentially growing, and hence is not virtually abelian.

## 5. Verification and scope

The independently runnable accompanying Python 3 program uses exact rational arithmetic and integer enumeration. It verifies the bounded-height segment argument over small integer paths, checks the stars-and-bars count, and tests the normal-form equations, cyclic rotation identities, commuting subword criterion and finite graph reconstruction on small words in mixed generating sets of $BS(1,2)$, $BS(1,3)$ and the group (20). These are finite regression checks of the proof's ingredients. They neither establish the unbounded estimates nor assume they can be extrapolated from finite samples. The mathematical proofs above establish the stated results.

The theorems settle the zero-ratio part of [1, Conjecture 1.1] on the two specified classes, with quantitative rates. They do not assert the unrestricted conjecture, any exact equivalent for either ratio, equality of arbitrary-generator conjugacy and standard exponential growth rates, or transcendence of any growth series. The periodic-point input, split-geodesic estimates and cyclic-permutation strategy of Guo are credited explicitly. In particular, the new argument is the bounded-height multiplicity count with no restriction on generators, and the separate finite centralizer-graph count. Targeted searches for the exact arbitrary-generator scope and abelian-centralizer/Schreier-graph counting scope did not reveal a matching result; this is not a claim of absolute priority. This is an AI-assisted research note, independently checked internally by two separate AI reviewers, not externally peer-reviewed.

## References

[1] L. Ciobanu, C. G. Cox and A. Martino, "The conjugacy ratio of groups", *Proceedings of the Edinburgh Mathematical Society* 62 (2019), 895--911. DOI: <https://doi.org/10.1017/S0013091518000573>. Author text: <https://arxiv.org/pdf/1709.02152v1>. Equations (1), (3), Conjecture 1.1, Theorem 3.7, and section 4.

[2] D. Guo, "The conjugacy ratio of abelian-by-cyclic groups", *Proceedings of the Edinburgh Mathematical Society* 69 (2026), 339--362. DOI: <https://doi.org/10.1017/S0013091525100977>. Author text: <https://arxiv.org/pdf/2410.23034v3>. Theorems 1.2, 1.6 and 4.3, Corollaries 1.3--1.5, periodic-point Corollary 3.7, Lemma 3.8, Corollary 3.9, and section 4 equation (12). The published Corollary 3.9 is on p. 355.

[3] L. Ciobanu, A. Evetts and M.-C. Ho, "The conjugacy growth of the soluble Baumslag--Solitar groups", *New York Journal of Mathematics* 26 (2020), 473--495. Publisher text: <https://nyjm.albany.edu/j/2020/26-23p.pdf>. Section 7, including Conjectures 7.1--7.2 and 7.4, and Question 7.3.

[4] M. C. H. Tointon, "Commuting probabilities of infinite groups", *Journal of the London Mathematical Society* 101 (2020), 1280--1297. DOI: <https://doi.org/10.1112/jlms.12305>; author text <https://arxiv.org/pdf/1707.05565>. Corollary 8.2 and Proposition 8.5.

[5] L. Ciobanu, G. Crowe and P. Senden, "Twisted commutativity and conjugacy ratio in groups", arXiv:2510.18980v1 (2025), <https://arxiv.org/html/2510.18980v1>. Distinct twisted-conjugacy setting.
