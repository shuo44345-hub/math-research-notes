---
title: "Eventual periodicity of lattice tetrahedron multi-width counts"
subtitle: "Hamm's width-two formulas for second widths two through ten"
date: "2 January 2027"
---

## Abstract

For any fixed positive first two widths, the number of affine-unimodular classes of full-dimensional lattice tetrahedra is eventually periodic in the third width. The proof works with the lattice of vertex evaluations, an intrinsic rank-two sublattice, a finite set of deficits from an extremal height, and a finite stabilizer action. Both an onset and a period follow from an exact finite calculation. Applied to first width two and second widths from two through ten, this calculation, together with Hamm's previously published small-width catalog, establishes the corresponding portion of Conjecture 5.3 for every third width, without a bound on it. It does not establish the conjecture for larger second widths or the stronger general assertions of Conjecture 5.4.

## 1. Setting and statements

The width of a lattice tetrahedron $T$ in an integral covector direction $u$ is the maximum minus the minimum of $u$ on $T$. Hamm's multi-width [1, Definition 2.1] is the lexicographic minimum of width triples over three linearly independent integral covectors; these are not required to form an integral basis. By [1, Lemma 2.2], the widths are the successive minima of the polar body $(T-T)^*$.

Let $N(w_1,w_2,W)$ count tetrahedra with multi-width $(w_1,w_2,W)$ up to affine equivalence, meaning linear part in $\mathrm{GL}_3(\mathbb Z)$ and integral translation. Tetrahedra are full-dimensional and their vertices are unordered.

**Theorem 1.** For every fixed pair of positive integers $w_1\leq w_2$, the function $W\mapsto N(w_1,w_2,W)$ is eventually periodic. An onset and a period are computable from finite sets determined by the fixed pair. No universal parity period is claimed.

**Theorem 2.** Hamm's Conjecture 5.3 [1, Section 5] holds for every $2\leq k\leq10$ and every integer $W\geq k$, with first width 2 and second width $k$. Explicitly,

$$
N(2,2,2)=17,\qquad N(2,2,W)=
\begin{cases}47& W>2\text{ even},\\45& W>2\text{ odd}.\end{cases}
$$

For $3\leq k\leq10$ and $W>k$,

$$
N(2,k,W)=\frac{81k^2-18k+c(k,W)}4,
$$

where $c(k,W)=76,56,37,25$ when the parities are (even, even), (even, odd), (odd, even), (odd, odd), respectively. The diagonal for $3\leq k\leq10$ is

$$
N(2,k,k)=
\begin{cases}
(81k^2-22k+80)/8&k\text{ even},\\
(81k^2-20k+27)/8&k\text{ odd}.
\end{cases}
$$

The cases with $k\leq W\leq k+2$ are already in Hamm's Table 2, which gives the finite data $w_2\leq10$ and $w_3\leq12$ and whose associated catalog is [2]. We use those old results for the small widths, including the diagonal. Our contribution is the extension to unbounded $W$ for the nine choices of $k$, and general eventual periodicity. The width-one classification was already [1, Theorem 1.4]. Hamm's later thesis [3, Conjectures 4.4.3–4.4.4] repeats the conjectures. The more general Conjecture 5.4 of [1] additionally proposes a piecewise quasi-polynomial in all three widths and at most three values for fixed first two widths, determined by parity and equality with the second width. Theorem 1 is a weaker general assertion in that direction.

## 2. Vertex evaluations

Put $A=\mathbb Z^4/\mathbb Z(1,1,1,1)$, identified with $\mathbb Z^3$ by subtracting the first coordinate. On $A_{\mathbb R}$ use the spread norm, for the representative $(0,z_1,z_2,z_3)$,

$$
\|z\|=\max(0,z_1,z_2,z_3)-\min(0,z_1,z_2,z_3).
$$

It is a norm, being the maximum of the absolute differences of the four coordinates. Permutations of the four coordinates preserve it and act integrally on $A$.

Order the vertices $v_0,v_1,v_2,v_3$ of a tetrahedron. Its covector evaluation map is

$$
u\longmapsto (u\cdot(v_1-v_0),u\cdot(v_2-v_0),u\cdot(v_3-v_0)).
$$

It is injective, with image a full-rank sublattice $L$ of $A$. Conversely, take the rows of any basis matrix of such $L$ as the evaluations of the three coordinate covectors. Its columns together with the origin form a full-dimensional lattice tetrahedron. Replacing the basis acts by a unimodular matrix on the left, and translation accommodates any initial vertex. This gives exactly affine-unimodular equivalence for ordered vertices. Removing their order is exactly the action of the group $S_4$ on $A$. The classes in question therefore correspond bijectively to $S_4$-orbits of full-rank sublattices of $A$.

The width of each integral covector is the spread of its evaluation, because linear forms attain their extrema on vertices. Linear independence is preserved by evaluation. Thus the three widths are exactly the three successive minima of $L$ for this norm.

## 3. The intrinsic rank-two lattice and third generator

Fix $w_1,w_2$, and write $s=w_1+w_2$ and $C=s/2$. Suppose that the third minimum is $W>s$. The span of the elements of $L$ of norm at most $w_2$ is intrinsic and has dimension exactly two. Indeed there are two independent such elements, but no third. Let $M$ be the intersection of $L$ with that plane; its first two minima are $w_1,w_2$.

Every rank-two lattice $M$ with these successive minima has a basis $a,b$ with norms $w_1,w_2$. Here is the lattice-point argument underlying [1, Proposition 2.3]. Take a shortest nonzero $a$; it is primitive in $M$, as dividing it would otherwise yield a shorter vector. Choose an independent $b$ of norm $w_2$. If the subgroup they generate has index greater than one in $M$, Pick's theorem in the plane lattice $M$ shows that the triangle with vertices $0,a,b$ contains another lattice point: a triangle with only its three vertices as lattice points has normalized area $1/2$ in this lattice. The additional point is not on $[0,a]$ by primitivity. It has norm at most $w_2$ by convexity, and at least $w_2$ because it is independent of $a$. Its coefficient along $b$ is strictly between 0 and 1 (the coefficient 1 occurs only at $b$). Replacing $b$ by this point strictly decreases the positive integral index. Repetition gives a basis. This includes the case $w_1=w_2$.

Consequently there are only finitely many lattices $M$ to consider for the given pair: enumerate pairs of independent integral vectors of the two specified norms, retain those generating a lattice having the specified minima, and pass to their orbits under $S_4$.

For a representative $M$ choose a primitive integral form $\ell$ on $A$ annihilating its real span, with either choice of sign. Put

$$
Q=A/M,\qquad h(z+M)=\ell(z).
$$

The homomorphism $h:Q\to\mathbb Z$ is onto, and its kernel $F$ is finite since $M$ has finite index in the integral lattice of its plane. This kernel is the torsion subgroup of $Q$, and all height fibers are finite. For $g\in Q$ let

$$
\mu(g)=\min\{\|z\|:z\in A,\ z+M=g\}.
$$

The minimum is attained and integral. Whenever $M$ is intrinsic to a rank-three lattice $L$, the quotient $L/M$ is infinite cyclic: its image under $h$ is a nonzero subgroup of $\mathbb Z$, and $h$ is injective there since $L\cap\ker\ell=M$. Thus $L/M$ has a unique generator $g$ of positive height. Conversely such a $g$ defines a rank-three lattice as the preimage of $\mathbb Zg$ in $A$, and its intersection with $\ker\ell$ is exactly $M$.

**Lemma 3.** For $W>s$, the lattices with intrinsic rank-two lattice $M$ and third width $W$ correspond exactly to the positive-height generators $g$ satisfying $\mu(g)=W$.

For the key estimate, let $z$ be an integral representative of $rg$, where $r\geq2$ (negate $z$ if needed). If $v$ is any representative of $g$, then $z-rv\in M$, and $z/r=v+(i/r)a+(j/r)b$ for integers $i,j$. Round $i/r,j/r$ to nearest integers. The resulting representative of $g$ has norm at most

$$
\frac{\|z\|}{r}+\frac{\|a\|+\|b\|}2
=\frac{\|z\|}{r}+C. \tag{1}
$$

If $\mu(g)=W>s$, no multiple with absolute multiplier at least two can have a representative of norm at most $W$, because the right side of (1) would be strictly less than $W$. Thus the least width outside the plane is $W$, the first two minima are those of $M$, and the intrinsic plane is the required one. Conversely, in a lattice with third width $W>s$, a vector attaining that minimum is outside the plane and represents a nonzero multiple of $g$. A multiple of absolute multiplier at least two would contradict the minimal width outside the plane by (1). Hence $\mu(g)=W$, proving the lemma.

Let $G_M$ be the stabilizer of $M$ in $S_4$. Each $\sigma\in G_M$ induces an automorphism of $Q$ and $h\circ\sigma=\varepsilon_\sigma h$ with $\varepsilon_\sigma\in\{-1,1\}$, by primitivity of the integral normal. The maps $\rho_\sigma=\varepsilon_\sigma\sigma$ on $Q$ form a group action because the signs multiply; they preserve height and $\mu$. The sign adjustment does not alter the generated subgroup of $Q$. Lemma 3 and the intrinsic nature of the rank-two lattice show that the contribution of $M$ to the count is exactly the number of orbits under this group action on

$$
\{g\in Q:h(g)>0,\ \mu(g)=W\}. \tag{2}
$$

## 4. A stabilizing finite set of deficits

Let $B_W$ be the image in $Q$ of the integral four-tuples in $[0,W]^4$, where tuples are first taken modulo the common constant to give an element of $A$. Every representative of norm at most $W$ can be shifted by such an integral constant to lie in the box, so

$$
B_W=\{g:\mu(g)\leq W\}.
$$

Each integral four-tuple in that box is a sum of $W$ four-tuples whose entries are 0 or 1, by summing coordinate by coordinate. The converse is immediate. Hence $B_W$ is the $W$-fold Minkowski sum of $B_1$, and $B_0=\{0\}$. The binary box maps to 15 distinct vectors in $A$, including 0.

Choose a maximum-height element $g_0\in B_1$ and set $S=h(g_0)>0$. Positivity follows since the binary-box image in $A$ is symmetric and spans, and the form is nonzero. Thus $h(g)\leq SW$ for $g\in B_W$. Choose an integral representative $v_0$ of $g_0$ with norm at most 1.

For any $g\in Q$ of positive height $m=h(g)$, choose an integral representative $z$. The real vector $(m/S)v_0$ has the same height as $z$, so the difference is a real linear combination of $a,b$. Round the two coefficients to nearest integers and subtract the rounded multiples from $z$. The resulting integral representative of $g$ satisfies

$$
\mu(g)\leq \frac{m}{S}+C. \tag{3}
$$

In particular, if $\mu(g)=W$ its integral deficit $j=SW-h(g)$ satisfies

$$
0\leq j\leq J:=\lfloor SC\rfloor. \tag{4}
$$

Only the finitely many height fibers $0,\ldots,J$ in $Q$ are required, independently of $W$.

Define $D_1=g_0-B_1$ (it includes 0), and for $W\geq0$ put

$$
E_W=(Wg_0-B_W)\cap\{d\in Q:0\leq h(d)\leq J\}.
$$

Every element of $D_1$ has nonnegative height. Since the full deficit set is its $W$-fold Minkowski sum, truncation at height $J$ gives the exact recurrence

$$
E_0=\{0\},\qquad
E_{W+1}=(E_W+D_1)\cap\{d:0\leq h(d)\leq J\}. \tag{5}
$$

The sets are nested since $0\in D_1$. The height strip is finite; eventually two successive sets are equal, and determinism of (5) implies that this first equality persists forever. Let $m_M$ be the first index with $E_{m_M}=E_{m_M+1}$, and set $E=E_{m_M}$. In particular this is a terminating finite computation, rather than extrapolation from a list of initial tetrahedron counts.

For every $W>s$ with $W-1\geq m_M$, the shell (2) corresponds bijectively to the fixed finite set

$$
\mathcal D_M=E\setminus(g_0+E),\qquad d\longmapsto Wg_0-d. \tag{6}
$$

Indeed, actual shell elements satisfy (4), so their deficits belong to $E_W=E$. Conversely, for $d\in E$, the element $Wg_0-d$ belongs to $B_W$ and its height is positive since $J\leq SC<SW$. It belongs to $B_{W-1}$ precisely when $d-g_0\in E_{W-1}=E$: if $d-g_0$ has negative height, it cannot belong to the full deficit set for $B_{W-1}$; otherwise its height is at most $J$, and truncation causes no loss. This proves (6).

Under the bijection, the action of $\rho=\rho_\sigma$ on the shell is transported to

$$
d\longmapsto\rho d+W(g_0-\rho g_0). \tag{7}
$$

Each shift $g_0-\rho g_0$ has height zero and hence lies in the finite torsion group $F$. The action depends only on $W$ modulo the least common multiple of the additive orders of these shifts, which divides the exponent of $F$. Any representative of a residue class can be used: even if it is small, its action agrees with that of an arbitrarily large width meeting the threshold, and in particular preserves $\mathcal D_M$.

There are only finitely many rank-two lattice orbits $M$. Taking the least common multiple of their shift periods, and taking $W>s$ and $W-1\geq m_M$ for every representative, proves the desired eventual periodic formula for the sum of their orbit counts. A valid threshold is

$$
\max\{s+1,\ 1+\max_M m_M\}.
$$

If there is no rank-two lattice of the specified minima, the large-width count is zero. This proves Theorem 1 in all cases.

## 5. Exact finite computation for Theorem 2

The accompanying standard-library Python program implements the finite computation just proved for first width 2 and second width $k$ from 2 through 10. We describe the exact tests and representations so that its arithmetic is reproducible and exhaustive.

**Enumeration and lattice tests.** Identify $A$ with $\mathbb Z^3$ as above. All vectors of norm at most $k$ belong to the cube $[-k,k]^3$. Enumerate independent pairs $a,b$ of norms 2 and $k$. Their generated lattice has first minimum 2 precisely when it contains no vector of norm 1. Given this, its second minimum is $k$ precisely when it contains no vector of norm smaller than $k$ independent of $a$. If a shorter independent pair existed, at least one of its two vectors would be independent of $a$. These tests need only finite norm balls, and the short-basis lemma ensures that all relevant lattices occur.

To identify a lattice independently of its basis, compute the normal $\ell$ by dividing $a\times b$ by its coordinate gcd and making its first nonzero coordinate positive. Omit the first coordinate where $\ell$ is nonzero; let $i,j$ be the remaining two coordinates in their original order. Projection onto these two is injective on the plane of $M$. Put

$$
d=\gcd(a_j,b_j)>0,\qquad
H=\frac{|a_i b_j-a_j b_i|}{d}.
$$

Choose integers $u,v$ with $ua_j+vb_j=d$, and set $r=(ua_i+vb_i)\bmod H$. The projected lattice has basis $(H,0),(r,d)$: its second-coordinate image is $d\mathbb Z$, and its kernel has minimal positive first coordinate $H$, by the determinant (or by the primitive combination of the two generators cancelling their second coordinate). Reducing the other first coordinate modulo $H$ determines this basis uniquely. This is the two-dimensional column Hermite normal form. The tuple $(\ell,H,d,r)$ determines $M$ exactly. To test membership of $z$ in $M$, check that $\ell(z)=0$ and, for any pair $i,j$ with determinant $\Delta=a_i b_j-a_j b_i\ne0$, check divisibility of both $z_i b_j-z_j b_i$ and $a_i z_j-a_j z_i$ by $|\Delta|$. These are the integer-basis-coefficient tests. The program also computes the 24 vertex permutations on triples by permuting $(0,z_1,z_2,z_3)$ and subtracting the new first entry. The same lattice key determines both their orbits and the stabilizer of each representative.

**Quotient keys.** For one nonzero minor $\Delta$ of $a,b$ as above, put $D=|\Delta|$ and $\eta=\operatorname{sgn}(\Delta)$. Choose an integral $e$ with $\ell(e)=1$ using the extended Euclidean algorithm. For $z\in A$ put $h=\ell(z)$ and $u=z-he$. A quotient key is

$$
\left(h,\ \eta(u_i b_j-u_j b_i)\bmod D,\
          \eta(a_i u_j-a_j u_i)\bmod D\right). \tag{8}
$$

The last two residues are the fractional parts of the real coefficients of $u$ in the basis $a,b$, with denominator $D$. The kernel of (8) is exactly $M$ by Cramer's rule. Hence keys agree precisely for equal quotient elements, and addition and subtraction are componentwise with the last two components reduced modulo $D$. Only keys of actual integral vectors are generated; not all theoretical residue pairs need occur. The code retains one actual representative of each generated key to evaluate permutations.

The exact additive order of a height-zero key $(0,r_1,r_2)$ is

$$
\operatorname{lcm}\left(\frac{D}{\gcd(D,r_1)},\frac{D}{\gcd(D,r_2)}\right).
$$

Thus the shift period of (7) is computed exactly; it may be smaller than the exponent of all torsion elements. It depends on the choice of the maximal-height binary vector and is not necessarily the smallest period of the orbit counts.

For each representative, form $D_1$ from the 15 binary vectors, and iterate recurrence (5) on quotient keys until the first equality of consecutive sets. Here $J=\lfloor S(k+2)/2\rfloor$. Form the shell (6), and for every residue of the shift period partition its finite set of keys into orbits using (7). Sum the counts over rank-two representatives for each residue of the common shift period.

The resulting complete table is as follows. The first two counts give the number of rank-two lattices before and after vertex permutations. The maximum stabilization index is $\max_M m_M$. The common shift period is computed for the particular representatives and maximum-height binary vectors chosen by the program. The last columns give the resulting orbit counts at large even and odd third widths. The program checks *every* residue of the common shift period, not only the two columns displayed.

| $k$ | Raw $M$ | Orbits of $M$ | Max. stabilization | Shift period | Even $W$ | Odd $W$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 136 | 13 | 2 | 12 | 47 | 45 |
| 3 | 486 | 31 | 3 | 30 | 178 | 175 |
| 4 | 654 | 42 | 4 | 56 | 325 | 320 |
| 5 | 822 | 49 | 5 | 90 | 493 | 490 |
| 6 | 990 | 60 | 6 | 132 | 721 | 716 |
| 7 | 1158 | 67 | 7 | 182 | 970 | 967 |
| 8 | 1326 | 78 | 8 | 240 | 1279 | 1274 |
| 9 | 1494 | 85 | 9 | 306 | 1609 | 1606 |
| 10 | 1662 | 96 | 10 | 380 | 1999 | 1994 |

The stabilization index is at most $k$ in each row. For every $W>k+2$, both requirements of (6) are satisfied, and the finite set and residue calculation gives the actual count. Its last two columns satisfy the claimed off-diagonal formulas of Theorem 2. This proves them on the unbounded range $W>k+2$.

The remaining 27 entries are already in [1, Table 2]; they are reproduced here with that credit rather than claimed as a new finite classification.

| $k$ | $N(2,k,k)$ | $N(2,k,k+1)$ | $N(2,k,k+2)$ |
|---:|---:|---:|---:|
| 2 | 17 | 45 | 47 |
| 3 | 87 | 178 | 175 |
| 4 | 161 | 320 | 325 |
| 5 | 244 | 493 | 490 |
| 6 | 358 | 716 | 721 |
| 7 | 482 | 970 | 967 |
| 8 | 636 | 1274 | 1279 |
| 9 | 801 | 1609 | 1606 |
| 10 | 995 | 1994 | 1999 |

All agree with the corresponding formulas, as the program also verifies arithmetically. Their largest third width is 12, so all are covered by Hamm's old finite catalog. Combining them with the uniform proof for larger widths proves Theorem 2.

## 6. Scope and reproducibility

Hamm [1, Proposition 2.3] already used a lattice-point argument for saturation of the two minimizing directions, and Proposition 2.4 established a finite containing-box bound. Section 5 of that paper classified projected four-point multisets and subsequently enumerated lifts with width tests and normal forms. The present use of a rank-two projection has this natural precedent. The new step is to isolate the intrinsic rank-two evaluation lattice at large third widths, use a positive quotient generator, and reduce its unbounded third-width shells to a stabilizing finite set of deficits on which vertex permutations act periodically. The general proof is independent of the parameter range in the executable table. The width-two result applies actual finite verification of that theorem, not extrapolation from initial values.

Run the included verify.py using python3 -I -B verify.py. It needs Python 3.9 or later, only standard-library modules, and no data download. The output appears in verification.txt. The 27 small-width entries are recorded with explicit source credit and compared to the formulas; the program does not purport to regenerate the earlier full catalog. The proof of Theorem 1 is mathematical; the exact finite computation is the additional part of the proof of Theorem 2.

Bounded priority checks located the original numerical classification, the catalog, and the conjecture repeated in the author's thesis, but did not locate an earlier result with the precise unbounded conclusions proved here. This is an internally reviewed research note, not a claim of absolute priority or of journal peer review. We assert no formula for second widths greater than 10 in Conjecture 5.3, beyond general eventual periodicity, and do not claim full Conjecture 5.4.

## References

[1] Girtrude Hamm. *Classification of Width 1 Lattice Tetrahedra by Their Multi-Width*. Discrete & Computational Geometry **73** (2025), 859–885. DOI [10.1007/s00454-024-00659-5](https://doi.org/10.1007/s00454-024-00659-5). Author manuscript revised 6 June 2024: [arXiv:2304.03627v2](https://arxiv.org/html/2304.03627v2). In particular Definitions 1.1 and 2.1, Lemma 2.2, Propositions 2.3–2.4, Theorem 1.4, Table 2, Algorithms 1–2, and Conjectures 5.3–5.4.

[2] Girtrude Hamm. *Width 2 tetrahedra with small multi-width*. Zenodo, version 2, 29 October 2023. [Record 10050853](https://zenodo.org/records/10050853). This deposit catalogues 34,931 classes for the indicated bounded multi-widths.

[3] Girtrude Hamm. *Growing Classifications: Widths, Ehrhart Theory and Spherical Geometry*. PhD thesis, University of Nottingham; thesis dated 9 September 2024, deposited 31 July 2025. [Institutional record](https://repository.nottingham.ac.uk/entities/publication/aaf3a333-5c05-46c9-b570-3f53d1987e8f); [thesis PDF hosted by supervisor](https://kasprzyk.work/teaching/students/pdf/Hamm.pdf). Chapter 4, in particular Conjectures 4.4.3–4.4.4.
