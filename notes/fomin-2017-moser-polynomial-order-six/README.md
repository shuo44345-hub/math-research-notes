---
title: "The sixth-order case of Fomin's integer-root conjecture for Moser polynomials"
subtitle: "An effective valuation argument and a finite exact certificate"
date: "2027-01-02"
---

## Abstract

For integers \(s,k\geq1\), the Moser polynomial is
\[
 F_{s,k}(n)=\sum_{j=1}^s(-1)^{j-1}j^{k-1}\binom{n}{s-j}.
\]
Fomin conjectures that for every \(s>3\), an integer root of \(F_{s,k}\) can occur only when \(k\leq 2s-1\). We establish this assertion for \(s=6\), proving that \(F_{6,k}(n)\ne0\) for every integer \(n\) and every integer \(k>11\). The proof obtains an explicit effective large-\(k\) exclusion using valuations at two and three and elementary sign estimates. The remaining finite range is settled by an exhaustive integer-arithmetic certificate on the divisors of the constant coefficient of a monic polynomial. This verifies \(k_{\max}(6)=11\), using the previously known root at \(n=12,k=11\). It does not settle the conjecture for all \(s>3\), nor determine the full multiset-recovery problem of order six.

## 1. The conjecture and known results

Leo Moser's 1957 multiset-recovery problem asks when a multiset of \(n\) numbers is uniquely determined by the multiset of all its \(s\)-term sums. In the power-sum method, the highest power sum in the corresponding triangular identity has coefficient \(F_{s,k}(n)\). For the precise formula and the Moser polynomial terminology, see Fomin [1, Theorem 4.1 and equation (3)] and [4]. We use \(\binom{n}{d}=n(n-1)\cdots(n-d+1)/d!\) as a polynomial in \(n\) for every nonnegative integer \(d\), with \(\binom{n}{0}=1\).

Nonvanishing for the range \(1\leq k\leq n\) is sufficient for the reconstruction procedure. But the integer-root question is stronger: it concerns every positive integer index \(k\), without the restriction \(k\leq n\). Fomin [1, Conjecture 7.5, printed p. 16] conjectures
\[
 k_{\max}(s)=2s-1\qquad(s>3),
\]
where this means that the polynomial \(F_{s,k}(n)\) in \(n\) has no integer root if \(k>2s-1\), with equality in the upper threshold witnessed by an integer root at \(k=2s-1\). The latter direction was already established in [1, Proposition 6.1 and Corollary 6.2]: specifically \(F_{s,2s-1}(2s)=0\).

The old work of Gordon, Fraenkel and Straus [2, Sections 3--4] gives the necessary Diophantine equation in this form. Their analysis of its real roots and application of Ridout's theorem proves finiteness for fixed \(s>2\), but does not give the precise effective bound on the indices in the present conjecture. Their divisibility observation \(n\mid(s-1)!s^{k-1}\) for positive integral roots is also known and is used in our proof. The small-order multiset-recovery classifications and the many finite computations in this area must be distinguished from the unrestricted-index integer-root claim. In particular, the theorem of Amdeberhan and Zeleke [3, p. 255] for order five explicitly concerns indices up to the multiset length, and Fomin [1, p. 9] records the old exclusion of positive roots in order four for indices \(k>7\). Fomin [1, Section 6] also reports a finite census for \(s\leq200\), \(k\leq1000\), confirming the conjectured upper threshold over that range. Those computations are not a bound valid for arbitrary \(k\).

As recently as September 2026, Sun [5, Section 5, p. 13] explicitly notes that for \(s\geq6\) the integer zero sets remain incompletely understood, and that Fomin's general conjectured bound on \(k\) remains unproved. That paper primarily studies a related but distinct problem of elementary symmetric partitions; its reconstruction root sets use \(k\leq n\).

Here we obtain the exact threshold for the first order beyond five using an effective elementary argument for the infinite tail, followed by a finite exact computation. The finite range itself lies within Fomin's earlier reported census; we reproduce it independently as a certificate of the only cases not eliminated by the tail argument. It is the unbounded-index exclusion that is the point of the present result.

## 2. The result and the monic equation

**Theorem 1.** For every integer \(k\geq12\) and every integer \(n\), we have \(F_{6,k}(n)\ne0\). Consequently \(k_{\max}(6)=11\).

Set \(t=k-1\), so that \(t\geq11\). For \(n<0\), the sign of \(\binom{n}{6-j}\) is \((-1)^{6-j}\), because
\[
 \binom{n}{d}=(-1)^d\binom{-n+d-1}{d}.
\]
Thus every summand in \(F_{6,k}(n)\) is strictly negative: the product of its two signs is \((-1)^{j-1+6-j}=-1\). For \(n=0\), all terms vanish except the last term, which is \(-6^t\). This leaves only positive integer \(n\).

Throughout the rest of the proof write
\[
 T=2^t,\qquad U=3^t,\qquad V=5^t.
\]
Then
\[
 F_{6,k}(n)=\binom n5-T\binom n4+U\binom n3
                -T^2\binom n2+Vn-TU.
\]
Multiplying by \(5!=120\) gives the monic polynomial
\[
\begin{aligned}
 P_t(n)={}&n^5-(5T+10)n^4+(30T+20U+35)n^3\\
 &-(60T^2+55T+60U+50)n^2\\
 &+(60T^2+30T+40U+120V+24)n-120TU .
\end{aligned}
\qquad\text{(1)}
\]
Equivalently, collecting successive terms in the falling-factorial expression gives
\[
\begin{aligned}
 P_t(n)={}&n(n-1)(n-2)(n-3)(n-4-5T)\\
 &+20U n(n-1)\left(n-2-\frac{3T^2}{U}\right)\\
 &+120V\left(n-\frac{TU}{V}\right).
\end{aligned}
\qquad\text{(2)}
\]
The equivalence of (1), (2), and \(120F_{6,k}\) follows by expanding the products. Both forms will be useful.

Any positive integer root of the monic polynomial (1) divides the absolute value of its constant coefficient. Therefore every positive integer root has the form
\[
 n=2^\alpha3^\beta5^\gamma,\qquad
 0\leq\alpha\leq t+3,\quad
 0\leq\beta\leq t+1,\quad
 0\leq\gamma\leq1.
 \qquad\text{(3)}
\]
This is the specialization of the known general root-divisibility observation to order six.

## 3. Valuation restrictions

For an integer \(z\ne0\), let \(v_p(z)\) be the exponent of a prime \(p\) in its factorization; put \(v_p(0)=+\infty\). We use the elementary fact that a sum of integers cannot be zero if one summand has strictly smaller \(p\)-adic valuation than all the others: dividing by that lowest power of \(p\) gives a nonzero residue modulo \(p\).

Write \(C_i\) for the coefficient of \(n^i\) in (1), in particular
\[
 C_0=-120TU,\quad C_1=60T^2+30T+40U+120V+24,\quad
 C_2=-60T^2-55T-60U-50.
\]

### 3.1. The prime two

For \(t\geq11\), the first two terms \(60T^2,30T\) of \(C_1\) are divisible by \(16\). The other three, after division by eight, sum to an odd number, since \(5U+15V+3\) is odd. Thus
\[
 v_2(C_1)=3,\quad v_2(C_2)\geq1,\quad v_2(C_0)=t+3.
\]
All remaining coefficients are integers. If \(\alpha=v_2(n)>2\), the linear term \(C_1n\) has valuation \(3+\alpha\), while the quadratic term has valuation at least \(1+2\alpha>3+\alpha\), and every term of degree at least three has valuation at least \(3\alpha>3+\alpha\). Consequently, in the zero sum (1), the constant term must have the same valuation as the linear term, which forces \(\alpha=t\).

This proves the restriction
\[
 \boxed{\ \alpha\leq2\quad\text{or}\quad\alpha=t.\ }
 \qquad\text{(4)}
\]

### 3.2. The prime three when \(t\) is odd

We always have \(v_3(C_0)=t+1\). For odd \(t\), division of \(C_1\) by three gives
\[
 \frac{C_1}{3}=20\cdot4^t+10\cdot2^t+40\cdot3^{t-1}
                   +40\cdot5^t+8\equiv2\pmod3.
\]
Thus \(v_3(C_1)=1\). If \(\beta=v_3(n)>1\), then the linear term has valuation \(1+\beta<2\beta\), and every nonlinear term has valuation at least \(2\beta\). The constant term must therefore tie with the linear term, giving \(\beta=t\). In short, for odd \(t\),
\[
 \boxed{\ \beta\leq1\quad\text{or}\quad\beta=t.\ }
 \qquad\text{(5)}
\]

### 3.3. The prime three when \(t\) is even

Put \(u=t+1\), an odd integer, and write \(u=3^ev\) with \(e=v_3(u)\) and \(3\nmid v\). We will calculate \(v_3(C_1)\) exactly. First observe that
\[
 C_1=3\left[8(1+5^u)+5(2^u+4^u)\right]+40\cdot3^t.
 \qquad\text{(6)}
\]
For any integer \(A\) the following elementary congruence holds:
\[
 (1+3A)^{3^ev}\equiv1+3^{e+1}Av\pmod{3^{e+2}}.
 \qquad\text{(7)}
\]
To prove it, induction by cubing gives \((1+3A)^{3^e}\equiv1+3^{e+1}A\pmod{3^{e+2}}\). In the induction step, the terms of order at least two in the cube have valuation at least \(e+3\); the first-order term is as required. Raising the result to the positive power \(v\) gives (7) by binomial expansion.

As \(u\) is odd, \(1+5^u=1-(-5)^u\), with \(-5=1-6\). Taking \(A=-2\) in (7) gives
\[
 \frac{1+5^u}{3^{e+1}}\equiv2v\pmod3.
\]
Likewise,
\[
 2^u+4^u=2^u(1+2^u)=2^u(1-(-2)^u),
\]
and \(-2=1-3\). Taking \(A=-1\) in (7) and using \(2^u\equiv-1\pmod3\) gives
\[
 \frac{2^u+4^u}{3^{e+1}}\equiv-v\pmod3.
\]
The bracket in (6) is therefore divisible by \(3^{e+1}\), and after division by this power its residue is
\[
 8(2v)+5(-v)=11v\not\equiv0\pmod3.
\]
The first summand on the right of (6) has valuation exactly \(e+2\). We have \(e+2<t\): for \(e\geq1\), \(3e\leq3^e\leq t+1\) and \((t+1)/3+2<t\) for \(t\geq11\); the case \(e=0\) is immediate. Since the second summand has valuation \(t\), there is no cancellation of the first. This proves
\[
 v_3(C_1)=e+2 .
 \qquad\text{(8)}
\]

For even \(t\), we also have \(v_3(C_2)\geq1\), since \(2^t\equiv1\pmod3\) and \(50+55\equiv0\pmod3\). Suppose that \(\beta>e+1\). The linear term in (1) has valuation \(e+2+\beta\), while the quadratic term has valuation at least \(1+2\beta>e+2+\beta\). Every term of higher degree has valuation at least \(3\beta>e+2+\beta\), since \(2\beta>e+2\). Thus the constant term must again tie with the linear term, forcing \(\beta=t-1-e\).

For even \(t\) we conclude
\[
 \boxed{\ \beta\leq e+1\quad\text{or}\quad\beta=t-1-e,
           \qquad e=v_3(t+1).\ }
 \qquad\text{(9)}
\]
These alternatives are necessary conditions only. It is not asserted that each value of an exponent listed in (4), (5) or (9) actually occurs.

## 4. Effective exclusion for \(t\geq100\)

We now prove that no positive integer root can occur for \(t\geq100\). Nothing in this section assumes a finite upper search bound on \(t\).

### 4.1. An overall upper bound on \(n\)

For \(n\geq6T\), the first line of (2) is strictly positive, since \(n-4-5T\geq T-4>0\). The second line is also strictly positive: \(T^2/U=(4/3)^t<T\), so \(n-2-3T^2/U>0\). Finally \(TU/V=(6/5)^t<T\), giving positivity of the last line. Thus \(P_t(n)>0\) whenever \(n\geq6T\).

Every hypothetical positive root must satisfy
\[
 n<6T.
 \qquad\text{(10)}
\]

### 4.2. Excluding \(\alpha=t\)

Suppose \(\alpha=t\). By (3) and (10) the ratio \(n/T\) is a positive integer of the form \(3^\beta5^\gamma<6\). Only \(1,3,5\) are possible.

First consider \(T\leq n\leq3T\); these are the bounds needed for the ratios one and three. Divide (2) by the positive product \(n(n-1)(n-2)(n-3)\), and discard the negative contributions of the two later lines. The resulting upper estimate is
\[
 \frac{P_t(n)}{n(n-1)(n-2)(n-3)}
 \leq-2T-4+\frac{20U}{n-3}
                 +\frac{120V}{(n-1)(n-2)(n-3)}.
\]
Because \(T\geq6\) and \(n\geq T\), all three factors \(n-1,n-2,n-3\) are at least \(T/2\). Hence this upper bound is at most
\[
 -2T-4+T\left(40(3/4)^t+960(5/16)^t\right)<0.
\]
The last estimate holds for all \(t\geq100\): the expression in parentheses is strictly decreasing and its value at \(100\) is below one. In exact integer arithmetic this base check is
\[
 40\cdot 3^{100}16^{100}
   +960\cdot 5^{100}4^{100}<4^{100}16^{100}.
 \qquad\text{(11)}
\]

It remains to consider \(n=5T\). Combining the first two lines of (2) and dividing them by \(4n(n-1)(n-2)\) gives
\[
 -(n-3)+5U-\frac{15T^2}{n-2}.
\]
Since \(n-2\geq4T\), this exceeds \(5U-\frac{35}{4}T>0\), using \(U/T=(3/2)^t>9/4\). The last line of (2) is again positive. Thus \(P_t(5T)>0\), and none of the three possible ratios is a root. By (4), we now have
\[
 \alpha\leq2.
 \qquad\text{(12)}
\]

### 4.3. Excluding the large alternatives for \(\beta\)

For both parities define \(e=v_3(t+1)\). Suppose the large alternative in (5) or (9) holds, so that \(\beta=t\) when \(t\) is odd or \(\beta=t-1-e\) when \(t\) is even. In either case
\[
 n\geq3^{t-1-e}\geq\frac{3^{t-1}}{t+1}>6T .
\]
The middle inequality follows from \(3^e\leq t+1\). At \(t=100\), the strict last inequality is the integer check
\[
 3^{99}>6\cdot101\cdot 2^{100}.
 \qquad\text{(13)}
\]
It persists for every larger \(t\), since the ratio of \((3/2)^t/(t+1)\) at consecutive indices is \(3(t+1)/(2(t+2))>1\). This contradicts (10).

Therefore the only remaining alternatives are
\[
 \alpha\leq2,\qquad \beta\leq e+1,\qquad \gamma\leq1 .
\]
For odd \(t\) this uses \(\beta\leq1\leq e+1\). Inserting these restrictions into (3) gives
\[
 1\leq n\leq4\cdot5\cdot3^{e+1}\leq60(t+1)=:B_t.
 \qquad\text{(14)}
\]

### 4.4. Excluding the remaining small values of \(n\)

For a positive integer \(n\) and every nonnegative integer \(d\), the binomial coefficient \(\binom nd\) is nonnegative, and \(\binom nd\leq n^d/d!\). Omit the negative terms \(-T\binom n4\) and \(-T^2\binom n2\) in the expression for \(F_{6,k}\), and use (14) to bound the three positive terms. Dividing by \(6^t=TU\) gives
\[
 \frac{F_{6,k}(n)}{6^t}\leq
   \frac{B_t^5}{120\cdot6^t}
   +\frac{B_t^3}{6\cdot2^t}
   +B_t(5/6)^t-1.
 \qquad\text{(15)}
\]
At \(t=100\) we have \(B_t=6060\), and
\[
 6060^5+20\cdot3^{100}\cdot6060^3
          +120\cdot5^{100}\cdot6060<120\cdot6^{100}.
 \qquad\text{(16)}
\]
This strictly bounds the sum of the three positive terms in (15) by one at that index. Each of these three terms decreases for all subsequent indices: the ratio at consecutive indices is bounded above by
\[
 \left(\frac{102}{101}\right)^5\frac56<1.
 \qquad\text{(17)}
\]
Here (17) follows from \(5\cdot102^5<6\cdot101^5\). Thus the right-hand side of (15) is strictly negative for every \(t\geq100\). This eliminates the last possible class and proves that \(P_t\) has no integer root in the infinite tail.

All base inequalities (11), (13), (16), (17) are comparisons between explicit positive integers; no approximate logarithms or limiting estimates are required. They are independently recalculated by the supplied exact arithmetic program.

## 5. The finite certificate for \(11\leq t\leq99\)

It remains to check only the explicit finite range in \(t\) outside the effective proof above. We use the full divisor condition (3), without filtering by the stronger valuation restrictions (4), (5) or (9), so no delicate valuation logic is needed in this finite part.

For each \(t\) from \(11\) to \(99\), and each triple of integers
\[
 0\leq\alpha\leq t+3,\quad 0\leq\beta\leq t+1,\quad
 0\leq\gamma\leq1,
\]
evaluate (1) at \(n=2^\alpha3^\beta5^\gamma\) by Horner's rule. The number of triples for a particular \(t\) is \(2(t+4)(t+2)\), and they yield distinct positive integers by unique factorization. The total is
\[
 \sum_{t=11}^{99}2(t+4)(t+2)=716094.
\]
In particular, the enumeration contains every positive integer root candidate; it does not search \(n\) only up to a chosen numerical cutoff.

The complete algorithm for the decisive part of the certificate is the following (the accompanying executable includes additional checks):

~~~python
for t in range(11, 100):
    T, U, V = 2**t, 3**t, 5**t
    coefficients = (
        1, -5*T-10, 30*T+20*U+35,
        -60*T*T-55*T-60*U-50,
        60*T*T+30*T+40*U+120*V+24, -120*T*U
    )
    for alpha in range(t+4):
        for beta in range(t+2):
            for gamma in range(2):
                n = 2**alpha * 3**beta * 5**gamma
                value = 0
                for c in coefficients:
                    value = value*n+c
                assert value != 0
~~~

All of the 716094 evaluations are nonzero. The minimum absolute value of \(P_t(n)\) over this enumerated set is \(763002240\), attained, in particular, at \(t=12,n=16\). The standalone Python verifier in this directory makes this finite certificate fully reproducible using arbitrary-precision integers. It also cross-checks each Horner evaluation against the original falling-factorial expression \(120F_{6,k}(n)\), and verifies the total count.

This part of the proof is computer-assisted, in the limited and explicit sense of an exhaustive deterministic integer arithmetic check after a proved effective bound on \(t\) and a proved complete list of candidates in \(n\). It is not an extrapolation from a finite experiment to an unbounded exponent. The unbounded range was proved in Section 4.

Combining the finite certificate, the effective tail and the \(n\leq0\) argument completes the assertion of Theorem 1 for all \(k>11\) and all integer \(n\). To see the exact threshold, we use the previously known \(F_{6,11}(12)=0\) from [1, Corollary 6.2]. This value is also checked directly by the verifier. Hence \(k_{\max}(6)=11\). \(\square\)

## 6. Scope and verification

The proof establishes Fomin's exact integer-root upper threshold for order six, including indices \(k>n\). It does not give such a threshold for higher orders or for every \(s>3\), and it does not infer that every possible root of a Moser polynomial corresponds to a pair of distinct multisets with the same multiset of sums. In particular, it makes no claim to classify the still unsettled singular pairs of order six. Older fixed-order finiteness and finite computations are credited rather than presented as new.

The bounded source check as of 2027-01-02 included the original conjecture, the classical papers giving the Diophantine criterion and fixed-order finiteness, later known small-order cases, and the 2026 work on elementary symmetric partitions. It also included a scoped GitHub search and fixed relevant file reads. One related proof file [6] uses finite tests of the Moser pivots through \(k=n\) in the specific cases \((n,s)=(27,6),(32,10)\), along with other reconstruction techniques; this is not an unbounded-index exclusion. A separate proof dossier [7] concerns a Schur-polynomial reconstruction problem and credits Fomin's moment method. The translated olympiad materials [8] give earlier small-order results. No prior proof of the exact order-six unrestricted-index assertion was identified in that bounded check. We do not claim exhaustive priority, external peer review or a Lean formalization of the proof.

The companion `verify.py` reproduces the finite certificate and checks the elementary inequalities and the algebraic expansion used in the proof using exact integers. Its `verification.txt` is the actual generated output.

## References

[1] D. V. Fomin. Is the multiset of \(n\) integers uniquely determined by the multiset of its \(s\)-sums? [arXiv:1709.06046v5](https://arxiv.org/abs/1709.06046v5), 2017, revised 2023. Printed pp. 8--9, Theorem 4.1 and equation (3); Section 6, Table 1, Proposition 6.1 and Corollary 6.2; printed p. 16, Conjecture 7.5.

[2] B. Gordon, A. S. Fraenkel, and E. G. Straus. On the determination of sets by the sets of sums of a certain order. *Pacific Journal of Mathematics* **12** (1962), 187--196. DOI: [10.2140/pjm.1962.12.187](https://doi.org/10.2140/pjm.1962.12.187); [publisher PDF](https://msp.org/pjm/1962/12-1/pjm-v12-n1-p17-p.pdf), Sections 3--4, particularly pp. 188--191, equation (1), the real-root lemma and the finiteness argument.

[3] T. Amdeberhan and M. Zeleke. On injectivity of the combinatorial Radon transform of order five. *Journal of Computational and Applied Mathematics* **83** (1997), 251--255. DOI: [10.1016/S0377-0427(97)00109-X](https://doi.org/10.1016/S0377-0427(97)00109-X); [article text](https://www.academia.edu/29959248/On_injectivity_of_the_combinatorial_Radon_transform_of_order_five), theorem on p. 255 (their index variable is \(s\), not the order).

[4] D. V. Fomin. Moser polynomials and Eulerian numbers. [arXiv:1903.04062v1](https://arxiv.org/abs/1903.04062v1), 2019.

[5] Z. Sun. On the injectivity of elementary symmetric partitions and the multiset recovery problem. [arXiv:2609.21922v1](https://arxiv.org/abs/2609.21922v1), 2026, particularly [Section 5](https://arxiv.org/html/2609.21922v1#S5).

[6] Public repository `Linked-Liszt/formal-math-exploration`, fixed revision `28e54a7ff1bedf7d82245aa132003a04931d4e1d`, [turnpike-multiplicity/PROOF.md](https://github.com/Linked-Liszt/formal-math-exploration/blob/28e54a7ff1bedf7d82245aa132003a04931d4e1d/results/turnpike-multiplicity/PROOF.md), finite pivot and reconstruction work for selected pairs.

[7] Public repository `ArtificialZeng/AI-Has-Taste`, fixed revision `33b4ec08b57fb6b31c657adeb009b77d68254830`, [Schur (2,2) reconstruction proof dossier](https://github.com/ArtificialZeng/AI-Has-Taste/blob/33b4ec08b57fb6b31c657adeb009b77d68254830/reproducible_source_code/BigWIN2/BW2-N01-P10/source/evidence/research-moment-proof.md).

[8] Public repository `nglelinh/math-student-olympic`, fixed revision `66026676dd6ba161b1f5e629c0907d152c5f7e01`, translated D. V. Fomin, Research problems at the olympiads of Leningrad physics and mathematics schools, [I](https://github.com/nglelinh/math-student-olympic/blob/66026676dd6ba161b1f5e629c0907d152c5f7e01/en/tap-chi/matpros/mp36-fomin-leningrad-1.md) and [II](https://github.com/nglelinh/math-student-olympic/blob/66026676dd6ba161b1f5e629c0907d152c5f7e01/en/tap-chi/matpros/mp37-fomin-leningrad-2.md), Problem 4 and its discussion.
