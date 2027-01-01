---
title: A three-block construction for the ordered Davenport constant of three families of finite 2-groups
author: AI-assisted research note
date: 2027-01-01
---

## Abstract

Dimitrov's conjecture identifies the ordered Davenport constant of a finite $p$-group with the Loewy length of its modular group algebra. Godara, Joshi and Mazumdar computed the Loewy lengths of four named families of finite $2$-groups and proved equality for restricted parameters in three of them. We give a single ordered product-one-free sequence that attains the Loewy bound for all parameters in those three families $G_1,G_3,G_4$. Their fourth family $G_2$ was already settled. The proof uses the divisibility of a triangular number by a power of two; it does not require finite-group enumeration. It resolves the remaining parameters of these named families, not the conjecture for all finite $2$-groups.

## 1. Problem and prior results

For a finite group $G$, let $D_o(G)$ be the least positive integer $l$ such that each ordered list of $l$ elements of $G$ contains a nonempty subsequence whose product in the original order is the identity. For a finite $p$-group, let $L(G)$ be the least positive integer $j$ with $J^j=0$, where $J$ is the Jacobson radical of the group algebra $\mathbb F_p[G]$. This is the Loewy length. Dimitrov [1, p. 130, Corollary 1] proved $D_o(G)\le L(G)$ and proposed equality in his Conjecture 1 (p. 131). The order restriction in the definition of $D_o$ is essential; the unordered small Davenport constant is a different invariant.

We use the notation and families in Godara--Joshi--Mazumdar [2, Section 1, Theorem 1.5]. They determined the Loewy lengths of all four families in their Lemmas 4.1--4.4. Their proof of the ordered Davenport equality treats $G_1$ with $\gamma=1$, all of $G_2$, $G_3$ with $\sigma=1$, and $G_4$ with $\gamma\in\{1,2\}$. The other parameters of the three restricted families are the subject of this note. We use their Loewy-length formulas as established results; we do not claim a new computation of those formulas.

**Theorem 1.** For each of the following three families as defined in [2], and for every parameter allowed in its definition,
$$
\begin{aligned}
D_o(G_1)&=L(G_1)=2^\alpha+2^\beta+2^{\gamma+1}-3,\\
D_o(G_3)&=L(G_3)=2^\alpha+2^\beta+2^{\sigma+1}-3,\\
D_o(G_4)&=L(G_4)=2^{\gamma+2}-3.
\end{aligned}
$$
Here $G_1$ has $\alpha\ge\beta\ge\gamma\ge1$; $G_3$ has $\beta\ge\gamma>\sigma\ge1$ and $\alpha+\sigma\ge2\gamma$; and $G_4$ has $\gamma\ge1$. All parameters are integers. In particular, the new parameter ranges relative to [2, Theorem 1.5] are $\gamma\ge2$ for $G_1$, $\sigma\ge2$ for $G_3$, and $\gamma\ge3$ for $G_4$, respectively.

Together with the known result for $G_2$, Theorem 1 establishes the conjectured equality throughout the four families named in [2]. This sentence concerns those four particular families, not an exhaustive classification of two-generator groups (see Section 4 below).

## 2. A common ordered construction

We use the commutator convention $[x,y]=x^{-1}y^{-1}xy$ and the conjugation convention $x^y=y^{-1}xy$. The notation $g^{[j]}$ denotes a list of $j$ copies of $g$; $g^j$ is the group power.

**Lemma 2.** Let $G=\langle a,b,c\rangle$ be a finite $2$-group. Suppose
$$
M=\langle a,c\rangle=\langle a\rangle\times\langle c\rangle
\quad\text{is normal in }G.
$$
Set $A=o(a)$, $q=o(c)$ and $B=o(bM)=|G/M|$. Assume
$$
q\mid B,\qquad b^B\in\langle a\rangle,\qquad
h=[a,b]=a^u c\in Z(G)
$$
for some integer $u$. Then
$$
D_o(G)\ge A+B+2q-3.
$$

*Proof.* Consider the ordered list
$$
S=a^{[A-1]}\cdot b^{[B-1]}\cdot (ab)^{[2q-2]}.
$$
It has length $A+B+2q-4$. Since $h$ is central, $ba=ab h^{-1}$, and repeated collection gives
$$
(ab)^t=a^t b^t h^{-\binom{t}{2}}\qquad(t\ge0).
$$
Indeed, multiplying this expression by $ab$ on the right adds the factor $h^{-t}$ when $a$ moves past $b^t$.

Any ordered subsequence of $S$ is specified by its three numbers of selected terms, say $r,s,t$, with
$$
0\le r<A,\qquad 0\le s<B,\qquad 0\le t\le2q-2.
$$
If its product is the identity, then collection gives
$$
1=a^r b^s (ab)^t
 =a^{r+t} b^{s+t} h^{-st-\binom{t}{2}}.
$$
Taking the image in the cyclic quotient $G/M$ yields $s+t\equiv0\pmod B$. Thus $b^{s+t}$ belongs to $\langle a\rangle$, by the hypothesis on $b^B$. Write
$$
z=-st-\binom t2.
$$
The independent cyclic factor $\langle c\rangle$ in $M$ implies $q\mid z$: the other factors belong to $\langle a\rangle$, and $h^z=a^{uz}c^z$. Because $q$ divides $B$, we have $s\equiv-t\pmod q$, and therefore
$$
z\equiv t^2-\binom t2=\frac{t(t+1)}2\pmod q.
$$
This is an integer identity, not division by a unit modulo $q$.

The integer $q$ is a power of two, possibly $1$. If $q>1$ and $q$ divides $t(t+1)/2$, then $2q$ divides $t(t+1)$. Consecutive integers are relatively prime; all the factors of two must lie in their even member. Consequently $2q$ divides one of $t,t+1$. This is impossible for $1\le t\le 2q-2$, since both integers are then positive and less than $2q$. Hence $t=0$. When $q=1$, the third block is empty and $t=0$ from the outset.

Now $s\equiv0\pmod B$ forces $s=0$ in its allowed range. Finally $a^r=1$ forces $r=0$. Thus the only identity product comes from the empty subsequence. This proves the claimed lower bound. $\square$

For completeness, the standard upper bound in [1, Corollary 1] can be seen directly. In a finite $p$-group, $J$ equals the augmentation ideal. If an ordered list $g_1,\ldots,g_l$ has no nonempty identity subsequence, the coefficient of the identity basis element in
$$
(1-g_1)\cdots(1-g_l)
$$
is $1$, as the empty choice is the only term producing the identity. In particular the product is nonzero. Since each factor belongs to $J$, this forces $l<L(G)$. Applying the observation to Lemma 2 proves equality whenever the known Loewy length is $A+B+2q-3$.

## 3. Application to the three named families

### 3.1. The split family $G_1$

In the notation of [2], the group is the split extension
$$
G_1=(\langle c\rangle\times\langle a\rangle)\rtimes\langle b\rangle,
$$
where
$$
o(a)=2^\alpha,\quad o(b)=2^\beta,\quad
o(c)=2^\gamma,\quad [a,b]=c,\quad [a,c]=[b,c]=1,
$$
and $\alpha\ge\beta\ge\gamma\ge1$.

Here $A=2^\alpha$, $B=2^\beta$, $q=2^\gamma$, $u=0$, and $h=c$. Normality and the direct product are part of the split presentation; $b^B=1$, $q\mid B$, and $h$ is central. Lemma 2 gives $D_o(G_1)\ge 2^\alpha+2^\beta+2^{\gamma+1}-3$. By [2, Lemma 4.1], the right-hand side is $L(G_1)$. The opposite inequality follows from [1].

For example, the group of upper unitriangular $3\times3$ matrices over $\mathbb Z/2^\gamma\mathbb Z$ is an instance of $G_1$ with $\alpha=\beta=\gamma$. The product-one-free ordered list in this case has length $4\cdot2^\gamma-4$. This is a family with unbounded order and unbounded commutator order.

### 3.2. The other split family $G_3$

The group in [2] is
$$
G_3=(\langle c\rangle\times\langle a\rangle)\rtimes\langle b\rangle.
$$
Put $u=2^{\alpha-\gamma}$; its relations include
$$
\begin{gathered}
o(a)=2^\alpha,\qquad o(b)=2^\beta,\qquad o(c)=2^\sigma,\\
[a,b]=a^u c,\qquad [c,b]=a^{-u^2}c^{-u},\qquad
o([a,b])=2^\gamma .
\end{gathered}
$$
The parameter conditions are $\beta\ge\gamma>\sigma\ge1$ and $\alpha+\sigma\ge2\gamma$. In particular $\alpha>\gamma$, so $u$ is an integer.

To check centrality explicitly, let $h=a^u c$, which commutes with both $a$ and $c$. The displayed relations imply
$$
a^b=ah,\qquad c^b=ch^{-u}.
$$
It follows that
$$
h^b=(ah)^u ch^{-u}=a^u c=h.
$$
Thus $h$ commutes also with $b$, and is central in $G_3$. The quotient has order $B=2^\beta$, and $b^B=1$ in this split extension. Also $q=2^\sigma$ divides $B$. All conditions of Lemma 2 are met, with $A=2^\alpha$. We deduce
$$
D_o(G_3)\ge 2^\alpha+2^\beta+2^{\sigma+1}-3.
$$
This is $L(G_3)$ by [2, Lemma 4.3], completing the equality for all its parameters.

### 3.3. The nonsplit family $G_4$

Here [2] uses the notation
$$
G_4=(\langle c\rangle\times\langle a\rangle)\langle b\rangle
$$
for a nonsplit extension, with $\gamma\ge1$, and
$$
\begin{gathered}
o(a)=o(b)=2^{\gamma+1},\qquad o(c)=2^{\gamma-1},
\qquad o([a,b])=2^\gamma,\\
[a,b]=a^2c,\qquad [c,b]=a^{-4}c^{-2},\qquad
b^{2^\gamma}=a^{2^\gamma}.
\end{gathered}
$$
The subgroup $M=\langle a\rangle\times\langle c\rangle$ is normal: conjugating $a$ or $c$ by $b$ gives another element of $M$, and conjugation is injective on this finite subgroup. The quotient $G_4/M$ has order $B=2^\gamma$, as explicitly established in the proof of [2, Lemma 4.4]. This is the quotient order, not $o(b)$. The relation $b^B=a^B$ ensures $b^B\in\langle a\rangle$.

The same calculation as in Section 3.2, now with $u=2$ and $h=a^2c$, proves that $h$ is central. The parameters for Lemma 2 are
$$
A=2^{\gamma+1},\qquad B=2^\gamma,\qquad q=2^{\gamma-1}.
$$
They satisfy $q\mid B$, including $\gamma=1$. Consequently
$$
D_o(G_4)\ge 2^{\gamma+1}+2^\gamma+2^\gamma-3
 =2^{\gamma+2}-3.
$$
This equals the Loewy length established in [2, Lemma 4.4]. Thus the same ordered construction works even in this nonsplit family. For $\gamma=1$ it simply has no third block.

The three applications establish Theorem 1. $\square$

## 4. Scope and relation to earlier results

The contribution is the uniform three-block lower-bound construction for the complete parameter ranges of $G_1,G_3,G_4$. The upper bound, the Loewy-length formulas, and the restricted equalities listed in Section 1 are prior results. The family $G_2$ is wholly covered by [2, Theorem 1.5(2)]; it does not contribute a new parameter range here.

In particular, we do not infer equality for every finite two-generator group of nilpotency class two. Ahmad, Magidin and Morse [3, Introduction and Theorem 1.1] corrected the older classifications of two-generator groups, showing that the earlier lists had omissions. Our assertion concerns precisely the four named families of [2], and no exhaustiveness of that list is claimed.

The analogous odd-prime problem studied in [4] is not addressed by this argument: the divisibility step in Lemma 2 exploits that $2q$ is a power of two. Another recent result, [5, Corollary 9.7], handles certain split extensions with a cyclic action trivial on the Frattini quotient of the abelian normal subgroup. In the specified split presentations of $G_1,G_3$, the conjugation action on $M/\Phi(M)$ is not trivial: it sends the class of $a$ to the class of $a$ multiplied by that of $c$ (for $G_3$, $u$ is even). Here $\Phi(M)$ is the Frattini subgroup, which for the abelian $2$-group $M$ is its subgroup of squares. The specified presentation of $G_4$ is nonsplit. We make no claim about alternate presentations or a complete classification of applications of [5].

Targeted searches of the research literature and public code repositories did not identify the same uniform construction for these remaining parameters. The note does not assert absolute priority. The proof is analytic and uses no computational hypothesis.

## 5. Reproduction and checks

The companion `verify.py` uses only the Python standard library. Run
```sh
python3 -B verify.py
```
from this note's directory. Its output is stored in `verification.txt`. The script checks the triangular-number divisibility rule, explicit normal-form multiplication models of the three presentations, the generator orders and relations, the centrality and quotient hypotheses of Lemma 2, and the absence of nonempty identity subsequences for sampled finite parameter tuples. These are exact-arithmetic regression checks; the all-parameter proof is Lemma 2 and its three applications, using the Loewy formulas in [2]. The computation is not a determination of Loewy lengths or a proof of the general conjecture.

## References

[1] V. Dimitrov, *On the strong Davenport constant of nonabelian finite $p$-groups*, Mathematica Balkanica (N.S.) 18 (2004), 129--140. [Original journal scan](https://www.math.bas.bg/infres/MathBalk/MB-18/MB-18-129-140.pdf), Corollary 1 and Conjecture 1.

[2] N. K. Godara, R. Joshi and E. Mazumdar, *Combinatorial invariants for certain classes of non-abelian groups*, Journal of Number Theory 283 (2026), 44--63. [DOI 10.1016/j.jnt.2025.11.011](https://doi.org/10.1016/j.jnt.2025.11.011); [author preprint v2](https://arxiv.org/abs/2408.13558v2), Theorem 1.5 and Lemmas 4.1--4.4. The named families and numbering in this note refer to that version.

[3] A. Ahmad, A. Magidin and R. F. Morse, *Two generator $p$-groups of nilpotency class 2 and their conjugacy classes*, Publicationes Mathematicae Debrecen 81 (2012), 145--166. [DOI 10.5486/PMD.2012.5114](https://doi.org/10.5486/PMD.2012.5114); [journal full text](https://publi.math.unideb.hu/paper/1687/download/10_5486_PMD_2012_5114.pdf), especially pp. 145--147.

[4] N. K. Godara, R. Joshi and E. Mazumdar, *An algebraic approach towards a conjecture on the Davenport constant*, [arXiv:2407.01148v2](https://arxiv.org/abs/2407.01148v2).

[5] M. Brescia, *Bass' conjecture and the multiwise Davenport constants of split metacyclic groups*, [arXiv:2612.37532v2](https://arxiv.org/abs/2612.37532v2), Corollary 9.7.
