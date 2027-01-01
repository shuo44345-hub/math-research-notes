# The binary vector-space MMS threshold for every sufficiently large dimension of the subspaces

**Research note, 2 January 2027.** A proof of the lower bound and equality-family assertion in Ihringer's 2015 Question 8(c) for the binary field and every \(k\ge256\), uniformly in \(n>2k\). The new parameter range here is \(2k<n<3k\). The previously established \(n\ge3k\) range is used as an input. No assertion is made about all fields, the remaining small \(k\), or the complete sharpened conjecture. The argument below is analytical, not a search through weights. The accompanying exact Python regression is supplemental, not a proof of the theorem. This note is prepared for independent internal checking, not presented as a peer-reviewed publication or a claim of absolute priority.

## 1. Statement and context

Throughout, \(\genfrac{[}{]}{0pt}{}{a}{b}_2\) is the Gaussian binomial coefficient, the number of \(b\)-subspaces of an \(a\)-dimensional vector space over \(\mathbb F_2\). A point means a one-dimensional linear subspace, which over \(\mathbb F_2\) is identified with its unique nonzero vector.

**Theorem.** Let \(k\ge256\), \(n>2k\), and \(V=\mathbb F_2^n\). Give the points of \(V\) arbitrary real weights \(f(x)\) satisfying \(\sum_{x\ne0}f(x)=0\). For each \(k\)-subspace \(S\), set \(f(S)=\sum_{x\in S\setminus\{0\}}f(x)\). Then

\[
\#\{S\le V:\dim S=k,\ f(S)\ge0\}
\ \ge\ \genfrac{[}{]}{0pt}{}{n-1}{k-1}_2.
\tag{1}
\]

Equality holds precisely when the family of nonnegative \(k\)-subspaces is the full star of a point, that is, \(\{S:\dim S=k,\ x\in S\}\) for some \(x\ne0\). In particular the bound in (1) is attained.

This is a result about the family of nonnegative subspaces, not a classification of all weight vectors giving that family.

Manickam and Singhi [1] formulated the original vector-space Manickam–Miklós–Singhi (MMS) problem with \(n\ge4k\). That original threshold has already been proved. Chowdhury, Sarkis and Shahriari [2, Theorem 1.3] established the bound and the point-star equality assertion for \(n\ge3k\) over every finite field. Independently, the equal-codegree approach of Huang and Sudakov [3, Theorem 1.4 and the discussion after its proof] gives the original threshold, and various stronger ranges near \(3k\). The \(k\mid n\) lower bound, including \(n=2k\), is old [1, 2]. Ihringer [4, Theorem 1.3, Corollary 1.4 and §8(c)] proved stronger results for sufficiently large field size and explicitly asked for (1) and the point-star equality family whenever \(n>2k\), for all fields. At \(n=2k\) the equality alternatives differ. Also, [4, Table 2] reports the result for \((n,k)=(5,2)\) for all field sizes. We solve the stated binary range for large \(k\) by a different argument using fourth moments of the weighted subspace sum and elementary Fourier analysis on \(V\). The old partial-spread averaging estimate in [2] is an important input; we give its short specialized proof below.

The ordinary-set MMS problem concerns arbitrary \(k\)-element subsets of an \(n\)-element set, not linear subspaces of \(V\). We make no claim about that problem and do not use its recent proposed solutions. Our targeted literature and public-repository checks did not locate the same binary large-\(k\) subspace result or the point/Fourier-atom extraction argument; these checks do not prove priority.

## 2. Setup and parameter bounds

In view of [2, Theorem 1.3], it suffices to consider

\[
n=2k+d,\qquad 1\le d<k,\qquad k\ge256.
\]

Put \(m=2^k\), \(N=2^n=2^d m^2\), and let \(S\) be uniformly random among the \(k\)-subspaces of \(V\). The probability that \(S\) contains a prescribed nonzero vector is

\[
p=\frac{m-1}{N-1}.
\]

Define \(Z_h=\sum_{x\in S}h(x)\) for a real function \(h\) with \(h(0)=0\) and \(\sum_{x\in V}h(x)=0\). Let \(\mathcal H\) be this real inner product space, with the counting inner product \(\langle h,g\rangle=\sum_{x\in V}h(x)g(x)\) and norm \(R=\|h\|_2\). The desired count divided by the total number of \(k\)-subspaces is simply \(\Pr(Z_f\ge0)\); the ratio of the right side of (1) to that total is \(p\).

The probability that a fixed \(j\)-subspace is contained in \(S\) is

\[
p_j=\prod_{i=0}^{j-1}\frac{m-2^i}{N-2^i},
\qquad 1\le j\le4.
\tag{2}
\]

Thus \(p_1=p\), \(p_j\le p^j\), and, by expanding \(Z_h^2\) using the fact that distinct nonzero vectors over \(\mathbb F_2\) are independent,

\[
\mathbb E Z_h=0,\qquad
\mathbb E Z_h^2=(p-p_2)R^2.
\tag{3}
\]

In particular \(pR^2/2\le\mathbb E Z_h^2\le pR^2\), since \(p<1/2\).

We shall use the explicit constants

\[
\delta=\frac1{100},\qquad \eta=\frac1{1000},\qquad
C=2^{15},\qquad \mu=2^9,\qquad T=10^4(2k+20).
\tag{4}
\]

Here \(T\) is an integer upper bound on the number of extraction steps. The following elementary estimates will be used in all three cases of the proof:

\[
\begin{gathered}
2^{-2k-1}\le p<2^{-k-1},\qquad Np^2<2^{-d},\\
p\le\delta^2/90,\qquad T^4p<2^{-165},\qquad \mu T\sqrt p<\delta\eta,\\
3\cdot2^{18}p/\delta^2+C^2Tp<1/4,\qquad CTp<2^{-150},\\
3C^2T^2p+4C^2\mu^2T^4p/\eta^2<1.
\end{gathered}
\tag{5}
\]

Indeed \(m/(2N)\le p<m/N\), which yields the first two bounds using \(1\le d<k\). At \(k=256\), \(T=5{,}320{,}000<2^{23}\). The function \((2k+20)^4 2^{-k}\) decreases for integers \(k\ge256\), because the ratio at the next integer is \(((2k+22)/(2k+20))^4/2<1\). Hence \(T^4p<2^{92-257}=2^{-165}\) throughout. Also \(p<2^{-257}<1/900000=\delta^2/90\). As \(T\ge1\), the bound on \(\mu T\sqrt p\) follows from \(\mu\sqrt{T^4p}<2^{-73}<\delta\eta\). The sum in the third line of (5) is at most \((2^{34}+2^{30})T^4p<1/4\), and \(CTp\le CT^4p<2^{-150}\). In the last line the total coefficient against \(T^4p\) is

\[
3C^2+4C^2\mu^2/\eta^2<2^{71},
\]

giving the asserted strict bound. These are analytic uniform estimates, with considerable slack; the cutoff 256 is not asserted optimal.

## 3. Point atoms and hyperplane atoms

Write \(a=\sqrt{(N-2)/(N-1)}\), \(b=\sqrt N\,a\). For \(x\ne0\) define the unit point atom \(u_x\in\mathcal H\) by

\[
u_x(z)=\frac{\mathbf 1_{\{z=x\}}-1/(N-1)}{a}\quad(z\ne0),\qquad u_x(0)=0.
\]

Fix a nondegenerate bilinear pairing on \(V\), and let \(\chi_y(z)=(-1)^{y\cdot z}\). For \(y\ne0\) define the unit Fourier atom \(v_y\in\mathcal H\) by

\[
v_y(z)=\frac{\chi_y(z)+1/(N-1)}{b}\quad(z\ne0),\qquad v_y(0)=0.
\]

The norm and zero-sum properties follow from \(\sum_{z\ne0}\chi_y(z)=-1\). The two kinds of atoms have the respective associated events \(E_{u_x}=\{x\in S\}\) and \(E_{v_y}=\{S\subseteq y^\perp\}\). By counting vectors in \(S^\perp\) and the character sum on \(S\),

\[
r:=\Pr(E_{v_y})=\frac{N/m-1}{N-1},\qquad
Z_{u_x}=\frac{\mathbf 1_{E_{u_x}}-p}{a},\qquad
Z_{v_y}=\frac{m}{b}(\mathbf 1_{E_{v_y}}-r).
\tag{6}
\]

In particular, \(r/p=(2^d m-1)/(m-1)\ge2^d\) and \(r/p<2^{d+1}\). Use both kinds of atoms when \(1\le d\le14\), and use just point atoms when \(d\ge15\). Denote this finite chosen collection by \(\mathcal A\).

We collect the uniform properties needed later.

**Event bounds.** Every chosen atom \(A\) has \(p\le\Pr(E_A)\le Cp\), and for distinct chosen atoms \(A,B\),

\[
\Pr(E_A\cap E_B)\le C^2p^2.
\tag{7}
\]

For two point events the joint probability is \(p_2\le p^2\). For two hyperplane events, view their defining points in the dual space and use (2) with dimension \(n-k\); the joint probability is at most \(r^2\). For a point and a hyperplane the joint probability is zero if they are not incident. If they are incident, the joint probability is \(r p''\), where \(p''=(m-1)/(N/2-1)\le 3p\) is the point-inclusion probability conditionally on \(S\) lying in the hyperplane. Since \(r\le Cp\) whenever hyperplane atoms are used and \(C\ge3\), these bounds imply (7).

**Coherence.** Any two distinct chosen atoms satisfy

\[
|\langle A,B\rangle|\le \mu p.
\tag{8}
\]

Two distinct atoms of the same kind have inner product \(-1/(N-2)\), in absolute value at most \(p\). For different kinds the absolute inner product is at most \(2/\sqrt N\): indeed its numerator before normalization is \(\chi_y(x)+1/(N-1)\), and the norm product is \(ab=\sqrt N(N-2)/(N-1)\). The cross-kind bound is at most \(4\,2^{d/2}p\), since \(p\ge m/(2N)\); when both kinds are used, \(d\le14\), so this is at most \(2^9p\).

**Off-event signs.** Each chosen atom has \(Z_A\le-p\) outside its associated event. This is immediate for a point from (6) and \(a\le1\). For a chosen hyperplane atom, \(mr/b\ge (m/\sqrt N)2^dp=2^{d/2}p\).

**Conditional mean and variance.** For every \(h\in\mathcal H\) of norm \(R\) and chosen atom \(A\), there is a factor \(c_A\) depending only on the parameters and kind of atom, with

\[
\mathbb E[Z_h\mid E_A]=c_A\langle h,A\rangle,\qquad
2^{-9}\le c_A\le2,\qquad
\operatorname{Var}(Z_h\mid E_A)\le3pR^2.
\tag{9}
\]

To prove this for \(A=u_x\), condition on \(x\in S\). The quotient \(S/\langle x\rangle\) is a uniform \((k-1)\)-subspace of \(V/\langle x\rangle\). For each nonzero coset \(z+\langle x\rangle\) use the weight \(h(z)+h(z+x)\). These weights have sum \(-h(x)\), and their sum of squares is at most \(2R^2\). With \(p'=(m/2-1)/(N/2-1)\le p\), the conditional mean is \((1-p')h(x)=(1-p')a\langle h,u_x\rangle\). Its factor is between \(1/(2\sqrt2)\) and 1. For inclusion sums of a uniform linear subspace and arbitrary real point weights \(g\), the variance is

\[
(P-P_2)\left(\sum g^2-\frac{(\sum g)^2}{L}\right)\le P\sum g^2
\tag{10}
\]

where \(L\) is the number of points, \(P\) is point-inclusion probability, and \(P_2\) the two-distinct-point inclusion probability. This follows by expansion since \(LP\) points are always selected and \(LP+(L^2-L)P_2=(LP)^2\). Applying (10) to the quotient gives conditional variance at most \(2pR^2\).

For \(A=v_y\), condition on \(S\subset y^\perp\). The conditional sampling is uniform over \(k\)-subspaces in that hyperplane, with point-inclusion probability \(p''\), where \(2p\le p''\le3p\). The sum of \(h\) on that hyperplane is \(\widehat h(y)/2\), with \(\widehat h(y)=\sum_z h(z)\chi_y(z)\), because \(h\) has sum zero. Therefore the conditional mean is \(p''b\langle h,v_y\rangle/2\). The factor is at least \(p\sqrt{N/2}\ge m/(2\sqrt{2N})\), and at most \(3p\sqrt N/2\le3/(2\sqrt2)<2\). For \(d\le14\), the lower bound is at least \(2^{-9}\), as required. The variance bound follows from (10) in the hyperplane, because the restricted sum of squares is at most \(R^2\). This proves (9) and all claimed atom properties.

## 4. Fourth moment under diffuse correlations

**Lemma.** If \(h\in\mathcal H\) satisfies \(|\langle h,A\rangle|\le\delta R\) for every chosen atom \(A\), then

\[
\mathbb E Z_h^4\le 2\delta^2 p R^4.
\tag{11}
\]

We prove the exact fourth moment identity, including the binary dependencies that are absent in ordinary sampling of fixed size from a set.

Let

\[
s_4=\sum_x h(x)^4,\quad
B=\sum_{x,y}h(x)^2h(y)h(x+y),\quad
Q=\sum_{x,y,z}h(x)h(y)h(z)h(x+y+z).
\]

All sums over vectors allow zero with \(h(0)=0\). The Cauchy–Schwarz inequality gives \(|B|\le R^4\): for each \(x\), \(|\sum_y h(y)h(x+y)|\le R^2\). Character orthogonality and Parseval give

\[
Q=N^{-1}\sum_y\widehat h(y)^4\ge0,\qquad
\sum_y\widehat h(y)^2=NR^2.
\tag{12}
\]

For completeness, let \(U_j\) denote the sum of \(h(x_1)h(x_2)h(x_3)h(x_4)\) over ordered four-tuples of nonzero vectors whose span has dimension \(j\). We claim

\[
\begin{aligned}
U_1&=s_4,\\
U_2&=-7s_4+3R^4+6B,\\
U_3&=14s_4-9R^4-18B+Q,\\
U_4&=-8s_4+6R^4+12B-Q.
\end{aligned}
\tag{13}
\]

Here is a direct verification. A rank-one tuple consists of four equal vectors. For rank two, multiplicities \(3+1\) contribute \(4\sum_{x\ne y}h(x)^3h(y)=-4s_4\), and multiplicities \(2+2\) contribute \(3(R^4-s_4)\). The remaining type has three distinct nonzero vectors in a two-dimensional span, hence the distinct vectors can be written \(x,y,x+y\) with \(x\) repeated. It contributes \(6B\), with the factor 6 accounting for ordering the two singleton positions and the choice of positions for the repeated vector. This proves the second identity.

Rank-three tuples with one repeated vector have three linearly independent distinct vectors. Before imposing independence, the contribution over three distinct vectors \(x,y,z\) with \(x\) repeated is

\[
6\sum_x h(x)^2
 \left(\left(\sum_{y\ne x}h(y)\right)^2-\sum_{y\ne x}h(y)^2\right)
=12s_4-6R^4.
\]

Subtract the dependent-triple contribution \(6B\). A rank-three tuple of four distinct nonzero vectors has a unique nonzero linear relation, either a triple summing to zero or all four summing to zero. For a triple with fourth vector outside its two-dimensional span, summing the fourth weight gives minus the sum of the three triple weights. There are four choices for the position of the outside vector and three symmetric contributions from the sum of the triple weights, giving \(-12B\). For the four-term relation, the sum is \(Q\) less its repeated-vector contributions. These are \(s_4\) from four equal vectors and \(3(R^4-s_4)\) from two pairs. Thus the four-distinct-vector contribution of this type is \(Q-3R^4+2s_4\). Adding the three rank-three types proves the third identity. Finally \(\sum_{j=1}^4 U_j=(\sum_xh(x))^4=0\), proving the fourth.

As a tuple of rank \(j\) belongs to \(S\) with probability \(p_j\),

\[
\begin{aligned}
\mathbb E Z_h^4
={}&(p-7p_2+14p_3-8p_4)s_4\\
 &+(3p_2-9p_3+6p_4)R^4\\
 &+(6p_2-18p_3+12p_4)B+(p_3-p_4)Q\\
\le{}& p s_4+45p^2R^4+p^3Q .
\end{aligned}
\tag{14}
\]

In the inequality, \(p_3\le p p_2\le p_2/2\) bounds the first coefficient by \(p\); the second coefficient is at most \(9p^2\), and the absolute third coefficient is at most \(36p^2\). We used \(Q\ge0\), \(p_3\le p^3\), and the estimate for \(|B|\).

Under diffuse correlations, \(h(x)=a\langle h,u_x\rangle\), so \(s_4\le\delta^2 R^4\). If \(d\le14\), Fourier atoms are used and \(|\widehat h(y)|\le b\delta R\le\sqrt N\delta R\) for \(y\ne0\); the remaining coefficient \(\widehat h(0)=0\). By (12), \(Q\le N\delta^2R^4\). In this case \(p^3Q\le \delta^2 pR^4/2\) because \(Np^2<2^{-d}\le1/2\).

If \(d\ge15\), the Fourier atoms are not used. The same Parseval identity and the trivial bound \(|\widehat h(y)|\le\sqrt N R\) give \(Q\le NR^4\), so \(p^3Q<2^{-15}pR^4<\delta^2pR^4/2\). Thus in both regimes (14) and \(p\le\delta^2/90\) from (5) prove (11).

A consequence of (3), (11), and Hölder's inequality is

\[
\mathbb E (Z_h)_+=\tfrac12\mathbb E |Z_h|
\ \ge\ \frac12\frac{(\mathbb E Z_h^2)^{3/2}}{(\mathbb E Z_h^4)^{1/2}}
\ \ge\ \frac{pR}{8\delta}
\qquad (R>0).
\tag{15}
\]

The first equality uses \(\mathbb E Z_h=0\); the interpolation inequality follows, for example, by applying Hölder to \(|Z_h|^{2/3}|Z_h|^{4/3}\). No independence of the point indicators beyond the rank computation is assumed.

## 5. The old disjoint-subspace averaging input

We need the following consequence of the partial-spread argument of Chowdhury, Sarkis and Shahriari [2, Lemmas 4.1–4.5, especially (4.50) in arXiv v3], restated for \(2k<n<3k\) by Ihringer [4, Lemma 5.1]. The estimate is old; retaining its exact value rather than the coarser displayed \(1-2/q\) factor is useful over \(\mathbb F_2\).

**Lemma.** If \(T_0\) is a \(k\)-subspace with \(f(T_0)<0\), then there are at least

\[
2^{(n-k)(k-1)}
\ \ge\ \frac9{32}\genfrac{[}{]}{0pt}{}{n-1}{k-1}_2
\tag{16}
\]

nonnegative \(k\)-subspaces disjoint from \(T_0\) (intersection equal to the zero subspace).

Here is the specialized proof. If a proper subspace \(U\) has negative sum and \(\dim U\le n-2\), summing the weights of all one-dimensional extensions of \(U\) counts the points outside \(U\) once and the points in \(U\) exactly \(2^{n-\dim U}-1\) times. Because the total point weight is zero, the result is \((2^{n-\dim U}-2)f(U)<0\). Hence at least one extension is negative. Starting at \(T_0\), extend to a negative subspace \(U\) of dimension \(n-k=k+d\).

Write \(V=U\oplus W\) with \(\dim W=k\). Identify \(U\) with the additive vector space of the field \(F=\mathbb F_{2^{n-k}}\) and embed \(W\) linearly into \(F\) (as \(n-k\ge k\)); write that embedding as \(\iota\). The graphs of the maps \(w\mapsto t\iota(w)\), for all \(t\in F\), are \(2^{n-k}\) mutually point-disjoint \(k\)-subspaces covering \(V\setminus U\). Indeed for \(w\ne0\) the ratio of the \(U\)-coordinate to \(\iota(w)\) uniquely specifies \(t\). Every such partition of \(V\setminus U\) has at least one positive member, since the total weight outside \(U\) is \(-f(U)>0\).

All \(k\)-subspaces disjoint from \(U\) are graphs of linear maps \(W\to U\), and there are \(2^{(n-k)k}\) of them. Translating the above maps by a uniformly random linear map \(L:W\to U\) gives a partition of \(V\setminus U\) of the same type, and each of its members is uniformly distributed among these graph subspaces. Averaging the number of nonnegative members shows that at least \(2^{(n-k)k}/2^{n-k}=2^{(n-k)(k-1)}\) graph subspaces are nonnegative. This is the specialized instance of the old partial-spread bound. They are disjoint from \(T_0\) as well.

For the second inequality in (16), the Gaussian product formula gives

\[
\frac{2^{(n-k)(k-1)}}{\genfrac{[}{]}{0pt}{}{n-1}{k-1}_2}
=\prod_{i=1}^{k-1}\frac{1-2^{-i}}{1-2^{-(n-k+i)}}
\ \ge\ \prod_{i=1}^{k-1}(1-2^{-i})
\ \ge\ (1-\tfrac12)(1-\tfrac14)
 \left(1-\sum_{i=3}^{\infty}2^{-i}\right)
=\frac9{32}.
\]

The product bound uses \(\prod_i(1-t_i)\ge1-\sum_i t_i\) for finitely many \(0\le t_i\le1\). This proves (16).

## 6. Greedy extraction of negative atoms

We now prove the theorem. If \(f=0\), every \(k\)-subspace is nonnegative and the inequality is strict since \(p<1\). Otherwise scale by a positive constant so that \(\|f\|_2=1\), and assume

\[
\Pr(Z_f\ge0)\le p.
\tag{17}
\]

We will show that the nonnegative family is a full point-star.

Begin with \(h=f\) and an empty list of extracted atoms, maintaining the identity

\[
f=h+\sum_{i=1}^t \alpha_i A_i,\qquad
A_i\in\mathcal A,\quad \alpha_i<0.
\tag{18}
\]

At every step, stop if \(R=\|h\|_2\le\eta\sqrt p\) (the small-residual case). Otherwise, if all chosen-atom correlations satisfy \(|\langle h,A\rangle|\le\delta R\), stop in the diffuse case. If not, select an atom \(A\) with \(|\langle h,A\rangle|>\delta R\). A positive correlation ends the extraction in the positive-atom case. For a negative correlation \(\alpha=\langle h,A\rangle<-\delta R\), append \(A,\alpha\) and replace \(h\) by \(h-\alpha A\). This is an orthogonal projection giving

\[
\|h-\alpha A\|_2^2=R^2-\alpha^2\le(1-\delta^2)R^2.
\]

After at most \(T\) negative extractions, the resulting norm satisfies \(R^2\le e^{-\delta^2 T}=e^{-(2k+20)}<\eta^2p\). For the last inequality, \(e>5/2\) and \((5/4)^4>2\) imply \(e^{2k+20}>2^{2k+21}\); hence \(e^{-(2k+20)}<2^{-2k-21}\le10^{-6}2^{-2k-1}\le\eta^2p\). The procedure therefore ends in one of the three specified cases with \(t\le T\). Each coefficient \(|\alpha_i|\le1\), since the residual norms never exceed 1.

At termination write \(D=\bigcup_{i=1}^t E_{A_i}\). Equations (6)–(7) and the off-event signs imply

\[
\Pr(D)\le CTp,\qquad Z_f\ge Z_h
\quad\text{on }D^c.
\tag{19}
\]

Repeated extractions of the same atom are allowed. We need a bound on its correlation with the final residual. After the latest extraction of \(A_i\) the residual was orthogonal to it. Every subsequent extracted atom is different from \(A_i\) by the choice of the latest extraction. Using (8) and \(|\alpha_j|\le1\) gives

\[
|\langle h,A_i\rangle|\le\mu Tp
\qquad (1\le i\le t).
\tag{20}
\]

There is no assumption about orthogonality of the distinct atoms or independence of their events.

### 6.1. Small residual

Here \(R\le\eta\sqrt p\). There must have been at least one negative extraction, because \(\|f\|_2=1>\eta\sqrt p\). The first such coefficient has magnitude greater than \(\delta\). Thus (18) and the off-event signs give \(Z_f\ge Z_h+\delta p\) on \(D^c\). By (3) and Chebyshev's inequality,

\[
\Pr(Z_h<-\delta p/2)\le
\frac{4pR^2}{\delta^2p^2}
\le\frac{4\eta^2}{\delta^2}=\frac1{25}.
\]

Consequently \(\Pr(Z_f>0)\ge1-1/25-CTp>p\), by (5). This contradicts (17).

### 6.2. Diffuse residual

Here \(R>\eta\sqrt p\), so \(R>0\), and (15) holds. The contribution from the bad events in (19) can be bounded using the conditional estimates, even though the extraction was adaptive with respect to the weight vector.

From (9) and (20),

\[
\begin{aligned}
\mathbb E[Z_h^2\mathbf 1_D]
&\le \sum_{i=1}^t\Pr(E_{A_i})\,
   \mathbb E[Z_h^2\mid E_{A_i}]\\
&\le CTp\bigl(3pR^2+4\mu^2T^2p^2\bigr).
\end{aligned}
\]

By Cauchy–Schwarz and (19) it follows that

\[
\begin{aligned}
\mathbb E[|Z_h|\mathbf 1_D]
&\le\sqrt{\Pr(D)\,\mathbb E[Z_h^2\mathbf 1_D]}\\
&\le pR\sqrt{3C^2 T^2 p+
                4C^2\mu^2 T^4p^2/R^2}\\
&\le pR\sqrt{3C^2 T^2 p+
                4C^2\mu^2T^4p/\eta^2}<pR,
\end{aligned}
\tag{21}
\]

where last step is (5). The diffuse positive-part expectation outside \(D\) is therefore

\[
\mathbb E[(Z_h)_+\mathbf 1_{D^c}]
>\left(\frac{1}{8\delta}-1\right)pR>pR .
\]

One more application of Cauchy–Schwarz and (3) gives

\[
\mathbb E[(Z_h)_+\mathbf 1_{D^c}]
\le \sqrt{\Pr(Z_h>0,\ D^c)\,\mathbb E Z_h^2}
\le R\sqrt{p\,\Pr(Z_h>0,\ D^c)} .
\]

Hence \(\Pr(Z_h>0,\ D^c)>p\). By (19) this again contradicts (17).

### 6.3. Positive atom

In the remaining case \(R>\eta\sqrt p\) and there is a chosen atom \(A\) with \(\langle h,A\rangle>\delta R\). It cannot be any of the previously extracted atoms, because by (5) and (20)

\[
\mu Tp<\delta\eta\sqrt p<\delta R.
\]

Conditioning on \(E_A\), (9) gives conditional mean greater than \(2^{-9}\delta R\) and conditional variance at most \(3pR^2\). Therefore

\[
\Pr(Z_h\le0\mid E_A)\le3\cdot2^{18}p/\delta^2.
\]

The event \(D\) conditionally on \(E_A\) has probability at most \(C^2Tp\) by (7), since all previously extracted atoms differ from \(A\) and \(\Pr(E_A)\ge p\). Combining these inequalities using (5) gives

\[
\Pr(Z_h>0,\ D^c\mid E_A)>3/4.
\]

By (19), more than three quarters of the \(k\)-subspaces in \(E_A\) are positive for the original weight \(f\).

If \(A=v_y\) is a hyperplane atom, then \(r=\Pr(E_A)\ge2p\). This yields \(\Pr(Z_f>0)>3r/4>p\), contrary to (17).

Thus \(A=u_x\) is a point atom. More than \(3/4\) of the point-star at \(x\) is positive. If there were a negative \(k\)-subspace \(T_0\) containing \(x\), (16) would yield at least \(9/32\) of a point-star's cardinality in additional nonnegative \(k\)-subspaces disjoint from \(T_0\), none of them containing \(x\). The total nonnegative count would be greater than

\[
\left(\frac34+\frac9{32}\right)\genfrac{[}{]}{0pt}{}{n-1}{k-1}_2
=\frac{33}{32}\genfrac{[}{]}{0pt}{}{n-1}{k-1}_2,
\]

contradicting (17). So every \(k\)-subspace containing \(x\) is nonnegative. These already have cardinality exactly the bound in (1). The assumption (17) forces the nonnegative family to consist of that star alone.

This completes the proof in \(2k<n<3k\). Together with [2, Theorem 1.3], it proves the theorem as stated. Conversely, a nonnegative family which is a point-star has exactly the claimed number of members. For attainability, fix \(x\ne0\), give it weight \(N-2\) and give every other point weight \(-1\). The total is zero. The subspace weights are \(N-m>0\) if \(x\in S\) and \(-(m-1)<0\) otherwise, so the nonnegative family is exactly that star.

## 7. What the finite regression checks

The companion **verify.py** uses only standard Python with exact integer and rational arithmetic. It checks the ordered rank-one through rank-four identities (13), including independent enumeration of tuples and exact character sums, on several small binary spaces and test weight vectors. It independently enumerates small Grassmannians by reduced row echelon forms to test the sampling moments, point and hyperplane conditional means and variances, and the two atom identities. It checks the graph partition construction in small fields and the exact numerical bounds sufficient at the start of the interval \(k\ge256\). This finite regression does not search or enumerate arbitrary real weights and is not a proof of the theorem or a verification for all \(k<256\). The universal parameter estimates and the proof above are the reason the theorem holds.

Run with Python 3, for example:

```text
python -I -B verify.py
```

The recorded output is **verification.txt**. **note.tex** is an exact conversion of this Markdown source using Pandoc 3.1.11.1 with `pandoc -f markdown+tex_math_single_backslash -t latex --standalone proof.md -o note.tex`.

## References

1. N. Manickam and N. M. Singhi, *First distribution invariants and EKR theorems*, Journal of Combinatorial Theory, Series A **48** (1988), 91–103. [DOI 10.1016/0097-3165(88)90077-5](https://doi.org/10.1016/0097-3165(88)90077-5). The historical conjecture and \(k\mid n\) result are restated in [2, §1] and [4, §1]; the original publication's bibliographic record and abstract were available, not its full body in our search.

2. A. Chowdhury, G. Sarkis and S. Shahriari, *The Manickam–Miklós–Singhi conjectures for sets and vector spaces*, Journal of Combinatorial Theory, Series A **128** (2014), 84–103. [DOI 10.1016/j.jcta.2014.07.004](https://doi.org/10.1016/j.jcta.2014.07.004); [arXiv:1309.2212v3](https://arxiv.org/abs/1309.2212v3). Theorem 1.3 and the negative-extension/partial-spread arguments in §4, especially Lemmas 4.1–4.5 and (4.50) of the author preprint.

3. H. Huang and B. Sudakov, *The minimum number of nonnegative edges in hypergraphs*, Electronic Journal of Combinatorics **21**(3) (2014), P3.7. [DOI 10.37236/4402](https://doi.org/10.37236/4402); [arXiv:1309.2549](https://arxiv.org/abs/1309.2549). Theorem 1.4, the proof of the vector-space Conjecture 1.3, and the remark following it.

4. F. Ihringer, *A note on the Manickam–Miklós–Singhi conjecture for vector spaces*, European Journal of Combinatorics **52** (2016), 27–39 (online 2015). [DOI 10.1016/j.ejc.2015.08.004](https://doi.org/10.1016/j.ejc.2015.08.004); [arXiv:1405.0909v3](https://arxiv.org/abs/1405.0909v3). Theorem 1.3, Corollary 1.4, Table 2, Lemma 5.1, and the explicit conjectural assertion §8(c), p. 15 of v3. The author preprint, not the journal's paywalled full text, supplied the actual mathematical wording consulted.

5. A. Beutelspacher, *On t-covers in finite projective spaces*, Journal of Geometry **12** (1979), 10–16. Historical source for the partial-spread construction, cited and reproduced in [2, Lemmas 4.2 and 4.3]. We use only the elementary specialized construction proved in §5 above.
