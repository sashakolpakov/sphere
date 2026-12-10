# Whitney necklaces of spatial cubic blocks

There is an actual linear-cost sphere-host construction realizing every
cyclic permutation of a supplied collection of two-terminal blocks. Its
unlabelled inverse is intrinsic, and all the resulting graphs have the
same cycle matroid. The permutation count is factorial when the blocks
are distinct. This construction has not supplied a superexponential
sphere lower bound: independently hosting the distinguishing block types
still carries their cost.

## The graphs and their intrinsic inverse

Let (R_i,e_i), 1<=i<=r, be simple 3-connected cubic graphs with one
distinguished unoriented edge. Assume r>=3. Delete e_i to obtain P_i,
whose two terminals have degree two. Choose an orientation of the two
terminals in each copy solely to describe the construction.

For any ordering of the copies, connect the right terminal of each P_i
to the left terminal of the next copy, cyclically, by one new connector
edge. Call the resulting cubic graph G. The numbers of vertices and
edges are independent of the order: they equal the respective sums for
the R_i.

Its Tutte decomposition has one central cycle of length 2r, alternating
real connector edges and virtual edges. At each virtual edge sits the
3-connected torso R_i with that edge distinguished. Thus the unlabelled
graph recovers the cyclic sequence of the unoriented edge-rooted types
(R_i,e_i), up to a dihedral action. This is an instance of the canonical
decomposition into cycles, bonds and 3-connected graphs; the displayed
decomposition is reduced, since its only non-cycle nodes are 3-connected.
[Tutte decomposition and uniqueness, section 3.2](https://www.labri.fr/perso/courcell/Textes/MSOL16(2006).pdf#page=26).

If type j occurs n_j times, the number of different unlabelled outputs is
therefore at least

    r! / (2r product_j n_j!).                            (1)

No block labels are retained. If all types are distinct, this is exactly
(r-1)!/2 cyclic type orders. Particular terminal orientations may create
additional graphs; they are not needed for this lower bound.

The cycle matroid is independent of the order, under the identification
of corresponding internal block edges and of the connector edges. A
simple cycle is either wholly in one P_i, or traverses the entire outer
cycle. In the latter case it consists of all r connector edges together
with one simple terminal-to-terminal path in each P_i. This description
does not use the cyclic order of the blocks. Hence these graphs belong
to one Whitney 2-isomorphism class. This conclusion also follows from
the classical equivalence between cycle-matroid isomorphism and Whitney
switches for 2-connected graphs.
[Whitney theorem and switches](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Wagner%3AWhitney%2BTutte.pdf).

## Actual sphere hosts, with arbitrary internal knotting

Suppose (R_i,e_i) has a material sphere host with t_i tetrahedra: a
subdivision of R_i lies in the 1-skeleton, and its vertices, edge paths
and selected edge are marked. All material subdivisions are included
in t_i. Then every ordering above has a material sphere host of size

    O(r + sum_i t_i),                                   (2)

with an absolute constant. The internal spatial embeddings need not be
unknotted.

First turn each supplied host into a two-terminal graph ball. Remove a
small derived regular-neighbourhood ball of the selected edge path e_i,
including tiny balls at its two endpoints. Its complement in S^3 is a
ball. The rest of R_i meets its boundary in four germs, two near each
old endpoint. In the two separate boundary patches, restore the two
old degree-two terminal forks and give each one a short outward stem.
There are now just two named boundary ports. All these operations use
O(t_i) incidence charts, including the selected edge's subdivisions.

A relative boundary collar changes the remaining boundary mesh to one
fixed two-port sphere chart at cost O(t_i). Choose one boundary arc
joining the two port disks; cutting the complementary annulus along
that arc leaves a disk. Its actual triangulation and the fixed port
patches give a linear-size collar by the usual coned disk charts. This
retains the actual two port maps, and does not prescribe an arbitrary
large permutation on a boundary surface.

Place these graph balls in r disjoint ball slots on one fixed circular
scaffold in S^3 and join successive ports by its r short connector
arcs. The scaffold and its complementary mesh cost O(r). Substituting
the balls preserves the ambient S^3 and adds their sizes. Using fixed
ball templates for each supplied type makes the total tetrahedron
count the same for every ordering of the same multiset.

The output graph is a material subdivision with fixed finite role
marks. A sphere with N tetrahedra has at most exp(O(N)) such readings,
so (1) yields at least

    [r! / (2r product_j n_j!)] exp(-O(N))                (3)

unmarked sphere types at that common size. Inequality (3) is useful
only when its permutation entropy exceeds the total material cost.

An independent geometry audit checked the edge-neighbourhood extraction,
the two grouped endpoint patches, the two-port collar and the circular
assembly. The counting inverse uses the cited canonical graph
decomposition separately.

## The catalogue cost cannot be omitted

Let a supplied catalogue have distinct edge-rooted types j and positive
integer host costs t_j. Suppose, for some constant a,

    Z(a) = sum_j exp(-a t_j) <= 1.                       (4)

For any multiset of r catalogue entries, the multinomial theorem gives

    [r! / product_j n_j!] product_j exp(-a t_j n_j)
      <= Z(a)^r <= 1.

Consequently its permutation entropy satisfies the exact bound

    log(r! / product_j n_j!) <= a sum_j n_j t_j.         (5)

Every catalogue with at most exp(b t) types through cost t satisfies
(4) for some larger fixed a. Thus cyclic reordering of independently
hosted types does not turn an exponentially counted catalogue into a
superexponential family. A fixed finite catalogue is a special case.
This is a statement about the stated catalogue and additive construction,
not a global upper bound on cheaply hosted graphs or spheres.

There is a distinct unresolved possibility: many abstract blocks might
share one complementary sphere mesh more economically than the sum of
independent two-port ball hosts. An abstract 2-separator does not itself
supply such ball interfaces in a spatial embedding. Different pieces
can be spatially linked; a separating sphere with only the two required
attachment patches need not exist. Extracting every block from a common
host by copying that whole host pays for those copies. A new shared-cost
lemma must retain the block identities, provide actual simultaneous
ports, and charge its common complement. No such estimate is supplied
by Whitney 2-isomorphism alone.
