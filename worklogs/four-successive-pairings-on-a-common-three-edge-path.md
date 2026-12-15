# Four successive pairings on a common three-edge path

All 24 permutations of four right-hand pages can be paired physically with four prescribed left-hand pages. The construction below ends in a 184-tetrahedron triangulation of the three-sphere in every case. It gives two unmarked isomorphism classes, each with twelve preimages. The two classes depend only on whether the last right-hand page was at an end or in the interior of the four-page bank. [Full replay and exact signature comparison](verify_four_join_splits_and_mergers.py)

## The change to the triangulation

Start with the join of the four-edge circle \(K,T,U,L,K\) and a spatial circle. A spatial edge \(xy\) determines a three-tetrahedron ball \((K,T,U,L)*xy\). Its outside tetrahedron \(KLxy\) supplies a flag for the original spatial edge throughout the computation.

For the first operation choose two different spatial vertices \(a,b\) on the same four true temporal edges. The six triangles of \(\{a,b\}*(K,T,U,L)\) form a disk. Slit it and insert a cone, with new vertex \(H\), on the two copies. This relative ball replacement preserves the manifold. The two interior vertices \(T,U\) and the three working edges \(KT,TU,UL\) acquire two copies. Each unselected spatial page lies on one side of the cut.

For the second operation choose one page from each side. Remove their two three-tetrahedron balls and glue their eight pairs of boundary faces, preserving the temporal labels and reversing the spatial edge. The two balls meet at \(K,L\) before the gluing. In the replay these vertices acquire torus links and the three pairs of working edges merge. The original spatial edges of the chosen pages become the **same true edge**, with opposite numerical orientations.

At \(K\) and \(L\) the four-edge link curves through the old stations and \(H\) use the same two actual \(KL\) sectors. The six triangles of \(\{a,b\}*(K,H,L,K)\) contain both curves in the vertex links. The verifier checks the nine actual edge identifications, slits along these triangles and attaches a three-tetrahedron cap to each bank. Each cap is the join of an edge with a three-edge circle. Regina verifies closedness, validity and sphere recognition after every such operation. The transverse cut in the intermediate ideal complex has annular links at the two old cusps. The sphere recognition applies to the capped output.

## Choosing the next disk

Take a spatial circle with 34 edges. Put four left-hand and four right-hand blocks of four successive vertices around it, with one additional vertex between the banks at each end. The two middle vertices of each block form its selectable spatial edge. Use the two inter-bank vertices for the initial disk. At every later step use the two outer vertices of the left block selected immediately beforehand. They enclose only that spent page on the outside \(KL\) register.

The cyclic order gives a reason to try precisely these two vertices. Gluing an edge from each of two working circles removes the two open selected edges and joins the two residual intervals end-to-end. The vertices immediately outside the selected left edge now lie on opposite sides of the whole surviving right interval. On the outside \(KL\) circle those same vertices still flank the small spent block.

The verifier tests every unselected block before each gluing. All remaining left pages are on the same three actual working edges and all remaining right pages are on the other three. After each cap the three working edges are again common to all surviving pages. The right-hand \(KL\) interval remains in its initial order. Each later disk splits a three-edge pocket from the outer left register. The sizes are 148, 160, 172 and 184 tetrahedra after successive pairings.

The original outside flags still recover all four true-edge identifications in all 24 final tables. Forgetting those flags leaves the two signature classes above. These are finite recognition and collision results. The cyclic-word calculation explains the access schedule; a lower bound from this method would also need to recover more of the pairings from the final unmarked triangulations.
