# Eventual coefficient signs of the Seo–Yee signed products

**A partial solution of Seo and Yee's Conjecture 21 (2020).**

## 1. Statement

For integers \(m\ge5\) and \(1\le a<m/2\) with \(\gcd(a,m)=1\), put
\[
 G_{a,m}(q)=\frac1{(q^a,-q^{m-a};q^m)_\infty}
          =\sum_{n\ge0}g_{a,m}(n)q^n,\qquad
 (u;v)_\infty=\prod_{j=0}^\infty(1-uv^j).
\]
Write \(\alpha=a/m\), \(A=\pi^2/(12m)\), and
\[
 C_+=\frac{\Gamma(\alpha)}{\sqrt{2\pi}}
                  (m/2)^{\alpha-1/2}.
\]

**Theorem.** With \(a,m\) fixed, if \(a\) is odd, then
\[
 g_{a,m}(n)\sim
 \frac{C_+ A^{\alpha/2}}{2\sqrt{\pi}}\,
 n^{-1/2-\alpha/2}\exp(2\sqrt{An}).
\tag{1}
\]
In particular the coefficients are strictly positive for all sufficiently large \(n\). If \(a\) is even (so \(m\) is odd), set
\[
 C_-=\frac{\Gamma(a/(2m))\Gamma((m-a)/(2m))}{2\pi\sqrt m}.
\]
Then
\[
 (-1)^n g_{a,m}(n)\sim
 \frac{C_-}{2\sqrt{\pi}}\,
 n^{-1/2}\exp(2\sqrt{An}).
\tag{2}
\]
Thus the coefficient signs eventually alternate in this second case.

**Corollary.** For every fixed integer \(m\ge5\), the coefficients of the series in Seo and Yee's Conjecture 21 [1] are eventually strictly positive. In fact,
\[
 [q^n]\frac1{(q,-q^{m-1};q^m)_\infty}
 \sim \frac{\Gamma(1/m)(m/2)^{1/m-1/2}A^{1/(2m)}}{2\pi\sqrt2}\,
 n^{-1/2-1/(2m)}\exp\!\left(\pi\sqrt{\frac{n}{3m}}\right).
\tag{3}
\]
Here \(m\) is fixed as \(n\to\infty\). No effective threshold or uniform estimate as \(m\to\infty\) is asserted. The original all-coefficients conjecture is not settled for all \(m\ge5\). The case \(m=4\) is an earlier theorem of Craig [3].

The proof below combines the known single-product asymptotics with a compactness-based minor-arc bound. The decisive new estimate excludes every limiting angle other than the two real-axis directions, even when the exponent contributed by a complex angle is not real.

## 2. A uniform minor-arc bound

Throughout the proof fix \(a,m\) as above. The series
\[
 \mathcal L(q)=\sum_{k\ge1}
    \frac{q^{ak}+(-1)^k q^{(m-a)k}}{k(1-q^{mk})}
\tag{4}
\]
converges absolutely on compact subsets of \(|q|<1\) and equals the analytic logarithm of \(G_{a,m}(q)\) with \(\mathcal L(0)=0\). In particular \(\Re\mathcal L(q)=\log|G_{a,m}(q)|\).

For \(q=e^{-t+i\theta}\), \(t>0\), the tail after \(K\) in \(t\mathcal L(q)\) has absolute value at most
\[
 2t\sum_{k\ge1}\frac{e^{-kt}}{k}
 +\frac2m\sum_{k>K}\frac1{k^2}.
\tag{5}
\]
Indeed the numerator absolute value is at most \(2e^{-kt}\), the denominator's modulus is at least \(k(1-e^{-mkt})\), and \(1/(1-e^{-x})\le1+1/x\) for \(x>0\). The first term of (5) tends to zero with \(t\), uniformly in \(\theta\).

Consider any sequence \(t_j\downarrow0\) and angles \(\theta_j\to\theta_0\). Write \(\zeta=e^{i\theta_0}\). Pass to a subsequence on which \(v_j=(\theta_j-\theta_0)/t_j\) tends to a real \(v\) or to a signed infinity. If \(\zeta^m\) is not a root of unity, every fixed \(k\) summand of \(t_j\mathcal L(e^{-t_j+i\theta_j})\) tends to zero. Otherwise let \(L\) be the order of \(\zeta^m\). Only \(k\) divisible by \(L\) can have nonzero limits. If \(v\) is finite, for each such \(k\),
\[
 \frac{t_j}{1-e^{-mk t_j+imk\theta_j}}
 \longrightarrow\frac1{mk(1-iv)}.
\]
For infinite \(v\), the same expression tends to zero: the denominator is asymptotic to \(mk(t_j-i(\theta_j-\theta_0))\). In every case (5) permits taking the limit first in a finite sum and then in the tail. Thus the limit of the scaled logarithm is zero in the infinite-order or infinite-\(v\) cases, and otherwise it equals
\[
 \frac{D(\zeta)}{1-iv},\qquad
 D(\zeta)=\frac{\operatorname{Li}_2(\xi)+
                    \operatorname{Li}_2((-1)^L\xi^{-1})}{mL^2},
 \quad \xi=\zeta^{aL}.
\tag{6}
\]
Here \(\operatorname{Li}_2(w)=\sum_{h\ge1}w^h/h^2\) on \(|w|\le1\); (6) follows by summing \(k=Lh\) and using \(\zeta^{mL}=1\).

We show that for every finite \(v\),
\[
 \Re\frac{D(\zeta)}{1-iv}\le A,
\tag{7}
\]
with equality only when \(\zeta=1\) or \(-1\) and \(v=0\).

First, if \(L\ge2\), the absolute convergence of the dilogarithm gives
\[
 |D(\zeta)|\le\frac{\pi^2}{3mL^2}\le A.
\]
Equality requires \(L=2\) and both dilogarithm arguments equal to one. To see the latter requirement, equality in the series bound \(|\operatorname{Li}_2(w)|\le\pi^2/6\) on the unit circle forces the terms \(w^h\) all to have the same phase, hence \(w=1\). Consequently \(\zeta^{2a}=\zeta^{2m}=1\), and coprimality implies \(\zeta^2=1\). Since \(L=2\), this means \(\zeta=-1\) and \(m\) is odd. Here \(D(\zeta)=A\), giving equality in (7) only at \(v=0\).

It remains to consider \(L=1\). By conjugating if necessary, write \(\xi=e^{i\phi}\) with \(0\le\phi\le\pi\), and define
\[
 R+iI=\operatorname{Li}_2(e^{i\phi})+
                     \operatorname{Li}_2(-e^{-i\phi}),\qquad c_0=\pi^2/12.
\]
The elementary cosine Fourier series and the odd sine series give
\[
 R=c_0-\frac{\phi(\pi-\phi)}2,\qquad
 I=2\sum_{k\ge1,\ k\ {\rm odd}}\frac{\sin(k\phi)}{k^2}
   =\int_0^\phi\log\cot(u/2)\,du.
\tag{8}
\]
For completeness the integral identity follows by integrating
\(2\sum_{k\ {\rm odd}}\cos(ku)/k=\log\cot(u/2)\) on the open interval \((0,\pi)\), using Abel regularization or the logarithm power series. The endpoint logarithmic singularity is integrable; the sine series converges uniformly, so the integral and series have the same limit at zero. Also \(I(\pi-\phi)=I(\phi)\), by oddness of the summation indices.

For \(0<\phi\le\pi/2\), \(\cot(u/2)\le2/u\) and hence
\[
 0<I\le\phi(1+\log(2/\phi)).
\]
The function \(\sqrt{\phi/(\pi-\phi)}(1+\log(2/\phi))\) increases on this interval. Its logarithmic derivative is nonnegative precisely when
\(1+\log(2/\phi)\ge2(\pi-\phi)/\pi\); the difference decreases to \(\log(4/\pi)>0\) at the right endpoint. The maximum is consequently \(1+\log(4/\pi)<\pi/\sqrt6\). The strict bound follows from \(\log u\le u-1\) and \(\pi^2>4\sqrt6\). Symmetry extends the bound to \(0<\phi<\pi\), yielding
\[
 I^2<\frac{\pi^2}{6}\phi(\pi-\phi)=4c_0(c_0-R).
\tag{9}
\]
For real \(R,I\) the supremum of \(\Re((R+iI)/(1-iv))\) over real \(v\) is at most \((R+\sqrt{R^2+I^2})/2\), as is seen by multiplying by \(1+v^2\) or by the two-dimensional quadratic-form bound. Inequality (9) makes this upper bound strictly smaller than \(c_0\), since \(R\le c_0\). Thus (7) is strict for interior \(\phi\). At \(\phi=0,\pi\), we have \(R=c_0,I=0\). The conditions \(\zeta^m=1\) and \(\zeta^a=\pm1\) imply \(\zeta=1\) or \(-1\) by coprimality. Again \(D(\zeta)=A\), and equality requires \(v=0\).

Fix a constant \(0<\delta<1\). Use angles in \([-\pi/2,3\pi/2]\); the two major arcs have \(|\theta|\le\delta t\) and \(|\theta-\pi|\le\delta t\). There exists \(\eta>0\) such that, for all sufficiently small \(t>0\) and angles off both arcs,
\[
 |G_{a,m}(e^{-t+i\theta})|\le \exp((A-\eta)/t).
\tag{10}
\]
Otherwise one could choose \(t_j\downarrow0\) and angles off both arcs with \(t_j\log|G|\ge A-o(1)\). By compactness the angles admit a convergent subsequence and the scaled displacement admits a subsequence as above. Its limiting scaled real logarithm, given by (5)–(7), is strictly less than \(A\) unless the limiting angle is \(0\) or \(\pi\) and \(v=0\). Those last possibilities are excluded by the minor-arc condition, which forces \(|v|\ge\delta\) at either center if \(v\) is finite. The contradiction proves (10).

## 3. The two real-axis expansions

We use the classical single-progression reciprocal product expansion, in the uniform sector form proved with effective estimates by Craig [3, Lemma 2.3 and Proposition 3.1]. For fixed positive integers \(r\le M\), \(z\to0\), \(\Re z>0\), \(|\Im z|\le\delta\Re z\),
\[
 (e^{-rz};e^{-Mz})_\infty^{-1}
 =\frac{\Gamma(r/M)}{\sqrt{2\pi}}(Mz)^{r/M-1/2}
       \exp\!\left(\frac{\pi^2}{6Mz}\right)(1+O(|z|)).
\tag{11}
\]
Powers of \(z\) use the logarithm in the right half-plane. This also follows from the standard \(q\)-gamma asymptotic by Euler–Maclaurin expansion. The elementary factorization
\((-w;Q)_\infty=(w^2;Q^2)_\infty/(w;Q)_\infty\) gives
\[
 (-e^{-rz};e^{-Mz})_\infty^{-1}
 =2^{r/M-1/2}\exp\!\left(-\frac{\pi^2}{12Mz}\right)(1+O(|z|)).
\tag{12}
\]
All constants may depend on the fixed parameters and sector.

Set \(F_+(z)=G_{a,m}(e^{-z})\) and \(F_-(z)=G_{a,m}(-e^{-z})\). Equations (11)–(12) give
\[
 F_+(z)=C_+ z^{\beta_+}\exp(A/z)(1+O(|z|)),
 \qquad \beta_+=\alpha-1/2.
\]
For the negative direction write likewise
\(F_-(z)=C_-z^{\beta_-}\exp(A/z)(1+O(|z|))\).
There are three cases:

- If \(m\) is even, coprimality forces \(a\) odd. Both progressions are odd, and the signed and unsigned factors interchange at the negative direction. Thus
\[
 \beta_-=\tfrac12-\alpha,\qquad
 C_-=\frac{\Gamma(1-\alpha)}{\sqrt{2\pi}}(m/2)^{1/2-\alpha}.
\]
- If \(m\) and \(a\) are both odd, separate even and odd progression indices to use step \(2m\). At the negative direction the ordinary reciprocal factors start at \(a+m,2m-a\) and the signed reciprocal factors start at \(a,m-a\). Their exponential terms add up to \(A/z\) by (11)–(12), and
\[
 \beta_-=\tfrac12,\qquad
 C_-=\frac{\sqrt m}{2\pi}\Gamma((a+m)/(2m))\Gamma(1-a/(2m)).
\]
- If \(a\) is even, \(m\) is odd. The ordinary reciprocal factors now start at \(a,m-a\) with step \(2m\), and the signed factors start at \(a+m,2m-a\) with the same step. Their exponential terms again add up to \(A/z\). The powers and constants are
\[
 \beta_-=-\tfrac12,\qquad
 C_-=\frac{\Gamma(a/(2m))\Gamma((m-a)/(2m))}{2\pi\sqrt m}.
\]

All these constants are strictly positive. Since \(0<\alpha<1/2\), in the first two cases \(\beta_+<\beta_-\); in the third \(\beta_-<\beta_+\).

## 4. Coefficient extraction

For positive \(n\) choose \(t=\sqrt{A/n}\). Cauchy's coefficient formula gives
\[
 g_{a,m}(n)=\frac1{2\pi}\int_{-\pi/2}^{3\pi/2}
 G_{a,m}(e^{-t+i\theta})e^{nt-in\theta}\,d\theta.
\]
The minor-arc integral, by (10), is \(O(\exp((2A-\eta)/t))\). It is negligible compared to any fixed power of \(t\) times \(\exp(2A/t)\).

On a major arc let \(s\) be the displacement from its center and \(z=t-is\). The integrand is \(F_\pm(z)e^{nz}\), with an additional factor \((-1)^n\) on the negative arc. On putting \(s=t^{3/2}u\), the exponential part satisfies
\[
 A/z+nz=2A/t-Au^2+O_u(\sqrt t)
\]
for each fixed real \(u\). Moreover on the entire arc,
\[
 \Re(A/z+nz)=2A/t-\frac{A s^2}{t(t^2+s^2)}
 \le2A/t-\frac{A u^2}{1+\delta^2}.
\]
After division by \(t^{\beta_\pm}\exp(2A/t)\), the integrands are bounded by a constant times the indicated integrable Gaussian: indeed \(|z/t|\) is between \(1\) and \(\sqrt{1+\delta^2}\), so the fixed powers and the uniform remainder in (11)–(12) are bounded. For fixed \(u\), \((z/t)^{\beta_\pm}\to1\). Extending by zero outside the scaled arc \(|u|\le\delta/\sqrt t\), dominated convergence evaluates the major-arc integral (including the factor \(1/(2\pi)\)) as
\[
 \frac{C_\pm}{2\sqrt{\pi A}}\,
 t^{\beta_\pm+3/2}\exp(2A/t)(1+o(1)),
\]
with the stated additional sign on the negative arc. This uses
\(\int_{-\infty}^\infty e^{-Au^2}du=\sqrt{\pi/A}\).

The smaller \(\beta\) wins by a fixed power of \(t\), since the exponential rates are equal. Equivalently the contribution with exponent \(\beta\) is
\[
 \frac{C}{2\sqrt\pi}A^{\beta/2+1/4}
 n^{-\beta/2-3/4}\exp(2\sqrt{An})(1+o(1)).
\]
When \(a\) is odd the positive arc dominates and yields (1). When \(a\) is even the negative arc dominates and yields (2), including its parity sign. Setting \(a=1\) gives (3). This completes the proof. \(\square\)

## 5. Prior work and limits

Seo and Yee [1, §6, Conjecture 21] ask for coefficientwise non-negativity for every \(m\ge4\), with Conjecture 20 the restricted moduli \(m=4d\). Chern [2, Theorem 1.2] treats the particular \(m=4\) series asymptotically; Craig [3, Theorems 1.1–1.2] settles the original \(m=4\) all-coefficients case. Chern's general single-product estimates and Craig's uniform single-product expansions are earlier tools, not new here. Related root-of-unity and single-product formulas are in Males [4, §2–3]. The present proof supplies the different uniform two-real-arc dominance argument for fixed arbitrary \(m,a\) in the indicated range. It establishes eventual strict positivity for all the moduli of Conjecture 21, not coefficientwise positivity at every index.

The adjacent Conjecture 22 about monotonicity with step \(m\) is a different statement. An earlier publicly available note [5] gives a counterexample for odd \(m\ge5\), and explicitly leaves non-negativity unresolved; that result is not claimed here. Burson and Eichhorn's copartition positivity conjecture [6, §5] has an additional numerator \((-q^{a+b};q^m)_\infty\), and its solved diagonal case does not imply this theorem. Li's recent result [7, Theorem 1.6] retains that numerator and assumes \(a\equiv b\pmod m\), again different. The residue-bias asymptotics of Schlosser and Zhou [8] concern different partition generating functions, rather than the signed reciprocal studied here.

Targeted searches of the original question, the generalized signed product, later literature, and public code found no earlier theorem in this precise generality. This is not an absolute priority claim. This note was developed with AI collaboration and checked independently by two AI reviewers; it has not been peer reviewed. The optional coefficient check only corroborates the algebra on small instances; no finite computation is used by the analytic proof.

### References

1. S. Seo and A. J. Yee, *Index of seaweed algebras and integer partitions*, Electronic Journal of Combinatorics 27(1) (2020), P1.47. [doi:10.37236/9054](https://doi.org/10.37236/9054); [arXiv:1910.14369](https://arxiv.org/abs/1910.14369).
2. S. Chern, *Nonmodular infinite products and a conjecture of Seo and Yee*, Advances in Mathematics 417 (2023), 108932. [arXiv:1912.10341v2](https://arxiv.org/abs/1912.10341v2).
3. W. Craig, *Seaweed algebras and the index statistic for partitions*, Journal of Mathematical Analysis and Applications (2023/2024), [arXiv:2112.09269v5](https://arxiv.org/abs/2112.09269v5).
4. J. Males, *A note on the equidistribution of 3-colour partitions*, SIGMA (2024), [arXiv:2307.12955v3](https://arxiv.org/abs/2307.12955v3).
5. Principia Math In Progress, *Odd moduli refute eventual coefficient monotonicity*, MathDB 344349 (18 September 2026), [public source at fixed commit](https://github.com/PrincipiaMathOrg/math-solutions/blob/a1b33719539381f690f2658716ce496d796bd7c9/site-backup/mathdb-344349/mathdb-344349-solution.tex).
6. H. E. Burson and D. Eichhorn, *On the positivity of infinite products connected to partitions with even parts below odd parts and copartitions*, Annals of Combinatorics, [doi:10.1007/s00026-024-00704-3](https://doi.org/10.1007/s00026-024-00704-3), [arXiv:2209.13784](https://arxiv.org/abs/2209.13784).
7. H. Li, *Further results on non-negativity conjectures for copartition products*, [arXiv:2609.16913v1](https://arxiv.org/abs/2609.16913v1) (September 2026).
8. M. J. Schlosser and N. H. Zhou, *Residue class biases in unrestricted partitions, partitions into distinct parts, and overpartitions*, Research in the Mathematical Sciences 12 (2025), 17. [doi:10.1007/s40687-025-00502-0](https://doi.org/10.1007/s40687-025-00502-0).
