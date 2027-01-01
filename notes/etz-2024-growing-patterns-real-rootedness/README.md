---
title: "Real-rooted inverse-statistic polynomials for long consecutive forbidden patterns"
---

## Abstract

We prove two regions of the real-rootedness conjecture of Elizalde, Troyka and Zhuang (ETZ, Conjecture 5.7). For every permutation length \(n\ge 2^{20}\) and every forbidden pattern length \(m\) satisfying \(4\log_2 n\le m\le n\), all three conjectured inverse-statistic polynomials are real-rooted for every one of the pattern families in their conjecture. In a second result, for the two patterns obtained by swapping an end pair of an increasing permutation, all three polynomials are real-rooted whenever \(m\le n\le 2m-2\), without a lower bound on \(n\). The first result and the part of the second result with \(n\ge128\) follow from uniform analytic sign estimates. The remaining finite part of the second result is certified by exact integer evaluations at ordered dyadic points; a standalone verifier is supplied. The arguments combine ordinary and enriched \(P\)-partition order polynomials, inclusion-exclusion over marked overlapping occurrences, and sign samples for two meromorphic generating functions. This is a partial result: it does not settle the fixed-small-pattern-length cases as \(n\) tends to infinity.

## 1. Statements and scope

For a permutation \(\pi=\pi_1\cdots\pi_n\), an occurrence of a consecutive pattern \(\sigma\in S_m\) is a length-\(m\) contiguous block whose entries have relative order \(\sigma\). Write \(S_n(\sigma)\) for the avoiders. A descent of a permutation \(\tau\) is an index \(i<n\) with \(\tau_i>\tau_{i+1}\); an interior peak is an index \(2\le i<n\) with \(\tau_{i-1}<\tau_i>\tau_{i+1}\). A left peak is an interior peak or the index 1 when \(\tau_1>\tau_2\). The respective counts are \(\operatorname{des},\operatorname{pk},\operatorname{lpk}\). Define

\[
\begin{aligned}
 A_{\sigma,n}(v)&=\sum_{\pi\in S_n(\sigma)}
 v^{\operatorname{des}(\pi^{-1})+1},\\
 P_{\sigma,n}(v)&=\sum_{\pi\in S_n(\sigma)}
 v^{\operatorname{pk}(\pi^{-1})+1},\\
 L_{\sigma,n}(v)&=\sum_{\pi\in S_n(\sigma)}
 v^{\operatorname{lpk}(\pi^{-1})}.
\end{aligned}
\]

These are exactly the inverse descent, inverse peak and inverse left peak polynomials (with the shifts as in ETZ). The pattern families in [1, Conjecture 6.1] and [2, Conjecture 5.7] are:

- The monotone patterns \(12\cdots m\) and \(m\cdots21\), \(m\ge3\).
- The internal adjacent transpositions \(12\cdots(a-1)(a+1)a(a+2)\cdots m\), \(m\ge5\), \(2\le a\le m-2\).
- The end transpositions \(2134\cdots m\) and \(12\cdots(m-2)m(m-1)\), \(m\ge3\), added in [2].

**Theorem 1 (growing pattern length).** For all integers \(n\ge2^{20}\) and \(4\log_2 n\le m\le n\), and every pattern \(\sigma\) in the above list of length \(m\), \(A_{\sigma,n},P_{\sigma,n},L_{\sigma,n}\) have only real roots. All their nonzero roots are negative and simple.

**Theorem 2 (end transpositions near the diagonal).** Let \(\sigma=2134\cdots m\) or \(12\cdots(m-2)m(m-1)\), \(m\ge3\). If \(m\le n\le2m-2\), then all three polynomials \(A_{\sigma,n},P_{\sigma,n},L_{\sigma,n}\) have only real roots, with simple negative nonzero roots.

The case \(n<m\) in the original conjecture has no forbidden occurrences and gives the classical Eulerian, peak and left peak polynomials, whose real-rootedness is known. We do not claim it as new. The second region includes \(m\) growing linearly with \(n\) for every \(n\), including \(n<2^{20}\). Neither theorem claims all \(n\) for a fixed \(m\); in particular, the fixed patterns \(123\) and \(213\) at arbitrarily large \(n\) remain outside these results.

## 2. Three order-polynomial representations

We record the exact normalization used throughout. Let \(t\) be an auxiliary variable and set

\[
 v(t)=\frac{4t}{(1+t)^2}.
\]

There are three alphabet models, denoted \(D,P,L\), for ordinary, enriched, and left enriched order polynomials.

For an integer \(j\ge0\), the ordinary alphabet is \([j]=\{1,\ldots,j\}\); sort a word of length \(n\) by its letters, breaking ties by increasing position. Give the positions ranks \(1,\ldots,n\) in that sorted order. The resulting rank permutation is \(\pi\), and the sorted list of positions is \(\tau=\pi^{-1}\). The number of words with a given rank permutation is the ordinary order polynomial of the chain \(\tau\):

\[
 \Omega_D(\tau;j)=\binom{j+n-1-\operatorname{des}(\tau)}{n}.
\]

This follows by taking the nondecreasing sequence of letters at positions \(\tau_1,\ldots,\tau_n\), with a strict increase at each descent of \(\tau\), and subtracting the accumulated strict increments.

For \(P\), use the alphabet \(-1<1<-2<2<\cdots<-j<j\). Equal negative letters are sorted by decreasing position, and equal positive letters by increasing position. For \(L\), also include 0 as the first letter, with ties at 0 sorted by increasing position. In these cases the words with rank permutation \(\pi\) are precisely the (left) enriched order partitions of the chain \(\tau=\pi^{-1}\). This is the order and the tie rule of Petersen [3, Section 4.1, (4.1)]. We use the following classical identities, for \(\tau\in S_l\):

\[
\begin{aligned}
 \sum_{j\ge0}\Omega_D(\tau;j)t^j
 &=\frac{t^{\operatorname{des}(\tau)+1}}{(1-t)^{l+1}},\\
 \sum_{j\ge0}\Omega_P(\tau;j)t^j
 &=\frac{2^{2p+1}t^{p+1}(1+t)^{l-1-2p}}{(1-t)^{l+1}},
 \quad p=\operatorname{pk}(\tau),\\
 \sum_{j\ge0}\Omega_L(\tau;j)t^j
 &=\frac{4^p t^p(1+t)^{l-2p}}{(1-t)^{l+1}},
 \quad p=\operatorname{lpk}(\tau).
\end{aligned} \tag{1}
\]

The second identity is Stembridge's formula [4, Theorem 4.1], as given in [3, Theorem 4.5]; the third is [3, Theorem 4.6]. The exponents of \(1+t\) in (1) are nonnegative by the definitions of peaks. The first identity is the binomial generating function above.

Let \(W_X(j)\) denote the number of length-\(n\) words in the corresponding alphabet, with rank permutation in \(S_n(\sigma)\), where \(X=D,P,L\). A rank permutation's relative order on a contiguous interval depends only on the letters in that interval and the same tie rule restricted to it. In particular, the events specifying occurrences on position-disjoint sets of letters can be counted independently.

Summing (1) over the avoiders gives

\[
\begin{aligned}
 \sum_{j\ge0} W_D(j)t^j
 &=\frac{A_{\sigma,n}(t)}{(1-t)^{n+1}},\\
 \sum_{j\ge0} W_P(j)t^j
 &=\frac{(1+t)^{n+1}}{2(1-t)^{n+1}}P_{\sigma,n}(v(t)),\\
 \sum_{j\ge0} W_L(j)t^j
 &=\frac{(1+t)^n}{(1-t)^{n+1}}L_{\sigma,n}(v(t)).
\end{aligned} \tag{2}
\]

These are the ordinary and enriched transform versions of the inverse-statistics enumerators. In particular, they agree with the normalizations in [2, Theorems 4.2–4.4].

Normalize the counting polynomials by setting

\[
 F_D(s)=W_D(s),\qquad
 F_P(s)=2^{-n}W_P(s),\qquad
 F_L(s)=2^{-n}W_L(s-1/2).
 \tag{3}
\]

The arguments in these identities are first on their respective counting grids: \(s=j\) in types \(D,P\), and \(s=j+1/2\) in type \(L\). We will show directly that each \(F_X\) is a polynomial of degree at most \(n\). The unrestricted normalized counts on all three grids are \(s^n\). Consequently \(0\le F_X(s)\le s^n\) on the grids.

For a prescribed rank permutation of length \(l\) within a cluster component, the normalized count is a polynomial in \(s\) of degree \(l\). By (1), it is a single binomial polynomial, or a convex combination of binomial polynomials, of the form

\[
 B(s)=\binom{s+c}{l}=\frac1{l!}\prod_{h=0}^{l-1}(s+c-h).
 \tag{4}
\]

Indeed, expanding the numerators of (1) and extracting the coefficient of \(t^j\) gives summands \(\binom{j+l-b}{l}\) for the various exponents \(b\) in the numerator. For \(D,P\), \(1\le b\le l\) and \(s=j\); for \(L\), \(0\le b\le l\) and \(s=j+1/2\). For \(P\) the numerator coefficients sum to \(2^{2p+1}2^{l-1-2p}=2^l\); for \(L\) they sum to \(4^p2^{l-2p}=2^l\), so division by \(2^l\) makes the weights sum to 1. These are polynomial identities on the counting grids, including small \(j\), where a binomial with nonnegative top less than \(l\) is zero.

In every case the shifts \(c-h\) in (4) have absolute value at most \(l\). We will also use the stronger average bound

\[
 \frac1l\sum_{h=0}^{l-1}|c-h|\le\frac l2. \tag{5}
\]

For \(D,P\), the extreme possible sequences of shifts are the integers from 0 to \(l-1\), or their negatives. For \(L\), they are the half-integers from \(1/2\) to \(l-1/2\), or their negatives. The sum of absolute values is a convex function of the common shift, so its maximum on the interval of allowed shifts is at an endpoint. This proves (5). The same conclusions hold for the normalized convex combinations in (4).

## 3. The counting-grid estimate

Let \(K=s\) for type \(D\), and \(K=2s\) for types \(P,L\), so that \(K\) is the number of letters. On the grid with \(K\ge2\), the fraction of words on \(m\) positions having any fixed relative permutation is at most

\[
 \frac{\binom{K+m-1}{m}}{K^m}
 =\frac1{m!}\prod_{h=0}^{m-1}\left(1+\frac hK\right)
 \le\frac{m+1}{2^m}.
\]

The inequality holds because the product decreases in \(K\); at \(K=2\) it is \(\binom{m+1}{m}/2^m\). This upper bound does not require that the ties of a given sorted list are actually allowed. A union bound over the at most \(n\) possible starts of a forbidden block now gives the simultaneous estimate

\[
 F_X(s)\ge(1-\delta)s^n,\qquad
 \delta=\frac{n(m+1)}{2^m},\qquad K\ge2. \tag{6}
\]

On a grid point with \(K=1\) the unique word has rank permutation \(12\cdots n\). For \(m\le n\), its normalized count is \(s^n\) unless the forbidden pattern is increasing, in which case it is zero. We will omit exactly such a zero-count sample. On the integer grids the argument \(s=0\) has zero count for \(n>0\).

For Theorem 1, \(\delta\le 2/n^2<1/5\). For Theorem 2 with \(n\ge128\),

\[
 \delta\le n(n+1)2^{-n/2-1}<1/5.
\]

The last expression is decreasing for integer \(n\ge128\), since the ratio of its values at \(n+1\) and \(n\) is \((n+2)/(n\sqrt2)\le(130/128)(3/4)<1\); at 128 its value is less than \(1/5\). These inequalities also apply to the value complements of the forbidden patterns.

## 4. Meromorphic sums and ordered sign samples

Let \(a=0\) or \(1/2\). For a polynomial \(F(s)\) define, initially for real \(u>0\),

\[
 \mathcal{S}_{a,F}(u)=
 \sum_{j\ge0}(-1)^j F(j+a)e^{-u(j+a)}.
 \tag{7}
\]

For \(a=0\) and types \(D,P\), use \(F_D,F_P\); for \(a=1/2\) use \(F_L\). The relation to (2) is \(t=-e^{-u}\), with the additional positive factors \(2^{-n}\) for \(P,L\) and \(e^{-u/2}\) for \(L\). More precisely, the right-hand sides of (2) at that \(t\) equal \(\mathcal{S}_{0,F_D}\), \(2^n\mathcal{S}_{0,F_P}\), and \(2^n e^{u/2}\mathcal{S}_{1/2,F_L}\), respectively.

We will show that \(\mathcal{S}_{a,F}\) alternates at a sequence of explicit points. The estimates apply whenever \(n\ge128\), and the central correction estimate is supplied separately for each theorem. Included grid points are indexed by

\[
 s\in\{1,2,\ldots,\lfloor(n+1)/2\rfloor\}\quad(a=0),
 \qquad
 s=j+\tfrac12,\quad 0\le j\le\lfloor n/2\rfloor\quad(a=1/2).
\]

For every included point, define

\[
 u_s=\begin{cases}
 n/s,&s\le\sqrt n/2,\\[2pt]
 \pi\cot\bigl(\dfrac{\pi s}{n+1}\bigr),&s>\sqrt n/2.
 \end{cases} \tag{8}
\]

At the midpoint \(s=(n+1)/2\), the second formula gives \(u_s=0\). The generating functions of our polynomial counts are rational functions of \(t\), multiplied in (7) by the continuous factor \(e^{-au}\). Thus \(u=0\) below means the continuous or meromorphic extension, not convergence of the alternating infinite series at \(u=0\).

The target sign at an included point is \((-1)^s\) on the integer grid and \((-1)^j\) at \(s=j+1/2\). The grid points are in increasing order; \(u_s\) is strictly decreasing across adjacent included points, including across the two formulas in (8), since

\[
 \pi\cot\left(\frac{\pi(s+1)}{n+1}\right)
 <\frac{n+1}{s+1}<\frac ns
 \quad(s<n)
\]

when the central formula is used for \(s+1\). Here \(\cot x<1/x\) for \(0<x\le\pi/2\). Thus the samples \(t_s=-e^{-u_s}\) have successively increasing absolute values in \((0,1]\), or equivalently are strictly decreasing on the real line.

### 4.1. The edge samples

Suppose \(s\le\sqrt n/2\). The unrestricted term at \(s\) has magnitude \(s^n e^{-n}\). For a grid argument \(s+h>0\) at integer displacement \(h\) from \(s\), the ratio of its unrestricted magnitude to that at \(s\) is

\[
 \exp\left(n\bigl[\log(1+h/s)-h/s\bigr]\right).
\]

For \(1\le h\le s\), this ratio is at most \(e^{-h^2}\), using \(\log(1+y)-y\le-y^2/(2(1+y))\) and \(n/s^2\ge4\). For a displacement \(-h\) with \(1\le h<s\), it is at most \(e^{-2h^2}\), by \(\log(1-y)+y\le-y^2/2\). A nonpositive argument at the zero endpoint of the integer grid contributes nothing. If \(h>s\), use \(\log(1+y)-y\le-y/4\) for \(y\ge1\). The ratio is at most \(e^{-nh/(4s)}\le e^{-2h}\) for \(n\ge128\). These logarithmic inequalities follow, for example, by integration of their derivatives from 0 or by differentiating the two sides. The final inequality for \(h>s\) is uniform even when the grid starts at \(1/2\).

The total of the ratios for all arguments other than \(s\) is strictly less than \(4/5\). Here is an explicit numerical bound using just rational numbers. Put \(q=3/8>e^{-1}\), by \(e>8/3\). Then

\[
 \sum_{h\ge1}e^{-h^2}
 \le q+\frac{q^4}{1-q^5}<\frac25,\qquad
 \sum_{h\ge1}e^{-2h^2}
 \le q^2+\frac{q^8}{1-q^{10}}<\frac3{20},
\]

and the overestimate \(\sum_{h\ge1}e^{-2h}\le q^2/(1-q^2)<9/40\) suffices for the last tail. Their sum is less than \(31/40<4/5\). The estimates for the first two sums use successive gaps between squares, at least 5 beyond the square of 2. With (6), or the full count at a positive one-letter grid point, the actual normalized term at \(s\) is more than \(4/5\) of \(s^n e^{-n}\). Every other actual absolute term is bounded by its unrestricted term. Therefore it determines the sign of (7), as required. A one-letter point whose count vanishes has been omitted.

### 4.2. Central samples: the unrestricted sums

Write \(S_{a,r}(u)=\mathcal{S}_{a,s^r}(u)\). For \(r\ge1\), the geometric series and differentiation give

\[
\begin{aligned}
 S_{0,r}(u)&=(-\partial_u)^r g_0(u),
 &g_0(u)&=-\frac1{e^u+1},\\
 S_{1/2,r}(u)&=(-\partial_u)^r g_{1/2}(u),
 &g_{1/2}(u)&=\frac1{2\cosh(u/2)}.
\end{aligned}
\]

In the first line, the generating function without differentiation starts at \(j=1\); this makes no difference for \(r\ge1\). The \(r=0\) sum with the convention \(s^0=1\) is \(S_{0,0}(u)=1/(1+e^{-u})\), bounded by 1; \(S_{1/2,0}=g_{1/2}\) is bounded by \(1/2\) for \(u\ge0\).

Both meromorphic functions \(g_a\) have simple poles at \(z_l=(2l+1)\pi i\), \(l\in\mathbb Z\), with residues \(\rho_{0,l}=1\) and \(\rho_{1/2,l}=(-1)^l/i\), respectively. For \(r\ge1\) their differentiated partial fractions are

\[
 S_{a,r}(u)=r!\sum_{l\in\mathbb Z}\frac{\rho_{a,l}}{(u-z_l)^{r+1}}. \tag{9}
\]

For completeness, apply the residue theorem to \(g_a(z)/(z-u)^{r+1}\) on squares with real and imaginary coordinates between \(-2\pi N\) and \(2\pi N\). On the horizontal sides, \(e^z=e^{\operatorname{Re}z}\) and \(|\cosh(z/2)|=\cosh(\operatorname{Re}z/2)\); both functions are uniformly bounded. On the vertical sides they are also uniformly bounded for large \(N\), by the elementary exponential formulas. For fixed \(u\ge0\), the integral tends to zero for \(r\ge1\). The residue at \(u\) is \(g_a^{(r)}(u)/r!\), and the other residues give (9), including its convergent value at \(u=0\). The series is absolutely convergent for \(r\ge1\).

For a central sample set \(\theta=\pi s/(n+1)\), \(u=\pi\cot\theta\), and \(R=(u^2+\pi^2)^{1/2}\). We have

\[
 R^2<4(n+1)^2/n+\pi^2<5n \qquad(n\ge128), \tag{10}
\]

because \(s>\sqrt n/2\), \(u<(n+1)/s\) (or \(u=0\)), and \(\pi^2<10\). The pair of terms at \(z=\pm\pi i\) in (9) for \(r=n\) is

\[
 2n!R^{-n-1}\cos((n+1)\theta)\quad(a=0),\qquad
 2n!R^{-n-1}\sin((n+1)\theta)\quad(a=1/2).
\]

On the respective grids the trigonometric factor is exactly \((-1)^s\) or \((-1)^j\). For the remaining pairs, indexed by \(l\ge1\), the squared distance to the positive-imaginary pole is \(R^2+4\pi^2l(l+1)\). Bernoulli's inequality gives

\[
 \sum_{l\ge1}
 \left(\frac{R^2}{R^2+4\pi^2l(l+1)}\right)^{(n+1)/2}
 \le\frac{R^2}{2\pi^2(n+1)}
       \sum_{l\ge1}\frac1{l(l+1)}
 <\frac5{2\pi^2}<\frac12.
\]

Consequently the unrestricted \(S_{a,n}(u)\) has the target sign and magnitude greater than \(n!R^{-n-1}\). For any \(1\le r\le n\), bounding the analogous tail by the power 1 gives

\[
 |S_{a,r}(u)|
 \le 2\left(1+\frac{R^2}{4\pi^2}\right) r! R^{-r-1}
 < n\,r!R^{-r-1}. \tag{11}
\]

The last inequality follows from (10) and \(\pi>3\). This bound also holds with a non-strict inequality for \(r=0\), by the direct bounds just given and \(n/R\ge1\).

### 4.3. The norm of a correction polynomial

For a polynomial \(H(s)=\sum_{r=0}^d h_r s^r\) treated as of formal degree \(d\), put

\[
 \mathcal{N}_{x,d}(H)=\sum_{r=0}^d|h_r|x^{d-r},\qquad
 x=\frac{eR}{n}.
\]

This norm is subadditive with the same formal degree and submultiplicative when formal degrees are added, by coefficient convolution. Multiplication by a pure power of \(s\) leaves it unchanged with the corresponding increased formal degree. For \(0\le r<n\), the geometric mean of the largest \(n-r\) elements of \(1,\ldots,n\) is at least the geometric mean of all \(n\), namely \((n!)^{1/n}\ge n/e\). The latter follows from \(\log(n!)\ge\int_1^n\log y\,dy\). Thus \(r!/n!\le(e/n)^{n-r}\), also trivially true for \(r=n\). Applying (11) term by term yields the useful estimate

\[
 \frac{|\mathcal{S}_{a,H}(u)|}{n!R^{-n-1}}
 \le n\,\mathcal{N}_{x,n}(H)
 \quad\text{for any polynomial of degree at most }n. \tag{12}
\]

In particular the perturbation \(H=F_X-s^n\) cannot change the central sample sign if \(\mathcal{N}_{x,n}(H)<1/n\). Notice that (12) also permits a constant coefficient in the left enriched expansion.

From (4), \(l!\ge(l/e)^l\), and the bound on the shifts, the order polynomial of any prescribed relative permutation in type \(X\), with normalized weight and length \(l\), has norm at most

\[
 \frac1{l!}\prod_{h=0}^{l-1}(1+|c-h|x)
 \le \left(\frac{e}{l}+ex\right)^l.
 \tag{13}
\]

The same bound holds for a convex combination of such polynomials. The stronger bound (5) and the arithmetic-geometric mean inequality also give

\[
 \mathcal{N}_{x,l}(B)
 \le\left(\frac e l+\frac{ex}{2}\right)^l.
 \tag{14}
\]

These bounds do not require coefficientwise positivity in the monomial basis: the absolute values have already been taken.

## 5. The central correction for growing pattern lengths

Use inclusion-exclusion over the possible starting positions of \(\sigma\). For a nonempty chosen set of occurrences, group the marked length-\(m\) intervals into the connected components of their overlap graph. Each component is a contiguous interval of length \(l\ge m\), with a specified subset of marked starts containing its two endpoint starts when they are distinct. Components are disjoint intervals; all other positions are singletons. On each component the possible relative rank permutations are precisely the permutations satisfying the specified marks. The normalized count of a component is the sum of the corresponding order polynomials from (4) for those relative permutations. This description is valid for all three alphabets by the restriction property of their tie rules. Singleton positions contribute \(s\), and the product over disjoint intervals and singleton positions is the normalized count for the chosen marks. Incompatible marks contribute zero. This proves polynomiality of \(F_X\) and gives the correction \(F_X-s^n\) as a signed sum of these products of formal degree \(n\).

For monotone or internal adjacent-transposition patterns, a compatible connected component of marked occurrences has at most one possible relative permutation: these are chain patterns, whose cluster poset is totally ordered [1, p. 1423; 5, Section 2.2]. The precise property used here is that after fixing all marked positions and their length, there is at most one cluster permutation, not that all choices of positions are compatible. This property is invariant under value complementation, as is the count of relative permutations.

For an end transposition \(\sigma=2134\cdots m\), its only possible overlap is one letter [1, p. 1423; 2, Section 2.1]. In a connected component with \(k\) marked occurrences the length is \(l=(m-1)k+1\). The insertion construction for inverse clusters in [2, Proposition 2.2, proof] gives exactly

\[
 \prod_{i=1}^{k-1}((m-1)i+1)
 \le l^{\,k-1}
\]

relative permutations: the initial cluster is unique and the step from \(i\) to \(i+1\) has \((m-1)i+1\) possible insertions. The reverse-complement pattern \(12\cdots(m-2)m(m-1)\) has the same counts by reversing and complementing. Value complement also preserves these counts. Hence, uniformly in all the patterns and their value complements, for any fixed marked component of length \(l\le n\) the number of compatible relative permutations is at most

\[
 n^{l/(m-1)}\le 2^l
\]

in the range of Theorem 1, since \(m-1\ge\log_2 n\). (For chain patterns one can drop this factor.) For fixed endpoints of one component there are at most \(2^l\) subsets of marked starts inside it. These are elementary overcounts; they suffice for a uniform estimate.

Combining (13) with the number of possible relative permutations and mark choices, the sum of norms for a fixed interval of length \(l\) is at most

\[
 \left[4\left(\frac e l+ex\right)\right]^l
 <\left[2\left(\frac6m+\frac{42}{\sqrt n}\right)\right]^l
 <4^{-l}. \tag{15}
\]

Here (10) gives \(x<7/\sqrt n\) because \(e<3,\sqrt5<7/3\), and \(m\ge4\log_2 n\ge80,\sqrt n\ge1024\). In particular \(6/80+42/1024<1/8\). For a configuration with \(b\ge1\) disjoint connected component intervals, there are at most \(n^{2b}\) choices of the ordered endpoints. All component lengths are at least \(m\). The norm bound for the correction is therefore

\[
 \mathcal{N}_{x,n}(F_X-s^n)
 \le\sum_{b\ge1}(n^2 4^{-m})^b
 \le\frac{n^{-6}}{1-n^{-6}}<\frac1n, \tag{16}
\]

since \(4^{-m}\le n^{-8}\). Each term is obtained by submultiplicativity over components; the finite number of allowed configurations has merely been bounded by an infinite geometric sum. Signs of the inclusion-exclusion terms play no role in this bound. Equations (12) and (16) prove the target sign at every central sample in Theorem 1. Together with Section 4.1, they prove the alternating sign assertions for that theorem and, where needed for the inverse-descent reciprocal argument, for the complements as well.

## 6. A sharper correction for the end transpositions

Consider \(\sigma=2134\cdots m\) or its reverse-complement, and \(m\le n\le2m-2\). There cannot be two occurrences in any permutation: the only possible overlap has length 1, and two occurrences with overlap at most 1 require at least \(2m-1\) positions. The same fact holds for the value complement. Consequently inclusion-exclusion now has only single-occurrence terms. Put \(c=n-m+1\). For any one of the three normalized alphabets,

\[
 F_X(s)=s^n-c\,s^{n-m} B_X(s), \tag{17}
\]

where \(B_X\) is the normalized order polynomial of the inverse forbidden pattern of length \(m\). For the actual count polynomial \(F_X\) this is an identity on the counting grid, and hence a polynomial identity.

Use the average-shift estimate (14). For any central sample with \(n\ge128\), (12) and (17) show that the error relative to \(n!R^{-n-1}\) is at most

\[
 n^2\left(\frac e m+\frac{e^2R}{2n}\right)^m.
\]

With \(m\ge(n+2)/2\), \(e<11/4\), and \(\sqrt5<9/4\), the bracket is bounded above by

\[
 \frac{11}{2n}+\frac{1089}{128\sqrt n}
 \le\frac{11}{256}+\frac{1089}{128(113/10)}
 <\frac45. \tag{18}
\]

The middle inequality uses \(\sqrt{128}>113/10\). The bound \(e<11/4\) follows directly from the finite sums of the exponential series and a geometric bound on the remaining terms. Now

\[
 n^2(4/5)^m\le n^2(4/5)^{n/2}<1\qquad(n\ge128).
\]

At 128 this is the exact rational inequality \(128^2(4/5)^{64}<1\); thereafter the ratio at successive integer \(n\) is at most \((129/128)^2(9/10)<1\). Thus the same alternating signs hold at all central samples for Theorem 2 with \(n\ge128\). The edge estimate already holds by Section 3. No asymptotic or unproved numerical estimate is used.

## 7. From the samples to the roots

The results of Sections 4–6 are sign assertions about (7), at ordered real auxiliary points with the appropriate grid, except for a possible omitted one-letter zero-count point. We now explain why they account for all roots. Whenever \(t\in(-1,0)\), the real factors in (2) outside \(A,P,L\) are positive, and the mapping \(v(t)=4t/(1+t)^2\) is continuous and strictly increasing from \(-\infty\) to 0 as \(t\) goes from \(-1\) to 0. At an endpoint \(t=-1\), the transformed numerator in (2) is a polynomial in \(t\): for the interior peaks, \(P\) has degree at most \(\lfloor(n+1)/2\rfloor\); for the left peaks, \(L\) has degree at most \(\lfloor n/2\rfloor\). So there are no negative powers of \(1+t\) after expansion. A nonzero sign at this endpoint gives, by continuity, the same sign at sufficiently close interior points. Thus every strict sign alternation up to the endpoint provides a root in a distinct *open* interval inside \((-1,0)\), and hence a distinct finite negative root of the polynomial in \(v\).

**Inverse peak number.** There are \(h=\lfloor(n+1)/2\rfloor\) samples, with alternating signs; the alphabet at the first point has size 2, so none is omitted. They give \(h-1\) distinct negative roots of \(P_{\sigma,n}\), and \(P_{\sigma,n}\) also has the root 0 by its definition. Its degree is at most \(h\), so these are all its roots, with simple negative roots.

**Inverse left peak number.** There are \(h+1\) samples, \(h=\lfloor n/2\rfloor\), on the half-integer grid. If \(\sigma\) is not increasing, none is omitted and there are \(h\) distinct negative roots of \(L_{\sigma,n}\). If \(\sigma\) is increasing, omit the point \(s=1/2\), which has zero count. The remaining \(h\) samples give \(h-1\) distinct negative roots. In that case the identity is not an avoider, and hence \(L_{\sigma,n}(0)=0\): a permutation without left peaks has no descents, because the first descent, if present, is itself a left peak. The degree bound \(h\) again accounts for all roots.

**Inverse descent number.** The samples through \(s=\lfloor(n+1)/2\rfloor\) account for the side \([-1,0)\). To obtain the other side, use the *value complement*, \(\pi^c=(n+1-\pi_1)\cdots(n+1-\pi_n)\), not the reverse-complement. Relative pattern occurrences are complemented, and \((\pi^c)^{-1}\) is the reversal of \(\pi^{-1}\), so

\[
 A_{\sigma^c,n}(t)=t^{n+1}A_{\sigma,n}(1/t). \tag{19}
\]

The same sign samples have already been proved for \(\sigma^c\). Reflect them through \(t\mapsto1/t\). For odd \(n=2h-1\) the two central samples at \(-1\) coincide, and (19) has positive sign factor there. There are \(2h-1=n\) distinct samples in all. For even \(n=2h\) there are two distinct central samples on either side of \(-1\); (19) has negative sign factor, so their signs alternate. There are \(2h=n\) distinct samples in all. In either case, the full sequence alternates. If \(\sigma\) is neither increasing nor decreasing, there are \(n-1\) distinct negative roots and the forced root zero, accounting for degree at most \(n\). If \(\sigma\) is increasing, omit the zero-count one-letter sample near zero; the remaining \(n-1\) samples give \(n-2\) distinct negative roots, and zero has multiplicity at least 2 because the identity (the only permutation of inverse descent count zero) is excluded. If \(\sigma\) is decreasing, the omitted sample is on the reflected side; there are \(n-2\) distinct negative roots plus zero and the degree is at most \(n-1\), because the reverse permutation (the only one of inverse descent count \(n-1\)) is excluded. The degree bounds complete the count in these cases as well. In particular no real or nonreal roots remain unaccounted for.

This proves Theorem 1 and the part of Theorem 2 with \(n\ge128\).

## 8. A finite exact certificate for the rest of Theorem 2

For clarity, the finite certificate covers *all* pairs of integers \(3\le n\le127,\ \lceil(n+2)/2\rceil\le m\le n\). There are 4,031 such pairs. Some, including the range of empirical tests reported in the original papers, are old; the finite checks are a bridge to the uniform analytic argument in Section 6, not a claim that finite enumeration by itself solves the conjecture.

The inputs to the certificate are explicit, low-complexity counting polynomials. Let \(c=n-m+1\). The two end patterns are reverse-complements and both have inverse descent count 1. With integer alphabet argument \(j\), their shared ordinary count is

\[
 W_D(j)=j^n-cj^{n-m}\binom{j+m-2}{m}. \tag{20}
\]

The value complement has inverse descent count \(m-2\), and (19) gives the reciprocal polynomial without constructing it again. For the first end pattern the inverse peak count is zero, for the second it is one, and both have inverse left peak count one. Formula (1) yields the three associated unnormalized enriched component counts

\[
 b(j)=\gamma\sum_{h=0}^d\binom dh\binom{j+m-b-h}{m},
 \quad
 (\gamma,b,d)\in
 \{(2,1,m-1),(8,2,m-3),(4,1,m-2)\}. \tag{21}
\]

In order these are interior peak for the first pattern, interior peak for the second pattern, and left peak for either. For the first two use \(K=2j\), and for the last \(K=2j+1\). The unnormalized avoider count is \(K^n-cK^{n-m}b(j)\). All of these identities count single-occurrence complements exactly by (17). Binomial coefficients with top below the bottom are interpreted as zero at the nonnegative integer arguments in (20)–(21).

Multiply the generating series of the count \(W(j)\) by \((1-t)^{n+1}\). The coefficient of \(t^i\) in this numerator is the finite integer sum

\[
 a_i=\sum_{r=0}^i (-1)^r\binom{n+1}{r}W(i-r).
 \tag{22}
\]

Using the degree bounds in (2), at most \(i=n\) is needed (for \(P\), its numerator has highest possible degree \(n\) because all terms of \(P\) contain \(v\)). The ordinary numerator is \(A\). Its first and last nonzero coefficients are 1 for these nonmonotone patterns; the certificate drops the factor \(t\) and uses its length-\(n\) coefficient array in both orders, as prescribed by (19). The enriched numerators are the polynomials \((1+t)^{n+1}P(v(t))/2\) and \((1+t)^nL(v(t))\), with integer coefficients.

For each \(n\), choose dyadic points \(-y_s\), \(0<y_s\le1\), near \(-e^{-u_s}\) of (8). The code's floating point evaluations of (8) and a 16-bit mantissa are used *only* to propose rational points. When \(2s=n+1\) the point \(y_s=1\) is chosen exactly. The program checks the required strict ordering and bounds of the proposed rational points using exact rational arithmetic. It then evaluates each numerator at each proposed point by integer Horner evaluation. For example, for coefficients \(a_0,\ldots,a_d\) and \(y=p/2^q\), the integer computed is \(2^{qd}\sum_{i=0}^d a_i(-p/2^q)^i\). It is computed by starting at \(a_d\) and, at the \(h\)-th descending step, multiplying the current integer by \(-p\) and adding \(a_{d-h}2^{qh}\). This gives the sign exactly, with no rounding of the polynomial or its evaluations.

For \(A/t\) and its reciprocal, the required signs are \((-1)^{s-1}\). For the interior enriched numerators the required signs are \((-1)^s\) on the integer grid; for the left enriched numerator they are \((-1)^j\) at \(s=j+1/2\). No omission of a one-letter point is necessary for the end transpositions. The program certifies all these inequalities as strictly signed, and verifies the polynomial coefficient symmetries for the transformed peak numerators. The sign arguments of Section 7 require only these exact signs, the ordering, and the degree bounds, not that the rational points approximate the particular analytic samples to any specified tolerance.

The reproducible results are:

| Exact check | Count |
|:---|---:|
| Parameter pairs \((n,m)\) | 4,031 |
| Ordinary original signs | 172,703 |
| Ordinary reciprocal signs | 172,703 |
| Interior peak signs (first pattern) | 172,703 |
| Interior peak signs (second pattern) | 172,703 |
| Left peak signs (shared polynomial) | 174,718 |
| Total integer sign evaluations | 865,530 |

All are successful. The supplied Python program is self-contained and uses only the standard library. It also tests the three order-polynomial formulas (1) directly against sorting words over small alphabets, and checks the rational inequalities used in the proofs. No floating point test of a root is used. The exact finite certificate and Section 7 prove the remaining part of Theorem 2.

## 9. Context and limitations

The original conjecture in [1] concerned the first two pattern families; [2] added the two end transpositions. The cluster identities themselves, including the chain property and inverse-cluster insertion count, are prior work. The ordinary and enriched \(P\)-partition transforms are classical [3,4], also used by [1,2]. The elementary sign-sampling method in this note exploits the analytic structure of the Euler transform of a polynomial; related sign-sampling arguments for other Eulerian enumeration questions, in particular descents within prescribed cycle types, occur in [7]. Here the bounds on the avoidance perturbation use marked consecutive blocks and, for peaks, the normalized enriched order-polynomial expansion. We have supplied the sign estimates and the shifted partial fraction argument explicitly, rather than assuming a general real-rootedness preservation principle.

In [2, Theorem 3.2] the polynomials enumerating the relevant clusters (equivalently the corresponding Stirling-permutation statistics) are already proved real-rooted. That result is about cluster polynomials, not the three avoidance polynomials. The original conjecture reports experimental checks for \(m\le50,n\le70\); the recent December 2026 note [6] addresses their coefficient-enumeration conjectures 5.2–5.6, not real-rootedness Conjecture 5.7. Results concerning ordinary descents or big descents in *classically* pattern-avoiding permutations, fixed-peak slices, or prescribed cycle types concern different restrictions and do not establish the two regions here.

The present proof makes no claim about arbitrary patterns outside the listed families, or about complete real-rootedness of the ETZ conjecture for fixed pattern length. The constants \(2^{20}\), \(4\) and \(128\) are convenient uniform bounds, not asserted optimal. The finite component of the second theorem is an exact computer-assisted proof, independently reproducible; it does not rely on numerical root approximation. The first theorem is entirely analytic. This manuscript records internally checked mathematics, not external peer review or an assertion of absolute priority.

## References

[1] Y. Zhuang, *A lifting of the Goulden–Jackson cluster method to the Malvenuto–Reutenauer algebra*, Algebraic Combinatorics **5** (2022), no. 6, 1391–1425. DOI: [10.5802/alco.255](https://doi.org/10.5802/alco.255). Conjecture 6.1 and cluster property, p. 1423. [Publisher archive](https://www.numdam.org/item/ALCO_2022__5_6_1391_0.pdf).

[2] S. Elizalde, J. M. Troyka and Y. Zhuang, *Statistics on clusters and \(r\)-Stirling permutations*, Journal of Combinatorics **15** (2024), no. 3, 319–359. DOI: [10.4310/joc.240907012344](https://doi.org/10.4310/joc.240907012344). Author version [arXiv:2209.12436v2](https://arxiv.org/abs/2209.12436v2), Proposition 2.2 and proof, Theorems 3.2, 4.2–4.4, and Conjecture 5.7.

[3] T. K. Petersen, *Enriched \(P\)-partitions and peak algebras*, Advances in Mathematics **209** (2007), no. 2, 561–610. DOI: [10.1016/j.aim.2006.05.016](https://doi.org/10.1016/j.aim.2006.05.016). Author version [arXiv:math/0508041](https://arxiv.org/abs/math/0508041), Section 4.1, (4.1), Theorems 4.5–4.6.

[4] J. R. Stembridge, *Enriched \(P\)-partitions*, Transactions of the American Mathematical Society **349** (1997), no. 2, 763–788. Theorem 4.1 (as also stated in [3, Theorem 4.5]).

[5] S. Elizalde and M. Noy, *Clusters, generating functions and asymptotics for consecutive patterns in permutations*, Advances in Applied Mathematics **49** (2012), nos. 3–5, 351–374. [arXiv:1210.6061](https://arxiv.org/abs/1210.6061), Section 2.2.

[6] Y. Liu, *Five conjectures of Elizalde, Troyka, and Zhuang on \(r\)-Stirling permutations and consecutive patterns*, December 2026 public preprint, [Hexagonmath 2612.07911v1](https://hexagonmath.org/pdf/2612.07911v1), [aiXiv 2612.10899](https://aixiv.online/abs/2612.10899). The statement of scope explicitly excludes the real-rootedness conjecture.

[7] ProgramComputer, public research note on descent polynomials for permutations with long cycles, [fixed source file, commit 633b088cc6cf9d0e48eef02593b22efa69aee8e7](https://github.com/ProgramComputer/open-math-research/blob/633b088cc6cf9d0e48eef02593b22efa69aee8e7/topics/long-cycle-descents/paper.tex), 2026. The subject is descent polynomials on cycle types rather than inverse statistics on consecutive avoiders.

