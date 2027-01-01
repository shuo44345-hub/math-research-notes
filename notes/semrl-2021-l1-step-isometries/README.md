---
title: "Almost-surjective step-isometries on real L1 and Hilbert-valued Bochner spaces"
date: "2 January 2027"
---

## 1. Statement and scope

Let \(X\) be a real Banach space and \(A\subset X\) a norm-dense subset. A
step-isometry \(f:A\to X\) satisfies
\[
\lfloor\|f(x)-f(y)\|\rfloor=\lfloor\|x-y\|\rfloor\qquad(x,y\in A).
\tag{1}
\]
It is almost surjective if there is a finite constant \(R\geq 0\)
such that every point of \(X\) has distance at most \(R\) from \(f(A)\).
In particular, a dense image is almost surjective.

Šemrl [1, Problems 5.1–5.3] asked for characterizations of the real
Banach spaces on which step-isometries of dense subsets have
surjective affine isometric extensions, under three different
hypotheses on their images. Wang, Tang and Luo [2, Questions 4–6]
denote the three properties by A (no image hypothesis), B (almost
surjective), and C (dense image). We prove the following results
for two classes of \(L^1\)-spaces. All spaces and linear maps
below are real unless explicitly stated otherwise.

**Theorem 1.** For any measure space \((\Omega,\mathcal S,\mu)\), put
\(X=L^1(\mu;\mathbb R)\). The following are equivalent:

- \(X\) has Property B;
- \(X\) has Property C;
- \(\dim X\notin\{1,2\}\).

The same classification holds for any real abstract \(L\)-space
(AL-space): a Banach lattice whose norm is additive on its positive
cone.

**Theorem 2.** Let \(H\) be a real Hilbert space with \(\dim H\geq2\),
and \((\Omega,\mathcal S,\mu)\) any measure space. The real Bochner
space \(X=L^1(\mu;H)\) has Properties B and C.

Here \(L^1(\mu;H)\) consists of almost-everywhere equivalence classes
of strongly measurable, integrable \(H\)-valued functions, with
norm \(\int_\Omega\|z(\omega)\|_H\,d\mu(\omega)\). Neither theorem
requires a sigma-finite measure, a separable space, or a countable
domain. The extensions are unique.

The original sequence-space results, the normalization of
step-isometries, and the order relations between scalar coordinates
used below are due to earlier work. In particular, [2, Theorem 4.1]
already proves B for the standard real \(\ell_1\) and A for
\(\ell_1^n\), \(n\geq3\); [2, Theorem 5.12] treats B and C for
reflexive real spaces, and [2, Theorem 3.7] proves the real-affine
extension assertion for all complex Banach spaces. The latter
also covers the real Bochner spaces in Theorem 2 when the real
Hilbert fiber has even finite dimension or infinite dimension:
pair an orthonormal basis to give the fiber an orthogonal
complex structure and use it pointwise. We make no novelty claim
for these overlaps, for the zero space, the known finite-dimensional
or reflexive cases, or for the one-atom Hilbert cases. The main
additional scope is the arbitrary-measure scalar \(L^1\)/AL
classification and a direct argument for Hilbert-valued \(L^1\),
including odd finite-dimensional fibers on nonreflexive
Bochner spaces. The final observation of Section 6 shows that the odd finite fiber
case cannot be reduced to the complex-space theorem by choosing
another compatible complex structure on the same normed space.

The new analytic ingredient is a local norm-difference limit
that uses only the supports relevant to a comparison. It replaces
the ambient smooth-vector hypothesis in [2, Lemma 2.5 and
Proposition 2.6]. The sign partition method of [2, Theorem 4.1]
and its scalar-coordinate lemmas then apply even without a
globally nonzero integrable function. We give the required
order-relation argument in full, including the normalization at
zero. Nothing here classifies Property A in infinite dimensions
or settles the questions for all Banach spaces.

## 2. Bounded-displacement normalization

Suppose first that \(f\) in (1) is almost surjective. Fix
\(a_0\in A\), replace the domain by \(D=A-a_0\), and set
\(f_0(x)=f(x+a_0)-f(a_0)\). Then \(0\in D\), \(f_0(0)=0\),
and \(f_0\) is an almost-surjective step-isometry.

We use the established normalization [2, Lemma 2.3], obtained
from the sharp nearisometry theorem of Šemrl and Väisälä
[3, Theorem 3.5 of the author preprint]. Its proof in this setting
is short. For each \(z\in X\) choose \(d_z\in D\) within distance
1 of \(z\), taking \(d_z=z\) for \(z\in D\), and define
\(g(z)=f_0(d_z)\). The floor equality implies that the absolute
error in any distance on \(D\) is less than 1. Hence
\[
\left|\|g(z)-g(w)\|-\|z-w\|\right|<3
\qquad(z,w\in X).
\]
The image of \(g\) is precisely \(f_0(D)\), and \(g(0)=0\).
The nearisometry theorem gives a surjective linear isometry
\(U:X\to X\) satisfying \(\|g(z)-Uz\|\leq6\). Thus
\[
F(x)=U^{-1}f_0(x)\quad(x\in D),\qquad
F(0)=0,\quad \sup_{x\in D}\|F(x)-x\|\leq6.
\tag{2}
\]
The map \(F\) is still a step-isometry. It is enough to prove
\(F(x)=x\) on \(D\). We will also use the same argument for an
arbitrary \(F\) satisfying (1) on a dense \(D\ni0\), with
\(F(0)=0\) and a finite displacement bound \(M\).

## 3. An order-relation lemma

Call a continuous linear functional \(\phi:X\to\mathbb R\)
ordered for \(F\) if
\[
\phi(x)<\phi(y)\ \Longrightarrow\ \phi(Fx)\leq\phi(Fy)
\qquad(x,y\in D).
\tag{3}
\]
Positive scalar multiples of an ordered functional are ordered.

The following is the special case of [2, Lemmas 2.7–2.8]
needed here. We include a proof; the hypothesis \(F(0)=0\) is
essential for the last step and is used in the proof of
[2, Lemma 2.8] even though it is omitted from that lemma's
displayed statement.

**Lemma 3.** Suppose \(D\ni0\) is dense, \(F(0)=0\), and
\(\|Fx-x\|\leq M\) on \(D\). If \(m\geq2\), if
\(\psi_1,\ldots,\psi_m\) are linearly independent norm-one
functionals, and if every \(\psi_i\) and their sum
\(\psi_0=\sum_i\psi_i\) are ordered for \(F\), then
\[
\psi_i(Fx)=\psi_i(x)\quad(0\leq i\leq m,\ x\in D).
\tag{4}
\]

*Proof.* For \(1\leq i\leq m\) define
\[
g_i(t)=\sup\{\psi_i(Fx):x\in D,\ \psi_i(x)<t\}.
\]
Since \(\psi_i(D)\) is dense in \(\mathbb R\), the defining set is
nonempty. Bounded displacement shows
\(t-M\leq g_i(t)\leq t+M\), using values of \(\psi_i(x)\)
approaching \(t\) from below for the lower inequality. Each \(g_i\)
is nondecreasing. Ordering gives the two-sided estimate
\[
g_i(\psi_i(x))\leq\psi_i(Fx)\leq g_i(\psi_i(x)+),
\tag{5}
\]
where the last quantity is the right-hand limit. Indeed, the
left inequality follows by taking the supremum over smaller
inputs. For the right inequality, given \(t>\psi_i(x)\), choose
\(y\in D\) with \(\psi_i(x)<\psi_i(y)<t\); then
\(\psi_i(Fx)\leq g_i(t)\), and let \(t\) decrease to
\(\psi_i(x)\).

Write \(C_i\) for the continuity set of \(g_i\); its complement is
countable. By (5), whenever \(x_k\in D\) and
\(\psi_i(x_k)\to t\in C_i\), then
\(\psi_i(Fx_k)\to g_i(t)\). Put
\(C=\prod_i C_i\), \(G(t)=\sum_i g_i(t_i)\).
Linear independence implies that the linear map
\(x\mapsto(\psi_i(x))_{i=1}^m\) is onto \(\mathbb R^m\).
If \(s,t\in C\) and \(\sum_i s_i<\sum_i t_i\), take preimages
in \(X\) and approximate both by sequences in \(D\). Their
\(\psi_0\)-values are eventually strictly ordered; (3) for
\(\psi_0\) and the convergence just established give
\(G(s)\leq G(t)\). For equal sums, perturb one coordinate of
\(t\) upwards within its dense continuity set, and use continuity
at \(t\); then interchange the two tuples. Consequently
\[
G(s)=G(t)\quad\text{if }s,t\in C\text{ and }
\sum_i s_i=\sum_i t_i.
\tag{6}
\]

Fix \(i\), choose \(j\ne i\), and let \(r,s\in C_i\) with
\(s>r\). Set \(L=s-r\). Because the complement of \(C_j\)
is countable, there exists \(v\) with \(v+nL\in C_j\)
for every integer \(n\geq0\). Apply (6) to tuples whose \(i,j\)
coordinates are respectively \((s,v+nL)\) and
\((r,v+(n+1)L)\), with the other coordinates identical and
chosen in their continuity sets. This gives
\[
g_i(s)-g_i(r)=g_j(v+(n+1)L)-g_j(v+nL).
\]
Sum over \(0\leq n<N\) and divide by \(N\). The right side
telescopes to \(L\) with error at most \(2M/N\). Hence
\(g_i(s)-g_i(r)=s-r\). It follows that \(g_i(t)=t+\beta_i\)
on \(C_i\), and on all of \(\mathbb R\) by monotonicity and
density. Now (5) yields
\(\psi_i(Fx)=\psi_i(x)+\beta_i\) on \(D\); setting \(x=0\)
gives \(\beta_i=0\). Summation includes \(i=0\). \(\square\)

## 4. Local comparisons in Bochner L1

For this section let \(H\ne\{0\}\) be a real Hilbert space,
including \(H=\mathbb R\). A unit field \(s\) is a measurable
function \(\Omega\to H\) with finite range contained in the unit
sphere of \(H\). Define a continuous linear functional on
\(X=L^1(\mu;H)\) by
\[
\phi_s(z)=\int_\Omega\langle s(\omega),z(\omega)\rangle_H
\,d\mu(\omega).
\tag{7}
\]
It has norm at most 1. If \(X\ne\{0\}\), some measurable set
\(E\) has finite positive measure: use a positive superlevel
set of the pointwise norm of a nonzero integrable function.
Testing on \(\mathbf1_E s/\mu(E)\) shows that \(\|\phi_s\|=1\).
No description of the entire dual of \(X\) is needed.

**Lemma 4 (local norm difference).** Let \(h\geq0\) be a real
integrable function with \(\int h>0\), put
\(u=hs/\int h\), and let \(v_k\in X\) satisfy
\(v_k/k\to u\) in \(X\) as \(k\to\infty\). For any
\(a,b\in X\) vanishing almost everywhere off
\(E_h=\{h>0\}\),
\[
\lim_{k\to\infty}
  \bigl(\|v_k-a\|_X-\|v_k-b\|_X\bigr)
 =\phi_s(b-a).
\tag{8}
\]

*Proof.* All fields \(u\) and \(v_k\) are strongly measurable
and integrable. Convergence in \(L^1\) implies that every
subsequence has a further subsequence along which
\(v_k(\omega)/k\to u(\omega)\) in the pointwise Hilbert norm
almost everywhere. To see this without any sigma-finiteness
hypothesis, choose a further subsequence with \(L^1\) errors at
most \(2^{-2j}\); Markov's inequality bounds the measures of
the sets with pointwise errors exceeding \(2^{-j}\) by
\(2^{-j}\). Their limsup is null by countable subadditivity.

On \(E_h\), outside null sets, \(u\ne0\). The rationalized
pointwise difference, along this further subsequence, is
\[
\|v_k-a\|_H-\|v_k-b\|_H
 =
\frac{2\langle v_k,b-a\rangle_H+\|a\|_H^2-\|b\|_H^2}
     {\|v_k-a\|_H+\|v_k-b\|_H}.
\]
Here the denominator is eventually nonzero. Divide numerator
and denominator by \(k\) and use \(u/\|u\|_H=s\) to obtain
the limit \(\langle s,b-a\rangle_H\). Off \(E_h\) the
pointwise difference is zero since \(a=b=0\) there, regardless
of \(v_k\). Its absolute value is everywhere bounded almost
everywhere by the integrable function \(\|a-b\|_H\).
Dominated convergence now gives (8) along the further
subsequence. Since the same holds for every subsequence, the
full sequence of real norm differences converges to this limit.
\(\square\)

**Lemma 5.** Every functional (7) is ordered for every normalized
bounded-displacement step-isometry \(F:D\to X\) with \(D\)
dense, as in (2).

*Proof.* Take \(x,y\in D\) such that
\(\phi_s(x)<\phi_s(y)\) and choose a real \(c\) strictly between
the two values. Set
\[
h=\|x(\cdot)\|_H+\|y(\cdot)\|_H+
  \|Fx(\cdot)\|_H+\|Fy(\cdot)\|_H,
\qquad u=hs/\int h.
\tag{9}
\]
Then \(\int h>0\), \(\|u\|_X=1\), and all four functions
vanish off \(E_h\) almost everywhere. For sufficiently large
positive integers \(k\), choose \(z_k\in D\) with
\(\|z_k-(k+c)u\|_X<1/k\), using density.

Apply (8) to \(v_k=(k+c)u\), with \(a=x,b=0\), and then with
\(a=y,b=0\). Since \(k+c>0\) for these \(k\), it follows by
the triangle inequality that
\[
\begin{aligned}
\|z_k-x\|_X&=k+c-\phi_s(x)+o(1),\\
\|z_k-y\|_X&=k+c-\phi_s(y)+o(1).
\end{aligned}
\]
Consequently these two distances are respectively strictly above
and strictly below the integer \(k\) for all sufficiently large
\(k\). The step property yields
\[
\|Fz_k-Fx\|_X\geq k>\|Fz_k-Fy\|_X.
\tag{10}
\]
The displacement bound and the approximation to \((k+c)u\)
give \(Fz_k/k\to u\) in \(X\). Use (8) again, now with
\(v_k=Fz_k,a=Fx,b=Fy\). The nonnegative limit of the difference
in (10) is \(\phi_s(Fy-Fx)\). This proves (3).

The local support in (9) includes the images as well as the
original points. That is why (8) applies at both stages without
assuming \(u\) is an ambient smooth vector, or that images
preserve supports. \(\square\)

## 5. Scalar L1: three disjoint pieces

Take \(H=\mathbb R\). The unit fields are precisely measurable
sign functions \(s\in\{-1,1\}\); we identify the scalar
inner products in (7) with multiplication and integration.
Their family is norming:
\[
\|z\|_1=\sup_s\phi_s(z),
\tag{11}
\]
by taking \(s=1\) where \(z\geq0\) and \(s=-1\) elsewhere.

If \(\dim X\geq3\), there exist three disjoint measurable sets
of finite positive measure. For completeness, suppose there
are not three such sets. A maximum-cardinality disjoint family of
finite-positive-measure sets then has at most two members.
Every member is an atom, since a split into two positive sets
would increase the family size. The complement has no
finite-positive-measure subset. Every integrable function
vanishes almost everywhere on that complement, by considering
the superlevel sets \(\{|z|\geq1/j\}\) for positive integers
\(j\). On each finite positive atom a real measurable function
is essentially constant: its rational sublevel sets have
measure either zero or the full atomic measure; separation of
two distinct essential values by a rational would contradict
this. For an integrable function the essential value is
finite. Hence \(X\) would have dimension at most two, contrary
to assumption. This argument also identifies the cases of
dimension one and two: there cannot be three disjoint
finite-positive-measure sets in these dimensions either, since
their indicators would be linearly independent.

Choose a measurable partition \(P_1,P_2,P_3\) of \(\Omega\)
such that each part contains one of three such sets, denoted
\(E_1,E_2,E_3\). Assign the complement of their union to one
part. For each fixed sign \(s\), define
\[
r_i(z)=\int_{P_i}sz\,d\mu,qquad
\psi_i=\sum_{j=1}^3 r_j-2r_i\quad (i=1,2,3).
\tag{12}
\]
Each \(\psi_i\) equals \(\phi_{s_i}\) for the sign obtained
from \(s\) by flipping it on \(P_i\). The \(r_i\) are
independent, as testing on \(s\mathbf1_{E_j}/\mu(E_j)\)
gives the three coordinate vectors. The matrix of (12) is
\(J_3-2I_3\) (all-ones matrix minus twice the identity).
Its eigenvalues are \(1,-2,-2\), so the \(\psi_i\) are
independent. Also
\[
\psi_1+\psi_2+\psi_3=\phi_s.
\tag{13}
\]
Thus all four are ordered by Lemma 5, and all three
\(\psi_i\) have norm one. Lemma 3 gives
\(\phi_s(Fx)=\phi_s(x)\) for every \(x\in D\).
This holds for every sign \(s\), so (11) implies \(Fx=x\).
By (2) the original \(f\) extends to
\[
\widehat f(z)=U(z-a_0)+f(a_0)\qquad(z\in X).
\tag{14}
\]
This is surjective and affine, and uniqueness follows from
continuity and density. We have proved B, hence C, in scalar
dimension at least three.

If \(X=\{0\}\), (14)'s conclusion is trivial. If \(\dim X=1\)
or \(2\), the disjoint-atom argument above identifies \(X\)
with \(\ell_1^1\) or \(\ell_1^2\) isometrically by the
coordinates \(z|_{E_i}\,\mu(E_i)\). In two dimensions
\( (a,b)\mapsto(a+b,a-b)\) is a linear isometry from \(\ell_1^2\)
onto \(\ell_\infty^2\), since
\(\max(|a+b|,|a-b|)=|a|+|b|\). Dimension one is immediate.

Recall the standard nonlinear step-isometry from
[2, Lemma 5.11]:
\[
\tau(t)=\lfloor t\rfloor+(t-\lfloor t\rfloor)^2 .
\tag{15}
\]
It is an increasing bijection of \(\mathbb R\) that satisfies
\(\tau(t+n)=\tau(t)+n\) for all integers \(n\). If \(s<t\)
and \(m=\lfloor t-s\rfloor\), the inequalities
\(s+m\leq t<s+m+1\) show, after application of \(\tau\), that
\(\tau(s)+m\leq\tau(t)<\tau(s)+m+1\). Thus it preserves
distance floors. Applying \(\tau\) to the first coordinate
of \(\ell_\infty^d\) and leaving any other coordinate alone
preserves distance floors because floors commute with the
maximum of two nonnegative numbers. It is onto but is not
an isometry, since it changes the distance from 0 to
\(\tfrac12 e_1\) from \(1/2\) to \(1/4\).
Transporting this map to \(X\) gives a whole-space step-isometry
without an affine isometric extension, violating C and hence B.
This is the known low-dimensional obstruction (compare
[2, Theorem 5.12]). Theorem 1 follows.

Finally, the classical Kakutani representation theorem [4]
identifies every real AL-space lattice-isometrically with a
scalar \(L^1\) space over an appropriate measure space; see also
[5, Definition 1.2 and Theorem 1.3] for the exact isometric
form with no weak-unit hypothesis. Properties B and C and
dimension are invariant under a surjective linear isometry.
The same classification therefore extends to all real AL-spaces.

## 6. Hilbert-valued L1: two rotated unit fields

Suppose \(\dim H\geq2\) and \(X\ne\{0\}\). For every unit
field \(s\), choose for each of its finitely many values one
orthogonal unit vector. This defines a finite-range measurable
unit field \(w\) with \(\langle s,w\rangle_H=0\) everywhere.
Set
\[
s_+=\tfrac35s+\tfrac45w,\qquad
s_-=\tfrac35s-\tfrac45w.
\tag{16}
\]
Both are unit fields by orthogonality. Their functionals are
linearly independent: for a finite-positive-measure set \(E\)
(which exists because \(X\ne\{0\}\)), test on
\(\mathbf1_E s\) and \(\mathbf1_E w\), giving respectively
equal nonzero and opposite nonzero values. Furthermore
\[
\phi_{s_+}+\phi_{s_-}=\tfrac65\phi_s .
\tag{17}
\]
Lemma 5 proves ordering for all three unit fields \(s,s_+,s_-\),
so the two norm-one functionals in (17) and their sum are ordered.
Apply Lemma 3 with \(m=2\). Equation (17) then implies
\(\phi_s(Fx)=\phi_s(x)\) on \(D\).

The finite-range unit fields norm \(L^1(\mu;H)\). Indeed,
integrable simple functions are dense in Bochner \(L^1\), by
its standard simple-function approximation (also for nonseparable
\(H\)). For any \(z\in X\) and such a simple function \(q\),
choose \(s=q/\|q\|_H\) on each nonzero value cell of \(q\),
and a fixed unit vector on its zero cell. Then
\(\phi_s(q)=\|q\|_X\). Since \(\|\phi_s\|\leq1\),
\[
\phi_s(z)\geq\|q\|_X-\|z-q\|_X
\geq\|z\|_X-2\|z-q\|_X.
\]
Approximating \(z\) arbitrarily well gives the assertion.
In particular \(Fx-x\) vanishes for each \(x\in D\), and
(14) gives the unique surjective affine isometric extension.
The case \(X=\{0\}\) is immediate. This proves Theorem 2.

**Non-overlap with the complex-space theorem.** Suppose the
real Hilbert fiber has finite odd dimension \(d\geq3\) and
\(X\ne\{0\}\). In fact no complex Banach space structure on this
real vector space can have its given norm. We show this
specifically to distinguish the odd-fiber conclusion from the
direct consequence of [2, Theorem 3.7].

For \(x,y\in X\) we have
\[
\|x+y\|_X+\|x-y\|_X=2(\|x\|_X+\|y\|_X)
\]
if and only if their supports are disjoint up to null sets.
The pointwise triangle inequalities give nonnegative deficits,
so equality of the integrals forces both equalities almost
everywhere. In a real Hilbert space the two triangle equalities
for nonzero vectors cannot both hold: the first requires positive
collinearity and the second negative collinearity. The converse
is pointwise immediate. Every linear isometry of \(X\) therefore
preserves disjointness.

A compatible complex multiplication by \(i\) would give a
real-linear operator \(J\) with \(J^2=-I\), such that both \(J\)
and \(T=(I+J)/\sqrt2\) are isometries. Fix \(y\in X\) and put
\(x=\mathbf1_{\{y=0\}}Jy\). The functions \(x,y\) are disjoint;
so are \(Jx,Jy\) and \(Tx,Ty\). On the support of \(x\),
we have \(y=0\), \(Jy=x\), and \(Jx=0\) almost everywhere
by disjointness. Thus \(Tx=Ty=x/\sqrt2\) there, which by
disjointness of \(Tx,Ty\) forces \(x=0\) almost everywhere.
It follows that \(Jy\) vanishes off the support of \(y\).
In particular \(J\) commutes with multiplication by every
measurable indicator: apply support preservation to the two
parts of a function split by the indicator and use linearity.

Choose a finite-positive-measure set \(E\), and an orthonormal
basis \(e_1,\ldots,e_d\) of \(H\). On \(E\) let \(Q(\omega)\)
be the real matrix with columns \(J(\mathbf1_Ee_i)(\omega)\).
For every measurable \(B\subset E\) and \(v\in\mathbb Q^d\),
the indicator commutation gives \(J(\mathbf1_B v)=
\mathbf1_B Qv\). Since \(J\) is an isometry,
\[
\int_B\|Q(\omega)v\|_H\,d\mu(\omega)=\mu(B)\|v\|_H .
\]
For fixed \(v\), equality over all such \(B\) implies
\(\|Q(\omega)v\|_H=\|v\|_H\) almost everywhere on \(E\):
apply the equality to positive and negative superlevel sets of
the difference. A countable intersection over rational \(v\),
followed by continuity, makes \(Q(\omega)\) orthogonal almost
everywhere. Its multiplication operator on functions supported
on \(E\) is an isometry and agrees with \(J\) on simple functions.
Density of simple functions gives agreement everywhere on that
subspace. Applying \(J^2=-I\) to the \(d\) basis indicators
therefore gives \(Q(\omega)^2=-I_d\) almost everywhere on
\(E\). Taking determinants is impossible for \(d\) odd:
the left side has determinant \(1\), the right side \(-1\).
This proves the asserted non-overlap.

For example, with Lebesgue measure on \([0,1]\) and \(H=\mathbb R^3\), the conclusion holds even though \(X\) is nonreflexive:
normalized indicators of countably many disjoint
positive-measure sets, times a fixed unit vector, give a closed
isometric copy of the nonreflexive space \(\ell_1\).
The same reasoning works for scalar \(L^1[0,1]\).
An arbitrary uncountable disjoint union of such measure spaces
illustrates the absence of a global sigma-finiteness requirement;
the local support in Lemma 5 is the reason this does not pose an
obstruction.

## 7. Verification and references

The companion `verify.py` performs exact rational finite
regressions: the distance-floor property of (15) including negative
inputs and its two-dimensional max-norm transport, the sign flip
matrix in (12), the unit-field rotation in (16)–(17), and rational
enclosures of pointwise Hilbert norm differences in (8) on selected
finite data. Its deterministic output is in `verification.txt`.
These checks are illustrative, not a substitute for the proof over
all measures, spaces, or maps. The theoretical results rely on
the cited nearisometry and AL representation theorems; the local
limit, order relation, and rigidity deductions are proved above.

The scope above is a partial answer to the general classification
problems of Šemrl. We have checked the relevant current literature,
including the recent preprint [2], without finding the same
arbitrary-measure real scalar AL classification or the odd-fiber
Bochner conclusion stated here. The index of related work is
necessarily incomplete; no absolute priority or external
peer-review claim is made.

[1] P. Šemrl, *Step-isometries*, J. Funct. Anal. **280** (2021),
no. 10, 108961. DOI:
[10.1016/j.jfa.2021.108961](https://doi.org/10.1016/j.jfa.2021.108961).
The original problem numbering is in the publisher-indexed Section 5;
the full paper was not available to us. We use the precise
authorial literature restatement in [2, Questions 4–6].

[2] R. Wang, L. Tang and J. Luo, *Step-isometries on Banach spaces*,
[arXiv:2611.09463v1](https://arxiv.org/html/2611.09463v1),
6 November 2026, preprint. See Questions 4–6, Lemmas 2.3, 2.5,
2.7, 2.8, Proposition 2.6, Theorems 3.7, 4.1 and 5.12, and
Lemma 5.11.

[3] P. Šemrl and J. Väisälä, *Nonsurjective nearisometries of Banach
spaces*, J. Funct. Anal. **198** (2003), 268–278.
DOI: [10.1016/S0022-1236(02)00049-6](https://doi.org/10.1016/S0022-1236(02)00049-6).
[Author preprint arXiv:math/0112294v2](https://arxiv.org/pdf/math/0112294v2),
11 January 2002, Theorem 3.5 (p. 11).

[4] S. Kakutani, *Concrete representation of abstract (L)-spaces
and the mean ergodic theorem*, Ann. of Math. (2) **42** (1941),
523–537. DOI: [10.2307/1968915](https://doi.org/10.2307/1968915).
The bibliographic record is available; the representation
statement used here is given explicitly in [5].

[5] S. Teerenstra and A. C. M. van Rooij, *An extension of the
Kakutani–Bohnenblust characterization of Lp-spaces to p in
(0,infinity)*, Positivity **24** (2020), 1461–1477.
DOI: [10.1007/s11117-020-00741-1](https://doi.org/10.1007/s11117-020-00741-1).
Definition 1.2 and Theorem 1.3 give the linear isometric lattice
representation, in particular for \(p=1\).
