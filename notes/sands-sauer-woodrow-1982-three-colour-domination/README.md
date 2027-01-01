# An explicit bound of 119 for monochromatic-path domination in three-coloured tournaments

**AI-assisted research note.** This is a partial quantitative result on the Erdős–Sands–Sauer–Woodrow problem. It does not prove the conjectured value \(f(3)=3\), and it is not a peer-reviewed publication. The comparison is with the explicit numerical bound obtained from the proof in [5]; no claim of absolute priority or of surveying every unpublished bound is made.

## Abstract

Let \(T\) be a finite tournament with its arcs coloured using at most three colours. There is a set of at most \(119\) vertices such that every vertex outside the set is reachable from some member of the set by a monochromatic directed path. Equivalently, by reversing every arc, there is an absorbing set of the same size. We refine the fixed-point argument of Colinot and Newman [5] in two ways: we allow unequal thresholds on the masses of predecessors and successors in each colour, and we bound the comparable-pair mass in each record class using a topological ordering of the strongly connected components of the corresponding quasi-order. The resulting inequality has an entirely rational certificate for \(m=119\). The proof in [5] with its stated threshold yields \(184\) for three colours; the present note improves that explicit bound, not the conjectured optimum \(3\).

## 1. Problem and previous bounds

A tournament is an orientation of the complete graph on a finite vertex set \(V\). A monochromatic directed path is a directed path all of whose arcs share a colour. We permit paths of length zero for a vertex reaching itself. Write \(f(k)\) for the least universal upper bound on the size of an absorbing set in a tournament with at most \(k\) arc colours. An absorbing set \(S\) has the property that every vertex of \(V\setminus S\) reaches some member of \(S\) by a monochromatic directed path. Reversing all arcs exchanges absorption and domination from \(S\); since the class of tournaments under consideration is invariant under reversal, their universal bounds are equal.

Sands, Sauer and Woodrow [1, p. 274] posed the finiteness question, credited also to Erdős, and specifically asked whether \(f(3)=3\). Their nine-vertex example establishes \(f(3)\ge 3\); their two-colour theorem gives \(f(2)=1\). The three-colour question also appears explicitly in Pálvölgyi and Gyárfás [2, Conjecture 3(b)]. Bousquet, Lochet and Thomassé [3, Theorem 6] proved the finiteness assertion for every \(k\), with a bound of order \(k^{k+2}\log(2k)\). This resolves the existence question, not the sharp three-colour question. Damásdi and Pálvölgyi [4, Open questions, p. 21 of the cited arXiv version] still discuss \(f(3)=3\) as the conjectured optimum; their stronger multi-set version is not the problem solved here. Bang-Jensen and Gutin [6, Conjecture 13.2, p. 26 of their manuscript] report, citing a 1994 private communication, that a counterexample would have at least nineteen vertices. That is a statement about small orders, not a universal upper bound of eighteen.

In Appendix B of [5], Colinot and Newman establish a bound of order \(k^2 2^k\) using a fixed point of a probability distribution on the vertices. They explicitly credit the fixed-point proof in that appendix to GPT-Astra. In the notation of Section 2 below, their Claim 7 supplies a vertex and colour with predecessor and successor masses both at least
\[
\delta=\frac{1}{k2^{k+1}}.
\]
If no dominating set of size at most \(m\) exists, their proof gives
\[
\delta\le (1-\delta)^m.
\]
For \(k=3\), this is \(\delta=1/48\), and the inequality is impossible for \(m=184\), since
\[
47^{184}<48^{183}.
\]
Thus \(f(3)\le 184\) is an explicit consequence of the proof as presented there. The result below is a refinement of that argument. We do not claim that \(184\) was the best possible bound obtainable by other methods, or that \(119\) is optimal.

## 2. Quasi-orders and the fixed-point inequality

For a relation \(R\) on \(V\) write
\[
R^-(v)=\{u\in V:(u,v)\in R\},\qquad
R^+(v)=\{u\in V:(v,u)\in R\}.
\]
A quasi-order is a reflexive and transitive relation. For each colour \(i\), define \(R_i\) by monochromatic directed reachability in that colour, including the identity. These are quasi-orders: concatenating two directed paths of the same colour gives a directed walk of that colour, from which repeated vertices can be removed to obtain a directed path. Every pair of distinct vertices is comparable in at least one \(R_i\), because the original arc between them gives one direction in some colour.

We work with domination from a set \(S\), that is, every \(v\in V\) belongs to \(\bigcup_{x\in S,i\in[k]}R_i^+(x)\). The reduction above is also used by [3, Section 1] and [5, Appendix B]. The following fixed-point inequality is exactly the mechanism used in [5]; we state it separately to clarify which part of the argument is inherited.

**Lemma 1 (fixed-point inequality).** Suppose a nonempty finite set \(V\) has \(k\) quasi-orders \(R_1,\ldots,R_k\), and no set of at most \(m\) vertices dominates \(V\) under their union, where \(m\ge 1\). There is a probability distribution \(p\) on \(V\) for which, for every \(v\in V\) and \(i\in[k]\),
\[
p(R_i^+(v))\le \bigl(1-p(R_i^-(v))\bigr)^m.                 \tag{1}
\]

**Proof.** For every ordered \(m\)-tuple \(x=(x_1,\ldots,x_m)\in V^m\), choose a vertex \(h(x)\) not reached from any \(x_j\) in any relation. This is possible even for tuples with repeated entries because the set of their entries has size at most \(m\). Fix the choices. The map
\[
F(p)(y)=\sum_{\substack{x\in V^m\\h(x)=y}}\prod_{j=1}^m p(x_j)
\]
takes the probability simplex on \(V\) continuously into itself. Indeed its coordinates are nonnegative polynomials summing to \(1\). By Brouwer's fixed-point theorem there is \(p\) with \(F(p)=p\).

Let \(X_1,\ldots,X_m\) be independent samples with distribution \(p\) and set \(Y=h(X_1,\ldots,X_m)\). Then \(Y\) also has distribution \(p\). Fix \(i,v\), and put \(A=R_i^-(v)\) and \(B=R_i^+(v)\). If some \(X_j\in A\) and \(Y\in B\), transitivity gives \((X_j,Y)\in R_i\), contrary to the choice of \(h\). Hence
\[
p(B)=\Pr(Y\in B)\le \Pr(X_j\notin A\text{ for all }j)
=(1-p(A))^m.
\]
This is (1). \(\square\)

The inequality is one-sided: it links the out-mass to the in-mass, and does not require a second fixed point for the reversed relations.

## 3. A weighted comparable-pair bound

All masses in this section are with respect to a fixed nonnegative weight function \(p\); they need not sum to one on the subset under consideration. For a set \(W\subseteq V\) of mass \(s=p(W)\), and a quasi-order \(Q\) restricted to \(W\), define its unordered comparable-pair mass by
\[
M(Q,W)=\sum_{\substack{\{u,v\}\subseteq W\\u\ne v\\
 (u,v)\in Q\ \text{or}\ (v,u)\in Q}}p(u)p(v)
+\frac12\sum_{v\in W}p(v)^2.                                \tag{2}
\]
The first sum counts each two-element subset once. The second is half the diagonal mass. The inclusion of this term is useful because the mass of all unordered pairs, with this convention, is exactly
\[
\sum_{\{u,v\}\subseteq W,\ u\ne v}p(u)p(v)
+\frac12\sum_{u\in W}p(u)^2=\frac{s^2}{2}.                   \tag{3}
\]
We use the diagonal term because every quasi-order is reflexive, rather than discarding it when the distribution has atoms.

**Lemma 2 (comparable-pair bound).** If \(p(Q^+(u)\cap W)\le d\) for every \(u\in W\) and \(0\le d\le s\), then
\[
M(Q,W)\le ds-\frac{d^2}{2}.                                 \tag{4}
\]
The same statement holds with \(Q^-\) in place of \(Q^+\).

**Proof.** Mutual comparability in \(Q\) is an equivalence relation, since \(Q\) is reflexive and transitive. Its equivalence classes are the strongly connected components of the relation. Between distinct classes, \(Q\) induces a partial order. Choose a linear extension of that partial order and list the vertices class by class, making an arbitrary order within each class. Thus if distinct vertices are comparable, the earlier one relates to the later one. In the same component both directions hold.

Place disjoint consecutive half-open intervals of lengths \(p(u)\), in this order, in \([0,s)\), one interval per \(u\in W\). Vertices of zero weight contribute empty intervals and cause no difficulty. For almost every \(x\in[0,s)\), let \(u(x)\) be the associated vertex. Consider the set of \(y>x\) such that \((u(x),u(y))\in Q\). Its length is at most \(d\), because all such \(y\) lie in intervals belonging to \(Q^+(u(x))\cap W\). It is also at most \(s-x\). Consequently, integrating over \(x\), the measure of these ordered real pairs is at most
\[
\int_0^s\min(d,s-x)\,dx
=\int_0^{s-d} d\,dx+\int_{s-d}^s(s-x)\,dx
=ds-\frac{d^2}{2}.                                         \tag{5}
\]
This measure is precisely (2): any two distinct comparable vertices give a rectangle of area \(p(u)p(v)\) in the forward order, and the same-vertex interval gives a triangle of area \(p(u)^2/2\) by reflexivity. No comparable pair is lost or double-counted. The order was used only to calculate this mass; (2) itself does not depend on the order. Reversing \(Q\) preserves its unordered comparable pairs and proves the in-mass version. \(\square\)

## 4. Unequal thresholds in the fixed-point argument

We now combine the two observations. We give the general form of the numerical criterion so that the origin of the three-colour constants is explicit.

**Lemma 3 (threshold criterion).** Let \(R_1,\ldots,R_k\) be quasi-orders on a nonempty finite set \(V\) such that each pair of distinct vertices is comparable in at least one relation. Let \(m\ge 1\) be an integer, and let \(a,b\in(0,1)\) satisfy
\[
(1-a)^m<b.                                                 \tag{6}
\]
For \(0\le j\le k\), set
\[
D_j=ja+(k-j)b,\qquad E_j=ja^2+(k-j)b^2,
\qquad C_j=D_j+\sqrt{D_j^2-E_j}.                            \tag{7}
\]
If
\[
\sum_{j=0}^k\binom{k}{j} C_j<1,                            \tag{8}
\]
then \(V\) admits a dominating set of size at most \(m\) under the union of the relations.

**Proof.** Suppose that there is no such set, and apply Lemma 1. For every vertex \(u\) and colour \(i\), the fixed-point identity and (6) give the following alternatives. If \(p(R_i^-(u))<a\), record the symbol \(-\) for that colour. Otherwise \(p(R_i^-(u))\ge a\), and then
\[
p(R_i^+(u))\le (1-p(R_i^-(u)))^m\le(1-a)^m<b.
\]
Record \(+\) in this case. Thus each vertex receives one record in \(\{-,+\}^k\), with a definite rule even when it satisfies both small-mass conditions. This yields a partition into at most \(2^k\) record classes.

Fix one class \(W\) with exactly \(j\) minus symbols and mass \(s\). For each colour \(i\), reverse \(R_i\) on \(W\) if the record is minus, and leave it unchanged if the record is plus. Call the resulting quasi-order on \(W\) \(Q_i\). Then \(p(Q_i^+(u))<d_i\) for every \(u\in W\), where \(d_i=a\) for a minus and \(d_i=b\) for a plus. In particular,
\[
\sum_i d_i=D_j,\qquad \sum_i d_i^2=E_j.
\]
We prove \(s\le C_j\). The discriminant \(D_j^2-E_j\) is nonnegative, since it is twice the sum of the products \(d_i d_l\) over distinct \(i<l\). The bound is immediate if \(s<\max_i d_i\), since \(C_j\ge D_j\ge\max_i d_i\); this also handles empty or zero-mass classes. Otherwise \(s\ge d_i\) for all \(i\), so Lemma 2 applies to every colour. Reversals do not change comparability, so every distinct pair in \(W\) is comparable in one or more of the \(Q_i\). Their diagonal masses also cover the diagonal term in (3), because \(k\ge 1\). Adding their upper bounds (4) gives
\[
\frac{s^2}{2}\le\sum_{i=1}^k M(Q_i,W)
\le \sum_{i=1}^k\left(d_i s-\frac{d_i^2}{2}\right)
=D_j s-\frac{E_j}{2}.
\]
Equivalently,
\[
(s-D_j)^2\le D_j^2-E_j,
\]
and hence \(s\le C_j\).

For each \(j\), exactly \(\binom{k}{j}\) possible records have \(j\) minus symbols, whether or not the respective classes are nonempty. Summing the bound over the entire partition gives
\[
1=\sum_W p(W)\le \sum_{j=0}^k\binom{k}{j}C_j<1,
\]
a contradiction. \(\square\)

The two changes relative to Claim 7 of [5] are the asymmetric choice (6) and the subtraction of the quadratic tail contribution \(d_i^2/2\) in (4). The proof retains the same Brouwer map as [5]. No independence between the different record classes or the different colours is assumed.

## 5. Exact three-colour certificate

**Theorem.** Every finite tournament whose arcs have at most three colours admits a monochromatic-path absorbing set of at most \(119\) vertices. In particular,
\[
3\le f(3)\le119.                                          \tag{9}
\]

**Proof.** The empty tournament needs no vertices. For a nonempty tournament, consider first domination from a set. Define the three quasi-orders by its monochromatic directed paths as in Section 2. An unused colour may be represented by the identity relation. We apply Lemma 3 with
\[
k=3,\quad m=119,\quad a=\frac{211}{5000},\quad b=\frac{37}{6250}.
\]
The threshold condition (6) amounts to the exact integer inequality
\[
6250\cdot4789^{119}<37\cdot5000^{119},                      \tag{10}
\]
which is checked using integer exponentiation in the accompanying verifier.

It suffices to bound the roots \(C_j\) by the rationals in the next table. All entries are exact.

| \(j\) | Proposed bound \(c_j\) | \(c_j^2-2D_jc_j+E_j\) |
|---:|---:|---:|
| 0 | \(3227/100000\) | \(2617/10^{10}\) |
| 1 | \(8675/100000\) | \(5553/10^{10}\) |
| 2 | \(15786/100000\) | \(1689/(25\cdot 10^8)\) |
| 3 | \(22998/100000\) | \(5961/(25\cdot 10^8)\) |

Indeed, each \(c_j>D_j\), and each entry in the last column is positive. These facts are direct rational computations from (7); they imply
\[
(c_j-D_j)^2>D_j^2-E_j,\qquad c_j>C_j.
\]
The binomially weighted total of the proposed bounds is
\[
\begin{aligned}
c_0+3c_1+3c_2+c_3
&=\frac{3227+3\cdot8675+3\cdot15786+22998}{100000}\\
&=\frac{12451}{12500}<1.
\end{aligned}                                             \tag{11}
\]
This verifies (8) without computing any irrational square root or using floating-point arithmetic. By Lemma 3 there is a dominating set of size at most \(119\). Reversing all arcs establishes the same absorption bound. The lower bound in (9) is the original example of [1, p. 274]. \(\square\)

The reduction from the explicit \(184\) deduced from [5] to \(119\) is \(65\) vertices, about \(35.3\%\) of that earlier bound. This numerical comparison is not a claim to have resolved the sharp conjecture or to have improved every possible earlier argument.

## 6. Reproducibility and exact scope

The accompanying `verify.py` uses only the Python standard library. It checks the two powers in (10) and in the comparison with \(184\), the four rational discriminant comparisons, and the sum in (11). It also enumerates the reflexive transitive relations on a four-element labelled set, and for a finite collection of nonnegative integer weights checks the comparable-pair formula and bound in Lemma 2 for the topological orders and the reversed relations. A separate finite regression on randomly generated small coloured tournaments checks the completeness of monochromatic reachability and the weighted pair-cover inequality used in Lemma 3. The fixed seed makes this regression reproducible. These regressions illustrate the algebra and the finite structural identities, including zero weights and multi-vertex equivalence classes. They are not an enumeration of all possible counterexamples, do not assume a computational approximation to the fixed point, and do not substitute for the preceding proof.

`note.tex` is a generated LaTeX version of this note; `verification.txt` is the output of the exact arithmetic and finite regression. The latter files can be regenerated with

```sh
python3 -B verify.py
pandoc -s --wrap=none -f markdown+tex_math_dollars+tex_math_single_backslash -t latex README.md
```

The argument establishes only the stated universal upper bound. It does not decide \(f(3)=3\), solve the stronger multi-set version in [4], give an improved theorem about rainbow triangles, or make claims on a best-known optimum for other values of \(k\). The original motivating existence result is due to [3]; the fixed-point scheme and explicit benchmark are due to [5]. This note's refinement and its certificate are presented for independent mathematical checking, with no claim of external refereeing.

## References

[1] B. Sands, N. Sauer, and R. Woodrow, *On monochromatic paths in edge-coloured digraphs*, Journal of Combinatorial Theory, Series B **33**(3) (1982), 271–275. DOI: [10.1016/0095-8956(82)90047-8](https://doi.org/10.1016/0095-8956(82)90047-8). The original problem and the nine-vertex lower-bound example occur on p. 274; Corollary 2 gives the two-colour theorem. [Publisher full text](https://www.sciencedirect.com/science/article/pii/0095895682900478).

[2] D. Pálvölgyi and A. Gyárfás, *Domination in transitive colorings of tournaments*, Journal of Combinatorial Theory, Series B **107** (2014), 1–11. DOI: [10.1016/j.jctb.2014.02.001](https://doi.org/10.1016/j.jctb.2014.02.001). Conjecture 3(b) in the [author's manuscript](https://www.renyi.hu/~gyarfas/Cikkek/164_transitive.pdf), p. 5.

[3] N. Bousquet, W. Lochet, and S. Thomassé, *A proof of the Erdős–Sands–Sauer–Woodrow conjecture*, Journal of Combinatorial Theory, Series B **137** (2019), 316–319. DOI: [10.1016/j.jctb.2018.11.005](https://doi.org/10.1016/j.jctb.2018.11.005). See [arXiv:1703.08123v1](https://arxiv.org/pdf/1703.08123v1), Theorem 6 and Section 1.

[4] G. Damásdi and D. Pálvölgyi, *Three-chromatic geometric hypergraphs*, Journal of the European Mathematical Society **28** (2026), 2637–2657. DOI: [10.4171/JEMS/1516](https://doi.org/10.4171/JEMS/1516). [arXiv:2112.01820v2](https://arxiv.org/pdf/2112.01820v2), Theorems 2.4 and 2.5, and Open questions (p. 21).

[5] P. Colinot and A. Newman, *Elections, Fractional Dichromatic Number and Domination in Tournaments and Digraphs*, [arXiv:2609.35186v2](https://arxiv.org/pdf/2609.35186v2), revised 16 November 2026. Appendix B, pp. 20–22, especially Theorem 18 and Claim 7; Section 7 and Appendix B describe the AI provenance of that fixed-point proof. The value \(184\) above is derived from the explicit threshold and inequality in their proof.

[6] J. Bang-Jensen and G. Gutin, *Paths, trees and cycles in tournaments*, [author-hosted survey manuscript](https://www.cs.rhul.ac.uk/home/gutin/paperstsp/t1.pdf), Conjecture 13.2, p. 26, and reference [34] (A. Bialostocki, private communication, 1994). The statement there concerns the minimum order of a counterexample, not a universal bound of eighteen.
