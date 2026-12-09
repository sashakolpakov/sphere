# Virtually free quotients of small triangulated branch graph complements

Let \(T\) be a connected generalized triangulation of a closed 3-manifold with \(n\) tetrahedra, of either orientability. Let \(B\) be any union of its edges and let \(\pi_1(|T|\setminus B)\twoheadrightarrow Q\) be a surjection onto a finitely generated virtually free group. Suppose every torsion-free finite-index subgroup of \(Q\) gives a cover in which all punctured vertex links compactify to spheres. For \(1\le n\le4\),
\[
                      -\chi(Q)\le n/3.
\]
The same conclusion follows if the sphere condition holds along one descending chain of normal torsion-free finite-index subgroups of \(Q\) with trivial intersection. The known examples attain equality at sizes two and three. This gives an independent finite verification of the [weighted bound at every base size](uniform-branch-bound.md). A selection of covers outside these hypotheses is a separate counting problem. [Lower-bound criterion](subgroup-growth-review.md) · [Two-tetrahedron example](two-tet-torsion.md) · [Three-tetrahedron example](branched-lower-bound.md)

## Local restrictions from a residual chain

Remove edges whose meridians have trivial image from the branch locus. At a vertex let \(s\) be the number of remaining edge ends, counting both ends of a loop. Write \(m_i\ne1\) for the images of the meridians in a punctured-sphere presentation with coherently oriented loops based at a common point, so \(m_1\cdots m_s=1\), and put \(D=\langle m_1,\dots,m_s\rangle\). A finitely generated virtually free group has a torsion-free normal free subgroup of finite index and is residually finite. Thus it admits a descending normal torsion-free chain \(U_j\) as in the hypothesis. Set \(d_j=[D:D\cap U_j]\) and let \(e_{i,j}\) be the order of \(m_i\) in the finite image \(D/(D\cap U_j)\). Each orbit of that image is regular. Euler characteristic of its compactified link gives
\[
             \frac{2}{d_j}=2-s+\sum_i\frac1{e_{i,j}}.
\]
A finite-order meridian keeps its full order. An infinite-order meridian has orders tending to infinity by residuality and the nesting of the chain.

If \(D\) is finite, the right side is positive. Valence one is impossible by the product relation. At valence two the two meridians are inverse and have the same order. At valence three the nondecreasing orders must be \((2,2,k)\) with \(k\ge2\), or \((2,3,k)\) with \(3\le k\le5\). At valence four or greater the right side is nonpositive. If \(D\) is infinite then \(d_j\to\infty\). Some meridian must have infinite order, since otherwise the constant right side could never equal \(2/d_j\). Counting an infinite order with reciprocal zero leaves just two infinite orders, or one infinite order and two involutions. In the latter case the involutions generate \(D\) and their product has infinite order, so \(D\) is infinite dihedral. This proves the local list using only Euler characteristic and the sphere product relation.

## The finite enumeration

Enumerate the closed manifold triangulations through size four with Regina's closed facet-pairing census, both choices of orientability allowed, compact links required, and no purges. Keep one representative per combinatorial isomorphism class. For each subset of its edges, check that every valence in the subset is zero, two or three. Join the meridian-order variables at bivalent vertices. At the trivalent vertices impose one of the permutations of \((2,2,*)\), \((2,3,3)\), \((2,3,4)\), \((2,3,5)\), where \(*\) is unrestricted. Two forced orders on the same edge chain must agree. The wildcard also allows the infinite dihedral case. Sublink components with bivalent vertices only need no order constraint. [Regina census routines](https://regina-normal.github.io/engine-docs/group__census.html) · [Burton, census creation](https://people.smp.uq.edu.au/BenjaminBurton/papers/burton13-regina.pdf#page=25)

Collapse a spanning tree in the dual graph and trace its meridian word \(w_e\) around each primal edge. Impose \(w_e=1\) for an inactive edge and \(w_e^k=1\) for an edge with a forced order \(k\). An unrestricted edge gives no relator. These relations hold in the given quotient, hence the resulting group surjects onto \(Q\). The test requires only this direction. Eliminate generators occurring just once in a relator. Identify relator lists under cyclic rotation or inversion of individual words, reordering and deletion of duplicates. The resulting counts are reproducible with \(\mathtt{python3\ -B\ verify\_small\_branch\_quotients.py}\) in a Python environment with Regina. [Verification program](verify_small_branch_quotients.py)

| Tetrahedra | Base isomorphism classes | Distinct assignments summed over representatives | Normalized presentations | Presentations requiring the final group calculation |
|---:|---:|---:|---:|---:|
| 1 | 4 | 18 | 12 | 3 |
| 2 | 17 | 549 | 373 | 17 |
| 3 | 81 | 1,288 | 647 | 2 |
| 4 | 577 | 20,239 | 4,515 | 17 |

The optional argument `--certificate` prints every presentation in the last column together with the Regina signatures, labelled face tables, ordered representatives of the edge classes, all edge-order assignments realizing it in the census, the chosen relator or product of relators, the Nielsen transformations and the final two-letter word when applicable. In an assignment, `0` denotes an unrestricted active meridian and `1` an inactive meridian. A signed integer in a word represents a generator or its inverse. A Nielsen step \((i,j)\) substitutes \(x_i x_{|j|}^{\operatorname{sgn} j}\) for \(x_i\). The verifier cyclically reduces each relator and identifies it with its cyclic conjugates and its inverse after each step. [All 39 exceptional presentations with face tables and certificates](small-branch-certificates.jsonl)

## Bounds from the presentations

First take a group on \(r\) generators with relations including powers \(x_i^{k_i}\) of distinct generators in some free basis. It is a quotient of the free product of the resulting cyclic groups and the remaining infinite cyclic factors. Thus
\[
               -\chi(Q)\le\max\bigl(0,r-1-\sum_i1/k_i\bigr).
\]
Indeed the ordinary subgroup growth coefficient for this free product is the displayed quantity. The pullbacks of the torsion-free subgroups of \(Q\) to its source have coefficient \(-\chi(Q)\) whenever \(\chi(Q)<0\). Equivalently, count transitive permutation representations, bounding the choices for an order-dividing-\(k\) permutation by \(\exp(O(d))(d!)^{1-1/k}\) in degree \(d\). The verifier changes free basis when the root of a power relator uses an unused generator just once, keeping all the previously imposed powers. All but the final column of the table satisfy the claimed bound at this step. [Müller's torsion-free subgroup asymptotic](https://doi.org/10.1112/jlms/s2-44.1.75) · [Subgroup growth of free products](https://arxiv.org/pdf/1105.1297#page=1)

For the remaining presentations at sizes one and two, there are two generators. The verifier exhibits elementary Nielsen transformations taking one of the relators to \(x^p y^{\pm q}\), or to a commutator or Klein bottle relation. A quotient of the abelian or Klein bottle group is virtually abelian. A non-elementary virtually free group has finite center, since it has a finite-index normal nonabelian free subgroup with trivial center. In a quotient generated by \(x,y\) with \(x^p=y^{\pm q}\), this common power is central. After dividing by its finite image the group is a quotient of \(C_p*C_q\), giving \(-\chi(Q)\le\max(0,1-1/p-1/q)\). For a finite normal subgroup \(C\lhd Q\) one has \(\chi(Q/C)=|C|\chi(Q)\), by passing to any torsion-free finite-index subgroup. The noncyclic torus-knot or torus-link relations used by the verifier involve \((p,q)=(2,3)\) at one tetrahedron, and \((2,3),(2,4),(2,5),(3,3)\) at two. Cases with \(p=1\) give cyclic groups.

At size three the two remaining groups have presentations, with generators \(a,b,c\),
\[
 \langle a,b,c\mid [c,b]=1,\ (c^{-1}a^{-1})^2 b^2=1\rangle,
 \qquad
 \langle a,b,c\mid b^{-1}cb=c^{-1},\ a^2=b^2\rangle.
\]
In the first, use \(u=c^{-1}a^{-1}\) as a generator in place of \(a\). In both, \(b^2\) commutes with all generators. Killing its finite image gives a quotient of \((C_2\times\mathbb Z)*C_2\) or \(D_\infty*C_2\), respectively. Both source groups have ordinary subgroup growth coefficient at most \(1/2\). For the first, \(|\operatorname{Hom}(C_2\times\mathbb Z,S_d)|\le d!p(d)\), because summing the full centralizer order over all possible images of the infinite generator gives \(d!\) per conjugacy class. The extra involution contributes at most \(e^{O(d)}(d!)^{1/2}\) choices. The second source is a free product of three groups of order two. In each case \(-\chi(Q)\le1/2\), which completes the check at size three.

## Four-tetrahedron bases

The 17 remaining presentations at size four all have three generators. Each has, in a free basis, a consequence involving only two generators \(x,y\). For sixteen presentations a single relator supplies this consequence. For the remaining presentation (signature `eLAkbccddemkic`, edge-order vector \((1,1,0,1,1)\)), take
\[
 w_1=c^{-2}bab^{-1}a,\qquad w_2=c^{-1}b^{-1}c^{-1}ab^{-1}a.
\]
The product \(w_1w_2^{-1}\) cyclically reduces up to inversion and conjugacy to \(c^{-1}b^{-1}cb^{-1}\), the Klein bottle relation. All seventeen presentations admit a two-letter relation defining an abelian or Klein bottle group, a cyclic group, or a group with a central common power as above giving local bound at most \(1/3\). The certificates use at most three elementary Nielsen steps.

Let \(P=\langle\bar x,\bar y\rangle\le Q\) be the subgroup generated by the images of these two letters. It is finitely generated and virtually free. The two-generator calculation bounds \(-\chi(P)\) by \(1/3\), including the case in which \(P\) is finite or virtually cyclic. There is an epimorphism \(P*\mathbb Z\to Q\) sending the last free generator to the image of the third letter. This map embeds its vertex factor \(P\). Consequently the inverse image of a torsion-free subgroup of index \(d\) in \(Q\) is torsion-free, since every element of finite order in a free product is conjugate into a factor. Its free rank is at least the free rank of its image. Comparing ranks by Euler characteristic gives
\[
       -\chi(Q)\le-\chi(P*\mathbb Z)=1-\chi(P)\le4/3.
\]
All 19 marked cases realizing these 17 presentations have an embedded edge sublink as their active branch graph. All trivalent assignments at size four satisfy the bound already at the preceding free-product calculation. In particular the targets \(F_2*C_2,F_2*C_3,F_2*C_4\) cannot improve the lower coefficient using a four-tetrahedron base in this construction.
