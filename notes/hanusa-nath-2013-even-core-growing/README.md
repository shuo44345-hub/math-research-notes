---
title: "Two growing ranges of even self-conjugate core monotonicity"
lang: en
---

## 1. Statement and scope

Let \(S(n)\) be the number of self-conjugate partitions of the nonnegative integer \(n\), and let \(F_s(n)=sc_{2s}(n)\) count those with no hook divisible by \(2s\), for a positive integer \(s\). Both counts at \(n=0\) are one; counts at negative arguments are zero. Equivalently, a \(2s\)-core has no hook of length exactly \(2s\). Write \(\log\) for the natural logarithm.

Hanusa and Nath [1, Conjecture 1.1] conjecture \(F_{t+1}(n)>F_t(n)\) for
\[
 n\ge20,\qquad 6\le 2t\le2\lfloor n/4\rfloor-4.
 \tag{1}
\]
They prove the part \(2t>n/4\) [1, Theorem 1.3]. Their own Table 1 already contains the equality \(sc_{10}(40)=sc_{12}(40)=16\), which is an exception to the strict statement as printed: \((t,n)=(5,40)\) satisfies (1). We verify those previously tabulated values independently below. We make no priority claim for the numerical equality.

**Theorem.** In the domain (1), the following hold.

* If \(8t\le n<12t\) (equivalently, \(n/6<2t\le n/4\)), then \(F_{t+1}(n)\ge F_t(n)\), with equality exactly at \((t,n)=(5,40)\).
* If \(t\ge4\sqrt n\log n\), then \(F_{t+1}(n)>F_t(n)\). In particular this proves uniform strict monotonicity in the residual range \(4\sqrt n\log n\le t\le n/8\).

The first assertion is proved with a finite exact check below \(t=1000\) and a uniform argument thereafter. The second is entirely analytic. The result does not settle the whole weakly corrected conjecture for smaller growing parameters, nor does it address the odd-core conjecture.

## 2. Generating functions and signed coefficients

Set
\[
 E(q)=\prod_{j\ge1}(1-q^j),\qquad
 S(q)=\sum_{m\ge0}S(m)q^m=\prod_{j\ge1}(1+q^{2j-1}).
 \tag{2}
\]
The latter product is the classical diagonal-hook description of self-conjugate partitions: the main diagonal hook lengths form a partition into distinct odd parts, and determine the diagram.

We use the even core-quotient identity of Hanusa and Nath [1, Theorem 2.6, equation (2.3); see also Theorem 3.4]. A self-conjugate \(2s\)-quotient has \(s\) conjugate pairs of ordinary partitions; their total size is twice the total of one partition from each pair. Each quotient box contributes \(2s\) to the original size. Consequently the generating function for the self-conjugate partitions is the product of the even-core generating function and \(E(q^{4s})^{-s}\). Equivalently,
\[
 \sum_{m\ge0}F_s(m)q^m=S(q)E(q^{4s})^s.
 \tag{3}
\]
This identity, also given via the even-core generating function in [1, equation (2.2)] and [2, Theorem 13], is prior work, not a new counting formula.

For each positive integer \(s\), put
\[
 A_s(z)=\prod_{j\ge1}(1-z^j)^s
       =\sum_{j\ge0}a_{s,j}z^j .
\]
It follows from (3) that
\[
 F_s(n)=\sum_{j\ge0}a_{s,j}S(n-4sj).
 \tag{4}
\]
In particular,
\[
 a_{s,0}=1,\quad a_{s,1}=-s,\quad
 a_{s,2}=\binom{s}{2}-s=\frac{s(s-3)}2.
 \tag{5}
\]

We will need a simple uniform absolute coefficient bound:
\[
 |a_{s,j}|\le s(s+1)^{j-1}\qquad(j\ge1).
 \tag{6}
\]
To see it, replace each minus sign in the product by plus, and view its coefficient as the number of finite subsets of colored positive integers with \(s\) colors, total weight \(j\), each colored integer used at most once. Sorting such a subset by integer and then color gives an injection into all ordered compositions of \(j\) with each part assigned one of the \(s\) colors. With \(\ell\) parts there are \(\binom{j-1}{\ell-1}s^\ell\) such compositions. Summing over \(\ell\) gives (6).

## 3. A uniform four-step ratio for \(S(m)\)

We use an existing quantitative estimate for the ordinary partition numbers \(p(r)\). Banerjee, Paule, Radu and Zeng [3, Theorem 1.3] prove, for every integer \(r\ge1\),
\[
 \frac{e^{2\gamma\sqrt r}}{4\sqrt3\,r}
 \left(1-\frac1{2\sqrt r}\right)
 <p(r)<
 \frac{e^{2\gamma\sqrt r}}{4\sqrt3\,r}
 \left(1-\frac1{3\sqrt r}\right),
 \qquad \gamma=\frac{\pi}{\sqrt6}.
 \tag{7}
\]
We use \(p(0)=1\) and \(p(r)=0\) for negative integers. The elementary constants \(5/4<\gamma<4/3\) follow, for example, from \(25/8<\pi<22/7\) and \(12/5<\sqrt6<5/2\).

**Lemma 1.** For every integer \(r\ge2\),
\[
 \frac{p(r-1)}{p(r)}\le e^{-1/(2\sqrt r)}.
 \tag{8}
\]

For \(r\ge16\), (7) bounds the logarithm of the ratio above by
\[
 -\frac{2\gamma}{\sqrt r+\sqrt{r-1}}
 +\log\frac r{r-1}
 +\log\frac{1-1/(3\sqrt{r-1})}{1-1/(2\sqrt r)}.
\]
The first summand is at most \(-\gamma/\sqrt r<-5/(4\sqrt r)\).
The second is at most \(1/(r-1)\le4/(15\sqrt r)\), since \(\sqrt r/(r-1)\) decreases for \(r>1\). For the last summand use
\[
 \frac{1-1/(3\sqrt{r-1})}{1-1/(2\sqrt r)}
 \le 1+\frac{1/(6\sqrt r)}{1-1/(2\sqrt r)}
 \le1+\frac4{21\sqrt r}
\]
and \(\log(1+u)\le u\) for \(u\ge0\). The sum is less than
\[
 \frac{4/15+4/21-5/4}{\sqrt r}
 <-\frac1{2\sqrt r}.
\]
For \(2\le r\le15\), the integer checks
\[
 p(r)>p(r-1),\qquad
 4r\bigl(p(r)-p(r-1)\bigr)^2\ge p(r)^2
 \tag{9}
\]
imply \(p(r-1)/p(r)\le1-1/(2\sqrt r)\le e^{-1/(2\sqrt r)}\). The fourteen checks (9) are included in the reproducible finite certificate in Section 6. This proves the lemma.

To transfer (8) to \(S\), write \(T_j=j(j+1)/2\). The classical Gauss triangular-number identity gives
\[
 \Theta(q):=\sum_{j\ge0}q^{T_j}=\frac{E(q^2)^2}{E(q)}.
\]
Indeed, the Jacobi triple product at unit auxiliary variable gives \(2\Theta(q)=2E(q)\prod_{j\ge1}(1+q^j)^2\), which is the stated formula. Simplifying (2) by separating even and odd factors then yields
\[
 S(q)=\frac{E(q^2)^2}{E(q)E(q^4)}
     =\Theta(q)\sum_{r\ge0}p(r)q^{4r}.
 \tag{10}
\]
Thus for \(m\ge0\)
\[
 S(m)=\sum_{\substack{j\ge0,\ T_j\le m\\T_j\equiv m\pmod 4}}
       p\left(\frac{m-T_j}4\right).
 \tag{11}
\]

**Lemma 2.** For every integer \(m\ge8\),
\[
 S(m-4)\le\left(1-\frac1{2\sqrt m}\right)S(m).
 \tag{12}
\]

In (11) for \(m-4\) we can use the same index set as for \(m\), with \(p(r-1)=0\) when \(r=0\). For each term with \(r=(m-T_j)/4\ge2\), (8) implies \(p(r-1)\le e^{-1/\sqrt m}p(r)\), since \(r\le m/4\). The term with \(r=0\) satisfies the same inequality. The only remaining possibility is \(r=1\), where \(p(0)=p(1)=1\). At most one triangular number equals \(m-4\), so its extra contribution compared with the bound \(e^{-1/\sqrt m}p(1)\) is at most \(1-e^{-1/\sqrt m}\). Hence
\[
 S(m-4)\le S(m)-(1-e^{-1/\sqrt m})(S(m)-1).
 \tag{13}
\]
For \(m\ge18\), one triangular number \(T\) among \(0,1,3,6\) has the same residue modulo four as \(m\). The corresponding \(r\ge3\), so \(S(m)\ge p(3)=3\), using the injection obtained by appending a part one to an ordinary partition. For \(12\le m\le17\) the same bound \(S(m)\ge3\) is checked directly in Section 6. If \(m\ge12\), put \(u=1/\sqrt m<1/3\). The inequality \(1-e^{-u}\ge u-u^2/2\) for \(u\ge0\) implies by (13)
\[
 \frac{S(m)-S(m-4)}{S(m)}
 \ge(1-e^{-u})\left(1-\frac1{S(m)}\right)
 \ge\frac56 u\cdot\frac23>\frac u2.
\]
Finally \(S(m)=2\) and \(S(m-4)=1\) for \(8\le m\le11\), which proves (12) there as well. Lemma 2 is an order-\(1/\sqrt m\) relative gap, compared with the order-\(1/m\) bound in [1, Lemma 2.8]. The argument derives it from the later ordinary partition estimates (7).

## 4. Uniform exponential bounds and the growing range

**Lemma 3.** For every integer \(y\ge0\), and for every integer \(x\ge64\), respectively,
\[
 S(y)\le e^{\gamma\sqrt y},\qquad
 S(x)>\frac{e^{\gamma\sqrt x-1}}{4x}.
 \tag{14}
\]

For the upper bound at \(y>0\), set \(q=e^{-h}\), \(h>0\). The function \(f(u)=\log(1+e^{-u})\) is convex. The midpoint integral inequality on every interval \([2(j-1)h,2jh]\) gives
\[
 \log S(e^{-h})
 =\sum_{j\ge1}f((2j-1)h)
 \le\frac1{2h}\int_0^\infty f(u)\,du
 =\frac{\pi^2}{24h}.
\]
The last integral equals \(\pi^2/12\) by expanding the logarithm and integrating: the absolute integrals of the resulting series sum to \(\sum_{k\ge1}1/k^2<\infty\). Since the coefficients of \(S(q)\) are nonnegative, \(S(y)\le \exp(hy+\pi^2/(24h))\). Choosing \(h=\pi/\sqrt{24y}\) gives the first inequality in (14); the \(y=0\) case is \(S(0)=1\).

For the lower bound choose \(T\in\{0,1,3,6\}\) with \(T\equiv x\pmod4\). The term \(r=(x-T)/4\ge1\) in (11) and (7) give
\[
 S(x)\ge p(r)>
 \frac{e^{\gamma\sqrt{x-T}}}{\sqrt3(x-T)}
       \left(1-\frac1{2\sqrt r}\right)
 \ge\frac{e^{\gamma\sqrt{x-T}}}{2\sqrt3\,x}.
\]
For \(x\ge64\),
\[
 \gamma(\sqrt x-\sqrt{x-T})
 \le\frac{(4/3)\,6}{8+\sqrt{58}}<1 .
\]
As \(2\sqrt3<4\), this yields (14).

We now prove the second statement of the theorem. The case \(2t>n/4\) is already [1, Theorem 1.3], so consider \(8t\le n\). Assume \(t\ge4\sqrt n\log n\). These two inequalities force \(n>128\): for \(20\le n\le128\), one has \(\sqrt n<12<32\log n\), whereas \(t\le n/8\) and the lower bound on \(t\) would imply \(\sqrt n\ge32\log n\).

Put \(x=n-4t\), so \(x\ge n/2>64\). Separating the constant and linear terms of (4) gives
\[
 F_{t+1}(n)-F_t(n)
 =t S(x)-(t+1)S(x-4)+R,
 \tag{15}
\]
where \(R\) is the signed difference of the sums over \(j\ge2\) for \(s=t+1\) and \(s=t\). Lemma 2 gives
\[
 \begin{aligned}
 t S(x)-(t+1)S(x-4)
 &\ge \left(\frac{t+1}{2\sqrt x}-1\right)S(x)\\
 &>\frac{t}{4\sqrt n}S(x).
 \end{aligned}
 \tag{16}
\]
For the strict step, \(t>4\sqrt n\) follows from \(\log n>1\), and \(x\le n\).

For \(s\in\{t,t+1\}\) and \(j\ge2\), let \(z=n-4sj\). If \(z<0\) the corresponding term vanishes. Otherwise \(0\le z\le x-4t(j-1)\) and
\[
 \sqrt x-\sqrt z
 =\frac{x-z}{\sqrt x+\sqrt z}
 \ge\frac{2t(j-1)}{\sqrt n}.
\]
Using (14) even when \(z=0\) or another bounded nonnegative integer gives
\[
 \frac{S(z)}{S(x)}
 \le 4 e n\,\exp\left(-\frac{2\gamma t(j-1)}{\sqrt n}\right).
 \tag{17}
\]
There is no uniform-asymptotic assumption on the residual arguments \(z\). Define
\[
 \rho=(t+2)\exp\left(-\frac{2\gamma t}{\sqrt n}\right)
 \le n^{\,1-8\gamma}\le n^{-9},
 \tag{18}
\]
using \(t+2\le n\), the assumed logarithmic lower bound, and \(\gamma>5/4\). Combining (6) and (17), for the two entire higher-order sums,
\[
 \frac{|R|}{S(x)}
 \le 4 e n(2t+1)\sum_{j\ge2}\rho^{j-1}
 \le 8 e n(t+1)\frac{n^{-9}}{1-n^{-9}} .
 \tag{19}
\]
The ratio of this bound to \(t/(4\sqrt n)\) is at most
\[
 \frac{32 e(1+1/t)n^{-15/2}}{1-n^{-9}}
 <256 n^{-15/2}<1,
\]
using \(t\ge3,\ e<3,\ n\ge20\). Now (15)--(16) show strict positivity. This proves the uniform growing range.

## 5. The full two-term band

Suppose \(t\ge3\) and \(8t\le n<12t\); these conditions imply (1). Define
\[
 x=n-4t,\qquad y=n-8t,\qquad 0\le y<4t,\qquad x=y+4t .
\]
By (4)--(5), all powers \(j\ge3\) vanish for both \(s=t\) and \(s=t+1\). We obtain the exact identity
\[
 \begin{aligned}
 F_{t+1}(n)-F_t(n)
 ={}&t S(x)-(t+1)S(x-4)\\
 &+\frac{(t+1)(t-2)}2 S(y-8)
   -\frac{t(t-3)}2 S(y).
 \end{aligned}
 \tag{20}
\]
The convention \(S(m)=0\) for \(m<0\) makes this valid also when \(n<8(t+1)\), or when \(y=0\). In particular the first term on the second line is nonnegative.

For \(t\ge1000\), Lemma 2 and \(x<8t\) show
\[
 t S(x)-(t+1)S(x-4)
 \ge\left(\frac{t+1}{2\sqrt x}-1\right)S(x)>S(x),
 \tag{21}
\]
since \(t>128\) implies \(t/(2\sqrt{8t})>2\). Moreover, \(x\ge4t\ge4000\) permits the use of Lemma 3. The function \(\sqrt{y+4t}-\sqrt y\) decreases for \(y>0\), is continuous at zero, and is at least \((\sqrt8-2)\sqrt t\) for \(0\le y\le4t\). Since \(\gamma>5/4\) and \(\sqrt8>14/5\), it follows that
\[
 \gamma(\sqrt x-\sqrt y)>\sqrt t.
\]
Using (14) we therefore have, including when \(S(y)=0\),
\[
 S(x)>\frac{e^{\sqrt t-1}}{32t}\,S(y).
 \tag{22}
\]
To verify the numerical bound \(e^{\sqrt t-1}/(32t)>8t^2\), note that \(\sqrt t-1-3\log t\) is increasing for \(t>36\). At \(t=1000\), \(\sqrt t-1>30\), and the exact integer inequality
\[
 8^{30}>256\cdot1000^3\cdot3^{30}
\]
implies \(e^{30}>(8/3)^{30}>256\cdot1000^3\). Thus the scalar bound holds for every \(t\ge1000\), and (22) implies \(S(x)>8t^2S(y)\), also if \(S(y)=0\). Equations (20)--(22) now imply strict positivity, even on dropping the nonnegative \(S(y-8)\) term.

It remains to check \(3\le t\le999\) in this band. The exact finite certificate described in the next section checks every such pair, without using numerical asymptotics. It finds all differences positive except for \((t,n)=(5,40)\), where the difference is zero. This completes the proof of the first statement.

## 6. Finite certificate and the previously tabulated equality

The accompanying `verify.py` uses integer arithmetic only. Put \(N=12\cdot999-1=11987\). Starting with \(P[0]=1\) and all other entries zero, for each integer \(d=1,\ldots,\lfloor N/4\rfloor\), add \(P[k-d]\) to \(P[k]\) for \(k=d,d+1,\ldots,\lfloor N/4\rfloor\) in increasing order. The invariant after processing \(d\) is that \(P[k]\) counts partitions of \(k\) using parts at most \(d\); repeated use of part \(d\) is allowed by increasing order. Thus the final values are exactly \(p(k)\).

To build \(S\), set all entries to zero, and for each \(T_j\le N\), add \(P[(m-T_j)/4]\) to \(S[m]\) at \(m=T_j,T_j+4,\ldots\le N\). This is exactly (11). All entries read in (20) are either at indices between zero and \(N\) or the prescribed zero at a negative argument. A separate small direct product check of (2) through degree 256 corroborates the coefficient construction. The code checks (9) for \(2\le r\le15\), and the values needed in Lemma 2 for \(8\le m\le17\).

The double loop in the certificate runs through
\[
 \sum_{t=3}^{999}4t=1,997,988
\]
integer pairs, each exactly once. For each, it computes the exact expression (20), checks positivity or records a nonpositive difference. Its exact output records 1,997,987 positive differences, one zero, and no negative difference. The sole zero has \((t,n)=(5,40)\).

At that pair, the values \(S(40)=46\), \(S(20)=7\), \(S(16)=5\), and \(S(0)=1\) give
\[
 F_5(40)=46-5\cdot7+5=16,\qquad
 F_6(40)=46-6\cdot5=16 .
\]
For an independent direct check, the program enumerates every distinct odd partition of 40 as decreasing diagonal hook lengths \(\delta_1>\cdots>\delta_d\). The first \(d\) row lengths of the corresponding self-conjugate diagram are \(i+(\delta_i-1)/2\), \(1\le i\le d\); row \(k>d\) contains one box for each of these first \(d\) columns reaching row \(k\). This gives the unique symmetric diagram. For every reconstructed shape the program verifies total size 40 and that its row and column lengths agree. It then checks all boxes \((i,j)\) using the hook length \(\lambda_i+\lambda_j-i-j+1\) for a symmetric diagram and one-based indices. Of the 46 diagrams, six are both 10- and 12-cores, ten are 10-cores only, ten are 12-cores only, and twenty are neither. These counts confirm the equality without the two-term expansion.

For clarity, the equality is not a newly computed datum in the literature. The original authors' arXiv v2, Table 1 on p. 15, already lists 16 in both the \(10\)-core and \(12\)-core rows at column \(n=40\). Their Table 2 on p. 16 appears inconsistent with these entries (the \(12-10\) row at \(n=40\) shows 9, while the entry in the \(10-8\) row is 0). We use neither difference-table entry to infer the equality. The exact generating-function and direct enumeration results agree with Table 1. We do not infer authorial intent or claim first discovery of this strict-statement exception.

## 7. Relation to earlier work

The identities (2)--(5), including the even-core expansion, are classical or explicitly follow from [1]. Hanusa and Nath's Theorem 1.3 proves the original region \(2t>n/4\), and their Lemmas 2.7--2.8 provide bounds on the growth of the self-conjugate partition numbers. The present two-term band is the next region, including the boundary \(2t=n/4\) excluded by that theorem. Its sole equality in this band is an already-tabulated numerical exception, not a claim of a new counterexample value.

Alpoge [2, Theorem 2] proves eventual strict monotonicity for each fixed core modulus at least 9, or equal to 6 or 8, with an effective modulus-dependent threshold; Theorem 3 gives modulus-dependent asymptotic estimates. His Theorem 12 proves \(sc_{\lfloor\alpha n\rfloor}(n)/sc(n)\to1\) for each fixed \(0<\alpha<1\), using the earlier quotient identities and growth of \(sc(n)\). That proportion result does not compare the adjacent core counts. The present second assertion gives a uniform sign result for varying even moduli, rather than a fixed-modulus eventual result or a limiting proportion. Kim [4] states Alpoge's fixed-modulus result in Theorem 1.1 and generalizes fixed-parameter asymptotic inequalities to asymmetric core partitions; it is distinct from the uniform range above.

We have used [3, Theorem 1.3] for the quantitative partition-number estimate, not reproved it. The remaining arguments and the explicit finite-band certificate are given here. Bounded searches of relevant literature, public claim titles and abstracts, and GitHub did not identify the same uniform and two-term sign results. This is an internally checked research note, not a claim of absolute priority or external peer review.

## References

[1] Christopher R. H. Hanusa and Rishi Nath, *The number of self-conjugate core partitions*, Journal of Number Theory 133 (2013), 751--768. DOI: [10.1016/j.jnt.2012.08.017](https://doi.org/10.1016/j.jnt.2012.08.017). Author preprint [arXiv:1201.6629v2](https://arxiv.org/pdf/1201.6629v2), especially Conjecture 1.1, Theorem 1.3, Theorem 2.6, Lemma 2.8, Theorem 3.4, and Tables 1--2.

[2] Levent Alpoge, *Self-conjugate core partitions and modular forms*, Journal of Number Theory 140 (2014), 60--92. DOI: [10.1016/j.jnt.2014.01.010](https://doi.org/10.1016/j.jnt.2014.01.010). Author preprint [arXiv:1307.0158v3](https://arxiv.org/pdf/1307.0158v3), especially Theorems 2, 3, 12, 13 and 20.

[3] Koustav Banerjee, Peter Paule, Cristian-Silviu Radu and WenHuan Zeng, *New inequalities for p(n) and log p(n)*, The Ramanujan Journal 61 (2023), 1295--1338. [10.1007/s11139-022-00653-6](https://link.springer.com/article/10.1007/s11139-022-00653-6), Theorem 1.3.

[4] Eunmi Kim, *Stanton type inequality for s-asymmetric t-core partitions*, Journal of Number Theory 288 (2026), 1--13. DOI: [10.1016/j.jnt.2026.03.007](https://doi.org/10.1016/j.jnt.2026.03.007).
