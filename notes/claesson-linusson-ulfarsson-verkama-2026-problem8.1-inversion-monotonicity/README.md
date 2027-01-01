# An inversion-preserving injection for permutations avoiding 1324 and 1342

**AI-assisted research note.** We answer Problem 8.1 of Claesson, Linusson,
Ulfarsson and Verkama [2] by taking the additional pattern to be \(1342\).
This is a result about a two-pattern avoidance class, not a proof of the
inversion-monotonicity conjecture for the unrestricted class avoiding \(1324\).
The note has had two independent internal AI mathematical reviews, not
external peer review. We do not claim absolute priority.

## 1. Statement and context

A permutation \(\pi\) of \([n]=\{1,\ldots,n\}\) **contains** a pattern \(p\)
if a subsequence of its entries, read in position order, has the relative
order specified by \(p\). Otherwise \(\pi\) **avoids** \(p\). Write
\(\operatorname{Av}_n(B)\) for the permutations of \([n]\) that avoid every
pattern in a collection \(B\); the empty permutation is allowed when
\(n=0\). Its inversion number is
\[
\operatorname{inv}(\pi)
=\bigl|\{(i,j):1\le i<j\le n,\ \pi_i>\pi_j\}\bigr|.
\]
Write \(\operatorname{av}_n^k(B)\) for the number of members with exactly
\(k\) inversions, for any nonnegative integer \(k\).

Claesson, Jelínek and Steingrímsson [1, Conjecture 13] conjectured that
\(\operatorname{av}_n^k(1324)\) is weakly increasing with \(n\) for every
fixed \(k\). Their Conjecture 20 asks the analogous question for every
nonidentity single pattern. Linusson and Verkama [3] proved the original
\(1324\) inequality when \(k\le 2n-7\). Meng [4] subsequently established
the larger range \(k\le 2n+6\) and certain growing ranges, still for the
single pattern \(1324\) and not for an additional avoided pattern.

Claesson, Linusson, Ulfarsson and Verkama [2, Section 8, Problem 8.1] ask
for a pair \(\{1324,p\}\) with \(p\in S_4\) that is inversion monotone.
Their Table 1 distinguishes three negative symmetry representatives,
four proved half-monotone representatives, and five other open ones.
Their already established inversion-monotone subclasses
\(\operatorname{Av}(1324,231)\) and
\(\operatorname{Av}(1324,2314,3214,4213)\) do not supply a single additional
pattern of length four. In Section 7.2 they prove half-monotonicity of
\(\operatorname{Av}(1324,1342)\) and obtain an exact expression for the
first length difference in the region \(n\ge (k+7)/2\); those results
are prior work. The ordinary enumeration of the class by large Schröder numbers is
old (West [7, Theorem 5.2], as identified in Stanley's solution notes
[8, PDF p. 19]). Its known limit sequence is also not new here.

**Theorem 1.** For every pair of nonnegative integers \(n,k\),
\[
\boxed{
\operatorname{av}_n^k(1324,1342)
\le
\operatorname{av}_{n+1}^k(1324,1342).
}
\tag{1}
\]
More precisely, there is an explicit injection from
\(\operatorname{Av}_n(1324,1342)\) into
\(\operatorname{Av}_{n+1}(1324,1342)\) preserving the number of inversions.

The proof constructs a weighted insertion code. Rather than attempt to
extend a permutation by adding one entry without changing the relative
order of the old entries, we transform the code and reconstruct the
permutation. Each code has a distinguished set of marked positions.
The other positions carry a weakly increasing sequence of nonnegative
integer weights. Adding one new unmarked position, and shifting those
weights so as to insert a zero, preserves their sum and respects every
code constraint.

## 2. The prepend rule

For a possibly empty permutation \(\sigma\), let
\[
\mathcal D=\operatorname{Av}(213,231),\qquad
\mathcal C=\operatorname{Av}(1324,1342).
\]
Here a class without a length subscript is the union over all lengths.
Notice that \(1324=1\oplus213\) and \(1342=1\oplus231\), where \(1\oplus q\)
means placing a new smallest element at the beginning of \(q\).

**Lemma 2.** A nonempty permutation belongs to \(\mathcal D\) if and
only if its first entry is either its minimum or its maximum and its
remaining entries, standardized, belong to \(\mathcal D\).

**Proof.** If its first entry is not an extreme value, there are
both a smaller and a larger entry after it. In their two possible
position orders they form, with the first entry, respectively \(213\)
or \(231\). If the first entry is a minimum or maximum it cannot
be the first (intermediate-valued) entry of either forbidden triple.
Every occurrence avoiding the first entry is in the tail. This proves
the assertion, including a singleton by the convention for the empty
permutation. \(\square\)

Fix \(\pi\in\mathcal C\) of length \(t\ge1\).
For \(0\le j\le t\), the **top \(j\) subpermutation** of \(\pi\)
is the subsequence consisting of its \(j\) largest values,
standardized to \([j]\); denote it by \(\operatorname{top}_j(\pi)\). In particular, the top 0 subpermutation is
empty. Define
\[
\tau(\pi)=\max\{j:\operatorname{top}_j(\pi)\in\mathcal D\},\qquad
d(\pi)=t-\tau(\pi).
\tag{2}
\]
The admissible \(j\)'s are an initial interval because \(\mathcal D\)
is hereditary under taking subpermutations. A singleton belongs to
\(\mathcal D\), so \(1\le\tau(\pi)\le t\) and
\(0\le d(\pi)\le t-1\).

For \(a\in\{0,\ldots,t\}\) define the **prepend** operation
\(P_a(\pi)\) as follows: increase each old entry at least \(a+1\) by
one, and put \(a+1\) at the beginning. Thus the new first entry has
exactly \(a\) smaller entries after it, and \(t-a\) larger entries
after it. All old relative orders are unchanged. In particular
\[
\operatorname{inv}(P_a(\pi))
=\operatorname{inv}(\pi)+a.
\tag{3}
\]

**Lemma 3 (weighted prepend rule).** For \(\pi\in\mathcal C\) of
length \(t\ge1\), \(P_a(\pi)\) belongs to \(\mathcal C\) if and only if
\[
d(\pi)\le a\le t.
\tag{4}
\]
For every admissible \(a\), its new state is
\[
d(P_a(\pi))=
\begin{cases}
d(\pi), & a=t,\\
a, & d(\pi)\le a<t.
\end{cases}
\tag{5}
\]

**Proof.** An occurrence of either forbidden pattern in the enlarged
permutation that was not already present in \(\pi\) must use its
new first entry. Both forbidden patterns start with their smallest
value. Consequently such an occurrence exists exactly when the
subsequence of old entries larger than the new entry contains
\(213\) or \(231\). Those larger entries form precisely the top
\(\ell=t-a\) subpermutation of \(\pi\). By (2) they avoid both patterns
exactly when \(\ell\le\tau(\pi)\), which is (4).

We check the update of \(\tau\). If \(a=t\), the new first entry is
the maximum. For every \(1\le j\le t+1\), the top \(j\)
subpermutation of the new permutation consists of this new maximum
followed by the old top \(j-1\) subpermutation. By Lemma 2 it belongs
to \(\mathcal D\) exactly when the old top \(j-1\) subpermutation does.
Thus \(\tau(P_t(\pi))=\tau(\pi)+1\) and its \(d\) remains unchanged.

Otherwise \(\ell=t-a\ge1\). The new top \(\ell+1\)
subpermutation consists of its new minimum followed by the old top
\(\ell\) subpermutation in \(\mathcal D\); it is in \(\mathcal D\)
by Lemma 2. If \(a=0\), this is the entire permutation and
\(\tau(P_a(\pi))=\ell+1=t+1\). If \(a>0\), the next larger top
subpermutation contains both a value smaller than the new first
entry and a value larger than it. Its new first entry is not an
extreme, so by Lemma 2 it is not in \(\mathcal D\). Heredity
then excludes all larger top subpermutations. In both cases
\(\tau(P_a(\pi))=\ell+1\), giving
\(d(P_a(\pi))=t+1-(\ell+1)=a\).
This completes both assertions. \(\square\)

## 3. The code and its injection

For \(n\ge1\) let \(\mathcal W_n\) be the following set of integer
words \(w=(a_1,\ldots,a_{n-1})\):
\[
0\le a_t\le t\qquad(1\le t\le n-1).
\tag{6}
\]
Call position \(t\) **marked** if \(a_t=t\).
The subsequence obtained by deleting all marked entries must be
weakly increasing. The empty word is the sole element of
\(\mathcal W_1\). Write \(\operatorname{wt}(w)=\sum_{t=1}^{n-1} a_t\),
with an empty sum equal to zero.

**Lemma 4.** There is a weight-preserving bijection
\[
\mathcal W_n\longleftrightarrow\operatorname{Av}_n(1324,1342)
\quad(n\ge1),
\qquad
\operatorname{wt}(w)=\operatorname{inv}(\pi).
\tag{7}
\]

**Proof.** Start with the singleton \(1\), of state \(d=0\).
At step \(t\), the current length is \(t\); apply \(P_{a_t}\).
The old state is initially zero, and by (5) thereafter equals the
most recent unmarked weight, or zero if none has occurred. A marked
step \(a_t=t\) is always valid and leaves the state unchanged;
an unmarked step is valid exactly when its weight is at least
the current state. Thus the admissible words are exactly (6)
with weakly increasing unmarked weights. In both directions
these conditions follow by induction from (4) and (5).

Conversely, any nonempty permutation of length \(n\) has a unique
prepend history from the singleton: delete its first entry and
standardize, repeatedly, until the singleton is left. The deleted
entry at length \(t+1\) determines \(a_t\) as its rank minus
one, which uniquely reverses the prepend operation. If the
permutation belongs to \(\mathcal C\), all the intermediate tails
belong to \(\mathcal C\) by heredity, so its history is admissible.
This proves bijectivity. Equation (3) proves preservation of the
weight. Equivalently, the code is the reverse of the usual
right-side inversion table, omitting its always-zero last entry.
\(\square\)

**Lemma 5.** For \(n\ge1\), there is an explicit weight-preserving
injection \(\mathcal W_n\longrightarrow\mathcal W_{n+1}\).

**Proof.** Fix \(w\in\mathcal W_n\) and keep its set \(M\subseteq
[n-1]\) of marked positions. List the unmarked positions as
\[
u_1<\cdots<u_r,\qquad
b_i=a_{u_i}\quad(1\le i\le r).
\]
These satisfy \(0\le b_1\le\cdots\le b_r\) and \(b_i<u_i\).
For the new word \(w'=(a'_1,\ldots,a'_n)\) keep every marked
position and its entry \(a'_t=t\) for \(t\in M\). Introduce
one more unmarked position, namely \(n\).
Let \(v_1<\cdots<v_{r+1}\) be the new unmarked positions.
Assign the new unmarked entries by
\[
(a'_{v_1},\ldots,a'_{v_{r+1}})
=(0,b_1,\ldots,b_r).
\tag{8}
\]
If \(r=0\), this assigns the single new unmarked position \(n\)
the value \(0\). Otherwise \(v_i=u_i\) for \(1\le i\le r\)
and \(v_{r+1}=n\). Therefore in every case the new leading
unmarked weight \(0\) is strictly less than its positive index,
and for every old weight \(b_i\) we have
\[
0\le b_i<u_i<v_{i+1}.
\]
The unmarked weights remain weakly increasing.
No new marked position is created, and every entry is within
the bounds (6) appropriate to \(\mathcal W_{n+1}\).
The marked weights have not changed, and the unmarked weights
have merely had a zero prepended, so the total weight is unchanged.

The construction is injective: from the output, the marked
positions are determined by the equalities \(a'_t=t\).
In the image the last position \(n\) is unmarked and the
unmarked weight list starts with zero. Remove this first zero
from the list, remove the last index \(n\) from the index set,
and assign the remaining unmarked weights in order to the
remaining unmarked positions. Retain the marked entries unchanged.
This is a left inverse on the image by the exact description (8).
This also covers the case \(n=1\), whose input is the empty word,
and the case of any all-marked input. \(\square\)

**Proof of Theorem 1.** When \(n=0\), send the empty permutation to
\(1\), which has the same inversion number zero. For \(n\ge1\), encode
the input permutation by Lemma 4, apply Lemma 5, and decode the
new word by Lemma 4. Each step has the stated inverse on its image
and preserves the inversion number; hence it gives an injection on
every fixed-inversion fibre, proving (1). Since \(1342\) is distinct
from \(1324\) and is in \(S_4\), this answers [2, Problem 8.1].
\(\square\)

## 4. Scope and verification

The new ingredient is the simple marked weighted code and the
zero-insertion map (8), proving the inequality at **all** \(n,k\) in
the specified pair class. The unweighted enumeration and refinements
by the first letter for this pair were previously known; see
Mansour and Shattuck [5, Theorem 2]. The same authors also determined
a joint refinement by first and second letters and the number of
descents in [6, Section 5.1, Theorem 11]. The latter weight is a
descent statistic, not the inversion number used in (3).
We do not assert novelty for the general generating-tree framework,
the ordinary Schröder enumeration, the existing first-letter or
descent refinements, or the half-monotonicity and limit sequences
of [2]. The principal CJS conjecture, other pairs not obtained from
this one by a routine inversion-preserving symmetry, and other open
questions of [2] are not resolved here.

The standard-library verifier accompanies the note. It compares
the code class with independently enumerated permutations avoiding
the two patterns for all lengths from zero through eight, checks
the exact inversion weights and all applications of the map at
these lengths (including the resulting length nine), checks
injectivity and the explicit left inverse, and rechecks the weighted
prepend admissibility and state update directly from permutations.
The finite regression checks are illustrations of the proved
identities, not a proof by finite search. The mathematical argument
above has no dependence on a computed cutoff. To reproduce the
log and LaTeX source:
 
```sh
python3 -B verify.py
pandoc -s --wrap=none -f markdown+tex_math_dollars+tex_math_single_backslash -t latex README.md
```


## References

[1] A. Claesson, V. Jelínek and E. Steingrímsson,
*Upper bounds for the Stanley-Wilf limit of 1324 and other layered patterns*,
Journal of Combinatorial Theory, Series A **119**(8) (2012), 1680–1691.
DOI: [10.1016/j.jcta.2012.05.006](https://doi.org/10.1016/j.jcta.2012.05.006).
See [arXiv:1111.5736v1](https://arxiv.org/pdf/1111.5736v1),
Conjectures 13 and 20.

[2] A. Claesson, S. Linusson, H. Ulfarsson and E. Verkama,
*Inversion monotonicity in subclasses of the 1324-avoiders*,
[arXiv:2604.01143v2](https://arxiv.org/html/2604.01143v2), 6 November 2026.
See Section 5.2, Table 1, Section 7.2 (half-monotonicity and exact
first difference for \(\{1324,1342\}\)), and Section 8, Problem 8.1.

[3] S. Linusson and E. Verkama, *Enumerating 1324-avoiders with few
inversions*, Electronic Journal of Combinatorics **32**(3) (2025),
P3.44. [arXiv:2408.15075](https://arxiv.org/abs/2408.15075).

[4] L. Meng, *Residual structure and growing inversion-monotonicity
regions for 1324-avoiding permutations*,
[arXiv:2609.06717v2](https://arxiv.org/abs/2609.06717v2), 9 September 2026.
The abstract states the proved ranges for the principal
single-pattern problem and the remaining open conjecture.

[5] T. Mansour and M. Shattuck, *On a conjecture of Lin and Kim
concerning a refinement of Schröder numbers*, Journal of Combinatorics
**14**(3) (2023), 305–338.
DOI: [10.4310/JOC.2023.v14.n3.a2](https://doi.org/10.4310/JOC.2023.v14.n3.a2).
See [arXiv:2104.04491v1](https://arxiv.org/pdf/2104.04491v1),
Theorem 2, for the first-letter distribution of the pair.

[6] T. Mansour and M. Shattuck, *Equivalence of the descents statistic
on some (4,4)-avoidance classes of permutations*, Journal of Difference
Equations and Applications **28**(5) (2022), 638–675.
DOI: [10.1080/10236198.2022.2062234](https://doi.org/10.1080/10236198.2022.2062234).
See [arXiv:2105.08242v1](https://arxiv.org/pdf/2105.08242v1),
Section 5.1, Theorem 11, for the first- and second-letter distributions
refined by descents.


[7] J. West, *Generating trees and the Catalan and Schröder numbers*,
Discrete Mathematics **146** (1995), 247–262.
DOI: [10.1016/0012-365X(94)00067-1](https://doi.org/10.1016/0012-365X(94)00067-1).
The pair's ordinary enumeration is attributed to Theorem 5.2 of this
paper in [8], which also credits Kremer's later generating-tree enumeration.
Our attribution here uses [8] rather than an independent reading of the
full text of [7].

[8] R. P. Stanley, *Solutions to Exercises on Catalan and Related Numbers*, [solution notes](https://math.mit.edu/~rstan/ec/catsol.pdf),
PDF p. 19 (printed p. 278, solution to exercise 39(l)), citing West [7, Theorem 5.2] for the
identification with \(\operatorname{Av}_n(1342,1324)\).
