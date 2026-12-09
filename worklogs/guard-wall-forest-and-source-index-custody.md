# Guard wall edges form a forest, with a protected source-order criterion

Use the [two-edge retiring packets](two-edge-retiring-packets-with-guard-wall-tips.md)
and omit exports. A working-tree edge belonging to a visit interval
I_v has two disposable fine guard endpoints l_v,r_v. Consider the
graph on guard vertices with ONE edge l_v r_v per visited interval.
This graph is a forest.

## Forest proof

The first visited interval joins the two outer guards. At a later
visit, all newly retired guarded packets lie strictly inside its
current interval. No endpoint of an older visit interval lies in
that interior: older intervals are ancestors, or have disjoint
interiors separated by a positive-length retired packet.

Every newly created surviving interval consequently has either:

* one inherited outer endpoint and one previously unused interior
  guard, for the first and last surviving intervals; or
* two previously unused interior guards, for a middle interval.

The two guards of a retiring packet are different, so adjacent
survivors do not share a new endpoint. If a survivor is visited
later, its wall edge attaches at most one existing graph vertex.
If it is never visited, no edge is added. Adding these edges in
creation order therefore never creates a cycle. Inherited guards
can occur at many descendant endpoints, but each new incident edge
still brings a new guard. The count is at most the number of visits,
hence O(m).

This proves the forest claim for actual guard names, which have not
been identified in the no-export construction. Any selection of one
physical wall axis per visited interval realizes this same forest.
Choosing several parallel axes for the SAME interval would introduce
cycles; the assertion does not cover all pinched wall components.

## When a guard collapse preserves the source inverse

Suppose a chosen physical guard-to-guard axis and every tetrahedron
incident to it are disjoint from the poles A and B and from the
protected passive AB*I tetrahedra. Suppose a native edge collapse is
legal, and no protected source is one of its two endpoints.

The collapse identifies only guard names. Its radial identifications
involve the vertices in its edge link, which by hypothesis include
neither A nor B. Thus it identifies neither the distinct physical
A-guard directions nor the B-guard directions. It deletes no passive
tetrahedron, and opens no face pairing of the passive AB interval.
The original source stations remain distinct. The same literal
passive face cycle therefore recovers their original order, even
if some unmarked guards now have equal true names.

A protected source-to-bin spoke has two non-guard endpoints, so is
neither a selected edge nor one of the radial pairs identified by
this collapse. It remains the same physical edge. Thus an otherwise
legal collapse with these support conditions preserves the indexed
partition decoder.

The argument applies successively to a forest of such axes while
the support conditions persist. Repair subdivisions or more general
relative replacements require their own protected-chart check.

## What this enables, and what it does not

Back-cap red axes formed away from A and B are natural candidates
for the support criterion. The forest proof removes a true-endpoint
cycle problem for ONE such axis per original working edge. It does
not prove the native radial/flank acyclicity conditions, a cheap
repair budget, or that the selected axis carries all traffic in a
wall with several chronological components. Those are the remaining
geometric requirements. No guard is being contracted merely because
it is unmarked.

Root proved the interval-endpoint forest and the conditional physical
source-index custody statement.

## Independent word-agent audit

The guard forest statement uses both nonempty retirement and the
two distinct guards of each packet. For a newly created extreme
survivor, its new packet guard belongs only to that survivor's
subtree. No earlier visited interval inside that subtree exists,
and another survivor cannot use that same new guard. Thus this
endpoint is still unused in the wall graph when the survivor is
first visited, not merely when it is created. A middle survivor
has two such new endpoints. Chronological insertion therefore
attaches each new edge at at most one existing vertex, proving
the forest claim. Long chains reusing an inherited outer guard
do not change this argument. Selecting two physical axes for
one interval would instead create a parallel-edge cycle, exactly
as excluded in the statement.

For the conditional inverse, each face of a passive ABxy cell
contains A or B. A selected edge star containing neither pole
therefore cannot have a passive face as a boundary flank of its
flattening. The passive face maps remain literal, as do all
physical A-guard and B-guard directions. The only endpoint
identifications are among guards. A source-to-bin spoke has
neither selected endpoint, so it is neither the contracted edge
nor a radial edge in one of the identified pairs; an occurrence
as a boundary-cycle edge is retained. These facts verify the
stated decoder custody under the legal collapse and support
hypotheses. They do not verify legality, the repair budget, or
the persistence of the hypotheses after a different operation.
