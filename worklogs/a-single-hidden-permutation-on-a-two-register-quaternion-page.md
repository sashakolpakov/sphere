# One hidden permutation determines a two-register quaternion lift

Use the [three-role equations](three-packet-transports-over-the-quaternion-barbell.md), composing from right to left. Fix two visible permutations \(U,V\) of \(m\) sites with \(S=VU\) a full cycle and \(\delta(U)+\delta(V)=m-1\), where \(\delta(p)=m-c(p)\). Set the third visible permutation to the identity. The transport equations reduce to
\[
 C=BA,\qquad U=A B^{-1}C^{-1},\qquad V=B C^{-1}A^{-1}.
\]
The native group has generators \(h_{r,i}\) and relations \(h_{r,i}h_{r+1,t_ri}=h_{r-1,i}\), with \((t_0,t_1,t_2)=(A,B,C)\) and role indices modulo three.

## Exact reconstruction

For this fixed visible pair, projecting the set of lifts onto **any one** of \(A,B,C\) is injective on isomorphism classes. Its image consists of the candidates passing the permutation test below, modulo the simultaneous centralizer of \(U,V\). This bijection restricts to the finite fillings by checking the reconstructed group.

Choose the known permutation \(P\), the unknown \(H\), and the words \(D,E\) from the table.

| Known \(P\) | Unknown \(H\) | \(D=H^2\) | \(E=HPH^{-1}\) |
|---|---|---|---|
| \(C\) | \(A\) | \(U C^2\) | \(V^{-1} C^{-1}U^{-1}\) |
| \(A\) | \(C\) | \(U^{-1}A^2\) | \(A^{-1}V^{-1}\) |
| \(B\) | \(C\) | \(B V^{-1} B\) | \(U^{-1} B^{-1}\) |

Eliminating the remaining transport using \(C=BA\) gives the two equations of each row, which conversely recover both visible equations. In every row \(L=\langle P,D,E\rangle\) contains \(U,V\). In the first row, for example, \(U=D C^{-2}\) and \(V=C D^{-1}E^{-1}\). Any solution conjugates \((P,D,E)\) to \((E,D,DPD^{-1})\). Write \(S=VU\) as a word in the former triple and substitute the latter to obtain \(S'\). In the first row this gives \(S'=E C^{-1} E^{-2}\). Unless \(S'\) is full there is no lift. Otherwise all candidate conjugators are determined by \(H(S^j i)=(S')^j H(i)\) at one fixed site \(i\). Try its \(m\) possible images and retain the solutions of the two table equations.

For uniqueness modulo relabelling, \(VU=B C^{-1} B^{-1} C^{-1}\) is even, so the full cycle has odd length \(m\). Given two solutions \(H,H'\), put \(q=H^{-1}H'\). Their conjugations agree on \(L\), so \(q\) centralizes \(L\). In particular it centralizes \(S\) and has odd order. Also \((Hq)^2=H^2\) gives \(H^{-1}qH=q^{-1}\). Choose \(j\) with \(-2j=1\bmod |q|\). Then \(q^j H q^{-j}=Hq=H'\), while \(q^j\) preserves \(P,U,V\). This gives the required relabelling.

## A cycle-count bound

Put \(g=(m+1)/2-c(C)\). The product \(S=(B C^{-1}B^{-1})C^{-1}\) gives two permutations with \(c(C)\) cycles apiece. They act transitively since \(S\) is full. Their bipartite incidence graph has one edge per site, cyclic orders given by the two permutations, one face and cycle rank \(m-2c(C)+1=2g\). In particular \(g\ge0\).

Over all rooted planar visible pairs and \(0\le g\le h\), there are at most \(K^m m^{4h+O(1)}\) lifts, for an absolute \(K\). Fix the full cycle in standard order. There are exponentially many rooted visible trees. Encode the two factors of \(S\) by deleting the \(2g\) edges outside a spanning tree of their incidence graph. Their cyclic orders restrict to a plane tree. Insert the removed edges successively, recording the corners at their two ends, at most \((2m)^{4g}\) choices. Save the original root by an edge flag and a colour bit. A rooted reconstructed one-face graph recovers the site names by following the fixed product cycle from the root. This specifies \(C\); reconstruction costs at most \(m\) extra choices in the rooted convention. Thus a superexponential stock here must escape every regime \(g=O(m/\log(2+m))\).

## A finite repair retaining its marked input

Each tuple lists the images of \(0,1,\ldots,m-1\). The third transport is \(BA\).

| \(m\) | \(A\) | \(B\) | Native group |
|---:|---|---|---|
| 5 | 3,1,4,2,0 | 4,0,3,2,1 | \(Q_8\times C_5\) |
| 5 | 4,2,1,0,3 | 3,4,0,1,2 | \(Q_8\times C_3\) |
| 7 | 3,1,4,2,0,6,5 | 6,0,3,2,1,4,5 | infinite |
| 7 | 4,5,1,0,3,2,6 | 3,4,0,5,2,6,1 | \(Q_8\) |
| 9 | 4,7,1,0,3,2,8,5,6 | 3,4,0,5,2,6,7,8,1 | \(Q_8\times C_7\) |

The first two rows have identical \(U=(1\,2)(3\,4), V=(0\,1\,3)\), generating \(A_5\). The two seven-site rows again have identical visible permutations, but now exactly one gives a finite group. In the first, the kernel of the role map onto \(Q_8\) has abelianization \(C_3^2\). If the group were finite, its odd Sylow subgroups would be cyclic by periodic cohomology, also in this kernel. Its abelianization could then have only cyclic 3-primary part. Erasing sites 5 and 6 from the cycles of \(A,B,U,V\) recovers the respective five-site rows. Erasing sites 7 and 8 from the last row recovers the second seven-site row. Thus an insertion removes the entire old odd kernel while the old permutations remain recoverable from the marked input. This refers to a change of presentations under deletion. The [GAP checker](verify_two_register_quaternion_page.g) constructs the original group presentations and verifies the displayed isomorphisms. The [finite-group transfer](sphere-growth-from-triangulations-with-finite-fundamental-group.md) admits every finite group in the table. The five-site rows give two choices on one page; repeated independent branching requires a further construction.

## Odd packet degree for any finite three-role lift

In the full planar three-role model let \(M\) take integral arrays \(f_{r,i}\) to \(f_{r,i}+f_{r+1,t_r i}-f_{r-1,i}\) in row \((r,i)\). Its transpose presents the abelianization of the native group \(G\). On the quotient given by the three role sums, \(M\) induces the base map on \(\mathbb Z^3\) of determinant 4 in absolute value. It preserves the sum-zero sublattice at each role, so \(|\det M|=4|\det M_{\rm aug}|\), where the latter map acts on the direct sum of the three sum-zero lattices. For even \(m\), a constant binary vector lies in the reduction of each sum-zero lattice. Choosing role constants whose three values sum to zero gives two independent kernel vectors of \(M_{\rm aug}\bmod2\). Consequently \(16\mid\det M\), with zero included.

If \(G\) is finite, the native construction supplies a closed orientable three-manifold with this finite group and universal cover a three-sphere. The Sylow 2-subgroups of a finite group acting freely on a sphere are cyclic or generalized quaternion by periodic cohomology. The role map sends \(G\) onto \(Q_8\). A Sylow 2-subgroup must surject onto \(Q_8\); it is itself \(Q_8\), since every nontrivial normal subgroup of a larger generalized quaternion 2-group contains its unique involution, and quotienting by that involution gives a dihedral group. Every quotient of a dihedral group is generated by involutions. The kernel of the role map therefore has odd order, so the 2-part of the abelianization has order four. This contradicts the determinant divisibility above. Thus every finite full planar three-role lift has odd packet degree, including those with nontrivial third visible permutation. [Periodic-cohomology criterion](https://doi.org/10.1093/imrn/rnae141)
