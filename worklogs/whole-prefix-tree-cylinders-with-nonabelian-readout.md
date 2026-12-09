# Whole-prefix cylinders with nonabelian readout

This is a relative geometric compression lemma. It reuses an ACTUAL
embedded prefix carrier, rather than treating an algebraic shared word
as though its geometric realization were already supplied.

## Whole-tree relative lemma

Let Q be an embedded rooted tree in a handlebody V, with a framed regular
neighbourhood N(Q). Supply the actual outside frontier chart with S
cells, including all endpoint port disks. Its framing is an orientable
ribbon thickening R of Q, hence a disk, with N(Q)=R times I up to rounded
corners. The middle R is a proper disk cutting N(Q) into two balls.
Assume its rim is supplied in the frontier at O(S) cost. Unrelated
protected data are outside the interior of N(Q).

There is one root port, and designated terminal ports on leaf stubs of Q.
Internal query locations can be made leaves by private short stubs.
Give n ordered root endpoints and n terminal endpoints. Require their
pairing to be noncrossing on boundary(R), with the actual prescribed
port orders. Equivalently, the root order is compatible with the plane
tree's terminal order, using the indicated reversal at the root port.

Then all n disjoint strands following their prescribed root-to-terminal
tree paths can be carried as marked edges in a relative replacement
of N(Q) using

    O(S+n)

tetrahedra. The bound does not contain the sum of the lengths of the
n expanded tree paths.

Draw the n disjoint proper arcs in R. Their endpoints and the existing
rim subdivision have O(S+n) total size. Cutting R along the arcs gives
polygons whose combined perimeter is O(S+n), so triangulate them with
that many triangles. Extend endpoint subdivisions through their port
diameters and the adjacent fixed frames at linear cost. Cone each of
the two balls bounded by this disk and its supplied outside hemisphere
from a private interior vertex. This retains the actual frontier maps
and contains every requested arc as edges. Glue back the unchanged
exterior of N(Q).

No intermediate tree-edge cross-section is retained as a marked wall.
Such walls would repeatedly subdivide every parallel strand and can
reintroduce the sum-of-expanded-paths cost. The construction replaces
the whole tree neighbourhood at once; only its real external frame
and its terminal identifications are fixed.

## Exact nonabelian meaning

Choose reference paths outside the replaced ball to read endpoint paths
as elements of the ambient fundamental groupoid, or as based words in
pi_1(V) after adding fixed endpoint whiskers. Each constructed strand
is homotopic relative endpoints inside N(Q) to its unique Q path.
The relative replacement is a homeomorphism fixed on the entire outer
frame. It consequently preserves those groupoid elements exactly,
not merely their homology classes.

For a rooted CHAIN gamma with one exit stub at each of its successive
stations, put all stubs on the same prescribed side of its ribbon.
Their plane order is chronological. A correspondingly ordered root
bank therefore carries all prefixes of gamma in O(S+n) geometry. If
gamma reads a nonabelian word a_1 ... a_L, the strand ending at its
rth station reads the prefix a_1 ... a_r, with the fixed endpoint
whisker convention. Their potentially quadratic sum of expanded word
lengths is irrelevant to this local meshing cost.

This is reversible at the level of marked paths and their endpoint
frames: reversing the relative chart change restores the old common
cylinder and all its path classes. There is no free strand permutation
at a branch. A different root order requires a separately supplied
registration; the lemma does not silently reorder it.

## What the lemma pays for in the doubled-leaf problem

The [linear first disk system](linear-first-disk-system-for-doubled-leaf-matchings.md)
leaves an actual spotted sphere after cutting one handlebody. If a
nonabelian prefix scan is supplied as an embedded chain or ordered
tree in the rear handlebody with a small physical frontier, this lemma
copies all its prefixes without charging that frontier per copied word.
One may preserve the existing paired-spot data outside the replacement.

Two inputs are still required before applying it to that source:

1. The actual chain/tree and its relative frontier must be constructed
   at the claimed cost. A short word in abstract free generators does
   not by itself price the arcs accessing those handles.
2. The endpoint path classes and their joining rule must be the ones
   required by the complementary disk system. An integral signed
   prefix vector is not enough to identify its nonabelian lift.

The local lemma genuinely removes expansion of already shared physical
prefixes. It does not establish either input, and it does not assert a
new global filling bound for the factorial leaf-matching family.
