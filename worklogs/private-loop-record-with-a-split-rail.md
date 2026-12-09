# A private loop records two pages and leaves the rail split

Suppose two actual pages UBx and UBy are distinct triangles around the same physical UB edge, and their union is the usual embedded two-face pillow disk. Open them and insert the ordinary two-tetrahedron pillow. It splits UB into its two radial banks and creates an xy edge. Its two tetrahedra share the faces Uxy and Bxy.

Perform a two-to-three replacement across Uxy, treating the two opposite B occurrences as separate parameter vertices B_0,B_1 during the move. Restore the other old shared face Bxy afterward. The resulting three tetrahedra are

    B_0 B_1 U x,  B_0 B_1 x y,  B_0 B_1 y U.

They are joined cyclically around the new edge B_0B_1. The second old shared face now pairs the two faces of the middle tetrahedron opposite B_0 and B_1, fixing x,y. Thus B_0 and B_1 are the same true vertex, and their new edge is a private physical loop of degree three. Its link has the three distinct corner occurrences U,x,y. Constant flag marks on this loop recover the indicated x,y germs.

The move is a relative replacement of the two-tetrahedron pillow ball. In the two-to-three parameter bipyramid, the additional Bxy identification is on its boundary and is restored with its original map. The relative homeomorphism therefore descends to that identification. The exterior four pillow faces and their maps are unchanged, so this is an all-size, three-cell insertion preserving the ambient manifold.

Both UB radial banks persist. In particular the new loop records the two tips but does not identify the working UB directions on the two sides. The ordinary two-cell pillow already supplied a direct xy record with that same radial split; the loop form instead puts the record on a private core edge.

## The equivalent width-paid collar and its exact refund

For a simple fine interval I=[x,...,y] of L edges, the ball UB*I can be replaced by

    [U,m,B]*I + U m B x + U m B y.

This cones its unchanged boundary from m and costs L+2. Flip the two end caps across UmB. Among the three new tetrahedra, flip the pair Umxy,UBxy across Uxy. This produces a second physical mB edge. The original mB has link I closed by the new skip xy, while the new edge has link (U,x,y).

Raw collapse of the original mB identifies m with B and the radial pairs at the vertices of I. The old star is a genuine parameter edge star; the radial bigon graph is a disjoint union of single edges, and its opposite-face graph is a matching. The new parallel mB is outside the old star and survives as the private loop. The collapse deletes L+1 tetrahedra. After the two flips the net change is therefore (L+2)+2-(L+1)=3.

The first flip removed U from the old mB link. Consequently this collapse does not identify Um with UB. The output consists of the old long fan on its interior UB direction and the three-cell loop pillow between the interior and exterior directions. This explicitly exposes the remaining radial defect.

The [native verifier](verify_private_loop_collar.py) checks distinct physical old/new core edges, legal raw collapse, spherehood, the surviving loop and both radial directions. It also extracts the entire final L+3-cell replacement, checks that it is a ball, and compares all 2L+2 labelled boundary triangles with the original ball. The checked widths 3,7,31 all have surcharge three. No repeated application or restoration of a complete five-cycle working register follows from this primitive alone.
