---
title: "The exact spectral gap of the multi-urn Backgammon chain"
date: "2 January 2027"
---

## Abstract

We prove Conjecture 1 (equation (60)) of Destainville's 2003 paper on spectral-gap multi-decomposition. For every number of balls $n\ge2$ and urns $m\ge2$, the spectral gap of the specified zero-temperature occupancy chain with uniform reset among its condensed states is exactly $1/(m-1)$ times the gap of the two-urn chain. The proof orders the transition matrix by occupied support and uses a Dirichlet comparison on each transient block. In fact the block with $k\ge2$ occupied urns has gap at least $\binom{k}{2}$ times the two-urn gap on the same unscaled time. This comparison relies on a simple finite monotonicity of the principal Dirichlet eigenvalue of a binary cube killed at its antipodes. We also derive a scalar equation for the two-urn gap and rigorously obtain the asymptotic indicated numerically by Destainville. The spectrum of the twice-punctured cube itself is already studied in recent work of Kim, Reiner and Schoenzeit; we credit it explicitly.

# 1. The chain and the result

Let $n\ge2$ be an integer number of balls, and $m\ge2$ an integer number of urns. The occupancy state space is

$$
\Omega_{m,n}=\{x=(x_1,\ldots,x_m)\in\mathbb Z_{\ge0}^m:\textstyle\sum_i x_i=n\}.
$$

We take the zero-temperature Backgammon rule in Destainville [1, §4, pp. 15–19 of arXiv:cond-mat/0211166v1]. When at least two urns are occupied, a ball is selected uniformly among the $n$ balls and a destination urn uniformly among the $m-1$ urns different from its current urn. The move is performed if the destination is already occupied; otherwise the state does not change. Thus the rate in one discrete step for the move $x\mapsto x-e_i+e_j$ with $i\ne j$ and $x_i,x_j>0$ is $x_i/[n(m-1)]$. Here $e_i$ is the $i$th coordinate unit vector.

When the state has exactly one occupied urn, replace the usual frozen rule by the uniform reset among the $m$ states $ne_i$. This is the reset in [1, §4.1–2, equation (55) and the accompanying text]. We use the row-stochastic convention, the transpose of the column convention in equation (55), which does not change the spectrum. Write $P_{m,n}$ for this matrix.

The spectral gap in the conjecture is $g(P)=1-\beta_1$, where $\beta_1$ is the second-largest real eigenvalue (not the largest absolute value among nonconstant eigenvalues). The reset gives a unique stationary class, but does not give positive stationary mass to transient states. We will establish that the entire spectrum of the reset occupancy matrix is real using its blocks, rather than assume that its full space is a reversible Hilbert space.

**Theorem.** For all $m,n\ge2$,

$$
g(P_{m,n})=\frac{g(P_{2,n})}{m-1}. \tag{1}
$$

For $m>2$ this proves Destainville's Conjecture 1 [1, §4.2, equation (60)]. More precisely, on any fixed occupied support of size $k\ge2$, let $Q_S$ denote the corresponding diagonal transient block of $P_{m,n}$. Its largest eigenvalue $\rho(Q_S)$ satisfies

$$
1-\rho(Q_S)\ \ge\
\binom{k}{2}\frac{g(P_{2,n})}{m-1}. \tag{2}
$$

For $k=2$ the bound is an equality. If $k\ge3$, the block decay gap is strictly larger than the right side of (1). In particular, adding more urns does not introduce a slower transient spectral mode.

# 2. The principal binary Dirichlet eigenvalue

On the full binary cube $C_\ell=\{0,1\}^{\ell}$, let $\mathcal L_\ell$ be the unnormalized positive graph Laplacian, with each bit flip of rate one:

$$
(\mathcal L_\ell f)(z)=\sum_{a=1}^\ell \bigl(f(z)-f(z^{(a)})\bigr).
$$

Here $z^{(a)}$ flips the $a$th bit of $z$. Let $D_\ell=C_\ell\setminus\{0^\ell,1^\ell\}$, and consider functions on $D_\ell$ extended by zero to the two removed vertices. The Dirichlet restriction $\mathcal L_\ell^D$ is the principal submatrix on $D_\ell$, retaining the full degree $\ell$ on the diagonal. It is not the graph Laplacian of the induced graph with its degrees redefined.

Define its smallest eigenvalue by the Rayleigh principle,

$$
\mu_\ell=\min_{\substack{f:C_\ell\to\mathbb R,\ f\not\equiv0\\
                        f(0^\ell)=f(1^\ell)=0}}
\frac{\mathcal E_\ell(f)}{\|f\|_\ell^2},
\qquad
\mathcal E_\ell(f)=\frac12\sum_{z\in C_\ell}\sum_{a=1}^\ell
(f(z)-f(z^{(a)}))^2,\quad
\|f\|_\ell^2=\sum_{z\in C_\ell}f(z)^2 .
\tag{3}
$$

This definition is for $\ell\ge2$. We have $\mu_\ell>0$, since energy zero forces $f$ constant on the connected full cube, and a constant vanishing at the boundary is zero. Also $\mu_2=2$ because the two interior vertices of the 2-cube are nonadjacent, and $\mathcal L_2^D=2I$.

**Finite monotonicity.** For every $\ell\ge2$,

$$
0<\mu_{\ell+1}<\mu_\ell\le2. \tag{4}
$$

Indeed a minimizing test function $f$ in (3) for $\ell$ gives the function $F(z,b)=f(z)$ on the $(\ell+1)$-cube, ignoring the new bit $b$. It vanishes at the larger cube's two antipodes. Both its energy and its squared norm are doubled: the old-coordinate edges occur twice, and the new-coordinate differences vanish. Its Rayleigh quotient is therefore $\mu_\ell$. Hence $\mu_{\ell+1}\le\mu_\ell$.

To see strictness, the cube with both antipodes removed is connected in every dimension at least three. In fact one can pass from any nonconstant binary string to a singleton 1 by deleting ones, and can connect the singletons through strings with exactly two ones without reaching either antipode. Consequently the ground eigenspace of its Dirichlet matrix has a strictly positive eigenvector and is one-dimensional, by Perron–Frobenius for the adjacency matrix of the remaining graph. In contrast the trial function $F$ vanishes at the interior vertex $(0^\ell,1)$. It is nonzero and cannot be a minimizer. This proves (4), including strictness from $\ell=2$ to $\ell=3$.

The minimizing vector on $D_\ell$ can be chosen nonnegative and invariant under coordinate permutations and bit complement. For $\ell\ge3$ this follows from the positivity and uniqueness just noted; for $\ell=2$ one takes the same positive value on both interior vertices. Thus $\mu_\ell$ is also the smallest eigenvalue of the Dirichlet operator on functions of the number of ones, with weights $\binom{\ell}{j}$.

For the two-urn occupancy chain, the transient states are $j=1,\ldots,n-1$ balls in the first urn, and the transient transition probabilities to $j-1,j+1$ are $j/n,(n-j)/n$, with exits to the endpoints removed from the transient block. Write $T_n$ for this $(n-1)\times(n-1)$ substochastic matrix. The restriction of $\mathcal L_n^D$ to functions of the number of ones is precisely $n(I-T_n)$. Its smallest eigenvalue is $\mu_n$, by the preceding symmetry observation. The two condensed states contribute eigenvalues 1 and 0 under reset. By (4) and $\mu_2=2$, the largest transient eigenvalue is $1-\mu_n/n\ge0$; it is strictly less than 1. In particular,

$$
g(P_{2,n})=\mu_n/n. \tag{5}
$$

For the edge case $n=2$ the transient matrix consists of a single zero, and (5) is still correct.

# 3. Support blocks and the pair comparison

For a state $x\in\Omega_{m,n}$ write $S(x)=\{i:x_i>0\}$. Except at the condensed reset, a transition preserves this support or removes an element of it, since no empty destination is allowed. Order the states with all condensed states together, and the other supports by cardinality, and group identical supports. The transition matrix is block triangular (after choosing either the increasing or decreasing order). Its diagonal blocks are the all-entries-$1/m$ condensed-state matrix and the matrices $Q_S$ on

$$
\Omega_S=\{x\in\Omega_{m,n}: S(x)=S\},
\qquad 2\le k:=|S|\le\min(m,n).
$$

Two distinct supports of the same cardinality cannot communicate directly. The condensed block has eigenvalues 1 and 0, the latter with multiplicity $m-1$. It remains to compare the largest eigenvalues of the transient blocks.

It is convenient to lift one fixed block to distinguishable-ball colourings. This is an auxiliary device for the occupancy spectrum, not a change in the target Markov chain. Relabel $S$ as $\{1,\ldots,k\}$. The full colouring space is $X_k=\{1,\ldots,k\}^n$, with one colour for each of the $n$ balls. Let $D_k^{(n)}$ be its subset in which all $k$ colours occur. A colouring $z$ determines an occupancy vector $x$; a function of $x$ lifts to a permutation-invariant function on $D_k^{(n)}$. All functions on $D_k^{(n)}$ are extended by zero to $X_k\setminus D_k^{(n)}$ below.

For a colouring $z$ and a colour $j\ne z_a$, let $z^{a\to j}$ replace its $a$th colour by $j$. The unscaled Dirichlet matrix $\mathcal D_{k,n}$ is the principal submatrix on $D_k^{(n)}$ of the full colouring Laplacian

$$
(\mathcal L_{k,n}f)(z)=
\sum_{a=1}^n\sum_{\substack{1\le j\le k\\j\ne z_a}}
\bigl(f(z)-f(z^{a\to j})\bigr).
\tag{6}
$$

For colourings in $D_k^{(n)}$, this has full diagonal degree $n(k-1)$, including moves that would empty a colour, which are killed. The moves to urns outside $S$ are rejected and contribute zero to $I-Q_S$. Consequently, on functions constant on each occupancy fibre, (6) restricts to

$$
n(m-1)(I-Q_S). \tag{7}
$$

Indeed moves from a colour $i$ to a different colour $j\in S$ have $x_i$ possible ball labels, yielding the specified occupancy transition weight. This gives (7) also for $n=k$, when the occupancy support block is a singleton and every move between different occupied colours exits it.

The lifted Dirichlet matrix is real symmetric with respect to counting measure. Its permutation-invariant subspace is invariant and carries the weighted occupancy inner product with weights $n!/\prod_i x_i!$. Thus every eigenvalue of $Q_S$ is real. The least eigenvalue of $\mathcal D_{k,n}$ is attained in this subspace: choose a real ground vector, replace its entries by absolute values without increasing the edge-difference energy, and average that nonnegative ground vector over permutations of the $n$ positions. The average is nonzero and remains an eigenvector of the same eigenvalue because these permutations commute with (6). No connectedness claim for the lifted block is needed here. We conclude that its smallest eigenvalue $\gamma_{k,n}$ satisfies

$$
\gamma_{k,n}=n(m-1)(1-\rho(Q_S)). \tag{8}
$$

Here the largest real eigenvalue is also the Perron eigenvalue of the nonnegative matrix $Q_S$.

**Pairwise Dirichlet comparison.** Denote by $\mathcal L_{ij}$, for each unordered pair $\{i,j\}\subseteq S$, the portion of (6) where a ball currently of colour $i$ or $j$ flips to the other one. The full energy decomposes into the sum of these pair energies.

Fix $i,j$, and partition $X_k$ into fibres by specifying which positions have colours outside $\{i,j\}$ and specifying their colours. The remaining $\ell$ positions have the two available colours $i,j$. If any of the outside colours does not occur, every function supported on $D_k^{(n)}$ vanishes on that fibre. The same is true if $\ell<2$. Otherwise a function $f$ supported on $D_k^{(n)}$ is, on the fibre, a function on an $\ell$-cube vanishing at its two antipodes: a constant-colour assignment omits $i$ or $j$. It may also vanish at other points, which does not weaken the Rayleigh lower bound (3).

On each fibre the pair energy has exactly the rate-one bit-flip form in (3). Thus it is at least $\mu_\ell$ times its squared norm, which by (4) is at least $\mu_n$ times that norm, since $\ell\le n$. Summing over the fibres, with counting measure and the zero functions on excluded fibres, gives

$$
\langle f,\mathcal L_{ij}f\rangle
\ge\mu_n\langle f,f\rangle. \tag{9}
$$

The inner products are taken on the full $X_k$ with the prescribed zero extension. Summing (9) for all $\binom{k}{2}$ pairs and minimizing the quotient on $D_k^{(n)}$ yields

$$
\gamma_{k,n}\ge\binom{k}{2}\mu_n. \tag{10}
$$

For $k=2$ we have exactly the binary Dirichlet matrix and hence $\gamma_{2,n}=\mu_n$. Combining (5), (8) and (10) proves (2).

The largest nontrivial full-chain eigenvalue is obtained in some transient block or is zero in the condensed block. Since there is a support of size two and the bound in (2) increases for $k\ge3$, that eigenvalue is precisely

$$
1-\frac{\mu_n}{n(m-1)}.
$$

It is nonnegative, including when $n=m=2$. This proves (1).

# 4. An exact scalar equation and the two-urn asymptotic

Destainville reports numerical evidence for $g(P_{2,n})\sim2^{1-n}$ after (55). Here is a direct calculation of the asymptotic, also giving a scalar root equation. We credit the existing exact spectral description for the cube deleted at two antipodes by Kim, Reiner and Schoenzeit [4, §3, Theorem 4], which identifies its symmetric eigenvalues with those of the corresponding principal Kac matrix and establishes interlacing. The calculation below is a self-contained equivalent description of its principal Dirichlet eigenvalue, not a claim to a new general spectrum theorem.

Write $f$ for a nonnegative, bit-complement-invariant ground vector of $\mathcal L_n^D$, extended by zero at both antipodes. It satisfies

$$
(\mathcal L_n-\mu_n)f=c(\delta_{0^n}+\delta_{1^n}) \tag{11}
$$

on the full cube for some $c<0$. The expression vanishes in the interior by the eigenvector equation. At each deleted vertex it is the negative sum of its neighbours' values; these two sums agree by bit-complement symmetry and are strictly positive before the minus sign. The $n=2$ positive symmetric choice also satisfies (11).

The full cube Walsh basis consists of $w_B(z)=(-1)^{\sum_{a\in B}z_a}$, for all subsets $B\subseteq\{1,\dots,n\}$. These vectors are orthogonal with squared norm $2^n$, and $\mathcal L_n w_B=2|B|w_B$, since precisely the flips in $B$ reverse sign. Bit complement acts on $w_B$ by $(-1)^{|B|}$. This classical full-cube calculation is the usual spectral basis underlying the Ehrenfest/Kac chain [3–4]. The complement-even sector therefore has eigenvalues $0,4,8,\ldots$, so $0<\mu_n\le2$ implies that $\mathcal L_n-\mu_n$ is invertible on this sector. The expansion of $\delta_{0^n}+\delta_{1^n}$ equals $2^{1-n}\sum_{|B|\ \mathrm{even}}w_B$. Evaluating (11) after inversion at $0^n$, where $f$ vanishes and every Walsh basis function equals 1, gives

$$
0=\sum_{\substack{0\le j\le n\\ j\ \mathrm{even}}}
\frac{\binom{n}{j}}{2j-\mu_n},
\qquad\text{or equivalently}\qquad
\frac1{\mu_n}=\sum_{\substack{2\le j\le n\\ j\ \mathrm{even}}}
\frac{\binom{n}{j}}{2j-\mu_n}. \tag{12}
$$

The left expression before rearrangement, as a function of a variable $t$ in place of $\mu_n$, is strictly increasing on $(0,4)$, with limits $-\infty$ at 0 and $+\infty$ at 4, since $n\ge2$. Thus (12) determines a unique root in that interval. For $n=2$ it gives $\mu_2=2$ exactly.

To obtain the asymptotic, let $J_n$ be a binomial random variable with parameters $n,1/2$, conditioned to be even. For $n\ge1$ the conditioning event has probability $1/2$. Multiplying (12) by $n/2^{n-1}$ yields

$$
\frac{n}{2^{n-1}\mu_n}
=\mathbb E\left[\frac{n}{2J_n-\mu_n}
\,\mathbf 1_{\{J_n\ge2\}}\right]. \tag{13}
$$

The expression on the right is defined as zero for $J_n=0$. Under this conditioning, $J_n/n\to1/2$ in probability, by the usual binomial concentration inequality (conditioning can multiply the tail probability by at most two). On $J_n\ge n/4$ and $n\ge8$, the displayed random variable is at most 4, using $\mu_n\le2$. On the complementary event with $J_n\ge2$ it is at most $n/2$, whereas that event has exponentially small probability. The latter statement follows, for example, from Markov's inequality applied to $2^{-J_n}$: the unconditioned bound is $2^{n/4}(3/4)^n$, and conditioning at most doubles it. Thus the contribution from $J_n<n/4$ tends to zero. On the other event the bounded integrand tends to 1 in probability, so its expectation tends to 1. It follows that the left side of (13) tends to 1. Equations (5) and (1) now give

$$
g(P_{2,n})\sim 2^{1-n},\qquad
(m-1)g(P_{m,n})\sim 2^{1-n}\quad(n\to\infty). \tag{14}
$$

Since (1) is exact, the relative asymptotic after multiplication by $m-1$ is independent of the choice of $m\ge2$.

# 5. Verification, scope, and prior work

The attached `verify.py` uses exact integer and rational arithmetic, not floating-point eigenvalue estimates. Its checks are illustrative; the unbounded results follow from the analytical arguments above.

* It brackets the unique root (12) by rational bisection for $2\le n\le64$, and checks the brackets independently using the tridiagonal Dirichlet determinant recurrence and Sylvester's positivity criterion. It verifies strict monotonicity on this finite range.
* It builds exact weighted symmetric occupancy Dirichlet matrices for 22 higher-support pairs $(n,k)$, including beyond the small range in [1], and checks positive definiteness after subtracting the rational upper bracket for $\binom{k}{2}\mu_n$. This implies (10) for those instances, independently by integer Bareiss elimination.
* It constructs transitions in the reset occupancy model on several values of $m,n$, checking row normalization, condensing reset, support monotonicity of every noncondensed move, and the exact within-support diagonal and off-diagonal rates. This includes $m+n>14$ with $m>4$.

Prior work and scope:

* The original [1, equations (58)–(59)] presents a multidecomposition lower bound, and uses the numerical asymptotic of the two-urn chain to choose the finite infimum in (59). We do not rely on that asymptotic extrapolation; (3)–(10) give a direct finite comparison on the actual transient blocks. Monotonicity (4) is stated only for binary Dirichlet cubes of dimensions at least two. No extension of this Dirichlet eigenvalue definition to one ball is needed.
* The original [1] reports numerical verification of (1) for $m+n\le14$ and for $m\le4,\ n\le20$, and numerical exploration of the two-urn asymptotic through $n=200$. Lipowski [2] studied the related average absorption time; spectral-gap equality for the specified reset occupancy matrix is the precise question here. We do not identify an inverse spectral gap with the exact mean hitting time.
* Classical full Ehrenfest spectral analysis goes back to Kac [3], using the same tridiagonal operator; the twice-punctured hypercube spectral characterization is explicitly available in the recent work of Kim, Reiner and Schoenzeit [4, Theorem 4]. The pair decomposition and finite comparison of the multi-urn transient blocks resolve the distinct equality in [1]. Neither the classical full-cube spectrum nor the twice-punctured cube spectrum is claimed as novel.
* No assertion is made about positive-temperature dynamics, the original unmodified absorbing chain's stationary gap, the full labelled-state spectrum under other reset conventions, the absolute spectral gap, or the separate contingency-table conjecture in [1].

Targeted GitHub and academic searches did not identify an earlier proof of the full multi-urn equality. These searches are bounded, and the note does not assert absolute priority or external peer review.

# References

[1] N. Destainville, *Bounding spectral gaps of Markov chains: a novel exact multi-decomposition technique*, Journal of Physics A: Mathematical and General **36** (2003), 3647–3670. DOI [10.1088/0305-4470/36/13/301](https://doi.org/10.1088/0305-4470/36/13/301). [Author preprint, arXiv:cond-mat/0211166v1](https://arxiv.org/abs/cond-mat/0211166), especially §4.1–2, equations (55), (58)–(60), pp. 17–19.

[2] A. Lipowski, *Absorption time in certain urn models*, Journal of Physics A: Mathematical and General **30** (1997), L91. DOI [10.1088/0305-4470/30/5/003](https://doi.org/10.1088/0305-4470/30/5/003). The publisher abstract describes the absorption-time setting and simulation evidence.

[3] M. Kac, *Random walk and the theory of Brownian motion*, American Mathematical Monthly **54** (1947), 369–391. DOI [10.1080/00029890.1947.11990189](https://doi.org/10.1080/00029890.1947.11990189). Classical Ehrenfest spectral background, also recalled in [4].

[4] J. S. Kim, V. Reiner and L. Schoenzeit, *Note on adjacency spectra for twice punctured hypercubes*, [arXiv:2608.27887v1](https://arxiv.org/abs/2608.27887v1), 28 August 2026. [Author text](https://arxiv.org/html/2608.27887v1), Proposition 1 and §3, Theorem 4 and equation (6).
