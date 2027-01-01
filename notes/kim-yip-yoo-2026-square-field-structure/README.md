---
title: "Structural restrictions on additive decompositions of squares in quadratic finite fields"
author: "Independent mathematical research note"
date: "2 January 2027"
---

## Abstract

Let \(p\geq11\) be prime and let \(H\) be the set of nonzero squares of \(\mathbb F_{p^2}\). We show that any nontrivial decomposition \(H=A+B\) must have unique representations, markedly unequal summand sizes, and both summands spanning the affine plane over \(\mathbb F_p\). Writing \(h=(p-1)/2\) and \(a=\min(|A|,|B|)\), we obtain \(a\leq h-\lceil(\sqrt{8h+9}-3)/4\rceil\). A centered first-nonzero-power-sum identity imposes further restrictions; in particular, for \(p\geq59\) both centered summands have zero first, second and third power sums in \(\mathbb F_{p^2}\). The proof refines Yip's auxiliary-polynomial and binomial-digit constraints by a split interpolation argument, and uses cyclotomic units and Parseval's identity to rule out collinear summands. This is a structural partial result on Kim, Yip and Yoo's generalized Sárközy conjecture, not a proof of additive irreducibility.

## 1. Statement and prior results

Let \(p\) be an odd prime, \(K=\mathbb F_{p^2}\), and
\[
 h=\frac{p-1}{2},\qquad
 H=\{x^2:x\in K^*\},\qquad
 D=|H|=\frac{p^2-1}{2}=2h(h+1)=h(p+1).
\]
For finite subsets \(A,B\) of \(K\), \(A+B=\{x+y:x\in A,\ y\in B\}\). In an additive decomposition of \(H\), neither a zero sum nor an element outside \(H\) can occur. We call it direct if all sums from the Cartesian product \(A\times B\) are distinct. We regard \(K\) as a two-dimensional vector space over \(\mathbb F_p\).

**Theorem.** Suppose \(p\geq11\) and \(A+B=H\), with \(2\leq a=|A|\leq b=|B|\). Then:

1. The decomposition is direct, so \(ab=D\).
2. Both \(A\) and \(B\) span the affine plane over \(\mathbb F_p\); neither is contained in an affine \(\mathbb F_p\)-line.
3. The sizes satisfy
\[
 a\leq h-\left\lceil\frac{\sqrt{8h+9}-3}{4}\right\rceil,
 \qquad b\geq p+1.
 \tag{1}
\]
4. After a translation of \(A\) and the opposite translation of \(B\) making \(\sum_{x\in A}x=0\), define \(s_j(U)=\sum_{u\in U}u^j\) in \(K\). Let \(t\) be the least positive index for which \(s_t(A)\ne0\). Then \(2\leq t\leq a\), \(s_j(B)=0\) for \(1\leq j<t\), and
\[
 s_t(B)=-\frac{b}{a}s_t(A),\qquad
 \prod_{j=1}^{t-1}(h-j)=\prod_{j=1}^{t-1}(a+j)
                 \quad\text{in }\mathbb F_p.
 \tag{2}
\]
In particular, \(t=2\) requires \(a=h-2\) and \(a\mid12\), while \(t=3\) requires \(a=h-3\) and \(a\mid24\). For \(p\geq59\), each of the first three power sums of each centered summand is zero.

In Conjecture 1.2 of [1], Kim, Yip and Yoo formulate the generalized Sárközy conjecture: for fixed index \(d\geq2\) and sufficiently large prime powers \(q\equiv1\pmod d\), the index-\(d\) multiplicative subgroup of \(\mathbb F_q^*\) should admit no additive decomposition with both summands of size at least two. The original Sárközy conjecture was for the quadratic residues of prime fields [6]. That prime-field problem has already been resolved; Kalmynin's [3] equal-size theorem and nonexistence for prime-field squares, Rudnev and Tyrrell's [4] classification for arbitrary proper subgroups of prime fields, and Cochrane, Yip and Yoo's [5] polynomial treatment concern prime fields. We do not claim any new result for prime fields or rely on the prime-field classification to infer a quadratic-extension result. Nor is our question the multiplicative decomposition problem for shifted subgroups considered in [1].

Yip's earlier paper [2] supplies the auxiliary polynomial, the no-carry binomial bound (Theorem 1.1 and Corollary 3.2), the zero-polynomial conclusion when the relevant leading binomial coefficient vanishes (Remark 3.3), and the dichotomy between direct decomposition and vanishing-binomial constraints (Proposition 3.4). Example 3.6 treats precisely the square-field setting when \(ab>D\): for sufficiently large \(p\), the two allowed regimes there, in our notation and with \(a\leq b\), are
\[
 \begin{split}
 h+2\leq a<2p/3,\quad &(3p+3)/2\leq b\leq2p-6,\quad\text{or}\\
 h+2\leq a\leq b\leq p,\quad &b>\sqrt{D}.
 \end{split}
\]
Yip also obtains complete nonexistence for the special form \(A+A\) for quadratic residues of odd finite fields of order at least five (Corollary 1.4 and Remark 4.3), and for nontrivial ternary decompositions at fixed index and sufficiently large field order (Theorem 1.6 and Corollary 1.7). The present result concerns unrestricted binary decomposition, rather than these already studied special forms or restricted sumsets. It rules out every overlapping-sum case of Example 3.6 and, additionally, the balanced direct cases. In what follows we give the auxiliary-polynomial facts with proofs for clarity and distinguish them from the subsequent square-field arguments.

## 2. The polynomial bound and its equality case

Let \(C,E\) be nonempty finite subsets of \(K\) such that \(C+E\subseteq H\), with \(k=|C|\geq2\). For \(x\in C\) put
\[
 w_x=\frac{1}{\prod_{y\in C,\ y\ne x}(x-y)}.
\]
The coefficient of \(T^{k-1}\) in the Lagrange interpolation polynomial of \(T^m\), for \(0\leq m\leq k-1\), gives
\[
 \sum_{x\in C}w_x x^m=
 \begin{cases}0&0\leq m<k-1,\\1&m=k-1.\end{cases}
 \tag{3}
\]
With \(N=D+k-1\), consider Yip's polynomial
\[
 f_C(X)=\sum_{x\in C}w_x(X+x)^N-1.
 \tag{4}
\]
By (3), its coefficients in degrees greater than \(D\) vanish, and its coefficient of \(X^D\) is
\[
 \gamma_k=\binom{N}{k-1}=\binom{N}{D}
           \quad\text{in }\mathbb F_p .
 \tag{5}
\]

For \(e\in E\) and \(0\leq j<k\), the coefficient of \(Z^j\) in \(f_C(e+Z)\) is
\[
 \binom Nj\sum_{x\in C}w_x(e+x)^{N-j}-\delta_{j,0}.
\]
Since \(e+x\in H\), \((e+x)^D=1\). The displayed sum is therefore the weighted evaluation of the polynomial \((e+T)^{k-1-j}\). By (3) it equals one for \(j=0\) and zero otherwise. Thus \(e\) is a root of multiplicity at least \(k\). These are Hasse-derivative coefficients, so the argument holds even when \(k\) is larger than the characteristic.

It follows that if \(\gamma_k\ne0\), then
\[
 k|E|\leq D .
 \tag{6}
\]
If \(C+E=H\), then \(k|E|\geq D\), and consequently
\[
 \begin{array}{ll}
 f_C(X)=\gamma_k\displaystyle\prod_{e\in E}(X-e)^k,
      \quad k|E|=D, &\gamma_k\ne0,\\[4pt]
 f_C(X)=0,&\gamma_k=0 .
 \end{array}
 \tag{7}
\]
Indeed in the first case equality holds in the degree and multiplicity bounds. In the second case any nonzero \(f_C\) would have degree less than \(D\) but at least \(k|E|\) zeros counted with multiplicity. This conclusion applies to direct as well as overlapping decompositions. The facts (3)--(7) are the specializations of the prior polynomial method just described [2].

## 3. A split interpolation rigidity lemma

We now exploit the two base-\(p\) digits available in the quadratic extension. Suppose \(C+E=H\) and
\[
 h+3\leq k=|C|\leq p .
 \tag{8}
\]
Set \(r=k-h-2\). Thus \(1\leq r\leq h-1\), \(k-1=r+h+1\), and
\[
 D=hp+h,\qquad N=(h+1)p+r .
\]
Lucas's theorem gives \(\gamma_k=0\): the units digit \(h\) of \(D\) is greater than \(r\). Thus (7) makes \(f_C\) identically zero. Expanding (4) using Lucas's theorem again, every coefficient corresponding to an exponent \(i+pj\), with \(0\leq i\leq r\), \(0\leq j\leq h+1\), has the nonzero binomial multiplier
\(\binom ri\binom{h+1}j\). The constant term of \(\sum w_x(X+x)^N\) equals one and every other coefficient vanishes. Equivalently, the linear functional on bivariate polynomials
\[
 L(R)=\sum_{x\in C}w_x R(x,x^p)
\]
has, on this rectangle of monomials, the values
\[
 L(U^iV^j)=
 \begin{cases}
 1&(i,j)=(r,h+1),\\
 0&0\leq i\leq r,\ 0\leq j\leq h+1,\ (i,j)\ne(r,h+1).
 \end{cases}
 \tag{9}
\]
The indices \(i+pj\) are distinct, as \(r<p\); at the top corner the binomial multiplier is one. This rectangular form of the moment constraint is central to the rigidity argument.

Fix \(x_0\in C\). For every subset \(J\subset C\setminus\{x_0\}\) of size \(h+1\) define
\[
 R_J(U,V)=
 \prod_{\substack{y\in C\setminus\{x_0\}\\y\notin J}}(U-y)
       \prod_{y\in J}(V-y^p).
\]
Its bidegree is \((r,h+1)\) and its top coefficient is one, so \(L(R_J)=1\). Evaluation at any \(x\in C\setminus\{x_0\}\) gives zero, since one of the two products has the corresponding vanishing factor. At \(x_0\), using Frobenius and the definition of \(w_{x_0}\), we obtain
\[
 1=w_{x_0}R_J(x_0,x_0^p)
   =\prod_{y\in J}(x_0-y)^{p-1}.
 \tag{10}
\]
All the factors are nonzero. For any two distinct elements \(y,z\in C\setminus\{x_0\}\), we can choose \(J\) containing \(y\) but not \(z\), since \(|C|-1=h+1+r\) and \(r\geq1\). Replacing \(y\) by \(z\) in (10) yields
\[
 (x_0-y)^{p-1}=(x_0-z)^{p-1}.
\]
Therefore \((x_0-y)/(x_0-z)\in\mathbb F_p^*\). Fixing one \(z\), we conclude that all of \(C\) lies on the affine line
\[
 x_0+\mathbb F_p(z-x_0).
 \tag{11}
\]

Here is the geometric obstruction to (11) at size (8). Every nonzero element of \(\mathbb F_p\) is a square in \(K\): if \(c\in\mathbb F_p^*\), then \(c^D=1\) since \(p-1\mid D\). Hence \(H\) is a union of the punctured one-dimensional vector subspaces of \(K\). Call such a direction square if its nonzero vectors belong to \(H\), and nonsquare otherwise. Exactly \(h+1\) of the \(p+1\) directions are square, since each contributes \(p-1=2h\) points of \(H\).

For an affine line \(M\) with direction \(L\), its intersection with \(H\) has size
\[
 \begin{array}{c|cc}
 &L\text{ square}&L\text{ nonsquare}\\ \hline
 M=L & p-1&0\\
 M\ne L & h&h+1 .
 \end{array}
 \tag{12}
\]
Indeed a translate away from the origin meets each square direction once unless it is parallel to that direction, in which case it does not meet it. Since \(C\) has more than \(h+1\) points on a line of direction \(L\), every translate \(C+e\), \(e\in E\), would have to be contained in the central line \(L\) by (12). Then \(C+E\subseteq L\), contradicting \(C+E=H\), which contains nonzero vectors in more than one direction.

We have proved a new consequence of the polynomial moment condition:

**Lemma.** In a decomposition \(C+E=H\), no summand can have size in \([h+3,p]\).

## 4. Directness and unequal sizes

Return to \(A+B=H\) with sizes \(2\leq a\leq b\) and \(p\geq11\). Since \(ab\geq D\), \(b\geq\sqrt D\). As \(h\geq5\),
\[
 D-(h+2)^2=h^2-2h-4>0 ,
\]
and hence \(b\geq h+3\). Section 3 rules out \(b\leq p\); necessarily \(b\geq p+1\).

Choose any subset \(B'\subseteq B\) of size \(p+1\). For \(k=p+1\), the exponent in (4) is \(N=D+p=(h+1)p+h\), so Lucas's theorem gives
\[
 \binom{D+p}{D}\equiv h+1\ne0\pmod p.
\]
Apply (6) to \(C=B'\), \(E=A\). This proves \((p+1)a\leq D\), or \(a\leq h\). For this small side the exponent is \(D+a-1=hp+(h+a-1)\), where \(h+a-1<p\), so the units digit and the next digit both give nonzero binomial factors in (5). By (6) again, \(ab\leq D\). Thus \(ab=D\), and all representations are distinct. This excludes all overlapping-sum decompositions for \(p\geq11\), including the two previously restricted possibilities in [2, Example 3.6].

In particular neither \(a\) nor \(b\) is divisible by \(p\), because \(D\equiv h\ne0\pmod p\). We will use this in the following sections.

## 5. Cyclotomic units exclude a collinear summand

This argument applies to any direct decomposition of \(H\) in a quadratic field with \(p\geq5\) and both sizes at least two, independently of Section 3. Suppose one summand is collinear. Translate the summands in opposite directions, preserving their sum, so that the collinear summand is contained in a one-dimensional vector subspace \(L=\mathbb F_p v\), \(v\ne0\). Denote this summand by \(A\) for the duration of this argument and let \(a=|A|\), without requiring that it is the smaller summand. Write \(A=\{xv:x\in A_0\}\) for \(A_0\subseteq\mathbb F_p\).

Let \(\zeta=\exp(2\pi i/p)\), and set
\[
 \alpha_j=\sum_{x\in A_0}\zeta^{jx}\qquad(j\in\mathbb F_p^*).
\]
We first show that every \(\alpha_j\) is a unit in \(\mathbb Z[\zeta]\).

Given a nonzero \(\mathbb F_p\)-linear map \(\ell:K\to\mathbb F_p\) with kernel \(M\), directness implies the character identity
\[
 \left(\sum_{x\in A}\zeta^{\ell(x)}\right)
 \left(\sum_{y\in B}\zeta^{\ell(y)}\right)
           =\sum_{z\in H}\zeta^{\ell(z)} .
 \tag{13}
\]
There is no need to evaluate a quadratic Gauss sum. By (12), the right side for a square kernel is
\[
 (p-1)+h\sum_{c\in\mathbb F_p^*}\zeta^c=h ,
\]
and for a nonsquare kernel it is
\[
 (h+1)\sum_{c\in\mathbb F_p^*}\zeta^c=-(h+1).
\]
For \(p\geq5\), one can choose both a square kernel and a nonsquare kernel different from \(L\), because each type has \(h+1\geq3\) directions. For either chosen kernel \(M\ne L\), \(\ell(v)\) is nonzero and we may scale \(\ell\) to give it any prescribed value \(j\ne0\) on \(v\). The first factor in (13) is then \(\alpha_j\). Its other factor belongs to \(\mathbb Z[\zeta]\). Consequently \(\alpha_j\) divides both \(h\) and \(-(h+1)\) in that ring. These integers are coprime, so \(\alpha_j\) is a unit. All these assertions refer to the actual character values, not their approximate magnitudes.

The \(\alpha_j\) are the full set of Galois conjugates of \(\alpha_1\), counted with multiplicity. The norm of a cyclotomic integer unit is an integer unit, so
\(\prod_{j=1}^{p-1}|\alpha_j|^2=1\). The arithmetic-geometric mean inequality yields
\[
 \sum_{j=1}^{p-1}|\alpha_j|^{-2}\geq p-1.
 \tag{14}
\]

Choose any basis \(v,w\) of the plane, and write
\[
 T_y=\{x\in\mathbb F_p:xv+yw\in H\},\qquad
 B_y=\{x\in\mathbb F_p:xv+yw\in B\}.
\]
The stability of \(H\) under nonzero \(\mathbb F_p\)-scalings gives \(T_y=yT_1\) for each \(y\ne0\). By (12), their common cardinality \(m=|T_1|\) is either \(h\) or \(h+1\). In the slice with transverse coordinate \(y\ne0\) the direct decomposition restricts to
\[
 A_0+B_y=yT_1,\qquad |B_y|=m/a ,
 \tag{15}
\]
with all the sums on the left distinct. For \(U\subseteq\mathbb F_p\), put \(\widehat U(j)=\sum_{x\in U}\zeta^{jx}\). Directness in (15) gives
\(\alpha_j\widehat{B_y}(j)=\widehat{T_1}(yj)\) for \(j\ne0\).
Parseval's identity for this unnormalized transform, which follows by summing the orthogonality relation of the \(p\) characters, is
\(\sum_{j\ne0}|\widehat U(j)|^2=|U|(p-|U|)\).
Applying it to each \(B_y\), and summing over \(y\ne0\), gives
\[
 (p-1)\frac{m}{a}\left(p-\frac{m}{a}\right)
   =m(p-m)\sum_{j=1}^{p-1}|\alpha_j|^{-2}.
 \tag{16}
\]
Indeed, for each \(j\ne0\), the frequencies \(yj\) run through all nonzero elements of \(\mathbb F_p\); their squared Fourier values for \(T_1\) sum to \(m(p-m)\).

Combining (14) and (16), and cancelling \(m(p-1)>0\), yields
\[
 p-\frac{m}{a}\geq a(p-m)
 \quad\Longrightarrow\quad m\geq\frac{ap}{a+1}.
\]
Since \(a\geq2\), the right side is at least \(2p/3\). This contradicts \(m\leq(p+1)/2<2p/3\) for \(p>3\). Thus neither summand can be collinear. Along with Section 4 this proves items 1 and 2 of the theorem.

## 6. The centered moment constraint and the size gap

Take \(A\) again to be the smaller side, with \(2\leq a\leq h\), \(ab=D\). Translate it by the negative of its mean, and translate \(B\) by the opposite amount. The means exist in \(K\) because \(p\nmid a,b\). For \(j\geq0\), directness gives
\[
 \sum_{z\in H}z^j
    =\sum_{i=0}^j\binom ji s_i(A)s_{j-i}(B).
 \tag{17}
\]
The left side is zero for \(1\leq j<D\): \(H\) is a cyclic multiplicative group of order \(D\), so the sum of those powers is zero. For \(j=1\), (17) shows that \(s_1(B)=0\) as well.

There is a least \(t\in[2,a]\) with \(s_t(A)\ne0\). If all \(s_j(A)\) for \(1\leq j\leq a\) vanished, Newton's identities (whose denominators \(1,\ldots,a\) are nonzero in \(K\)) would make every elementary symmetric polynomial of positive degree vanish; the monic root polynomial of \(A\) would be \(X^a\). This is incompatible with \(a\geq2\) distinct elements. Applying (17) inductively for \(1\leq j\leq t\), the only potentially nonzero terms at \(j=t\) are \(a s_t(B)\) and \(b s_t(A)\). Therefore
\[
 s_j(B)=0\ (1\leq j<t),\qquad
 s_t(B)=-\frac ba s_t(A).
 \tag{18}
\]

We compare high coefficients in the small side's exact polynomial (7). Write \(P_U(X)=\prod_{x\in U}(X-x)\), and \(N=D+a-1\). Section 4 verified the leading coefficient \(\gamma_a=\binom N{a-1}\ne0\), so
\[
 f_A(X)=\gamma_a P_B(X)^a .
 \tag{19}
\]
Let \(H_j(A)\) denote the complete homogeneous symmetric polynomial of degree \(j\) in the elements of \(A\). In particular \(H_0(A)=1\), and
\[
 \sum_{j\geq0}H_j(A)Z^j=\prod_{x\in A}(1-xZ)^{-1}.
\]
The weighted power sums associated with (3) satisfy
\[
 \sum_{x\in A}w_x x^{a-1+j}=H_j(A)\qquad(j\geq0).
 \tag{20}
\]
For example, this follows by expanding the partial fraction identity
\(1/P_A(X)=\sum_{x\in A}w_x/(X-x)\) at infinity (valid for distinct roots), and comparing coefficients. Differentiating the generating series for \(H_j\) formally gives \(j H_j(A)=\sum_{i=1}^j s_i(A)H_{j-i}(A)\). At the least nonzero index \(t<p\) this is
\[
 H_t(A)=s_t(A)/t.
 \tag{21}
\]

The coefficient of \(X^{D-t}\) in the left side of (19) is
\(\binom N{a-1+t}H_t(A)\), by the binomial expansion and (20). The term \(-1\) in (4) does not affect it since \(t<D\). On the right, the coefficients of \(P_B\) in degrees \(b-1,\ldots,b-t+1\) vanish by (18) and Newton's identities through order \(t\); the coefficient of \(X^{b-t}\) is \(-s_t(B)/t\). Consequently that of \(X^{ab-t}\) in \(P_B^a\) is \(-a s_t(B)/t=b s_t(A)/t\). Comparing and using (21), with \(s_t(A)/t\ne0\), yields
\[
 \binom N{a-1+t}=\gamma_a b
                    \quad\text{in }\mathbb F_p .
 \tag{22}
\]
All integers \(a,\ldots,a+t-1\) are nonzero in \(\mathbb F_p\), since \(a+t-1\leq2h-1=p-2\). The ratio of the two binomial coefficients in (22) can accordingly be evaluated by taking the successive binomial ratios modulo \(p\):
\[
 b=\frac{D(D-1)\cdots(D-t+1)}
          {a(a+1)\cdots(a+t-1)} .
\]
Since \(D/a=b\) in \(\mathbb F_p^*\), it cancels. Using \(D\equiv h\pmod p\) gives precisely (2).

If \(a=h\), the factors on the right in (2) are congruent to \(-(h+1-j)\). All factors to be cancelled below are nonzero, as \(t\leq h\). The identity would reduce to
\[
 h-t+1=(-1)^{t-1}h\quad\text{in }\mathbb F_p .
\]
For odd \(t\) this says \(t\equiv1\pmod p\), and for even \(t\) it says \(t\equiv0\pmod p\) because \(2h+1=p\). Neither is possible for \(2\leq t\leq h<p\). Thus \(a<h\).

Set \(j=h-a\geq1\). From \(a\mid D=2h(h+1)\) it follows as an integer divisibility that \(a\mid2j(j+1)\), by reducing both factors modulo \(a\). The latter is strictly positive, so \(2j(j+1)\geq a=h-j\). Hence
\[
 2j^2+3j-h\geq0
 \quad\Longrightarrow\quad
 j\geq\left\lceil\frac{\sqrt{8h+9}-3}{4}\right\rceil.
\]
This proves (1).

For \(t=2\), (2) is \(h-1=a+1\), giving \(a=h-2\) in the integer range \(2\leq a<h\). Then \(a\mid12\) from the preceding divisibility with \(j=2\). For \(t=3\), it becomes
\((h-1)(h-2)=(a+1)(a+2)\).
The resulting quadratic congruence factors as
\[
 (a-h+3)(a+h)=0\quad\text{in }\mathbb F_p ,
\]
where we use \(2h+1=0\) in the field. The root \(-h=h+1\) modulo \(p\) lies outside \(2\leq a<h\), leaving \(a=h-3\), so \(a\mid24\). If \(p\geq59\), then \(h\geq29\), and these possibilities give \(h-2>12\) and \(h-3>24\), respectively. Both are impossible. Thus \(t\geq4\) and (18) proves that both centered summands have \(s_1=s_2=s_3=0\). The theorem is proved.

## 7. Reproducible checks and remaining scope

The proof is for the entire stated infinite range and uses no finite search as an inference. The companion program uses exact integer arithmetic, including explicit arithmetic in selected fields \(\mathbb F_{p^2}\), and only Python's standard library. It checks the binomial digits, size and moment arithmetic, the line-incidence and scaling formulas (12), the projected Fourier polynomials modulo the cyclotomic polynomial, and illustrative split-interpolation identities for sets on affine directions. It also checks the barycentric complete-homogeneous identity (20) on explicit noncollinear finite examples. These tests are not a search for all decompositions; they illustrate independent finite pieces of the proof and the exact constants. The recorded stdout is in the accompanying \(\texttt{verification.txt}\).

Our result leaves the asymmetric, noncollinear, direct case with the constraints (1)--(2) unresolved. In particular, it neither proves that every sufficiently large quadratic field has no binary decomposition, nor addresses all nonprime powers, other fixed indices, or the full generalized Sárközy conjecture. The proof of the new restrictions uses the two-digit structure of \(D\), and the geometry of the plane, so it does not transfer automatically to other extensions. The prior-work discussion is based on bounded searches and the cited statements, not an assertion of absolute priority or external peer review.

## References

[1] S. Kim, C. H. Yip and S. Yoo, *Multiplicative irreducibility of shifted multiplicative subgroups*, Journal of the London Mathematical Society **114**(3) (2026), e70688, DOI: [10.1112/jlms.70688](https://doi.org/10.1112/jlms.70688). Conjecture 1.2 is the generalized additive-decomposition conjecture used here.

[2] C. H. Yip, *Additive decompositions of large multiplicative subgroups in finite fields*, Acta Arithmetica **213** (2024), 97--116, DOI: [10.4064/aa230330-21-2](https://doi.org/10.4064/aa230330-21-2); author preprint [arXiv:2304.13801v3](https://arxiv.org/html/2304.13801v3). See Theorem 1.1, Corollary 3.2, Remark 3.3, Proposition 3.4, Example 3.6, Corollary 1.4, Remark 4.3, Theorem 1.6 and Corollary 1.7.

[3] A. Kalmynin, *On additive irreducibility of multiplicative subgroups*, [arXiv:2504.10202v2](https://arxiv.org/abs/2504.10202v2) (2025), prime-field equal-size theorem and square case.

[4] M. Rudnev and F. Tyrrell, *Multiplicative Subgroups of Prime Fields Are Not Sumsets*, [arXiv:2607.24270v2](https://arxiv.org/abs/2607.24270v2) (2026), prime-field classification.

[5] A. Cochrane, C. H. Yip and S. Yoo, *Additive decompositions of multiplicative subgroups via differential identities*, [arXiv:2608.02568v3](https://arxiv.org/abs/2608.02568v3) (2026), prime-field polynomial and differential approach.

[6] A. Sárközy, *On additive decompositions of the set of quadratic residues modulo p*, Acta Arithmetica **155**(1) (2012), 41--51. Original prime-field conjecture, also restated in [1, 2].
