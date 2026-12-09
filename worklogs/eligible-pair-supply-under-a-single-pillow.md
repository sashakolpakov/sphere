# Exact eligible-pair supply under a fresh-edge pillow

Fix a set D of data vertices in a triangulated sphere with four distinct
true corners in every tetrahedron. For a physical edge e, let Q_e be the
SET of data names opposite e in its incident triangle occurrences. A pair
of distinct data vertices is eligible if it is absent from the true
1-skeleton but lies in some Q_e. Physical carriers may have data endpoints.

Insert a two-tetrahedron pillow at an edge uv between the actual faces
uvx and uvy, where x,y are an eligible pair and u,v,x,y are distinct.
This creates exactly the fresh true adjacency xy and preserves all old
true adjacencies. The following is an exact update, including when a name
has several occurrences on an edge circle.

## Central loss and transverse gain

The two uv daughters have name sets Q_1,Q_2 read from the two closed
cyclic arcs between the selected x,y occurrences. Their union is the old
Q_uv. Put

    A = Q_1 minus Q_2,   B = Q_2 minus Q_1.

The only pairs losing their witness at uv are A times B. A name occurring
on both arcs is not in either set, even if its selected occurrences were
far apart. A pair survives globally whenever another physical carrier
still witnesses it.

The four selected transverse physical edges remain unchanged. Their
name sets receive these insertions:

    Q_ux and Q_vx gain y;
    Q_uy and Q_vy gain x.

Each gain is a set insertion, so it does nothing if that name was already
present on that particular carrier. No other old carrier changes its
opposite-name set. The new xy edge has opposite names u,v. If both are
data, their pair was already an edge, namely the old carrier uv. It
therefore creates no eligible pair by itself.

For an exact implementation maintain witness multiplicities c_ab. The
central contribution changes by +1 on pairs both of whose names lie in
Q_1 intersect Q_2, by -1 on A times B, and by zero otherwise. Each new
transverse name contributes its pairs with that carrier's old name set.
Finally remove xy from eligibility because it is now an actual edge.

Equivalently, let L be the old eligible pairs in A times B whose old
witness multiplicity was one. Let G be the absent pairs supplied by the
four transverse insertions. Then

    E_new = ((E_old minus {xy}) minus L) union G.

The formula permits a transverse gain to restore a lost central pair.
In particular

    |E_new| >= |E_old| - 1 - |A||B| + |G minus E_old|.

This supplies an actual state invariant to test in a branching
construction. Merely keeping a large carrier along one chosen schedule
does not establish a large branching family: many available choices may
leave the proposed good-state class. A counting induction needs many
eligible choices that each preserve its proved state condition.

## Data-neighbour interpretation and a causal continuation

Every data name z on ux or vx was already adjacent to x. Consequently
all newly eligible pairs have one of the forms

    yz with z in the old data-neighbourhood of x;
    xz with z in the old data-neighbourhood of y.

There are at most deg_D(x)+deg_D(y) such pairs. This bound counts distinct
pairs, not the number of physical witnesses created for them. It does
not bound the stock of old eligible pairs.

A direct positive consequence is a local causal extension. The newly
created xy edge belongs to the faces uxy and vxy. If a third data name z
has an old lookup on the SAME physical ux edge and yz is still absent,
that edge can immediately write yz for two more tetrahedra. Its four
corners include the preceding fresh edge xy. The analogous choices use
vx, uy, or vy. The physical compatibility in this statement is essential;
the graph condition alone does not give it.

Thus a rotating-endpoint causal chain has data-level transitions

    (x,y) -> (y,z),  z in N_D(x) minus N_D(y),

when the corresponding transverse lookup exists. The new carrier
insertions above describe exactly which continuations are supplied.
This gives a concrete route to test beyond independent noncrossing
reads: the next data edge can use a side of the preceding event while
its new lookup is deposited on the next transverse shelf.

The immediately preceding fresh core cannot itself be the next central
carrier: its degree-two circle has only u,v, and uv is already an edge.
Consequently a fresh-edge causal extension really must use a transverse
side and share a data endpoint with the previous output. If parallel
cores are allowed but a new true triangle type is required, reversing
on that untouched degree-two core still fails: its output triangle
types uvx and uvy were the selected old faces of the previous event.

There is a distinction from writes whose outputs all share one fixed
anchor a. In that restricted case a continuation from ax to az must
use the preexisting target edge xz, since the other five edges of its
tetrahedral quartet already exist. No write of this form creates a new
edge among targets. Such a chain therefore follows a path without
repeated targets in the preexisting target graph. For one full chain on
q targets in a fixed catalogue with e edges, its number of oriented
Hamiltonian paths is at most q times the product of max(1,deg(v)), hence
at most q(1+2e/q)^q. Its logarithm is O(q+e), the scale of the catalogue
and chain inventory. This single-chain comparison does not cover an
amortized method for independently registering many new anchors, nor
rotating-endpoint chains, whose writes grow the target graph.

No all-size branching supply has been established here. The exact
update and the causal continuation are the proved statements.

## A static inventory for triangle-fresh continuations

The following also applies when parallel core edges are allowed and an
event is recorded by a previously absent true triangle type. In an
N-tetrahedron state, call a physical edge high if its tetrahedron degree
is at least D. There are at most 6N/D high edges.

At each true vertex take the induced subgraph of its sphere link on
directions belonging to high physical edges, and forget parallel edges.
It is a simple planar graph, hence has at most three times its number
of vertices in edges. A pair of these physical directions fixes one
true triangle type. Summing over vertex links, the number of true
triangle types with an occurrence containing two high edges is at most

    6 times the number of high edges <= 36N/D.

This counts true triangle types, not their repeated occurrences. It is
a statement about a single state, not a lifetime bound.

After a pillow on uv, each new triangle uxy or vxy contains the fresh
degree-two xy core and two old transverse edges. Each such transverse
edge has gained exactly two tetrahedron incidences. Consequently, if
the old central edge has degree at least D and a new triangle permits
a next carrier of degree at least D+2, one of the two selected old
faces contained two degree-at-least-D edges. A persistent high-choice
causal construction must account for those actual high-edge junctions
and how they are replenished. The static planar inventory alone does
not give a bound on the whole history.
