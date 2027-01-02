---
title: "Quadratic thresholds for zero-sum arithmetic subsequences of two-valued sequences"
---

# Abstract

Caro, Hansberg and Montejano's Conjecture 5.6 (2019), restated by Sun as Conjecture 1.13 (2021), predicts a quadratic threshold for forcing a zero-sum $k$-term arithmetic progression in an integer sequence with values $-r,s$ and total sum zero, for fixed positive integers $r,s$ and lengths $k$ divisible by $r+s$. Sun established the quadratic upper bound and the lower bound of order $k^{1.475}$ in general, with a quadratic lower bound already known for some pairs. We obtain a quadratic lower bound for every pair and every sufficiently large admissible length. The construction modifies Sun's periodic-word method: the period is always $k+1$, with a slightly shorter negative interval, so that all complete-period progression sums avoid both possible individual values without the need for a good shift or estimates on prime gaps. The lower bound has leading coefficient $\min(r,s)/((r+s)(r+s+1))$. In conjunction with the known upper bound this proves the full quadratic-order conjecture.

# 1. The original threshold

Let $r,s,k$ be positive integers, $h=r+s$, and suppose $h\mid k$. For a function $f:[n]\to\{-r,s\}$, where $[n]=\{1,\ldots,n\}$, write $f(A)=\sum_{i\in A}f(i)$. An arithmetic progression of length $k$ consists of $k$ distinct integers $u,u+d,\ldots,u+(k-1)d$ with integer common difference $d\ge1$.

Define $M(r,s,k)$ as the least positive integer $N$ such that every $n\ge N$ and every such $f$ with $f([n])=0$ admit a $k$-term arithmetic progression $A\subseteq[n]$ with $f(A)=0$. The assertion in this definition is required at every length $n\ge N$, rather than just at length $N$.

Caro, Hansberg and Montejano [1, Problem 2 and Conjecture 5.6, pp. 27--28 of the arXiv version] conjectured the existence of positive constants depending on $r,s$ alone for which

$$
c_1(r,s)k^2\le M(r,s,k)\le c_2(r,s)k^2
\quad(h\mid k).
\tag{1}
$$

Sun [2, Problem 1.12, p. 3, and Conjecture 1.13, p. 4] restates the same problem, establishes the general upper bound

$$
M(r,s,k)\le \frac{rs}{h^2}k^2+O_{r,s}(k),
\tag{2}
$$

and proves a general superlinear lower bound of order $k^{1.475}$ [2, Theorem 1.15]. The upper bound follows from the results on consecutive $k$-blocks, since these are particular arithmetic progressions. The quadratic lower bound for $(r,s)=(1,1)$ is [2, Theorem 1.14]; the case $(1,2)$ is [2, Corollary 4.8].

**Theorem 1.** For arbitrary positive integers $r,s$, put $h=r+s$ and $u=\min(r,s)$. If $h\mid k$ and $k\ge h(h+2)$, then

$$
M(r,s,k)\ge
\bigl(u(k+1)+(h-u)(h+1)\bigr)
\left\lfloor\frac{k/h-1}{h+1}\right\rfloor+1.
\tag{3}
$$

In particular, along the positive multiples of $h$,

$$
\frac{u}{h(h+1)}k^2-O_{r,s}(k)
\le M(r,s,k)
\le \frac{rs}{h^2}k^2+O_{r,s}(k).
\tag{4}
$$

Consequently (1) holds for every pair $r,s$, settling Conjecture 5.6 of [1] and Conjecture 1.13 of [2]. The lower coefficient in (4) is not asserted to be optimal.

# 2. A periodic sequence avoiding all zero-sum progressions of length $k$

Since negating all terms exchanges the parameters $r$ and $s$ without changing the zero-sum conditions, we may assume $r\le s$. For the rest of the construction fix an arbitrary positive multiple $k$ of $h$, and set

$$
a=k+1,\qquad P=s(k/h-1),\qquad E=sa-hP=s(h+1).
\tag{5}
$$

In particular $P$ is a nonnegative integer, $P<a$ (because $s<h$), and $E>s$. Define an infinite periodic function $F:\mathbb Z\to\{-r,s\}$ by

$$
F(x)=
\begin{cases}
-r,&0\le x\bmod a<P,\\
s,&P\le x\bmod a<a,
\end{cases}
\tag{6}
$$

using the least nonnegative residue. Its sum over one period is $E$.

**Lemma 2.** Every $a$-term progression of integers with positive common difference has sum under $F$ outside the set $\{-r,s\}$.

**Proof.** Let the progression start at $v$ with difference $d\ge1$, and write $g=\gcd(d,a)$. The residues of its $a$ terms modulo $a$ run through the residues congruent to $v$ modulo $g$, each exactly $g$ times. Indeed, addition by $d$ modulo $a$ has order $a/g$ (divide both $a$ and $d$ by $g$), and there are exactly $a/g$ residues in the indicated congruence class. This is the elementary residue-counting fact used in [2, Proposition 3.1].

Let $z$ be the number of those distinct residues in $\{0,\ldots,P-1\}$. Since this is an interval of $P$ consecutive integers,

$$
z\le \left\lceil\frac P g\right\rceil
\quad\Longrightarrow\quad
gz\le P+g-1.
\tag{7}
$$

The sum $W$ of the progression is therefore

$$
W=sa-hgz,\qquad g\mid W,\qquad
W\equiv s\pmod h.
\tag{8}
$$

Here divisibility by $g$ uses $g\mid a$, and the congruence uses $a=k+1$ and $h\mid k$. As $0<s<h$, the congruence rules out $W=0$.

There are two cases. If $g\le s$, (7) gives

$$
W\ge sa-h(P+g-1)
=E-h(g-1)
\ge s+h>s.
\tag{9}
$$

If $g>s$, the nonzero multiple $W$ of $g$ satisfies

$$
|W|\ge g>s\ge r.
\tag{10}
$$

Thus in neither case can $W$ be $-r$ or $s$. This proves the lemma.

**Corollary 3.** The infinite sequence (6) has no zero-sum progression of length $k$.

**Proof.** If such a progression existed, append one further term with the same common difference. The resulting progression has length $k+1=a$, and its sum would be the value of the appended term, either $-r$ or $s$. This contradicts Lemma 2. The extension is performed in the infinite periodic sequence, so its index need not lie in any proposed finite restriction.

# 3. Enforcing total sum zero

Put

$$
T=\left\lfloor\frac P E\right\rfloor
=\left\lfloor\frac{k/h-1}{h+1}\right\rfloor,
\qquad
n=(ra+E)T.
\tag{11}
$$

Assume $k\ge h(h+2)$, so $T\ge1$ and $n>0$. Restrict $F$ to the indices $0,\ldots,n-1$. This consists of $rT$ complete periods followed by the first $ET$ terms of another period. Since $ET\le P<a$, every term of the remainder is $-r$. Its total sum together with the complete periods is

$$
rT E-r ET=0.
\tag{12}
$$

By Corollary 3 there is no zero-sum $k$-term arithmetic progression in this restriction. Translating the indices by one provides precisely a counterexample on $[n]$ to the threshold property. Thus $M(r,s,k)>n$: indeed, if $M(r,s,k)\le n$, its defining assertion at every length at least $M(r,s,k)$ would apply at this particular $n$. No monotonicity of the existence assertion at a single length is needed.

Substituting (5) into (11) and exchanging the parameters when $r>s$ gives (3). Since

$$
T=\frac{k}{h(h+1)}+O(1),\qquad
ra+E=rk+r+s(h+1),
$$

we have $n=rk^2/(h(h+1))+O_{r,s}(k)$, which establishes the lower bound of (4). Combining with (2) establishes (1) for all sufficiently large admissible $k$. There are only finitely many smaller positive multiples of $h$ for fixed $r,s$; their thresholds are finite by the known consecutive-block upper bounds (2) and the same block theorems at finite lengths. They are positive by definition. Decreasing $c_1$ and increasing $c_2$ if necessary makes (1) hold at these remaining lengths as well.

No coprimality assumption on $r,s$ was necessary for the construction. If $D=\gcd(r,s)$, scaling all values by $1/D$ preserves every zero-sum condition, so $M(r,s,k)=M(r/D,s/D,k)$ whenever the scaled threshold is defined. In particular the result also holds for all lengths divisible by $(r+s)/D$, the full set of lengths at which a sum of $k$ terms from $\{-r,s\}$ can be zero. The original conjectures only require lengths divisible by $r+s$. For the upper bound in the original range, the scaling and negation reductions preserve the leading coefficient $rs/h^2$; the normalized equal-parameter case uses the old $(1,1)$ block result.

# 4. Relation to the earlier construction and scope

The periodic construction, the complete-period residue count, extension of a progression by extra terms, and balance by a final partial period are all important ingredients of Sun's work [2, Proposition 3.1, Lemma 4.5 and Theorem 4.6]. They are not claimed as new. In that general construction the period is $k+\alpha$ and the negative interval has length $sk/h-1$, giving period sum $h+s\alpha$. Its sufficient condition is that the period be relatively prime to each possible sum of the appended $\alpha$ values (the good-shift condition of [2, Definitions 4.1--4.2]). The old proof divides the progression into complete residue cycles; the good shift rules out forbidden sums by divisibility. The resulting lower bound obtained with a prime period is the superlinear bound of [2, Theorem 1.15]. Later improvements in prime gaps alone would still be different from the fixed-period argument here.

Our modification uses a single appended term, but does not assert that $1$ is a good shift. The negative interval is shortened by $s-1$ compared with Sun's construction, so its period sum for $\alpha=1$ increases from $h+s$ to $s(h+1)$. The precise interval bound (7) handles all small gcds, even those dividing forbidden sums, and the nonzero residue modulo $h$ handles large gcds. This yields a period of exactly $k+1$ for every admissible length, eliminating the need to find a good shift.

For example, take $r=1$, $s=3$, $k=32$. Then $a=33$, $P=21$, $E=15$, $T=1$ and $n=48$. The length $48$ word has one full period of $21$ copies of $-1$ and $12$ copies of $3$, followed by $15$ copies of $-1$. It has total sum zero and avoids zero-sum progressions of length $32$. In this example $1$ is not a good shift in Sun's sense because $\gcd(33,3)=3$. More generally the proof works without any restriction on the factorization of $k+1$. The verifier independently checks this example as well as all modular starting positions and steps for a finite range, and directly checks the residue-class bounds and balanced finite restrictions. The proof, not the finite computation, establishes the unbounded claim.

The previously proved quadratic lower bound for $(1,1)$ has coefficient $1/6$ [2, Theorem 1.14], and the one for $(1,2)$ has coefficient $2/21$ [2, Corollary 4.8]. Theorem 1 is not needed to establish those cases and does not improve those coefficients. Sun also proves that the upper coefficient is attained asymptotically along infinitely many lengths when $(r,s)=(1,1)$ [2, Theorem 4.10] and discusses the same phenomenon for $r=1$ or $s=1$ [2, Problem 5.2]. We are not determining optimal constants, exact thresholds, or the existence of uniformly bounded good shifts under the old definition [2, Problem 5.3]. The result proved here is the complete quadratic-order assertion (1). Targeted searches of relevant academic titles and public claim metadata did not identify a previous general proof of this assertion or this exact fixed-period modification; this is a bounded priority check, not a claim of absolute originality.

# References

[1] Y. Caro, A. Hansberg and A. Montejano, Zero-sum subsequences in bounded-sum $\{-1,1\}$-sequences, *Journal of Combinatorial Theory, Series A* 161 (2019), 387--419. DOI [10.1016/j.jcta.2018.09.001](https://doi.org/10.1016/j.jcta.2018.09.001). [arXiv:1612.06523v1](https://arxiv.org/abs/1612.06523v1).

[2] A. Sun, Zero-sum subsequences in bounded-sum $\{-r,s\}$-sequences, *Journal of Combinatorial Theory, Series A* 179 (2021), 105385. DOI [10.1016/j.jcta.2020.105385](https://doi.org/10.1016/j.jcta.2020.105385). [arXiv:1907.06623v3](https://arxiv.org/abs/1907.06623v3); theorem and page numbering above refers to this version.
