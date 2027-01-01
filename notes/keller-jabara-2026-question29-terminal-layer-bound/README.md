# A terminal-layer bound for the number of primes in element orders of solvable groups

## Abstract

For a finite solvable group \(G\), let \(\rho(G)\) be the number of prime divisors of its order and \(\sigma(G)\) the maximum number of prime divisors of the order of one element. The function \(\rho(n)\) is the maximum of \(\rho(G)\) over solvable \(G\) with \(\sigma(G)=n\). We prove a parameterized bound for the second derived subgroup of a \(\sigma\)-reduced group. If \(1\leq s\leq n=\sigma(G)\), all prime divisors of \(|G|\) are at least a prime \(p\), and
\[
p>2n-s,\qquad p\geq 2^s,
\]
then \(\rho(G'')\leq 2n-s\). In particular, writing \(s=\lfloor\log_2 n\rfloor\) for \(n\geq 2\), we obtain
\[
\rho(n)\leq 4n-s+\pi(2n-s).
\]
This gives an affirmative answer to Question 29 of Jabara and Keller (2026): \(\rho(n)\leq 9n/2\) for every positive integer \(n\). It also improves the prime threshold in their Proposition 9, within Question 30. The proof combines their layer-preserving centralizer construction with the earlier rank-product lemma by arranging two chains whose terminal selections overlap. Finally, an explicit four-prime group gives a negative answer to the question in their Remark 18 about extending Lemma 17. Neither the full Question 30 nor the conjectural optimal bound \(\rho(n)=3n\) is settled here.

## 1. Setting and earlier results

For a positive integer \(m\), let \(\varpi(m)\) denote its set of prime divisors. For a finite group \(G\), write
\[
\varpi(G)=\varpi(|G|),\quad
\rho(G)=|\varpi(G)|,\quad
\sigma(G)=\max_{g\in G} |\varpi(o(g))|.
\]
Here \(o(g)\) is the order of \(g\), and
\[
\rho(n)=\max\{\rho(G):G\text{ finite solvable},\ \sigma(G)=n\}.
\]
Let \(\pi(x)\) count the primes at most \(x\).

Keller's conjecture that \(\rho(n)=3n\) for \(n\geq 4\) was formulated as Conjecture 9 in his 1995 article [2], as explicitly identified by the author in the introduction of [1]. Jabara and Keller [1, Theorems A and E] establish
\[
3n\leq \rho(n)\leq 4n-1+\pi(2n)\qquad(n\geq4),
\]
and their Theorem B gives improved bounds for a finite set of smaller values. Their Question 29 asks whether \(\rho(n)\leq 9n/2\) for every \(n\in\mathbb N\); their earlier results leave only \(17\leq n\leq43\) and \(n\in\{45,55,57\}\). Their Question 30 asks whether \(\rho(G'')\leq 2n-1\) holds for every \(\sigma\)-reduced \(G\) with \(\sigma(G)=n\) and all prime divisors of \(|G|\) greater than \(n\). Theorem 1 below gives a stronger tail bound under a prime threshold strictly improving their Proposition 9, not the full prime range of Question 30.

We use the exact notion of a \(\sigma\)-reduced group from [1, Section 2]: there is a product \(G=P_1\cdots P_m\), where the \(P_i\) are Sylow subgroups for pairwise distinct primes, \(P_i\) normalizes \(P_j\) when \(i<j\), and each \(P_i\) is isomorphic to a chief factor (called a principal factor there) of \(G\). Such a group is solvable. In particular, all these Sylow subgroups are elementary abelian. Write \(G^{(0)}=G\), \(G^{(i+1)}=(G^{(i)})'\), and set
\[
n_i=n_i(G)=\rho(G^{(i)}/G^{(i+1)}).
\]
The prime sets of these successive quotients are pairwise disjoint; each quotient is a product of the corresponding Sylow factors. Call these the factors in layer \(i\). All factors in a layer commute, and earlier-layer factors normalize later-layer factors. These properties, including the existence of a \(\sigma\)-reduced subgroup with the same prime set in every finite solvable group, are recalled in [1, Section 2(a)--(c)] from [2]. Thus
\[
\rho(G^{(j)})=\sum_{i\geq j}n_i,\qquad 0\leq n_i\leq \sigma(G).
\]
The latter inequality follows because the abelian quotient of a layer has an element whose order contains its entire prime set. The nonzero layers have consecutive indices starting at zero.

We use three inputs, with their original scope, from [1].

1. **Rank bound (Lemma 7).** If all prime divisors of \(|G|\) are at least \(p\), the rank of every elementary abelian Sylow factor in a layer of index at least two is at least \(p\).
2. **Layer-preserving chain construction (proof of Lemma 8).** If
   \[
   2\leq i_1<\cdots<i_k,\quad i_{\ell+1}-i_\ell\geq 2,\quad
   \rho(G^{(i_1+1)})\leq p-1,
   \]
   and the selected layers are nonzero, the proof constructs pairwise commuting elements \(x_1,\ldots,x_k\) with prime sets exactly the selected layers, and a \(\sigma\)-reduced subgroup \(H\leq G^{(i_k)}\) centralizing all these elements, such that \(n_r(H)=n_{i_k+r}(G)\) for every \(r\geq0\). This is the construction in the proof, rather than just the resulting inequality on the layer sizes. In fact the prime sets are preserved: \(H^{(r)}\leq G^{(i_k+r)}\) and the sums of the corresponding layer counts agree, so the prime sets of these derived subgroups agree; taking successive differences gives the claim for layers.
3. **Rank-product lemma (Lemma 13, quoted there from [3, Lemma 5]).** Suppose a group \(L\), all of whose Sylow subgroups are elementary abelian, is a product \(U_1\cdots U_v\), where the \(U_\ell\) are abelian products of Sylow subgroups on pairwise disjoint prime sets and earlier products normalize later ones. Put \(r_\ell=\rho(U_\ell)\), and let \(e(U_\ell)\) be the minimum rank of its nontrivial Sylow subgroups. If
   \[
   e(U_\ell)\geq\prod_{h>\ell}(r_h+1)
   \quad(1\leq\ell\leq v),
   \]
   then \(\sigma(L)=\rho(L)=\sum_{\ell=1}^{v}r_\ell\).

We apply these established inputs as stated in the available original paper [1], which in turn credits [2] and [3]. In particular, we do not assume that the ranks of original Sylow groups remain unchanged after centralization. The rank bound is applied inside the new \(\sigma\)-reduced subgroup, and only to its layers of relative index at least two.

## 2. A terminal-layer theorem

**Theorem 1.** Let \(G\) be \(\sigma\)-reduced with \(\sigma(G)=n\geq1\). Let \(p\) be a prime such that every prime divisor of \(|G|\) is at least \(p\). Suppose that \(s\) is an integer satisfying
\[
1\leq s\leq n,\qquad p>2n-s,\qquad p\geq 2^s.
\]
Then, for every \(j\geq2\),
\[
\rho(G^{(j)})\leq 2n-s.
\]
In particular, \(\rho(G'')\leq 2n-s\).

*Proof.* Write \(K\) for the last nonzero layer. The assertion for \(j>K\) is immediate. We proceed downwards in \(j\), with \(2\leq j\leq K\), assuming the assertion for \(j+1\). This gives
\[
\rho(G^{(i+1)})\leq \rho(G^{(j+1)})
             \leq 2n-s <p \qquad(i\geq j).
\tag{1}
\]
Consequently every chain of layers in \(j,\ldots,K\) with successive gaps at least two satisfies the hypothesis of the chain construction in Section 1.

We first record how to append a terminal selection to such a chain. If a nonempty chain ends at \(b\), the construction gives commuting elements with the primes of the chain and a subgroup \(H\) preserving the layers from \(b\) onward. Suppose that the subsequent selected layers all have original index at least \(b+2\). At each such layer choose any specified number \(r_\ell\) of entire Sylow factors of \(H\) in the corresponding relative layer; the count is possible by layer preservation. Their product \(U_\ell\) is abelian. The products on different layers normalize in the required direction and have disjoint prime sets. Their product is a subgroup of \(H\), and each chosen factor is a Sylow subgroup of that product. The rank bound inside \(H\) gives \(e(U_\ell)\geq p\) since all the relative indices are at least two. Therefore the rank-product lemma gives one element whose prime set consists of all these chosen primes, provided
\[
\prod_{h>\ell}(r_h+1)\leq p
\tag{2}
\]
for every selected layer \(\ell\). This element lies in \(H\), hence commutes with the chain elements, and its primes are disjoint from their primes. The total number of primes realized is thus the sum from the chain and the terminal selection, and is at most \(n\). If the chain is empty, the very same argument takes \(H=G\) and any selected layers of original index at least two. We will use the elementary inequality \(r+1\leq 2^r\) for integers \(r\geq0\) to verify (2).

Suppose to the contrary that
\[
T=\sum_{i=j}^K n_i\geq 2n-s+1.
\tag{3}
\]
In particular \(T\geq n+1>s-1\). Let \(a\) be the largest index for which the terminal mass \(\sum_{i=a}^{K}n_i\) is at least \(s\), and put
\[
S=\sum_{i>a} n_i,\qquad t=s-S.
\tag{4}
\]
Then \(0\leq S<s\) and \(1\leq t\leq n_a\).

Split the layers \(j,\ldots,K\) into their two parities. Denote the sum of the layer sizes of the parity containing \(a\) by \(A\), and the other sum by \(B\), so \(A+B=T\). We construct two elements of \(G\) separately.

For the first element, select all layers of the parity of \(a\) before \(a\), using the chain construction. If this prefix is nonempty it ends at \(a-2\). Append all the factors in all layers \(a,a+1,\ldots,K\). Thus the first appended layer has relative index two (or absolute index at least two for an empty prefix). The product in (2) for any appended layer is at most the product over the layers strictly after \(a\), hence at most \(2^S\leq 2^{s-1}\leq p\). Condition (1) justifies the prefix construction and (2) justifies the terminal selection. The resulting prime count yields
\[
A+\sum_{\substack{i>a\\i\not\equiv a\pmod2}} n_i\leq n.
\tag{5}
\]
If \(a=j\), every layer is in this first terminal selection, and (5) states \(T\leq n\), contrary to (3).

Suppose then \(a>j\). For the second element, select all layers of the opposite parity before \(a-1\), again a chain, ending at \(a-3\) if nonempty. Append the full layer \(a-1\), any \(t\) factors in layer \(a\), and all factors of every layer strictly after \(a\). The first appended layer has relative index two, or absolute index at least two if the prefix is empty. For any appended layer the product in (2) is bounded above by
\[
(t+1)\prod_{i>a}(n_i+1)
    \leq 2^{t+S}=2^s\leq p .
\]
Hence the second element gives
\[
B+t+\sum_{\substack{i>a\\i\equiv a\pmod2}} n_i\leq n.
\tag{6}
\]
Adding (5) and (6), we obtain
\[
T+t+S=T+s\leq 2n,
\]
contradicting (3). This proves the inductive step and the theorem. \(\square\)

The overlap in the two counts is the selected terminal portion of mass \(s\); the two elements themselves need not commute with each other. Notice that the proof uses the actual layer counts of the preserved centralizer at each step. It does not replace a \(\sigma\)-reduced group by a Hall subgroup while assuming the original layer indices are unchanged.

## 3. Hall reduction and Question 29

**Theorem 2.** For every integer \(n\geq2\), set \(s=\lfloor\log_2 n\rfloor\). Then
\[
\rho(n)\leq 4n-s+\pi(2n-s).
\tag{7}
\]

*Proof.* Let \(G\) be any finite solvable group with \(\sigma(G)=n\), and put \(N=2n-s\). The Hall reduction recalled in [1, Section 2(a) and equation (1)] gives a Hall subgroup \(K\) on the primes exceeding \(N\), and a \(\sigma\)-reduced subgroup \(U\leq K\) with \(\varpi(U)=\varpi(K)\). Thus
\[
\rho(G)\leq \rho(U)+\pi(N).
\tag{8}
\]
If \(U=1\), (7) follows immediately for this \(G\). Otherwise put \(m=\sigma(U)\), so \(1\leq m\leq n\), and put \(s'=\min(s,m)\). We have
\[
1\leq s'\leq m,\quad
2m-s'\leq 2n-s=N,\quad
2^{s'}\leq 2^s\leq n\leq N .
\]
The first inequality for \(2m-s'\) follows since \(2m-\min(s,m)\) is nondecreasing in \(m\). If \(p\) is the smallest prime divisor of \(|U|\), then \(p>N\); Theorem 1 applies with \(m,s'\) in place of \(n,s\). Since the first two layers each contain at most \(m\) primes,
\[
\rho(U)\leq 2m+\rho(U'')\leq 4m-s'\leq 4n-s.
\]
The last inequality similarly follows by monotonicity of \(4m-\min(s,m)\). Substitute in (8) and maximize over \(G\). \(\square\)

**Corollary 3 (Question 29 of [1]).** For every positive integer \(n\),
\[
\rho(n)\leq \left\lfloor\frac{9n}{2}\right\rfloor .
\]

*Proof.* Jabara and Keller explicitly record in Remark 28 of [1] that
\[
\pi(2n)-\lfloor n/2\rfloor\leq3 \qquad(n\geq1);
\]
see also the prime-count estimates in the proof of their Theorem A. For \(n\geq8\), \(s=\lfloor\log_2 n\rfloor\geq3\), so (7) gives
\[
\rho(n)\leq 4n-s+\pi(2n-s)
 \leq 4n-s+\pi(2n)
 \leq 4n+\lfloor n/2\rfloor+3-s
 \leq \left\lfloor\frac{9n}{2}\right\rfloor .
\]
For \(1\leq n\leq4\) the known exact values are \(2,5,8,12\), respectively, in Table 1 of [1]. For \(n=5\) the earlier bound \(18\) is recalled in [1, Section 1], and for \(n=6,7\) their Theorem B gives \(24,29\), respectively. All these satisfy the asserted inequality. \(\square\)

Theorem 1 improves the original threshold \(p>2n\) and tail bound \(2n-1\) in [1, Proposition 9], for example by choosing \(s=\lfloor\log_2 n\rfloor\) whenever \(n\geq2\). The resulting improvement grows logarithmically; it does not reach the threshold \(p>n\) of their Question 30 in general. Their Question 31 asks for \(\rho(n)\leq4n\), while the 1995 conjecture is \(\rho(n)=3n\) for all \(n\geq4\). Neither follows from (7).

## 4. A negative answer to the rank-extension question in Remark 18

Lemma 17 of [1] asserts that if \(p\geq3\) is prime, every prime of a \(\sigma\)-reduced group \(G\) is at least \(p\), \(p^+\) is the next prime after \(p\), and \(n_0=\sigma(G)=n\), then every Sylow subgroup of \(G'''\) has rank at least \(pp^+\). Remark 18 asks whether that conclusion remains valid with \(n_0=n-1\) instead. Here \(n_0=\rho(G/G')\); the question does not require \(n\geq3\). The following group disproves the extension even with \(p>n\).

**Proposition 4.** There is a finite \(\sigma\)-reduced group \(G\) with \(\sigma(G)=2\), \(n_0=1\), all prime divisors of \(|G|\) at least \(3\), and \(G'''\cong C_{59}^7\). In particular, \(7<3\cdot5\).

*Proof.* Let \(A=\langle a\rangle\cong C_3\) and \(R=\langle r\rangle\cong C_7\), with \(ara^{-1}=r^2\). Set \(U=\mathbb F_{29}^3\) additively, with basis indexed by \(i\in\mathbb Z/3\mathbb Z\). Use \(\lambda=7\in\mathbb F_{29}\), which has multiplicative order seven. On \(U\) let \(r\) act by
\[
D=\operatorname{diag}(\lambda,\lambda^2,\lambda^4)
\]
and \(a\) by the cyclic permutation \(C e_i=e_{i-1}\). Then \(CDC^{-1}=D^2\), so these define an action of \(AR\) on \(U\). The \(D\)-eigenlines are distinct and permuted transitively by \(C\). Any subspace invariant under \(D\) is a direct sum of its intersections with the eigenlines, so \(U\) is an irreducible \(AR\)-module.

Put \(\phi(u)=u_0+u_1+u_2\) in \(\mathbb F_{29}\); then \(\phi C=\phi\). Let \(V=\mathbb F_{59}^7\), with basis \(f_j\), \(j\in\mathbb Z/7\mathbb Z\), and use \(\zeta=4\in\mathbb F_{59}\), of multiplicative order 29. Define the actions on \(V\) by
\[
r f_j=f_{j+1},\qquad a f_j=f_{2j},\qquad
u f_j=\zeta^{\,\phi(D^{-j}u)}f_j
\quad(u\in U).
\tag{9}
\]
The exponent in (9) is read in \(\mathbb Z/29\mathbb Z\). The first two permutations satisfy the relation in \(AR\); the diagonal action of \(U\) is a group homomorphism from the additive group.

To check covariance with the action on \(U\), write \(\phi_j(u)=\phi(D^{-j}u)\). Then
\[
\phi_j(Du)=\phi_{j-1}(u),\qquad
\phi_j(Cu)=\phi_{4j}(u).
\]
The second identity uses \(D^{-j}C=CD^{-4j}\) and \(4\cdot2\equiv1\pmod7\). These identities are exactly the conjugations of the diagonal operators by the two permutations in (9). Thus the specified action of \(ARU\) on \(V\) defines an iterated semidirect product \(G=ARUV\).

The seven characters of \(U\) on the lines \(\mathbb F_{59} f_j\) are distinct, since \(\phi_j\) evaluated on \(e_0\) gives the distinct elements \(\lambda^{-j}\). They are all nontrivial. Because the characteristic is different from 29 and the characters take values in the field, any \(U\)-invariant subspace is a direct sum of the corresponding weight subspaces. The transitive permutation by \(r\) proves that \(V\) is irreducible under \(ARU\).

The subgroups \(V,UV,RUV,G\) form a normal chief series in the ascending direction from the identity: the factors \(V,U\) are irreducible in the successive quotients, and the remaining factors \(R,A\) have prime order. The factors \(A,R,U,V\) are exactly the Sylow factors of \(G\), for the distinct primes \(3,7,29,59\), and each earlier factor normalizes every later one. They are isomorphic to the factors of that chief series, so \(G\) is \(\sigma\)-reduced in the sense of Section 1.

We have \([A,R]=R\), and \([R,U]=U\) since each eigenvalue of \(D\) is different from 1. Also \([U,V]=V\) because every weight of \(U\) on \(V\) is nontrivial. The successive quotients of the tower are abelian, and these commutator identities give
\[
G'=RUV,\qquad G''=UV,\qquad G'''=V,\qquad G^{(4)}=1.
\tag{10}
\]
In particular \(n_0=1\), and it remains to calculate \(\sigma(G)\).

The quotient \(G/UV\cong AR\) has no element of order \(3\cdot7\): a nonidentity element of the complement \(A\) acts fixed-point-freely on \(R\), and every element outside \(R\) has order three. As the order of \(UV\) is coprime to \(3\cdot7\), the same prohibition holds in \(G\). Similarly, \(RU\) has no element of order \(7\cdot29\), since each nontrivial power of \(r\) acts fixed-point-freely on \(U\). An element of this order in \(G\) would retain its order in \(G/V\cong ARU\) and would project trivially to \(A\), thus lying in \(RU\) there. This proves that no element of \(G\) has order divisible by both \(7\) and \(29\), or by both \(3\) and \(7\).

It remains to rule out simultaneous prime divisors \(3,29,59\). Suppose they occurred: taking a power gives an element of exact order \(3\cdot29\cdot59\). Its order-three component can be conjugated into \(A\) by the Sylow theorem, so its commuting component of order \(29\cdot59\) must lie in \(C_G(A)\cap UV\). Here the membership in \(UV\) follows by projecting to \(G/UV\). By uniqueness of the semidirect product coordinates and the separate action of \(A\),
\[
C_G(A)\cap UV=U^C V^A,\qquad
U^C=\{(c,c,c):c\in\mathbb F_{29}\}.
\]
For \(u=(c,c,c)\), the exponent \(\phi_j(u)\) in (9) equals \(c(\lambda^{-j}+\lambda^{-2j}+\lambda^{-4j})\). In order \(j=0,\ldots,6\), direct calculation in \(\mathbb F_{29}\) gives the seven parenthesized values
\[
(3,7,7,21,7,21,21).
\tag{11}
\]
Every value is nonzero. Hence every nonzero \(u\in U^C\) acts fixed-point-freely on \(V\), and thus also on the \(A\)-invariant subspace \(V^A\). The group \(U^C V^A\) cannot have an element of order \(29\cdot59\): each nontrivial element of \(U^C\) has order 29 and acts with no fixed nonzero vector, so every element with that nontrivial image in \(U^C\) has order 29, by the vanishing geometric sum of its action. Elements with trivial image lie in the elementary abelian \(59\)-group \(V^A\). This is the desired contradiction.

These exclusions rule out all triples of primes of \(|G|\), and therefore all elements whose order has three or more distinct prime factors. On the other hand \(A\) commutes with the nonzero elements of \(U^C\), giving an element of order \(3\cdot29\). Thus \(\sigma(G)=2\). Equation (10) gives \(G'''=V\cong C_{59}^7\) and \(n_0=1=n-1\). The smallest prime is \(p=3\), so the putative bound of Remark 18 is \(pp^+=3\cdot5=15>7\). All stated properties hold. \(\square\)

This example has \(\rho(G'')=2\); it is not a counterexample to Question 30. It shows exactly why the rank conclusion of Lemma 17 cannot simply be applied at \(n_0=n-1\).

## 5. Verification scope

The accompanying Python program uses only the standard library. It tests terminal-mass and overlap arithmetic on finite integer profiles, the inequalities in the Hall cutoff and numerical corollary on a finite range, and the concrete finite-field action identities and fixed-point calculations of Proposition 4. It does not enumerate the four-prime group and does not verify any general group-theoretic claim by finite computation. The proof of the general bound uses the established rank and centralizer lemmas and the induction in Section 2.

## References

[1] E. Jabara and T. M. Keller, *On Huppert's \(\rho\)–\(\sigma\) conjecture for primes in the orders of elements*, arXiv:2610.25571v1 (18 October 2026). Sections 2--3, Lemmas 7--8 and 13, Proposition 9, Lemma 17 and Remark 18, Theorems A, B and E, Remark 28 and Questions 29--31. https://arxiv.org/html/2610.25571v1

[2] T. M. Keller, *A linear bound for \(\rho(n)\)*, Journal of Algebra 178 (1995), no. 2, 643--652, especially Lemmas 3--6 and Conjecture 9, as cited and described in [1, Sections 1--3].

[3] T. M. Keller, *On the asymptotic behaviour of \(\rho(n)\)*, Journal of Algebra 174 (1995), no. 2, 587--598, Lemma 5, reproduced as Lemma 13 of [1].
