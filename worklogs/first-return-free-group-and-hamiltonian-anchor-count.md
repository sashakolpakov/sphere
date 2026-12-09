# Two planar return families leave a free group of known rank

Fix two first returns sigma_a,sigma_b on d moving slots in a
fixed fourth-matching fibre. Put Delta=sigma_b sigma_a^(-1),
k=c(Delta), and let u=sigma_a tau, v=sigma_b tau. The ribbon map
with vertices the cycles of u and v, opposite rotations on the
two parts and one edge per slot must be planar at every sphere
endpoint. Suppose it is planar with s nonempty components. Then

    <x_i | the cycle words of u and v> is free of rank h=k-s.

In the planar map the faces are indexed by the k cycles of v u^(-1).
Its dual cellulation has one vertex per face and one edge per slot.
Orient the dual edges consistently across the oriented bipartite
primal edges. The dual face relators are exactly the two families
of positive cycle words up to taking cyclic permutations and
inverting the whole boundary word at one part. Identifying all
dual vertices at one point gives the displayed presentation.
The disjoint union of s two-spheres with k vertices identified
at one point has fundamental group of rank k-s, by a spanning
forest in the dual graph. This also handles monogons and edges
incident to the same face. For a partial fibre the other variables
were killed first, so this is a quotient of the full presentation.

## Counting by rank

Partition the k named cycles of Delta according to the s map
components. For a given component containing b named cycles,
its rooted planar map shape has exponential cost in its number
of slots. The allocated cycles label its b faces in at most b!
ways; an initial occurrence on each face contributes at most its
cycle length, apart from a bounded orientation convention per face.
Across components the product of the lengths is at most 2^d.
A labelled map recovers u,v and hence tau. The total factorial
weight of the partitions is

    sum_P product_(B in P) |B|!
        = binom(k-1,s-1) k!/s!
        <= 2^(k-s) [k atop s].

For the identity, linearly order the elements of each block and then
order the blocks. This gives an ordered list of k elements with s-1
cuts, and ordering the blocks had s! choices. The inequality follows
from b <= 2^(b-1) and the unsigned Stirling cycle formula. Thus the
whole stratum has at most C^d [k atop k-h] choices, in particular
at most exp(O(d)) k^h. When one of the two anchor matchings equals
the other, k=d and every modification is planar for this pair,
giving exactly the Stirling number. The general fixed-anchor genus
counts in [the full four-colour analysis](../coloured-return-pairing-count.md)
already improve the global marginal bound in the homology-sphere case.

## Exact sphere count on a Hamiltonian bicoloured circuit

Normalize the connected planar anchor to (1,A,R), where R is a
single q-cycle. Planarity of the (1,R,D) residue is precisely

    c(D)+c(R^(-1)D)=q+1.

Here s=k=1, so these two families already kill the full group before
the third family is imposed. The return presentation and the
truncated-manifold criterion therefore give an actual three-sphere
for every such D and every permitted A. The permutations satisfying
the equality form the noncrossing partitions of the cyclic order:
the cycles give the blocks, listed in their inherited cyclic order.
One can see this by cutting the single face of the bipartite plane
tree with rotations D and (R^(-1)D)^(-1). Conversely the blocks of
a noncrossing partition give that tree with the specified cyclic
face order. Their count is Catalan(q)=binom(2q,q)/(q+1).

Thus the family contains exactly Catalan(q) numbered completions
giving spheres. At most 48q numberings, colours and shore choices
give the same uncoloured triangulation in this fixed connected
anchor. This gives an explicit exponential sphere family at 2q
tetrahedra. When h grows, the remaining return words must normally
generate the free group of rank h. Rank h and the number of planar
maps alone do not provide that estimate. [Sphere criterion](small-cycle-cosets-of-spherical-fourth-matchings.md)

Regina 7.4.1 recognition also checked every fourth matching for
every permitted third anchor matching at q<=5. All 5,411 labelled
tables agreed with the criterion, including the nonspherical
endpoints. This checks the normalization used in the proof.

## All third-family words use one fixed dictionary

Write w=sigma_c tau for the third return, Delta=v u^(-1),
gamma=u w^(-1), and p(i) for the Delta-cycle containing i.
Both Delta and gamma are fixed before choosing tau. Give the k
cycles free potential symbols Y_f. The directed edge per slot
from p(i) to p(u(i)) can also be written p(i) to p(v(i)), since
v(i)=Delta(u(i)). Along every u- or v-cycle these directed
edges concatenate cyclically. They are the oriented dual edges
of the preceding ribbon map, with the boundary of one family
of dual faces traversed in reverse.

Consequently x_i=Y_p(i)^(-1) Y_p(u(i)) solves both cycle families.
Conversely when the pair map is planar every flat edge labelling
has this form: choose a potential at one root in each dual
component, and integrate along dual paths. Each component is a
sphere before the identification of vertices, so the face
relations give path independence, for arbitrary coefficient
groups. With those root potentials set to one the other k-s
symbols freely present the two-family group.

For a w-cycle replace each x_i in its cyclic word by that edge
difference. Since u(i)=gamma(w(i)), cyclic rotation of the
expanded word groups the letters in w-cycle order as

    z_i = Y_p(gamma(i)) Y_p(i)^(-1).

Thus all slots carry known two-letter words independent of tau.
Only their cyclic grouping into the w-relations varies. In
particular the group B_w on all k unnormalized symbols with
these grouped relators is exactly

    B_w isomorphic to Q_tau * F_s,

where Q_tau is the full three-family return quotient. To see the
free factor, write Y_f=T_j P_f in component j with P_root=1.
This is an invertible change of free generators. Each original
edge word now uses P alone, and rotating each expanded relator
preserves its normal closure. The s independent T_j do not occur.

For full-slot sphere inputs the remaining group must therefore
be free of rank exactly s. This is also sufficient under the
connected planar anchor and planar pair hypotheses: if B_w is
abstractly F_s, its natural epimorphism to the displayed F_s
factor is injective by Hopficity of finitely generated free
groups. Hence Q_tau is trivial. For partial fibres Q_tau may still
be only a quotient of the original group.

In the full planar anchor the dictionary itself is a connected
Eulerian plane graph. Its oriented slot i goes from p(i) to
p(gamma(i)). Draw the fixed bipartite map with rotations Delta
and gamma, whose face cycles are those of Delta gamma. Its
planarity follows from the three fixed colour cycle counts.
Expand each gamma-vertex to a polygon in its rotation order
and contract each old incident spoke into its Delta-vertex.
The resulting polygon arcs give precisely the directed graph,
including loops and multiple edges. For arbitrary partial
first returns this additional planarity need not persist.

Over a field the abelianization is especially explicit. For each
w-cycle take the vector sum of the signed incidence columns of
its dictionary edges, in the k face coordinates. If these batch
sums have rank b, then the remaining quotient has first Betti
number k-s-b. Normal generation requires more than this rank
when the quotient could be a nontrivial perfect group.

Since gamma permutes the slots, the sum of all the batch incidence
vectors is zero. Full rank h=k-s thus requires at least h+1
nonempty w-cycles. A constructive sufficient condition is that
each w-cycle contains at most one slot with p(i) different from
p(u(i)). Every other slot is already trivial in the normalized
pair group. Each remaining edge difference is then individually
killed by its own w-cycle. These edges connect all the potentials
within each pair-map component, giving Q_tau=1. This certificate
does not yet count its solutions at high h.

## Counting certificates made of singleton third returns

There is an exponential bound when enough edge differences are
killed by actual singleton w-cycles. Choose a subset J of slots
with w(i)=i. On those slots u(i)=gamma(i). Form the forest test
using the fixed, named Delta-cycles as vertices, and one edge
p(i)--p(gamma(i)) for i in J. Suppose in each planar pair-map
component these chosen edges span its k_j named dual vertices.
Then the number of realizable modifications in this class is at
most C^d, even if J is chosen separately for each endpoint.

Indeed encode J by d bits, and compute its connected components
and a spanning forest from the fixed dictionary. The hypothesis
identifies exactly the sets of named Delta-cycles in each actual
pair-map component. In their canonical order, store the rooted
bipartite plane maps at total exponential cost. At each component
choose a starting dual face and align it with its least named
cycle. At each newly named face specify one cyclic phase to align
its Delta-ordered slots with its actual map corners. All these
phases together cost at most the product of face lengths in slots,
hence at most 2^d, with a bounded convention for orientation and
corner type. The phases may be supplied in traversal order. The
initial face choices per component also have exponential total
cost. From a named face, a forest edge specified by i can be
followed at the i-corner to the face p(u(i))=p(gamma(i)).
If a tree traversal uses the opposite direction, the head corner
at the known slot gamma(i)=u(i) identifies the previous edge in
the u-cycle, using the stored plane rotation. This names the other
face. Traversal labels all faces and their slots, recovering u
and tau. It includes isolated tree roots.

Thus using fixed tagged singleton relations to force an entire
spanning forest already spends the naming freedom that could
otherwise produce a factorial count. This bound does not assume
bounded face degrees. Longer w-cycles that become single edge
differences only after cancellations have no such fixed corner
registration from this argument.

## The associated rank drop and continuous equations

For a planar pair fix one root in each component. In the remaining
h potential coordinates, let B_j consist of the signed incidence
sums for the first j batches of the third permutation. Then
h-rank(B_j) is an integer potential. Adding one batch lowers it
by zero or one. For real vertex values, pairing a batch sum with
the values gives its total signed gradient, equivalently the
integral over real thresholds of its signed edge crossings. This
follows edge by edge from a-b being the integral of the difference
of their two superlevel indicators. This calculation uses the
fixed planar dictionary directly.

There is also an exact nonlinear test. Put a matrix in SL(2,C) at
each nonroot vertex, and the identity at each root. The ordered
products of the dictionary words over the w-cycles give a map
from SL(2,C)^h to SL(2,C)^c(w). Its fibre over the all-identity
tuple is Hom(Q_tau,SL(2,C)). Its differential at the identity is
the signed batch-sum matrix transposed, with a copy on each of the
three Lie algebra coordinates. Thus zero real rank defect makes
the identity isolated locally. Other solutions can lie elsewhere.

For the full connected planar anchor, that fibre consists solely
of the identity exactly for sphere completions. Any nonzero
abelianization of Q_tau admits a nontrivial diagonal complex
representation. With abelianization zero, the truncated manifold
has spherical boundary by duality; capping gives an integer
homology sphere with group Q_tau. If this closed manifold differs
from S³, Zentner's theorem supplies an irreducible SL(2,C)
representation. This gives the converse. The group-theoretic
input is global and the differential alone cannot replace it.
[Zentner, integer homology spheres and SL(2,C)](https://arxiv.org/abs/1605.08530)

Consequently the lower search can count cyclic groupings of the
fixed planar dictionary whose nonlinear fibre is a single point.
Neither the bounded rank drop nor the integral gradient identity
currently estimates how many groupings have that property.

More generally let k' count the components of the known J-edge
graph on the k named faces, including singleton vertices, and
let s count the actual pair-map components. Then h'=k'-s is
exactly the free rank left after imposing only these singleton
relators: each one identifies the two endpoint potentials in its
actual component. The remaining relators use the fixed dictionary
with these J-edges contracted. Contracting a spanning forest in
the fixed full-anchor dictionary preserves planarity.

For given k',s the count improves to C^d [k' atop s]. To see this,
first supply J by subset marks. Partition its k' named components
among the actual pair-map components. In each stored plane map
mark the set of root faces, one per allocated J-component, at
exponential cost. If there are b such marked faces, assigning
the b named J-components costs b! choices. Traverse each known
tree from its assigned root as above, at total exponential phase
cost. Summing these factorials over partitions gives the earlier
Stirling argument with k' instead of k; summing the possible J
still costs at most 2^d. In particular completions with a uniform
h'<=H have count at most exp(O(d)) d^H. Thus even large initial
free rank h can have an exponential count when actual singletons
reduce it to O(d/log d).

## Encoding every trivial slot, including at high-degree faces

One can also count the longer cycles in the single-surviving-edge
certificate. Let L be the slots with p(i)=p(u(i)). They are loops
in the embedded pair-dual graph, and so their x_i are identically
one in the free pair group. All assignments u|L together have
only exp(O(d)) possibilities, even with unbounded Delta-cycles.

To see the cyclic order at each dual vertex, distinguish the tail
flag O_i of edge i from the head flag H_j labelled by j=u(i).
The two corners adjacent to the incoming edge u^(-1)(j) come
from the u- and v-faces. Its u-successor edge is j and its
v-successor is v u^(-1)(j)=Delta(j). Thus H_j lies between
O_j and O_Delta(j) in the known rotation, consistently around
each Delta-cycle, up to orientation. Remove a small open disk
around a dual vertex in its own component sphere. Its remaining
loop edges are disjoint arcs in a disk. Their endpoints therefore
give a noncrossing partial matching on these known flags, with
O_i paired to H_u(i). Choosing endpoints, the noncrossing match
and any orientation choice costs exp(O(face length)) per vertex.
The sum of face lengths in slots is d. Reading these matches
recovers L and the actual values u(i) on L.

It follows that w(i)=gamma^(-1)u(i) is known for i in L. The
partial permutation graph is a union of closed cycles and directed
paths, including isolated path vertices. Write r=d-|L|. There
are r paths, each with one missing image at its terminal vertex
and one missing preimage at its start. Contract every path to a
named point. Completing w is now exactly a permutation pi of
these r paths. The length of each pi-cycle is the number of
nonloop slots on the associated w-cycle. Given the loop code and
pi, all of w and tau are recovered. Consequently for fixed r and
j=r-c(pi) the number of endpoints is at most

    exp(O(d)) [r atop r-j] <= exp(O(d)) d^j.

Use the convention of one empty permutation for r=0. In
particular, if every third cycle has at most one surviving
nonloop slot, pi is the identity and all such sphere completions
at a fixed anchor have exponential count. No choice of a spanning
forest, rank bound or bound on true face degrees is needed. A
superexponential source using this fixed pair must retain an
unbounded entropic contribution from third cycles coupling
several surviving edge differences. If all endpoints have
j=O(d/log d), the same code gives exponential count.

The [iterated decoder](iterated-loop-and-path-closure-in-the-return-dictionary.md)
also handles edges that become trivial only after earlier identifications.
The same exponential bound holds for any number of alternations of
loop deletion and closing an open third-family path to its own start.
