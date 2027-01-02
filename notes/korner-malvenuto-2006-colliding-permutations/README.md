---
title: "An improved exponential lower bound for pairwise-colliding permutations"
date: "2027-01-02"
---

# Abstract

Two permutations of $[n]$ collide if their entries differ by exactly one in at least one common position. Let $T(n)$ be the maximum size of a pairwise-colliding family. A 60-row partial-permutation code, using the first-five-position rotation framework of Körner, Nair and Ng (2019) and a new ten-row local code, gives

$$
T(n)\ge 5T(n-4)+5T(n-5)+25T(n-8)+25T(n-9)
\qquad(n\ge11).
$$

It follows that the exponential growth rate is at least the unique root $\beta>1$ of $x^9-5x^5-5x^4-25x-25=0$, namely $\beta=1.8289574610\ldots$. Thus the permutation capacity is at least $\log_2\beta=0.8710215204\ldots$, strictly improving the previously known lower bound $0.8670855254\ldots$. The finite seed and every required collision are explicitly certified; the recursion is a proof for all indicated $n$. The exact central-binomial conjecture and the asymptotic capacity-one conjecture remain open here.

# 1. Statement and existing bounds

Write $S_n$ for the permutations of $[n]=\{1,\ldots,n\}$. Two distinct permutations $\pi,\sigma\in S_n$ **collide** if

$$
|\pi(i)-\sigma(i)|=1
$$

for some $i\in[n]$. Define $T(n)$ to be the largest cardinality of a family of pairwise-colliding permutations in $S_n$. The problem is the ordinary linear-path collision problem, not the variant with cyclic adjacency of the values.

Körner and Malvenuto [1, p. 7 of the author manuscript, following Proposition 4.7] proposed the exact formula

$$
T(n)=\binom{n}{\lfloor n/2\rfloor}.
\tag{1}
$$

The conjecture is numbered Conjecture 1 in the later paper by Körner, Malvenuto and Simonyi [2], and also Conjecture 1 in Körner, Nair and Ng [4, p. 2355]. Its upper bound is immediate: two colliding permutations have different parity patterns, so a pairwise-colliding family injects into the binary words with $\lceil n/2\rceil$ ones, whose number is the central binomial coefficient. We credit this established upper bound. The finite values through $n=9$ and the bounds $251\le T(10)\le252$ are reported in [4, Remark 1].

The weaker asymptotic problem [4, Conjecture 2] asserts

$$
\omega(L):=\limsup_{n\to\infty}\frac{\log_2 T(n)}{n}=1 .
\tag{2}
$$

Here $L$ is the infinite path on the integers, with edges between consecutive integers; the capacity formulation of [4] equals this quantity because every induced finite subgraph of $L$ on $n$ vertices is isomorphic to a subgraph of the path on $[n]$. In fact the displayed limsup is a limit: concatenation of a pairwise-colliding family on $[m]$ with a shifted pairwise-colliding family on $[n]$ gives $T(m+n)\ge T(m)T(n)$. The standard superadditivity argument applied to the logarithm, which is bounded above by $n$ by the parity bound, gives the assertion. The proof below would also imply the asserted lower bound directly using the limsup.

Brightwell et al. [3] had previously obtained the finite recursion $T(n)\ge5T(n-4)+9T(n-5)+3T(n-6)$ for $n\ge8$, as recalled in [4, Construction D]. In 2019, Körner, Nair and Ng [4, Theorem 1, pp. 2356--2358] gave the strictly improved recurrence

$$
T(n)\ge5\sum_{j=1}^{n-4}T(j)\qquad(n\ge6)
$$

and the lower bound

$$
\omega(L)\ge\log_2\alpha
=0.8670855254366\ldots,\qquad
\alpha^4-\alpha^3-5=0,\quad \alpha>1.
\tag{3}
$$

The old root is $\alpha=1.8239744561\ldots$. Their principal construction uses five cyclic rotations of the first five columns of a family of partial permutations, followed by arbitrarily long tails. We retain the rotation construction and its three skeletons, but replace the tail part with a different, finite local code. The new weighted certificate yields a strict improvement over the exact algebraic number $\alpha$, not merely over the rounded value $0.867$.

Other work treats cyclic collision or graph-different permutation codes on graphs with additional edges or isolates, e.g. [5,6]. No new result about those variants is asserted here. The targeted searches for the precise new recurrence and rate below, as well as the current status of the original problem, did not locate a matching prior statement.

# 2. The result

**Theorem.** For every integer $n\ge11$,

$$
T(n)\ge 5T(n-4)+5T(n-5)+25T(n-8)+25T(n-9).
\tag{4}
$$

Let $\beta$ be the unique real solution $x>1$ of

$$
x^9-5x^5-5x^4-25x-25=0 .
\tag{5}
$$

Then

$$
T(n)\ge\beta^{\,n-10}\quad(n\ge1),\qquad
\omega(L)\ge\log_2\beta> \log_2\alpha .
\tag{6}
$$

In particular $\beta=1.828957461028\ldots$ and $\log_2\beta=0.871021520424\ldots$. These are numerical approximations to the exact lower bound (5)--(6).

We give the complete proof in the next three sections. The only finite certificate is a small, explicitly specified family of partial permutations, not a search for optimal complete permutations.

# 3. Partial permutations and the new local code

A partial permutation is a finite row with distinct positive revealed entries and with blank entries (denoted $*$). Two partial permutations of the same length collide if there is a common position containing two revealed entries that differ by one. If they collide, all ways of filling their blanks preserve the collision.

An initial-segment partial permutation of cost $k$ reveals exactly the values $1,\ldots,k$, each once. A row of length at most $n$ can first be padded with blanks to length $n$, and its blanks then filled from left to right by the shifted entries $k+\pi(i)$ of a permutation $\pi$ of $[n-k]$. Any pairwise-colliding family of size $T(n-k)$ in the latter set supplies that many completions of the row, all mutually colliding. Two distinct partial rows that collide give disjoint families of completions, since the original witnessed positions force the completions to differ. Thus a collection of mutually colliding initial-segment rows of costs described by counts $c_k$ supplies the lower bound

$$
T(n)\ge\sum_k c_k T(n-k)
\tag{7}
$$

whenever the rows fit into $n$ positions and every $n-k\ge1$. This is the established recursive partial-permutation framework (see [4, Section I-B]).

## 3.1. Local code of ten rows

Use seven local slots numbered $0,1,\ldots,6$. Specify a partial permutation by its **inverse-position tuple** $(p_1,\ldots,p_j)$: the entry $a$ is written into slot $p_a$, for $1\le a\le j$, and the other slots are blank. For example, $(5,0,2,6,4)$ is the row $(2,*,3,*,5,1,4)$ on the seven slots.

The new local family consists of these ten tuples in order:

$$
\begin{array}{c|l}
i & (p_1,\ldots,p_j)\\ \hline
1 &(5,0,2,6,4)\\
2 &(1,4,6,3)\\
3 &(1,5,2,6)\\
4 &(1,3,4,2)\\
5 &(4,0,6,3,2)\\
6 &(2,0,3,5,6)\\
7 &(1,2,3,5)\\
8 &(3,0,4,2,5)\\
9 &(1,6,5,4)\\
10&(6,0,5,4,3)
\end{array}
\tag{8}
$$

Exactly five tuples have length four and five have length five. The components in each tuple are distinct and belong to the set of available slots. Importantly, every tuple satisfies

$$
p_1=1\quad\text{or}\quad p_2=0 .
\tag{9}
$$

All ten local rows are pairwise-colliding. For a completely transparent finite certificate, the following lists give, for row $i$, the one-based index of the first revealed collision with each later row $i+1,\ldots,10$ in succession (that index is one more than the local slot number).

$$
\begin{array}{c|l}
1&7,6,3,7,7,3,3,5,5\\
2&7,5,5,4,4,5,7,4\\
3&3,7,7,3,3,6,6\\
4&3,4,4,4,5,5\\
5&4,4,3,7,4\\
6&3,6,6,6\\
7&6,6,6\\
8&5,5\\
9&7
\end{array}
\tag{10}
$$

For instance, the first local row has value $4$ at slot $6$ and the second row has value $3$ at that slot, certifying the first listed witness. The 45 entries of (10) are verified directly from (8) by placing the labels in their indicated slots. This table is also independently recomputed by the supplied verifier.

# 4. Building a 60-row code

Work in eleven global positions numbered $1,\ldots,11$. Start with the following three partial permutations, all padded on the right by blanks:

$$
\begin{split}
A&=(1,2,4,3,*,*,*,*,*,*,*),\\
B&=(1,2,5,*,3,4,*,*,*,*,*),\\
C&=(1,2,*,4,3,*,*,*,*,*,*).
\end{split}
\tag{11}
$$

Their initial five-position skeletons and rotations are inherited from Körner, Nair and Ng [4, Theorem 1 and the displayed families $\mathcal N_i$]. The next step is a substitution in the blanks of $C$ in place of the old infinite tail construction.

## 4.1. A single group of twelve rows

Retain $A$ and $B$. In the seven blank slots of $C$, indexed in the order of global positions

$$
(3,6,7,8,9,10,11),
\tag{12}
$$

place each of the ten local rows (8), shifting each revealed local value by $4$. Thus the local value $a$ is placed as $4+a$ in the global position corresponding to $p_a$. Each of the resulting ten rows, denoted $C_i$, reveals the first $4+j$ positive integers exactly once, where $j$ is the length of the corresponding tuple. Consequently there are five such rows of cost $8$ and five of cost $9$. The original two rows $A,B$ have costs $4,5$. This gives a group of twelve rows.

We verify all types of collision inside this group:

1. $A$ collides with $B$ at global position $3$, with entries $4$ and $5$.
2. $A$ collides with every $C_i$ at global position $4$, with entries $3$ and $4$.
3. By (9), in $C_i$ either local value $1$ is in local slot $1$ or local value $2$ is in local slot $0$. In the first case, global position $6$ has value $5$ in $C_i$, versus $4$ in $B$; in the second case, global position $3$ has value $6$ in $C_i$, versus $5$ in $B$. Thus $B$ collides with every $C_i$.
4. The $C_i$ collide pairwise because their fillings of the common slots (12) are translations by $4$ of the mutually colliding local rows. The witness table (10) applies unchanged to local slot indices.

In particular the twelve rows are distinct.

## 4.2. Collisions between groups

For $s=0,1,2,3,4$, let $R_s$ be the operation of rotating only the first five positions of a global row to the right by $s$, leaving the other six positions unchanged. Apply all five rotations to the twelve-row group. This gives the promised sixty rows; we show that every two rows from different groups collide using only the first five positions.

The first-five-position skeletons of $A,B,C$ are

$$
a=(1,2,4,3,*),\qquad
b=(1,2,5,*,3),\qquad
c=(1,2,*,4,3).
$$

Each $C_i$ restricts to an extension of $c$: it may have filled the blank in the third position, without changing any revealed entries of $c$. The following four $3\times3$ matrices give the first witnessed position for comparing an unrotated skeleton (matrix row indexed in the order $a,b,c$) with a right-rotated skeleton (matrix column in the order $a,b,c$):

$$
\begin{array}{c|c}
s& (w_{X,Y,s})_{X,Y\in\{a,b,c\}} \\ \hline
1&\begin{pmatrix}2&2&2\\2&2&2\\2&2&2\end{pmatrix}\\
2&\begin{pmatrix}4&2&2\\5&2&2\\5&2&2\end{pmatrix}\\
3&\begin{pmatrix}2&3&3\\2&5&5\\2&5&5\end{pmatrix}\\
4&\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}
\end{array}
\tag{13}
$$

Every entry gives two revealed values with difference one by direct inspection of the three skeletons. For example $a$ and the right shift of $a$ by two are $(1,2,4,3,*)$ and $(3,*,1,2,4)$, so global position $4$ is a witness. The earlier rotations from [4] ensure exactly this cross-group property; (13) makes it explicit for the present certificate.

Any two rows from rotation groups $s,t$ with $s\ne t$ can be rotated back simultaneously by $-s$ for the collision test, reducing to one of the nonzero relative shifts in (13). Their possible extra filled positions cannot destroy a witnessed skeleton collision. This proves that every pair of rows from different groups collides. Within one rotation group the collision properties of Section 4.1 are preserved by that same permutation of the coordinates.

Thus the sixty rows are distinct and pairwise-colliding on revealed entries, with counts

$$
(c_4,c_5,c_8,c_9)=(5,5,25,25).
\tag{14}
$$

All have length eleven and positive revealed values forming an initial segment. The accompanying verifier directly checks all $\binom{60}{2}=1770$ pairs of full eleven-position partial rows, without relying on the division into groups. Their first witnessed positions, in order from positions $1$ through $11$, have multiplicities

$$
(436,436,304,172,172,25,45,45,45,45,45),
$$

summing to $1770$.

# 5. Universal recurrence and strict capacity improvement

Let $n\ge11$. Pad each of the sixty rows to length $n$ with blanks. They all have at most nine revealed entries, and every missing value set is exactly $\{k+1,\ldots,n\}$ for the corresponding cost $k$. Apply the completion construction (7) using (14). The resulting family consists entirely of permutations of $[n]$, and collisions are guaranteed inside each row's family by the choice of shifted colliding completions, and between different rows by the collision certificates. Its size is the right-hand side of (4), proving (4) for every indicated $n$.

To pass to the exponential rate, put

$$
F(x)=5x^{-4}+5x^{-5}+25x^{-8}+25x^{-9}.
$$

It is continuous and strictly decreasing on $x>0$, with $F(1)=60>1$ and $F(2)<1$. Hence its unique positive root of $F(x)=1$ lies between one and two. Multiplication by $x^9$ gives (5); this root is $\beta$.

For $1\le n\le10$, the trivial nonempty family shows $T(n)\ge 1\ge\beta^{n-10}$. Suppose the inequality holds for all smaller positive integers and $n\ge11$. Because each index on the right-hand side of (4) is in that range, we have

$$
\begin{split}
T(n)
&\ge5\beta^{n-4-10}+5\beta^{n-5-10}
  +25\beta^{n-8-10}+25\beta^{n-9-10}\\
&=\beta^{n-10} F(\beta)
=\beta^{n-10}.
\end{split}
$$

Induction proves the uniform lower bound in (6). Taking the logarithm divided by $n$ gives the asserted lower bound on capacity.

Finally, strict improvement over (3) can be verified entirely rationally. Set

$$
x_0=\frac{18289}{10000}.
$$

The old polynomial $p(x)=x^4-x^3-5$ is strictly increasing for $x\ge1$ (its derivative is $x^2(4x-3)>0$ there). At $x_0$ we have the exact value

$$
p(x_0)=\frac{707478989035441}{10^{16}}>0.
$$

Thus $\alpha<x_0$. The new polynomial is

$$
P(x)=x^9-5x^5-5x^4-25x-25=x^9(1-F(x)).
$$

Its exact value at $x_0$ is

$$
P(x_0)=
-\frac{40202323563650924479456695725086991}{10^{36}}<0 .
$$

Hence $F(x_0)>1$, so $x_0<\beta$ by strict monotonicity. These exact signed evaluations prove $\alpha<\beta$; the decimal approximations in the abstract are not needed for the inequality. For additional scale, direct rational evaluations at $1.8289574$ and $1.8289575$ give respectively negative and positive signs for $P$, enclosing the new root. We conclude the theorem. $\square$

# 6. Scope, provenance, and reproducibility

The new contribution is the local ten-row code (8), its substitution into the established three-skeleton and five-rotation construction, and the resulting exact universal recurrence and strictly improved capacity lower bound. This uses a finite certificate as a reusable recursive rule, not finite experimentation to suggest asymptotic behavior. The supplied verifier recomputes the 45 local witnesses, all cross-rotation skeleton tests, all 1770 global pairwise collisions, exact cost multiplicities and rational signs, as well as small illustrative families of complete permutations built by the same recursion.

This is a partial advance on the 2006 conjecture (1) and the 2019 asymptotic Conjecture 2 (2). It neither proves equality with the central binomial coefficient for all $n$, nor capacity one, nor makes a claim about the exact unresolved finite values such as $T(10)$. The asymptotic bound is on the ordinary path problem, with no reliance on cyclic collision or other graph families.

This is AI-assisted exploratory mathematics, independently checked within the research team. Separate final source audits precede public release. No external peer review or absolute priority is claimed.

# References

[1] J. Körner and C. Malvenuto, "Pairwise colliding permutations and the capacity of infinite graphs," *SIAM Journal on Discrete Mathematics* 20(1) (2006), 203--212. DOI: [10.1137/050632877](https://doi.org/10.1137/050632877). [Author manuscript](https://www1.mat.uniroma1.it/people/malvenuto/RevisedPermColl.pdf), p. 7, conjecture following Proposition 4.7.

[2] J. Körner, C. Malvenuto and G. Simonyi, "Graph-different permutations," *SIAM Journal on Discrete Mathematics* 22(2) (2008), 489--499. DOI: [10.1137/070692686](https://doi.org/10.1137/070692686); [arXiv:0709.4387v1](https://arxiv.org/abs/0709.4387v1), Conjecture 1.

[3] G. Brightwell, G. Cohen, E. Fachini, M. Fairthorne, J. Körner, G. Simonyi and Á. Tóth, "Permutation capacities of families of oriented infinite paths," *SIAM Journal on Discrete Mathematics* 24(2) (2010), 441--456. Proposition 19, earlier numerical bound as quoted and reproduced in [4, Construction D].

[4] J. Körner, C. Nair and D. Ng, "On the size of pairwise-colliding permutations," *2019 IEEE International Symposium on Information Theory (ISIT)*, pp. 2354--2358. DOI: [10.1109/ISIT.2019.8849602](https://doi.org/10.1109/ISIT.2019.8849602). [Author PDF](https://davidng-dn.github.io/papers/colliding_permutation.pdf): Proposition 1, Conjectures 1--2, Remark 1, Construction D, and Theorem 1. The five cyclic rotations and the three skeletons used in Section 4 are credited to this source; the older exponent is compared to its exact characteristic root.

[5] G. Cohen and C. Malvenuto, "Cyclic colliding permutations," *Electronic Notes in Discrete Mathematics* 40 (2013), 223--227. [Author PDF](https://www1.mat.uniroma1.it/people/malvenuto/CyclicColliding.pdf). Related distinct finite problem.

[6] L. Golowich, C. Kim and R. Zhou, "Maximum Size of a Family of Pairwise Graph-Different Permutations," *Electronic Journal of Combinatorics* 24(4) (2017), #P4.22. DOI: [10.37236/6885](https://doi.org/10.37236/6885); [arXiv:1702.08579](https://arxiv.org/abs/1702.08579). Related graph-different families beyond the path case.

# Appendix: standalone verifier

The code below is included verbatim in the accompanying script.

```python
#!/usr/bin/env python3
"""Exact certificate of the finite code and its recurrence."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

# Zero-based inverse positions of labels 1,2,... in seven local slots.
LOCAL = [
    (5, 0, 2, 6, 4),
    (1, 4, 6, 3),
    (1, 5, 2, 6),
    (1, 3, 4, 2),
    (4, 0, 6, 3, 2),
    (2, 0, 3, 5, 6),
    (1, 2, 3, 5),
    (3, 0, 4, 2, 5),
    (1, 6, 5, 4),
    (6, 0, 5, 4, 3),
]


def witness(a, b):
    # One-based first coordinate of a revealed collision, or zero.
    return next((i for i, (x, y) in enumerate(zip(a, b), 1)
                 if x and y and abs(x-y) == 1), 0)


def rotate(r, s):
    # Right shift only the first five positions.
    return r if s == 0 else r[5-s:5] + r[:5-s] + r[5:]


local_rows = []
for t in LOCAL:
    assert len(set(t)) == len(t) and all(0 <= j <= 6 for j in t)
    assert t[0] == 1 or t[1] == 0
    a = [0]*7
    for v, pos in enumerate(t, 1):
        a[pos] = v
    local_rows.append(tuple(a))
assert Counter(map(len, LOCAL)) == {4: 5, 5: 5}
print("Local costs:", sorted(Counter(map(len, LOCAL)).items()))
for i, a in enumerate(local_rows, 1):
    w = [witness(a, b) for b in local_rows[i:]]
    assert all(w)
    print("Local witnesses row", i, w)
assert sum(len(local_rows)-i for i in range(1, 11)) == 45

# The previously used KNN skeletons.
A = (1, 2, 4, 3, 0) + (0,)*6
B = (1, 2, 5, 0, 3, 4) + (0,)*5
C = (1, 2, 0, 4, 3) + (0,)*6
skeletons = [A[:5], B[:5], C[:5]]
for s in range(1, 5):
    w = [[witness(a, rotate(b, s)) for b in skeletons]
         for a in skeletons]
    assert all(all(z) for z in w)
    print("Cross rotation", s, w)

# Slots 0..6 correspond to global positions 3,6,7,8,9,10,11.
slots = [2, 5, 6, 7, 8, 9, 10]
base = [A, B]
for t in LOCAL:
    a = list(C)
    for v, pos in enumerate(t, 5):
        a[slots[pos]] = v
    assert witness(a, A) and witness(a, B)
    base.append(tuple(a))

rows = [rotate(a, s) for s in range(5) for a in base]
assert len(rows) == len(set(rows)) == 60
cost = []
for a in rows:
    revealed = sorted(x for x in a if x)
    k = len(revealed)
    assert len(a) == 11 and revealed == list(range(1, k+1))
    cost.append(k)
coeff = Counter(cost)
assert coeff == {4: 5, 5: 5, 8: 25, 9: 25}
hist = Counter(witness(a, b) for a, b in combinations(rows, 2))
assert 0 not in hist and sum(hist.values()) == 1770
assert [hist[i] for i in range(1, 12)] == [
    436, 436, 304, 172, 172, 25, 45, 45, 45, 45, 45]
print("Global costs:", sorted(coeff.items()))
print("Global first witnesses:", sorted(hist.items()))
print("All 1770 distinct pairs collide on revealed entries.")

def old_polynomial(x):
    return x**4-x**3-5


def new_polynomial(x):
    return x**9-5*x**5-5*x**4-25*x-25


def surplus(x):
    return sum(Fraction(a)/x**k for k, a in coeff.items())-1


x = Fraction(18289, 10000)
assert old_polynomial(x) > 0 and surplus(x) > 0
assert new_polynomial(x) == -surplus(x)*x**9 < 0
print("x =", x)
print("old polynomial =", old_polynomial(x))
print("new polynomial =", new_polynomial(x))
print("new weighted sum minus one =", surplus(x))
lo, hi = Fraction(18289574, 10**7), Fraction(18289575, 10**7)
assert new_polynomial(lo) < 0 < new_polynomial(hi)
assert surplus(lo) > 0 > surplus(hi)
print("new root in (1.8289574, 1.8289575), exact rational signs")

# Illustrative complete permutations generated from the proved recurrence.
# Only the identity permutation is used at sizes 1 through 10.
families = {n: [tuple(range(1, n+1))] for n in range(1, 11)}
for n in range(11, 17):
    out = []
    for a, k in zip(rows, cost):
        for p in families[n-k]:
            fill = iter(v+k for v in p)
            out.append(tuple(v if v else next(fill)
                             for v in a+(0,)*(n-11)))
    assert len(out) == len(set(out))
    assert len(out) == sum(a*len(families[n-k])
                           for k, a in coeff.items())
    assert all(sorted(p) == list(range(1, n+1)) for p in out)
    assert all(witness(a, b) for a, b in combinations(out, 2))
    families[n] = out
    print("n =", n, "complete code size =", len(out))
print("PASS")
```
