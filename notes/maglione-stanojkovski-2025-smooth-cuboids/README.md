---
title: "Counting the elliptic p-groups arising from smooth cuboids"
date: 2027-01-02
---

## Abstract

We prove Conjecture 6.9 of Maglione and Stanojkovski [1] for every prime \(p\ge5\). Their isomorphism theorem identifies the indicated class-two, exponent-\(p\) groups of order \(p^9\) with elliptic curves equipped with a specified nonidentity point, up to isomorphism over the prime field. We count these classes by applying the orbit-counting lemma to short Weierstrass models and their affine marked points. The fixed sets of the scalar coordinate changes have explicit sizes. The resulting count is \(p^2+p-\gcd(p-2,3)+\gcd(p-1,4)\).

## 1. The family and the precise assertion

Let \(p\ge5\) be prime and let \(k=\mathbb F_p\). For \(a,b\in k\) with \(4a^3+27b^2\ne0\), write \(E_{a,b}\) for the smooth projective elliptic curve whose affine equation is
\[
E_{a,b}:\qquad y^2=x^3+ax+b,\qquad O=(0:1:0).
\]
Here \(O\) is the unique point at infinity and the identity of the elliptic curve. For any \(P=(\lambda,\mu)\in E_{a,b}(k)\setminus\{O\}\), Maglione and Stanojkovski [1, (1.2)--(1.3)] define an elliptic group \(G_{E_{a,b},P}(k)\) by the Baer construction applied to the alternating matrix of linear forms
\[
B_{E,P}=
\begin{pmatrix}0&J_{E,P}\\-J_{E,P}^{\mathsf T}&0\end{pmatrix},
\qquad
J_{E,P}=\begin{pmatrix}
 z_1-\lambda z_3&z_2-\mu z_3&0\\
 z_2+\mu z_3&\lambda z_1+(a+\lambda^2)z_3&z_1\\
 0&z_1&-z_3
\end{pmatrix}.
\]
The underlying alternating tensor has source \(k^6\) and target \(k^3\); in this characteristic the resulting finite groups have order \(p^9\), class two and exponent \(p\), as in [1]. The particular construction and its isomorphism theorem belong to [1]. We count exactly their family, not all groups of this order.

Write \(N_p\) for the number of group isomorphism classes as \((a,b,P)\) varies over the above set. The precise question [1, Conjecture 6.9, p. 1003] is the following.

**Theorem 1.** For every prime \(p\ge5\),
\[
\boxed{N_p=p^2+p-\gcd(p-2,3)+\gcd(p-1,4).}
\]
Equivalently the additional constant after \(p^2+p\), for \(p\equiv1,5,7,11\pmod{12}\) respectively, is \(3,1,1,-1\).

In [1, Table 1], the authors computed the classes for prime powers at most \(97\) of characteristic at least \(5\). Maglione restated this exact prime-field conjecture in [2, pp. 1443--1444, Conjecture 1] and reported verification for primes up to \(100\). We give a proof for all primes in its stated range. The prime-power question [1, Question 6.10] is separate.

## 2. Reduction to an ordinary finite group action

The main structural input is [1, Theorem A]. For a finite field \(F\) of characteristic \(p\ge5\), the groups \(G_{E,P}(F)\) and \(G_{E',P'}(F)\) are isomorphic exactly when there are \(\sigma\in\operatorname{Gal}(F/\mathbb F_p)\) and an isomorphism of elliptic curves \(\phi:E'\to\sigma(E)\) defined over \(F\) taking \(P'\) to \(\sigma(P)\). By the definition of elliptic-curve isomorphism in [1], the map preserves the identity at infinity. For \(F=k=\mathbb F_p\) the field automorphism is necessarily the identity.

Thus we must count ordinary \(k\)-isomorphism classes of pairs of an elliptic curve and a specified nonidentity rational point. This is an unweighted class count. We do not replace the points by geometric isomorphism classes over an algebraic closure, and we do not quotient by arbitrary translations of a curve.

The admissible short-Weierstrass coordinate transformations are the familiar ones recorded in [1, Remark 5.11] and [3, Chapter III, Proposition 3.1(b)]. For completeness, we verify their exact form. An isomorphism from \(E_{a,b}\) to \(E_{a',b'}\) over \(k\) preserving the origin pulls the affine coordinates on the target back to functions on the source with poles of orders \(2\) and \(3\) at \(O\), respectively, and no other poles. Indeed on the projective chart \(Y=1\) at \(O\), the equation is \(Z=X^3+aXZ^2+bZ^3\); \(X\) is a local parameter and \(Z\) has order \(3\). Hence \(x=X/Z\) and \(y=1/Z\) have the asserted pole orders.

On the affine complement of \(O\), every regular function is uniquely of the form \(f(x)+g(x)y\) with \(f,g\in k[x]\), using the monic equation in \(y^2\). The pole orders of the two nonzero summands are even and odd, respectively, so the highest pole cannot cancel. It follows that the pullbacks of the target coordinates have the form
\[
x'=\alpha x+r,\qquad y'=\eta y+s x+t,
\]
with \(\alpha,\eta\in k^\times\), \(r,s,t\in k\). Substitute into \(y'^2=x'^3+a'x'+b'\), use the equation on the source, and compare the coefficient of \(y\) in the unique normal form. This gives \(2\eta(s x+t)=0\), hence \(s=t=0\). The coefficient of \(x^2\) is then \(3\alpha^2r=0\), so \(r=0\). Comparing the leading coefficients gives \(\eta^2=\alpha^3\). For \(u=\eta/\alpha\in k^\times\), we have \(\alpha=u^2\), \(\eta=u^3\). The linear and constant coefficients give \(a'=u^4a,\ b'=u^6b\). Conversely these equations define a coordinate scaling that is an elliptic-curve isomorphism, with inverse scaling by \(u^{-1}\).

Define the finite set
\[
S=\{(a,b,x,y)\in k^4: y^2=x^3+ax+b,\quad 4a^3+27b^2\ne0\}.
\]
The isomorphisms just verified, including the position of the marked point, are precisely the action
\[
u\cdot(a,b,x,y)=(u^4a,u^6b,u^2x,u^3y),
\qquad u\in k^\times .
\tag{1}
\]
Consequently the orbit-counting lemma (also called Burnside's lemma) gives
\[
N_p=|S/k^\times|=\frac{1}{p-1}\sum_{u\in k^\times}
 |\operatorname{Fix}_S(u)|.
\tag{2}
\]
In particular, \(u=-1\) accounts for inversion of the marked point within its curve. Nonisomorphic twists with the same \(j\)-invariant are not artificially identified: (1) requires a scalar belonging to \(k^\times\), not to its algebraic closure. The exceptional \(j\)-invariants \(0,1728\) are included in this same action.

## 3. Counting the fixed sets

### 3.1. Identity

Before imposing nonsingularity, there are \(p^3\) tuples: \(a,x,y\) are arbitrary and determine \(b=y^2-x^3-ax\). To subtract the singular tuples, first note that the singular coefficient pairs are precisely
\[
(a,b)=(-3r^2,2r^3),\qquad r\in k.
\tag{3}
\]
Indeed \(x^3+ax+b\) has a repeated root \(r\) if and only if its derivative vanishes there as well, yielding (3). If \(a\ne0\) and \(4a^3+27b^2=0\), the repeated root is \(r=-3b/(2a)\in k\); if \(a=0\), then \(b=0\) and \(r=0\). This also proves uniqueness of \(r\).

For (3) the singular affine equation is
\[
y^2=(x-r)^2(x+2r).
\]
There is exactly one solution when \(x=r\), namely \(y=0\). For \(x\ne r\) we may use the parameter \(w=y/(x-r)\), which gives \(x=w^2-2r\) and \(y=w(x-r)\). This is a bijection between these affine solutions and the \(w\in k\) such that \(w^2\ne3r\). The singular curve has \(1+p-|\{w:w^2=3r\}|\) affine points. Summed over \(r\), the last cardinalities add to \(p\), because every \(w\) determines exactly one \(r=w^2/3\) in \(k\). The total number of excluded tuples is therefore \(p^2\), including the cusp \(r=0\). Thus
\[
|\operatorname{Fix}_S(1)|=|S|=p^3-p^2=p^2(p-1).
\tag{4}
\]

### 3.2. The elliptic involution

The scalar of order two is \(u=-1\). It fixes a tuple exactly when \(y=0\). There are \(p^2\) tuples with \(y=0\) before nonsingularity, because \(a,x\) determine \(b=-x^3-ax\). For a singular curve parametrized by (3), the \(y=0\) points occur at \(x=r\) or \(x=-2r\). These two roots are distinct for \(r\ne0\), with only one root when \(r=0\). Hence exactly \(2p-1\) of these tuples are singular, giving
\[
|\operatorname{Fix}_S(-1)|=p^2-(2p-1)=(p-1)^2 .
\tag{5}
\]

### 3.3. Higher orders

For a scalar \(u\) of order \(d\), the four fixed-coordinate conditions from (1) are
\[
(u^4-1)a=0,\quad(u^6-1)b=0,\quad
(u^2-1)x=0,\quad(u^3-1)y=0 .
\tag{6}
\]

* If \(d=3\), then \(a=x=0\). The equation of the marked point becomes \(b=y^2\). Nonsingularity means \(b\ne0\), giving exactly \(p-1\) tuples.
* If \(d=4\), then \(b=x=y=0\). Nonsingularity means \(a\ne0\), again giving exactly \(p-1\) tuples.
* If \(d=6\), then \(a=x=y=0\), so the point equation forces \(b=0\); this is singular and the fixed set is empty.
* For any order \(d\) other than \(1,2,3,4,6\), neither \(d\mid4\) nor \(d\mid6\). Thus \(a=b=0\) and the fixed set is empty.

These exhaust all possible scalar orders. They also explain the stabilizer contributions at the exceptional \(j\)-invariants: the order-three fixed points occur on \(a=0,\ b\ne0\), and the order-four fixed points on \(b=0,\ a\ne0\). The order-six automorphisms have no affine fixed point on a smooth curve. These familiar geometric stabilizer loci also appear in the inertia stack of the two-marked genus-one moduli space, for example in [4, Corollary 3.14]; we perform the ordinary finite-field orbit count directly.

### 3.4. Averaging

The cyclic group \(k^\times\) has \(\gcd(p-1,3)-1\) elements of order exactly three and \(\gcd(p-1,4)-2\) elements of order exactly four, since \(p-1\) is even. Substituting (4), (5) and the higher-order fixed set sizes into (2) yields
\[
\begin{aligned}
N_p
&=\frac{p^2(p-1)+(p-1)^2+
(\gcd(p-1,3)-1)(p-1)+(\gcd(p-1,4)-2)(p-1)}
{p-1}\\
&=p^2+p+\gcd(p-1,3)+\gcd(p-1,4)-4.
\end{aligned}
\]
Since \(p\ge5\) is prime, \(p\equiv1\) or \(2\pmod3\), so
\[
\gcd(p-1,3)+\gcd(p-2,3)=4 .
\]
Therefore the required count is exactly \(p^2+p-\gcd(p-2,3)+\gcd(p-1,4)\). This proves Theorem 1. \(\square\)

## 4. Scope and verification

The argument uses the published group classification [1, Theorem A], not a new classification of arbitrary class-two group tensors. The scaling description is standard [1,3], and the stabilizer geometry is classical [4]. The contribution here is the unweighted rational orbit calculation giving the requested group count over each prime field, with explicit singular corrections and all rational scalar fixed sets. A weighted stack point count would retain inverse-automorphism weights, whereas (2) counts each rational isomorphism class once.

The ordinary scalar-orbit argument does not justify the formula for the groups over nonprime fields, because the field automorphisms in [1, Theorem A] can then identify further classes. In fact [1, p. 1003] explicitly gives \(N_{25}=385\), different from the prime-formula substitution \(653\). We make no assertion about \(N_{p^e}\) for \(e>1\), or about the distinct immediate-descendant questions in [2]. A recent note [5] concerns those immediate-descendant questions, not this order-\(p^9\) count. Targeted source and title checks did not locate an earlier explicit proof of [1, Conjecture 6.9]. No absolute-priority or external-review claim is made.

The enclosed exact Python program independently enumerates the set of nonsingular tuples and partitions it into scalar orbits, keeping the actual orbit stabilizers and verifying the fixed counts for every scalar. It covers all primes from \(5\) through \(127\), including the primes beyond the original computational range. It uses integer modular arithmetic, not an elliptic-curve library, and checks the special cases and the final count. In particular it checks all four prime residue classes modulo \(12\). These finite computations illustrate and independently check the arithmetic of the proof; the proof itself applies to every prime \(p\ge5\).

## References

[1] J. Maglione and M. Stanojkovski, *Smooth cuboids in group theory*, Algebra & Number Theory 19(5) (2025), 967--1006. [DOI 10.2140/ant.2025.19.967](https://doi.org/10.2140/ant.2025.19.967); [arXiv:2212.03941v4](https://arxiv.org/pdf/2212.03941v4). Theorem A, (1.2)--(1.3), Remark 5.11, Table 1, Conjecture 6.9 and Question 6.10.

[2] J. Maglione, problem-session contribution in *Computational Group Theory*, Oberwolfach Reports 22(2), Report 27/2025, pp. 1443--1444, Conjecture 1. [DOI 10.4171/OWR/2025/27](https://doi.org/10.4171/OWR/2025/27); [report PDF](https://content.ems.press/assets/public/full-texts/serials/owr/22/2/14299292/online/10.4171-owr-2025-27.pdf).

[3] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Graduate Texts in Mathematics 106, Springer (2009), Chapter III, Proposition 3.1(b), p. 59. [DOI 10.1007/978-0-387-09494-6](https://doi.org/10.1007/978-0-387-09494-6).

[4] N. Pagani, *Chen--Ruan Cohomology of \(\mathcal{M}_{1,n}\) and \(\overline{\mathcal{M}}_{1,n}\)*, Annales de l'Institut Fourier 63(4) (2013), 1469--1509, Corollary 3.14. [DOI 10.5802/aif.2808](https://doi.org/10.5802/aif.2808).

[5] A. Ferudun, *Immediate Descendants of the Elliptic-Curve Groups of Maglione and Stanojkovski*, unrefereed preprint (28 October 2026). [DOI 10.5281/zenodo.23709710](https://doi.org/10.5281/zenodo.23709710); [title and abstract](https://eulersolve.org/papers/owr-14299292-015/). This concerns the distinct later immediate-descendant questions.
