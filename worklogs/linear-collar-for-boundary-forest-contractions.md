# A linear collar for contracting working boundary forests

Let H be a compact PL three-manifold whose boundary S is triangulated with K triangles. Generalized triangle pairings are allowed, with the actual edge and vertex occurrences understood. Let F be an embedded forest in the boundary one-skeleton. Other boundary edges may be marked, and their individual occurrences must remain distinguishable. There is a triangulated collar between the original S and a new working surface S' with O(K) tetrahedra such that:

* its outer boundary is the original triangulation of S with every face map and marked occurrence unchanged;
* each component of F has been contracted to one working vertex on S';
* every edge outside F is carried to its corresponding working arc, with the inherited order of endpoint germs, and may become a loop or a parallel edge;
* S' has O(K) triangles and is homeomorphic to S by a homeomorphism in the isotopy class of this forest contraction.

The last statement means a small homeomorphic realization of the quotient S/F, not an injective homeomorphism that sends an entire old tree literally to a point. No old outer-boundary vertices are identified. Thus this operation can free working names while retaining all original outer data.

## Disk neighborhoods with a linear boundary budget

Take small disjoint closed regular neighborhoods D_j of the tree components in S. They are disks. They can be chosen in a bounded derived subdivision of the boundary cellulation, with O(K) total cells. Each nonforest edge meets these disks only in its endpoint stubs when incident to F. Choose a separate boundary port for each such stub. Portions of nonforest edges between the disks remain as actual separate arcs, including when both ends belong to the same tree component. The cyclic order of the ports on each boundary circle is the one induced by the embedded forest neighborhood.

The total number of ports and sides on all these circles is O(K): they are charged to the original triangle flags and edge ends. The complement of the disk interiors likewise has an O(K)-size triangulation after the same bounded refinement. An initial transition collar from the old triangulation to this refinement has O(K) tetrahedra and fixes the original outer triangles. It can be built by a uniformly bounded triangulation of each triangle prism, using the prescribed refined upper face and matching side subdivisions. Consequently the preliminary refinement is not imposed on the already attached exterior.

Replace each D_j on the inner surface by the cone disk D'_j on its boundary circle, with one new central working vertex r_j. Each port stub now runs radially to r_j. The rest of the inner surface and the middle portions of all nonforest edges are kept. This is precisely the ribbon quotient of the forest, expressed with distinct boundary ports; it remembers parallel edges and the two separate ends of every new loop. Each cone disk has O(|boundary D_j|) triangles, so the whole inner surface still has O(K) triangles.

## Filling the collar

Use an ordinary prism triangulation on the complement of the D_j. At D_j the required boundary consists of the old disk D_j, the annulus boundary(D_j) times an interval, and the new disk D'_j. It is a triangulated sphere with O(size(D_j)+|boundary D_j|) triangles. Cone that sphere from one private interior vertex. This gives a ball with exactly the required outer disk, side annulus, and inner cone disk. Different component balls meet the unchanged complement only on their prescribed side annuli. Gluing them to the complement prisms produces a collar: choose on each D_j a homeomorphism to D'_j fixing its boundary, and use the Alexander extension on the ball. All such disk choices have the same relative isotopy class. This also proves that no unidentified mapping-class choice is being introduced into the original boundary attachment.

The sum of all tetrahedron counts is O(K), independent of the sizes of individual trees or vertex degrees. Arbitrary initial boundary marks remain on the fixed outer layer. Any later filling of the working surface, with its actual induced peripheral data, can be glued to this collar to restore the original boundary and those marks.

## Application and limitation

In the [planar gap archive](planar-gap-lifelines-in-the-bare-lookup-archive.md), every complete parameter component is a product handlebody and both monochromatic graphs lie in its boundary. The full boundary has O(k) triangles. Choose spanning forests in the red and blue boundary graphs. Their vertices and edges are disjoint, so their union is an embedded forest and the same collar contracts both families at once with O(k) overhead. The working red and blue graph components may now be treated as bouquets, without requiring contractions through the old high-degree three-dimensional edge stars.

This does not fill the remaining handlebody or remove its cotree loops. Each loop still has its own physical occurrence, port order, and peripheral word. In particular contracting an abstract spanning tree is not permission to discard the long angular sectors attached to a surviving loop. The collar only establishes an affordable and boundary-correct change of working surface on which further relative replacements can be attempted.

Independent review checked the forest-disk construction and the relative boundary marking. A nonforest edge with both ends in the same tree gives two different stubs on its disk circle, and its middle arc in the complement keeps their pairing. Collaring the complement and coning each separate disk-prism boundary consequently preserve the original peripheral isotopy class and require linear total size. The resulting working graph can have each surviving bouquet loop represented by a subdivided arc through its two ports. This count does not identify distinct loop germs or remove any three-dimensional sector attached to them.
