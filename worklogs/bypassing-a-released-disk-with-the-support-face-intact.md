# A marked bypass that joins the original two support edges

Let \(D'\) be the [pierced disk bounded by the released support loop](peripheral-annuli-of-the-released-support-loops.md). Write \(\ell\) for its one-edge boundary with true vertex \(t\). Suppose a true triangle \(F=[Z,t_L,t_R]\) is attached along \(\ell\), with \(t_L,t_R\) pointing to \(t\) through distinct physical edges \(e_L,e_R\) from \(Z\). In the filled folded-seam fixtures \(E=D'\cup F\) is an embedded disk with two-edge boundary \(e_L,e_R\). A regular neighbourhood of \(E\) has one transverse protected strand at the private cap, with accessible tips on both sides. Assume a parameter star on one boundary edge \(e\), each of its tetrahedra containing that physical edge once, and keep its exterior identifications. There is a marked bypass with cost
\[
                  O\bigl(|E^{(2)}|+\deg(e)+a\bigr),
\]
where \(a\) pays the two short leads from the given tips to the collar. The subsequent normal sphere crush can identify the two original physical \(Zt\) directions. The construction below performs the entire operation and checks those identifications in four closed spheres.

The full disk \(E\) matters. Before the bypass the difference of the two \(Zt\) edges is homologous to \(\pm\ell\) off the open triangle \(F\). A supported isotope that stays disjoint from both edges cannot remove a single linking with this difference. The construction uses a free side of \(E\). A large exit degree still has to be paid or amortized.

## Two collars with the same boundary edges

Slit on \(E\) and insert three copies \(E^-,E^0,E^+\) with common parameter boundary. Fill the lens between \(E^-,E^0\) by a cone on their doubled disk, with private centre \(q_-\), and fill the other lens using \(q_+\). This inserts four tetrahedra per triangle. The two distinct true boundary edges of all three disks are the original \(e_L,e_R\). The target of the normal crush is \(D'^0\) in the central disk. The triangle \(F^0\) still has both original radial edges. Its third edge \(\ell^0\) is a boundary edge of \(D'^0\). Working with the parameter disks and their edge maps accommodates the repeated true corner of this triangle.

Enter the two lenses from the given strand tips across the two outer copies of the cap. In ordinary cap collars the two leads have bounded size. The [native fixture](verify_released_disk_marked_bypass.py) finds paths through the chambers on each side of the original cap centre. Starring just their traversed chambers and faces produces actual edges to \(q_-\) and \(q_+\). These subdivisions stay off the central \(F^0\) and off the old supported rows.

## Passing outside the edge star

In the parameter link of \(e=Zt\), take the interval \(I\) from \(q_-\) to \(q_+\) going outside \(F^0\). An ordinary dual path around \(e\) could subdivide the very slot triangles needed for another split. Use the outer disk \(t*I\) on the deeper side of the parameter star instead. Put a pillow on this disk, formed by coning its doubled boundary disk from a fresh centre \(w\). Reattach the old outer faces to its exterior copy. This adds \(2|I|\) tetrahedra; the old tetrahedra \(Zt*u_ju_{j+1}\) over \(I\), their common \(Ztu_j\) faces and their shallower \(Zu_j\) edges remain in place. The deeper flank can acquire separate physical copies of \(tu_j\).

The point \(t\) and all \(u_j\) are on the parameter boundary of \(t*I\). Build the pillow before reapplying shell identifications, including identifications between two outer faces of the star. This preserves folded outer sectors. The two true edges \(q_-w,wq_+\) run through its interior. Coning \(I\) from \(w\) gives a disk exhibiting this two-edge route as a push-off of the angular interval. Thus the detour is the usual isotope of one transverse arc to the outside of a disk through a free side. It can be performed inside its marked regular neighbourhood: the two sides run through the two opposite collars along a path from the piercing to the chosen boundary, then around the boundary edge. The protected path in the verifier uses neither \(Z\) nor \(t\). The new tetrahedra also give one further supporting level from \(t\) to \(w\) on this angular interval; future use must retain the two marked edges at \(w\).

## Normal coordinates and the actual surviving rows

In each tetrahedron use the components of the specified central disk in its vertex-edge data. Each component spans its own parameter vertex, edge, or complete face. Take respectively the normal triangle, quadrilateral, or opposite triangle cutting off that component. In particular two corners that point to \(t\) but whose connecting physical edge is outside \(D'^0\) give two separate triangles. Including every ambient edge with matching endpoint names can change the surface. The face maps of the central disk give the same cuts on both sides. Its two-sided regular neighbourhood has spherical frontier.

The fixed central triangle \(F^0\) contains the selected full edge \(\ell^0\). At this triangle the exterior bigon pairs the two old \(Zt\) edges in the crush. A usable support requires surviving tetrahedra on both sides. For the closed examples the checker follows both original true edge indices from surviving incidences and verifies equality in the same main sphere as the protected path. It also checks every old four-distinct-corner tetrahedron on either original \(Zt\). Each remains with its original corner numbers on the restored edge; previous equalities of their physical slot faces \(Ztu\) persist. The path has 18 edges and 19 distinct vertices, disjoint from the two endpoints of the restored edge.

| Original height | Old rear depth | Original tetrahedra | Main sphere after bypass and crush | Original tetrahedra surviving |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 160 | 246 | 154 |
| 2 | 5 | 220 | 306 | 214 |
| 3 | 20 | 380 | 466 | 374 |
| 5 | 50 | 700 | 786 | 694 |

Both original \(Zt\) degrees are seven in these examples, and the private disk has nine triangles. The computation checks every component of the crushed output is a sphere. It tracks the marked arc and all the listed rows in the large component. The return map of [the checker](verify_released_disk_marked_bypass.py) sends each unchanged original tetrahedron index to its surviving index with the same corners. Applying this move in a long history still requires the actual exit degree and access to the deeper support needed by its next exchange.

## Keeping the deeper \(\boldsymbol{tw}\) edge

There is a second exit with the same degree dependence. Take the chambers encountered when walking from \(q_-\) to \(q_+\) around \(e\) outside \(F^0\). Cone each chamber to a fresh interior point and stellarly subdivide the crossed faces. The successive chamber and face centres form a private dual path. No original edge is subdivided. The central \(F^0\) still gives the true \(Zt\) identification. This route can subdivide the slot triangles through \(e\); their untouched tetrahedra must be tested separately. It is available as the optional \(\texttt{rear_pillow=False}\) setting.

In the [sparse height-two access](verify_sparse_rear_hub_reset.py) at rim length 24 and remote slot 12, the rear-side pillow can split the auxiliary \(tw\) edge in its deeper flank. For *both* angular-sector exits the actual \(t'w\) after the crush is unique, degree six and collapsible. Its legal contraction preserves the entire protected path with 47 or 43 distinct vertices according to the exit, and gives main spheres of 515 or 501 tetrahedra. The marked path avoids both endpoints of this further contraction. These checks distinguish the local registered bypass from the separate question of which physical \(Zw\) occurrences and slot sheets can supply the next request.
