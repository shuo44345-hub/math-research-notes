# A quarter-quadratic upper bound for triple rendezvous in arbitrary automata

## Statement and scope

Let an automaton have a finite state set $Q$ of size $n\geq 3$ and a finite alphabet of total functions $Q\to Q$. A word is a sequence of letters, applied from left to right; the empty word is the identity. A triple is a three-element subset of $Q$. A word resets a triple if all its three distinct states have the same image under that word. Write $T(\mathcal A)$ for the shortest length of a word resetting **some** triple, provided at least one such word exists.

For $n\geq3$, let
$$
\operatorname{rdv}^{*}(3,n)=\max_{\mathcal A}T(\mathcal A),
$$
where the maximum is taken over all complete deterministic automata on $n$ states that have at least one synchronizable triple. The maximum exists: there are finitely many transformations of a fixed $n$-element set, so an alphabet can be regarded as a subset of that finite set of transformations. The class includes but is not restricted to synchronizing automata.

**Theorem.** For every integer $n\geq3$,
$$
\boxed{\operatorname{rdv}^{*}(3,n)\leq \left\lfloor\frac{n^2}{4}\right\rfloor+n+1.}
\tag{1}
$$
In particular,
$$
\limsup_{n\to\infty}\frac{\operatorname{rdv}^{*}(3,n)}{n^2}\leq\frac14.
\tag{2}
$$

The result answers **Question 22 negatively** in Natalie C. Behague and Robert Johnson, *Synchronizing Times for $k$-sets in Automata*, Electronic Journal of Combinatorics 29(3) (2022), P3.41, [DOI 10.37236/9819](https://doi.org/10.37236/9819), [journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v29i3p41/pdf). Their Question 6 and the following paragraph (pp. 5–6) define the quantity for arbitrary automata with at least one synchronizable $k$-set. Question 22 (p. 22) asks whether its triple-case quadratic coefficient can be $1/2$. The same question appeared as Question 2.6 (p. 56) in Behague’s May 2020 doctoral thesis, [Topics in Extremal and Probabilistic Combinatorics](https://nb453.user.srcf.net/wp-content/uploads/2021/09/thesis.pdf), in a chapter written in collaboration with Johnson. Their Theorem 18 gives a lower bound strictly exceeding $n^2/8$ for sufficiently large $n$; the general pair-counting upper bound in that paper has leading coefficient $1/2$. Inequality (2) rules out that coefficient, without determining the optimal constant. The result concerns triple rendezvous in arbitrary automata, not the worst synchronization time of a prescribed triple, not Conjecture 20 on fully synchronizing automata, and not the Černý conjecture.

## 1. Collision closure and short-word witnesses

Fix an automaton in the stated class. Put $m=T(\mathcal A)$. The rank of a word $w$ is $|w(Q)|$, the number of distinct image states. The fiber over a state $v$ is the set $w^{-1}(\{v\})$. A collision image of a letter is a state with at least two distinct preimages under that letter.

Let $P$ be the union of all states reachable from any collision image of any letter, allowing a path of length zero. Put $p=|P|$. Then $P$ is nonempty: if no letter merges two distinct states, all letters are permutations and no triple can be reset. Also $P$ is forward-closed under every letter, hence under every word. We have $1\leq p\leq n$.

Every state that has at least two distinct preimages under a word belongs to $P$. Indeed, follow two distinct initial states that the word maps to the same final state. At the first step when their images coincide, the common state is a collision image of that letter; the final state is reached from it by the remaining suffix.

We will prove the following sharper bound when $m>p$. Define
$$
d=\max_{|w|\leq p}\bigl(n-|w(Q)|\bigr).
$$
Then
$$
m\leq p+1+d(n-d).
\tag{3}
$$
If $m\leq p$ the uniform bound (1) already holds. We may therefore assume $m>p$ throughout the rest of the proof of (3).

No word of length at most $p$ has a fiber of size three or more, by the definition of $m$. Every nonempty fiber of such a word has size one or two. If that word has rank $r$, the number of its two-element fibers is exactly $n-r$. Consequently
$$
0\leq d\leq\left\lfloor\frac n2\right\rfloor.
\tag{4}
$$

Call an unordered pair $\{v,u\}$ of distinct states **good** if some word $w$ of length at most $p$ satisfies
$$
|w^{-1}(\{v,u\})|\geq 3.
\tag{5}
$$
The good-pair method is due to Behague and Johnson in their proof of Lemma 15 (p. 11); see also Lemmas 1–2 of Xinping Su, [A rank-cut bound for the four-state rendezvous time](https://arxiv.org/abs/2612.02493v1) (November 2026), for the same method and explicit last-step term under the synchronizing hypothesis. The new argument here restricts the pair count to the forward collision closure, together with the complete good-pair graph on the two-element-fiber images of one maximum-defect word, without assuming that all pairs can be synchronized. A good pair has at least one endpoint in $P$: one of its two fibers has size at least two, so the preceding collision observation applies.

For every $v\in P$, there is a word of length at most $p$ with a two-element fiber over $v$. To see this, choose a collision image $q$ from which $v$ is reachable. A shortest path from $q$ to $v$ in the directed transition graph stays in $P$ and has no repeated vertices. Its length is at most $p-1$. Prepend the letter that merges two states at $q$ to the corresponding word along the path. The resulting word has length at most $p$, and $v$ has at least two preimages, hence exactly two.

The resulting word has rank at least $n-d$. Each other state in its image forms a good pair with $v$: the fiber over $v$ has two elements and the other fiber is nonempty and disjoint from it. Thus
$$
\text{every }v\in P\text{ has at most }d\text{ non-good partners in }Q\setminus\{v\}.
\tag{6}
$$

Choose a word of length at most $p$ attaining the maximum defect $d$, and call its set of two-element-fiber image states $D$. The observations above give
$$
D\subseteq P,\qquad |D|=d.
\tag{7}
$$
Every pair of distinct states in $D$ is good, since the two disjoint fibers of this single word have four elements in their union.

## 2. Counting the relevant non-good pairs

Let $U$ be the set of unordered pairs of distinct states with at least one endpoint in $P$. We claim
$$
|\{A\in U:A\text{ is not good}\}|\leq d(n-d).
\tag{8}
$$

First count non-good pairs having an endpoint in $P\setminus D$. By (6), their number is at most $d(p-d)$, since there are $p-d$ such endpoints and each has at most $d$ non-good partners. Counting a pair twice only increases this upper estimate.

Every remaining non-good pair in $U$ has an endpoint in $D$ and no endpoint in $P\setminus D$. It cannot have both endpoints in $D$, all of whose internal pairs are good. Therefore its second endpoint lies outside $P$. The number of these remaining pairs is at most $d(n-p)$.

The two categories exhaust the non-good pairs in $U$. Adding their respective upper bounds gives
$$
d(p-d)+d(n-p)=d(n-d),
$$
as claimed.

Notice that (8) does not require every pair of states to be synchronizable, or even every good pair to be synchronizable. It is purely a count of the pairs that are not good.

## 3. The shortest triple word

Take a shortest word $a_1a_2\cdots a_m$ resetting some triple $S\subseteq Q$. For $0\leq t\leq m$, put $S_t=a_t(\cdots a_1(S)\cdots)$ when $t\geq1$, and $S_0=S$.

The first letter reduces the size of the chosen triple. If $|S_1|=3$, the suffix $a_2\cdots a_m$ already resets the triple $S_1$, contradicting minimality of $m$. Since here $m>p\geq1$, it cannot send the triple straight to a singleton either. Hence $|S_1|=2$, with one of its states being a collision image of $a_1$, and therefore in $P$.

No proper prefix of this word resets the chosen triple. Because applying a function cannot increase the cardinality of an image set, it follows that
$$
|S_t|=2,\quad S_t\in U,\qquad 1\leq t<m.
\tag{9}
$$
The assertion about $U$ uses the forward closure of $P$: the image of the first collision state always remains in $P$.

These pairs are all distinct. If $S_i=S_j$ for $1\leq i<j<m$, remove the block $a_{i+1}\cdots a_j$. The shorter word still sends $S$ to its original final singleton, which is impossible.

If $p<t<m$ and $S_t$ were good, a word of length at most $p$ would map at least three distinct states into $S_t$. The suffix $a_{t+1}\cdots a_m$ maps both states of $S_t$ to the same final state. Combining that short word with the suffix would thus reset a triple in at most $p+m-t<m$ steps. This is again impossible. Consequently all pairs $S_t$ with $p<t<m$ are non-good pairs in $U$ and are mutually distinct.

There are $m-p-1$ such pairs, so (8) implies
$$
m-p-1\leq d(n-d).
$$
This proves (3).

Finally, $d(n-d)\leq\lfloor n^2/4\rfloor$ for integral $d$, and $p\leq n$. Together with the already covered case $m\leq p$, we obtain (1) for every automaton in the stated class. Maximizing over them proves the theorem.

## 4. Consequence and remaining range

Theorem 18 of the original paper, together with (1), gives
$$
\frac18\leq\liminf_{n\to\infty}\frac{\operatorname{rdv}^{*}(3,n)}{n^2}
\leq\limsup_{n\to\infty}\frac{\operatorname{rdv}^{*}(3,n)}{n^2}\leq\frac14.
$$
The lower bound is established in the original paper; it is not a new construction here. This is a strict constant-factor improvement over the leading coefficient $1/2$ of the general upper bound there, and it answers the proposed $1/2$ asymptotic negatively. Whether the normalised maximum has a limit, and what its exact asymptotic coefficient is, are not determined here.

The literature on fully synchronizing automata has a separate triple-rendezvous problem. In particular, Gonze and Jungers, *On the Synchronizing Probability Function and the Triple Rendezvous Time for Synchronizing Automata*, SIAM Journal on Discrete Mathematics 30(2) (2016), 995–1014, [DOI 10.1137/15M1024603](https://doi.org/10.1137/15M1024603), and Section 2 of Behague and Johnson's paper concern bounds under that additional hypothesis. These are not previous bounds on the arbitrary-automaton quantity in Question 22. The present proof uses only the existence of one synchronizable triple and does not give a new linear bound for synchronizing automata.

## Auxiliary checks and provenance

The standard-library script `verify.py` performs exact finite regressions using the actual power automaton on subsets of size at most three. It tests all one- and two-letter automata on three and four labelled states (up to letter order and without repeated letters), all one-letter automata on five labelled states, and deterministic seeded examples. It also checks the original Theorem 18 construction on finite parameter ranges. For selected nontrivial cases with $m>p$, it explicitly enumerates the reachable fiber-size vectors up to word length $p$, reconstructs the good-pair set and the maximum defect, verifies the closure and the count (8), and checks the late-pair sequence of an independently obtained shortest triple word. These computational experiments are auxiliary finite regressions; no step of the all-parameter proof depends on them.

This note was prepared by collaborative AI mathematical research followed by independent internal AI mathematical review. It does not claim external peer review, formal proof-assistant certification, or absolute priority.
