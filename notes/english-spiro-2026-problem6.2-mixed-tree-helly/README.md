# Mixed edge–vertex piercing Helly numbers on arbitrary trees: bounds and exact cases

## Statement and scope

Let $T$ be a finite nonempty tree and let $\mathcal F$ be a collection of its nonempty subtrees, regarded as connected vertex sets. A vertex pierces a subtree if it belongs to it. An edge pierces it if at least one endpoint belongs to it, even if that edge itself is not contained in the subtree. A family is $(a,b)$-pierceable if at most $a$ edges and at most $b$ vertices jointly pierce every member.

For nonnegative integers $a,b$, write $h_{\mathrm{tree}}(a,b)$ for the smallest nonnegative integer $h$ such that for every host tree and every subtree family, if all subfamilies of size at most $h$ are $(a,b)$-pierceable, then the entire family is $(a,b)$-pierceable. Equivalently, it is the least uniform upper bound on the size of a smallest-by-inclusion nonpierceable subfamily.

**Theorem.** For $a,b\geq1$, with $p=a+b$,
$$
p+\binom{p}{a}\leq h_{\mathrm{tree}}(a,b)
\leq 2\binom{p}{a}+\binom{p}{a+1}-1.
\tag{1}
$$
The upper bound can be sharpened recursively using the following exact cases:
$$
h_{\mathrm{tree}}(a,1)=2a+2\quad(a\geq1),\qquad
h_{\mathrm{tree}}(1,2)=6,\qquad h_{\mathrm{tree}}(2,2)=10.
\tag{2}
$$
In particular, for $a,b\geq1$ the bound in (1) remains valid when its right hand side is reduced by
$$
2\binom{p-3}{a-1}+3\binom{p-4}{a-2},
\tag{3}
$$
where a binomial coefficient with a negative upper index, negative lower index, or lower index larger than its upper index is defined to be zero. The pure-budget values are
$$
h_{\mathrm{tree}}(a,0)=a+1,\qquad h_{\mathrm{tree}}(0,b)=b+1.
\tag{4}
$$

Problem 6.2 of Sean English and Sam Spiro, *Helly Theorems for Generalized Turán Problems*, [arXiv:2604.06357v1](https://arxiv.org/pdf/2604.06357v1) (7 April 2026), asks for a mixed piercing Helly number. Its Definition 2 (page 5) fixes the incidence convention for edge piercing; Section 5.1 (page 21) fixes $P_t$ as the path with vertex set $[t]$, while the wording of Problem 6.2 (page 30) describes the host $P_t$ as a tree. A previous [path-only note](https://github.com/shuo44345-hub/math-research-notes/tree/c3c7c6802be013b942967c818469ceef60374d39/notes/english-spiro-2026-problem6.2-mixed-path-helly) determines the exact path value $(a+1)(b+1)$. The present note treats **arbitrary finite trees** and does not replace that path theorem. The new general-tree lower bound strictly exceeds the path value when $a,b\geq2$. We do not determine the arbitrary-tree value for all parameters, including $(1,b)$ for $b\geq3$, and we make no claim about the paper's generalized Turán Conjecture 6.1.

## 1. The subdivided-star obstruction

Fix $a,b\geq1$ and $p=a+b$. Construct a tree with center $c$ and $p$ length-two arms $c-v_i-x_i$, for $1\leq i\leq p$. Consider the family consisting of the $p$ leaf singletons $\{x_i\}$ and the following subtrees indexed by all $a$-element subsets $X$ of $[p]$:
$$
S_X=\{c\}\cup\{v_i:i\notin X\}.
\tag{5}
$$
Each $S_X$ is connected.

Every object pierces at most one leaf singleton. Therefore piercing all $p$ leaves within the budgets requires exactly $p$ objects, one dedicated to each distinct leaf: precisely $a$ leaf edges $v_ix_i$ and $b$ vertices $x_i$. Write $X$ for the indices of the selected leaf edges. No chosen vertex or edge endpoint lies in $S_X$. Thus the entire family is not $(a,b)$-pierceable.

It is a smallest-by-inclusion obstruction. If $S_X$ is deleted, use exactly the leaf-edge assignment indexed by $X$ and points at the other leaves. For any $Y\ne X$ of cardinality $a$, there is $i\in X\setminus Y$; the selected edge $v_ix_i$ pierces $S_Y$ via $v_i$. If instead leaf singleton $\{x_i\}$ is deleted, choose the center point $c$ and use any $a$ leaf edges and $b-1$ leaf points on the other $p-1$ distinct leaves. The center pierces all the subtrees $S_X$, and the chosen leaf objects pierce all surviving singletons. Both deletions give valid covers, so every proper subfamily is pierceable.

This proves the lower bound in (1). It is larger than the path value when $a,b\geq2$, because
$$
\bigl(p+\binom{p}{a}\bigr)-(a+1)(b+1)=\binom{p}{a}-ab-1>0.
$$
Indeed, fixing one $a$-element subset of a $p$-set, there are its own choice, $ab$ choices obtained by exchanging exactly one element, and at least one more obtained by exchanging exactly two elements. For the cases $(a,1),(1,2),(2,2)$ the lower bound is respectively $2a+2,6,10$.

## 2. Leaf projection and a general obstruction recurrence

Assume $T$ has at least three vertices. Let $x$ be a leaf, $y$ its neighbor, and $z$ a different neighbor of $y$ (such a $z$ exists). Suppose $\{x\}\notin\mathcal F$. Project every subtree $S$ to $S-\{x\}$ in the smaller host tree $T-x$; it is still nonempty and connected. Any cover in the original tree induces a cover with the same or smaller budgets in the smaller tree: replace a chosen point $x$ by $y$, and replace a chosen edge $xy$ by $yz$, keeping all other objects. A subtree that was hit using $x$ contains $y$ as well, by connectedness and the absence of $\{x\}$; any hit via $y$ also survives. The selected replacements are legal, and repetitions can be discarded. Conversely, a cover of the projected family in the smaller tree covers every original subtree in the larger tree, since each projected set is contained in the original set. This equivalence holds for every subfamily too. If different subtrees project to the same set, select one original representative of that projection when lifting an obstruction.

We may consequently prune leaves without their singleton members until all leaves have their singleton in the family, without increasing the size of a certificate that can be lifted to the original family. For positive $a,b$ any family on a tree of order at most two is pierceable, so a nonpierceable family remains on a tree of order at least three throughout this reduction.

Now suppose $a,b\geq1$ and $\{x\}$ is a leaf singleton in a nonpierceable family. Let
$$
\mathcal A=\{S\in\mathcal F:x\notin S\},\qquad
\mathcal B=\{S\in\mathcal F:S\cap\{x,y\}=\varnothing\}.
$$
The family $\mathcal A$ cannot be $(a,b-1)$-pierceable, because adding the point $x$ would then pierce the original family. Similarly $\mathcal B$ cannot be $(a-1,b)$-pierceable, because adding the edge $xy$ would pierce it. These are families on the original host tree, with smaller budgets.

Suppose we have uniform obstruction size bounds $U(a,b-1)$ and $U(a-1,b)$ for these smaller-budget problems. Take nonpierceable subfamilies $\mathcal A_0,\mathcal B_0$ of the indicated maximum sizes. Then
$$
\{\{x\}\}\cup\mathcal A_0\cup\mathcal B_0
\tag{6}
$$
is not $(a,b)$-pierceable. A putative cover must pierce $\{x\}$ through the point $x$ or the edge $xy$. Removing that chosen point would yield an $(a,b-1)$-cover of $\mathcal A_0$, which avoids $x$; removing the chosen edge would yield an $(a-1,b)$-cover of $\mathcal B_0$, which avoids both endpoints. Either is a contradiction. If both objects were chosen, either deletion suffices.

It follows by induction on the budgets, with the host-leaf projection used to reduce the host order within each fixed budget, that a valid recursive upper bound is
$$
U(a,b)\leq 1+U(a-1,b)+U(a,b-1).
\tag{7}
$$
Here (7) means that the right hand side is an admissible upper bound constructed from any already established bounds for the smaller budgets. Equivalently, once finite bounds are known, the actual Helly numbers satisfy this inequality. Pure-budget bounds (4) give finite starting values; finiteness also follows directly from the arguments in the next section. Solving the recurrence with only the two pure-budget boundaries gives the preliminary upper bound $\binom{a+b+2}{a+1}-1$.

## 3. Rooted greedy anchors and the exact one-vertex boundary

We record the required rooted greedy facts explicitly. Root the host tree at an arbitrary vertex $\rho$. For a vertex $v$, let $T_v$ denote the rooted subtree consisting of $v$ and all its descendants. Every nonempty connected vertex set has a unique member of minimum depth, its *top*, and the set lies in the rooted subtree at its top. This follows from the unique paths in a tree: the path between any two distinct minimal-depth members would pass through a shallower common ancestor.

### 3.1. Pure vertex and pure edge piercing

For pure vertex piercing, repeatedly choose a remaining subtree $A$ whose top $v$ has maximum depth among the remaining tops, select $v$, and discard the subtrees hit by it. Call $A$ a greedy anchor. Any subtree intersecting $A$ must contain $v$ at this step: otherwise its connected set lies below $v$ in a child branch of $T_v$, so its top is deeper than $v$, a contradiction. The anchors are consequently pairwise disjoint. The procedure selects one vertex per anchor and a vertex cannot pierce two anchors, so it is optimal.

For pure edge piercing on a host of order at least two, choose deepest tops in the same way, but at a non-root top $v$ select the edge $v\,p(v)$, where $p(v)$ is the parent of $v$. This edge dominates every edge that pierces the anchor $A$ among the remaining subtrees. Indeed if such an edge pierces a remaining subtree $B$ as well, it has an endpoint of $B$ in or adjacent to $A$. If this endpoint lies inside $T_v$, connectedness and the maximum-depth choice imply that $B$ contains $v$, unless its top is deeper than $v$, which is impossible. If the endpoint lies outside $T_v$, it must be $p(v)$, since the only edge crossing the boundary of $T_v$ is $vp(v)$. Thus the selected edge pierces $B$. If $v=\rho$, all still unpierced subtrees contain $\rho$, so any edge incident with $\rho$ completes the cover.

The anchors in the edge procedure are pairwise at distance at least two, where distance between nonempty vertex sets is the minimum graph distance between their members. To see this, consider a non-root anchor with top $v$. Every later anchor avoids $v,p(v)$ and has top no deeper than $v$. It cannot intersect $T_v$, as connectedness and avoidance of $v$ would force it to have a deeper top. Being outside $T_v$ and avoiding $p(v)$, it is at distance at least two from $T_v$, hence from the anchor. A root-top step, if it occurs, is last, so all pairwise distances still have this property. No edge can pierce two such anchors; the greedy edge cover is therefore optimal.

It follows that if pure vertex or pure edge budgets $b$ or $a$ fail, the first $b+1$ or $a+1$ corresponding anchors give a nonpierceable subfamily. The one-vertex host with no available edge is handled by a single witness. The pure-budget lower examples are $b+1$ distinct singleton vertices for points and $a+1$ singleton vertices separated by distance at least two on a path for edges. This proves (4), the already known pure cases (classical subtree vertex piercing and English–Spiro Theorem 1.11).

### 3.2. The $(a,1)$ upper bound

Let $a\geq1$ and let $\mathcal F$ be nonpierceable using at most $a$ edges and one vertex. The host has at least two vertices. Run the pure edge greedy procedure, obtaining $r$ anchors $A_1,\ldots,A_r$ and a piercing edge set $M$ of size $r$. If $r\leq a$, this would already be a valid mixed cover. If $r\geq a+2$, then $a+2$ of the pairwise distance-at-least-two anchors form a nonpierceable subfamily for the mixed budgets (each object hits at most one). Thus we need only treat $r=a+1$.

A root-top step cannot occur in this case: it would be the last edge step and could be replaced by the single point $\rho$, yielding a feasible cover with $a$ edges and one vertex. So every anchor has non-root top $v_i$ and the chosen edge is $e_i=v_i p_i$ with $p_i=p(v_i)$.

For each $i$, replacing $e_i$ by the point $v_i$ cannot leave a cover. Consequently there is a subtree $B_i\in\mathcal F$ containing $p_i$, avoiding $v_i$, and avoiding the endpoints of every other edge of $M$. Otherwise the replacement would cover every subtree originally pierced by $M$. The subtree $B_i$, being connected, containing $p_i$, and avoiding $v_i$, lies completely outside $T_{v_i}$. Hence it is disjoint from $A_i$, and the only object that can pierce both $A_i$ and $B_i$ is the single edge $e_i$, if that edge pierces both (it does). Indeed any such edge must cross the boundary of $T_{v_i}$, whose unique crossing edge is $e_i$; a vertex cannot hit the two disjoint sets.

Consider the at most $2r=2a+2$ subtrees
$$
\{A_i,B_i:1\leq i\leq r\}.
$$
Suppose a mixed cover of them existed. Since the $r$ anchors are pairwise at distance at least two, each object pierces at most one anchor, and there must be exactly $r$ objects with one object $O_i$ dedicated to each anchor $A_i$. At least one $O_i$ is a vertex, hence is not $e_i$.

More generally, if some $O_i\ne e_i$, it does not pierce $B_i$, so another object $O_j$, $j\ne i$, must pierce $B_i$. We show that in this event $v_j$ is a strict ancestor of $v_i$ and $O_j\ne e_j$. The subtree $B_i$ avoids both $v_j,p_j$. If it were outside $T_{v_j}$, an object simultaneously piercing it and $A_j\subseteq T_{v_j}$ would have to cross the boundary edge $v_jp_j$, but its outside endpoint $p_j$ is not in $B_i$. Thus $B_i$ intersects $T_{v_j}$. Since it is connected and avoids $v_j$, it lies completely inside $T_{v_j}$; in particular $p_i\in B_i$ is a strict descendant of $v_j$. Hence $v_j$ is a strict ancestor of $v_i$. Also $O_j$ cannot be $e_j$ itself, whose endpoints are avoided by $B_i$.

Starting at the anchor whose object is a vertex, this argument forces an indefinitely ascending chain of strict ancestors in a finite tree. This contradiction proves that the displayed subfamily is not mixed-pierceable. Together with Section 1, it establishes $h_{\mathrm{tree}}(a,1)=2a+2$.

## 4. A leaf-count reduction and two further exact cases

Let $a,b\geq1$, $p=a+b$, and prune the host as in Section 2 until every leaf singleton belongs to the family. If the resulting host is a path, the previous path theorem gives a nonpierceable subfamily of size at most $(a+1)(b+1)$. Write $L$ for the number of leaves. Since the host has at least three vertices, a vertex or edge pierces at most one distinct leaf singleton.

If $L>p$, any $p+1$ leaf singletons are an obstruction. If $L=p$, every cover of the leaf singletons must use exactly one object per leaf, hence exactly $a$ incident leaf edges and $b$ leaf points. There are $\binom{p}{a}$ distinct such assignments. Each assignment fails to pierce some subtree in the full family, by its nonpierceability. Select one such missed subtree for each assignment, along with all $p$ leaf singletons. Their union is a nonpierceable subfamily of size at most $p+\binom{p}{a}$. In particular, for $(a,b)=(1,2)$, all leaf counts are covered by these cases or the path case: $p=3$, and if $L<3$ the host is a path. The bound is at most six. Its sharpness follows from Section 1.

For $(a,b)=(2,2)$ the above reductions give at most ten witnesses in all cases except $L=3$: if $L=2$, the path bound is nine; if $L=4$ the full-leaf-budget bound is ten; if $L>4$, five leaves suffice. We handle the remaining case explicitly.

### 4.1. Three leaves for budgets $(2,2)$

Let the three leaves be $x_1,x_2,x_3$, with respective parents $v_1,v_2,v_3$. Let $T'$ be the tree induced by the vertices that are not leaves of the host. The three leaf singletons require three distinct objects, one dedicated to each leaf. Any mixed cover can use either two leaf edges and one leaf point or one leaf edge and two leaf points. The remaining budget is, respectively, at most one point or at most one edge. All subtrees that contain a leaf are already pierced. So after selecting a set of leaf edges, only subtrees of $T'$ avoiding their selected parents still require piercing. We may consider all three choices of the two-leaf-edge assignment and all three choices of the one-leaf-edge assignment. If any of these assignments and its remaining object covered the family, we would have a mixed cover, contrary to the hypothesis.

Let $\mathcal H_0$ be the family of subtrees of $T'$ in the original system that avoid all three parents. In every leaf assignment these subtrees remain unpierced before choosing a remaining object.

**First case: $\mathcal H_0$ cannot be pierced by a single vertex.** By the vertex greedy packing argument in Section 3, there are two disjoint subtrees $D,E\in\mathcal H_0$. If they have distance at least two, no single edge or vertex can pierce both, so they alone, together with the leaf singletons, obstruct all six assignments. If their distance is one, there is a unique bridge edge joining them: two distinct joining edges between disjoint connected sets would give a cycle in the tree. The two disjoint subtrees obstruct all assignments leaving a point. For each assignment leaving an edge, this bridge is the only possible remaining edge. By the full nonpierceability choose one remaining unpierced inner subtree for that assignment and bridge. At most three such additional subtrees suffice. Together with $D,E$ and the leaf singletons, at most eight subtrees have been selected.

**Second case: $\mathcal H_0$ can be pierced by one vertex.** This includes the empty family. The three parents must be distinct: if there were at most two distinct parents, we could use two leaf edges meeting all parents, a point on the remaining leaf, and the remaining point to pierce $\mathcal H_0$ if needed.

For $k=1,2,3$, let $\mathcal H_k$ consist of those subtrees of $T'$ in the system that contain exactly the parent $v_k$ among the three parents. Selecting the two leaf edges at the other two parents leaves precisely $\mathcal H_0\cup\mathcal H_k$ to be pierced by one point. This is impossible. Each of its two subfamilies separately is point-pierceable, the second by $v_k$. By the vertex packing argument, the union has two disjoint members. They must be one from each subfamily; write them as $A_k\in\mathcal H_k$, $B_k\in\mathcal H_0$. In particular $\mathcal H_0$ is now known to be nonempty. Fix a common vertex $z$ of $\mathcal H_0$, which belongs to all the selected $B_k$'s.

These six subtrees together with the three leaf singletons rule out all two-leaf-edge assignments. For a one-leaf-edge assignment $i$, the two disjoint pairs $(A_k,B_k)$ for $k\ne i$ are still unpierced. If there exists a remaining edge piercing all the six selected subtrees not already hit by that assignment, then each of these two pairs has distance one and the same unique bridge edge is forced. Thus at most one candidate edge is possible for that assignment.

We show that at most one of the three one-leaf-edge assignments can have such a candidate edge. If two distinct assignments had one, their sets of two required indices would have an index in common, so their forced bridges would agree. The union of their index sets is $\{1,2,3\}$, hence all three disjoint pairs would have the same bridge edge $e$. Deleting $e$ separates $T'$ into two components. All $B_k$'s lie on the side containing their common vertex $z$; each $A_k$ lies on the other side, since $e$ joins the two disjoint connected sets of its pair. In particular all three parents $v_k\in A_k$ would lie on the other side. But each leaf of $T'$ is the parent of some original leaf: it was not an original leaf and has just one neighbor within $T'$, so it has a neighbor among the deleted leaves. Each side of any edge in the finite tree $T'$ contains a leaf of $T'$. The side containing $z$ therefore contains one of the parents, a contradiction. (The existence of the edge $e$ already ensures that $T'$ has at least two vertices.)

If there is one one-leaf-edge assignment not yet ruled out, its forced candidate edge fails on the full family. Add one remaining inner subtree it does not pierce. All six assignments are now obstructed. The selected family has at most three leaf singletons, six disjoint-pair witnesses and one additional inner subtree, totaling ten. Lifting through the leaf projections preserves infeasibility and the size bound. Section 1 gives the matching ten-subtree lower example, proving $h_{\mathrm{tree}}(2,2)=10$.

## 5. The improved general upper bound

The recurrence (7) together with the pure-budget cases gives the preliminary bound as stated in Section 2: adding one to the bound removes the additive constant in (7), and the boundary values become $a+2$ and $b+2$, so Pascal's identity yields $\binom{a+b+2}{a+1}$ for that shifted bound.

Using the sharper $b=1$ boundary from Section 3, define
$$
W(a,b)=2\binom{a+b}{a}+\binom{a+b}{a+1}-1
\quad(a\geq0,\ b\geq1).
$$
The values $W(0,b)=b+1$ and $W(a,1)=2a+2$ agree with the proven boundaries. For $a\geq1,b\geq2$, Pascal's identity gives $W(a,b)=1+W(a-1,b)+W(a,b-1)$. Hence $W$ is an upper bound by (7), proving the upper bound in (1).

At $(1,2)$ this bound is eight, while the exact value is six. The saving of two can be propagated by Pascal's identity: the function
$$
D_1(a,b)=2\binom{a+b-3}{a-1}
$$
is zero on $a=0$ and $b=1$ under the binomial convention, equals two at $(1,2)$, and satisfies the homogeneous Pascal recurrence at all other interior parameter pairs. Thus $W-D_1$ is an upper bound by induction, using the exact value at $(1,2)$. At $(2,2)$, the resulting bound is thirteen, while the exact value is ten. Similarly
$$
D_2(a,b)=3\binom{a+b-4}{a-2}
$$
vanishes on the two boundaries and at $(1,2)$, equals three at $(2,2)$, and satisfies the homogeneous Pascal recurrence at every other interior pair (with the zero convention). This propagates the further saving of three. Therefore $W-D_1-D_2$ is an upper bound and proves (3). These are bounds, not an asserted exact general formula.

## Sources and auxiliary checks

English and Spiro, *Helly Theorems for Generalized Turán Problems*, [arXiv:2604.06357v1](https://arxiv.org/abs/2604.06357v1), Definition 2, Theorem 1.11, Section 5.1, Problem 6.2. The pure vertex and pure edge Helly values are credited to their established mathematics. The previous exact path note, cited above at its fixed public revision, is used only for the path leaf-count case and comparison. The present mixed general-tree bounds and exact cases are the distinct contribution.

The standard-library checker `verify.py` independently verifies finite instances of the subdivided-star obstruction and their explicit deletion covers. It also compares actual vertex/edge cover enumeration against extracted greedy and leaf-recursion certificates on finite tree/subtree systems, and checks the recurrence identities over a finite parameter range. These are auxiliary regressions; the proofs of the displayed results are all-parameter arguments.

This note was prepared through collaborative AI mathematical research and independent internal AI mathematical review. It does not claim external peer review, formal proof-assistant certification, or absolute priority.
