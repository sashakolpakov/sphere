# Changing Borromean fillings while retaining the sheet action

There is an explicit choice of a new meridian for **every** binding solid torus in the [Borromean half decomposition](../borromean-spherical-cut-topology.md). It makes the attaching annuli longitudinal. At degree $n$ the simultaneous surgery, the entire original covering of the link exterior, and one further independent unit twist per binding fit into $O(n)$ tetrahedra. The twists can be placed on specified exposed annuli of the splitting surfaces. This last observation also applies when these surfaces have positive genus.

## One boundary lattice

Choose the singular-core meridian and the actual attaching-annulus core as ordered coordinates on a downstairs binding boundary. They are an integral basis since the second loop runs once longitudinally. On a connected local orbit of degree $l$ the ordinary peripheral covering lattice is

\[
 H=\langle(u,0),(h,d)\rangle,\qquad ud=l,\quad 0\le h<u.
\]

Indeed the two peripheral actions commute and generate the transitive binding action. Here $u$ is the meridian order on the orbit and $d$ is the index in the longitude projection. Write $g=\gcd(u,h)$, $r=u/g$. The shortest positive elevation of the annulus direction is $a=(0,dr)$. Its winding in the old solid torus is $r$, since the old meridian is $(u,0)$.

If $r>1$, take the unique $0\le b<r$ such that $bh\equiv g\pmod u$. For $r=1$ take $b=0$. Then

\[
 \eta=(g,bd)\in H,\qquad
 \det(\eta,a)=gdr=l.
\]

Thus $\eta,a$ are a basis upstairs. Filling on $\eta$ or $\eta+a$ makes the annuli longitudinal. More generally all the unoriented dual filling slopes have the unique representatives $\eta+k a$, $k\in\mathbb Z$, after requiring their determinant with $a$ to be positive. For any fixed $K$, all $|k|\le K$ have downstairs lattice length at most $u+(K+1)l\le(K+2)l$. The estimate also works for variable singular orders whenever the base peripheral grid is fixed.

## Physical cost and inverse

Retain a copy of the ordinary covering of the whole link exterior. For the bindings make the filling on inner peripheral tori parallel to the boundary of this retained subcomplex. Use a fixed square grid, with diagonals, in the two downstairs peripheral coordinates. A generic straight representative of a primitive $(p,q)\in H$ is a simple closed curve upstairs and crosses $O(1+|p|+|q|)$ edges during one period. This follows by counting its intersections with the three families of parallel grid lines in the plane. Cut the crossed triangles along their disjoint arcs and triangulate the resulting polygons. The number of new triangles is linear in the initial grid area plus the number of crossings. A product collar between the original torus grid and this refinement can be triangulated at the same cost by triangulating its side rectangles and coning each resulting prism boundary. The inner grid remains literal on the retained exterior side.

Attach a thickened meridian disk along a regular annulus around the slope. Cone the two boundary copies of its polygonal meridian and fill the resulting spherical boundary by coning. The disk product and the ball together are a solid torus with the prescribed meridian. Their chart has linear size in the refined boundary. Since the binding degrees sum to $O(n)$, this gives the simultaneous cost above. Fill the remaining singular components by their original branched disk charts. For these too the fixed downstairs cells lift with at most $n$ copies per cell.

Mark membership of the old exterior and the downstairs cell types on it. After a fixed subdivision these are a finite palette of flags depending only on the base. The recovered connected covering of the complement of the entire branch link gives the original action of its group on the sheets, hence the original orbifold action up to conjugacy. The cover of the complement is connected because removing a finite link from a connected three-manifold preserves path connectivity. A marked filling torus determines the selected slope as the primitive kernel of the map on integral first homology. Thus the retained exterior also identifies all the $k$'s, up to automorphisms of the original covering. There are at most $n$ of these automorphisms, determined by the image of one sheet. A finite flag palette can be made intrinsic at constant multiplicative cost by the [coloured-to-uncoloured simplicial construction](expanding-matchings-and-recoverable-sphere-surgery.md#exact-inverse-from-the-uncoloured-quartic-graph). When only sphere counts are sought one can instead forget the palette and lose at most an exponential factor in the number of tetrahedra.

## Sphere splits and positive-genus splits

Assume first that every splitting surface upstairs is a sphere. The [fundamental-group calculation](../borromean-spherical-cut-topology.md) applies verbatim to the newly filled books. The splitting surfaces and their graph do not change, and the local assembly graphs do not change. All cyclic factors disappear. The new closed group is free of rank $B=\beta+\sum_Z\beta_Z$. In particular **every** input with $B=0$ gives $S^3$, irrespective of the number or orders of its old lens factors. Every choice from the two slopes above gives a sphere under this hypothesis. For $t$ binding tori over a given action there are at least $2^t/n$ inequivalent records with their exteriors. The existing [splitting-surface count](../borromean-splitting-surface-count.md) bounds the input actions in this sector by $e^{O(n)}$, since their original rational first Betti number is already zero. This addresses cyclic summands. The free summands in the fixed-knot matching family require a further operation.

For arbitrary splitting surfaces there is a direct description on the gluing surface. Compare the fillings $\eta$ and $\eta+k a$ on one binding torus. Choose **any one** exposed annulus on that torus, the complement of the page attachment annuli being a union of such annuli. A $k$-fold Dehn twist supported in its interior gives the boundary map taking $\eta$ to $\eta+k a$, with the sign fixed by orientation. It fixes each page attaching annulus pointwise. It extends to a homeomorphism from the baseline solid torus to the newly filled solid torus because it takes meridian to meridian. Together with the identities on the pages, this identifies the halves and induces precisely the chosen twist on the splitting surface. Torus twists on the same side commute since their supports are disjoint. Consequently the new closed manifold is the baseline splitting with these explicit multitwists inserted on either side. Fixed bounded twist exponents have linear total geometric cost even when the splitting surface has large genus, and the original exterior still recovers the input action.

For example, suppose the baseline is a connected genus-$q$ handlebody double, and $q$ distinct binding tori on one side expose curves $c_i$. If a complete common meridian system $D_i$ satisfies $i(c_i,\partial D_j)=\delta_{ij}$ geometrically, filling each of these tori with either unit twist gives $S^3$. In the induced Heegaard diagram the disjoint twisted meridians can be displaced to meet the other meridians once on the diagonal and nowhere else. The destabilizations remove all $q$ handles. This explains precisely how dual slope choices could remove free rank at bounded cost while retaining the original cover. Obtaining factorially many exterior actions with such a system is a separate geometric condition.
