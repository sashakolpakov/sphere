# What arbitrary adaptive singleton marks can and cannot add

This concerns one particular extension move, repeated without any bound on its
depth. It is not an upper bound for arbitrary separate-first-return sphere
extensions, geometric disk systems, or triangulations of the sphere.

The move cuts original bands but does not manufacture new effective relations.
On the factorial source below, all inputs that it can turn into a trivial return
group already form an exponential family. Thus a larger lower-bound family
needs a genuine change of cut curves, such as band sums or slides, rather than
more layers of this same marking operation.

## Source and conventions

Write the original slots as O_i,E_i for i in Z/nZ, and R(i)=i+1. Let

    A(O_i)=E_i,       A(E_i)=O_i,
    B(E_i)=O_(i+1),   B(O_i)=E_(i-1),
    D(O_i)=E_pi(i),   D(E_j)=O_(pi^-1(j)).

Set u=A^-1 D, v=B^-1 D, and Delta=v u^-1=B^-1 A. Initially

    u|O=pi,       v|O=R pi,        Delta|O=R,
    u|E=pi^-1,   v|E=R^-1 pi^-1, Delta|E=R^-1.

In particular both face orders are fixed before choosing pi. The factor order
in v|E matters. Conjugation by D identifies the E return pair with the
simultaneous inverses of the O return pair.

The bipartite ribbon map with u-cycles and v-cycles as its two vertex classes
has two mirror components, each with one face. Its O component has underlying
graph G_pi with n edges and c(pi)+c(R pi) vertices. It is connected because
v u^-1=R is transitive. Its orientable genus g satisfies

    2g=n+1-c(pi)-c(R pi).

The D-cycle relations identify x_(E_pi(i)) with x_(O_i)^-1. After this
substitution the E relations duplicate the inverse O relations. Thus the full
return group is the vertex-word group of the O ribbon graph, equivalently the
closed orientable surface group of genus g.

## Exact local substitution

At any current slot d, introduce a fresh slot z. Insert z immediately after d
in A, after v(d) in B, and after d in D. Denote the new returns by u',v'. Then

    v'=v disjoint-union (z),

while u' makes d a singleton and replaces the occurrence of d in its old
u-cycle by z. If that old cycle was a singleton, both d and z are singletons.
For a nonsingleton old cycle the only changed arrows are

    u^-1(d) -> d -> u(d)
        replaced by
    u^-1(d) -> z -> u(d),       d -> d.

These formulas follow directly by applying the inverses of the three inserted
arrows. They include the case v(d)=d.

In the (u,v) ribbon graph this cuts edge d into two pendant edges. The old
edge label d keeps its v endpoint and gets a new singleton u endpoint; z keeps
the old u endpoint and gets a new singleton v endpoint. Therefore

    Q(A',B';D') = Q(A,B;D) / normal_closure(x_d).

Indeed the new u and v singleton relations kill x_d and x_z. Setting x_z=1
in the modified D words returns the original D words, and the other u and v
words return the old words modulo x_d=1.

Every newly introduced slot is consequently already trivial. Marking such a
slot later adds no relation to the group. It only cuts a pendant edge. Marking
an already marked original slot likewise adds no effective relation. This is
why arbitrary adaptivity does not supply new composite curves.

For completeness, the anchor update is

    Delta'=(v(d) z) Delta (d z).

On old slots its cut points are d and Delta^-1(v(d))=u(d). The anchor stays
planar exactly when those cut points belong to the same current Delta-cycle;
the move then splits that face. Equivalently, d and v(d) lie on the same
current face. Cutting a bridge can also split a map component; this does not
change the statements above.

## Exact endpoint criterion

Transport E-edge names to O-edge names using D. Let S be the original O edges
ever marked, and T the transported original E edges ever marked. Ignore
subsequent marks of auxiliary slots or repeated marks. Put

    K=E(G_pi) minus (S union T).

The final group is the original surface group with precisely the edge
generators outside K killed. The remaining presentation consists of the
vertex words of the edge-restricted graph G_pi|K, with the inherited cyclic
orders. Consequently

    final group is trivial  <=>  G_pi|K is a forest.

For necessity, its abelianization is the cokernel of the oriented bipartite
incidence matrix: reverse the signs of all equations on one vertex class.
Its free rank is exactly the cycle rank of G_pi|K. For sufficiency, remove a
leaf of each forest component; its vertex word kills its unique incident
edge, and induction kills every remaining generator. Isolated original
vertices contribute no generator or obstruction.

The admissibility of the marks imposes a second, geometric condition. In each
of the TWO ORIGINAL face disks their effective original cuts form a
noncrossing partial matching of boundary flags. To see this without assuming
the original ribbon surface is planar, use its dual vertex disks. A permitted
mark splits one current vertex disk along an arc joining the two flags of the
chosen dual loop. Subsequent marks lie in the resulting subdisks. Regluing
all split disks therefore realizes the selected arcs disjointly in the
original disk. Auxiliary pendant cuts do not change this: discard their arcs
and keep the original effective arcs. No assertion is made that the original
dual loop itself lies in this disk; the arc is the vertex-splitting arc.

Conversely, any such noncrossing collection can be performed by successive
disk cuts. Thus the mark-only mechanism is precisely two compatible partial
noncrossing cut systems whose uncut common remainder is a forest.

In particular any successful sequence has a successful replacement with at
most 2n marks: retain only the first mark of each selected original slot.
Deleting the other cuts merges subdisks and cannot make the endpoints of a
retained cut lie in different disks. The group quotient is unchanged. There
is no useful depth hidden in a long sequence of marks on newborn slots.

## Counting the original inputs, without counting schedules

There are at most exp(Cn) permutations pi for which any adaptive sequence of
these marks is admissible and ends with a trivial group. The bound does not
depend on the number of auxiliary marks or on their ordering.

First encode the two partial noncrossing systems on the two original face
disks. The known flag order is as follows: tail flag O_i and head flag H_j
are distinguished, with H_j between O_j and O_Delta(j). Edge i joins O_i to
H_u(i). This is a local rotation calculation and is valid also for a
positive-genus ribbon map. Endpoint subsets and noncrossing partial matches
on O(n) named flags have exp(O(n)) possibilities. Reading the matches gives
the actual values u(i) for every selected original slot. On O this reveals
pi(i); on E it reveals pi^-1(j). Hence their union supplies a partial pi,
known on every domain position outside some set I. The associated graph
G_pi|I must be a forest by the preceding criterion.

Fix a deterministic completion pi_0 of this partial permutation. Every other
completion is uniquely pi=pi_0 tau with tau supported on I. Let sigma_0 and
sigma_1 be the first returns of pi_0 and R pi_0 to I. The first returns of pi
and R pi are then

    alpha=sigma_0 tau,       beta=sigma_1 tau,

so beta alpha^-1=sigma_1 sigma_0^-1 is fixed. Their ribbon graph is exactly
G_pi|I after removing its isolated vertices. Since it is a forest, each of
its components is a plane tree with one face. Each fixed difference cycle
therefore supplies one entire tree component, with the labels in its known
face order. The number of choices is at most

    product over difference cycles C of Catalan(|C|) <= 4^|I|.

One can equivalently use the rank-zero case of the
[two-return planar dictionary](first-return-free-group-and-hamiltonian-anchor-count.md).
The empty set I has one completion. Multiplying by the two partial-matching
codes proves the exponential bound.

## Consequence for the lower search

This does not rule out short simultaneous disk systems on a factorial family.
It isolates what they must do beyond the singleton mechanism: they must alter
the effective original curves or their endpoint registration. Repeating the
same split on fresh slots does neither. In particular an arbitrary
separate-first-return extension or an ambient surface embedding is a strictly
broader construction problem than an arbitrary-depth sequence of these marks.

The exact broader move is now proved in
[one-slot insertion as a boundary compression](one-slot-insertion-as-a-boundary-compression.md).
Insert after arbitrary a,b,d in A,B,D. Under the three same-cycle conditions
there, the added relation is U V^-1, where U and V are actual inclusive
u- and v-interval words. This can change effective original curves; the
newborn generator need not already be trivial.

An independent useful specialization is a=d with arbitrary b in its v-cycle.
Eliminate the new singleton old x_d, then rename x_z as the old x_d. The D
and u word families return literally to their old families, while the v word
family becomes that of (d b)v. Thus one old cyclic relator splits into its
two contiguous pieces, and the added normal relation is either piece. The
singleton case b=v(d) is only one extreme of this operation. Its anchor test
is still that d and b lie on the same current Delta-face. If b lies in a
different v-cycle instead, the two cycle words join; no group quotient is
then asserted by this specialization.

This offers a precise constructive target beyond the limitation proved here:
a cheap simultaneous schedule of geometrically admissible interval relations
which normally generates a large recoverable source. No such all-stage
factorial schedule has been established in this note.

No census or numerical extrapolation is used in this argument. The result is
about the original factorial source and this exact local operation only.
