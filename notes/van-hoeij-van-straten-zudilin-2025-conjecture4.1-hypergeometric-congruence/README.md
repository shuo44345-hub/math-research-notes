---
title: "The prime-index reciprocal hypergeometric congruence of van Hoeij, van Straten and Zudilin"
date: "2027-01-02"
---

# 1. Statement and scope

Van Hoeij, van Straten and Zudilin [1, §4.2, Conjecture 4.1, p. 295] ask for a prime-index coefficient congruence. Define the rising factorial by $(a)_0=1$ and $(a)_k=a(a+1)\cdots(a+k-1)$ for $k\ge1$, and put

$$
F_{a,b}(x)=\sum_{k\ge0}\frac{(a)_k(b)_k}{(k!)^2}x^k,\qquad
Y(x)=\frac9{16}(1-x)^{7/8}F_{1/4,5/8}(x)^2,\qquad
\frac1{Y(x)}=\sum_{k\ge0}c_kx^k.
$$

The power of $1-x$ in $Y$ is positive $7/8$, and the conjecture as printed concerns $c_p$, not $c_{p-1}$. For a prime $p>3$, all the coefficients $c_k$ belong to the ring $\mathbb Z_p$ of $p$-adic integers. The following evaluates the full residue, including the class where the conjectured equality fails.

**Theorem.** For every prime $p>3$,

$$
c_p\equiv
\begin{cases}
1 & \text{if }p\equiv1,7\pmod 8,\\
5/9 & \text{if }p\equiv3,5\pmod 8
\end{cases}
\pmod p. \tag{1}
$$

Since $1-5/9=4/9$ does not vanish modulo any such prime, (1) proves the equivalence in Conjecture 4.1. In conjunction with Dirichlet's theorem on primes in arithmetic progressions it also proves the stated infinitude of exceptions.

We give an elementary proof using a truncated Gauss polynomial and a partial fraction calculation in characteristic $p$. The coefficient formula is already an explicit consequence of Dwork's classical logarithmic hypergeometric congruence, as explained in Section 5. We credit that prior theorem fully. The separate Conjecture 4.2 and the questions about algebraic automorphisms and differential-equation solvability in [1] are not addressed here.

# 2. Reduction to a rational function

Throughout, $p>3$ is prime and $a=1/4$, $b=5/8$. Congruences of power series modulo $p$ mean coefficientwise reduction from $\mathbb Z_p$ to $\mathbb F_p$. Coefficient extraction is denoted by $[x^k]$.

For any $t\in\mathbb Z_p$, the generalized binomial coefficients $\binom{t}{k}$ lie in $\mathbb Z_p$: approximate $t$ by nonnegative integers in the $p$-adic topology and use continuity of the polynomial $\binom{T}{k}$ over $\mathbb Q_p$ and closedness of $\mathbb Z_p$. In particular,

$$
\frac{(t)_k}{k!}=(-1)^k\binom{-t}{k}\in\mathbb Z_p.
$$

The series $F_{a,b}$ and all the binomial series used here are therefore $p$-integral. A series with constant coefficient $1$ has a $p$-integral reciprocal, by recursive division. As $16/9$ is a unit for $p>3$, this also proves the claimed integrality of $1/Y$.

Let $A,B\in\{0,\ldots,p-1\}$ be the least nonnegative residues of $-a,-b$ modulo $p$, respectively, and let

$$
a'=\frac{a+A}{p},\qquad b'=\frac{b+B}{p},\qquad
P(x)=\sum_{k=0}^{\min(A,B)}\binom Ak\binom Bk x^k
   \in\mathbb F_p[x].
$$

The parameters $a',b'$ are the classical Dwork transforms. For $0\le k<p$ the coefficient of $x^k$ in $F_{a,b}$ reduces to $\binom Ak\binom Bk$. At $k=p$ one must not divide by $p!$ in $\mathbb F_p$. Instead, in $\mathbb Z_p$ cancel the factor $p$ against $a+A$ to obtain

$$
\frac{(a)_p}{p!}
 =a'\frac{\prod_{0\le j<p,\ j\ne A}(a+j)}{(p-1)!}
 \equiv a'\pmod p.
$$

Indeed the remaining numerator factors reduce to all the nonzero elements of $\mathbb F_p$, just as the denominator factors do. The same reasoning gives $(b)_p/p!\equiv b'$.

Since $P(0)=1$ and its degree is strictly less than $p$, we conclude that

$$
F_{a,b}(x)\equiv P(x)(1+a'b'x^p)\pmod{(p,x^{p+1})}. \tag{2}
$$

The notation on the right means reduction modulo $p$ followed by equality through degree $p$. This is the first-digit instance of the classical hypergeometric Frobenius congruences (see [2, 3, 4]); the calculation above suffices and requires no higher congruence.

As $-a-b=A+B-p(a'+b')$, the binomial-series multiplication law and the Frobenius identity in characteristic $p$ give

$$
\begin{aligned}
(1-x)^{-a-b}
&=(1-x)^{A+B}\bigl((1-x)^{-a'-b'}\bigr)^p\\
&\equiv(1-x)^{A+B}\bigl(1+(a'+b')x^p\bigr)
 \pmod{(p,x^{p+1})}.
\end{aligned} \tag{3}
$$

The multiplication law follows, for example, coefficient by coefficient from the binomial theorem and continuity in the exponents; all reductions here are legitimate by integrality. Combining (2) and (3), and remembering $P(0)=1$, gives

$$
c_p\equiv\frac{16}{9}
 \left(a'+b'-2a'b'+[x^p]\frac{(1-x)^{A+B}}{P(x)^2}\right)
 \pmod p. \tag{4}
$$

It is important that the exponent $A+B$ is the ordinary integer sum, not its residue modulo $p$.

# 3. A partial fraction lemma

**Lemma.** Let $p$ be an odd prime, let $0\le A,B<p$, and put $P(x)=\sum_{k=0}^{\min(A,B)}\binom Ak\binom Bk x^k$ over $\mathbb F_p$. Then

$$
[x^p]\frac{(1-x)^{A+B}}{P(x)^2}=0. \tag{5}
$$

**Proof.** Write $m=\min(A,B)$. The last coefficient of $P$ is nonzero because the binomial coefficients involved have upper arguments less than $p$. Thus $\deg P=m<p$, including the case $m=0$.

The terminating Gauss series with upper parameters $-A,-B$ and lower parameter $1$ satisfies

$$
x(1-x)P''+[1+(A+B-1)x]P'-ABP=0. \tag{6}
$$

This is the classical Gauss equation [7, Eq. 15.10.1], and it can also be verified directly: if $u_k=\binom Ak\binom Bk$, extended by zero past $m$, then $(k+1)^2u_{k+1}=(k-A)(k-B)u_k$ for $k\ge0$. Substituting the finite sum proves (6) over the integers and hence over $\mathbb F_p$.

We examine the rational function

$$
T(x)=\frac{(1-x)^{A+B}}{xP(x)^2}
$$

in the algebraic closure of $\mathbb F_p$. It has at $0$ a simple pole of residue $1$. It has no pole at $1$: the multiplicity of a possible zero of $P$ at $1$ is at most $m$, while $A+B\ge2m$.

Every zero $\lambda$ of $P$ with $\lambda\ne0,1$ is simple. To see this, if its multiplicity were $k\ge2$, then $k\le m<p$. In (6) the term of order $k-2$ at $\lambda$ from $x(1-x)P''$ has nonzero coefficient, since $\lambda(1-\lambda)k(k-1)\ne0$ in the field; both other terms have higher order. This is a contradiction.

Let $g(x)=(1-x)^{A+B}/x$. At a zero $\lambda\ne0,1$ of $P$, Taylor expansion (with $2$ invertible) shows that the coefficient of $(x-\lambda)^{-1}$ in $g/P^2$ is

$$
\frac{g'(\lambda)}{P'(\lambda)^2}
 -\frac{g(\lambda)P''(\lambda)}{P'(\lambda)^3}.
$$

This residue vanishes. Indeed,

$$
\frac{g'(x)}{g(x)}
=-\frac{1}{x}-\frac{A+B}{1-x}
=-\frac{1+(A+B-1)x}{x(1-x)},
$$

and (6) at $\lambda$ gives exactly the same value for $P''(\lambda)/P'(\lambda)$.

Consequently the partial fraction decomposition of $T$ over the algebraic closure has the form

$$
T(x)=\frac1x+U(x)+\sum_{\lambda\ne0,1,\ P(\lambda)=0}
       \frac{d_\lambda}{(x-\lambda)^2}. \tag{7}
$$

Here $U$ is a polynomial, possibly zero. Its degree, if nonzero, is at most $A+B-2m-1=|A-B|-1\le p-2$, by comparing the numerator and denominator degrees of $T$ (including cancellations does not change their difference).

For every $\lambda\ne0$ the coefficient of $x^{p-1}$ in $(x-\lambda)^{-2}$ is $p\lambda^{-p-1}=0$ in characteristic $p$. The term $U$ in (7) has no such coefficient either, and $1/x$ has only its negative power. Thus $[x^{p-1}]T=0$, which is (5). The argument includes $P=1$ and empty sums. This proves the lemma.

# 4. Completing the evaluation

By (4) and (5),

$$
c_p\equiv\frac{16}{9}(a'+b'-2a'b')\pmod p. \tag{8}
$$

For $a=1/4$, we can write $a'=(1+4A)/(4p)$ where $1+4A$ is a positive multiple of $p$ smaller than $4p$. Thus $a'$ is the representative $j/4$ with $1\le j\le3$ and $pj\equiv1\pmod4$. Likewise $b'=k/8$, where $1\le k\le7$ and $pk\equiv5\pmod8$. When $p$ is odd, $p^2\equiv1\pmod8$. The resulting table is

| $p\bmod 8$ | $a'$ | $b'$ | $a'+b'-2a'b'$ | $c_p\bmod p$ |
|---:|---:|---:|---:|---:|
| $1$ | $1/4$ | $5/8$ | $9/16$ | $1$ |
| $3$ | $3/4$ | $7/8$ | $5/16$ | $5/9$ |
| $5$ | $1/4$ | $1/8$ | $5/16$ | $5/9$ |
| $7$ | $3/4$ | $3/8$ | $9/16$ | $1$ |

All denominators in the table are units for $p>3$. In particular the result for $p=5$ is $c_5\equiv0\pmod5$; the case $B=0$ causes no exception in the lemma. This proves (1) for all the required primes.

# 5. The relation with the classical Dwork theorem

The preceding elementary argument is self-contained, but the underlying coefficient identity (8) is also an immediate specialization of an earlier theorem about logarithmic hypergeometric solutions. We make this dependence explicit rather than claiming a new congruence mechanism.

For positive rational parameters $a,b<1$ and the Gauss equation with lower parameter $1$, let $G_{a,b}$ be the analytic part of the normalized logarithmic solution $F_{a,b}\log x+G_{a,b}$, with $G_{a,b}(0)=0$. In the notation of Movasati and Shokri [5, Eq. (2)],

$$
G_{a,b}(x)=\sum_{n\ge1}\frac{(a)_n(b)_n}{(n!)^2}
 \left(\sum_{j=0}^{n-1}
 \left(\frac1{a+j}+\frac1{b+j}-\frac2{1+j}\right)\right)x^n.
$$

Write $D_{a,b}=G_{a,b}/F_{a,b}$. The standard Abel Wronskian identity for the Gauss differential equation gives

$$
1+xD_{a,b}'(x)=\frac{(1-x)^{-a-b}}{F_{a,b}(x)^2}. \tag{9}
$$

For completeness, taking the Wronskian in the order $F_{a,b}, F_{a,b}\log x+G_{a,b}$ yields $F_{a,b}^2(1/x+D_{a,b}')$. The logarithmic derivative of this Wronskian is the negative coefficient of the first derivative in the normalized Gauss equation, so the Wronskian equals $(1-x)^{-a-b}/x$ times a constant. Its leading term at zero is $1/x$, fixing this constant to $1$.

Dwork's theorem on the logarithmic solution, in its unrestricted good-prime form as stated in [5, §2.2, Theorem 2, p. 5], says that for primes not dividing the parameter denominators,

$$
D_{a',b'}(x^p)-pD_{a,b}(x)\in p\mathbb Z_p[[x]]. \tag{10}
$$

This is an old result of Dwork [2, 3], not a new theorem of this note. The separate published paper [6, Eq. (12), Theorem 2] gives the theorem in its triangle-group setting and explicitly notes the general Dwork version. We apply [5], whose parameter hypotheses include $a=1/4$, $b=5/8$ and every prime $p>3$, rather than restricting to integer triangle orders.

By the formula for $G$, $[x]D_{a',b'}=a'+b'-2a'b'$. Comparing coefficients of $x^p$ in (10) and then using (9) proves

$$
[x^p]\frac{(1-x)^{-a-b}}{F_{a,b}(x)^2}
 =p[x^p]D_{a,b}(x)\equiv a'+b'-2a'b'\pmod p.
$$

This provides another proof of (8) and explains why the congruence follows from earlier general $p$-adic theory. Section 3 provides an elementary finite-field proof suited specifically to the prime-index calculation without assuming the logarithmic Dwork theorem.

# 6. Checks and limitations

The companion script, `verify.py`, uses only the Python standard library. It computes coefficients from the original rising-factorial series, not from (8), and tests (1) for every prime $5\le p\le1200$. To avoid division by zero when forming the $p$th coefficient, the modular computation tracks the exact integer valuation and the unit part of each rising-factorial quotient. On primes up to $43$ inclusive it also constructs the original coefficients over the rational numbers with `Fraction` before reduction. It checks the separate rational function identity (5) for all $A,B$ in the indicated range for each prime $5\le p\le31$. The actual output is in `verification.txt`. These finite checks support the algebra and do not replace the proof.

The original paper explicitly reports testing thousands of primes; the finite computations here are not presented as a new record. Bounded searches of the original title, exact congruence, authors, and current literature and public code found adjacent Legendre-polynomial and hypergeometric congruence work but no identified earlier note explicitly settling the printed Conjecture 4.1. Such searches do not establish absolute priority. More importantly, the result is an explicit consequence of classical work, with the short partial fraction proof supplied here for accessibility. The note has undergone internal independent mathematical and reproducibility checks; it has not been externally peer reviewed. We make no claim about Conjecture 4.2 or the proposed applications to algebraic automorphisms.

# References

[1] M. H. F. van Hoeij, D. van Straten and W. Zudilin, *A hyperelliptic saga on a generating function of the squares of Legendre polynomials*, Journal of Experimental Mathematics 1(2) (2025), 278–305. Conjecture 4.1, p. 295, corresponding to Conjecture 1, p. 18 in [arXiv:2306.04921v4](https://arxiv.org/pdf/2306.04921v4). [DOI: 10.56994/JXM.001.002.005](https://doi.org/10.56994/JXM.001.002.005).

[2] B. Dwork, *p-adic cycles*, Publications Mathématiques de l'IHÉS 37 (1969), 27–115, especially §3, Theorem 3 and equations (3.2')–(3.3), p. 41. [NUMDAM](https://www.numdam.org/item/PMIHES_1969__37__27_0/).

[3] B. Dwork, *On p-adic differential equations IV: generalized hypergeometric functions as p-adic analytic functions in one variable*, Annales scientifiques de l'École Normale Supérieure, series 4, 6(3) (1973), 295–316. [DOI: 10.24033/asens.1249](https://doi.org/10.24033/asens.1249). The logarithmic theorem used in Section 5 is cited explicitly via the statement in [5] and the reference in [6].

[4] M. Asakura, *New p-adic hypergeometric functions and syntomic regulators*, Journal de Théorie des Nombres de Bordeaux 35(2) (2023), 393–451, p. 394, equations (1.1)–(1.2). [DOI: 10.5802/jtnb.1250](https://doi.org/10.5802/jtnb.1250).

[5] H. Movasati and K. M. Shokri, *Modular-type functions attached to Calabi–Yau varieties: integrality properties*, [arXiv:1306.5662v3](https://arxiv.org/pdf/1306.5662v3), 13 July 2014, pp. 1–2, 5; equation (2), §2.2 Theorem 2.

[6] H. Movasati and K. M. Shokri, *Automorphic forms for triangle groups: Integrality properties*, Journal of Number Theory 145 (2014), 67–78, pp. 71–72, Eqs. (10)–(12), Theorem 2 and following remark. [DOI: 10.1016/j.jnt.2014.05.025](https://doi.org/10.1016/j.jnt.2014.05.025); [author PDF](https://w3.impa.br/~hossein/myarticles/2014-JNT.pdf). This is distinct from [5].

[7] NIST Digital Library of Mathematical Functions, [§15.10, Eq. 15.10.1](https://dlmf.nist.gov/15.10.E1), Gauss hypergeometric differential equation.
