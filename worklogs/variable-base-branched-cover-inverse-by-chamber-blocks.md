# Recovering varying branched-cover bases from the source triangulation

Let T be one fixed connected closed face-pairing triangulation with N
tetrahedra. Allow generalized triangulations, retaining all abstract face
and flag occurrences. Count nondegenerate simplicial branched-cover maps

    p: T -> Q

up to isomorphism of the TARGET Q commuting with p. The target may vary.
Require p to be unbranched over open tetrahedra and open triangular faces;
branching along edges and vertices is allowed. A map sends each abstract
tetrahedron affinely bijectively onto an abstract target tetrahedron and
respects its actual face maps.

Put M=24N. For a prescribed degree d, the number of these projections is
at most

    sum_(j=0)^floor(log_2 d) M^j.                         (1)

In particular degree-three projections to arbitrary targets have at most
1+24N possibilities. Without fixing the degree the bound is

    sum_(j=0)^floor(log_2 M) M^j
       <= M^(1+log_2 M) = exp(O((log N)^2)).              (2)

These are inverse-counting statements. They neither construct a rich
spherical family nor save the cost of pulling up a base triangulation.

## 1. The chamber action

There are 24 characteristic flags in each abstract tetrahedron: a vertex,
an incident edge, an incident face and that tetrahedron. On the M flags
let r_0,r_1,r_2 change respectively the vertex, edge or face while keeping
the other entries. Let r_3 cross the paired face, transporting its flag
by the actual face map. Each r_i is an involution. The first three connect
all flags of one tetrahedron, and r_3 connects adjacent tetrahedra, so

    G=<r_0,r_1,r_2,r_3> <= Sym(M)

is transitive. Fix one source flag x and write H=G_x. Thus [G:H]=M.

Every projection in the stated class induces a surjective flag map
commuting with every r_i. The assertion for r_3 uses the unbranched
open-face condition; arbitrary simplicial collapses do not qualify.
The target action is therefore an equivariant quotient of this transitive
G-set. Its fibre partition is a block system. If K is the stabilizer in
G of the target flag p(x), then H<=K<=G. Conversely, such an intermediate
subgroup gives the quotient G/H -> G/K of the abstract labelled chamber
system. Some quotients fail the local tetrahedral or manifold conditions;
discarding them can only reduce the count.

The quotient chamber system determines the target face table whenever it
does arise from a triangulation. Indeed, its r_0,r_1,r_2 orbits are the
24-flag tetrahedra, and r_3 records each face gluing. Two projections with
the same fibre partition differ only by their induced target isomorphism.
Consequently it suffices to count intermediate subgroups K.

## 2. Counting intermediate subgroups without listing generators of G

Choose once a representative set R for the M cosets gH. For any K>=H,
start with K_0=H. If K_i is a proper subgroup of K, choose g in K\K_i
and write g=rh with r in R and h in H. Then r lies in K\K_i. Set

    K_(i+1)=<K_i,r>.

Each strict enlargement has index at least two. Thus K can be generated
over H by at most floor(log_2[K:H]) representatives from the fixed set R.
The number of ordered representative lists of length at most s is at
most sum_(j=0)^s M^j; every intermediate subgroup has such a list.

For a degree-d projection, every target flag has exactly d source flags,
so [K:H]=d. This proves (1). Every intermediate K has [K:H]<=M, proving
(2) directly, without an additional sum over degrees.

## 3. Finite markings and lower-bound transfer

If the target carries a fixed finite palette of marked simplices or
flags, pull the markings back. On a fixed T there are exp(O(N)) such
markings because T has O(N) abstract cell occurrences. Requiring the
marks to be constant on fibres only decreases this count. Hence forgetting
both a variable-base projection and all finite-palette data loses at
most exp(O(N)) possibilities. A fixed degree loses only polynomially
many choices of projection itself.

For example, suppose F pairwise distinct marked target constructions
have degree-three spherical lifts with at most N tetrahedra. If their
intrinsic input is recoverable from the marked target and its projection,
then the number of underlying unmarked sphere triangulations of size at
most N is at least F/exp(O(N)); the polynomial size and projection losses
are absorbed. There is no need to fix a single target triangulation.

## 4. What the lemma does not permit

The entire simplicial projection must still exist on the final source
face table. A branched lift followed by an arbitrary source
retriangulation, deletion of its projection data, or replacement of only
some sheet charts need not retain such a map. In particular an active-sheet
local saving cannot use this inverse unless the unchanged sheet charts
still map simplicially to one common target chart, or a separate intrinsic
decoder is supplied.

The fixed-target flag propagation used in
[the original branched lower bound](../branched-lower-bound.md) bounds
maps to one specified base. The block-system viewpoint also occurs in
[the flag-quotient obstruction](barycentric-monodromy-obstruction-to-small-quotients.md).
The additional point here is the quantitative overgroup bound, including
varying targets and nonregular branched projections.

Independent audit: the words agent checked the characteristic-chamber
equivariance, target reconstruction and fixed-transversal overgroup count.
