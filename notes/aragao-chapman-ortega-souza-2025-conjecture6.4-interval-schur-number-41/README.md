---
title: "The four-color interval Schur number is 41"
date: "2 January 2027"
---

## Abstract

Aragão, Chapman, Ortega and Souza, Conjecture 6.4 of *On the number of monochromatic solutions to multiplicative equations* (Combinatorica 45 (2025), article 64), predicts that the interval Schur number $I(r)$ equals the ordinary Schur number $S(r)$ for every number of colors $r$. Their earlier estimates give $41=S^*(4)\leq I(4)\leq S(4)=45$. We prove the exact value

$$
\boxed{I(4)=41<45=S(4).}
$$

The upper bound is a finite rational obstruction: the 161 numbers $j/4$ for $4\leq j\leq 164$ cannot be partitioned into four sum-free sets. We give a complete, deterministic integer-arithmetic enumeration of this obstruction, using all 10,496 four-color partitions of the half-grid anchor interval up to color renaming. The old strong integer coloring provides the matching lower bound for the entire half-open real interval $[1,41)$. Thus the computation settles a question about arbitrary real colorings, not just colorings on a particular mesh. The conjecture is false at four colors. We make no claim about the remaining interval Schur numbers or the sharp exponent for the five-color multiplicative problem.

## 1. The conjecture and its exact conventions

For positive integers $m\leq N$, write $[m,N]_{\mathbb Z}=\{m,m+1,\ldots,N\}$. A set of positive real numbers is sum-free if it contains no triple $x,y,z$ with $x+y=z$. We allow $x=y$, so in particular a number and its double cannot be in the same color class. An $r$-coloring is any assignment of one of $r$ labels to each element; some classes may be empty. No regularity condition is required for real colorings.

We use the notation and least-forcing convention of [1, Introduction and Sections 4.1, 6.3]:

* $S(r)$ is the least positive integer $N$ for which $[1,N]_{\mathbb Z}$ has no sum-free $r$-coloring.
* $S^*(r)$ is the least positive integer $N$ for which $[1,N]_{\mathbb Z}$ has no $r$-coloring simultaneously avoiding monochromatic $x+y=z$ and $x+y+1=z$.
* $I(r)$ is the infimum of real $T\geq1$ such that each $r$-coloring of the closed real interval $[1,T]$ contains a monochromatic solution of $x+y=z$.

Some older Schur-number sources use the largest colorable endpoint, one less than $S(r)$. In that convention the four-color Schur number is 44 [3, 4]; throughout this note we use $S(4)=45$.

The ordinary integer embedding gives $I(r)\leq S(r)$. Lemma 4.2 of [1] also shows $S^*(r)\leq I(r)$ by lifting a strongly sum-free integer coloring to half-open unit intervals. Lemma 4.1 establishes the half-open formulation, including existence of a sum-free coloring of $[1,I(r))$. Their Lemma 4.3 determines $I(1),I(2),I(3)$ as $2,5,14$, respectively, equal to the corresponding Schur numbers. Section 4.2 establishes $S^*(4)=41$ by computer search, whereas the old ordinary value is $S(4)=45$. Their Conjecture 6.4 in Section 6.3 asserts equality $I(r)=S(r)$ in general.

**Theorem 1 (real four-color number).** Every four-coloring of the closed real interval $[1,41]$ has a monochromatic solution to $x+y=z$, while the half-open interval $[1,41)$ admits a sum-free four-coloring. Consequently $I(4)=41$ and Conjecture 6.4 of [1] is false.

We will prove the closed-interval assertion by the following more specific statement.

**Theorem 2 (finite rational obstruction).** There is no sum-free four-coloring of $[4,164]_{\mathbb Z}$.

The proof of Theorem 2 is computational, by a complete search with a proved invariant and explicit symmetry reduction. All arithmetic is exact. The code at the end of this note is identical to the accompanying standalone verifier. Its terminal counts are reproducible; they are not inferred from a numerical relaxation or a solver's opaque status.

## 2. The previously known lower bound

For clarity, an explicit specialization of the published strong-color templates [1, Equation (4.7)] is

$$
\begin{aligned}
R={}&\{1,4,7,10,13,16,19,22,25,28,31,34,37,40\},\\
B={}&\{2,3,11,12,20,21,29,30,38,39\},\\
G={}&\{5,6,8,9,32,33,35,36\},\\
P={}&\{14,15,17,18,23,24,26,27\}.
\end{aligned}
$$

These four classes partition $[1,40]_{\mathbb Z}$. For $R$, all residues modulo three are one, so neither a sum nor a sum plus one can again be in $R$. For $B$, the residues modulo nine are two or three, and the residues of the two possible expressions lie between four and seven. For $G$, the residues modulo 27 are in $\{5,6,8,9\}$, whereas the two possible expressions have residues between ten and nineteen. For $P$, a sum of two elements is at least 28 while its maximum is 27. Thus every class avoids both expressions.

Give a real number $x\in[1,41)$ the color of $\lfloor x\rfloor$ in this partition. If $x+y=z$, then

$$
\lfloor z\rfloor=\lfloor x\rfloor+\lfloor y\rfloor
\quad\text{or}\quad
\lfloor z\rfloor=\lfloor x\rfloor+\lfloor y\rfloor+1.
$$

No equality can be monochromatic. In particular every smaller closed interval $[1,T]$ with $T<41$ is colorable, so $I(4)\geq41$. This lower bound, including its lifting mechanism, is due to [1], not a new part of the result. We give the explicit partition so that the lower certificate and its half-open endpoint can be checked independently.

## 3. An exact search for the upper bound

### 3.1. The anchor reduction

Suppose that the integers $4,5,\ldots,164$ have a sum-free four-coloring. The even elements give a sum-free coloring of $2,3,\ldots,82$ by dividing their arguments by two. Conversely, to exclude the large interval it suffices to enumerate every sum-free coloring of $[2,82]_{\mathbb Z}$ up to global color permutation, double the values in each such coloring, and test all ways of coloring the remaining odd elements of $[4,164]_{\mathbb Z}$.

This reduction discards no coloring: the restriction of a sum-free coloring to any subset is sum-free, and multiplication or division by two respects all additive equations, including those with equal summands. If the restricted labeled coloring is a permutation of an enumerated anchor, apply that same permutation to the full coloring. It would then be an extension of the corresponding tested anchor. The extension tests may use all four labels, whether or not every label occurs in an anchor.

The main enumeration treats the smaller interval with no prescribed colors. The extension search treats the 81 even values as prescribed and the 80 odd values as unassigned. Both searches use the same exact recursive procedure described next.

### 3.2. Exact invariant of the recursive procedure

Fix an integer interval $V=[m,N]_{\mathbb Z}$ with $m\geq1$. For each color label $c$ from zero to three, let $C_c$ be the set of values already assigned that label. Let $U$ be the unassigned set. Require all $C_c$ to be sum-free. A value $v\in U$ is forbidden in color $c$ precisely when adding $v$ to $C_c$ would create an additive triple in that class.

For each label use the following integer masks:

$$
G_c=\sum_{x\in C_c}2^x,\qquad
R_c=\sum_{x\in C_c}2^{N-x}.
$$

The mask $B_c$ encodes the set of forbidden values on $U$. Its bits on already assigned values and outside $V$ are immaterial. Initially all masks are zero and $U=V$.

When an allowable unassigned value $v$ is placed in color $c$, the class acquires $v$. The newly forbidden unassigned values in that color must complete a triple with $v$ and one or more already assigned values. They are exactly the following candidates, restricted to the unassigned domain:

$$
v+x,\quad x-v,\quad v-x\quad(x\in C_c),
\qquad 2v,\quad v/2\ \text{if }v\text{ is even}.
$$

The first three types arise from a sum with distinct assigned operands or its rearrangements, and the last two cover the repeated-summand equations. The old forbidden values remain forbidden. The class containing the new value remains sum-free because $v$ was allowable. No other color mask changes.

In the bit operations of the verifier the sum candidates are $G_c$ shifted left by $v$, the differences $x-v$ are $G_c$ shifted right by $v$, and the differences $v-x$ are $R_c$ shifted right by $N-v$. A right shift discards negative exponents. The explicit mask for $2v$ and the integral $v/2$ accounts for equal summands. All those operations use the masks *before* adding $v$. Their bitwise union with the old $B_c$ implements exactly the preceding candidate set. Updating $G_c$ and $R_c$ then records the new assigned value. This proves the invariant inductively. The computation subsequently reads forbidden bits only for values in $U$; no truncation of the sum and difference masks is required.

To restore a branch, the procedure restores the three previous masks of the one changed color. The unassigned mask is passed as an integer to the recursive call, with the selected bit removed. Thus other states are unaffected and the invariant also holds on backtracking.

### 3.3. Exhaustiveness and symmetry

If $U$ is empty, the assignment is complete. If some element of $U$ is forbidden in all four colors, no extension is possible and the branch terminates. Otherwise choose an unassigned element with the fewest allowable colors, breaking ties by the least integer. The implementation finds it by the masks of values forbidden in at least three, at least two, and at least one color, in that order, using $U$ itself if none of those sets is nonempty.

With prescribed anchors we allow all four color labels. Without prescribed colors, we have initially used zero labels; at each step we try every allowable previously used label, and at most the next new label. To see why this is exhaustive, consider any extension to a full valid partition. If the selected value belongs to a previously used color, that branch is tested. If it belongs to a color not yet used, permute the unused labels so that it belongs to the next one. This permutation fixes the assignments made so far. Since the variable-selection rule is invariant under color permutations (it counts forbidden labels), this procedure also gives exactly one search path for each valid partition modulo renaming. At any node the same argument applies to each of its complete extensions. Each recursive step removes one unassigned value, so the search terminates. This establishes correctness independently of the choice of branch order.

In anchor enumeration mode a complete assignment is collected rather than used to stop the search. After a branch is undone the search continues through all its other allowable labels. In extension mode a complete assignment would immediately return success. Initialization of a prescribed anchor uses the same exact mask updates, with each assigned value removed from $U$.

We record recursive-call counts, not just complete assignments. Those counts depend on the search order; the enumeration of normalized complete anchors and the nonexistence of an extension are invariant. There is no timeout, randomization, cutoff, or heuristic deletion of any legal branch.

### 3.4. Exact enumeration and replay

The deterministic code in Section 6 gives the following counts:

| Search | Recursive calls | Complete normalized anchors or successful extensions |
|:---|---:|---:|
| All colorings of $[2,82]_{\mathbb Z}$ | 10,314,604 | 10,496 |
| Extensions of their doubled anchors on $[4,164]_{\mathbb Z}$ | 323,013 | 0 |

In addition to the enumeration, every collected anchor is independently checked in the code by directly testing all pairs in each color class. The code checks that the 10,496 anchors are pairwise distinct as unlabeled partitions. The extension phase initializes every one of these anchors in the larger domain. It terminates only after every prescribed-anchor search has returned failure. Hence the reported zero, together with the invariant and exhaustiveness proved above, establishes Theorem 2.

For an internal cross-check, the computation was also carried out with two separate implementations and differing search orders. One used explicit constraints for distinct triples and for the pairs consisting of a value and its double, eliminating forbidden colors by singleton propagation. That search found all 10,496 normalized anchors in 1,886,694 recursive calls and no successful doubled-anchor extension in 44,980 calls. Another used an optimized sum-and-difference mask search, obtaining the same number of anchors in 3,807,481 calls and zero extensions in 110,952 calls. These are independent implementation checks, not independent published or peer-reviewed results. The complete runnable certificate provided here is the search above, without dependence on either of the other implementations or on external data files.

## 4. From the finite obstruction to the real number

Let $c$ be an arbitrary four-coloring of the closed interval $[1,41]$. Restrict it to the finite subset

$$
\left\{\frac j4:4\leq j\leq164,\ j\in\mathbb Z\right\}.
$$

Define the integer coloring $d(j)=c(j/4)$ on $[4,164]_{\mathbb Z}$. By Theorem 2 there exist integers $u,v,w$ of the same color with $u+v=w$. Then $u/4+v/4=w/4$ is monochromatic in the original real coloring. This proof requires no measurability or interval structure of $c$.

Therefore the endpoint 41 itself is forcing. Section 2 gives a sum-free four-coloring on the entire half-open interval below that endpoint, so $I(4)=41$. Since $S(4)=45$ in the convention of [1], their Conjecture 6.4 fails at $r=4$. In particular the separation is witnessed by a finite subset of rational numbers, but the result concerns all real colorings.

We can also express the result using the least-forcing integer endpoint $D_r(m)$, defined by

$$
D_r(m)=\min\{N\geq m:\ [m,N]_{\mathbb Z}
\text{ has no sum-free }r\text{-coloring}\}.
$$

The floor-extension coloring of Section 2 restricts after scaling to a coloring of $[4,163]_{\mathbb Z}$. Together with Theorem 2, this gives $D_4(4)=164$. As a small additional check, the accompanying code verifies an explicit ordinary coloring of $[2,83]_{\mathbb Z}$ and excludes $[2,84]_{\mathbb Z}$ by extending the same anchors without doubling (10,496 recursive calls, zero extensions), so $D_4(2)=84$. This last ordinary coloring is not a certificate for a full real interval beyond 41, and we use no such inference.

## 5. Historical relation and scope

Abbott and Hanson [2, Section 4] already study the truncated integer problem, using as parameter the largest colorable interval length rather than its least forcing endpoint. Their function $f(m,r)$ is the largest nonnegative integer $L$ for which $[m,m+L]_{\mathbb Z}$ is sum-free $r$-colorable. Thus, when the endpoint exists, $D_r(m)=m+f(m,r)+1$. Their bounds, in our notation, give $mS^*(r)\leq D_r(m)\leq mS(r)$ (see their equation (4.1) and Theorem 4.2). Their strong Schur-number recurrence, Theorem 4.1, is credited explicitly in [1, Theorem 6.3]. The associated discretization and strong-color lifting are old, and no priority is claimed for them.

There is a source-access caveat concerning [2, p. 183]. The searchable text of the old scanned paper contains an apparently incompatible statement of equality in the upper bound for $m=1,2,3$. Taken literally for arbitrary numbers of colors, its $m=2$ instance with four colors would imply $D_4(2)=90$, whereas the exact integer checks here give $D_4(2)=84$. We have not been able to inspect the underlying scan visually or the earlier thesis cited in that paragraph, and cannot determine whether that indexed wording is a printed variable error, a transcription error, or needs a qualification. We do not rely on it, claim a corrected printed reading, or claim definitive historical priority. The accessible 2025 primary source [1, Sections 4.2 and 6.3] explicitly treats the interval value at four colors as lying between 41 and 45 and poses the general equality as a conjecture.

A bounded review of the cited sources and later searches for the exact four-color real interval problem did not identify an earlier matching quarter-grid proof or exact value. Adjacent work includes the ordinary integer Schur-number computations [3, 4] and, for instance, two-color off-diagonal continuous Rado numbers [5]. The numerical conventions, endpoints, number of colors and additive equations matter in comparing such results. The search does not establish absolute originality, and the current note has not undergone external refereeing.

The new conclusion here is the exact interval constant at four colors and the negative answer to the all-colors equality conjecture. It does not determine $I(r)$ for $r\geq5$. It also does not settle the sharp exponent in the five-color multiplicative counting problem of [1]: their Theorem 1.1 already gives a lower bound with exponent $1/45$, while Section 4.2 and Equation (4.8) already give a coloring with an upper bound of order $N^{1/41}\log N$. The equality $I(4)=41$ fixes the parameter in their general interval-based upper bound, but supplies no new numerical improvement to these exponent bounds.

## 6. Reproducible exact verifier

Run the accompanying script with Python 3, using the standard library only:

`python3 verify.py`

The script enumerates all anchors and all their extensions, checks the explicit lower certificates, and prints the exact counts. The exhaustive proof is the correspondence between search and colorings from Sections 3 and 4. The script is not a floating-point experiment or a sample of colorings. It reads no input files, uses no network access, and requires no solver package. Run it without the Python optimization flag, so its assertions remain enabled.

```python
"""Exact standard-library certificate for the four-color quarter-grid obstruction."""


def interval_mask(m, n):
    return (1 << (n + 1)) - (1 << m)


class Search:
    def __init__(self, m, n):
        self.U0 = interval_mask(m, n)
        self.reverse = [1 << (n - v) for v in range(n + 1)]
        self.double_half = [
            ((1 << (2 * v)) |
             ((1 << (v // 2)) if v % 2 == 0 else 0)) & self.U0
            for v in range(n + 1)
        ]
        self.n = n
        self.nodes = 0
        self.G = [0] * 4
        self.R = [0] * 4
        self.B = [0] * 4

    def put(self, c, v):
        g, r, b = self.G[c], self.R[c], self.B[c]
        bit = 1 << v
        assert not b & bit
        self.G[c] = g | bit
        self.R[c] = r | self.reverse[v]
        self.B[c] = (b | (g << v) | (g >> v)
                     | (r >> (self.n - v)) | self.double_half[v])
        return g, r, b

    def undo(self, c, previous):
        self.G[c], self.R[c], self.B[c] = previous

    def dfs(self, U, used, collect=None):
        self.nodes += 1
        if not U:
            if collect is not None:
                collect.append(tuple(self.G))
                return False  # enumerate every complete assignment
            return True

        b0, b1, b2, b3 = self.B
        if U & b0 & b1 & b2 & b3:
            return False
        # Choose a value with the fewest available colors, ties by value.
        S = U & ((b0 & b1 & b2) | (b0 & b1 & b3) |
                 (b0 & b2 & b3) | (b1 & b2 & b3))
        if not S:
            S = U & ((b0 & b1) | (b0 & b2) | (b0 & b3) |
                     (b1 & b2) | (b1 & b3) | (b2 & b3))
        if not S:
            S = U & (b0 | b1 | b2 | b3)
        if not S:
            S = U
        bit = S & -S
        v = bit.bit_length() - 1
        # Previously unused color labels are interchangeable.
        for c in range(min(4, used + 1)):
            if self.B[c] & bit:
                continue
            previous = self.put(c, v)
            ok = self.dfs(U ^ bit, max(used, c + 1), collect)
            self.undo(c, previous)
            if ok:
                return True
        return False

    def extend(self, anchor, scale):
        # Prescribe the entire (scaled) anchor, then search the other values.
        assert self.G == self.R == self.B == [0] * 4
        U = self.U0
        initial = []
        for c, mask in enumerate(anchor):
            while mask:
                bit = mask & -mask
                mask ^= bit
                v = scale * (bit.bit_length() - 1)
                bit_v = 1 << v
                assert U & bit_v
                initial.append((c, self.put(c, v)))
                U ^= bit_v
        result = self.dfs(U, 4)
        for c, previous in reversed(initial):
            self.undo(c, previous)
        assert self.G == self.R == self.B == [0] * 4
        return result


def check_coloring(m, n, parts, strong=False):
    flat = [x for part in parts for x in part]
    assert sorted(flat) == list(range(m, n + 1))
    assert len(parts) == 4
    for part in parts:
        S = set(part)
        for x in S:
            for y in S:  # includes x=y
                assert x + y not in S
                if strong:
                    assert x + y + 1 not in S


# The published strong integer lower certificate, giving [1,41).
lower = [
    [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40],
    [2, 3, 11, 12, 20, 21, 29, 30, 38, 39],
    [5, 6, 8, 9, 32, 33, 35, 36],
    [14, 15, 17, 18, 23, 24, 26, 27],
]
check_coloring(1, 40, lower, strong=True)

# Ordinary (not strong) lower certificate for the half-grid integer problem.
half_lower = [
    [2, 3, 9, 10, 16, 17, 22, 23, 29, 30, 36, 37, 42, 43,
     48, 49, 55, 56, 62, 63, 68, 69, 75, 76, 82, 83],
    [4, 5, 6, 7, 18, 19, 20, 21, 34, 35, 50, 51, 64, 65, 66,
     67, 78, 79, 80, 81],
    [8, 11, 12, 13, 14, 15, 31, 32, 33, 52, 53, 54, 70, 71,
     72, 73, 74, 77],
    [24, 25, 26, 27, 28, 38, 39, 40, 41, 44, 45, 46, 47, 57,
     58, 59, 60, 61],
]
check_coloring(2, 83, half_lower)

anchors = []
S = Search(2, 82)
assert not S.dfs(S.U0, 0, anchors)
assert S.nodes == 10314604
assert len(anchors) == 10496
assert all(all(a) for a in anchors)
# Explicit distinctness of the partitions after ignoring color names.
assert len({tuple(sorted(a)) for a in anchors}) == len(anchors)
for a in anchors:
    parts = [[v for v in range(2, 83) if mask & (1 << v)]
             for mask in a]
    check_coloring(2, 82, parts)
print("Published strong coloring of [1,40]: PASS")
print("Normalized [2,82] anchors:", len(anchors))
print("Anchor enumeration recursive calls:", S.nodes)

Q = Search(4, 164)
for a in anchors:
    if Q.extend(a, 2):
        raise AssertionError("Unexpected coloring of quarter grid")
assert Q.nodes == 323013
print("Quarter-grid extension recursive calls:", Q.nodes)
print("Colorable [4,164] extensions: 0")
print("Exact real interval Schur number I(4) = 41")

H = Search(2, 84)
for a in anchors:
    if H.extend(a, 1):
        raise AssertionError("Unexpected coloring of half grid")
print("Half-grid extension recursive calls:", H.nodes)
print("Colorable [2,84] extensions: 0; [2,83] witness: PASS")
print("Exact ordinary integer endpoints D_4(2)=84, D_4(4)=164")
```

## References

[1] L. Aragão, J. Chapman, M. Ortega and V. Souza, *On the number of monochromatic solutions to multiplicative equations*, Combinatorica 45 (2025), article 64. DOI: <https://doi.org/10.1007/s00493-025-00183-x>. Preprint: <https://arxiv.org/abs/2311.18742>. In the final version: Introduction, Theorems 1.1 and 1.4, Lemmas 4.1–4.3, Section 4.2, Equations (4.7) and (4.8), Theorem 6.3 and Conjecture 6.4.

[2] H. L. Abbott and D. Hanson, *A problem of Schur and its generalizations*, Acta Arithmetica 20(2) (1972), 175–187. DOI: <https://doi.org/10.4064/aa-20-2-175-187>. Section 4, pp. 183–185. Indexed text: <https://matwbn.icm.edu.pl/ksiazki/aa/aa20/aa2028.pdf#page=5>. The limitation of access to the old scan is explained in Section 5 above.

[3] S. W. Golomb and L. D. Baumert, *Backtrack programming*, Journal of the ACM 12(4) (1965), 516–524. DOI: <https://doi.org/10.1145/321296.321300>.

[4] M. J. H. Heule, *Schur Number Five*, Proceedings of the AAAI Conference on Artificial Intelligence 32(1) (2018), 6598–6606. DOI: <https://doi.org/10.1609/aaai.v32i1.12209>. Preprint: <https://arxiv.org/abs/1711.08076>. In particular the integer convention and earlier four-color value at p. 6598.

[5] D. Vestal and J. Sax, *Off-Diagonal Continuous Rado Numbers* $x_1+x_2+\dots+x_k=x_0$, preprint arXiv:2511.20528v1 (2025), <https://arxiv.org/abs/2511.20528>. Related two-color problem, not the four-color interval result.
