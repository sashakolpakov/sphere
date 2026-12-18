# Two prescribed planar permutation maps with components of size at most eighteen

Let $g_n$ be the number of unmarked one-vertex sphere triangulations on $n\ge2$ tetrahedra. Use the four edge multiplicities $e_4,e_5,e_6,e_9$ and size $m=18016n-16$ of the [recoverable fixed-degree profile](one-prescribed-schreier-pair-for-each-sphere-size.md). On $l=288m$ sites prescribe two permutation-map isomorphism types.

* For $(Y,S)$ take $12m$ copies of each of the two bipartite maps on the boundary of a tetrahedron with every edge bisected. The twelve darts are its twelve undirected edges. The old four vertices are black in the first map and white in the second. Use a common orientation of each component's sphere.
* For $(X,R)$ take ordered pairs of fixed-point-free involutions which, on each component, give the alternating polygon of the designated length. The multiplicities are:

| length | 4 | 6 | 8 | 10 | 12 | 18 |
|---:|---:|---:|---:|---:|---:|---:|
| components | $36m$ | $16m$ | $4e_4$ | $4e_5$ | $4e_6$ | $4e_9$ |

There are at least $g_n$ simultaneous-conjugacy classes of registrations of these two specified maps with $XS^{-1}RY^{-1}=1$, transitive joint action, and trivial filled stabilizer. For this statement the latter is the stabilizer in the group on $X,R,Y,S$ with that one compatibility equation, modulo first returns of $X,R,XR,Y,S,YS$. The ambient group is free on three generators. Consequently an exponential bound on this one sequence of registrations suffices for the unrestricted sphere upper bound. Conversely, superexponential registration growth on these prescribed types suffices for the sphere lower bound, as shown below. Each local component here has at most eighteen sites, irrespective of $n$.

## From planar pairs to a square presentation

Use left permutations and let $D=YS$. First use the two free pairs with independent names $(X,R)$ and $(Y,S)$, then attach all sheet lifts of $XS^{-1}RY^{-1}$, which acts as the identity. The first-return disks of $X,R,XR$ give a simply connected permutation surface for each planar $(X,R)$-orbit. The other three disk families do the same for $(Y,S)$. These two systems originally meet at the sheet vertices only. Replacing each simply connected component by a star to its sites gives the same fundamental groupoid on the sites. Equivalently insert one edge $E_j$ from the $(X,R)$-component of $j$ to its $(Y,S)$-component. Edges compose in written path order in this groupoid.

Tracing the compatibility square at $Xj$ visits $Y^{-1}Xj=R^{-1}Sj$, $Sj$, $j$, and returns to $Xj$. It identifies the following two paths with the same endpoints:
$$
              E_j^{-1}E_{Xj}=E_{Sj}^{-1}E_{R^{-1}Sj}.                 \tag{1}
$$
The stabilizer obtained from the six native first-return families is the rooted group of this incidence graph modulo (1). The order of the calculation is valid: killing all lifts of the compatibility word kills precisely the ambient normal relation inside the sheet stabilizer.

## Pairing faces of a planar map

In the $(Y,S)$ map, take $Y$ as rotation at black vertices and $S$ at white vertices. A $D$-cycle describes a face. Its oriented boundary visits in turn the edges
$$
                     j,\ Sj,\ Dj,\ SDj,\ldots
$$
where the first of each pair is traversed from black to white. Suppose a fixed-point-free involution $X$ pairs distinct $D$-cycles reversing their cyclic order, so $XDX=D^{-1}$. Make $Xj$ the black-to-white edge on the paired face corresponding to $j$. The face identification reverses boundary orientation and swaps vertex colours. It takes the second edge $Sj$ of the pair to the edge **preceding** $Xj$ in the other face, namely $SD^{-1}Xj=SXDj$. Thus the other side of each edge is identified by the involution
$$
                        R=SXD S^{-1}.
$$
It also has no fixed darts and $XS^{-1}R=Y$. The connected $(X,R)$-orbits are the physical edge circuits in this gluing. An ordered pair of fixed-point-free involutions on a single orbit consists of an alternating even polygon and has a unique type for each orbit size, including the two-edge polygon. These local pairs are planar.

The square group is exactly the native group of the gluing. To verify this algebraically, let $z_j$ denote the common path in (1). It is an arrow from the $(Y,S)$-component of $j$ to that of $Xj$. The $X$-digons give $z_{Xj}=z_j^{-1}$. The $R$-digons give $z_{XDj}=z_j^{-1}$, using (1) at both ends. Hence $z_{Dj}=z_j$. This leaves exactly one arrow per pair of $D$-faces, with opposite directions from its two ends.

There is one other integration relation per $(X,R)$-component. Follow its entire alternating polygon and multiply the increments of the successive turns. An $X$-turn out of $j$ crosses the face of $j$; an $R$-turn out of $j$ crosses the face of $S^{-1}j$. The alternating word is therefore exactly the face-pairing walk circling the corresponding physical edge. To see completeness, keep one edge $E$ to each $(X,R)$-vertex temporarily. All its other incidence edges can be recovered by integrating the increments along its polygon from that chosen edge. Inverse turns give exactly the digon relations above, and the sole remaining cycle in the component is the polygon. Removing the temporary pendant edge to each $(X,R)$-vertex preserves the rooted group. Thus the presentation is the graph of cells and paired faces modulo the walks around the physical edges, the usual truncated dual-spine group.

## The ambient permutation group

On one tetrahedral rotation type the group generated by $Y,S$ is regular $A_4$. Indeed the twelve sites identify with the ordered old tetrahedral edges. Even permutations of the vertices act regularly and preserve the oriented rotations. Their centralizer is a regular copy of $A_4$, and the transitive rotation group must equal it. The two types have generator orders $(3,2)$ and $(2,3)$, respectively. On their union the rotation group is the full product $K=A_4\times A_4$. The cube of $S$ gives an involution in the first factor alone, and the cube of $Y$ one in the second alone. Conjugating gives the Klein four subgroup of each factor. On the quotient $C_3\times C_3$ the images of $Y$ and $S$ generate separate factors, proving the claim.

Write $D=YS\in K$, of order three. Adjoining $X^2=1$ and $XDX=D^{-1}$ gives the fixed amalgam
$$
                     K*_{\langle D\rangle}S_3 .
$$
On the prescribed polygon list the extra word $XR=XSXD S^{-1}$ has cycle lengths $2,3,4,5,6,9$, with two such cycles per corresponding polygon. Consequently one may also impose $(XSXD S^{-1})^{180}=1$ before taking these actions. The based filling condition above still uses the individual six return families.

## The two inventories and the inverse

Start with the injective four-degree recoding of an $n$-tetrahedron one-vertex sphere to an unmarked simplicial sphere $T$ with $m$ tetrahedra and $e_j$ edges of degree $j$. Take the rank-coloured chambers of its barycentric subdivision. Coherent orientation gives two shores of $12m$ chambers each. For each chamber take its tetrahedron-boundary map as above. Make the old tetrahedral vertices black on one shore, white on the other. The original triangle gluings of adjacent chambers now swap those colours and reverse the cyclic boundary order. They define $X$ exactly as in the preceding construction. The group and the local Euler equalities therefore pass.

Before the tetrahedral boundary edges are bisected, the edges of the chamber table have degrees 4 and 6 with multiplicities $18m,8m$, and degree $2j$ with multiplicity $2e_j$ from the two halves of every edge of $T$. These formulas follow by counting the two ranks in the edge of a barycentric chamber. The rank pairs $(0,2),(1,2),(1,3)$ each give $6m$ edges of degree four; $(0,3),(2,3)$ each give $4m$ edges of degree six. Each bisection in the boundary maps produces two physical edges of the same degree. This gives exactly the displayed $(X,R)$ inventory.

The $(Y,S)$ components with their rotations recover the individual tetrahedral boundary cells, including the old vertices as those of degree three. The face reversal $X$ gives each hexagonal face gluing, including its action on all corners. In the constructed sector it pairs old vertices with old vertices. Erasing the bisections recovers the chamber triangulation up to unmarked isomorphism. To invert the last rank subdivision its four rank sizes are $f_0,m+f_0,2m,m$, where $f_0=\sum_j e_j-m=4136n+4<m$. The four sizes are distinct, and rank names on connected chambers are determined up to a single global permutation. The rank assignment and then $T$ are recovered. The intrinsic four-degree inverse recovers the one-vertex input. This proves the lower comparison with $g_n$.

For the converse, every registration of the two inventories satisfying compatibility has $R=SXD S^{-1}$ and $XDX=D^{-1}$ since $X$ and $R$ are involutions. The involution $X$ cannot preserve a $D$-cycle, as all these cycles have length three and $X$ has no fixed point. Hence every registration has the face-pairing interpretation above, even if its face pairs do not exchange the two tetrahedral component types. To triangulate each such polyhedral gluing, insert one centre per hexagon and then cone each boundary triangle to a cell centre. This uses $24$ tetrahedra per cell, hence $576m$ tetrahedra. The three-dimensional gluing is orientable, since all faces are paired orientation-reversingly. Each edge has a circular link, with no edge reversal: the polygon alternating $X,R$ has even length, and each face crossing swaps the two endpoint colours. Thus truncating its vertices gives an orientable compact manifold. Its fundamental group is the square group computed above; triviality gives spherical boundary by duality and yields a sphere after capping. [Truncated dual-spine criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)

Colouring the simplices of the triangulation by their roles (cell centres, face centres, and the boundary germs with their two local colours and rotation choices) costs at most $\exp(O(m))$ readings. Each tetrahedron records an incidence of a boundary edge, a hexagon and a cell: its four vertices are the two endpoints and the two centres. With these roles marked on the individual corners, three face transitions stay within a cell and the fourth pairs the cells. The vertex rotations there and the choice of local black colour need only one of finitely many tetrahedral boundary models per cell. Propagating these chamber data recovers all named permutations up to sheet relabelling. Consequently if $P_n$ counts passing registration classes on the prescribed inventories,
$$
                   g_n\ \le P_n\ \le\ \exp(O(m))S_{576m}.
$$
Together with the [one-vertex equivalence](../sphere-reduction.md#starting-from-generalized-face-pairings) this gives the counting equivalence.

The [independent checker](verify_tetrahedral_face_pairs_in_two_planar_maps.py) builds the two oriented boundary types from old vertex labels, traces both possible face crossings directly, and compares the native presentations on examples of 24, 48 and 72 darts, including a filled group with infinite first homology.
