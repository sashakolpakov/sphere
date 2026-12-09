# What the helper triangle determines, and the junction data still missing

The path-stack helper gives a material concatenation disk and a local
layer order. Counts, degree-two identity vertices and separate wall-disk
noncrossing do not yet supply a canonical low-description global carrier.
This does not rule out a carrier with longitudinal levels or more sheets;
the assignments to those levels would need to be recovered or priced.

## The actual helper disk

For P*(a,v,c), the three helpers are E*av, E*vc and E*ac. Their union
is E*boundary(Delta), with Delta's sides av,vc,ac. For an interior
point z of E, z*boundary(Delta) is an actual disk joining the old
two-edge boundary path to the shortcut. Ordered z values give parallel
disk interiors. Around ac the red link is P closed by E, so P-page
order matches the reverse E-layer order. That one correspondence has
no arbitrary permutation.

On ONE such disk with specified ordered side ports, normal arc counts
determine the three corner families and their monotone matching. For
parallel copies this remains true if the assignment of traffic to
the individual layers is known. Aggregating the layers does not, in
general, retain that assignment.

## A parameter book test with precise port order

Let a blue interval carry two unprotected degree-two identity stations
at longitudinal levels t_1<t_2. Around it take four wall-page germs in
cyclic order P_1,P_2,P_3,P_4. Each page has one identity arc ending at
one of these two stations, with its other endpoint at a fixed distinct
port outside the compressed interval. A page has only one arc, so
its own arc family is noncrossing.

One assignment pairs pages (1,2) at t_1 and (3,4) at t_2. Another
pairs (1,3) at t_1 and (2,4) at t_2. Every page has the same endpoint
multiplicity in both cases, and both identity graphs are unions of
embedded paths in the three-dimensional book. After the two levels
are forgotten, the four meridian-disk boundary ports occur in the
specified cyclic order 1,2,3,4. The second matching is crossing on
that disk; it is not determined by its one-endpoint-per-page counts.

An annulus retaining separate longitudinal levels might carry the
same connections without crossings. This observation is not a proof
that such a carrier is impossible. It says that the level assignments
cannot simply be discarded and recovered from the aggregate counts.

This parameter test is not, by itself, a native-source counterexample.
The source's common working-node word is an additional restriction.

## The actual common-order restriction still permits interleaving

Each original blue cohort edge belongs to one working-node word W_v.
Shortcuts retain physical-word expansions within that word. For an
edge from v to its child w, the child rung list is the subsequence
of W_v consisting of the bins in C_w. Thus the two wall sides have
the SAME global bin-processing order, with no independent permutation.

Nevertheless take a node v with one parent and two children L,R.
Let four higher bins, in processing order b_1,b_2,b_3,b_4, occur in
exactly one of those children, with membership L,R,L,R. At v each
of these bins has precisely two incident identity directions: its
parent and its chosen child. It has no source of its own at v.
The child lists are (b_1,b_3) and (b_2,b_4), both monotone subsequences
of the single parent word. Every wall rung family remains monotone.

This is consistent with recursive minimum extraction: put the chosen
labels in the two surviving intervals on either side of v's own
smaller-label site. The common processing order does not require all
labels of one child to form a contiguous block. Equal multiplicities
can be supplied elsewhere if a balanced ambient word is required.

For a proposed SINGLE planar switch, place its incoming parent ports
in order p_1,p_2,p_3,p_4 on one boundary interval. Put its two child
port blocks on two other boundary intervals, reversing each interval
orientation as required for monotone wall matching. Noncrossing arcs
from the parent interval to the two contiguous exit intervals divide
the parent list into contiguous blocks. The allocation L,R,L,R fails
that requirement, although the incoming load is four and both exit
loads are two. Those three totals do not distinguish it from L,L,R,R.

This proves failure of a contiguous-block inference from the actual
common-order hypothesis. It does NOT yet prove that a specified native
closed stack erases precisely this whole four-station block. That
requires checking its full physical star, helper incidences and fixed
ports. Nor does it preclude a larger recovered surface with the levels
or the shuffle explicitly represented.

## What a sufficient compressed carrier must retain

One candidate is an ordered interval carrier with weights at actual
sector/port incidences, rather than one scalar per blue edge. A constant
number of weights per final tetrahedron would be affordable. Path
helper triangles have a material input/output tag and form an acyclic
concatenation history. But later exchanges remove old page sectors;
their interval assignments must be recovered through the remaining
helper directions. Helper-free closed stacks need an additional rule.

If an O(N)-cell carrier with specified noncrossing local switches is
actually recovered, O(N) coordinates of total weight W cost

    O(N [1+log(1+W/N)]) bits.

At N=O(m log log(g+4)) and W=m(log(g+4))^O(1), this would be
O(m (log log(g+4))^2), which is subentropy relative to m log g.
A bounded-variation code is another possibility if its integration
forest and root values are material. Neither estimate supplies the
carrier, the level assignment, or the weight bound.

The required next invariant is therefore an actual ordered-port
continuation through path AND closed stacks, or a subentropy code
for their remaining junction shuffles. Arbitrary three-dimensional
arc counts are not being treated as surface normal coordinates.
