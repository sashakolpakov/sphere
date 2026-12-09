# All triangular insertions on the involutive source reduce to vertex refinements

Take the [factorial ribbon source](adaptive-singleton-marks-on-the-factorial-ribbon-source.md)
with pi a fixed-point-free involution on n=2e letters. Write

    u=A^-1 D,   v=B^-1 D,   delta=B^-1 A.

Allow every insertion after a,b,d in A,B,D satisfying the THREE same-cycle
conditions in [the boundary-compression lemma](one-slot-insertion-as-a-boundary-compression.md).
This includes genuine interval relations, not just singleton marks. It does
not include the extra component-joining alternatives for planar residues.

## A fixed signed generator set survives every stage

Initially every u-cycle is a transposition. Under an allowed insertion

    u'=(a z)u(d z).

If the current u-cycle has length at most two, then so do both children:

* If u(d)=p!=d and a=d, its children are singleton d and transposition (z p).
* If u(d)=p!=d and a=p, its children are transposition (p d) and singleton z.
* If u(d)=d, then a=d and both d,z are singletons.

Thus u never develops a longer cycle. Erase the generators in current
u-singletons. In the first case rename active z as the previous active d;
in the other cases retain the existing active names. This makes the reduced
D and u cycle words literally unchanged: D only inserted z after d, so it
either deletes that new zero letter or replaces its old letter d by z.
There are always exactly the original 2n active dart positions, with their
original u and D pairings.

For an original pair {i,pi(i)}, choose a signed generator t_[i]. The O-side
u relation identifies y_pi(i)=y_i^-1. The D and E-side u relations identify
the E_j variable with the O_j variable. Hence the reduced presentation has
exactly e signed edge generators throughout the entire process.

## Only the two vertex partitions change

On the O side let H be the orientable map with edge reversal pi and vertex
rotation rho=R pi. Its face permutation rho pi is the fixed n-cycle R, so
H is connected with one face. It has e edges, c(R pi) vertices and genus g,
where

    2g=e+1-c(R pi).

Transport the E-side darts through D and reverse its cyclic words. Its
initial vertex words then agree with those of this same oriented map H.

Every insertion splits one current v-cycle into its two cyclic intervals.
Erasing zero letters and making the preceding active-name substitution
therefore only splits a current reduced vertex word into two inherited
cyclic subwords. Some pieces can be empty and are discarded. It never joins
two reduced words, changes the pairing of the active edge ends, or changes
the cyclic order inherited by any surviving block.

Consequently the final data are two ribbon graphs H_+,H_- obtained by
noncrossing vertex partitions of H, with the SAME signed edge set. Each
partition is realized inside the original vertex disk: the successive
interval splits are disjoint nested cuts. Even when a current v-cycle
contains arbitrarily many zero letters, deleting them leaves this same
noncrossing refinement invariant.

The full group is exactly

    < t_e (e in E(H)) | vertex words of H_+,
                        vertex words of H_- >.            (1)

For a fixed H, both final vertex partitions together have at most exp(O(n))
possibilities, since a vertex of degree k has at most Catalan(k) noncrossing
partitions. This bound does NOT count the original sources: the vertex
orders and their common edge registration themselves depend on pi.

## A conserved graph/genus quantity

Let G_+ and G_- be the total remaining surface genera on the two original
fourth-link sides. Delete empty components when considering their reduced
graphs. At every stage

    beta_1(H_+)=g+G_+,       beta_1(H_-)=g+G_-.              (2)

Initially each cycle rank is 2g. An effective vertex split which decreases
surface genus by one increases the graph vertex count by one and keeps its
component count unchanged, so its cycle rank decreases by one. A separating
split increases both vertex and component counts by one, leaving cycle rank
unchanged. A split with an empty reduced piece changes neither reduced
cycle rank nor genus. These exhaust the triangular boundary compressions.
This proves (2) inductively, including disconnected descendants.

In particular, once a side has only spherical links its reduced graph still
has cycle rank g. For g>0 one cannot finish the problem by making that one
refined graph a forest. Both sides must contribute to killing the group.

## Exact homology test and the remaining registration

Choose the same orientation for each edge in both graphs, and let B_+,B_-
be their signed vertex-edge incidence matrices. Abelianizing (1) gives

    H_1 = Z^e / (im B_+^T + im B_-^T).                    (3)

Both graph cycle spaces lie in the cycle space of H, since amalgamating the
split vertices recovers H. Over any field, the dual of (3) is exactly

    Z_1(H_+) intersection Z_1(H_-).

At a sphere endpoint G_+=G_-=0, so the two spaces have dimension g inside
the original 2g-dimensional cycle space. They must therefore be complementary.
Over the integers the combined incidence row lattice must additionally
have index one. These homology requirements alone do not replace the full
normal-generation condition (1).

This is a rigorous simplification of ALL triple-cofacial insertions on this
source. It does not yet give an exponential upper bound on their successful
inputs or a superexponential successful class. The remaining object is
concrete: two planar vertex refinements of a common one-face ribbon map,
with their actual signed edge registration retained, whose two vertex-word
families jointly present the trivial group. Counting the two plane shapes
without that registration would discard precisely the source information.
