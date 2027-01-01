---
title: "An all-positive counterexample to the lattice-polygon volume-polynomial conjecture"
date: "1 January 2027"
---

## Abstract

Soprunov and Soprunova's Conjecture 6.1 (2024) proposes that the determinant and principal-minor inequalities for three planar convex bodies suffice for the normalized volume polynomial of three lattice polygons, provided the associated symmetric matrix has nonnegative integer entries. We refute this statement, even with all entries positive, all two-dimensional principal minors strictly negative, and positive determinant. The matrix with diagonal entries \(1\) and off-diagonal entries \(2,2,5\) is one counterexample. More generally, off-diagonal entries \(r,s,rs+1\) yield a counterexample for every pair of integers \(r,s\geq 2\). The obstruction is an application of the known simplex Bézout inequality: normalized lattice area one forces the first polygon to be a unimodular triangle. We supply the short planar argument explicitly.

This is an AI-assisted research note. The result concerns the cited conjecture, not a new mixed-volume inequality or a complete characterization of ternary lattice volume polynomials.

## 1. The conjecture

For a nonempty planar lattice polytope \(P\), let \(\operatorname{Vol}_2(P)=2\operatorname{area}(P)\). This normalization assigns volume one to the standard lattice triangle
\[
\Delta=\operatorname{conv}\{(0,0),(1,0),(0,1)\}.
\]
Write \(V(P,Q)\) for the normalized mixed area:
\[
V(P,Q)=\frac{\operatorname{Vol}_2(P+Q)-\operatorname{Vol}_2(P)-\operatorname{Vol}_2(Q)}{2}.
\]
Thus \(V(P,P)=\operatorname{Vol}_2(P)\). Mixed area is symmetric, invariant under independent translations and simultaneous unimodular coordinate changes, homogeneous in each argument and monotone under inclusion. These properties are standard; see [1, Section 2] and [3, Section 2]. The associated normalized volume polynomial is
\[
\begin{aligned}
\operatorname{Vol}_2(xP+yQ+zR)={}&
\operatorname{Vol}_2(P)x^2+\operatorname{Vol}_2(Q)y^2+
\operatorname{Vol}_2(R)z^2\\
&+2V(P,Q)xy+2V(P,R)xz+2V(Q,R)yz .
\end{aligned}
\]
All coefficients in the corresponding symmetric matrix are nonnegative integers.

Soprunov and Soprunova [1, Conjecture 6.1] ask whether every symmetric \(3\times3\) matrix \(M=(m_{ij})\) with nonnegative integer entries satisfying
\[
\det M\geq0,\qquad m_{ii}m_{jj}-m_{ij}^{\,2}\leq0
\quad(1\leq i<j\leq3)
\]
is the matrix of a normalized volume polynomial of three lattice polygons. We use the exact normalized setting in [1]. Nonnegative coefficients include the possibility of lower-dimensional polytopes, but our counterexamples have three strictly positive diagonal entries and therefore force all three sought polygons to be two-dimensional.

The analogous two-polygon characterization is a theorem of [1, Theorem 4.2]. The three-polygon square-free realization result in [3, Proposition 3.1] allows arbitrary three mixed areas using segments, hence with zero diagonals. The obstructions in [3, Section 8] for four polygons concern a different square-free problem and do not address the prescribed diagonal entries in Conjecture 6.1.

## 2. The known simplex obstruction

**Lemma.** If \(P,Q,R\) are planar lattice polytopes and \(\operatorname{Vol}_2(P)=1\), then
\[
V(Q,R)\leq V(P,Q)V(P,R).
\tag{1}
\]

The inequality is the planar case of the simplex Bézout inequality [2, Theorem 2.5, equation (2.1)], after using normalized volumes. We give the elementary direct proof to make the application self-contained.

Because \(P\) has normalized area one, it has exactly three extreme vertices: any triangulation of a convex polygon using its vertices has nondegenerate lattice triangles of positive integer normalized areas. Thus there is precisely one triangle, and its two edge vectors from any vertex have determinant of absolute value one. After a lattice translation and a unimodular linear transformation, we can take \(P=\Delta\).

For a compact convex set \(K\), write \(h_K(u)=\max_{v\in K}\langle u,v\rangle\). The three primitive outer normals to the sides of \(\Delta\) are \((-1,0),(0,-1),(1,1)\), each with corresponding lattice side length one. The mixed-area support formula [1, equation (2.1)] gives
\[
V(\Delta,K)=h_K(-1,0)+h_K(0,-1)+h_K(1,1).
\]
For a lattice polytope \(K\), this is
\[
\max_{(u,v)\in K}(u+v)-\min_{(u,v)\in K}u-\min_{(u,v)\in K}v.
\]
Independently translating \(K\) by the negative of these two coordinate minima places it in \(V(\Delta,K)\Delta\). This is also the containment statement in [3, Proposition 2.2(2)]. Apply it to \(Q\) and \(R\). By monotonicity and homogeneity,
\[
V(Q,R)
\leq V\big(V(\Delta,Q)\Delta,V(\Delta,R)\Delta\big)
=V(\Delta,Q)V(\Delta,R),
\]
since \(V(\Delta,\Delta)=1\). This proves (1).

## 3. Refutation with strictly positive entries

**Theorem.** For all integers \(r,s\geq2\), let
\[
M_{r,s}=
\begin{pmatrix}
1&r&s\\
r&1&rs+1\\
s&rs+1&1
\end{pmatrix}.
\]
Then \(M_{r,s}\) satisfies all the hypotheses of [1, Conjecture 6.1], with strict principal-minor and determinant inequalities, but is not the matrix of the normalized volume polynomial of three lattice polygons.

**Proof.** All entries are positive integers. The two-dimensional principal minors are
\[
1-r^2,\qquad 1-s^2,\qquad 1-(rs+1)^2,
\]
all strictly negative. Expanding the determinant gives
\[
\begin{aligned}
\det M_{r,s}
&=1+2rs(rs+1)-r^2-s^2-(rs+1)^2\\
&=r^2s^2-r^2-s^2\\
&=(r^2-1)(s^2-1)-1>0.
\end{aligned}
\]
Suppose that a triple \(P,Q,R\) of lattice polygons realizes this matrix. Comparing coefficients forces
\[
\operatorname{Vol}_2(P)=1,\quad
V(P,Q)=r,\quad V(P,R)=s,\quad V(Q,R)=rs+1.
\]
Inequality (1) gives \(rs+1\leq rs\), which is impossible.

In particular, \(r=s=2\) gives
\[
M_{2,2}=\begin{pmatrix}1&2&2\\2&1&5\\2&5&1\end{pmatrix},
\quad\det M_{2,2}=8.
\]
Its principal two-dimensional minors are \(-3,-3,-24\). Its associated quadratic form is
\[
x^2+y^2+z^2+4xy+4xz+10yz.
\]
This single all-positive example already refutes Conjecture 6.1. The parameterized family shows that the obstruction is not isolated.

## 4. Scope and reproducibility

The essential geometric input is the known Bézout inequality for simplices [2], which predates the conjecture, or equivalently for the present application the elementary triangle containment formula [3, Proposition 2.2(2)]. The contribution is the explicit counterexample and its family, obtained by applying that known inequality to the distinct arithmetic realization conjecture.

This does not determine a full replacement criterion for ternary lattice volume polynomials, and it does not address [1, Conjecture 6.2]. The continuous Heine--Shephard problem is different; the recent treatment [4] concerns arbitrary real convex sets without requiring lattice vertices.

The accompanying Python script checks the matrix arithmetic on a finite grid and, separately, enumerates the lattice triangles in \(2\Delta\) with normalized area one and mixed area two against \(\Delta\). Among those candidates it checks the possible pairwise mixed areas by integer convex hulls and the shoelace formula. These are finite regressions and are not needed for the analytic proof.

A bounded literature and public code search did not locate this explicit refutation of [1, Conjecture 6.1]. We do not assert absolute priority. This is an internally checked research result, not a claim of external peer review.

## References

[1] I. Soprunov and J. Soprunova, *The volume polynomial of lattice polygons*, Proceedings of the American Mathematical Society **152** (12) (2024), 5313--5325. DOI: [10.1090/proc/16938](https://doi.org/10.1090/proc/16938). [arXiv:2401.06111v2](https://arxiv.org/abs/2401.06111v2). Conjecture 6.1; Theorem 4.2; Section 2.

[2] I. Soprunov and A. Zvavitch, *Bezout inequality for mixed volumes*, International Mathematics Research Notices (2016), no. 23, 7230--7252. DOI: [10.1093/imrn/rnv390](https://doi.org/10.1093/imrn/rnv390). [arXiv:1507.00765v3](https://arxiv.org/abs/1507.00765v3). Theorem 2.5.

[3] D. Gerrity and I. Soprunov, *On the discrete Heine-Shephard problem for four lattice polygons*, [arXiv:2602.16104v1](https://arxiv.org/abs/2602.16104v1), 18 February 2026. Propositions 2.2 and 3.1; Section 8.

[4] C. Folkerts, *The Heine-Shephard problem*, [arXiv:2612.47584v1](https://arxiv.org/abs/2612.47584v1), 30 December 2026.
