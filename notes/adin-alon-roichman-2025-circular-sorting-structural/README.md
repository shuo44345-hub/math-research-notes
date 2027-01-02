---
title: "Four structural exclusions for the Adin–Alon–Roichman circular-sorting conjecture"
date: "2027-01-02"
---

# Abstract

For a permutation $f$ of $\mathbb Z_n$, the circular-sorting number is the minimum number of arbitrary transpositions required to turn $f$ into a cyclic shift of the identity. Adin, Alon and Roichman conjectured that its maximum is $n-2$ only for prime $n$. The recent work of Bastide, Bishnoi, Groenland, Gijswijt and Joshi proves the composite upper bound when $2\mid n$ or $3\mid n$, and for permutations in a proper congruence-preserving wreath-product class. Their prime-square question remains open in general.

We prove four structural exclusions, none requiring a global congruence-preserving hypothesis: a local coset with at most one misplaced image is excluded, and a coset with two misplaced images reduces a putative extremizer to one at the smaller modulus; a Hamming neighbourhood of an affine permutation is excluded by translating a proper short cycle; on $p^2$ points, two families of digit-defined permutations are excluded through carry and borrow sums. The latter families have uniform incidence between input and output residue classes and therefore cannot be congruence-preserving modulo $p$. One allows arbitrary centrally odd permutations of the two families of digit fibres and the other permits low-total-degree digit polynomials. An explicit infinite family of strong complete mappings outside both proper congruences illustrates the affine stability result. These are structural partial results, not a proof for all composite $n$ or all $p^2$.

This is AI-assisted exploratory mathematics, independently checked within the research team. The proofs are supplied in full below; the finite exact-arithmetic verifier illustrates their mechanisms, rather than establishing the universal assertions by experiments. No external peer review or absolute priority is claimed.

# 1. Setup and earlier results

Write $\mathbb Z_n$ additively, and let $c(x)=x+1$. For a permutation $f$, put

$$
T(f)=n-\max_{t\in\mathbb Z_n}\operatorname{cyc}(f+t),
\qquad
t(n)=\max_{f\in S(\mathbb Z_n)}T(f),
$$

where $(f+t)(x)=f(x)+t$ and $\operatorname{cyc}$ counts all cycles, including fixed points. This is the arbitrary-transposition distance to the cyclic shifts: the ordinary transposition length of a permutation $\sigma$ is $n-\operatorname{cyc}(\sigma)$. The permutations $c^t f$ and $f c^t$ are conjugate, so our output-shift convention gives exactly the circular-sorting number in [1].

Adin, Alon and Roichman [1, Conjecture 3.4] ask whether $t(n)=n-2$ if and only if $n$ is prime. They establish the prime case [1, Corollary 3.3]. Bastide et al. [2, Theorem 3] establish $t(n)\le n-3$ if $n\ge4$ is divisible by $2$ or $3$. They also prove this upper bound for all permutations of wreath form associated with a proper divisor [2, Lemma 26] and, in particular, for permutations induced by a polynomial over $\mathbb Z_n$ [2, Proposition 6 and Section 5]. Their Section 6.1 establishes $t(25)=22$ by exhaustive search. Their Problem 33 asks for $t(p^2)=p^2-3$ for every prime $p$; the lower bound follows already from affine permutations [2, Theorem 17]. The separate affine classification conjecture [1, Conjecture 3.6] was disproved by [2] and is not our target.

We recall the precise extremal criterion [1, Lemma 3.5; 2, Lemmas 9–11 and Proposition 12]. Call $f$ **extreme** if $T(f)=n-2$. For $n\ge3$ this is equivalent to every $f+t$ having cycle lengths $(1,n-1)$. In fact each input $x$ is a fixed point of exactly one output shift, namely $t=x-f(x)$. If no shift has more than two cycles, each shift has at most one fixed point (two fixed points would leave at least one more cycle), and the total number of fixed-point occurrences across the $n$ shifts is $n$. Thus each shift has exactly one fixed point, and its other cycle contains all remaining points. This also proves $T(f)\le n-2$ for every $f$ when $n\ge3$.

When $n\ge4$, an extreme permutation is a **strong complete mapping**: both $f-\mathrm{Id}$ and $f+\mathrm{Id}$ are bijections of $\mathbb Z_n$. Indeed, the fixed-point condition gives injectivity of $f-\mathrm{Id}$. If $f(x)+x=f(y)+y$ for distinct $x,y$, then the shift $t=y-f(x)=x-f(y)$ gives a two-cycle, impossible for an extreme permutation with $n-1\ge3$. We use this known necessary condition, not its converse. In particular, an extreme permutation cannot have any shift with a cycle of length in $[2,n-2]$, nor a proper invariant set of size in $[2,n-2]$.

Our aim is to exclude additional unbounded structural classes in the residual odd composite case $\gcd(n,6)=1$. The individual statements below sometimes hold outside that case as well.

# 2. Local cosets with one or two missing images

## Theorem 1 (local near-coset exclusion)

Let $n$ be odd and let $m\ge5$ be a proper divisor of $n$. Let $C,D$ be cosets of the subgroup of order $m$ of $\mathbb Z_n$. For a permutation $f$ put

$$
r=m-|f(C)\cap D|.
$$

1. If $r\le1$, then $T(f)\le n-3$.
2. If $r=2$ and $f$ is extreme, the partial bijection from the $m-2$ mapped points of $C$ onto their images in $D$, in subgroup coordinates, has an odd-sign completion to a permutation $g$ of $\mathbb Z_m$. This completion must itself be extreme: every $g+t$ has cycle lengths $(1,m-1)$.

Consequently the second case also gives $T(f)\le n-3$ if $t(m)\le m-3$. For example, in every odd proper multiple of $25$, an extreme permutation must send at most $22$ points of any size-$25$ coset into each size-$25$ coset, using the known result at modulus $25$.

Here only a single input and output coset is specified; there is no requirement that the other cosets be mapped between cosets.

## Proof

Identify $C$ and $D$ with $\mathbb Z_m$ using affine coordinates with common step $n/m$. As the output shift ranges over the $m$ values sending $D$ onto $C$, the arcs of $f$ that stay inside $C$ after the shift are precisely the arcs of $h+t$, where

$$
h:U\longrightarrow V,\qquad U,V\subseteq\mathbb Z_m,\quad
|U|=|V|=m-r
$$

is the partial bijection in these coordinates, and $t$ ranges over $\mathbb Z_m$. If $f$ is extreme, every such partial directed graph has at most one fixed-point loop and no cycle of length at least two: any internal nontrivial cycle would have length at most $m\le n-2$, and two loops would already contradict extremality.

For $r=0$ an aligned coset is invariant. For $r=1$, the unique missing source and the unique missing image can be aligned by a translation. The other $m-1$ vertices are then invariant. Both invariant sets have sizes between $2$ and $n-2$, proving the first assertion.

Now let $r=2$, assuming extremality of $f$. Put $X=\mathbb Z_m\setminus U$ and $Z=\mathbb Z_m\setminus V$, so $|X|=|Z|=2$. If $X=Z+t$ for a shift $t$, the remaining $m-2$ vertices are invariant under the partial map and hence under the global shifted map. This is impossible. There are exactly two bijections from $X$ to $Z$, giving two permutation completions of $h$ which differ by one transposition. Let $g$ be the odd one. All translations on $\mathbb Z_m$ have even sign because $m$ is odd. Therefore every $g+t$ has odd sign and an even number of cycles.

For a fixed $t$, the partial map $h+t$ has exactly two directed path components, counting isolated vertices as paths of length zero, together with $F_t$ loops, where $F_t\in\{0,1\}$. To see the path count, every vertex has indegree and outdegree at most one, each path component has one vertex without incoming arc, and precisely two vertices have no incoming arc. Any other component is a directed cycle, already constrained to be a loop.

Consider the two shifts $t=x-g(x)$ for $x\in X$, at which an added arc of $g+t$ is a fixed-point loop. They must be distinct because if both added arcs were loops, $X=Z+t$. In either of these shifts one of the two path components is the isolated added fixed point, and the other is closed by the second added arc. The completed map has $2+F_t$ cycles. Its even cycle count forces $F_t=0$ at both shifts.

Across all $m$ shifts, the $m-2$ retained arcs each contribute one fixed-point occurrence, so

$$
\sum_{t\in\mathbb Z_m}F_t=m-2.
$$

Thus the two artificial fixed-point shifts are exactly the shifts that lack a partial loop. Every $g+t$ consequently has exactly one fixed point. In every shift, adding the two arcs turns the two path components into at most two further cycles (or an artificial fixed point among these); the total number of cycles is at most three. As that total is even, it must be two. With its unique fixed point, $g+t$ has cycle lengths $(1,m-1)$. This proves the second assertion and the claimed reduction. $\square$

The defect-two assertion is a necessary local completion condition also for $m=p$ prime. It is not an exclusion of every such local block at a prime modulus: prime extreme completions exist. In contrast to [2, Lemma 26], the theorem handles incomplete local coset maps, not just whole cosets in a global wreath-product permutation.

# 3. An affine Hamming neighbourhood

## Theorem 2 (translated short cycles)

Let $n$ be odd and composite. Let $w(x)=ax+b$ be an affine permutation of $\mathbb Z_n$, where both $a$ and $a-1$ are units. Fix any prime divisor $p$ of $n$, and let $\ell=\operatorname{ord}_{p}(a)$ be the multiplicative order of $a\bmod p$.

If a permutation $f$ of $\mathbb Z_n$ has Hamming distance

$$
d_H(f,w)=|\{x:f(x)\ne w(x)\}|
\quad\text{with}\quad
\ell\,d_H(f,w)<n,
$$

then $T(f)\le n-3$.

## Proof

The subgroup of order $p$ consists of the multiples of $n/p$. Multiplication by $a$ has a cycle $A$ of length $\ell$ on its nonzero elements, since these elements have additive order $p$. As $a-1$ is a unit, $2\le\ell\le p-1<n-1$. For every $z\in\mathbb Z_n$, the translate $A+z$ is a cycle of the map

$$
x\longmapsto w(x)+(1-a)z-b=ax+(1-a)z.
$$

Indeed, the map sends $u+z$ to $au+z$. Each input where $f$ differs from $w$ belongs to exactly $\ell$ of the $n$ translates indexed by $z$, counting multiplicities if translates repeat. Consequently at most $\ell d_H(f,w)<n$ indexed translates meet a disagreement input. Choose a translate meeting none. The corresponding shift of $f$ retains the entire cycle $A+z$, whose length is between $2$ and $n-2$. The extreme criterion proves the claim. $\square$

This excludes a linear Hamming radius whenever $p$ and the order $\ell$ can be held fixed; it requires no congruence preservation by $f$. The affine cycle decompositions of [1, Proposition 3.2] and [2, Section 3] are older. The new mechanism here is preservation of at least one translated short cycle under arbitrary errors within the stated radius.

## An unbounded strong-complete example outside the old congruence classes

Let $q\ge13$ be prime and $n=5q$. Use the Chinese remainder identification with $\mathbb F_5\times\mathbb F_q$, and define

$$
f(x,y)=(A(y)x,B(x)y),\qquad
A(y)=\begin{cases}2&y=0\\3&y\ne0,\end{cases}
\qquad
B(x)=\begin{cases}2&x=0\\3&x\ne0.\end{cases}
$$

For $e\in\{-1,0,1\}$, the map $f+e\,\mathrm{Id}$ preserves the zero/nonzero status of both coordinates, because $2+e$ and $3+e$ are nonzero modulo both primes. On each of the four status classes it is a pair of fixed nonzero coordinate scalings and is thus bijective. In particular $f$ is itself a permutation and is strong complete.

The first coordinate changes between $y=0$ and $y\ne0$ for a fixed nonzero $x$, so $f$ does not preserve congruence modulo $5$. Similarly it does not preserve congruence modulo $q$. These are the only nontrivial proper divisors of $5q$. Thus the earlier proper congruence-preserving/wreath-product and permutation-polynomial results do not apply to this family.

Compare with $w(z)=3z$ on $\mathbb Z_{5q}$, or $(3x,3y)$ in Chinese remainder coordinates. The disagreements are exactly the points on either coordinate axis except their intersection, so

$$
d_H(f,w)=4+(q-1)=q+3<\frac{5q}{4}.
$$

Here $3$ and $3-1$ are units and $\operatorname{ord}_5(3)=4$. Theorem 2 therefore yields $T(f)\le n-3$ for every such prime $q$, despite the strong complete mapping property. The local coset criterion of Theorem 1 can also apply to this specific family; the two theorems need not describe disjoint sets.

# 4. Prime-square digits and centrally odd fibres

For a prime $p\ge5$, represent a point of $\mathbb Z_{p^2}$ uniquely by $x+py$ with least-residue digits $x,y\in\{0,\ldots,p-1\}$, and identify the digits with $\mathbb F_p$. We consider permutations with the property that for each input low digit $x$, the output low digit $u$ takes every value exactly once as $y$ varies. This is a uniform residue incidence condition, in direct contrast to preserving congruence modulo $p$.

Every such permutation is described uniquely by two tables $Y,H:\mathbb F_p^2\to\mathbb F_p$ via

$$
f\bigl(x+pY(x,u)\bigr)=u+pH(x,u).
\tag{1}
$$

For a fixed $x$, the map $u\mapsto Y(x,u)$ is a permutation; for a fixed $u$, the map $x\mapsto H(x,u)$ is a permutation, since $f$ is bijective. Conversely, any two tables with these properties define a permutation by (1): all inputs occur once, and outputs with each fixed low digit cover all the high digits. This also shows uniqueness of the tables.

## Lemma 3 (carry and borrow constraints)

If the permutation in (1) is strong complete, then for every $r\in\mathbb F_p$,

$$
\sum_x\bigl(H(x,x+r)-Y(x,x+r)\bigr)=r,
\tag{2}
$$

$$
\sum_x\bigl(H(x,r-x)+Y(x,r-x)\bigr)=r+1.
\tag{3}
$$

All sums in these identities are over $\mathbb F_p$, and the equalities are in the field.

**Proof.** For $f-\mathrm{Id}$, fix the output low digit $r$. Then $u=x+r$ in $\mathbb F_p$. Using integer least residues for the actual low digits, subtraction of $x$ from $u$ borrows one high digit exactly when $x\ge p-r$, occurring $r$ times, also for $r=0$ when it never occurs. The high digit of the difference is $H-Y$ minus the borrow. The $p$ high digits in that fixed residue must cover $\mathbb F_p$ if the difference is bijective; their sum is zero since $p$ is odd. Thus (2) holds.

For $f+\mathrm{Id}$, fix the low digit $r$ and set $u=r-x$ in the field. Addition of the least residues of $u$ and $x$ carries one high digit exactly when $x>r$, occurring $p-1-r$ times. The high digit is $H+Y$ plus the carry, so its sum is also zero. Since $-(p-1-r)=r+1$ in $\mathbb F_p$, this gives (3). $\square$

## Theorem 4 (centrally odd digit fibres)

Suppose the two tables in (1) satisfy, for all $x,u\in\mathbb F_p$,

$$
Y(x,-u)=2b_x-Y(x,u),\qquad
H(-x,u)=2d_u-H(x,u)
$$

for some offsets $b_x,d_u\in\mathbb F_p$. Then the permutation is not strong complete, and hence $T(f)\le p^2-3$.

For each prime $p\ge5$, this theorem excludes exactly the following number of distinct permutations in the indicated family:

$$
\left(p\,2^{(p-1)/2}\bigl((p-1)/2\bigr)!\right)^{2p}.
\tag{4}
$$

None preserves congruence modulo $p$. In particular the family includes row/column-affine tables $Y(x,u)=a_xu+b_x$, $H(x,u)=c_ux+d_u$ with arbitrary nonzero $a_x,c_u$ and arbitrary offsets; this affine-fibre subclass alone contains $(p(p-1))^{2p}$ permutations.

**Proof.** Define the field-valued functions

$$
A(r)=\sum_x H(x,x+r),\qquad
B(r)=\sum_x Y(x,x+r),\qquad
K=2\left(\sum_x b_x+\sum_u d_u\right).
$$

If $f$ were strong complete, (2) would imply $A(r)-B(r)=r$. Substituting $x\mapsto -x$ in the $H$ term of (3), and using the symmetry in each column, gives

$$
\sum_x H(x,r-x)=\sum_x H(-x,r+x)
=2\sum_u d_u-A(r).
$$

The $Y$ symmetry similarly gives

$$
\sum_x Y(x,r-x)=2\sum_x b_x-B(-r).
$$

Equation (3) would therefore require $K-A(r)-B(-r)=r+1$. Substitute $A(r)=B(r)+r$ to conclude

$$
B(r)+B(-r)=K-2r-1.
$$

The left side is unchanged by replacing $r$ with $-r$. Applying the asserted equality at $r=1$ and $r=-1$ yields $4=0$ in $\mathbb F_p$, impossible for odd $p$. This proves the exclusion.

For the count, an odd permutation $\rho$ of $\mathbb F_p$, satisfying $\rho(-u)=-\rho(u)$, fixes $0$ and permutes the $(p-1)/2$ unordered opposite pairs of nonzero elements. It assigns a sign independently to each pair, giving $2^{(p-1)/2}((p-1)/2)!$ choices. Adding any output offset gives the centrally odd permutations, with a uniquely determined offset (its value at $0$). There are $p$ independent $Y$ rows and $p$ independent $H$ columns. The uniqueness of (1) then proves (4). The residue incidence property rules out congruence preservation modulo $p$, the only nontrivial proper divisor of $p^2$. The affine-fibre count follows from $p-1$ slopes and $p$ offsets in each of the $2p$ independent fibres. $\square$

Notice that this obstruction concerns strong complete mappings themselves. It does not make extra assumptions about cycles, nor does it conclude that every permutation of uniform residue incidence fails to be strong complete.

# 5. A separate low-degree digit obstruction

## Theorem 5 (low-degree output digit)

Let $p\ge5$ be prime. Suppose a permutation of $\mathbb Z_{p^2}$ has digit form

$$
f(x+py)=u(x,y)+p h(x,y),\qquad
u(x,y)=ax+by+c\quad\text{in }\mathbb F_p,
$$

where $b\ne0$, and where $h$ is represented by a bivariate polynomial over $\mathbb F_p$ of total degree at most $p-1$. In the displayed formula both output digits use their least residue representatives. Then $f-\mathrm{Id}$ is not a bijection. In particular $T(f)\le p^2-3$.

**Proof.** Fix the low digit $r$ of $f-\mathrm{Id}$. The inputs with this low difference satisfy

$$
u=x+r,\qquad y=b^{-1}\bigl((1-a)x+r-c\bigr),
$$

with one such input for each $x\in\mathbb F_p$. The high output digit of the difference equals $h(x,y)-y$ minus the borrow, and the borrow occurs $r$ times by the same least-residue argument as in Lemma 3. If $f-\mathrm{Id}$ were bijective, the high digits for this fixed residue would sum to zero. Since $\sum_x y=0$, it follows that

$$
\sum_{x\in\mathbb F_p}h\bigl(x,b^{-1}((1-a)x+r-c)\bigr)=r.
\tag{5}
$$

But the left side is independent of $r$. To see this, the polynomial in $x$ obtained by substitution has degree at most $p-1$. Its coefficient of $x^{p-1}$ can depend only on the degree-$p-1$ homogeneous part of $h$ and on the slope $b^{-1}(1-a)$, not on the translated constant $b^{-1}(r-c)$. Every monomial $x^j$ with $0\le j\le p-2$ has sum zero over $\mathbb F_p$ (including $j=0$, whose sum is $p=0$); the monomial $x^{p-1}$ has sum $-1$. Thus the left side of (5) is minus that leading coefficient and is constant. As the right side takes all field values, (5) is impossible. $\square$

This is a digit-polynomial hypothesis over $\mathbb F_p$ on a bijection of a set of size $p^2$; it is not the old assumption of a polynomial over the ring $\mathbb Z_{p^2}$. Indeed $b\ne0$ makes the output low digit vary over all residues for each input low digit, so no proper congruence is preserved. The two prime-square theorems are distinct, as the following examples show.

* A permutation satisfying Theorem 5 but not Theorem 4 is given by $u=y$, $h=g(x)$ where $g$ transposes $0$ and $1$ and fixes all other field elements. The polynomial $g(x)=x+(x-1)^{p-1}-x^{p-1}$ induces this permutation and has degree at most $p-2$. The tables are $Y(x,u)=u$ and $H(x,u)=g(x)$. They do not obey the centred oddness condition for $H$: $g(1)+g(-1)=-1\ne2=2g(0)$ for $p\ge5$.
* A permutation satisfying Theorem 4 but not Theorem 5 is given by $u=y$, $h=(2-y^{p-1})x$. The tables have $Y(x,u)=u$, $H(x,u)=(2-u^{p-1})x$; every fibre is linear with nonzero slope and is odd. The reduced polynomial for $h$ has total degree $p$. No polynomial of total degree at most $p-1$ induces the same function: their difference would have degree at most $p-1$ in each separate variable and vanish on all of $\mathbb F_p^2$, forcing the zero polynomial by applying the univariate root bound in each variable.

Both examples are actual bijections by their displayed tables, and both exist for every prime $p\ge5$.

# 6. Scope and verification

The four exclusions enlarge the structural classes known to satisfy the pointwise composite upper bound. The two-hole reduction uses the known bound at a smaller modulus when available; it leaves open the case of an extreme completion at a prime modulus. The affine neighbourhood covers arbitrary errors within the stated radius. The digit exclusions concern non-congruence-preserving families and use the older necessary strong complete property together with the arithmetic of the two digits. No assertion is made for permutations outside the stated hypotheses. In particular, the unrestricted prime-square upper bound in [2, Problem 33] for primes $p\ge7$ and the unrestricted residual composite case of [1, Conjecture 3.4] are not solved here.

The following standalone Python 3 verifier uses only exact finite operations. It enumerates all partial two-hole bijections in sizes 5 and 7 (using their unique odd completions as representatives), tests the explicit CRT strong-complete examples, the translated-cycle certificate, and the two digit examples and carry identities at small primes. These finite checks are illustrations, not foundations for the proofs.

# References

[1] R. M. Adin, N. Alon and Y. Roichman, *Circular sorting*, arXiv:2502.14398v2 (6 August 2025), listed as forthcoming in Israel Journal of Mathematics in the arXiv record. Conjecture 3.4, Lemma 3.5, Corollary 3.3, and Proposition 3.2. <https://arxiv.org/abs/2502.14398v2>; authors' revised PDF: <https://web.math.princeton.edu/~nalon/PDFS/cycsort7.pdf> (especially p. 11).

[2] P. Bastide, A. Bishnoi, C. Groenland, D. Gijswijt and R. Joshi, *Circular sorting, strong complete mappings and wreath product constructions*, arXiv:2510.18529v4 (13 December 2026). Theorem 3, Proposition 6, Lemmas 9–11, Proposition 12, Theorem 17, Lemma 26, Section 5, Section 6.1, and Problem 33. <https://arxiv.org/abs/2510.18529v4>; full version-specific text: <https://arxiv.org/html/2510.18529v4>.

# Exact finite verification code

```python
#!/usr/bin/env python3
"""Exact finite illustrations of the stated structural exclusions."""
from itertools import combinations, permutations
from math import gcd
from random import Random


def cycle_lengths(f):
    seen = set()
    out = []
    for x in range(len(f)):
        if x not in seen:
            y, length = x, 0
            while y not in seen:
                seen.add(y)
                length += 1
                y = f[y]
            out.append(length)
    return sorted(out)


def extreme(f):
    n = len(f)
    return all(cycle_lengths([(v+t) % n for v in f]) == [1, n-1]
               for t in range(n))


def partial_ok(f, holes):
    m = len(f)
    holes = set(holes)
    for t in range(m):
        arcs = {x: (f[x]+t) % m for x in range(m) if x not in holes}
        if sum(x == y for x, y in arcs.items()) > 1:
            return False
        for x in arcs:
            if arcs[x] == x:
                continue
            seen, y = {x}, arcs[x]
            while y in arcs and y not in seen:
                if arcs[y] == y:
                    break
                seen.add(y)
                y = arcs[y]
            if y == x:
                return False
    return True


for m in (5, 7):
    tested = passes = 0
    for f in permutations(range(m)):
        if (m-len(cycle_lengths(f))) % 2 == 0:
            continue
        is_extreme = extreme(f)
        for holes in combinations(range(m), 2):
            tested += 1
            if partial_ok(f, holes):
                assert is_extreme
                passes += 1
    print(f"two-hole size {m}: {tested} partial maps, {passes} satisfy hypothesis")


def strong(f):
    n = len(f)
    return all(len({(v+e*x) % n for x, v in enumerate(f)}) == n
               for e in (-1, 0, 1))


def preserves(f, d):
    return all(f[x] % d == f[x % d] % d for x in range(len(f)))


for q in (13, 17, 19, 23, 31):
    n = 5*q
    crt = {(x % 5, x % q): x for x in range(n)}
    f = []
    for x in range(n):
        a, b = x % 5, x % q
        f.append(crt[((2 if b == 0 else 3)*a % 5,
                      (2 if a == 0 else 3)*b % q)])
    assert strong(f) and not preserves(f, 5) and not preserves(f, q)
    bad = {x for x in range(n) if f[x] != 3*x % n}
    assert len(bad) == q+3 and 4*len(bad) < n and gcd(2, n) == 1
    A = {q, 2*q, 3*q, 4*q}
    z = next(z for z in range(n) if not {(x+z) % n for x in A} & bad)
    t = -2*z % n
    shifted = [(v+t) % n for v in f]
    assert all(shifted[(x+z) % n] == (3*x+z) % n for x in A)
    assert max(len(cycle_lengths([(v+t0) % n for v in f]))
               for t0 in range(n)) >= 3
    print(f"CRT n={n}: strong, neither congruence, errors={len(bad)}, intact cycle=4")


rng = Random(20270102)


def odd_permutation(p):
    m = (p-1)//2
    targets = list(range(1, m+1))
    rng.shuffle(targets)
    offset = rng.randrange(p)
    out = [offset]*p
    for x, y in enumerate(targets, 1):
        if rng.randrange(2):
            y = -y
        out[x] = (offset+y) % p
        out[-x] = (offset-y) % p
    assert len(set(out)) == p
    return out


def from_tables(p, Y, H):
    f = [None]*(p*p)
    for x in range(p):
        for u in range(p):
            i, j = x+p*Y[x][u], u+p*H[u][x]
            assert f[i] is None
            f[i] = j
    assert len(set(f)) == p*p and None not in f
    assert all(len({f[x+p*y] % p for y in range(p)}) == p
               for x in range(p))
    assert not preserves(f, p)
    return f


for p in (5, 7, 11, 13, 17):
    for r in range(p):
        assert sum((x+r) % p < x for x in range(p)) == r
        assert sum(x+(r-x) % p >= p for x in range(p)) == p-1-r
    for _ in range(20):
        Y = [odd_permutation(p) for x in range(p)]
        H = [odd_permutation(p) for u in range(p)]
        f = from_tables(p, Y, H)
        assert not strong(f)
        for r in range(p):
            A = sum(H[(x+r) % p][x] for x in range(p))
            B = sum(Y[x][(x+r) % p] for x in range(p))
            Bneg = sum(Y[x][(x-r) % p] for x in range(p))
            plus = sum(H[(r-x) % p][x]+Y[x][(r-x) % p]
                       for x in range(p))
            assert (plus+A+Bneg-2*sum(row[0] for row in Y+H)) % p == 0
            minus = sum(H[(x+r) % p][x]-Y[x][(x+r) % p]
                        for x in range(p))
            assert (minus-(A-B)) % p == 0
    # Low-degree but not centrally odd: swap 0 and 1 in the high output.
    g = [(x+pow(x-1, p-1, p)-pow(x, p-1, p)) % p for x in range(p)]
    assert g == [1, 0]+list(range(2, p))
    assert (g[1]+g[-1]-2*g[0]) % p != 0
    f = [y+p*g[x] for y in range(p) for x in range(p)]
    assert len(set(f)) == p*p and not preserves(f, p)
    assert len({(v-i) % (p*p) for i, v in enumerate(f)}) < p*p
    # Centrally odd but not low-degree: reduced polynomial has degree p.
    H = [[(2-pow(u, p-1, p))*x % p for x in range(p)] for u in range(p)]
    Y = [list(range(p)) for x in range(p)]
    assert not strong(from_tables(p, Y, H))
    print(f"prime {p}: carries, 20 odd-fibre tables, both distinct examples")
print("PASS: all finite illustrations; universal claims follow from the proofs.")
```
