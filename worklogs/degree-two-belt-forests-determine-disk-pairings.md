# Degree-two belt forests determine all but k disk pairings

Consider an actual genus-m Heegaard diagram with complete systems
alpha_1,...,alpha_m and beta_1,...,beta_m. Assume its signed exponent
matrix has odd determinant; determinant plus or minus one suffices.
The number of crossings below is geometric and unsigned, before any
free cancellation. Let k alpha curves have more than two crossings with
the beta system. Suppose the diagram, together with its required port
seats, rim paths and a distinguished extra bridge belt if present, has
a common finite-role chart of total size t.

Then the number of such decorated boundary diagrams up to isomorphism,
and hence the number of their recoverable ordered port registrations,
is at most

    exp(O(t)) (2k-1)!! = exp(O(t + k log(k+1))).                 (1)

For k=0 the double factorial is interpreted as one. The bridge may have
arbitrary degree; its traces must be included in t. This does not count
unrecorded triangulations inside either handlebody.

The degree-two incidence forest and geometric cancellations already
occur in [matching-covered-heegaard-count.md](../matching-covered-heegaard-count.md#recovering-all-degree-two-generators-from-a-diagram-with-three-crossings-per-generator).
The point here is a direct pairing decoder on the original planar cut
chart. It also handles singleton columns, needs no matching-covered
block hypothesis, and keeps the actual ordered-seat/rim decorations
without estimating their movement under destabilization.

## The small columns are a forest, not merely a sparse minor

Reduce the exponent matrix modulo two. Its m columns are independent,
so any subset is independent. A column with at most two geometric
crossings cannot have zero crossings, or two crossings with the same
beta curve: either case would give a zero column modulo two. Thus it
has exactly one crossing with one beta curve, or one crossing with each
of two distinct beta curves.

Make a graph F on the m beta curves and one additional vertex 0. A
one-crossing alpha curve gives an edge from 0 to its beta curve. A
two-crossing alpha curve gives an edge between its two beta curves.
The small-column submatrix is exactly the mod-two incidence matrix of
F with row 0 deleted. Its columns are independent if and only if F is
a forest: a cycle gives a column dependency, and a leaf deletes a unique
incident column in any nonempty forest. Parallel edges count as a cycle
of length two. There are m-k edges and m+1 vertices, so F has k+1
components. Exactly k components do not contain 0, including isolated
beta vertices.

Choose one beta root in each of those k components. Delete these k rows
from the small-column submatrix. The resulting (m-k)-square matrix is
nonsingular. In fact its integer determinant is plus or minus one:
root the remaining trees at the deleted vertices and at 0, and expand
successively on the column adjacent to an already removed root. Each
pivot is a genuine single geometric crossing, with coefficient plus or
minus one. This also supplies the requested triangular minor without
assuming a cancellation in an exponent sum is a geometric cancellation.

## Planar recording and propagation

Cut the Heegaard surface along every beta curve. Completeness gives one
sphere with 2m boundary circles, the two copies of each beta curve.
Cut the common chart at the same time. Its size remains O(t). Cap its
boundary circles by marked disks to obtain a connected planar map.

On each cut boundary circle mark one corner. For the two copies of a
beta curve choose corresponding corners. The actual gluing is then
the unique cyclic reversal matching those corners and the recorded
subdivision. These marks cost O(t) planar chart data in total; no
permutation of boundary circles has yet been recorded. A beta row is
nonzero, so every such circle has an alpha crossing and a corner can be
chosen there. Additional subdivisions cause no difficulty.

Give the traces of each small alpha curve the role ONE or TWO, according
to its geometric crossing count. These are finite colours, not individual
curve names. Give large alpha traces and the extra bridge distinct fixed
roles. Preserve their continuation at any crossings with auxiliary rim
or seat traces. The common chart already provides these continuations.

Mark the 2k boundary circles belonging to the k chosen beta roots.
Supply an arbitrary pairing ONLY of these marked circles. There are at
most (2k-1)!! choices. The marked circles themselves require no unbounded
labels: they are vertices or faces of the already rooted planar map.

All other beta pairings are forced by this rule:

* A ONE trace is one arc. Its endpoint circles must be the two copies of
  the same beta curve, so it supplies a pairing immediately.
* For a known beta pair, use its aligned corners to match corresponding
  crossing germs. If the germs have role TWO, follow the alpha arc from
  each germ to its other endpoint. Those two endpoint circles must be
  paired. They are the two copies of the other beta curve met by that
  same alpha curve.

The second rule does not require knowing which two cut arcs originally
had the same alpha name. That is precisely what the already registered
beta pairing determines. Once the other boundary pair is known, its
registration is fixed by its own marked corners. Incorrect proposed
codes may be rejected; on the original diagram the rule is unambiguous.

The ONE traces start the propagation in the component containing 0.
The k supplied pairs start it in all other components. Propagation along
the forest reaches every beta vertex. Hence the planar chart and those
k pairings recover the entire gluing, all alpha curves, and every
retained decoration. There is no further matching or permutation to
record. The order in which forced pairs are processed is irrelevant.

## Ordered seats and the unrestricted bridge

For the two-port-ball core, include all m+1 alpha belts, distinguishing
the bridge by a finite role. The other m belts are the complete alpha
system used in the matrix. Also include the two actual rim paths and
their entry/exit germs at the spots, with a root gap and orientation.
These are ordinary finite-role traces in the same common chart. Cutting
along beta retains them with only a constant increase of chart size.

After the beta pairings are restored, cut along all alpha belts. The
input core gives its two punctured port spheres. Cap each spot circle;
the marked entry and exit germs specify the rim continuation through
that spot. Thus both cyclic seat orders and the matching of opposite
seats through each alpha handle are recovered. No names for the seats
are necessary: the rooted rim orders number them. The bridge traces
are never used in the forest argument and may have unrestricted length;
their actual chart contribution is simply charged to t.

This step requires actual rim/seat charts with total size included in t.
It would be invalid to discard these curves and later declare their
order to be free. The [sparse free-tangle construction](free-permutation-tangles-with-three-crossings-per-strand.md)
does supply such simultaneous charts, including for its four-row
ternary extension.

## Counting and the threshold

Rooted planar maps with O(t) edges and a fixed palette have exp(O(t))
codes. One elementary encoding cuts a rooted spanning tree open, records
its plane-tree contour and then the noncrossing pairing of the remaining
edge ends; plane trees, endpoint placements and noncrossing pairings all
have exponential bounds. Marked cap corners and exceptional cap colours
are part of this finite-palette map. Multiply this count by the sole free
pairing factor (2k-1)!! to obtain (1).

Consequently k log(k+1)=O(t), in particular k=O(t/log(t+2)), allows only
exponentially many ordered registrations in this class. A family with
unbounded logarithmic count per chart cell must escape that threshold.
It need not have a positive fraction of high-degree belts. The argument
uses only mod-two nonsingularity and completeness of beta; no additional
nonabelian triviality is used. It therefore does not extend on its own
to the general degree-three class, where the small-column incidence
forest is no longer present.

## Reproducible check

Run `python worklogs/verify_degree_two_pair_propagation.py`. It checks
all 5,381 subsets of at most m small columns for m<=5 against binary
rank, including the dependent cyclic cases. For every forest it builds
randomly named rooted boundary circles with unrelated chart corners,
random crossing orientations and an arc involution. The decoder receives
no alpha names, beta names or forest edges, only those public charts,
finite roles and the exceptional pairs. It also tests larger random
forests through m=30. The successful run reports 5,770 unnamed-germ
pair decodings. This checks the combinatorial reconstruction; the
planarity and chart-count argument is the proof above, not an inference
from these fixtures.
