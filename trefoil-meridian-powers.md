# Meridian powers, spherical trefoil orbifolds, and the sphere criterion

Let \(G_m\) be the group of the complement of the connected sum of \(m\ge1\) trefoils, with common meridian \(x\) and other Wirtinger generators \(y_i\). Its abelianization maps every meridian to \(1\in\mathbb Z\), so these elements have infinite order. A monodromy \(\rho:G_m\to S_d\) assigns to \(x\) a permutation. Its cycles have lengths equal to the local branching indices at the points over a generic point of the knot. Thus these indices divide \(r\) precisely when \(\rho(x)^r=1\), equivalently when \(\ker\rho\) contains the normal closure of \(x^r\). For composite \(r\), cycle lengths at most \(r\) and cycle lengths dividing \(r\) are different conditions.

Define \(F_r=\langle x,y\mid xyx=yxy,\ x^r=1\rangle\) and \(C=\langle x\rangle\) in this quotient. The element \(xyx\) conjugates \(x\) to \(y\), so \(y^r=1\) follows. Abelianization onto \(C_r\) shows \(C\cong C_r\). The universal property of the quotient and the connected-sum presentation now give
\[
 G_m/\langle\!\langle x^r\rangle\!\rangle
     = F_r*_{C_r}\cdots *_{C_r}F_r .
\]
This group classifies precisely the actions satisfying the specified meridian condition. For \(r=2\) the factor is \(S_3\), recovering the [involutive-monodromy case](trefoil-involution-covers.md). An arbitrary action of \(G_m\) can have meridian cycles of other lengths.

## The single-trefoil factors

| \(r\) | \(F_r\) | Order | Centre order | Kernel of \(F_r\to C_r\) |
|---|---|---:|---:|---|
| 2 | \(S_3\) | 6 | 1 | \(C_3\) |
| 3 | Shephard–Todd \(G_4\cong\mathrm{SL}_2(3)\) | 24 | 2 | \(Q_8\) |
| 4 | Shephard–Todd \(G_8\) | 96 | 4 | Binary tetrahedral group \(2T\) |
| 5 | Shephard–Todd \(G_{16}\cong 2I\times C_5\) | 600 | 10 | Binary icosahedral group \(2I\) |

The reflection-group identifications are Coxeter's finite braid quotients. The kernel in the last column is the fundamental group of the \(r\)-sheeted cyclic cover of the trefoil after branching. Indeed the unbranched cyclic cover of the exterior has one boundary torus, whose lifted meridian represents \(x^r\). Attaching its meridional disk produces exactly the indicated kernel. These cyclic covers and their fundamental groups are classical. [Coxeter quotients and their Shephard–Todd numbers, Chavli §2.1](https://www.eirinichavli.com/files/phdthesis.pdf#page=31) · [Thurston, spherical orbifold groups of orders 24, 96 and 600](https://www.maths.tcd.ie/EMIS/journals/UW/gt/ftp/main/m1/m1s25.pdf#page=23) · [Cannon et al., single-trefoil cyclic covers](https://msp.org/pjm/2016/284-1/pjm-v284-n1-p.pdf#page=33)

Put \(a=xyx,\ b=xy\). Then \(a^2=b^3=z\) is central and \(x=b^{-1}a\). Conversely \(x=b^{-1}a,\ y=a^{-1}b^2\) recover the braid presentation. Modulo \(z\) the presentation is the oriented triangle group \(\Delta(2,3,r)\). For \(r=2,3,4,5\) these centerless groups have orders \(6,12,24,60\), proving the centre entries. For \(r\ge6\) the triangle group already is infinite. In the fifth-power case \(z^2\) has order five and maps to a generator in the abelianization (the exponent sum of \(z\) is six). This gives the stated direct-product decomposition. In the third-power case the exact sequence splits by the order-three meridian, and its action on \(Q_8\) must be nontrivial since the central quotient is \(A_4\). All order-three subgroups of \(\operatorname{Aut}(Q_8)\) are conjugate, giving the binary tetrahedral group.

## Recognizing the represented sphere

For a single factor orbit of a transitive action of the amalgam, choose its point stabilizer \(B\le F_r\). Write
\[
 U(B)=\langle B\cap g C g^{-1}: g\in F_r\rangle,\qquad Q(B)=B/U(B).
\]
The generating set is invariant under conjugation by \(B\), so \(U(B)\) is normal in \(B\). The fundamental group of the manifold obtained by extending this orbit over its trefoil branch locus is \(Q(B)\). To prove this, start in the exterior with the inverse image \(\widetilde B\) of \(B\) in the unquotiented trefoil group \(G_1\). A meridian cycle of length \(j\) contributes the lifted filling loop \(gx^jg^{-1}\), where \(j\) is the least positive exponent giving an element in \(\widetilde B\). All \(G_1\)-conjugates of \(x^r\) are powers of these elements up to conjugation in \(\widetilde B\), since every \(j\) divides \(r\). Modding out by them first gives \(B\). The remaining disk attachments kill precisely the displayed intersections. This argument also works for the infinite groups \(F_r\).

Put \(c=\#\operatorname{cycles}(\rho(x))\) and let \(v_i\) be the number of factor-\(i\) orbits. Cutting along the \(m-1\) splitting spheres of the knot gives \(c\) lifted spheres per cut, since the cover of each twice-punctured sphere splits into \(c\) annuli. Capping these and applying van Kampen on a spanning tree gives the fundamental group of the total space in the form
\[
     \left(*_{\text{all factor orbits}}Q(B)\right)* F_\beta,\qquad
     \beta=1+(m-1)c-\sum_i v_i .
\]
Here \(F_\beta\) denotes a free group of the indicated rank. The Poincaré theorem implies that the total space is \(S^3\) exactly when \(\beta=0\) and \(B=U(B)\) on every orbit. For fixed \(r=2,3,4,5\), the factors have bounded order. With the factor's marked group table prepared once, find all stabilizers by scanning the factor action, form \(U(B)\) from its finitely many marked intersections, and test the formula in \(O_r(md)\) operations on a generator-permutation table.

For instance, the action \(x=y=(1\,2\,3\,4\,5)\) for one trefoil is the five-sheeted cyclic cover. The stabilizer \(2I\) intersects every conjugate of the meridian group trivially by the abelianization map. Its surviving manifold group is perfect of order 120, giving the Poincaré homology sphere. In particular vanishing first homology alone does not characterize spheres among fifth-power monodromies.

## Local stabilizers yielding spheres

The condition \(B=U(B)\) means \(B\) is generated by elements of conjugates of the marked \(C_r\). All subgroup identifications below refer to their embeddings. Merely testing the abstract group type of an arbitrary stabilizer can give the wrong answer. A cycle profile \(1^24\) denotes two fixed letters and one four-cycle. The [orbifold-kernel argument](trefoil-orbifold-groups.md) gives another derivation of the fundamental group test.

For \(r=3\) the possibilities are \(1,C_3,F_3\), with profiles \(3^8,\ 1^23^2,\ 1\). The meridian groups are the four Sylow 3-subgroups of \(2T\). Two distinct ones project onto distinct Sylow 3-subgroups of \(A_4\), generating \(A_4\). The lifts generate \(2T\), since an isomorphic copy of \(A_4\) cannot embed in \(2T\subset\mathrm{SU}(2)\) with its unique involution. In a meridian group there is one conjugate of \(x\) by abelianization. The centralizer of \(x\) has order six, giving two fixed cosets of \(C_3\).

For \(r=5\) the possibilities are \(1,C_5,C_5^2,F_5\), with profiles \(5^{120},\ 1^{10}5^{22},\ 1^45^4,\ 1\). Write \(F_5=2I\times C_5,\ x=(a,c)\) with \(a,c\) of order five. Above one projected 5-axis of \(A_5\) there are exactly two meridian groups, generated by \((a,c)\) and \((a^{-1},c)\) after conjugation. The normalizer of a Sylow 5-subgroup in \(A_5\) acts by the identity and inversion, and its elements of order five lift uniquely to elements of order five in \(2I\). The two groups generate \(\langle a\rangle\times C_5\). Groups from different projected axes generate all of \(F_5\): their projection to \(A_5\) contains all six Sylow 5-subgroups by Sylow's theorem, and \(A_5\) has no subgroup of order thirty by simplicity. Their projection into \(2I\) is then all of \(2I\), since a complement \(A_5\) would have more than one involution. The subgroup surjects onto both \(2I\) and \(C_5\), which have no common nontrivial quotient by perfectness of \(2I\), so is their direct product.

The centralizer of \(x\) in \(2I\times C_5\) has order \(10\cdot5=50\). Its conjugacy class intersects the listed \(C_5\) and \(C_5^2\) in one and two elements, respectively. The fixed-point formula \(|(F/B)^x|=|C_F(x)|\,|B\cap x^F|/|B|\) gives the listed profiles.

For \(r=4\) the table gives every eligible conjugacy class. Its count column is the number of actual subgroups in that class. \(D_8\) is dihedral of order eight.

| Stabilizer | Count | Index | Fixed letters | Two-cycles | Four-cycles |
|---|---:|---:|---:|---:|---:|
| \(1\) | 1 | 96 | 0 | 0 | 24 |
| \(C_2\) | 6 | 48 | 0 | 4 | 10 |
| \(C_2\times C_2\) | 3 | 24 | 0 | 4 | 4 |
| \(C_4\) | 6 | 24 | 4 | 0 | 5 |
| \(C_4\times C_2\) | 6 | 12 | 2 | 1 | 2 |
| \(C_4\times C_4\) | 3 | 6 | 2 | 0 | 1 |
| \(D_8\) | 3 | 12 | 0 | 4 | 1 |
| Pauli group \(G(4,2,2)\) | 1 | 6 | 0 | 3 | 0 |
| \(C_4\wr C_2=G(4,1,2)\) | 3 | 3 | 1 | 1 | 0 |
| \(F_4\) | 1 | 1 | 1 | 0 | 0 |

Use the usual Pauli matrices \(X,Y,Z\), the traceless Hermitian involutions with \(XY=iZ,\ YZ=iX,\ ZX=iY\). For each signed \(P\in\{\pm X,\pm Y,\pm Z\}\) put
\[
                    R_P=((1+i)I+(1-i)P)/2.
\]
These have eigenvalues \(1,i\), and \(R_P^2=P\). Two of them from perpendicular axes satisfy the braid relation by anticommutation: in \(R_P=aI+bP\) the difference \(R_PR_QR_P-R_QR_PR_Q\) is \(b(a^2+b^2)(P-Q)=0\). The projective actions of \(R_X,R_Z\) on the real space of traceless Hermitian matrices are quarter-turns around the corresponding axes, generating the cube rotation group \(S_4\). Their central product \((R_XR_Z)^3\) is scalar because the projective product has order three. Its determinant is \(-1\), so it has order four. The generated unitary group therefore has at least \(24\cdot4=96\) elements, establishing that this representation of \(F_4\) is faithful. Conjugation permutes the six signed axes transitively, giving exactly the six subgroups \(\langle R_P\rangle\) as inertia.

If all chosen generators lie over one unsigned axis, the two signs give diagonal cyclic factors, independently of orders \(1,2,4\). This gives the first six table entries, the two orders being unordered. A generator of order four on each of two distinct axes gives the whole group since ordered perpendicular signed axes are conjugate under cube rotations. If an order-four generator occurs on only one axis together with a transverse involution, the latter interchanges that axis's two eigenlines. Conjugating gives both diagonal \(C_4\) factors, and including the transverse matrix gives all the fourth-root monomial matrices \(C_4\wr C_2\). All permitted remaining generators in this case belong to this group. If only involutory generators occur, signed Pauli matrices on two axes generate \(D_8\) by anticommutation. On all three they generate the 16-element Pauli group. This proves exhaustiveness. The signed or unsigned choice of a single axis, or choice of a pair of axes, gives the class counts shown. Both \(x\) and \(x^2\) have conjugacy class size six and centralizer order sixteen. If \(a\) of the six \(R_P\) and \(b\) of the six \(P\) belong to \(B\), the numbers of fixed letters, two-cycles and four-cycles are \(16a/|B|,\ 8(b-a)/|B|,\ (24-4b)/|B|\), respectively. These give the profile columns.

In the standard complex reflection representations of \(G_4,G_8,G_{16}\), the marked meridian is a complex reflection. All its nontrivial powers and their conjugates are reflections. The three calculations above give respectively \(4\cdot2=8,\ 6\cdot3=18,\ 12\cdot4=48\) such distinct nonidentity elements. They exhaust the reflections because these groups have fundamental degrees \((4,6),(8,12),(20,30)\), and the reflection count is the sum of the degrees minus the rank. Thus the tables classify precisely the reflection-generated point stabilizers for the connected sphere test. [Braid presentations and marked generators, Chavli §2](https://arxiv.org/pdf/1801.00200#page=2) · [Rank-two fundamental degrees, Dolgachev Table 2](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/reflections08.pdf#page=15)

## Composite knots and the fourth-power rooted enumeration

Form the bipartite graph with one node per meridian cycle and one per factor orbit, connecting each cycle to its containing orbit in every factor. It is connected by transitivity, with cycle rank \(\beta=1+(m-1)c-\sum_i v_i\). For \(m\ge2,\ r=3\) or \(5\), a sphere action must be trivial. Otherwise a moving meridian cycle exists (the meridians normally generate). Keep just these cycles, the incident factor nodes, and the edges between them. Each cycle has exactly \(m\) neighbours, and each incident eligible factor node has at least two moving cycles by the third- and fifth-power tables. This nonempty finite graph contains a cycle, contradicting \(\beta=0\).

Fourth-power actions have a different outcome. For each colour take a single degree-six orbit of the \(C_4^2\) type, identifying the four-cycle with one shared four-cycle and choosing two private fixed letters per colour. Extend its factor action by fixing all the other letters. The incidence graph is a tree: the common four-cycle joins the \(m\) nontrivial factor orbits, and each of their private fixed letters leads only to one-letter orbits of other colours. This gives a connected sphere projection in degree \(4+2m\) with an actual branch index four.

For fixed \(m\ge2\) the full degree series for fourth-power sphere projections rooted at one sheet can be evaluated with three polynomials. Let \(P_h\) denote the branch at an incoming meridian cycle of length \(h\) with a marked letter and one excluded factor colour. The other \(m-1\) colours may supply any eligible factor orbit. Its stabilizer, as an actual subgroup, fixes the mark's position up to unique equivariant isomorphism. Each other cycle can take any rooted branch of its own length: after fixing a representative letter in that factor cycle, all cyclic identifications are encoded by the possible marked child branches. Define
\[
\begin{aligned}
 M_1={}&1+P_2+P_1P_4+P_1P_2P_4^2+P_1^3P_4^5,\\
 M_2={}&2P_1+P_2^2+P_1^2P_4^2+2P_2^3P_4+P_2^3P_4^4+P_2^3P_4^{10},\\
 M_4={}&2P_1^2+P_2^4+4P_1^2P_2P_4+2P_2^4P_4^3
             +5P_1^4P_4^4+5P_2^4P_4^9+P_4^{23}.
\end{aligned}
\]
For a table row containing \(k\) actual subgroups, index \(D\), and \(n_j\) cycles of each length \(j\), exactly \(khn_h/D\) subgroups give incoming length \(h\). This follows by rooting a sheet uniformly on that transitive factor set, since equal numbers of sheets have each conjugate stabilizer. The corresponding monomial is \(\prod_jP_j^{n_j}/P_h\). The table therefore gives every displayed coefficient and \(M_1(1,1,1),M_2(1,1,1),M_4(1,1,1)=5,8,20\), respectively.

Writing \(z\) for one sheet, the uniquely specified branch series and the series counting actual subgroups are
\[
       P_h=z^h M_h^{m-1},\qquad R_m(z)=\sum_{h=1,2,4} z^h M_h^m .
\]
These equations count only sphere projections over the specified knot. In the rooted incidence tree there is no permutation of factor colours, and the distinguished letter at any factor node rules out a nonidentity automorphism of its transitive factor set. This justifies the independent branch products. The initial conditions \(P_h(0)=0\) and the factor \(z^h\) allow coefficient extraction successively in degree.
