# Exact mixed edge–vertex piercing Helly numbers for paths

## Statement and scope

Let $P_t$ be the finite path with vertices $1,\ldots,t$, where $t\geq 1$. A subtree of $P_t$ is a nonempty integer interval $[\ell,r]=\{\ell,\ell+1,\ldots,r\}$ of its vertex set. A vertex pierces an interval if it belongs to the interval; an edge pierces one if at least one of its endpoints belongs to the interval. A collection of vertices and edges pierces a family if each interval is pierced by at least one of the selected objects. In particular, an edge can pierce an interval without being an edge of that interval.

For nonnegative integers $a,b$, call a family *$(a,b)$-pierceable* if it can be pierced using at most $a$ edges and at most $b$ vertices of its host path. Let $h_{\mathrm{path}}(a,b)$ be the least nonnegative integer $h$ such that, for every finite path and every family of its subpaths, the $(a,b)$-pierceability of all subfamilies of size at most $h$ implies the $(a,b)$-pierceability of the entire family.

**Theorem.** For every pair of integers $a,b\geq 0$,
$$
h_{\mathrm{path}}(a,b)=(a+1)(b+1).
$$

This gives the exact mixed edge–vertex Helly number in the path setting of Sean English and Sam Spiro, *Helly Theorems for Generalized Turán Problems*, [arXiv:2604.06357v1](https://arxiv.org/abs/2604.06357v1), Problem 6.2 (page 30). Their Definition 2 (page 5) specifies the endpoint convention for edges, and Section 5.1 (page 21) fixes $P_t$ as the path with vertex set $[t]$. The statement of Problem 6.2 calls its host $P_t$ a tree; we use the path notation fixed in the paper. We do not assert the same upper bound for arbitrary trees. The pure-edge case $b=0$ is already covered by their Theorem 1.11, and the pure-vertex case $a=0$ on paths is the classical interval piercing theorem. The contribution here concerns the mixed case $a,b\geq 1$, with proofs of the boundary cases included for completeness. This does not settle their generalized Turán Conjecture 6.1.

## 1. Greedy transitions on an ordered family

The empty family is trivially pierceable. A family on $P_1$ that is not pierceable has a one-interval obstruction, so it suffices in the upper bound to consider $t\geq 2$.

Retain only the inclusion-minimal distinct intervals of a nonempty family. This preserves pierceability with any budgets: any discarded interval contains a retained one, so hitting the latter also hits the former. List the retained intervals as $I_0,\ldots,I_{m-1}$ in increasing order of their left endpoints, with $I_q=[\ell_q,r_q]$. Both endpoint sequences are strictly increasing; otherwise one of two intervals would contain the other.

We represent a covered prefix by its length $q$, where $q=m$ means that every interval has been covered. If $q<m$, the most efficient vertex for piercing the earliest unpierced interval $I_q$ is $r_q$. The most efficient edge is $\{r_q,r_q+1\}$ when $r_q<t$ and $\{t-1,t\}$ otherwise. In fact, among all objects of the specified type which pierce $I_q$, these choices pierce every interval at or after $I_q$ that any such object pierced: those later intervals have right endpoints at least $r_q$, and the rightmost endpoint of any vertex or edge piercing $I_q$ is at most $r_q$ or $\min\{r_q+1,t\}$, respectively. The greedy choices hit precisely the remaining prefix of intervals with left endpoints at most their own rightmost endpoint.

Thus the greedy next-prefix maps for a vertex and an edge are
$$
V(q)=|\{u:0\leq u<m,\ \ell_u\leq r_q\}|,\qquad
E(q)=|\{u:0\leq u<m,\ \ell_u\leq \min\{r_q+1,t\}\}|,
$$
for $q<m$, and $V(m)=E(m)=m$. Both maps are nondecreasing and strictly advance whenever $q<m$. An operation begun at a covered prefix leaves another covered prefix, not a prefix plus uncovered gaps followed by additional covered intervals.

Every feasible cover admits a greedy sequence of choices of the two types within the same budgets. To see this, take an object of the cover hitting the earliest interval, replace it by the greedy object of the same type, and discard the intervals now hit. The unused objects of the original cover still cover the remaining suffix. Repeat. Already-covered prefixes cannot become uncovered, and each replacement preserves the relevant cover of the remaining suffix. Conversely a greedy sequence that reaches $m$ is a feasible cover. Repeated selections of the same object may be treated as a single selection, since the budgets are upper bounds.

For $0\leq i\leq a$ and $0\leq j\leq b$, define $p_{ij}$ to be the maximum prefix length attained by a greedy sequence of $i$ edge choices and $j$ vertex choices, with $m$ absorbing after completion. Because both maps are nondecreasing, the values satisfy
$$
p_{00}=0,\qquad
p_{ij}=\max\bigl(\{E(p_{i-1,j}):i>0\}\cup\{V(p_{i,j-1}):j>0\}\bigr)
\tag{1}
$$
when $i+j>0$. If a feasible sequence uses fewer than $a$ edges or $b$ vertices, completion can be padded with the unused types without changing its attained prefix. Therefore the family is $(a,b)$-pierceable exactly when $p_{ab}=m$.

## 2. A small obstruction from the grid of budgets

Suppose the family is not $(a,b)$-pierceable, so that all $p_{ij}<m$. Select the following subfamily:
$$
\mathcal C=\{I_{p_{ij}}:0\leq i\leq a,\ 0\leq j\leq b\}.
\tag{2}
$$
Repeated selections of the same interval are counted only once. Clearly $|\mathcal C|\leq(a+1)(b+1)$. We show that $\mathcal C$ is itself not $(a,b)$-pierceable.

When applying any greedy sequence to $\mathcal C$, keep the original indices of its intervals. We claim that after $i$ edge choices and $j$ vertex choices its earliest unpierced index $q$ exists and satisfies $q\leq p_{ij}$. Initially $I_{p_{00}}=I_0$ is in $\mathcal C$, so the claim holds. Suppose it holds and an edge is chosen next, with $i<a$. The greedy edge at $I_q$ pierces no original interval of index at least $E(q)$. By monotonicity and (1),
$$
E(q)\leq E(p_{ij})\leq p_{i+1,j}.
$$
The retained interval $I_{p_{i+1,j}}$ has index at least $E(q)>q$. It had not been pierced earlier, since previously pierced intervals of $\mathcal C$ form a prefix ending before $q$. It is also not pierced by the new edge. The claim follows for the new budget. The same argument with $V$ proves it for a vertex choice. The claim at $(a,b)$ shows that no greedy sequence can complete, and Section 1 proves the desired infeasibility, including sequences using fewer objects. Notice that the terminal interval $I_{p_{ab}}$ is one of the selected witnesses.

This proves
$$
h_{\mathrm{path}}(a,b)\leq(a+1)(b+1).
\tag{3}
$$

## 3. Sharpness for mixed budgets

Assume now that $a,b\geq1$. Put $N=(a+1)(b+1)$. Consider the grid
$$
\{(i,j):0\leq i\leq a,\ 0\leq j\leq b\}.
$$
Order these states lexicographically by $(i+j,i)$, that is, first by increasing diagonal sum and then by increasing first coordinate. Write $d(i,j)$ for the index of $(i,j)$ in this order, starting at zero. In particular, $d(0,0)=0$ and $d(a,b)=N-1$.

We prescribe maps $V,E$ on these indices. For $q=d(i,j)$, define
$$
V(q)=
\begin{cases}
d(i,j+1),&j<b,\\
d(i+1,b),&j=b,\ i<a,\\
N,&(i,j)=(a,b),
\end{cases}
\tag{4}
$$
and
$$
E(q)=
\begin{cases}
d(i+1,j),&i<a,\\
V(q)+1,&i=a,\ j<b,\\
N,&(i,j)=(a,b).
\end{cases}
\tag{5}
$$
Set $V(N)=E(N)=N$. The values in the first cases of (4) and (5) implement all legal grid moves. The values on the boundaries outside the remaining budget will be used for the deletion witnesses.

### 3.1. Realizing the prescribed maps by integer intervals

For every $0\leq q<N$,
$$
q<V(q)\leq E(q)\leq N,\qquad E(q)-V(q)\in\{0,1\}.
\tag{6}
$$
Indeed, all legal moves go to the next diagonal, and when both are legal their targets are consecutive states in that diagonal with the edge target second. At $j=b$ and $i<a$, the two map values agree. At $i=a$ and $j<b$, the edge value is defined to be one larger than the vertex value. At the last state both values are $N$.

For every $0\leq q<N-1$, we also have
$$
E(q)\leq V(q+1).
\tag{7}
$$
If $q,q+1$ lie in the same diagonal, their states are $(i,j)$ and $(i+1,j-1)$, so both sides equal $d(i+1,j)$. If they lie in consecutive diagonals, the edge value at $q$ is at most one plus the last index of the next diagonal, hence at most the first index of the diagonal after that (or $N$ if it does not exist). The vertex value at $q+1$ is in that latter diagonal or is $N$. This proves (7).

Let $L_q=1+(N+2)q$ for $0\leq q\leq N$, regarding $L_N$ as an auxiliary coordinate that is not the left endpoint of an interval. For $0\leq q<N$, define
$$
R_q=
\begin{cases}
L_{V(q)}-1,&E(q)=V(q)+1,\\
L_{V(q)-1}+q,&E(q)=V(q).
\end{cases}
\tag{8}
$$
Take the host path $P_{L_N}$ and the $N$ intervals $J_q=[L_q,R_q]$.

We verify carefully that this is a strictly ordered family of valid intervals. By (6), $V(q)\geq q+1$, so $R_q\geq L_q$ in either case. Also $R_q<L_N$, so $R_q+1$ is always a legal coordinate. In the second case of (8),
$$
L_{V(q)-1}\leq R_q\leq L_{V(q)}-2,
$$
because $q<N$ and successive $L$'s differ by $N+2$. In the first case $R_q=L_{V(q)}-1$. Relation (7) implies $V(q)$ is nondecreasing, and for a repeated value of $V$ any occurrence with $E=V+1$ must be the last. Thus the $R_q$'s strictly increase: within a group having the same $V$, the second-case formula increases with $q$, and the first-case formula, if any, is larger than all these values. Between groups, the entire earlier group lies to the left of the later group in the corresponding coordinate ranges. Since the $L_q$'s also strictly increase, no interval contains another.

Exactly $V(q)$ of the actual left endpoints $L_0,\ldots,L_{N-1}$ are at most $R_q$. If $E(q)=V(q)$, then $R_q+1<L_{V(q)}$, so this number does not increase when we pass to $R_q+1$. If $E(q)=V(q)+1$, then $V(q)<N$ and $R_q+1=L_{V(q)}$, so the number increases by exactly one. Consequently the maps in (4) and (5) are exactly the greedy next-prefix maps for the intervals $J_q$, on the stated host path.

### 3.2. Infeasibility and the deletion of any one interval

With full budgets $a,b$, every sequence of legal grid moves starting from $d(0,0)$ follows (4) and (5) to $d(a,b)=N-1$, not to $N$. In particular, the greedy criterion in Section 1 shows that the whole family is not $(a,b)$-pierceable.

We next show that deleting any one interval $J_q$ makes the family $(a,b)$-pierceable. Let $q=d(i,j)$. Follow any legal sequence of $i$ edge choices and $j$ vertex choices to reach the prefix of length $q$ in the original family. Keep those piercing objects in the deletion family. They cover all intervals with smaller index, and the deleted interval of index $q$ need not be covered. We may therefore continue with the prescribed transitions from index $q+1$. Each such transition describes an actual object piercing the entire relevant consecutive block of indices in the original family; hence it can be used regardless of any additional intervals that might already have been covered.

If $q=N-1$, we are already done. Otherwise there are two cases.

**Case 1: $q$ is not the last state of its diagonal.** Then $i<a$, $j\geq1$ and $q+1=d(i+1,j-1)$. Take $b-j$ vertex choices and $a-i-1$ edge choices to reach $d(a,b-1)$. These are legal transitions. There is exactly one edge choice left in the original remaining budgets, and by (5) that choice advances to $V(d(a,b-1))+1=N$.

**Case 2: $q$ is the last state of its diagonal, but not the last state of the grid.** Write $q+1=d(i',j')$ for the first state of the next diagonal. Since $b\geq 1$, we have $i'\leq i$: if $s=i+j$, then $i=\min\{a,s\}$ and $i'=\max\{0,s+1-b\}$, with $s<a+b$. Put $u=i-i'\geq0$. The diagonal relation gives $j'-j=u+1$. From $d(i',j')$, take $a-i$ edge choices and $b-j'$ vertex choices, arriving at $d(a-u,b)$. Both counts are nonnegative and the corresponding moves are legal. This leaves exactly $u+1$ vertex choices out of the original remaining $b-j$ choices. By the second and third cases of (4), these advance along the boundary with second coordinate $b$ to $d(a,b)$ and then to $N$.

In both cases all intervals other than the deleted one are covered using the allowed budgets. Hence every proper subfamily is feasible, by restricting a cover of a one-interval deletion. The $N$-interval family is a smallest-by-inclusion obstruction. It follows that
$$
h_{\mathrm{path}}(a,b)\geq N.
\tag{9}
$$

## 4. Pure budgets and conclusion

For $a=0$, take $b+1$ distinct singleton intervals in $P_{b+1}$. They cannot be pierced by $b$ vertices, but every proper subfamily can. For $b=0$ and $a\geq1$, take the $a+1$ singleton intervals at the odd vertices $1,3,\ldots,2a+1$ of $P_{2a+2}$. No edge pierces two of these singletons and each singleton is incident to an edge, so the whole family is infeasible and every proper subfamily can be pierced by at most $a$ edges. These give the lower bounds $b+1$ and $a+1$, respectively, including $h_{\mathrm{path}}(0,0)=1$.

Together with (3) and (9), this proves the theorem. The upper bound holds uniformly over every path order $t$. The lower construction for positive $a,b$ uses a finite path of order $1+(N+2)N$; embedding this path as an initial segment of a longer path preserves the obstruction, since no additional vertex or edge at the far end can pierce an interval beyond the objects already available. In particular, sharpness is not confined to a single exceptional host order.

## Source and computational checks

English and Spiro, *Helly Theorems for Generalized Turán Problems*, arXiv:2604.06357v1, 7 April 2026, [PDF](https://arxiv.org/pdf/2604.06357v1), Definition 2, Theorem 1.11, Section 5.1, and Problem 6.2. The article builds on classical interval/vertex Helly theory and gives an edge-only Helly theorem for general trees. Neither edge-only nor vertex-only piercing is presented here as a new result.

The checker `verify.py` uses only the Python standard library. It checks the greedy budget recursion and its obstruction certificates against brute-force vertex/edge covers for every interval subfamily of short paths, and checks the lower construction for a range of positive budgets, including actual piercing witnesses for all one-interval deletions in that range. The proof is independent of these finite regressions.

This research note was prepared through collaborative AI mathematical research and independent internal AI review. It does not claim external peer review, formal proof-assistant certification, or absolute priority.
