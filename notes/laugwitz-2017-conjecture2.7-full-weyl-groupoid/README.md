---
title: "Full Weyl reflection systems for the cyclic Fomin–Kirillov Nichols algebras"
date: "2027-01-02"
---

# 1. Statement and terminology

Let $n\ge2$ be an integer, let $\xi$ be a primitive complex $n$th root of unity, and consider the diagonal braiding of the cyclic Fomin–Kirillov Nichols algebra $\mathcal B_{C_n}$ from Laugwitz [1, §2.1, equation (2.1)]. Its braiding matrix, indexed by $1,\ldots,n-1$, is

$$
q_{ij}=\xi^i .
\tag{1}
$$

Laugwitz's Conjecture 2.7 in [1, §2.4] is that its Weyl groupoid is defined only for prime $n$ or $n=4$; the introduction states the intended equivalence. We prove the full assertion for all $n\ge2$.

**Theorem.** For the braiding (1), the Weyl reflection system is full if and only if $n$ is prime or $n=4$. In every other case there is an explicit sequence of at most three defined simple reflections reaching a basis at which one simple reflection is not defined. The sequence can be chosen by the formulas below after factoring $n$.

Here *full* means that at every basis reachable by a sequence of defined simple reflections, every simple reflection is defined. This is the existence issue meant by [1, §§2.3–2.4] rather than the mere existence of the partial Weyl–Brandt groupoid of Heckenberger [2, §5], which always contains the identity. Fullness and finiteness are different properties; compare [3, §2] and [4, §2]. We do not claim a new finite-root-system or Gelfand–Kirillov dimension classification.

# 2. Modular reflection rule

Let $\chi$ be the bicharacter on the lattice $\mathbb Z^{n-1}$ determined by $\chi(e_i,e_j)=q_{ij}$ for the standard basis. An ordered basis $v_1,\ldots,v_{n-1}$ gives the current braiding entries $\chi(v_i,v_j)$. For any lattice vector $v=(v_j)_{j=1}^{n-1}$, define its two labels in $\mathbb Z/n\mathbb Z$ by

$$
A(v)=\sum_{j=1}^{n-1}jv_j,\qquad B(v)=\sum_{j=1}^{n-1}v_j .
$$

Bilinearity gives $\chi(v,w)=\xi^{A(v)B(w)}$. If the current labels of $v_i$ are $(a_i,b_i)$, write its diagonal exponent and the symmetric coupling exponent as

$$
D_i=a_ib_i,\qquad C_{ij}=a_ib_j+b_ia_j .
\tag{2}
$$

All exponent congruences below are modulo the cyclic modulus unless a different modulus is specified. The standard simple-reflection coefficient for $i\ne j$ is [1, equation (2.12); 2, equations (12)–(13)]

$$
m_{ij}=\min\{m\ge0:(m+1)_{\chi(v_i,v_i)}
(\chi(v_i,v_i)^m\chi(v_i,v_j)\chi(v_j,v_i)-1)=0\},
\tag{3}
$$

where $(r)_x=1+x+\cdots+x^{r-1}$. The reflection at index $i$ is defined if all these coefficients exist. Since we are in characteristic zero, when $D_i=0$ this happens exactly when every $C_{ij}=0$, in which case the coefficients are all zero. In particular, a diagonal value $1$ alone does not prove failure: it must have a nontrivial coupling.

If $D_i\ne0$, put $\ell=n/\gcd(n,D_i)$, the order of $\xi^{D_i}$. Then $m_{ij}$ is the least nonnegative solution of either

$$
mD_i+C_{ij}=0\pmod n
\quad\text{or}\quad
(m+1)D_i=0\pmod n.
\tag{4}
$$

Thus all coefficients exist, and if the first congruence has no solution, $m_{ij}=\ell-1$.

The reflection sends the ordered basis vectors to $v'_i=-v_i$ and $v'_j=v_j+m_{ij}v_i$ for $j\ne i$. Its matrix is integral and unimodular. In terms of the two modular labels this becomes

$$
(a'_i,b'_i)=(-a_i,-b_i),\qquad
(a'_j,b'_j)=(a_j+m_{ij}a_i,\ b_j+m_{ij}b_i).
\tag{5}
$$

Initially the label at index $i$ is $(i,1)$. We always compute the coefficients from the labels before the reflection.

A calculation on any chosen subset of indices gives the corresponding labels in the full system as long as the requested reflections are defined: the formula for $m_{ij}$ involves just the two indices in question. If at any earlier reachable basis a required reflection fails because of an index not included in the calculation, nonfullness has already been established. Hence it suffices to give short sequences and a final pair with diagonal exponent zero and coupling exponent nonzero. In the actual sequences below each reflected pivot itself has nonzero diagonal exponent, so all the coefficients at that pivot exist, including those to indices outside the displayed calculation.

# 3. The three composite obstructions

## 3.1. A product of distinct primes

Suppose $n=pq$, with primes $p<q$. Let $a$ be a residue with

$$
(p-1)a\equiv p\pmod q,\qquad a\equiv1\pmod p .
\tag{6}
$$

It exists by the Chinese remainder theorem, since $p-1$ is invertible modulo $q$. In particular $a\not\equiv0$ modulo either prime. Let $i$ be the representative of $p+a$ modulo $n$ in $\{1,\ldots,n-1\}$; this exists because $i\equiv1\pmod p$. Set $t=p^2$, an index strictly between $p$ and $n$. The indices $p,i,t$ are distinct.

First reflect at $p$. Its diagonal exponent is $p$, of order $q$. The coupling to $t$ is $p+p^2$, and the least solution in (4) is

$$
m_{p,t}=q-p-1\ge0 .
$$

The coupling to $i$ is $p+i$, nonzero modulo $p$; (4) therefore gives $m_{p,i}=q-1$. The corresponding two labels after this reflection are

$$
v_t:\ (-p,q-p),\qquad v_i:\ (a,q).
\tag{7}
$$

Now reflect at $i$. Its diagonal exponent $aq$ has order $p$. The coupling to $t$, reduced modulo $q$, is $a(q-p)$, nonzero because $q\nmid ap$. Consequently the first congruence in (4) is impossible and $m_{i,t}=p-1$. The target label becomes

$$
v_t:\bigl(-p+(p-1)a,\ p(q-1)\bigr).
\tag{8}
$$

The first coordinate is zero modulo $q$ by (6), and the second is zero modulo $p$. Their product is zero modulo $pq$. The new label of the reflected pivot $i$ is $(-a,-q)$; its symmetric coupling to (8), reduced modulo $q$, is

$$
-a\,p(q-1)\equiv ap\not\equiv0\pmod q .
$$

Thus reflection at $t$ is undefined at this reachable basis. This proves nonfullness with just two reflections for every distinct-prime product, including $p=2$.

## 3.2. An odd prime square

Suppose $n=p^2$ with $p\ge3$ prime. Use the distinct indices $p$, $i=p+1$, and $k=p^2-1$. First reflect at $p$. Its order is $p$, and both couplings to $i$ and $k$ are nonzero modulo $p$. The coefficients are therefore both $p-1$. The three labels after this reflection are

$$
v_p:\ (-p,-1),\qquad
v_i:\ (1,p),\qquad
v_k:\ (-p-1,p).
\tag{9}
$$

The next reflection is at $i$, of diagonal exponent $p$ and order $p$. Its coupling to $p$ is $-1-p^2$, nonzero modulo $p$, so $m_{i,p}=p-1$. Its coupling to $k$ is $p+p(-p-1)=-p^2$, so $m_{i,k}=0$. Hence after this second reflection the target and the next pivot have labels

$$
v_p:\ (-1,-p-1),\qquad
v_k:\ (-p-1,p).
\tag{10}
$$

The third reflection is at $k$, whose diagonal exponent is $-p$ modulo $p^2$, of order $p$. Its coupling to $p$ is $(-p-1)^2-p\equiv1\pmod p$, again forcing coefficient $p-1$. Formula (5) gives

$$
v_p:\ (0,-2p-1),\qquad v_k:\ (p+1,-p)
\tag{11}
$$

modulo $p^2$: the first coordinate of $v_p$ is $-1+(p-1)(-p-1)=-p^2$ and its second is $-p-1+(p-1)p=p^2-2p-1$. The target diagonal exponent is zero, but its coupling to the reflected $k$, reduced modulo $p$, is $-1$. Thus the reflection at $p$ is no longer defined. This proves nonfullness by three reflections for every odd prime square.

## 3.3. Modulus eight

For $n=8$, take the sequence of indices $2,3,7$, with target index $4$. The calculation can be displayed using only the last three relevant labels.

Initially the diagonal exponent at $2$ has order four. The couplings to $3$ and $7$ are odd, giving coefficient three; the coupling to $4$ is six and gives coefficient one. After reflection at $2$ we obtain

$$
v_3:\ (1,4),\qquad v_7:\ (5,4),\qquad v_4:\ (-2,2).
$$

The diagonal exponent at $3$ is four, of order two. The coupling to $7$ is $24$, giving coefficient zero, and the coupling to $4$ is $-6$, giving coefficient one. After reflection at $3$, the label of $v_7$ is unchanged and $v_4$ has label $(-1,6)$.

The third pivot, $7$, has diagonal exponent four and coupling $26$ to the target, again giving coefficient one. The final relevant labels are

$$
v_4:\ (4,2),\qquad v_7:\ (3,4).
$$

Their first diagonal exponent is $8=0$ modulo eight, while their coupling exponent is $22\equiv6\pmod 8$. This explicitly proves the failure at eight, a previously computer-checked value of the original conjecture.

# 4. Divisor lifting and the positive cases

Suppose $d$ divides $n$ and the braiding for modulus $d$ admits a nonfullness certificate. The indices $(n/d)j$ in the full initial basis for $n$, for $j=1,\ldots,d-1$, give exactly the modulus-$d$ braiding on their span: $\xi^{n/d}$ is a primitive $d$th root. A sequence of simple reflections at the corresponding indices updates their basis vectors within this span, using the same coefficients as in the modulus-$d$ calculation. Indeed the diagonals and mutual couplings in (3) are the same scalars. If a requested reflection fails in the ambient system earlier, nonfullness follows immediately. Otherwise the terminal diagonal-one and nontrivially coupled pair persists, so the ambient system is nonfull as well. This is the hereditary divisor observation already used in [1, §2.4], and is an instance of the general restriction principle in [3, Proposition 4].

Every composite $n\ne4$ has a divisor of one of the three types in Section 3. If there are two distinct prime divisors, use their product. If $n$ is a power of a single odd prime, use its square. The remaining composite powers of two other than four are divisible by eight. Each of the three certificates takes at most three simple reflections, and the lifting does not increase its length. Hence every composite $n\ne4$ has a nonfullness certificate of the asserted length.

For completeness, the positive cases were already proved in [1, Lemma 2.2 and Example 2.6]. When $n=p$ is prime, the original diagonal exponents $1,\ldots,p-1$ are nonzero. This remains true at all subsequent bases: if each $D_j\ne0$ in the field $\mathbb Z/p\mathbb Z$, both coordinates of each label are nonzero and the least coefficient in (4) solves $mD_i+C_{ij}=0$. Substituting in (5) gives, for $j\ne i$,

$$
(a'_j,b'_j)=
\left(-\frac{a_i b_j}{b_i},-\frac{b_i a_j}{a_i}\right),
\qquad a'_jb'_j=a_jb_j .
$$

At the pivot the product is likewise unchanged. The minimum always lies between $0$ and $p-1$, so even when $m=p-1$ also satisfies the order condition, the same update applies. Thus every successive pivot is defined. This includes the rank-one case $p=2$.

For $n=4$, Example 2.6 of [1] gives the complete six-object generalized Dynkin-diagram calculation. We also give its modular verification in the following table. Encode a diagram by the tuple $(D_1,D_2,D_3,C_{12},C_{13},C_{23})$ of residues modulo four. The first row is the starting diagram. The three columns record the resulting label of the diagram after the indicated simple reflection.

| Label | Exponent tuple | at 1 | at 2 | at 3 |
|:--|:--|:--|:--|:--|
| A | (1,2,3,3,0,1) | A | C | A |
| B | (2,1,2,3,0,3) | C | B | D |
| C | (2,2,2,1,0,3) | B | A | E |
| D | (2,2,2,3,0,1) | E | F | B |
| E | (2,3,2,1,0,1) | D | E | C |
| F | (3,2,1,1,0,3) | F | D | F |

These entries follow by (4) and (5), or directly by updating the exponent tuple. For a pivot $i$ with $m_j=m_{ij}$, the nonpivot diagonal updates are $D'_j=D_j+m_jC_{ij}+m_j^2D_i$; the pivot couplings are $C'_{ij}=-C_{ij}-2m_jD_i$; and for distinct nonpivot indices $j,k$ the couplings are $C'_{jk}=C_{jk}+m_kC_{ij}+m_jC_{ik}+2m_jm_kD_i$. Every diagonal in the table is nonzero and every outgoing transition stays within the table. This independently shows that all reflection words are defined. The table concerns generalized Dynkin diagrams, not a claim that every partial groupoid object or lattice basis is identified by these tuples.

The two positive cases and the exhaustive composite obstruction prove the theorem.

# 5. Relation to earlier work and verification

The key source is Laugwitz [1], whose Lemma 2.5 already proves nonfullness for divisors of the indicated form $pr$ with prime $p$ dividing $2r-1$ (with its separately treated modulus six). His Section 2.4 records the divisor reduction, the computer check up to $1000$, and an effective numerical strategy using at most three initial reflections in many cases. We credit that strategy and all the earlier cases. The contribution here is an explicit symbolic choice of the indices for every distinct-prime product and every odd prime square, together with the modulus-eight calculation and divisor lifting. There is no unverified search over indices in the proof, and no claim of novelty for small values already checked by the author.

The reflection rule and its bicharacter realization are classical [2,3]. Cuntz and Ohrmann [4, §2] discuss the Weyl-groupoid condition for ordinary diagonal braidings in the more general context of higher braidings. The later theorem of Angiono and García Iglesias [5] establishes the equivalence between finite Gelfand–Kirillov dimension and finite root system for diagonal Nichols algebras, settling a different question mentioned in the original paper. In particular, we are not claiming new Gelfand–Kirillov dimension consequences. The more recent survey of Angiono and Vendramin [6] describes algorithms for finite root systems, rather than the present explicit full-reflection obstruction for this cyclic family. Targeted literature and repository searches found no earlier explicit proof of the complete Conjecture 2.7 by these certificates; this is a bounded priority assessment and not a claim of absolute first discovery.

The accompanying standard-library Python verifier uses literal matrices of exponents and integral basis-change multiplication rather than the two-label update. It checks the displayed certificates, their divisor lifts, sample prime reflections and the full small diagram table using exact integer arithmetic. These finite checks are illustrative; the all-$n$ conclusion is proved symbolically in Sections 2–4.

# References

[1] R. Laugwitz, *On Fomin–Kirillov algebras for complex reflection groups*, Communications in Algebra 45 (2017), 3653–3666, DOI [10.1080/00927872.2016.1243698](https://doi.org/10.1080/00927872.2016.1243698); [arXiv:1605.00227v1](https://arxiv.org/pdf/1605.00227v1), especially §§2.1–2.4, Lemmas 2.2 and 2.5, Example 2.6 and Conjecture 2.7.

[2] I. Heckenberger, *The Weyl groupoid of a Nichols algebra of diagonal type*, Inventiones Mathematicae 164 (2006), 175–188, DOI [10.1007/s00222-005-0474-8](https://doi.org/10.1007/s00222-005-0474-8); preprint *The Weyl–Brandt groupoid of a Nichols algebra of diagonal type*, [arXiv:math/0411477v1](https://arxiv.org/pdf/math/0411477v1), equations (12)–(13), §§4–5.

[3] I. Heckenberger, *Classification of arithmetic root systems*, Advances in Mathematics 220 (2009), 59–124, DOI [10.1016/j.aim.2008.08.005](https://doi.org/10.1016/j.aim.2008.08.005); [arXiv:math/0605795](https://arxiv.org/pdf/math/0605795), §2 and Proposition 4.

[4] M. Cuntz and T. Ohrmann, *Higher braidings of diagonal type*, SIGMA 19 (2023), 019, DOI [10.3842/SIGMA.2023.019](https://doi.org/10.3842/SIGMA.2023.019); [journal](https://sigma-journal.com/2023/019/), §2.

[5] I. Angiono and A. García Iglesias, *Finite GK-dimensional Nichols algebras of diagonal type and finite root systems*, Indiana University Mathematics Journal 74 (2025), 919–973; [arXiv:2212.08169v1](https://arxiv.org/pdf/2212.08169v1).

[6] I. Angiono and L. Vendramin, *Computing finite Weyl groupoids*, Annali dell'Università di Ferrara 72 (2026), article 109, DOI [10.1007/s11565-026-00736-y](https://doi.org/10.1007/s11565-026-00736-y).
