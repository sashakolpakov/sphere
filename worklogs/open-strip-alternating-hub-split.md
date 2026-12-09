# A relative alternating split for an open working strip

Let I be an interval with q>=1 coarse edges, subsequently refined to arbitrary nonempty fine intervals. Let J_old=[A,W,B]. The input is the ball J_old*I. Its boundary consists of A*I, B*I and the two endpoint disks J_old*{l,r}. In particular W occurs on the boundary and must be retained at those endpoint frames.

Take fresh U,V and the path J_new=[A,U,V,B]. Let K be the pentagonal disk with boundary A-U-V-B-W-A, triangulated by WUA,WUV,WVB. Replace J_old*I by

    (J_new*I) union (K*{l,r}).

The boundary is exactly the old boundary, including W and its two endpoint frames. One proof of ballhood attaches K*l to J_new*I along the disk J_new*l, then attaches K*r along the disk (J_new*r) union K. The latter is two disks meeting along their common boundary arc J_new. Equivalently, the old and new pieces are the complementary balls in the boundary of the four-ball K*I. These arguments take place in parameter space; any old exterior face maps are restored unchanged afterward.

## Alternation and width-independent cost

First work on the coarse q-edge interval. On a class-zero edge xy make the same two-to-three replacement

    UVxy + VBxy  ->  UBxy + UBVx + UBVy,

leaving AUxy. On a class-one edge use the symmetric replacement at U, leaving VBxy. The classes alternate along the interval; no evenness condition on q is needed. Every fine edge to be restored now has exactly two incident tetrahedra, with link path A-U-B or A-V-B. Thus all prescribed common subdivisions add exactly two cells per inserted fine station on both the old and new sides.

The remaining physical UV edge has a link consisting of the alternating augmented coarse path from l to r, followed by the two edges r-W-l. Each coarse edge contributes its own actual A or B direction. The link therefore has 2q+2 edges, even though some true pole names repeat. Subdivide UV at a fresh archive vertex T. All coarse station occurrences meet T; unspent fine interior stations do not. W is also adjacent to T, but W is a separately marked endpoint-frame vertex.

The exact cell counts are

    input:             2 * (number of fine edges),
    output:            2 * (number of fine edges) + 4q + 8.

Indeed the preliminary coarse replacement has 3q+6 cells, the q flips add q, and the UV subdivision adds 2q+2, compared with 2q old cells. Optional skip-cap moves on coarse intervals have the same additional unit cost as in the [closed split](alternating-rim-hub-split.md), but endpoint closures are not needed for the present statement.

The two active sheets of an open five-cycle chart can be replaced separately using this lemma: their common outer B*I face maps are unchanged. The passive A,C chart lies outside these two supports. This supplies an open-strip split; joining and marking its spatial outputs still requires the separate merger and readout arguments. In particular it makes no assertion that independent closed registers exist on a shared passive trunk.

The [independent parameter verifier](verify_open_strip_hub_split.py) constructs the entire old and new balls, checks all boundary triangles and physical boundary edges, preserves the true old W and all boundary vertices, checks the archive incidences and verifies the exact cost for unequal widths. The support and boundary proof above hold for every width.
