---
title: "Square separators and strict inequalities in the skew shape conjecture"
---

# Abstract

Jelínek and Karpilovskij conjectured that for any skew shape
$S$ and any positive integer $k$, the number of transversals
of $S$ avoiding its north-east diagonal pattern of size $k$
is at least the number avoiding its south-east diagonal
pattern. The conjecture is known for $k\leq2$ and, with
equality for every $k$, for the authors' class of $D$-free
shapes. We prove new sufficient conditions which allow
$D$-containing shapes of unbounded order. First, every
square skew board of order at most $k+1$ satisfies the
inequality, with a precise strict case. We show that the
inequality extends recursively across row or column partitions
separating all full $k$-square occurrences, using conditional
allocation of the transversal columns or rows. Separately,
a criterion involving reversals of identical-support row
and column classes gives direct equality involutions.
Explicit connected $D$-containing families exhibit equality
and strict inequality for every fixed $k\geq3$; every cell
of each family belongs to a transversal, and genuine
size-$k$ occurrences are possible. The strict family has
an exact positive difference equal to the ordinary
length-$m$ permutation avoidance number. These results give
unbounded cases of Conjectures 1.1 and 2.4, not a resolution
for arbitrary skew shapes.

# 1. Definitions and known results

We use the convention of Jelínek and Karpilovskij [1]
with rows numbered from bottom to top and columns
from left to right. A skew shape is the difference
of two northwest Ferrers shapes having a common
northwest corner. For a skew board with no empty
prescribed rows, row $i$ is an interval of columns

$$
[L_i,U_i],
$$

and each of the sequences of endpoints is nondecreasing
in $i$. This follows by taking the difference of the
two northwest Ferrers shapes. Conversely, an array
of nonempty row intervals with these monotonicities
is a skew board. One can also allow empty prescribed
rows or columns when taking restrictions. An equivalent
closure property, Observation 2.1 of [1], says that
whenever the northwest and southeast corners of a
rectangle are present, all cells of that rectangle
are present. Restricting to selected rows and columns
and preserving their order gives another skew shape
after compression.

A transversal places one $1$ in every prescribed row
and column, with all other cells $0$. It can exist only
when there are equally many rows and columns. We count
a transversal of an induced board with an empty
prescribed row or column as impossible, rather than
silently removing that row or column. The empty
board with zero prescribed rows and columns has one
empty transversal. When convenient, rows and columns
are relabeled in their original increasing orders.

A north-east chain of size $k$ is a collection of
$k$ occupied cells increasing in both row and column.
A south-east chain decreases in row as column increases.
Crucially, in both cases all $k^2$ cells obtained
from the selected $k$ rows and $k$ columns must be
in the shape. We call such a choice of rows and
columns a full $k$-square, whether or not the
indices are consecutive. This is the square subshape
occurrence requirement in [1, pp. 4--5], not the
unrestricted notion of an increasing or decreasing
subsequence of a permutation. Equivalently for
skew shapes, by the rectangle closure property,
the bounding rectangle of the selected rows and
columns must be present.

Let

$$
I_k(S)=\operatorname{Tr}(S,\iota_k),\qquad
J_k(S)=\operatorname{Tr}(S,\delta_k)
$$

be the counts of transversals avoiding the respective
north-east and south-east diagonal patterns of size $k$.
The conjecture in [1, Conjectures 1.1 and 2.4] is

$$
I_k(S)\geq J_k(S)
$$

for every skew shape $S$ and positive integer $k$.

Let $D$ denote the seven-cell shape in Figure 1 of
[1]. In a $3$ by $3$ array it has precisely the
following row supports from bottom to top:

$$
[1,2],\qquad [1,3],\qquad [2,3].
$$

Thus its absent cells are the northwest and southeast
corners. The notion of subshape is induced: selected
rows and columns must reproduce both the present
and the absent cells of $D$. A shape is $D$-free if
it contains no such induced subshape.

We use as a prior theorem [1, Theorem 2.2 and
Corollary 2.3] that

$$
I_k(S)=J_k(S)
$$

for all $k$ on a $D$-free skew shape. Their theorem
is a stronger statement about integer fillings; we
need only its transversal consequence. In particular
the equality for Ferrers shapes is old. The $k=2$
case for arbitrary skew shapes is also old, due
to Jelínek and independently Burstein--Pantone
(quoted as Theorem 2.5 of [1]); the authors'
Theorem 2.6 extends the related $k=2$ correspondence
to general binary fillings. All new assertions below
concern $k\geq3$ and transversals.

# 2. A near-maximal local theorem

**Theorem 1.** Fix $k\geq3$.
If a square skew board $S$ has $r\leq k+1$ prescribed
rows and columns, then

$$
I_k(S)\geq J_k(S).
$$

For $r\leq k$ the counts are equal. For $r=k+1$, the
difference is zero except when the board is the full
$r$ by $r$ square with exactly its northwest and
southeast corner cells removed; in this latter case

$$
I_k(S)-J_k(S)=1.
$$

**Proof.**
If there is an empty prescribed row or column both
counts are zero, so assume there are none.
If $r<k$, no occurrence is possible. If $r=k$,
a full $k$-square requires that the board itself
be a full square. In a full square, exactly one
transversal equals each of the two diagonal patterns.
If the board is not full, both patterns are absent
from every transversal.

Thus let $r=k+1$. In the interval model, if the
northwest corner $(r,1)$ in row-column coordinates
is present, then $L_r=1$, and monotonicity implies
$L_i=1$ for every row. Similarly, if the southeast
corner $(1,r)$ is present, then $U_1=r$ and all
$U_i=r$. Either property makes the board $D$-free:
a left-justified interval board has comparable
rows and cannot contain the two missing opposite
corners of $D$ on an induced triple of rows and
columns; the same argument applies to the
right-justified case. Therefore the known
$D$-free theorem gives equality whenever at least
one of these corners is present.

It remains to consider boards missing both
$(r,1)$ and $(1,r)$. A full $k$-square omits exactly
one row and exactly one column of the ambient
$r$ by $r$ board. Its omitted row and column must
together cover both missing corners. They can do
so in precisely two possible ways:

- omit the top row and rightmost column, or
- omit the bottom row and leftmost column.

Either one, both, or neither may leave a full
$k$-square, because there may be further absent
cells. The intersection of the two families of
omitted cells consists exactly of the two
opposite corners. Hence both deletions give full
squares if and only if there are no other absent
cells.

For any full $k$-square of one of these types,
there is precisely one transversal containing
its north-east diagonal, and precisely one
containing its south-east diagonal. Indeed the
$k$ occupied cells on the diagonal use all but
one prescribed row and column, forcing the
remaining occupied cell. This cell is respectively
the top-right or bottom-left cell of the ambient
board. Both cells are present: since no prescribed
column is empty, column $r$ is present in some
row, and by monotonicity of upper endpoints
it is present in the top row; the bottom-left
cell follows similarly from lower endpoints.

If neither deletion is feasible, both patterns
are avoided by every transversal. If exactly one
is feasible, exactly one transversal contains
each pattern, and the avoidance counts are
equal. If both deletions are feasible, the
north-east diagonal completions coincide: each
is the increasing identity transversal. The
south-east completions are distinct. Written
as the permutation of columns assigned to rows
$1,\ldots,r$, they are respectively

$$
(r-1,r-2,\ldots,1,r),\qquad
(1,r,r-1,\ldots,2).
$$

Since $r=k+1\geq4$, these are different. All
occurrences must belong to the two possible
squares, so the number of transversals containing
$\iota_k$ is one and that containing $\delta_k$
is two. Subtracting these respective containing
counts from the total number of transversals
proves the stated strict difference. $\square$

Theorem 1 is useful as a local base case for
unbounded shapes. We now give that extension.

# 3. Separation by absence of a crossing full square

We first record an elementary product-sum rule, with
the square requirement explicitly retained.

**Lemma 2 (row separation).** Fix $k$ and partition
the prescribed rows of a square skew board $S$ into
nonempty groups $R_1,\ldots,R_s$. Suppose that
no full $k$-square has selected rows from two
different groups. For each ordered partition
$(C_1,\ldots,C_s)$ of the prescribed columns
satisfying $|C_j|=|R_j|$, let $S[R_j,C_j]$ denote
the induced board on those rows and columns.
Then

$$
\begin{aligned}
I_k(S)
&=\sum_{(C_1,\ldots,C_s)}
    \prod_{j=1}^s I_k(S[R_j,C_j]),\\
J_k(S)
&=\sum_{(C_1,\ldots,C_s)}
    \prod_{j=1}^s J_k(S[R_j,C_j]).
\end{aligned}
$$

In particular, if every induced board in the products
satisfies the conjectured inequality, then $S$ does.
If they all satisfy equality, so does $S$. The
analogous statement for a partition of the columns
also holds.

**Proof.**
A transversal assigns to each row group exactly the
columns it occupies. These column sets form a unique
ordered partition of the prescribed columns with
the indicated sizes. Conditional on this allocation,
the remaining choices are precisely independent
transversals of the induced subboards. A choice with
an empty prescribed row or column in any subboard
makes the product zero, as it should.

Every occurrence of either diagonal pattern
uses a full $k$-square. By the separation hypothesis,
all its rows lie within one $R_j$. All its occupied
columns lie within the corresponding $C_j$ by the
allocation. Conversely, an occurrence within an
induced subboard is an occurrence in $S$, because
the selected rows and columns have their full
$k$ by $k$ intersections present in the induced
board exactly when they do in the original board.
Thus, for each allocation, avoidance is precisely
avoidance in every subboard. This proves both
identities. Multiplication of nonnegative numbers
and summation preserve the inequality.
Transposition interchanges rows and columns and
preserves both diagonal-pattern types, proving the
column version. $\square$

Two elementary tests for the row-separation
hypothesis are useful. If rows in different groups
have row-support intersections of size less than
$k$, no full $k$-square crosses the groups. More
generally form a graph on rows, with two rows
adjacent when they occur together in some full
$k$-square. Its connected components give a
partition satisfying the hypothesis, because the
$k$ rows of any full $k$-square are pairwise
adjacent. This graph can be tested directly:
a set of $k$ rows admits such a square if and only
if its common support contains at least $k$
columns. Neither test requires the prohibited
pattern itself to be realized in an actual
transversal.

## 3.1. Recursive separation

We make the product-sum rule recursive. Work with
rectangular skew boards and their prescribed row
and column sets, including those taking part in
an induced restriction. A board is called
$k$-separable for the following sufficient test
if it has a finite decomposition tree:

- a leaf is $D$-free, has at most $k+1$
  prescribed rows, or has at most $k+1$
  prescribed columns;
- an internal node partitions its prescribed rows
  into at least two nonempty groups with no full
  $k$-square crossing the groups, and its children
  are the induced rectangular boards on one row
  group and all its columns; or uses the symmetric
  column partition and the corresponding children.

In the presence of empty indices, the absence of
$D$ and of crossing full squares is understood in
terms of the actual cells and their prescribed
orders. In particular induced restrictions inherit
these absence conditions.

**Theorem 3.**
For fixed $k\geq3$, every square induced
restriction of a $k$-separable skew board satisfies

$$
I_k(S)\geq J_k(S).
$$

If a decomposition uses only $D$-free leaves or
leaves with at most $k$ rows or columns, then all
these restrictions satisfy equality.

**Proof.**
Induct on the finite decomposition tree, with the
assertion for all square restrictions of a node.
At a $D$-free leaf any such restriction is still
$D$-free by induced-subshape heredity, so equality
holds by [1]. At a leaf of one dimension at most
$k+1$, a square restriction has order at most
$k+1$, so Theorem 1 applies; if the dimension
is at most $k$, it gives equality instead.
Restrictions with an empty prescribed row or
column have both counts zero, and the
zero-by-zero restriction has both counts one.

At a row-partition internal node, take any square
restriction and partition its prescribed rows
using the intersections with the original groups.
Omit empty groups. The condition excluding
crossing full squares is inherited. For every
allocation of its prescribed columns in Lemma 2,
the induced square subboards are restrictions of
the child rectangular boards. All satisfy the
inequality by induction, so Lemma 2 gives the
inequality on the whole restriction. When the
leaves give equality, the same argument preserves
equality. For column partitions use the symmetric
version of Lemma 2. $\square$

Thus separators can occur at arbitrary depth,
and either dimension of a board can be used at
different nodes. For example, if the row-overlap
components defined above induce $D$-free rectangular
boards, this is an equality criterion. Neither the
whole board nor an arbitrary chosen full rectangle
needs to be $D$-free. The theorem is a sufficient
criterion, not an assertion that every skew board
has such a decomposition.

# 4. Direct reversal on identical-support classes

We give a separate direct equality criterion.
Partition the rows into classes of equal row
support, and the columns into classes of equal
column support. On a skew shape without empty
prescribed rows or columns, each class is
consecutive in the relevant order: both endpoints
are monotone, so identical intervals bracket only
identical intermediate intervals. The column
statement follows by transposition.

A permutation reversing the order within any
such class (and fixing the remaining rows, or
columns, respectively) preserves the entire
board, since the moved rows, or columns, have
identical support.

**Proposition 4 (mixed reversal criterion).**
Choose some identical-support row classes and
some identical-support column classes to be
active. Suppose that for every full $k$-square
one of the following two alternatives holds:

1. All its selected rows belong to a single
   active row class, and no active column class
   contains two or more of its selected columns.
2. All its selected columns belong to a single
   active column class, and no active row class
   contains two or more of its selected rows.

Then $I_k(S)=J_k(S)$.

**Proof.**
If the board has an empty prescribed row or column
the conclusion is immediate. Otherwise reverse the
order of each active row class and each active
column class. This is a board-preserving involution,
and acts on all transversals. Consider a full
$k$-square. In alternative 1, the reversal of its
active row class reverses the relative order of
all selected rows, and the column reversals preserve
the relative order of its selected columns: any
active class contributes at most one selected
column and the classes are consecutive. Thus the
involution maps either type of occupied diagonal
in this square to the opposite type in the image
square. The same argument with rows and columns
exchanged applies in alternative 2.
The image is a full square because the map
preserves the board. Applying the involution
twice proves both directions of occurrence
preservation, even though the index sets of the
square may have changed. Hence it bijects the
two avoiding families. $\square$

In particular, if distinct row supports intersect
in fewer than $k$ columns, reverse all identical
row-support classes and no columns. The rows of
every full $k$-square then have identical
support, so Proposition 4 applies. Likewise
the symmetric column criterion suffices.
The general criterion uses both types of
reversal in a single board. One way to check its
conditions is to prohibit activation of any class
contributing between two and $k-1$ indices to a
full $k$-square and to require precisely one of
the eligible whole-axis classes to be active
on each square.

# 5. Unbounded connected examples with no unused cells

For the following examples we prove that every cell
of the shape lies in at least one transversal,
so the $D$-containing portions cannot simply be
discarded as cells that can never be occupied.
We use this elementary observation.

**Lemma 5.** Suppose a square skew board on
$n$ rows and columns has interval supports
$[L_i,U_i]$ containing the identity cells $(i,i)$,
and satisfies

$$
L_i\leq i-1\quad(2\leq i\leq n),\qquad
U_i\geq i+1\quad(1\leq i<n).
$$

Then every allowed cell lies in a transversal,
and the board is connected.

**Proof.**
For an allowed cell in row $i$ and column $j>i$,
move column $j$ to row $i$ in the identity
transversal, and move the identity column of
each row $t=i+1,\ldots,j$ to $t-1$. This is a
permutation of the affected columns; the stated
lower endpoint condition makes all shifted
cells available. If $j<i$, use the opposite
shift, moving the identity columns in rows
$j,\ldots,i-1$ to $t+1$, using the upper endpoint
condition. The case $j=i$ is the identity itself.
Thus every allowed cell is realized.
Each row is contiguous and two consecutive rows
share both adjacent identity columns by the two
conditions. Consequently every row is joined
to the next in the cell adjacency graph, proving
connectedness. $\square$

## 5.1. A pure row-reversal equality family

Let $k\geq3$ and let $L,M\geq k+1$. Set
$n=L+M-1$. Use the following row supports, in
bottom-to-top order:

| Multiplicity | Support |
|:--|:--|
| $L-1$ | $[1,L]$ |
| $1$ | $[L-1,L+1]$ |
| $M-1$ | $[L,n]$ |

Both endpoint sequences are nondecreasing and
the number of rows equals $n$. The three distinct
supports have pairwise intersection sizes $2,1,2$,
all less than $k$. Thus the pure row criterion
of Proposition 4 applies and the avoidance
counts are equal.

Choose one row from each of the three classes
and the columns $L-1,L,L+1$. The resulting
induced board is exactly the seven-cell $D$:
the first row lacks the last column, the second
has all three, and the third lacks the first
column. The board is not $D$-free.

It satisfies Lemma 5. In the first row group
the endpoint $L$ is at least one beyond its
last row index; for the singleton at row $L$,
the endpoints are $L-1,L+1$; and in the last
group its first row index is $L+1$ and lower
endpoint $L$, while its upper endpoint is $n$.
All the other adjacent-shift inequalities
follow immediately. Thus the board is connected
and every cell is in a transversal. The first
row group has at least $k$ rows and allows
the first $k$ identity columns. It supports
a genuine north-east occurrence in the identity
transversal and a south-east occurrence after
reversing these first $k$ columns in those rows.
Avoidance is not vacuous.

## 5.2. Mixed equality with neither pure support test

Let $k\geq3$ and $a,b\geq k$. Set $n=a+b+2$.
The row supports, again bottom to top, are

| Rows | Support |
|:--|:--|
| $1,\ldots,a$ | $[1,a+1]$ |
| $a+1$ | $[a,a+b+1]$ |
| $a+2$ | $[a+1,a+b+1]$ |
| $a+3,\ldots,a+b$ | $[a+2,a+b+1]$ |
| $a+b+1,\ a+b+2$ | $[a+2,n]$ |

The fourth group contains $b-2$ rows. The number of
rows is $a+b+2=n$, and both endpoint sequences
are nondecreasing.

Call rows $1,\ldots,a$ the early group, and
the remaining $b+2$ rows the late group. All
early rows have identical support. The core
columns $a+2,\ldots,a+b+1$ form one
identical-support column class consisting of
all late rows and no early row. A row in the
early group and a row in the late group
intersect in at most two columns. No full
$k$-square crosses the groups.

In the late group, column $a$ occurs only
in its first row, column $a+1$ in its first
two rows, and column $n$ in its last two
rows. Other columns outside the core are
absent from the late group. Since $k\geq3$,
any full $k$-square with late rows must
use exclusively core columns. In the early
group every full $k$-square uses exclusively
early rows and no core columns. Activate the
early row class and the core column class.
The two alternatives of Proposition 4
hold, so reversing both classes is a direct
equality involution.

Neither pure support-intersection test
applies to this board. The distinct supports
of rows $a+1$ and $a+2$ have at least $b$
common columns. The distinct supports of
columns $a$ and $a+1$ have all $a$ early
rows in common. These intersection sizes
are at least $k$. The example is meant to
illustrate the mixed involution beyond the
two pure criteria, not to claim that it
evades every recursive separator criterion.

Choose one early row, rows $a+1,a+2$,
and columns $a,a+1,a+2$. This gives an
induced $D$. The identity cells and all
adjacent-shift inequalities of Lemma 5
hold: the early group's upper endpoint
is $a+1$; the first two late rows have
lower endpoints one below their own row
indices; the next group starts at row
$a+3$ with lower endpoint $a+2$
and ends at row $a+b$ with upper endpoint
$a+b+1$; and the last two rows reach $n$.
Thus every cell is live and the board
is connected. As in the pure row family,
the first $k$ rows and columns form a
full square supporting both types of
occurrence in transversals.

## 5.3. An exact strict family for every fixed $k$

Let $k\geq3$ and $m\geq1$, and set $n=k+1+m$.
Use these row supports:

| Rows | Support |
|:--|:--|
| $1$ | $[1,k]$ |
| $2,\ldots,k$ | $[1,k+1]$ |
| $k+1$ | $[2,k+2]$ |
| $k+2,\ldots,n$ | $[k+1,n]$ |

This is a skew board of order $n$. Write $A_m(k)$
for the number of ordinary permutations of length
$m$ avoiding the increasing pattern of length
$k$. On the full $m$ by $m$ square every
selected square is present, so this is precisely
$I_k$ there; by reflection of the full square
it is also $J_k$ there. For $k\geq3$ the
decreasing permutation is at least one
increasing-pattern avoider, so $A_m(k)>0$.

**Theorem 6.**
For every $k\geq3$ and $m\geq1$, the displayed
board $S$ satisfies the exact strict formula

$$
I_k(S)-J_k(S)=A_m(k)>0.
$$

**Proof.**
Partition the rows into the first $k+1$ rows
(the central group) and the last $m$ rows.
The common support of a central row and a
last-group row has size at most two:
the widest possible intersection is
$\{k+1,k+2\}$. Hence no full $k$-square
crosses these groups, and Lemma 2 applies.

The columns $1,\ldots,k$ can be occupied
only by the central group. Its row count is
$k+1$, and no central row reaches a column
beyond $k+2$. The only column allocations
to that group in a transversal are therefore

$$
C_1=\{1,\ldots,k+1\},\qquad
C_2=\{1,\ldots,k\}\cup\{k+2\}.
$$

For either allocation the complementary
$m$ columns lie in $[k+1,n]$. All last-group
rows have this entire support, so their
induced board is a full $m$ by $m$ square.
Their two avoidance counts are both $A_m(k)$.

With allocation $C_1$, the central board is
the full $(k+1)$ by $(k+1)$ square with
only its northwest and southeast corners
removed. Its avoidance difference is one
by Theorem 1.

With allocation $C_2$, after relabeling the
selected columns in increasing order,
the first $k$ rows contain columns
$1,\ldots,k$ and lack the rightmost column.
The last central row contains columns
$2,\ldots,k+1$ and lacks the leftmost
column. Both opposite corners are absent,
and precisely one of the two possible
deletions from the proof of Theorem 1
gives a full $k$-square: omit the last
central row and the rightmost column.
The other deletion does not give one,
because at least one of the middle rows
lacks the rightmost column. Thus the
central avoidance difference is zero.
Both products in Lemma 2 contribute a
common factor $A_m(k)$, and their
difference is

$$
1\cdot A_m(k)+0\cdot A_m(k)=A_m(k).
$$

This proves the theorem. $\square$

The shape contains an induced $D$ on row
$1$, row $2$, row $k+1$, and the columns
$1,2,k+1$. Its endpoints satisfy Lemma 5:
row $1$ reaches at least column $2$,
rows $2,\ldots,k$ reach column $k+1$,
row $k+1$ reaches column $k+2$ and
starts at $2$, and the last group starts
at $k+1$ and ends at column $n$.
Thus the board is connected, and every
cell occurs in a transversal.
The first $k$ rows and columns form a
full square supporting actual increasing
and decreasing occurrences as above.
In particular the strict inequality
is not confined to the small local
base of Theorem 1: for every fixed
$k\geq3$ it holds for an explicit
family of connected $D$-containing
shapes of arbitrarily large order.

# 6. Scope and references

The recursive separator criterion, mixed
involution criterion, and explicit exact
families are claims about the skew-shape
transversal counts in Conjectures 1.1
and 2.4 of [1]. The known equality for
$D$-free leaves is credited and used
as a black-box prior theorem, not
presented as new. The elementary local
near-maximal theorem is used in the
recursive counting argument to obtain
unbounded strict families. We do not
claim that the conditions characterize
all skew shapes satisfying the conjecture,
nor a full proof for fixed $k=3$.
We do not assert new Wilf orderings
for arbitrary permutation patterns
or an extension to all binary or
integer fillings.

The note was developed with collaborative
AI-assisted mathematical work and internally
independently reviewed. The attached
standalone exact verifier illustrates the
counts and checks all cells live in
selected finite instances of each family.
The unbounded claims are proved above,
not inferred from the finite checks.
Targeted current academic searches and
a bounded repository metadata check did
not reveal these same structural statements
and the exact strict family formula; this
is a limited priority check, not a claim of
absolute priority or external peer review.

[1] V. Jelínek and M. Karpilovskij, *Fillings of skew
shapes avoiding diagonal patterns*, Discrete Mathematics
and Theoretical Computer Science 22(2) (2021), #8.
[DOI](https://doi.org/10.46298/dmtcs.6171).
[Final journal PDF](https://dmtcs.episciences.org/articles/7594/download).
Conjecture 1.1 and Figure 1, p. 2; Observation 2.1,
p. 3; definitions of transversal and subshape
occurrence, pp. 4--5; Theorem 2.2, Corollary 2.3,
and Conjecture 2.4, pp. 5--6; Theorems 2.5--2.6,
p. 6. The known $k=2$ result is credited
there to Jelínek's 2008 thesis and to
Burstein--Pantone, independently. The Ferrers
equality is attributed to Backelin--West--Xin.
The stronger $D$-free integer-filling bijection
is a main result of [1].

[2] V. Jelínek, "Chains inside skew shapes", Problem 11
in *Open problems booklet, Combinatorics, Algorithms,
and Geometry Workshop 2024*, Dresden, pp. 17--18.
[Booklet](https://tmuetze.de/papers/booklet24.pdf).
Explicitly records the open general fixed-$k$
case for $k\geq3$.

[3] S.-P. Eu and Y.-L. Lee, *Enumeration of
pattern-avoiding (0,1)-matrices and their symmetry
classes*, Advances in Applied Mathematics 178
(2026), 103101.
[DOI](https://doi.org/10.1016/j.aam.2026.103101).
The maximal binary-filling enumeration there is
distinct from the transversal inequality studied
here.

# Appendix A. Exact illustrative verifier

The standalone Python 3 verifier enumerates
transversals only by choosing unused allowed
columns in each row. It checks a diagonal
occurrence only if all selected intersections
are present: it explicitly takes the
intersection of the full row supports before
testing whether the transversal entries are
increasing or decreasing. It verifies the
equality examples, mixed equality, the exact
strict difference for several choices of
$k,m$, and the all-live property. In addition
it checks all skew boards of order $4,5,6$
having a transversal for $k$ equal to one
less than that order, confirming exactly one
strict case of Theorem 1 in each order.

The latter finite enumeration uses the fact
that any square skew board admitting a
transversal admits the identity transversal.
Indeed an inversion of the row-to-column
permutation uses the northwest and southeast
corners of a rectangle (in bottom-up row
coordinates); rectangle closure permits
switching them to the increasing assignment.
Repeatedly swapping adjacent inverted
permutation entries eventually gives the
identity. Thus the generated monotone lower
endpoints satisfy $L_i\leq i$, and monotone
upper endpoints satisfy $U_i\geq i$.
These conditions are also sufficient for
the identity transversal, so the generator
covers exactly these boards.

The verifier is included below and separately
as `verify.py`. Its actual output is supplied
as `verification.txt`. The proofs of the
theorems and the arbitrary-size families do
not rely on this finite enumeration.

```python
#!/usr/bin/env python3
"""Exact illustrations of the local and unbounded skew-board theorems."""
from itertools import combinations
from functools import lru_cache

def transversals(board):
    n=len(board)
    mask=(1<<n)-1
    def rec(i,remain,p):
        if i==n:
            yield tuple(p)
            return
        L,U=board[i]
        avail=remain&(((1<<U)-1)^((1<<(L-1))-1))
        while avail:
            bit=avail&-avail;avail^=bit
            yield from rec(i+1,remain^bit,p+[bit.bit_length()])
    yield from rec(0,mask,[])

def count_avoid(board,k):
    n=len(board)
    sq=[]
    for I in combinations(range(n),k):
        lo=max(board[i][0] for i in I); hi=min(board[i][1] for i in I)
        if hi-lo+1>=k:sq.append((I,lo,hi))
    a=b=t=0;live=set()
    for p in transversals(board):
        t+=1
        live.update((i+1,j) for i,j in enumerate(p))
        inc=dec=False
        for I,lo,hi in sq:
            q=[p[i] for i in I]
            if all(lo<=x<=hi for x in q):
                if all(q[j]<q[j+1] for j in range(k-1)):inc=True
                if all(q[j]>q[j+1] for j in range(k-1)):dec=True
            if inc and dec:break
        a+=not inc;b+=not dec
    allcells={(i+1,j) for i,(L,U) in enumerate(board) for j in range(L,U+1)}
    return a,b,t,live==allcells

def pure(k,L,M):
    return [(1,L)]*(L-1)+[(L-1,L+1)]+[(L,L+M-1)]*(M-1)
def mixed(k,a,b):
    n=a+b+2
    return [(1,a+1)]*a+[(a,a+b+1),(a+1,a+b+1)]+[(a+2,a+b+1)]*(b-2)+[(a+2,n)]*2
def strict(k,m):
    n=k+1+m
    return [(1,k)]+[(1,k+1)]*(k-1)+[(2,k+2)]+[(k+1,n)]*m
@lru_cache(None)
def A(m,k):
    x,y,*_=count_avoid([(1,m)]*m,k)
    assert x==y
    return x
for k,L,M in [(3,4,4),(3,4,5),(4,5,5)]:
    a,b,t,live=count_avoid(pure(k,L,M),k);assert a==b and live and 0<a<t
    print('pure',k,L,M,'avoid',a,b,'total',t)
for k,a0,b0 in [(3,3,3),(3,3,4),(4,4,4)]:
    a,b,t,live=count_avoid(mixed(k,a0,b0),k);assert a==b and live and 0<a<t
    print('mixed',k,a0,b0,'avoid',a,b,'total',t)
for k,m in [(3,i) for i in range(1,6)]+[(4,i) for i in range(1,5)]+[(5,i) for i in range(1,4)]:
    a,b,t,live=count_avoid(strict(k,m),k);assert a-b==A(m,k)>0 and live and 0<b<a<=t
    print('strict',k,m,'avoid',a,b,'difference',a-b,'total',t)

def increasing_bounds(n,lower):
    def gen(i,last,a):
        if i==n:yield tuple(a);return
        lo,hi=(last,i+1) if lower else (max(last,i+1),n)
        for x in range(lo,hi+1):
            yield from gen(i+1,x,a+[x])
    yield from gen(0,1,[])
for n in range(4,7):
    k=n-1; total=unequal=0
    for L in increasing_bounds(n,True):
        for U in increasing_bounds(n,False):
            a,b,t,live=count_avoid(tuple(zip(L,U)),k)
            assert a>=b
            assert a-b==(1 if L==tuple([1]*(n-1)+[2]) and U==tuple([n-1]+[n]*(n-1)) else 0)
            total+=1;unequal+=a!=b
    print('all local boards',n,'count',total,'strict',unequal)
```
