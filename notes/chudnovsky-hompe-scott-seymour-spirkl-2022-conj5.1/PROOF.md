# A strict improvement of the diagonal half-threshold in concatenating bipartite graphs

Research note, 29 December 2026. AI-assisted mathematical research with independent internal checks; not peer reviewed.

## Abstract
For the one-sided concatenation function \(\phi\) of Chudnovsky, Hompe, Scott, Seymour and Spirkl, we prove
\[
\phi(x,x)\geq \tfrac12\qquad(x\geq 70439/200000=0.352195).
\]
This strictly lowers the sufficient diagonal threshold given by their Theorem 6.6, the root of \(2x^3=(1-2x)^2\) in \((1/3,1/2)\). The improvement is small. Their question at \(x>1/3\) is not resolved. The proof uses a quantitative near-equality argument for their two-column estimate (Theorem 5.7), followed by an obstruction using two sets of middle vertices. All numerical inequalities are rational certificates and the mathematical proof is finite.

## 1. Background and statement
We use the notation of Chudnovsky et al. [1]. A graph is \((x,y)\)-constrained if it admits a partition into three nonempty stable sets \(A,B,C\), with no edges between \(A\) and \(C\), such that every \(a\in A\) has at least \(x|B|\) neighbours in \(B\) and every \(b\in B\) has at least \(y|C|\) neighbours in \(C\). Let \(R(c)\) be the set of vertices of \(A\) reachable from \(c\) via a two-edge path. Then \(\phi(x,y)\) is the largest guaranteed fraction \(|R(c)|/|A|\) for at least one \(c\). The two additional reverse degree assumptions in the definition of the biconstrained function \(\psi\) are **not** imposed.

The original Conjecture 5.1 [1, p. 21] asks for \(\phi(x,y)\geq1/k\) if \(k\) is a positive integer, \(x+ky>1\) and \(kx+y\geq1\). The authors singled out the question when \(x,y>1/3\), equivalent by coordinatewise monotonicity to the diagonal question for \(x>1/3\). Their Theorem 6.6 [1, p. 33] proves the half bound when \(2x^2y\geq(1-x-y)^2\), and symmetry permits exchanging \(x,y\). Its diagonal threshold in \((1/3,1/2)\) is the unique root \(\alpha\) of \(2x^3=(1-2x)^2\); uniqueness follows because \((1-2x)^2-2x^3\) has negative derivative on that interval. The author-era paper gives the numerical threshold \(0.352202\). The earlier bound \(3/7\) immediately above \(x=1/3\) and the biconstrained diagonal results are also in [1].

**Theorem.** For all \(x,y\in[70439/200000,1]\), \(\phi(x,y)\geq 1/2\).

We prove the diagonal assertion at \(x=70439/200000\); monotonicity then proves the theorem. This is a strict but modest improvement, not the full \(k=2\) assertion or the full conjecture. Throughout, a finite set in a part has mass equal to its cardinality divided by the cardinality of that part. All expectations are uniform in the indicated part or subset.

## 2. A rotated counterexample
Fix \(x=70439/200000\), and put \(z=1-x=129561/200000\). Suppose an \((x,x)\)-constrained graph has \(|R(c)|<|A|/2\) for every \(c\in C\). Add edges from each \(c\in C\) to all vertices of \(A\setminus R(c)\). This creates a triangle-free tripartite graph: a triangle would give an excluded two-edge path. Rotate the ordering of parts to the old \((B,C,A)\) and discard the edges between the first and last parts. In the rotated graph, now called \(G\) with parts \(A,B,C\), each vertex of \(A\) has at least \(x|B|\) neighbours in \(B\), and each vertex of \(B\) has at least \(y|C|\) neighbours in \(C\), for some \(y>1/2\). Such a \(y\) exists because the graph is finite. Every \(c\in C\) has a two-edge reach into \(A\) of mass at most \(z\): before deleting the first-to-last edges, no such reachable vertex could be a neighbour of \(c\), by triangle-freeness, whereas \(c\) was adjacent to at least an \(x\)-fraction of the first part.

By replacing every member of \(B\) by the same number of twins if necessary, then deleting some edges from \(A\) to \(B\), we may assume that each vertex of \(A\) has **exactly** an \(x\)-fraction of the middle part as neighbours. This uses the rational value of \(x\). These operations preserve the outdegree condition of the middle part into \(C\) and cannot enlarge any reach. Since \(y>1/2\), any two middle vertices have a common neighbour in \(C\). Hence the union of their \(A\)-neighbourhoods always has mass at most \(z\).

Write \(w\) for the mass measure within a part, and \(S(b)=N(b)\cap A\) for \(b\in B\).

## 3. One nearly extremal anchor
Choose \(c_0\in C\) maximizing the number of two-edge paths from \(A\) to \(c_0\). Put \(B_1=N(c_0)\cap B\), \(B_2=B\setminus B_1\), and \(t=w(B_1)\). The average over \(c\in C\) of the normalized path count
\[
\frac1{|A||B|}\#\{(a,b):a\sim b,\ b\sim c\}
\]
is at least \(xy\); write its value at \(c_0\) as \(xq\), so \(q\geq y>1/2\). In particular \(t>0\). Also \(t<1\), since otherwise all \(A\) would be reachable from \(c_0\).

Choose \(A_1\subseteq A\) of mass \(z\) containing the entire reach of \(c_0\), and \(A_0=A\setminus A_1\), of mass \(x\). Uniformly cloning vertices in \(A\) ensures that this choice is possible, preserving all ratios and bounds above. No vertex of \(A_0\) has a neighbour in \(B_1\). For \(a\in A_1\), let
\[
d_a=w(N(a)\cap B_1),\quad
\bar d=xq/z,\qquad
V=\frac1{|A|}\sum_{a\in A_1}(d_a-\bar d)^2 .
\]
Here \(|A|^{-1}\sum_{a\in A_1}d_a=xq\).

Choose \(b_1,b_2\) independently uniformly from \(B_1,B_2\), respectively, and put \(U=w(S(b_1)\cup S(b_2))\), with slack \(L=z-U\geq0\). For a vertex in \(A_1\), its inclusion probability in this union is \(d_a/t+(x-d_a)/(1-t)-d_a(x-d_a)/(t(1-t))\). For a vertex in \(A_0\), it is \(x/(1-t)\). Summing and multiplying by \(t(1-t)\), we obtain
\[
t(1-t)\mathbb E U=xq(1-2t-x)+x t+V+x^2q^2/z.
\]
Equivalently, the completion of squares used in [1, Theorem 5.7] gives the exact identity
\[
zt(1-t)\mathbb E L+
(zt-xq+(x-z)/2)^2+zV+x^3(q-1/2)=\Delta,
\qquad
\Delta=\frac{(1-2x)^2-2x^3}{4}.
\tag{1}
\]
All terms on the left are nonnegative. At our rational value of \(x\),
\[
\Delta=\frac{94464770962}{32000000000000000}
<3\cdot10^{-6}.
\]
In particular the original threshold \(\alpha\) is strictly greater than \(x\).

For clarity, all decimal constants below denote exact terminating rationals. From (1) we get
\[
0<q-\tfrac12<0.00007,\quad 0.497<t<0.503,\quad
V<3\cdot10^{-6}/0.647,\quad \mathbb E L<0.000019.
\tag{2}
\]
Indeed \(x>0.352\), \(0.647<z<0.648\), so \(q-1/2\leq\Delta/x^3\); also
\[
|t-1/2|
\leq(\sqrt{\Delta}+\Delta/x^2)/z
<0.003,
\]
using \(\sqrt{\Delta}<0.001733\). For the last bound in (2), \(zt(1-t)>0.647\,(0.497)^2\). These estimates will be used only with a comfortable slack.

## 4. Two sets of good middle vertices
First, for \(b\in B_1\) define \(v_b=w(S(b))\) (its neighbours all lie in \(A_1\)), and \(L_b=\mathbb E_{b_2\in B_2}[z-w(S(b)\cup S(b_2))]\). Let
\[
B_1^*=\{b\in B_1:L_b\leq0.005\}.
\]
By (2) and Markov's inequality, the fraction of \(B_1\) omitted is less than \(0.0038\); in particular \(B_1^*\ne\varnothing\).

We show that every member of \(B_1^*\) has more than \(0.335\) of \(A\) as neighbours. Set \(r_2=(x-\bar d)/(1-t)\), \(s=x/(1-t)\). Directly averaging the union for fixed \(b\) yields
\[
\mathbb E_{b_2} U(b,b_2)=(1-r_2)v_b+zr_2+xs+e_b,
\quad
|e_b|\leq\frac{\sqrt{zV}}{1-t}.
\tag{3}
\]
To see the error formula, average the contribution of the points of \(A_1\setminus S(b)\). Their \(B_2\)-neighbour fractions are \((x-d_a)/(1-t)\); replace this by \(r_2\) and use Cauchy--Schwarz over \(A_1\). The contribution from \(A_0\) is exactly \(xs\).

The mean of \(v_b\) over \(B_1\) is \(xq/t>0.3499\) by double counting. Also \(0\leq r_2<0.164\) (the upper estimate uses \(q\geq1/2\) and \(1-t>0.497\)). By subtracting the average version of (3) from its fixed-\(b\) version, and using \(L_b\leq0.005\), \(\mathbb E L\geq0\), and \(2\sqrt{zV}/(1-t)<0.007\), we have, for \(b\in B_1^*\),
\[
(1-r_2)(v_b-\mathbb E_{B_1}v_b)>-0.012 .
\]
Consequently \(v_b>0.3499-0.012/0.836>0.335\).

The mean value \(\bar d/t\) of \(d_a/t\) on \(A_1\) is greater than \(0.539\), since \(x>0.352\), \(q>1/2\), \(z<0.648\), \(t<0.503\). Thus the mass (relative to all \(A\)) of vertices \(a\in A_1\) with \(d_a/t<0.44\) is less than
\[
\frac{3\cdot10^{-6}/0.647}{(0.099\cdot0.497)^2}<0.002
\tag{4}
\]
by (2). Every other vertex of \(A_1\) has more than \(0.43\) of \(B_1^*\) as neighbours: discarding less than \(0.0038\) of \(B_1\) leaves at least \(0.44-0.0038>0.43\) of the original \(B_1\), and the new denominator can only be smaller.

Next define
\[
B_2^*=\{b\in B_2:w(S(b)\cap A_0)\geq 0.003\}.
\]
The average of \(w(S(b)\cap A_0)\) over \(B_2\) is \(xs=x^2/(1-t)>0.24\), so \(B_2^*\) is nonempty. For \(a\in A_0\), the fraction of \(B_2\) in its neighbourhood is exactly \(s=x/(1-t)\). The total lost neighbourhood fraction, measured by
\[
\frac1{|A|}\sum_{a\in A_0}\frac{|N(a)\cap(B_2\setminus B_2^*)|}{|B_2|},
\]
is at most \(0.003\), by reversing the summation and the definition of \(B_2^*\). Thus the mass of rows in \(A_0\) which lose a fraction greater than \(0.09\) is at most \(1/30\). Every other vertex of \(A_0\) has more than \(0.60\) of \(B_2^*\) as neighbours: its surviving fraction of \(B_2\) is at least \(s-0.09>0.60\), again with no increase of denominator.

## 5. The contradiction
For each \(c\in C\) put
\[
p_i(c)=\frac{|N(c)\cap B_i^*|}{|B_i^*|},\qquad i=1,2.
\]
If \(p_1(c),p_2(c)>0\), we must have \(p_1(c)\leq0.57\). Otherwise, since each of the good vertices of \(A_1\) (all but mass \(0.002\)) has more than \(0.43\) of \(B_1^*\) as neighbours, \(c\) reaches every such vertex. In addition, any neighbour of \(c\) from \(B_2^*\) supplies at least mass \(0.003\) from \(A_0\), giving reach greater than \(z\).

Likewise if both fractions are positive, we must have \(p_2(c)\leq0.40\). Otherwise \(c\) reaches every good vertex of \(A_0\) (mass at least \(x-1/30\)), and any one neighbour in \(B_1^*\) supplies more than \(0.335\) of \(A_1\), disjoint from \(A_0\). The total exceeds \(z\), because \(x-1/30+0.335>0.648>z\). These contradictions use only the bound on each reach, not an average approximation.

Therefore \(p_1(c)+p_2(c)\leq0.97\) whenever both terms are positive, and is at most 1 otherwise. But double counting the edges from the two nonempty sets \(B_i^*\) into \(C\) gives \(\mathbb E_C p_i(c)\geq y>1/2\) for each \(i\), a contradiction. This proves the theorem. \(\square\)

## 6. Scope, attribution and verification
The rotation is the triangle-free reformulation (and symmetry of \(\phi\)) from [1, Section 2]. The two-column calculation and completing the square are [1, Theorem 5.7], not a new first-moment or Cauchy--Schwarz technique. Our addition is retaining its small slack and squared deviation, extracting two good middle-vertex sets at the explicit rational \(x\), and the final two-group contradiction. The proof uses no bound on the sizes of the three parts. The short Python file checks the exact rational numerical inequalities, and performs algebraic identity checks; the result is not a finite scan of graphs.

For prior scope, Hompe's separate 2019 preprint [2] was withdrawn in June 2022 after its work was integrated into [1]. A public 2026 repository [3] studies the different ceiling-formula question (already refuted in [1]) and biconstrained symmetry (its note gives a counterexample to \(\psi\)-symmetry). Neither of those target statements is the mono-constrained half-threshold result above. Targeted literature and source checks found no overlapping proof of this precise stronger threshold; that is not a guarantee of priority. In particular we do not claim to resolve the full original question.

## References
[1] M. Chudnovsky, P. Hompe, A. Scott, P. Seymour, S. Spirkl, "Concatenating bipartite graphs," *Electronic Journal of Combinatorics* 29(2) (2022), P2.47. [DOI:10.37236/8451](https://doi.org/10.37236/8451). [Published PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v29i2p47/pdf), especially Sections 2, 5 and 6.

[2] P. Hompe, "Some results on concatenating bipartite graphs," [arXiv:1908.07453v3](https://arxiv.org/abs/1908.07453), withdrawn.

[3] Graph-Theory-LLM-Proofs, [verification/1902.10878__00.md](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/verification/1902.10878__00.md) and [note on biconstrained symmetry](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/to_review/src/1902.10878__01/note.tex), fixed commit 346c3b2a7166fac13e12bda4bea4f7588f4ec9f7.
