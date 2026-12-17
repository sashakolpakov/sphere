# A fixed planar ternary chart with an involution in each matched triple

For every \(\sigma\in S_k\) there is a ternary square table on \(15k\) squares with a fixed connected planar return chart and material group
\[
                 \mathop{*}_{j=0}^{k-1}\bigl(C_2*\mathbb Z\bigr).
\]
In the \(j\)th triple an actual native letter \(a_j\) has order two, a second letter \(b_j\) is free, and the letter at the externally registered site \(c_{\sigma j}\) has value \(b_j^{-1}a_j\). The original registration has factorial inventory. Converting it to spheres would require retaining that registration across the reductions of these factors.

## Permutations

Use the [ternary square return](ternary-square-returns-and-the-rational-triangle-test.md) on sites \(A_i^t,B_i^t,S_i\) for \(t\in\{0,1\}\) and \(i\in\{a_j,b_j,c_j:0\le j<k\}\). Put \(\pi=\prod_j(a_j\ b_j\ c_{\sigma j})\). The matching \(P\) exchanges \(A_i^t,B_{\pi i}^t\) and fixes each \(S_i\). The matching \(V\) exchanges \(A_i^0,B_i^0\), exchanges \(A_i^1,S_i\), and fixes \(B_i^1\).

Rotate all \(S_i\) in the order \(a_0,b_0,c_0,a_1,b_1,c_1,\ldots\). For each \(a_j\) take the quadrilateral rotation \((A_{a_j}^0,A_{a_j}^1,B_{b_j}^0,B_{b_j}^1)\). All other \(A\) and \(B\) pairs of superscripts form separate transpositions. These rotations define \(W\) independently of \(\sigma\). They commute with \(P\), and \((PV)^3=1\).

The rotation system \((W,V)\) is spherical. Before forming the quadrilateral rotations, all the pairs of superscripts are transpositions. Its underlying graph is a star subdivided into branches, with the fixed \(V\)-ports interpreted as pendants. For each \(j\), forming the quadrilateral identifies the \(A_{a_j}\) vertex on one branch with the \(B_{b_j}\) vertex on the immediately adjacent branch. Concatenating their two rotations gives the specified order. The connecting arc between these vertices fits in the sector between the two branches and can be contracted there. Distinct \(j\)'s use disjoint sectors. The planar port completion gives the native three-manifold table on restoring a common root.

From the four slot roles in the table one recovers \(P,Q\), where \(Q=P(WV)P\). These recover \(V=Q^{-1}PQ\) and \(W=(PQP)V\). The chart \((W,V)\) is connected, so the image of a single site determines any automorphism preserving it. Consequently at most \(15k\) named inputs give one role-marked table.

## The group

Use \(X=PV\) and \(Z_i=x_{Qi}\). The native group has relations
\[
 Z_{Pi}=Z_i^{-1},\qquad Z_i=1\ (Pi=i),\qquad
 Z_{Wi}=Z_{Xi}^{-1}Z_{X^2i}^{-1}.
\]
On each three-site dummy orbit with a \(P\)-fixed site, the last relation gives \(Z_{Wi}=Z_i\). Thus the value on \(A_i^1\) is \(z_i^{-1}\) at the quadrilateral indices \(i=a_j\), and \(z_i\) elsewhere, where \(z_i=Z_{A_i^0}\). The transposed partner always has the inverse value. The active relation at \(A_i^0\) gives \(Z_{A_i^1}=z_{\pi^{-1}i}^{-1}z_{\pi i}^{-1}\). Its partner gives the inverse cyclic reading. On \((a,b,c)=(a_j,b_j,c_{\sigma j})\) this leaves
\[
 z_a=z_bz_c,\qquad z_b^{-1}=z_cz_a,\qquad z_c^{-1}=z_az_b.
\]
Eliminating \(z_c\) gives \(z_a^2=1\) and leaves \(z_b\) free. All substitutions are reversible, and different triples have disjoint generators. The homomorphism sending all \(z_a\) to the odd class and all \(z_b\) to the even class of \(C_2\) has free kernel of rank \(3k-1\). Its covering graph has two vertices, one bridge per \(z_a\), and one loop per \(z_b\) at each vertex. Here “bridge” means an edge between the two vertices.

[Native group and fixed-chart checker](verify_signed_torsion_in_the_ternary_wheel.py)

## Arbitrary signs with the same two superscripts

Keep the three-point dummy orbits. At any set of indices, use the quadrilateral rotation above in place of the two separate transpositions. Call these indices positive. The group calculation works for any sign set and any product of disjoint triples on the ordinary indices. For a triple with \(s\) positive indices its factor is

| \(s\) | Group | First Betti number |
| --- | --- | --- |
| 0 | \(F_2\) | 2 |
| 1 | \(C_2*\mathbb Z\) | 1 |
| 2 | \(C_2*C_2\) | 0 |
| 3 | \(Q_8\) | 0 |

Indeed a negative index gives \(abc=1\), read up to cyclic shift. With that relation in force, each positive index states that its own letter is an involution. For three positive indices the relations are \(a=bc,\ b=ca,\ c=ab\). Substituting \(c=ab\) says that conjugation by either of \(a,b\) inverts the other, and gives \(a^2=b^2\). This common square is central and equals its own inverse. Collecting words in the order \(a^i b^j\), with \(0\le i<4,\ 0\le j<2\), bounds the order by eight. Sending \(a,b,c\) to the quaternion units \(i,j,k\) realizes all eight elements.

There is an inventory bound within this restricted sector. Suppose the number of ordinary indices is \(m\), the planar chart \((W,V)\) is connected, and the letters \(A^0,A^1,B^0,B^1,S\) carry their five role colours. The chart determines the correspondence between \(A\)- and \(B\)-indices from \(V(A_i^0)=B_i^0\). In every positive quadrilateral it reads the entire directed arrow \(i\mapsto\pi i\) from \(W(A_i^1)=B_{\pi i}^0\). Two such arrows determine their whole triple. Marking the number of positive indices in each incident triple takes at most \(4^m\) markings. For every triple with one positive index, choose the third site in at most \(m\) ways. Among the sites remaining for triples with zero positives, take the first unused site in a fixed chart order and choose its next two sites in at most \(m^2\) ways. The planar chart itself, including a root and bounded role colours, has \(\exp(O(m))\) possibilities by plane map enumeration. Consequently the number of full tables of first Betti number \(d\) here is at most
\[
                          \exp(O(m))m^d.
\]
Any restoring port rotation used as extra data costs at most exponentially, since its common plane completion on one of the two marked port charts is a rooted plane map of linear size. This bound applies to this two-superscript sector with unshifted ordinary rotations. In particular, turning a second site positive can remove the free homology of a triple, but the same switch fixes its previously undetermined third site.
