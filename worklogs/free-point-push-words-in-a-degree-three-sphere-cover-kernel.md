# Free point-push words whose degree-three covers remain spheres

There is an explicit nonabelian source of marked degree-three branched
covers with total space S^3. It supplies an unconditional sphere
certificate for every word; the subentropy triangulation cost is still
missing. This is a different topological certificate from an unproved
completion of a handlebody presentation.

## The local disk calculation

Let a disk contain exactly two simple branch points with distinct
transposition monodromies a,b in S_3. Its connected three-sheet cover F
has Euler characteristic 3-2=1. The boundary monodromy ab is a three-cycle,
so F has one boundary component. Hence F is a disk.

For one choice of half-twist orientation, the Hurwitz action is

    (a,b) -> (b,bab) -> (bab,a) -> (a,b).

Thus the cube of this half twist preserves the ordered monodromy tuple.
It has a lift which is identity off F and on its boundary. That lift is
isotopic to identity relative to the boundary because F is a disk. Its
square, the sixth power of the half twist, is pure downstairs and has the
same property upstairs.

This is the usual local three-half-twist covering move; the preceding
disk proof is sufficient here. A published statement with the distinct
transposition hypothesis is Hosokawa--Nakanishi, Proposition 4,
[On 3-fold irregular branched covering spaces of pretzel knots](https://ir.library.osaka-u.ac.jp/repo/ouka/all/9996/ojm23_01_13.pdf#page=4).

## A free family, not a cyclic twist parameter

In a larger disk put one moving point q_0 and g fixed points q_1,...,q_g.
Choose the standard based meridians with monodromy

    q_0: a=(12),       q_j: b=(23),  1<=j<=g.

Let P_j be the pure point-push in which q_0 goes once around q_j, with
all other points stationary. Choose the usual access arcs giving a free
basis of the punctured disk. Equivalently P_j is the square of the half
twist supported near the access arc joining q_0 to q_j. The local two
monodromies are distinct: transport past fixed punctures conjugates a
only by powers of b, and neither a nor bab equals b.

By the local calculation,

    K_j=P_j^3

preserves the complete monodromy and lifts to a homeomorphism isotopic to
identity relative to the boundary of the global covering surface. The
isotopy is supported in the disk above its two-point support. This remains
true although supports for different j overlap.

The point-pushing subgroup is the free group on P_1,...,P_g: it is the
fundamental group of the disk with the g stationary points deleted.
For completeness, forgetting q_0 is a configuration-space fibration with
this punctured disk as fibre. Ordered configurations in a disk have
vanishing second homotopy group, inductively by this same fibration and
the asphericity of punctured disks. The homotopy exact sequence therefore
injects the fibre's fundamental group into the pure braid group.
A reduced word in the
powers P_j^3 is still reduced in that free basis. Consequently the K_j
freely generate a free subgroup. In particular the g^r positive words

    K_(j_1) ... K_(j_r),       1<=j_l<=g,                (1)

are distinct as based relative braids. Their lifted mapping classes are
all trivial.

## A fixed spherical closure for every word

Start with a split two-component unlink, with the two meridians sent to
a and b. Its connected irregular three-sheet branched cover is S^3.
Here is a direct verification: take separate balls about the two unknot
components. In the active pair of sheets, the cover of each such ball
is S^2 x I; the other sheet contributes a ball. Gluing these pieces joins
three initially separate punctured spheres along the sheet-graph edges
12 and 23. That graph is a tree, so the result is S^3.

Arrange one braid box so that the a-component meets it once and the
b-component meets it g times in parallel vertical arcs. This can be done
with O(g) fixed stock: outside the box close the b-arcs as the standard
(g,1) torus unknot, in a ball disjoint from the a-component. The extra
a-strand and its closure remain split initially. All b-strands have the
same monodromy, so this closing braid is compatible with the tuple.

Insert any braid (1) into this box. Each letter preserves the monodromy
and its lift is isotopic to identity on the covering surface, fixing the
boundary. The covered product box can therefore be reglued by an isotopy
without changing the covered closed manifold. Every resulting total
space is S^3. This argument does not require the varying branch link
downstairs to be an unlink.

## The intrinsic word record and the exact missing cost

Retain the actual braid-box boundary, its oriented ordered end charts,
the moving strand, and a full disjoint bridge-disk system for the g
stationary arcs. The disks are retained as surfaces, including their
crossings with the moving strand. A rooted boundary order identifies
their free basis with a fixed palette rather than g numerical colours.
Reading the based moving arc through these disks gives

    x_(j_1)^3 ... x_(j_r)^3 in F_g.

Thus the marked target recovers the word. Retaining only the stationary
boundary unlink would not justify this decoder: basis-conjugating motions
could then be unrecorded.

Suppose an actual triangulation of this marked target pair has at most

    B_g + a_g r                                             (2)

tetrahedra, with its branch link in the one-skeleton and all the above
marks as subcomplexes. Pulling up its tetrahedra costs exactly three times
this quantity. The [variable-base projection inverse](variable-base-branched-cover-inverse-by-chamber-blocks.md)
loses only O(N) projection choices for a fixed N-tetrahedron source, and
all fixed-palette marks cost exp(O(N)) choices. Therefore a construction
of (2) with a_g=o(log g), on all g^r words or a subfamily of logarithmic
size Omega(r log g), would give a superexponential sphere lower bound.
The arbitrary finite B_g can be absorbed by taking r sufficiently large
for each g.

No such bound (2) with a_g=o(log g) is established here. In particular,
the lifted local disk is allowed to forget the word only for the
topological sphere proof, not for the triangulation inverse. Replacing
it by an unmarked cone erases the data. Likewise an arbitrary tangle
with the same endpoints or the same homology is not a substitute for
the prescribed point-push braid and its retained disk crossings.

If one modifies only the active sheet charts, a separate check must show
that the final source still has a common simplicial projection; otherwise
the variable-base inverse theorem cannot be invoked. The safe unconditional
transfer is the complete degree-three pullback of an actual target mesh.

## A later factorial source needs fewer retained surfaces

There is also a full-word inverse with no stationary bridge disks:
the [one-punctured-page lemma](one-punctured-page-recovers-the-full-sphere-kernel-braid.md)
retains the axis, one rooted punctured page and the actual axis-meridian.
The based inclusion return on fundamental groups recovers the exact
Artin automorphism, hence the whole kernel braid. This weakens the
geometric retention requirement in (2) while preserving all g^r words;
it does not yet improve the access cost.

For independently repeated permutation blocks, the
[reference-and-variable class-two construction](factorial-tangle-orders-with-boundary-closures-and-no-bridge-disks.md)
retains ((g-1)!)^r records using actual boundary closures, with no full
interior bridge disks. Its relaxed ball realization only needs specified
commutator triple coordinates. The
[arbitrary-tangle exterior calculation](class-two-permutation-readout-for-arbitrary-stationary-tangles.md)
even permits knotted stationary arcs and a nonfree full exterior group.
Doubling a ball with these invariants gives the sphere directly. This is
a weaker geometric target than reproducing the entire braid here; its
subentropy mesh remains open.
