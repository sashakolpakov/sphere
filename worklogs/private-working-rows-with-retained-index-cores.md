# Private working row vertices with retained original indices

Use the sphere produced by
[common-priority row pruning](pruning-a-sparse-incidence-join-by-random-row-priority.md).
The sentinel column edge I0=u0u1 retains the entire original row
cycle. One can replace every original row's working vertex r by a
private fresh vertex w_r, retain a marked degree-two edge r--w_r,
and transfer every prescribed incidence r--u to an actual w_r--u
incidence, at a total surcharge of exactly 6g tetrahedra. The original
index block on I0 and the column vertex names stay fixed. This supplies
separate working names and a direct index readout. It supplies no
free merger of different working rows or bound for later routing.

## The whole complementary link disk

For an original row r not yet cloned, exactly two tetrahedra over I0
contain r. They are the original cells with row edges (r-1,r) and
(r,r+1). In lk(r) their triangles form a disk whose boundary has
the four distinct vertices

    r-1, u0, r+1, u1.

These are actual radial directions of the retained index block.
Since lk(r) is a sphere, the closure R_r of the complementary region
is a disk with that same boundary. Its interior may contain all the
complicated earlier caps and repeated ambient vertex names. Its
boundary length is still four. Earlier row clones leave the index
tetrahedra and their internal face pairing unchanged, so the statement
continues to hold at every step.

Treat the other r-corner tetrahedra as the parameter cone r*R_r.
Retain its full base-face maps, including any base identifications in
the ambient sphere. Apply the
[retained-core cone replacement](private-poles-from-double-fans.md#several-interior-records-can-move-in-one-constant-cost-clone)
to a fresh w_r: use w_r*R_r and a four-cell collar on the boundary,
insert the two-cell parallel core pocket, then make the portal flip
on the original four-cell collar axis. The relative boundary is
unchanged. The resulting literal w_r*R_r and its separate degree-two
r--w_r recording edge cost six additional tetrahedra. The portal
diagonal may be chosen between u0 and u1; it is a new physical edge
and does not replace the protected original I0.

The parameter formulation matters. A base triangle or a base edge
may have further ambient identifications. Those old maps are retained
after the relative replacement. One must not infer a different
physical edge merely from the equality of its endpoint names.

## Persistence of the marks

For each selected row-column pair choose a tetrahedron corner
occurrence of r--u outside the protected I0 cells. Such an occurrence
exists even for u0 or u1: the pruning keeps r on both column edges
incident to a marked column vertex. That old tetrahedron becomes the
corresponding w_r-cone tetrahedron, transporting the marked edge
literally to w_r--u. Different selected pairs still have different
endpoint pairs. Parallel unmarked physical edges with the same
endpoint names are harmless; uniqueness by names is not assumed.

When a later original row s is cloned, neither endpoint of w_r--u
or r--w_r is s. Any occurrence of these edges in its cone support
is on the old base R_s, so that physical edge is preserved. An old
degree-two index core has at most its two pocket tetrahedra touched;
their s corners move to w_s, leaving the core and its two sectors.
The four boundary labels of R_s are original index labels, so none
equals an earlier fresh w_r. Its new collar, pocket and portal flip
cannot add sectors to an earlier index core. Consequently all earlier
degree-two cores retain their degree and their private working end.

After all g steps, mark the original indexed row cycle, the column
cycle, the g index cores and the chosen working incidences with a
finite palette. From row r the marked core identifies w_r; its marked
incidences then recover the corresponding columns. These annotations
cost at most exponentially in the final number of cells. In particular
no external row-to-working-vertex permutation is supplied.

## Review and occurrence check

The inverse agent independently audited the complementary disks,
the retained-core application and persistence under later clones.
The [native checker](verify_private_row_copies.py) starts with an
actual pruned join, clones all eleven original row vertices, and
checks every original selected tetrahedron corner through every step.
All eighteen marked working incidences remain distinct, all eleven
index cores have exactly two sectors, the original index cells keep
their labels, and every intermediate result is S3. The size changes
from 102 to 168, exactly six cells per row. These checks certify this
enrichment and do not supply the missing asymptotic shortening.
