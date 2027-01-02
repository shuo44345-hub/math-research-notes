---
title: "A corrected hexagon conditional local move for punctured-disk resistor networks"
author: "Math research notes"
date: "2 January 2027"
---

## Abstract

Conjecture 3 of Alexandr, Burks, Chepuri and Commins (arXiv:1812.01517v1, 2018) proposes a hexagon conditional local move for resistor networks in a punctured disk and gives conductance formulas in Appendix A. We show that the formulas as printed do not preserve the response matrix, even at a positive input with all transformed conductances positive. There is a single-factor correction: replace the last summand $ghijk\ell q$ of their polynomial $\gamma$ by $ghjk\ell q$. We prove the entire corrected rational identity in all seventeen positive conductance variables, whenever the transformed conductances are nonnegative. The proof splits the four local internal vertices into two pairs and uses diagonal congruences of their two-by-two internal Laplacians. We also prove that the literal printed formulas are correct at an admissible positive input exactly when $i=1$, and that the corrected scalar value of $\gamma$ is uniquely forced by response preservation if the other formula expressions are kept fixed. Thus the proposed conditional local move exists with the stated correction; it is the printed formula, not the existence conjecture, that fails.

## 1. Setting and original claim

Alexandr, Burks, Chepuri and Commins introduce additional local transformations for resistor networks in a punctured disk [1, section 5.2]. Their Conjecture 3 (p. 19) proposes a hexagon transformation, with conjectural formulas in Appendix A (pp. 24--25). They report partial response-matrix comparisons and several numerical checks. We use the actual four-author arXiv version, 1812.01517v1 (4 December 2018 submission); it is listed as a preprint on the first author's research page. The earlier November 2018 REU manuscript [2, pp. 26--27] contains the same suspect summand. No journal version is asserted.

We identify all interface vertices and labeled edges from the two diagrams on p. 24 of [1]. The six gray vertices are the upper left and upper right terminals $t_L,t_R$, middle left and middle right terminals $L_0,R_0$, and bottom left and bottom right terminals $b_L,b_R$. The white vertex is the central boundary terminal $z$. The four black internal vertices are the bottom left and bottom right vertices $x,y$ and the upper left and upper right vertices $u,v$. The edges before the move, with each conductance given first, have the following incidences:

$$
\begin{aligned}
a&:zy, & b&:zx, & c&:zL_0, & d&:zu, & e&:zv, & f&:zR_0,\\
g&:xy, & h&:L_0x, & i&:L_0u, & j&:uv, & k&:R_0v, & \ell&:R_0y,\\
m&:yb_R, & n&:xb_L, & o&:ut_L, & p&:vt_R, & q&:b_Lb_R .
\end{aligned}
$$

In the transformed network the uppercase conductances $A,\ldots,P$ have the same incidences as their lowercase counterparts, and the edge $q$ between $b_L,b_R$ is replaced by an edge $Q$ between $t_L,t_R$. All lowercase conductances are assumed strictly positive. In this note $p$ is a conductance label, not a prime number. As in [1], the move is conditional: the output conductances must be nonnegative. A zero conductance is interpreted as a zero-weight edge.

Our calculation treats all seven interface vertices as boundary vertices. In an embedding into a larger network, the gray vertices can be attached to other parts of the network [1, section 3]. Equality of the response on these seven terminals therefore establishes the local move: eliminate the four local black vertices first, add the unchanged remainder of the network, and then eliminate any remaining internal vertices. The resulting boundary response of the larger network is unchanged.

We follow [1, Definition 6] in using the negative Laplacian as the Kirchhoff matrix: positive conductance off the diagonal and negative incident-conductance sum on the diagonal. The Schur complement on the boundary gives the response. It is symmetric and has zero row sums, since the Kirchhoff matrix has these properties and its internal block is invertible. Thus it suffices to establish all off-diagonal entries.

The authors' reported check of the exterior block would, if established exactly with the formulas in use, already imply the remaining central row and column by this zero-row-sum property. We do not treat that observation as a new result or assume the reported checks as premises. Instead we give an independent identity for every response entry and an admissible rational counterexample for the literal printed expressions. The discrepancy could be a transcription error rather than an issue with the formulas on which the authors actually performed their calculations.

## 2. The correction and statement of results

The four auxiliary polynomials on p. 25 of [1] are denoted by $\alpha,\beta,\gamma,\delta$. The proposed correction changes only the last summand of $\gamma$:

$$
\boxed{\quad ghijk\ell q\ \longrightarrow\ ghjk\ell q.\quad} \tag{1}
$$

In the following factorized notation, the original $\alpha,\beta,\delta$ and the corrected $\gamma_*$ are

$$
\begin{aligned}
\alpha&=gmn+gmq+gnq+mnq,\\
\beta&=q(ab+ag+ah+an+bg+b\ell+bm+gh+g\ell+h\ell+hm+\ell n),\\
\gamma_*&=gh\ell q\big((d+i)(e+k)+j(d+i+e+k)\big),\\
\delta&=gh\ell q\big((d+i)p+(e+k)o+j(o+p)+op\big).
\end{aligned}\tag{2}
$$

In particular, the literal $\gamma$ in the source is

$$\gamma_{\mathrm{lit}}=\gamma_*+(i-1)ghjk\ell q.\tag{3}$$

The other conductance formulas of Appendix A are unchanged. We will give their useful compact factorizations below and identify all of them with the printed expressions using (2).

**Theorem.** For arbitrary strictly positive original conductances:

1. With $\gamma_*$ in place of $\gamma_{\mathrm{lit}}$, the seventeen conductance formulas on p. 25 of [1] preserve the entire seven-terminal response whenever the transformed conductances are nonnegative.
2. With the literal $\gamma_{\mathrm{lit}}$, the formulas preserve the response at an admissible input if and only if $i=1$. In particular, all seventeen inputs equal to $2$ give a counterexample to the printed identity, with all outputs strictly positive.
3. More generally, keeping the other expressions of Appendix A unchanged but substituting a common scalar in place of $\gamma$, response preservation at a positive input with defined nonnegative output conductances forces that scalar to be $\gamma_*$.

The first assertion proves a corrected conditional local move. The second concerns only the formula as printed, not the existence of such a move. The last assertion is uniqueness of the scalar within these expressions; it is not a uniqueness theorem for arbitrary conductance transformations or for general networks in a punctured disk.

## 3. Eliminating an internal pair

The two internal pairs in the hexagon are disconnected after deleting the seven terminals. It is useful to express the contribution of either pair abstractly. Suppose its positive internal bridge has conductance $g_0$, and its attachment vector to terminal $s$ is the column $w_s=(w_{s,1},w_{s,2})^{T}$ of its two conductances to that terminal (with zero entries if there is no attachment). Its positive internal Laplacian is

$$M=\begin{pmatrix} U&-g_0\\-g_0&V\end{pmatrix},\qquad UV-g_0^2>0,$$

where $U,V$ are the total incident conductances at the two internal vertices. With the source convention, the off-diagonal response contribution between two distinct terminals $s,t$ is

$$w_s^{T}M^{-1}w_t.\tag{4}$$

A direct edge between the terminals contributes its own conductance in addition. Formula (4) follows by Schur complementation of the negative internal block $-M$. In the hexagon the two contributions of this kind add, since the internal block is block diagonal. Symmetry and zero row sums then determine the diagonal entries.

The proof consists of two complementary operations: remove the bottom exposed edge $q$ and transfer part of that pair's response to three shared terminal edges, then increase the upper pair's response on those shared terminals while creating the new exposed edge $Q$.

### 3.1. Removing the bottom edge

For the bottom pair $(x,y)$ put

$$
\begin{aligned}
U_b&=b+h+n+g,& V_b&=a+\ell+m+g,\\
M_b&=\begin{pmatrix}U_b&-g\\-g&V_b\end{pmatrix},&
\Delta_b&=U_bV_b-g^2,\\
S&=\alpha+\beta=gmn+q\Delta_b,\qquad&
X&=\alpha+bmq+hmq=gmn+q(mU_b+gn),\\
Y&=\alpha+anq+\ell nq=gmn+q(nV_b+gm).
\end{aligned}\tag{5}
$$

The expressions for $S,X,Y$ follow simply by expanding (2) and the incident-conductance sums. They are strictly positive. The three shared terminals $z,L_0,R_0$ have attachment vectors $(b,a)^T,(h,0)^T,(0,\ell)^T$, respectively; the exposed bottom terminals $b_L,b_R$ have vectors $(n,0)^T,(0,m)^T$.

The bottom formulas in Appendix A, which do not use $\gamma$, have the equivalent expression

$$
(A,B,G,H,L,M,N)
=\left(\frac{aX}{S},\frac{bY}{S},\frac{XY}{mnS},
\frac{hY}{S},\frac{\ell X}{S},\frac{X}{gn},\frac{Y}{gm}\right).\tag{6}
$$

Here the uppercase $L$ and $M$ on the left are conductance labels, not the terminal $L_0$ or the internal matrix $M_b$. All seven conductances in (6) are positive.

Let $D_b=\operatorname{diag}(Y,X)$. The new internal matrix $M_b'$ satisfies the exact congruence

$$M_b'=\frac{1}{gmnS}D_bM_bD_b.\tag{7}$$

The off-diagonal entry is $-gXY/(gmnS)=-G$ as required. For the diagonal of the first internal vertex, the sum of conductances from (6) is

$$\frac{Y}{S}(b+h)+\frac{Y}{gm}+\frac{XY}{mnS}
=\frac{Y}{gmnS}\bigl(gmn(b+h)+nS+gX\bigr)
=\frac{U_bY^2}{gmnS}.$$

The last step follows from $gmn(b+h)+nS+gX=U_bY$, on substitution of (5): the $q$-coefficient of the left side is $n(U_bV_b-g^2)+g(mU_b+gn)=U_b(nV_b+gm)$. The other diagonal follows from the same calculation with the two sides exchanged. This proves (7) and guarantees internal invertibility.

For a shared terminal with original attachment $w$, its new attachment is $D_bw/S$. For an exposed bottom terminal it is $D_bw/(gmn)$. Using (7) in (4), we obtain three simple multipliers for the original mediated off-diagonal entries:

- between two shared terminals: $gmn/S$;
- between one shared and one bottom exposed terminal: $1$;
- between the two bottom exposed terminals: $S/(gmn)$.

The original mediated response between $b_L$ and $b_R$ is $gnm/\Delta_b$. Its new value is $S/\Delta_b=gnm/\Delta_b+q$. This exactly compensates the deletion of the direct edge of conductance $q$. No off-diagonal entry involving a bottom exposed terminal changes. The shared-pair entries lose $q\Delta_b/S$ times their original mediated contributions. By the inverse of the two-by-two matrix, these three positive losses are

$$
\begin{aligned}
L_0R_0:\quad w&=\frac{qgh\ell}{S},\\
zL_0:\quad c_b&=\frac{qh(V_bb+ga)}{S},\\
zR_0:\quad f_b&=\frac{q\ell(U_ba+gb)}{S}.
\end{aligned}\tag{8}
$$

The transformation of the upper pair will make up the first loss, and the original direct edges $c,f$ will be adjusted in the final step.

### 3.2. Creating the upper edge

For the upper pair $(u,v)$ write

$$
U_t=d+i+o+j,\qquad V_t=e+k+p+j,\qquad
M_t=\begin{pmatrix}U_t&-j\\-j&V_t\end{pmatrix},\qquad
\Delta_t=U_tV_t-j^2.\tag{9}
$$

Its shared-terminal vectors are $(d,e)^T,(i,0)^T,(0,k)^T$ for $z,L_0,R_0$, and its two exposed-terminal vectors are $(o,0)^T,(0,p)^T$. All parameters in (9) are positive and $\Delta_t>0$.

Define

$$
\begin{aligned}
s&=1+\frac{w\Delta_t}{ijk},\\
\lambda&=1+\frac{w\big(V_t(d+i)+j(e+k)\big)}{ijk},\\
\mu&=1+\frac{w\big(U_t(e+k)+j(d+i)\big)}{ijk}.
\end{aligned}\tag{10}
$$

These numbers are strictly greater than $1$. Their defining identities, using (9), are

$$
U_t\lambda=s(d+i)+o+j\mu,\qquad
V_t\mu=s(e+k)+p+j\lambda.\tag{11}
$$

For example, subtracting $j\mu$ from $U_t\lambda$ in (10) gives $U_t-j+w\Delta_t(d+i)/(ijk)=s(d+i)+o$. The other equality is analogous.

We now choose the upper conductances and the new exposed edge to be

$$
(D,E,I,J,K,O,P,Q)=
\left(d\lambda,e\mu,i\lambda,\frac{j\lambda\mu}{s},k\mu,
\frac{o\lambda}{s},\frac{p\mu}{s},\frac{opw}{ik s}\right).\tag{12}
$$

All are positive. Let $D_t=\operatorname{diag}(\lambda,\mu)$. The resulting internal matrix satisfies

$$M_t'=\frac{1}{s}D_tM_tD_t.\tag{13}$$

The off-diagonal entry is clear from (12); the first diagonal is

$$\lambda(d+i)+\frac{o\lambda}{s}+\frac{j\lambda\mu}{s}
=\frac{\lambda}{s}\bigl(s(d+i)+o+j\mu\bigr)=\frac{U_t\lambda^2}{s},$$

where (11) was used, and the same argument gives the other diagonal. Thus $M_t'$ is invertible.

Shared attachment vectors are now multiplied by $D_t$, and exposed upper attachment vectors by $D_t/s$. From (4) and (13), the three corresponding response multipliers are $s$, $1$, and $1/s$. The shared-terminal contribution between $L_0,R_0$, originally $ijk/\Delta_t$, increases by exactly $w$ because of the definition of $s$. This compensates precisely the loss from the bottom pair. The two other shared-pair gains are

$$c_t=\frac{w(V_td+je)}{jk},\qquad
f_t=\frac{w(U_te+jd)}{ij}.\tag{14}$$

Between the two upper exposed terminals the original mediated response is $ojp/\Delta_t$. The new mediated value is $ojp/(s\Delta_t)$. Since

$$\left(1-\frac1s\right)\frac{ojp}{\Delta_t}=\frac{opw}{ik s}=Q,$$

the direct edge in (12) restores exactly that difference. All entries involving an upper exposed terminal are preserved.

### 3.3. Final two direct edges

Set

$$C=c+c_b-c_t,\qquad F=f+f_b-f_t.\tag{15}$$

The contribution of these two direct edges compensates the remaining bottom losses and upper gains exactly. This establishes every off-diagonal entry of the seven-terminal response. The mixed bottom/upper exposed-terminal entries are zero both before and after the move, as there is no internal path connecting the two pairs without meeting an interface terminal. Symmetry and zero row sums establish the diagonals as well.

Only $C,F$ in (15) can be negative. All fifteen other transformed conductances in (6) and (12) are strictly positive for positive original conductances. The given formulas therefore define a conditional local move precisely when $C,F$ are nonnegative, including the possibility of zero direct conductances. The two internal matrices remain invertible even at $C=0$ or $F=0$ because neither direct edge enters either internal block. This is the intended nonnegativity qualification of [1]. The algebraic identity of the Schur complements holds independently of it.

## 4. Identification with all Appendix A formulas

It remains to check that the small-matrix proof establishes the claimed correction to precisely the formulas in the paper, not just some alternative transformation. The bottom seven expressions (6) are exactly the printed $A,B,G,H,L,M,N$ on substituting (5).

For the upper expressions, let $B_0=ijkS$ and introduce the two polynomials

$$r_x=gh\ell q(d+i)p,\qquad r_y=gh\ell q(e+k)o.$$

With the corrected $\gamma_*$ from (2) one has

$$
\begin{aligned}
\gamma_*+\delta&=gh\ell q\Delta_t,\\
\gamma_*+r_x&=gh\ell q\big(V_t(d+i)+j(e+k)\big),\\
\gamma_*+r_y&=gh\ell q\big(U_t(e+k)+j(d+i)\big).
\end{aligned}\tag{16}
$$

These follow by expanding (9). In particular, expanding $\gamma_*$ gives the seven degree-six monomials preceding the final summand in the paper, plus $ghjk\ell q$ in place of its degree-seven $ghijk\ell q$. No other summand is changed. By (8), (10) and (16),

$$
s=\frac{B_0+\gamma_*+\delta}{B_0},\qquad
\lambda=\frac{B_0+\gamma_*+r_x}{B_0},\qquad
\mu=\frac{B_0+\gamma_*+r_y}{B_0}.\tag{17}
$$

Substituting these into (12) gives $D,E,I,K,O,P$ in Appendix A verbatim as rational functions with $\gamma_*$ substituted. The expressions for $J,Q$ become

$$
J=\frac{(B_0+\gamma_*+r_x)(B_0+\gamma_*+r_y)}
{ikS(B_0+\gamma_*+\delta)},\qquad
Q=\frac{hgj\ell opq}{B_0+\gamma_*+\delta},\tag{18}
$$

also the printed expressions with the correction.

Finally expand (8), (14) and (15). One obtains

$$
\begin{aligned}
C={}&c+
\frac{hjk(abq+agq+bgq+b\ell q+bmq)
-gh\ell q(de+dj+dk+dp+ej)}{jkS},\\
F={}&f+
\frac{ij\ell(abq+agq+ahq+anq+bgq)
-gh\ell q(de+dj+ei+ej+eo)}{ijS}.
\end{aligned}\tag{19}
$$

These agree term for term with $C,F$ of the printed appendix and do not use $\gamma$. Equations (6), (12), (17)--(19) account for all seventeen expressions. Thus (1) is the only change needed for the symbolic response identity, completing assertion 1 of the theorem. The role of the classical Schur-complement definition is credited to [1]; the two paired congruences supply a short independent verification without a large rational elimination in all seventeen variables.

## 5. Why the literal formula fails, and when it works

There is a simple exact witness. Set every original conductance equal to $2$. The printed expressions, in alphabetical order $A,\ldots,Q$, give the list

$$
\begin{gathered}
3/4,\ 3/4,\ 2,\ 27/8,\ 27/8,\ 2,\ 9/2,\ 3/4,\ 27/8,\\
729/256,\ 27/8,\ 3/4,\ 12,\ 12,\ 27/16,\ 27/16,\ 1/16.
\end{gathered}
$$

Every entry is strictly positive. In the original upper block, $U_t=V_t=8$ and $j=2$. From (4) the off-diagonal response between $L_0$ and $t_L$ is $ioV_t/\Delta_t=8/15$. In the transformed upper block the internal diagonals are both $2889/256$, with bridge $729/256$, the $L_0$-attachment $I=27/8$ and the $t_L$-attachment $O=27/16$. The same calculation gives the response $2889/5360$. No other local internal pair or direct edge contributes to this entry. In the source's sign convention the discrepancy is

$$\frac{2889}{5360}-\frac8{15}=\frac{91}{16080}>0.\tag{20}$$

With the corrected $\gamma_*$, the outputs $D,E,I,K$ are instead $13/4$, $J=169/62$, $O=P=52/31$ and $Q=2/31$; all other outputs are identical to the literal list. They are all positive, and the entire corrected response is equal to the original by the theorem already proved. The accompanying exact-arithmetic verifier checks both lists and both responses.

We can characterize this defect for every positive input. In (17), replacing $\gamma_*$ by any real scalar $\widehat{\gamma}$ shifts the three factors $s,\lambda,\mu$ by the same amount

$$\eta=\frac{\widehat{\gamma}-\gamma_*}{B_0}.$$

Denote the shifted factors by $\widehat s,\widehat\lambda,\widehat\mu$. Suppose the substituted formulas are defined, their outputs nonnegative, and the response is preserved. The original positive entries between $t_L$ and each of $L_0,R_0$ must then be preserved; they force the new attachments $O,I,K$ and bridge $J$ to be strictly positive, since the only interior pair that can contribute to either entry is the upper one. Hence $\widehat\lambda,\widehat\mu,\widehat s>0$, and the ratio of these two entries is defined.

In the old network, using (4) and (9), the ratio of the $(L_0,t_L)$ entry to the $(R_0,t_L)$ entry is $iV_t/(kj)$. In the substituted network the upper-right internal diagonal is the incident sum

$$V_t'= \widehat\mu(e+k)+\frac{p\widehat\mu}{\widehat s}
+\frac{j\widehat\lambda\widehat\mu}{\widehat s}.$$

Regardless of whether (13) holds for these substituted factors, the ratio from inversion of the two-by-two internal block is

$$\frac{I V_t'}{K J}
=\frac{i\big(\widehat s(e+k)+p+j\widehat\lambda\big)}
{kj\widehat\mu}.$$

Equality of responses therefore forces

$$V_t\widehat\mu=\widehat s(e+k)+p+j\widehat\lambda.\tag{21}$$

But the corrected factors satisfy (11). Subtracting its second equality from (21) leaves $\eta(V_t-e-k-j)=\eta p=0$. Since $p>0$, we conclude $\eta=0$, proving assertion 3. For the literal choice of $\widehat{\gamma}=\gamma_{\mathrm{lit}}$, (3) gives $\eta=0$ exactly when $i=1$. Conversely, if $i=1$, the printed and corrected expressions coincide, and at an admissible input the corrected theorem applies. This proves assertion 2, and explains why choices of unit conductance for the edge labeled $i$ conceal the error.

The existence and admissible positivity of the corrected move do not depend on choosing any special numerical values. The domain of the conditional construction is nonempty (the example above suffices); for fixed positive values of the other input conductances one can always take $c$ and $f$ sufficiently large to make both $C,F$ nonnegative.

## 6. Verification and scope

The accompanying verifier has two parts. First, it uses exact sparse polynomial arithmetic to check the polynomial identities underlying the factorizations and congruences (the direct edges $c,f$ enter additively), including the expansion of $\gamma_*$, the unchanged $\delta$, the two correction numerators in (19), and the defect in (21) with an arbitrary common shift. Second, it instantiates the seventeen-variable formulas literally, and compares the complete rational seven-terminal responses by elimination of the four black vertices. The exact all-$2$ counterexample, the corrected example, a sample with $i=1$, and deterministic positive rational input families verify the computations in this note. A second implementation computes the corrected factors using (5), (8), (10), (12) and (15), and is compared with the expanded formulas. The included log records the exact replay. These finite checks independently illustrate the symbolic proof; none is an extrapolation to general conductances.

We establish the precise corrected hexagon conditional local move of Conjecture 3, and a failure and exact correction criterion for its printed rational formulas. We do not assert that the two graphs are unconditionally electrically equivalent, nor that the existential conjecture is false. No conclusions are claimed about the separate irreducibility conjecture or the proposed general polygon conditional moves in the same paper. The result is an internally checked mathematical note, not a claim of external peer review or absolute priority.

## References

[1] Y. Alexandr, B. Burks, S. Chepuri and P. Commins, *Recovering Conductances of Resistor Networks in a Punctured Disk*, arXiv:1812.01517v1 (2018). [Versioned record](https://arxiv.org/abs/1812.01517v1), [PDF](https://arxiv.org/pdf/1812.01517v1). Definition 6 (p. 3), section 3 (gray interface vertices), section 5.2 (Conjecture 3, p. 19), Appendix A (hexagon diagram p. 24 and formulas p. 25). [First author's research listing](https://yuliaalexandr.github.io/research.html) describes it as a 2018 preprint.

[2] Y. Alexandr, B. Burks and P. Commins, *Recovering Conductances of Resistor Networks in a Punctured Disk*, earlier REU manuscript, 27 November 2018. [University of Minnesota hosted PDF](https://www-users.cse.umn.edu/~reiner/REU/AlexandrBurksCommins2018.pdf), pp. 26--27. It contains the same literal term in the hexagon formula. We refer to the later four-author preprint [1] for the conjecture and notation.
