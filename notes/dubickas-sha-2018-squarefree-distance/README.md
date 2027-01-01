---
title: "Two covering systems and a negative answer to Dubickas–Sha Question 6.2 over the binary field"
date: "1 January 2027"
---

## Abstract

We give a negative answer to Question 6.2 of Dubickas and Sha (2018) for the prime \(p=2\). For every integer \(n\ge 153280\), at least \(2^{n-153280}\) polynomials \(f\in\mathbb F_2[x]\) of degree exactly \(n\) have the following property: every square-free polynomial \(g\in\mathbb F_2[x]\), of **any** degree, differs from \(f\) in at least three coefficients. The construction combines the even–odd decomposition of a binary polynomial with two covering systems of integer congruences and a Chinese remainder theorem argument. The first covering is the one in Filaseta and Mossinghoff (2012, Table 6), originally used for a different problem concerning irreducibility. The second is specified by a short deterministic integer-arithmetic algorithm; its exact coverage and available irreducible-factor capacities are verified by the accompanying standard-library Python certificate. A finite covering calculation certifies an infinite family; there is no bounded-degree enumeration of candidate counterexamples.

**Status and scope.** This is an AI-assisted research note, not a peer-reviewed publication. The proof and certificate are subject to independent internal checks. The result concerns the finite-field question over \(\mathbb F_2\). It does not settle the separate integer conjecture of Dubickas and Sha, nor the corresponding individual questions for other primes, nor the best possible universal upper bound over \(\mathbb F_2\). Attribution of the earlier covering, the even–odd criterion and the classical algebraic tools is explicit. The priority discussion is based on bounded searches of accessible sources and does not assert absolute priority.

## 1. Problem and statement

Dubickas and Sha [1, Question 6.2, p. 14 of the arXiv version] ask whether, for every prime \(p\) and every polynomial \(f\in\mathbb F_p[x]\), there exists a square-free polynomial \(g\in\mathbb F_p[x]\) of degree at most \(\deg f\) such that \(L_p(f-g)\le 2\). Here \(L_p\) is obtained by choosing the integer representative of each coefficient in \((-p/2,p/2]\) and summing their absolute values. For \(p=2\), \(L_2\) is exactly the number of nonzero coefficients. This is the Hamming distance of the coefficient strings, padded by zeros as necessary, with no assumption that the polynomials have the same degree.

For clarity, square-free means that the polynomial is nonzero and is not divisible by the square of any nonconstant irreducible polynomial. In particular, nonzero constants are square-free. In the binary field every nonzero polynomial is monic.

The same question is restated in Filaseta and Moy [3, Question 1.5]. The original article [1, Theorem 6.1] proves, in particular, a positive-proportion lower bound with distance **at least two** in each degree \(n\ge 8\) over \(\mathbb F_2\); it does not rule out the radius two in Question 6.2. Its Lemma 5.2 and concluding discussion verify the binary question for degrees at most 36, and its Corollary 5.3 and Lemmas 5.4–5.5 give other low-degree or structurally restricted results. The later general upper bound of Filaseta and Moy [3, Theorem 1.6] is logarithmic to the power \(2\ln 2+\varepsilon\) for sufficiently large degree. Banerjee and Kundu [4] improve the same-degree binary upper bound to \(6.7\log n\) in their large-degree result. Neither bound implies the requested radius two. The integer conjecture in [1, Conjecture 1.1] is a separate statement, to which failure of square-freeness modulo 2 alone is not a counterexample.

**Theorem.** Put \(D=76640\). For every integer \(n\ge 2D=153280\), there are at least
\[
2^{n-2D}
\]
distinct polynomials \(f\in\mathbb F_2[x]\) with \(\deg f=n\) and
\[
L_2(f-g)\ge 3
\quad\text{for every square-free }g\in\mathbb F_2[x].
\]
There is no upper bound on \(\deg g\) in this assertion. Thus in each such degree at least a proportion \(2^{-153280}\) of binary degree-\(n\) polynomials are outside all the radius-two Hamming balls centered at square-free polynomials, even if the centers have arbitrary degree.

The proof consists of a finite covering certificate (Sections 2–3) followed by a uniform algebraic argument (Sections 4–5).

## 2. Coverings and the supply of irreducible factors

A covering is a finite list of pairs \((r,m)\) with \(m>1\) an odd integer and \(0\le r<m\), such that every integer \(j\) satisfies \(j\equiv r\pmod m\) for at least one listed pair. If all moduli divide a positive integer \(M\), checking the \(M\) residues \(0,\ldots,M-1\) suffices, since each listed congruence is periodic with period \(M\).

Let \(\varphi(m)\) be Euler's totient function and \(d(m)=\operatorname{ord}_m(2)\) the multiplicative order of 2 modulo the odd integer \(m>1\). Define
\[
\kappa(m)=\frac{\varphi(m)}{d(m)}.
\]
There are exactly \(\kappa(m)\) monic irreducible polynomials over \(\mathbb F_2\) whose roots have multiplicative order \(m\), and each has degree \(d(m)\).

Indeed, put \(d=d(m)\). Since \(m\mid 2^d-1\), the cyclic multiplicative group of \(\mathbb F_{2^d}\) contains exactly \(\varphi(m)\) elements of order \(m\). For such an element \(\alpha\), the least positive integer \(e\) for which \(\alpha^{2^e}=\alpha\) is precisely \(d\), since the equation is equivalent to \(2^e\equiv1\pmod m\). Its Frobenius orbit therefore has length \(d\), and its minimal polynomial over \(\mathbb F_2\) has degree \(d\). Partitioning the \(\varphi(m)\) elements into their Frobenius orbits proves the count, including integrality of \(\kappa(m)\). Distinct orbits give distinct irreducibles. Irreducibles with distinct orders cannot coincide, and none of these factors equals \(x\) or \(x+1\).

For any such irreducible \(P\) with root order \(m\), the class of \(x\) in \(\mathbb F_2[x]/(P)\) has order \(m\). In particular,
\[
j\equiv r\pmod m,\quad j,r\ge 0
\quad\Longrightarrow\quad
x^j\equiv x^r\pmod P.
\]
These elementary facts are also the basis of the earlier covering construction [2, Section 5]. We will not need explicit formulas for the chosen irreducible factors.

Suppose two coverings \(\mathcal P,\mathcal Q\) together use no modulus \(m\) more than \(\kappa(m)\) times. By the count above we can associate a different irreducible polynomial to every pair occurrence in their combined list, with each polynomial having the specified order. Even if the two lists happen to contain the same pair, the occurrences must be assigned different polynomials. In this way the two covering systems produce disjoint collections of irreducibles. We will also reserve two additional factors of an order not used in either covering.

## 3. The finite certificate

### 3.1. The earlier covering

The following lists, grouped by modulus, are precisely the congruence pairs in Filaseta and Mossinghoff [2, Table 6, p. 12 of the linked author manuscript]. In [2] they are used to obstruct small changes to an **irreducible** polynomial. We credit the covering itself and its irreducible-factor count to that work. The present use of two disjoint coverings to obstruct square-freeness is a different application.

| Modulus \(m\) | Residues \(r\) | \(\kappa(m)\) |
|:--|:--|:--|
| 3 | 1 | 1 |
| 5 | 1 | 1 |
| 7 | 1, 2 | 2 |
| 9 | 3 | 1 |
| 15 | 2, 8 | 2 |
| 21 | 11, 17 | 2 |
| 35 | 19, 34 | 2 |
| 45 | 33, 42 | 2 |
| 63 | 0, 18, 27, 42, 45, 54 | 6 |
| 105 | 5, 14, 20, 35 | 4 |
| 315 | 24, 60, 150, 195, 249, 285 | 12 |

Let \(\mathcal P\) be this list of 29 pairs, in the displayed order within and between rows. All moduli divide 315. The verifier marks the interval of residues from 0 to 314 by these congruences and checks that all 315 are covered. It also independently computes each totient and order, verifies the capacity inequality, and obtains
\[
\sum_{(r,m)\in\mathcal P}d(m)=242.
\]
For the second covering we retain the entire first list. In particular, its used capacity is deducted at every modulus when necessary.

### 3.2. A second covering

Set
\[
M=2^{20}-1=1048575.
\]
For each odd \(m>1\), let \(u(m)\) denote the number of pairs of modulus \(m\) in \(\mathcal P\). The following deterministic construction defines a second list \(\mathcal Q\). It works only with integers; there are no random decisions.

1. Initialize \(U=\{0,1,\ldots,M-1\}\) and \(\mathcal Q\) to the empty ordered list.
2. Visit the divisors \(m>1\) of \(M\) in increasing numerical order. Compute \(c(m)=\kappa(m)-u(m)\); in the present construction this is nonnegative. If \(c(m)=0\), skip this modulus.
3. For each \(r=0,\ldots,m-1\), compute
   \[
   t_r=|\{j\in U:j\equiv r\pmod m\}|.
   \]
   Sort the residues in decreasing order of \(t_r\), with increasing numerical residue as the tie-break. Take the first \(c(m)\) residues (or all residues if fewer are available), dropping all those whose count is zero. Denote the resulting ordered list by \(R\).
4. Append the pairs \((r,m)\) for \(r\in R\) to \(\mathcal Q\) in this order, and remove from \(U\) all \(j\) such that \(j\bmod m\in R\).
5. If \(U\) is empty, stop. Otherwise continue to the next divisor.

For fixed \(m\), distinct residue classes are disjoint, so the counts need only be computed once at each stage. The algorithm therefore has an unambiguous output. The restriction on the number of appended residues directly ensures that the combined two-cover usage at every modulus is at most \(\kappa(m)\); this is also checked independently from the final lists.

The attached `verify.py` performs this calculation with exact integer arithmetic and checks the following output:

- The algorithm terminates at \(m=31775\).
- There are 37 stages with positive available capacity before termination.
- The final \(\mathcal Q\) has 3873 pairs, with total factor degree
  \[
  \sum_{(r,m)\in\mathcal Q}d(m)=76380.
  \]
- Just before the last stage, the uncovered set has size 256. The stage has available capacity 1200 and chooses 191 nonempty residue classes. After it, the uncovered set has size zero.
- Serializing the resulting ordered list in ASCII, one `r:m` pair per line, with a final newline, gives SHA-256
  `c4b98b15788ada9b41a3f11ea2af0b3b6b642d0e7b0ccf2e126aae4d277faa6b`.

The digest identifies the computed list, not a substitute for its verification. After generating the list the verifier separately marks, from scratch, all residues \(0,\ldots,M-1\) using its congruences. All \(1048575\) residues are marked. Thus \(\mathcal Q\) covers the integers, and the combined usage condition follows both by the construction and by the independent final count. The log `verification.txt` contains the exact counts at each of the 37 stages, allowing the computation to be replicated and compared without copying thousands of individual pairs into the text.

### 3.3. Two reserved factors

Use two more distinct irreducible factors \(S_0,S_1\) of order 17. Such factors exist: \(2^4\equiv-1\pmod{17}\), \(2^8\equiv1\pmod{17}\), hence \(d(17)=8\) and \(\kappa(17)=16/8=2\). Neither covering uses order 17, as \(17\nmid315\) and \(17\nmid M\) (the latter also follows from \(8\nmid20\)). They are therefore disjoint from all the assigned factors. Together with \(x\) and \(x+1\), take one factor for each of the 29 and 3873 pair occurrences from the two lists and these two reserved factors. Write \(W\) for the product of all of them. All factors are monic, irreducible and pairwise distinct. Their total degree is
\[
\deg W=242+76380+2\cdot8+2=76640=D.
\]

The finite computation is only used to establish the two covering lists and their capacities, hence this numerical value of \(D\). No computation over binary polynomials of degree \(2D\) is needed.

## 4. The Chinese remainder obstruction

Recall the even–odd decomposition of a polynomial over \(\mathbb F_2\), used explicitly in [1, Lemma 5.1]:
\[
f=A^2+xB^2,\qquad A,B\in\mathbb F_2[x].
\]
It is unique: the coefficient of \(x^i\) in \(A\) is the coefficient of \(x^{2i}\) in \(f\), and the coefficient of \(x^j\) in \(B\) is the coefficient of \(x^{2j+1}\) in \(f\). In characteristic 2 the formal derivative of \(A^2+xB^2\) is \(B^2\). In particular, whenever a nonconstant irreducible \(P\) divides both \(A\) and \(B\), its square divides \(f\). Conversely, if \(f\ne0\), the usual derivative criterion for repeated irreducible factors shows that \(f\) is square-free exactly when \(\gcd(A,B)=1\), since
\[
\gcd(A^2+xB^2,B^2)=\gcd(A^2,B^2).
\]
Only the forward obstruction by a common factor is needed here.

For each pair \((r,m)\in\mathcal P\) write \(P_{r,m}\) for its allocated irreducible factor; similarly write \(Q_{s,t}\) for the factors allocated to pairs \((s,t)\in\mathcal Q\). These names refer to distinct factors for distinct occurrences; the two lists are individually without repeated pairs. Use the polynomial Chinese remainder theorem to prescribe a pair \(A,B\) with all of the following congruences:

- Modulo each of \(x\) and \(x+1\), set \(A\equiv0\) and \(B\equiv0\).
- For each \((r,m)\in\mathcal P\), set
  \[
  A\equiv1\pmod{P_{r,m}},\qquad
  B\equiv x^r\pmod{P_{r,m}}.
  \]
- For each \((s,t)\in\mathcal Q\), set
  \[
  A\equiv x^s\pmod{Q_{s,t}},\qquad
  B\equiv1\pmod{Q_{s,t}}.
  \]
- Modulo \(S_0\), set \(A\equiv1\) and \(B\equiv0\); modulo \(S_1\), set \(A\equiv0\) and \(B\equiv1\).

All moduli are pairwise coprime. There are unique residues \(A_0,B_0\) of degree less than \(D\) (with zero allowed) modulo \(W\) satisfying these systems, and every choice
\[
A=A_0+WU,\qquad B=B_0+WV,\qquad U,V\in\mathbb F_2[x]
\]
satisfies the same congruences. The notation \(U,V\) in this section is for polynomial parameters, not the uncovered residue set in Section 3. The CRT thus supplies actual polynomials, without having to expand a very large product or print every coefficient of a representative. The prescription is constructive; for example, one could enumerate irreducibles by increasing coefficient-string integer, allocate the required numbers of each order, and apply the Euclidean-algorithm form of CRT. No choice of factors of the specified orders can invalidate the argument.

Fix any such \(A,B\) and set \(f=A^2+xB^2\). We prove that no substitute \(g\) differing in at most two coefficients is square-free, **irrespective of its degree**.

In the binary field a changed coefficient is toggled, so
\[
g=f+E,\qquad E=\sum_{\ell\in J}x^\ell,
\]
where \(J\) is a set of distinct nonnegative exponents of size at most two. In the even–odd decomposition of \(g\), a toggle of \(x^{2i}\) adds \(x^i\) to \(A\), and a toggle of \(x^{2j+1}\) adds \(x^j\) to \(B\). Denote the resulting halves by \(A',B'\). We exhaust all possibilities.

**Case 1: neither coefficient of \(1=x^0\) nor coefficient of \(x\) is toggled.** Then neither half-constant changes. Because \(x\mid A,B\), we have \(x\mid A',B'\). Consequently \(x^2\mid g\). This includes zero changes, as well as any positive exponents other than those two special ones.

**Case 2: there is one toggle, and it is a constant in one half.** If the toggle is \(1\) in \(f\), the halves are \(A'=A+1,B'=B\). Modulo \(S_0\) both are zero by the prescribed residues, so \(S_0^2\mid g\). If the toggle is \(x\) in \(f\), the halves are \(A'=A,B'=B+1\), and \(S_1^2\mid g\) by the other prescribed residues.

**Case 3: two toggles occur in the same half.** The values \(A(1)\) and \(B(1)\) both start at zero. In \(\mathbb F_2\) every monomial has value 1 at 1; the two toggles therefore leave the value of the changed half at zero. The unchanged half also has value zero. Hence \(x+1\mid A',B'\), giving \((x+1)^2\mid g\). This case does not need any restriction on which exponents are toggled.

**Case 4: one toggle occurs in each half, and at least one is a half-constant.** If the first half's constant is toggled, write \(A'=A+1\), \(B'=B+x^j\) for \(j\ge0\). Since \(\mathcal P\) covers all integers, choose \((r,m)\in\mathcal P\) with \(j\equiv r\pmod m\). Its associated factor has order \(m\), and the prescribed congruences give
\[
A'\equiv1+1=0,\qquad
B'\equiv x^r+x^j=0\pmod{P_{r,m}}.
\]
Thus \(P_{r,m}^2\mid g\). If the second half's constant is toggled, write \(B'=B+1\), \(A'=A+x^i\) for \(i\ge0\) and use \(\mathcal Q\): for an associated \((s,t)\) with \(i\equiv s\pmod t\), the factor \(Q_{s,t}\) divides both halves. Again its square divides \(g\). If both constants are toggled, either argument applies with exponent zero.

These cases cover all choices of at most two distinct exponents. In particular, a zero result of toggling is also not square-free by definition; every case certifies divisibility by the square of a nonconstant polynomial. The exponents in Case 4 may be arbitrarily large because the covering is of all integers and the multiplicative order identity is periodic. None of the other cases uses a degree bound. We conclude that for every pair of CRT solutions \(A,B\),
\[
L_2(A^2+xB^2-g)\ge3
\quad\text{for all square-free }g.
\]

The two independent coverings are crucial for Case 4: one makes the constant toggle in the even half harmless for some common divisor, and the other does the same for the constant toggle in the odd half. Assigning different irreducibles avoids potentially inconsistent CRT conditions. The two special factors in Case 2 take care of single constant changes.

## 5. Degree and counting

It remains to obtain exactly the asserted degrees. For an arbitrary fixed residue class modulo a monic polynomial \(W\) of degree \(D\), the number of polynomials of degree at most \(h\) in the class is \(2^{h-D+1}\) for \(h\ge D-1\): the unique representative has degree less than \(D\), and the other term is \(WU\) for a polynomial \(U\) of degree at most \(h-D\). At \(h=D-1\) this means just \(U=0\), giving one representative. Likewise the number of monic polynomials of degree exactly \(h\ge D\) in that class is \(2^{h-D}\), obtained by taking \(U\) monic of degree exactly \(h-D\). These statements include all choices of the representative itself, and addition of the representative cannot cancel the leading term of any product \(WU\) of degree at least \(D\).

Let \(n\ge2D\).

- If \(n=2h\), then \(h\ge D\). Choose \(A\equiv A_0\pmod W\) monic of degree \(h\) and \(B\equiv B_0\pmod W\) of degree at most \(h-1\). There are \(2^{h-D}\) choices of each half. Their polynomial \(A^2+xB^2\) has degree exactly \(2h\), since the second summand has degree at most \(2h-1\). Their number is \(2^{2h-2D}\).
- If \(n=2h+1\), then \(h\ge D\). Choose \(B\equiv B_0\pmod W\) monic of degree \(h\) and \(A\equiv A_0\pmod W\) of degree at most \(h\). Their numbers are \(2^{h-D}\) and \(2^{h-D+1}\), respectively. Their polynomial has degree exactly \(2h+1\), since the first summand has degree at most \(2h\). Their number is \(2^{2h+1-2D}\).

Distinct pairs of halves give distinct binary polynomials by the uniqueness of the even–odd decomposition. All the counted polynomials satisfy the obstruction in Section 4. This proves the theorem. There are \(2^n\) binary polynomials of degree exactly \(n\) in total, so the claimed positive proportion follows as well.

The magnitude of the degree threshold and the very small positive proportion reflect a deliberately simple covering certificate, not an assertion of optimality. They suffice for the qualitative negative answer to the question.

## 6. Reproduction and prior-work boundary

The files are the manuscript in Markdown, a generated standalone LaTeX source, a Python verification program and its recorded output. The program needs only Python 3's standard library (no external solver or dependency). In the directory containing these files, run

```sh
python3 -B verify.py
```

The program calculates the totients by counting residues relatively prime to \(m\), and the orders by successive modular doubling to the first return to 1. It enumerates the divisors of \(M\) by integer square-root trial division. The ordered old list is explicitly included, and the deterministic procedure in Section 3 generates the new one. Reconstructed coverage is checked separately by marking residues using each class. The program also checks combined capacities, both total factor degrees, the two reserved factors' capacity and order, and the resulting value of \(D\). It asserts the stated exact outputs and prints its full per-stage log and digest. All tests are finite, exact integer calculations. They certify precisely the finite hypothesis of the algebraic proof, rather than testing a finite number of degrees or sampling perturbations.

The theorem relies on earlier tools: the even–odd square-free criterion in [1, Lemma 5.1], the irreducible counts and first covering list in [2, Section 5 and Table 6], and ordinary polynomial CRT. The earlier Turán-type result [2] concerns distance from **irreducible** polynomials, which does not imply distance from square-free polynomials (reducible square-free polynomials exist). The new conclusion concerns the latter: the second disjoint covering and the simultaneous CRT prescription give a common factor of both halves after every pair of coefficient edits of the allowed type, hence a *square* factor of the edited polynomial. Earlier lower bounds of at least two for square-freeness in [1], and the upper bounds in [3–4], are not counterexamples to the question and are not claimed here as new.

The accessible literature searches used for this note include the original question, its restatement, subsequent general upper bounds, and the covering-system construction. No matching two-edit square-free obstruction was located within that bounded search. That observation is not a comprehensive priority determination. The theorem's proof is independent of absence of prior work.

## References

[1] Artūras Dubickas and Min Sha, *The distance to square-free polynomials*, Acta Arithmetica **186** (2018), no. 3, 243–256. DOI: [10.4064/aa180122-15-8](https://doi.org/10.4064/aa180122-15-8). Open author version: [arXiv:1801.01240v2](https://arxiv.org/pdf/1801.01240v2), especially pp. 11–14, Lemma 5.1, Lemma 5.2, Corollary 5.3, Lemmas 5.4–5.5, Theorem 6.1 and Question 6.2.

[2] Michael Filaseta and Michael J. Mossinghoff, *The distance to an irreducible polynomial, II*, Mathematics of Computation **81** (2012), no. 279, 1571–1585. DOI: [10.1090/S0025-5718-2011-02555-X](https://doi.org/10.1090/S0025-5718-2011-02555-X). [Author manuscript](https://people.math.sc.edu/filaseta/papers/turan40rev.pdf), Section 5, pp. 10–12, Tables 5–6, for the capacity formula and first covering.

[3] Michael Filaseta and Richard A. Moy, *The distance to a squarefree polynomial over* \(\mathbb F_2[x]\), Acta Arithmetica **193** (2020). [Author version, arXiv:1906.07904v1](https://arxiv.org/pdf/1906.07904v1), p. 2, Definition 1.4, Question 1.5 and Theorem 1.6.

[4] Pradipto Banerjee and Amit Kundu, *The Brun–Hooley sieve for* \(\mathbb F_2[X]\) *and squarefree shifts of integer polynomials*, Proceedings of the Edinburgh Mathematical Society **67** (2024), no. 4, 1171–1195. DOI: [10.1017/S0013091524000464](https://doi.org/10.1017/S0013091524000464). [Publisher abstract](https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/abs/brunhooley-sieve-for-2x-and-squarefree-shifts-of-integer-polynomials/518C71D173A3E56432B84005D63504A0), stating the same-degree binary logarithmic bound.
