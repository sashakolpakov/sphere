# Terminal refunds on the closed star tower

An unmarked material edge can be contracted *after* closing the ambient sphere when the true edge collapse is legal there. A cuff with a suitably marked disk filling also admits a different operation: the normal sphere around the disk cuts every tower tetrahedron over that cuff with a quadrilateral. These give concrete refunds in a standard filled star tower. The fixtures below have no previous star exchanges. Their counts do not assume that arbitrary cuffs in a native Heegaard chart bound these disks.

## The closed sphere and its material edges

Let \(D\) be a disk with \(k\) interior holes. Use the cut-open disk of the star from its bank to the \(k\) private cuffs. For each leaf the rim of that disk has its outgoing spoke bank, three material leaf sides, its returning spoke bank, and one material side of the central cuff. An actual \(h\)-edge pole path joined to this rim gives the tower ball. Behind the tower insert the remaining cut-open product ball, with its material side rectangles, meridian rectangles and the opposite end disk. Pair the rectangles on the opposite banks of each meridian to obtain \(D\times I\). This is the [physical star tower fixture](material-rim-variation-in-star-exchange-towers.md).

Regard \(D\) as a subsurface of the two-sphere. Attach a disk at each cuff on each end, and cone each resulting two-sphere to its own exterior vertex. The two copies of each cuff disk and its original material side annulus bound a disk tube, which can also be coned. The assembly is \(S^2\times I\) capped by its end balls, hence \(S^3\). It uses \(6kh+60k\) tetrahedra in the fixture with \(k\ge3\).

On the upper surface select a spanning interval of the central cuff, one spanning interval of two sides on each private cuff, and all \(k\) original spokes. Each chosen material edge has degree \(h+6\), and the spokes each have degree \(2h+6\) because of their two banks. Regina successfully contracts all these edges in the indicated order in the three tested spheres. The resulting counts are

| Private cuffs | Height | Initial tetrahedra | After the forest |
| ---: | ---: | ---: | ---: |
| 3 | 2 | 216 | 122 |
| 4 | 3 | 312 | 165 |
| 6 | 5 | 540 | 257 |

The count from the displayed degree inventory is \((k+1)h+36k+6\) whenever the same forest succeeds with those degrees. One material side per cuff still carries a full tower. The spokes identify the leaf anchors with the bank, so an application needing independently marked leaf vertices must account for their recovery before using this forest.

## Crushing disjoint, individually pierced disks

In a second fixture retain the actual \(k\) disjoint disk caps of the private cuffs on the upper end. Give each a private centre. Put a matching collar in every complementary ball before its final cone. On a cap triangle \([v,a,b]\) use the prism triangulation ordered with its centre \(v\) first. For the inside copies \(v',a',b'\) the tetrahedron \([v,v',a',b']\) is present. In each of the two balls on the sides of this cap (its disk tube and the upper end ball) mark the edge \(vv'\). Together they form a transverse strand through the cap centre. Their other endpoints have their own incident inner-front tetrahedra. Different caps have completely disjoint strands.

Assign value zero to the vertices of the \(k\) cap disks and one to the other vertices. These selected full subcomplexes are disjoint disks: their distinct leaf rims have no common edge or corner, and the additional collar vertices are outside. The half-level of the affine extension is the frontier of their regular neighbourhoods, \(k\) disjoint normal spheres. In a tetrahedron over a material cuff edge and a pole edge there are exactly two zero corners, both on the material side. The corresponding normal quadrilateral separates those two edges. Crushing therefore removes every such tetrahedron, however tall the tower is. The two marked witness tetrahedra at each cap have only one zero corner. Their remaining portions can survive with their two endpoint slots at the vertex representing this cap.

The [native checker](verify_terminal_star_cuff_refunds.py) builds the full standard normal coordinate vector. It checks embeddedness, the number of components and Euler characteristic, crushes in Regina and verifies that all resulting components are spheres. In the main sphere it checks the two actual marked edges from different sides of each cap. They have one common endpoint, their other endpoints are distinct, and the three-vertex paths for different caps are vertex-disjoint. The collared initial and main sphere sizes are respectively \(540\to444,\ 744\to598,\ 1188\to933\) for the same three \((k,h)\). The proof of the local refund concerns the quadrilaterals, and the fixture checks the independent marked readout after flattening. A general application must likewise keep the marked directions in the surviving component. The tall old and new spoke rows and central bank rows in a switched product still need their own refund or cost bound.
