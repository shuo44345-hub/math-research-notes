# Finite regeneration comparison for trees with outward nondecreasing degrees and other classes

Partial answers to László Márton Tóth's 2023 regeneration conjecture, recorded as Conjecture A.1 in Imre Péter Tóth (2025). AI-assisted mathematical research note; independently checked within the research workflow, not externally peer reviewed.

## 1. The question and results

Let $T$ be a locally finite infinite tree, rooted at a specified vertex $o$, and let $(Y_0,\ldots,Y_n)$ be simple symmetric random walk starting at $Y_0=o$. Let $R_n(T,o)$ be the number of distinct undirected edges traversed exactly once during these $n$ steps. The edge count refers to the entire finite walk, not to infinite cut times. Write $R_n(T_3)$ for the corresponding variable on the infinite $3$-regular tree; transitivity makes the starting vertex immaterial there. All degrees in the problem are at least $3$. The two comparisons in [1, Appendix A.1, Conjecture A.1, equations (A.1)--(A.2)] are respectively

$$
\Pr(R_n(T,o)\ge1)\ge\Pr(R_n(T_3)\ge1)
\tag{1}
$$

and the stronger stochastic comparison

$$
\Pr(R_n(T,o)\ge r)\ge\Pr(R_n(T_3)\ge r)
\quad\text{for every integer }r.
\tag{2}
$$

The original conjecture is credited to László Márton Tóth (2023), not to the author of [1]. The independent shorter proof of the related lonely-passenger occupancy problem in [2] describes (1) and (2) as open; solving that occupancy problem is not a solution to the random-walk problem. The spectral motivation is described in [1, 2]; the comparisons proved here are not claimed to settle any general Ramanujan graphing problem.

Our results are the following.

**Theorem 1 (outward nondecreasing degrees).** Suppose every degree is at least $3$, and for every parent-to-child edge of the tree rooted at the specified starting vertex $o$, the degree of the child is at least that of the parent whenever the parent is not $o$. Then (1) holds for every $n$. This includes all regular trees of degree at least $3$ and all spherically homogeneous trees whose level degrees are nondecreasing, but permits arbitrary degree variation within a level.

**Theorem 2 (divisible degrees).** Let $d\ge3$ be an integer. If every degree of $T$ is a positive multiple of $d$, then $R_n(T,o)$ stochastically dominates $R_n(T_d)$ for every $n$ and every specified $o$. In particular (2) holds when every degree is a multiple of $3$.

**Theorem 3 (large minimum degree).** If the minimum degree is at least $61$, then (2) holds for every $n$ and every specified $o$, without any divisibility, symmetry or upper degree restriction.

**Theorem 4 (eventual comparison at minimum degree six).** If the minimum degree is at least $6$, then
$$
\Pr(R_n(T,o)=0)\le (9/10)^n,
\tag{3}
$$
for every $n$. Consequently (1) holds for every $n\ge400$ and every specified $o$.

**Theorem 5 (one exceptional degree).** Fix a locally finite rooted tree $W$. For an integer $d\ge3$, let $S_d$ be the tree formed from a new central vertex $c$ and $d$ disjoint copies of $W$, with $c$ joined to the root of each copy. For integers $D\ge d$, compare the walks on $S_D$ and $S_d$, started either both at $c$ or at corresponding vertices in copies of $W$. For all $n$, the probability of at least one regeneration is no smaller on $S_D$. Moreover the regeneration count is stochastically no smaller on $S_D$ if both walks start at $c$, or if $D\ge2d$ and they start at any corresponding vertices.

In particular, a tree whose degrees are all $3$ except at a single vertex of degree $D\ge3$ satisfies (1) for every $n$ and every starting vertex. It satisfies (2) when started at the exceptional vertex, and for every starting vertex when $D\ge6$.

These are partial results, not a proof of (1) or (2) on all trees of minimum degree $3$. For example Theorem 1 makes no unconditional stochastic-count claim for the general outward nondecreasing class. Neither Theorem 4 nor the other cases assert the strong comparison for arbitrary minimum degree $6$ at all walk lengths. The constants in Theorems 3 and 4 are sufficient, not optimal.

## 2. Radial walks and the unfolding argument

Root any tree at the starting vertex. An outward step goes one level farther from the root; an inward step goes to the parent. There is exactly one parent at nonroot vertices. At the end of the walk, let $B$ be the number of inward steps and let $\ell=n-2B$. Its final vertex is at height $\ell$. The unique path from the root to the final vertex will be called the final spine. Removing any tree edge disconnects the tree; consequently an edge off the final spine is traversed an even number of times, while an edge on the spine is traversed an odd number of times. In particular every regeneration is on this spine.

For a fixed height trajectory (a nonnegative nearest-neighbor walk on the integers starting from $0$), let $b_i$ be the number of crossings down from height $i$ to height $i-1$, for $i\ge1$. The number of upward crossings of the same level boundary is

$$
u_i=b_i+{\bf1}_{i\le\ell}.
\tag{4}
$$

If the tree walk has no regeneration, then every one of its final-spine edges has been traversed at least three times, and in particular $b_i\ge1$ for all $i\le\ell$.

We use a finite representation for each prescribed height trajectory $\omega$, whether or not the tree is spherically homogeneous. Make a new, distinct token vertex for each outward step, attach it to the token currently at the top of a stack, and push it onto the stack. An inward step pops the top token. The initial stack has just the root token. This builds a token tree determined by the height trajectory, whose depth-$i$ tokens correspond bijectively to the outward steps at level boundary $i$. The tokens remaining on the stack at the end form the final token spine of length $\ell$. Call every other nonroot token completed, since its defining outward step has been followed by its paired inward step, namely the pop of that token.

Define an auxiliary probability law $\mu_T^\omega$ on mappings of the token tree into the actual rooted tree. The root token maps to $o$; for each nonroot token, given the image of its parent, choose its image uniformly among that parent's children. Use independent random samples for different tokens conditional on their parent images. This defines a probability law on the finite token tree, using any parent-before-child order. Its images determine the walk with height trajectory $\omega$. At a nonroot actual vertex $v$ write $p(v)=1/\deg(v)$ and $q(v)=1-p(v)$, and set $q(o)=1$. For a complete mapping of the token tree, the probability in the actual walk of the prescribed height trajectory and this mapping is its auxiliary probability multiplied by

$$
W_T=\prod_{\text{completed tokens }t}q(v_t)p(w_t)
       \prod_{\text{final nonroot tokens }t} q(v_t),
\tag{5}
$$

where $v_t$ and $w_t$ are the images of the parent of token $t$ and of $t$, respectively. To see (5), each outward transition in the actual walk has probability $q(v_t)$ times the auxiliary uniform-child probability. Each inward transition goes to the parent with probability $p(w_t)$, and is associated with its uniquely paired completed token. The auxiliary law is not the conditional law of the actual tree walk given $\omega$ in general; (5) is the exact correction.

The images of the final token spine give the actual final spine. Under $\mu_T^\omega$ a token at depth $i\le\ell$ is called matching if its image is the actual final vertex at depth $i$. If a token is matching, so is its parent. An actual final-spine edge at depth $i$ is a regeneration exactly when there is just one matching outward token at that depth. There is always at least one, the final token. Any other matching token is completed, producing an extra pair of traversals of that edge. Tree uniqueness of the parent ensures that all matching tokens at a given depth use the same actual edge. The same description holds for the cubic tree.

We compare the auxiliary laws for $T$ and $T_3$ for the same token tree. First sample the images of the final token spine in each tree according to its auxiliary law. Conditional on these choices, all remaining token images can be generated in parent-before-child order, since the final spine is closed under taking ancestors. If a nonfinal token has a matching parent, its conditional probability of matching is the reciprocal of the number of children of that actual parent. Otherwise the token cannot match by uniqueness of parents in a tree. When the parent matches, the probability in $T$ is at most $1/3$ at the root and at most $1/2$ elsewhere, the corresponding cubic probabilities. Couple the matching choices using independent uniforms and then, in each tree as needed, choose uniformly among the nonmatching children; when a parent does not match choose uniformly among all its children. Induction over this order gives that every matching token in $T$ is also matching in the cubic tree. The construction preserves each marginal auxiliary law, and each cubic regeneration therefore remains one in $T$. In particular, for the event $F$ of no regeneration,

$$
\mu_T^\omega(F)\le \mu_3^\omega(F).
\tag{6}
$$

No monotone-degree assumption is needed for (6).

Now impose the hypothesis of Theorem 1. For a parent-child pair $v,w$ with $v\ne o$ we have $0<p(w)\le p(v)\le1/3$. It follows that

$$
q(v)p(w)\le p(v)(1-p(v))\le2/9,\qquad
q(v)^2p(w)\le p(v)(1-p(v))^2\le4/27,
\tag{7}
$$

because $x(1-x)$ and $x(1-x)^2$ increase on $[0,1/3]$. For $v=o$ both $q(v)p(w)$ and $q(v)^2p(w)$ are at most $1/3$ because $q(o)=1$. The inequalities allowing a root of larger degree than its children are intentional.

On the failure event $F$, every final nonroot token has at least one other matching token, which is completed and uses the same actual edge. Select one of those completed tokens at each final-spine depth; the selections are distinct, being at different depths. In the product (5), combine the final factor $q(v_t)$ with the matched completed factor $q(v_t)p(w_t)$ and apply the squared-$q$ inequality in (7) or the root bound. Apply the other inequality in (7) or its root bound to every remaining completed token. Thus pointwise on $F$, the weight $W_T$ is at most the product of the corresponding cubic factors. On the cubic tree the weight is constant for the height trajectory and equals its probability $w_3(\omega)$ under the actual cubic walk. Grouping the same completed/final tokens there gives equality in the bounds, so the product of the bounds is exactly $w_3(\omega)$. This includes the empty-spine case, where no grouping of final tokens is needed.

Integrate with respect to the auxiliary law, using (5)--(6):

$$
\begin{aligned}
\Pr_T(F,\omega)
&=\mathbb E_{\mu_T^\omega}[{\bf1}_F W_T]\\
&\le w_3(\omega)\mu_T^\omega(F)
 \le w_3(\omega)\mu_3^\omega(F)
 =\Pr_{T_3}(F,\omega).
\end{aligned}
$$

If a trajectory has $b_i=0$ at a final-spine level, failure is impossible in either tree by (4); the inequality then holds trivially. Summation over all height trajectories proves Theorem 1. At length zero the empty spine, products and mapping give the same failure probability one on both trees. We have compared only occurrence probabilities in the actual walks: the stochastic comparison in the auxiliary laws alone does not prove the unconditional strong comparison (2).

## 3. A covering-type comparison

For Theorem 2 choose a vertex of $T_d$ to be the image of $o$. Extend a graph map $\pi:T\to T_d$ recursively over the levels of the rooted source tree. If $\deg(v)=d k_v$, partition its neighbors into $d$ groups of $k_v$ vertices and map each group to a different neighbor of $\pi(v)$. At the root this can be done arbitrarily. At every later vertex its parent's image is already prescribed, so place that parent in the appropriate group and fill the other $d k_v-1$ slots by the children. As the source is a tree, no child has already been assigned from another parent. Each source degree is finite, so the construction is well defined on all levels.

For a simple random walk on $T$, conditional on its entire past, its projected next step is to each of the $d$ neighbors of the current image with probability $k_v/(d k_v)=1/d$. The projected walk is exactly simple random walk on $T_d$. Suppose a target edge has exactly one traversal in the projected walk. At that time there is a unique corresponding source traversal. If that source edge had another traversal, the target edge would also have another one. Moreover distinct singleton target edges give distinct source edges. Thus the number of source singleton edges is at least the number of image singleton edges, for every realization. This proves the asserted stochastic domination at all lengths, for any specified source start.

## 4. Strong comparison for minimum degree at least 61

First establish a deterministic inequality for any finite walk on a tree:

$$
R_n\ge n-3B.
\tag{8}
$$

Indeed an off-spine edge with $a$ inward traversals has $2a$ total traversals; a spine edge with $a\ge1$ inward traversals has $2a+1\le3a$ total traversals. These account for all steps except the singleton edges. Sum over edges. The inward-step count $B$ has stochastic upper bound $\operatorname{Bin}(n-1,1/D)$ when all degrees are at least $D$: the first step is necessarily outward, and at any subsequent time, conditional on the whole past, the probability of an inward step is at most $1/D$ (zero at the root). This can be coupled step by step with independent uniform variables, drawing the inward indicator before the conditional choice of neighbor.

Take $D=61$, $p=1/61$, $q=1/9$. Let $n\ge3$, $m=\lfloor n/3\rfloor$, $N=n-1$, and put $U\sim\operatorname{Bin}(N,p)$. On the cubic tree divide the first $3m$ steps into consecutive triples. In a triple the event that all three steps cross the same undirected edge has conditional probability $q$ given the entire history preceding the triple: the second and third steps must each reverse the preceding one. Thus the $m$ indicators are independent Bernoulli($q$), and their sum $J$ has law $\operatorname{Bin}(m,q)$. No step of a successful triple contributes a singleton in the full walk, even if successful triples use the same edge. Consequently

$$
B\preccurlyeq U,\qquad R_n(T_3)\le n-3J.
\tag{9}
$$

Here the first comparison is in stochastic order.

We give exact estimates comparing these two binomial laws. Set $c_m=\binom{3m+1}{m}$. We have $c_0=1$ and

$$
\frac{c_{m+1}}{c_m}=\frac{3(3m+4)(3m+2)}{(2m+3)(2m+2)}<\frac{27}{4}
\quad(m\ge0).
$$

Cross multiplication verifies the strict inequality, so $c_m\le(27/4)^m$. Since $N\le3m+1$, a union bound over subsets of $m$ successes gives, for $m\ge1$,

$$
\Pr(U\ge m)\le\binom Nm p^m\le(27p/4)^m<q^m.
\tag{10}
$$

The last strict inequality is exactly $243<4\cdot61$. Write $a_j=\Pr(U=j)/\Pr(J=j)$ for $0\le j\le m$. Because $N\ge m$, all these probabilities are positive, and

$$
\frac{a_{j+1}}{a_j}=\frac{N-j}{m-j}\frac{p(1-q)}{q(1-p)}
\qquad(0\le j<m)
$$

is nondecreasing in $j$. Also $N\le4m$, and hence $a_0\ge[(1-p)^4/(1-q)]^m>1$, since $(1-p)^4\ge1-4p=57/61>8/9$. By (10), $a_m<1$. The logarithms of the ratios form a convex sequence. It follows that the set of indices where $a_j\le1$ is a terminal interval in $\{0,\ldots,m\}$: convexity gives this interval property and it contains $m$, while $0$ is outside. Therefore the differences of cumulative probabilities $\Pr(U\le j)-\Pr(J\le j)$ first increase and then decrease for $j<m$. Their initial value at $j=-1$ is zero, and at $j=m-1$ they are positive by (10). They are consequently nonnegative at every intermediate index. This proves

$$
\Pr(U\ge a)\le\Pr(J\ge a)\quad(1\le a\le m).
\tag{11}
$$

For any integer $1\le r\le n$, put $a=\lceil(n-r+1)/3\rceil$. By (8), the event $R_n(T,o)<r$ implies $B\ge a$. On the cubic tree, $J\ge a$ implies $R_n(T_3)<r$ by (9). If $a\le m$, (11) proves the desired comparison. If $a=m+1$, then $n=3m+1$ or $3m+2$. A further union bound gives

$$
\Pr(U\ge m+1)\le\binom{N}{m+1}p^{m+1}
\le 2p(27p/4)^m<q^m/3,
\tag{12}
$$

where $\binom{3m+1}{m+1}/\binom{3m+1}{m}=(2m+1)/(m+1)<2$. In the cubic tree, partition the walk of length $3m+1$ into $m-1$ triples and one block of four steps, or the walk of length $3m+2$ into $m$ triples and one block of two steps. In either case demand that each block consists entirely of repeated crossings of one undirected edge. By the conditional reversal probability $1/3$, the event has probability $3^{-(2m+1)}=q^m/3$. On this event no edge is a singleton. Thus $\Pr(R_n(T_3)<r)\ge q^m/3$, which handles (12).

At lengths zero and one the singleton counts are deterministic; for length two they are either zero or two, and the zero event is a reversal at the vertex reached on the first step, of probability at most $1/61$ versus $1/3$ on the cubic tree. Thresholds outside $1\le r\le n$ are automatic. This proves Theorem 3.

## 5. Minimum degree six: an exponential failure bound

Let all degrees be at least $6$; no assumptions of radial symmetry are made. Fix a nonnegative height trajectory with $b$ inward steps and final height $\ell=n-2b$, and use $b_i$ as in (4). If there is no regeneration, for every final-spine level $i\le\ell$ the edge crossed on the last outward step at that level must also have been crossed on an earlier outward step at the same level. The earlier step is a witness, with at most $b_i$ choices. If any such $b_i=0$, failure is impossible.

Fix the height trajectory and a choice of witness time index for each of its $\ell$ last outward steps. These indices are chosen as part of a union bound, before sampling the actual walk. At each of the $b$ prescribed inward times there is only one possible parent, so the conditional probability of that requirement, given all previous steps, is at most $1/6$. At each prescribed last outward time the witness edge is already known from the past. To use it in the required direction there is at most one permitted neighbor, again of conditional probability at most $1/6$, or zero if the witness is incompatible with the current vertex. These sets of times are disjoint. The other direction requirements have probability at most one. Thus the unconditional probability of realizing that trajectory and its selected witnesses is at most $6^{-b-\ell}$. This uses no conditioning on future steps or on a degree-independent height trajectory.

Union over witnesses. For positive integers $j$, we have $j\le3(6/5)^j$: the ratio of consecutive values of $j/(6/5)^j$ is $(5/6)(1+1/j)$, so the maximum is attained at $j=5,6$ and is less than $3$. Since $\sum_{i\le\ell}b_i\le b$, the contribution of each fixed height trajectory to the failure probability is at most

$$
6^{-b-\ell}\prod_{i\le\ell}b_i
\le (1/2)^\ell(1/5)^b.
$$

The empty-spine case uses the empty product one. There are at most $\binom nb$ height trajectories with $b$ inward steps. Summing and dropping the restriction $b\le n/2$ in the resulting binomial sum proves

$$
\Pr(R_n(T,o)=0)\le
\sum_{b=0}^{\lfloor n/2\rfloor}\binom nb(1/2)^{n-2b}(1/5)^b
\le (9/10)^n.
$$

For comparison, on the cubic tree a height trajectory of length $2m$ ending at the root is a Dyck path, and its probability is at least $(2/9)^m$: each outward step has probability at least $2/3$ and each inward step has probability $1/3$. There are $\binom{2m}{m}/(m+1)$ such paths, and by the binomial sum and maximal central coefficient, $\binom{2m}{m}\ge4^m/(2m+1)$. A closed walk on a tree has no singleton edges. Since $8/9>(47/50)^2$, we obtain for even $n=2m$

$$
\Pr(R_n(T_3)=0)\ge\frac{(8/9)^m}{(2m+1)(m+1)}
\ge\frac{(47/50)^n}{(n+1)^2}.
$$

For odd $n\ge3$, require that the first three steps cross the same edge, of probability $1/9$, and that the remaining walk is closed. By transitivity its conditional probability of being closed is the same as at any fixed start. Every used edge on the combined walk is crossed at least twice. Applying the even bound to the remainder yields, in both parities for $n\ge3$,

$$
\Pr(R_n(T_3)=0)\ge\frac{(47/50)^n}{9(n+1)^2}.
\tag{13}
$$

Finally $(47/45)^n>9(n+1)^2$ for every $n\ge400$. At $n=400$ the inequality is the exact integer comparison $47^{400}>9\cdot401^2\cdot45^{400}$ (also checked by the accompanying script); the ratio of the two sides increases thereafter since $(47/45)((n+1)/(n+2))^2>1$ for $n\ge400$. Combining (3) and (13) proves (1) throughout the stated range.

## 6. A single exceptional vertex: comparison by excursions

We prove the more general branch-copy version in Theorem 5. The argument is independent of the radial proof and needs no degree monotonicity in the common branch tree. Call the $d$ or $D$ copies branches. Give edges in each branch a common system of edge names via the rooted isomorphisms, including the edge from the center to the branch root.

If the start is off-center, designate its branch $A$ and couple the original walks until their first visit to the center. They have identical step probabilities in that branch, so these prefixes, including the possibility of no visit to the center by time $n$, have the same law. In the no-visit case the entire regeneration counts agree. Otherwise condition on that common prefix $P$ and its length. In the center-start case take $P$ empty.

From each visit to the center the walk samples a uniform branch label, followed by the path within that branch until the first return to the center. The law of this path template with its canonical edge names (including the root edge) is label-independent since the branches are isomorphic. One can sample successive independent pairs of a branch label and a template, permitting a template that never returns. The time horizon selects the completed excursions and possibly a final unfinished template: the selection and truncation are functions only of the lengths/templates. Thus, conditional on the prefix, the completed templates and the final truncated template $F$ if one exists, all departure labels are still independent uniform on the $d$ or $D$ branches. This also covers zero remaining time and the case when the walk ends at the center, with no unfinished part.

A completed center-return excursion traverses its edges an even number of times. These excursions cannot create singleton edges, only erase singleton candidates contributed by the initial prefix and the final unfinished part. In particular, given the templates, if $E_i$ is the set of canonical edges touched by the $i$-th completed excursion, an edge that is otherwise a singleton is erased exactly if some excursion with its branch label contains its canonical name.

Consider first the center-start case. If there is no unfinished excursion, the count is zero. Otherwise, after conditioning on its template and label, the only candidates are its singleton edges; each completed excursion independently has that particular label with probability $1/d$ or $1/D$. Couple these indicators by independent uniform numbers with the high-degree indicators a subset of the low-degree ones. Then every surviving singleton in the low-degree walk survives in the high-degree walk. This proves stochastic domination for center starts for all $D\ge d$. An analogous one-label coupling works in the off-center case when there is no unfinished excursion: all candidates are in the initial prefix branch.

It remains to consider an off-center start and an unfinished excursion. We condition on all templates, as above. Denote the initial branch by $A$, the final branch by $B$, and the number of completed excursions by $s$. If $B\ne A$, let $U$ and $V$ be the singleton candidates of $P$ and $F$, respectively, viewed as canonical edge sets in separate branches. If $B=A$, the corresponding singleton candidate sets are

$$
U_0=\{e:P(e)=1,\ F(e)=0\},
\qquad
V_0=\{e:F(e)=1,\ P(e)=0\},
\tag{14}
$$

where $P(e),F(e)$ denote traversal counts in their templates. They are disjoint, with $U_0\subseteq U$ and $V_0\subseteq V$. All survivors of the combined prefix and suffix in the same branch come from these two sets, before considering erasures by completed excursions.

### 6.1 Probability of no regeneration

For a branch count $j\ge d$, let $H_j$ be the conditional failure probability if the final branch equals $A$, and let $J_j$ be that probability if it is different from $A$. By exchangeability of the noninitial labels the latter probability does not depend on which different branch is selected. Actual failure probability conditional on the templates is

$$
h_j=\frac1j H_j+(1-\frac1j)J_j.
\tag{15}
$$

To compare $H_j$ and $J_j$, define $L(S)$ to be the indicator that all edges of $U_0$ are covered by $\bigcup_{i\in S}E_i$, where $S$ is a subset of the $s$ completed excursions. Similarly define $M(S)$ using $V_0$. Both are increasing functions of $S$. In the equal-branch case, the set $S_A$ of previously assigned excursions with label $A$ consists of independent Bernoulli($1/j$) indicators, and $H_j=\mathbb E[L(S_A)M(S_A)]$. By the positive association of increasing functions of independent Bernoulli variables,

$$
H_j\ge\mathbb E L(S_A)\,\mathbb E M(S_A).
\tag{16}
$$

For completeness, this association follows by induction on the number of Bernoulli variables: condition on the last one, apply the induction hypothesis to the conditional covariance, and observe that the covariance of the two increasing conditional means on one Bernoulli variable is nonnegative. Replacing one function by its negative gives the opposite inequality for an increasing and a decreasing function.

For different labels $A,B$, let $S_B$ be the other label set. Conditional on $S_A$, the set $S_B$ consists of independent Bernoulli($1/(j-1)$) choices on its complement. Therefore $\mathbb E[M(S_B)\mid S_A]$ is decreasing in $S_A$, by coupling on nested complements. Since failure in distinct branches requires erasure of all of $U,V$, it requires in particular erasure of all of $U_0,V_0$. Applying the opposite association inequality to the increasing $L(S_A)$ and decreasing conditional mean shows

$$
J_j\le\mathbb E[L(S_A)M(S_B)]
\le\mathbb E L(S_A)\,\mathbb E M(S_B)
=\mathbb E L(S_A)\,\mathbb E M(S_A)
\le H_j.
\tag{17}
$$

Both $H_j$ and $J_j$ are nonincreasing in $j$. For $H_j$ this follows by thinning the single distinguished label among the completed excursions. For $J_j$ it follows by starting with the two designated label categories $A,B$, each of probability $1/j$, and independently thinning each to probability $1/j'$ for $j'\ge j$; the remaining probability is assigned to the other labels. This only removes erasures, and the joint law of the two designated categories is exactly the required independent categorical law over excursion indices. Use the full candidate sets $U,V$ in this latter monotonicity comparison. The weight $1/j$ on the larger quantity $H_j$ in (15) is also nonincreasing. Thus $h_D\le h_d$. Averaging over the common template distribution proves the first part of Theorem 5. Empty candidate sets and zero completed excursions are allowed in the increasing indicators and their products.

### 6.2 Stochastic comparison when the larger degree is at least twice the smaller

Assume $D\ge2d$. Use the same templates and couple the final same-branch indicators using one uniform variable: the high-degree walk returns to branch $A$ with probability $1/D$, while the low-degree walk returns with probability $1/d$. Thus the high-degree same-branch event implies the low-degree same-branch event.

If the two choices are both equal to $A$, thin the completed excursions assigned to the initial branch in the low-degree walk from probability $1/d$ to $1/D$. The candidates (14) are identical and the high-degree erasure sets are smaller. If both final branches are different from $A$, thin the two distinguished categories as in the preceding proof; again the candidate sets in the two distinguished branches correspond and the high-degree erasure sets are smaller.

The remaining possible case is that the low-degree final branch is $A$ but the high-degree final branch differs from $A$. In this case sample the low-degree completed-excursion indicator of membership of branch $A$ with probability $1/d$. For an index with this indicator one, assign its high-degree label to the high-degree initial branch with probability $d/D$, to the high-degree final branch with probability $d/D$, and to neither with the remaining probability. If the indicator is zero, assign the high-degree label to neither distinguished branch. This is possible because $2d/D\le1$. Across excursion indices use independent samples. In the high-degree walk each designated category then has probability $1/D$, their union a subset of the low-degree initial-branch category. Any nondesignated labels can be sampled uniformly from the remaining branches to complete the correct marginal uniform law. In all the cases, conditioning on the final branch labels does not change the independent uniform law of completed labels.

In the mixed case, every low-degree singleton candidate belongs to one of the disjoint sets $U_0,V_0$ in (14). Send a surviving candidate to its copy contributed by the prefix in the high-degree initial branch, or by the unfinished excursion in the high-degree final branch, respectively. The inclusion $U_0\subseteq U$, $V_0\subseteq V$ ensures eligibility there. Because the high-degree erasers in either branch are a subset of the low-degree erasers, each such singleton still survives. This is an injection, since the two high-degree branches are distinct, and inside each branch edge names are unique. All three cases therefore give pathwise count domination in the conditional coupling. Averaging proves the asserted strong comparison from any corresponding start. Together with the center-start argument this finishes Theorem 5.

For the stated cubic application choose $W$ the infinite rooted binary tree, so every vertex of a branch has degree $3$ after attachment (one parent and two children). Then $S_3$ is the infinite cubic tree and $S_D$ has just the central degree altered. Every starting vertex is either the center or a vertex in one of the isomorphic branches. The branch results give precisely the claimed comparisons, with $D\ge6$ for the last strong comparison.

## 7. Verification, scope and provenance

The accompanying deterministic standard-library script checks finite instances of the proof mechanisms: exact small-walk distributions on outward nondecreasing and one-exception trees, the auxiliary unfolding and matching comparison, the pointwise failure weight inequality, the deterministic inward-step estimate, the binomial bounds and crossing argument, the exponential and parity estimates, and finite branch-template comparisons including the coupling of two distinct labels. These checks use exact arithmetic where probabilities are compared. They are regression tests of the mechanisms and constants, not a substitute for the general arguments above.

A bounded search of the original and subsequent literature, and of public code-index results, found the original conjecture, the separate occupancy result and descriptions of the still-open tree problem, but no direct prior solution of the stated partial comparisons. This is not an exhaustive priority determination. In particular, the equitable graph map in Theorem 2 and the product-measure association inequality in Section 6 are elementary standard methods, not claimed as new general techniques. The note is AI-assisted and independently checked within the research workflow; it does not represent human peer review or publication in a mathematical journal.

## References

1. I. P. Tóth, *Lonely passenger problem: the more buses there are, the more lonely passengers there will be*, arXiv:2501.05758 (2025), Appendix A.1, Conjecture A.1 and formulas (A.1)--(A.2), crediting L. M. Tóth (2023). <https://arxiv.org/pdf/2501.05758v1>
2. J. Haslegrave, *Lonely passengers: a short proof*, Electron. Commun. Probab. 30 (2025), 1--4, DOI 10.1214/25-ECP722. Revised preprint: <https://arxiv.org/pdf/2503.05363v2>. Published version: <https://doi.org/10.1214/25-ECP722>.
3. H. Jardón-Sánchez and L. M. Tóth, *Skeletons and Spectra: Bernoulli graphings are relatively Ramanujan* (related spectral motivation), arXiv:2510.13323v2. <https://arxiv.org/abs/2510.13323v2>.
