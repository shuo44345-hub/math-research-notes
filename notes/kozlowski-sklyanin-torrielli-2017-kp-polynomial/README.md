---
title: "The bulk and jump identities for the quantized KP polynomial conjecture"
date: 2027-01-02
---

## Abstract

We prove Conjecture 4 of Kozlowski, Sklyanin and Torrielli [1], for every positive mass parameter \(M\) and every \(\beta\ne0\) in the displayed formula of that conjecture. In particular, their explicit pair-power polynomials satisfy both the bulk and jump equations under the weighted antisymmetrization specified in the paper. The proof identifies the normalized polynomials with a commutative family of additive shuffle elements, using the commutativity theorem of Tsymbaliuk [2]. In Neguț's shuffle realization [3] these are explicit chain elements. A two-cluster asymptotic identity and the one-dimensional strict slope-zero space reduce both equations to arithmetic-progression evaluations. The proof is algebraic, including specialization to degenerate cubic roots. We do not establish the stronger local reducibility Conjecture 5, or spectral completeness or analytic assertions about the quantum model.

## 1. Statement and normalization

Write \(m\) for the mass \(M\), and set
\[
P(u)=u^3+12\gamma u-4\beta^2,\qquad
\Delta_m(v)=\prod_{i<j}(v_j-v_i).
\]
The equivalence to zero in [1, (8.6)--(8.7)] is the vanishing of the linear operator
\[
\mathcal{P}_m F=\sum_{\sigma\in S_m}\operatorname{sgn}(\sigma)
 \left(\prod_{i<j}P(v_{\sigma(j)}-v_{\sigma(i)})\right)F(v_{\sigma(1)},\ldots,v_{\sigma(m)}).
\]
We use exactly the direction of the differences in this expression. Its kernel is not being treated as a polynomial ideal. For a pair of positive integers \(a,b\) with \(a+b=m\), put
\[
K_m=\sum_{i=1}^m v_i^2-\frac{(\sum_{i=1}^m v_i)^2}{m},\qquad
V_{a,b}=b\sum_{i=1}^a v_i-a\sum_{i=a+1}^m v_i .
\]
For a two-block product of functions, the first factor uses the first block of the displayed size, the second the remaining block. We use this convention also when the order of the block sizes is reversed.

The proposed polynomials [1, (10.3)] are \(Q_1=1\) and, for \(m\ge2\),
\[
Q_m(v)=\frac{2\sqrt m\,(2\beta)^{1-m}}{m!(m-1)}
 \sum_{1\le i<j\le m}(-1)^{j-i}\binom{m-1}{j-i-1}(v_i-v_j)^{m-1}.
\]
The factor \((2\beta)^{1-m}\) is explicit in the source, regardless of the comment immediately following the formula. We take \(\beta\ne0\) so that the stated expression is defined.

**Theorem 1.** For all these parameters and every \(m\ge2\),
\[
\mathcal{P}_m\left((K_m+(m^3-m)\gamma)Q_m+
 \beta\sum_{a+b=m}\sqrt{abm}\,Q_a Q_b\right)=0.
\]
For every ordered pair \(a,b\ge1\) with \(a+b=m\),
\[
\mathcal{P}_m\left(V_{a,b}Q_aQ_b+V_{b,a}Q_bQ_a+
 2ab\beta\sqrt{abm}\,Q_m\right)=0.
\]
For \(m=1\) the bulk equation is automatic and there are no jump equations. These are precisely (10.1) and (10.2) of [1] for the proposed (10.3).

We prove the identities over a generic cubic splitting field and then specialize. At the polynomial level put
\[
R_m=\frac{(2\beta)^{m-1}}{\sqrt m}Q_m,\qquad R_1=1.
\]
Thus \(R_m=2T_m/[m!(m-1)]\), where \(T_m\) denotes the pair sum in the displayed formula. The bulk expression of the theorem, after division by \(\sqrt m(2\beta)^{1-m}\), is
\[
(K_m+(m^3-m)\gamma)R_m+2\beta^2\sum_{a+b=m}ab R_aR_b.
\tag{1}
\]
The jump expression, after division by \(\sqrt{ab}(2\beta)^{2-m}\), is
\[
V_{a,b}R_aR_b+V_{b,a}R_bR_a+abmR_m.
\tag{2}
\]
In particular the normalized expressions are polynomials with rational coefficients in the variables and in \(\gamma,\beta^2\).

## 2. A shuffle homomorphism and its Lie elements

Let
\[
\omega(u)=P(u)/u^3,\qquad
\Phi_m(F)=\sum_{\sigma\in S_m}F(v_{\sigma(1)},\ldots,v_{\sigma(m)})
 \prod_{i<j}\omega(v_{\sigma(j)}-v_{\sigma(i)}).
\]
Since \(\Delta_m(v_\sigma)=\operatorname{sgn}(\sigma)\Delta_m(v)\), we have
\[
\Phi_m(F)=\mathcal{P}_m F/\Delta_m(v)^3 .
\tag{3}
\]
In particular it suffices to prove the shuffle identities. On symmetric rational functions in \(a\) and \(b\) variables, use the shuffle product
\[
(f*g)(v)=\sum_{\substack{I\sqcup J=[m]\\ |I|=a,\ |J|=b}}
 f(v_I)g(v_J)\prod_{i\in I,\ j\in J}\omega(v_j-v_i).
\tag{4}
\]
The sum uses ordered pairs of complementary subsets; each internal order is irrelevant. This is the usual multiplicative product from grouping permutations into ordered blocks. In particular for possibly nonsymmetric word polynomials \(F,G\) on separate blocks,
\[
\Phi_{a+b}(FG)=\Phi_a(F)*\Phi_b(G).
\tag{5}
\]
Associativity follows by the same argument with three ordered subsets. Use \([f,g]=f*g-g*f\). Write \(e_j\) for \(v^j\) as a degree-one element, \(X=e_0\), and \(A=\operatorname{ad}_X\) for the operation \(A(f)=[X,f]\). For each \(s\ge1\), multiplication by the sum of \(s\)-th powers of all variables is a derivation \(D_s\) of (4) and \(D_s(e_j)=e_{s+j}\). Set \(D=D_1\). Multiplication by any symmetric polynomial also commutes with \(\Phi_m\) in degree \(m\).

We work initially over the rational function field in two independent parameters \(t_1,t_2\) with \(t=t_1+t_2\), \(c=t_1t_2\), and
\[
P(u)=(u-t_1)(u-t_2)(u+t),\qquad
12\gamma=c-t^2,\qquad -4\beta^2=ct .
\tag{6}
\]
We use the following established additive-shuffle result, not a new assertion: in the algebra generated by the \(e_j\) with the kernel (6),
\[
L_m=A^{m-1}e_{m-1}\quad(m\ge1)
\]
are pairwise commuting. This is [2, Proposition 7.8, with Theorem 7.7] in the additive realization, with \(h_1=t_1,h_2=t_2,h_3=-t\). The sign orientation in (4) agrees with the factor \(\omega^a(x_j,x_i)\) of that realization. The commutativity statement is unchanged by the shuffle symmetrization convention: if symmetrization is averaged over all permutations rather than summed over complementary subsets, degreewise factorial rescaling identifies the two associative products, and the iterated brackets defining \(L_m\) differ only by nonzero homogeneous scalars. The commutativity theorem and its antecedents cited in [2] are used here as prior results. In particular
\[
A L_m=0,\qquad A^{j+1}e_j=0\quad(j\ge0).
\tag{7}
\]

Set \(Y_m=A^{m-1}e_m\). The following consequence of (7), with its constants, will be useful.

**Lemma 2.** For \(a,b\ge1\), \(m=a+b\),
\[
[Y_a,L_b]=-\frac{a!b!}{(m-1)!}L_m .
\tag{8}
\]

**Proof.** For \(b=1\) the left side is \([A^{a-1}e_a,X]=-L_{a+1}\), as required. Otherwise apply \(A^{a-1}D_a\) to \(A^b e_{b-1}=0\). Differentiation of the successive brackets \([X,\cdot]\) yields
\[
0=L_m+\sum_{i=0}^{b-1}A^{a-1+i}[e_a,A^{b-1-i}e_{b-1}].
\]
The Leibniz formula for the derivation \(A\) expands each summand as
\[
\sum_{u=0}^{a-1+i}\binom{a-1+i}{u}
 [A^ue_a,A^{m-2-u}e_{b-1}].
\]
By (7), the only possible terms have \(u=a-1\) or \(u=a\). For these two indices the sums of the binomial coefficients over \(i\) are respectively \(\binom{m-1}{a}\) and \(\binom{m-1}{a+1}\), by the elementary cumulative binomial identity. With \(Z_a=[Y_a,L_b]\) and \(Z_{b-1}=[Y_{b-1},L_{a+1}]\), we get
\[
\binom{m-1}{a} Z_a-\binom{m-1}{a+1} Z_{b-1}=-L_m .
\]
Applying the same argument to the pair \(b-1,a+1\) gives
\[
-\binom{m-1}{a-1} Z_a+\binom{m-1}{a}Z_{b-1}=-L_m .
\]
The determinant is positive by the strict log-concavity of binomial coefficients at \(a\). Substitution in these two equations gives uniquely
\[
Z_a=-\frac{a!b!}{(m-1)!}L_m,\qquad
Z_{b-1}=-\frac{(b-1)!(a+1)!}{(m-1)!}L_m .
\]
The reasoning includes the case where the two indexed elements are the same. This proves the lemma. \(\square\)

## 3. Normal ordering the proposed pair sum

Consider the free associative algebra on the symbols \(e_j\), interpreting a word of length \(m\) as a monomial with its exponents at the corresponding consecutive positions. We can then apply the algebra homomorphism (5) from these words to the shuffle algebra. In this paragraph brackets and \(A\) can first be read in the free algebra. Put \(U(s)=\sum_{j\ge0} e_j s^j/j!\). The following identity of free words holds for \(m\ge2\):
\[
\frac{T_m}{(m-1)!}
 =\frac{(-1)^{m-1}}2[s^{m-1}]
 \sum_{\substack{p,q\ge0\\p+q=m-2}}(-1)^p[A^p U(s),A^q U(-s)].
\tag{9}
\]
Here a power \(v_i^0\) is exactly the letter \(e_0=X\), not the empty word.

To check (9), write \(n=m-2\) and keep \(U,V\) as marked letters with \(V=U(-s)\). For fixed nonnegative \(i,d,j\) summing to \(n\), the coefficient of the marked word \(X^i U X^d V X^j\) from the first products in the sum is
\[
\sum_{p+q=n}(-1)^p(-1)^{p-i+j}
 \binom{p}{i}\binom{q}{j}
 =(-1)^{n-d}\binom{n+1}{d}.
\]
The cumulative convolution is the binomial identity obtained by selecting \(i+j+1\) positions in \(n+1\) and conditioning on the middle separating position, or by multiplying two geometric-binomial series. The reversed products give the same contribution after extracting \(s^{m-1}\): exchanging \(p,q\) gives a sign \((-1)^n\), exchanging \(U(s),U(-s)\) gives \((-1)^{m-1}\), and the minus sign of the commutator makes their product \(+1\). The coefficient after the prefactor in (9) is therefore \((-1)^{d+1}\binom{m-1}{d}\). The marked positions are \(d+1\) apart, and the coefficient of \(s^{m-1}\) in their exponential product is \((v_{i+1}-v_{i+d+2})^{m-1}/(m-1)!\). This is exactly the pair sum. Formal coefficient extraction uses only finitely many terms, even when a marked letter has exponent zero.

Now pass to the shuffle algebra. In the right side of (9) a surviving bracket \([A^p e_j,A^q e_l]\) has \(j+l=m-1=p+q+1\) and, by (7), \(j\ge p,\ l\ge q\). Thus \((j,l)\) is exactly \((p+1,q)\) or \((p,q+1)\). On setting \(q_m=\Phi_m(R_m)\) and collecting their signs and factorials, (9) becomes
\[
q_m=-\frac{2}{m(m-1)}
 \sum_{\substack{a+b=m\\a,b\ge1}}
 \frac{[Y_a,L_b]}{a!(b-1)!}.
\tag{10}
\]
Indeed the coefficient for \((j,l)=(p+1,q)\) has sign \((-1)^{m-1+p+q}=-1\) from (9) and \(U(-s)\); the other has the opposite sign but reverses the bracket after exchanging the indices. The normalization \(2/[m!(m-1)]\) of \(R_m\), together with the factorial in (9), gives (10). Using (8) and \(\sum_{a+b=m}b=m(m-1)/2\) proves
\[
\boxed{q_m=\frac{L_m}{(m-1)!}}\qquad(m\ge1).
\tag{11}
\]
For \(m=1\) this is \(q_1=X\). Equation (8) with \(a=1\) gives the additional useful relation
\[
[q_m,e_1]=m q_{m+1}\qquad(m\ge1).
\tag{12}
\]

## 4. Passing to explicit chain elements

For the remainder use the additive shuffle algebra of [3, Section 2], with
\[
\zeta(u)=\frac{(u+t_1)(u+t_2)}{u(u+t)}
       =1+\frac{c}{u(u+t)}.
\]
Its product is (4) with \(\omega(v_j-v_i)\) replaced by \(\zeta(v_i-v_j)\); equivalently [3, (2.4)] sums all permutations and divides by \(a!b!\). We use the following symmetric gauge:
\[
G_m(v)=\prod_{i<j}\left(1-\frac{t^2}{(v_i-v_j)^2}\right),\qquad
\Psi_m(f)=f/G_m .
\]
In fact \(\omega(v_j-v_i)=\zeta(v_i-v_j)(1-t^2/(v_i-v_j)^2)\). Since \(G_m\) factors into within-block and cross-block products, \(\Psi\) is a graded algebra isomorphism on the corresponding shuffle subalgebras generated by the degree-one monomials. It fixes \(e_j\) and commutes with multiplication by symmetric polynomials, including the power-sum derivations. Denote \(f_m=\Psi_m(q_m)\).

We use Neguț's established elements [3, (2.30)--(2.31)]
\[
B_m=\sum_{\sigma\in S_m}
 \frac{\prod_{i<j}\zeta(v_{\sigma(i)}-v_{\sigma(j)})}
 {\prod_{i=1}^{m-1}(v_{\sigma(i+1)}-v_{\sigma(i)}+t)},\qquad B_1=1,
\]
and the element \(\widetilde L_m\) obtained by multiplying each summand by \((v_{\sigma(1)}+v_{\sigma(m)})/(2c)\). The latter notation is distinct from \(L_m\) in Section 2. The functions \(B_m,\widetilde L_m\) belong to the shuffle algebra of [3], and [3, Proposition 2.41, (2.43)] states
\[
[\widetilde L_a,B_b]=bB_{a+b}.
\]
In degree one \(\widetilde L_1=e_1/c\), so (12) and \(f_1=B_1=1\) give by induction
\[
\boxed{f_m=(-c)^{m-1}B_m}.
\tag{13}
\]
The products of the \(f_m\) commute by either (11) or [3, (2.42)]. Thus the normalized KST polynomial images have been identified with these classical chain elements; neither their definition nor their Heisenberg--Virasoro commutation is claimed new.

We also recall a specific consequence of [3, Definition 2.15 and Lemma 2.23]. In shuffle degree \(m\ge1\), the space of slope strictly below zero consists of elements whose proper partial arithmetic-progression translation degrees are negative and whose full translation degree is at most zero. More explicitly, these degrees are the degrees in \(y\) on substituting \(v_1=y-t_1,\ldots,v_l=y-lt_1\) in \(l\) variables, \(1\le l\le m\). The dimension bound of that lemma for strict slope \(<0\) counts unordered collections \((k_i,e_i)\) with positive \(k_i\) summing to \(m\), nonnegative \(e_i\le0\), and, for a collection of more than one pair, strictly negative \(e_i\). Only the collection \(\{(m,0)\}\) contributes. Consequently this space has dimension at most one. In particular, bounds of \(O(T^{-1})\) for all proper cluster translations by \(T\), and full translation invariance, suffice here when maintained on these arithmetic-progression substitutions. No assertion about other slope spaces is needed.

Define the arithmetic-progression shadow, as in [3, (2.35)], by
\[
\operatorname{sh}_m h(y)=
 \frac{h(y-t_1,y-2t_1,\ldots,y-mt_1)}
 {\prod_{i<j}\zeta((j-i)t_1)} .
\tag{14}
\]
The generic field makes all the denominator factors nonzero on this progression. In the defining sum for \(B_m\), every permutation other than the natural order reverses some consecutive labels and has a factor \(\zeta(-t_1)=0\). Its adjacent chain denominators are nonzero over the generic field. The surviving chain denominators equal \(t_2\), so
\[
\operatorname{sh}_m B_m=t_2^{1-m},\qquad
\operatorname{sh}_m f_m=(-t_1)^{m-1}.
\tag{15}
\]
The shadow of a shuffle product is multiplicative with the second argument translated by the size of the first block times \(-t_1\), as in [3, Proposition 2.36]. For the functions used here this also follows directly from (4): any ordered partition of progression labels other than the initial consecutive block and the remaining consecutive block places a reversed consecutive pair across the blocks and has a zero kernel factor. The natural block partition cancels the denominator in (14) against the within-block and cross-block factors. This observation applies alike when a factor is multiplied by its variable sum.

The calculation below shows in particular that \(B_m\) is in the strict slope-zero space (this also follows from [3, Proposition 2.32]). Its shadow is nonzero by (15). Hence a shuffle element of that space with zero shadow is zero, by the dimension bound just recalled.

## 5. The two-cluster asymptotic identity

**Lemma 3.** Suppose \(m=a+b\), \(a,b\ge1\), with variables \(x=(x_1,\ldots,x_a)\) and \(y=(y_1,\ldots,y_b)\). In the Laurent expansion at \(T=\infty\),
\[
B_m(x,y+T)=-mt\,T^{-2}B_a(x)B_b(y)+O(T^{-3}).
\tag{16}
\]
Consequently
\[
f_m(x,y+T)=-4m\beta^2\,T^{-2}f_a(x)f_b(y)+O(T^{-3}).
\tag{17}
\]
Here products of functions in separate fixed clusters are ordinary products.

**Proof.** Fix the internal orders of the two clusters in a summand of \(B_m\). Consider all binary interleavings of these orders. The full within-cluster kernel numerator is fixed; every cross-cluster kernel is \(1+O(T^{-2})\) with no \(T^{-1}\) term. An adjacent transition between clusters has denominator of order \(T\) with leading sign \(+1\) from \(x\) to \(y+T\), and \(-1\) in the reverse direction. Thus each interleaving with at least three transitions contributes \(O(T^{-3})\).

Let \(W_x,W_y\) be the two fixed internal chain summands, including their within-cluster denominators. If there is one transition, the two orders give, after extracting \(W_x W_y\), respectively the cross denominators
\[
(T+y_{\mathrm{first}}-x_{\mathrm{last}}+t)^{-1},\qquad
(-T+x_{\mathrm{first}}-y_{\mathrm{last}}+t)^{-1},
\]
where \({\mathrm{first}},{\mathrm{last}}\) designate the chosen internal orders. Their \(T^{-1}\) coefficients cancel, and the total \(T^{-2}\) coefficient is
\[
x_{\mathrm{last}}-x_{\mathrm{first}}+y_{\mathrm{last}}-y_{\mathrm{first}}-2t .
\]
For two transitions one full cluster is inserted into a gap of the other. If it is \(y\) into the \(r\)-th gap of the \(x\) order, the deleted within-cluster chain denominator restores a factor \(x_{r+1}-x_r+t\) (using the fixed internal order). The two cross denominators have product with leading term \(-T^{-2}\). Summing over these \(a-1\) gaps contributes
\[
-(x_{\mathrm{last}}-x_{\mathrm{first}})-(a-1)t .
\]
The other possible insertion similarly contributes \(-(y_{\mathrm{last}}-y_{\mathrm{first}})-(b-1)t\). The net is \(-mt\), independent of the internal orders. Summing those orders proves (16), with no extra permutation factor. This remains valid when \(a=1\) or \(b=1\) since an empty gap sum and its corresponding span both vanish. It also holds when \(a=b\), because the two clusters are distinguished sets of variables.

By (13), the ratio of the scalar in degree \(m\) to the product of the scalars in degrees \(a,b\) is \(-c\). Since \(ct=-4\beta^2\), multiplying (16) by this ratio gives (17). \(\square\)

All these expansions are identities over the rational function field of the fixed cluster variables and the generic parameters. They remain valid when one cluster is the fixed-spaced progression used in the partial-translation definition: inside that cluster no difference vanishes, and no chain denominator or kernel denominator vanishes identically over the generic parameter field. Equations (13) and (16) also show translation invariance and the required proper decay of \(B_m\), justifying its strict slope membership.

## 6. The jump equations

Apply \(\Phi\), followed by \(\Psi\), to normalized (2). By (5) and the definition of the derivation \(D\), its image is
\[
J_{a,b}=b[D f_a,f_b]+a[D f_b,f_a]+abm f_m .
\tag{18}
\]
For clarity, for the first block order the polynomial \(V_{a,b}\) gives
\(b(D f_a)*f_b-a f_a*(D f_b)\); the reversed order gives
\(a(D f_b)*f_a-b f_b*(D f_a)\). Their sum is (18). Every term is a shuffle element since \(\Phi\) sends word polynomials to the generated algebra and the gauge respects products. The full translation degree is at most zero: this is immediate from (2), whose factors are translation invariant, and the translation invariance of every shuffle kernel.

Consider a proper translation split of the \(m\) variables into two nonempty clusters. In (18) expand the shuffle products as complementary subsets. If a factor \(f_a\) or \(f_b\) uses variables from both clusters, it is \(O(T^{-2})\) by (17). The other factor is at most \(O(1)\), multiplication by a sum of variables costs at most one power of \(T\), and cross-cluster shuffle kernels are bounded. The whole contribution is \(O(T^{-1})\). For the terms where both factors are entirely in separate clusters, pair a term of \((D f_a)*f_b\) with the same subset assignment in \(f_b*(D f_a)\). The factors themselves are identical, while the cross numerator difference is \(O(T^{-3})\): reversing each kernel \(\zeta(u)=1+c/[u(u+t)]\) preserves both its constant and second-order terms at infinity, and a finite product has the same property. The sum of variables factor is \(O(T)\), so the commutator contribution is \(O(T^{-2})\). The other commutator is handled identically, and \(f_m\) is \(O(T^{-2})\). Thus \(J_{a,b}=O(T^{-1})\) on every proper partial translation. The expansions continue to hold for the progression partial translations, as explained after Lemma 3 (the subsets of a progression also have distinct fixed spacings).

We have proved membership in the space of strict slope below zero in degree \(m\). Evaluate its shadow using the two block orders before the commutator rewriting. On \(v_i=y-it_1\), both \(V_{a,b}\) and \(V_{b,a}\), each in its own block order, evaluate to \(abm t_1/2\). By (15) the shadow of each of the two products in (2) is \((-t_1)^{m-2}\) times its \(V\)-value. The shadow of the last term is \(abm(-t_1)^{m-1}\). Their sum is
\[
abm t_1(-t_1)^{m-2}+abm(-t_1)^{m-1}=0.
\]
The one-dimensional slope argument after (15) gives \(J_{a,b}=0\). This proves every normalized jump identity in the generic shuffle field.

## 7. The bulk equations

The image of (1) under the two maps is the shuffle element
\[
E_m=(K_m+(m^3-m)\gamma)f_m+
       2\beta^2\sum_{r+s=m}rs\,f_r*f_s .
\tag{19}
\]
In particular membership of the first term in the shuffle algebra follows from its origin as \(\Phi\) of a polynomial, without any extra closure assumption about symmetric multiplier functions.

This expression is fully translation invariant. In a proper split with cluster sizes \(a,b\), shift the second cluster by \(T\). Then
\[
K_m(x,y+T)=\frac{ab}{m}T^2+O(T).
\]
Using (17), the first term of (19) has constant coefficient at infinity
\[
-4ab\beta^2 f_a(x)f_b(y).
\]
For the product sum in (19), every term with a split factor is \(O(T^{-2})\). The terms with intact factors in separate clusters are exactly the two ordered assignments of these clusters to the two factors. Each has leading cross-kernel product \(1\), with coefficient \(2\beta^2 ab\). If \(a=b\) there is only one pair of sizes \(r=s=a\), but the shuffle product for this pair has both subset assignments, counted separately. Hence the constant coefficient from the sum is \(4ab\beta^2 f_a(x)f_b(y)\). It cancels the first term. All remaining contributions are \(O(T^{-1})\), including on the progression partial translations. Thus \(E_m\) too lies in the strict slope-zero space.

On the full progression, the centered quadratic expression is
\[
K_m=\frac{t_1^2m(m^2-1)}{12},
\qquad
\sum_{r+s=m}rs=\frac{m(m^2-1)}6 .
\]
Using (15) and the shadow multiplication rule, the shadow of (19) is
\[
m(m^2-1)(-t_1)^{m-2}
 \left[-t_1\left(\frac{t_1^2}{12}+\gamma\right)+\frac{\beta^2}{3}\right].
\]
The bracket is \(-P(t_1)/12=0\). The same dimension argument gives \(E_m=0\). This proves every normalized bulk identity in the generic shuffle field.

## 8. Specialization and exact scope

Invert the gauge, and use (3). The weighted antisymmetrizations of (1) and (2) are zero as polynomial identities in the \(v_i\) with the generic substitutions (6). They are polynomials over the rational numbers in \(t_1,t_2,v_i\) after these substitutions, since the original normalized formulas involve only \(\beta^2,\gamma\) and polynomial pair powers. Consequently the identities remain zero after any substitution for \(t_1,t_2\), with repeated roots included. For any given complex \(\gamma,\beta\), the monic cubic \(P\) has three roots counted with multiplicity and their sum is zero. Take any two of them as \(t_1,t_2\), and the negative of their sum as the third. Their elementary symmetric functions give precisely (6). Thus the normalized polynomial identities hold for all such parameters, without exclusions concerning the discriminant. For \(\beta\ne0\) undoing the nonzero scalar normalizations proves Theorem 1 as stated, in particular for the real parameters of [1]. At \(\beta=0\) the normalized identities still make sense, but the original displayed \(Q_m\) does not generally do so; no claim about this singular original normalization is necessary.

In [1, Section 10] the authors reported checking Conjecture 4 through mass \(8\) using the stronger Conjecture 5. Their Appendix A, Proposition 1, already relates these bulk and jump identities to the broader composition equations; our result supplies the polynomial identities that proposition takes as hypotheses. We do not claim the 2- and 3-reducibility statements of Appendix B (Conjecture 5); the shuffle homomorphism proves precisely the weighted kernel equations. We also make no new claim about existence of physical eigenstates, spectral completeness, or convergence of infinite-volume constructions.

The older shuffle ingredients (commuting \(L_m\), the Heisenberg--Virasoro chain brackets, and the slope dimension bound) are expressly imported from [2,3]. The additional argument needed here is the normal ordering and identification of the particular KST pair-power expression, the leading two-cluster coefficient, and the verification of both normalized expressions in the one-dimensional slope space. The relation between affine Yangians and related Bethe equations was previously discussed by Litvinov and Vilkoviskiy [4, Section 5, p. 30], in the context of their different ILW equations. The more recent Paletta--Torrielli preprint [5] addresses a regulated higher commuting charge and the two-body finite-volume problem. Neither is being used as a proof of the present all-mass polynomial identities. Targeted source and title checks did not locate an earlier explicit all-mass proof of [1, Conjecture 4]; this note does not claim absolute priority or external peer review.

The companion executable uses only exact arithmetic. It checks the free-word identity (9) and the scalar system (8) in finite ranges, then directly evaluates the original normalized weighted-antisymmetrization expressions on finite samples, including mass \(9\), without using shuffle dimension arguments. These are independent finite checks of signs, normalizations, and sample values, not a substitute for the all-mass proof.

## References

[1] K. K. Kozlowski, E. K. Sklyanin and A. Torrielli, *Quantization of the Kadomtsev--Petviashvili equation*, Theoretical and Mathematical Physics 192(2) (2017), 1162--1183. [DOI 10.1134/S0040577917080074](https://doi.org/10.1134/S0040577917080074); [arXiv:1607.07685v1](https://arxiv.org/pdf/1607.07685v1), particularly (7.8), (8.6)--(8.7), Section 10, Conjecture 4, and Appendices A--B.

[2] A. Tsymbaliuk, *The affine Yangian of \(\mathfrak{gl}_1\) revisited*, Advances in Mathematics 304 (2017), 583--645. [DOI 10.1016/j.aim.2016.08.041](https://doi.org/10.1016/j.aim.2016.08.041); [author version](https://arxiv.org/pdf/1404.5240v2), Section 7, especially Theorem 7.7 and Proposition 7.8, with earlier commutativity references therein.

[3] A. Neguț, *Exts and the AGT relations*, Letters in Mathematical Physics 106(9) (2016), 1265--1316. [DOI 10.1007/s11005-016-0865-3](https://doi.org/10.1007/s11005-016-0865-3); [arXiv:1510.05482v3](https://arxiv.org/pdf/1510.05482v3), Section 2, especially (2.4), Definition 2.15, Lemma 2.23, (2.30)--(2.31), Proposition 2.32, (2.35), Proposition 2.36 and Proposition 2.41.

[4] A. Litvinov and I. Vilkoviskiy, *Liouville reflection operator, affine Yangian and Bethe ansatz*, Journal of High Energy Physics 12 (2020), article 100. [DOI 10.1007/JHEP12(2020)100](https://doi.org/10.1007/JHEP12(2020)100), Section 5.

[5] C. Paletta and A. Torrielli, *On the commuting charges and the Bethe ansatz for the quantised Kadomtsev--Petviashvili equation*, [arXiv:2609.15316v1](https://arxiv.org/abs/2609.15316v1), 14 September 2026.
