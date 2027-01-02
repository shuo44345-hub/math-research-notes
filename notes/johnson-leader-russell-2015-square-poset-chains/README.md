---
title: "Maximal chains in a square poset: the first remaining size range"
date: "2027-01-02"
---

# Abstract

For $n\geq 3$ and $3n-1\leq k\leq 4n-4$, we prove that the largest number of full maximal chains contained in a $k$-element subset of $[n]^2$ is

$$
2^{4n-k-4}F_{2k-6n+7},
$$

where $F_0=0$ and $F_1=1$. This settles the first remaining size range of Johnson, Leader and Russell's Question 9 (2015), and proves the corresponding special case of Kittipassorn's conjecture as recorded by Luo (2021). The central new step is a strict exchange showing that every extremizer in this range has at most two points at each rank. We determine its possible rank profiles exactly. The argument is elementary and includes a self-contained proof of Kittipassorn's earlier fixed-rank compression result, which we credit to him. We make no claim about the remaining larger size ranges or about the analogous problem in Boolean lattices.

# 1. Statement and background

Write $[n]=\{1,\ldots,n\}$, with the product order on $[n]^2$. A maximal chain here always means a maximal chain of the whole square poset: a path from $(1,1)$ to $(n,n)$ in which each step increases exactly one coordinate by one. In particular, it has $2n-1$ vertices, whatever subset is being considered. Let $M(T)$ be the number of these paths contained in $T\subseteq [n]^2$, and define

$$
J(n,k)=\max_{\substack{T\subseteq [n]^2\\|T|=k}}M(T).
$$

The problem is stated as Question 9 in the last section of Johnson, Leader and Russell [1], in their notation $[k]^2$ for the ambient grid. We use $n$ for the ambient side length and $k$ for the cardinality of the subset, as in Luo's report [2].

Put $N=2n-2$. Define rank $i$ to consist of all points $(x,y)$ with $x+y=i+2$, for $0\leq i\leq N$. A rank profile is the vector $(r_0,\ldots,r_N)$ giving the numbers of selected points in these ranks. We call a maximal consecutive sequence of ranks of width two a run of twos, and its number of ranks its length.

Luo [2, Lemma 2.5, p. 37] records Kittipassorn's fixed-profile theorem, attributed to his unpublished 2014 manuscript: for specified rank sizes, the number of chains is maximized by taking the points closest to the main diagonal in each rank, with consistent tie-breaking. The report reproduces the argument in its Appendix A. Its Conjecture 2.6 attributes to Kittipassorn the proposal to fill columns of fixed $y-x$ in order $0,1,-1,2,-2,\ldots$, going from bottom to top within each column. Luo proves the conjectured values for $k\leq 3n-2$ (Propositions 3.1 and 3.3), including the value $2^{k-2n+1}$ for $2n-1\leq k\leq 3n-2$. For $3n-1\leq k\leq 4n-4$, the conjectured Fibonacci formula is stated on p. 38, without an unrestricted proof. Conjecture 5.1 and Proposition 5.4 on p. 46 isolate the missing step: the latter achieves the formula subject to the restriction that each rank has size at most two. Theorem 3.11 gives an earlier 1-Lipschitz profile reduction, which does not imply that restriction. The report gives finite numerical values for $n\leq 6$ and also treats a two-column rectangular poset.

Our theorem removes the width-two assumption in the first remaining range.

**Theorem 1.** For every integer $n\geq 3$ and every integer $3n-1\leq k\leq 4n-4$, put

$$
E=k-(N+1),\qquad D=N-E.
$$

Then $E\geq n$, $1\leq D\leq n-2$, and

$$
J(n,k)=2^{D-1}F_{E-D+3}
      =2^{4n-k-4}F_{2k-6n+7}.
$$

Every extremal subset has each of its rank widths equal to one or two. More precisely, its rank profile has $D+1$ isolated singleton ranks (including the two endpoints), interleaved with $D$ runs of twos. Of the run lengths, $D-1$ are one and the remaining one is $E-D+1$. Conversely, every such rank profile, when realized by the centered construction of Section 2, is extremal.

The converse concerns the existence of a centered extremal realization for each stated profile; it does not assert that every geometric realization of the profile is extremal. In particular, the column-filling construction of [2, Conjecture 2.6] attains the optimum in the stated range.

# 2. The fixed-rank compression, recalled and proved

We first give a self-contained account of the old fixed-profile theorem. The key mechanism is the same prefix-sum majorization as that credited to Kittipassorn in [2, Appendix A, Proposition 6.1]. We include it to specify all details about ties, truncation and boundaries, not as a new result.

On rank $i$, use the coordinate $d=y-x$. If $i$ is even, order the possible values by

$$
0,\ 2,\ -2,\ 4,\ -4,\ \ldots;
$$

if $i$ is odd, use

$$
1,\ -1,\ 3,\ -3,\ 5,\ -5,\ \ldots.
$$

These orders are understood on the infinite parity line first, then truncated to the available grid positions. In fact the positions of a rank in the square form an initial segment of its infinite order. A centered profile realization selects the first $r_i$ entries of this order at every rank. The sign of the tie-breaking is fixed throughout. Using the opposite sign throughout gives the reflected construction.

Each grid edge between consecutive ranks changes $d$ by one. Consequently the first position in either rank has neighbors with indices $1,2$ in the other rank, and a position with index $j\geq 2$ has neighbors with indices $j-1,j+1$. This describes the infinite parity lines; a missing position in the finite square, or an unselected position, is assigned count zero. The same index description works when following edges backward.

For a fixed subset, let the prefix count of a selected point be the number of directed paths from $(1,1)$ to that point within the subset. Its suffix count counts paths from that point to $(n,n)$. Both are zero at absent points. In the centered realization, the prefix counts in order of preferred positions of any rank form a nonnegative nonincreasing sequence. Indeed, if the previous sequence is $b_1\geq b_2\geq\cdots\geq 0$ (padded with zeros), then before truncation the next sequence is

$$
b_1+b_2,\quad b_1+b_3,\quad b_2+b_4,\quad b_3+b_5,\quad\ldots.
$$

It is nonincreasing, and restricting to an initial segment and padding by zeros preserves this property. Start with the first rank and induct. The same argument from the last rank proves the assertion for suffix counts.

**Lemma 2 (Kittipassorn, via Luo [2]).** For any feasible rank profile, a centered realization has at least as many full maximal chains as any other realization.

**Proof.** If some rank is empty, the claim is trivial. Otherwise compare an arbitrary realization with its centered one, for the same profile. Let $(a_j)$ be the nonincreasing rearrangement of the arbitrary prefix counts in a given rank, and $(b_j)$ the preferred-order prefix counts in the centered realization, padding both by zeros. Write $S_t(a)=\sum_{j=1}^t a_j$, with $S_0(a)=0$, and similarly for $b$.

We prove by induction on the ranks that $S_t(a)\leq S_t(b)$ for every $t\geq 0$. At the first rank this holds, since the only point is selected. For the transition to the next rank, consider any $t$ chosen vertices of that rank, where $1\leq t\leq r_{i+1}$. The sum of their prefix counts is a weighted sum of the previous prefix counts. A previous-rank vertex can be a predecessor of at most two of the chosen vertices, so its weight is in $\{0,1,2\}$ and the total weight is at most $2t$. Moreover at most $t-1$ previous-rank vertices can have weight two: each such vertex corresponds to a distinct adjacent pair among the chosen positions on the parity line, whose induced adjacency graph has at most $t-1$ edges.

The decreasing rearrangement of these weights therefore has all its prefix sums bounded by those of the sequence with $t-1$ entries equal to two followed by two entries equal to one and then zeros. In fact, the bound on a prefix of length $q$ is $2q$ for $q\leq t-1$, at most $2t-1$ for $q=t$, and at most $2t$ for $q\geq t+1$. Rearranging the weights against decreasing nonnegative $(a_j)$ cannot decrease the weighted sum, and summation by parts with these prefix bounds gives

$$
\sum_{\text{chosen next vertices}} \text{prefix count}
\ \leq\ 2S_{t-1}(a)+a_t+a_{t+1}
\ =\ S_{t-1}(a)+S_{t+1}(a).
$$

By induction this is at most $S_{t-1}(b)+S_{t+1}(b)$. On the centered next rank the first $t$ positions attain exactly the latter expression: their predecessor multiplicities on the infinite parity line are two for the first $t-1$ positions and one for positions $t,t+1$. Counts at absent positions are zero, so this identity includes the finite-grid boundaries. These first $t$ positions have the largest centered prefix counts, by the monotonicity above. Taking the $t$ largest arbitrary next counts proves the inductive comparison for $t\leq r_{i+1}$. For larger $t$ the sums are unchanged by the extra zeros. Finally at rank $N$ there is just one point, whose prefix count is the number of full maximal chains. This establishes the lemma. $\square$

# 3. Strict exchange: every extremizer has width at most two

We now give the new step that removes the hypothesis of [2, Proposition 5.4]. In the range of Theorem 1 a full path can be selected, with any necessary extra points added, so the extremal number of paths is positive. Every extremal subset therefore has at least one point in each rank, and the two endpoint ranks have width one.

Suppose for contradiction that some extremal profile has maximum width $m\geq 3$. By Lemma 2 its centered realization $T$ is also extremal. Let $P=M(T)>0$ and choose a rank of maximum width $m$. Denote its preferred-order prefix counts by $f_1,\ldots,f_m$ and suffix counts by $g_1,\ldots,g_m$. Both sequences are nonincreasing and nonnegative. Every full path intersects that rank in exactly one point, and joining a prefix and suffix at that point gives a full path uniquely. Hence

$$
P=\sum_{j=1}^m f_jg_j.
$$

**Removal.** Delete the last preferred point of this rank. The remaining realization is still centered. The path loss is exactly $f_mg_m$.

Let $(a_j)$ be the preceding-rank preferred-order prefix counts, padded by zeros. The chosen rank is internal, and its preceding rank has width at most $m$. Thus $a_{m+1}=0$. By the adjacency rule of Section 2 and $m\geq 3$,

$$
f_m=a_{m-1},\qquad f_1=a_1+a_2\geq 2a_{m-1}=2f_m.
$$

Apply the same reasoning to the following-rank suffix counts to obtain $g_1\geq 2g_m$. Consequently

$$
P\geq 4f_mg_m+(m-1)f_mg_m=(m+3)f_mg_m.
$$

This remains valid if a count is zero. The number $P'$ of paths after removal therefore satisfies

$$
P'\geq \left(1-\frac{1}{m+3}\right)P\geq \frac56P>0.
$$

**Addition.** There is an internal rank of width one in the original profile. Otherwise, with two endpoint ranks of width one, all $N-1$ internal ranks of width at least two would give total size at least $2N=4n-4$; the strictly wider rank would give at least $4n-3$, contrary to $k\leq 4n-4$. This singleton rank is different from the removed point's rank and remains a singleton after removal. Every internal rank of the square has capacity at least two.

Now add the second preferred point at this singleton rank, maintaining a centered realization. Evaluate all counts just after removal and before addition. The old point at the singleton rank is its first preferred position; all $P'$ full paths pass through it. Write its prefix and suffix counts as $u$ and $v$, so $uv=P'$.

In each adjacent rank the first preferred position is a neighbor of both the first and second preferred positions of the singleton's rank. For example, on the prefix side the first preferred count of the singleton is the sum of the first two preceding-rank counts, and the second preferred point has the first preceding-rank point as a predecessor. Since that preceding count sequence is nonincreasing, the prefix count obtained by adding the second point is at least $u/2$. Similarly its suffix count is at least $v/2$. Counts reaching or leaving these points depend only on the earlier or later ranks, respectively, so adding a point within the rank does not change the counts for the original point. The new full paths through the added point are disjoint from those through the original one, and there are at least $uv/4=P'/4$ of them.

Let $P''$ denote the path count after this addition. The cardinality returns to $k$, but

$$
P''\ \geq\ \frac54P'\ \geq\ \frac54\cdot\frac56P
     =\frac{25}{24}P\ >\ P.
$$

This contradicts extremality. Thus every extremal centered profile has width at most two. Since replacing any extremal subset by the centered realization of its own profile cannot decrease the path count, the conclusion holds for every extremal subset, not only centered ones.

The strict exchange applies because $P>0$ and $k\leq 4n-4$; we use it here in the range of Theorem 1. It does not merely give a width-two competitor for particular profiles.

# 4. Exact Fibonacci count and equality profiles

This section rederives the old width-two computation of [2, Proposition 5.4], including its nonstrict product inequality and equality conditions. In the previous section we proved that this computation controls the unrestricted maximum.

A positive centered profile of width at most two has singleton endpoints. The number of twos is

$$
E=k-(N+1),
$$

and the number of ones is $N+1-E=D+1$. Let $t$ be the number of runs of twos and let their lengths be $\ell_1,\ldots,\ell_t\geq 1$, with $\sum_{i=1}^t\ell_i=E$. There is at least one singleton between consecutive runs and at each endpoint, so $1\leq t\leq D$. In our range $E-D=2k-6n+4\geq 2$, and in particular $E\geq D$.

At a run of length $\ell$, the two first counts from a preceding singleton, each relative to one path arriving there, are $(1,1)$. The preferred adjacency rule shows that each further width-two rank transforms a count pair $(p,q)$ into $(p+q,p)$. The following singleton can be reached from both points of the last pair. Thus the number of ways to go through this run from the preceding singleton to the following singleton is $F_{\ell+2}$. Consecutive singleton ranks are joined by an edge and introduce factor one. The path count for the centered realization is exactly

$$
\prod_{i=1}^t F_{\ell_i+2}.
$$

For integers $a,b\geq 1$ the precise Fibonacci identity is

$$
2F_{a+b+1}-F_{a+2}F_{b+2}=F_{a-1}F_{b-1}.
\tag{1}
$$

For fixed $b$, both sides satisfy the Fibonacci recurrence as functions of $a$. At $a=1$ both sides vanish, and at $a=2$ both equal $F_{b-1}$, since $2F_{b+3}-3F_{b+2}=F_{b+1}-F_b=F_{b-1}$. This proves (1). In particular, if both $a,b\geq 2$ the inequality $F_{a+2}F_{b+2}\leq 2F_{a+b+1}$ is strict; if either is one, equality holds. This is the nonstrict merging inequality required in the width-two computation, with explicit equality conditions.

Replacing two run lengths $a,b$ by $1,a+b-1$ does not decrease the product, because the latter two factors have product $2F_{a+b+1}$. Repeating, or inducting directly with (1), for fixed $t$ the maximum product is

$$
2^{t-1}F_{E-t+3}.
$$

Moreover, equality for fixed $t$ requires at most one run length exceeding one: if two exceed one, merge that pair first to get a strict increase. Conversely the profile of run lengths with all but one equal to one realizes the displayed product.

For $t<D$ the displayed bound strictly increases when $t$ is increased by one:

$$
2^tF_{E-t+2}>2^{t-1}F_{E-t+3}.
$$

Indeed $E-D\geq 2$, so $E-t+2\geq 5$ for $t<D$, and $2F_s-F_{s+1}=F_{s-2}>0$ for $s\geq 3$. It follows that the largest possible product is $2^{D-1}F_{E-D+3}$. It is attained by taking $D$ runs separated by singletons, $D-1$ runs of length one and one of length $E-D+1$. This uses exactly $E$ widths of two and $D+1$ widths of one. Such a profile is feasible in the square because every internal rank has capacity at least two. The placement of the preferred positions works for all possible locations of the long run.

The strict comparisons also show that every centered extremizer has this rank profile: it must have exactly $D$ runs, all the required singleton separators and endpoints, and exactly one run longer than one (since $E-D\geq 2$). This means there are no consecutive singleton ranks, as their total number is exactly $D+1$. Lemma 2 transfers the necessary rank-profile conditions to every arbitrary extremizer. The centered realization supplies the asserted converse.

Finally, the column-filling construction from Kittipassorn's conjecture corresponds precisely to one such profile in this range. Its first $2n-1$ points, filling columns $d=0,1$, give one point in every rank. Filling column $d=-1$ then places a second point at each of the $n-1$ odd ranks, reaching $3n-2$ points. Put $c=k-(3n-2)$, so $1\leq c\leq n-2$. The next $c$ points lie in column $d=2$ at the first $c$ eligible even ranks, thereby joining the first $c+1$ runs of twos into one run of length $2c+1=E-D+1$. The other runs retain length one. The construction is centered with the stipulated ties, and hence is optimal. This proves Theorem 1 and the stated part of Kittipassorn's conjecture. $\square$

# 5. Scope and finite illustrations

The new argument is the strict width exchange, not the fixed-rank compression or the conditional width-two Fibonacci enumeration. In combination it gives the unrestricted value and necessary equality rank profiles for the first remaining size range $3n-1\leq k\leq4n-4$ of Question 9. The known smaller-size results of [2] are not presented as new, and larger cardinalities in the square are not treated here. In particular, this result is not a solution of the unrestricted square-poset question for all $k$, nor a claim about the separate Boolean-lattice conjectures in [1].

The finite verifier below uses exact integers. It tests the merging identity, independently enumerates all $k$-point configurations of the $3\times3$ and $4\times4$ squares in the target range, and enumerates all positive centered rank profiles in that range for $3\leq n\leq 7$. It checks the strict exchange inequality, the proposed extremal values, and the equality rank-profile characterization on these instances. It additionally uses the direct grid recurrence to cross-check preferred-order path counts through $n=5$. These are finite illustrations, not the proof of the infinite theorem.

~~~python
#!/usr/bin/env python3
"""Exact finite illustrations for the square-poset chain theorem."""
from itertools import combinations


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def target(n, k):
    return (2 ** (4*n-k-4))*fib(2*k-6*n+7)


def preferred_count(widths):
    a = [1]
    for w in widths[1:]:
        def prev(i):
            return a[i-1] if 1 <= i <= len(a) else 0
        a = [prev(1) + prev(2)] + [
            prev(j-1) + prev(j+1) for j in range(2, w+1)
        ]
    return a[0]


def runs(widths):
    out = []
    length = 0
    for w in widths:
        if w == 2:
            length += 1
        elif length:
            out.append(length)
            length = 0
    assert length == 0
    return out


def extremal_profile(n, k, widths):
    if any(w not in (1, 2) for w in widths):
        return False
    e = k-2*n+1
    d = 2*n-2-e
    return sorted(runs(widths)) == [1]*(d-1) + [e-d+1]


def rank_profiles(n):
    caps = [min(i+1, 2*n-1-i) for i in range(2*n-1)]
    low, high = 3*n-1, 4*n-4
    suffix = [0]*(len(caps)+1)
    for j in range(len(caps)-1, -1, -1):
        suffix[j] = suffix[j+1]+caps[j]

    def visit(j, used, sofar):
        if j == len(caps):
            yield tuple(sofar)
            return
        remaining = len(caps)-j-1
        for w in range(1, caps[j]+1):
            s = used+w
            if s+remaining <= high and s+suffix[j+1] >= low:
                yield from visit(j+1, s, sofar+[w])

    yield from visit(0, 0, [])


def grid_count(n, selected):
    p = {}
    for i in range(n):
        for j in range(n):
            if (i, j) not in selected:
                continue
            p[i, j] = (1 if (i, j) == (0, 0)
                       else p.get((i-1, j), 0)+p.get((i, j-1), 0))
    return p.get((n-1, n-1), 0)


def preferred_set(n, widths):
    result = set()
    for s, w in enumerate(widths):
        layer = [(i, s-i) for i in range(n) if 0 <= s-i < n]
        layer.sort(key=lambda p: (abs(p[1]-p[0]), p[0]-p[1]))
        result.update(layer[:w])
    return result


def width_profile(n, selected):
    out = [0]*(2*n-1)
    for i, j in selected:
        out[i+j] += 1
    return tuple(out)


for a in range(1, 65):
    for b in range(1, 65):
        assert 2*fib(a+b+1)-fib(a+2)*fib(b+2) == fib(a-1)*fib(b-1)
print("Fibonacci merge: 4096 exact integer identities.")

for n in (3, 4):
    points = [(i, j) for i in range(n) for j in range(n)]
    cases = 0
    maxima = []
    for k in range(3*n-1, 4*n-3):
        best = 0
        for tup in combinations(points, k):
            selected = set(tup)
            count = grid_count(n, selected)
            widths = width_profile(n, selected)
            assert count <= preferred_count(widths) if all(widths) else count == 0
            assert count <= target(n, k)
            if count == target(n, k):
                assert extremal_profile(n, k, widths)
            best = max(best, count)
            cases += 1
        assert best == target(n, k)
        maxima.append(best)
    print(f"Arbitrary n={n}: {cases} configurations, maxima {maxima}.")

for n in range(3, 8):
    cases = wide = 0
    maxima = {k: 0 for k in range(3*n-1, 4*n-3)}
    for w in rank_profiles(n):
        k = sum(w)
        count = preferred_count(w)
        assert count <= target(n, k)
        assert (count == target(n, k)) == extremal_profile(n, k, w)
        if n <= 5:
            assert count == grid_count(n, preferred_set(n, w))
        if max(w) >= 3:
            u = list(w)
            u[u.index(max(u))] -= 1
            i = next(i for i in range(1, len(u)-1) if w[i] == 1)
            u[i] += 1
            assert 24*preferred_count(u) >= 25*count
            wide += 1
        maxima[k] = max(maxima[k], count)
        cases += 1
    assert all(v == target(n, k) for k, v in maxima.items())
    print(f"Centered n={n}: {cases} profiles, {wide} exchanges, maxima {list(maxima.values())}.")
print("All finite illustrations passed; the manuscript proves the infinite range.")
~~~

# References

[1] J. R. Johnson, I. Leader and P. A. Russell, *Set systems containing many maximal chains*, Combinatorics, Probability and Computing 24(3) (2015), 480–485. Question 9 (square grids); arXiv:1309.4643v1, p. 5. DOI: <https://doi.org/10.1017/S0963548314000510>. Author preprint: <https://arxiv.org/pdf/1309.4643v1>.

[2] O. K. Luo, *The Johnson–Leader–Russell question on square posets*, 2021 Hang Lung Mathematics Awards, Silver report, pp. 33–49 (with reviewers’ comments on p. 51). See Definitions 2.1–2.3, Lemma 2.5 and Conjecture 2.6 (p. 37), conjectured formula and Remark 2.7 (p. 38), Propositions 3.1 and 3.3, Theorem 3.11 (p. 43), Conjecture 5.1 and Proposition 5.4 (p. 46), Appendix A (pp. 48–49), and reviewers' comments (p. 51). <https://hlma.hanglung.com/assets/A0ABB8C2-4B3B-4C05-B47C-CEBC5B532172/11-Silver.pdf>. Kittipassorn's lemma and conjecture are attributed by Luo to T. Kittipassorn, unpublished manuscript (2014), [2, reference 2]; we have used the public report as the source, not claimed access to that unpublished manuscript. The report also credits T. Khovanova with the doubling observation.

**Status.** Mathematical research note. The proof and finite checks are intended to be directly inspectable; no claim of journal publication, external peer review, formal verification, or absolute priority is made.
