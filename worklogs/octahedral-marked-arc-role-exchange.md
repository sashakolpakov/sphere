# Moving a marked arc from a subdivided spoke to its link

There is a boundary-fixed marked-ball replacement with four input and eight output tetrahedra. It can move a reference arc incident to a subdivision of a short spoke onto a fine path in the link of the restored spoke. This statement supplies a local template, not its placement in the complete working chart.

Let U,z,B and l,g,r be six distinct vertices. Take the join of the two paths U--z--B and l--g--r. This is a ball with tetrahedra

    Uzlg, Uzgr, zBlg, zBgr.

Protect the interior edge zg, considered as a properly embedded arc with boundary endpoints z,g. Its triangular spanning disk zlg has the other boundary arc z--l--g on the boundary sphere.

The same boundary sphere has the diagonal-UB filling

    UBzl, UBlg, UBgr, UBrz.

Subdivide the interior face UBl at p. The resulting eight tetrahedra are

    pUBz, pBlz, plUz, pUBg, pBlg, plUg, UBgr, UBrz.

All eight boundary triangles are unchanged. Replace zg by z--p--g. The triangles zlp and plg form a spanning disk with the same boundary arc z--l--g. Both protected arcs are boundary-parallel against that specified boundary arc; the elementary disk isotopies in the ball give a homeomorphism relative to its boundary carrying one arc to the other. Thus this is a relative replacement of a ball with one marked arc, not merely two unmarked fillings of its boundary sphere. All exterior incidence at z and g stays fixed.

The link of the restored interior edge UB is now the actual cycle

    z--p--g--r--z.

In particular the new protected path is a subpath of that link and has not subdivided UB. If a later native chart retains this fine subpath and never uses its interior as a selected coarse boundary, it retains the connector without recurring subdivisions of a long spoke.

The template needs an actual embedded octahedral ball. Matching labels or the presence of some of its tetrahedra does not suffice; extra identifications or an incomplete edge star can invalidate the replacement. In the full four-quadrant chart the other quadrants must also be transported to the new fine path. Additional padding along the boundary edge zr changes the boundary triangulation and must be supplied compatibly by the surrounding chart. Neither requirement is established by this lemma. It also makes no claim for an arbitrary multiple-strand tangle.

Root checked the two exact face tables in Regina on 8 December 2026: both are valid balls, their eight labelled boundary triangles agree, and the new UB link has exactly the four edges displayed above. The marked-arc assertion follows from the displayed spanning disks rather than from recognition alone.
