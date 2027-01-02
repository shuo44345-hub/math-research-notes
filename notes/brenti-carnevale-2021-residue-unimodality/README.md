---
title: "A linear near-diagonal strip for the Brenti–Carnevale residue-inversion conjecture"
date: 2027-01-02
geometry: margin=1in
---

## Abstract

For a permutation of $n$ positions, count inversions whose positional distance is $1$ modulo $k$, where $k\geq3$. Brenti and Carnevale's 2021 Conjecture 6.3 asks whether the resulting enumerator is unimodal for every $n,k$. We prove unimodality for every $n=k+2$ and for a growing near-diagonal strip. Write $n=k+s$, $r=s-1\geq1$, and $L=k-s+3$. If either $L\geq576r^2$ or $L\geq32768r$, the enumerator is unimodal. The second condition permits $s$ proportional to $k$, with an explicit absolute constant. The proof cuts the inversion graph into an exterior ladder and a long directed path, converts conditional path descents to a uniform-sum density, and proves unimodality of its mixture by curvature and concentration bounds. The one-chord case uses a separate Eulerian-number identity. These are partial results for the original conjecture, not a resolution in unrestricted $n,k$.

## 1. Statement and known scope

For $n\geq1$, $k\geq3$, and $\sigma\in S_n$ put

$$I_{n,k}(\sigma)=\big|\{(i,j):1\leq i<j\leq n,\ j-i\equiv1\pmod k,\ \sigma(i)>\sigma(j)\}\big|,$$

$$B_{n,k}(q)=\sum_{\sigma\in S_n}q^{I_{n,k}(\sigma)}.$$

This is the exact statistic of [1, equation (6.1), Conjecture 6.3]. A nonnegative coefficient sequence is unimodal if it is nondecreasing up to an index and nonincreasing thereafter. Complementing all permutation values reverses each selected comparison, so $B_{n,k}$ is symmetric about half the number of selected pairs. The identity permutation and its value complement show that the constant and leading coefficients are nonzero.

Brenti and Carnevale [1] observed that for $k\geq n-1$ this is just the ordinary Eulerian polynomial, and verified all relevant $k$ for $n\leq9$. Chapelier-Laget and Fromentin [2, Conjecture 1.2 and Figure 15] restated the conjecture in Weyl-group rank notation $W(A_m)=S_{m+1}$ and reported a table for $k=3$ through rank $m=12$ (permutation size $13$). Their counterexample to the separate odd-length conjecture concerns $k=2$, which is outside the present statement. We use permutation size $n$ throughout and the Eulerian cutoff in [1]. The general framework of Eulerian polynomials of directed graphs and their evaluations at $-1$ is treated by Celano, Sieger and Spiro [3]. We do not claim a new definition of a graph descent polynomial.

**Theorem.** Let $k\geq3$ and $n=k+s$, where $s\geq2$. Set $r=s-1$ and $L=k-s+3$. Each of the following conditions suffices for unimodality of $B_{n,k}$:

1. $s=2$;
2. $L\geq576r^2$;
3. $L\geq32768r$.

In particular, the last two conditions can be combined as $L\geq\min(576r^2,32768r)$. In terms of $r$, one has $L=k-r+2$ and $n=k+r+1$. Condition 3 is equivalently $k+2\geq32769r$, allowing an unbounded number of nonadjacent inversion edges. Conditions 2 and 3 are complementary bounds; neither is needed for the exceptional small-width sector $s=2$. The rest of Conjecture 6.3 is not settled here.

## 2. A conditional density formula

Assume now $2\leq s\leq k+1$. The directed graph of selected pairs has exactly the consecutive edges $i\to i+1$ and the $r=s-1$ chords $i\to i+k+1$ for $1\leq i\leq r$. Indeed, the two positive distances $1,k+1$ are the only possible ones below $n$ in the chosen residue class. Its total edge count is

$$e=n-1+r=k+2s-2.$$

The central consecutive path starts at vertex $r=s-1$ and ends at vertex $k+2$. Its number of edges is $L=k-s+3$. Its internal vertices have no chord incident to them. The exterior vertices are the two sets $\{1,\ldots,r\}$ and $\{k+2,\ldots,n\}$, of size $r$ each. The exterior edges are the two consecutive paths within these sets and the $r$ matching chords from the first to the second. There are $2(r-1)+r=3s-5=e-L$ exterior edges.

Assign independent continuous uniform labels on $[0,1]$ to all vertices. Their ranks are a uniformly random permutation, so relative frequencies of the descents on the directed graph are exactly the normalized coefficients of $B_{n,k}$. Condition on all exterior labels, including the central path endpoints $a$ and $b$ (respectively its first and last label). Let $C$ be the number of descents on the exterior edges. For the labels $X_0=a,X_1,\ldots,X_{L-1},X_L=b$ of the central path, write

$$V_i=(X_i-X_{i-1})\bmod1\in[0,1),\qquad 1\leq i\leq L.$$

Conditionally on the exterior labels, $V_1,\ldots,V_{L-1}$ are independent uniform random variables on $[0,1]$. This follows successively because translation modulo $1$ preserves the uniform measure, or from the triangular measure-preserving change of coordinates using the fixed $a$. If $D$ counts descents on the path, summing the defining identities gives $\sum_{i=1}^L V_i=b-a+D$. Since the final $V_L$ is in $[0,1)$ and is fixed by the other increments and the endpoints,

$$D=\left\lceil a-b+\sum_{i=1}^{L-1}V_i\right\rceil.$$

Boundary equality poses no issue (and has conditional probability zero). Let $f_L$ denote the density of the sum of $L$ independent uniforms on $[-1/2,1/2]$. Convolution by one additional uniform implies

$$\Pr(D=j\mid a,b)=f_L(j-a+b-L/2).$$

In fact the left side is the probability that the sum of $L-1$ uniforms on $[0,1]$ lies between $j-1-a+b$ and $j-a+b$, precisely the density of the $L$-fold sum at $j-a+b$, before centering.

Consequently the normalized coefficient at index $j$ equals $G(j-e/2)$, where

$$G(x)=\mathbb E\,f_L(x-\delta),\qquad \delta=C+a-b-(3s-5)/2.\tag{1}$$

The law of $\delta$ is symmetric: complement the exterior labels, which sends $C$ to $3s-5-C$ and $a-b$ to $b-a$. Also

$$|\delta|\leq (3s-5)/2+1=3r/2=:D_*.\tag{2}$$

Hereafter $D_*$ denotes this deterministic bound, not the random path descent count $D$. Since the density $f_L$ is even, $G$ is even. It suffices to prove $G$ nonincreasing on $[0,\infty)$; samples on the centered integer grid then form a unimodal sequence. Both numerical inequalities in the theorem imply $L\geq16$ and $s\leq k+1$, so the path decomposition covers both of those cases.

## 3. Uniform-sum density estimates

We record all constants used below. For $L\geq16$, the density $f_L$ is symmetric, twice continuously differentiable, log-concave on its support, and nonincreasing on $[0,\infty)$. For the log-concavity, the density of a sum of uniforms is proportional to the $(L-1)$-dimensional volume of parallel sections of the cube. Identifying the sections by translation into a common parallel hyperplane, convexity of the cube and the Brunn–Minkowski inequality show that $f_L^{1/(L-1)}$ is concave on $[-L/2,L/2]$. This implies log-concavity and, together with symmetry, monotonicity. Differentiability follows also from the Fourier estimates below.

Put $\operatorname{sinc}(u)=\sin(u)/u$ with value $1$ at $0$. Fourier inversion, after substituting $t=2u$, gives

$$f_L(x)=\frac2\pi\int_0^\infty\operatorname{sinc}(u)^L\cos(2ux)\,du,$$

$$-f_L''(x)=\frac8\pi\int_0^\infty u^2\operatorname{sinc}(u)^L\cos(2ux)\,du.\tag{3}$$

Both differentiations are justified by absolute integrability for $L\geq16$. On $[0,\pi]$ the elementary bounds are

$$0\leq\operatorname{sinc}(u)\leq e^{-u^2/6},\qquad \operatorname{sinc}(u)\geq1-u^2/6.$$

The upper bound follows from the classical Euler sine product and $1-v\leq e^{-v}$, using $\sum_{m\geq1}m^{-2}=\pi^2/6$; the lower bound follows by integrating $\cos v\geq1-v^2/2$. For $j=0,1,2$ the tail satisfies

$$\int_\pi^\infty u^j|\operatorname{sinc}(u)|^L\,du\leq\frac{\pi^{j+1-L}}{L-j-1}\leq\frac1{16}L^{-(j+1)/2}.\tag{4}$$

For the final inequality, the ratio of the quantity $L^{(j+1)/2}\pi^{j+1-L}/(L-j-1)$ at consecutive integers $L\geq16$ is at most $(17/16)^2/3<1$. At $L=16$ the largest of the three quantities is bounded by $64/(13\,3^{13})<1/16$, using $\pi>3$ (the corresponding bounds with $j=0,1$ are smaller).

Together with (3), the Gaussian integrals

$$\int_0^\infty v^j e^{-v^2/6}\,dv\quad(j=0,1,2)$$

are respectively $\sqrt{6\pi}/2$, $3$, and $6^{3/2}\sqrt\pi/4$. They are bounded by $5/2,3,15/2$ respectively, with the first and third strict. Substitution $v=\sqrt L\,u$ and (4) yield, everywhere,

$$0\leq f_L\leq2/\sqrt L,\qquad |f_L'|\leq6/L,\qquad |f_L''|\leq24/L^{3/2}.\tag{5}$$

**Lemma 1 (central curvature).** For $L\geq16$ and $|x|\leq\sqrt L/8$,

$$-f_L''(x)\geq\frac1{10L^{3/2}}.\tag{6}$$

To prove this, on $[0,\pi]$ use $\cos(2ux)\geq1-2u^2x^2$. For the positive term, integrate only to $\sqrt{6/L}$: Bernoulli's inequality gives $\operatorname{sinc}(u)^L\geq1-Lu^2/6$ there. Thus the integral of $u^2\operatorname{sinc}(u)^L$ over $[0,\pi]$ is at least

$$L^{-3/2}\int_0^{\sqrt6}v^2(1-v^2/6)\,dv=\frac{4\sqrt6}{5}L^{-3/2}.$$

The loss from the cosine bound is at most

$$2x^2L^{-5/2}\int_0^\infty v^4 e^{-v^2/6}\,dv<118 x^2 L^{-5/2},$$

since the integral equals $3\sqrt\pi\,6^{5/2}/8<59$. For example, $\sqrt\pi<16/9$ and $\sqrt6<49/20$ give this last bound. The tail in (3) costs at most $L^{-3/2}/16$ by (4), including when $L$ is odd. The integral on the right side of (3) is therefore at least

$$L^{-3/2}\left(\frac{4\sqrt6}{5}-\frac{118}{64}-\frac1{16}\right)>\frac1{20}L^{-3/2}.$$

The strict numerical inequality follows from $\sqrt6>313/128$. Multiplication by $8/\pi>2$ proves (6).

**Lemma 2 (moderate-tail slope).** For $L\geq16$ and $\sqrt L/32\leq z\leq L/36$ (if the interval is nonempty),

$$-f_L'(z)\geq\frac{1}{1920L}\exp(-36z^2/L).\tag{7}$$

Let $z_0=\sqrt L/32$. Symmetry and (6) give $-f_L'(z_0)\geq1/(320L)$. The log-concavity of $f_L$ and the upper bound in (5) imply $-(\log f_L)'(z)\geq1/(640\sqrt L)$ for $z\geq z_0$ in the interior of its support.

For a lower bound on the density itself, take a uniform variable $U$ on $[-1/2,1/2]$, $M(\theta)=\mathbb E e^{\theta U}$, and tilt its density by the factor $e^{\theta u}/M(\theta)$, where $0\leq\theta\leq1$. This tilted density is at least $e^{-1}$ on the full interval. Its variance is at least

$$e^{-1}\inf_{c\in\mathbb R}\int_{-1/2}^{1/2}(u-c)^2\,du=e^{-1}/12>1/36.$$

The mean $\mu(\theta)$ starts at zero and has derivative equal to the tilted variance. Hence for $0\leq z/L\leq1/36$ there is a parameter $0\leq\theta\leq1$ with $\mu(\theta)=z/L$ and $\theta\leq36z/L$.

Let $g$ be the density of the sum of $L$ independent copies with this tilt; its mean is $z$ and its variance is at most $L/4$. Its log-concavity follows directly from $g(v)=e^{\theta v}f_L(v)/M(\theta)^L$ and log-concavity of $f_L$. Jensen's inequality for the concave function $\log g$ gives $\log g(z)\geq\int g\log g$. The entropy upper bound by a Gaussian of the same variance gives

$$\int g\log g\geq-\tfrac12\log(2\pi e\operatorname{Var}(g)),$$

which also follows immediately by integrating the log of that Gaussian and using nonnegative relative entropy. These integrals are finite, since $g$ is bounded on its compact support. In particular, $g(z)\geq1/(3\sqrt L)$, using $\pi<4$ and $e<3$. Untilt and use $M(\theta)\geq1$ to obtain

$$f_L(z)=M(\theta)^L e^{-\theta z}g(z)\geq\frac{e^{-36z^2/L}}{3\sqrt L}.$$

Multiplying by the bound on $-(\log f_L)'$ proves (7).

## 4. The two growing strips

First suppose $L\geq576r^2$. In view of (1) and the symmetry of $\delta$, $G$ is an average of functions of the form

$$\tfrac12\big(f_L(x-d)+f_L(x+d)\big),\qquad 0\leq d\leq D_*=3r/2.$$

For $x\geq d$ each summand is nonincreasing in $x$, by symmetry and log-concavity of $f_L$. If $0\leq x\leq d$, the derivative of their sum is $f_L'(d+x)-f_L'(d-x)$, which is nonpositive by (6) provided $2d\leq\sqrt L/8$. This follows from $2d\leq3r$ and the assumed bound on $L$. Each paired function, and hence $G$, is nonincreasing on the positive half-line. This proves condition 2 of the theorem.

For the linear bound we use more than the support constraint on $\delta$. As a function of the $2r$ independent exterior labels, modifying any one label can change $\delta$ by at most $3$. At each nonendpoint the exterior degree is at most $3$. Each of $a,b$ has exterior degree at most $2$ (at most $1$ if $r=1$), and its additional direct contribution $a-b$ changes by at most $1$. Thus McDiarmid's bounded-differences inequality [4], with $\mathbb E\delta=0$ by symmetry and sum of squared bounds at most $18r$, gives

$$\Pr(\delta>u)\leq e^{-u^2/(9r)},\qquad \Pr(|\delta|>u)\leq2e^{-u^2/(9r)}\qquad(u\geq0).\tag{8}$$

Now assume $L\geq32768r$. Derivatives of $G$ through second order are obtained by averaging those of $f_L$, using the uniform bounds (5). On $|x|\leq\sqrt L/16$, on the event $|\delta|\leq\sqrt L/16$ one has $|x-\delta|\leq\sqrt L/8$, so (6) applies. The complement probability is at most $2e^{-L/(2304r)}<1/1000$. Therefore

$$G''(x)\leq L^{-3/2}\left(-\frac1{10}(1-1/1000)+\frac{24}{1000}\right)<0.$$

As $G$ is even, $G'$ is nonpositive on $[0,\sqrt L/16]$.

Next let $\sqrt L/16\leq x\leq D_*$. On the event $E=\{|\delta|\leq\sqrt L/32\}$, whose probability is at least $1/2$ by (8), write $z=x-\delta$. Then

$$\sqrt L/32\leq x/2\leq z\leq3x/2\leq 9r/4\leq L/36.$$

The first bound uses $x\geq\sqrt L/16$, and the probability estimate follows from $2e^{-L/(9216r)}<1/2$. Applying (7) gives, on $E$,

$$f_L'(x-\delta)\leq-\frac{e^{-81x^2/L}}{1920L}.$$

Outside $E$, positive contributions to $G'$ are possible only if $\delta>x$, because $f_L'$ is nonpositive at nonnegative arguments. Their absolute contribution is at most $(6/L)e^{-x^2/(9r)}$ by (5) and (8). Hence

$$G'(x)\leq-\frac{e^{-81x^2/L}}{3840L}+\frac6L e^{-x^2/(9r)}<0.\tag{9}$$

Indeed, $x^2\geq L/256$, and

$$\left(\frac1{9r}-\frac{81}L\right)x^2\geq\frac{L}{2304r}-\frac{81}{256}\geq\frac{128}{9}-\frac{81}{256}>13>\log(23040).$$

This proves the final sign in (9). Finally, if $x\geq D_*$, all arguments $x-\delta$ are nonnegative, so $G'(x)\leq0$. Thus $G$ is nonincreasing on the entire positive half-line, completing condition 3.

The proof used only the explicit exterior graph of the given residue statistic. The estimated constants are sufficient, not claimed optimal. In particular we make no assertion of unimodality for arbitrary graph Eulerian polynomials or for fixed $k$ and unbounded $n$.

## 5. Every one-chord case

When $s=2$, the selected graph consists of the directed path on $n=k+2$ vertices and the edge $1\to n$. Denote the usual Eulerian number by $A(m,j)$, with the convention it is zero for $j<0$ or $j\geq m$. Let $E_j=A(n-1,j)$. We first establish the exact coefficient identity

$$[q^j]B_{n,n-2}(q)=(j+1)E_j+(n-j+1)E_{j-2}.\tag{10}$$

For a permutation $\sigma$ let $d$ count its cyclic descents, including the boundary comparison $\sigma(n)>\sigma(1)$. Then the statistic here is $d-1$ when that boundary comparison is a descent and $d+1$ otherwise. Each orbit of cyclic rotations has $n$ permutations, with $d$ of the first kind and $n-d$ of the second. By choosing its unique representative starting with the maximum, the orbits with cyclic descent count $d$ are counted by $A(n-1,d-1)$. Hence the contributions at $j=d-1,d+1$ are exactly (10).

We give the analytic unimodality proof, using the classical real-rootedness and normalized Newton inequalities for ordinary Eulerian polynomials. For clarity, real-rootedness itself follows by induction from the recurrence

$$A(m,j)=(j+1)A(m-1,j)+(m-j)A(m-1,j-1).\tag{11}$$

Writing $A_m(q)=\sum_j A(m,j)q^j$, this recurrence is $A_m=(1+(m-1)q)A_{m-1}+q(1-q)A_{m-1}'$, and $A_1=1$. The insertion of the maximum in a permutation proves (11). At the successive negative simple roots of $A_{m-1}$ the evaluations of $A_m$ alternate in sign because $q(1-q)<0$. Together with $A_m(0)=1$ and the leading coefficient $1$, this gives the interlacing negative simple roots of $A_m$ (the degree-one start is immediate). Complementing values gives coefficient symmetry. Thus by Newton's inequalities the sequence $A(m,j)/\binom{m-1}{j}$ is positive, symmetric, and log-concave on $0\leq j\leq m-1$. In particular, $A(m,j)$ is nondecreasing up to the middle, and for $1\leq j\leq(m-1)/2$,

$$\frac{A(m,j)}{A(m,j-1)}\geq\frac{m-j}{j}.\tag{12}$$

Let $a_j$ denote the right side of (10). For $1\leq j\leq\lfloor(n-1)/2\rfloor$, one has $E_j\geq E_{j-1}$ (including a possible middle tie), and $E_{j-2}\geq E_{j-3}$. By subtraction in (10),

$$a_j-a_{j-1}\geq E_{j-1}-E_{j-3}\geq0.$$

Together with symmetry about $n/2$ (there are $n$ directed edges), this proves unimodality for odd $n$. For even $n=2h\geq6$ only the central comparison remains. It is

$$2(h+1)E_{h-2}\geq hE_{h-1}+(h+2)E_{h-3}.\tag{13}$$

Set $b=A(2h-2,h-2)$, $c=A(2h-2,h-3)$ and $d=A(2h-2,h-4)$. By symmetry $A(2h-2,h-1)=b$. Using (11), the left minus right of (13) equals

$$(h+2)^2(c-d)-2(b-c).\tag{14}$$

For $h\geq4$, (12) applied to $c,d$ gives $c-d\geq4c/(h+1)$.

For an upper bound on $b/c$, we recall the volume interpretation of Eulerian numbers, giving a short direct derivation. Let $Y_1,\ldots,Y_m$ be independent uniforms on $[0,1]$, use the independent coordinates $Y_1$ and $(Y_i-Y_{i-1})\bmod1$ for $2\leq i\leq m$, and sum their identities. Their sum equals $Y_m$ plus the number of ordinary descents. Thus the descent distribution is that of the integer part of a sum of $m$ independent uniforms. In particular $A(m,j)/m!$ is the density of the sum of $m+1$ independent uniforms on $[0,1]$ evaluated at $j+1$.

With $m=2h-2$, the uncentered density of this sum is $F(t)=f_{2h-1}(t-(2h-1)/2)$. Its $(2h-2)$-th root is concave by the cube-section argument of Section 3, and it vanishes at $t=0$. The same multiplicative constant $1/(2h-2)!$ relates $F(h-1)$ to $b$ and $F(h-2)$ to $c$. Consequently,

$$\frac bc\leq\left(\frac{h-1}{h-2}\right)^{2h-2}\leq e^3<21\qquad(h\geq4).$$

For $h\geq7$, we now have $(h+2)^2(c-d)\geq4(h+2)^2c/(h+1)>40c>2(b-c)$, so (14) is positive. The four cases $h=3,4,5,6$ give (14) equal respectively to $5,1526,175602,24360204$ by (11); these exact integers are also reproduced by the companion verifier. This completes the proof of condition 1 without an asymptotic hypothesis.

## 6. Scope and reproducibility

The new argument is the conditional exterior/path density decomposition with a controlled symmetric shift, its curvature and concentration analysis, and the separately proved one-chord family. The underlying Eulerian recurrence, uniform-sum interpretation, Brunn–Minkowski inequality, Fourier inversion, bounded differences and normalized Newton inequalities are classical. We specifically debit the original ordinary Eulerian regime and old finite checks noted in Section 1. The constants give explicit infinite strips; the one-chord argument covers every $k\geq3$ even below either analytic strip threshold. No inference about the remaining cases rests on extrapolation from finite enumeration.

The companion standard-library Python file independently checks the finite even-center case differences, the exact formula (10) against subset enumeration on small graphs, graph geometry for the ladder/path decomposition, finite-grid versions of the modular-increment identity, and rational comparisons for the displayed sufficient constants. The full unbounded results are the mathematical proofs above, not the finite checks. The file also gives some small-size exact residue-polynomial calculations as illustrations only; these are not proposed new finite records beyond [1] and [2].

## References

[1] F. Brenti and A. Carnevale, *Odd length: Odd diagrams and descent classes*, Discrete Mathematics **344** (2021), no. 5, article 112308. DOI: [10.1016/j.disc.2021.112308](https://doi.org/10.1016/j.disc.2021.112308). [arXiv:1707.00987v2](https://arxiv.org/abs/1707.00987v2). Equation (6.1), Conjecture 6.3.

[2] N. Chapelier-Laget and J. Fromentin, *A counterexample to a Brenti–Carnevale conjecture* (2024), [arXiv:2412.19593v1](https://arxiv.org/abs/2412.19593v1). Conjecture 1.2 and Section 3, Figure 15 (the separate counterexample is to Conjecture 1.1).

[3] K. Celano, N. Sieger and S. Spiro, *Eulerian polynomials for digraphs*, Combinatorial Theory **5** (2025), no. 1, article 15. DOI: [10.5070/C65165026](https://doi.org/10.5070/C65165026). [arXiv:2309.07240v2](https://arxiv.org/abs/2309.07240v2).

[4] C. McDiarmid, *On the method of bounded differences*, in J. Siemons (ed.), Surveys in Combinatorics, 1989, London Mathematical Society Lecture Note Series 141, Cambridge University Press, 1989, pp. 148–188. DOI: [10.1017/CBO9781107359949.008](https://doi.org/10.1017/CBO9781107359949.008).
