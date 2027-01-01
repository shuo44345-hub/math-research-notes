---
title: "Two positive intersection values and two allowed set sizes"
subtitle: "The two-layer case of Snevily's 1995 generalized Ray--Chaudhuri--Wilson conjecture"
date: "2027-01-01"
---

## Abstract

Let \(0<a<b<k<l\leq n\) be integers. Suppose that \(\mathcal F\) is a family of subsets of an \(n\)-element set, every member has size \(k\) or \(l\), and the intersection of any two distinct members has size \(a\) or \(b\). We prove that
\[
|\mathcal F|\leq \binom n2.
\]
This establishes the two-size case of Snevily's conjectured bound with two positive intersection values, with no fixed-rank or large-\(n\) condition. The nonuniform bound \(\binom n2+1\) was already known. At that potential exceptional cardinality, projecting off any point yields a basis of quadratic functions on a Boolean cube. Interpolating suitable polynomials in the projected size forces design identities. For adjacent sizes these determine the parameters directly; for nonadjacent sizes they impose a consistency equation. Elementary estimates, an integer-eigenvalue obstruction and an explicit check of sixteen integer brackets for one cubic resolve all size differences. This does not settle unrestricted nonuniform families with two intersection values or Snevily's full conjecture.

## 1. Problem and prior bounds

Write \([n]=\{1,\ldots,n\}\). For a finite set \(L\) of nonnegative integers, a family \(\mathcal F\subseteq 2^{[n]}\) is \(L\)-intersecting if \(|F\cap G|\in L\) whenever \(F,G\in\mathcal F\) are distinct. In 1995, Snevily [1] conjectured that if all member sizes lie in a set \(K\) and \(\max L<\min K\), then
\[
|\mathcal F|\leq \binom n{|L|}.
\]
The conjecture is explicitly restated as Conjecture 1.2 in [4] and Conjecture 1.7 in [5]. Here \(L=\{a,b\}\) with \(0<a<b\), and \(K\subseteq\{k,l\}\) with \(b<k<l\). The classical uniform case is already the Ray--Chaudhuri--Wilson theorem [2].

For a family with \(s\) positive intersection values, Snevily's 2003 bound [3] is \(\sum_{i=0}^s\binom{n-1}i\). Gao, Liu and Xu [4, Theorem 1.4] establish this bound even for arbitrary \(L\)-intersecting Sperner families and give the conjectured bound when \(0\in L\) and \(n\geq 3s^2\). In particular, the known upper bound for \(s=2\) is
\[
\binom{n-1}{2}+(n-1)+1=\binom n2+1.
\]
Snevily [1] proved the original conjecture when \(L=\{0,1,\ldots,s-1\}\); this is not the positive-\(L\) case of the present note. Hwang and Sheikh [6] proved an improvement of a weaker bound for consecutive \(K\): when \(r=|K|\), the bound is \(\sum_{i=s-r}^s\binom{n-1}i\) (using zero for a negative lower index). This is precisely \(\binom n2+1\) for \(s=r=2\), as stated in [7, Theorem 1.6] and distinguished from the stronger conjecture in [8, Conjectures 1.1--1.2 and Theorem 1.7]. The original 2007 full text was not available in the source check; [7] and [8] give authorial restatements. The result in [8, Theorem 1.9] additionally assumes an initial segment containing zero and \(1<r<s\), so does not cover the present parameters.

Gao, Liu and Xu [4, Theorem 1.5 and Corollary 1.6] prove the conjecture for fixed allowed sizes and sufficiently large \(n\). Liu, Yu, Feng and Wu [5, Theorem 1.9] give an explicit sufficient large-\(n\) condition
\[
n\geq s\binom{M^2}{\ell_1+1}+\ell_1,
\]
where \(M\) is the maximum member size and \(\ell_1=\min L\), under their hypotheses including \(|F|\notin L\). Liu and Yu [9, Conjecture 1.2] restate the original problem in their 2026 paper on a vector-space analogue. Those results do not supply the claimed bound for every \(n\) with arbitrary two allowed sizes growing with \(n\). The scope here consists of all positive two-intersection families with at most two allowed sizes; it does not assert that the conjectured bound is attained for every choice of parameters.

## 2. The result

**Theorem 1.** Let \(n,k,l,a,b\) be integers with \(0<a<b<k<l\leq n\). Let \(\mathcal F\subseteq 2^{[n]}\) satisfy
\[
 |F|\in\{k,l\}\quad(F\in\mathcal F),\qquad
 |F\cap G|\in\{a,b\}\quad(F\ne G).
\]
Then \(|\mathcal F|\leq\binom n2\).

The assumption allows either size layer to be empty, and includes the known uniform case. We prove the theorem using only elementary polynomial interpolation, counting and integer-matrix eigenvalues. The interpolation bound in Section 2.1 is the familiar projection/triangular-evaluation argument underlying the known Sperner-family bound, not a new result on its own. Ahmadi and Norouzi [13, Section 3.1, Theorems 1--2] also use this one-coordinate triangularization for the known modular and real cross-intersection bounds. The argument here uses the additional consequences of equality in the dimension bound.

### 2.1. Projection and the exceptional cardinality

Throughout, polynomials on a Boolean cube are identified with their multilinear reductions, using \(x_i^2=x_i\). For \(F\subseteq[n]\), put
\[
 q_F(x)=\left(\sum_{i\in F}x_i-a\right)
        \left(\sum_{i\in F}x_i-b\right),
 \qquad d_F=(|F|-a)(|F|-b)>0.
\]
Writing \(\chi_G\) for the characteristic vector of \(G\), we have \(q_F(\chi_G)=0\) for \(F\ne G\) and \(q_F(\chi_F)=d_F\).

The family is Sperner: if distinct \(F,G\) satisfied \(F\subset G\), their intersection would have size \(|F|\geq k>b\). Fix any \(v\in[n]\) and project \(G\mapsto G\setminus\{v\}\) onto the remaining \(n-1\) coordinates. The resulting sets are distinct, since equality of two such projections would make the original sets comparable.

For the polynomial associated with \(F\), set \(x_v=1\), leaving a quadratic \(q_F^{(v)}\) on the remaining cube. Order the original members with those containing \(v\) first, and use this order for both the rows (polynomials) and columns (projected evaluation points). The matrix
\[
 E_v(F,G)=q_F^{(v)}\bigl(\chi_{G\setminus\{v\}}\bigr)
\]
is block upper triangular with diagonal entries \(d_F\). Indeed, if \(v\in G\), setting \(x_v=1\) restores the characteristic vector of \(G\), so that column has only its diagonal entry. If \(v\notin F\), the variable \(x_v\) does not occur in \(q_F\), so that row also has only its diagonal entry. The only possibly nonzero off-diagonal block is formed by rows with \(v\in F\) and columns with \(v\notin G\).

The real vector space of multilinear polynomials of degree at most two on \(n-1\) Boolean coordinates has dimension
\[
1+(n-1)+\binom{n-1}{2}=\binom n2+1;
\]
the squarefree monomials are a basis, since their coefficient-to-function map is injective on the cube by successively evaluating at characteristic vectors of subsets. Since \(E_v\) is nonsingular, we recover the old bound \(|\mathcal F|\leq\binom n2+1\).

Suppose for a contradiction that \(m=|\mathcal F|=\binom n2+1\). Then, for every \(v\), evaluation on the projected family is an isomorphism from the space of degree-at-most-two multilinear polynomials to \(\mathbb R^m\). Thus a quadratic polynomial on that cube is determined by its values at the projected members of \(\mathcal F\). In particular, for \(B\in\mathcal F\) not containing \(v\), the polynomial \(q_B^{(v)}/d_B\) is the unique quadratic with value one at the projected point of \(B\) and zero at every other projected point.

A single size layer cannot be exceptional. On a uniformly \(j\)-element layer with \(j\geq2\), the functions \(1,x_i\) are restrictions of linear combinations of the quadratic monomials \(x_i x_t\): sum all such monomials to obtain \(\binom j2\), and sum those containing \(i\) to obtain \((j-1)x_i\). The restricted polynomials \(q_F\) have an invertible diagonal evaluation matrix, hence there can be at most \(\binom n2\) of them. This is the standard uniform argument. We can therefore assume that both layers are nonempty and that \(l<n\), since a member of size \(n\) would contain every other member, contradicting the Sperner property.

Put
\[
 \mathcal A=\{F\in\mathcal F:|F|=k\},\qquad
 \mathcal B=\{F\in\mathcal F:|F|=l\},
 \qquad c=a+b-1,\qquad \Delta=b-a.
\]

We will use the following elementary rank observation in two places.

**Lemma 2.** If a uniform \(j\)-element layer \(\mathcal C\subseteq\mathcal F\) satisfies \(|\mathcal C|>n+1\), then \(\Delta\) divides \(j-a\).

**Proof.** Let \(X\) be its real point-incidence matrix (rows indexed by \(\mathcal C\), columns by \([n]\)). Let \(J\) be the all-ones square matrix of order \(|\mathcal C|\), and let \(A\) be the symmetric zero-diagonal matrix with \(A_{FG}=1\) when distinct \(F,G\) intersect in \(b\) points, and zero otherwise. Then
\[
 XX^{\mathsf T}=(j-a)I+\Delta A+aJ .
\]
The common kernel of \(X^{\mathsf T}\) and \(J\) is nonzero because the sum of their ranks is at most \(n+1<|\mathcal C|\). On any nonzero vector in that kernel, \(A\) acts with eigenvalue \(-(j-a)/\Delta\). The eigenvalue is rational and is a root of the monic integer characteristic polynomial of \(A\). By the rational root theorem it is an integer. This proves the divisibility. \(\square\)

In particular, if both size layers contain more than \(n+1\) members, applying Lemma 2 to both gives \(\Delta\mid(l-k)\).

### 2.2. Adjacent sizes: \(l=k+1\)

For this case we may assume \(n\geq k+3\). If \(n\leq k+2\), all occurring sizes are at least \(n-2\). Since \(l<n\) and \(k\geq3\), we have \(n\geq5\), and at these sizes the corresponding binomial coefficients are at most \(\binom n2\). The Sperner property and the LYM inequality, obtained by counting the full chains through each member of \(\mathcal F\), give
\[
 \sum_{F\in\mathcal F}\binom n{|F|}^{-1}\leq1,
\]
which implies the desired bound.



Set \(D=(k+1-a)(k+1-b)\).
For fixed \(v\), use \(t=\sum_{i\ne v} x_i\) on the projected cube and consider
\[
 H(t)=\frac{(t-k+1)(t-k)}{2}.
\]
The projected member sizes lie in \(\{k-1,k,k+1\}\), and \(H\) takes values \(0,0,1\) at these three integers, respectively. A projected member has size \(k+1\) exactly when it belongs to \(\mathcal B\) and does not contain \(v\). Consequently, by the unique quadratic interpolation proved above, for each \(v\) we have the identity on the entire projected cube
\[
 \boxed{\quad
 \sum_{\substack{B\in\mathcal B\\v\notin B}}
      \frac{q_B^{(v)}(x)}{D}
 =H\left(\sum_{i\ne v}x_i\right).\quad}
 \qquad\text{(1)}
\]
This is an identity of multilinear reduced polynomials, not just an equality on the projected family. Its derivation uses the potential equality \(m=\binom n2+1\); it makes no extra design assumption.

Set every remaining coordinate to one in (1). Each summand is one, giving
\[
 \bigl|\{B\in\mathcal B:v\notin B\}\bigr|
 =\frac{(n-k)(n-k-1)}{2}=\binom{n-k}{2}.
\]
Summing over \(v\), each member of \(\mathcal B\) is counted \(n-k-1\) times. Since \(n\geq k+3\), division is permitted, and
\[
 |\mathcal B|=\frac{n(n-k)}2,\qquad
 |\mathcal A|=\frac{n(k-1)}2+1.
 \qquad\text{(2)}
\]

For \(v\notin B\), the multilinear coefficients on the left of (1) come from
\[
 q_B^{(v)}(x)
 = ab-c\sum_{i\in B}x_i
   +2\sum_{\substack{i<j\\i,j\in B}}x_i x_j.
\]
On the right they come from
\[
 H\left(\sum_{i\ne v}x_i\right)
 =\binom k2-(k-1)\sum_{i\ne v}x_i
     +\sum_{\substack{i<j\\i,j\ne v}}x_i x_j .
\]
Comparing the coefficient of \(x_i x_j\) for distinct \(i,j,v\) yields
\[
 \bigl|\{B\in\mathcal B:i,j\in B,\ v\notin B\}\bigr|=\frac D2.
 \qquad\text{(3)}
\]
Write \(\lambda_{ij}\) for the number of \(B\in\mathcal B\) containing both \(i,j\). Summing (3) over \(v\notin\{i,j\}\), each such \(B\) contributes \(n-k-1\) times, so
\[
 (n-k-1)\lambda_{ij}=(n-2)\frac D2.
\]
In particular \(\lambda_{ij}\) is constant, say \(\lambda_2\). Since every \(B\in\mathcal B\) has \(k+1\) elements, double-counting pairs gives
\[
 \lambda_2=|\mathcal B|\frac{k(k+1)}{n(n-1)}.
\]
Inserting (2) then determines
\[
 D=\frac{k(k+1)(n-k)(n-k-1)}{(n-1)(n-2)}.
 \qquad\text{(4)}
\]

The numbers \(\lambda_i\) of members of \(\mathcal B\) containing \(i\) are constant as well, since \(k\lambda_i=(n-1)\lambda_2\). Denote the common value by \(\lambda_1=|\mathcal B|(k+1)/n\). Thus the coefficient of \(x_i\), \(i\ne v\), in (1) gives
\[
 \frac{c(\lambda_1-\lambda_2)}{D}=k-1,\qquad
 \lambda_1-\lambda_2
  =|\mathcal B|\frac{(k+1)(n-k-1)}{n(n-1)}.
\]
Using (2) and (4), we obtain
\[
 a+b-1=c=\frac{2k(k-1)}{n-2}.
 \qquad\text{(5)}
\]
The constant coefficient in (1) likewise gives
\[
 \frac{ab}{D}\binom{n-k}{2}=\binom k2,
 \qquad
 ab=\frac{k^2(k^2-1)}{(n-1)(n-2)}.
 \qquad\text{(6)}
\]
All denominators in these deductions are nonzero in the present range. The larger layer has been forced to have a constant pair incidence number (in fact (3) also makes its triple incidence numbers constant). The identities (2), (5), and (6) are sufficient for the final contradiction; no design existence theorem is needed.

### 2.3. Finishing the adjacent case

Using (5) and (6), compute
\[
\begin{aligned}
 (b-a)^2-1
   &=(c+1)^2-4ab-1\\
   &=\frac{4k(k-1)(n-k-1)(n-k-2)}
               {(n-2)^2(n-1)}.
\end{aligned}
\qquad\text{(7)}
\]
This quantity is strictly positive, since \(n\geq k+3\) and \(k\geq3\). Since \(b-a\) is a positive integer, it follows that \(b-a\geq2\); since \(a\geq1\) and \(k>b\), we also have \(k\geq4\).

From (2), \(k\geq4\), and \(n-k\geq3\), we have
\[
 |\mathcal A|=\frac{n(k-1)}2+1> n+1,\qquad
 |\mathcal B|=\frac{n(n-k)}2\geq\frac{3n}2>n+1.
\]
Here \(n\geq k+3\geq7\). Lemma 2 applied to both layers now gives \(\Delta\mid(l-k)=1\), which contradicts \(\Delta\geq2\). This rules out the exceptional cardinality for adjacent sizes.

### 2.4. Nonadjacent sizes: design identities

Assume now that \(h=l-k\geq2\). Keep \(m=\binom n2+1\), \(M=|\mathcal A|\), \(N=|\mathcal B|\), and put
\[
 x=n-k,\quad y=n-l,\quad x=y+h,\quad y\geq 1,\qquad
 d_j=(j-a)(j-b)\quad (j=k,l).
\]
In particular \(x,y\leq n-3\). For a fixed \(v\in[n]\) and \(t=\sum_{i\ne v}x_i\) (where the \(x_i\)'s are Boolean coordinates, distinct from the scalar \(x=n-k\)), define the polynomial
\[
 P_0(t)=(t-k+1)(t-l+1).
\]
It vanishes at both projected sizes of members containing \(v\), namely \(k-1,l-1\); on members not containing \(v\) its value is \(1-h\) in the smaller size layer and \(1+h\) in the larger one. Hence the same Lagrange interpolation from Section 2.1 yields
\[
 \boxed{\quad
 \sum_{\substack{F\in\mathcal F\\v\notin F}} w_Fq_F^{(v)}
       =P_0\left(\sum_{i\ne v}x_i\right),\quad
 w_F=\begin{cases}
 (1-h)/d_k,& |F|=k,\\
 (1+h)/d_l,& |F|=l .
 \end{cases}\quad}
 \qquad\text{(8)}
\]
Both layer weights, denoted \(w_k,w_l\), are nonzero, since \(h\geq2\).

We first deduce that each layer separately has constant point and pair incidence numbers. For \(S\subseteq[n]\) with \(|S|\leq3\) write
\[
 W_S=\sum_{\substack{F\in\mathcal F\\S\subseteq F}}w_F.
\]
Subscripts consisting of distinct points denote the corresponding subset. Comparing the constant coefficient in (8) for every \(v\), using the constant \(ab>0\) of \(q_F\), shows
\[
 ab(W_\varnothing-W_v)=(k-1)(l-1).
\]
Thus \(W_v\) is independent of \(v\). The linear coefficient of \(P_0(t)\), after multilinear reduction of \(t^2\), is \(3-k-l\) at every \(x_i\), and its pair coefficient is two. For distinct \(i,j,v\), comparison of the linear and pair coefficients gives
\[
 c(W_i-W_{iv})=k+l-3,\qquad
 W_{ij}-W_{ijv}=1.
\]
As \(c=a+b-1>0\), \(W_{iv}\) is independent of \(i,v\), and then \(W_{ijv}\) is independent of the three distinct points.

Let \(U^j_S\) denote the number of members of size \(j\) containing \(S\), for \(j=k,l\). For a singleton \(S=\{i\}\) we now have
\[
\begin{aligned}
 W_i&=w_k U^k_i+w_l U^l_i,\\
 \sum_{t\ne i}W_{it}&=(k-1)w_k U^k_i+(l-1)w_l U^l_i .
\end{aligned}
\]
The left-hand sides are each independent of \(i\), and the coefficient matrix has nonzero determinant \(h w_k w_l\). Thus \(U^k_i,U^l_i\) are each constant in \(i\). For a two-point set \(\{i,j\}\), use instead
\[
\begin{aligned}
 W_{ij}&=w_k U^k_{ij}+w_l U^l_{ij},\\
 \sum_{v\notin\{i,j\}}W_{ijv}
    &=(k-2)w_k U^k_{ij}+(l-2)w_l U^l_{ij}.
\end{aligned}
\]
The same determinant argument proves that \(U^k_{ij}\) and \(U^l_{ij}\) are constant in the pair. In particular both size layers individually have the point and pair regularity of a 2-design. No presumption about the existence of such designs is used.

There is also a precise equation for the layer cardinalities. Set all remaining coordinates to one in (8). Every term on the left is \(1-h\) or \(1+h\) according to the layer, and the right-hand side becomes \(xy\). Summing over \(v\) gives
\[
 (1-h)xM+(1+h)yN=nxy,\qquad M+N=m.
\]
Solving and using \(x-y=h\) yields
\[
 M=\frac{y[(h+1)m-nx]}{h(x+y-1)},\qquad
 N=\frac{x[ny+(h-1)m]}{h(x+y-1)}.
 \qquad\text{(9)}
\]

### 2.5. Moment consistency

For a member \(F\) of size \(i\in\{k,l\}\) and a uniformly chosen member \(G\) of the layer of size \(j\in\{k,l\}\), the preceding point and pair regularity yields
\[
 \mathbb E(|F\cap G|)=\frac{ij}{n},\qquad
 \mathbb E(|F\cap G|(|F\cap G|-1))=
       \frac{i(i-1)j(j-1)}{n(n-1)} .
\]
Indeed the probability that any point belongs to \(G\) is \(j/n\), and the probability for any distinct pair is \(j(j-1)/(n(n-1))\), by counting incidences of the layer. Both statements remain true if the chosen \(G\) can equal \(F\). Define the resulting quadratic moment
\[
 Z(i,j)=\mathbb E(q_F(\chi_G))
   =\frac{i(i-1)j(j-1)}{n(n-1)}
        -\frac{cij}{n}+ab.
\]
For different layers every such evaluation vanishes, and for the same layer only \(G=F\) contributes. Therefore
\[
 Z(k,l)=0,\qquad d_k=M Z(k,k),\qquad d_l=N Z(l,l).
 \qquad\text{(10)}
\]
In particular the cross moment yields
\[
 ab=\frac{ckl}{n}-\frac{k(k-1)l(l-1)}{n(n-1)}.
 \qquad\text{(11)}
\]

To eliminate \(c\), subtract \(Z(k,l)\) from \(Z(k,k)\) and \(Z(l,l)\), respectively. Direct factorization gives
\[
\begin{aligned}
 Z(k,k)&=\frac{hk}{n}
       \left(c-\frac{(k-1)(k+l-1)}{n-1}\right),\\
 Z(l,l)&=\frac{hl}{n}
       \left(\frac{(l-1)(k+l-1)}{n-1}-c\right).
\end{aligned}
\]
On the other hand \(d_j=j(j-1)-cj+ab\), so substituting (11) gives
\[
\begin{aligned}
 d_k&=\frac{ky}{n}
       \left(\frac{(k-1)(n+l-1)}{n-1}-c\right),\\
 d_l&=\frac{lx}{n}
       \left(\frac{(l-1)(n+k-1)}{n-1}-c\right).
\end{aligned}
\]
Insert these factorizations into (10) and solve the resulting linear equations for \(c\):
\[
\begin{aligned}
 \frac{c(n-1)}{k-1}&=k+l-1+\frac{xy}{y+Mh},\\
 \frac{c(n-1)}{l-1}&=k+l-1-\frac{xy}{Nh-x}.
\end{aligned}
\qquad\text{(12)}
\]
For the first denominator, \(y+Mh>0\). For the second, put \(T=x+y-1\) and define
\[
 P=(h+1)m-nx+T,\qquad R=(h-1)m+ny-T.
\]
By (9),
\[
 y+Mh=\frac{yP}{T},\qquad Nh-x=\frac{xR}{T}.
\]
Since \(2m=n(n-1)+2\), and \(x=n-k,y=n-l\), we have
\[
\begin{aligned}
 P-(h-1)m &=n(k-1)+x+y+1>0,\\
 R-(h-1)m &=(n-2)y-h+1\geq n-h-1\geq k>0.
\end{aligned}
\]
The last inequality uses \(n=k+h+y\) with \(y\geq1\). In particular \(R>0\), justifying the denominators in (12). Equating the two expressions for \(c(n-1)\) in (12) and substituting these denominators now yields the consistency equation
\[
 \boxed{\quad h(k+l-1)
 =T\left(\frac{x(k-1)}{P}+\frac{y(l-1)}{R}\right).\quad}
 \qquad\text{(13)}
\]

### 2.6. Size difference at least three

In (13), \(P,R>(h-1)m\) and \(T=x+y-1<2(n-3)\). Both \(x,y\leq n-3\), so the right-hand side is strictly smaller than
\[
 \frac{2(n-3)^2(k+l-2)}{(h-1)m}
 <\frac{4(k+l-2)}{h-1}.
\]
The last inequality follows from \(m>n(n-1)/2\) and \((n-3)^2<n(n-1)\) for \(n\geq3\). If \(h\geq3\), this contradicts (13), because \(h(h-1)\geq6\) and \(k+l-1>k+l-2>0\). Thus no such exceptional family can occur for \(h\geq3\).

### 2.7. Size difference exactly two

Take \(h=2,\ l=k+2,\ n=k+y+2,\ x=y+2,\ T=2y+1\). Substituting these into \(P,R\) gives
\[
\begin{aligned}
 P&=\tfrac12(3k^2+4ky+5k+y^2+5y+6),\\
 R&=\tfrac12(k^2+4ky+3k+3y^2+3y+2).
\end{aligned}
\]
Clearing the denominators in (13), we must have
\[
 2(2k+1)PR-(2y+1)
       ((y+2)(k-1)R+y(k+1)P)=0.
\]
Multiplying out the left-hand side gives \((k+y+1)Q_k(y)/2\), where
\[
\begin{aligned}
 Q_k(y)={}&(7-2k)y^3+(18k^2+15k+21)y^2\\
 &+(26k^3+49k^2+54k+22)y\\
 &+6k^4+25k^3+41k^2+38k+16.
\end{aligned}
\qquad\text{(14)}
\]
The equality is also verified as an exact polynomial identity in the accompanying program. Thus \(Q_k(y)=0\) for the required positive integer \(y\).

If \(k=3\), all coefficients in (14) are positive, impossible. For each \(k\geq4\), the function \(Q_k(y)/y^3\) on \(y>0\) is strictly decreasing: the leading coefficient \(7-2k<0\) is constant, and each of the remaining terms is a positive constant times a strictly decreasing negative power of \(y\). Its limits are \(+\infty\) at zero and \(7-2k<0\) at infinity. Hence \(Q_k\) has exactly one positive real root.

For \(4\leq k\leq19\), the table gives integers \(t\) and the exact evaluations of \(Q_k(t)\) and \(Q_k(t+1)\). All signs are strict, so the unique positive root is in the indicated open interval and cannot be an integer.

| \(k\) | \(t\) | \(Q_k(t)\) | \(Q_k(t+1)\) |
|:---:|---:|---:|---:|
| 4 | 376 | 24264 | -120450 |
| 5 | 190 | 47436 | -66384 |
| 6 | 161 | 66416 | -71936 |
| 7 | 154 | 169878 | -8208 |
| 8 | 155 | 209580 | -24264 |
| 9 | 160 | 72630 | -235936 |
| 10 | 166 | 159216 | -234150 |
| 11 | 173 | 332040 | -161106 |
| 12 | 181 | 400242 | -213304 |
| 13 | 190 | 90660 | -670464 |
| 14 | 198 | 847032 | -61266 |
| 15 | 208 | 3360 | -1105192 |
| 16 | 217 | 349194 | -960840 |
| 17 | 226 | 1046652 | -484464 |
| 18 | 236 | 399296 | -1402136 |
| 19 | 245 | 1771560 | -295746 |

This is a finite integer arithmetic certificate, not an assertion about the results of searching over set systems. For \(k\geq20\), the following exact evaluations bound the positive root uniformly:
\[
 Q_k(9k)=240k^4+6784k^3+2228k^2+236k+16>0.
\]
For \(u=k-20\geq0\), expansion gives
\[
 Q_{u+20}(13(u+20))=
 -1008u^4-62064u^3-1300348u^2-9792796u-10948704<0.
\]
By uniqueness of the positive root, any hypothetical equality family for \(h=2\) and \(k\geq20\) must have
\[
 9k<y<13k,\qquad 10k+2<n<14k+2<15k.
 \qquad\text{(15)}
\]

We next show that Lemma 2 applies to both layers in this range. In (9), \(3m-nx>m\), because \(2m-nx=n(k-1)+2>0\). Also \(ny+m>m\), and \(y\geq1\). Thus
\[
 M>\frac{ym}{2(2y+1)}\geq\frac m6,\qquad
 N>\frac{(y+2)m}{2(2y+1)}>\frac m4.
\]
Here \(n>10k+2\geq202\), so \(m/6>n+1\) (equivalently \(n^2-13n-10>0\)). Both layers contain more than \(n+1\) members. Lemma 2 implies that \(\Delta\) divides both \(k-a\) and \(l-a\), hence \(\Delta\mid 2\) and
\[
 \Delta^2\leq4.
 \qquad\text{(16)}
\]

Finally, (11) gives a conflicting lower bound on the gap. Set \(U=kl/n,\ V=(k-1)(l-1)/(n-1)\), so \(ab=U(c-V)\). Since \(c+1=a+b\),
\[
\begin{aligned}
 \Delta^2
    &=(c+1)^2-4U(c-V)\\
    &=(c+1-2U)^2+4U(1+V-U)\\
    &=(c+1-2U)^2+4U\frac{xy}{n(n-1)}.
\end{aligned}
\qquad\text{(17)}
\]
The last identity follows on putting \(1+V-U\) over the common denominator \(n(n-1)\). Using (15), \(U>k/15\), \(x/n=1-k/n>9/10\), and \(y/(n-1)=y/(k+1+y)>8/9\). The last inequality follows from \(y>9k\geq8(k+1)\) for \(k\geq20\). Therefore
\[
 \Delta^2\geq 4U\frac{x}{n}\frac{y}{n-1}>
       \frac{16k}{75}\geq\frac{64}{15}>4,
\]
contradicting (16). The exceptional cardinality has now been excluded for \(h=2\), as well as for \(h=1\) and all \(h\geq3\). This completes the proof of Theorem 1. \(\square\)

## 3. Exact checks and limits

The integer-eigenvalue step is not replaceable just by observing that the preceding rational formulas sometimes fail integrality. For example, the adjacent-size numerical parameters
\[
 (n,k,l,a,b)=(22,6,7,1,3)
\]
satisfy (4)--(7), with \(D=24\), \(c=3\), \(|\mathcal B|=176\), \(|\mathcal A|=56\), and \(\lambda_2=16\). These are hypothetical equality parameters, not an assertion that such a set family exists. Since \(\Delta=2\) would have to divide \(k-a=5\) by Lemma 2, the case is nevertheless impossible.

The accompanying `verify.py` uses exact Python integer and rational arithmetic, with no external packages. It checks the projection matrix pattern and projected-size polynomial values on a series of actual mixed-size positive-intersection families. It independently tests the numerical identities of the adjacent-size argument, the nonadjacent layer-count and moment equations, and the contradiction inequality for a finite range of parameters. It verifies the polynomial expansions in the difference-two argument as identities with integer coefficients, and recomputes every entry of the finite root-bracket table. The table itself is an explicit arithmetic certificate included in the proof; the other numerical tests serve as regressions only. No exhaustive search over families, and no unproved computational claim, is used in the theorem.

The proof specifically uses that there are at most two allowed member sizes: a quadratic in the projected size can vanish at both sizes arising from the members containing a fixed point. For three or more distinct allowed sizes, no such nonzero quadratic generally exists. The present note does not solve all positive two-intersection nonuniform families, nor assert a new result for zero-containing \(L\), vector spaces, or Snevily's full conjecture with arbitrary \(L,K\).

The bounded source check as of 2027-01-01 included the original conjecture's publisher abstract, subsequent scholarly statements and exact two-size and consecutive-size searches. It also included a scoped GitHub search with relevant fixed-file reads: the public formal-library files [10] contain the conjecture and known bounds, and [11] and [12] concern the already-published results of [4] and [5]. No prior proof of the exact two-size positive-intersection assertion above was identified in that check. This is not a claim of exhaustive priority, external peer review, or machine formalization of the proof.

## References

[1] H. S. Snevily. A generalization of the Ray--Chaudhuri--Wilson theorem. *Journal of Combinatorial Designs* **3** (1995), 349--352. DOI: [10.1002/jcd.3180030505](https://doi.org/10.1002/jcd.3180030505). The original conjecture is available in the [publisher abstract](https://onlinelibrary.wiley.com/doi/abs/10.1002/jcd.3180030505); the full original article was not available in the source check.

[2] D. K. Ray-Chaudhuri and R. M. Wilson. On \(t\)-designs. *Osaka Journal of Mathematics* **12** (1975), 737--744. See the explicit classical theorem restatement in [4, Theorem 1.1].

[3] H. S. Snevily. A sharp bound for the number of sets that pairwise intersect at \(k\) positive values. *Combinatorica* **23** (2003), 527--533. DOI: [10.1007/s00493-003-0031-2](https://doi.org/10.1007/s00493-003-0031-2). The positive-intersection bound is restated in [5, Theorem 1.6].

[4] J. Gao, H. Liu and Z. Xu. Stability through non-shadows. *Combinatorica* **43** (2023), 1125--1137. DOI: [10.1007/s00493-023-00053-4](https://doi.org/10.1007/s00493-023-00053-4). [arXiv:2212.07821v2](https://arxiv.org/abs/2212.07821v2), especially Theorems 1.4--1.5 and Corollary 1.6.

[5] J. Liu, G. Yu, L. Feng and Y. Wu. Snevily's conjecture about \(L\)-intersecting families on set systems and its analogue on vector spaces. [arXiv:2403.04139v1](https://arxiv.org/abs/2403.04139v1), 2024, Theorems 1.6 and 1.9, Conjecture 1.7.

[6] K.-W. Hwang and N. N. Sheikh. Intersection families and Snevily's conjecture. *European Journal of Combinatorics* **28** (2007), 843--847. DOI: [10.1016/j.ejc.2005.11.002](https://doi.org/10.1016/j.ejc.2005.11.002). Consecutive-\(K\) bound as restated in [7, Theorem 1.6] and [8, Theorem 1.7].

[7] R. X. J. Liu and K.-W. Hwang. A new Alon--Babai--Suzuki-type inequality on set systems. *Journal of Inequalities and Applications* **2013** (2013), article 171. DOI: [10.1186/1029-242X-2013-171](https://doi.org/10.1186/1029-242X-2013-171), particularly [Theorem 1.6](https://link.springer.com/article/10.1186/1029-242X-2013-171).

[8] R. X. J. Liu, K.-W. Hwang and Y. Kim. A note on Snevily's conjecture in set systems. *Advanced Studies in Contemporary Mathematics* **27** (2017), 85--89. DOI: [10.23001/ascm2017.27.1.85](https://doi.org/10.23001/ascm2017.27.1.85); [society PDF](https://jangjeonopen.or.kr/public/upload/1488928340-ascm2017-1-%20%288%29.pdf), pp. 85--86, Conjectures 1.1--1.2 and Theorems 1.7--1.9.

[9] J. Liu and G. Yu. Snevily conjecture on vector spaces over finite fields. *European Journal of Combinatorics* **135** (2026), 104368. DOI: [10.1016/j.ejc.2026.104368](https://doi.org/10.1016/j.ejc.2026.104368), Conjecture 1.2.

[10] Public `formal-papers` repository, fixed revision `8391c739c56881e15eedc60678b787bd7d558f9f`, [Snevily.lean](https://github.com/google-deepmind/formal-papers/blob/8391c739c56881e15eedc60678b787bd7d558f9f/PaperLib/Combinatorics/SetFamily/Snevily.lean) and [SnevilyIntersecting.lean](https://github.com/google-deepmind/formal-papers/blob/8391c739c56881e15eedc60678b787bd7d558f9f/PaperLib/Combinatorics/SetFamily/SnevilyIntersecting.lean), prior definitions and known results.

[11] Public `formal-papers-2022` repository, fixed revision `3945eb921d3385b07ded8c4eca6bd2645f624f10`, [arXiv:2212.07821 documentation](https://github.com/google-deepmind/formal-papers-2022/blob/3945eb921d3385b07ded8c4eca6bd2645f624f10/arxiv/2212.07821/README.md), existing results of [4].

[12] Public `formal-papers-2024` repository, fixed revision `fa87d36320a2618e0579d4e98164f5dd451ec118`, [arXiv:2403.04139 documentation](https://github.com/google-deepmind/formal-papers-2024/blob/fa87d36320a2618e0579d4e98164f5dd451ec118/arxiv/2403.04139/README.md), existing results of [5].

[13] O. Ahmadi and H. Norouzi. Triangular tensors and set-intersection problems. [arXiv:2508.13809v2](https://arxiv.org/abs/2508.13809v2), 2025, [Section 3.1, Theorems 1--2](https://arxiv.org/html/2508.13809v2#S3.SS1).
