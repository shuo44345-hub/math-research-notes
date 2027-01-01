---
title: "Nontrivial odd perfect polynomials over F2 have at least six distinct irreducible factors"
date: "2027-01-01"
---

## Abstract

For a nonzero polynomial \(A\in\mathbb F_2[X]\), let \(\sigma(A)\) be the sum of its monic divisors. We prove that if \(A\ne 1\), \(\sigma(A)=A\), and \(\gcd(A,X(X+1))=1\), then \(A\) has at least six distinct irreducible factors. The new step is the exclusion of exactly five factors, with no a priori restriction on degrees or exponents. A derivative inequality and a leading-term calculation bound the possible relative degrees and the entries of a five-by-five divisor-incidence matrix. An exact finite classification of these matrices leaves fourteen labeled possibilities in three families. Elementary congruences exclude all three families. The finite certificate is included in a standalone Python program using only integer arithmetic; it does not search through bounded-degree polynomials. This improves the known four-factor exclusion, but does not settle Canaday's general conjecture.

## 1. Statement and context

Write \(\omega(A)\) for the number of distinct monic irreducible factors. Since every nonzero polynomial over \(\mathbb F_2\) is monic, the divisor sum is unambiguous. Call \(A\) perfect if \(\sigma(A)=A\), and odd if \(\gcd(A,X(X+1))=1\).

**Theorem 1.** Every nontrivial odd perfect polynomial over \(\mathbb F_2\) satisfies \(\omega(A)\ge 6\).

Canaday's 1941 conjecture asks whether \(1\) is the only odd perfect polynomial [1]. It is stated explicitly in [3, p. 132] and [4, author manuscript p. 1]. The 2007 and 2009 papers of Gallardo and Rahavandrainy excluded three and four distinct irreducible factors, respectively; the two-factor case was already treated by Canaday [2, 3]. Their 2007 result also excludes at most nine distinct factors when all exponents are exactly two [2, Theorem 5.5]. The square-free-root restriction is essential in that separate result. Cengiz, Pollack and Treviño proved the nonexistence of odd perfect polynomials of degree at most 200, and recorded the bound of twelve on the number of factors counted with multiplicity [4, Theorems C and 1.2]. The 2023 paper [5, p. 2] still records the lower bound \(\omega(A)\ge5\). A November 2026 preprint [6, Theorem 1] addresses the different invariant of largest irreducible-factor degree, and asserts that it is at least twenty. The recent work [7] addresses the special case in which all exponents are two.

Here we exclude \(\omega(A)=5\) for arbitrary positive degrees and exponents. The previously known theorem \(\omega(A)\ge5\) then implies Theorem 1. We use the old divisor-factorization approach of [3, Sections 2–4], but bound and classify the five-factor incidence matrices without a bound on absolute degrees. The proof is computer-assisted at the explicit finite classification in Section 5. The other reductions and every elimination of a surviving incidence family are given algebraically.

## 2. Preliminary identities

Suppose for a contradiction that there is an odd perfect polynomial

\[
A=\prod_{i=1}^{5}P_i^{h_i},
\]

where the \(P_i\) are distinct irreducible polynomials, \(h_i\) are positive integers, and \(d_i=\deg P_i\ge2\). Oddness means that \(P_i(0)=P_i(1)=1\).

All \(h_i\) are even: if one were odd, its divisor sum would vanish at \(0\), so that \(\sigma(A)(0)=0\ne A(0)\). This is the familiar square condition [3, Lemma 2.6]. Multiplicativity of \(\sigma\), unique factorization, and \(\sigma(P_i^{h_i})\equiv1\pmod{P_i}\) give nonnegative integers \(a_{ij}\) such that

\[
\sigma(P_i^{h_i})=\prod_{j=1}^{5}P_j^{a_{ij}},
\qquad a_{ii}=0,\qquad
\sum_i a_{ij}=h_j,\qquad
\sum_j a_{ij}d_j=h_i d_i.                 \tag{1}
\]

The convention is that the row index is the source polynomial of a divisor sum and the column index is the factor it produces.

### 2.1. A derivative bound on each row

For \(h_i=2m\), formal differentiation in characteristic two gives

\[
\left(\sigma(P_i^{2m})\right)'
 =P_i'\left(1+P_i+\cdots+P_i^{m-1}\right)^2.
                                                        \tag{2}
\]

The two polynomials \(F(Y)=1+Y+\cdots+Y^{2m}\) and \(G(Y)=1+Y+\cdots+Y^{m-1}\) are coprime over \(\mathbb F_2\). In fact, a common root cannot be \(0\) or \(1\), since \(F(0)=F(1)=1\), and any other common root would have multiplicative order dividing both \(2m+1\) and \(m\), which are relatively prime. Substitution of \(P_i\) into a Bezout identity shows that \(F(P_i)\) and \(G(P_i)\) are coprime as well.

The irreducible polynomial \(P_i\) is separable, so \(P_i'\ne0\) and \(\deg P_i'<d_i\). By (2), for every \(j\) with \(a_{ij}>0\), the \(P_j\)-valuation of the derivative equals that of \(P_i'\). Differentiation of the product on the right of (1) shows that this valuation is at least \(a_{ij}-1\) when \(a_{ij}\) is odd and at least \(a_{ij}\) when it is even. Thus

\[
\sum_j\bigl(a_{ij}-(a_{ij}\bmod 2)\bigr)d_j
 \le \deg P_i'<d_i.
\]

Subtracting this inequality from the last equation of (1) yields the strict necessary condition

\[
(h_i-1)d_i<
 \sum_{j:\,a_{ij}\ \mathrm{odd}}d_j.                        \tag{3}
\]

In particular, if \(a_{ij}>1\), its contribution to the preceding sum of even parts is at least \(2d_j\), so that

\[
a_{ij}>1\quad\Longrightarrow\quad d_i>2d_j.             \tag{4}
\]

The last implication is already Canaday's degree restriction as formulated in [3, Lemma 2.2]. We retain the stronger row-level inequality (3), which also bounds all the even parts jointly.

### 2.2. Leading terms at infinity

The perfectness identity can be written, in the field of Laurent series in \(X^{-1}\), as

\[
\prod_i(1+P_i^{-1})
 =\prod_i(1+P_i^{-(h_i+1)}).                             \tag{5}
\]

This follows from the geometric sum for each prime power, divided by \(P_i^{h_i}\). Put \(d=\min_i d_i\). The right side has constant term one and no nonconstant term of order less than \(3d\) in \(X^{-1}\), because \(h_i\ge2\). The coefficient of \(X^{-d}\) on the left is the number of primes of degree \(d\), taken modulo two. That number is therefore even, as also established in [3, Lemma 2.8]. With five primes it must be either two or four.

In the two-minimum case, denote those primes by \(P,Q\), each of degree \(d\). They are distinct and monic, so the polynomial \(P+Q\) has degree \(\delta<d\). It vanishes at \(0\) and \(1\), and is nonzero, so \(2\le\delta\le d-1\). We have

\[
(1+P^{-1})(1+Q^{-1})=1+\frac{P+Q+1}{PQ}.
\]

Its first nonconstant Laurent term has exact order \(2d-\delta\) and coefficient one. If all three remaining prime degrees were greater than this order, (5) would be impossible. Thus their least degree \(e\) obeys

\[
d<e\le 2d-\delta<2d.                                    \tag{6}
\]

Furthermore, when this third degree is unique among the three remaining degrees, we have

\[
e=2d-\delta.                                            \tag{7}
\]

Indeed if \(e<2d-\delta\) and the degree \(e\) occurs only once, the term of order \(e\) on the left of (5) cannot cancel. All orders just compared are less than \(3d\), so the right side cannot provide such a term.

### 2.3. Other old restrictions

We shall use three further elementary implications from [3]:

* If \(\sigma(P_i^{h_i})=P_j\), then \(P_i\) cannot divide \(\sigma(P_j^{h_j})\) (Lemma 2.4, p. 134). Directly, \(P_j\equiv 1\pmod{P_i}\), and \(h_j\) is even.
* Distinct odd irreducibles cannot have equal divisor sums at positive even powers (Lemma 2.5, pp. 134–135). The exception in that lemma involves only the two linear primes, which are excluded here.
* Two distinct irreducibles of the same degree cannot divide each other's divisor sum at exponent two (Lemma 2.7, p. 136; already in [2, Lemma 4.1]). To see this, if \(U,V\) have degree \(r\) and each divides \(1+\) the other \(+\) its square, both divide \(1+(U+V)+(U+V)^2\), whose degree is strictly less than \(2r\); it is nonzero. This is impossible.

For the finite certificate we use the first restriction only for a row with sum exactly one; we do not assume it for a single target of arbitrary multiplicity.

## 3. Exclusion of four primes of minimum degree

Suppose that four primes have degree \(d\), and denote the remaining prime by \(T\), of degree \(D>d\). By (4) all entries from a minimum-degree source are zero or one. The exponent \(h_T\) of \(T\) is consequently either two or four, since its only possible incoming factors are from those four sources.

At least one minimum-degree prime produces \(T\). The degree equation of that row in (1), divided by \(d\), shows that \(r=D/d\) is an integer (its other outputs all have degree \(d\)). Hence \(r\ge2\). Applying (3) to \(T\) gives

\[
(h_T-1)r<4.
\]

It follows that \(h_T=2\) and \(r=2\) or \(3\). Exactly two of the four minimum-degree sources produce \(T\), each with multiplicity one. The other two, call them \(C,D_0\), do not produce \(T\); their rows consist of at most three other minimum-degree factors, each with multiplicity at most one. Their exponents are therefore both two.

If \(r=2\), (4) prohibits all repeated factors in the divisor sum of \(T^2\), so its degree \(4d\) requires all four minimum-degree factors exactly once. A minimum-degree source producing \(T\) has exponent either two or four, by its row-degree equation. It cannot have exponent two, since this would mean its divisor sum equals \(T\), which cannot then return that source by Section 2.3. Both sources producing \(T\) thus have exponent four and each receives a factor from all four other sources, all with multiplicity one. In particular there is a minimum-degree prime \(B\) dividing both \(\sigma(C^2)\) and \(\sigma(D_0^2)\).

If \(r=3\), apply (3) to \(T\) again. The odd entries in its row must account for a total degree strictly greater than \(3d\), so all four entries are odd. Their sum is \(6\), by the degree of \(\sigma(T^2)\). They must be \(3,1,1,1\) in some order. The prime receiving multiplicity three from \(T\) cannot be either nonproducer \(C,D_0\), since both have exponent two. Thus the other source producing \(T\), call it \(B\), receives multiplicity one from \(T\), plus at most three single copies from the other minimum-degree sources. Its exponent is at most four, and is at least four since its row produces a factor of degree \(3d\) and the exponent is even. Its exponent is exactly four, so it receives all three other minimum-degree sources. Again \(B\) divides both \(\sigma(C^2)\) and \(\sigma(D_0^2)\).

In either case \(B,C,D_0\) are distinct odd irreducibles of degree \(d\). In the field \(\mathbb F_2[X]/(B)\) the residues of \(C,D_0\) both satisfy \(Y^2+Y+1=0\). They are primitive cube roots, so either they coincide or their sum is one. Consequently \(B\) divides \(C+D_0\) or \(C+D_0+1\). Both polynomials have degree less than \(d\), and both are nonzero (the first since \(C\ne D_0\), and the second by evaluation at zero). This is a contradiction. Compare [7, Lemma 2.10] in its special-polynomial setting.

## 4. Bounding all matrices in the two-minimum case

It remains to consider precisely two minimum-degree primes. Label the five primes \(P,Q,R,S,T\), and their degrees \(d,d,e,f,g\) respectively, where

\[
d<e<2d,\qquad e\le f\le g
\]

by (6). Set \(K=2d+e\); in particular \(K<4d\) and \(K<3f\).

First, each of the first three sources \(P,Q,R\) must produce at least one of \(S,T\). All their row entries are zero or one by (4). If \(P\) (or \(Q\)) did not produce either large source, its output degree would belong to \(\{0,d,e,d+e\}\), none of which is a positive even multiple of \(d\), since \(d<e<2d\). If \(R\) did not produce either, its total output degree would be at most \(2d<2e\), also impossible.

Applying (3) to the last source gives \(g<K+f\). We claim that

\[
f<K,\qquad g<K+f,\qquad f<4d,\qquad g<8d.                \tag{8}
\]

For if \(f\ge K\), then \(g<K+f\le2f\). All incoming multiplicities to \(S\) are at most one by (4), including from \(T\). The incoming multiplicities to \(T\) are at most one since \(g\) is the largest degree. Therefore \(h_S,h_T\in\{2,4\}\). If \(h_S=4\), (3) implies \(3f<K+g<2K+f\le3f\), a contradiction. If \(h_T=4\), it implies \(3g<K+f\le2f\le2g\), also impossible. Hence both exponents equal two. Each of these two sources must produce the other: otherwise its odd-entry sum in (3) is at most \(K\le f\le g\). These mutual productions use two of the four incoming multiplicity units available in the two large columns. Only two units remain, yet each of the first three sources must produce at least one of them, as we just proved. This is impossible. So \(f<K\), proving (8).

We now bound the multiplicities and the exponents uniformly in the unknown scale \(d\). The stronger even-part inequality from Section 2.1 gives

\[
\begin{array}{ll}
a_{ij}\le1& (i=1,2,3),\\
a_{4j}\le3& (j=1,2,3),\\
a_{45}\le1,&\\
a_{5j}\le7& (j=1,2,3),\\
a_{54}\le3.&
\end{array}                                             \tag{9}
\]

For the two middle lines concerning the first three columns, any entry at least four in row \(4\) contributes at least \(4d\) to the even-part sum, contradicting \(f<4d\); and any entry at least eight in row \(5\) similarly contradicts \(g<8d\). The last line follows from \(g<K+f<4f\), as an entry at least four would contribute at least \(4f\). The entry \(a_{45}\) is at most one by (4).

For the exponents in the first two rows, the total degree of their bit-valued output is at most \(d+e+f+g<15d\). In the third row the total is at most \(2d+f+g<14d<14e\). Thus \(h_1,h_2\le14\) (a loose bound), and \(h_3\le12\). Also, (3) gives

\[
(h_4-1)f<K+g<2K+f<7f.
\]

Therefore \(h_4\le6\), and \(h_5\le4\) since each incoming entry to the largest prime is at most one. All are positive and even. In summary the exponent ranges are

\[
(h_1,h_2,h_3,h_4,h_5)
 \in \{2,4,\ldots,14\}^2
 \times\{2,4,\ldots,12\}
 \times\{2,4,6\}\times\{2,4\}.                           \tag{10}
\]

These bounds do not bound \(d\), and cover both the cases \(g\le2d\) and \(g>2d\), and both possibilities \(h_1=2\) or \(h_1>2\) (likewise for \(h_2\)).

We can also restrict the first two rows: their upper supports (their subsets of \(R,S,T\)) are different. If the supports were the same, their degree equations would differ only by the respective bits recording the other minimum-degree prime. Since \(h_1,h_2\) are even, these bits and the two exponents would be equal. If both bits were zero, the two divisor sums would coincide, contrary to [3, Lemma 2.5]. If both bits were one, with common exponent \(h\), we would have

\[
P\,\sigma(P^h)=Q\,\sigma(Q^h).
\]

But the polynomial \(W(Y)=Y+Y^2+\cdots+Y^{h+1}\) cannot take the same value at distinct monic \(P,Q\) of degree \(d\). Indeed \(P+Q\ne0\), and

\[
\frac{P^k+Q^k}{P+Q}
 =\sum_{j=0}^{k-1}P^{k-1-j}Q^j
\]

has degree at most \((k-1)d\), with leading coefficient one if \(k\) is odd. Since \(h+1\) is odd, the highest term in \((W(P)+W(Q))/(P+Q)\) has degree \(hd\), larger than the degree of any contribution from \(k\le h\). Hence the quotient is nonzero. This proves the upper-support restriction.

### 4.1. Why there is a unique degree ratio to compute

For a hypothetical counterexample the directed graph of positive entries \(a_{ij}\) is strongly connected. Give its edge \(i\to j\) weight \(a_{ij}d_j\). The degree and column equations in (1) imply equal incoming and outgoing weight at each vertex. In the acyclic graph of strongly connected components, a sink component has no outgoing edge, so by balance it has no incoming edge either. Repeating this observation shows that there are no edges between distinct components. If there were more than one component, the product \(\prod_{i\in C}P_i^{h_i}\) over any component \(C\) would itself be an odd perfect polynomial, by (1); its number of distinct factors would be smaller than five. This contradicts the known exclusion of one through four distinct factors [1–3]. Thus the graph is strongly connected.

Put \(M=(a_{ij})\). The homogeneous linear system

\[
(\operatorname{diag}(h)-M)\,\mathbf d=0                  \tag{11}
\]

has a one-dimensional kernel over the reals, for any actual counterexample. To prove this, let \(\mathbf w\) be in that kernel and put \(u_i=w_i/d_i\), using the positive degree solution. The equations become

\[
u_i=\sum_j\frac{a_{ij}d_j}{h_i d_i}\,u_j.
\]

The coefficients are nonnegative and sum to one. At a maximum of the real values \(u_i\), all terms with positive coefficient must also be maxima. Strong connectivity propagates this maximum to every vertex. Thus \(\mathbf w\) is a scalar multiple of \(\mathbf d\).

Normalize \(d_1=d_2=1\), leaving unknowns \(x=e/d,\ y=f/d,\ z=g/d\). The resulting three-column coefficient matrix has rank three: a null vector in these three columns would extend to a vector in the kernel of (11) with first two coordinates zero, impossible unless it is zero. Its first two rows, on these three columns, are nonzero different bit vectors (the upper supports just proved), so are linearly independent. Hence the first two equations together with at least one of the last three determine \(x,y,z\) by a nonsingular three-by-three system. They are computed exactly by Cramer's rule. No degree ratio is assumed to be integral, and no upper limit on the denominator of the normalized ratio is imposed.

## 5. Exact finite incidence classification

We give an auditable exhaustive certificate, operating only on the bounded data (9)–(10), under the direction convention in (1). It establishes the following finite assertion: all matrices and positive degree solutions of the necessary conditions retained below are precisely the fourteen labeled possibilities in the table after the procedure. This assertion is a necessary-condition classification, not a claim that any of the fourteen matrices can be realized by actual irreducible polynomials.

The enumeration is implemented in the accompanying standalone file **verify_canaday_five_factors.py**. Here is the complete procedure (the variable names in the program use zero-based indices, but the mathematical description below uses indices one through five).

1. Enumerate all bit-valued first three rows with zero diagonal and at least one of the last two entries equal to one. Discard choices where the first two upper supports are the same.
2. Enumerate \(h_1,h_2,h_3\) in (10). In the normalized equation for row \(i\), the coefficients of \(x,y,z\) are \(a_{ij}-h_i\mathbf 1_{\{i=j\}}\) for \(j=3,4,5\), and the right side is \(h_i\mathbf 1_{\{i\le2\}}-a_{i1}-a_{i2}\). If the first three equations are nonsingular on these variables, solve them now by Cramer's rule, and discard any solution outside

   \[
   1<x<2,\qquad x\le y\le z,\qquad y<2+x,\qquad z<2+x+y.    \tag{12}
   \]

   When the first three equations are singular, defer the degree calculation to step 4; do not discard because of this singularity.
3. Enumerate \(h_4,h_5\) in (10). The entries \(a_{45},a_{54}\) are forced by the column sums: \(a_{45}=h_5-\sum_{i=1}^3a_{i5}\), \(a_{54}=h_4-\sum_{i=1}^3a_{i4}\). Require \(0\le a_{45}\le1\), \(0\le a_{54}\le3\). Enumerate \(a_{41},a_{42},a_{43}\in\{0,1,2,3\}\). These fix \(a_{5j}=h_j-\sum_{i=1}^4a_{ij}\) for \(j=1,2,3\); require each to belong to \(\{0,\ldots,7\}\). Diagonal entries are zero. Thus all five rows and column sums have now been specified.
4. If the degree solution was deferred, use the first two equations together with row four, or, if still singular, row five. Discard if both choices are singular (Section 4.1 proves that this cannot discard a hypothetical counterexample). Test (12), and test all five degree equations. Cramer's rule gives a ratio \((1,1,x,y,z)\) of rational numbers; all tests use the corresponding primitive integer vector obtained by clearing denominators and dividing by the positive greatest common divisor. They are homogeneous tests.
5. Test (4), and then (3), on every row. Discard if there is a row with sum exactly one and its target returns a positive entry to that source. Discard equal rows, which would give equal divisor sums. Finally discard a mutual pair of positive entries whose source and target have equal degree and both exponents two. These are the restrictions in Section 2.3. Each test is necessary; failing one cannot remove the true incidence matrix of a counterexample.

There are no polynomial evaluations or degree searches in these loops. Each candidate is an integer matrix of the bounded sizes proved in Section 4. A solver may skip rank-deficient equations only as described in steps 2 and 4. This is a complete finite enumeration, not a finite numerical test extrapolated to unbounded degrees.

The program reports the following exact stage counts with the loop order and pruning above:

| Stage | Count |
|---|---:|
| Small-row/exponent triples | 423360 |
| Completions with prescribed column sums | 562252 |
| Completions with an admissible ratio solution | 181228 |
| All five degree equations satisfied | 3494 |
| Strict repeated-factor test | 1120 |
| Derivative parity test | 18 |
| Singleton no-return test | 18 |
| Unequal divisor-sum rows test | 14 |
| Equal-degree square reciprocal test | 14 |

Every surviving exponent tuple is \((4,4,4,2,2)\). The following table lists the exact matrices compactly, in the prime order \(P,Q,R,S,T\); the entries of each row are shown in the same column order. All entries are single digits.

| Primitive degree ratio | Rows of a representative family | Additional labels |
|---|---|---|
| \((3,3,4,8,8)\) | \(00101,\ 00110,\ 00011,\ (a,4-a,1,0,0),\ (4-a,a,1,0,0)\), \(a=1,3\) | Also interchange \(S,T\) (rows and columns); 4 labeled matrices |
| \((3,3,4,5,8)\) | \(01110,\ 00101,\ 01011,\ 11100,\ 31100\) | Also interchange \(P,Q\); 2 labeled matrices |
| \((3,3,5,7,7)\) | \(00101,\ 00110,\ 11011,\ (a,3-a,1,0,0),\ (3-a,a,1,0,0)\), \(a=0,1,2,3\) | Also interchange \(S,T\); 8 labeled matrices |

In the digit-string notation, for example, \(00101\) is \((0,0,1,0,1)\). Every vector is a primitive ratio, not a specified vector of absolute degrees. The integer certificate explicitly expands the table with its simultaneous relabelings, compares the resulting set to the entire enumeration output, and checks that the cardinality is fourteen; it also reports the entire list of labeled matrices. The retained matrices have positive strongly connected incidence graphs (checked in the program); strong connectivity was needed to justify solving the degree ratios, not to guess them. The arithmetic and set comparison are exact. The output is included in **canaday_verification.txt**.

## 6. Algebraic exclusion of all surviving families

For clarity write

\[
\Phi_3(Y)=Y^2+Y+1,\qquad
\Phi_5(Y)=Y^4+Y^3+Y^2+Y+1.
\]

For every odd irreducible \(U\) dividing \(\Phi_\ell(V)\), with \(\ell=3\) or \(5\), the residue of \(V\) in \(\mathbb F_2[X]/(U)\) has exact multiplicative order \(\ell\): it satisfies \(V^\ell=1\), and the residue \(1\) cannot be a root of \(\Phi_\ell\).

### 6.1. Primitive degree ratio \(3,3,4,8,8\)

Relabel \(S,T\) if necessary to put the first family in the form

\[
\Phi_5(P)=RT,\qquad
\Phi_5(Q)=RS,\qquad
\Phi_5(R)=ST.
\]

The remaining two rows need not be specified for this contradiction. The degrees of \(P,R,T\) are \(3b,4b,8b\) for a positive integer \(b\): since the displayed ratio is primitive, an integer degree vector proportional to it has an integer scale.

Both \(P\) and \(R\) have primitive fifth-root residues modulo \(T\). All four nonidentity fifth roots are powers of one primitive root. Thus the relation between the residues of \(P,R\) forces at least one of

\[
P+R,\quad R+P^2,\quad P+R^2,\quad PR+1
\]

to be divisible by \(T\). Each is nonzero, by distinct irreducibility and positive degree. Their degrees are at most \(4b,6b,8b,7b\), respectively. Each vanishes at zero since \(P,R\) are odd. A nonzero polynomial divisible by a degree-\(8b\) odd irreducible and by \(X\) must have degree at least \(8b+1\). This contradicts all four degree bounds.

### 6.2. Primitive degree ratio \(3,3,4,5,8\)

Using the possible interchange of \(P,Q\), put the second family in the displayed representative form. Its first three rows give

\[
\Phi_5(P)=QRS,\qquad
\Phi_5(Q)=RT,\qquad
\Phi_5(R)=QST.
\]

Thus \(Q,R\) both have primitive fifth-root residues modulo \(T\) and their degrees are \(3b,4b,8b\) as in Section 6.1 with \(Q\) in place of \(P\). The identical four polynomial relations and degree contradiction apply.

### 6.3. Primitive degree ratio \(3,3,5,7,7\)

Relabel \(S,T\) if necessary. The third family's first three rows are

\[
\Phi_5(P)=RT,\qquad
\Phi_5(Q)=RS,\qquad
\Phi_5(R)=PQST.
\]

Each of the last two rows contains \(R\) with positive multiplicity (in fact exactly one). Therefore \(R\) divides both \(\Phi_3(S)\) and \(\Phi_3(T)\).

In the finite field modulo \(R\), the residues of \(P,Q\) have order five and those of \(S,T\) have order three. Evaluation of the third equation modulo \(R\) gives \(PQST\equiv1\pmod R\). The product of the first two residues has order dividing five; the product of the other two has order dividing three. Since the products are inverses of one another and three and five are relatively prime, \(PQ\equiv1\pmod R\).

Put \(H=P+Q\). Modulo \(R\) we have \(H=P+P^{-1}\). Dividing \(\Phi_5(P)\equiv0\) by \(P^2\) in the residue field gives

\[
P^2+P+1+P^{-1}+P^{-2}=H^2+H+1=0\pmod R.
\]

But the degrees of \(P,Q,R,S,T\) are \(3b,3b,5b,7b,7b\), respectively, with positive integer \(b\). The third degree \(5b\) is unique, and (7) therefore implies \(\deg H=6b-5b=b\). The nonzero polynomial \(H^2+H+1\) has degree \(2b<5b=\deg R\); it cannot be divisible by \(R\). This is the final contradiction.

We have excluded every possible five-factor incidence matrix. The even number of minimum-degree factors gave the exhaustive split between Sections 3 and 4–6. Thus there is no odd perfect polynomial with exactly five distinct factors. Combining this with the older one-through-four-factor exclusion gives Theorem 1.

## 7. Reproduction and scope

The Python certificate is self-contained and uses only the standard library; no external packages, random samples, floating-point values, or downloaded factorization lists are used. Run:

    python3 verify_canaday_five_factors.py

In a normalized repository layout, the same verifier and log may be named `verify.py` and `verification.txt` respectively; run the verifier under its local filename.

The finite enumeration is an essential part of this computer-assisted proof, not an experimental search. It computes all possible bounded incidence structures that satisfy the stated necessary conditions, with exact homogeneous degree constraints; their realization by irreducibles is then ruled out mathematically. Independent internal implementations of the exact classification likewise obtained the same fourteen labeled matrices. This is a lower bound on the number of distinct prime factors, not an exclusion of all odd perfect polynomials, nor an assertion of a bound on their absolute degrees. In particular, six or more distinct factors remain outside the result. The old special-case stronger bound (all exponents two) and the old degree search are not claimed as new.

The available original and contemporary literature and one bounded GitHub code search were checked. The inspected [8] public report treats an earlier finite-degree obstruction and basic lower-factor obstructions, not the unrestricted five-factor case. No matching unrestricted exclusion was located in those searches. The comparison does not establish absolute priority. This note has undergone internal mathematical and exact-computation review; it is not represented as independently refereed or published in a journal.

## References

1. E. F. Canaday, *The sum of the divisors of a polynomial*, Duke Math. J. **8** (1941), 721–737. [DOI 10.1215/S0012-7094-41-00861-X](https://doi.org/10.1215/S0012-7094-41-00861-X). Original bibliographic identity verified; the original full text was not accessible in the available normal lookup. The conjecture and relevant classical lemmas are attributed explicitly in [2–4].
2. L. H. Gallardo and O. Rahavandrainy, *Odd perfect polynomials over F2*, J. Théor. Nombres Bordeaux **19** (2007), 165–174. [DOI 10.5802/jtnb.579](https://doi.org/10.5802/jtnb.579), [full text](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.579.pdf). Sections 2–5, especially Lemma 2.3 and Theorem 5.5.
3. L. H. Gallardo and O. Rahavandrainy, *There is no odd perfect polynomial over F2 with four prime factors*, Port. Math. **66** (2009), 131–145. [DOI 10.4171/PM/1836](https://doi.org/10.4171/PM/1836), [publisher full text](https://ems.press/content/serial-article-files/44623?nt=1). Lemmas 2.1–2.8, pp. 132–136, and Theorem 2.9, p. 136.
4. U. C. Cengiz, P. Pollack and E. Treviño, *Counting perfect polynomials*, Finite Fields Appl. **47** (2017), 242–255. [DOI 10.1016/j.ffa.2017.05.006](https://doi.org/10.1016/j.ffa.2017.05.006), [author full text](https://campus.lakeforest.edu/trevino/OddPerfectPolynomials.pdf), pp. 1–2, Theorems B, C, 1.2.
5. L. H. Gallardo and O. Rahavandrainy, *Some multiplicative functions over F2*, [arXiv:2301.05248v1](https://arxiv.org/pdf/2301.05248v1) (2023), p. 2.
6. D. Niedbala Giraudin, *On the largest irreducible factor of an odd perfect polynomial over F2*, [Hexagon 2611.00030v1](https://hexagonmath.org/2611.00030v1) (3 November 2026), [PDF](https://hexagonmath.org/pdf/2611.00030v1), Theorems 1–3. This is a public preprint claim about the maximum degree, distinct from the number of factors.
7. O. Rahavandrainy, *On special perfect polynomials over F2*, [arXiv:2606.08640v3](https://arxiv.org/abs/2606.08640v3) (17 October 2026).
8. Foundation-0/math0, public computational report [F2X Perfect Poly Report, pinned at 132750a34d2ca5705464a7a44b72fac8c0e2b652](https://github.com/Foundation-0/math0/blob/132750a34d2ca5705464a7a44b72fac8c0e2b652/studies/track-s22c-f2x-perfect-polynomials-frontier/F2X_PERFECT_POLY_REPORT.md), Pillar 4 (finite-degree and basic factor-count obstructions). No claim from this report is used in the proof.
