---
title: "The tiny zero-sum constant of C_{2^a} plus C_{3·2^a}"
date: 2027-01-01
---

# Abstract

For every integer $a\geq 1$, we prove
\[
 \mathsf{t}(C_{2^a}\oplus C_{3\cdot 2^a})=5\cdot 2^a-2,
\]
where $\mathsf{t}(G)$ is the least sequence length forcing a nonempty zero-sum subsequence of cross number at most one. This verifies Girard's 2012 rank-two Conjecture 1 for the ratio three and first invariant factor a power of two. The case $a=1$ is already known. Our argument uses the recent bounds of Mu, Qi and Yang to limit the number of terms with smaller orders. We compress pairs into the subgroup of half the exponent, repair the possible small remainders by phase-zero blocks, and simultaneously exclude a particular kind of extremal sequence so that the induction closes. The result is not a proof for arbitrary first invariant factor at ratio three, nor of the full rank-two conjecture.

# 1. Setting and prior results

A sequence over a finite abelian group $G$ is a finite list of group elements with repetitions allowed, considered up to permutation. Write $|S|$ for its length, $\sigma(S)$ for the sum of its terms, and
\[
 \mathsf{k}(S)=\sum_{g\mid S}\frac1{\operatorname{ord}(g)}
\]
for its cross number, with all multiplicities counted. A nonempty subsequence with sum zero is tiny if its cross number is at most one. The invariant $\mathsf{t}(G)$ is the least integer $t$ for which every sequence of length $t$ over $G$ contains a tiny subsequence. The short zero-sum invariant $\eta(G)$ instead uses the length bound $\exp(G)$.

Girard [1, Conjecture 1] conjectured equality
\[
 \mathsf{t}(C_m\oplus C_n)=\eta(C_m\oplus C_n)=2m+n-2
\]
for all positive integers $m\mid n$. In what follows, $P(m,k)$ denotes this equality for $n=km$.

We use the following results of Mu, Qi and Yang [2], specifically their version dated 29 December 2026.

* The known short zero-sum constant is $\eta(C_m\oplus C_{km})=(k+2)m-2$, as recalled in their introduction. Their Theorem 1.1 proves $\mathsf{t}(C_m^2)=3m-2$ for $m\geq2$.
* Their Theorem 1.2 establishes $P(m,k)$ when $k\geq7$, $m\leq3$, the group is a $p$-group, or $k=2$ and $m$ is a prime power. Their Theorem 1.4 gives a uniform sublinear error bound when the exact equality is not established.
* We use their Corollary 5.4 and the bound (5.4) following their Lemma 5.5. The exact specialization is given in Section 2. Their Lemma 2.1 is a general weighted compression principle; the special compressions needed here are justified directly by cross numbers.

For $m=2^a$ with $a\geq2$ and $k=3$, the group has both a nontrivial 2-part and a nontrivial 3-part, and none of the stated regimes of [2, Theorems 1.1 and 1.2] applies. The present argument concerns the direct existence invariant only. In particular the separate inverse multiplicity question in [2, Theorem 1.3] is outside our scope. A public repository note [3] reports a counterexample to removing an inverse multiplicity hypothesis for $C_2\oplus C_6$; it is not a counterexample to the direct equality here, and we make no claim to establish or verify its inverse result. The rank-three homocyclic results and counterexample in [4] concern a different family.

**Theorem 1.** For every integer $a\geq1$, putting $m=2^a$, we have $\mathsf{t}(C_m\oplus C_{3m})=5m-2$.

# 2. Weight conventions and the two inductive assertions

Let $G_m=C_m^2\oplus C_3$, which is isomorphic to $C_m\oplus C_{3m}$ for powers of two $m$. The last coordinate in $C_3$ will be called the phase. The natural integral weight of $g\in G_m$ is
\[
 w_m(g)=\frac{3m}{\operatorname{ord}(g)}.
\]
The weight of a subsequence is the sum of these weights. A nonempty zero-sum subsequence is tiny exactly when its weight is at most $3m$. A sequence containing no tiny subsequence does not contain the zero element.

We prove two assertions simultaneously for powers of two $m\geq2$:

* $P_m$: every sequence of length $5m-2$ over $G_m$ has a tiny subsequence.
* $Q_m$: no sequence of length $5m-3$ over $G_m$ with exactly one occurrence of a term of order three is tiny-free.

Here "tiny-free" means containing no tiny subsequence. The auxiliary assertion $Q_m$ is used only to obtain the induction for $P_m$. It is not an inverse classification of extremal sequences.

The lower bound in Theorem 1 is elementary. Take independent generators $e_1,e_2$ of orders $m,3m$ in $C_m\oplus C_{3m}$. The sequence
\[
 e_1^{m-1}e_2^{3m-1}(e_1+e_2)^{m-1}
\]
has length $5m-3$. If a nonempty subsequence with respective multiplicities $i,j,\ell$ has sum zero, then $i+\ell$ is divisible by $m$ and $j+\ell$ by $3m$. The case $\ell=0$ forces $i=j=0$. Otherwise $i=m-\ell>0$ and $j+\ell=3m$, so its weight is $3i+j+\ell>3m$. Thus the sequence is tiny-free. It follows that $P_m$ implies the asserted equality, and the known value of $\eta$ makes $P_m$ equivalent to $P(m,3)$.

For the inductive step assume $m\geq4$ and $P_{m/2}$. Consider a tiny-free sequence $S$ of length
\[
 |S|=5m-3+D,\qquad D\in\{0,1\}.
\]
Let $F$ count its terms of order $3m$, $E$ its terms of order $m$, and $Y$ all remaining terms. We also refer to the respective subsequences by these letters when there is no ambiguity. The natural weights of the first two types are 1 and 3.

We first deduce two facts from [2]. In the notation of [2, (5.4)], take $k=3$, $p=2$, $n=3m$ and the natural labels $w=w_m(g)$. Their quantities $d(w)=w/\gcd(w,3)$ and $Y_p$ satisfy $Y_2=Y$, since $m$ is a power of two and $d(w)>1$ exactly for orders not divisible by $m$. The error $e(m/2,3)$ in that formula is zero by $P_{m/2}$, and $\tau(3)=2$. Consequently (5.4) specializes to
\[
 2Y\leq Y+3-D,\qquad Y\leq3-D.                 \qquad\text{(1)}
\]
Their Corollary 5.4, using the divisor 2 in (5.1), also implies for $D=1$ that a term has odd order, because the terms of even order number at most
\[
 2(\mathsf{t}(2G_m)-1)+3=5m-3.
\]
Such a term, being nonzero, has order three. In particular, if $D=1$, then $1\leq Y\leq2$ and $S$ contains an order-three term.

Another useful bound follows from the square-group theorem of [2]. Among the $F$ terms, pair terms of opposite phases as much as possible, and partition the remaining (all same-phase) terms into triples, discarding at most two. Every block has phase zero, weight at most 3, and sum in $C_m^2\oplus\{0\}$. There are at least $\lfloor F/3\rfloor$ blocks: if $h$ opposite-phase pairs are used, the number is $h+\lfloor(F-2h)/3\rfloor=\lfloor(F+h)/3\rfloor$.

Together with the $E$ singletons, their sums form a tiny-free sequence over $C_m^2$. Indeed, a selected sum of order $o\mid m$ corresponds to a block of original weight at most $3\leq 3m/o$, three times its natural weight $m/o$ in the square group. Thus a tiny subsequence there would lift to a tiny subsequence here. By [2, Theorem 1.1],
\[
 E+\lfloor F/3\rfloor\leq3m-3,\qquad
 \lceil2F/3\rceil\geq2m+D-Y.                   \qquad\text{(2)}
\]
Two consequences that will be used are
\[
 \begin{aligned}
 D=1,\ Y=1&\ \Longrightarrow\ F\geq3m-1,\\
 D=0&\ \Longrightarrow\ F\geq3m-5.
 \end{aligned}                                                    \qquad\text{(3)}
\]

# 3. Pair compression into the group of half the exponent

Write $H=2G_m\cong G_{m/2}$. The quotient $G_m/H$ is $C_2^2$. Every $F$ or $E$ term has a nonzero image in this quotient; every $Y$ term lies in $H$. Pair the $F$ terms within each of the three nonzero quotient classes, and do the same separately for the $E$ terms. Use a maximal pairing within each class, discard no terms yet, and let $r_F,r_E$ count the unmatched terms, so
\[
 0\leq r_F,r_E\leq3,\qquad r=r_F+r_E\leq6.
\]
The unmatched quotient images are distinct within each of the two types.

Replace every pair by its sum in $H$ and keep all $Y$ terms as singletons. We call this the pair compression, and leave its unmatched terms available for a possible extra block. The resulting sequence has length
\[
 L=\frac{5m-3+D+Y-r}{2},\qquad
 r\equiv 5m-3+D-Y\pmod2.                         \qquad\text{(4)}
\]
We verify the weight control for lifting. An $F$ pair has original weight 2; its sum in $H$ has order dividing $3m/2$, so its natural weight in $H$ is at least 1. An $E$ pair has weight 6, with phase-zero sum of order dividing $m/2$, so its natural weight in $H$ is at least 3. A retained singleton has original natural weight exactly twice its natural weight in $H$. Consequently the weight of each original block is at most twice the natural weight of its compressed sum. All blocks are disjoint. Any tiny subsequence of the compressed sequence in $H$ would expand to a zero-sum subsequence of original weight at most $2(3m/2)=3m$. Thus the compressed sequence is tiny-free. This argument also applies to repeated compression: bounds multiply, and all blocks remain disjoint.

We need one extra block in several cases. The following two choices have phase zero, lie in $H$, and are disjoint from the pairs and singletons:

1. If there are three unmatched $F$ terms whose phases are identical, use all three. Their quotient images are the three nonzero elements of $C_2^2$, so both the quotient sum and the phase are zero. The original weight is 3.
2. If two unmatched $F$ terms have opposite phases, and an unmatched $E$ term has quotient image equal to the sum of the two $F$ images, use these three terms. Their quotient sum and phase are zero and their original weight is 5.

Each such extra block has weight at most 6, which is at most twice the natural weight in $H$ of its phase-zero sum (order dividing $m/2$). So the lifting argument remains valid upon adjoining its sum to the compressed sequence. If the sum is zero, the block itself is already tiny, which is impossible under the assumption. Neither correction can produce a term of order three: it has zero phase. Nor can an $E$ pair produce one. Therefore any new order-three occurrence in a compression with these corrections must have come from an $F$ pair, of original weight 2. Every pre-existing order-three occurrence is retained as a $Y$ singleton.

Notice the following precise availability facts. If $r_F=3$, then either the first correction works, or the phases have a split of two versus one. In the latter case there are two opposite-phase pairs among the three unmatched $F$ terms, and the sums of their quotient images are distinct nonzero classes. If $r_E\geq2$, at least one of those classes occurs among the unmatched $E$ terms, so the second correction works. If $r_F=2,r_E=3$ and the two $F$ phases are opposite, their quotient sum is certainly present among the unmatched $E$ images, and again the second correction works.

# 4. The initial auxiliary case

The base assertion $P_2$ is known by [2, Theorem 1.2]. We now give an analytic proof of $Q_2$, along with the precise small structure needed later.

Work in $G_2=C_2^2\oplus C_3$ with weight budget 6. A nonzero term has order 2, 3 or 6. An order-three term has square coordinate zero and nonzero phase. Let $S$ be tiny-free of length 7, containing at least one order-three term $z$. Write $+z$ for its phase and $-z$ for the opposite phase. There can be only one or two order-three occurrences, all equal to $z$: opposite phases together or three equal terms would give a tiny subsequence. Write $h$ for their number.

Call order-six terms $F$ and order-two terms $E$ as before. An $E$ term is a nonzero square coordinate with phase zero, and its weight is 3. The $E$ terms have distinct square coordinates, since a repeat would give a tiny pair. There are at most three. An $F$ term has weight 1, nonzero square coordinate and nonzero phase. If its square coordinate occurs among the $E$ terms, its phase must be $+z$: with phase $-z$, this $F$ term, the matching $E$ term and $z$ would sum to zero at cost 6.

Suppose first $h=2$. Two $F$ terms of the same square coordinate are impossible, since their sum can be completed using zero, one or two copies of $z$ with total weight at most 6. Thus $F\leq3$ and $E\leq3$. The relation $F+E=5$ allows only $(F,E)=(2,3)$ or $(3,2)$. In the second case all three square classes occur among the $F$ terms, two of them with phase $+z$ by the matching $E$ terms. If the third has phase $+z$, the three $F$ terms sum to zero at cost 3. If it has phase $-z$, pair it with one of the first two; the remaining square class belongs to the $E$ terms and completes a weight-5 zero sum. Both cases are impossible.

We have proved that when $h=2$, $F=2$, $E=3$, the two $F$ terms have distinct nonzero square coordinates, both of phase $+z$, and the $E$ terms are exactly the three nonzero square coordinates at phase zero. In particular, their two $F$ terms, the $E$ term of the complementary square class (the sum of the two $F$ classes), and either copy of $z$ have sum zero. This four-term sum has weight 7 in $G_2$, and hence is not itself tiny in $G_2$. Its use later will rely on a cheaper original block for a newly created copy of $z$.

Suppose now $h=1$. Whenever the same square class occurs at least twice among $F$, both phases in every such pair must be $-z$: opposite phases sum to zero, and two $+z$ phases can be completed by the retained $z$ at cost 4. Such a repeated class cannot occur among $E$, by the matching condition above. Its multiplicity is at most three because four copies of phase $-z$ in the class together with $z$ have sum zero and cost 6.

We have $F+E=6$. Consider the four possible values of $E$.

* $E=3$: each $F$ class can occur at most once, with phase $+z$. The three $F$ terms occupy all classes and sum to zero.
* $E=2$: there are four $F$ terms. The square class missing from $E$ occurs at least twice and at most three times, all of phase $-z$. At least one of the $E$-supported classes also occurs among $F$, with phase $+z$. The corresponding opposite-phase $F$ pair and an $E$ term of the other supported square class give a zero sum of weight 5.
* $E=1$: write $A$ for the square class of the $E$ term and $B,C$ for the other two. There are five $F$ terms. Class $A$ occurs at most once and has phase $+z$ if present. Both $B$ and $C$ must occur (each has multiplicity at most three), and one at least twice. For any $F$ terms in $B,C$, opposite phases would give a weight-5 zero sum with the $E$ term in $A$. Since at least one class repeats with phase $-z$, all $F$ terms in $B,C$ have phase $-z$. If an $F$ term in $A$ is present, one term from each class together with $z$ gives a zero sum of weight 5. Otherwise $B,C$ each occur at least twice; take two from each and add $z$, at total weight 6.
* $E=0$: the six $F$ terms have at least two repeated classes, by the multiplicity bound of three per class. Take two from each repeated class and add $z$, giving a weight-6 zero sum.

All cases contradict tiny-freeness. This proves $Q_2$ without computation and completes the structural claim: a tiny-free sequence of length 7 containing an order-three term has the specific two-$z$ structure above.

# 5. The existence step of the induction

Assume $m\geq4$, and both $P_{m/2}$ and $Q_{m/2}$ are established. Suppose for contradiction that $S$ is tiny-free of length $5m-2$, so $D=1$. By Section 2 it contains an order-three term $z$ and $1\leq Y\leq2$.

In the pair compression, if $r\leq Y+2$, formula (4) gives $L\geq5m/2-2$. This contradicts $P_{m/2}$. Otherwise the parity condition in (4), together with $r\leq6$, leaves only $Y=2,r=6$ or $Y=1,r=5$. In both cases the pair compression has length exactly $5m/2-3$.

If $Y=2,r=6$, then $r_F=r_E=3$ and an extra correction is available as shown in Section 3. Adjoining it gives the length required by $P_{m/2}$, a contradiction. If $Y=1,r=5$, either $r_F=3,r_E=2$ or $r_F=2,r_E=3$. Again a correction works in the first case, and in the second if the two unmatched $F$ phases are opposite. We need only consider the remaining case, with $Y=1,r_F=2,r_E=3$ and same-phase unmatched $F$ terms.

Here $Y=1$ means the only term of smaller order is the retained $z$. By (3), $F\geq3m-1$, and $F$ is even because pairing leaves exactly two unmatched $F$ terms. Since $m$ is even, $F\geq3m$.

No $F$ pair used in the compression can have sum of order three. Indeed a pair with sum $-z$ already forms a tiny subsequence with the retained $z$, at weight $2+m\leq3m$. If its sum is $z$, remove the pair and retain at least $3m-2$ other $F$ terms. In the quotient $G_m/C_3\cong C_m^2$, the known short zero-sum constant $3m-2$ furnishes a nonempty subsequence $U$ of these terms of length at most $m$ with sum in the phase subgroup. If its sum is zero, it is tiny. If its sum is $-z$, use $U$ and the retained $z$. If its sum is $z$, use $U$, the retained $z$ and the pair that sums to $z$. The weight in every case is at most $2m+2\leq3m$. These are all possible sums in the phase subgroup, and each gives a contradiction.

Thus the pair compression in the remaining case retains exactly one order-three occurrence, namely $z$, and has length $5m/2-3$. This contradicts $Q_{m/2}$. We have proved $P_m$.

# 6. The auxiliary step of the induction

Assume $m\geq4$, $P_{m/2}$ and $Q_{m/2}$. Now suppose $S$ is tiny-free of length $5m-3$ with exactly one order-three occurrence $z$. Hence $D=0$ and $1\leq Y\leq3$.

By (4), the pair compression has length at least $5m/2-3$ when $r\leq Y+3$. Its only possible failure is $Y=1,r=6$: for $Y=2$ the parity bound gives $r\leq5$, and for $Y=3$ we always have $r\leq6$. In the failure case $r_F=r_E=3$, so one of the phase-zero corrections of Section 3 increases the length to $5m/2-3$. It follows that in every case there is a tiny-free compressed sequence of length at least $5m/2-3$. By $P_{m/2}$ the length must be exactly $5m/2-3$.

This sequence contains the retained $z$. By $Q_{m/2}$, it must contain at least one more order-three occurrence. All order-three occurrences in a tiny-free sequence agree, and at most two are possible (two opposite phases or three copies of the same phase sum to zero with cross number at most one). Consequently the new occurrence equals $z$. By the phase-zero nature of the corrections and the weight classification in Section 3, this additional $z$ is the sum of an original $F$ pair of weight 2. This cheap occurrence will be used to reach a contradiction.

## 6.1. The cases $m=4$ and $m=8$

For $m=4$, the compressed sequence is over $G_2$, of length 7. Its structure in Section 4 implies that the two full-order terms, the complementary order-two term, and the new $z$ sum to zero. Expand into the original disjoint blocks. In $G_2$ the first three terms have natural weights $1,1,3$, so their original weights are at most $2,2,6$, respectively, by the lifting bound. The new $z$ has original weight 2. Thus this zero sum expands to weight at most
\[
 2+2+6+2=12=3m,
\]
contradicting tiny-freeness and proving $Q_4$.

For $m=8$, the first compressed sequence is over $G_4$ of length 17, and contains the retained $z$ and the new cheap $z$. Use (1) in $G_4$ with $D=0$ and the already established $P_2$ to bound its $Y$ count by 3. In particular $2\leq Y\leq3$, as both order-three terms contribute to $Y$. A second pair compression to $G_2$ has length at least 7 by formula (4) with $m=4,D=0$: if $Y=2$, parity gives $r\leq5$; if $Y=3$, $r\leq6$. No correction is needed. Both $z$ occurrences remain singletons. The length is exactly 7 by $P_2$.

Once again Section 4 describes the whole final sequence. The two full-order terms, complementary order-two term, and the occurrence of $z$ created in the first compression have sum zero. By the two stages of weight control, original weights of the first three terms are at most $4,4,12$, respectively. The chosen $z$ retained its original pair of weight 2. Expanding yields a nonempty zero sum of weight at most
\[
 4+4+12+2=22<24=3m.
\]
Thus $Q_8$ holds.

## 6.2. All remaining powers of two

Let $m\geq16$. We show directly that there cannot be an original $F$ pair with sum $z$, where $z$ is the unique order-three term of the hypothesized sequence from Section 6. By (3), $F\geq3m-5$. Removing that pair leaves at least $3m-7$ terms of $F$. The number of remaining $F$ and $E$ terms together is
\[
 F+E-2=5m-5-Y\geq5m-8\geq3m-2.
\]
Choose a subsequence of $3m-2$ such terms with at most five $E$ terms, using as many available $F$ terms as necessary. In $G_m/C_3\cong C_m^2$, there is a nonempty short zero-sum subsequence $U$ of length at most $m$. Its original weight is at most $m+10$, since weight 3 rather than 1 occurs at most five times, and its sum in $G_m$ is one of $0,z,-z$.

In the first case $U$ is already tiny. In the second case use $U$ together with the retained $z$ and the pair that sums to $z$. In the third case use $U$ with the retained $z$. All are zero sums and the largest of the required weight bounds is
\[
 (m+10)+m+2=2m+12\leq3m.
\]
This contradicts tiny-freeness. But the second occurrence of $z$ required in the compressed sequence can only have come from precisely such a pair. Therefore $Q_m$ holds for every power of two $m\geq16$ under the stated inductive hypotheses.

# 7. Conclusion and verification

The base $P_2$ is known, and $Q_2$ was proved analytically. For each successively doubled $m$, Section 5 proves $P_m$ from $P_{m/2},Q_{m/2}$, while Section 6 proves $Q_m$ from the same lower hypotheses and, for the second compression at $m=8$, the already known $P_2$. The special cases $m=4,8$ precede the uniform argument for $m\geq16$. Hence simultaneous induction gives all $P_m,Q_m$.

Combining $P_m$ with the explicit lower-bound sequence in Section 2 proves Theorem 1. The proof does not need a computer search for larger $m$, an assumed inverse multiplicity classification, or equality of cross number rather than the inequality in the definition.

The accompanying Python script independently checks the length-seven base structure in $C_2^2\oplus C_3$ using exact integer weights, both by subset enumeration and by a reachable-sum algorithm. It also checks the small remainder correction cases, the integer count bounds used above, the lifting budgets for the two small doubled cases, and bounded examples of the lower-bound sequence. The finite checks are reproducible regression tests of the proof, not a substitute for its analytic base classification or simultaneous induction.

This is an AI-assisted research note, internally mathematically reviewed. It is not an external peer-reviewed publication or a formal kernel-checked proof. The novelty claim is limited to the indicated infinite family beyond the cited known cases, not an assertion of absolute priority.

# References

[1] B. Girard, *On a combinatorial problem of Erdős, Kleitman and Lemke*, Advances in Mathematics **231** (2012), 1843–1857, especially Conjecture 1 in Section 6. DOI: [10.1016/j.aim.2012.06.025](https://doi.org/10.1016/j.aim.2012.06.025). [arXiv:1010.5042v2](https://arxiv.org/pdf/1010.5042v2).

[2] Y. Mu, H. Qi and W. Yang, *Tiny zero-sum subsequences over finite abelian groups of rank two*, [arXiv:2612.46627v1](https://arxiv.org/html/2612.46627v1), 29 December 2026. Introduction, Theorems 1.1–1.4, Lemma 2.1, Corollary 5.4 and inequality (5.4).

[3] blakestone-x/math, public repository note, *Kelvin-MuQiYang-Tiny-Zero-Sum-Multiplicity-Counterexample-20261230*, [fixed version](https://github.com/blakestone-x/math/blob/d536a9cef203089f87d793c1530531f732c13cf3/Additive-Combinatorics/Kelvin-MuQiYang-Tiny-Zero-Sum-Multiplicity-Counterexample-20261230/README.md). Self-reported result about an inverse claim, not used as a theorem.

[4] Y. Mu, H. Qi and W. Yang, *Tiny and short zero-sum subsequences over homocyclic groups*, [arXiv:2612.46654v1](https://arxiv.org/abs/2612.46654v1), 29 December 2026. A separate rank-three result.
