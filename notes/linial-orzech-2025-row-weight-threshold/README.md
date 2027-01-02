---
title: "A counterexample to the row-weight-five threshold and a bound for linear row systems"
author: "Independent research note (AI-assisted mathematical work)"
date: "2027-01-02"
---

## Abstract

Linial and Orzech ask in Problem 8.2 of *Bounds on unique-neighbor codes* whether every square binary matrix of minimum row weight five has a nonempty set of fewer than 0.47 times its order of columns meeting no row exactly once. We give arbitrarily large nonsingular binary matrices with every row and column of weight five whose smallest such set has exactly half the columns. The matrices are connected in their incidence graph, and their minimum sets can be counted explicitly. We also prove the requested strict upper bound for minimum row weight eight under the additional hypothesis that distinct rows have at most one common nonzero position. In this case there is a set of columns meeting every row at least twice, of size at most $458773771/977336250$ times the matrix order. The proof combines a random ordering, a conditional positive-correlation inequality and the classical Chvátal–McDiarmid transversal bound. The general threshold is not determined.

## 1. The question and the results

Let $A$ be an $n\times n$ matrix with entries in $\{0,1\}$. The support of a row is the set of positions of its 1 entries. A nonempty subset $S\subseteq[n]$ of columns is called **1-free** if


$$
|S\cap R|\ne 1
$$


for every row support $R$ of $A$. Write $u(A)$ for the least cardinality of such a subset when it exists. This is the quantity studied in [1], also known as the stopping distance of a matrix. All row intersections used here are ordinary integer cardinalities, not parities.

In [1, Theorem 3.1(1)] Linial and Orzech give the upper bound $u(A)<0.47n$ when every row of the square matrix has weight at least nine. In [1, Theorem 3.1(2)] they give cyclic consecutive-row constructions of weight four with $u(A)=\lceil n/2\rceil$. Their Problem 8.2 asks for the least sufficient row weight $c$, and specifically asks whether it is five. They also study a broader rectangular-matrix question, Conjecture 1.7, which is not the target of this note.

Here are our two results.

**Theorem 1.** For every integer $m\ge2$ there is a $4m\times4m$ binary matrix $A_m$ which is invertible over $\mathbb F_2$, has all row and column weights equal to five, has a connected row-column incidence graph, and satisfies


$$
u(A_m)=2m.
$$


It has exactly $6^m$ minimum nonempty 1-free column sets. In particular, row weight five does not suffice for the strict bound $0.47n$, even for arbitrarily large matrices satisfying a full-rank condition.

A family of subsets is **linear** if any two of its distinct indexed members intersect in at most one element. For matrix rows, this condition includes the exclusion of identical rows of weight at least two.

**Theorem 2.** Suppose the $n$ row supports of a binary $n\times n$ matrix each have size at least eight and the indexed family is linear. Then there exists a nonempty set $S$ of columns such that every row support meets $S$ in at least two columns, and


$$
|S|\le \frac{458773771}{977336250}\,n < 0.47n.
$$


This is a stronger conclusion than the existence of a 1-free set, but under a more restrictive hypothesis on the rows. The constant is approximately $0.4694124167$. No condition on the column degrees or on the rank of $A$ is needed.

Together, these results give an unbounded obstruction to the proposed threshold five and a new regime realizing the desired upper bound at minimum row weight eight. They do not prove the upper bound at row weight eight in the absence of linearity. In the notation of Problem 8.2 the least sufficient general row weight is at least six; the previously stated upper bound of nine is due to [1].

## 2. A connected, invertible counterexample family

Partition $4m$ columns into $m$ disjoint ordered blocks $B_0,\ldots,B_{m-1}$ of size four, indexed cyclically modulo $m$. Write the elements of $B_i$ as $v_{i,1},\ldots,v_{i,4}$. For each $i$ and $j\in\{1,2,3,4\}$ include the row with support


$$
R_{i,j}=B_i\cup\{v_{i+1,j}\}.
\qquad (1)
$$


There are $4m$ distinct rows of weight five since $m\ge2$. Each column lies in the four rows indexed by its own block and in exactly one row indexed by the preceding block. The column weights are therefore also five. Each block of columns is connected through its four associated rows, and (1) connects that block to its cyclic successor. Thus the row-column incidence graph is connected.

For a nonempty set $S$ of columns put $t_i=|S\cap B_i|$. For $S$ to be 1-free, there are two necessary and sufficient implications:


$$
t_i=0\ \Longrightarrow\ t_{i+1}=0,\qquad
t_i=1\ \Longrightarrow\ t_{i+1}=4.
\qquad (2)
$$


Indeed, when $t_i=0$, the rows (1) have intersection size zero or one according to whether their individual next-block vertex is selected, which forces none to be selected. When $t_i=1$, those rows have intersection size one or two, which forces all four next-block vertices to be selected. When $t_i\ge2$, all four rows are already satisfied.

If any $t_i=0$, (2) forces all block counts to vanish, contrary to nonemptiness. Let $s$ be the number of blocks with $t_i=1$. Their successors are $s$ distinct blocks with $t=4$, disjoint from the singleton blocks. All other blocks have at least two selected columns. Consequently


$$
|S|=\sum_{i=0}^{m-1} t_i\ge s+4s+2(m-2s)=2m+s\ge2m.
\qquad (3)
$$


Selecting any two columns in each block satisfies every row and gives size $2m$. Equality in (3) is possible only when $s=0$, and then requires $t_i=2$ for every block. There are $\binom42^m=6^m$ such sets.

Finally let $P$ be the $m\times m$ permutation matrix with nonzero position in column $i+1$ of row $i$, and let $J_4$ be the all-ones $4\times4$ matrix. With the row and column order above,


$$
A_m=I_m\otimes J_4+P\otimes I_4
=(P\otimes I_4)(I_{4m}+P^{-1}\otimes J_4).
\qquad (4)
$$


Over $\mathbb F_2$, $J_4^2=4J_4=0$. The second factor in (4) squares to the identity, and the first is a permutation matrix. Both factors are invertible. This proves Theorem 1, including its rank assertion.

## 3. A 2-transversal construction for linear rows

We prove Theorem 2. It is enough to replace each row support by an arbitrary eight-element subset of it. Linearity is preserved, and a set meeting every smaller row in at least two elements meets every original row in at least two. Thus we work with a linear 8-uniform hypergraph on $n$ vertices (the columns) and $n$ edges (the truncated rows). Let $d(v)$ denote the number of rows through $v$, so


$$
\sum_v d(v)=8n .
\qquad (5)
$$


Vertices of degree zero are permitted.

Give all vertices mutually independent, continuous, uniform random ranks in $(0,1)$. Let $S_1$ be the union of the least-ranked vertex of each row. It meets every row. Ranks are distinct with probability one.

Call a row **deficient** if it meets $S_1$ in exactly one vertex, and let $M_1$ be the number of deficient rows. Remove that one vertex from each deficient row to obtain a 7-uniform auxiliary hypergraph on the vertices outside $S_1$. Choose a transversal of this auxiliary hypergraph (the empty set if there are no edges). The Chvátal–McDiarmid theorem [2] states that a $k$-uniform hypergraph with $v$ vertices and $e$ edges has a transversal of size at most


$$
\frac{v+\lfloor k/2\rfloor e}{\lfloor 3k/2\rfloor}.
$$


In particular $k=7$ gives $(v+3e)/10$. This theorem is also explicitly restated in [3, p. 2]. By adding a minimum transversal outside $S_1$, we obtain a nonempty 2-transversal $S$ of the original linear 8-uniform hypergraph with


$$
|S|\le |S_1|+\frac{n-|S_1|+3M_1}{10}
=\frac n{10}+\frac9{10}|S_1|+\frac3{10}M_1.
\qquad (6)
$$


It remains to estimate the expectations on the right.

### 3.1 Size of the first-minimum union

For an integer $d\ge0$ define


$$
F(d)=\int_0^1\bigl(1-[1-(1-z)^7]^d\bigr)\,dz.
\qquad (7)
$$


Fix a vertex of degree $d$ and condition that its rank is $z$. The seven other vertices of the incident row supports form $d$ disjoint sets because the row family is linear. The probability that the fixed vertex is not minimum in one such row is $1-(1-z)^7$. These events are independent under the conditioning. Consequently


$$
\mathbb E|S_1|=\sum_v F(d(v)).
\qquad (8)
$$


This includes isolated vertices, since $F(0)=0$.

### 3.2 A conditional saving on deficient rows

For each row $R$, let $w_1,w_2,w_3$ be its first-, second- and third-ranked vertices. Let the ranks of $w_2,w_3$ be $x,y$, respectively, so $0<x<y<1$. Denote their degrees by $d=d(w_2)$, $e=d(w_3)$, both at least one. Write


$$
a_d(x)=[1-(1-x)^7]^{d-1},\qquad
b_d(x)=[1-(1-x)^6]^{d-1}.
\qquad (9)
$$


In this subsection condition on all eight ranks of $R$, including the identities of their vertices. The other ranks remain independent uniform random variables. The event that $w_2\notin S_1$ means that it is not first in any of the other $d-1$ rows at $w_2$. The seven-element sets outside $R$ of these rows are pairwise disjoint. Thus this event has conditional probability $a_d(x)$. Likewise $w_3\notin S_1$ has conditional probability $a_e(y)$.

We need a lower bound on the probability of the joint event


$$
w_2\notin S_1,\qquad w_3\in S_1 .
$$


Order the other $e-1$ rows through $w_3$. The event $w_3\in S_1$ is the disjoint union of events in which one particular row $L$ in this order is the first row in which $w_3$ is minimum. Such an event requires every other rank in $L$ to be greater than $y$, and requires failure of the minimum condition in every earlier row of this order.

First condition only on the success in $L$, as well as the already fixed ranks in $R$. Since $L\cap R=\{w_3\}$, this replaces the independent ranks of the seven vertices of $L\setminus R$ by independent uniforms on $(y,1)$ and leaves the remaining unfixed ranks independent uniforms on $(0,1)$. A row through $w_2$ other than $R$ does not contain $w_3$ and meets $L$ in at most one vertex. Therefore at least six of its seven other vertices still have unconditioned uniform ranks. The probability that at least one of these six has rank less than $x$ is $1-(1-x)^6$. The rows through $w_2$ have disjoint sets outside $w_2$, so under the successful-$L$ conditioning the probability of $w_2\notin S_1$ is at least $b_d(x)$.

We now impose the failures in the earlier rows through $w_3$. Each such failure means that at least one other vertex has rank below $y$. These are coordinatewise decreasing events in the unfixed ranks. The event $w_2\notin S_1$ is also decreasing: every other row at $w_2$ has some rank below $x$. By Harris's positive-correlation inequality [4] for independent coordinates, further conditioning on the intersection of those decreasing failure events cannot lower the probability of $w_2\notin S_1$. Here the probability measure *before* imposing the failures is a product measure, which is crucial for the use of this inequality. Every failure event that occurs in this disjoint decomposition has positive conditional probability; zero-probability cases can be omitted. Summing the bounds over the first successful rows gives


$$
\Pr(w_2\notin S_1,\ w_3\in S_1\mid R\text{ ranks})
\ge b_d(x)(1-a_e(y)).
\qquad (10)
$$


If $e=1$, there are no other rows and both sides are zero. If $d=1$, the event $w_2\notin S_1$ is certain and the same argument applies with $b_1=1$.

The first vertex $w_1$ is in $S_1$; for $R$ to be deficient both $w_2,w_3$ must be outside $S_1$. Other vertices may impose more restrictions, which we do not need. It follows from (10) that its conditional probability of being deficient is at most


$$
a_d(x)-b_d(x)(1-a_e(y)).
\qquad (11)
$$


### 3.3 Averaging the saving

Choose a row uniformly from the $n$ rows. Independently of the order-statistic values, its second and third labels form a uniformly random ordered pair of distinct vertices of that row. We write $\mathbb E_{\mathrm{inc}}$ for expectation over this random row and these two labels. Each of the two label marginals is the uniform random row-vertex incidence, so in particular a vertex $v$ has probability $d(v)/(8n)$.

The density of the second order statistic from eight independent uniforms is $56x(1-x)^6$, for $0<x<1$. The joint density of the second and third order statistics is $336x(1-y)^5$, for $0<x<y<1$. For instance the density factors arise from the eight choices of the second label, seven choices of the third, one rank below $x$ and the five ranks above $y$. Define the nonnegative quantity


$$
J(d,e)=336\int_0^1\int_x^1 x(1-y)^5\,b_d(x)(1-a_e(y))\,dy\,dx.
\qquad (12)
$$


The expectation of the first term in (11), summed over rows, is exactly $\sum_v F(d(v))$. To verify this, for every positive $d$ differentiate


$$
G_d(x)=1-[1-(1-x)^7]^d.
$$


Its derivative is $-7d(1-x)^6a_d(x)$, and the boundary term in integration by parts of $\int_0^1 -xG_d'(x)\,dx$ vanishes. Hence


$$
\begin{split}
n\,\mathbb E[a_d(x)]
&=\sum_{v:d(v)>0}\frac{d(v)}8
\int_0^1 56x(1-x)^6 a_{d(v)}(x)\,dx\\
&=\sum_v F(d(v)).
\end{split}
\qquad (13)
$$


Here the expectation is over the random row, labels and ranks; the second equality incorporates the isolated vertices with $F(0)=0$. Averaging (11) gives


$$
\frac{\mathbb E M_1}{n}\le \frac1n\sum_v F(d(v))-\mathbb E_{\mathrm{inc}}J(d,e).
\qquad (14)
$$


Notice that the construction of $S_1$ and (13) do not assume regular column degrees.

### 3.4 A uniform cost of degree deviations

We bound (14) uniformly over possible degree sequences. Put


$$
I=F(8),\qquad s=\frac{F(9)-F(7)}2,\qquad
\Delta(d)=I+s(d-8)-F(d).
\qquad (15)
$$


The function $F(d)$ is a concave sequence for nonnegative integer $d$: in (7), at each $0<z<1$, the difference $q^d(1-q)$ of consecutive terms, where $q=1-(1-z)^7$, decreases as $d$ increases. Thus the line in (15) supports $F$ at integer $d=8$; its slope $s$ lies between the adjacent differences $F(8)-F(7)$ and $F(9)-F(8)$. Hence $\Delta(d)\ge0$ and $\Delta$ has increasing consecutive differences, with $\Delta(8)=0$.

For positive integers $d$, the ratio $\Delta(d)/d$ is nonincreasing up to $d=8$, and nondecreasing from $d=8$ onwards. On the left this follows because $\Delta(d)$ is nonnegative and decreasing, while $d$ increases. On the right, if $d>8$, the next consecutive difference is at least $\Delta(d)/(d-8)$ by convexity of the sequence from $8$ to $d$, and this is at least $\Delta(d)/d$. This gives the desired monotonicity, also including the immediate step from $8$ to $9$.

The integrand of (12) shows that $J(d,e)$ is nonincreasing in $d$ and nondecreasing in $e$, for positive integer degrees. We will use the following single pointwise inequality for all $d,e\ge1$:


$$
J(d,e)+16\frac{\Delta(d)}d+16\frac{\Delta(e)}e\ge\frac2{125}.
\qquad (16)
$$


If either degree is at most five or at least thirteen, its corresponding penalty in (16) is already greater than $2/125$, by the monotonicity just proved and the exact values below. Otherwise both degrees lie between six and twelve, so $J(d,e)\ge J(12,6)>2/125$. The required arithmetic is


$$
\begin{split}
I&=\frac{18286568}{58640175},\\
\frac{\Delta(5)}5&=\frac{6168169}{3411792000},\\
\frac{\Delta(13)}{13}&=\frac{152530869659}{142570635292800},\\
J(12,6)&=\frac{4641406779081161916907790454400128348772307}
{273680722415500968056365610410006332239827590}.
\end{split}
\qquad (17)
$$


All comparisons can be made by rational cross-multiplication. For a self-contained evaluation, expanding (7) by the binomial theorem and integrating gives


$$
F(d)=\sum_{j=1}^d \frac{(-1)^{j+1}\binom dj}{7j+1}.
\qquad (18)
$$


Expanding (12) and changing variables to $u=1-x,v=1-y$ gives integrals of $336(1-u)u^{6i}v^{5+7j}$ on $0<v<u<1$. Thus


$$
J(d,e)=336\sum_{i=0}^{d-1}\sum_{j=1}^{e-1}
\frac{(-1)^{i+j+1}\binom{d-1}{i}\binom{e-1}{j}}
{(6+7j)(7+7j+6i)(8+7j+6i)}.
\qquad (19)
$$


Equations (15), (18) and (19) give (17) directly; the accompanying exact-arithmetic program reproduces them.

Let


$$
\overline\Delta=\frac1n\sum_v\Delta(d(v)).
$$


By (5) and (15), $\frac1n\sum_v F(d(v))=I-\overline\Delta$. Also the incidence distribution of each of the two degree marginals above gives


$$
\mathbb E_{\mathrm{inc}}\frac{\Delta(d)}d
=\frac1{8n}\sum_{v:d(v)>0}\Delta(d(v))
\le \frac{\overline\Delta}{8},
$$


and the same with $e$. Averaging (16), we obtain


$$
\mathbb E_{\mathrm{inc}}J(d,e)+4\overline\Delta\ge\frac2{125}.
\qquad (20)
$$


This handles arbitrary zero or very high column degrees without requiring any bound on their number.

### 3.5 Conclusion

Combine (6), (8), (14), (15) and (20). The expected size of the 2-transversal constructed in Section 3 is at most


$$
\begin{split}
\frac{\mathbb E |S|}{n}
&\le \frac1{10}+\frac65(I-\overline\Delta)-\frac3{10}\mathbb E_{\mathrm{inc}}J(d,e)\\
&\le \frac1{10}+\frac65 I-\frac3{10}\cdot\frac2{125}\\
&=\frac{458773771}{977336250}<\frac{47}{100}.
\end{split}
\qquad (21)
$$


Some rank order realizes a bound no larger than this expectation. The set $S_1$ is nonempty since there is at least one row and every row has size eight; the constructed set $S$ even meets each row in at least two vertices. This argument is finite and has no asymptotic error term or empty-seed issue. The same set meets every original, possibly larger, row in at least two vertices. Theorem 2 follows.

## 4. Examples and relation to prior results

The linearity hypothesis in Theorem 2 applies to unbounded square row systems. For illustration, take any integer $n\ge255$, put


$$
D=\{1,2,4,8,16,32,64,128\}\subseteq\mathbb Z/n\mathbb Z,
$$


and use all $n$ row translates of $D$. They have row and column degree eight. All positive ordinary differences between elements of $D$ are distinct: the power of two dividing $2^i-2^j$ for $i>j$ is exactly $2^j$, which identifies $j$ and then $i$. Each difference has absolute value at most 127. For $n\ge255$ the nonzero signed differences remain distinct modulo $n$. Thus two different translates of $D$ share at most one element. These matrices illustrate the linear regime at arbitrary large orders, not a claim that they attain the upper bound.

The unbounded weight-five family in Theorem 1 differs from the old consecutive cyclic row supports of weight four in [1, Theorem 3.1(2)]. A row here consists of a complete four-column block and a separately indexed successor-block vertex. Its structural constraints (2) are different from those of the old consecutive intervals. The weight-three construction in [1, Theorem 3.1(3)], with $u(A)=\lceil2n/3\rceil$, is also old. The rank calculation (4) ensures that the weight-five counterexample holds even with the full-row-rank convention used in the introductory coding-theory setup of [1].

The sufficient row weight nine and strict $0.47n$ claimed in [1, Theorem 3.1(1)] use a random initial subset and repair of singleton intersections, with the displayed expectation involving an asymptotic error estimate. We take that theorem as the authors' stated general upper bound, without providing a separate finite-boundary justification here. Theorem 1 refutes the proposed threshold five both literally and in an eventual interpretation. Theorem 2 gives a definite all-orders bound in the indicated linear regime. It uses a random ordering rather than independent selection of a single seed, and finds a 2-transversal so there is no need to exclude an empty initial sample. The Chvátal–McDiarmid bound and Harris's inequality are classical inputs, not new results of this note.

The broader rectangular-matrix conjectures of [1], the standard-form bounds in Section 4 of that paper, and the extremal results on matrices with only a few extra columns in its Sections 6–7 are distinct. We make no claim to resolve them. Our result leaves the least sufficient general row weight undetermined; specifically we do not assert that six, seven or eight suffices for arbitrary square matrices.

A targeted check of scholarly titles and abstracts and a bounded public code-archive search for Problem 8.2 and its exact weight-five or linear weight-eight scopes did not identify a matching claim. This is a report of the search performed, not an assertion of absolute priority or external peer review.

## 5. Exact verification supplement

The following accompanying Python program uses only the standard library. It exhausts the three block examples of sizes 8, 12 and 16, checks their rank, counts the minimizers, computes the rational quantities (17)–(21), and illustrates linear row systems and the first-minimum repair construction. The finite checks do not prove the unbounded claims, which follow from the arguments above. In particular the example repair orders are not being presented as an optimization algorithm or as a substitute for the expectation argument.

~~~
#!/usr/bin/env python3
"""Exact illustrations for the construction and rational estimates."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random


def cyclic_blocks(m):
    return [(15 << (4*i)) | (1 << (4*((i+1) % m)+j))
            for i in range(m) for j in range(4)]


def gf2_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()-1
            if i in pivots:
                row ^= pivots[i]
            else:
                pivots[i] = row
                break
    return len(pivots)


for m in (2, 3, 4):
    n = 4*m
    rows = cyclic_blocks(m)
    assert len(set(rows)) == n
    assert all(row.bit_count() == 5 for row in rows)
    assert all(sum((row >> j) & 1 for row in rows) == 5 for j in range(n))
    assert gf2_rank(rows) == n
    best, count = n+1, 0
    for mask in range(1, 1 << n):
        k = mask.bit_count()
        if k > best or any((mask & row).bit_count() == 1 for row in rows):
            continue
        if k < best:
            best, count = k, 0
        count += 1
        assert k >= 2*m
    assert (best, count) == (2*m, 6**m)
    print(f"Cyclic blocks: m={m}, n={n}, u={best}, minimizers={count}, rank={n}")


def F(d):
    return sum((-1)**(j+1)*Q(comb(d,j),7*j+1) for j in range(1,d+1))


def J(d,e):
    return sum(336*(-1)**(i+j+1)*comb(d-1,i)*comb(e-1,j) *
               Q(1,(6+7*j)*(7+7*j+6*i)*(8+7*j+6*i))
               for i in range(d) for j in range(1,e))


I = F(8)
s = (F(9)-F(7))/2
delta = lambda d: I+s*(d-8)-F(d)
assert I == Q(18286568,58640175)
assert delta(5)/5 == Q(6168169,3411792000)
assert delta(13)/13 == Q(152530869659,142570635292800)
assert J(12,6) == Q(4641406779081161916907790454400128348772307,
                     273680722415500968056365610410006332239827590)
assert min(16*delta(5)/5,16*delta(13)/13,J(12,6)) > Q(2,125)
assert Q(1,10)+Q(6,5)*I-Q(3,10)*Q(2,125) == Q(458773771,977336250) < Q(47,100)
print("F(8) =", I)
print("Delta(5)/5 =", delta(5)/5)
print("Delta(13)/13 =", delta(13)/13)
print("J(12,6) =", J(12,6))
print("Uniform linear bound =", Q(458773771,977336250))

# The pointwise estimate follows mathematically for all d,e;
# these finite exact comparisons are additional arithmetic checks.
checks = 0
for d in range(1,17):
    assert delta(d) >= 0
    for e in range(1,17):
        assert J(d,e)+16*delta(d)/d+16*delta(e)/e >= Q(2,125)
        checks += 1
print("Exact pointwise checks:", checks)

# Unbounded linear examples: cyclic translates of 2^0,...,2^7 mod n.
# This verifies examples only, not the upper theorem by trial.
rng = Random(20270102)
for n in (257, 512, 1009):
    D = [1 << j for j in range(8)]
    diffs = {(a-b) % n for a in D for b in D if a != b}
    assert len(diffs) == 56 and 0 not in diffs
    rows = [{(i+a) % n for a in D} for i in range(n)]
    assert all(len(a & b) <= 1 for a,b in combinations(rows,2))
    assert all(sum(v in row for row in rows) == 8 for v in range(n))
    # A sample first-minimum plus greedy residual cover; exact check
    # of 2-cover feasibility for the sampled order, not the theorem.
    order = list(range(n))
    rng.shuffle(order)
    rank = {v:i for i,v in enumerate(order)}
    S = {min(row,key=rank.get) for row in rows}
    deficient = [row-S for row in rows if len(row & S)==1]
    while deficient:
        v = max(range(n),key=lambda j:sum(j in e for e in deficient))
        assert v not in S
        S.add(v)
        deficient = [e for e in deficient if v not in e]
    assert all(len(row & S) >= 2 for row in rows)
    print(f"Linear circulant: n={n}, pairwise intersections<=1, sample 2-cover={len(S)}")
print("All checks passed; the unbounded statements are proved in the note.")
~~~

## References

[1] N. Linial and E. Orzech, "Bounds on unique-neighbor codes," *Combinatorial Theory* 5(3) (2025), article 6. [DOI 10.5070/C65365554](https://doi.org/10.5070/C65365554). [Final journal PDF](https://escholarship.org/content/qt6k75258k/qt6k75258k.pdf), Theorem 3.1 (printed pp. 5–6), Problem 8.2 (printed p. 16). [arXiv:2203.10330v3](https://arxiv.org/pdf/2203.10330v3).

[2] V. Chvátal and C. McDiarmid, "Small transversals in hypergraphs," *Combinatorica* 12 (1992), 19–26. [DOI 10.1007/BF01191201](https://doi.org/10.1007/BF01191201).

[3] M. A. Henning and C. Löwenstein, "A characterization of hypergraphs that achieve equality in the Chvátal–McDiarmid theorem," *Discrete Mathematics* 323 (2014), 69–75. [arXiv:1401.4851v1](https://arxiv.org/pdf/1401.4851v1), p. 2 (statement of the classical transversal theorem, including hypergraphs permitting multiple edges).

[4] T. E. Harris, "A lower bound for the critical probability in a certain percolation process," *Proceedings of the Cambridge Philosophical Society* 56 (1960), 13–20. [DOI 10.1017/S0305004100034241](https://doi.org/10.1017/S0305004100034241).

