---
title: "Three regimes of the central four-distance problem in the binary cube"
author: "Independent research note (AI-assisted mathematical work)"
date: "2027-01-02"
---

## Abstract

Djaljapayan, Huang and Yu ask in Question 7.3 of arXiv:2611.09675v1 whether the conjectured parity-size bound holds uniformly for large binary codes with a central distance sum. We prove three parts of their four-distance case. Write $N=n+1$, let $\beta_i=N-2d_i$, and put $C=12N-16-\sum_i\beta_i^2$. For four distinct even distances of sum $2N$, the upper bound $1+\binom n2+\binom n4$ holds when $C>24$ and $n\ge48$. A compatible-map refinement of their linear algebra gives this result. A reflected annihilator supplies a complementary explicit region when $-4N\le C\le24$. Finally, for symmetric centered roots, the upper bound holds for all sufficiently large $n$ when $C\ge-4N$. The last assertion uses a classical integrality condition and Siegel's theorem and has a non-effective threshold. These are partial answers to Question 7.3, not a resolution of that question or of the general maximum-size conjecture.

## 1. Problem and results

For $x,y\in\{-1,1\}^n$ let $d(x,y)$ count the coordinates where they differ. Thus


$$
d(x,y)=\frac{n-\langle x,y\rangle}{2}.
$$


Throughout we assume that $\mathcal F\subseteq\{-1,1\}^n$, and the allowed distances between distinct elements of $\mathcal F$ belong to a prescribed set


$$
0<d_1<d_2<d_3<d_4\le n,\qquad
d_i\equiv0\pmod2,\qquad
\sum_{i=1}^4 d_i=2(n+1).
\qquad (1)
$$


We do not require that all four distances actually occur. Write


$$
N=n+1,\qquad \beta_i=N-2d_i,\qquad
S_2=\sum_i\beta_i^2,\qquad E=e_3(\beta_1,\ldots,\beta_4),
$$



$$
A=3N^2-2N-\frac{N S_2}{2}+e_4(\beta_1,\ldots,\beta_4),\qquad
C=12N-16-S_2,\qquad
M(n)=1+\binom n2+\binom n4.
$$


Here $e_j$ denotes the elementary symmetric polynomial of degree $j$. In particular $\sum_i\beta_i=0$. Each $\beta_i\equiv N\pmod4$, and $|\beta_i|<N$.

**Theorem 1 (the positive second coefficient).** Under (1), if $n\ge48$ and $C>24$, then $|\mathcal F|\le M(n)$.

**Theorem 2 (a reflected-kernel region).** Under (1), if $N\ge1000$ and


$$
-4N\le C\le24,\qquad E^2\le N^3,\qquad
A^2+\binom N2 C^2-NE^2\ge N^4,
$$


then $|\mathcal F|<M(n)$.

**Theorem 3 (symmetric centered roots).** There exists an integer $n_0$ such that under (1), if $n\ge n_0$, $E=0$, and $C\ge-4N$, then $|\mathcal F|\le M(n)$.

The threshold in Theorem 3 is uniform over the specified distance sets, but our proof does not supply an effective value for it. Because the sum of the $\beta_i$ is zero, $E=0$ is equivalent to invariance of the root set under negation: the roots are distinct and then have the form $\{-v,-u,u,v\}$, with $0<u<v$.

## 2. Kernels and coefficient conventions

For a set of coordinates $T$ put $\chi_T(x)=\prod_{j\in T}x_j$. For a cube of dimension $m$, and $z\in\{-1,1\}^m$, with $s=\sum_j z_j$, write


$$
K_k^{(m)}(s)=\sum_{|T|=k}\chi_T(z).
$$


These are the usual binary Krawtchouk polynomials expressed in the inner-product variable rather than the distance variable. In particular $K_k^{(m)}(m)=\binom mk$. The coefficients of a polynomial in this basis are its symmetric Walsh coefficients. We use the convention $\binom ab=0$ for $b$ outside $0,\ldots,a$ when $a\ge0$. Indices on a coefficient sequence outside its range are also zero.

An elementary product rule will be useful. If $f=\sum_k h_k K_k^{(m)}$ and $g=\sum_k q_k K_k^{(m)}$, the coefficient of $K_k^{(m)}$ in $fg$ is


$$
\sum_{j=0}^k\sum_{\ell=0}^{m-k}
\binom kj\binom{m-k}{\ell}
h_{j+\ell}q_{k-j+\ell}.
\qquad (2)
$$


Indeed, fix the symmetric difference of two sets to be a set of size $k$. The first set meets the difference in $j$ coordinates and has $\ell$ coordinates outside it. These choices determine the second set, giving the formula. In particular multiplication by $s=K_1^{(m)}(s)$ changes coefficient $h_k$ to


$$
(m-k)h_{k+1}+k h_{k-1}.
\qquad (3)
$$


Suppose a polynomial kernel $f(\langle x,y\rangle)$ on a code $\mathcal X$ in the $m$-cube vanishes for distinct $x,y\in\mathcal X$ and $f(m)=\lambda>0$. For $v_T=(\chi_T(x))_{x\in\mathcal X}$, its matrix is


$$
\lambda I=\sum_T h_{|T|}v_Tv_T^{\mathsf T}.
\qquad (4)
$$


Hence $|\mathcal X|\le\sum_{k:h_k>0}\binom mk$ by the elementary inertia argument: a vector orthogonal to all positive-coefficient columns would give a nonpositive quadratic form on the right of (4), and must be zero. When all $h_k\ge0$ and $h_0>0$, summing all entries of (4) gives the ratio or linear-programming bound


$$
|\mathcal X|\le\frac{f(m)}{h_0}.
\qquad (5)
$$


These are classical tools; see [1, Lemmas 2.1–2.2], [3, Section 2].

On the original $n$-cube we use the quartic


$$
p(t)=\prod_{i=1}^4(t-\beta_i+1).
$$


It vanishes at all allowed inner products between distinct codewords, and $p(n)=16\prod_i d_i>0$. Its Walsh coefficients, in order of degrees $0,\ldots,4$, are


$$
(c_0,c_1,c_2,c_3,c_4)=(A-E,\ C-E,\ C,\ 24,\ 24).
\qquad (6)
$$


To see this, one can expand the powers of $t$ by (3). Equivalently, append a fixed coordinate 1 to every word to get a code $\mathcal X$ in the $N$-cube of the same cardinality. On this cube the annihilator is


$$
P(s)=\prod_i(s-\beta_i)
=s^4-\frac{S_2}{2}s^2-Es+e_4(\beta),
$$


whose Walsh coefficients are


$$
(h_0,h_1,h_2,h_3,h_4)=(A,-E,C,0,24).
\qquad (7)
$$


Restricting the last coordinate to 1 adds the coefficient in degree $k+1$ to that in degree $k$, which gives (6). We will also use


$$
0<P(N)\le N^4,\qquad 0<P(-N)\le N^4.
\qquad (8)
$$


Both inequalities follow from the arithmetic-geometric mean inequality, since the four numbers $N\pm\beta_i$ are positive and sum to $4N$.

The equality $c_3=c_4=24$ is the central obstruction to the simple coordinate-pairing argument in [1, Section 7]. If one multiplies by $1-\tau x_i y_i$, where $\tau<1$ is close to 1, both coefficients in a pair of equal positive coefficients remain positive. The proof below does not assume this obstruction away.

## 3. Proof of Theorem 1

Use (4) on the original cube for the polynomial $p$. For brevity in this section only, put


$$
a=c_0,\qquad b=c_1,\qquad D=24,\qquad \lambda=p(n).
$$


The coefficient sequence is $a,b,C,D,D$. Since all $\beta_i\equiv N\pmod4$, the sum $S_2$ is congruent to 4 modulo 8 if $N$ is odd and to 0 modulo 8 if $N$ is even. In either case $C=12N-16-S_2$ is divisible by 8. In the present regime $C\ge32$.

### 3.1 The two kernels of the even evaluation matrix

Let $\mathcal H=\mathbb R^{1+\binom n2+\binom n4}$, indexed by subsets of size $0,2,4$. Define $O:\mathcal H\longrightarrow\mathbb R^{\mathcal F}$ by $Oe_T=v_T$. Write


$$
U=\ker O^{\mathsf T},\qquad V=\ker O,\qquad
a_T(u)=\langle u,v_T\rangle.
$$


The use of $a_T$ with a subset subscript always denotes these moments, not the scalar coefficient $a=c_0$. Row and column rank give


$$
|\mathcal F|-M(n)=\dim U-\dim V.
\qquad (9)
$$


For $u\in U$ define $W_k(u)=\sum_{|T|=k}a_T(u)^2$. We have $W_0=W_2=W_4=0$, and (4) implies


$$
\lambda\|u\|^2=bW_1+DW_3.
\qquad (10)
$$


Let $X_i$ be the diagonal operator on $\mathbb R^{\mathcal F}$ with diagonal entries $x_i$. Apply (4) to each $X_i u$ and sum over the $n$ coordinates. The identity $a_T(X_i u)=a_{T\triangle\{i\}}(u)$ and (10) give


$$
5D W_5=(n b-a-(n-1)C)W_1+3(D-C)W_3.
\qquad (11)
$$


For clarity, before subtracting from the left side the three nonzero possible contributions on the right are $(a+(n-1)C)W_1$, $(3C+(n-3)D)W_3$, and $5D W_5$. This verifies (11).

Since $C>D$, (11) with $W_1=0$ forces $W_3=W_5=0$. Equation (10) then gives $u=0$. Consequently the map


$$
u\longmapsto (a_{\{i\}}(u))_{i=1}^n
\qquad (12)
$$


is injective on $U$.

We first dispose of the case $a=b$. If $b<C$, the two coefficients on the right of (11) are negative, and (10) implies $U=0$. If $b\ge C$, all coefficients of $p$ are positive. The ratio bound (5) and $C\ge32$ give


$$
|\mathcal F|\le
1+n+\binom n2+\frac34\left(\binom n3+\binom n4\right)
<M(n)
$$


for $n\ge48$, since $4n+3\binom n3<\binom n4$ in that range. Thus we may assume $\delta=b-a\ne0$.

### 3.2 Compatible maps

The construction follows the compatible-map approach introduced for the three-distance case in [1, Section 6], but uses a different dimension argument in the coefficient regime here. Put


$$
\kappa=b-C,\qquad h=\frac{b-D}{D-C}.
$$


For $u\in U$, define $T_i(u)\in\mathcal H$, for $i\in[n]$, by its even-subset coordinates


$$
(T_i(u))_T=(c_{|T\triangle\{i\}|}-c_{|T|})a_{T\triangle\{i\}}(u).
\qquad (13)
$$


These maps take values in $V$. In fact multiply the expansion (4) applied to $u$ by $X_i$; also apply (4) to $X_i u$ itself and subtract. Only even degrees $0,2,4$ occur in this difference: the odd moments of $u$ in (10) become even degrees after the coordinate flip, while the moments of $X_i u$ in odd degrees up to 3 vanish because $u\in U$. Equality of the two expressions for $\lambda X_i u$ is precisely $OT_i(u)=0$. The degree 5 moment on the right of (13), when it occurs, uses the zero coefficient $c_5=0$.

Write a vector in $\mathcal H$ as $(s,q,r)$, consisting of the scalar, pair and quadruple coordinates. Equip $\mathcal H$ with the symmetric bilinear form $g$ having constant diagonal weights on those three blocks:


$$
g((s,q,r),(s',q',r'))=
w_0ss'+\frac{\langle q,q'\rangle}{D-C}
-\frac{\langle r,r'\rangle}{D},
\qquad
w_0=\frac1\delta+\frac{h\kappa}{\delta^2}.
\qquad (14)
$$


This form need not be nondegenerate on $V$. For $v=(s,q,r)\in V$, multiply $Ov=0$ pointwise by $x_i u_x$ and sum over $x$. Subtract the resulting zero expression from $g(T_i(u),v)$. The result is


$$
\begin{split}
g(T_i(u),v)={}&(w_0\delta-1)s\,a_{\{i\}}(u)
+h\sum_{j\ne i} q_{\{i,j\}}a_{\{j\}}(u)\\
&-\sum_{\substack{|T|=4\\i\in T}}r_T a_{T\setminus\{i\}}(u).
\end{split}
\qquad (15)
$$


For example, the coefficient of a pair containing $i$ before subtraction is $(b-C)/(D-C)$, so its residual coefficient is $h$. Pairs avoiding $i$ and quadruples avoiding $i$ cancel completely. The quadruples containing $i$ have zero coefficient before subtraction because $c_3=c_4$.

We claim the compatibility relation


$$
g(T_i(u),T_j(u'))=g(T_j(u),T_i(u'))
\qquad (u,u'\in U).
\qquad (16)
$$


For distinct $i,j$, insert $v=T_j(u')$ in (15). A pair $\{i,\ell\}$ with $\ell\ne j$ contributes a multiple of $a_{\{\ell\}}(u)a_{\{i,j,\ell\}}(u')$, invariant under exchange of $i,j$. A quadruple containing both $i,j$ contributes zero, and the remaining quadruples contribute a sum indexed by triples avoiding both coordinates, also invariant under that exchange. The only terms left are


$$
(w_0\delta-1)\delta\,a_{\{i\}}(u)a_{\{j\}}(u')
+h\kappa\,a_{\{j\}}(u)a_{\{i\}}(u').
$$


Their two coefficients are equal by the choice of $w_0$. This proves (16), including the immediate case $i=j$.

### 3.3 Reduction to a totally isotropic subspace

For each $i$, define $L_i:U\to V^*$ by $L_i(u)(v)=g(T_i(u),v)$. Choose a linear combination $L=\sum_i\eta_i L_i$ of maximum rank $r_0$, and put $T=\sum_i\eta_i T_i$. Set


$$
K=\ker L,\qquad W=\operatorname{span}\{T_i(u):u\in K,\ i\in[n]\}\subseteq V.
$$


For $z\in U$ and $u\in K$, (16) gives


$$
L(z)(T_i(u))=g(T(z),T_i(u))
=g(T_i(z),T(u))=L(u)(T_i(z))=0.
$$


Therefore the rank-$r_0$ space $\operatorname{im}L\subseteq V^*$ annihilates $W$, so $\dim W\le\dim V-r_0$.

Also $L_i(K)\subseteq\operatorname{im}L$ for every $i$. Otherwise choose bases in which $L$ has an invertible upper-left $r_0$-square block and zeros elsewhere. A nonzero entry of $L_i$ in the block from $\ker L$ to the quotient by $\operatorname{im}L$ gives a nonzero linear term in a corresponding $(r_0+1)$-minor of $L+tL_i$. For small nonzero real $t$ this contradicts the maximum rank. It follows that $g(T_i(u),T_j(u'))=L_i(u)(T_j(u'))=0$ for $u,u'\in K$. Thus $W$ is totally isotropic, i.e. $g(w,w')=0$ for all $w,w'\in W$.

It remains to prove $\dim K\le\dim W$, because then


$$
\dim U=r_0+\dim K\le r_0+\dim W\le\dim V.
$$


This deduction, including its use of $V^*$, does not require nondegeneracy of $g$ on $V$.

### 3.4 Dimension comparison peculiar to this regime

Both nonscalar weights in (14) are strictly negative, since $C>D>0$. Hence a vector of the totally isotropic $W$ with scalar coordinate zero must be zero. The projection to its scalar coordinate is injective and $\dim W\le1$.

If $W=0$, the scalar coordinate of $T_i(u)$ is $\delta a_{\{i\}}(u)$, so (12) gives $K=0$. Otherwise let $w=(s,q,r)$ span $W$, with $s\ne0$. For every $u\in K$,


$$
T_i(u)=\gamma a_{\{i\}}(u)w,\qquad \gamma=\delta/s\ne0.
\qquad (17)
$$


If $\kappa\ne0$, take the pair coordinate $\{i,j\}$ in rows $i$ and $j$ of (17). Writing $a_i=a_{\{i\}}(u)$ temporarily, these identities are


$$
\kappa a_j=\gamma a_i q_{\{i,j\}},\qquad
\kappa a_i=\gamma a_j q_{\{i,j\}}.
$$


A nonzero $u$ has a nonzero $a_i$ by (12); the second identity forces every other $a_j\ne0$. The first identity fixes each ratio $a_j/a_i$, independent of $u\in K$. Since the moment map (12) is linear and injective, $\dim K\le1=\dim W$.

If $\kappa=0$, assume for contradiction that $K$ contains a nonzero $u$ and again choose a nonzero $a_i$. For any pair containing an index $j$ with $a_j\ne0$, the $j$-row of (17) forces its coordinate of $q$ to vanish, since the corresponding coefficient in (13) is $\kappa=0$. For a pair $\{j,k\}$ with $a_j=a_k=0$, the $i$-row pair $\{j,k\}$ and the $j$-row pair $\{i,k\}$ in (13) both equal $(D-C)a_{\{i,j,k\}}(u)$. The latter row is zero by (17). The former then gives $q_{\{j,k\}}=0$. Thus $q=0$.

Similarly, for a quadruple $S$ containing an index $j$ with $a_j\ne0$, row $j$ has zero $S$-coordinate in (13), forcing $r_S=0$. If instead all indices of $S$ have $a_j=0$, take $i\notin S$ with $a_i\ne0$ and any $j\in S$. Row $i$ at $S$ and row $j$ at $(S\setminus\{j\})\cup\{i\}$ both equal $-D a_{S\cup\{i\}}(u)$. The latter row is zero, forcing $r_S=0$. Thus $r=0$.

Now $w=(s,0,0)$ with $s\ne0$, and $w_0=1/\delta\ne0$ because $\kappa=0$. This is not isotropic, a contradiction. So $K=0$ in this last case. In all cases $\dim K\le\dim W$, and the dimension comparison and (9) prove Theorem 1.

## 4. Proof of Theorem 2

Work in the $N$-cube, after appending the fixed coordinate, and use the even product


$$
R(s)=P(s)P(-s).
$$


It is still an annihilator for all distinct codewords, and its diagonal is positive by (8). Denote its Walsh coefficients by $g_k$. Using (2) on the coefficient sequences $(A,-E,C,0,24)$ and $(A,E,C,0,24)$ gives


$$
\begin{split}
g_0={}&A^2+\binom N2 C^2+576\binom N4-NE^2,\\
g_2={}&2AC+2(N-2)C^2+24(N-2)(N-3)C\\
&+192(N-2)(N-3)(N-4)-2E^2,\\
g_4={}&48A+6C^2+192(N-4)C+1728(N-4)(N-5),\\
g_6={}&720(C+16(N-6)),\\
g_8={}&40320,
\end{split}
\qquad (18)
$$


and all odd coefficients are zero.

First we bound $A$. For any four real numbers of sum zero, with squared sum $S_2$,


$$
-\frac{S_2^2}{48}\le e_4(\beta)\le\frac{S_2^2}{16}.
\qquad (19)
$$


The upper bound follows from AM–GM applied to the four squared magnitudes. For the lower bound only the case of a negative product matters. After changing all signs if necessary, one number is negative and the other three are positive. Let $t$ be the absolute value of that single negative number. The others sum to $t$, so their product is at most $t^3/27$ and $S_2\ge4t^2/3$. The absolute value of the product is at most $t^4/27\le S_2^2/48$.

The lower limit $C\ge-4N$ implies $S_2\le16N$. Inserting (19) in the definition of $A$ gives $|A|\le11N^2$ for $N\ge1000$. For the upper bound, the function $3N^2-2N-NS_2/2+S_2^2/16$ is convex in $S_2$, hence bounded by the larger endpoint value at 0 and $16N$. The lower bound is at least $-(31/3)N^2-2N$.

All the coefficients in (18) are now nonnegative, and $g_0>0$. For $C\le0$,


$$
g_2\ge192(N-2)(N-3)(N-4)-(88+96+2)N^3>0
$$


when $N\ge1000$; the terms subtracted use $|A|\le11N^2$, $|C|\le4N$, and $E^2\le N^3$. When $0<C\le24$, instead $2AC\ge-528N^2$, and the other $C$-dependent terms are nonnegative. This again gives $g_2>0$. Also


$$
g_4\ge1728(N-4)(N-5)-1296N^2>0,
$$


and $g_6,g_8>0$ directly. These inequalities use only the stated parameter bounds.

By hypothesis and (18),


$$
g_0\ge N^4+576\binom N4
\ge (25-144/N)N^4.
$$


Using (5), (8), and $(N-4)^4/24\le\binom{N-1}{4}$, we get


$$
|\mathcal F|\le\frac{N^8}{g_0}
\le\frac{N^4}{25-144/N}
<\frac{(N-4)^4}{24}
\le M(n).
$$


For the strict inequality, $(25-144/N)(1-4/N)^4\ge(25-144/N)(1-16/N)\ge25-544/N>24$ when $N\ge1000$. This proves the theorem.

## 5. Proof of Theorem 3

We assume $E=0$. Then $P(s)$ is even and the centered roots are $\pm u,\pm v$ with $0<u<v$, as explained in Section 1. Their sum of squares is $2(u^2+v^2)$, and $e_4(\beta)=u^2v^2\ge0$. By Theorem 1 it suffices to treat $-4N\le C\le24$. We divide this interval into two parts.

### 5.1 The range $C\le-1000$

On the appended cube define the even multiplier


$$
Q(s)=-N K_2^{(N)}(s)+24 K_4^{(N)}(s).
$$


For $N\ge1000$ we have $0<Q(N)\le N^4$. The coefficients of $P Q$ are readily obtained from (2):


$$
\begin{split}
g_0={}&576\binom N4-CN\binom N2,\\
g_2={}&-NA-2N(N-2)C+12(N-2)(N-3)(C-N)\\
&+192(N-2)(N-3)(N-4),\\
g_4={}&24A-6NC+96(N-4)(C-N)+1728(N-4)(N-5),\\
g_6={}&360(C-N+32(N-6)),\qquad g_8=40320 .
\end{split}
\qquad (20)
$$


All odd coefficients are zero. By the same $|A|\le11N^2$ consequence of (19), with $-4N\le C\le-1000$, we have


$$
\begin{split}
g_2&\ge192(N-2)(N-3)(N-4)-71N^3>0,\\
g_4&\ge1728(N-4)(N-5)-744N^2>0,\\
g_6&\ge360(27N-192)>0 .
\end{split}
$$


For the constant coefficient,


$$
g_0\ge576\binom N4+1000N\binom N2
=24N^4+356N^3-236N^2-144N
\ge24N^4+355N^3
$$


for $N\ge1000$. Since $P Q$ annihilates distinct codewords, its ratio bound is


$$
|\mathcal F|\le\frac{P(N)Q(N)}{g_0}
\le\frac{N^4}{24+355/N}<\binom{N-1}{4}.
$$


The last comparison uses the product $\prod_{j=1}^4(1-j/N)\ge1-10/N$ and $(24+355/N)(1-10/N)=24+115/N-3550/N^2>24$. This resolves the indicated unbounded negative-coefficient interval by an explicit polynomial.

### 5.2 Bounded $C$ and an elementary escape from the critical constant coefficient

It remains to treat the finite range $-1000\le C\le24$. We will show that only finitely many $N$ in this range can admit a counterexample. In all estimates in the remainder of the proof $C$ is bounded by this fixed range.

Suppose first $|A|\ge(|C|+25)N$. Let $\mu=\operatorname{sgn}(A)N$, and multiply $P(s)$ by $s^2-N+\mu$. Its even coefficients are


$$
\begin{split}
g_0&=N(N-1)C+\mu A,\\
g_2&=2A+(4N-8+\mu)C+24(N-2)(N-3),\\
g_4&=12C+24(8N-32+\mu),\\
g_6&=720.
\end{split}
\qquad (21)
$$


All odd coefficients vanish, because $P$ is even. For verification, $s^2-N=2K_2^{(N)}(s)$, and (21) follows from (2).

By the hypothesis, $g_0\ge25N^2$: if $C<0$, the negative term $N(N-1)C$ is more than compensated by $\mu A=N|A|$, and if $C\ge0$ it is nonnegative. Moreover $S_2=12N-16-C$ and the nonnegative product $u^2v^2$ give $A\ge-3N^2-O(N)$ uniformly for bounded $C$. Consequently $g_2\ge18N^2-O(N)>0$ for sufficiently large $N$, and $g_4>0$ as well. The diagonal of the multiplier is positive and at most $N^2$. The ratio bound gives $|\mathcal F|\le N^4/25<M(n)$ for sufficiently large $N$. Thus a remaining counterexample must satisfy


$$
-1000\le C\le24,\qquad |A|<(|C|+25)N .
\qquad (22)
$$


In particular $|A|=O(N)$ with a uniform absolute constant here.

### 5.3 Integer LRS parameters

We include the needed elementary integrality argument, which is part of the classical Larman–Rogers–Seidel method and its extension by Nozaki and by Musin–Nozaki; see [3, Section 2.4 and Theorem 2.5] and [6]. For any allowed distance $d_i$, form the matrix on the original code with entries


$$
\prod_{j\ne i}\frac{d_j-d(x,y)}{d_j-d_i}.
$$


Its off-diagonal entries are integers: 1 at distance $d_i$ and 0 at other allowed distances. Its diagonal entry is the same rational number in every position. Since the matrix comes from a polynomial of degree 3 in $\langle x,y\rangle$, its rank is at most $\sum_{k=0}^3\binom nk$, by expansion into Walsh columns. This is strictly less than $M(n)$ for sufficiently large $n$. If $|\mathcal F|>M(n)$, the matrix has nonzero kernel. Its rational diagonal entry, up to sign, is then an eigenvalue of its integer off-diagonal matrix, hence a rational algebraic integer and thus an integer. This argument does not rely on each prescribed distance being realized.

In centered-root notation these diagonal entries are


$$
L_\beta=\prod_{\substack{\gamma\in\{-v,-u,u,v\}\\\gamma\ne\beta}}
\frac{N-\gamma}{\beta-\gamma}.
$$


Therefore under the assumed counterexample they are all integers. The sum of the two Lagrange coefficients for the opposite roots $u,-u$ is


$$
L_u+L_{-u}=\frac{N^2-v^2}{u^2-v^2}.
\qquad (23)
$$


This follows directly by adding their common two factors for the roots $\pm v$, or by interpolation of a quadratic vanishing at $\pm v$ and equal to 1 at $\pm u$. Thus, if $\Delta=v^2-u^2>0$, it divides $N^2-v^2$, and also $N^2-u^2$.

### 5.4 Finitely many possible parameters by Siegel's theorem

Put $B_0=8+C/2$, an integer, and $S=u^2+v^2$. Definitions give


$$
S=6N-B_0,\qquad A=-3N^2+(B_0-2)N+u^2v^2 .
$$


By (23), $\Delta$ divides $J=2N^2-S$. A direct expansion gives


$$
\Delta^2-12J=-4CN+B_0(B_0-12)-4A.
\qquad (24)
$$


Indeed $\Delta^2=S^2-4u^2v^2$, and substitution of the displayed formulas yields (24). By (22), the right side is $O(N)$, and $J=2N^2+O(N)$. It follows that $\Delta/N\to\sqrt{24}$ along any sequence of these parameters with $N\to\infty$. Hence


$$
t=\frac{\Delta^2-12J}{\Delta}
$$


is an integer which remains bounded. Both $B_0$ and $t$ therefore range over finite sets when $N$ is sufficiently large. These sets can be bounded before applying the finiteness theorem.

Eliminate $N=(S+B_0)/6$ from $3\Delta^2-3t\Delta=36J$. The resulting equation is


$$
\begin{split}
F(u,v)={}&u^4-10u^2v^2+v^4+(36-4B_0+3t)u^2\\
&+(36-4B_0-3t)v^2-2B_0^2=0.
\end{split}
\qquad (25)
$$


For each fixed integer pair $(B_0,t)$, this plane affine curve has only finitely many integer points. We justify this without assuming it has a nonsingular affine model.

Its leading homogeneous part is


$$
H(u,v)=u^4-10u^2v^2+v^4.
$$


The polynomial $H(x,1)$ has the root $\sqrt3+\sqrt2$. Its reciprocal is $\sqrt3-\sqrt2$, so the field generated by this root contains both $\sqrt3$ and $\sqrt2$ and has degree 4 over $\mathbb Q$. The quartic is therefore irreducible over $\mathbb Q$, as is $H(u,v)$; a homogeneous factor disappearing on taking $v=1$ would have to be divisible by $v$, which is not a factor of $H$. The top homogeneous parts of a factorization of $F$ would factor $H$, so $F$ is irreducible over $\mathbb Q$.

If $F$ is not absolutely irreducible, its distinct geometric irreducible components are conjugate over $\mathbb Q$ (the characteristic is zero). A rational point on any one component belongs to every conjugate of that component. It belongs in particular to an intersection of two distinct components, and there are only finitely many such points by Bézout's theorem.

If $F$ is absolutely irreducible, its projective closure meets the line at infinity in the four points given by the four distinct roots of $H(x,1)$. Those roots are simple, so the points are smooth on the projective curve at infinity; thus they remain distinct on normalization. Siegel's theorem gives finiteness of integral points on an absolutely irreducible affine curve over $\mathbb Q$ with at least three points at infinity on its smooth projective model, irrespective of the genus. This is the point-at-infinity condition in the classical theorem; see [7, Section 1.2]. It applies here with four points.

This proves the claimed finiteness in both cases. Taking the finite union over the possible $(B_0,t)$ yields only finitely many integer pairs $(u,v)$ in (25). Each determines $N=(u^2+v^2+B_0)/6$. It is impossible to have arbitrarily large $N$ with a counterexample satisfying (22). Together with Sections 5.1–5.2 and Theorem 1 this proves Theorem 3. The use of Siegel here is non-effective; we do not assert a computed threshold or enumerate the finite exceptional curves' integer points.

## 6. Explicit parameter families

These families of *distance parameters* are not asserted to be realized by codes attaining the upper bound. They demonstrate that the three criteria apply to unbounded central choices of allowed distances, rather than just fixed lists or a finite number of lengths.

For Theorem 1, take $a=12600k$ for positive integers $k$, and put


$$
N=a(39a/10-5),\qquad \beta=a(-5,-1,2,4).
$$


All four values $d=(N-\beta)/2$ are distinct positive even integers less than $N$, and their sum is $2N$. Indeed $N$ and the $\beta_i$ are multiples of 4 and $N>5a$. The parameters satisfy


$$
C=\frac45a^2-60a-16>24,\qquad E=-18a^3,\qquad
A=-\frac{407}{100}a^4-2a^3+\frac{336}{5}a^2+10a.
$$


In particular the roots are not symmetric and $A-E<0$; the original annihilator does not have all nonnegative coefficients. The central equality of the two highest Walsh coefficients persists, so the old coefficient-pairing criterion excluding such an equality does not apply.

This example also survives the integrality and magnitude constraints of the classical LRS-type theorem [3, Theorem 2.5] for sufficiently large $a$. To see this, write $b=(-5,-1,2,4)$ and $m=N/a=39a/10-5$, so $m\equiv-5\pmod{1260}$. The four denominators $\prod_{j\ne i}(b_i-b_j)$ are $-252,60,-42,90$, all divisors of 1260. Evaluating the numerator $\prod_{j\ne i}(m-b_j)$ at $m=-5$ gives either the relevant denominator or zero, so every quotient $L_{\beta_i}$ is an integer. For the magnitude constraint write $R_0=\sum_{j=0}^3\binom nj$. Its bound is the floor of


$$
\frac12+\sqrt{\frac{R_0^2}{2R_0-2}+\frac14}.
$$


Dividing this bound by $a^3$ yields the limit $(39/10)^{3/2}/\sqrt{12}$ as $a\to\infty$. The corresponding limits of $|L_{\beta_i}|/a^3$ are at most $(39/10)^3/42$, strictly smaller because $12(39/10)^3=177957/250<42^2$. Also $M(n)>2R_0$ for sufficiently large $n$. Thus these simple necessary arithmetic tests do not alone exclude such parameters for a putative code larger than $M(n)$. This is not a claim that all earlier bounds are inconclusive, or that such large codes exist. The following two families illustrate only their respective theorem hypotheses; we do not require them to survive the LRS tests.

For Theorem 2, take positive $a$ a multiple of 20 with $a\ge100$, and put


$$
N=7a^2/5,\qquad \beta=(-3a+4,-a-4,a,3a).
$$


Again (1) holds. Here $C=-16a^2/5+16a-48$ lies between $-4N$ and $-2N$, and $E=32a^2-64a\ne0$. In particular $E^2\le N^3/20$, since $1024a^4/N^3<374/a^2\le1/20$. Therefore


$$
A^2+\binom N2 C^2-NE^2
\ge 2N^4(1-1/N)-N^4/20>N^4.
$$


This lies outside Theorem 1 and has nonsymmetric roots.

For Theorem 3, take $a=4k$ with $k\equiv1\pmod3$, and let


$$
N=(10a^2+8)/6,\qquad \beta=(-3a,-a,a,3a).
$$


Here $N$ is an integer divisible by 4, so the distances are again even, distinct and central. We have $C=E=0$ and $25A=6N^2-66N+144$. In particular $A^2<N^4$ for $N$ sufficiently large, so this family is outside both earlier criteria, while it lies in the symmetric theorem. This witness does not in itself require the non-effective step: the symmetric theorem includes both the effective intervals and the bounded-coefficient arithmetic remainder.

In all three families the allowed distances are asymptotic to $N/2$, and the dimension tends to infinity.

## 7. Relation to previous results and scope

The exact question addressed here is [1, Question 7.3], for $s=4$. Their more general Conjecture 1.1 asks for the parity-size upper bound for fixed $s\ge2$ and all distance sets, once $n$ exceeds a threshold depending only on $s$. This is a folklore problem recorded also in [4, Conjecture 1.3]. Question 7.3 specializes to distinct even distances of central sum $s(n+1)/2$. It is specifically a uniform problem where the distances may vary with the dimension. There is no restriction to constant weight. For $s=4$, the sum is $2(n+1)$, and imposes no parity restriction on $n$ by itself.

The two-distance case for $n\ge6$ is due to [5], and [1, Theorem 1.2] proves the three-distance case for $n\ge24$, with the threshold optimal. These are not claims of this note. The finite four-distance maximum $M(n)$ for $10\le n\le33$ was already obtained by Barg and Musin [2, Proposition 13(c)], and the range $10\le n\le47$ was settled by Musin and Nozaki [3, Theorem 3.2(2)]. In particular the $C>24$ region now has the desired upper bound for every $n\ge10$ by concatenating that old range and Theorem 1.

Barg–Musin [2, Theorem 11] obtain a general bound when the sum of the distances is at most $sn/2$. For $s=4$ their formula in this region is $1+n+\binom n2+\binom n4$, not in general the sharper parity-size formula. Dong, Gao, Liu, Ouyang and Zhou [4, Theorem 1.4] obtain the desired upper bound for each fixed distance set for sufficiently large dimension, and their concluding remarks give a uniform sector with maximum distance at most $(\log n)/2$. The family of standard distances $\{2,4,\ldots,2s\}$ is already evaluated in [4]. Our unbounded witnesses are outside the fixed-distance and logarithmic-distance regimes. The proof of [1, Sections 2–3 and 7] gives additional general reductions, including an upper restriction on the distance sum and coordinate pairing when consecutive coefficients are not equal and positive. It identifies the central equality of coefficients as an unresolved case.

We use the existing harmonic inertia and ratio bounds, the compatible-map architecture of [1, Section 6], the classical generalized LRS integrality argument, and Siegel's finiteness theorem, each credited as an input. The contributions of this note are the dimension comparison in Section 3 for the fourth-degree positive-second-coefficient regime, the reflected-product and symmetric multiplier choices with explicit inequalities, and the symmetric bounded-coefficient reduction to finitely many quartic Diophantine equations. They are not claims of new general harmonic or Diophantine machinery.

A targeted scholarly title/abstract and public archive search was conducted for the central four-distance question and these scopes. One neighboring public note about a Delsarte-relaxation barrier for the three-distance uniform-gap Question 7.2 was identified; its stated scope concerns an LP obstruction rather than four distances or actual code construction. No matching exact assertion of the three regimes above was found in this bounded search. This is not an assertion of absolute priority, external peer review, or an independently verified publication of the neighboring note.

Theorems 1–3 leave many central configurations untreated, in particular some nonsymmetric roots with $C\le24$. Neither the full four-distance Question 7.3 nor the unrestricted Conjecture 1.1 is claimed here.

## 8. Exact verification supplement

The accompanying Python program uses only the standard library and exact integers and rational numbers. It checks the Walsh formulas against direct combinatorial convolution, the reduced compatible-map algebra against exact moments, the LRS interpolation and quartic identity, and explicit distance-parameter families and numerical inequalities. These are finite checks supporting the displayed calculations. The unbounded conclusions follow from the arguments above, not from numerical extrapolation or a search for codes. In particular the computation does not enumerate integer points on the curves from Section 5.4.

~~~
#!/usr/bin/env python3
"""Exact coefficient and arithmetic checks. Not a search for large codes."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, prod
from random import Random


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def goal(n):
    return 1 + choose(n, 2) + choose(n, 4)


def conv(n, h, g):
    """Walsh coefficient at each possible cardinality of a symmetric difference."""
    def at(a, j):
        return a[j] if 0 <= j < len(a) else 0
    return [sum(choose(k, j) * choose(n-k, l) *
                at(h, j+l) * at(g, k-j+l)
                for j in range(k+1) for l in range(n-k+1))
            for k in range(len(h)+len(g)-1)]


def annihilator(n, roots):
    h = [1]
    for b in roots:
        h = conv(n, h, [-b, 1])
    return h


def params(N, beta):
    assert len(set(beta)) == 4 and sum(beta) == 0
    assert all((N-b) % 4 == 0 and 0 < (N-b)//2 < N for b in beta)
    S = sum(b*b for b in beta)
    E = sum(prod(t) for t in combinations(beta, 3))
    A = 3*N*N-2*N-N*S//2+prod(beta)
    C = 12*N-16-S
    assert S % 2 == 0 and C % 8 == 0
    return A, C, E


def reflected(N, A, C, E):
    return [A*A+choose(N, 2)*C*C+576*choose(N, 4)-N*E*E, 0,
            2*A*C+2*(N-2)*C*C+24*(N-2)*(N-3)*C
            +192*(N-2)*(N-3)*(N-4)-2*E*E, 0,
            48*A+6*C*C+192*(N-4)*C+1728*(N-4)*(N-5), 0,
            720*(C+16*(N-6)), 0, 40320]


def symmetric_product(N, A, C):
    return [576*choose(N, 4)-C*N*choose(N, 2), 0,
            -N*A-2*N*(N-2)*C+12*(N-2)*(N-3)*(C-N)
            +192*(N-2)*(N-3)*(N-4), 0,
            24*A-6*N*C+96*(N-4)*(C-N)+1728*(N-4)*(N-5), 0,
            360*(C-N+32*(N-6)), 0, 40320]


def quadratic(N, A, C, mu):
    return [N*(N-1)*C+mu*A, 0,
            2*A+(4*N-8+mu)*C+24*(N-2)*(N-3), 0,
            12*C+24*(8*N-32+mu), 0, 720]


rng = Random(20270102)
count = 0
for _ in range(350):
    N = rng.randrange(24, 110)
    a = [rng.randrange(-3, 4)*4 + (N % 4) for _ in range(3)]
    beta = a + [-sum(a)]
    if len(set(beta)) < 4 or any(not 0 < (N-b)//2 < N for b in beta):
        continue
    A, C, E = params(N, beta)
    hn = [A-E, C-E, C, 24, 24]
    hN = [A, -E, C, 0, 24]
    assert annihilator(N-1, [b-1 for b in beta]) == hn
    assert annihilator(N, beta) == hN
    assert conv(N, hN, [A, E, C, 0, 24]) == reflected(N, A, C, E)
    assert conv(N, [A, 0, C, 0, 24], [0, 0, -N, 0, 24]) == symmetric_product(N, A, C)
    mu = rng.randrange(-N, N+1)
    assert conv(N, [A, 0, C, 0, 24], [mu, 0, 2]) == quadratic(N, A, C, mu)
    n = N-1
    padded = hn+[0, 0]
    twist = [(n-k)*padded[k+1]+k*padded[k-1] for k in (1, 3, 5)]
    assert [n*hn[1]-twist[0], n*hn[3]-twist[1], twist[2]] == [
        n*hn[1]-hn[0]-(n-1)*hn[2], 3*(24-hn[2]), 120]
    count += 1
print("Walsh expansions, convolution and twist bookkeeping:", count)

# Check the reduced bilinear identity used in the compatible-map argument.
# The reduction uses a vector in the evaluation kernel; the arrays here only
# verify the ensuing algebraic symmetry, not that arbitrary arrays are such vectors.
n = 8
sets = {k: list(combinations(range(n), k)) for k in (0, 1, 2, 3, 4, 5)}
checks = 0
for _ in range(16):
    A, B, C = rng.randrange(-30, 30), rng.randrange(-30, 30), rng.randrange(32, 100)
    if A == B:
        continue
    D = 24
    delta, kap, h = B-A, B-C, Q(B-D, D-C)
    w0 = 1/Q(delta)+h*kap/Q(delta**2)
    coeff = [A, B, C, D, D, 0]
    a = {s: rng.randrange(-4, 5) for k in (1, 3, 5) for s in sets[k]}
    b = {s: rng.randrange(-4, 5) for k in (1, 3, 5) for s in sets[k]}

    def Ti(i, x):
        out = {}
        for k in (0, 2, 4):
            for s in sets[k]:
                t = tuple(sorted(set(s) ^ {i}))
                out[s] = (coeff[len(t)]-coeff[k])*x[t]
        return out

    def reduced(i, x, z):
        return ((w0*delta-1)*z[()]*x[(i,)]
                +h*sum(z[s]*x[tuple(j for j in s if j != i)]
                       for s in sets[2] if i in s)
                -sum(z[s]*x[tuple(j for j in s if j != i)]
                     for s in sets[4] if i in s))

    for i, j in combinations(range(n), 2):
        assert reduced(i, a, Ti(j, b)) == reduced(j, a, Ti(i, b))
        checks += 1
print("Reduced compatible-map identities:", checks)

# Witness parameter families in the note, and the corresponding LP inequalities.
for k in range(12):
    a = 12600*(k+1)
    N = a*(39*a//10-5)
    b = [-5, -1, 2, 4]
    beta = [a*x for x in b]
    A, C, E = params(N, beta)
    assert (A, C, E) == (-Q(407, 100)*a**4-2*a**3+Q(336, 5)*a*a+10*a,
                         Q(4, 5)*a*a-60*a-16, -18*a**3)
    assert C > 24 and N-1 >= 48 and A-E < 0
    # Classical necessary LRS integrality and magnitude tests.
    m = N//a
    den = [prod(x-y for y in b if y != x) for x in b]
    assert den == [-252, 60, -42, 90] and (m+5) % 1260 == 0
    L = [Q(prod(m-y for y in b if y != x), d) for x, d in zip(b, den)]
    R0 = sum(choose(N-1, j) for j in range(4))
    assert goal(N-1) > 2*R0
    assert 12*Q(39, 10)**3 < min(map(abs, den))**2
    assert all(z.denominator == 1 and
               (abs(z)**2-abs(z))*(2*R0-2) <= R0**2 for z in L)

    a = 100+20*k
    N = 7*a*a//5
    beta = [-3*a+4, -a-4, a, 3*a]
    A, C, E = params(N, beta)
    assert -4*N <= C <= -2*N and E == 32*a*a-64*a
    assert 20*E*E <= N**3
    assert A*A+choose(N, 2)*C*C-N*E*E >= N**4
    g = reflected(N, A, C, E)
    assert min(g) >= 0 and g[0] > 0
    assert prod(N*N-b*b for b in beta) < goal(N-1)*g[0]

    a = 4*(3*k+1)
    N = (10*a*a+8)//6
    beta = [-3*a, -a, a, 3*a]
    A, C, E = params(N, beta)
    assert C == E == 0
    assert 25*A == 6*N*N-66*N+144
    assert A*A < N**4
print("Three explicit distance-parameter families: 12 samples each")

# Arithmetic elimination, including arbitrary (not necessarily integral) t.
count = 0
for u in range(4, 44, 4):
    for v in range(u+4, 48, 4):
        for B0 in range(-492, 21, 4):
            S = u*u+v*v
            if (S+B0) % 6:
                continue
            N = (S+B0)//6
            if N <= v or N % 4:
                continue
            beta = [-v, -u, u, v]
            A, C, E = params(N, beta)
            delta = v*v-u*u
            K = 2*N*N-S
            assert delta**2-12*K == -4*C*N+B0*(B0-12)-4*A
            t = Q(delta**2-12*K, delta)
            assert u**4-10*u*u*v*v+v**4+(36-4*B0+3*t)*u*u+(36-4*B0-3*t)*v*v-2*B0**2 == 0
            L = {b: prod(Q(N-c, b-c) for c in beta if c != b) for b in beta}
            assert L[u]+L[-u] == Q(N*N-v*v, u*u-v*v)
            count += 1
print("Symmetric LRS and plane quartic identities:", count)

for n in range(48, 500):
    assert 4*n+3*choose(n, 3) < choose(n, 4)
for N in (1000, 1001, 1500, 10000, 10**6):
    assert Q(N**4, 1+24*(1-Q(6,N))) < goal(N-1)
    assert Q(N**4, 24+Q(355,N)) < choose(N-1, 4)
print("Exact numerical-inequality illustrations: PASS")
print("All checks passed; the unbounded assertions are proved in the note.")
~~~

## References

[1] V. Djaljapayan, H. Huang and W.-H. Yu, "The maximum size of 3-distance binary codes," arXiv:2611.09675v1 (6 November 2026), Conjecture 1.1, Theorem 1.2, Sections 6–7, especially Question 7.3. [Primary text](https://arxiv.org/pdf/2611.09675v1).

[2] A. Barg and O. R. Musin, "Bounds on sets with few distances," *Journal of Combinatorial Theory, Series A* 118 (2011), 1465–1474. [DOI 10.1016/j.jcta.2011.01.002](https://doi.org/10.1016/j.jcta.2011.01.002); [author text](https://arxiv.org/pdf/0905.2423v2).

[3] O. R. Musin and H. Nozaki, "Bounds on three- and higher-distance sets," *European Journal of Combinatorics* 32 (2011), 1182–1190. [DOI 10.1016/j.ejc.2011.03.003](https://doi.org/10.1016/j.ejc.2011.03.003); [author text](https://arxiv.org/pdf/1005.2639v2).

[4] Z. Dong, J. Gao, H. Liu, M. Ouyang and Q. Zhou, "Set families: restricted distances via restricted intersections," *Mathematical Proceedings of the Cambridge Philosophical Society* 181 (2026), 1001–1020. [arXiv:2504.12296v4](https://arxiv.org/pdf/2504.12296v4), Conjecture 1.3, Theorem 1.4 and Section 6.

[5] A. Barg, A. Glazyrin, W.-J. Kao, C.-Y. Lai, P.-C. Tseng and W.-H. Yu, "On the size of maximal binary codes with 2, 3, and 4 distances," *Combinatorial Theory* 4(1) (2024), article 7. [DOI 10.5070/C64163844](https://doi.org/10.5070/C64163844); [arXiv:2210.07496](https://arxiv.org/abs/2210.07496).

[6] H. Nozaki, "A generalization of Larman–Rogers–Seidel's theorem," *Discrete Mathematics* 311 (2011), 792–799. [DOI 10.1016/j.disc.2011.01.026](https://doi.org/10.1016/j.disc.2011.01.026); [arXiv:0912.2387](https://arxiv.org/abs/0912.2387).

[7] U. Zannier, "Integral points on curves $(f(X)-f(Y))/(X-Y)$," *Mathematische Zeitschrift* 301 (2022), 3609–3616. [DOI 10.1007/s00209-022-03030-7](https://doi.org/10.1007/s00209-022-03030-7), Section 1.2 (the classical theorem of Siegel, with the point-at-infinity condition).

