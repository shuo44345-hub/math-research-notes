---
title: "Transitive-rank bounds for semi-primitive spaces at upper ranks eight and nine"
date: "2 January 2027"
---

## Abstract

Clément de Seguins Pazzis, Conjecture 6.1 of *Local linear dependence seen through duality II* (Linear Algebra and its Applications 462 (2014), 133–185), predicts that a semi-primitive matrix space of upper rank $r$ over a field with more than $r$ elements has transitive rank at most $\lfloor(r+1)^2/4\rfloor$. His earlier estimates already imply the assertion for $r\leq7$ and give bounds 21 and 27 at $r=8,9$ respectively. We verify the conjectured inequalities at both of the next ranks:

$$
r=8:\quad \operatorname{trk}S\leq20,\qquad
r=9:\quad \operatorname{trk}S\leq25.
$$

More generally, we improve the earlier bound for every $r\geq9$ to

$$
\operatorname{trk}S\leq4+\binom{r-2}{2}.
$$

The proof refines the reduction in the original paper by separating a class of column-property spaces whose source dimension exceeds their upper rank by at least two. We use its existing classification theorems and the Flanders–Atkinson identities, and prove the additional reduction explicitly, including the case of a lower block with a common kernel. This is a partial result on Conjecture 6.1, not a determination of the extremal transitive rank or a proof at all ranks.

## 1. The problem and earlier bounds

Let $\mathbb K$ be an arbitrary field and let $S$ be a linear subspace of $M_{m,n}(\mathbb K)$, acting from $\mathbb K^n$ to $\mathbb K^m$. The upper rank and the transitive rank, respectively, are

$$
\operatorname{urk}S=\max_{M\in S}\operatorname{rank}M,
\qquad
\operatorname{trk}S=\max_{x\in\mathbb K^n}\dim_{\mathbb K}Sx,
\qquad
Sx=\{Mx:M\in S\}.
$$

These are the two different quantities in Definition 1.1 of [1]. A space is reduced when its common kernel is zero and the sum of the images of all its matrices is its entire target. A reduced space of upper rank $r$ is semi-primitive when, for every hyperplane $H$ of its source, the operator space restricted to $H$ still has upper rank $r$. This is Definition 3.4 of [1], expressed in the equivalent matrix formulation: no invertible row and column changes make it possible to delete a column from the whole space and lower the upper rank. Primitivity imposes an additional condition concerning a target quotient, which is not assumed here.

Equivalent matrix spaces arise by applying a fixed invertible change of basis on each side. Both ranks and semi-primitivity are invariant under this operation. Write $\#\mathbb K$ for the cardinality of the field. We use exactly the strict field-size assumption in the original conjecture,

$$
\#\mathbb K>r:=\operatorname{urk}S.
$$

In particular the field need not be infinite and no restriction on its characteristic is made.

Under these assumptions Conjecture 6.1 of [1, p. 185] states that

$$
\operatorname{trk}S\leq
\left\lfloor\frac{(r+1)^2}{4}\right\rfloor.
$$

Proposition 6.3 and Theorems 6.4(b) and 6.6 of [1] give, respectively, the three bounds

$$
1+\binom r2,\qquad
3+\binom{r-1}{2},\qquad
6+\binom{r-2}{2}
$$

in their ranges of applicability. The bounds for small ranks and the rank-one classification (Remark 3.2 of [1]) already imply the conjecture for $r\leq7$. At $r=8$ the last bound is 21, just above the conjectured 20, and at $r=9$ it is 27 rather than the conjectured 25.

**Theorem 1.** Suppose that $S\subseteq M_{m,n}(\mathbb K)$ is semi-primitive, with $\#\mathbb K>r=\operatorname{urk}S$. Then

$$
\operatorname{trk}S\leq
\begin{cases}
20,&r=8,\\
4+\binom{r-2}{2},&r\geq9.
\end{cases}
$$

Consequently Conjecture 6.1 of [1] holds for all upper ranks through nine. The theorem gives upper bounds only; in particular this statement does not claim that any space of upper rank eight or nine attains the asserted bound.

We first recall the precise existing results used in the proof, then give a refinement for reduced spaces with the column property, and finally apply it to the original conjecture by following the cases of the proof of Theorem 6.6 in [1].

## 2. Definitions and existing tools for the reduction

An $(a,b)$-decomposed space is one in which the matrices have block form

$$
M=\begin{bmatrix}
*_{a\times b}&C(M)\\
B(M)&0
\end{bmatrix},
$$

where $B(M)$ has $b$ columns and $m-a$ rows. Its lower space is the image $B(S)$ of this block map. We use the column property in the sense of [1, Definitions 3.5 and 3.6]: in every such decomposition of any equivalent space, with $b>0$, the lower space is defective (its upper rank is strictly less than its number $b$ of columns). In particular the property is hereditary under extraction of lower spaces (Lemma 3.5 of [1]), and every semi-primitive space with more field elements than its upper rank has the property (Lemma 3.4).

It is convenient to note two elementary facts explicitly. Deleting the common kernel of a matrix space (by passing to the quotient of its source), and restricting the target to its essential range, preserves both ranks. These reductions also preserve the column property: any block decomposition of the reduced space extends to one of the original space, by appending zero columns in the right block and zero rows in the lower block. Thus the upper rank of the tested lower block is unchanged. This also follows from the quotient formulation of the column property in [1, Section 3.4].

Further, in an $(a,b)$-decomposition, evaluation at any vector gives, after projection away from the first $a$ target coordinates, exactly the evaluation of the lower space at the first $b$ source coordinates. Therefore

$$
\operatorname{trk}S\leq a+\operatorname{trk}B(S).
\tag{1}
$$

This is Lemma 6.1 of [1]. It is an estimate for evaluation dimensions, not a bound that requires the lower space to consist of semi-primitive matrices.

A space is called $r$-reduced when its upper rank is $r$ and it contains the matrix $J_r=\operatorname{diag}(I_r,0)$ of size $m$ by $n$. As soon as $r>0$, any space of upper rank $r$ is equivalent to an $r$-reduced one by choosing bases for a matrix of rank $r$. In such bases [1, Lemma 2.2] yields the block form

$$
M=\begin{bmatrix}
A(M)&C(M)\\
B(M)&0
\end{bmatrix},
\qquad A(M)\in M_r(\mathbb K),
\tag{2}
$$

and the Flanders–Atkinson identities

$$
B(M)A(M)^jC(M)=0\qquad(j\geq0).
\tag{3}
$$

These identities are also valid for the generic matrix over the fraction field of a polynomial ring in the coordinates of an element of $S$. Indeed, by the generic-rank lemma [1, Lemma 2.1], the upper rank of the scalar extension to that field remains $r$ because $\#\mathbb K>r$. Applying the Flanders–Atkinson lemma there gives (3) for the generic blocks. We will use only $j=0,1,2$.

We record the following results from [1]. They are used as established theorems, not reproved or claimed as new here.

1. **Rank-one evaluation reduction (Lemma 3.6).** If a reduced column-property space $T$ of upper rank $s$ has a vector $x$ with $\dim Tx=1$, and $\#\mathbb K>s$ and its target dimension is at least two, then in suitable bases it has form
   $$
   \begin{bmatrix}
   *_{1\times q}&*_{1\times(n-q)}\\
   H(M)&0
   \end{bmatrix},
   $$
   where $H(T)$ is reduced, has the column property, and has upper rank $s-1$, with $s\leq q\leq n-1$.
2. **Rank reduction (Proposition 5.1(c)).** If an $r$-reduced semi-primitive space has $n=r+1$, and for the last source vector $e_n$ the evaluation dimension is at least two, and $\operatorname{rank}[C\ AC]=1$ for the generic blocks in (2), then the space is of the alternating kind.
3. **Second classification theorem (Theorem 5.13).** If a reduced column-property space $T$ of upper rank $s\geq2$ has target dimension $m>3+\binom{s-1}{2}$ and $\#\mathbb K>s$, then one of three cases occurs:
   (i) it is of the alternating kind and has exactly $s+1$ source columns;
   (ii) it has a one-row decomposition with lower block of the alternating kind, of upper rank $s-1$ and on $s$ source columns;
   (iii) it has $s+1$ columns and is equivalent to a space of the form $[H(M)\ *]$, where $H(T)$ is of the alternating kind, of upper rank $s-1$, on $s$ columns. In particular, in case (iii) deleting the final column lowers upper rank. The classification does not assert that cases (i)–(iii) are disjoint.
4. **Transitive-rank estimates.** Proposition 6.3 bounds the transitive rank of any reduced column-property space of upper rank $u$ by $1+\binom u2$ if $\#\mathbb K>u$. Theorem 6.4(a) improves this to $\binom u2$ for $u\geq4$.

A space of the alternating kind is represented by the maps $y\mapsto\varphi(x,y)$ obtained from a fully regular alternating bilinear map $\varphi:U\times U\to V$. Here fully regular means that the linear span of the values is $V$ and neither argument has a nonzero common kernel. As $\varphi(x,y)=-\varphi(y,x)$ (also in characteristic two with the alternating convention), the transitive rank equals the upper rank. This is the observation at the start of Section 6 of [1]. In particular cases (i) and (ii) of the second classification theorem both give $\operatorname{trk}T\leq s$, using (1) for case (ii).

## 3. A generic-block observation

The proof of Theorem 6.6 in [1] analyzes the lower block of an $r$-reduced space after first removing possible one-dimensional evaluations. We extract the relevant part of that analysis here. This permits reuse of the same argument in a space which has the column property but need not be semi-primitive. Our second use will be precisely for such a lower space.

**Lemma 2.** Let $T\subseteq M_{m,n}(\mathbb K)$ be reduced, have the column property, and have upper rank $a\geq3$ with $\#\mathbb K>a$. Suppose that $\dim Tx\geq2$ for every nonzero vector $x$. Choose an $a$-reduced representation (2). Then $n>a$, the lower block $B(T)$ has upper rank at most $a-1$, and the following assertions hold.

* If $\operatorname{urk}B(T)=a-1$, then $n=a+1$ and the generic upper-right blocks satisfy $\operatorname{rank}[C\ AC]=1$.
* If $\operatorname{urk}B(T)=a-2$ and $B(T)$ is not reduced, the same conclusions hold.

As a result, when either situation holds and $T$ is semi-primitive it is of the alternating kind. When $n\geq a+2$, neither situation can hold.

**Proof.** The column property for a reduced space forces defectiveness, hence $n>a$. The zero lower-right block in (2) and reducedness show that $C(T)$ has no common kernel on its $n-a$ dimensional source. In particular $C(T)\ne0$. Also, since the original target is the span of the images of $T$, projection onto its last $m-a$ coordinates shows that the essential range of $B(T)$ is all of $\mathbb K^{m-a}$.

Use a generic matrix $\left[\begin{smallmatrix}A&C\\ B&0\end{smallmatrix}\right]$ of $T$, with all the block matrices now regarded over the fraction field of the parameter polynomial ring. For the linear blocks, their generic ranks equal their upper ranks by [1, Lemma 2.1]. From (3) one obtains

$$
\begin{bmatrix}B\\ BA\end{bmatrix}
\begin{bmatrix}C&AC\end{bmatrix}=0.
\tag{4}
$$

Thus

$$
\operatorname{rank}\begin{bmatrix}B\\ BA\end{bmatrix}
+\operatorname{rank}[C\ AC]\leq a,
\tag{5}
$$

whereas the second rank is at least one. In particular $\operatorname{urk}B(T)\leq a-1$.

We first show that if $\operatorname{rank}[C\ AC]=1$, then $n=a+1$. In that case $C(T)$ has upper rank one. Recall the elementary rank-one-space dichotomy: a nonzero linear space of matrices of upper rank one has either a common image line or a common kernel hyperplane. Indeed, write a nonzero element as $u\ell$ (the product of a nonzero vector and a nonzero linear functional). Any other nonzero element $vf$ must have either $v$ parallel to $u$ or $f$ parallel to $\ell$, since otherwise the sum has rank two. If both types of nonparallel factors occur, summing the two respective elements again has rank two. Hence all elements have one of the asserted two properties.

Applied to $C(T)$, the common image line option would force $\dim Tx\leq1$ for every vector in the nonzero last-coordinate source subspace, contrary to the hypothesis. The common kernel hyperplane option, together with the trivial common kernel of $C(T)$, means that $n-a=1$. In this case $\dim Te_n\geq2$ as required by Proposition 5.1(c) of [1]. This proves the claimed implications of the rank-one condition, including the alternating-kind conclusion for semi-primitive $T$.

If $\operatorname{urk}B(T)=a-1$, (5) forces that condition. It remains to handle the case of upper rank $a-2$ and nonreduced $B(T)$.

Because $B(T)$ has full essential range as seen above, its failure of reducedness means it has nonzero common kernel. Choose bases in the first $a$ source and target coordinates, changing the latter inversely so that $J_a$ remains fixed, to write $B=[R\ 0]$, where $R(T)$ is reduced after removal of the common kernel. This reduced space has the column property by inheritance, so must itself be defective. If its width is $d$, then

$$
a-2=\operatorname{urk}R(T)<d\leq a-1,
$$

and therefore $d=a-1$. Exactly one common zero column has been removed and the generic $R$ has a one-dimensional kernel in the fraction field.

Suppose that $\operatorname{rank}[C\ AC]\ne1$, as otherwise we have already finished. By (5) the rank of $\left[\begin{smallmatrix}B\\ BA\end{smallmatrix}\right]$ is exactly $a-2$, equal to that of $B$. In particular all its rows belong to the row space of $B$, and its last column is zero.

Partition the generic top blocks further as

$$
A=\begin{bmatrix}A_0&c_0\\ *&*\end{bmatrix},
\qquad
C=\begin{bmatrix}c_1&\cdots&c_{n-a}\\ *&\cdots&*\end{bmatrix},
$$

where each $c_i$ has $a-1$ entries which are homogeneous linear forms in the parameters. The vanishing of the last column of $BA$ gives $Rc_0=0$. The identity $BC=0$ gives $Rc_i=0$ for all $i\geq1$. Also $c_0\ne0$: if it vanished identically, the image of $e_a$ under all matrices of $T$ would be in the line spanned by the $a$-th target coordinate vector, since the last column of $B$ is zero. This would contradict the evaluation hypothesis.

The direction of $c_0$ is not constant over the fraction field. Otherwise a nonzero constant vector in $\mathbb K^{a-1}$ would lie in the generic kernel of $R$, hence in the common kernel of its coefficient matrices, contrary to reducedness of $R(T)$. Since the generic kernel of $R$ is one-dimensional, every $c_i$ is collinear with $c_0$ over the fraction field. Lemma 5.2 of [1] now implies that $c_i=\lambda_i c_0$ for some constant $\lambda_i\in\mathbb K$: both vectors have homogeneous linear entries. One may also see this step directly by choosing two entries of $c_0$ which are independent linear forms. They are relatively prime, so a rational multiplier taking both to linear polynomials must be a homogeneous polynomial of degree zero. This works over every characteristic.

Comparing coefficients gives the same constant proportionality for the blocks of every actual matrix of $T$. For any $i$ from one to $n-a$, the nonzero vector $e_{a+i}-\lambda_i e_a$ then has its entire evaluation image in the line of the $a$-th target coordinate. The lower-right block and the last column of $B$ vanish, and the other first $a-1$ coordinates cancel. This contradicts the evaluation hypothesis. Thus the case with $\operatorname{rank}[C\ AC]\ne1$ cannot occur, proving the second assertion. $\square$

This proof is a direct refinement of the nonreduced lower-block argument in [1, proofs of Theorems 5.13 and 6.6]. The important point is that it uses the exact upper rank $a-2$ and the inherited column property to force the reduced width $a-1$; no additional large-target assumption and no semi-primitivity of the extracted lower block are needed.

## 4. Reduced column-property spaces with two or more excess columns

We call a space with upper rank $s$ and source dimension at least $s+2$ a space with at least two excess columns. This is a convenient description of the hypothesis below, not a new form of primitivity.

**Lemma 3.** Let $T\subseteq M_{m,n}(\mathbb K)$ be reduced and have the column property. Suppose $s=\operatorname{urk}T\geq6$, $n\geq s+2$, and $\#\mathbb K>s$. Then

$$
\operatorname{trk}T\leq
\begin{cases}
12,&s=6,\\
1+\binom{s-1}{2},&s\geq7.
\end{cases}
\tag{6}
$$

**Proof.** We first consider a vector $x$ with $\dim Tx=1$, if one exists. The target has dimension at least $s\geq6$, so all hypotheses of the rank-one evaluation reduction from Section 2 hold. Its lower space $H(T)$ is reduced, has the column property and upper rank $s-1\geq5$. By Theorem 6.4(a) of [1],

$$
\operatorname{trk}H(T)\leq\binom{s-1}{2}.
$$

The one-row decomposition estimate (1) gives $\operatorname{trk}T\leq1+\binom{s-1}{2}$ in this case.

Assume now that there is no vector with one-dimensional evaluation image. Since $T$ is reduced, every nonzero vector has evaluation dimension at least two. Choose an $s$-reduced decomposition (2), writing $B(T)$ for its lower space. It has inherited the column property. By Lemma 2 and $n\geq s+2$,

$$
\operatorname{urk}B(T)\leq s-2,
$$

and if equality holds then $B(T)$ must be reduced.

If $\operatorname{urk}B(T)\leq s-3$, apply Proposition 6.3 of [1] after reduction of the lower space, obtaining

$$
\operatorname{trk}B(T)\leq1+\binom{s-3}{2}.
$$

The reduction preserves both ranks and the column property as explained in Section 2. When the lower space is zero its transitive rank is zero and the displayed bound remains true. All lower ranks use the inherited strict field-size hypothesis.

It remains to consider the reduced $B(T)$ of upper rank $u=s-2\geq4$. Its source dimension is precisely $s=u+2$. If its target dimension is at most $3+\binom{s-3}{2}$, that number bounds its transitive rank. Otherwise the second classification theorem applies, since its threshold at rank $u$ is $3+\binom{u-1}{2}=3+\binom{s-3}{2}$. The alternatives (i) and (iii) in that theorem require exactly $u+1$ source columns: this is impossible because here the space is reduced and its width is $u+2$, and equivalence preserves width. Therefore case (ii) holds. By (1) and the equality of the two ranks for the alternating-kind lower space in that case,

$$
\operatorname{trk}B(T)\leq 1+(u-1)=u=s-2.
$$

For $s\geq6$ this again is no greater than $3+\binom{s-3}{2}$. We have proved, uniformly in the no-one-dimensional-evaluation case, that $\operatorname{trk}B(T)\leq3+\binom{s-3}{2}$. Applying (1) with top row count $s$ gives

$$
\operatorname{trk}T\leq s+3+\binom{s-3}{2}.
$$

Combining both cases, the maximum bound is

$$
\max\left\{1+\binom{s-1}{2},\
s+3+\binom{s-3}{2}\right\}.
$$

The second expression minus the first is $7-s$. At $s=6$ the maximum is 12. For all $s\geq7$ it is $1+\binom{s-1}{2}$. This gives (6). $\square$

Notice that Lemma 3 addresses column-property spaces, including ones which need not be semi-primitive. The distinction is necessary because taking a lower block in the original problem preserves the column property but is not known in general to preserve semi-primitivity. The extra two-column hypothesis will occur at exactly the rank-$r-2$ lower block that limited the previous bound.

## 5. Proof of Theorem 1

Let $r=\operatorname{urk}S\geq8$. The reduced semi-primitive space $S$ is defective and has the column property by [1, Remark 3.1 and Lemma 3.4]. First we give the estimate

$$
D(r):=4+\binom{r-2}{2}
$$

in all cases except one, handling the remaining one by Lemma 3.

### 5.1. A one-dimensional evaluation image

Suppose there exists $x$ with $\dim Sx=1$. The rank-one evaluation reduction yields a reduced column-property lower space $H(S)$ with upper rank $r-1$ and width $q$ for some $q\geq r$. If the target dimension of $H(S)$ is at most $3+\binom{r-2}{2}$, the bound (1) gives

$$
\operatorname{trk}S\leq 1+3+\binom{r-2}{2}=D(r).
$$

Otherwise the second classification theorem applies to $H(S)$ with upper rank $r-1$ and threshold $3+\binom{r-2}{2}$. In its cases (i) and (ii) we have $\operatorname{trk}H(S)\leq r-1$ and hence $\operatorname{trk}S\leq r\leq D(r)$.

Case (iii) for $H(S)$ cannot occur. In detail, it would give a hyperplane of its $q$-dimensional source on which every operator in $H(S)$ has rank at most $r-2$. Inside the source of $S$, adjoin to this hyperplane all the last $n-q$ coordinates of the rank-one evaluation decomposition, on which the lower block vanishes. This is a hyperplane of the source of $S$. Each restricted operator of $S$ has rank at most one (the top row) plus $r-2$ (the lower block), so the upper rank on that hyperplane is at most $r-1$. This contradicts the semi-primitivity of $S$.

All of these steps reproduce or sharpen the numerical estimates in the corresponding first case of [1, proof of Theorem 6.6]; no new structural theorem is asserted in this branch.

### 5.2. No one-dimensional evaluation image

Assume next that all nonzero vectors have evaluation dimension at least two, as follows from the alternative and reducedness. Choose an $r$-reduced representation (2). We have $\operatorname{urk}B(S)\leq r-1$ by Lemma 2. If its rank is $r-1$, that lemma and semi-primitivity give an alternating-kind space, so $\operatorname{trk}S=r\leq D(r)$.

If $\operatorname{urk}B(S)\leq r-3$, use the reduced lower space, Proposition 6.3 of [1] and (1):

$$
\operatorname{trk}S
\leq r+1+\binom{r-3}{2}
=4+\binom{r-2}{2}=D(r).
$$

This also holds if the lower block is zero. The equality is an elementary binomial identity.

The only other upper rank for the lower space is $r-2$. If it is not reduced, the second part of Lemma 2 proves that $S$ is of the alternating kind, so again the transitive rank is $r$. This includes the common-kernel lower-block subcase of the original Theorem 6.6 without any unproved threshold assumption.

Finally suppose the lower space $B(S)$ is reduced and has upper rank $r-2$. It has $r$ source columns, inherits the column property, and satisfies $\#\mathbb K>r>r-2$. Thus it satisfies every hypothesis of Lemma 3 with $s=r-2\geq6$ and precisely two excess columns.

If $r=8$, (6) and (1) give

$$
\operatorname{trk}S\leq 8+12=20.
$$

The earlier branches gave $D(8)=19$, so the desired 20 holds uniformly. If $r\geq9$, (6) gives

$$
\operatorname{trk}S
\leq r+1+\binom{r-3}{2}
=D(r).
$$

This covers every case and proves Theorem 1. $\square$

For clarity, the first new ranks compare as follows. The column labeled conjecture records the requested upper bound, not an asserted exact extremal value.

| Upper rank $r$ | Bound of [1, Theorem 6.6] | Bound here | Conjecture 6.1 |
|---:|---:|---:|---:|
| 8 | 21 | 20 | 20 |
| 9 | 27 | 25 | 25 |
| 10 | 34 | 32 | 30 |
| 11 | 42 | 40 | 36 |
| 12 | 51 | 49 | 42 |

Thus the improvement holds for all fields under the original cardinality restriction, and in particular proves the asserted inequalities at the two smallest previously uncovered ranks. For $r\geq10$ we do not obtain the conjectured bound in general.

## 6. Earlier literature, scope, and illustrative checks

The matrix-space rank problem and the dual minimal locally linearly dependent operator-space problem studied in [1] have important precedents in work of Atkinson and Lloyd [2, 3], Meshulam and Šemrl [4], and Chebotar and Šemrl [5]. We explicitly use [1, Lemmas 2.1, 2.2, 3.4–3.6, 5.2, 6.1, Proposition 5.1, Theorem 5.13, Proposition 6.3 and Theorem 6.4(a)]. The rank-one-space dichotomy, the column property and the observation about spaces of the alternating kind are classical or already stated there. Our new part is the refinement for the reduced lower space with two excess columns (Lemma 3) and its application to improve the upper-rank-eight and upper-rank-nine cases and the general estimate; the surrounding structure of the original Theorem 6.6 proof is credited to de Seguins Pazzis.

We checked the journal version, the author's preprint, exact conjecture-number and transitive-rank searches, and later literature in the area of upper-rank matrix spaces. We did not identify a previous matching result for the wide-space reduction or for these improved bounds at ranks eight and nine. Other classification and dimension bounds for upper-rank matrix spaces, including the author's later work on large spaces of bounded rank [6], have different hypotheses or objectives. A bounded literature search is not a guarantee of absolute priority, and this note has not received external peer review.

We emphasize again that equality attainment in the improved upper bounds, a classification of extremal spaces, the stronger rank-four suggestion in Section 6.2 of [1], and the full Conjecture 6.1 for arbitrary $r$ are not claims of this note.

The accompanying exact Python verifier supplies elementary checks of the rank calculations and of all the numerical estimates for a range of parameters. In particular, it illustrates why source dimension, target dimension, upper rank and transitive rank must be distinguished. Over prime fields of admissible cardinality it constructs direct sums of exterior-product spaces, namely the spaces of operators

$$
(x,y)\longmapsto (u\wedge x,v\wedge y)
$$

with parameter vectors $u\in\mathbb K^{a+1}$ and $v\in\mathbb K^{b+1}$. These are familiar examples based on alternating spaces. Their upper rank is $a+b$, their source dimension is $a+b+2$, their target dimension is $\binom{a+1}{2}+\binom{b+1}{2}$, and their transitive rank is $a+b$. Indeed a nonzero exterior-product parameter has a one-dimensional kernel and rank equal to the ambient input dimension minus one. The same fact holds for evaluation at a fixed nonzero input. Both images and kernels split over the two independent blocks. The essential image spans the full exterior-square target, and the common kernel is zero. The kernels of rank-maximal operators together span the source, which implies that any hyperplane restriction preserves the upper rank: a rank-maximal operator with a kernel vector outside that hyperplane has the same image on the hyperplane. The code checks explicit spanning witnesses and sample evaluations by exact modular elimination. These examples do not attain the new transitive-rank bounds and are not proposed as extremizers.

Run the standalone verifier using Python 3 without the optimization flag. The code uses only its standard library, no network access or input files. Its examples and finite arithmetic checks are illustrative; the proof for all admissible fields and ranks is Sections 3–5.

```python
"""Exact illustrative checks for the semi-primitive transitive-rank bounds.

The theorem is proved in the note, using structural results from the cited
paper. These computations check the elementary rank examples and arithmetic;
they do not enumerate matrix spaces or substitute for the proof.
"""
from itertools import combinations, product


def choose2(n):
    assert n >= 0
    return n * (n - 1) // 2


def rank(rows, p):
    """Row rank over the prime field F_p."""
    if not rows:
        return 0
    a = [[x % p for x in row] for row in rows]
    m, n = len(a), len(a[0])
    h = 0
    for j in range(n):
        i = next((i for i in range(h, m) if a[i][j]), None)
        if i is None:
            continue
        a[h], a[i] = a[i], a[h]
        inv = pow(a[h][j], -1, p)
        a[h] = [inv * x % p for x in a[h]]
        for i in range(h + 1, m):
            t = a[i][j]
            if t:
                a[i] = [(x - t * y) % p for x, y in zip(a[i], a[h])]
        h += 1
        if h == m:
            break
    return h


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def wedge_matrix(z):
    """Matrix of x -> z wedge x in the standard exterior-square bases."""
    n = len(z)
    return [[z[i] * (j == k) - z[k] * (j == i) for j in range(n)]
            for i, k in combinations(range(n), 2)]


def matvec(M, x, p):
    return [sum(a * b for a, b in zip(row, x)) % p for row in M]


def transpose(M):
    return list(zip(*M))


def block_diag(A, B):
    return [row + [0] * len(B[0]) for row in A] + [
        [0] * len(A[0]) + row for row in B
    ]


def direct_sum_example(a, b, p):
    """Two fully regular exterior-product blocks of ranks a,b."""
    d, e = a + 1, b + 1
    n, m = d + e, choose2(d) + choose2(e)
    r = a + b
    assert p > r
    Z = []
    # Explicit rank-r operators: the kernels include every coordinate
    # vector in the corresponding block, and together span the domain.
    for i, j in product(range(d), range(e)):
        u, v = unit(d, i), unit(e, j)
        M = block_diag(wedge_matrix(u), wedge_matrix(v))
        assert len(M) == m and len(M[0]) == n
        assert rank(M, p) == r
        x, y = u + (0,) * e, (0,) * d + v
        assert matvec(M, x, p) == [0] * m
        assert matvec(M, y, p) == [0] * m
        Z.extend((x, y))
    assert rank(Z, p) == n  # spanning kernel witnesses

    # The span of all images is the target; all blocks' columns are
    # included below. Check also that their common kernel is trivial.
    basis = [
        block_diag(wedge_matrix(unit(d, i)), wedge_matrix((0,) * e))
        for i in range(d)
    ] + [
        block_diag(wedge_matrix((0,) * d), wedge_matrix(unit(e, j)))
        for j in range(e)
    ]
    assert rank([col for M in basis for col in transpose(M)], p) == m
    assert rank([row for M in basis for row in M], p) == n
    # For every fixed x with both blocks nonzero the evaluation image
    # has dimension r by the same exterior-product rank identity.
    # Check exact examples for coordinate vectors and more general x.
    samples = [
        unit(d, i) + unit(e, j) for i, j in product(range(d), range(e))
    ]
    samples += [
        (1,) * d + (1,) * e,
        tuple((i * i + 1) % p for i in range(n)),
        (0,) * n,
        unit(n, 0),
    ]
    for x in samples:
        k = rank([matvec(M, x, p) for M in basis], p)
        expected = (a if any(x[:d]) else 0) + (b if any(x[d:]) else 0)
        assert k == expected
    return n, m, r, len(samples)


for s in range(6, 1001):
    low = 1 + choose2(s - 1)
    high = s + 3 + choose2(s - 3)
    assert high - low == 7 - s
    assert max(low, high) == (12 if s == 6 else low)
    assert s - 2 <= 3 + choose2(s - 3)
    assert 1 + choose2(s - 3) <= 3 + choose2(s - 3)

for r in range(8, 1003):
    old = 6 + choose2(r - 2)
    ordinary = 4 + choose2(r - 2)
    assert r + 1 + choose2(r - 3) == ordinary
    assert r <= ordinary
    s = r - 2
    wide = max(1 + choose2(s - 1), s + 3 + choose2(s - 3))
    bound = max(ordinary, r + wide)
    assert bound == (20 if r == 8 else ordinary)
    assert old - bound == (1 if r == 8 else 2)
    if r in (8, 9):
        assert bound == (r + 1) ** 2 // 4

print("Wide-space bound arithmetic: 995 ranks")
print("Main bound arithmetic: 995 ranks")
for a, b, p in [(3, 3, 11), (3, 4, 11), (4, 4, 11), (4, 5, 11),
                (5, 5, 13)]:
    n, m, r, samples = direct_sum_example(a, b, p)
    print("F_%d exterior blocks: rank %d, width %d, target %d, "
          "%d exact evaluations; reduced/kernel-span PASS"
          % (p, r, n, m, samples))
print("Conjectured inequalities verified by the proof at ranks 8 and 9.")
print("All exact illustrative checks passed.")
```

## References

[1] C. de Seguins Pazzis, *Local linear dependence seen through duality II*, Linear Algebra and its Applications 462 (2014), 133–185. DOI: <https://doi.org/10.1016/j.laa.2014.08.013>. Author preprint: <https://arxiv.org/abs/1306.5722v2>. In particular Definitions 1.1, 3.4–3.6; Lemmas 2.1–2.3, 3.4–3.6, 5.2 and 6.1; Proposition 5.1; Theorem 5.13; Proposition 6.3; Theorems 6.4 and 6.6; and Conjecture 6.1, printed p. 185. Numbering of the results agrees between the preprint and the published version.

[2] M. D. Atkinson and S. Lloyd, *Primitive spaces of matrices of bounded rank*, Journal of the Australian Mathematical Society, Series A 30 (1981), 473–482.

[3] M. D. Atkinson, *Primitive spaces of matrices of bounded rank II*, Journal of the Australian Mathematical Society, Series A 34 (1983), 306–315.

[4] R. Meshulam and P. Šemrl, *Locally linearly dependent operators and reflexivity of operator spaces*, Linear Algebra and its Applications 383 (2004), 143–150.

[5] M. Chebotar and P. Šemrl, *Minimal locally linearly dependent spaces of operators*, Linear Algebra and its Applications 429 (2008), 887–900.

[6] C. de Seguins Pazzis, *Large spaces of bounded rank matrices revisited*, Linear Algebra and its Applications 504 (2016), 124–189. Preprint: <https://arxiv.org/abs/1507.05375>.
