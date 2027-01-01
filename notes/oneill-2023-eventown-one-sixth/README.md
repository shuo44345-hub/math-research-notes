# Eventown supersaturation up to one sixth of the extremal size

**Research note, 2 January 2027.** A stronger constant-proportion range of O'Neill's Conjecture 1 on eventown supersaturation. The result holds for every ambient dimension, with both parities included. The main new estimate keeps the nonzero-character Parseval mass and the edges between the two halves of each coset in the generator-switching argument; a two-layer bound with an integral estimate for the remaining layers then yields the larger range. The final fixed-dimensional scalar inequalities are verified by a complete exact rational enclosure of continuous intervals, not by testing finitely many families or sampling points. This is a computer-assisted partial result, not the entire conjecture, and is prepared for independent internal review, not presented as externally peer reviewed or as a claim of absolute priority.

## 1. Statement and previous results

For a family \(\mathcal F\) of distinct even-sized subsets of \([n]=\{1,\ldots,n\}\), write \(e(\mathcal F)\) for the number of unordered pairs of distinct members with odd intersection size. An eventown family is such a family with \(e(\mathcal F)=0\). The Berlekamp–Graver eventown theorem [1, 2] gives extremal size \(M=2^{\lfloor n/2\rfloor}\).

**Theorem.** Let \(n\ge1\), \(M=2^{\lfloor n/2\rfloor}\), and let \(s\) be an integer with \(1\le s\le M/6\). For every family \(\mathcal F\) of even-sized subsets of \([n]\) satisfying \(|\mathcal F|\ge M+s\),

\[
e(\mathcal F)\ \ge\ \frac{sM}{2}.
\tag{1}
\]

The bound is attained for this range (by the previously known constructions, not a new construction here).

O'Neill [3, Conjecture 1] asks for the same lower bound throughout \(3\le s\le M-2^{\lfloor n/4\rfloor}\). He proved the cases \(s=1,2\) and gave matching constructions when \(4\mid n\). Antipov and Cherkashin [4] used spectral methods to obtain a weaker general bound. Wei, Zhao, Zhang and Ge [5, Theorems I.5 and I.7 of the author preprint] obtained the exact bound for sufficiently large \(n\) and \(s\le 2^{\lfloor n/8\rfloor}/n\), and the general quadratic lower bound \(e(\mathcal F)\ge s(M+s)/4\) for \(|\mathcal F|=M+s\); the latter form is explicit in their proof of Theorem I.7. Han, Zhang and Zhao [6, Theorem 1.2] established (1) for all \(n\) in the range \(1\le s\le M/26\), and their Proposition 4.2 gives a weaker lower bound for all \(s\) by taking subfamilies and using the quadratic bound. Their Lemma 3.3 also proves the exact bound whenever a maximum eventown subfamily leaves at most \(M/2\) members outside. Their Remark 4.1 notes that the chosen constants are not optimized, and §6 asks for a larger range. Our result increases the constant proportion from \(1/26\) to \(1/6\) via an additional within-coset edge estimate and a recursive scalar bound, not just new numerical values for the stopping thresholds of their proof.

Niu, Hang and Cao [7, Theorem 1.3] gave matching constructions for every \(n\) and integer \(1\le s\le M-2\) (when that interval is nonempty), which include all parameters of the theorem. These are upper-bound constructions and do not themselves prove the universal lower bound. We give no new construction or equality classification.

Thus the new unrestricted range addressed here is \(M/26<s\le M/6\), intersected with the original conjecture's domain. We do not assert (1) beyond the stated range. The full Conjecture 1 remains outside this note. In particular, the method and the constant \(1/6\) are not claimed to be optimal. Our targeted literature and public-repository checks located the cited earlier bounds and formalizations of the \(M/26\) result, not a same-range result or the stronger scalar argument below; this is not a proof of priority.

## 2. Generators and the previously settled small remainder

We recall the binary-space model and switching setup of [6, §§2–3], including the points that make the argument work for both parities of \(n\). Identify a set with its characteristic vector in \(\mathbb F_2^n\) and write \(\langle u,v\rangle=\sum_{i=1}^n u_iv_i\) in \(\mathbb F_2\). The even-weight subspace is

\[
V=\{v\in\mathbb F_2^n:\langle v,\mathbf 1\rangle=0\}.
\]

The bilinear form on \(V\) is alternating. If \(n\) is odd its radical is zero; if \(n\) is even its radical is \(\langle\mathbf 1\rangle\), since the perpendicular space of \(V\) in \(\mathbb F_2^n\) is \(\langle\mathbf 1\rangle\). Modulo its radical it is nondegenerate alternating. In a nondegenerate alternating space of dimension \(2h\), every isotropic subspace extends to a maximal isotropic space of dimension \(h\): for an isotropic space \(U\) of dimension less than \(h\), \(U^\perp\) has dimension \(2h-\dim U>\dim U\), and a vector in \(U^\perp\setminus U\) extends it. In the degenerate case, first adjoin the radical, apply this fact to the quotient and lift back. Thus every totally isotropic subspace of \(V\) lies in one of dimension \(\lfloor n/2\rfloor\). Call a space of this maximal dimension a generator. For each generator \(W\),

\[
|W|=M,\qquad W^\perp\cap V=W.
\tag{2}
\]

Indeed it contains the radical, and its quotient is maximal isotropic and hence self-perpendicular in the nondegenerate quotient. This also proves the classical size bound for an eventown family, since the span of pairwise orthogonal vectors is totally isotropic.

For a family \(\mathcal R\subset V\), take an eventown subfamily \(E\subseteq\mathcal R\) of maximum cardinality. Extend its span to some generator \(W\). Then \(E=\mathcal R\cap W\), because otherwise an additional element of \(\mathcal R\cap W\) could be added. Also \(|\mathcal R\cap W'|\le |E|\) for every generator \(W'\). This is the generator maximality used in [6, Lemma 2.3]. Let \(Y=\mathcal R\setminus E\). The symbol \(e(A,B)\) will count edges with one endpoint in \(A\) and one in the disjoint set \(B\); here an edge is a pair with bilinear product 1.

It suffices to prove (1) for a family of cardinality exactly \(M+s\), by deleting any excess members. We shall use the following old case of [6, Lemma 3.3]. Let \(E=\mathcal F\cap W\) be a maximum eventown subfamily of such an \(\mathcal F\). If \(|Y|\le M/2\) for \(Y=\mathcal F\setminus E\), set \(H=W\setminus \mathcal F\). Then \(|Y|-|H|=s\). Each vector outside \(W\) is nonorthogonal to exactly \(M/2\) vectors of \(W\), by (2) and the fact that a nonzero binary linear functional takes value 1 on half its domain. Consequently

\[
e(\mathcal F)\ge e(Y,E)
=\frac M2|Y|-e(Y,H)
\ge\frac M2(|Y|-|H|)=\frac{sM}{2}.
\tag{3}
\]

We credited and reproduced this previously settled case rather than include it as a new result. Below we may always assume the original family's first remainder exceeds \(M/2\).

## 3. Keeping the internal coset edges in the switching–Fourier inequality

Let \(\mathcal R,E,W,Y\) be as in §2, with \(\mathcal R\) nonempty. We emphasize that \(\mathcal R\) need not have size \(M+s\); the argument will be used on remainders of different sizes.

Partition \(Y\) by its cosets \(\Gamma=v+W\ne W\) in \(V\). The functional \(\lambda_\Gamma(w)=\langle v,w\rangle\) on \(W\) is nonzero by (2), and is independent of the representative \(v\). Distinct cosets give distinct functionals. (When there is a radical, not every functional need occur; this injectivity is all we need.) Put

\[
m_\Gamma=|Y\cap\Gamma|,\qquad
b_\Gamma=|\{u\in E:\lambda_\Gamma(u)=1\}|,
\qquad K_\Gamma=\ker\lambda_\Gamma.
\]

There are two affine \(K_\Gamma\)-cosets in \(\Gamma\). Denote their occupied sizes in \(Y\) by \(l_\Gamma,r_\Gamma\), so \(m_\Gamma=l_\Gamma+r_\Gamma\).

For either occupied half, choose \(z\in Y\) from that half. By construction \(z\) is orthogonal to \(K_\Gamma\); hence \(K_\Gamma\oplus\langle z\rangle\) is a generator. Its intersection with \(W\) is \(K_\Gamma\), and its part outside \(W\) is the chosen affine half. Since \(W\) maximizes the intersection with \(\mathcal R\), that half contains at most \(b_\Gamma\) points of \(Y\): the part of \(E\) retained by the switch has size \(|E|-b_\Gamma\). Thus

\[
l_\Gamma\le b_\Gamma,\qquad r_\Gamma\le b_\Gamma,
\qquad m_\Gamma\le 2b_\Gamma.
\tag{4}
\]

These are the one-dimensional switches from [6, Lemma 3.1]. Now observe a further consequence involving edges inside each coset. If \(z=v+w\) and \(z'=v+w'\) are in \(\Gamma\), then

\[
\langle z,z'\rangle=\lambda_\Gamma(w)+\lambda_\Gamma(w').
\]

Here \(\langle v,v\rangle=0\) and \(\langle w,w'\rangle=0\). Thus precisely the pairs in different halves give odd intersections: their number within the occupied coset is \(l_\Gamma r_\Gamma\). Every element of \(\Gamma\) has \(b_\Gamma\) neighbors in \(E\), so \(\sum_\Gamma m_\Gamma b_\Gamma=e(E,Y)\). Besides the bound \(\sum m_\Gamma^2\le2e(E,Y)\) used in [6], (4) gives

\[
\begin{aligned}
\sum_\Gamma m_\Gamma^2
&=\sum_\Gamma (l_\Gamma^2+r_\Gamma^2+2l_\Gamma r_\Gamma)\\
&\le \sum_\Gamma b_\Gamma(l_\Gamma+r_\Gamma)+2\sum_\Gamma l_\Gamma r_\Gamma\\
&\le e(E,Y)+2e(Y).
\end{aligned}
\tag{5}
\]

This records a cost in the remainder that is lost if one keeps only the sizes of the two affine halves.

On \(W\), the unnormalized Fourier coefficient of the indicator of \(E\) at \(\lambda_\Gamma\) is \(|E|-2b_\Gamma\). Since the occupied-coset characters are distinct and nontrivial, orthogonality of characters gives the centered Parseval bound

\[
\sum_\Gamma (|E|-2b_\Gamma)^2
\le M|E|-|E|^2.
\tag{6}
\]

The subtracted term is the square of the trivial character coefficient. The uncentered Parseval argument in [6, Lemma 3.1] kept \(M|E|\) on the right; the removal of this one coefficient is useful here.

Write normalized sizes and edge counts as

\[
a=\frac{|E|}{M},\quad y=\frac{|Y|}{M},\quad
x=\frac{e(E,Y)}{M^2},\quad z=\frac{e(Y)}{M^2}.
\]

From \(\sum_\Gamma m_\Gamma(|E|-2b_\Gamma)=|E||Y|-2e(E,Y)\), Cauchy–Schwarz, (5), and (6), we obtain the two simultaneous inequalities

\[
(ay-2x)^2\le a(1-a)\min\{2x,\ x+2z\}.
\tag{7}
\]

This is the scalar inequality we will use. It includes the edges between the switched halves, together with the centered Parseval mass. The derivation makes no assumption on the parity of \(n\) or on any independence of the coset occupancies.

## 4. A scalar lower-bound operator

When \(0\le a<1\) and \(y\ge0\), define

\[
\begin{aligned}
R_a(y)&=\frac{2y+1-a-\sqrt{(1-a)^2+4y(1-a)}}4,\\
c_1(a,y)&=aR_a(y),\\
c_2(a,y,z)&=\frac{a(4y+1-a)-
 \sqrt{a^2(1-a)(8y+1-a)+32a(1-a)z}}8 .
\end{aligned}
\tag{8}
\]

If \(a>0\), solving the two quadratics in (7) gives \(x\ge c_1(a,y)\) and \(x\ge c_2(a,y,z)\), respectively. For the first, writing \(x=au\) gives \((y-2u)^2\le 2(1-a)u\); for the second the inequality is equivalent to

\[
4x^2-a(4y+1-a)x+a^2y^2-2a(1-a)z\le0.
\]

Both expressions in (8) are the corresponding smaller roots (with the scale factor \(a\) in the first). The second may be negative, whereas \(c_1\ge0\). If \(a=0\), both right sides of the lower bounds are zero and the same inequalities are immediate.

For \(B\ge0\), introduce the continuous scalar operator

\[
G(a,y,B)=\inf_{z\ge B}
\bigl[z+\max\{c_1(a,y),\,c_2(a,y,z),\,0\}\bigr].
\tag{9}
\]

For a decomposition as in §3 with \(0\le a<1\), if \(e(Y)/M^2\ge B\), then

\[
e(\mathcal R)/M^2=x+z\ \ge\ G(a,y,B).
\tag{10}
\]

The infimum is finite. Its integrand is continuous and at least \(z\), so it is attained. For \(a=0\), \(G(0,y,B)=B\).

We need the following elementary properties of \(G\).

### 4.1. Monotonicity and Lipschitz bounds

The number \(R_a(y)\ge0\) is the unique nonnegative solution \(u\) of

\[
y=2u+\sqrt{2(1-a)u}.
\]

Thus \(R_a(y)\) is nondecreasing in both \(a\) and \(y\). As \(y\) increases by \(\Delta\ge0\), \(R_a(y)\) increases by at most \(\Delta/2\), from the displayed equation. Accordingly \(c_1\) is nondecreasing in \(a,y\), and is \(a/2\)-Lipschitz in \(y\).

The positive part \(\max(c_2(a,y,z),0)\) is also nondecreasing in both \(a\) and \(y\) at fixed \(z\). Here is a direct argument, to account for a possibly negative second root. If \(0\le q<c_2(a,y,z)\), where \(0<a<1\), then \(ay>2q\), and the quadratic whose smaller root is \(c_2\) is positive at \(q\). Equivalently,

\[
\frac{(ay-2q)^2}{a(1-a)}>q+2z .
\tag{11}
\]

Conversely, \(q\ge0\), \(ay>2q\), and (11) imply \(q<c_2(a,y,z)\): the larger root is at least \(ay/2\) since the quadratic evaluated there is \(-a(1-a)(ay/2+2z)\le0\). The expression on the left of (11) is increasing with \(y\) when \(ay>2q\). For \(a\) in the same range, its logarithmic derivative is

\[
\frac{2y}{ay-2q}-\frac1a+\frac1{1-a}>0 .
\]

Thus increasing \(a\) or \(y\) preserves (11) and its sign condition. This proves the asserted monotonicity of the positive part, including the boundary where it is zero. At \(a=0\) it is zero and at \(y=0\) the monotonicity causes no problem.

For fixed \(0<a<1,z\ge0\), the expression \(c_2(a,y,z)\) has derivative in \(y\) at most \(a/2\), as is immediate by differentiating (8) (the square-root term being subtracted is increasing). Together with the monotonicity just proved this shows that the positive part is \(a/2\)-Lipschitz in \(y\). Also \(c_2\) decreases with \(z\).

By taking the infimum in (9), these properties imply that \(G\) is nondecreasing separately in \(a,y,B\). In \(y\), for fixed \(a,B\), it is \(a/2\)-Lipschitz: compare the integrands at the same value of \(z\) and then take the infimum. In \(B\), at fixed \(a,y\), it is 1-Lipschitz: when \(B\) increases from \(B_1\) to \(B_2\), let \(z_1\) be a minimizer in (9) for \(B_1\) and compare with \(z_2=\max(z_1,B_2)\). The increase in the additive term is at most \(B_2-B_1\), while the maximum in (9) cannot increase because \(c_2\) decreases with \(z\). Therefore for nondecreasing \(y,B\) at fixed \(a\),

\[
G(a,y',B')-G(a,y,B)\le \frac a2(y'-y)+(B'-B).
\tag{12}
\]

All these statements include \(a=0\), since in that case \(G=B\).

### 4.2. A simpler lower bound for exact computation

The certificate below does not need to evaluate the infimum in (9) exactly. Define

\[
w(a,y,B)=\max\left(B,\frac{a(3(1-a)-8y)}{32}\right).
\]

Then

\[
G(a,y,B)\ge
\max\{B+c_1(a,y),\,w(a,y,B)+c_2(a,y,w(a,y,B)),\,B\}.
\tag{13}
\]

Indeed the infimum of \(z+c_1\) on \(z\ge B\) is \(B+c_1\). The infimum of \(z+c_2(a,y,z)\) is attained at \(z=w(a,y,B)\): for \(0<a<1\), its derivative is

\[
1-\frac{2a(1-a)}{\sqrt{a^2(1-a)(8y+1-a)+32a(1-a)z}},
\]

which is increasing in \(z\), and its zero, if any in the feasible interval, is \(a(3(1-a)-8y)/32\). In the degenerate case \(a=0\), the infimum is \(B\). Each of these two separate minima, as well as \(B\), is a lower bound for the infimum of the maximum in (9). The max of those minima need not equal \(G\); (13) is only a lower bound, and suffices.

## 5. Estimating a tail of the greedy layers

Following the maximum-eventown peeling in [6, §4], decompose \(\mathcal F\) into successive maximum eventown layers, removing each chosen layer from the current remainder. The normalized layer sizes \(a_1,a_2,\ldots\) are nonincreasing, because each new remainder is a subset of the preceding remainder. Each layer is nonempty until there are no points remaining. If the normalized remainder sizes after these layers are \(y_i\), we have \(y_{i-1}=y_i+a_i\); the sum of all cross-edge counts from layers to their later remainders is exactly \(e(\mathcal F)\), as the layers have no edges internally.

For \(v\ge0\) write

\[
I(v)=\int_0^v R_0(u)\,du
=\frac{v^2+v-\bigl((1+4v)^{3/2}-1\bigr)/6}{4}.
\tag{14}
\]

For \(v=0\) this is zero; it is nonnegative and nondecreasing. Suppose a remaining family has normalized size \(Y\) and every layer peeled from it has size at most \(b\), where \(0<b<1\). The first inequality in (7) yields cross-edge count at least \(a_iR_{a_i}(y_i)M^2\ge a_iR_0(y_i)M^2\) for each layer in this remainder. For \(u\in[y_i,y_i+a_i]\), \(y_i\ge\max(0,u-b)\). Because \(R_0\) is nondecreasing, summing the resulting integral bounds on these successive intervals gives

\[
\frac{e(\text{remaining family})}{M^2}
\ge\int_0^Y R_0(\max(0,u-b))\,du
=I((Y-b)_+),
\tag{15}
\]

where \(v_+=\max(0,v)\). This estimates all later layers, including ones of very small size, without imposing any finite limit on their number. If the remaining family is empty the same assertion is immediate.

## 6. Reduction to two continuous scalar inequalities

Put \(t=1+s/M\), so \(1<t\le7/6\). As noted after (3), the case where the first remainder is at most \(M/2\) is already done. Otherwise the first normalized layer \(a\) satisfies \(0<a<t-1/2\le2/3\). In particular \(a<1\), and all later layers are at most \(a\), so the hypotheses of §§4–5 hold throughout. We want to prove \(e(\mathcal F)/M^2\ge(t-1)/2\).

**Case 1: \(a\ge1/2\).** Using the first layer and the trivial bound of zero for the remaining edges, (10) gives

\[
\frac{e(\mathcal F)}{M^2}\ge G(a,t-a,0).
\]

For any fixed \(a\) in this case, \(G(a,t-a,0)-(t-1)/2\) is nonincreasing in \(t\) by (12), since \(a/2\le1/3<1/2\). Thus it is enough to prove the following on the closed interval:

\[
G(a,7/6-a,0)>1/12
\qquad (1/2\le a\le2/3).
\tag{16}
\]

**Case 2: \(a<1/2\).** Use the second maximum-eventown layer of normalized size \(b\), where \(0<b\le a\). It exists because the first remainder exceeds \(1/2\). The size of the remainder after the second layer is \(t-a-b\). All further layers have size at most \(b\). Applying (15) to them, and then (10) successively to the second and first layers, yields

\[
\begin{aligned}
\frac{e(\mathcal F)}{M^2}\ge K(t,a,b)
&=G\bigl(a,t-a,\,
 G(b,t-a-b, I((t-a-2b)_+))\bigr).
\end{aligned}
\tag{17}
\]

For fixed \(0\le b\le a\le1/2\), this scalar function is defined for \(1<t\le7/6\). We allow zero parameters in the numerical enclosure even though the actual first two layers are nonempty.

The elementary inequality \(R_0(v)\le v/4\) for \(0\le v\le2\) follows from (8), by squaring \(1+v\le\sqrt{1+4v}\). Use (12) twice in (17). For any \(t_1<t_2\) in our interval,

\[
K(t_2,a,b)-K(t_1,a,b)
\le \frac{a+b}{2}(t_2-t_1)
+\int_{t_1}^{t_2} R_0((t-a-2b)_+)\,dt .
\]

On portions with \(v=t-a-2b>0\), the slope bound from the right side is

\[
\frac{a+b}{2}+R_0(v)\le\frac{t+a}{4}\le\frac{5}{12}<\frac12.
\]

Here \(v\le t<2\) and \(a\le1/2\). On portions with \(v\le0\), it is \((a+b)/2\le1/2\). Hence \(K(t,a,b)-(t-1)/2\) is nonincreasing in \(t\). It is enough to prove

\[
K(7/6,a,b)>1/12
\qquad (0\le b\le a\le1/2).
\tag{18}
\]

Both reductions enlarge their original parameter domains to closed sets, which is harmless for a lower bound. We verify (16) and (18) on these entire domains next.

## 7. Exact continuous enclosure certificate

We use a finite rational certificate for the two fixed-dimensional scalar inequalities; the rigorous covering and monotonic bounds are specified here. This is not a numerical sampling argument.

Let \(D=10^9\), \(L=192\), and define, for nonnegative rational \(q\),

\[
U(q)=\frac{\operatorname{isqrt}(\lfloor D^2q\rfloor)+1}{D},
\]

where \(\operatorname{isqrt}(m)\) is the largest integer \(u\) with \(u^2\le m\). The definition proves \(U(q)>\sqrt q\), since \(D^2q<\lfloor D^2q\rfloor+1\le(\operatorname{isqrt}(\lfloor D^2 q\rfloor)+1)^2\). This is an exact one-sided rational enclosure, even if \(q\) is a perfect square.

For rational \(a,y,B\), let \(G_{\mathrm{lo}}(a,y,B)\) be the right side of (13), with each subtracted square root in (8) replaced by \(U\) of its radicand, and with the resulting lower bound on \(c_1\) clamped below at zero. The quantity \(w\) in (13) is rational and evaluated exactly. In other words,

\[
\begin{aligned}
c_{1,\mathrm{lo}}&=\max\{0,\ a(2y+1-a-U((1-a)(1-a+4y)))/4\},\\
c_{2,\mathrm{lo}}&=(a(4y+1-a)-U(a^2(1-a)(8y+1-a)+32a(1-a)w))/8,\\
G_{\mathrm{lo}}(a,y,B)&=\max\{B+c_{1,\mathrm{lo}},\ w+c_{2,\mathrm{lo}},\ B\}.
\end{aligned}
\tag{19}
\]

For \(a=0\), set \(G_{\mathrm{lo}}=B\). By (13), \(G_{\mathrm{lo}}\le G\) pointwise. There is no assertion that \(G_{\mathrm{lo}}\) is itself monotone. We use the proved monotonicity of \(G\) before evaluating its lower enclosure.

Similarly, for a rational \(v>0\), define

\[
I_{\mathrm{lo}}(v)=\max\left\{0,\,\frac{v^2+v-\bigl((1+4v)U(1+4v)-1\bigr)/6}{4}\right\}.
\tag{20}
\]

Set \(I_{\mathrm{lo}}(v)=0\) for \(v\le0\). Then \(0\le I_{\mathrm{lo}}(v)\le I(v_+)\) by (14). Denote the endpoint \(t_* =7/6\).

To enclose (16), partition the closed interval \([1/2,2/3]\) into the 32 consecutive closed intervals \([i/L,(i+1)/L]\), \(i=96,\ldots,127\). For each such interval write \(\ell=i/L,\ u=(i+1)/L\). For every \(a\in[\ell,u]\), the monotonicity of \(G\) implies

\[
G(a,t_*-a,0)\ge G_{\mathrm{lo}}(\ell,t_*-u,0).
\tag{21}
\]

The companion exact rational certificate evaluates the 32 bounds on the right and proves they all exceed \(1/12\). Their minimum is

\[
\frac{2166177767}{24000000000}
=\frac1{12}+\frac{55392589}{8000000000}
\quad\text{(cell }i=96\text{)}.
\tag{22}
\]

To enclose (18), cover the closed triangle \(0\le b\le a\le1/2\) by the 4656 closed rectangles with indices \(i=0,\ldots,95\) and \(j=0,\ldots,i\):

\[
a\in[\ell,u]=[i/L,(i+1)/L],
\qquad b\in[v,w]=[j/L,(j+1)/L].
\]

The covering may include points outside the triangle; this does not affect lower bounds for points inside it. In particular \(u,w\le1/2\), so \(t_*-u-w\ge1/6>0\). For every point of the triangle in such a cell, put

\[
J=I_{\mathrm{lo}}(t_*-u-2w),\qquad
B=G_{\mathrm{lo}}(v,t_*-u-w,J).
\]

The nonnegative quantities \(J,B\) are lower bounds for the tail and the second-layer expression, respectively, by monotonicity of \(I(v_+)\) and \(G\), (19), and (20). Consequently (17) gives the uniform cell bound

\[
K(t_*,a,b)\ge G_{\mathrm{lo}}(\ell,t_*-u,B).
\tag{23}
\]

The certificate checks all \(1+\cdots+96=4656\) bounds on the right, using only rational arithmetic with integer square roots, and proves that they exceed \(1/12\). The minimum is

\[
\frac{96871376933}{1152000000000}
=\frac1{12}+\frac{871376933}{1152000000000}
\quad\text{(cell }(i,j)=(40,40)\text{)}.
\tag{24}
\]

Equations (21) and (23), including the closed-cell endpoints, are the reason these finitely many comparisons prove the entire continuous inequalities (16) and (18). The comparisons are exact, with each radical enclosed in the direction required for a lower bound. The finite certificate checks no enumeration of set families and has no dimension-dependent search.

Together with the reductions of §6 and the old small-remainder case (3), (16) and (18) prove (1). Applying the already known constructions in [7, Theorem 1.3] proves attainability in the stated range: whenever \(s\ge1\) and \(s\le M/6\), \(M\ge6\) and \(s\le M-2\). This completes the proof.

## 8. Reproduction

The only finite arithmetic input in the proof of the new constant is the certification of (22) and (24). The standalone **verify.py** implements precisely (19)–(23) and checks both covers, the count of every cell, every strict comparison and the two actual minima as exact fractions. It uses the Python standard library only. The actual output is **verification.txt**.

Run, for example, with Python 3:

```text
python -I -B verify.py
```

The file **note.tex** is generated from this Markdown source using Pandoc 3.1.11.1, with the command `pandoc -f markdown+tex_math_single_backslash -t latex --standalone proof.md -o note.tex`.

The finite certificate is an integral, exact part of this proof of the scalar bounds; the preceding derivation supplies the universal combinatorial reduction. It does not prove the entire conjecture, perform a general numerical optimization, or purport to be an automated formalization in a proof assistant.

## References

1. E. R. Berlekamp, *On subsets with intersections of even cardinality*, Canadian Mathematical Bulletin **12**(4) (1969), 471–474. [DOI 10.4153/CMB-1969-059-3](https://doi.org/10.4153/CMB-1969-059-3).

2. J. E. Graver, *Boolean designs and self-dual matroids*, Linear Algebra and its Applications **10**(2) (1975), 111–128. Citation and classical eventown attribution as recorded in [3, §1] and [6, §1].

3. J. O'Neill, *A short note on supersaturation for oddtown and eventown*, Discrete Applied Mathematics **334** (2023), 63–67. [DOI 10.1016/j.dam.2023.03.003](https://doi.org/10.1016/j.dam.2023.03.003); [arXiv:2109.09925v2](https://arxiv.org/abs/2109.09925v2), Theorem 1 and Conjecture 1, p. 2 of the author preprint.

4. M. Antipov and D. Cherkashin, *Lovász theta approach to eventown problem*, Linear Algebra and its Applications **655** (2022), 302–313. [DOI 10.1016/j.laa.2022.06.029](https://doi.org/10.1016/j.laa.2022.06.029); [arXiv:2201.01379](https://arxiv.org/abs/2201.01379).

5. X. Wei, Y. Zhao, X. Zhang and G. Ge, *On supersaturation for oddtown and eventown*, SIAM Journal on Discrete Mathematics **39**(4) (2025), 2311–2327. [DOI 10.1137/23M1586781](https://doi.org/10.1137/23M1586781); [arXiv:2302.05586v2](https://arxiv.org/abs/2302.05586v2), especially Theorems I.5, I.7 and the proof of I.7 in the author preprint.

6. Z. Han, X. Zhang and Y. Zhao, *Supersaturation for Eventown via Generator Switching*, [arXiv:2608.16321v1](https://arxiv.org/abs/2608.16321v1), 17 August 2026. Theorem 1.2, Lemmas 2.1–2.3 and 3.1–3.3, the proof in §4, Remark 4.1, Proposition 4.2 and §6. The generator switching and the greedy layer idea are theirs; their preprint explicitly discloses AI assistance. The strengthened use of the nontrivial-character coefficients (6) and within-coset edge counts (5) above is the new scalar refinement.

7. X. Niu, Y. Hang and H. Cao, *Constructions for supersaturation of eventown problems*, [arXiv:2607.20812v1](https://arxiv.org/abs/2607.20812v1), 23 July 2026. Theorem 1.3 gives the already known attaining constructions.
