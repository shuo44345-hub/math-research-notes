---
title: "Degree-monotone McKay bijections for alternating groups"
date: "2 January 2027"
---

## Abstract

For every odd prime \(p\), we construct a degree-nonincreasing McKay bijection for the symmetric group that commutes with tensoring by the sign character. Restriction across the index-two alternating subgroups then gives Giannelli's Conjecture A for every ordinary alternating group. The construction refines the core-fiber method and degree estimates in Giannelli's proof for symmetric groups. The essential new issue is matching the fixed characters of the sign involution and ensuring sufficient capacity among its free orbits. Twelve finite exceptional digit cases are proved by an exhaustive exact calculation of character degrees, with a standalone verifier.

## 1. Statement and scope

For a finite group \(G\), let \(\operatorname{Irr}_{p'}(G)\) be its complex irreducible characters of degree not divisible by \(p\). If \(P\) is a Sylow \(p\)-subgroup, Giannelli [1, Conjecture A] asks for a bijection from \(\operatorname{Irr}_{p'}(G)\) onto \(\operatorname{Irr}_{p'}(N_G(P))\) such that every character is mapped to a character of at most its degree.

For odd \(p\), choose \(P_n\in\operatorname{Syl}_p(S_n)\), so \(P_n\leq A_n\), and put \(N_n=N_{S_n}(P_n)\). Write \(\sigma_n\) for the ordinary sign character of \(S_n\), and also for its restriction to \(N_n\) when the group is clear.

**Theorem 1.** For every odd prime \(p\) and every \(n\geq 0\), there is a bijection
\[
\varepsilon_n:\operatorname{Irr}_{p'}(S_n)\longrightarrow
\operatorname{Irr}_{p'}(N_n)
\]
with
\[
\varepsilon_n(\chi)(1)\leq\chi(1),\qquad
\varepsilon_n(\chi\sigma_n)=\varepsilon_n(\chi)\sigma_n.
\]

Here \(S_0\) is trivial. All normalizers may be taken for arbitrary conjugate choices of the Sylow subgroup.

**Theorem 2.** Giannelli's Conjecture A holds for every ordinary alternating group \(A_n\) and every prime \(p\).

Theorem 2 follows from Theorem 1 for odd \(p\); the prime \(2\) is already covered in [3]. The result of [1, Theorem 1.1] for symmetric groups does not impose the equivariance in Theorem 1. Earlier ordinary and Galois-refined McKay correspondences for alternating groups, including [2, Theorem A], do not impose the degree inequality asserted here. For comparison, [3, concluding discussion] identifies the alternating groups as a remaining family in connection with this degree refinement. Conjecture A also has previously established \(p\)-solvable and cyclic-Sylow cases (see [1, Introduction] and [4]); we do not claim those cases as new. In addition, [4, Theorems 3.4, 3.5, 4.1] proves the blockwise degree inequality for nilpotent and inertial blocks and for certain blocks with nontrivial abelian defect group \(P\), cyclic inertial quotient \(E\) acting freely on \(P\setminus\{1\}\), \(|\operatorname{Irr}(B)|=|\operatorname{Irr}(P\rtimes E)|\), and either \(p\) odd or \(|E|=|P|-1\). Those already covered block cases are not claimed as new. The principal new conclusion concerns the remaining ordinary alternating groups at odd primes, with noncyclic Sylow subgroup. We do not settle the conjecture for all finite groups, for their nontrivial central covers, or the blockwise Conjecture B. No Galois equivariance or compatibility with restriction to the normalizer is asserted; the latter stronger condition is known to fail for symmetric groups [1, Remark 5.4].

## 2. Index-two groups and core fibers

We use the usual character theory of symmetric groups, including the hook-length formula, Littlewood--Richardson restriction, and the core--quotient parametrization; see [1, Section 2] and [5,6]. A partition \(\lambda\) has conjugate partition \(\lambda'\); its symmetric-group irreducible character has degree \(f^\lambda\), the number of standard Young tableaux of shape \(\lambda\).

### 2.1. Restriction and fixed counts

Let \(H\) be a finite group with a nontrivial character \(\sigma:H\to\{1,-1\}\), and let \(K=\ker\sigma\). We recall the index-two form of Clifford theory [7, Chapter 6]. A pair \(\{\chi,\chi\sigma\}\) of distinct irreducible characters of \(H\) restricts to a single irreducible character of \(K\), of degree \(\chi(1)\). A character fixed by tensoring with \(\sigma\) restricts to two different irreducible characters of \(K\), both of degree \(\chi(1)/2\). These exhaust the irreducibles of \(K\), with disjoint restriction classes. For odd \(p\), the corresponding degrees are prime to \(p\) on one side exactly when they are so on the other.

In particular, if \(t_H=|\operatorname{Irr}_{p'}(H)|\) and \(F_H\) counts its characters fixed by \(\sigma\), then
\[
|\operatorname{Irr}_{p'}(K)|=(t_H+3F_H)/2.
\tag{1}
\]

If \(n\geq p\), the normalizer \(N_n\) contains odd permutations. Indeed on any orbit of size \(p^k\) the normalizer of the iterated Sylow subgroup contains a multiplier permuting the \(p\) top-level blocks by a primitive-root multiplier, a \((p-1)\)-cycle on their nonzero labels. Each block has odd size \(p^{k-1}\); thus this is an odd permutation. The standard decomposition of \(N_n\) into orbit-size factors [1, Section 3.1] places such an element in \(N_n\). Its even subgroup is \(N_{A_n}(P_n)=N_n\cap A_n\). Applying the preceding restriction rule to a sign-equivariant bijection as in Theorem 1 gives the degree inequality for \(A_n\): matched free pairs restrict to characters of unchanged degree, and matched fixed characters give two pairs with both degrees halved. The case \(n<p\) has trivial Sylow subgroup, so is immediate. This will prove Theorem 2 once Theorem 1 is established.

### 2.2. Core decomposition

Fix \(p\) odd. Induct on \(n\), using the identity map when \(n<p\). Write
\[
n=aq+r,\qquad q=p^k,\quad 1\leq a\leq p-1,\quad k\geq1,\quad 0\leq r<q.
\]
Thus \(q\) is the largest power of \(p\) in the expansion of \(n\). For \(\gamma\vdash r\) with \(p\nmid f^\gamma\), let
\[
\mathcal F_\gamma=\{\lambda\vdash n:C_q(\lambda)=\gamma\}.
\]
Every such partition has \(q\)-quotient of size \(a\). The core characterization [1, Proposition 2.2] says that these fibers partition the \(p'\)-degree irreducibles of \(S_n\). The normalizer decomposes as
\[
N_n=N_{aq}\times N_r,\qquad N_{aq}=N_q\wr S_a.
\tag{2}
\]
By the inductive hypothesis, we already have a sign-equivariant degree-nonincreasing bijection on \(S_r\). The required local fiber consists of the characters
\(\theta\times\varepsilon_r(\chi^\gamma)\), for \(\theta\in\operatorname{Irr}_{p'}(N_{aq})\). Its sign action uses the product of the signs on both factors. Each fiber has the same cardinality as \(\operatorname{Irr}_{p'}(N_{aq})\) by [1, Lemma 2.3].

It suffices to match \(\lambda\in\mathcal F_\gamma\) to \(\theta\in\operatorname{Irr}_{p'}(N_{aq})\) so that
\[
 f^\lambda\geq f^\gamma\theta(1).
\tag{3}
\]
Indeed, multiplication by \(\varepsilon_r(\chi^\gamma)(1)\leq f^\gamma\) gives the desired inequality. For \(\gamma\ne\gamma'\), it suffices to construct such a bijection on one core fiber; the other is matched by tensoring with sign on both sides. For \(\gamma=\gamma'\) we must find a matching commuting with the sign involutions within that fiber.

We first verify that the two sides of a self-conjugate core fiber have equal numbers of fixed characters. With the usual \(q\)-quotient numbering, conjugation reverses the order of the \(q\) components and conjugates each component. For clarity, in the infinite beta-set \(B_\lambda=\{\lambda_i-i:i\geq1\}\), one has \(B_{\lambda'}=\{-1-b:b\notin B_\lambda\}\). The reflection \(qj+i\mapsto q(-j-1)+(q-1-i)\) exchanges complementary beads and gaps on paired runners. Removing the runner charge to obtain the quotient partition gives conjugate partitions on the reflected runners. In a self-conjugate core fiber the condition that a quotient be fixed therefore depends only on \(q,a\), not on the core. The fixed count is precisely that in the fiber of the empty core for \(S_{aq}\), which consists of its \(p'\)-degree characters by [1, Proposition 2.2].

On the other hand, the ordinary McKay equalities for \(S_{aq}\) and \(A_{aq}\) are already known, for instance from [1, Lemma 2.3] and [2, Theorem A]. The sign is nontrivial on \(N_{aq}\). Applying (1) to both index-two pairs yields equality of fixed counts for \(S_{aq}\) and \(N_{aq}\). This proves the desired fixed-count equality. In turn the free orbits, all of size two, occur in equal numbers. No equality of their degree distributions has yet been assumed.

### 2.3. Matching principle

Put
\[
D=\max_{\theta\in\operatorname{Irr}_{p'}(N_{aq})}\theta(1),\qquad L=(p-1)^k.
\]
We call a partition in the fiber *large* if \(f^\lambda\geq D f^\gamma\), so that it can be assigned to any local character. Every fiber contains the two partitions
\[
E_+=\gamma+(aq),\qquad E_-=\gamma\cup(1^{aq}).
\tag{4}
\]
The two displayed operations respectively add \(aq\) boxes to the first row or \(aq\) parts of size one. Their \(q\)-cores are \(\gamma\). They are distinct and satisfy \(f^{E_\pm}\geq f^\gamma\). By [1, Lemmas 2.1(b), 3.11], for \(aq\geq5\) every other partition in the fiber has
\[
 f^\lambda\geq(aq-1) f^\gamma.
\tag{5}
\]
Indeed Littlewood--Richardson restriction contains a constituent with factor \(\chi^\gamma\) and other factor a nonlinear character of \(S_{aq}\).

In a self-conjugate core fiber we will ensure all fixed partitions are large. We partition the set of nonlarge partitions, enlarged to include (4) whether large or not, into sign-invariant groups. These groups are made up of free orbits. We assign each group to a disjoint sign-invariant pool of free local characters, with size at least the number in its group and sufficiently small degrees for (3). In the first pool we reserve the images of (4) as a sign-related pair of linear characters; inequality (5) then handles all its other members. Such an assignment is possible orbit by orbit because the respective cardinalities are even. The remaining free orbits can then be matched arbitrarily and the fixed characters arbitrarily, using the equality of both counts proved above. All remaining global characters are large. For nonself-conjugate cores the same cardinalities and degree bounds suffice without a sign condition within the chosen fiber.

The local pools below are obtained from the usual multipartition description of wreath product characters. For a base label \(\phi\in\operatorname{Irr}_{p'}(N_q)\), let \(\nu_\phi\) be its component partition. The sizes sum to \(a\), and the character degree is
\[
a!\prod_\phi\frac{\phi(1)^{|\nu_\phi|} f^{\nu_\phi}}{|\nu_\phi|!}.
\tag{6}
\]
All such characters have degree prime to \(p\) since \(a<p\); this description is exhaustive by Clifford theory and the tensor extension in [1, Section 2.2]. The sign on \(N_q\wr S_a\) is the product of signs of its base permutations and the sign of its block permutation, because \(q\) is odd. Consequently tensoring by sign replaces the label \(\phi\) by \(\phi\sigma_q\) and conjugates the corresponding component partition. In particular it pairs off all linear base labels, whose number is \(L\) by [1, Corollary 3.3]. An array supported on linear labels with an odd total size cannot be fixed. An array supported on linear labels with a unique largest nonzero multiplicity cannot be fixed either: the label having that multiplicity would have to be its own sign translate. Both observations will be used repeatedly.

## 3. One top-level block

If \(a=1\), [1, Lemma 2.4] describes the \(q\) partitions in the fiber by their unique hook of length \(q\), with leg length \(i=0,\ldots,q-1\). The Littlewood--Richardson constituent with hook partition \((q-i,1^i)\) has degree \(\binom{q-1}{i}f^\gamma\). For every \(1\leq i\leq q-2\), this is at least \((q-1)f^\gamma\geq Lf^\gamma\). By [1, Lemma 3.8], \(D=L\), so these partitions are large. The two endpoints are (4); for a self-conjugate core they are interchanged by sign. There is a free pair of local linear characters since \(L\geq2\). Reserve that pair for the endpoints. All fixed partitions are large, and the matching principle applies (no bound (5) is needed for this case).

## 4. Two top-level blocks

Suppose \(a=2\) and \(q\geq5\). The case \(p=3,k=1,a=2\) is included in the finite proof below. From [1, Proposition 3.9], \(D=L^2\). By [1, Lemma 3.12(a)], if a partition \(\lambda\) in the fiber has both width and height at most \(2q-2\), restriction to \(S_{2q}\times S_r\) contains a constituent indexed by \(\mu\subseteq\lambda,\gamma\). Its first degree factor is at least \(q(2q-3)\), which is greater than or equal to \(L^2\). Thus \(\lambda\) is large. For a self-conjugate \(\lambda\), its first row and first column together have \(2\lambda_1-1\leq n\) boxes. In particular its width and height are at most \(3q/2\leq2q-2\). Every fixed partition is large.

Here we verify a bound on the number of exceptions to largeness in the proof of [1, Theorem 4.6, Case 1]. A quotient of size two either uses one component, or consists of single boxes on two distinct runners. In the first situation the partition is obtained from \(\gamma\) by a \(2q\)-hook, its possible leg lengths ranging over \(0,\ldots,2q-1\). All but the four extreme indices \(0,1,2q-2,2q-1\) are large, by the hook-degree bound \(\binom{2q-1}{i}\geq L^2\) and Lemma 2.4 of [1]. The endpoints (4) are included among the four.

In the second situation use the padded core beta-set
\[
X=\{0,\ldots,q-1\}\ \cup\
\{q+\gamma_i+\ell(\gamma)-i:1\leq i\leq\ell(\gamma)\}.
\]
The extra set is empty when the core is empty. Each of the two chosen runners contributes a downward move of its topmost bead by \(q\). If neither the runner of the maximum beta number nor runner zero is moved, the resulting maximum beta number is at most \(\max X+q-1\), and beta number zero stays occupied. The former bound gives width at most \(\gamma_1+q-1\) (where \(\gamma_1=0\) for the empty core), and the latter gives height at most \(q+\ell(\gamma)-1\). Both are at most \(2q-2\). The two exceptional runners contribute at most \(2(q-1)\) pairs, whether or not they are different. This argument also works for the empty core, whose maximal runner is \(q-1\). We conclude that the set of all nonlarge partitions together with (4) has size at most \(2q+2\).

Use the following sign-invariant local pool, omitting its fixed characters:

- a single linear base label with a size-two row or column component (there are \(2L\) such characters, each of degree one);
- two distinct linear base labels with singleton components (there are \(\binom L2\) such characters, of degree two; exactly \(L/2\) are fixed, when the labels are sign partners);
- one linear label and one label of degree \(p-1\), with singleton components (there are \(L\,k(p-1)^{k-1}\) such characters by [1, Corollary 3.4], of degree \(2(p-1)\), none fixed because the two labels have different degrees and a linear label cannot be fixed).

The resulting free capacity is
\[
L+\frac{L^2}{2}+\frac{kL^2}{p-1}\geq2q+2.
\tag{7}
\]
For \(k=1,p\geq5\) the left side is \((p-1)(p+3)/2\), which suffices. For \(k\geq2,p\geq5\), \(L^2/q=((p-1)^2/p)^k\geq(16/5)^2\). For \(p=3,k\geq2\) the ratio is at least \(16/9\), while the combined coefficient of \(L^2\) in (7) is \((k+1)/2\geq3/2\). In every case (7) follows. The pool degrees are at most \(2(p-1)\leq2q-1\), there is a free pair of linears, and (5) applies. This completes the matching for two blocks.

## 5. At least three top-level blocks, with \(k\geq2\)

Now \(p\geq5\) and \(3\leq a\leq p-1\). Write \(x(\lambda)\) for the maximum first part or first column length among its \(q\)-quotient components. Write \(\Delta_j=\{\lambda\in\mathcal F_\gamma:x(\lambda)=j\}\). These sets are conjugation-invariant. By [1, Proposition 3.19], the width and height of \(\lambda\in\Delta_j\) are both at most \(r+jq\).

We use the inherited large-character estimate from [1, Theorem 4.6, Case 2]. Whenever \(\lambda\) has width and height at most \((a-1)q\), choose a Littlewood--Richardson constituent indexed by \(\mu\subseteq\lambda\) of size \(aq\) together with \(\gamma\). Since
\[
(a-1)q\leq a(q-q/p-q/p^2)
\]
for \(a\leq p-1\), Theorem 3.7 and Lemma 3.15 of [1] give
\[
 f^\mu\geq(p-1)^{ak}a!(p-1)!\ \geq\ D.
\]
The last inequality follows from [1, Proposition 3.9]. Consequently \(\lambda\) is large. In particular this holds whenever \(j\leq a-2\). It also holds for every self-conjugate partition in the fiber, whose width and height are at most \((n+1)/2\leq(a+1)q/2\leq(a-1)q\).

It remains to match a subset of \(\Delta_a\cup\Delta_{a-1}\), including (4). By [1, Lemma 3.21] its size is at most
\[
 C_a(q)=\begin{cases}2q^2+q,&a=3,\\2q^2+2q,&a\geq4.\end{cases}
\tag{8}
\]
We describe the pools of [1, Notation 4.4] in multipartition language. For a positive integer \(t\), denote by \(U_t\) the row and column partitions of \(t\), with duplicates removed, and by \(V_t\) these together with the hook \((t-1,1)\) and its conjugate when \(t\geq2\).

- \(X\): one linear label of multiplicity \(a\), component in \(V_a\).
- \(Y\): distinct linear labels of multiplicities \(a-1,1\), the first component in \(V_{a-1}\).
- \(Z\): three distinct linear labels of multiplicities \(a-2,1,1\), the first component in \(U_{a-2}\).

Every pool is sign-invariant and free: all are supported on linear labels; if \(a\) is odd use the odd total size, and if \(a\) is even and at least four use the unique largest multiplicity. All have degree at most \(a(a-1)\leq aq-1\) by (6). The pool \(X\) contains the desired sign pair of linear characters. These pools are disjoint, with the following capacities:
\[
\begin{aligned}
a=3:\quad &|X|=3L,\quad |Y|=2L(L-1),\quad |Z|=\binom L3;\\
a\geq4:\quad &|X|=4L,\quad |Y|\geq3L(L-1),\quad |Z|=6\binom L3.
\end{aligned}
\]
The bounds in [1, Lemmas 6.2--6.3] imply that \(|X|+|Y|+|Z|\geq C_a(q)\), except when \(a=3,p=5,k=2\). For that exception \(q=25,L=16\). As in [1, Theorem 4.6, Subcase (2.2)], add the pool of one degree-four base label and two distinct linear labels, all component sizes one. There are \(8\binom{16}{2}=960\) of these by Corollary 3.4 of [1], of degree \(24\). This added pool is free: by the fixed-count argument of Section 2.2 applied to \(S_q,N_q\), there is exactly one sign-fixed \(p'\)-degree character of \(N_q\), since \(S_q\) has only one self-conjugate \(p'\)-degree hook. The unique maximal-degree label of \(N_q\), of degree \(16\) by [1, Lemma 3.8], is necessarily fixed by sign. Hence no degree-four label is fixed. The union of the pools has capacity \(48+480+560+960=2048>1275=C_a(25)\). The additional pool is disjoint from \(X,Y,Z\). This completes the matching using (5).

## 6. The case \(k=1\), \(a\geq3\), \(p\geq11\)

We give the sign refinement of [1, Proposition 5.3]; the proof of its omitted small subcases will not be needed. Here \(q=p\), \(L=p-1\). By Lemma 5.2 of [1] every partition of width and height at most \(ap-3a\) is large, using (2) and \(D\leq(p-1)^a a!\). Every fixed partition satisfies this bound, since for \(p\geq11,a\geq3\),
\[
(n+1)/2\leq(a+1)p/2\leq ap-3a.
\]
For each of the following cases, only the nonlarge elements of the indicated \(\Delta_j\) need be matched (together with (4) in the first group). Thus we never require a fixed character to be mapped into a free pool.

**First group: \(\Delta_a\cup\Delta_{a-1}\).** If \(3a\leq p\), then \(r+(a-2)p\leq ap-3a\), so all other partitions are large. In this case the pools \(X,Y\) of Section 5 suffice when \(a\geq4\):
\[
4L+3L(L-1)=3p^2-5p+2\geq2p^2+2p.
\]
When \(a=3\), use \(X,Y,Z\). Their total is \((L^3+9L^2+8L)/6\geq2p^2+p\) for \(p\geq11\). These are free and their degree bounds are at most \(ap-1\), since \(a<p\). This also matches the first group when \(3a>p\) (where \(a\geq4\)).

**Second group: \(\Delta_{a-2}\).** When \(p<3a\leq2p\), the width bound \(r+(a-3)p\leq ap-3a\) shows that no further group is needed. For this paragraph assume \(a\geq6\); the remaining possibilities \((p,a)=(11,4),(11,5),(13,5)\) are covered by the finite calculation. The same second group will be used in the third case below.

The width and height of \(\lambda\in\Delta_{a-2}\) are at most \(r+(a-2)p\leq ap-2\). Littlewood--Richardson restriction and [1, Lemma 3.12(a)] therefore give
\[
 f^\lambda\geq ap(ap-3)f^\gamma/2.
\tag{9}
\]
The size of \(\Delta_{a-2}\) is \(p^3+3p^2\) by Lemma 3.21 of [1]. Use the following pools from the proof of Proposition 5.3 of [1]:

- \(W\): three distinct linear labels of multiplicities \(a-2,1,1\), with first component in \(V_{a-2}\).
- \(V\): two distinct linear labels of multiplicities \(a-2,2\), with first component in \(V_{a-2}\) and second in \(U_2\).

They are sign-invariant free pools, because \(a-2>2\). They are disjoint from one another and from \(X,Y\). Formula (6) bounds the respective degrees by \(a(a-1)(a-3)\) and half this number, both at most \(ap(ap-3)/2\) since \(a<p\). Their total capacity is
\[
4L\binom{L-1}{2}+8L(L-1)=2p^3-4p^2-2p+4\ \geq\ p^3+3p^2
\]
for \(p\geq11\). Thus (9) supplies the required inequality.

**Third group: \(\Delta_{a-3}\).** If \(2p<3a<3p\), then \(a\geq8\). The width bound \(r+(a-4)p\leq ap-3a\) covers all other partitions. Use the first and second groups as above. For the third group the proof of (9) holds again since \(r+(a-3)p\leq ap-2\). The quotient count in [1, Proposition 5.3, Case 3] is
\[
|\Delta_{a-3}|=p^2(p^2+9p+8)/3.
\]
For this group use four distinct linear labels of multiplicities \(a-4,2,1,1\), with components in \(U_{a-4},U_2,U_1,U_1\), respectively. This pool is sign-invariant and free due to its unique largest multiplicity \(a-4>2\). It is disjoint from all earlier pools and every degree is at most \(a(a-1)(a-2)(a-3)/2\), which is at most \(ap(ap-3)/2\) for \(a<p\). Its cardinality is
\[
2(p-1)(p-2)(p-3)(p-4)\geq p^2(p^2+9p+8)/3.
\tag{10}
\]
For example, after multiplying the difference by \(3\) the polynomial is \(5p^4-69p^3+202p^2-300p+144\); its coefficients when expanded at \(p=11\) are positive. Thus (10) suffices for all \(p\geq11\).

These cases exhaust the analytic step with \(k=1,p\geq11,a\geq3\), except the three digit cases explicitly reserved above. The case \(a=1\) was treated in Section 3 and \(a=2\) in Section 4.

## 7. Exact finite cases and completion of the induction

The only remaining pairs \((p,a)\) have \(k=1\), and are
\[
\begin{gathered}
p\in\{3,5,7\},\quad 2\leq a\leq p-1,\\
(p,a)\in\{(11,4),(11,5),(13,5)\}.
\end{gathered}
\]
Some of these cases overlap with the preceding two-block argument; this is harmless. We verify all these twelve pairs uniformly for every \(0\leq r<p\), including every core partition of \(r\). The finite calculation is part of the proof, not merely a sampling check. It requires no character-table databases and uses integer arithmetic exclusively.

For these parameters \(N_p=C_p\rtimes C_{p-1}\). Its irreducible characters are the \(p-1\) linear characters inflated from the cyclic complement and one degree-\((p-1)\) character induced from a nontrivial character of \(C_p\). This follows by orbit induction on the characters of the normal cyclic subgroup. The linear labels can be indexed modulo \(p-1\), and tensoring by sign shifts them by \((p-1)/2\) (the complement generator acts as a \((p-1)\)-cycle); the unique nonlinear label is fixed. For \(a<p\), all \(p\)-multipartitions of total size \(a\) therefore label the \(p'\)-degree characters of \(N_p\wr S_a\), with degree given by (6), and sign pairs obtained by the indicated label shift and transposition of components.

To reconstruct a global partition from \(\gamma\) and a \(p\)-quotient \((\tau_0,\ldots,\tau_{p-1})\) of total size \(a\), use a padded beta-set of the core of length \(B=p(a+2)\):
\[
b_j=\gamma_{j+1}+B-j-1,\qquad 0\leq j<B,
\]
where missing parts are zero. Let \(c_i\) be the number of these beta numbers on runner \(i\) (residue \(i\) modulo \(p\)); this runner initially has beads \(i+p t\) for \(0\leq t<c_i\), since \(|\gamma|<p\). In particular every \(c_i\geq a\). Replace those beads by
\[
i+p\bigl(\tau_{i,j+1}+c_i-j-1\bigr),\qquad 0\leq j<c_i.
\tag{11}
\]
Sorting all the new beta numbers in descending order \(b'_j\) gives the parts \(b'_j-B+j+1\) after dropping zeros. This is precisely the inverse of the core--quotient construction [1, Section 2.1]. By its bijectivity every partition of the selected fiber occurs exactly once. Each is of size \(ap+r\), and has degree prime to \(p\) by the core criterion. Its exact degree is computed by the hook-length formula.

There are two finite tests for a given core:

- For a nonself-conjugate core, compare the sorted full list of degrees of global partitions in the fiber against the sorted list of local degrees multiplied by \(f^\gamma\). It suffices to choose just one of a conjugate pair of cores.
- For a self-conjugate core, compare separately the sorted list of degrees of sign-fixed partitions and the sorted list of degrees of one representative from each free pair, in each case against the corresponding sign-fixed or free-orbit local list multiplied by \(f^\gamma\).

The executable \(\mathtt{verify.py}\) accompanying this note enumerates every case, constructs (11), checks the partition sizes and nondivisibility by \(p\), and verifies all the coordinatewise inequalities and exact equality of list lengths. In the self-conjugate case it determines the sign orbits from the quotient involution described in Section 2.2 and also checks the conjugacy of the reconstructed partitions. The transcript \(\mathtt{verification.txt}\) records the exhaustive result. There are \(88\) self-conjugate representative cores, with \(216902\) free-orbit comparisons and \(1605\) fixed comparisons, and \(326\) representative nonself-conjugate core pairs, with \(2580134\) full-degree comparisons. All comparisons pass. Sorting provides a bijection in each fiber satisfying (3), equivariant for the self-conjugate fibers and extended by sign to the other core in each pair.

Together Sections 3--7 cover every top digit \((p,k,a)\). By assembling the core-fiber maps as in Section 2.2, with the map for the remainder \(r<n\) supplied by induction, we obtain a degree-nonincreasing sign-equivariant bijection on \(S_n\). This proves Theorem 1. Section 2.1 then proves Theorem 2, with \(p=2\) supplied by [3, Theorem 5.2].

## References

[1] E. Giannelli, *McKay bijections and character degrees*, Advances in Mathematics **498** (2026), 111029. DOI [10.1016/j.aim.2026.111029](https://doi.org/10.1016/j.aim.2026.111029); [arXiv:2507.01730v3](https://arxiv.org/abs/2507.01730v3), the version whose numbering is used here. The symmetric-group degree bounds, core-fiber strategy, and local pools are due to this work.

[2] E. Giannelli, *McKay bijections for symmetric and alternating groups*, Algebra & Number Theory **15** (2021), 1809--1835. DOI [10.2140/ANT.2021.15.1809](https://doi.org/10.2140/ANT.2021.15.1809); [author's manuscript](https://eugeniomaths.wordpress.com/wp-content/uploads/2021/01/nt_a-bijection.pdf). Its Theorem A concerns fields of values and already gives ordinary McKay equality in alternating groups.

[3] N. N. Hung, J. M. Martínez and G. Navarro, *Sum of the squares of the \(p'\)-character degrees*, Pacific Journal of Mathematics **342** (2026), 351--380. DOI [10.2140/pjm.2026.342.351](https://doi.org/10.2140/pjm.2026.342.351); [arXiv:2505.21267v3](https://arxiv.org/abs/2505.21267v3).

[4] M. Linckelmann, *On character degrees of cyclic and Klein four defect blocks*, Journal of Algebra and Its Applications, DOI [10.1142/S0219498827500952](https://doi.org/10.1142/S0219498827500952); [arXiv:2509.01394v1](https://arxiv.org/abs/2509.01394v1). Includes the cyclic and Klein four defect cases of the blockwise refinement, and additional cases under block-theoretic hypotheses.

[5] G. James and A. Kerber, *The Representation Theory of the Symmetric Group*, Encyclopedia of Mathematics and its Applications, vol. 16, Addison-Wesley, 1981. In particular Chapter 4 on wreath product characters.

[6] J. B. Olsson, *Combinatorics and Representations of Finite Groups*, Vorlesungen aus dem Fachbereich Mathematik der Universität Essen, Heft 20, 1994. Chapter I on beta-sets, cores and quotients.

[7] I. M. Isaacs, *Character Theory of Finite Groups*, Academic Press, 1976. Chapter 6 on Clifford theory.
