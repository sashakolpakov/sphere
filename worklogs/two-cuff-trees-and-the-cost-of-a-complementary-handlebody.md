# Two cuff trees and the cost of a complementary handlebody

Let an oriented surface \(F\) be divided into two connected planar surfaces \(X,Y\) along their \(n\) common boundary circles. Then \(F\) has genus \(g=n-1\). Mark a cellular map on \(F\). The map can in particular have one vertex and one face. Choose an embedded tree in each page with one leaf on each cuff and all branching in the interior. Join the leaves across short cuff collars, one transversal per cuff. Suppose the pages, map, two trees and transversals have a simultaneous marked surface chart of \(M\) flags, including all intersections of the map with the trees. Let \(u\) be the genus of the ribbon neighbourhood of their joined graph in \(F\).

There is a triangulated \(S^3\) containing the marked \(F\) as a Heegaard surface, with the cuff-meridian handlebody on the specified side, of size
\[
O\bigl(M+u\log(2+u)\bigr).
\]
In particular two different trees give a linear construction whenever \(u\log(2+u)=O(M)\). The two trees can have different branch patterns and arbitrary graph distances between corresponding leaves.

The cost assumption can be checked separately on the two pages. Each tree must be carried together with the actual restriction of the marked map to its own page. Because the interiors of the pages are disjoint, these two costs add. Refine their cuff intervals at the union of the two endpoint sets, and include the given matching, endpoints and transversals in the collars. This costs the total number of cuff flags, including any charged intersections there. Two independently cheap trees whose charts discard the original map or its cuff positions do not give this hypothesis.

## A product for the specified filling

Build the cuff-meridian handlebody \(H\) from two balls with \(n\) disks on each, joined through the matching disks by \(n\) tubes. At either ball the surface outside the interiors of the disks is the given page. Give its tree a regular neighbourhood in the page, meeting every cuff in one short closed interval. This neighbourhood is a disk. Its complement in the page is also a disk. To see this, cap all the cuffs and enlarge the tree neighbourhood by the cap disks. Each attaches along one interval, leaving a disk in the capped sphere, whose other side is a disk.

Take the two tree disks and join them by one untwisted or orientation-compatible rectangular strip along each matched pair of intervals, using the chosen sides of the tubes. Call the resulting oriented ribbon surface \(R\). It is a neighbourhood of the joined graph, so has genus \(u\) and \(b=n-2u\) boundary components. The vertex balls are disk products and the tubes are rectangle products for \(R\times I\). The two horizontal disk charts in a vertex ball are its tree neighbourhood and the complementary disk, after reserving a collar along their common frontier. The lateral intervals match the tube mouths in the given order. A boundary identification of either ball extends over it by coning. This gives the product identification with the specified outer page markings, including the tube registrations.

All these identifications have linear relative mesh cost. Use a common abstract disk with its cyclically ordered slots at each vertex and a rectangle at each band. In a collar between this chart and the given face chart, each corresponding pair of disks bounds a disk prism. Match the subdivisions on its sides and cone the boundary. The sum of end and side sizes is \(O(M)\). This allows the unrelated diagrams on the two horizontal disks to be kept in their respective end charts.

Cap the \(b\) boundary circles of \(R\) with disks to obtain a closed genus-\(u\) surface. Its common abstract chart and the marked cap disks have \(O(M)\) flags. Realize it as a Heegaard surface in \(S^3\) at cost \(O(M+u\log(2+u))\). Reserve the collar of \(R\) in this sphere for \(H\), and apply the relative disk charts just described. Its exterior consists of the two genus-\(u\) handlebodies joined through the \(b\) cap disks by disk products. The first product gives their boundary connected sum, and the others add one handle each. The exterior therefore is a handlebody of genus \(2u+b-1=g\). The cuff circles remain marked on the lateral annuli of the tubes in the specified boundary identification. Each bounds its original cross-sectional disk in the tube. The construction keeps these circles, all incidences of the original map, and the designation of the specified side in the completed sphere. The complement assertion uses the Heegaard embedding of the capped surface and the disk complements of the removed caps in that surface. This supplies the opposite filling with the claimed cost. [Heegaard realization of a marked cellular map](../surface-map-heegaard-embedding-cost.md)

When \(u=0\), an explicit opposite meridian system is given by all but one boundary component of \(R\), displaced to be disjoint as needed. The graph in \(R\) maps onto the usual theta spine of \(H\) by contracting its two trees, inducing an isomorphism on fundamental groups. Those boundary curves are a free basis of the planar \(R\), and their classes are independent on \(F\) since their images are independent in \(H\). Attaching along them therefore gives a connected compression to a sphere boundary and kills \(\pi_1(H)\). Filling this sphere boundary gives \(S^3\).

## What the leaf orders can encode

Contract the two ribbon trees to obtain a dipole on \(n\) edges. Write \(\sigma,\tau\) for their leaf rotations, using the orientations of the two vertex disks. The boundary of the ribbon follows the cycles of \(\sigma\tau\) on one end of the dipole. It has \(n-2u\) cycles, so at most \(4u\) letters are in nontrivial cycles. A fixed letter describes a digon between consecutive bands at both ends. For \(u>0\), compress every maximal run of such parallel bands to one band. There are at most \(4u\) runs since every boundary between runs is a nonfixed successor. For \(u=0\), one run suffices.

For a fixed finite palette, the logarithm of the number of rooted marked input maps admitting the stated data is at most \(O(M+u\log(2+u))\). Record the reduced dipole with \(O(u\log(2+u))\) bits, and the run lengths and root with \(O(M)\) bits. The two plane trees with their incident slots have \(O(M)\)-bit plane-map codes. Cutting each page along its tree leaves a disk, whose marked map pieces can also be encoded as plane maps in \(O(M)\) bits. The rooted contour orders give the original identifications on the cuts and cuffs. Choices of starting corners or orientations along cuffs cost at most exponentially in their total marked perimeter. Thus the planar criterion furnishes a constructive class with only exponentially many inputs at linear size. A gain on high-entropy maps would require a further saving on the remaining positive-genus pattern. [Noncrossing co-core stock](capping-noncrossing-co-cores-in-the-two-packet-surface.md)

## Independent trees for groups of scar disks

Suppose two marked balls have \(N\) scar disks each, with a specified correspondence. Partition corresponding scars into \(c\) nonempty groups. On each ball assume that each group has a tree reaching all its scars, that the different groups thicken to disjoint disks on that ball boundary, and that the original ball markings, trees, scar polygons and endpoints have relative meshes of total size \(M\). Only the partition and scar bijections must agree across the balls. The vertex degrees and local rotations of corresponding trees can differ. Use a collar at a scar if necessary to realize it as a terminal disk of the tree. Charge this adjustment in the stated relative meshes.

For group \(a\), put a small collar ball on each of its two group disks. Each collar has an outside disk reserved for attachment to the original ball and individual copies of the group's scar disks on the opposite side. Join the collar balls by one tube for each corresponding pair of individual disks. The result \(H_a\) is the cuff handlebody above, with both outside disks and the scar-tube roles marked. The two separate tree charts determine its leaf-order genus \(u_a\). Embed \(H_a\) in a sphere by the product construction. Take an outward half-collar on each outside disk and join those two collar balls by a tube along a simple arc in the complementary handlebody. This is a ball meeting \(H_a\) precisely in the two outside disks. One may take an arc along a simple path of the dual graph of a subdivided exterior mesh, with bounded local end charts. The arc, its tube and the two collars cost at most the size of this group's mesh up to a constant. Removing the interior of this ball leaves a ball containing the full scar tubes, with the two outside disks on its boundary.

Use that last ball as a single thick tube between the two given balls, by gluing only at its outside disks. Their charts can retain every scar and its trace there. Do this for every group. There are now \(c\) connections between the two original balls. Cut one mouth on each of \(c-1\) of them. The result is a ball: the original balls and attached tube balls are now glued along disks with tree adjacency. Cone the boundary. The size is
\[
O\!\left(M+\sum_a u_a\log(2+u_a)\right).
\]
Reversing the cuts costs at most \((2c-3)!!\) possible pairings, taking \((-1)!!=1\), and a fixed-base exponential in the total mesh for disk parametrizations and marks. Each recovered thick tube contains the actual individual pair tubes. Following their ends recovers the original scar correspondence. This is an inverse for the marked balls and their scar data. Their original embeddings relative to the rest of a prior ambient sphere need not be determined by these markings. [Scar-window reconstruction](compressing-the-two-balls-along-a-scar-forest.md)

If the individual group sizes are at most \(L\), the added geometric cost is \(O(N\log(2+L))\). Alternatively, on one matched pair of large star windows, the maximal consecutive parallel runs give a linear-size construction with at most \(4u\) connection windows for \(u>0\). In each tree use a narrow contour path to visit the leaves of each run in order. The run intervals are disjoint and together visit each side of each tree edge at most once. Match the resulting path windows, charging their polygon refinements and endpoints in the relative charts. The cut inverse then pays for the run windows alone. In either construction an application needs the claimed disjoint relative trees on an input family of known size; partitioning labelled inputs can consume a factorial factor.

## Counting with two separately capped balls

For counting sphere types alone, the balls need not be placed in a common sphere. Suppose a family of inputs is recovered from its two marked balls, the bijection of their individual scar disks, and local choices costing \(\exp(O(M))\). This is the four-block inverse after the blue scar ends have been associated with the red cylinders. Cone each marked ball boundary independently. Each resulting sphere has size at most \(CM\). Identifying the two old balls, their scar disks, and their trees or other finite markings in the ordered pair costs \(\exp(O(M))\). Suppose every resulting pair of marked balls permits at most \(A\) scar bijections under the proposed decoding criterion. Then
\[
2\log\!\left(\sum_{j\le CM}S_j\right)
   \ \ge\ \log |\mathcal F|-\log A-O(M).
\]
This inverse concerns the number of sphere types, whereas the previous construction realizes all individual scar tubes together in one carrier.

For example, suppose each ball marks a partition with \(m_d\) groups of size \(d\), and the true bijection matches groups. Even with unnamed groups and unrelated internal tree rotations there are at most
\[
                    \prod_d m_d!\,(d!)^{m_d}
\]
bijections. First match groups of the same size, then permute the leaves of each matched group. Only the separately visible partitions and the guarantee that the true bijection takes groups to groups enter this count; individual trees are one way to make the partitions visible.

For two rooted cyclic leaf orders on \(N\) individual scars one can also use a lower bound \(B\) on the number of dipole faces. With one order fixed, a uniform bijection makes the other leaf cycle uniform on the \((N-1)!\) long cycles. Its product with the fixed cycle is uniform on a set of density \(1/N\) among all permutations. For a uniform permutation \(\eta\) on \(N\) letters,
\[
\mathbb E\,N^{\#\mathrm{cycles}(\eta)}
  =\frac{N(N+1)\cdots(2N-1)}{N!}
  ={2N-1\choose N}.
\]
The product follows by inserting the last letter as a singleton or after one of its predecessors. Markov's inequality therefore bounds the number of scar bijections with at least \(B\) faces by \(N!\,N{2N-1\choose N}/N^B\). Relative to the unrestricted inverse this saves \(B\log N-O(N)\) before the factor two in the sphere-count inequality. For independent uniform relative orders, conditioning to obtain this many faces already costs at least the same leading entropy. An application needs a correlated family of individually recoverable orders for which the input count after imposing the condition is known.
