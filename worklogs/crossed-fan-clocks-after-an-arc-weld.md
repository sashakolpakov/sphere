# Coherent hub contraction after a two-flap weld

Two spheres carrying a fan on each side of a binding arc can exchange intervals at two arbitrary stations. A vertex split, a change of octahedral diagonal and an edge collapse give the two new bindings coherent access on both sides. The net cost is zero tetrahedra. Both input station orders remain readable on edges of the resulting sphere.

## The seed and the two cuts

Use \(C_3(u,v,w)*C_d\). At each station interval \(st\) its three tetrahedra are
\[
                  uvst,\qquad uwst,\qquad vwst.
\]
Take two separate seeds, with hubs \(w_A,w_B\) and possibly unequal lengths. On each choose distinct stations \(y,x\). Cut the embedded disk \(uvy\cup uvx\), and sew the two slit boundary spheres to one another, matching \(u,v,y,x\) and the designated banks. A slit complement is a ball. At each station, match the bank on the positively traversed interval from \(y\) to \(x\) with the corresponding bank of the other input. The two new physical \(uv\) edges, with identical endpoints, carry the combined positive and negative intervals. The selected true stations \(x_A,x_B\) coalesce, as do \(y_A,y_B\). Each tip is on the boundary of the slit disk. Neither tip splits.

In the actual link of the common \(u\) the four edges
\[
                         w_A-x-w_B-y-w_A
\]
form a simple cycle. Each donor contributes the link edges from its original \(uw_Ax,uw_Ay\) or \(uw_Bx,uw_By\) faces. The two directions of the physical \(uv\) bindings are on opposite sides. Indeed, at the old \(uw_A\) direction the cycle cuts its rim at precisely \(y,x\), separating its positive and negative intervals; likewise on the other side. One can equally see the cycle as the union of the upper boundary paths of the two welded link disks.

## The four-tetrahedron patch and its inverse faces

Split \(u\) into \(u_+,u_-\) along this link cycle. Concretely slit its cone and insert the four tetrahedra
\[
                   [u_+,u_-]*(w_A,x,w_B,y).
\]
The displayed factor in parentheses is a circle, including the closing side. The inserted ball is an octahedron, with six distinct true vertices. Change its diagonal to \(w_Aw_B\). The same octahedron now has the chart
\[
                   [w_A,w_B]*(u_+,x,u_-,y).
\]
Collapse \(w_Aw_B\). In the face table this deletes the four tetrahedra and pairs its external faces by
\[
                  u_\sigma w_A t\ \longleftrightarrow\ u_\sigma w_B t,
              \qquad \sigma\in\{+,-\},\quad t\in\{x,y\},
\]
preserving \(u_\sigma,t\) and sending \(w_A\) to \(w_B\).

This is a topologically valid collapse even if the old hubs have another common neighbour, as happens with \(v\). The patch is an embedded ball. Its complementary closure in the three-sphere is a ball. The specified face pairing folds the two hemispheres of its boundary onto one disk, preserving the equator. The quotient is a three-sphere. To see this locally, cut a three-sphere open along an embedded disk. Its result is a ball with precisely this doubled-disk boundary map; every homeomorphism of its boundary to the present boundary that respects the two disk charts extends across the ball. An additional edge to a common neighbour can become parallel to another edge. The displayed face identifications specify whether it actually merges.

The plus and minus \(uv\) bindings become \(u_+v,u_-v\). On each side the two old \(u_\sigma w_A,u_\sigma w_B\) edge occurrences merge to one \(u_\sigma w\). It carries exactly the same cyclic sequence of physical station edges as \(u_\sigma v\): the four displayed face pairings splice the upper intervals by the same match as the original lower intervals. In particular, if the two positive lengths are \(p,q\), the two new bindings have degrees \(p+q\) and \(d_A+d_B-p-q\), even if a chosen interval has length one. The two \(vw_A,vw_B\) edges become different physical \(vw\) edges. No changed face contains either one. Their entire incident tetrahedra and rim adjacencies remain in place. Their rooted links therefore still read the two original lists of stations. With roots at the old \(y\) and a positive orientation, their other shared true station gives the two selected offsets. At most two tetrahedral flags suffice for this single weld.

## Iteration and folded stations

The same local operation applies when the active \(uv\) and \(uw\) edges of an input have the same cyclic list of physical station edges, with corresponding tetrahedra joined through \(ust\). Require the two chosen flaps to be embedded, meeting exactly along their physical binding. After joining, the four indicated faces must give the stated simple cycle in the actual \(u\)-link and separate the two binding directions. The four cycle vertices must be distinct true vertices and different from the old \(u,v\). These are local hypotheses. In particular a previously welded station may already occur on several original rim lists. Other coincidences elsewhere in the old spheres affect none of the eight boundary face occurrences. Once \(u\) splits, all six octahedron vertices are distinct, so the patch is embedded even in a generalized triangulation.

For a sequence of single-site welds on different spheres with this chart, maintain every existing original \(vw\) edge as a physical clock. At a new weld their stars again survive, and the true station partition of those lists is updated by taking exactly the union of the two selected pairs, when no other station occurs on the slit boundary. Unused active centres of the inputs retain their bindings; the two used centres give two new ones. Thus the active-centre counts add. For continuing sources with additional prepared backing faces these assertions require that the backing also miss the original clock stars and introduce only the stated station identifications. A previously repeated receipt can be recovered as an enlarged equivalence class; that class alone does not specify an ordering of several successive fusions.

[The native verifier](verify_crossed_fan_clocks.py) cuts the two actual input disks, checks both complementary balls, splits the welded vertex, performs Regina's 4–4 move and legal edge contraction, and checks the resulting sphere at the original total size. It reads the old rim partition from flagged physical edges after randomizing all tetrahedron and corner labels. The smallest test produces a degree-two daughter binding. Tests on unequal lengths include adjacent selected sites and branches of degrees 3 and 21. Two nested tests use four original clocks and check every surviving upper and lower cyclic order. In one, two previously doubled station classes fuse to a class of size four. Run with `python3 worklogs/verify_crossed_fan_clocks.py` in a Regina-enabled environment.

## Simultaneous repairs

For disjoint octahedral interiors form the multigraph with one vertex per original hub and one edge per proposed hub collapse. Assume their circular disk charts in each original hub link have disjoint closures, and that the remaining corners of the octahedra are outside the hub set. A forest is sufficient: process the edges one by one. Each next edge still has distinct endpoints, the six vertices of its octahedron remain distinct, and the same embedded-ball argument applies.

If all folds are performed at once, the link of a merged hub component is made from the original spherical hub links, with one disk removed per incident edge, by sewing the boundary circles in pairs. For a connected component with \(h\) old hubs and \(m\) folds its Euler characteristic is \(2h-2m=2-2b_1\). In particular two hubs joined at \(k>1\) clean sites would acquire a nonspherical vertex link. This calculation concerns the simultaneous literal boundary folds; correcting that link requires a further operation.

There is also a width cost to splitting the repaired hub again on the original two-seed example. In its link, remove the two daughter directions \(u_+,u_-\) and the two original clock directions toward \(v\). What remains is the four station paths from \(x\) to \(y\), two per donor. Any simple edge cycle in this graph separating the two daughter directions must use one path from each donor: the two paths of just one donor bound the star of its clock direction. Therefore its length is at least
\[
            \min(p,d_A-p)+\min(q,d_B-q).
\]
This restricts a further vertex split using the existing link triangulation and keeping both daughter spokes and original clock directions off its cutting cycle.

Finally, the homogeneous single-site construction has a planar recording constraint. In the common \(v\)-link each material station edge \(st\) separates a triangle \(u_i st\) of its current binding from the triangle \(w_j st\) of its original physical clock. Draw an arc joining their pole corners through the midpoint of the shared side. The resulting bipartite graph with one edge per material interval is embedded on the link sphere, and its rotations retain both kinds of station order. More explicitly the typed \(v\)-link reconstructs this homogeneous table: cone its triangles to \(v\), and at each pair along \(st\) add the third tetrahedron \(u_iwst\). Its side pairings along the active rim copy those of \(u_ivst\); the other two faces attach to the indicated \(v\)-tetrahedra. The initial seed has this property and the four external face matches preserve it. Finite local decorations on such tables admit an exponential count by the usual plane-map encoding. These conclusions apply to the homogeneous single-site method. Different backing charts or a way to replenish separate hubs while preserving an independent register would require their own accounting.
