# Fractional destabilization with arbitrarily long opposite meridians

Let a native four-colour sphere diagram have N flags, k alpha meridians
whose co-cores cut their handlebody into the usual two balls joined by
all k edges, and any number of beta vertex balls. Assume its mixed
regions are disks. Let u count alpha curves of length two or four (flags
on both shores), and t=min(u,k-1). For k>=2 there is an actual same-sphere
destabilization of at least ceil(t/7) handles with an O(N)-cell decorated
meridian diagram and exp(O(N)) relative inverse ambiguity. The number
of inputs at these parameters is at most C^N (k-1-ceil(t/7))!.
Individual beta widths are unrestricted.

## Matched native disks and returning arcs

Choose any t of these short alphas. Their signed beta-edge chains are
independent over F2: extend this proper subset to a complete alpha system
and use the sphere intersection pairing. The cycle space of a beta
spine with several vertex balls still embeds in its edge-coordinate
space. A nonsingular minor therefore matches these t columns injectively
to distinct beta names at odd actual incidences.

On the matched columns draw i→j for i different from j if alpha i
meets the beta assigned to j. Each i has at most three outgoing arrows
because its length is at most four and it meets its own assigned name.
Every induced undirected subgraph has at most three edges per vertex
on average counted without duplication of directed edges, i.e. e<=3v.
The graph is 6-degenerate and 7-colourable. Select a largest colour
class, of size r>=ceil(t/7). Its alpha curves miss one another's
assigned beta names, even if they all meet the same unassigned long
beta curve.

Multiplicity one supplies the assigned native co-core. At odd
multiplicity three, the length-four alpha has just three slots on its
assigned row B and one on a different row. Consecutive visits to B
have opposite native signs. Take a consecutive B,B pair and its
intervening alpha arc, which avoids all old beta disks and returns to
the same foot of B. Cut the beta handlebody along its complete native
disk family. In the vertex-ball sphere this arc ends twice on the same
disk spot. Join the arc to either of the complementary portions of that
spot boundary and push the resulting simple circle off the old spot.
It bounds a disk in the ball, with interior pushed off all spots before
regluing. The two choices retain complementary subarcs of B. The
remaining third B intersection is on exactly one of them. Smoothing
along the returning arc on its side avoids its two endpoints; a close
parallel of that alpha arc has no other alpha intersections. The chosen
new disk thus meets this alpha once, misses all old betas, and meets any
other alpha only on the retained subarc of B. Its boundary is essential
by its one intersection.

These wave carriers are disjoint. Their assigned B circles are distinct,
the wave interiors avoid all old beta curves, and their alphas are
disjoint. The selected other alphas miss B by the conflict rule.
Hence the new and original singleton dual boundaries, after slight
parallel pushes where needed, form a geometric identity intersection
matrix against the selected alphas. Make disks disjoint relative to the
old disks by ordinary innermost-disk surgery. The identity matrix gives
independent disk classes so the complement of just the selected disks
is connected. Cutting along ALL old and new disks gives balls. A dual
spanning tree avoiding the selected disk edges now extends the selected
disks to a complete system using old beta disks. On the alpha side omit
any one unselected alpha to get a complete system.

## Capped diagram, price, and full native inverse

Each chosen alpha and its dual disk boundary have a once-punctured torus
neighbourhood. These neighbourhoods are pairwise disjoint by the
geometric identity matrix. Excise all the tori and replace each by
a cap disk. This is cancellation of a pair of opposing handles meeting
once and leaves the represented S^3 unchanged. Retain both full drawn
families, including every old beta omitted when extending the new blue
basis. For these relative drawings use the [cap-disk construction for
parallel waves](parallel-waves-for-three-plus-three-returns.md). A thin
pivot torus contains transverse segments through either of its two cores.
Across the new disk continue the parallel strands of each type in order;
opposite strands meet at most once. Equivalently slide the surviving
meridians off the cancelling pair before its deletion. The retained
complete-system meridians thus give an actual diagram on the smaller
surface, and the other retained tracks are supplementary information.

At a pivot with assigned beta B there are at most four outside blue
strands (the old betas meet its alpha at most four times). There are
at most deg(B)+O(1) other red strands since the new blue core follows a
single B subarc and a parallel of its own alpha, or is a singleton
native co-core. This bounds the grid, cap ports and new trace segments
there by O(1+deg(B)). Distinct assigned B give sum deg(B)<=N, even
if some pivots use very long B. All unchanged traces and all added
grids therefore have O(N) total complexity. Mark cap boundaries,
complete meridian families, old trace types and continuations. Complete
the embedded drawing to a cellular map with O(N) edges, using additional
proper cuts in its complementary surfaces. Their total boundary length
and total genus are O(N).

For each marked cap restore the original punctured-torus patch with
its one crossing of the two cores and its red and blue transverse
segments. A rooted fixed genus-one map with O(1+number of ports) cells
has exponentially many codes in this quantity. Each boundary's
attachment is its known cyclic port order with one origin and direction.
These together cost O(N) bits; the patches are supplied in the canonical
order of the marked caps. Restore old tracks through the patches,
including supplementary curves. At each old intersection and along each
curve they recover the four old colour matchings with at most one
alternating phase per curve. This gives the claimed relative fibre.

Finally cut the decorated result along the marked complete surviving
alpha system on the genus g'=k-1-r surface. The result is a sphere
with marked spot disks after capping the cuts. The decorated planar
map costs O(N) bits; pairing the 2g' spot boundaries costs at most
(2g'-1)!!<=2^g' g'!, with all cyclic starts/directions costing O(N)
because the total number of boundary ports is O(N). The polynomial
choices of r and input parameters are absorbed in C^N. This is an
original-resolution one-step bound. The output is a decorated meridian
diagram. A new two-colour bounded-return chart and a summable hierarchy
of inverse costs have not been obtained by this argument.

## Independent review

Root independently checked the stated one-step theorem. The sphere
intersection pairing gives independence of every proper chosen alpha
subset in the beta spine's mod-two edge coordinates. A nonzero minor
gives the required injection even when beta widths are unbounded.
The conflict graph bound holds in every induced subgraph, so the
7-colouring argument really yields the stated packing.

For the triple occurrence, an adjacent B,B pair returns to one actual
cut-disk foot. Disk surgery along that arc gives two complementary
boundary choices, exactly one containing the third intersection. The
one-intersection boundary is essential; no inference from an algebraic
primitive word alone is needed. The selected wave carriers miss one
another's assigned disks and alpha curves. Their disjoint boundaries
can be realised by disjoint disks while retaining the old disks.
Their identity intersection matrix proves connected complement and
allows completion using old disks by the dual spanning-tree argument.

The punctured-torus neighbourhoods therefore give genuine simultaneous
destabilizations. Each cap's old blue strands are bounded by the selected
alpha length, and its red strands by its own assigned beta width. The
assigned beta names are distinct, so the total cap-grid and trace cost
is O(N), without a bound on any individual degree. Keeping supplementary
old tracks is necessary for recovering the original native graph.
The marked genus-one patches and their cyclic cap boundaries cost only
exponentially; cutting the smaller-genus diagram along its complete
alpha system leaves a planar dictionary with the stated spot-pairing
factorial. Root has not inferred a bounded-return output class, a
summable iterated cost, or an exponential sphere-count theorem.
