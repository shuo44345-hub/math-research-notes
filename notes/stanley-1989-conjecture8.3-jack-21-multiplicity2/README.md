---
title: "Stanley's Jack positivity conjecture for multiplication by (2,1) in multiplicity two"
date: "2027-01-01"
---

**Scope.** AI-assisted mathematical research note, independently checked internally. The result proves a particular infinite family of cases of Stanley's Conjecture 8.3; it is not a complete solution of that conjecture.

## 1. Statement and normalization

We work in the ring of symmetric functions over \(\mathbb Q(\alpha)\), where \(\alpha\) is indeterminate. For a partition \(\rho\) and a box \(s=(i,j)\) of its Young diagram, write
\[
 a_\rho(s)=\rho_i-j,\qquad \ell_\rho(s)=\rho'_j-i .
\]
Here the prime on \(\rho\) denotes conjugation of partitions. Define the lower and upper hooks
\[
 L_\rho(s)=\alpha a_\rho(s)+\ell_\rho(s)+1,\qquad
 U_\rho(s)=\alpha(a_\rho(s)+1)+\ell_\rho(s).
\]
Let \(H_\rho=\prod_{s\in\rho}L_\rho(s)\) and \(H'_\rho=\prod_{s\in\rho}U_\rho(s)\). With the usual monic Jack functions \(P_\rho=P_\rho^{(\alpha)}\), the integral Jack function \(J_\rho=H_\rho P_\rho\) has squared norm \(j_\rho=H_\rho H'_\rho\) for the scalar product \(\langle p_\sigma,p_\tau\rangle_\alpha=\delta_{\sigma,\tau}z_\sigma\alpha^{\ell(\sigma)}\). In this scalar product \(p_\sigma\) is a power-sum product, \(\ell(\sigma)\) is the number of parts of \(\sigma\), and \(z_\sigma=\prod_r r^{m_r(\sigma)}m_r(\sigma)!\). These are the conventions of Stanley [1, Sections 1 and 5].

For partitions \(\mu,\nu,\lambda\) define
\[
 G_{\mu,\nu}^{\lambda}(\alpha)=\langle J_\mu J_\nu,J_\lambda\rangle_\alpha.
 \tag{1}
\]
We distinguish this scalar product from the rational coefficient \([J_\lambda](J_\mu J_\nu)=G_{\mu,\nu}^{\lambda}/j_\lambda\). Stanley [1, Conjecture 8.3, p. 110] conjectured that every scalar product (1) is a polynomial in \(\alpha\) with nonnegative integer coefficients. Polynomiality and integrality follow from the combinatorial formula for Jack polynomials of Knop and Sahi [3]; it is coefficientwise nonnegativity that is at issue. Write \(c_{\mu,\nu}^{\lambda}\) for the ordinary Schur Littlewood–Richardson coefficient \([s_\lambda](s_\mu s_\nu)\).

**Theorem 1.** For every pair of partitions \(\mu,\lambda\) with \(c_{\mu,(2,1)}^{\lambda}=2\), the polynomial \(G_{\mu,(2,1)}^{\lambda}(\alpha)\) has nonnegative integer coefficients. An explicit positive polynomial in two hook-gap variables, times a product of ordinary lower and upper Jack hooks of \(\mu,\lambda\), gives its value.

When the ordinary Littlewood–Richardson coefficient is one, the stronger hook-product assertion of Stanley's Conjecture 8.5 for \(\nu=(2,1)\) was already established by Stanley [1, p. 114]. He explicitly used a signed combination of Pieri expansions there, and also recorded Hanlon's example with \(c=2\). Our contribution is a cancellation and a positive polynomial formula in multiplicity two, using a vertical-strip form of the same classical method.

A closely related approach through windows is due to Mickler [5, Section 3, Corollary 3.2 and Conjecture 3.3 in v3]. It treats this family using the conjectural Windowing property. The later paper [6, Section 5.6, Conjecture 5.17] also makes a related positivity assertion for the formal hook-polynomial construction. We do not assume either conjectural identification. The translation and rotation results of Bravi and Gandini [4, Theorems 10 and 15] are known and distinct from the assertion here for arbitrary gaps between the three boxes. The recent congruences of [7] are not a positivity result. The multiplicity-one product formula in the Macdonald setting announced by Safonkin [8, Theorem 4] concerns \(c=1\), not the case in Theorem 1.

## 2. The three corners and a signed Pieri identity

By the ordinary Littlewood–Richardson tableau rule, \(c_{\mu,(2,1)}^\lambda=2\) if and only if the skew diagram \(\lambda/\mu\) consists of three boxes in distinct rows and distinct columns. In fact, a tableau with content \((2,1)\) has two ones and a two, so there are at most two lattice reading words, \(112\) and \(121\). If there are two boxes in a row, the nonincreasing order in that row in the right-to-left reading word excludes at least one of these words. If there are two boxes in a column, strict increase down the column also excludes at least one (there is no pair of positions with a strict increase in both words). Conversely, with distinct rows and columns there are no such constraints, and both words are valid.

Label the three boxes by \(b_a=(i_a,j_a)\), \(a=1,2,3\), with \(i_1<i_2<i_3\). Since each added box is the new end of its row and \(\lambda\) is a partition, we have \(j_1>j_2>j_3\). Each \(b_a\) is addable to \(\mu\) on its own: if its row were immediately preceded by a row of the same length in \(\mu\), that row would have to be increased too in \(\lambda\), using the same column, contrary to the hypothesis. Thus any subset of the three boxes can be added to \(\mu\), in any order, giving a partition. In particular,
\[
 \mu_{i_a}=j_a-1,\qquad \mu'_{j_a}=i_a-1.
 \tag{2}
\]
This remains true when a box is in a new last row.

For the rest of the proof use \(f_{\mu,\nu}^{\lambda}=[P_\lambda](P_\mu P_\nu)\). By the normalization and norm formulas,
\[
 G_{\mu,\nu}^{\lambda}=H_\mu H_\nu H'_\lambda f_{\mu,\nu}^{\lambda}.
 \tag{3}
\]

The vertical-strip Pieri rule for Jack polynomials [2, Theorem 6.3] gives
\[
 e_rP_\gamma=\sum_\eta \psi'_{\eta/\gamma}P_\eta,
 \qquad
 \psi'_{\eta/\gamma}=
 \prod_{s\in\mathcal C\setminus\mathcal R}
 \frac{B_\eta(s)}{B_\gamma(s)},\qquad B_\rho(s)=\frac{L_\rho(s)}{U_\rho(s)} .
 \tag{4}
\]
The sum is over \(\eta\supseteq\gamma\) with \(\eta/\gamma\) a vertical \(r\)-strip (distinct rows); \(\mathcal C,\mathcal R\) refer to the old boxes in columns and rows meeting the strip, respectively. Equivalently, the product uses boxes in a column which gains a box and in a row which does not gain a box. Also \(P_{(1^r)}=e_r\). From (4), applied to \(e_1P_{(1,1)}\), we obtain
\[
 e_2 e_1=P_{(2,1)}+\frac{3\alpha}{\alpha+2}e_3.
 \tag{5}
\]
Indeed, the coefficient of \(P_{(2,1)}\) is one (the new column has no old boxes), and that for \(P_{(1,1,1)}\) is the product of the two \(B\)-ratios in the first column, which telescopes to \(3\alpha/(\alpha+2)\). Since \(H_{(2,1)}=\alpha+2\), (3) and (5) express the desired scalar product as
\[
 G_{\mu,(2,1)}^\lambda
 =H_\mu H'_\lambda\left(
 (\alpha+2)[P_\lambda](P_\mu e_2e_1)
 -3\alpha[P_\lambda](P_\mu e_3)\right).
 \tag{6}
\]

## 3. Hook isolation for the three paths

Define the positive hook-gaps
\[
 d_{ab}=\alpha(j_a-j_b)+(i_b-i_a)\quad(a<b),\qquad
 u=d_{12},\ v=d_{23},\ w=d_{13}=u+v .
 \tag{7}
\]
Let \(Q(d)=d^2-\alpha^2\). The full three-box vertical-strip coefficient in (4) is \(\psi_3=\psi'_{\lambda/\mu}\). In the product \(H_\mu H'_\lambda\psi_3\) each factor \(L_\mu(s)U_\lambda(s)\) for \(s\in\mathcal C\setminus\mathcal R\) is replaced by \(U_\mu(s)L_\lambda(s)\); all other hook factors remain unchanged. New boxes of \(\lambda\) contribute their upper hooks just as in \(H'_\lambda\). Thus \(H_\mu H'_\lambda\psi_3\) is a product of lower and upper hooks.

For each \(a<b\), the crossing cell \(s_{ab}=(i_a,j_b)\) is in \(\mu\) by (2). Its row and column both increase in \(\lambda\), so it does not occur in the ratio product for \(\psi_3\). In \(\mu\) its arm and leg lengths are \(j_a-j_b-1\) and \(i_b-i_a-1\), while both lengths increase by one in \(\lambda\). The two hook factors for this cell in \(H_\mu H'_\lambda\psi_3\) are exactly
\[
 L_\mu(s_{ab})=d_{ab}-\alpha,\qquad U_\lambda(s_{ab})=d_{ab}+\alpha .
\]
The three crossing cells are distinct. Removing these six factors defines a product \(H\) of the remaining lower and upper hooks (possibly an empty product), such that
\[
 H_\mu H'_\lambda\psi_3=H Q(u)Q(v)Q(w).
 \tag{8}
\]
In particular \(H\in\mathbb Z_{\ge0}[\alpha]\).

There are three paths contributing to \([P_\lambda](P_\mu e_2 e_1)\): choose two of the three corners for the first (two-box) strip and the remaining singleton for the second strip. Compare the product of the two Pieri coefficients along such a path with the one-step coefficient \(\psi_3\). For any old box whose row is not among the three increasing rows, the column can increase only once, so its factor is unchanged in the comparison. No new box can contribute a ratio at the other stage, because each column of a new box increases only once. For any old box whose row and column both increase, the only possibilities are the three crossing cells \(s_{ab}\): rows \(i_b\) below \(i_a\) have no box in the larger column \(j_a\). When the two associated corners are added at the same stage the crossing cell is not used in either ratio product. When they are separated, it is used at the stage adding the lower corner (which increases its column), and its arm length then depends on whether the upper corner has been added already.

For a crossing gap \(d=d_{ab}\), put \(R_-(d)\) for the extra ratio if the lower corner is added earlier than the upper, and \(R_+(d)\) if it is added later. Initially \(L=d-\alpha\) and \(U=d-1\). Increasing the leg adds 1 to both hooks; increasing the arm adds \(\alpha\) to both. The factors \(B_{\text{after}}/B_{\text{before}}\) at the column-increase stage give
\[
 R_-(d)=\frac{(d-\alpha+1)(d-1)}{(d-\alpha)d},
 \qquad
 R_+(d)=\frac{(d+1)(d+\alpha-1)}{d(d+\alpha)} .
 \tag{9}
\]
All divisions are valid in \(\mathbb Q(\alpha)\), since both coordinate gaps in (7) are positive integers.

If the singleton is the first (uppermost) corner, the extra factors are \(R_-(u)R_-(w)\). For the middle corner they are \(R_+(u)R_-(v)\), and for the bottom corner they are \(R_+(w)R_+(v)\). Therefore the coefficient of \(P_\lambda\) in \(P_\mu e_2e_1\) is exactly
\[
 \psi_3\big(R_-(u)R_-(w)+R_+(u)R_-(v)+R_+(w)R_+(v)\big).
 \tag{10}
\]

## 4. Exact cancellation and a positive certificate

Set \(\delta=\alpha-1,\ k=\alpha\delta,\ D(d)=Q(d)+\delta\). Direct multiplication of (9) yields
\[
 Q(d)R_-(d)=D(d)+\frac{k}{d},\qquad
 Q(d)R_+(d)=D(d)-\frac{k}{d}.
 \tag{11}
\]
Write \(Q_u=Q(u)\), \(D_u=D(u)\), and similarly for \(v,w\). Combining (6), (8), (10) and (11), the scalar product equals \(HF\), with
\[
\begin{aligned}
 F={}&(\alpha+2)S-3\alpha Q_uQ_vQ_w,\\
 S={}&(D_u+k/u)(D_w+k/w)Q_v\\
 &+(D_u-k/u)(D_v+k/v)Q_w\\
 &+(D_w-k/w)(D_v-k/v)Q_u .
\end{aligned}
 \tag{12}
\]
Expand \(D=Q+\delta\). Terms with \(k\) but no \(\delta\) from the linear expansion cancel in pairs. The terms of type \(\delta k\) also cancel, using \(w=u+v\), because
\[
 \frac{Q_v-Q_w}{u}+\frac{Q_w-Q_u}{v}+\frac{Q_v-Q_u}{w}=0.
\]
The terms of type \(k^2\) have the total coefficient
\[
 \frac{Q_v}{uw}-\frac{Q_w}{uv}+\frac{Q_u}{vw}
 =\frac{vQ_v-wQ_w+uQ_u}{uvw}=-3 .
\]
The last step follows from \(u^3+v^3-(u+v)^3=-3uv(u+v)\), with the remaining terms involving \(\alpha^2\) canceling. It follows that
\[
 S=3Q_uQ_vQ_w+2\delta(Q_uQ_v+Q_uQ_w+Q_vQ_w)
       +\delta^2(Q_u+Q_v+Q_w)-3k^2 .
\]
The polynomial \(F\) in (12) is consequently
\[
 \boxed{F=6Q_uQ_vQ_w+(\alpha+2)\left[
 2(\alpha-1)(Q_uQ_v+Q_uQ_w+Q_vQ_w)
 +(\alpha-1)^2(Q_u+Q_v+Q_w-3\alpha^2)\right].}
 \tag{13}
\]

To see coefficientwise positivity, write the two smaller gaps as
\[
 u=\alpha+1+X,\qquad v=\alpha+1+Y,
\]
where
\[
 X=\alpha(j_1-j_2-1)+(i_2-i_1-1),\qquad
 Y=\alpha(j_2-j_3-1)+(i_3-i_2-1).
 \tag{14}
\]
Both \(X\) and \(Y\) belong to \(\mathbb Z_{\ge0}[\alpha]\) by the strict row and column ordering. Before substituting (14), treat them as two independent indeterminates. The expansion of the polynomial (13), with \(w=u+v\), is given by the following table. The entry \((p,q)\) gives the coefficient of \(X^pY^q\) for \(p\ge q\); for \(p>q\) the coefficient of \(X^qY^p\) is identical. All unlisted coefficients vanish. One may verify the identity by substituting \(Q_u=(\alpha+1+X)^2-\alpha^2\), \(Q_v=(\alpha+1+Y)^2-\alpha^2\), \(Q_w=(2\alpha+2+X+Y)^2-\alpha^2\) into (13) and expanding.

| \((p,q)\) | Coefficient |
|:---:|:---|
| \((4,2)\) | \(6\) |
| \((4,1)\) | \(12\alpha+12\) |
| \((4,0)\) | \(2\alpha^2+14\alpha+2\) |
| \((3,3)\) | \(12\) |
| \((3,2)\) | \(60\alpha+60\) |
| \((3,1)\) | \(76\alpha^2+172\alpha+76\) |
| \((3,0)\) | \(12\alpha^3+96\alpha^2+96\alpha+12\) |
| \((2,2)\) | \(168\alpha^2+366\alpha+168\) |
| \((2,1)\) | \(156\alpha^3+588\alpha^2+588\alpha+156\) |
| \((2,0)\) | \(22\alpha^4+216\alpha^3+424\alpha^2+216\alpha+22\) |
| \((1,1)\) | \(112\alpha^4+666\alpha^3+1144\alpha^2+666\alpha+112\) |
| \((1,0)\) | \(12\alpha^5+174\alpha^4+570\alpha^3+570\alpha^2+174\alpha+12\) |
| \((0,0)\) | \(24\alpha^5+192\alpha^4+378\alpha^3+192\alpha^2+24\alpha\) |

Every coefficient in this finite polynomial identity is nonnegative; after (14), \(F\in\mathbb Z_{\ge0}[\alpha]\). Equation (8) already gave \(H\in\mathbb Z_{\ge0}[\alpha]\), hence \(G_{\mu,(2,1)}^\lambda=HF\in\mathbb Z_{\ge0}[\alpha]\). This proves Theorem 1 for arbitrary three addable corners. The algebraic identity (13) and its complete expansion, not a check of finitely many partitions, are the certificate of positivity. \(\square\)

## 5. Checks and boundaries of the result

For example, \(\mu=(2,1)\), \(\lambda=(3,2,1)\) have \(X=Y=0\) and \(H=\alpha^3\). The result gives
\[
 G_{21,21}^{321}=6\alpha^4(\alpha+2)(2\alpha+1)(2\alpha^2+11\alpha+2).
\]
This agrees with the normalized rational coefficient in [5, equation (2)] after multiplying by \(j_{321}\). For \(\mu=(3,1)\), \(\lambda=(4,2,1)\), the gaps give \(X=\alpha,\ Y=0\), and \(H=2\alpha^4\). Our expression reproduces Hanlon's example from Stanley [1, p. 114]:
\[
 8\alpha^5(9+97\alpha+294\alpha^2+321\alpha^3+131\alpha^4+12\alpha^5).
\]
These are checks against known individual values, not new instances to claim as priority.

The companion program implements exact multivariate polynomial arithmetic with integer coefficients. It checks (12)–(13) as a polynomial identity after multiplying by \(uvw\), the displayed expansion of (13) in \(\alpha,X,Y\), and the two individual known values above. It also checks direct rational Pieri products for triples of addable corners of all partitions of size at most ten at several positive rational parameter values. That last finite check is only a regression for the hook bookkeeping.

No assumption about the proposed windowing or general factorization of Jack structure constants was used. We prove only the \(c=2,\ \nu=(2,1)\) family of Conjecture 8.3 (or the equivalent interchange of the two factors); other multiplicities and other factors are not treated. We do not claim a proof of the conjecture in general, of a Macdonald positivity conjecture, or of a conjectural formula for the formal hook-polynomial construction.

## References

[1] R. P. Stanley, *Some combinatorial properties of Jack symmetric functions*, Advances in Mathematics 77 (1989), no. 1, 76–115, [DOI](https://doi.org/10.1016/0001-8708(89)90015-7), [author PDF](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf), especially Theorems 5.8, 6.1 and Conjectures 8.3, 8.5, p. 114.

[2] F. Knop and S. Sahi, *Difference equations and symmetric polynomials defined by their zeros*, International Mathematics Research Notices 1996, no. 10, 473–486, [DOI](https://doi.org/10.1155/S107379289600030X), [arXiv:q-alg/9610017v1](https://arxiv.org/pdf/q-alg/9610017v1), Theorem 6.3.

[3] F. Knop and S. Sahi, *A recursion and a combinatorial formula for Jack polynomials*, Inventiones Mathematicae 128 (1997), 9–22, [DOI](https://doi.org/10.1007/s002220050134), [arXiv:q-alg/9610016](https://arxiv.org/abs/q-alg/9610016). For the implication for polynomiality and integrality of (1), see also the discussion in [4, Section 1].

[4] P. Bravi and J. Gandini, *Some combinatorial properties of skew Jack symmetric functions*, Electronic Journal of Combinatorics 29 (2022), no. 2, #P2.24, [DOI](https://doi.org/10.37236/10542), especially Theorems 10 and 15 and Conjecture 28.

[5] R. Mickler, *The Stanley conjecture revisited*, [arXiv:2401.01582v3](https://arxiv.org/html/2401.01582v3), 20 July 2025, Section 3; earlier versions have different numbering.

[6] R. Mickler, *Hidden structure of Jack Littlewood–Richardson coefficients*, [arXiv:2605.10608v1](https://arxiv.org/html/2605.10608v1), 11 May 2026, Section 5.6.

[7] R. Mickler, *Congruences of shifted Jack Littlewood–Richardson coefficients*, [arXiv:2606.17822v3](https://arxiv.org/html/2606.17822v3), 7 December 2026.

[8] N. Safonkin, *Remarks on Stanley's conjecture for Macdonald polynomials*, [arXiv:2612.37640v1](https://arxiv.org/html/2612.37640v1), 22 December 2026, Theorem 4 (announced multiplicity-one product formula).

[9] M. J. Schlosser, *Explicit computation of the \(q,t\)-Littlewood–Richardson coefficients*, [author PDF](https://www.mat.univie.ac.at/~schlosse/pdf/qtlr.pdf), Proceedings of the Workshop on Jack, Hall–Littlewood and Macdonald Polynomials (2003 meeting), Contemporary Mathematics, 2006. General computational formulas using inverse Pieri procedures are known; the contribution here is a coefficientwise positive formula.

The result was derived and independently cross-checked within an AI-assisted research process. A bounded scholarly and repository search found no matching unconditional multiplicity-two positivity proof in this full three-corner domain; this is not an exhaustive priority claim or external peer review.
