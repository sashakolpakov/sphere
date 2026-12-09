# A factorial short normal-generation source with an exact planar test

There is a balanced family of (r-1)! presentations on 4r generators,
all trivial, in which every generator has at most three physical
occurrences and every relator has length at most four. Its geometric
members are characterized by planarity of an explicit Hamiltonian-path
graph. This gives actual linear-size sphere diagrams on an exponential
subfamily, but the whole factorial source does not pass that geometric
test. The result isolates the registration left over after automatic
normal generation; it is not a bound on arbitrary sphere diagrams.

## The source and its exact normal generation

Let P=(0,1,...,r-1), and let sigma be any permutation fixing 0. Use
generators x_i,y_i,z_i,w_i, for i in Z/r. Take these relators:

    p_i = x_i y_i,
    q_i = y_i z_i,
    r_i = z_i w_i,                         all i;
    t_i = x_i y_i z_sigma(i) w_Psigma(i),   i != 0;
    y_0.

There are 4r relators. Their total length is 10r-3. The first three
families give x_i=z_i=y_i^{-1} and w_i=y_i. Each t_i then becomes
y_sigma(i)^{-1} y_Psigma(i). These are the edges of the P cycle with
the one edge 0 to 1 deleted, because sigma fixes 0. They form a tree
on the y names. Together with y_0 they kill every generator.

These eliminations are integral elementary operations, so the square
exponent matrix has determinant plus or minus one. Each x name occurs
at most twice, each y or z name at most three times, and each w name
at most twice, counting the final y_0 occurrence. Thus this is a sparse
nontriangular family with automatic full normal generation, not merely
an abelian rank test.

The four generator roles and the four relator roles are a finite
palette. The p,q,r chains identify the four names of each index. The
two final positions in the t words recover sigma and P on those
indices; the omitted t index is rooted by y_0. Since P is one cycle,
its rooted order names every index. Consequently distinct sigma give
distinct rooted finite-role presentation records, with no factorial
renaming loss.

## Its Whitehead graph is explicit

For a positive cyclic word, draw a turn from each letter's plus spot
to the next letter's minus spot. Before the final y_0 turn is added,
the graph has two components:

    A: x_i+, y_i-, z_i+, w_i-;
    B: x_i-, y_i+, z_i-, w_i+.

In A, the p,q,r turns give the path

    x_i+ -- y_i- -- z_i+ -- w_i-.

The t words double the x_i+--y_i- edge for i!=0, and add
z_j+--w_P(j)- for j!=0. The z,w part is the alternating cycle of
the identity and P matchings with one edge removed, hence a path.
The y,x paths are pendants on it. Thus A is a tree with some pendant
edges doubled. Every cyclic order at its trivalent vertices is
planar; a doubled pendant pair has a bivalent outer endpoint, so
its required reverse order at the two ends is automatic.

In B the p,q,r turns give

    x_i- -- y_i+ -- z_i- -- w_i+.

The remaining turns are

    y_i+ -- z_sigma(i)-,
    x_i- -- w_Psigma(i)+,                  i != 0.

Contract x_i---y_i+ to a vertex U_i and z_i---w_i+ to a vertex V_i.
The resulting graph has the three bipartite matching roles

    I: U_i--V_i,
    sigma: U_i--V_sigma(i),
    P sigma: U_i--V_Psigma(i),

with the sigma and P sigma edges at U_0 omitted. Call it K_sigma.
Recovering B from K_sigma only subdivides the P sigma edges twice
and adds two leaves where the omitted P sigma edge was cut. Thus
B is planar if and only if K_sigma is planar.

The sigma and P sigma edges in the full graph form one Hamiltonian
cycle. After deleting their two U_0 edges, they form a path through
all other vertices. The I edge at U_0 connects that last vertex back
to the graph. Hence B and K_sigma are connected. Finally, the y_0
turn connects the A and B components by a bridge.

## Planarity is sufficient as well as necessary here

Suppose K_sigma is planar. Take any plane embedding of B, attach the
final bridge at y_0+, and prescribe at every opposite spot in A the
reverse circular order of its mate in B. Such orders can all be
realized in A: its simple support is a tree, and its only parallel
bundles are the doubled pendant edges just described. Attach A in
the face at the chosen B bridge corner.

This gives one connected plane spotted chart. Its prescribed
orientation-reversing spot identifications make exactly the p,q,r,t
and y_0 curves: occurrence matching was part of the construction.
The result is an oriented genus-4r Heegaard surface with 4r disjoint
blue curves. Their integral intersection matrix is unimodular, so
their classes are independent. The cut surface is connected: the
boundary of a proper union of cut components would give a nonzero
mod-two dependency. Euler characteristic then makes the cut surface
a sphere. The curves therefore bound a complete disk system for the
second handlebody.

The closed manifold has the trivial presentation above and is S^3.
The planar chart, spot annuli and cut-open balls have total size
O(r), so they give an actual triangulated sphere diagram at linear
cost. Conversely any literal geometric realization of these words
has a planar Whitehead graph and therefore planar K_sigma.

Thus, for this family,

    literal geometric sphere diagram  <=>  K_sigma is planar.

Interchanging the two meridian systems gives ordinary belts with
at most four intersections. The geometric four-to-three splitting
can be applied if required, at linear cost. This does not weaken the
original planarity requirement: contracting the equality seams
recovers the original Whitehead graph as a minor.

## A positive count and its exact scope

Relabel the U vertices by sigma. The two non-identity matchings then
form the fixed cyclic order

    V_0, U'_0, V_1, U'_1, ..., V_(r-1), U'_(r-1).

The I edges give a perfect matching of its alternating V and U'
vertices. Choose any noncrossing matching containing the adjacent
pair V_0--U'_0. There are Catalan(r-1) choices. Every noncrossing
perfect matching on an alternating circle joins opposite parities:
the interval on either side of one matching chord has even size.
Thus each choice gives precisely one sigma fixing 0. Drawing this
matching on one side of the cyclic rim gives a planar full graph,
and hence a geometric sphere member of the family.

On the other hand only exp(O(r)) sigma can pass. Root and colour a
plane embedding of K_sigma, mark the two omitted edge ends, and
restore those edges combinatorially. The two non-identity matching
roles recover P on the V side, and the I edges identify the U and V
index names. The root then recovers the unique sigma. Connected
plane maps of O(r) edges, finite edge roles and a bounded number of
root flags have only exp(O(r)) codes. Parallel edges and the omitted
ends do not change this estimate. This is a count of this explicit
subclass, not of all geometric four-lane pairings.

The normal-generation step therefore has ample factorial entropy,
and the planar test retains a genuine exponential sphere family.
What is missing for the desired larger lower bound is a different
common planar chart that retains the relative permutation without
putting K_sigma itself in that chart, or a paid geometric operation
that changes this registration while retaining its inverse.

## Reverse Euler stabilization does not add an unseen pairing

In a fixed finite marked diagram with L material incidences, a
simultaneous inverse of the two-tube stabilization must choose
actual equality disks of that diagram. Each chosen disk meets two
daughter belts once and itself specifies the pair to merge. There
is no independent perfect matching of the daughter belts. Choosing
the disks, sides and finite local orientations gives at most
exp(O(L)) inverse records. The statement concerns the inverse of
the specified disjoint local stabilizations, not arbitrary disk
slides or a sequence of new stabilizations and destabilizations.

Likewise a fixed quartic dual has only three local transition
choices per chamber. Counting Euler decompositions, equality disks
or local four-lane decorations on one fixed registered source can
amplify its count exponentially, but supplies no factorial source
on its own. The unbounded-count question remains in the global
registration, even after the ordinary three-crossing normalization.

## Independent receipts audit

The all-size geometric and counting claims pass. The important local
point is that A admits every prescribed labelled rotation: each doubled
bundle ends at a bivalent leaf and its other endpoint has only one
further edge. The final y_0 bridge is attached at the undoubled index,
so it creates a trivalent tree vertex rather than a degree-four
alternation constraint. Thus the orders opposite those on B can all be
realized simultaneously. Literal occurrence pairings then give exactly
the intended disjoint curves; unimodularity and normal generation give
the complete cut system and S^3.

For the inverse, restore U_0--V_0 and U_0--V_1 in the two non-identity
matching roles. The roles and bounded root/end flags specify these
ends. Composing P sigma with sigma inverse on the V side recovers
rooted P; the I edges then name the U vertices and recover sigma.
The Catalan(r-1) count is exact for the stated noncrossing subset.

## A high-multiplicity variant: all permutations are geometric

Replace every t_i in the construction by

    t_i = x_i y_i z_sigma(i) w_0,  i != 0.

Keep p,q,r and y_0 unchanged. After their elimination, the t relations
are y_sigma(i)^{-1} y_0. Thus the group is again trivial for every
sigma fixing 0, with the same balance and total length 10r-3. Only
w_0 acquires large degree, namely r. Its occurrence splitting costs
O(r) and reduces all ordinary belts to degree at most three.

This time every sigma is literally geometric. The A component has
the star edges z_j+--w_0- for j!=0, in place of the P-path edges.
Its simple support is still a tree, with the same doubled pendants.
In B, contracting the same p and r edges leaves the I and sigma
matchings on the nonzero indices, together with a common hub V_0
joined to every U_i, i!=0. Each cycle of sigma gives an even rim
with hub spokes at alternate vertices. This is a wheel with some
rim edges subdivided; it is planar. The different wheels share only
the hub, so their one-point union is planar. The index-zero path
and the omitted-transition leaves can be attached in an incident
face. The A tree can then be embedded with all mate rotations
opposite those of B. The same complete-disk and group proof gives
S^3 in O(r) cells.

The inverse changes decisively. In this star variant the p,q,r
chains recover the index blocks and y_0 roots block 0, but there is
no second full cycle P naming the remaining blocks. Renaming those
blocks by any tau fixing 0 sends sigma to tau sigma tau^{-1}.
Conversely the finite-role relators recover exactly this permutation
up to that conjugacy. Hence the unlabelled algebraic records are
classified by partitions of r-1, not by (r-1)! distinct orders.

Keeping the actual adapted plane charts does not restore the old
names for free. A rooted finite-role plane B chart reconstructs its
p,q,r blocks and sigma cycles, and then reconstructs A and its
opposite rotations. Such charts have only exp(O(r)) types. The hub
can retain the cyclic placement and orientation of its wheel blocks,
but no independent former numerical order is present.

If a separate reference rotation of the A-star is fixed in advance,
the corresponding B hub order is fixed as well. The rim blocks must
then be noncrossing in that order, with their spoke orders matching
their own cyclic rims up to reversal. Thus the earlier planar-order
obligation returns. The all-permutation construction is a genuine
positive sphere construction at linear cost; it also identifies
exactly why its unlabelled image is not factorial.
