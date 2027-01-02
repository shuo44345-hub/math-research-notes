---
title: "Two quartic counterexamples to the Berardini–Nardi conjecture on Frobenius-classical components"
date: "2027-01-02"
---

# 1. Statement and result

Let $q$ be a prime power, $\Phi_q$ the coordinatewise $q$-power Frobenius map on $\mathbb P^3$, and $S=V(f)$ a geometrically integral normal projective surface defined over $\mathbb F_q$. For a homogeneous defining polynomial $f$, put
$$
h_f=\sum_{i=0}^3 X_i^q\frac{\partial f}{\partial X_i},
\qquad
C_\Phi^S=V(f,h_f).
$$
At a nonsingular point of $S$, the second equation means that the Frobenius image of the point lies in its tangent plane. A surface is Frobenius classical if this locus has dimension one, rather than being the whole surface.

Berardini and Nardi [1, Conjecture 1, Section 3.2.3] conjectured that every non-plane Frobenius-classical component of $C_\Phi^S$ on a Frobenius-classical surface has degree greater than $q$. This is the statement in the revised preprint (arXiv:2111.09578v2, p. 12); the stronger component-uniqueness assertion of the initial preprint is not at issue. The authors assume normality of the surface in their setup, not necessarily smoothness. We will work with absolutely irreducible curves defined over the ground field, so that no distinction between geometric and ground-field irreducibility can affect the counterexamples.

**Theorem.** Conjecture 1 of [1] is false, even in the regime where the degree of the surface is less than $q$ and the surface is smooth. Let
$$
\begin{aligned}
Q_1&=XZ-Y^2,\\
Q_2&=XW-YZ,\\
Q_3&=YW-Z^2.
\end{aligned}
$$
For $q=5$, take the quartic surface
$$
S_5:\quad f_5=X^2Q_2-(ZW+XY)Q_1=0,
\tag{1}
$$
and for $q=7$ take the quartic surface
$$
S_7:\quad f_7=XYQ_1+(W^2-X^2)Q_2-ZWQ_3=0.
\tag{2}
$$
Over their respective finite fields, both surfaces are geometrically integral, normal and Frobenius classical; $S_7$ is moreover geometrically smooth. In both cases the twisted cubic
$$
C=\{(s^3:s^2t:st^2:t^3):(s:t)\in\mathbb P^1\}
\tag{3}
$$
is a non-plane, smooth, absolutely irreducible Frobenius-classical component of $C_\Phi^{S_q}$. Its degree is $3<q$, while $\deg S_q=4<q$. The Gauss map of each surface restricted to $C$ is separable.

We give elementary polynomial proofs of all the assertions about these two examples. No assertion concerning infinitely many fields is made.

# 2. The twisted cubic and its Frobenius orders

The map in (3) is the degree-three Veronese embedding of the projective line, so its image is smooth, absolutely irreducible and of degree three. The four coordinate monomials are linearly independent, so this curve is not contained in any plane, even over the algebraic closure. On its dense affine chart $s=1$ its coordinates are $(1,t,t^2,t^3)$. It satisfies each of $Q_1=Q_2=Q_3=0$.

Recall from [1, Proposition 1.1], or the Stöhr–Voloch theory [2], that the Frobenius orders of such a curve are $(0,1,2)$ if the determinant formed by the Frobenius coordinate row, the coordinate row, and the first and second Hasse derivative rows is not identically zero. These are the smallest possible three orders. For (3) that determinant is
$$
\begin{vmatrix}
1&t^q&t^{2q}&t^{3q}\\
1&t&t^2&t^3\\
0&1&2t&3t^2\\
0&0&1&3t
\end{vmatrix}
=-(t^q-t)^3.
\tag{4}
$$
The Hasse derivatives here are defined by $D^{(j)}t^n=\binom nj t^{n-j}$. To see the identity, subtract the second row from the first and expand along the first column, obtaining the negative of the three-dimensional determinant with rows $(t^q-t,t^{2q}-t^2,t^{3q}-t^3)$, $(1,2t,3t^2)$ and $(0,1,3t)$. The latter determinant is $(t^q-t)^3$ by expansion. It is nonzero as a polynomial, so $C$ is Frobenius classical over each field.

For a polynomial $g$ write
$$
\mathcal D_q g=X^qg_X+Y^qg_Y+Z^qg_Z+W^qg_W.
$$
This is a derivation on the polynomial ring. Put $T=t^q$. Along the affine chart of $C$ the three quadrics give
$$
\begin{aligned}
\mathcal D_q Q_1&=t^2+T^2-2tT=(T-t)^2,\\
\mathcal D_q Q_2&=t^3+T^3-t^2T-tT^2=(T-t)^2(T+t),\\
\mathcal D_q Q_3&=t^3T+tT^3-2t^2T^2=(T-t)^2tT.
\end{aligned}
\tag{5}
$$
Because $Q_i|_C=0$, for any polynomial coefficient $A$ the restriction of $\mathcal D_q(AQ_i)$ to $C$ is just $A|_C\,\mathcal D_q Q_i|_C$. These elementary identities provide a direct way to prescribe Frobenius tangency along a curve without assuming anything about the ambient surface elsewhere.

# 3. The normal quartic over the field of five elements

Work over $K=\overline{\mathbb F}_5$ when checking geometric properties. Expanding (1) gives
$$
f_5=AW+B,\qquad
A=X^3-XZ^2+Y^2Z,\qquad B=XY(Y^2-2XZ).
\tag{6}
$$
We first prove that the surface is geometrically integral and normal.

The plane cubic $A=0$ is smooth: the gradient of $A$ is
$$
(3X^2-Z^2,\;2YZ,\;-2XZ+Y^2).
$$
If it vanishes at a projective point of the plane, then $YZ=0$. If $Z=0$, the first and third coordinates of the gradient give $X=Y=0$. If $Y=0$, the third gives $XZ=0$ and the first then gives $X=Z=0$. Both are impossible in projective space. Thus this cubic is geometrically smooth and hence irreducible: otherwise distinct positive-degree factors would meet in the projective plane and their intersection would be singular, or a repeated factor would give singularities along that factor.

Consequently $A$ and $B$ are relatively prime in $K[X,Y,Z]$: the irreducible cubic $A$ cannot divide any of the factors $X$, $Y$ or $Y^2-2XZ$ of degree less than three. It follows that $AW+B$ is primitive as a polynomial in $W$ over $K[X,Y,Z]$. Since it is linear and nonconstant over the fraction field of this ring, Gauss's lemma gives its irreducibility over $K$. Thus $S_5$ is geometrically integral.

Away from the vertex $(0:0:0:1)$, project from that vertex to $\mathbb P^2$ using the coordinates $(X:Y:Z)$. A singular point of $S_5$ must have $f_5=0$ and $(f_5)_W=A=0$, so its image lies in the finite intersection $A=B=0$ in $\mathbb P^2$ (the polynomials are coprime). For each point of this intersection choose representatives with one nonzero coordinate normalized to one. In the fiber a singular point must satisfy
$$
W\nabla A+\nabla B=0.
$$
The nonzero vector $\nabla A$ makes this a system with at most one solution for $W$. Hence there are at most finitely many singular points away from the vertex and at most one additional singular point at the vertex itself. An integral hypersurface satisfies Serre's condition $S_2$ (it is Cohen–Macaulay); regularity away from finitely many points on a surface gives $R_1$. By Serre's normality criterion the surface is normal over $K$, and therefore normal over $\mathbb F_5$ as well.

To prove Frobenius-classicality of $S_5$, evaluate the defining equation and its Frobenius derivative at the polynomial point $(1,u,0,-u^3)$, where $u$ is an indeterminate:
$$
f_5(1,u,0,-u^3)=0,\qquad
h_{f_5}(1,u,0,-u^3)=-u^{15}-2u^7-2u^3.
\tag{7}
$$
Both identities follow by polynomial substitution in (6), with coefficients taken modulo five. The polynomial on the right is not zero. Thus $h_{f_5}$ cannot vanish on the whole of $S_5$. Since $S_5$ is an integral projective surface, the intersection with this second hypersurface is of dimension at most one. It contains $C$ by the next calculation, so it has dimension one.

Using (5), and noting that $X^2|_C=1$ and $(ZW+XY)|_C=t^5+t$, we obtain
$$
h_{f_5}|_C=(T-t)^2\bigl(T+t-(t^5+t)\bigr)=0,\quad T=t^5.
\tag{8}
$$
In particular, $C\subseteq V(f_5,h_{f_5})$. The equality on the affine chart suffices on the entire projective curve, because the chart is dense and the conditions are homogeneous. An irreducible curve contained in a one-dimensional algebraic set is an irreducible component of that set. Equations (7)–(8) therefore prove that $C$ is a component of $C_\Phi^{S_5}$.

For completeness, in the same affine coordinate $t$ on $C$, the gradient of $f_5$ restricts to
$$
\nabla f_5|_C=(-t^7,\;2t^6+t^2,\;-t^5-2t,\;1).
\tag{9}
$$
The Gauss map on $C$ is thus defined at its generic point, and the ratio $(f_5)_Z/(f_5)_W$ along $C$ has derivative $-2\ne0$. Since the function field of $C$ is $K(t)$, this ratio has nonzero differential. A nonconstant map of a smooth curve with a nonzero differential is separable as a map to its image; here the Gauss map restricted to $C$ has this property.

# 4. The smooth quartic over the field of seven elements

We now work over $K=\overline{\mathbb F}_7$. Expanding (2) gives
$$
f_7=-X^3W+2X^2YZ-XY^3+XW^3-2YZW^2+Z^3W.
\tag{10}
$$

**Smoothness over the algebraic closure.** Its partial derivatives are
$$
\begin{aligned}
(f_7)_X&=-3X^2W+4XYZ-Y^3+W^3,\\
(f_7)_Y&=2Z(X^2-W^2)-3XY^2,\\
(f_7)_Z&=2Y(X^2-W^2)+3Z^2W,\\
(f_7)_W&=-X^3+3XW^2-4YZW+Z^3.
\end{aligned}
\tag{11}
$$
Suppose these four derivatives vanish at a projective point. If $X=W=0$, the first and last derivatives give $Y=Z=0$, a contradiction. If $X=0$ but $W\ne0$, the middle two give $Z=Y=0$, and then the first gives $W^3=0$. If $W=0$ but $X\ne0$, the middle two and the last give $Y=Z=0$ and $X^3=0$. Thus $XW\ne0$.

Scale $X=1$ and write $W=u$, $Y=v$, $Z=w$, with $u\ne0$. Set $z=u^2$ and
$$
k=\frac23(1-z)=3(1-z)\quad\text{in characteristic seven}.
$$
The middle two equations of (11) are
$$
v^2=kw,\qquad uw^2=-kv.
\tag{12}
$$
If $k=0$, then $u^2=1$, and (12) forces $v=w=0$. But the first equation of (11) would then be $u^3-3u=-2u=0$, impossible. If either $v$ or $w$ is zero and $k\ne0$, both are zero. The first and last equations would give $z=3$ and $3z=1$ respectively, incompatible in characteristic seven.

It remains to consider $uvw k\ne0$. Multiplying (12) and cancelling $vw$ gives
$$
vw=-\frac{k^2}{u},\qquad
v^3=-\frac{k^3}{u},\qquad
w^3=\frac{k^3}{u^2}.
\tag{13}
$$
Multiply the first equation of (11) by $u$ and the last by $u^2$. Substituting (13) now gives
$$
\begin{aligned}
0&=z^2-3z-4k^2+k^3=:P(z),\\
0&=-z+3z^2+4zk^2+k^3=:R(z).
\end{aligned}
$$
Substituting $k=3(1-z)$ and reducing modulo seven, these two polynomials become
$$
P(z)=z^3-3z^2+2z-2,\qquad
R(z)=2z^3-2z^2+3z-1.
$$
They cannot have a common root over any extension of $\mathbb F_7$, since direct multiplication gives the Bézout identity
$$
(-2z^2+3z+3)P(z)+z^2R(z)=1
\quad\text{in }\mathbb F_7[z].
\tag{14}
$$
We have proved that the gradient has no projective zero over the algebraic closure, and hence the hypersurface is geometrically smooth. In particular it is geometrically normal. It is geometrically integral as well: a nontrivial factorization into positive-degree homogeneous polynomials would have an intersection of the two factors in $\mathbb P^3$ and at any such point the gradient of their product would vanish. Repeated factors also force singular points.

**Frobenius tangency and properness of the locus.** On the affine chart of $C$ the coefficients of the three quadrics in (2) restrict to $t$, $t^6-1$, $-t^5$. Thus (5) gives
$$
\begin{aligned}
h_{f_7}|_C
&=(T-t)^2\bigl[t+(t^6-1)(T+t)-t^5tT\bigr]\\
&=(T-t)^2(t^7-T)=0,\qquad T=t^7.
\end{aligned}
\tag{15}
$$
This proves $C\subseteq C_\Phi^{S_7}$.

On the other hand, on the polynomial family of points $(1,u,4u^2,0)$ (where $4=1/2$ in $\mathbb F_7$) we have
$$
\begin{aligned}
f_7(1,u,4u^2,0)&=0,\\
h_{f_7}(1,u,4u^2,0)&=u^{15}-2u^9+u^3
=u^3(u^6-1)^2.
\end{aligned}
\tag{16}
$$
The second polynomial is not zero. Therefore $h_{f_7}$ does not vanish identically on the integral surface. The intersection $V(f_7,h_{f_7})$ is one-dimensional and $C$ is an irreducible component, by the same argument as for $S_5$.

Finally the gradient along the twisted cubic is
$$
\nabla f_7|_C=(t^9,\;-2t^8-t^2,\;t^7+2t,\;-1).
\tag{17}
$$
The restricted Gauss ratio $(f_7)_Z/(f_7)_W=-t^7-2t$ again has derivative $-2\ne0$. Thus this restricted Gauss map is separable.

# 5. Consequences and relation to prior work

The conjectured degree bound is $\deg C>q$. Both examples give $\deg C=3<q$; their surface degrees are $4<q$, and the second surface is geometrically smooth. Every hypothesis used in the final-version Conjecture 1 is met. This refutes the conjecture outright; no assumption that the conjecture only concerned small surface degrees or smooth surfaces would remove the second example.

The examples do not contradict the main rational-point bound in [1, Theorem 2.5], which assumes the curve is not a component of $C_\Phi^S$. In fact the twisted cubic has $q+1$ rational points, as it is isomorphic to $\mathbb P^1$, and that number is below the stated numerical bound in these examples. We do not claim to resolve the separate question of general rational-point estimates.

An important adjacent development is Arakelian and Speziali [3, Theorem 3.6 and Remark 3.12]. They study curves on Frobenius-nonclassical loci of hypersurfaces and, under their characteristic hypotheses, show that inseparability of the restricted Gauss map implies Frobenius nonclassicality of the curve. They also explicitly identify counterexamples to the earlier assertion of [1, Proposition 3.2] concerning Frobenius-*nonclassical* curves with first nontrivial Frobenius order one. That assertion is distinct from the final-version conjecture addressed here. We do not use it, or the earlier withdrawn uniqueness formulation. Our curves are Frobenius classical by (4), and the Gauss map ratios in (9) and (17) directly confirm separability. Thus the new examples lie outside the inseparability mechanism in [3].

The authors' 18 July 2024 seminar slides [4, slide 17, PDF p. 50] also state the conjectured degree bound. Bounded searches of the original title, named conjecture, Frobenius-classical components, and twisted-cubic or quartic counterexamples did not identify a direct prior statement of these counterexamples in the material examined. This is not a claim of absolute priority. The geometric facts used (the twisted cubic, Gauss's lemma, Serre's criterion, and the Frobenius-order criterion) are standard. The contribution is the two explicit quartic equations and their complete verification.

The accompanying standalone Python verifier uses only exact finite-field polynomial arithmetic to check the displayed identities, gradients, Frobenius determinant, separability ratios and Bézout certificate. Its finite projective-point enumeration is a supplementary illustration; the proofs of geometric normality and smoothness above hold over the entire algebraic closure.

# References

[1] E. Berardini and J. Nardi, *Curves on Frobenius classical surfaces in $\mathbb P^3$ over finite fields*, Acta Arithmetica **205** (2022), 323–340. DOI: [10.4064/aa211118-12-9](https://doi.org/10.4064/aa211118-12-9). [Revised preprint v2](https://arxiv.org/abs/2111.09578v2), Sections 1–3, in particular Section 3.2.3 and Conjecture 1.

[2] K.-O. Stöhr and J. F. Voloch, *Weierstrass points and curves over finite fields*, Proceedings of the London Mathematical Society (3) **52** (1986), 1–19. In particular Proposition 2.1, also restated as [1, Proposition 1.1].

[3] N. Arakelian and P. Speziali, *Curves on Frobenius nonclassical loci of hypersurfaces*, Mathematische Zeitschrift **314** (2026), article 21. DOI: [10.1007/s00209-026-04128-y](https://doi.org/10.1007/s00209-026-04128-y). [Preprint v2](https://arxiv.org/abs/2512.08874v2), Theorem 3.6, Remark 3.12.

[4] E. Berardini and J. Nardi, *On the number of rational points on curves lying on a surface in $\mathbb P^3$*, seminar slides, 18 July 2024. [Author-hosted slides](https://jnardi.perso.math.cnrs.fr/fichiers/fichierspageweb/Seminaire_SFNC_SP.pdf).
