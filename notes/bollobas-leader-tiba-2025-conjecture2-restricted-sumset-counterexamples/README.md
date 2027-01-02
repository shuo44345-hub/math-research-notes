# Periodic counterexamples to the Bollobás–Leader–Tiba restricted-sumset conjecture

**An asymptotic refutation of Conjecture 2 of the 2025 journal article.**  
Research note, 2 January 2027. Independent internal review; not a claim of journal acceptance or external peer review.

## 1. The conjecture and results

Let $p$ be a prime, and for a nonempty finite set $A\subseteq\mathbb Z_p$ with $|A|=n$, let $\mathcal F\subseteq A\times A$ be a family of forbidden ordered pairs. For $B'\subseteq A$ define
$$
A+_{\mathcal F}B'
  =\{a+b:a\in A,\ b\in B',\ (a,b)\notin\mathcal F\},
\qquad
d(\mathcal F)=\max_{b\in A}|\{a\in A:(a,b)\in\mathcal F\}|.
$$
Here the degree restriction is on the second summand only, in accordance with [1, Section 7, p. 298]. There is no symmetry hypothesis on $\mathcal F$.

Conjecture 2 in the final journal article [1, p. 303] asks whether for each $\beta>0$ there is a constant $c$ such that, whenever $n<(1-\beta)p/2$ and $d(\mathcal F)\le d$, a set $B'\subseteq A$ of size at most $c$ satisfies
$$
|A+_{\mathcal F}B'|\ge 2n-1-2d.                         \tag{1}
$$
In the preprint versions [2, 3], this was numbered Conjecture 3 and also included a threshold $n_0$: the statement was only required for $n\ge n_0$. Our counterexamples refute both versions, since their sizes tend to infinity for a fixed positive $\beta$. In fact the forbidden pairs in the examples are symmetric, and even choosing $B'=A$ fails.

**Theorem 1.** Set $\beta=1/46$. For every prime $p\ge1013$, write $p=23L+t$ with $1\le t\le22$. There are explicit sets $A,S\subseteq\mathbb Z_p$ and a symmetric forbidden relation $\mathcal F\subseteq A^2$ such that, with $n=|A|$ and $d=n-6L+6$,
$$
\begin{gathered}
11L\le n\le11L+11,\qquad
n<(1-\beta)p/2,\qquad d(\mathcal F)\le d,\\
A+_{\mathcal F}A\subseteq S,\qquad |S|\le10L+10
  <12L-13=2n-1-2d.
\end{gathered}
$$
Thus $d/n\to5/11$ as $p\to\infty$. Along primes $p=23L+1$ with $L\ge2$, the same construction has $n=11L$, $|S|=10L+1$, and the **actual** forbidden degree is $d(\mathcal F)=5L$. In that case $|S|<2n-1-2d(\mathcal F)=12L-1$.

For comparison, a sufficiently sparse density regime with a fixed margin below half the degree still satisfies the desired finite-translate statement.

**Theorem 2.** Given $0<\eta<1/2$, put
$$
K=(4/\eta)^2,\qquad
\alpha=\tfrac12(32K)^{-12K^2},\qquad c=\lceil4/\eta\rceil.
$$
For a prime $p$, any nonempty $A\subseteq\mathbb Z_p$ of size $n\le\alpha p$ and any $\mathcal F\subseteq A^2$ with $d(\mathcal F)\le d\le(1/2-\eta)n$ for an integer $d\ge0$, there is $B'\subseteq A$, $|B'|\le c$, satisfying (1). No symmetry of $\mathcal F$ is needed here.

Theorem 1 is the main result. Theorem 2 gives a complementary positive sector, not a repair of the conjecture for all densities.

## 2. The periodic residue certificate

In $\mathbb Z_{23}$ define the two sets
$$
\begin{aligned}
A_0&=\{7,8,9,10,11,13,15,16,17,18,19\},\\
S_0&=\{0,1,2,3,4,5,6,13,15,22\}.
\end{aligned}
$$
In particular $|A_0|=11$, $|S_0|=10$, $0\notin A_0$, and $0\in S_0$. For each $r\in A_0$ the following two exact identities hold:
$$
|(A_0+r)\cap S_0|=|(A_0+r-1)\cap S_0|=6.              \tag{2}
$$
All additions in (2) are modulo $23$.

The proof is a direct finite enumeration, given completely in the table below. We also record two partial-block counts, for use in Section 4:
$$
\begin{aligned}
u_r&=|\{a\in A_0:a\le23-r,\ a+r\bmod23\in S_0\}|,\\
v_r&=|\{a\in A_0:a\ge24-r,\ a+r-1\bmod23\in S_0\}|.
\end{aligned}
$$
The inequalities on $a$ and $r$ use their displayed integer representatives.

| $r$ | $\lvert(A_0+r)\cap S_0\rvert$ | $\lvert(A_0+r-1)\cap S_0\rvert$ | $u_r$ | $v_r$ |
|---:|---:|---:|---:|---:|
| 7 | 6 | 6 | 3 | 3 |
| 8 | 6 | 6 | 2 | 4 |
| 9 | 6 | 6 | 1 | 5 |
| 10 | 6 | 6 | 1 | 5 |
| 11 | 6 | 6 | 1 | 6 |
| 13 | 6 | 6 | 2 | 5 |
| 15 | 6 | 6 | 2 | 5 |
| 16 | 6 | 6 | 1 | 5 |
| 17 | 6 | 6 | 0 | 6 |
| 18 | 6 | 6 | 0 | 6 |
| 19 | 6 | 6 | 0 | 6 |

For example, $A_0+7=\{14,15,16,17,18,20,22,0,1,2,3\}$ in $\mathbb Z_{23}$, of which $15,22,0,1,2,3$ belong to $S_0$. Also $A_0+6=\{13,14,15,16,17,19,21,22,0,1,2\}$, of which $13,15,22,0,1,2$ belong to $S_0$. The other rows use exactly the same test. The program in the appendix checks the entire table with integer arithmetic.

## 3. Counterexamples for every sufficiently large prime

Let $p=23L+t$ be prime, with $L\ge44$ and $1\le t\le22$. In $\mathbb Z_{23}$ put
$$
A_t=tA_0,\qquad S_t=tS_0.
$$
Multiplication by $t$ is invertible modulo $23$. Hence (2), after dilation, yields for every $r\in A_t$,
$$
|(A_t+r)\cap S_t|
  =|(A_t+r-t)\cap S_t|=6.                              \tag{3}
$$

In $\mathbb Z_p$, using the representatives $0,\ldots,p-1$, define
$$
\begin{aligned}
A&=\{a:0\le a<p,\ a\bmod23\in A_t\},\\
S&=\{s:0\le s<p,\ s\bmod23\in S_t\},\\
\mathcal F&=\{(a,b)\in A^2:(a+b)\bmod p\notin S\}.
\end{aligned}
$$
This forbidden relation is symmetric. It is designed so that every allowed sum lies in $S$. The whole problem is to bound the number of forbidden partners in each column.

Fix any $b\in A$. In forming $a+b$ modulo $p$, split $0\le a<p$ into the consecutive integer intervals
$$
I_0=\{0,\ldots,p-b-1\},\qquad
I_1=\{p-b,\ldots,p-1\}.
$$
On the first interval the representative of $a+b$ is its ordinary integer sum. On the second it is $a+b-p$, whose residue modulo $23$ is $a+b-t$. In either interval, every complete consecutive block of $23$ integers contains all residues modulo $23$ exactly once. By (3), each such block has exactly six elements of $A$ whose allowed sum with $b$ lies in $S$.

Partition each interval into as many complete blocks of length $23$ as possible, followed by its last incomplete block. Their total number of complete blocks satisfies
$$
\left\lfloor\frac{p-b}{23}\right\rfloor
 +\left\lfloor\frac b{23}\right\rfloor
 \ge \left\lfloor\frac p{23}\right\rfloor-1=L-1.
$$
Ignoring the incomplete blocks therefore loses only a bounded number of potential contributions, and we obtain the uniform lower bound
$$
|(A+b)\cap S|\ge6(L-1).
$$
Since $a\mapsto a+b$ is a bijection of the ambient group, the number of allowed partners of $b$ is exactly $|(A+b)\cap S|$. Thus $d(\mathcal F)\le n-6L+6$.

The interval of representatives $0\le x<p$ consists of $L$ complete blocks of length $23$ and an incomplete block of length $t$. This gives
$$
11L\le n=|A|\le11L+11,\qquad
10L\le |S|\le10L+10.
$$
For $\beta=1/46$ the density requirement follows from
$$
2n\le22L+22\le\tfrac{45}{2}L
  <\tfrac{45}{46}(23L+t)=(1-\beta)p
$$
when $L\ge44$. The claimed threshold $p\ge1013$ ensures this for every prime in question. Let $d=n-6L+6$. The full restricted sumset has
$$
|A+_{\mathcal F}A|\le |S|\le10L+10
   < 12L-13 = 2n-1-2d
$$
because $2L>23$. This proves Theorem 1's main assertion. Since $n=11L+O(1)$, the degree parameter satisfies $d/n\to5/11$. The actual maximum forbidden degree also has this limiting ratio: each $b$ has at most $6L+44$ allowed partners, because there are at most $L$ whole blocks and fewer than $44$ elements in the two incomplete blocks, and at least $6L-6$ allowed partners by the preceding argument.

For every $B'\subseteq A$ we have $A+_{\mathcal F}B'\subseteq A+_{\mathcal F}A$. In particular, increasing the allowed number of translates cannot remove these counterexamples. Taking $p\to\infty$ through primes also makes $n\to\infty$, while $\beta$ is fixed. Thus the counterexamples refute the version with a lower threshold $n_0$ as well as the final journal version.

## 4. Exact degree along one residue class

For completeness, suppose $p=23L+1$ and use the same construction with $t=1$. Now $A_t=A_0$ and $S_t=S_0$. Since the last singleton representative $23L$ has residue zero,
$$
n=11L,\qquad |S|=10L+1.
$$
We can count the degree of every column exactly rather than use the complete-block lower bound.

Write $b=23k+r$ with $0\le k\le L-1$ and $r\in A_0$. The cut between the two intervals of Section 3 is
$$
p-b=23(L-k-1)+(24-r).
$$
Thus there are $L-k-1$ unwrapped full aligned blocks and $k$ wrapped full aligned blocks. The final singleton representative has residue zero and is outside $A$. The only remaining relevant block is split at residue $24-r$: on residues $0,\ldots,23-r$ there is no wrap, while on residues $24-r,\ldots,22$ a wrap subtracts $1$ modulo $23$. By the definitions in Section 2, these two partial blocks contribute $u_r$ and $v_r$. Hence the exact number of allowed partners is
$$
|(A+b)\cap S|=6(L-1)+u_r+v_r.
$$
The table gives $u_r+v_r=7$ for $r\in\{11,13,15\}$ and $6$ otherwise. It follows that the minimum allowed degree is $6L$, so
$$
d(\mathcal F)=11L-6L=5L.
$$
For every prime of this form with $L\ge2$, the density condition holds with $\beta=1/46$ since $22L<\tfrac{45}{46}(23L+1)$, and
$$
|A+_{\mathcal F}A|\le10L+1<12L-1
                   =2n-1-2d(\mathcal F).
$$

This is an infinite subfamily. One may use Dirichlet's theorem, but infinitude of primes congruent to $1$ modulo $23$ also follows here by an elementary argument. If there were finitely many such primes $q_1,\ldots,q_j$, choose $M=23\prod_iq_i$. A prime divisor $q$ of $1+M+\cdots+M^{22}$ divides neither $M$ nor $23$, since the sum is congruent to $1$ modulo every prime dividing $M$. Also $M^{23}\equiv1\pmod q$ and $M\not\equiv1\pmod q$ (otherwise the sum is congruent to $23$ modulo $q$). Therefore the order of the nonzero residue $M$ modulo $q$ is $23$, which divides $q-1$. This gives a new prime congruent to $1$ modulo $23$, a contradiction.

## 5. A positive result at sufficiently sparse density

This section proves Theorem 2. We use the standard Plünnecke inequality and Green–Ruzsa rectification theorem [4, 5]. The geometric step after rectification is the same extreme-translate observation used in [1, proof of Theorem 35].

Suppose $0<\eta<1/2$, $d\le(1/2-\eta)n$, and write $m=n-d$. The case $n=1$ is immediate by choosing the unique element (then $d=0$). For each $b\in A$ set
$$
C_b=\{a+b:a\in A,\ (a,b)\notin\mathcal F\}.
$$
We have $|C_b|\ge m\ge(1/2+\eta)n$. Suppose, for contradiction, that no set of at most $c=\lceil4/\eta\rceil$ columns has union of size at least $2m-1$.

Starting with the empty set, choose in each of $c$ steps a column adding as many new elements as possible. Repeated choices are permitted, and the union is thereby determined by at most $c$ columns even when $c>n$. The increments are nonincreasing, because the previous union only grows. Their sum is at most $2m-2$ by the assumed failure. With $U$ the union after $c-1$ steps, every column adds at most $(2m-2)/c\le2n/c\le\eta n/2$. In particular,
$$
|C_b\cap U|\ge m-\eta n/2\ge(1/2+\eta/2)n.
$$

For $b\in A$, let $N_b=\{a\in A:a+b\in U\}$. Since the allowed sums in $C_b\cap U$ are a subset of these translated points, we obtain $|N_b|\ge(1/2+\eta/2)n$. Thus for every $b,b'\in A$,
$$
|N_b\cap N_{b'}|\ge\eta n .
$$
Each $a$ in the intersection supplies an ordered pair $(a+b,a+b')\in U^2$ with difference $b-b'$. Distinct $a$ give distinct pairs. For each difference value in $A-A$ choose one pair of representatives $b,b'$; the resulting ordered pairs of points of $U$ cannot serve two different difference values. Consequently,
$$
\eta n\,|A-A|\le |U|^2\le4n^2,\qquad
|A-A|\le(4/\eta)n.                                    \tag{4}
$$

Apply the Plünnecke inequality with starting set $-A$ and adding set $A$: (4) implies that there is a nonempty $X\subseteq -A$ with
$$
|X+A+A|\le(4/\eta)^2 |X|.
$$
See [4, Theorem 1.1 and its proof in Section 3]. For a fixed $x\in X$, $x+A+A$ is a subset of $X+A+A$, so $|A+A|\le K n$ for $K=(4/\eta)^2$.

Green and Ruzsa's order-two rectification theorem [5, Theorem 1.3] implies that if $|A+A|=K' n$ and $n/p\le(32K')^{-12(K')^2}$ then $A$ is Freiman-isomorphic of order two to a finite set of integers. The map is injective and preserves and reflects equality of two-sums. Here $K'\le K$ and $K'\ge1$. The density threshold of the theorem decreases as $K'$ increases, and our choice $\alpha=\tfrac12(32K)^{-12K^2}$ therefore allows us to apply it.

Let $f:A\to A^*\subseteq\mathbb Z$ be such a Freiman isomorphism. Transfer forbidden pairs to the corresponding pairs of $A^*$, preserving their degrees. Equality of two-sums is preserved in both directions, so sizes of restricted unions are preserved as well. Let $x=\min A^*$ and $y=\max A^*$. The two unrestricted translates $A^*+x$ and $A^*+y$ intersect in exactly the point $x+y$: the former has largest element $x+y$, the latter has smallest element $x+y$. Each restricted translate retains at least $m$ elements. Their union consequently has size at least $2m-1$, and the corresponding two columns in $A$ have the same property. This contradicts the assumption and proves Theorem 2.

## 6. Prior scope and reproducibility

Theorem 35 of [1] gives the conjectured bound for $d=o(n)$, with $n$ sufficiently large. In fact, its displayed proof on p. 299 already works in a positive linear-degree range: with $c_0\ge2$ and $\varepsilon>0$ obtained from Theorem 7, it uses the sufficient condition $c_0d<\min(\varepsilon n,\beta n/2)$. This prior implication is included in the comparison, not counted as new. For $0<\beta<1$ that sufficient range has $d<n/4$. In contrast, Theorem 2 permits degrees up to $(1/2-\eta)n$ at its sparse density threshold; for $\eta<1/4$ this includes a range of degrees beyond $n/4$. The two-column argument for already rectifiable sets is old. Our positive observation is the bounded greedy union argument forcing rectification. The cases $d=n-1,n-2,n-3$ are already noted as elementary in [1, p. 303].

In recent related work, Ouyang [6, Theorems 1.6–1.7] establishes bounds for the **full** restricted sumset with additional hypotheses, including a loss of $3\Delta$ in a one-sided setting and the bound with loss $1+2\Delta$ in a two-sided setting. His Theorem 1.9 constructs counterexamples for equal-size but possibly distinct summand sets, not the present identical-summand, linear-degree family. Duan–Ouyang–Wang [7, abstract and Theorem 1.1] consider two-sided fixed-degree restrictions near the critical line $|A|+|B|=p$; their results, including periodic constructions for the distinct near-critical questions, do not assert the fixed-density linear-degree examples here. The already resolved three-translate conjecture is separate, as [1, p. 303] explains.

A bounded current scholarly search for the exact conjecture, counterexamples, its periodic construction, and errata, together with a bounded public GitHub search, found no earlier same-core result. This records the checks, not absolute priority. We do not claim an optimal replacement lower bound, a sharp density boundary, or any resolution of the other conjectures of [1].

The proof of the counterexample is arithmetic and applies to arbitrarily large primes; the finite calculations in the companion verifier are not a substitute for the proof. The verifier checks all 22 scaled residue tables, the exact split-block counts, several complete lifted instances for each residue, and the extreme-translate inequality on small integer sets. It needs only the Python standard library.

## References

[1] Béla Bollobás, Imre Leader and Marius Tiba, *Large sumsets from small subsets*, Israel Journal of Mathematics **268** (2025), 253–314. DOI: [10.1007/s11856-025-2736-z](https://doi.org/10.1007/s11856-025-2736-z). [Final journal PDF from the Cambridge repository](https://api.repository.cam.ac.uk/server/api/core/bitstreams/c0df9132-de28-4a03-b7d3-50bb078d3bf7/content), Section 7, pp. 298–299, Theorem 35; Section 9, p. 303, Conjecture 2.

[2] Béla Bollobás, Imre Leader and Marius Tiba, *Large sumsets from small subsets*, [arXiv:2204.07559v1](https://arxiv.org/abs/2204.07559v1), Conjecture 3, printed p. 44.

[3] Béla Bollobás, Imre Leader and Marius Tiba, *Large sumsets from small subsets*, [arXiv:2204.07559v2](https://arxiv.org/abs/2204.07559v2), Conjecture 3, printed p. 36.

[4] Giorgis Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, Combinatorica **32** (2012), 721–733. DOI: [10.1007/s00493-012-2818-5](https://doi.org/10.1007/s00493-012-2818-5). [arXiv:1101.3507v3](https://arxiv.org/abs/1101.3507v3), Theorem 1.1 and Section 3.

[5] Ben Green and Imre Z. Ruzsa, *Sets with small sumset and rectification*, Bulletin of the London Mathematical Society **38** (2006), 43–52. DOI: [10.1112/S0024609305018102](https://doi.org/10.1112/S0024609305018102). [arXiv:math/0403338v2](https://arxiv.org/abs/math/0403338v2), Theorem 1.3.

[6] Minghui Ouyang, *On restricted sumsets with bounded degree relations*, Mathematika **71** (2025), e70045. DOI: [10.1112/mtk.70045](https://doi.org/10.1112/mtk.70045). [arXiv:2503.09121v3](https://arxiv.org/abs/2503.09121v3), Theorems 1.6, 1.7 and 1.9.

[7] Boyan Duan, Minghui Ouyang and Zheng Wang, *Restricted Sumsets with Bounded-Degree Relations Near the Critical Line*, [author-hosted preprint](https://ouyangminghui.me/papers/restricted-sumsets-ii.pdf), abstract and Theorem 1.1.

## Appendix. Exact verification code

The following code is provided separately in verify.py. Its output is in verification.txt.

```python
#!/usr/bin/env python3
"""Exact finite checks for the periodic construction and two-translate bound."""

from itertools import combinations

Q = 23
A0 = {7, 8, 9, 10, 11, 13, 15, 16, 17, 18, 19}
S0 = {0, 1, 2, 3, 4, 5, 6, 13, 15, 22}


def base_table():
    rows = []
    for r in sorted(A0):
        no = sum((a+r) % Q in S0 for a in A0)
        wr = sum((a+r-1) % Q in S0 for a in A0)
        x = sum(a <= Q-r and (a+r) % Q in S0 for a in A0)
        y = sum(a >= Q+1-r and (a+r-1) % Q in S0 for a in A0)
        assert (no, wr) == (6, 6)
        assert x+y == 6+int(r in {11, 13, 15})
        rows.append((r, no, wr, x, y))
    print("r  no wrap  wrap  partial no  partial wrap")
    for row in rows:
        print(*row)


def scaled_sets(t):
    return {t*a % Q for a in A0}, {t*s % Q for s in S0}


def lifted(L, t):
    p = Q*L+t
    A, S = scaled_sets(t)
    return p, [a for a in range(p) if a % Q in A], {
        s for s in range(p) if s % Q in S}


def row_counts(p, A, S):
    return [sum((a+b) % p in S for a in A) for b in A]


def check_periodic():
    scaled = rows = family = 0
    for t in range(1, Q):
        A, S = scaled_sets(t)
        for r in A:
            assert sum((a+r) % Q in S for a in A) == 6
            assert sum((a+r-t) % Q in S for a in A) == 6
            scaled += 2
        for L in (2, 12, 44, 45, 80):
            p, A, S = lifted(L, t)
            n = len(A)
            m = 6*L-6
            d = n-m
            counts = row_counts(p, A, S)
            assert 11*L <= n <= 11*L+11
            assert 10*L <= len(S) <= 10*L+10
            assert min(counts) >= m
            assert max(counts) <= 6*L+44
            if L >= 44:
                assert 92*n < 45*p
                assert len(S) < 2*n-1-2*d
            if t == 1:
                assert n == 11*L and len(S) == 10*L+1
                assert min(counts) == 6*L and max(counts) == 6*L+1
                assert len(S) < 2*n-1-2*(5*L)
            rows += len(counts)
            family += 1
    print("Scaled residue identities:", scaled)
    print("Lifted finite instances (including composite moduli):", family)
    print("Lifted row-count checks:", rows)
    p, A, S = lifted(44, 1)
    for L, t in [(2, 1), (44, 1)]:
        p, A, S = lifted(L, t)
        d = len(A)-min(row_counts(p, A, S))
        actual = {(a+b) % p for a in A for b in A if (a+b) % p in S}
        assert actual <= S
        print("Example modulus", p, "n", len(A), "d", d,
              "restricted sum size", len(actual), "target", 2*len(A)-1-2*d)


def check_extremes():
    checks = 0
    for n in range(1, 7):
        for A in combinations(range(7), n):
            X = {a+A[0] for a in A}
            Y = {a+A[-1] for a in A}
            assert len(X & Y) == 1
            for d in range(n):
                m = n-d
                for U in combinations(X, m):
                    for V in combinations(Y, m):
                        assert len(set(U) | set(V)) >= 2*m-1
                        checks += 1
    print("Integer extreme-column subset checks:", checks)


if __name__ == "__main__":
    base_table()
    check_periodic()
    check_extremes()
    print("All exact finite checks passed.")
```
