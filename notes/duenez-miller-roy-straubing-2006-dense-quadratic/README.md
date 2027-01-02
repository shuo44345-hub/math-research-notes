---
title: "Sharp parity exponential-sum bounds from cross minors and quadratic image groups"
date: "2 January 2027"
---

## 1. Statement and scope

Let $m\geq3$ be odd, let $R=\mathbb Z/m\mathbb Z$, and write $e_m(t)=\exp(2\pi i t/m)$. For a polynomial $f$ of degree at most two over $R$, put

$$
 S(f)=2^{-n}\sum_{x\in\{-1,1\}^n}
       \left(\prod_{i=1}^n x_i\right)e_m(f(x)),
 \qquad c=\cos\frac{\pi}{2m},\qquad \rho=\cos\frac{\pi}{m}.
$$

Dueñez, Miller, Roy and Straubing [1, Conjecture 5, (2.10)] ask whether

$$
 |S(f)|\leq c^{\lceil n/2\rceil} \tag{1}
$$

holds for all such $n,m,f$. Squares of individual variables and constants only contribute a constant phase on the Boolean cube, so the nonconstant part may be written as a sum of $a_{ij}x_ix_j$ for $i<j$ and $b_ix_i$. The interaction graph has edge $ij$ exactly when $a_{ij}\ne0$ in $R$.

This note proves (1) for the following unrestricted-in-size classes, with all moduli odd, including composite ones.

* A balanced cut of the variables whose cross-coefficient matrix has determinant nonzero modulo $m$; a unit determinant is not necessary. More generally, the cross matrix may be block upper triangular with square diagonal blocks each having nonzero determinant, or of order two with a nonzero-entry perfect matching. A rectangular operator estimate in terms of any nonzero minor underlies this assertion.
* For odd $n$, the corresponding balanced-cut criterion on the homogeneous quadratic polynomial obtained by adding one variable to homogenize the linear terms.
* Quadratic forms with sufficiently small image group, measured by a product of explicit cyclic-subgroup factors, and low-image quadratic perturbations of forests. In particular, the perturbation result includes complete interaction graphs whose minimum diagonal-completion rank over a prime field is at least $n-2$.

The results are structural sufficient conditions, not a solution of (1) for arbitrary quadratic polynomials. No assertion is made about the second-largest-value conjecture [1, Conjecture 21]. All estimates are on the original signed exponential sum; the operator estimates below additionally allow arbitrary within-part unit-modulus factors.

The sharp constant in (1) is from [1]. For example, choose $a=\lfloor(m+1)/4\rfloor$ so $|\sin(2\pi a/m)|=c$. Use $a$ times the sum of products on disjoint pairs, together with one term $ax_n$ for odd $n$; the signed sum factors into $\lceil n/2\rceil$ factors of magnitude $c$. We use this corrected disjoint-pair indexing rather than the printed odd example's final index in [1, (2.12)].

The full $m=3$ case is old [2]; its optimal-value characterization and stronger gap are in [3]. The original paper proves (1) for $n\leq10$, treats graphs close to forests [1, Theorem 1(ii),(iii)], and gives the stronger uniform tree estimate [1, Lemma 18 and Remark 19]. General exponential decay with a nonsharp exponent is already known [4,5]; [6] gives structural linear-algebraic nonsharp estimates based on a monomial-incidence matrix over $\mathbb Z/2\mathbb Z$, rather than the cross-coefficient matrix over $R$ used here. Block-symmetric lower bounds and a different comparison with symmetric polynomials appear in [7]. Recent general correlation results [8,9] are likewise not the sharp constant of (1). These prior results are not claimed here.

## 2. A cross-minor operator estimate

For an $a$ by $b$ matrix $B$ over $R$, define the matrix $K_B$, with rows indexed by $x\in\{-1,1\}^{a}$ and columns by $y\in\{-1,1\}^{b}$, by

$$
 (K_B)_{x,y}=2^{-(a+b)/2}e_m(x^{\mathsf T}By).
$$

All vector norms and operator norms in this section are the ordinary complex Euclidean norms.

**Theorem 1.** If $B$ has an $r$ by $r$ minor with determinant nonzero in $R$, then

$$
 \|K_B\|_{2\to2}\leq c^r. \tag{2}
$$

For $r=0$ the hypothesis is empty and the bound is $1$.

**Proof.** Direct summation over $x$ gives

$$
 (K_B^*K_B)_{y,z}
 =2^{-b}\prod_{i=1}^{a}
     \cos\left(\frac{2\pi}{m}(B(z-y))_i\right). \tag{3}
$$

For $t\in R$, since $m$ is odd,

$$
 \left|\cos\frac{2\pi t}{m}\right|
 \leq \rho+(1-\rho)\mathbf 1_{\{t=0\}},
 \qquad \frac{1+\rho}{2}=c^2. \tag{4}
$$

Indeed, for nonzero $t$ the distance from $2\pi t/m$ to the nearest multiple of $\pi$ is at least $\pi/m$; for zero the cosine is $1$.

Fix the $r$ rows and $r$ columns of a nonzero-determinant minor. For every subset $J$ of its selected rows, of size $j$, Laplace expansion of that determinant along the rows in $J$ shows that some $j$ by $j$ minor on those rows and selected columns has nonzero determinant in $R$. For $j=0$ the probability estimate below is trivial.

Fix a Boolean vector $y$, and choose $z$ uniformly from the Boolean cube. For a nonzero-determinant $j$ by $j$ minor $C$ on rows $J$, fix all coordinates of $z$ outside its pivot columns. There is at most one Boolean assignment to the pivot coordinates which solves $(B(z-y))_i=0$ for every $i\in J$. In fact, if two such assignments $u,v$ exist, $C(u-v)=0$ in $R^j$. Multiplication by the adjugate gives

$$
 (\det C)(u_\ell-v_\ell)=0\quad\text{in }R,
$$

for each pivot coordinate $\ell$. A nonzero Boolean difference is $2$ or $-2$, a unit in $R$. Thus any unequal coordinate contradicts $\det C\ne0$. No inverse of $\det C$ has been used; the argument also works for nonzero zero divisors. Consequently

$$
 \Pr_z\bigl((B(z-y))_i=0\text{ for all }i\in J\bigr)\leq 2^{-j}. \tag{5}
$$

Discarding the other factors in (3) by their bound $1$, expanding the product (4) on our $r$ rows, and using (5), we obtain for every $y$

$$
\begin{aligned}
 \sum_z |(K_B^*K_B)_{y,z}|
 &\leq \sum_{J\subseteq[r]}\rho^{r-|J|}(1-\rho)^{|J|}
              2^{-|J|}\\
 &=\left(\frac{1+\rho}{2}\right)^r=c^{2r}.
\end{aligned} \tag{6}
$$

The Hermitian matrix $K_B^*K_B$ has operator norm at most its maximum absolute row sum (for example, use a maximum-magnitude coordinate of an eigenvector). The norm of $K_B$ squared is that norm. This proves (2). $\square$

**Corollary 2.** Suppose the variables of $f$ are partitioned into $X,Y$, of sizes $a,b$, and write $f(x,y)=g(x)+h(y)+x^{\mathsf T}By$. Then $|S(f)|\leq c^r$ under the hypothesis of Theorem 1. The same statement holds if the two factors from $g,h$ and the parity weights are replaced by arbitrary factors of modulus at most one.

To see this, let $u_x=2^{-a/2}(\prod_i x_i)e_m(g(x))$ and $v_y=2^{-b/2}(\prod_j y_j)e_m(h(y))$. Then $S(f)=u^{\mathsf T}K_B v$, with $\|u\|_2=\|v\|_2=1$ (or at most $1$ with the indicated replacement). Apply the operator bound to this bilinear form. In particular, if $n=2k$ and the balanced cross matrix has nonzero determinant, this gives (1).

For example, take two cliques of $k$ vertices with any nonzero within-clique coefficients, and any cross matrix that is upper triangular with all its upper-triangular entries nonzero and all its diagonal entries units. The graph has independence number at most two, and at least $k(k-1)+k(k+1)/2$ edges. Over a prime field the cross matrix has rank $k$. Thus arbitrary choices of internal weights and linear terms are allowed in a dense unbounded family far outside the forest-deletion size in [1]. The theorem does not require triangularity or sparsity of the cut itself.

## 3. Singular small blocks, block compositions, and odd sizes

When $B$ is square of order two, a weaker condition than a nonzero determinant suffices.

**Lemma 3.** If a two by two matrix $B$ has two nonzero entries in different rows and columns, then $\|K_B\|_{2\to2}\leq c^2$.

**Proof.** If some entry is zero, row and column permutations first put a nonzero-entry matching on the diagonal and then arrange the remaining off-diagonal nonzero entry (if any) above the diagonal. The two one-dimensional maps with entries $e_m(dxy)/2$ for their nonzero diagonal coefficients $d$ have singular values $|\cos(2\pi d/m)|$ and $|\sin(2\pi d/m)|$. Both are at most $c$: the former is at most $\rho\leq c$ by (4), and the latter by the definition of $c$ for odd $m$. The upper off-diagonal term is a diagonal phase factor between these two maps, acting on the mixed pair of an output and an input coordinate. Thus the squared-block estimate holds, including when the product of the two diagonal entries is zero modulo $m$.

Now assume all four entries are nonzero. Use $G=K_B K_B^*$, with the analogue of (3) obtained by summing over $y$. Its diagonal entries equal $1/4$. If two row labels in $\{-1,1\}^2$ differ in one coordinate, the corresponding off-diagonal entry has magnitude at most $\rho^2/4$, since both coefficients of that changed row of $B$ are nonzero. If the two rows of $B$ are neither equal nor opposite, a double sign flip in a row label produces a nonzero vector in at least one column, hence an entry of magnitude at most $\rho/4$. The row-sum bound in this case is

$$
 \|G\|_{2\to2}\leq\frac{1+2\rho^2+\rho}{4}
 \leq\frac{(1+\rho)^2}{4}=c^4.
$$

If the rows of $B$ are equal or opposite, a permutation of the Boolean row labels lets us take them equal. Order the labels as $(+,+),(+,-),(-,+),(-,-)$. The double flip between the first and last label has difference four times the common row; both coordinates remain nonzero because $4$ is a unit. In contrast, the two middle labels give equal linear forms. Entry by entry in absolute value we have

$$
 |G|\leq\frac14
 \begin{pmatrix}
 1&\rho^2&\rho^2&\rho^2\\
 \rho^2&1&1&\rho^2\\
 \rho^2&1&1&\rho^2\\
 \rho^2&\rho^2&\rho^2&1
 \end{pmatrix}. \tag{7}
$$

For a vector, taking absolute values of its coordinates bounds its Rayleigh quotient for $G$ by that for the nonnegative symmetric comparison matrix. Its largest eigenvalue has a nonnegative symmetric eigenvector, constant on the first/last labels and on the two middle labels: one can take absolute values of any maximizing eigenvector, then average over the two commuting coordinate swaps. On this two-dimensional subspace, the unscaled matrix on the right of (7) is

$$
 M=\begin{pmatrix}1+\rho^2&2\rho^2\\2\rho^2&2\end{pmatrix}.
$$

Put $t=(1+\rho)^2$. The first leading entry of $tI-M$ is $2\rho>0$, and

$$
 \det(tI-M)=2\rho(1-\rho)(2\rho-1)(\rho+1)\geq0,
$$

since $1/2\leq\rho<1$. Hence $tI-M$ is positive semidefinite and $\|G\|_{2\to2}\leq t/4=c^4$. This proves the lemma. $\square$

**Theorem 4.** Suppose the $k$ by $k$ balanced cross matrix $B$ can, by independent permutations of its rows and columns, be written in block upper triangular form with square diagonal blocks $B_{ii}$ of sizes $s_i$, $\sum_i s_i=k$. Suppose each block either has determinant nonzero in $R$ or has size two and a nonzero-entry matching. Then (1) holds for the original $2k$-variable polynomial.

**Proof.** In the Boolean input cube replace the input block $y_i$ by the output block $x_i$, in increasing order of $i$. At stage $i$, the state labels are $x_{<i},y_{\geq i}$; use the matrix $K_{B_{ii}}$ on block $i$ while retaining all other labels, then multiply by the diagonal phase

$$
 e_m\left(\sum_{j>i}x_i^{\mathsf T}B_{ij}y_j\right).
$$

The only nonzero off-diagonal blocks are those above the diagonal, so these phases produce exactly all cross terms. For fixed initial and final Boolean labels the intermediate state labels are uniquely determined; thus the composed matrix is precisely $K_B$, because the product of the scalar normalizations of the blocks is $2^{-k}$. Each diagonal phase is unitary, and the norm of each block map is at most $c^{s_i}$ by Theorem 1 or Lemma 3. Submultiplicativity gives $\|K_B\|_{2\to2}\leq c^k$. Corollary 2 completes the proof. $\square$

The condition is genuinely weaker than requiring a nonsingular whole cross matrix: one can use a diagonal block with all four entries equal to a nonzero coefficient, which has determinant zero, along with arbitrarily many other blocks. It also permits different nonzero diagonal coefficients which are zero divisors at different prime factors of $m$.

For odd $n$, write $f(x)=q(x)+\ell(x)+\beta$ with $q$ homogeneous quadratic, $\ell$ homogeneous linear, and $\beta$ constant, absorbing the square terms into $\beta$ if desired. Add a Boolean variable $x_0$ and put $F(x_0,x)=q(x)+x_0\ell(x)+\beta$. Then

$$
 S(F)=S(f). \tag{8}
$$

Indeed, the $x_0=1$ contribution is $S(f)/2$; when $x_0=-1$ make the substitution $x\mapsto -x$. It leaves $q$ unchanged and reverses $\ell$, and the combined parity factor $x_0(-1)^n$ is $1$. This second contribution is again $S(f)/2$. If $F$ admits the balanced-cut certificate of Corollary 2 or Theorem 4, its $(n+1)/2$-power estimate is exactly (1) for $f$.

One should not infer an extra power of $c$ merely by arbitrarily conditioning an unmatched variable. A useful direct sufficient case is an independent set of extra variables, each adjacent only to one of the two certified parts (and not to the other extras). Integrating each over its sign contributes a factor $i\sin(2\pi L/m)$, with $L$ its affine-linear coefficient on the one part; its magnitude is at most $c$. The extra factors therefore only multiply the corresponding vector in the bilinear-form proof, giving one further power of $c$ per extra variable. This argument includes the case of an isolated unmatched variable.

## 4. Quadratic Fourier image groups

We now estimate a different class by completing the Boolean weight to the full finite ring. For $g(x)=x^{\mathsf T}Ax$ on $R^n$, take $A$ symmetric over $R$. This is no restriction on the cross coefficients of a quadratic polynomial, since $2$ is invertible. Arbitrary diagonal changes of $A$ add only a constant on the Boolean cube.

Let $H=\operatorname{im} A$, a finite additive subgroup of $R^n$. For a fixed order of the coordinates let $H_i$ be its projection onto the first $i$ coordinates, $H_0=\{0\}$, and put

$$
 d_i=\frac{|H_i|}{|H_{i-1}|},\qquad
 d_i\mid m,\qquad \prod_{i=1}^n d_i=|H|. \tag{9}
$$

In fact the kernel of $H_i\longrightarrow H_{i-1}$ is a subgroup of the $i$-th cyclic coordinate of order $d_i$. These factors, including factors $1$, may depend on the coordinate order.

**Theorem 5.** For any linear form $b\cdot x$ over $R$,

$$
 |S(g+b\cdot x)|
 \leq c^n\prod_{i=1}^n
       \frac{1}{\sqrt{d_i}\sin(\pi/(2d_i))}. \tag{10}
$$

In particular, (1) follows whenever the product in (10) is at most $c^{-\lfloor n/2\rfloor}$. Over a prime field $R=\mathbb F_p$, if $A$ has rank $r$, this product equals $(\sqrt p\sin(\pi/(2p)))^{-r}$.

**Proof.** Use the normalized Fourier transform on $R^n$,

$$
 \widehat G(\xi)=m^{-n}\sum_{u\in R^n}e_m(g(u)-\xi\cdot u).
$$

The Fourier inversion formula gives $e_m(g(x))=\sum_\xi\widehat G(\xi)e_m(\xi\cdot x)$. By expanding the squared absolute value, putting the difference of the two summation variables equal to $h$, and summing over the other variable,

$$
\begin{aligned}
 |\widehat G(\xi)|^2
 &= m^{-n}\sum_{h\in\ker A} e_m(g(h)-\xi\cdot h)\\
 &= m^{-n}\sum_{h\in\ker A}e_m(-\xi\cdot h)
 =\begin{cases}|H|^{-1},&\xi\in H,\\0,&\xi\notin H.\end{cases} \tag{11}
\end{aligned}
$$

Here the first equality uses that $2$ is a unit; $g(h)=0$ on the kernel. The annihilator of $\ker A$ is $H$: containment follows from symmetry, and the cardinalities agree by finite character orthogonality and the kernel-image cardinality formula. This proof includes noninvertible matrices over composite moduli.

For an affine linear phase, the signed Boolean sum factors into $i\sin(2\pi t_i/m)$ at its individual coefficients $t_i$. Fourier inversion and (11) therefore give

$$
 |S(g+b\cdot x)|
 \leq |H|^{1/2}\,
    \mathbb E_{\xi\in H}\prod_{i=1}^n
             \left|\sin\frac{2\pi(b_i+\xi_i)}{m}\right|. \tag{12}
$$

The conditional distribution of coordinate $\xi_i$ of a uniform element of $H$, given its preceding coordinates, is uniform on a coset of a subgroup of order $d_i$. We need an explicit estimate on each such cosine-independent average.

For any odd divisor $d$ of $m$, the subgroup of $R$ of size $d$ consists of the multiples of $m/d$. The absolute sine angles over a coset, reduced modulo $\pi$, may be ordered as $\theta+j\pi/d$ for $0\leq j<d$, with $0\leq\theta<\pi/d$. This follows since multiplication by $2$ permutes residues modulo the odd integer $d$. All these angles lie in $[0,\pi)$ and $\theta$ is an integer multiple of $\pi/m$. The finite sine sum evaluates to

$$
 \sum_{j=0}^{d-1}\sin(\theta+j\pi/d)
   =\frac{\cos(\theta-\pi/(2d))}{\sin(\pi/(2d))}.
$$

The midpoint $\pi/(2d)$ is an odd half-integer multiple of $\pi/m$, because $m/d$ is odd. Consequently $\left|\theta-\pi/(2d)\right|\geq\pi/(2m)$, and the conditional mean of the absolute sine is bounded by

$$
 \frac{c}{d\sin(\pi/(2d))}. \tag{13}
$$

This remains true for $d=1$ (the usual one-variable bound). Repeated conditional expectation of the product in (12), beginning with the last coordinate, bounds it by the product of the estimates (13). Use (9) to obtain (10). Over $\mathbb F_p$ each $d_i$ is $1$ or $p$, with exactly $r$ occurrences of $p$. $\square$

One can optimize (10) over the order and the diagonal completion, or use the coarser bound $|H|^{1/2}c^n$. The improvement in (10) is a cosine-grid average, not an assumption that the projected coordinates are independent. In particular it applies to composite cyclic subgroups of different orders.

## 5. Low-image perturbations of forests and dense examples

The same full-ring Fourier computation yields a perturbation estimate independent of the form of the base phase.

**Proposition 6.** Let $f_0$ be a polynomial on the Boolean cube, and suppose $|S(f_0+\ell)|\leq M_0$ for every linear form $\ell$ over $R$. Then, for symmetric $A$,

$$
 |S(f_0+x^{\mathsf T}Ax+\ell)|\leq |\operatorname{im}A|^{1/2}M_0
 \quad\text{for every linear }\ell. \tag{14}
$$

This follows by Fourier inversion, (11), and the triangle inequality: there are $|\operatorname{im}A|$ terms, each of coefficient magnitude $|\operatorname{im}A|^{-1/2}$ and each with only an additional linear shift of $f_0$.

If the interaction graph of a quadratic $f_0$ is a forest, let $u$ be the number of its nontrivial tree components. On each component with $s\geq2$ vertices, use the old bound $c^{s-1}$ for all Boolean Fourier coefficients of the tree phase [1, Lemma 18], in particular for the signed coefficient and for arbitrary linear shifts. On a singleton the signed factor has magnitude at most $c$. Since components factor [1, Remark 19], we may use $M_0=c^{n-u}$. This proves (1) whenever

$$
 |\operatorname{im}A|^{1/2}c^{n-u}\leq c^{\lceil n/2\rceil}. \tag{15}
$$

The invocation of the old tree theorem here is intentional; (14) is a way to allow dense interactions by their full-ring quadratic image rather than the number of newly added individual edges. No new tree estimate is being claimed.

**High-rank complete graph example.** Take $m\geq5$ odd, let $J$ be the all-ones $n$ by $n$ matrix, and let $T$ be the symmetric adjacency matrix of an $n$-vertex path, with zero diagonal and entries $1$ immediately above and below the diagonal. Let

$$
 f(x)=x^{\mathsf T}(J+T)x+\ell(x).
$$

The cross coefficients of $f$ are $4$ on path edges and $2$ on all other pairs. They are nonzero modulo $m$, so the interaction graph is complete. The base quadratic $x^{\mathsf T}Tx$ is a tree phase for $n\geq2$, and $\operatorname{im}J=\{t\mathbf 1:t\in R\}$ has cardinality $m$. Thus (14) gives $|S(f)|\leq\sqrt m\,c^{n-1}$, at most the conjectured bound whenever

$$
 \lfloor n/2\rfloor-1\ \geq\
       \frac{\log m}{2\log(1/c)}. \tag{16}
$$

For each fixed odd $m$ this holds for all sufficiently large $n$ and for every linear $\ell$.

Moreover, over any prime divisor $p$ of $m$, every symmetric diagonal completion $A'$ of the off-diagonal entries of $J+T$ has rank at least $n-2$. To see this, $A'-J$ is tridiagonal with its super- and sub-diagonal entries all equal to $1$, and arbitrary diagonal. A kernel vector is determined by its first coordinate: the first row determines the second, and each subsequent row determines the next. Thus $\operatorname{rank}(A'-J)\geq n-1$, whence $\operatorname{rank}(A')\geq n-2$ because $J$ has rank one. The same off-diagonal matrix is forced when completing the quadratic cross coefficients, as $2$ is a unit. This is a family for (15) with arbitrarily high overall completion rank, not a low-rank family disguised by a particular diagonal choice. Its edge deletion number to a forest is $\binom{n}{2}-(n-1)$.

For a more general base forest with many nontrivial edges, (15) permits a growing image group. For example, over a fixed prime $p$ and a spanning tree, it permits any symmetric perturbation of rank at most

$$
 \frac{2(\lfloor n/2\rfloor-1)\log(1/c)}{\log p}
$$

by (11), rounded down. Neither the perturbation's support nor its individual coefficients are otherwise restricted.

A separate, elementary conditioning corollary explains another class. Delete a set $D$ of $d$ vertices so that the remaining components all have at most ten vertices. Suppose the number $o$ of odd-order components is at least $d$. Condition on the variables in $D$ and note that the component polynomials only acquire linear shifts and constants. Apply [1, Theorem 1(ii)] to each and multiply; their exponents sum to $(n-d+o)/2\geq n/2$, which is an integer, hence at least $\lceil n/2\rceil$. Averaging over the conditioned signs cannot increase the bound. In particular, a clique of $k$ hubs joined to every vertex of $k$ vertex-disjoint triangles, with all indicated coefficients arbitrary nonzero residues, has $n=4k$, $d=o=k$, and satisfies (1). The independence number is $k$ for $k\geq1$, and the number of edges is quadratic in $k$; a large independent-set argument alone need not apply. This is a corollary of old small-component estimates, not a new general conditioning technique.

## 6. Checks, limitations, and references

The companion program `verify.py` uses only integer arithmetic in the Python standard library. It checks Boolean-fiber bounds for all two-by-two matrices over several small odd rings (including zero-divisor nonzero determinants), the zero and nonzero patterns used in the two-by-two comparison, and selected higher rectangular minors. In a cyclic group algebra it verifies the exact Gram product identity and the block composition phase normalization on finite examples. It verifies the exact squared Fourier coefficients by cyclotomic polynomial remainders in several finite rings and dimensions, as well as the arithmetic of the projected subgroup orders. Further checks give the finite sine-sum identity through root-of-unity polynomial arithmetic, the midpoint separation, odd homogenization at the level of signed exponent histograms, the determinant comparison polynomial, and small prime-field examples of the claimed diagonal-completion rank.

These finite checks are illustrations and implementation checks only; the unbounded results are the proofs above. In particular, a general cut need not have a large nonzero minor or a suitable block decomposition, and a general quadratic polynomial need not satisfy the image-group or perturbation criterion. The sharp bound for arbitrary quadratic polynomials remains outside this note's scope. The exact sharp-cut, composite-minor and image-group criteria above have not been identified in the checked literature; no absolute priority or external peer-review claim is made.

[1] E. Dueñez, S. J. Miller, A. Roy and H. Straubing, *Incomplete quadratic exponential sums in several variables*, Journal of Number Theory 116(1) (2006), 168–199. [DOI](https://doi.org/10.1016/j.jnt.2005.04.005); [arXiv:math/0412063v3](https://arxiv.org/abs/math/0412063v3), especially (2.1), Conjecture 5 (2.10), Theorem 1, Lemma 18, Remark 19, §5.2 and §6.

[2] F. Green, *The correlation between parity and quadratic polynomials mod 3*, Journal of Computer and System Sciences 69(1) (2004), 28–44. [Author's institutional record](https://commons.clarku.edu/faculty_computer_sciences/60/).

[3] F. Green and A. Roy, *Uniqueness of optimal mod 3 polynomials for parity*, Journal of Number Theory 130(4) (2010), 961–975. [DOI](https://doi.org/10.1016/j.jnt.2009.08.016).

[4] J. Bourgain, *Estimation of certain exponential sums arising in complexity theory*, Comptes Rendus Mathématique 340(9) (2005), 627–631. [DOI](https://doi.org/10.1016/j.crma.2005.03.008).

[5] F. Green, A. Roy and H. Straubing, *Bounds on an exponential sum arising in Boolean circuit complexity*, Comptes Rendus Mathématique 341(5) (2005). [DOI](https://doi.org/10.1016/j.crma.2005.07.011).

[6] A. Gál and V. Trifonov, *On the correlation between parity and modular polynomials*, MFCS 2006, LNCS 4162, 387–398, especially Theorems 2–3. [Author manuscript](https://www.ias.edu/sites/default/files/math/csdm/06-07/agal_on_the_correlation_between_parity_and_modular_polynomials.pdf).

[7] F. Green, D. Kreymer and E. Viola, *Block-symmetric polynomials correlate with parity better than symmetric*, Computational Complexity 26 (2017). [DOI](https://doi.org/10.1007/s00037-017-0153-3).

[8] E. Chattopadhyay, P. Hatami, C. H. Lee, S. Lovett, A. Tal and E. Viola, *Exponential correlation bounds for polynomials*, [arXiv:2609.28839v2](https://arxiv.org/abs/2609.28839v2), 11 October 2026.

[9] X. Li, *More on correlation bounds for polynomials*, [arXiv:2612.35847](https://arxiv.org/abs/2612.35847), 21 December 2026.
