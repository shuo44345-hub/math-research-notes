---
title: "Residue-class restrictions for the Eisermann--Lamm almost-Pick conjecture"
date: "2 January 2027"
---

**Abstract.** The almost-Pick conjecture of Eisermann and Lamm classifies certain rational right triangles with prescribed counting errors at every integer dilation. We obtain a finite histogram criterion for this inverse problem, prove uniqueness within broad residue classes of the numerator, and establish the conjectured necessity for five residues (including all odd, not necessarily prime, denominators). We also prove the classification for every odd residue $b\geq5$ when the denominator parameter is sufficiently large relative to $b$, using an exact cyclic-group identity, a second moment, and the classical Bernoulli-function independence theorem of Morrison and Stevens. We do not settle the entire conjecture.

# 1. The original question and the new cases

Let $p$ be a positive odd integer, $q$ a positive even integer, $\gcd(p,q)=1$, and $1<q<p^2$. In the notation of Eisermann and Lamm [1], put

$$
\Delta(p,q)=\operatorname{conv}\{(0,0),(p,0),(p,q/p)\}.
$$

For this triangle and its integer dilations, $\operatorname{Pick}$ means the number of interior integer-lattice points, plus one half the number of boundary integer-lattice points excluding all vertices, plus $1/2$. The hypothesis of Conjecture 4.1 of [1] is

$$
\left\lfloor\operatorname{Pick}(r\Delta)\right\rfloor
=\operatorname{Area}(r\Delta)=\frac{q r^2}{2}
\qquad(r=1,2,\ldots).
\tag{1}
$$

This is equivalent to testing $1\leq r<p$, as observed in [1, Section 1]. The conclusion conjectured in [1] is that one of the following four Casson--Gordon cases must hold, with $n$ a positive integer (the signs on each line are paired):

1. $q=np\pm1$, with $\gcd(n,p)=1$;
2. $q=n(p\pm1)$, with $n\mid 2p\mp1$;
3. $q=n(p\pm1)$, with $n$ odd and $n\mid p\pm1$;
4. $q=n(2p\pm1)$, with $(p\mp1)/n$ an odd integer.

Their sufficiency is already [1, Theorem 2.1], based on the earlier topological work of Casson--Gordon and the ribbon-knot constructions. It is the converse that we investigate. In particular we do not claim new sufficiency results for these cases.

The original paper records Casson--Gordon's finite verification through $p\leq105$, and a verification by Eisermann and Lamm for $p<5000$. It also gives cotangent, continued-fraction and Fourier--Dedekind formulas and the corresponding mean-signature bound (Remarks 4.4--4.6). Remark 4.6 reports partial results in a 2006 private communication from Beck and Pfeifle without giving their precise scope; we credit this earlier work and cannot compare our sectors with those unpublished details. Lisca's classification of smoothly slice two-bridge knots [2] does not by itself establish the converse lattice-point implication. Indeed, the 2026 problem list [3, Problem 1.46(c), Remark (3), pp. 47--48 of the author-preliminary version] explicitly recalls this conjecture and distinguishes the two obstructions. We concern ourselves solely with the arithmetic statement (1).

Write uniquely

$$
q=ap+b,\qquad 0\leq a<p,\quad 1\leq b<p,\quad
\gcd(b,p)=1,\quad a\equiv b\pmod 2 .
$$

**Theorem 1.** The conjectured necessity in (1) holds in each of the following sectors.

- $b=1$ or $b=p-1$: the solution condition is precisely $\gcd(a,p)=1$ or $\gcd(a+1,p)=1$, respectively (case 1).
- $b=2$: for $p\geq5$ the solution condition is $p\equiv3\pmod4$ and $a=4$ (case 4); for $p=3$ the only such solution is $q=2$ (case 1).
- $b=3$: the solution condition is $p\equiv2\pmod3$ and $a=3$ (case 3).
- $b=4$: for $p>84$ the solution condition is $p\equiv5\pmod8$ and $a=8$ (case 4); for $p\leq84$ every solution also belongs to the original four cases (the precise finite list is given below).
- For any odd $b\geq5$ satisfying
  $$
  \frac{p}{\gcd(a,p)}>8b^4,
  \tag{2}
  $$
  condition (1) implies $a=b$ and $p\equiv-1\pmod b$ or $2p\equiv1\pmod b$ (cases 3 and 2, respectively). In particular the conjectured necessity holds for every odd $b\geq5$ with $p>8b^5$. In this last parameter range, the stated conditions on $a$ and $p$ are also sufficient, by the earlier theorem.

**Theorem 2.** For every fixed admissible pair $(p,b)$ with

$$
\gcd(p,b^2-1)=1
\tag{3}
$$

there is at most one $a\in\{0,\ldots,p-1\}$ for which the admissible $q=ap+b$ satisfies (1). In particular, for every odd prime $p\geq5$, this holds simultaneously for all residues $2\leq b\leq p-2$. Whenever one of the old four cases supplies an admissible solution in such a residue class, that solution is the only one in the class. The proof gives an explicit congruence for this candidate $a$.

The two theorems leave other residues and sizes unresolved; in particular no full converse for all $p,q$ is asserted.

# 2. Reduction to an exact histogram

For $1\leq r<p$, the nonvertical upper edge of $r\Delta$ has no integer-lattice point other than the origin, since $\gcd(q,p^2)=1$. The top vertex at $(pr,qr/p)$ is not integral. Count at integral horizontal coordinates $1\leq k<pr$: there are $\lfloor qk/p^2\rfloor$ interior points in the column, and its bottom point is a boundary nonvertex. The vertical edge has $\lfloor qr/p\rfloor$ integral nonvertices above its bottom vertex. Consequently

$$
D_r:=2\operatorname{Pick}(r\Delta)-qr^2
=2\sum_{k=0}^{pr-1}\left\lfloor\frac{qk}{p^2}\right\rfloor
 +pr+\left\lfloor\frac{qr}{p}\right\rfloor-qr^2 .
\tag{4}
$$

For algebraic convenience define $D_r$ by the right side also at $r=0,p$. In general these endpoint values are not obtained by the geometric convention (at $p$ the actual error is zero). Here $D_0=0$ and $D_p=1$: for $r=p$ use the permutation of all residues modulo $p^2$ given by multiplication by $q$. Writing $\{x\}=x-\lfloor x\rfloor$ for the fractional part, we have exactly

$$
D_r=pr-2\sum_{k=0}^{pr-1}\left\{\frac{qk}{p^2}\right\}
-\left\{\frac{qr}{p}\right\}.
\tag{5}
$$

In particular, with $t_r=br\bmod p$ in $\{0,\ldots,p-1\}$, the parity of $D_r$ is the parity of $r+t_r$. Define $\epsilon_r=(r+t_r)\bmod2$, in $\{0,1\}$ for $0\leq r\leq p$. This follows also from (4) because $q$ is even and $p$ is odd. By (1), we require $D_r\in\{0,1\}$ for $1\leq r<p$, equivalently $D_r=\epsilon_r$ for $0\leq r\leq p$.

For each integer $0\leq k<p$, let $u_k$ be the high digit of the residue of $qk$ modulo $p^2$:

$$
u_k=\left\lfloor\frac{qk\bmod p^2}{p}\right\rfloor
=\bigl(ak+\lfloor bk/p\rfloor\bigr)\bmod p .
$$

Define the multiplicity $H_u=\#\{k:0\leq k<p,\ u_k=u\}$ and the upper tail

$$
C_t=\#\{k:0\leq k<p,\ u_k\geq p-t\},
\qquad \delta_t=C_t-t\quad(0\leq t\leq p).
$$

In particular $\delta_0=\delta_p=0$. The block of arguments with $rp\leq k<(r+1)p$ in (5) differs from the initial block by adding $t_r/p$ to the fractional parts, with exactly $C_{t_r}$ crossings of 1 before reducing. Thus, putting $c(t)=\mathbf{1}_{t\geq p-b}$,

$$
D_{r+1}-D_r=D_1+c(t_r)+2\delta_{t_r}.
\tag{6}
$$

Indeed, if $S=\sum_{k=0}^{p-1}\{qk/p^2\}$, the shifted block sum is $S+t_r-C_{t_r}$, and $t_{r+1}/p-t_r/p=b/p-c(t_r)$. Since $D_1=p-2S-b/p$, this is (6).

The required tail correction, independent of $a$, is the following (for $0\leq t<p$, use the unique $0\leq r<p$ with $t=t_r$):

$$
\delta_t=
\begin{cases}
0,& b\text{ odd},\ t<p-b,\\
-\epsilon_r,& b\text{ odd},\ t\geq p-b,\\
-\epsilon_r,& b\text{ even},\ t<p-b,\\
-1,& b\text{ even},\ t\geq p-b .
\end{cases}
\tag{7}
$$

To see this, note $D_1=\epsilon_1=(1+b)\bmod2$ is required, and the parity change of $\epsilon_r$ is $1+b-c(t_r)$ modulo 2. Substituting the actual difference $\epsilon_{r+1}-\epsilon_r$ in (6) gives (7). Conversely, if the histogram has these corrections, then (6) holds with $\epsilon_1$ in place of $D_1$ and $\epsilon_{r+1}-\epsilon_r$ in place of the left side. Summing (6) over $0\leq r<p$ and using $D_p=\epsilon_p=1$, one obtains $p(D_1-\epsilon_1)=0$, so $D_1=\epsilon_1$. Telescoping then gives the desired $D_r=\epsilon_r$ for all $r$. We have proved the following exact criterion, rather than just a necessary mean bound:

$$
H_{p-t}=1+\delta_t-\delta_{t-1}\quad(1\leq t\leq p),
\quad\text{where }\delta\text{ is prescribed by (7).}
\tag{8}
$$

In particular every required multiplicity lies in $\{0,1,2\}$. This criterion makes no assumption of primality.

# 3. A second-moment uniqueness theorem

Assume (3). Since $p$ is odd and $b$ is a unit modulo $p$, condition (3) implies $\gcd(p,6b(b^2-1))=1$ (if $3\mid p$, then $b^2-1$ would be divisible by 3). Thus we may use inverses of these integers modulo $p$.

Write $h_k=\lfloor bk/p\rfloor$. Since $\sum_{k=0}^{p-1} k^2\equiv0\pmod p$,

$$
\sum_{u=0}^{p-1} u^2 H_u
\equiv \sum_{k=0}^{p-1} h_k^2 +2a\sum_{k=0}^{p-1} k h_k
\pmod p .
\tag{9}
$$

For $1\leq j<b$, put $M_j=\lceil pj/b\rceil$ and $r_j=b-(pj\bmod b)$ (all $r_j$ are in $\{1,\ldots,b-1\}$). Then $b M_j=pj+r_j$ and the $r_j$ form a permutation of $1,\ldots,b-1$. Summing the threshold expression $h_k=\sum_{j=1}^{b-1}\mathbf{1}_{k\geq M_j}$, we get

$$
\begin{aligned}
\sum_{k=0}^{p-1} k h_k
&\equiv -\frac12\sum_{j=1}^{b-1} M_j(M_j-1)\\
&\equiv -\frac12\sum_{j=1}^{b-1}
\left(\frac{r_j^2}{b^2}-\frac{r_j}{b}\right)
=\frac{b^2-1}{12b}\pmod p .
\end{aligned}
$$

(The final equality uses the ordinary sums of the first $b-1$ integers and their squares.) The forced histogram $H^\star$ from (7)--(8) is fixed by $(p,b)$. Therefore equation (9) determines the only possible $a$ modulo $p$:

$$
a\equiv
\frac{6b}{b^2-1}
\left(\sum_{u=0}^{p-1}u^2 H^\star_u
-\sum_{k=0}^{p-1}\lfloor bk/p\rfloor^2\right)\pmod p .
\tag{10}
$$

All divisions here are by units, and $0\leq a<p$. This proves Theorem 2, including its statements for prime $p$ and residue classes containing old solutions.

# 4. The odd-residue cyclic identity

Suppose $b$ is odd, $b\geq3$. The following exact relation will be stronger than the uniqueness condition for small odd residues and in the range (2). No assumption on $\gcd(a,p)$ is needed. Work in the cyclic group ring $\mathbb Z[z]/(z^p-1)$, writing exponents modulo $p$. Put

$$
H(z)=\sum_{u=0}^{p-1}H_u z^u,\quad
J(z)=1+z+\cdots+z^{p-1},\quad
Z(z)=\sum_{\substack{1\leq j<b\\j\text{ odd}}}z^{r_j}.
$$

For odd $b$, equation (7) differs from zero only for $t=p-s$, $1\leq s\leq b$. If $br=jp-s$ for $0\leq r<p$, then $1\leq j\leq b$ and $\epsilon_r\equiv \lfloor br/p\rfloor=j-1\pmod2$, since $b$ is odd. Thus $\delta_{p-s}=-1$ precisely when $j$ is even. Such values of $s$ are exactly $r_{b-j}$ with $j$ even, that is, the exponents in $Z$. The forced histogram (8) becomes

$$
H(z)=J(z)-(1-z^{-1})Z(z).
\tag{11}
$$

There is another expression by partitioning the initial columns into consecutive blocks $M_j\leq k<M_{j+1}$ on which $\lfloor bk/p\rfloor=j$. Use $M_0=0,\ M_b=p$ and let $A_j=aM_j+j$ for $1\leq j<b$. Telescoping geometric sums (multiplying, not dividing, by $1-z^a$) gives

$$
(1-z^a)H(z)
=(1-z^{-1})\left(\sum_{j=1}^{b-1}z^{A_j}
-\sum_{s=1}^{b-1}z^s\right).
$$

Substitute (11), and note $(1-z^a)J=0$. In the cyclic group ring the kernel of multiplication by $1-z^{-1}$ consists of constant multiples of $J$. The polynomial inside the difference of the two expressions has sum of coefficients zero, so this kernel element must be zero. Equivalently, with multisets of residues modulo $p$,

$$
\{A_j:1\leq j<b\}
=\{r_j:j\text{ even}\}\ \uplus\ \{a+r_j:j\text{ odd}\}.
$$

Multiplying exponents by the unit $b$ and using $bM_j\equiv r_j\pmod p$, we get the exact necessary multiset identity

$$
\{a r_j+bj:1\leq j<b\}
=\{b r_j:j\text{ even}\}\ \uplus\
\{b(a+r_j):j\text{ odd}\}\pmod p .
\tag{12}
$$

Here $\uplus$ means multiset union, not set union.

For $b=3$, this gives a particularly short classification. If $p\equiv1\pmod3$, then $(r_1,r_2)=(2,1)$; the two possible matchings of (12) force $a\equiv0$ or $a\equiv-3\pmod p$. Neither is admissible since $a$ is odd, $0\leq a<p$, and $p$ is odd. If $p\equiv2\pmod3$, then $(r_1,r_2)=(1,2)$, and the matchings force $a\equiv0$ or $a\equiv3\pmod p$ (we use that 2 is a unit). Precisely $a=3$ is possible, and $q=3(p+1)$ is in old case 3.

# 5. Classification of odd residues under a large-lift condition

We prove the last part of Theorem 1, including composite $p$. Throughout this section $b\geq5$ is odd, $a$ is odd and positive, and $g=\gcd(a,p)$.

## 5.1. Arithmetic lift

By (11), $H(z)-J(z)$ is supported at the exponents $0,\ldots,b-1$. Hence $H_b=1$. If $g>b$, all actual high digits $u_k$ modulo $g$ belong to $\{0,\ldots,b-1\}$, since $g\mid a,p$. This would give $H_b=0$, a contradiction. Thus any solution satisfies

$$
g\leq b.
\tag{13}
$$

Square all entries in (12) and sum them modulo $p$. With

$$
B=b^2-1,\qquad
A=12\sum_{j=1}^{b-1}\bigl(j-b\mathbf{1}_{j\text{ odd}}\bigr)r_j,
$$

the difference multiplied by 6 is $ab(A-aB)\equiv0\pmod p$. To check the factorization, use $\sum j^2=\sum r_j^2$, the $(b-1)/2$ odd indices, and $\sum r_j^2-b^2(b-1)/2=-b(b^2-1)/6$. Cancelling the unit $b$ and then the exact gcd $g$ gives

$$
aB\equiv A\pmod{M},\qquad M=p/g.
\tag{14}
$$

No division by a possibly nonunit modulo $p$ has been made. Set the rational number $\alpha=A/B$. With $b=2m+1$, the factors $j-b\mathbf{1}_{j\text{ odd}}$ are a permutation of $-2m,\ldots,-2,2,\ldots,2m$ (step two in both halves). By the rearrangement inequality, the absolute value of their scalar product with the permutation $r_j$ is at most

$$
\sum_{i=1}^m 2i(2i-1)
=\frac{m(m+1)(4m-1)}3.
$$

Since $B=4m(m+1)$, this gives $|\alpha|\leq2b-3$.

Now suppose (2) holds, so $M>8b^4$. Choose any one of the complete matchings giving (12) modulo $p$. For each matched pair replace $aB$ by $A$ after multiplying the congruence by $B$ and reducing modulo $M$ using (14). Each scaled rational entry has absolute value less than $3Bb^2$, so the difference of two such entries has absolute value less than $6b^4<M$. Divisibility by $M$ now forces exact equality. Undoing the scalar $B$ gives the rational multiset identity

$$
\{\alpha r_j+bj:1\leq j<b\}
=\{b r_j:j\text{ even}\}\ \uplus\
\{b(\alpha+r_j):j\text{ odd}\}
\quad\text{in }\mathbb Q .
\tag{15}
$$

Every actual modular matching has thereby become an exact rational matching. We next classify (15).

## 5.2. An old independence theorem

For a unit $v$ modulo an odd integer $b>2$, define the function on all residue classes $k\bmod b$

$$
S_v(k)=
\begin{cases}
\{vk/b\}-1/2,& k\not\equiv0\pmod b,\\
0,& k\equiv0\pmod b .
\end{cases}
$$

Morrison and Stevens [4, Proposition 1.2] proved precisely that the only complex-linear dependencies among these functions are generated by $S_v+S_{-v}=0$. In particular the functions with one unit representative from each pair $\{v,-v\}$ are linearly independent. The result includes composite moduli and uses all $k$, not just units. For clarity, their proof uses odd Dirichlet characters: for an odd character modulo $b$ induced from a primitive character of conductor $d\mid b$, evaluate a functional relation at $k=(b/d)t$, $t$ a unit modulo $d$, and sum with that primitive character. The resulting Bernoulli coefficient is nonzero by [4, Theorem 1.1], a classical Dirichlet $L$-value fact. Orthogonality of characters then leaves only the even coefficient part, which cancels by oddness. This is an imported classical lemma, not a new result of this note. We use it below only for unit labels.

## 5.3. Ruling out the half-integral cases

Write $\alpha=U/V$ in lowest terms with $V>0$. Multiply (15) by $V$ and reduce the entries modulo $bV$. The left residues $Ur$, $r=1,\ldots,b-1$, assume at most two different values because the right residues are $0$ or $bU$. As $b-1\geq4$, the additive order of $U$ modulo $bV$ is at most two. Since $\gcd(U,V)=1$ and $b$ is odd, it follows that $b\mid U$ and $V\leq2$, so $\alpha=k b/2$ for some integer $k$. Combining with $|\alpha|\leq2b-3$ leaves $k\in\{-3,-2,-1,0,1,2,3\}$.

Suppose $k$ is odd. Scaling (15) by $2/b$, the left entries are $k r_j+2j$, the right entries are $2r_j$ at even $j$ and $2r_j+kb$ at odd $j$. Taking the sum of even values on both sides gives

$$
k\,m(m+1)=2\left(\sum_{j\text{ even}}r_j-\sum_{r_j\text{ even}}j\right).
$$

The two sums on the right are sums of $m$ distinct integers in $\{1,\ldots,2m\}$, so their difference has absolute value at most $m^2$. This forces $|k|<2$, that is, $k=\pm1$.

Under the replacement $r_j\mapsto b-r_j$ and $\alpha\mapsto-\alpha$, the two multisets in (15) are both shifted by $-\alpha b$ up to reordering. For the right multiset use the pairing $j\mapsto b-j$, which interchanges parity and satisfies $r_{b-j}=b-r_j$. It is thus enough to exclude $\alpha=b/2$.

For this value, dividing the even entries of the scaled equation by 2 gives the exact equality

$$
\{r_j/2+j:r_j\text{ even}\}=\{r_j:j\text{ even}\}.
\tag{16}
$$

All the right entries are at most $b-1$. In particular $r_1$ must be even: otherwise $r_{b-1}=b-r_1$ would be even, and the left value $r_{b-1}/2+b-1$ would exceed $b-1$. Write $r_1=2t$ and $u=t^{-1}\bmod b$ (a unit, since $r_1$ is a unit). We have $r_j=(2tj\bmod b)$. Having $r_j$ even is exactly the condition $(tj\bmod b)\in\{1,\ldots,m\}$, and then $r_j/2=(tj\bmod b)$. Thus (16) implies for each $1\leq k\leq m$ that

$$
(uk\bmod b)+k<b.
\tag{17}
$$

Reducing (16) modulo $b$, the two multisets are $(u+1)\{1,\ldots,m\}$ and $4t\{1,\ldots,m\}$. The second has $m$ distinct residues; hence $u+1$ is a unit (a nonunit label could produce at most $b/3<m$ distinct residues). Every unit preserving $\{1,\ldots,m\}$ is 1: the sum $m(m+1)/2=(b^2-1)/8$ is a unit modulo $b$. Multiplying by the inverse of $4t$, we deduce

$$
u(u+1)\equiv4\pmod b.
\tag{18}
$$

By (17), addition of $uk\bmod b$ and $k$ has no carry modulo $b$ for $1\leq k\leq m$. By complementary residues, there is a carry for $m+1\leq k\leq b-1$; equality at $b$ cannot occur because $u+1$ is a unit. Expressing this piecewise carry using the $S_v$ above (noting that the same carry describes doubling the residue of $k$), we obtain

$$
S_u+S_2=S_1+S_{u+1}.
$$

At $k=0$ this identity holds as well. By the old independence theorem and $2\not\equiv\pm1\pmod b$ for $b\geq5$, the only ways to cancel the $S_2$ term are $u=-2$ or $u+1=2$ modulo $b$. Either gives $u(u+1)\equiv2\pmod b$, contradicting (18). Thus neither half-integral possibility occurs. Equation (15) forces $\alpha\in\{-b,0,b\}$.

## 5.4. The positive value

We need to classify the residue of $p$ modulo $b$ when $\alpha=b$. Set $v=-p\bmod b$, so $r_j=(vj\bmod b)$, a unit multiplier. Divide (15) by $b$:

$$
\{r_j+j\}=\{r_j:j\text{ even}\}\uplus\{b+r_j:j\text{ odd}\},
\qquad 1\leq j<b.
\tag{19}
$$

Modulo $b$ the right side contains every nonzero residue once, so $v+1$ must be a unit. Set $c=(v+1)v^{-1}\bmod b$. The right entry matching $r_j+j$ has index $\ell=(cj\bmod b)$. Equation (19) therefore identifies the carry in adding $r_j$ and $j$ modulo $b$ with the parity of $\ell$.

For $j\ne0\bmod b$, the carry minus $1/2$ is $S_v(j)+S_1(j)-S_{v+1}(j)$. The parity of $\ell$ minus $1/2$ is $2S_{c/2}(j)-S_c(j)$: indeed $\ell$ is even exactly when the representative of $(c/2)j\bmod b$ lies in the lower half of residues. Consequently

$$
S_v+S_1+S_c+S_{-(v+1)}=2S_{c/2}
\tag{20}
$$

as functions on all residues, including zero. Independence implies that at least two of the four labels on the left equal $c/2$ modulo $b$ (labels equal to its negative contribute oppositely). The label $c$ itself cannot equal $c/2$, being a unit. The remaining possibilities are pairs from $v,1,-(v+1)$.

If $v=1$, we have $p\equiv-1\pmod b$. If $v=-(v+1)$, we have $2v\equiv-1\pmod b$ and $2p\equiv1\pmod b$. The last pair requires $v=-2$ and $c/2=1$, but then $c/2=1/4\bmod b$, impossible for $b\geq5$. Thus these are the only two residues of $p$ that can occur in (19).

## 5.5. Return to the original congruence

We have obtained $\alpha\in\{-b,0,b\}$, all integers, from (15). For every actual matching of (12), subtract its lifted exact rational equality. If $j$ on the left matches $r_\ell$ on the right, the result is

$$
p\mid (a-\alpha)\bigl(r_j-b\mathbf{1}_{\ell\text{ odd}}\bigr).
$$

Choose the indices on the left for which $r_j=1$ and $r_j=2$. The respective second factors belong to $\{1,1-b\}$ and $\{2,2-b\}$. If either is 1 or 2 it is a unit modulo odd $p$; otherwise they are consecutive integers, and their gcd is 1. Hence $p\mid a-\alpha$.

As $a$ is odd and $0\leq a<p$, neither $\alpha=0$ nor $\alpha=-b$ (whose representative is even $p-b$) is possible. Therefore $a=b$. Section 5.4 gives $p\equiv-1\pmod b$ or $2p\equiv1\pmod b$, and $q=b(p+1)$ is in old case 3 or 2, respectively.

This proves the assertion under (2). The simpler uniform condition $p>8b^5$ implies (2) for every solution, by (13). All reasoning after (12) applies to composite as well as prime $p$.

# 6. The remaining small residues

## 6.1. The residues $1$ and $p-1$

For $b=1$, the corrections in (7) all vanish and the required histogram is uniform (every multiplicity 1). The actual digits $ak\bmod p$ are uniformly distributed exactly when $\gcd(a,p)=1$. This is the first Casson--Gordon case.

For $b=p-1$, $\epsilon_r=1$ for $1\leq r<p$, and (7) gives $\delta_t=-1$ for all $1\leq t<p$. The resulting histogram has $H_0=2,\ H_{p-1}=0$, and other entries 1. The actual digits are $u_0=0$ and $u_k=((a+1)k-1)\bmod p$ for $1\leq k<p$, since $\lfloor(p-1)k/p\rfloor=k-1$. If $\gcd(a+1,p)>1$, some nonzero $k<p$ has $(a+1)k\equiv0$, giving a positive multiplicity at $p-1$, a contradiction. Conversely, when $a+1$ is a unit, the required histogram follows. Again this is old case 1. These classifications are valid also for composite $p$.

## 6.2. The residue $2$

For the remaining arguments it is helpful to use the histogram of the $p$ columns indexed by $1\leq k\leq p$, rather than $0\leq k<p$. Denote it by $H^{(1)}(z)$, keeping $H(z)$ for the old indexing. We remove the digit 0 and insert the digit $b$, so $H^{(1)}=H-1+z^b$.

Take $b=2$. If $a=0$, then $q=2$ and (4) gives $D_1=p-2$, so for $p\geq5$ there is no solution. For $p=3$, the possible $q$ are 2 and 8; the first is in old case 1 and for the second $D_1=-1$.

Assume now $p\geq5$, $0<a<p$, with $a$ even. Let $\zeta$ be a primitive $p$th root of unity and $w=\zeta^{a/2}$. Pair the column indices $k,p-k$ for $1\leq k\leq (p-1)/2$, and include the final column $p$. The actual high digits in each pair are $ak$ and $1-ak$ modulo $p$, and the last digit is 2. The geometric sum $\sum_{k=1}^{(p-1)/2}\zeta^{ak}=-w/(1+w)$ (valid because $w^2\ne1$) gives

$$
H^{(1)}(\zeta)=\zeta^2-\frac{w+\zeta}{1+w}.
\tag{21}
$$

For $p=4h+1$, the histogram prescribed by (7)--(8), with the single-column replacement just described, has uniform part $J$ and correction

$$
z^2-z^3+\sum_{j=1}^{h-1}(z^{4j+1}-z^{4j+3}).
$$

For example, this follows by using $\epsilon_r=r+t_r\bmod2$ with $t_r=2r\bmod p$: below $p-2$, the tail deficit alternates according to $r$ and $t_r$, and at $p-2,p-1$ it is 1. Taking successive differences as in (8) gives the displayed correction (including $h=1$, with empty sum). At $\zeta$ its value is

$$
\zeta^2-\zeta+(\zeta-\zeta^3)\frac{1-\zeta^{4h}}{1-\zeta^4}
=\zeta^2-\frac{1+\zeta^3}{1+\zeta^2}.
$$

Comparison with (21) forces $w=\zeta^{-2}$: the fractional-linear function $w\mapsto(w+\zeta)/(1+w)$ is injective since $\zeta\ne1$. Thus $a/2\equiv-2\pmod p$, impossible for $0<a/2<p/2$ and $p\geq5$.

For $p=4h+3\geq7$, the old case 4 already supplies $q=4p+2=2(2p+1)$, since $(p-1)/2$ is odd. It is admissible and has $a=4$. The required histogram is independent of $a$, so injectivity in (21) now forces this value. This proves the residue 2 assertion.

## 6.3. The residue $4$

We give a finite symbolic certificate in the cyclic group ring, which also handles composite $p$. Assume $b=4$ and $p>84$ for the moment. Then $a$ is even. Write $p=8h+e$ for $e\in\{1,3,5,7\}$; set $w=z^k$ in $\mathbb Z[z]/(z^p-1)$ with $k\equiv a\,4^{-1}\pmod p$. Here $k$ is an exponent, not a column index. Put

$$
E(z)=\sum_{r=0}^{p-1}\epsilon_r z^{-4r},\qquad
P_e(z)=(1-z^{-8})E(z).
$$

The four expressions for $P_e$, obtained by splitting the sum at $\lceil jp/4\rceil$, $0\leq j\leq4$, and telescoping the alternating parity sums, are

$$
\begin{aligned}
P_1&=-z^{-1}+z^{-2}-z^{-3}+z^{-5}-z^{-6}+z^{-7},\\
P_3&=-z^{-1}-z^{-2}-z^{-3}+z^{-5}+z^{-6}+z^{-7},\\
P_5&=-P_3,\qquad P_7=-P_1 .
\end{aligned}
$$

For detail, on the $j$th block the included indices have $r-j$ odd. Write the first such index as $2hj+d$ with $d$ the smallest integer at least $\lceil ej/4\rceil$ of parity opposite to $j$. The first index of that same parity at or beyond the next block is $2h(j+1)+d'$, where $d'$ is the smallest integer at least $\lceil e(j+1)/4\rceil$ of parity opposite to $j$. Multiplication by $1-z^{-8}$ leaves their first and last endpoint terms $z^{ej-4d}-z^{e(j+1)-4d'}$ after reduction modulo $z^p-1$. Summing the four blocks yields these formulas.

The histogram identity for general $b$, in this indexing, is

$$
2H^{(1)}=2J+(1-z^{-1})(z^b-1)\sum_{r=0}^{p-1}\epsilon_r z^{-br}
+2z^b-z^{b-1}-1.
\tag{22}
$$

To verify it, sum $2\delta_t z^{-t}$ using (6) with $D_r=\epsilon_r$. The difference sum is $(z^b-1)\sum_r\epsilon_r z^{-br}+z^b$ because $\epsilon_0=0,\ \epsilon_p=1$. The carry sum is $\sum_{s=1}^b z^s$ and the constant sum is a multiple of $J$. Take successive differences as in (8), or equivalently multiply the sum by $1-z^{-1}$, and replace the first column digit 0 by $b$. This gives (22).

It follows, multiplying (22) by $1-z^{-8}$ with $b=4$, that the required histogram satisfies

$$
2(1-z^{-8})H^{(1)}=T_e,\quad
T_e=(1-z^{-1})(z^4-1)P_e+(2z^4-z^3-1)(1-z^{-8}).
\tag{23}
$$

The actual histogram, by geometric telescoping on its four blocks including the replacement column, satisfies

$$
(1-w^4)H^{(1)}=U_e,\quad
U_e=w^4-z^3+z^4-w^4z^4+
(z-1)\sum_{j=1}^3 z^{j-1}w^{r_j},
\qquad r_j=(-ej)\bmod4 .
\tag{24}
$$

Indeed the block endpoints are $M_j=\lceil pj/4\rceil$ and $4M_j=pj+r_j$, giving $z^{aM_j}=w^{r_j}$. The initial column is 1 and the last extra column is $p$ with digit 4; this yields the first four terms of (24).

Combine (23) and (24), multiplying but not yet cancelling any factors. The following Laurent-polynomial identity is an explicit small certificate (before imposing $w=z^k,z^p=1$):

$$
z^{12}\big[2(1-z^{-8})U_e-(1-w^4)T_e\big]
=s_e\,2z^4(w-1)(z-1)^2(z+1)(z^2+1)R_e,
\tag{25}
$$

where $(s_1,s_3,s_5,s_7)=(-1,-1,1,1)$. Each $R_e$ is the sum of six positive monomials and six negative ones, specified in the following table by their pairs of exponents $(i,j)$ for $w^iz^j$. These lists, or direct multiplication in (25), are independently checkable with integer coefficients.

| $e$ | Positive pairs | Negative pairs |
|:--:|:--|:--|
| 1 | (3,6), (3,4), (3,1), (2,6), (2,1), (1,6) | (2,0), (1,5), (1,0), (0,5), (0,2), (0,0) |
| 3 | (3,6), (3,5), (3,4), (2,5), (2,4), (1,4) | (2,2), (1,2), (1,1), (0,2), (0,1), (0,0) |
| 5 | (2,4), (1,5), (1,4), (0,6), (0,5), (0,4) | (3,2), (3,1), (3,0), (2,2), (2,1), (1,2) |
| 7 | (2,6), (1,6), (1,1), (0,6), (0,4), (0,1) | (3,5), (3,2), (3,0), (2,5), (2,0), (1,0) |

Under the solution hypothesis, the left side in (25) vanishes in the cyclic group ring. We may extend scalars to $\mathbb C$ and evaluate at all $p$th roots: $z,z+1,z^2+1$ are never zero there (as $p$ is odd). After cancelling these factors, $(z-1)^2$ is nonzero at all roots other than 1; and $(w-1)R_e$ vanishes at 1 itself. Thus $(w-1)R_e=0$ in the ring.

We claim $R_e=0$ there. Put $d=\gcd(k,p)=\gcd(a,p)$. The original histogram $H$ has at least $p/2$ distinct digits by (8), while its actual digits, modulo $d$, belong to $\{0,1,2,3\}$. Therefore $p/2\leq4p/d$, so odd $d\leq7$. The equation $(w-1)R_e=0$ says its coefficients are constant on orbits of shifting the exponents by $k$ modulo $p$. These orbits have length $p/d>12$. But $R_e$ has at most twelve monomials, hence at most twelve nonzero coefficients even after passing to the cyclic ring. It must vanish.

It remains to solve a six-term multiset matching. A positive pair $(i,j)$ in the table must match some negative pair $(i',j')$ with

$$
(i-i')k\equiv j'-j\pmod p .
$$

Choose the first positive pair; no negative pair has the same first and second coordinates, and equal first coordinate alone cannot match since the second coordinates differ by at most 6. Thus a matching gives $u k\equiv v\pmod p$, $1\leq|u|\leq3$, $|v|\leq6$. For any other matched pair $u'k\equiv v'$, the determinant $uv'-u'v$ is divisible by $p$ and has absolute value at most 36, so it is zero. It follows that the two exponent multisets match exactly at the rational value $k_0=v/u$. Testing the finite candidates from the first positive pair gives

| $e$ | Candidates $k_0$ | Exact matching values |
|:--:|:--|:--|
| 1 | $-6,-3,-2,-4/3,-1/2,-1/3$ | none |
| 3 | $-4,-5/2,-2,-5/3,-4/3$ | $-2$ |
| 5 | $-2,2,3,4$ | $2$ |
| 7 | $-6,1,4,6$ | none |

This tiny check can equivalently be done by comparing the sorted multisets of the six values $i k_0+j$; the supplied verifier executes it with rational arithmetic. In the two exact matching cases, there is a positive pair with a unique rational negative mate and difference of first coordinates of absolute value 1: for $e=3$ the pair $(3,4)$ matches $(2,2)$, and for $e=5$ the pair $(2,4)$ matches $(3,2)$. Since any actual modular matching also gives a rational matching at $k_0$, the original modular equation for that pair forces $k\equiv k_0\pmod p$, not just a congruence multiplied by a possible nonunit. This last point is also checked by the verifier. Since $a\equiv4k$, the value $k=-2$ gives $a=p-8$ odd, inadmissible. The other value $k=2$ gives $a=8$. For $p\equiv5\pmod8$, $q=8p+4=4(2p+1)$ is in case 4 of the old theorem, with $(p-1)/4$ odd, and is admissible for the large $p$ here.

Finally, for $5\leq p\leq83$ odd, checking (4) for all 900 choices of even $a$ gives exactly the following 12 solutions $(p,a)$ with $q=ap+4$: $(5,0),(5,2),(7,2)$ and $(p,8)$ for $p=13,21,\ldots,77$ (step eight). The first two are case 1 ($q=4,14$); the third is case 3 ($q=18$). All the rest are case 4. The included exact enumeration checks these counts using integer floors, regardless of the previously reported finite checks of [1]. This completes the proof for residue 4 and Theorem 1.

# 7. Scope and reproducibility

The histogram reduction proves a strict equivalence, not a relaxation of the lattice-point hypothesis. The moment bound and the lifted odd-residue argument are infinite results. The latter works for arbitrary odd composite $p$ in the stated size range, by keeping track of the exact gcd and never dividing by a nonunit residue. The separate residue-4 argument uses a bounded cyclic-group certificate, with only the small explicitly enumerated sizes left over from its proof. The old Casson--Gordon cases are invoked for sufficiency only.

The supplementary program uses standard Python 3 facilities and exact integer/rational arithmetic. Run `python3 verify.py` and compare with `verification.txt`. It checks the finite residue-4 range, the polynomial identities and candidate matchings in Section 6, the histogram equivalence and moments at small parameters, and illustrative tests of the odd-residue lift. Numerical experiments are not substituted for the infinite arguments.

The original article, its older tools and tests, the unspecified private partial results, and the classical sawtooth independence theorem have been credited. A limited literature and public title/abstract search did not locate an exact prior claim covering the new stated sectors, but this is not an assertion of absolute priority, particularly in view of the private communication. The mathematical and computational checks are independent internal reviews, not external journal peer review.

# References

[1] M. Eisermann and C. Lamm, *For which triangles is Pick's formula almost correct?*, Experimental Mathematics 18(2) (2009), 187--191. DOI [10.1080/10586458.2009.10128895](https://doi.org/10.1080/10586458.2009.10128895). [arXiv:math/0602393v4](https://arxiv.org/abs/math/0602393v4), Definition 1.1, Theorem 2.1, Conjecture 4.1 and Remarks 4.3--4.6; [author PDF](https://pnp.mathematik.uni-stuttgart.de/igt/eiserm/publications/pick.pdf).

[2] P. Lisca, *Lens spaces, rational balls and the ribbon conjecture*, Geometry & Topology 11 (2007), 429--472. DOI [10.2140/gt.2007.11.429](https://doi.org/10.2140/gt.2007.11.429).

[3] R. I. Baykur, R. C. Kirby and D. Ruberman (eds.), *K3: A New Problem List in Low-Dimensional Topology*, American Mathematical Society (2026). [Author-preliminary version](https://bpb-us-e2.wpmucdn.com/websites.umass.edu/dist/b/22144/files/2026/04/K3-problem-list-watermarked.pdf), Problem 1.46(c), Remark (3), pp. 47--48, scribed by J. Greene and D. Ruberman.

[4] D. R. Morrison and G. Stevens, *Terminal quotient singularities in dimensions three and four*, Proceedings of the American Mathematical Society 90(1) (1984), 15--20. DOI [10.1090/S0002-9939-1984-0722406-4](https://doi.org/10.1090/S0002-9939-1984-0722406-4). [Author PDF](https://math.bu.edu/people/ghs/papers/Terminal_Quot_Singularities.pdf), Theorem 1.1 and Proposition 1.2, p. 16.
