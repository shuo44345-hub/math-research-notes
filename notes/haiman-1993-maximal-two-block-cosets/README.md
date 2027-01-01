# Haiman's graded monomial-character conjecture on maximal two-block double cosets

Research note, 2 January 2027. This is a partial result on Conjecture 2.1 of Mark Haiman [1]. It is not a proof for arbitrary permutations, a claim of absolute priority, or a peer-reviewed publication.

## 1. Statement and scope

Use the type-A Hecke algebra over \(\mathbb C(q^{1/2})\) with generators \(T_s\) satisfying \(T_s^2=(q-1)T_s+q\). Write
\[
 K_w=q^{\ell(w)/2}C'_w=\sum_{x\le w}P_{x,w}(q)T_x.
\]
The irreducible characters are \(\chi_q^\lambda\), indexed by partitions of \(n\), and the virtual monomial characters \(\phi_q^\lambda\) are those of [1, Eq. (1.2)]. Equivalently, for \(A\) in the Hecke algebra,
\[
 \operatorname{ch}(A)=\sum_{\lambda\vdash n}\chi_q^\lambda(A)s_\lambda
 =\sum_{\lambda\vdash n}\phi_q^\lambda(A)h_\lambda.
\]
Here \(s_\lambda\) and \(h_\lambda\) denote the Schur and complete homogeneous symmetric functions. We call a polynomial centered at \(L/2\) symmetric unimodal if its coefficients, including zeros at the two ends of the range from degree \(0\) to degree \(L\), are symmetric and weakly increase up to the middle. We include the zero polynomial.

**Theorem.** Suppose \(w\in S_n\) and both \(w\) and \(w^{-1}\), in one-line notation, have at most one ascent. For every partition \(\lambda\vdash n\), \(\phi_q^\lambda(K_w)\) belongs to \(\mathbb Z_{\ge0}[q]\) and is symmetric unimodal about \(\ell(w)/2\). Equivalently, this holds on the maximal-length representatives of the double cosets of any two standard maximal parabolic subgroups of \(S_n\).

In fact we give the individual characters explicitly. Let \(J_d=S_d\times S_{n-d}\) be the parabolic with cut \(d\), and \(w_{J_d}\) its longest element. After possibly taking inverse and reversing the Dynkin diagram simultaneously on both sides, take the left and right cuts to be \(a,b\), with
\[
 1\le a\le b,\qquad a+b\le n.
\]
The double cosets are indexed by \(r=|[a]\cap w([b])|\), with \(0\le r\le a\). Define
\[
 L(r)=\binom n2-r(n-a-b+r),\qquad t=b-r.
\]
Use \([u]_q=1+q+\cdots+q^{u-1}\) for \(u\ge1\), \([0]_q=0\), \([u]_q!=\prod_{j=1}^{u}[j]_q\) including \([0]_q!=1\), and \(\genfrac{[}{]}{0pt}{}{u}{v}_q\) for the Gaussian binomial, zero for \(v<0\) or \(v>u\). Put
\[
 F=[a]_q![b-a]_q![n-b]_q!\genfrac{[}{]}{0pt}{}{b-r}{a-r}_q,\qquad
 E_i=q^{it}\genfrac{[}{]}{0pt}{}{b-i}{t}_q
               \genfrac{[}{]}{0pt}{}{n-r-i}{t}_q
 \quad(0\le i\le r),
\]
and \(E_i=0\) for \(i>r\). Then, for \(0\le i\le\lfloor n/2\rfloor\),
\[
 \chi_q^{(n-i,i)}(K_w)=F E_i,\qquad
 \phi_q^{(n-i,i)}(K_w)=F(E_i-E_{i+1}).                 \tag{1}
\]
For \(i=0\) we omit the zero part. All characters of either type indexed by more than two positive parts vanish on these elements. Formula (1) is an equality of polynomials in the Hecke parameter, not just a specialization at \(q=1\).

The original conjecture asks for all \(w\), not only this family. The case of the single partition of \(1\) is immediate. We work with \(n\ge2\). The new scope includes unbounded singular permutations and nonhook partitions, without restricting to a fixed rank, to \(q=1\), or to parabolic longest elements alone.

## 2. The maximal representative and its KL element

First work with normalized cuts \(a,b\) as above. For an arbitrary permutation \(x\), put \(s(x)=|[a]\cap x([b])|\). Left multiplication by \(J_a\) and right multiplication by \(J_b\) preserve \(s(x)\); conversely the four numbers of values in each of the two value blocks and two position blocks determine the double coset, so equality of \(s\) determines the double coset.

For \(0\le s\le a\), its unique longest permutation is
\[
 w_s=(n,\ldots,n-b+s+1,\ a,\ldots,a-s+1\
       \mid\ n-b+s,\ldots,a+1,\ a-s,\ldots,1),       \tag{2}
\]
with an empty range omitted. Indeed, there are \(b-s,s,n-a-b+s,a-s\) entries in the four respective intervals. Every terminal permutation for length-increasing left or right swaps within the respective parabolics must have descending position blocks and descending blocks in its inverse, and these force (2). From any permutation of this double coset such swaps terminate, increasing Bruhat order, at \(w_s\). Across the two position blocks, the only pairs in increasing order consist of a low value in the first block and a high value in the second, so
\[
 \ell(w_s)=L(s).
\]

For \(s<a\) we have \(w_{s+1}<w_s\). In (2), move the last entry of the first high interval across the first low interval to the cut, and the first entry of the last low interval across the second high interval toward the cut. Each move is by adjacent swaps of decreasing pairs. Swap the resulting adjacent decreasing pair across the cut; the result is \(w_{s+1}\). Thus each step decreases length and Bruhat order. The usual rank characterization of Bruhat order gives \(x\le w_r\) only if \(s(x)\ge s(w_r)=r\). Conversely \(s(x)\ge r\) implies \(x\le w_{s(x)}\le w_r\). Consequently
\[
 \{x:x\le w_r\}=\{x:s(x)\ge r\}.                     \tag{3}
\]

We recall the standard finite-field flag model of the Hecke algebra (Iwahori [2]; see also [3, §1.5]). For each prime power \(Q\), let \(\mathcal V\) be the complex functions on complete flags in \(\mathbb F_Q^n\), with its counting inner product. Endomorphisms commuting with \(G=GL_n(\mathbb F_Q)\) are kernels constant on flag-pair orbits. Its standard Hecke basis consists of the indicators of the relative positions \(x\in S_n\). In our convention the rank of the intersection of the \(i\)-space of the first flag with the \(j\)-space of the second is \(|[i]\cap x([j])|\). Composition of kernels sums over the middle flag; with no extra factor in this sum the basis has \(T_s^2=(Q-1)T_s+Q\). In particular these indicators are linearly independent. We use this model at infinitely many \(Q\) to prove equalities over the rational function field.

Define the following polynomials and Hecke elements:
\[
 p_d=[d]_q![n-d]_q!,\qquad C_d=\sum_{x\in J_d}T_x,\qquad
 p_{dr}=[r]_q![d-r]_q![n-d]_q! \quad(r\le d).
\]
For \(d=0\) use \(J_0=S_n\), so \(C_0\) is the full-group symmetrizer. We use the standard KL element of the parabolic longest element, \(C_d=K_{w_{J_d}}\), and the following elementary identities:
\[
 C_d^2=p_d C_d,\qquad
 \overline{C_d}=q^{-\ell_d}C_d,\qquad
 \ell_d=\binom n2-d(n-d).
\]
The bar sends \(q^{1/2}\) to \(q^{-1/2}\), \(T_s\) to \(T_s^{-1}\), and is a multiplicative algebra involution semilinear over the field. Also \(\overline{p_{dr}}=q^{-\ell_{dr}}p_{dr}\), where \(\ell_{dr}=\ell_d-r(d-r)\).

In the flag kernel model \(C_d\) is the indicator that the \(d\)-spaces of the two flags are equal. For \(r\le d\), \(C_d C_r/p_{dr}\) is the indicator that the second flag's \(r\)-space lies in the first flag's \(d\)-space: the numerator counts intermediate flags with those prescribed nested subspaces, with exactly \(p_{dr}(Q)\) choices if they are nested. The transposed identity applies to \(C_r C_d/p_{dr}\).

It follows from \(C_r^2=p_r C_r\) that
\[
 X=\frac{C_a C_r C_b}{p_{ar}p_{br}}                  \tag{4}
\]
is, at \(q=Q\), the kernel counting \(r\)-subspaces contained in the intersection of the first \(a\)-space and the second \(b\)-space. To see the remaining normalization, compose the two nested-space indicator kernels and divide by \(p_r(Q)\), the number of intermediate flags for each choice of the common \(r\)-space. The coefficient of \(T_x\) is thus \(\genfrac{[}{]}{0pt}{}{s(x)}{r}_Q\), including zero if \(s(x)<r\). Since this is an equality at infinitely many positive prime powers \(Q\) between rational functions of \(q\), it gives the algebra identity
\[
 X=\sum_{s(x)\ge r}\genfrac{[}{]}{0pt}{}{s(x)}r_q T_x. \tag{5}
\]
It remains to identify \(X\) with the single KL element, rather than an arbitrary positive combination. Bar in (4) yields
\[
 \overline X=q^{-(\ell_a+\ell_b+\ell_r-\ell_{ar}-\ell_{br})}X
             =q^{-L(r)}X,
\]
since \(\ell_r+r(a+b-2r)=L(r)\). The top coefficient of \(T_{w_r}\) in (5) is \(1\), and the support is (3). For \(s>r\) the degree of the Gaussian binomial is \(r(s-r)\), while
\[
 \frac{L(r)-L(s)}2
 =\frac{(s-r)(n-a-b+s+r)}2>r(s-r).
\]
For any \(x\) in that coset, \(\ell(x)\le L(s)\). For \(s=r\) and \(x<w_r\), the coefficient is the constant \(1\), of degree zero, also strictly below \((L(r)-\ell(x))/2\). These are exactly the degree bounds for the normalized KL basis [1, §1; 4]. By its defining uniqueness we have proved
\[
 K_{w_r}=X.                                          \tag{6}
\]
This proof includes \(r=0\), in which case \(w_r=w_0\) is longest, and the endpoints of the cut ranges. We do not need to invoke a geometric small resolution or assume that a Grassmannian incidence operator is a KL element without checking its normalization and degree bounds.

## 3. The flag-to-Grassmannian trace

In this section put \(q=Q\), a prime power, and write the polynomial notation with \(Q\). Let \(\mathcal M_d\) be the functions on \(d\)-spaces of \(\mathbb F_Q^n\), with counting inner product. Let \(J_d^{\mathrm{fl}}:\mathcal M_d\to\mathcal V\) be pullback along the flag's \(d\)-space. Its adjoint sums over flags, and
\[
 J_d^{\mathrm{fl}}(J_d^{\mathrm{fl}})^*=C_d,\qquad
 (J_d^{\mathrm{fl}})^*J_d^{\mathrm{fl}}=p_d(Q)\operatorname{Id}.
\]
Use \(U_j:\mathcal M_j\to\mathcal M_{j+1}\) for the inclusion matrix, sending each \(j\)-space to the sum of \((j+1)\)-spaces containing it; \(D_{j+1}=U_j^*\). Write powers \(U^e,D^e\) for the compositions along consecutive grades. The number of saturated chains between fixed nested \(u\)- and \(v\)-spaces is \([v-u]_Q!\). Thus
\[
 \frac{U^{v-u}}{[v-u]_Q!}
\]
is the inclusion matrix from rank \(u\) to rank \(v\). Its adjoint is the reverse inclusion matrix. From the common-intersection kernel (5),
\[
 K_{w_r}
 =J_a^{\mathrm{fl}}\frac{U^{a-r}D^{b-r}}{[a-r]_Q![b-r]_Q!}
       (J_b^{\mathrm{fl}})^* .                        \tag{7}
\]
Likewise
\[
 (J_b^{\mathrm{fl}})^*J_a^{\mathrm{fl}}
 =p_{ab}(Q)\frac{U^{b-a}}{[b-a]_Q!},\qquad
 p_{ab}=[a]_q![b-a]_q![n-b]_q!.
\]
For the last equality, nested subspaces contribute exactly the complete flags in the three successive quotient spaces.

The decomposition of \(\mathcal V\) under the finite group \(G\) and its commuting Hecke algebra is the usual double-centralizer decomposition: on each group isotypic component, the commutant acts on its multiplicity space, which is a simple Hecke module. We index these Hecke modules by the partitions labeling the ordinary irreducibles at \(q=1\) (standard deformation, [3, §1; 5]). For identities of generic rational characters it suffices to specialize at infinitely many \(Q\) for which models of the generic simple modules specialize correctly. This holds for all but finitely many \(Q\) by the deformation theorem and specialization of bases and matrix coefficients; equivalently one can use semisimplicity of the type-A algebra at positive \(Q\). All the incidence calculations below hold at every prime power.

The dimension of the invariant space of the trivial parabolic character in a simple Hecke module is the same as at \(q=1\): \(C_d/p_d\) is its projection, and the rank of this idempotent is preserved under specialization, including at \(1\). At \(1\), Young's rule (or the Pieri rule for \(h_dh_{n-d}\)) gives precisely the partitions \((n-i,i)\) for \(0\le i\le\min(d,n-d)\), each with invariant multiplicity one, and none others. The corresponding image of \(C_d/p_d\) in \(\mathcal V\) is the pullback of \(\mathcal M_d\). Therefore \(\mathcal M_d\) is multiplicity-free as a \(G\)-module, with one constituent for each of these labels.

Take the trace of (7) on each Hecke multiplicity space, using the cyclic identity for traces of rectangular maps. All maps are \(G\)-equivariant, so this trace becomes the trace of the reversed product on the corresponding multiplicity space in \(\mathcal M_b\), without any factor of the dimension of a \(G\)-irreducible. The product on \(\mathcal M_b\) is
\[
 \begin{aligned}
 &(J_b^{\mathrm{fl}})^*J_a^{\mathrm{fl}}
       \frac{U^{a-r}D^{b-r}}{[a-r]_Q![b-r]_Q!}\\
 &\qquad
 =p_{ab}(Q)\genfrac{[}{]}{0pt}{}{b-r}{a-r}_Q
       \frac{U^{b-r}D^{b-r}}{[b-r]_Q!^2}.            \tag{8}
 \end{aligned}
\]
It remains to compute the scalar of the common-\(r\)-space kernel on each of the one-dimensional multiplicity spaces. In particular, unequal cuts have contributed a scalar Gaussian factor, not a change of labeling.

## 4. A Grassmannian eigenvalue calculation

We give the short incidence-operator derivation; the underlying Grassmann-lattice singular values are classical (see, e.g., Srinivasan [6, Theorem 1.2]).

Diagonal and off-diagonal matrix entries give
\[
 D_{j+1}U_j-U_{j-1}D_j=([n-j]_Q-[j]_Q)\operatorname{Id}_{\mathcal M_j}.
                                                               \tag{9}
\]
Indeed, the number of \((j+1)\)-spaces over a \(j\)-space is \([n-j]_Q\), and the number of \((j-1)\)-spaces inside is \([j]_Q\); two distinct \(j\)-spaces have both one common upper and one common lower neighbor exactly when their intersection has rank \(j-1\), and otherwise neither. The missing lower operator at \(j=0\) is zero. For \(j<n/2\), (9) implies \(U_j\) is injective by taking inner products with a vector. Let \(H_i=\ker D_i\) for \(0\le i\le\lfloor n/2\rfloor\), with \(H_0=\mathcal M_0\). Since \(D_i=U_{i-1}^*\), at grade \(i\) the orthogonal complement of the preceding image is \(H_i\). The multiplicity description in §3 shows \(H_i\) is exactly the new constituent labeled \((n-i,i)\).

For \(f\in H_i\), using (9) repeatedly yields
\[
 D U^{j-i}f=Q^i[j-i]_Q[n-j-i+1]_Q U^{j-i-1}f
 \quad(i<j\le n-i).                                  \tag{10}
\]
For completeness, the coefficient from summing the commutators is
\(\sum_{h=i}^{j-1}([n-h]_Q-[h]_Q)\). Writing each bracket as \((Q^u-1)/(Q-1)\), the two sums of powers form geometric series, giving exactly the coefficient in (10). This coefficient is positive in the displayed range. By adjointness the string \(U^{j-i}f\) is nonzero for nonzero \(f\) through grade \(n-i\). These strings give the constituents in \(\mathcal M_b\) for \(i\le\min(b,n-b)\), also when \(b>n/2\).

Take \(t=b-r\). If \(i>r\), \(D^t\) on the constituent at grade \(b\) vanishes because the string would go below \(H_i\). If \(i\le r\), our constraints ensure \(i\le a\le n-b\). By (10), descending the string \(t\) times and raising again gives
\[
 \frac{U^t D^t}{[t]_Q!^2} \ \text{on that constituent}
 =Q^{it}\genfrac{[}{]}{0pt}{}{b-i}{t}_Q
          \genfrac{[}{]}{0pt}{}{n-r-i}{t}_Q \operatorname{Id}.
\]
The empty product, for \(t=0\), is the identity. This proves (1) for the irreducible traces by (8), with the absent constituents giving zero. The identities hold generically since the two sides agree at infinitely many prime powers.

The Jacobi–Trudi identity
\[
 s_{(n-i,i)}=h_{n-i}h_i-h_{n-i+1}h_{i-1}\quad(i\ge1),\qquad s_{(n)}=h_n
\]
then gives the monomial-character formula (1), including \(i=0\) and the last two-row partition. No complete homogeneous term indexed by three or more positive parts can appear.

## 5. A simultaneous symmetric-power injection

We now prove the graded assertion, not just positivity of the numerical eigenvalues. The Gaussian binomial is a symmetric unimodal polynomial: its degree-\(j\) coefficient counts multisets of \(t\) integers from \(0,\ldots,d\) of sum \(j\) when the binomial is \(\genfrac{[}{]}{0pt}{}{d+t}{t}_q\). Equivalently this is the weight enumeration of \(\operatorname{Sym}^t(\operatorname{Sym}^d(\mathbb C^2))\) for \(SL_2(\mathbb C)\), with centered exponent convention. The elementary proof below uses this representation for a difference of products, not just two separate unimodal sequences.

For \(t\ge1\) and \(d,e\ge1\), introduce \(t\) vector variables \(x_1,\ldots,x_t\in\mathbb C^2\) and \(t\) vector variables \(y_1,\ldots,y_t\in\mathbb C^2\). Let \(R(d,e)\) consist of polynomials separately symmetric in the \(x\)-variables and the \(y\)-variables, homogeneous of degree \(d\) in each \(x_j\) and \(e\) in each \(y_j\). The natural simultaneous \(SL_2\)-action preserves the space. Its weight character under the diagonal matrix with entries \(z,z^{-1}\) is
\[
 z^{-t(d+e)}\genfrac{[}{]}{0pt}{}{d+t}{t}_{z^2}
                    \genfrac{[}{]}{0pt}{}{e+t}{t}_{z^2}.
\]
One can see this directly by symmetrizing products of monomials in the two coordinates, indexed by sorted tuples of the exponents from \(0\) to \(d\) and from \(0\) to \(e\). The dual action on polynomials gives the same character.

The polynomial
\[
 B=\sum_{\sigma\in S_t}\prod_{j=1}^t\det(x_j,y_{\sigma(j)})
\]
is separately symmetric, \(SL_2\)-invariant, and has degree one in every vector variable. It is nonzero: set all \(x_j=(1,0)\), all \(y_j=(0,1)\) to obtain \(t!\). Multiplication by \(B\) gives an equivariant injection \(R(d-1,e-1)\hookrightarrow R(d,e)\), since the ambient polynomial ring is a domain. Consequently its quotient has centered weight character corresponding to
\[
 \genfrac{[}{]}{0pt}{}{d+t}t_q\genfrac{[}{]}{0pt}{}{e+t}t_q
 -q^t\genfrac{[}{]}{0pt}{}{d+t-1}t_q\genfrac{[}{]}{0pt}{}{e+t-1}t_q.     \tag{11}
\]
Every finite-dimensional rational \(SL_2(\mathbb C)\)-representation splits into irreducible weight strings of the form \(z^{-j},z^{-j+2},\ldots,z^j\). Here all weights have the same parity, so each string, in the \(q=z^2\) exponent convention and after the common shift, is a consecutive string with coefficients one centered at \(t(d+e)/2\). Their sum proves that (11) has nonnegative integer coefficients, symmetric unimodal about that center. For a single Gaussian binomial this argument with the symmetric-power representation also proves the assertion just used.

Apply (11) with \(d=r-i\), \(e=n-b-i\) for \(i<r\). These are positive since \(r\le a\le n-b\). After multiplication by \(q^{it}\), (11) is exactly \(E_i-E_{i+1}\). Its center is
\[
 it+\frac{t(r-i+n-b-i)}2=\frac{t(n-t)}2.
\]
For \(i=r\) the second term is zero and \(E_i\) is a product of Gaussian polynomials times its indicated monomial; the same center calculation applies. For \(i>r\) there is nothing to prove. If \(t=0\) (so \(a=b=r\)), the differences are zero for \(i<r\) and one for \(i=r\), with center zero.

Products of nonnegative symmetric unimodal polynomials are nonnegative symmetric unimodal with the centers added: decompose each polynomial as a nonnegative sum of centered consecutive strings, and note that the product of two such strings has a symmetric trapezoidal coefficient sequence (or use tensor products of the corresponding \(SL_2\)-characters). The Gaussian factor in \(F\) and each factor \([j]_q\) in the factorials have this property. Finally, the sum of twice their centers and twice the center of the difference is
\[
 \begin{aligned}
 &\binom{a}{2}+\binom{b-a}{2}+\binom{n-b}{2}
          +(a-r)(b-a)+t(n-t)\\
 &=L(r).
 \end{aligned}
\]
Thus (1) proves all the required graded assertions for normalized cuts, including the cases where the initial and final coefficients vanish.

## 6. Removing the cut restrictions

A permutation with at most one ascent belongs to the descending-block type for the right parabolic given by that ascent's cut; in the absence of an ascent any cut can be used. Apply the same observation to its inverse for the left parabolic. Conversely, a double coset maximum is decreasing within both respective parabolic blocks, on the right for the permutation and on the left for its inverse. The elementary characterization by the terminal length-increasing swaps in §2 applies to any cuts, with the admissible intersection range adjusted if the sum of the cuts exceeds \(n\).

Two standard operations preserve the required character values. Taking inverse interchanges the cuts. In the finite-field flag model transposition of kernels takes \(T_x\) to \(T_{x^{-1}}\), and the normalized KL element to \(K_{w^{-1}}\) by the standard anti-involution and its uniqueness. On each multiplicity space the operator is adjoint under the induced unitary structure: this follows by using the unitary \(G\)-decomposition of the counting inner product. Its trace is the conjugate of the original trace. For the normalized representative the character formulas have real coefficients, so these traces are equal at the prime powers where the generic characters specialize, hence as rational functions; also the virtual monomial traces are real linear combinations of them. This suffices to transfer the assertions and formula between normalized representatives and their inverses.

The automorphism reversing the simple roots sends \(s_i\) to \(s_{n-i}\) and \(w\) to \(w_0 w w_0\). It is inner on the Hecke algebra, implemented by conjugation with the invertible \(T_{w_0}\): the descent multiplication rule gives \(T_{w_0}T_{s_i}=T_{s_{n-i}}T_{w_0}\). It sends the KL basis as indicated by length, bar and uniqueness. Hence all characters are unchanged. The two cuts become \(n-a,n-b\). If the cuts sum to more than \(n\), reverse them simultaneously, then interchange them by inverse if necessary. If their sum is at most \(n\), only interchange if necessary. These operations bring any pair of cuts to the stated range and preserve length. This completes the proof.

## 7. Nontrivial singular examples and prior boundaries

For \(n\ge11\), take \(a=4,b=5,r=3\) in (2). We obtain
\[
 w=(n,n-1,4,3,2\mid n-2,n-3,\ldots,5,1).
\]
The entries \(n,4,n-2,1\), in that order, form a 4231 pattern. By the classical smoothness criterion (see [7, §1]), \(w\) is singular. Both its descending position blocks and the descending position blocks of \(w^{-1}\) have lengths at least three. For the nonhook partition \((n-2,2)\), the term in (1) is a genuine difference: \(t=2\) and \(E_2,E_3\) have initial terms at degrees \(4,6\) respectively. Its leading nonzero coefficient at degree \(4\) before the common factor is positive. Here all \(n\ge11\) occur, and the cuts are different. This is not merely a parabolic longest-element example or a finite-rank computation.

We explain why the simple clean multiplication reduction used in [7, Theorem 1.7 and §3] does not already account for this example. For any right descent \(s=s_i\) of \(w\), take \(u=ws_i\). The two entries of this descent belong to one of the descending blocks. Since the block has length at least three, at least one neighboring pair also belongs to it. If this neighbor is on the left, the three entries before the swap have the order \(A>B>C\) with \(s\) exchanging \(B,C\); if the neighbor is on the right, \(s\) exchanges \(A,B\). In either case the adjacent neighbor swap applied to \(u\) decreases length by one, giving a cover \(y<u\), and creates a descent at \(s_i\) in \(y\), while \(u\) has an ascent there. The standard KL multiplication formula includes the term \(\mu(y,u)C'_y\) in \(C'_u C'_s\), with \(\mu(y,u)=1\) for a cover. Thus even if the additional left-descent hypothesis for the character-doubling calculation holds, the correction sum is nonzero under the trivial character at \(q=1\) (the coefficients and the evaluated KL elements there are nonnegative, with this term positive). In particular no such right clean step can start from \(w\). By inverse the same is true of the left version. This only excludes that particular reduction mechanism; it does not assert that no other identity could relate these characters to other classes.

Here are the relevant credits and limits:

- Haiman [1, Conjecture 2.1] is the source of the full graded monomial-character assertion. Its general coefficient symmetry and the parabolic-longest, separated product and Coxeter-element cases, as well as the specialization \(q=0\), are old (see [1, Proposition 4.1, Proposition 4.2, §6]). Our formulas also apply to examples already covered by those results; these are not additional novelty claims.
- Iwahori's flag model, deformation and Young's rule, the KL basis axioms, and Grassmann-lattice eigenvalues are classical ingredients [2–6]. We have given a direct normalization/bar proof for the KL kernel and an elementary eigenvalue derivation to make the application precise; we do not claim those classical ingredients or all instances of the kernel formula independently new.
- Abreu and Nigro [7] prove reduction to codominant permutations for smooth \(w\) for character evaluation (Theorem 1.6), and a graded doubling identity under specified conditions with a smooth neighbor (Theorem 1.7). Their Theorem 1.8 concerns a different reduction conjecture, not a disproof of Conjecture 2.1. The related parabolic Lusztig-variety positivity conjecture and the Grassmannian interpretation question in [8, §8.2 Conjecture 8.1 and §8.3 Question 8.3] are broader geometric questions; we do not claim to have settled them. Related recent public claims on natural unit interval graphs include [9]; we make no novelty claim for codominant/smooth or clean doubling-reducible cases.
- Recent McNulty preprints [10] claim the graded conjecture in all sizes for hook partitions, and [11] claim it through \(n=10\). These overlapping cases are credited, not new. Results concerning ordinary matrix immanants or products of group-algebra interval elements (for example [12,13]) are distinct from the graded Hecke statement. The hook positivity combined with the dominance restriction can give positivity-only deductions in some overlapping cases; the result here is the exact graded trace formula and the symmetric unimodality of its Gaussian **difference** for every pair of cuts, including nonhooks on singular examples such as the family above.
- Bounded checks of the original literature and recent public title/abstract and repository listings did not locate an earlier statement proving the full graded assertion on this maximal-double-coset family. This is a bounded priority check, not a guarantee of novelty or the validity of any unrelated public claim. We do not generalize to arbitrary \(w\), and we do not assert an external referee's endorsement.

## 8. Reproducibility

The accompanying standalone Python 3 program uses only the standard library and exact integer arithmetic. It checks the normalized maximal representatives and their Bruhat downsets in small symmetric groups, verifies the polynomial trace formula against an independent direct Hecke computation on induced trivial-parabolic modules for small ranks at integer specializations, and checks the coefficient and center properties of the Gaussian differences in a finite range of cuts, including examples above the previously reported finite-rank range. These are finite regressions of the formulas, not a finite substitute for the algebraic and representation-theoretic proofs in §§2–6. Run:

~~~sh
python3 -I -B verify.py
~~~

The saved stdout is in verification.txt. The TeX file is generated from this complete Markdown note with Pandoc's markdown+tex_math_single_backslash reader and standalone LaTeX writer.

## References

[1] M. Haiman, *Hecke algebra characters and immanant conjectures*, J. Amer. Math. Soc. 6 (1993), 569–595, [author PDF](https://math.berkeley.edu/~mhaiman/ftp/heckeimm/jams1.pdf), especially Eq. (1.2), Conjecture 2.1 and §4.

[2] N. Iwahori, *On the structure of a Hecke ring of a Chevalley group over a finite field*, J. Fac. Sci. Univ. Tokyo Sect. I 10 (1964), 215–236.

[3] A. Corrêa Abreu and A. Nigro, *A geometric approach to characters of Hecke algebras*, [arXiv:2205.14835v2](https://arxiv.org/abs/2205.14835v2), especially §1.5 for the standard finite-field Hecke realization.

[4] D. Kazhdan and G. Lusztig, *Representations of Coxeter groups and Hecke algebras*, Invent. Math. 53 (1979), 165–184, DOI [10.1007/BF01390031](https://doi.org/10.1007/BF01390031).

[5] M. Geck and G. Pfeiffer, *Characters of finite Coxeter groups and Iwahori-Hecke algebras*, London Math. Soc. Monographs New Series 21, Oxford University Press, 2000, especially Theorem 8.1.7 (deformation; see also [7, §1]).

[6] M. K. Srinivasan, *The Goldman–Rota identity and the Grassmann scheme*, Electron. J. Combin. 21(1) (2014), P1.37, DOI [10.37236/3557](https://doi.org/10.37236/3557); [author PDF](https://www.math.iitb.ac.in/~mks/papers/gr.pdf), Theorem 1.2.

[7] A. Corrêa Abreu and A. Nigro, *An update on Haiman's conjectures*, Forum Math. Sigma 12 (2024), e86, DOI [10.1017/fms.2024.86](https://doi.org/10.1017/fms.2024.86), Theorems 1.6–1.8 and §3.

[8] A. Corrêa Abreu and A. Nigro, *Parabolic Lusztig varieties and chromatic symmetric functions*, J. Math. Pures Appl. 203 (2025), 103771, DOI [10.1016/j.matpur.2025.103771](https://doi.org/10.1016/j.matpur.2025.103771); author version [arXiv:2212.13497v1](https://arxiv.org/abs/2212.13497v1), §8.2–8.3.

[9] Public claim on graded natural unit interval graph e-unimodality, aiXiv:2611.00371 (22 October 2026); classification from the public [Shareshian–Wachs problem listing](https://aixiv.online/problems/shareshian-wachs-conjecture), title/abstract-level credit only.

[10] K. McNulty, *A proof of Haiman's conjecture for hook shapes*, [arXiv:2612.11330v1](https://arxiv.org/abs/2612.11330v1) (7 December 2026), abstract-level scope: graded hook characters.

[11] K. McNulty, *Haiman's conjecture for n <= 10: Kazhdan-Lusztig positivity of monomial immanants*, [arXiv:2610.41555v2](https://arxiv.org/abs/2610.41555v2), abstract-level scope: finite rank through \(n=10\). See also the public [Haiman problem listing](https://aixiv.online/problems/haimans-conjecture-on-monomial-characters-of-hecke-algebra).

[12] A. M. V. Ganesh and S. Nguyen, *Stembridge's Monomial Characters Conjecture for Two-Row Partitions*, [arXiv:2612.02797v1](https://arxiv.org/abs/2612.02797v1), (1 December 2026), two-row characters of interval products in the group algebra, distinct from arbitrary graded KL elements.

[13] V. Jandhyala, *Two-row monomial immanants are nonnegative on TP2 matrices*, [Hexagon:2612.01525v1](https://hexagonmath.org/2612.01525v1), title/abstract-level credit for nonnegative entries and order-two minors, distinct from this graded Hecke assertion.
