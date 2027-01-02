---
title: "Two mixed-bidegree sectors of Fröberg's conjecture on P1 × P1"
date: "2027-01-02"
---

# 1. Statement and scope

Let $k$ be an infinite field and let $S=k[x_0,x_1,y_0,y_1]$ with the bigrading $\deg x_\nu=(1,0)$, $\deg y_\nu=(0,1)$. Fix a finite list of positive bidegrees $(d_a,e_a)$, meaning $d_a,e_a\ge1$. Generic forms of these bidegrees are taken in the sense of Fröberg [1, Theorem 2]: a nonempty Zariski-open set of tuples with termwise minimal Hilbert function. Write $I=(f_1,\ldots,f_r)$ and $H(i,j)=\dim_k(S/I)_{i,j}$ for that generic function.

Fröberg [1, Conjecture 6] predicts that the generic Hilbert series is the rectangular positive truncation of

$$
P(u,v)=\frac{\prod_{a=1}^r(1-u^{d_a}v^{e_a})}{(1-u)^2(1-v)^2}.
$$

In detail, if $p_{ij}=[u^iv^j]P$, the conjectured coefficient at $(i,j)$ equals $p_{ij}$ if $p_{hl}>0$ for every $0\le h\le i,\ 0\le l\le j$, and equals zero otherwise. This is not mere coefficientwise truncation; a nonpositive coefficient kills its entire northeast rectangle.

We prove two sectors, with no restriction on the characteristic of the infinite base field.

**Theorem A (one bilinear generator).** If one generator has bidegree $(1,1)$ and all other generators have arbitrary positive bidegrees, then Conjecture 6 holds. More explicitly, delete one $(1,1)$ generator from the degree list, denote the remaining index set by $J$, and put $n=i+j$. Then

$$
H(i,j)=\max\left(0,\ n+1-
 \sum_{\substack{a\in J\\ d_a\le i,\ e_a\le j}}
 (n-d_a-e_a+1)\right).
\tag{1}
$$

**Theorem B (a mixed threshold).** Fix $e\ge1$. Suppose there are $r_0\ge1$ generators of bidegree $(1,e)$ and $s\ge0$ of bidegree $(1,e+1)$; every other generator has positive first degree and second degree at least $e+1$. Count all generators of the two indicated bidegrees in $r_0$ and $s$. If

$$
2r_0+s\ge 2(e+2),
\tag{2}
$$

then Conjecture 6 holds. In this case the generic function is

$$
H(i,j)=
\begin{cases}
(i+1)(j+1)&\text{if }i=0\text{ or }j<e,\\
\max(0,(i+1)(e+1)-r_0i)&\text{if }i\ge1,\ j=e,\\
0&\text{if }i\ge1,\ j\ge e+1 .
\end{cases}
\tag{3}
$$

In particular, the uniform $(1,e)$ case holds for all $r_0\ge e+2$. The statements also give their counterparts under interchange of the two gradings. These are sufficient sectors of the conjecture, not a proof for the remaining arbitrary degree lists.

# 2. Generic ranks and the diagonal quotient

For a fixed bidegree, the multiplication map from the direct sum of the generator multiplier spaces to the corresponding component of $S$ has entries polynomial in the generator coefficients. Its maximal rank is attained on a nonempty Zariski-open set: any specialization showing a particular minor nonzero gives the same rank lower bound on an open set. In the proofs below we exhibit such specializations and accompanying rank upper bounds.

We use [1, Theorem 2] for simultaneous genericity across the bidegrees. Indeed, its nonempty open set of termwise minimal Hilbert functions intersects each nonempty rank-open set used for a given bidegree. The coefficient parameter space is affine and irreducible, and the field is infinite, so these intersections have $k$-points. Thus identifying the minimum separately in each bidegree determines the generic Hilbert function of the same fixed degree list. This use of Theorem 2 is independent of the different lower-bound argument in [1, Theorem 5].

## 2.1. Binary multiplication

We record a simple form of the classical two-variable generic rank calculation. Let $T=k[z_0,z_1]$ with its ordinary grading. Given independent generic binary forms $g_a$ of degrees $t_a$, the image of

$$
\bigoplus_{t_a\le n} T_{n-t_a}\longrightarrow T_n,\qquad
(h_a)_a\longmapsto\sum_a g_ah_a
$$

has dimension

$$
\min\left(n+1,\ \sum_{t_a\le n}(n-t_a+1)\right).
\tag{4}
$$

The two quantities inside the minimum are upper bounds for the rank. For the reverse inequality at a specialization, index the degree-$n$ monomials by the exponent of $z_1$, from $0$ to $n$. A generator $z_0^{t_a-b}z_1^b$ supplies the consecutive interval of length $L_a=n-t_a+1$ starting at $b$, where $0\le b\le t_a=n+1-L_a$. If $\sum L_a\le n+1$, place these intervals without overlap from left to right. Otherwise, as long as the initial segment covered has length $c$, place the next interval at $\min(c,n+1-L_a)$. It leaves no gap and extends the covered length to $\min(n+1,c+L_a)$. This covers every monomial once the sum of lengths reaches $n+1$. Rank openness proves (4), including in positive characteristic. This is an elementary specialization proof of the needed binary version of the classical generic Hilbert function [4].

## 2.2. The bilinear equation

A generic form $f$ of degree $(1,1)$ has a nonsingular $2$ by $2$ coefficient matrix. Changing the two pairs of variables separately by invertible linear maps puts it in the form

$$
f=x_0y_1-x_1y_0.
$$

Send $x_\nu$ and $y_\nu$ to $z_\nu$. The resulting map from $S_{i,j}$ onto $T_{i+j}$ is surjective: each degree-$i+j$ monomial can be split into a degree-$i$ part and a degree-$j$ part. The kernel contains $fS_{i-1,j-1}$, with the convention that a component with a negative index is zero. Since multiplication by the nonzero $f$ is injective and

$$
(i+1)(j+1)-ij=i+j+1,
$$

the induced component maps

$$
(S/(f))_{i,j}\ \cong\ T_{i+j}
\tag{5}
$$

are vector space isomorphisms, and they respect multiplication across components. This is the usual diagonal quotient in the product of two projective lines.

The other generators, of any positive bidegrees, restrict independently onto arbitrary binary forms of degrees $t_a=d_a+e_a$. For the component $(i,j)$ only the active indices $d_a\le i,\ e_a\le j$ matter. By (5), their multiplier spaces map onto the full binary spaces $T_{n-t_a}$. Thus (4) gives (1), with the rank upper bound valid for any tuple with nondegenerate $f$. Each monomial specialization used for the lower bound lifts to the prescribed bidegree by the same splitting of exponents. Consequently the required rank opens are nonempty. Together with Theorem 2 of [1], this proves the asserted generic dimension formula.

# 3. The rectangular truncation in Theorem A

After factoring out the bilinear generator, the untruncated rational series is $\prod_{a\in J}(1-u^{d_a}v^{e_a})$ times

$$
\frac{1-uv}{(1-u)^2(1-v)^2}.
$$

The latter series has coefficient $h_0(i,j)=i+j+1$ for nonnegative indices and zero otherwise. Therefore the raw coefficient is

$$
p_{ij}=\sum_{K\subseteq J}(-1)^{|K|}
 h_0\left(i-\sum_{a\in K}d_a,\ j-\sum_{a\in K}e_a\right).
\tag{6}
$$

Say a pair of distinct indices $a,b$ fits in a cell if $d_a+d_b\le i$ and $e_a+e_b\le j$. If a pair fits, the two active summands in (1) have sum at least $n+2$, because $t_a+t_b\le n$. Hence a cell with $H(i,j)>0$ has no fitting pair, and every term of (6) with $|K|\ge2$ vanishes. At such a cell $p_{ij}=H(i,j)>0$.

In a quotient by a bihomogeneous ideal in this standard bigraded polynomial ring, a zero component implies all northeast components are zero: products of that component with the two sets of variables span those components. Thus when $H(i,j)>0$, every cell in its lower-left rectangle also has positive $H$, and by the preceding paragraph every raw coefficient there equals the positive Hilbert dimension. The predicted truncation retains $p_{ij}=H(i,j)$.

If $H(i,j)=0$, choose a coordinatewise minimal zero cell $(i',j')$ in its lower-left rectangle. If a pair $a,b$ fits there, consider

$$
(i'',j'')=(d_a+d_b-1,\ e_a+e_b).
$$

All first degrees are positive, so both indices are still active at this cell, and $(i'',j'')$ is strictly below $(i',j')$ in the first coordinate and no larger in the second. Its total degree $n''=t_a+t_b-1$ yields

$$
(n''-t_a+1)+(n''-t_b+1)=n''+1 .
$$

Equation (1) then gives a zero Hilbert component at $(i'',j'')$, contradicting minimality. There is no fitting pair at the minimal zero. Equation (6) thus consists only of the ambient term and the individual subtractions, and by (1) this raw coefficient is nonpositive. The truncation kills the whole northeast rectangle, in particular $(i,j)$. This proves Theorem A with precisely the strict rectangular definition.

# 4. The mixed threshold theorem

We prove (3) by rank calculations. No generator affects $i=0$ or $j<e$. In degree $(i,e)$ with $i\ge1$, only forms of bidegree $(1,e)$ contribute, with multipliers of bidegree $(i-1,0)$. Put $q=e+1$ and $R=k[x_0,x_1]$. In the monomial basis of the binary degree-$e$ forms in $y$, this multiplication map is the map of degree-$i$ components associated to a $q$ by $r_0$ matrix with linear entries in $x_0,x_1$:

$$
R_{i-1}^{\,r_0}\longrightarrow R_i^{\,q}.
\tag{7}
$$

Its rank is at most the lesser of the source and target dimensions. We exhibit a specialization attaining this bound.

## 4.1. The pencil at second degree e

If $r_0\le q$, put $x_0$ in $r_0$ distinct rows, one in each column, and put zero elsewhere. The map (7) is injective for every $i\ge1$.

Otherwise let $d=r_0-q>0$. Choose $d$ nonnegative integers $n_1,\ldots,n_d$ whose sum is $q$ and which differ by at most one. Take the direct sum of rectangular blocks of sizes $n_t$ by $n_t+1$. For $n_t\ge1$, the block is the matrix with $x_0$ on the diagonal and $x_1$ immediately to its right. Its kernel in the free module over $R$ is generated by

$$
(x_1^{n_t},-x_0x_1^{n_t-1},\ldots,(-x_0)^{n_t})^{\mathsf T}.
\tag{8}
$$

Indeed the row equations $x_0v_j+x_1v_{j+1}=0$, together with coprimality of $x_0,x_1$, force this form times a polynomial: over the fraction field the kernel is one-dimensional, and a rational multiplier taking (8) to a polynomial vector has no nonunit denominator because its end entries are coprime. The zero-row, one-column block for $n_t=0$ is interpreted as a free kernel generated by $1$.

In homogeneous degree $i-1$ the block's kernel dimension is $\max(0,i-n_t)$. Subtracting its rank from the target dimension $n_t(i+1)$ gives $\max(0,n_t-i)$. Because the $n_t$ differ by at most one and $i$ is an integer, either all $n_t-i$ are nonnegative or all are nonpositive, possibly with zeros in either case. The total target quotient dimension is therefore

$$
\sum_{t=1}^d\max(0,n_t-i)=\max(0,q-di).
\tag{9}
$$

This is exactly the dimension lower bound from the source and target in (7), since $q(i+1)-r_0i=q-di$. All matrix entries are attainable by choosing the coefficients of the $(1,e)$ forms. Rank openness proves the middle line of (3). The balanced rectangular blocks are the classical construction for generic matrix pencils and balanced minimal indices; see [5]. We give the direct calculation to specify the homogeneous component rank used here.

## 4.2. The first zero rectangle above this strip

It suffices to make the degree $(1,e+1)$ component vanish. We first present $e+2$ forms of bidegree $(1,e)$ for which the $2(e+2)$ multiples by $y_0$ and $y_1$ are a basis of $S_{1,e+1}$. In particular these multiples are linearly independent for every subset of the listed forms.

When $e=2t$ is even, use the monomial forms

$$
x_\nu y_0^{e-a}y_1^a,\qquad
\nu\in\{0,1\},\quad a=0,2,\ldots,e.
\tag{10}
$$

For each $\nu$, multiplication by $y_0$ and $y_1$ covers the distinct exponents $a,a+1$ of $y_1$, hence all $0,\ldots,e+1$. There are $e+2$ generators in (10).

When $e=2t+1$ is odd, use the forms

$$
\begin{split}
&x_0 y_0^{e-a}y_1^a,\qquad a=0,2,\ldots,e-1,\\
&x_1 y_0^{e-a}y_1^a,\qquad a=1,3,\ldots,e,\\
&x_0y_1^e+x_1y_0^e .
\end{split}
\tag{11}
$$

The first two lines, after multiplication by $y_0,y_1$, give distinct monomials, missing exactly $x_0y_1^{e+1}$ and $x_1y_0^{e+1}$. The two multiples of the last form supply precisely these two missing basis directions modulo the preceding monomials. This again gives $e+2$ generators and an independent basis of their multiples, in every characteristic.

Select any $\min(r_0,e+2)$ of the displayed forms, and if necessary take the remaining $(1,e)$ forms zero in the specialization. Their multiples span a space of dimension $2\min(r_0,e+2)$. By (2), the $s$ forms of bidegree $(1,e+1)$ can be selected to span a complement: such forms are arbitrary elements of $S_{1,e+1}$. All other generators may be set zero in this specialization. This exhibits a full-rank multiplication map at $(1,e+1)$, so the generic component there is zero. All northeast components vanish as well. The rank-open sets for (7) and this component need not be realized by the same specializations; the generic minimality in [1, Theorem 2] supplies both conclusions. This completes the dimension calculation (3).

## 4.3. Comparing to the conjectured truncation

For $i=0$ or $j<e$ all raw coefficients are the positive ambient coefficients. At $j=e$ the raw coefficient is

$$
p_{i,e}=(i+1)(e+1)-r_0i .
\tag{12}
$$

No product of two generators contributes there, because each second degree is at least $e\ge1$. The right side starts positive at $i=0$, and is either always positive or becomes nonpositive monotonically as $i$ increases. Its truncation on this strip is exactly the middle line of (3). At $(1,e+1)$, only the two stipulated generator types contribute and no pair fits because each first degree is positive. Thus

$$
p_{1,e+1}=2(e+2)-2r_0-s\le0 .
\tag{13}
$$

The truncation is consequently zero throughout its northeast rectangle, exactly as in (3). This proves Theorem B. The same argument after exchanging $x$ and $y$ proves its interchanged version.

# 5. Prior results and verification scope

The present statements concern only the specified sectors of the original conjecture. The conjecture appeared as Conjecture 8 in the earlier survey of Fröberg and Lundqvist [2, §6, p. 426], with the same rectangular strict-positivity definition. That survey reports computer checks for uniform small positive bidegrees and mixtures of total degree three. Fröberg [1] treats complete intersections, uniform $(1,1)$, $(1,2)$ and $(2,2)$ cases, and mixtures of $(1,1)$ and $(1,2)$ (also exchanging the factors); these old cases are not presented as new. Theorem A permits arbitrary second and first degrees of the other generators, for example a bilinear generator and a list of degrees $(d_a,e_a)$ with both coordinates unbounded. Theorem B for $e\ge4$ permits arbitrary sufficiently many uniform generators or the displayed mixed threshold, and arbitrary extra generators as specified. These sectors include unbounded cases beyond the cited finite tests.

Botbol, Dickenstein and Schenck [3, Conjectures 2.10 and 2.14, Proposition 2.17, Remark 2.18] analyze three generators of a common bidegree, with maximal-rank reformulations and known regions, and their Section 3 treats $(1,n)$ syzygies. Our proof uses the elementary quotient-binary calculation and the explicit balanced pencils instead of assuming a general maximal-rank statement for all degree lists. The binary Hilbert function and balanced minimal-index ingredients themselves are classical [4,5]; the diagonal identification is also standard (see the broader diagonal-ideal context [6]). The later survey [7, §4.2] discusses the general bigraded and multigraded conjectures and their computational evidence.

A formal-paper status README [8], consulted for metadata only, explicitly leaves Conjecture 6 generally open and flags a problem in the deduction of Theorem 5 of [1] from its preceding lemmas. We do not rely on that deduction; the rank upper and lower bounds and the truncation comparisons are proved above. The separate higher-product counterexample noted there is not a counterexample to the present two-factor statements.

Targeted literature searches did not identify a previous explicit theorem with the two exact sufficient hypotheses above. This is a bounded priority check, not a claim of absolute first discovery. In particular, no novelty is claimed for the classical binary rank computation or the balanced pencil construction. No result is asserted here for arbitrary positive degree lists outside Theorems A and B and their interchanged versions.

The accompanying standard-library Python program independently constructs coefficient multiplication matrices, computes their ranks by exact finite-field row reduction, and compares the finite rectangular truncations with the stated formulas. It tests diagonal-quotient specializations and the separate strip and zero-component witnesses, including characteristic two. The finite calculations illustrate the proofs; they are not a substitute for the generic-rank arguments over arbitrary infinite fields.

# References

[1] R. Fröberg, *Hilbert Series of Generic Ideals in Products of Projective Spaces*, Experimental Mathematics 31 (2022), 1370–1372, DOI [10.1080/10586458.2021.1925999](https://doi.org/10.1080/10586458.2021.1925999); [arXiv:2102.11516v1](https://arxiv.org/pdf/2102.11516v1), especially Theorem 2 and Conjecture 6.

[2] R. Fröberg and S. Lundqvist, *Questions and conjectures on extremal Hilbert series*, Revista de la Unión Matemática Argentina 59 (2018), 415–429, DOI [10.33044/revuma.v59n2a10](https://doi.org/10.33044/revuma.v59n2a10); [journal PDF](https://inmabb.criba.edu.ar/revuma/pdf/v59n2/v59n2a10.pdf), §6, Conjecture 8.

[3] N. Botbol, A. Dickenstein and H. Schenck, *The Simplest Minimal Free Resolutions in P1 × P1*, in *Commutative Algebra*, Springer (2021), 113–145, DOI [10.1007/978-3-030-89694-2_3](https://doi.org/10.1007/978-3-030-89694-2_3); [arXiv:2011.02974v1](https://arxiv.org/pdf/2011.02974v1).

[4] R. Fröberg, *An inequality for Hilbert series of graded algebras*, Mathematica Scandinavica 56 (1985), 117–144, DOI [10.7146/math.scand.a-12092](https://doi.org/10.7146/math.scand.a-12092).

[5] P. Van Dooren and F. M. Dopico, *Robustness and perturbations of minimal bases*, Linear Algebra and its Applications 542 (2018), 246–281, DOI [10.1016/j.laa.2017.05.011](https://doi.org/10.1016/j.laa.2017.05.011); [arXiv:1612.03793](https://arxiv.org/abs/1612.03793), §§4–5.

[6] D. Cartwright and B. Sturmfels, *The Hilbert scheme of the diagonal in a product of projective spaces*, International Mathematics Research Notices (2010), 1741–1771, DOI [10.1093/imrn/rnp201](https://doi.org/10.1093/imrn/rnp201).

[7] J. McCullough, J. Migliore, S. Murai, U. Nagel and I. Peeva, *Hilbert Functions* (2025), [author-hosted survey](https://faculty.sites.iastate.edu/jmccullo/files/inline-files/HilbFunctions.pdf), §4.2.

[8] Google DeepMind, *formal-papers-2021*, [pinned status README for arXiv:2102.11516](https://github.com/google-deepmind/formal-papers-2021/blob/44d59df0aa601f2129f6a1eab8d44caedfddbccc/arxiv/2102.11516/README.md), status/erratum metadata, consulted January 2, 2027.
