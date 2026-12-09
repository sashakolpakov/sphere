# Recording a matching and keeping its entire tree contour available

Use the indexed sphere and the working vertex U from
[the polygon routing construction](material-matchings-by-routes-through-working-link-polygons.md).
Let T be a tree of s ≥ 2 actual edges in the current spherical link of U.
Partition any movable old polygons along the nonintersecting diagonals needed
to realize T. Suppose k prescribed pairs of its contour occurrences can be
drawn by disjoint interior arcs of the parameter 2s-gon. Use distinct
occurrences for the arc ends and distinct true sites at the ends of each
pair. Matched true sites may repeat between pairs. An arc between consecutive
corners is drawn parallel to the boundary edge in the interior.

There is a relative replacement with these simultaneous effects.

- Each arc gives a physical edge between its true sites, with no incident
  tetrahedron at U. These are the only newly hidden site-to-site edges.
- In the next link of U, the whole 2s-gon is one movable polygon with a
  single backing vertex. Every bank occurrence, including each copy of an
  internal tree vertex, is a corner. Any noncrossing set of diagonals can
  be installed there with zero net size before the next write.
- The exact surplus relative to the state before the slit is
  **8s + 4k − 4 tetrahedra**.

## Construction

Slit along T. This adds 2s cells, all in the parameter block Uw joined to the
boundary cycle C of length p = 2s. The new point w is the slit receipt. The
two boundary disks of this block are U*C and w*C. Keep every boundary face
occurrence and its gluing, including pairings of w-side faces.

In a polygon with this parametrized rim, cut along the k designated arcs.
There are k+1 disk regions; a boundary-parallel arc can give a digon. Give
each region its own interior vertex and cone its perimeter from that vertex.
Call the disk obtained after restoring the cuts D. It has p+2k triangles
because each rim edge is counted once and each arc twice. The only internal
edges of D with two old endpoints are exactly the k arcs.

Take another disk F on the same rim, triangulated without interior vertices,
with p−2 triangles. Its interior is disjoint from D, including when two
diagonals have the same pair of corner numbers. Gluing D and F along the rim
gives a parameter sphere. Cone this sphere from a fresh point z. Attach w*D
along D and U*F along F. These three balls, glued along disks, form a ball
whose parametrized boundary is exactly w*C and U*C. Replace the old Uw
block by this ball. Its four pieces w*D, z*D, z*F and U*F have altogether
2(p+2k)+2(p−2) tetrahedra. Removing the old block cancels all 2s cells
charged for the slit, giving the stated surplus.

The relative ball replacement precedes the old boundary identifications,
so repeated true names on C introduce no additional compatibility condition.
Each chosen interior arc is a fresh degree-four physical edge, with its
entire star on the w and z sides of D. A rim edge keeps its U-side triangle
along F. All other interior edges of D have a fresh regional vertex as an
endpoint. The diagonals in F have U incidence. Earlier U-free site edges
cannot enter any of these parameter interiors. This proves the usual
site-edge inverse by induction. The V index chart is untouched.

The two cones on F now give a free chart even though the triangulation of D
records the matching. A later tree can start at any bank corner and reach
any other in one step through F, regardless of their distance along T. It
must still be a tree of actual working directions, with nonintersecting
diagonals in each face. Later routes can subdivide F into several regions.

The [private-ball batch](shared-tree-batches-with-private-chord-balls.md)
gives disjoint private supports. The construction here supplies a reusable
whole face and an exact edge decoder. A superexponential lower bound still
requires enough distinct decoded records for the total tree size spent.

The [native four-cone verifier](verify_four_cone_data_free_archive.py) checks consecutive writes, equal-endpoint data and live diagonals as distinct physical edges, a simultaneous pair of arcs, a boundary-parallel arc, sphere recognition, and the original V link.
