# Cyclic graph lifts reuse the spatial base once

Let a bounded-degree graph G, with v abstract vertices and e abstract
edges, be a marked subdivision in an N-tetrahedron triangulation of S³.
A cyclic k-sheet voltage lift of G has a marked sphere host of size

    O(N + k(v+e)).                                           (1)

The constant depends only on the degree bound. This is a graph lift
embedded in the same ambient sphere, not a claim that the ambient sphere
covers itself. In particular, complicated or knotted geometry in the
base need not be copied k times. For a cubic base, (1) is O(N+kv).

This note applies that additive saving to the faithful doubled
Hamiltonian matching construction. It also records a nonabelian
substitution version. The established budgets below do not yet give an
unbounded logarithmic count per tetrahedron.

## The relative geometry

Take actual vertex balls and edge tubes of the marked graph in a fixed
derived refinement. Their exterior and all their frontier charts have
O(N) total size. A tube may follow a long or knotted subdivided edge;
its two foot disks and its lateral annulus are material parts of this
regular neighbourhood.

Normalize each fixed-valence vertex ball once, keeping its foot disks
and their names. On its punctured boundary choose a bounded number of
seams in the actual mesh, cut to disks, and use cut-disk product collars
to pass to a fixed model with bounded foot rims. The seams and collars
cost linearly in the original boundary size. Endpoint diameter frames
are chosen as part of this normalization; no unrecorded permutation of
the incident edges is permitted.

In the model vertex ball install k disjoint copies of its star. One
explicit model is a fixed radial star in a disk, repeated at k levels
of its product with an interval. Each incident foot disk carries the
same ordered list of k states. The mesh costs O(k) at bounded valence.

For an oriented old edge with voltage a in Z/k, put the permutation
s -> s+a on its k ordered tube strands. A cyclic rotation is a single
stable exchange of two consecutive blocks, with a relative disk port
of O(k) tetrahedra. Reverse orientations use the inverse port. Keep the
old tube exterior and connect the fresh bounded lateral annulus to the
old annulus by the two-seam cut-and-cone collar. Its cost is linear in
the OLD frontier, independently of k. This is precisely the
[additive cabling construction](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order).
The actual seams supply a longitudinal framing between the chosen
endpoint frames, including for knotted edges. A required diameter
reversal is a paid linear half-turn, not a free relabelling.

Every new vertex piece is a ball and every new edge piece is a tube
attached to the same old frontier. Thus the ambient manifold remains
the original S³. Summing the old chart sizes and the new star and
strand counts proves (1). Fixed subdivisions and the
[single-edge graph replacement](trees-in-successive-pages-of-a-sparse-circle-join.md#one-actual-edge-per-incidence)
give ordinary simplicial hosts if desired. For properly coloured cubic
graphs, midpoint values and private tripod replacements then give
literal triangular faces at the same order of cost.

The same proof allows arbitrary edge permutations pi_e, with budget

    O(N + k(v+e) + sum_e t_k(pi_e)),                          (2)

where t_k is a supplied actual relative disk-port size. Formula (2)
does not treat independently labelled endpoint permutations as free.

## Staying in the doubled Euler-matching image

Let tau be a fixed-point-free matching on the cyclically ordered
stations s=0,...,2n-1. Suppose its doubled Hamiltonian coloured graph
has a marked N-tetrahedron sphere host. For every matched pair choose
one number a_s in Z/k, with

    a_(tau(s)) = -a_s.

Put the lifted stations in the cyclic order of the integer
s+2n z, for z in Z/k, and define

    tau'(s,z) = (tau(s), z+a_s).                             (3)

This is a fixed-point-free involution. The new rim is one cycle on
2nk stations. Applying the four-vertex doubling of
[the Hamiltonian triangle theorem](schreier-triangles-with-each-coordinate-used-twice.md#one-hamiltonian-cycle-suffices-with-an-exact-inverse)
gives a simple cubic named-generator action on 8nk vertices.

It is also the cyclic voltage lift of the old doubled graph: put
voltage one on one rim seam, zero on the other rim edges, and put a_s
on each old colour-2 edge from A_s^j to B_(tau(s))^j. The opposite
station uses -a_s, for both j. Consequently its sphere host costs

    O(N + nk).                                              (4)

There are exactly k^n choices for a rooted base matching. From the
rooted lifted matching, reduction of station indices modulo 2n
recovers tau, and the target sheet of each selected representative
recovers a_s. Hence the construction is injective on rooted inputs.

No extra deck marking is required for the unbased inverse. The
unoriented station rim has a unique subgroup of rotations of order k;
its orbits are the fibres in (3). Its quotient matching is tau. The
coloured doubled graph first recovers the unrooted station diagram by
the faithful two-phase decoder, so it also recovers this quotient.
For clarity, a power of the two rim involutions moves the two shores
in opposite directions: its ORBITS give the fibre partition, but it
need not itself be the commuting deck transformation.

For any M rooted base matchings with a common host bound N, (4)
therefore supplies at least

    M k^n / (4nk)                                           (5)

unbased subgroup classes at that host bound. The denominator is the
order of the dihedral group on the final 2nk stations. It is an upper
bound on source multiplicity even when some diagrams have symmetries.
All n-pair matchings have the generic O(n log(n+1)) host, so the explicit
factorial source gives

    (2n-1)!! k^n / (4nk)

classes within O(n log(n+1)+nk) tetrahedra. This saves a factor k on the
old difficult base geometry compared with independently repeating its
host. It counts triangle-supported subgroup classes; no extra
unmarked-sphere count is inferred at a constant entropy-to-size ratio.

## Iteration without multiplying the old refinement constant

Take cyclic degrees k_1,...,k_h >= 2 and put

    K_j = product_(i=1)^j k_i,       n_j = n_0 K_j.

One must NOT simply iterate an O(N+nk) estimate and silently discard
its constant multiplier on N. Instead build the final ports directly
inside the ORIGINAL base tubes.

The states in a final fibre have a prefix tree of mixed-radix digits.
At depth j, every prefix has k_j children and the local transport is a
cyclic rotation of those children, depending on the prefix. Prepare
all these coarse rotation ports first, with bounded outer frames,
then substitute child ports into their individual strands. The
[depth-independent substitution lemma](hierarchical-permutation-ports.md#one-charge-per-node-for-contiguous-substitutions)
charges each original node port once, without remeshing descendants.
Its total local size in one old tube is

    O(sum_(j=1)^h K_(j-1) k_j) = O(sum_j K_j) = O(K_h).

Use this prefix order consistently on all incident foot disks at
each original graph vertex. It need not be the numerical order in
which the lifted Hamiltonian rim later visits the states: that order
is already realized by the rim transports themselves. No separate
permutation of a fixed external fibre registry is requested.

Normalize the original exterior only once. This gives an actual
O(N_base+n_h) sphere host for the complete tower. Given its degree
list, successive intrinsic rim rotation quotients recover every
stage and voltage. Starting with M rooted base diagrams, the rooted
source count is exactly

    M product_(j=1)^h k_j^(n_(j-1)),

with at most 4n_h descriptions per unrooted final diagram.

The new cyclic choices alone have logarithm at most

    sum_j n_(j-1) log k_j
        <= sum_j n_(j-1)(k_j-1)
        = n_h-n_0.                                         (6)

Thus this repeatable construction has a linear host and an exponential
voltage source. Equation (6) concerns this specified cyclic tower;
it is not an upper bound for arbitrary sphere-supported actions.

## Nonabelian transports through the same prefix charts

There is an exact broader version. At stage j choose a permutation
pi_s of k_j children at every matched pair, with the reverse station
using pi_s inverse, instead of a cyclic shift. Then

    tau'(s,z) = (tau(s), pi_s(z))

is again a matching. The rim still makes one full cycle. Its canonical
rotation-orbit partition recovers the previous matching even though
these rotations need NOT be automorphisms of the new matching. This
is an imprimitive block quotient, not necessarily a regular cover.

Let H_j <= S_(k_j) be a specified group for which every element has a
supplied relative port of size at most T_j. The same prepared-node
substitution proof gives

    O(N_base + n_h + sum_j n_(j-1) T_j)                      (7)

tetrahedra, and exactly

    M product_j |H_j|^(n_(j-1))                             (8)

rooted choices. The final rooted matching determines all the local
permutations by successive quotient and restriction, so (8) is not a
count of unobservable construction histories.

For example, the automorphism group of the complete rooted binary
tree on k=2^r leaves is nonabelian for r>=2, has order 2^(k-1), and
has O(k) ports from its independent binary child swaps. It therefore
supplies an explicit noncommuting voltage family with linear local
cost in (7). Arbitrary S_k child permutations have the known
O(k log(k+1)) ports. Both examples still pay the scale of their
logarithmic choice count. The needed positive improvement is a
joint relative construction that reduces the weighted transport term
in (7) on a family whose recoverable logarithm (8) is larger by an
unbounded factor. Shared numerical labels or an abstract subgroup
chain alone do not supply that relative chart.

## Grouping genuinely different fibre transports

There is a further actual saving when many chord fibres use a common
catalogue. Fix a rooted base matching tau on 2n stations with host N,
and choose a set A of P permutations on k states. At one representative
of each tau pair choose any pi_s in A, and at the other use pi_s
inverse. Let t(pi) be a supplied relative port size. Then the lifted
matching has a sphere host of size

    O(N + nk + n log(P+1) + sum_(pi in A) t(pi)).             (9)

Inverses require at most twice the displayed catalogue sum. All P^n
rooted assignments are recovered from the output matching, giving at
least P^n/(4nk) unbased classes for this fixed base and catalogue.

To see the geometry without sharing disconnected edge tubes by fiat,
first use the actual coarse matching port. In the doubled graph delete
the surplus colour-2 copies and contract each private four-vertex
station path; the regular-neighbourhood replacements cost O(N) and
leave the spatial rim with one matching arc per pair. Drill the open rim PATH
in its sphere host and retain the shortened matching arcs in the ball
exterior. The standard two-way conversion gives a disk port with 2n
rows carrying the involution tau, at O(N) cost. This is the
[spatial rim and two-port construction](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port).
Only the open path is drilled, so its regular neighbourhood and its
exterior are balls even when the closed rim was knotted.

Cable that COMPLETED coarse port with width k, paying O(N+nk).
At its input install one joint row port for the array of the 2n
permutations pi_s. The
[catalogue grouping lemma](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)
gives cost O(nk+n log(P+1)+sum t(pi)): sort the coarse row packets by
catalogue value, cable the completed coarse sorter once, reuse one
port per value, and unsort the packets. The sorter and its inverse
retain each actual row identity. This is a single registered bank
construction; it does not identify different old tube ends for free.

The composite transport is exactly

    (s,z) -> (tau(s), pi_s(z)).

The fixed 2n-by-k end transposes put the two banks in sheet-major
order, the cyclic station order used in the lift. They cost O(nk).
Retain only the strand whose coarse source is the chosen representative
of its tau pair; the remaining strands are discarded. There is now
one proper arc per unordered lifted pair, with one endpoint at each
station. Converting the two end diameters to a single rim and applying
one inverse stable binary partition restores the desired interleaving
of source-type and target-type stations. These last collars and the
binary port cost O(nk). All pieces are balls attached along their
actual end disks. Capping and the separate tripod construction yield
the claimed sphere and literal triangles.

For a single occurring hard transport this pays its whole port once
regardless of n, rather than n times. For several different transports
it pays their catalogue sum and a coarse selector cost. Thus (9)
extends the cyclic saving to a genuinely noncommuting shared family.
It is an application of the established joint-port theorem to the
new faithful Hamiltonian lift inverse, not a new proof of that port
theorem.

The selector term is still n log(P+1), the scale of the independent
assignment entropy n log P. Merely taking a large subgroup as the
catalogue therefore does not improve the entropy-to-cost ratio in
this construction. A subgroup-chain improvement would have to supply
actual compatible selectors with less aggregate cost while preserving
the rooted assignments just decoded; choosing abstract coset
representatives does not accomplish that geometry.
