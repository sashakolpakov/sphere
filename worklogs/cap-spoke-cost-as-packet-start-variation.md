# One charged spoke per cap, confined between consecutive right starts

This sharpens the audited [constant-cost cap wrapper](cap-band-conservation-and-the-upper-cycle-tail.md)
for the separated original-leaf family. It is a geometric cost bound
for the lower construction, not an enumeration upper bound.

At a construction node X write its chronological packets as
L_i,c_i,D_i, and set l_i=last(L_i), r_i=first(D_i). The cap triples
remain consecutive in the full word. Use the same compatible mergers
of cap-rank chains and intact original-leaf chunks as in that note.
At c_i retain under its old l_i occurrence every incoming child whose
targets are ALL greater than r_i. Peel the preceding prefix normally;
handle the at most one child straddling r_i separately.

## The sharper wrapper has the same material proof

The retained children form a suffix in the actual target order. The
only next ordinary query is r_i, whose path cannot enter this suffix.
The temporary old-owner occurrence is therefore one off-path child
of c_i at that query. One radial peel and one whole-owner merger
transfer the entire suffix to r_i, exactly as in the existing proof.
Nothing there required its targets to exceed max X: being strictly
above the next query was the operative condition. The source l_i,
intermediate c_i and recipient r_i still belong to distinct true
classes at the peel, by the same leaf-path/cap-chain forest. After
the query the logical full-successor state is restored. Thus all
later gate weights can still be read from the original full-successor
execution. The bounded selected, free and straddling fringe costs
O(1) per cap.

## The two incoming ranges are disjoint

For i>1, every paid target y arriving from the rank donor c_(i-1)
satisfies y<r_(i-1). Indeed r_(i-1) was that old cap's immediate next
query. It removed the old owner from every greater target's path;
the surviving near occurrence has only smaller targets and acquires
no new children. The target r_(i-1) itself is already spent.

Every paid target arriving from the time donor l_i instead satisfies
y>r_(i-1). A paid upper episode collected by l_i must occur after
c_(i-1): that cap has greater rank than l_i and would otherwise
block its collection. Between c_(i-1) and l_i, eligible upper pivots
inside X lie in the single increasing packet D_(i-1), whose first
entry is r_(i-1). Other possible upper pivots are outside X above
max X. Consequently the last upper pivot T for such a child obeys
T>=r_(i-1), and all its targets obey y>T. Earlier points in L_i and
outside points below X cannot be upper pivots at c_i. This is the
actual paid-population description, not a claim about all native
endpoint children.

If r_i>r_(i-1), all rank-donor targets lie below the next query.
They remain on its near bank and produce no paid right-spoke
residual. The only nonconstant spoke cost is the left prefix with
targets in

    r_(i-1) < y <= r_i.

If r_i<r_(i-1), every paid left child belongs to the retained
wrapper, and the left spoke has no nonconstant residual. Only the
rank-donor children that leave at r_i remain charged, with targets
in

    r_i < y < r_(i-1).

The possibly selected or straddling child is included in the O(1)
fringe, so no assertion that an intact mixed child is wholly inside
one displayed interval is needed. The r_i are distinct original
entries; equality does not arise.

At i=1 the rank donor is absent. There is no earlier internal upper
pivot in X before l_1, because the initial L_1 is increasing and
lies below c_1. Every paid left child therefore has a pivot above
max X and is in the retained wrapper. The first cap has only the
bounded fringe cost.

## The resulting target for the lower bound

Let v_i be the number of intact paid children on the sole remaining
spoke described above, after omitting the bounded fringe. With the
designated original-leaf gap term and its pre-split interval I(e),
the completed material construction obeys

    N <= C(n+Lambda)
         + 2 sum_designated-leaf-gaps w_(I(e))(e)
         + 2 sum_nodes X sum_caps i v_i.

This improves the earlier two-spoke internal-support bound: the
charged support crosses the interval between successive right starts,
and only one spoke can carry it. The same actual merger forest is
used; no cap-to-leaf identification has been added. This expression
still has raw child counts. A bound on their sum, or a justified
further compression with cost o(n log h), remains unproved. Ordinary
variation of the numbers r_i alone does not measure v_i, since
different surviving child intervals can carry different masses.

The crossings agent proposed the sharper threshold and the two
range inequalities. Root independently checked the collector window,
the previous-cap clipping, the first-cap case, the unchanged wrapper
geometry and the compatible merger classes. The existing native
wrapper replay certifies the local move used here; this refinement
is an all-size support argument, not an inference from a new census.
