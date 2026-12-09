# One-vertex spheres can require linearly many contour pages

For every \(m\ge2\) there is a one-vertex triangulation \(T_m\) of \(S^3\) with \(N=14m+24\) tetrahedra and \(m\) distinguished edges with the following property. Choose **any** spanning tree of the primal graph of its vertex link. In the boundary contour of that tree, choose **any** one occurrence of each edge end. Every two distinguished edges have alternating ends in the resulting circular order. Consequently at least \(m\) pages are needed to place the edge-end matching in noncrossing classes. The bound applies even if the tree, marked occurrences and page assignments are all chosen after seeing the entire triangulation.

There are \(N+1\) edge pairs in any one-vertex closed manifold triangulation with \(N\) tetrahedra, so assigning one page to each gives a linear upper bound. The construction attains linear order inside \(S^3\). Fixed page number still gives an exponentially countable subclass. [Contour encoding and counting bound](sphere-edge-end-distance.md)

## A ball with a prescribed boundary order

Triangulate the disk with boundary triangle \(ABC\) and interior vertices \(w_1,\ldots,w_m\). Include the path \(A,w_1,\ldots,w_m,B\). On the side of this path containing \(C\), cone its successive edges to \(C\). On the other side triangulate the polygon bounded by the path and \(BA\) by a fan from \(A\). This uses \(2m+1\) triangles.

Subdivide the prism over each disk triangle into the three tetrahedra of the staircase triangulation, using the same vertex order on the whole disk. Take \(B<A\) so that the side rectangle over \(AB\) contains the diagonal \(B^-A^+\). Superscripts indicate the two levels of the prism \(P=D^2\times[0,1]\). Every vertical \(w_i^-w_i^+\) is an interior edge of this ball. Its boundary contains the following simple edge cycle \(\gamma\), visiting all \(2m+6\) vertices exactly once:

$$
A^-,w_1^-,\ldots,w_m^-,B^-,\ 
A^+,w_1^+,\ldots,w_m^+,B^+,\ C^+,C^-,A^- .
$$

The cycle divides the boundary sphere into two triangulated disks. Attach the cone on the first disk with new vertex \(x\) and the cone on the second with new vertex \(z\). Attaching a ball along a boundary disk gives a ball at each step. Its new boundary is the union of \(x*\gamma\) and \(z*\gamma\). Cap it with the ball \([x,z]*\gamma\). The result \(S_m\) is a simplicial 3-sphere, and the link of its edge \(xz\) is precisely \(\gamma\).

The prism contributed \(6m+3\) tetrahedra. Its boundary sphere had \(4m+8\) triangles, each contributing one tetrahedron when the two disks were coned. The cap contributed \(2m+6\) tetrahedra. Thus \(S_m\) has \(12m+17\) tetrahedra and \(2m+8\) vertices.

## Merging the vertices

Set \(d=C^-\), \(e=C^+\), and \(f=B^+\). For each vertex \(c\) of \(\gamma\) other than \(d,e\), perform the arch move that merges \(x\) and \(c\), supported at the triangle \(xcz\). Then merge the last vertices using the following three arches.

| Endpoints merged | Third corner of the supporting triangle |
|---|---|
| \(x,d\) | \(e\) |
| \(x,e\) | \(f\) |
| \(d,z\) | \(e\) |

All displayed support triangles exist since \(de\) and \(ef\) are edges of \(\gamma\). The pairs of merged endpoints form a spanning tree of the old vertices. The support triangles are distinct, so an insertion changes none of the supports still to be used. There are \(2m+7\) arches. The resulting sphere triangulation has one vertex and \(14m+24\) tetrahedra. None of the support triangles contains a distinguished vertical edge. The two ends of each vertical edge therefore retain all their original incident corner triangles. [Durhuus–Pavelka, Lemma 6 and Theorem 7](https://arxiv.org/html/2611.16518v1#S3.SS1)

## What the arches force in the planar link

Assign each old corner triangle the label of its old vertex. In an arch merging \(x,c\) with third corner \(z\), the new tetrahedron has two corners labelled \(z\) and one each labelled \(x,c\). The sides of its two exterior faces preserve labels. Of the three corner-side adjacencies across its self-fold, exactly one joins an \(x\)-triangle to a \(c\)-triangle. Apply the same rule with the indicated labels to the other three arches.

For each \(c=w_i^\pm\) there is exactly one adjacency between a \(c\)-labelled triangle and a triangle with any other label. It is the adjacency from its arch at \(xcz\). The connected dual graph of the link thus has a bridge separating the \(c\)-labelled corner triangles from all others. In a cellular sphere map, the primal side dual to a bridge is a separating loop. The closed disk on its \(c\)-side contains the distinguished cusp of the vertical edge in its interior, since all incident triangles of that cusp have label \(c\).

All these separating loops are based at the same cusp \(s\), the end originally directed from \(x\) toward \(z\). Their leaf-side sectors around \(s\) occur in the order of their labels around \(\gamma\). Here are the rotation details. Before inserting arches, walking around the direction \(x\to z\) encounters the face rays \(xcz\) in the cyclic order of the vertices \(c\) of its edge link \(\gamma\). At one such face, the two side edges \(xz,cz\) are merged. At the merged endpoint \(x\sim c\), cut the old rotation circles at their rays \(xcz\). The two exterior faces of the arch attach at these cuts. Across the fold one passes from the \(x\)-side to the \(c\)-side and back at the two halfedges of the separating loop. Hence the \(c\)-sector is inserted at the original ray \(xcz\), preserving the cyclic order of the other rays. Distinct vertices \(c\) use distinct old edges \(cz\) and distinct slots at \(x\to z\). The final three supports contain neither \(xz\) nor any \(cz\) for \(c\notin\{d,e\}\). They leave this rotation intact. The [face-pairing verifier](verify_sphere_contour_pages.py) follows the directed merged edge to check the rotation without importing an ordering of its sectors.

Now root any primal link spanning tree at \(s\). Each leaf-side disk meets the rest of the primal graph only at \(s\). The halfedges entering it form a single sector in the planar rotation there. Every branch of the tree in its interior must attach through this sector. Traversing the tree contour visits all interior occurrences from that disk consecutively, and visits different disks in their sector order. This holds for any choice of marked corner at an interior cusp. Reversing the contour or changing its starting point preserves alternation.

Keeping only the \(2m\) distinguished cusps therefore gives the cyclic order \(w_1^-,\ldots,w_m^-,w_1^+,\ldots,w_m^+\), up to reversal and rotation. The vertical edge \(i\) pairs \(w_i^-\) with \(w_i^+\). Every two pairs alternate, proving the lower bound of \(m\) pages.

The finite verifier checks all crossings and the cyclic order for \(m=2,3,5,10,20,50\), up to 724 tetrahedra. Independently, Regina 7.4.1 recognized all six outputs as closed valid one-vertex triangulations of \(S^3\).

## Allowing pages of positive genus

Suppose the \(p\) pages are compact orientable surfaces of genera \(h_1,\ldots,h_p\), each with the contour as its boundary. Every pair assigned to a page must be joined by a properly embedded arc, disjoint from the other arcs on that page. Then

$$
p+2\sum_{j=1}^p h_j\ \ge\ m .
$$

Indeed, if \(q\) distinguished pairs lie on a genus-\(h\) page, cap its boundary by a disk. Complete each arc to a closed curve using a chord across the cap. The \(q\) curves have mod-two intersection zero with themselves and one with each other, since every pair alternates. The resulting matrix has rank \(2\lfloor q/2\rfloor\) over \(\mathbb F_2\). Its kernel is zero if \(q\) is even and consists of the constant vectors if \(q\) is odd. The first homology of the capped surface has dimension \(2h\), so \(q\le 2h+1\). Sum over pages.

## Interpreting the obstruction as a Heegaard diagram

The regular neighbourhood of the primal 1-skeleton of a one-vertex triangulation is a genus-\(N+1\) handlebody. Its \(N+1\) edge meridian disks cut it back to the vertex ball. Cut the canonical Heegaard diagram along these meridians and contract the resulting boundary circles to points. Its graph on the sphere is the primal vertex-link graph. Indeed the meridian associated to a triangular face is cut into three arcs, one at each corner of that face. Each arc joins the two directions of the incident primal edges. These are exactly the edges of the link. The two scars of each edge meridian give its two matched cusps. This is the embedded Whitehead-graph construction for the indicated meridian system, retaining the full face-meridian family. [Huszár–Maria, §3](https://doi.org/10.4230/LIPIcs.SoCG.2026.58) · [Whitehead graphs of Heegaard diagrams](https://da.lib.kobe-u.ac.jp/da/kernel/E0001505/E0001505.pdf#page=8)

The page obstruction concerns the orders permitted by that embedded graph and that matching. Ordinary book thickness allows arbitrary spine orders. For a matching alone, listing each pair consecutively gives a one-page layout immediately. The examples constrain the spine order using the full planar link, even though the Heegaard splitting comes from \(S^3\). The theorem leaves open encodings that change the meridian system or simplify the full triangulation with controlled reconstruction cost. [Bernhart–Kainen, *The book thickness of a graph*](https://doi.org/10.1016/0095-8956(79)90021-2)

## Allowing stacks and queues together

Cut a contour order at any point to get a linear order. A stack forbids alternating pairs and a queue forbids nested pairs. For \(k\ge2\), a variant of the prism construction on \(14k^2+24\) tetrahedra requires at least \(k\) classes even when both types are allowed.

Place \(m=k^2\) interior vertices on an arc from \(A\) to \(B\) inside \(ABC\). The bottom path visits them in order \(1,\dots,m\). The top path visits the \(k\) consecutive blocks of size \(k\) in the same order, reversing the vertices within each block. Draw shared edges along the original arc. Draw successive jumps of the top path, including the jumps from \(A\) and to \(B\), on alternating sides of the arc. Nonconsecutive jumps span disjoint intervals. Add the boundary triangle and extend the resulting embedded simple graph to a triangulated disk on the same vertices by adding edges in its faces.

In the prism use the bottom path below and the top path above in the Hamiltonian boundary cycle. The cap and arch constructions apply with this cycle. The protected vertical edge ends therefore occur in these two distinct orders in the two circular intervals, for every tree and every selection of corner occurrences. The permutation that matches the intervals has longest increasing and decreasing subsequences both of length \(k\).

A stack of protected pairs must be a decreasing subsequence, so it has at most \(k\) edges. For a queue with an arbitrary cut, group the protected pairs by which interval supplies their earlier end. The cut splits at most one interval. Within each group, the orders of the ends are their original interval orders, with all earlier ends before the later ones. Avoiding nesting thus permits at most one pair per block in that group. The cut can divide at most one of the \(k\) blocks between the two groups, so a queue has at most \(k+1\) protected pairs. This bound allows each queue to choose its own cut. Since \((k-1)(k+1)<k^2\), at least \(k\) stacks and queues in total are necessary. The [face-pairing verifier](verify_sphere_contour_pages.py) also checks the layered contour in this construction.
