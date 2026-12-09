# The no-owner source ladder has an exact forward zipper

Keep the singleton packet's archive T private, use distinct private
archives for the other packets, and make no archive owner merger. For a
two-edge guarded packet, its source s belongs to no surviving interval
and is not a working-wall guard. The two active birth cells are the
left/right copies of A U_0 T s. Their A U_0 s faces are paired. Their
A T s faces use two distinct physical A-T directions, one per retired
coarse packet edge. The two retired cells A V T s are fixed.

Clone the same physical A-U direction c times and pool old working
tips into bins R_1,...,R_c. The two source histories have the same
actual cohort word, since both initial cells use that one radial.
The source core T-s has the two copies of every deposited sector,
the two current A U T s cells, and the two fixed A V T s cells.
Its degree is 2c+4.

The oldest source leg R_1-s has just the two first deposited cells.
Their two opposite edges are the left/right T-R_2 directions (or
T-U at the current end). These directions are physically distinct:
each was introduced from a different A-U-T face in the two private
A-T banks. No-owner pooling cannot identify them. Working-edge
contractions and cap deletions omit s; later cap cleanup can merge
cohort edges between bin tips, but these T-R_j bank directions have
the private archive T as an endpoint. Initial T-to-old-hub spokes
are separate from the fresh bank pair at the next station.

Consequently the degree-two R_1-s flattening is legal. It removes
the first two sectors and identifies their two opposite T-R_2
directions. This exposes R_2-s as the next degree-two source leg.
Inductively, flattening R_1-s through R_(c-1)-s removes exactly
2(c-1) cells and leaves the six-cell pocket

    A U T s, R_c U T s, A V T s  (left/right copies).

No true vertices are merged by these flattenings. In particular
the permanent bin names and source name remain distinct. The real
cohort edges R_j R_(j+1) survive: the opposite-edge identifications
are T-bank directions, not cohort edges. Every passive A-B source
cell and its face maps remains literal.

On the archive side, the flattened sectors splice the corresponding
left and right packet-guard banks over the entire removed cohort
prefix, preserving the actual blue word and its face maps. Thus the
prefix is removed physically, not merely omitted from its accounting.

The degree-two selected R_c-s can now be contracted, as confirmed
natively. Doing so directly can identify the private current U-s
direction with the real cohort tail R_c-U. The private-proxy version
in private-proxy-detaches-a-source-at-its-selected-bin.md first stars
U-s, so the selected contraction occurs in cells omitting U and
preserves that real tail. Its residual proxy cycle must still be paid.

The source-leg induction is checked in probe_proxy_source_detachment.py
before its proxy step, and in probe_late_source_fan_zipper.py. The
former has no owner mergers and is the scope used here. A later
generalization with archive/bin aliases needs a separate check of
the two opposite bank directions; it is not part of this statement.
