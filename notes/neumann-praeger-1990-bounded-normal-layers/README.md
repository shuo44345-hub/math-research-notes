# Covering subgroups in groups with a bounded number of normal layers

*Research note, 2 January 2027. A restricted result on the Neumann--Praeger covering-subgroup conjecture (Kourovka Notebook, Problem 11.71; Praeger 1994, Conjectures 4.3 and 4.3′).*

## Abstract

Let $H\unlhd A$ be finite, $[A:H]=n$, and $U\leq H$. Suppose $H$ has an $A$-normal series of length at most $d$ whose factors are direct products of an arbitrary finite abelian group and arbitrarily many nonabelian finite simple groups. We bound $[H:U]$ in terms of $n,d$ whenever every element of $H$ is $A$-conjugate to an element of $U$. The same conclusion holds under the weaker hypothesis that only elements of prime-power order must be conjugate into $U$. Neither the number of simple factors in a layer nor the length of an $A$-chief series is a parameter in the bound. For ordinary covering and soluble $H$ of derived length at most $d$, the explicit bound is $n^{2^d-1}$. The main ingredient is a simultaneous count of the diagonal constraints in a direct product of simple groups: randomly and independently assign automorphism-class labels to its simple coordinates. The resulting estimate is independent of the number of factors on which the covering subgroup has full projection.

## 1. Problem and known results

Neumann and Praeger's problem, recorded as Problem 11.71 in the Kourovka Notebook (1990 issue) [1], asks for a uniform function $f:\mathbb N\to\mathbb N$ such that if $A$ is a finite group, $H\unlhd A$, $[A:H]=n$, $U\le H$, and
$$
H=\bigcup_{a\in A}U^a,
\qquad U^a=a^{-1}Ua,
$$
then $[H:U]\le f(n)$. Allowing equality in $U\le H$ or $H\le A$ adds only trivial cases. The automorphism-group formulation is Praeger's Conjecture 4.3 [2, p. 26], in which the ambient automorphism group contains $\operatorname{Inn}(H)$ and has index $n$ over it. The prime-power version is Conjecture 4.3′ on the same page: it suffices to require every element of prime-power order in $H$ to be conjugate into $U$. Here and below, an element of order $1$ is included among the $p$-elements for every prime $p$.

The formulations with an ambient group or a group of automorphisms are interchangeable for these purposes. Conjugation by $A$ on $H$ gives a group of automorphisms containing $\operatorname{Inn}(H)$, of index over it dividing $[A:H]$. Conversely, the arguments below apply directly to an automorphism action by replacing the relevant coset count with a count in the group of automorphisms (see Section 4). We use the finite ambient-group formulation.

Several substantial cases are known.

- The ordinary conjecture for $n=1$ is Jordan's theorem, for $n=2$ was proved by Saxl, and for $n=3$ the sharp bound $10$ was obtained by Cazzola, Gogniat and Spiga [3, Conjecture 1.3 and its proof].
- Praeger proved the ordinary maximal-subgroup case [2, Theorem 4.4]. At $n=4$, her Theorem 3.1 (p. 24), citing her earlier classification, describes the maximal, $A$-core-free case with $H\cong C_3^2:C_2$ and $U\cong S_3$ (index $3$). In particular, the fact that no proper covering subgroup exists for nilpotent $H$ at $n=4$ is already a consequence: take any maximal overgroup of $U$ in $H$ and factor out its $A$-core.
- Fusari, Previtali and Spiga [4] treat the innately transitive setting; Giudici, Morgan and Praeger [5, Theorem 1.6] treat the corresponding stronger prime-power setting and prove primitivity in that case.
- The original bounded-$A$-chief-length assertion [2, Theorem 4.6] contained a subtle error. Fusari, Harper and Spiga [6, Theorem 1.2] provide a correct proof for the $A$-chief length of $H/U_A$, where $U_A=\bigcap_{a\in A}U^a$, and Proposition 3.1 treats a covering subgroup supplementing a minimal $A$-invariant subgroup. We do not rely on the flawed argument.
- Anzanello and Spiga [7, Theorems 1.3 and 1.4] prove the equivalence of the general Neumann--Praeger problem and a derangement-graph clique problem, and give a bound with the maximum length of a normal imprimitivity series as an additional parameter. This is a different parameter from the length of the group series used here. The prime-power formulations are shown equivalent in [5, Theorem 1.5]; its Remark 1.8 and the discussion following it describe the innately transitive result and further work on chief sections.

Our assertion replaces the bounded-chief-length hypothesis by a bounded number of possibly very wide layers. The proposed bounds concern this restricted class of groups, not all groups with $n=4$, not all nilpotent groups without a class or derived-length bound, and not the unrestricted conjectures.

## 2. Statement

A *layer* here is a finite group isomorphic to
$$
B\times S,\qquad
B\text{ abelian},\qquad
S=\prod_{T}T^{r_T},
$$
where $T$ ranges over finitely many pairwise nonisomorphic nonabelian finite simple groups, $r_T\ge1$, and either $B$ or $S$ may be trivial. There is no bound on the number of types, their multiplicities, the order of $B$, or its exponent.

We use two known order bounds. For a nonabelian finite simple group $T$, put
$$
c_T=\#\{ \operatorname{Aut}(T)\text{-classes in }T\},\qquad
c_{T,p}=\#\{\operatorname{Aut}(T)\text{-classes of }p\text{-elements in }T\}.
$$
There exist nondecreasing integer-valued functions $h,h_*:\mathbb N\to\mathbb N$ (taking values at least $1$) such that
$$
|T|\le h(c_T),\qquad |T|\le h_*(\max_p c_{T,p}).
\tag{1}
$$
The first is the order bound of Praeger [2, Theorem 4.5, pp. 26--27], also obtained from Pyber [8, Lemma 4.4]; see [6, Section 2.2]. The second is Giudici--Morgan--Praeger [9, Theorem 1.1], restated in [5, Theorem 2.2]. We use their existence, not a numerical estimate for either function. In particular these arguments use the finite simple group classification through the cited simple-group results, rather than replacing them. For positive integers $k$, define
$$
L(k)=\operatorname{lcm}(1,2,\ldots,k),\qquad
b(k)=\lfloor\log_2 k\rfloor
$$
and
$$
R(k)=k\,h(k)^{b(k)},\qquad
R_*(k)=L(k)\,h_*(k)^{b(k)}.
\tag{2}
$$
All these functions are nondecreasing on the positive integers.

**Theorem 1.** Suppose that $H$ has a series
$$
1=H_0\le H_1\le\cdots\le H_d=H
\tag{3}
$$
in which all $H_i$ are normal in $A$ and all $H_i/H_{i-1}$ are layers. Define two sequences by
$$
F_0(n)=F^*_0(n)=1,
$$
$$
F_j(n)=F_{j-1}(n)R(n F_{j-1}(n)),\qquad
F^*_j(n)=F^*_{j-1}(n)R_*(n F^*_{j-1}(n)).
\tag{4}
$$
If $U$ is an ordinary $A$-covering subgroup of $H$, then $[H:U]\le F_d(n)$. If $U$ is an $A$-prime-power-covering subgroup of $H$, then $[H:U]\le F^*_d(n)$.

In particular the conjectural bound exists on any class with a common upper bound on the length of such a normal series, even if the sizes of its individual layers are unrestricted.

**Corollary 2.** For ordinary covering and soluble $H$ of derived length at most $d$,
$$
[H:U]\le n^{2^d-1}.
\tag{5}
$$
This includes all metabelian $H$ with bound $n^3$. For prime-power covering in the same class, one may instead use the sequence $D_0=1$, $D_j=D_{j-1}L(nD_{j-1})$.

**Corollary 3.** Theorem 1 applies to all $H$ of bounded upper socle length. The upper socle series begins at $1$ and takes successive preimages of the socle of the quotient; its terms are characteristic in $H$. Every socle of a finite group is a direct product of abelian elementary constituents and nonabelian simple constituents (some may be repeated). Indeed distinct minimal normal subgroups centralize one another, each is characteristically simple, and one can choose a maximal independent collection of such subgroups generating the socle. Thus its factors are layers. Unlike bounded upper socle length, an abelian-layer bound also permits, for example, cyclic groups of arbitrary prime-power exponent in a single layer.

## 3. A normal-layer estimate

The key point is the following statement, in which the layer need not be minimal normal and the subgroup need not supplement it.

**Lemma 4.** Let $N\unlhd A$ with $N\le H$ be a layer as above. Set
$$
W=U\cap N,\quad m=[H:UN],\quad k=[A:UN]=nm.
\tag{6}
$$
If $U$ covers $H$ ordinarily, then $[N:W]\le R(k)$; if it covers $H$ in prime-power order, then $[N:W]\le R_*(k)$. For abelian $N$ alone these estimates improve to $[N:W]\le k$ and $[N:W]\mid L(k)$, respectively.

*Proof.* The group $N$ is covered, in the same sense, by the $A$-conjugates of $W$: conjugation by $A$ preserves $N$, and membership of a conjugate in $U$ is therefore membership in $U\cap N$. Since $N\unlhd A$, $UN$ is a subgroup. Also $U$ normalizes $W$. Choose representatives $a_1,\ldots,a_k$ for the right cosets $(UN)a_i$ in $A$. For $a=u x a_i$ with $u\in U$ and $x\in N$, we have $W^a=(W^x)^{a_i}$. Consequently all relevant $W$-conjugates lie in these at most $k$ families:
$$
\{(W^x)^{a_i}:x\in N\},\qquad 1\le i\le k.
\tag{7}
$$
In fact each family is exactly the $N$-conjugacy family of $W^{a_i}$, because $a_i$ normalizes $N$. This observation is why the number of layers, rather than the number of their chief factors, is sufficient.

### 3.1. Subdirectness and diagonal blocks

The subgroups $B=Z(N)$ and $S=[N,N]$ are characteristic in $N$, since the nonabelian simple factors have trivial centers and are perfect. Thus restrictions of conjugation by $A$ preserve $B$ and $S$ and permute the simple direct factors of $S$ within their isomorphism types: these factors are exactly the minimal nontrivial normal subgroups of $S$.

Write $W_S$ for the image of $W$ under the projection onto $S$. We first show that $W_S$ projects onto each simple coordinate. Fix a type $T$ and an element $z\in T$. In the ordinary case take $z$ arbitrary; in the prime-power case require it to be a $p$-element for some prime $p$. Using fixed identifications with $T$, place $z$ in every coordinate of type $T$, and the identity in every other factor and in $B$. The resulting element of $N$ (a $p$-element in the second case) has an $A$-conjugate in $W$. Every type-$T$ coordinate of this conjugate is an automorphic image of $z$; therefore the projection of $W$ onto a fixed such coordinate meets the $\operatorname{Aut}(T)$-class of every required $z$. Saxl's theorem [2, Theorem 1.2; 10] in the ordinary case, or the Guralnick--Saxl theorem [5, Theorem 2.1; 11] in the prime-power case, forces this coordinate projection to be all of $T$.

We recall the elementary direct-product description of a subdirect product of nonabelian simple groups. It is a product of diagonal subgroups on a partition of the simple coordinates, each block using only one isomorphism type. In a block of size $r$, its diagonal is of the form
$$
\{(\phi_1(t),\ldots,\phi_r(t)):t\in T\}
$$
under fixed identifications and automorphisms $\phi_j$ of $T$. This is the usual Goursat argument (compare [6, Lemma 2.1] in the homogeneous case). For completeness, induct on the number of coordinates: project the subdirect subgroup onto all but the last coordinate. By induction the image is a direct product of nonabelian simple diagonal groups. Goursat's lemma for this product and the last simple group gives either their full direct product or the graph of a surjection from the product onto the last simple group. A surjection sends each direct factor to a normal subgroup of the last group: at least one is onto, and two cannot both be onto since their images commute. The unique nontrivial factor maps isomorphically and joins the last coordinate to its block. This proves the description, including mixed types.

Hence $W_S$ is such a product and is perfect. Let $W_B$ denote the projection of $W$ onto $B$. Because $B$ is abelian, $[W,W]$ is contained in $1\times S$, and its projection onto $S$ is $[W_S,W_S]=W_S$. Thus $1\times W_S\le W$. Removing the $S$ component from each element of $W$ then shows
$$
W=W_B\times W_S.
\tag{8}
$$
For each type $T$, let $b_T$ be the number of diagonal blocks of that type, and put $\Delta_T=r_T-b_T\ge0$. The index is
$$
[N:W]=[B:W_B]\prod_T |T|^{\Delta_T}.
\tag{9}
$$
Conjugation by $N$ preserves the coordinate partition, since it acts internally on each simple coordinate and trivially on $B$. Conjugation by $A$ merely permutes the coordinates within their types and changes component automorphisms. In each family in (7) the values $\Delta_T$ are therefore the same.

### 3.2. Ordinary covering

Take a random element of the *label space*: choose $b\in B$ uniformly, and independently assign to each simple coordinate of type $T$ one of the $c_T$ automorphism classes, uniformly. This is not a claim about the distribution of conjugacy classes of a uniformly random element of $N$. Every label assignment is realized by some actual element of $N$ by choosing a representative of each class.

For an element of $N$ to belong to any member of one of the families (7), two necessary conditions are:

1. Its $B$ component lies in the fixed conjugate $(W_B)^{a_i}$.
2. Its coordinate labels are equal throughout each block of the corresponding diagonal partition.

The probability of the first condition is $[B:W_B]^{-1}$. A block of size $r$ with alphabet size $c_T$ requires equality of $r$ independent labels; this has probability $c_T^{-(r-1)}$. All blocks are disjoint. The two conditions together therefore have probability exactly
$$
[B:W_B]^{-1}\prod_T c_T^{-\Delta_T}
$$
for each family. Covering of $N$ implies that every label assignment satisfies these necessary conditions for at least one family. The union bound with at most $k$ families yields
$$
[B:W_B]\prod_T c_T^{\Delta_T}\le k.
\tag{10}
$$
Every $c_T$ is at least $2$ (the identity and a nonidentity class). Equation (10) implies $\sum_T\Delta_T\le b(k)$; each type with $\Delta_T>0$ satisfies $c_T\le k$, hence $|T|\le h(k)$ by (1). Also $[B:W_B]\le k$. Now (9) gives
$$
[N:W]\le k h(k)^{b(k)}=R(k).
$$
If $S=1$, the argument simply gives $[N:W]\le k$.

### 3.3. Prime-power covering

Fix a prime $p$, and let $B_p$ be the (unique) Sylow $p$-subgroup of $B$; write $(W_B)_p=W_B\cap B_p$. Replace the random element of $B$ by a uniform element of $B_p$, and replace every alphabet by the automorphism classes of $p$-elements of its simple group, of size $c_{T,p}$. The identity is included, so every alphabet is nonempty, even for primes that do not divide the group's order. Every resulting assignment is realized by a $p$-element of $N$, since a tuple of $p$-elements has $p$-power order.

The same calculation now gives, for every prime $p$,
$$
[B_p:(W_B)_p]\prod_T c_{T,p}^{\Delta_T}\le k.
\tag{11}
$$
Here $B_p$ is characteristic in $B$, so $[B_p:(W_B)_p]$ is unchanged by any automorphism inducing the families (7).

First, each $[B_p:(W_B)_p]$ is a $p$-power at most $k$. These indices for distinct primes multiply to $[B:W_B]$, which consequently divides $L(k)$: the largest $p$-power dividing $L(k)$ is exactly the largest $p$-power not exceeding $k$.

Second, every nonabelian finite simple group has even order by the Feit--Thompson odd-order theorem [12]; by Cauchy's theorem it contains an involution. Thus $c_{T,2}\ge2$, and (11) at $p=2$ shows $\sum_T\Delta_T\le b(k)$. For a type with $\Delta_T>0$, (11) also gives $c_{T,p}\le k$ for every prime $p$, because all the other factors are at least $1$. The second order bound of (1) now yields $|T|\le h_*(k)$. Substitute these estimates in (9):
$$
[N:W]\le L(k)h_*(k)^{b(k)}=R_*(k).
$$
For $S=1$ the asserted divisibility of the index is already proved. This proves Lemma 4. $\square$

## 4. Induction on layers

For ordinary covering, the quotient $H/N$ inherits covering by $UN/N$ under the conjugation of $A/N$.

The same fact holds for prime-power covering. For a $p$-element $xN\in H/N$, choose any lift $x\in H$. In the cyclic group $\langle x\rangle$, write $x=x_p x_{p'}$ with commuting factors of $p$-power and prime-to-$p$ order, respectively. The image of $x_{p'}$ is trivial because it lies in the cyclic $p$-group generated by $xN$ and has order prime to $p$. Thus $x_p$ is a $p$-element lifting $xN$. It is $A$-conjugate into $U$, which after passage to the quotient proves the assertion.

In particular, let $N=H_1$ from (3). The ambient index in the quotient is still $n$:
$$
[A/N:H/N]=[A:H]=n.
$$
The quotient has a series of at most $d-1$ layers. Equal successive terms of the series can be discarded or retained as trivial layers. The case $d=0$ is $H=1$, and its index is $1$. By induction, in the ordinary case
$$
m=[H:UN]\le F_{d-1}(n).
$$
The index product formula and Lemma 4 give
$$
[H:U]=[H:UN][UN:U]
      =m[N:U\cap N]\le m R(nm).
$$
Since $R$ is nondecreasing, this is at most $F_{d-1}(n)R(nF_{d-1}(n))=F_d(n)$. In the prime-power case replace $F,R$ by $F^*,R_*$ in the identical induction. This proves Theorem 1.

For soluble $H$, its derived series has characteristic terms and all its factors are abelian. Use only the sharper abelian estimate of Lemma 4. Starting with $E_0=1$, the recurrence is $E_j=n E_{j-1}^2$. If $E_{j-1}=n^{2^{j-1}-1}$, then the next exponent is $1+2(2^{j-1}-1)=2^j-1$. Thus $E_j=n^{2^j-1}$ for all $j$, including $n=1$, as claimed. For prime-power covering the sharper abelian recurrence is $D_j=D_{j-1}L(nD_{j-1})$. This proves Corollary 2.

**Automorphism formulation.** Suppose instead $C\le\operatorname{Aut}(H)$ contains $\operatorname{Inn}(H)$, with $[C:\operatorname{Inn}(H)]=n$, and the series is $C$-invariant. For (7), let $J$ be the image in $\operatorname{Inn}(H)$ of $UN$ under inner conjugation. Since $J$ contains the images of both $U$ and $N$, an inner automorphism from $J$ has the same effect on $W$ as conjugation by an element of $N$, up to the action of an element of $U$ that normalizes $W$. There are at most
$$
[C:J]=n[H:UN Z(H)]\le n[H:UN]
$$
families. This suffices for Lemma 4 with $k=n[H:UN]$. Under quotient by $N$, the image of $C$ contains the inner automorphisms of $H/N$, and the index over them is at most $n$: it is a quotient of $C/\operatorname{Inn}(H)$. The functions in (4) are nondecreasing also in $n$, immediately by induction. Thus the proof of Theorem 1 also establishes its automorphism formulation, without changing the bounds.

The theorem can equally be applied to $H/U_A$ under the induced ambient group or automorphism action, since the covering property passes to the quotient and the index $[H:U]$ is unchanged by this core quotient. Thus a series as in (3) for the core quotient suffices.

## 5. Scope and examples

The bounded-layer hypothesis is useful when chief factors are numerous, but layers can be grouped. A finite group may have high $A$-chief length while its derived or upper socle series is short. The assertion does not posit a bound on the number of layers as a function of $n$; that is precisely a limitation that leaves the general conjectures open.

Here is an explicit family illustrating the distinction in structural hypotheses. Let $V$ be the additive group of $\mathbb F_9$. Let $\mathbb F_9^\times$ act on $V$ by scalar multiplication, and let
$$
A_0=V\rtimes\mathbb F_9^\times,\qquad
H_0=V\rtimes\{1,-1\},\qquad
U_0=\mathbb F_3^+\rtimes\{1,-1\}.
$$
These are groups of orders $72,18,6$, respectively. The subgroup $H_0$ is normal in $A_0$ since it is the preimage of a subgroup of the abelian multiplicative group. Every nonzero translation in $V$ is $A_0$-conjugate to a translation by an element of $\mathbb F_3$. Every element of $H_0$ with multiplier $-1$ is $V$-conjugate to the affine map $x\mapsto -x$, because translation conjugation changes its constant term by twice a field element and $2\ne0$ in characteristic three. Thus $U_0$ covers $H_0$. The intersection of the conjugates of $U_0$ is trivial: the scalar conjugates intersect in zero on translations (the $\mathbb F_3$-lines), while conjugating $U_0$ by all translations excludes each particular element with multiplier $-1$. This is the old quartic maximal-subgroup example, not a new example at index four.

For any integer $r\ge2$ take the direct products $A=A_0^r,H=H_0^r,U=U_0^r$. Coverage is coordinatewise, and the $A$-core of $U$ is trivial. We obtain
$$
[A:H]=4^r,\qquad [H:U]=3^r .
$$
The group $H$ has derived length two. Its $A$-chief length is at least $2r$, as one can form $2r$ successive nontrivial normal sections by adjoining the translation subgroup and then the full group in each of the $r$ independent coordinates. No uniform upper bound on this chief length holds over the family. The subgroup $U$ is not maximal for $r\ge2$. The action of $H$ on $H/U$ is the product of $r$ natural degree-three actions of $S_3$: the kernel on each coordinate is the translation line $\mathbb F_3^+$, and the resulting image is $S_3^r$ on $3^r$ points. Each minimal normal subgroup of this image is the order-three subgroup in a single coordinate (a normal subgroup with a nontrivial projection in a factor has nontrivial intersection with that factor, by commuting with elements supported in the factor, since $S_3$ is centerless). It moves only that coordinate, so it is not transitive. Also each minimal $A$-normal subgroup of $H$ lies in a single coordinate: the same commutator argument with $H_0$ (which is centerless) shows this; in that coordinate the only minimal nontrivial $A_0$-normal subgroup of $H_0$ is $V$, since the multiplicative group acts transitively on $V\setminus\{0\}$ and an $A_0$-normal subgroup meeting $V$ trivially centralizes $V$. Hence no minimal $A$-normal subgroup of $H$ supplements $U$ for $r\ge2$. The example illustrates why the hypotheses of the bounded-layer result are distinct from maximality, innately transitive action, supplementing a minimal invariant subgroup, and a single fixed chief-length bound. It does not assert unbounded $[H:U]$ at any fixed $n$.

The ordinary and prime-power results are genuinely different assertions. For a simple illustration consider the additive group
$$
H=\mathbb F_9^+\times\mathbb F_{25}^+.
$$
Let a cyclic group of order $24$ act by simultaneously multiplying the two components by generators of $\mathbb F_9^\times$ and $\mathbb F_{25}^\times$, respectively; these generators have orders $8$ and $24$. Let $A$ be the semidirect product and $U=\mathbb F_3^+\times\mathbb F_5^+$. Each nonidentity prime-power element of $H$ has just one nonzero component; hence it is conjugate into $U$. On projective lines the two cyclic actions have periods $4$ and $6$. Choose an element whose first nonzero component belongs to the base $\mathbb F_3$-line and whose second belongs to the image of the base $\mathbb F_5$-line after multiplication by one of the generators. Bringing both components to the base lines would require an exponent congruent to $0$ modulo $4$ and to $-1$ modulo $6$; their parities conflict. Conjugation by the abelian group $H$ has no effect. Thus $U$ is prime-power covering but not ordinary covering, at $n=24$ and index $15$. This example only illustrates the different definitions.

## 6. Reproducible finite checks and limits

The companion `verify.py` uses exact integer arithmetic and requires only the Python standard library. It checks the probability count for the finite independent-label models used in (10) and (11), including small partitions with distinct alphabet sizes and a finite multi-partition cover. It checks the least-common-multiple bound on primewise indices and the formula for the ordinary abelian recurrence for selected parameters. It also enumerates the two finite base examples in Section 5, including the core and the covering property in the quartic example and the difference between the ordinary and prime-power covering properties in the second example. The product-family assertions and Theorem 1 are proved mathematically above. These computations are finite regression checks, not a computational proof of the order bounds, a classification of finite groups, or a proof of either unrestricted conjecture.

A bounded, targeted search of public GitHub files returned the formal statement of Kourovka 11.71 (an open theorem with a placeholder proof), catalogs, and the known literature. In addition, targeted scholarly searches through 1 January 2027 located the results cited in Section 1, but did not locate the bounded mixed-layer estimates here or the displayed derived-length recurrence. This is a limited search, not an absolute claim of priority. The simple-group projection, diagonal subgroup structure, order bounds and odd-order theorem are expressly credited as prior ingredients. The result is a bounded-layer restriction with a direct probabilistic counting proof, not a resolution of general Neumann--Praeger. This note has internal mathematical and reproducibility checks, not external peer review or journal acceptance.

## References

[1] E. I. Khukhro and V. D. Mazurov (eds.), *Unsolved Problems in Group Theory: The Kourovka Notebook*, Issue 21 (2026), p. 54, Problem 11.71 in the section for the 11th issue (1990), [public notebook PDF](https://kourovkanotebookorg.wordpress.com/wp-content/uploads/2026/12/21tkt-2.pdf#page=54).

[2] C. E. Praeger, Kronecker classes of fields and covering subgroups of finite groups, *J. Austral. Math. Soc.* (A) **57** (1994), 17--34, [DOI:10.1017/S1446788700036028](https://doi.org/10.1017/S1446788700036028). Conjectures 4.3 and 4.3′ (p. 26), Theorems 1.2, 3.1, 4.4--4.6.

[3] M. Cazzola, L. Gogniat and P. Spiga, Kronecker classes and cliques in derangement graphs, *J. Austral. Math. Soc.* **121** (2026), 307--335, [DOI:10.1017/S1446788726101505](https://doi.org/10.1017/S1446788726101505). Conjecture 1.3 and proof for $n=3$.

[4] M. Fusari, A. Previtali and P. Spiga, Cliques in derangement graphs for innately transitive groups, *J. Group Theory* **27** (2024), 929--965, [DOI:10.1515/jgth-2023-0284](https://doi.org/10.1515/jgth-2023-0284), [arXiv:2311.05575](https://arxiv.org/abs/2311.05575).

[5] M. Giudici, L. Morgan and C. E. Praeger, Prime power coverings of groups and field extensions, *Forum Math. Sigma* **14** (2026), e131, [DOI:10.1017/fms.2026.10281](https://doi.org/10.1017/fms.2026.10281). Conjectures 1.2--1.4, Theorems 1.5, 1.6, 2.1, 2.2, Eq. (2.1), Lemma 5.7 (identity counted as a $p$-element).

[6] M. Fusari, S. Harper and P. Spiga, Kronecker classes, normal coverings and chief factors of groups, *Bull. Austral. Math. Soc.* **113** (2026), 108--115, [DOI:10.1017/S0004972725000176](https://doi.org/10.1017/S0004972725000176), [arXiv:2410.02569v1](https://arxiv.org/abs/2410.02569v1). Theorem 1.2 in the journal version (Theorem 2 in the preprint), Lemma 2.1, Section 2.2, Proposition 3.1.

[7] J. Anzanello and P. Spiga, An equivalence between a conjecture of Neumann--Praeger on Kronecker classes and a conjecture on cliques of derangement graphs, [arXiv:2601.20500v1](https://arxiv.org/abs/2601.20500v1), 2026. Theorems 1.3 and 1.4.

[8] L. Pyber, Finite groups have many conjugacy classes, *J. London Math. Soc.* (2) **46** (1992), 239--249, [DOI:10.1112/jlms/s2-46.2.239](https://doi.org/10.1112/jlms/s2-46.2.239). Lemma 4.4, as invoked in [6, Section 2.2].

[9] M. Giudici, L. Morgan and C. E. Praeger, Finite simple groups have many classes of $p$-elements, *Pacific J. Math.* **336** (2025), 137--160, [DOI:10.2140/pjm.2025.336.137](https://doi.org/10.2140/pjm.2025.336.137), [arXiv:2411.18863](https://arxiv.org/abs/2411.18863). Theorem 1.1; restated in [5, Theorem 2.2].

[10] J. Saxl, On a question of W. Jehne concerning covering subgroups of groups and Kronecker classes of fields, *J. London Math. Soc.* (2) **38** (1988), 243--249, [DOI:10.1112/jlms/s2-38.2.243](https://doi.org/10.1112/jlms/s2-38.2.243). Proposition 2; restated in [2, Theorem 1.2] and [7, Theorem 2.1].

[11] R. M. Guralnick, Zeros of permutation characters with applications to prime splitting and Brauer groups, *J. Algebra* **131** (1990), 294--302, [DOI:10.1016/0021-8693(90)90177-P](https://doi.org/10.1016/0021-8693(90)90177-P). Theorem 2.1, as restated in [5, Theorem 2.1].

[12] W. Feit and J. G. Thompson, Solvability of groups of odd order, *Pacific J. Math.* **13** (1963), 775--1029, [publisher scan](https://msp.org/pjm/1963/13-3/pjm-v13-n3-p01-s.pdf). Odd-order theorem.
