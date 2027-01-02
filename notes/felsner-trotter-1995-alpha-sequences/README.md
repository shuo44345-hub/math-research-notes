# The exact length of constant-weight alpha-sequences

**Research note, 2 January 2027.** An answer to Problem 2.2 of Felsner and Trotter (1995).

## Abstract

Felsner and Trotter asked for the maximum length $t(n,k)$ of a constant-weight alpha-sequence on an $n$-element ground set. Their construction gives length $\binom{n-1}{k}+1$. We prove that this is optimal for every $1\leq k\leq n$. The upper bound follows by observing that the omitted $k$-sets together with the first set generate all simplex-boundary vectors. It is also a direct consequence of the classical complete-hypergraph weak-saturation theorem or of Frankl's skew two-families theorem. We give the short self-contained argument and explicitly identify both established implications. The unrestricted, variable-weight alpha-sequence problem and the related order-preserving Gray-path problem are distinct and are not addressed here.

## 1. Definition and question

For positive integers $n,k$ with $1\leq k\leq n$, let $[n]=\{1,\ldots,n\}$. A constant-weight alpha-sequence is a list $C_1,\ldots,C_t$ of $k$-element subsets of $[n]$ satisfying

$$
C_2\not\subseteq C_1\quad(t\geq2)
$$

and

$$
C_j\not\subseteq C_{i-1}\cup C_i
\qquad(2\leq i<j\leq t).
$$

These conditions are equivalent to the consecutive-union condition of Felsner and Trotter [1, Section 2] with the convention $C_0=\varnothing$. The first pair condition is stated explicitly in Trotter's subsequent survey [2, p. 260], with an equivalent indexing of the remaining condition. In the constant-weight setting it ensures that $C_1,C_2$ are distinct; the remaining conditions ensure that all sets in the list are distinct. In particular, one cannot repeat the first set as the second to gain an artificial extra term.

Define $t(n,k)$ to be the largest admissible length. In the original paper [1, printed p. 26, Lemma 2.1], Felsner and Trotter constructed constant-weight alpha-sequences of length

$$
\binom{n-1}{k}+1.
$$

They stated that this lower bound is tight for $k=2$ and $k=n-1$, and asked for the general value in Problem 2.2 (printed p. 27). The lower bound involves $\binom{n-1}{k}$, not $\binom{n-1}{k-1}$; the printed formula and its recurrence make this explicit.

**Theorem.** With the preceding definition, for all positive integers $1\leq k\leq n$,

$$
t(n,k)=\binom{n-1}{k}+1.
$$

The convention is $\binom ab=0$ for nonnegative integers $a<b$. The theorem answers the full constant-weight problem, including the old cases $k=1,2,n-1,n$ and the previously unsettled intermediate weights. In particular for triples the exact value is $\binom{n-1}{3}+1$.

## 2. A self-contained upper bound by boundary vectors

We work over the two-element field $\mathbb F_2$. Let $V$ have a basis $e_D$ indexed by the $(k-1)$-subsets $D$ of $[n]$. (When $k=1$ this basis consists of the empty set.) For each $k$-subset $A$ define its unsigned simplex-boundary vector

$$
b_A=\sum_{\substack{D\subset A\\ |D|=k-1}}e_D.
$$

Two elementary facts suffice.

**Fact 1.** Whenever $U$ is a $(k+1)$-set,

$$
\sum_{\substack{A\subset U\\ |A|=k}} b_A=0.
$$

Indeed, each $(k-1)$-subset of $U$ occurs in precisely two of its $k$-subsets, so its coefficient in the sum is zero in $\mathbb F_2$. In the usual simplicial boundary language this is the boundary-of-a-boundary identity.

**Fact 2.** The dimension of the span of all the vectors $b_A$ is exactly $\binom{n-1}{k-1}$.

For independence consider all the $k$-sets containing $n$. The vector $b_{D\cup\{n\}}$ for a $(k-1)$-subset $D$ of $[n-1]$ has coefficient one at $e_D$, and coefficient zero at every other basis element indexed by a $(k-1)$-subset of $[n-1]$. Indeed, deleting $n$ gives precisely $D$, and every other deletion leaves $n$ in the resulting set. These vectors are therefore linearly independent. They span all the boundary vectors: if $n\notin A$, apply Fact 1 to $U=A\cup\{n\}$. Every other $k$-subset of $U$ contains $n$, so $b_A$ is the sum of vectors in the indicated independent family. The dimension claim follows. This argument includes $k=1$, and if $k=n$ the sole vector is already in the family.

Let $C_1,\ldots,C_t$ be any admissible sequence, and let $\mathcal M$ be the family of all $k$-sets absent from it. By distinctness,

$$
|\mathcal M|=\binom nk-t.
$$

Let $L$ be the span of the vectors $b_A$ with $A\in\mathcal M\cup\{C_1\}$. We claim that it contains all boundary vectors. Prove successively that $b_{C_i}\in L$ for $i=2,\ldots,t$. Since $C_{i-1}$ and $C_i$ are distinct and have the same cardinality, there is an element $x_i\in C_{i-1}\setminus C_i$. Let

$$
U_i=C_i\cup\{x_i\}\subseteq C_{i-1}\cup C_i.
$$

Every $k$-subset of $U_i$ other than $C_i$ is either omitted from the sequence or occurs before position $i$. It cannot occur later, by the defining consecutive-union condition. Thus Fact 1 writes $b_{C_i}$ as a sum of vectors $b_A$ already in $L$. The induction is complete, and vectors of omitted sets belong to $L$ by definition.

Now Fact 2 implies

$$
\binom{n-1}{k-1}=\dim L
\leq|\mathcal M|+1=\binom nk-t+1.
$$

Rearranging by Pascal's identity gives the desired upper bound:

$$
t\leq\binom nk-\binom{n-1}{k-1}+1
=\binom{n-1}{k}+1.
$$

There is no assumption that consecutive sets differ in just one element. For each transition, only one element of $C_{i-1}\setminus C_i$ is used. If $t=1$, the span assertion is immediate, and the same dimension inequality applies.

## 3. Two classical routes to the same upper bound

The argument just given is a small instance of established linear-algebraic techniques for weak saturation. For clarity we give the two direct deductions from earlier general results, so the precise contribution is the connection to the alpha-sequence problem and its exact value, not a new simplex-rank theorem or a new saturation theorem.

### 3.1. Weak saturation of a complete uniform hypergraph

For $s>r$, a family of $r$-sets on $[n]$ is weakly $K_s^{(r)}$-saturated in the complete $r$-uniform hypergraph if its missing sets can be added one at a time, each addition completing a new copy of the complete $r$-uniform hypergraph on $s$ vertices. For the minimization problem one need not require that there is no copy at the outset; see Pikhurko [3, pp. 435–436]. The classical formula [3, equation (1.2)] is

$$
\operatorname{wsat}(n,K_s^{(r)})
=\binom nr-\binom{n-s+r}{r}
\qquad(n\geq s\geq r\geq1).
$$

In [3] this formula is credited to the weak-saturation results of Lovász, Frankl and Kalai, in response to Bollobás.

Suppose $n>k\geq2$. Start from the family $\mathcal M\cup\{C_1\}$ and add $C_2,\ldots,C_t$ in their original order. For each $i$, the $(k+1)$-set $U_i$ from Section 2 has every one of its $k$-subsets already present except $C_i$, which is being added. Thus this addition completes a new $K_{k+1}^{(k)}$. After all the additions the hypergraph is complete. Therefore the starting family is weakly $K_{k+1}^{(k)}$-saturated. The classical formula immediately yields

$$
|\mathcal M|+1\geq \operatorname{wsat}(n,K_{k+1}^{(k)})
=\binom nk-\binom{n-1}{k}
=\binom{n-1}{k-1},
$$

giving precisely the same bound. The cases $k=1$ and $k=n$ can be handled directly because the distinct sets themselves limit the length to $n$ and $1$ respectively. The proof in Section 2 is the elementary simplex-boundary proof of the required weak-saturation lower bound in this application.

### 3.2. Frankl's skew two-families theorem

Another direct deduction uses Frankl's result [4], the skew version of Bollobás's two-families inequality. In its uniform form, for ordered pairs $(A_i,B_i)$ with $|A_i|=a$, $|B_i|=b$, $A_i\cap B_i=\varnothing$ and $A_i\cap B_j\ne\varnothing$ for $i<j$, the number of pairs is at most $\binom{a+b}{a}$.

Take $1\leq k\leq n-2$ (so the two family sizes are positive), and for each $i=2,\ldots,t$ use

$$
A_i=C_i,\qquad B_i=[n]\setminus(C_i\cup\{x_i\}).
$$

Then $|A_i|=k$, $|B_i|=n-k-1$, and $A_i\cap B_i=\varnothing$. If $2\leq i<j\leq t$, the defining alpha condition implies

$$
C_j\not\subseteq C_{i-1}\cup C_i,
$$

and $C_i\cup\{x_i\}\subseteq C_{i-1}\cup C_i$. Hence $A_j\cap B_i\ne\varnothing$. Reversing the order of the pairs makes this exactly the cross-intersection direction in Frankl's theorem. There are $t-1$ pairs, and consequently

$$
t-1\leq\binom{k+(n-k-1)}{k}=\binom{n-1}{k}.
$$

For $k=n-1$ any two different $k$-sets have union $[n]$, so no third term is possible; for $k=n$ there is only one distinct set. These edge cases agree with the same bound.

## 4. The original matching construction (recalled for completeness)

The lower bound is [1, Lemma 2.1], not a new result. We briefly describe that induction also used in the accompanying finite verifier.

For $k=1$ list the singletons, and for $k=n$ take the one set $[n]$. These give the proposed lengths. In every nontrivial list we maintain that consecutive $k$-sets have union of size $k+1$.

For $2\leq k<n$, use inductively a list $A_1,\ldots,A_s$ of $k$-sets on $[n-1]$ of length $s=\binom{n-2}{k}+1$, and a list $B_1,\ldots,B_u$ of $(k-1)$-sets on $[n-1]$ of length $u=\binom{n-2}{k-1}+1$. The union $B_1\cup B_2$ has size $k$ by the induction hypothesis; indeed $u\geq2$. Relabel the second list so that $B_1\cup B_2=A_s$. Take the list

$$
A_1,\ldots,A_s,\quad
B_2\cup\{n\},\ldots,B_u\cup\{n\}.
$$

Its length is $s+u-1=\binom{n-1}{k}+1$. Consecutive unions within either block have the required size. At the join, the union of the last set of the first block and the first set of the second is $B_1\cup B_2\cup\{n\}$ of size $k+1$.

The consecutive-union condition within the two blocks is inherited from their respective lists. A union formed strictly inside the first block cannot contain a later set in the second block, since the latter contains $n$. For the union at the join, containment of a later $B_j\cup\{n\}$ would require $B_j\subseteq B_1\cup B_2$ for $j>2$, which is prohibited in the second original list. Distinctness is retained within the blocks, and across the blocks because only the second uses $n$. This completes the original induction, and together with the upper bound proves the theorem.

## 5. Exact finite illustrations

The proof above holds for all $n,k$ without computation. The accompanying **verify.py** provides two separate checks of its statements:

1. An exact dynamic program enumerates the choices in all constant-weight alpha-sequences for $1\leq k\leq n\leq6$, with the first set fixed by symmetry. Its state consists of the present set $A$ and the remaining permissible future sets. When appending a set $B$, all $k$-subsets of $A\cup B$ are removed from the remaining possibilities. This enforces all earlier exclusions inductively, so maximization over the possible next sets is exact. The 21 independent small-parameter maxima all coincide with the stated formula.
2. For 55 pairs $1\leq k\leq n\leq10$, the original construction in Section 4 is checked for length, the full alpha condition, and the consecutive union sizes. In the same cases, binary Gaussian elimination independently checks the rank of all boundary vectors and of the omitted-set family plus the first set, as well as the exact simplex relations in the construction's order of additions.

For instance, the optimal triple sequence for $n=6$ has 11 terms, as does the case $k=2$; the small program explores the full respective admissible state spaces, not just the lower construction.

Run the standard-library program with

~~~
python3 -B verify.py
~~~

The output is included verbatim in **verification.txt**. These finite checks illustrate the argument and do not establish the general theorem, which is proved above.

## 6. Scope and references

The original lower bound and previously settled weights are credited to Felsner and Trotter. The upper-bound techniques here are classical: the exact same application is available from either the complete-hypergraph weak-saturation formula or Frankl's inequality. The short binary boundary-vector proof makes the implication transparent without depending on either as a black box. A bounded search for the precise constant-weight alpha-sequence problem, including its relation to weak saturation and the skew two-families theorem, found no earlier explicit resolution of the general $t(n,k)$ question; this is not a guarantee of absolute priority. This note is an independently checked research note, not an externally peer-reviewed publication.

The variable-weight maximum $T(n)$ and its associated order-preserving Gray-path problem are Problem 3.2, not Problem 2.2 of [1]. The later work by Biró and Howard [5] and the modern survey by Mütze [6, Section 3.3] concern order-preserving paths on the Boolean lattice. We do not determine $T(n)$, prove existence of such paths in all dimensions, or claim a new result for weak-saturation numbers or two-families inequalities.

[1] S. Felsner and W. T. Trotter, *Colorings of diagrams of interval orders and alpha-sequences of sets*, Discrete Mathematics 144 (1995), 23–31. [DOI](https://doi.org/10.1016/0012-365X(94)00283-O); [author PDF](https://trotter.math.gatech.edu/papers/96.pdf), Lemma 2.1 p. 26, Problem 2.2 p. 27, distinct Problem 3.2 p. 29. (The printed Greek alpha appears in the title.)

[2] W. T. Trotter, *Graphs and partially ordered sets: recent results and new directions*, Congressus Numerantium 116 (1996), 253–278. [Author PDF](https://trotter.math.gatech.edu/papers/100.pdf), p. 260, explicit first-pair condition on alpha-sequences.

[3] O. Pikhurko, *Weakly saturated hypergraphs and exterior algebra*, Combinatorics, Probability and Computing 10 (2001), 435–451. [DOI](https://doi.org/10.1017/S0963548301004746); [author PDF](https://pikhurko.github.io/E/Pikhurko01cpc.pdf), equation (1.2) p. 436 for the classical complete-hypergraph weak-saturation formula, with historical attribution to Bollobás, Lovász, Frankl and Kalai, and Section 2.3 for the matroid method.

[4] P. Frankl, *An extremal problem for two families of sets*, European Journal of Combinatorics 3 (1982), 125–127. [DOI](https://doi.org/10.1016/S0195-6698(82)80025-5). The uniform skew set-pair bound gives the alternate deduction in Section 3.2.

[5] C. Biró and D. M. Howard, *The first three levels of an order preserving Hamiltonian path in the subset lattice*, Order 26 (2009), 101–107. [DOI](https://doi.org/10.1007/s11083-009-9107-y).

[6] T. Mütze, *Combinatorial Gray codes — an updated survey*, Electronic Journal of Combinatorics, Dynamic Survey DS26 (2023). [Survey PDF](https://www.combinatorics.org/files/Surveys/ds26/ds26v1-2023.pdf), Section 3.3.
