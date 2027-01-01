# Cubic multilinear polynomial images on upper triangular matrices over every field

**AI-assisted research note.** We prove the complete cubic case of the
2019 Fagundes--de Mello conjecture on images of multilinear polynomials
evaluated on upper triangular matrices, with no restriction on the size
or characteristic of the field. In particular the conclusion holds
over every finite field, including \(\mathbb F_2\), for matrices of
arbitrarily large size. This removes the condition \(|K|\geq n\) from
the previous cubic result. The general conjecture for arbitrary
multilinear degree over small fields is not resolved here. The proof
has had two independent internal AI mathematical reviews, not external
peer review, and we make no claim of absolute priority.

## 1. Statement and relation to previous work

For a field \(K\) and positive integer \(n\), let
\(T=UT_n(K)\) be the algebra of \(n\times n\) upper triangular
matrices, with its usual associative multiplication. Its Jacobson
radical \(J\) is the vector space of strictly upper triangular matrices.
Write \(E_{ij}\) for the matrix unit at row \(i\), column \(j\).
The image of a polynomial \(p\) evaluated on \(T\) is the set of all
its values, denoted \(p(T)\). The image is not in general a linear span.

A multilinear polynomial of degree three here means the formal
noncommutative polynomial
\[
 p(x,y,z)=a\,xyz+b\,xzy+c\,yxz+d\,yzx+e\,zxy+f\,zyx
\]
in the free associative algebra over \(K\), with each monomial using
each of the three variables once. We include the zero polynomial.
Put \(s=a+b+c+d+e+f\).

**Theorem 1.** Let \(K\) be any field and \(n\geq1\). For every such
polynomial \(p\), its image on \(UT_n(K)\) is
\[
 p(T)=
 \begin{cases}
 T,&s\neq0,\\
 \{0\},&p=0,\\
 J,&s=0,\ p\neq0 .
 \end{cases}
\]
The case \(n=1\) is included, with \(J=\{0\}\). In particular, for
all cubic multilinear polynomials the image is a vector space over
\(K\).

Fagundes and de Mello [1] formulate the conjecture on upper triangular
matrices in Conjecture 1 (and the equivalent description by powers
of \(J\) in Conjecture 7). In [1, Theorem 2(2) and Theorem 11] they
give the cubic classification under the assumption \(|K|\geq n\),
using a diagonal matrix with \(n\) distinct diagonal entries.
The quadratic case is already proved over arbitrary fields in
[1, Proposition 9]. Arbitrary multilinear degree over infinite
fields is covered by Gargate and de Mello [2, Theorem 4.3 of the
preprint]. Luo and Wang [3, Theorem 1.1] also prove the general-degree
classification if \(|K|>n(n-1)/2\); this is the strict inequality
as stated in their published theorem. Chen, Luo and Wang
[4, Theorem 1.3] weaken the field-size condition for arbitrary
degree to \(|K|\geq n\). Their discussion immediately after that
theorem identifies the removal of this condition in the cubic
case as a remaining difficulty. The more recent generalized
multilinear result of Chen and Wang [5, Theorem 1] has the same
field-size assumption.

Here we replace the distinct-diagonal evaluation by an alternating
diagonal and a fixed shift. The resulting bidiagonal recurrences are
surjective in every field. The reduction to a linear combination of
two Lie brackets by specialization at the identity, and the elementary
commutator argument, are already used in [1, Sections 4--5]; we repeat
them in our chosen bracket basis for a self-contained proof. The new
ingredient is the mixed-bracket evaluation over an alternating
two-value diagonal. We make no separate novelty claim about individual
fixed sizes for which specialized prior results exist.

## 2. Elementary reductions

If \(p=0\), its image is \(\{0\}\). If \(s\neq 0\), then
\[
                p(I,I,Z)=sZ
\]
for every \(Z\in T\), since the other two variables are identities.
This gives \(p(T)=T\), a previously known observation
[1, Proposition 8(1)].

Henceforth assume \(p\neq0\) and \(s=0\).
For upper triangular matrices, the \(i\)-th diagonal entry of a
product is the product of the corresponding diagonal entries,
independently of the order of the three matrices. It follows that
every evaluation of \(p\) has zero diagonal, so \(p(T)\subseteq J\).
It remains to prove that every element of \(J\) is a value of \(p\).

For \(n=1\) this already gives the asserted image, since \(J=0\).
Suppose \(n\geq2\). Use the commutator convention
\([A,B]=AB-BA\) and write
\[
                    S=\sum_{i=1}^{n-1}E_{i,i+1}.
\]
As in [1, Proposition 9], the map \(Z\mapsto [S,Z]\) from \(T\) onto
\(J\) is surjective over every field: for \(1\leq i<j\leq n\),
\[
                   [S,Z]_{ij}=Z_{i+1,j}-Z_{i,j-1}.
\]
Each target superdiagonal \(j-i=k\geq1\) specifies successive
differences in the entries of the \((k-1)\)-st superdiagonal of
\(Z\). Set the first such entry equal to zero and solve successively
for the remaining entries. The input superdiagonals are disjoint
for different \(k\), completing the surjectivity argument.

If any of the formal polynomials
\[
                  p(1,y,z),\quad p(x,1,z),\quad p(x,y,1)
\]
is nonzero, then it is a nonzero scalar multiple of the two-variable
commutator on its remaining variables, because its two coefficients
sum to \(s=0\). On evaluating the substituted variable at \(I\),
the surjectivity of the commutator just proved gives
\(J\subseteq p(T)\). Hence \(p(T)=J\) in this case as well.

Consider the only remaining case, when all three formal
specializations vanish. In the written coefficient order, comparing
the coefficients of \(yz\) in \(p(1,y,z)\), \(xz\) in \(p(x,1,z)\)
and \(xy\) in \(p(x,y,1)\) respectively gives
\[
                   a+c+d=0,\qquad
                   a+b+c=0,\qquad
                   a+b+e=0.
\]
Together with \(s=0\), these imply
\[
                  (a,b,c,d,e,f)
                 =(\lambda,\mu,-\lambda-\mu,\mu,
                           -\lambda-\mu,\lambda)
\]
for \(\lambda=a\), \(\mu=b\). Expansion of the two brackets yields
the formal identity
\[
          p(x,y,z)=\lambda [[x,y],z]+\mu [[x,z],y],
          \qquad (\lambda,\mu)\neq(0,0).
\]
There is no division in this reduction, and it holds also in
characteristics two and three.

## 3. Choosing the bracket coefficients

Permuting variables preserves the image, since their matrix
arguments range independently over the same set \(T\).
We may arrange
\[
                  \lambda\neq0,\qquad \lambda+\mu\neq0.
\]
Indeed, if \(\lambda=0\), exchanging \(y,z\) switches
\(\lambda,\mu\) and gives the required two nonzero coefficients
\(\lambda\) and \(\lambda+\mu\). If \(\lambda\neq0\) but
\(\lambda+\mu=0\), exchanging \(x,y\) maps the coefficient pair to
\((-\lambda-\mu,\mu)=(0,\mu)\), and the previous exchange finishes.
For the latter rule, the Jacobi identity in an associative algebra
gives
\[
                   [[y,z],x]=[[x,z],y]-[[x,y],z].
\]
This identity follows by expanding the products and cancelling,
so is valid in any characteristic. In all cases we relabel the
resulting coefficient pair as \((\lambda,\mu)\).
This normalization is just a variable permutation; it does not
change the polynomial's image.

## 4. An alternating diagonal and the main recurrence

Fix the shift \(S\) from Section 2. Let
\[
          D=\operatorname{diag}(d_1,\ldots,d_n),
          \qquad d_i=\begin{cases}
             0,&i\text{ odd},\\
             1,&i\text{ even}.
          \end{cases}
\]
The diagonal uses only \(0,1\in K\). Set
\[
       \delta_i=d_{i+1}-d_i\quad(1\leq i<n),
       \qquad h_{ij}=d_j-d_i.
\]
Thus each \(\delta_i\) is nonzero, even in characteristic two.

We evaluate \(p\) at \(x=S\), \(y=D\), and an as yet unknown
upper triangular matrix \(Z=(Z_{ij})\) for \(z\).
The first commutator \([S,D]\) has entries \(\delta_i\) on
the first superdiagonal and zeros elsewhere. Therefore for \(i<j\),
\[
 \begin{aligned}
 [[S,D],Z]_{ij}
     &=\delta_i Z_{i+1,j}-\delta_{j-1} Z_{i,j-1},\\
 [[S,Z],D]_{ij}
     &=h_{ij}\bigl(Z_{i+1,j}-Z_{i,j-1}\bigr).
 \end{aligned}
\]
The first equation is obtained by multiplying \(Z\) on the
left and right by a matrix supported on the first superdiagonal.
The second follows from the diagonal identity
\([A,D]_{ij}=(d_j-d_i)A_{ij}\) and the formula for \([S,Z]\).
In particular,
\[
 \begin{aligned}
 p(S,D,Z)_{ij}
   &=(\lambda\delta_i+\mu h_{ij})Z_{i+1,j}\\
   &\quad-(\lambda\delta_{j-1}+\mu h_{ij})Z_{i,j-1}.
 \end{aligned}
 \tag{1}
\]
This entry formula holds for every \(1\leq i<j\leq n\).
The matrix has zero diagonal and zero entries below it.

We check both coefficients of the unknown entries in (1).
Write \(k=j-i\), so \(k\geq1\).

- If \(k\) is even, \(d_j=d_i\) and \(h_{ij}=0\).
  The two coefficient factors before the displayed subtraction
  are \(\lambda\delta_i\) and \(\lambda\delta_{j-1}\),
  which are nonzero since \(\lambda\neq0\).
- If \(k\) is odd, then \(d_j=d_{i+1}\) and
  \(\delta_{j-1}=\delta_i\), because \(j-1-i\) is even.
  Hence \(h_{ij}=\delta_i=\delta_{j-1}\).
  Both coefficient factors are
  \((\lambda+\mu)\delta_i\), nonzero by our normalization.

There is no dependence on which nonzero field elements differ
from \(0,1\); indeed \(0,1\) alone suffice. The signs in the
formulas need no exception in characteristic two.

Let \(A=(A_{ij})\in J\) be an arbitrary target matrix. For each
\(k\in\{1,\ldots,n-1\}\) put \(j=i+k\) and use the unknowns
\[
          u_i=Z_{i,i+k-1}\quad(1\leq i\leq n-k+1).
\]
Equation (1) for the \(k\)-th superdiagonal becomes
\[
      L_i u_{i+1}-R_i u_i=A_{i,i+k}
              \quad(1\leq i\leq n-k),
\]
where
\[
       L_i=\lambda\delta_i+\mu h_{i,i+k},\qquad
       R_i=\lambda\delta_{i+k-1}+\mu h_{i,i+k}.
\]
As just proved, each \(L_i\) (as well as each \(R_i\)) is nonzero.
Choose \(u_1=0\) and define successively
\[
                   u_{i+1}=L_i^{-1}(A_{i,i+k}+R_i u_i).
 \tag{2}
\]
No other equation uses this same set of unknowns except the
equations belonging to this \(k\)-th superdiagonal. Thus we can
apply (2) independently for every \(k\). This fixes all required
entries of \(Z\), from its diagonal to its \((n-2)\)-nd
superdiagonal; set its remaining entries to zero. The result is an
upper triangular matrix satisfying \(p(S,D,Z)=A\).

We have proved \(J\subseteq p(T)\) in the normalized bracket
case. Since variable permutations preserve the image and
\(p(T)\subseteq J\) was already known, the original polynomial
also has image \(J\). Together with the preceding reductions,
this completes the proof of Theorem 1.

## 5. Scope and exact regression checks

The main recurrence is uniform in \(n\) and is constructive over
any field. In particular, the proof applies to every finite
field of order \(q<n\), a range not covered by the general
field-size hypothesis in [4]. All cases for \(q\geq n\) and
infinite fields had already been established in the cited work.
We claim the full cubic case of the Fagundes--de Mello conjecture,
but not its arbitrary-degree version over finite small fields.
We do not address nonhomogeneous polynomials, polynomials with
involutions, or variants on other algebras.

The accompanying Python program performs exact, deterministic
regression checks in the prime fields of orders \(2,3,5\):
it checks the formal coefficient reductions and variable
permutation rule, constructs the matrices from (2), and evaluates
the two brackets by direct matrix multiplication for every
strictly upper triangular matrix unit together with dense
test targets in several matrix sizes. It also checks the
previously known shift-commutator branch. These finite checks do
not constitute the general proof; its validity over arbitrary
fields follows from the symbolic calculation above.

## References

[1] P. S. Fagundes and T. C. de Mello, *Images of multilinear
polynomials of degree up to four on upper triangular matrices*,
Operators and Matrices **13** (2019), 283--292.
DOI: [10.7153/oam-2019-13-18](https://doi.org/10.7153/oam-2019-13-18).
[Publisher PDF](https://files.ele-math.com/articles/oam-13-18.pdf).
Conjectures 1 and 7, Proposition 8, Proposition 9,
Theorems 2 and 11 (the cubic result on p. 288).

[2] I. G. Gargate and T. C. de Mello, *Images of multilinear
polynomials on n x n upper triangular matrices over infinite
fields*, Israel Journal of Mathematics **252** (2022), 337--354.
DOI: [10.1007/s11856-022-2350-2](https://doi.org/10.1007/s11856-022-2350-2).
[arXiv:2106.12726](https://arxiv.org/pdf/2106.12726),
Theorem 4.3.

[3] Y. Luo and Y. Wang, *On Fagundes-Mello conjecture*,
Journal of Algebra **592** (2022), 118--152.
DOI: [10.1016/j.jalgebra.2021.11.008](https://doi.org/10.1016/j.jalgebra.2021.11.008).
Theorem 1.1 in the published article gives the indicated strict
field-size hypothesis.

[4] Q. Chen, Y. Luo and Y. Wang, *Fagundes-Mello conjecture over
a finite field*, Finite Fields and Their Applications **105**
(2025), Article 102620.
DOI: [10.1016/j.ffa.2025.102620](https://doi.org/10.1016/j.ffa.2025.102620).
Theorem 1.3 and the paragraph following it, as given in the
[accessible publisher introduction](https://www.sciencedirect.com/science/article/abs/pii/S1071579725000504).

[5] Q. Chen and Y. Wang, *Images of generalized multilinear
polynomials on upper triangular matrix algebras*, Axioms **14**
(2025), Article 671.
DOI: [10.3390/axioms14090671](https://doi.org/10.3390/axioms14090671).
Theorem 1 and the conclusion.
