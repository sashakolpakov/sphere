# Audit: native surfaces and separate-first-return sphere completions

The proposed universality reduction passes with two explicit conventions:
nonregular cells are handled in their parameter disks, and the retained
data are the three SEPARATE first returns of A,B,D on identity slots.
They are not the first returns of D,A^(-1)D,B^(-1)D.

Every N-tetrahedron sphere produces an odd-even matching pi on a fixed
alternating Hamiltonian cycle, with an O(N)-tetrahedron spherical
separate-return completion having connected planar (0,A,B) anchor.
At each pi there are at most exp(O(N)) native input triangulations.
This is a universality statement, not a count of the successful pi.

## Counts and the inverse

The [native Heegaard map D](../sphere-surface-map-encoding.md), at
g=N+1, has V=3g, E=6g, F=g+2 on a genus-g surface. Its finite
red/blue marks and root reconstruct the paired stacked-ball boundary
record and hence the original triangulation.

Delete from D* the 3g-1 edges dual to a primal spanning tree of D.
The result H retains all g+2 dual vertices, has 3g+1 edges, and is
connected with one disk face. In tree order each deletion merges
two distinct disk faces. This argument retains all occurrences in
the presence of loops, parallel edges or repeated face corners.

Subdivide each H-edge once, with old vertices coloured 1 and new
vertices coloured 2. The resulting bipartite unicellular map has
n=6g+2 edges. Cone its parameter face from one colour-3 vertex.
Its boundary has 2n edge occurrences, so the closed surface S_pi
has 2n triangles. In the dual, the cone-radial colours form one
alternating Hamiltonian cycle; the third colour matches odd to
even positions. A root and orientation specify pi on n positions.

From pi recover S_pi, delete the cone centre and suppress precisely
the colour-2 vertices to recover H. The 3g-1 deleted edges of D*
are disjoint arcs in its cut disk. Their ordered endpoint placements
among O(g) boundary corners and their noncrossing pairing cost
exp(O(g)). Shared actual endpoints are handled by separate corner
occurrences. These arcs recover D*, and finite red/blue marks recover
D and the native input. Thus the multiplicity at pi is exp(O(N)).

## Actual ambient chart and the disk replacement

A linear ambient chart can be built directly from the native
Heegaard diagram. Subdivide each D-edge once and cone each D-face
from its centre. The O(g)-cell surface chart contains each D*-edge
as exactly two edges, and therefore contains the required once-
subdivided H. Thicken the surface, attach its actual native red
and blue disk systems on opposite sides, and cone the resulting
spherical components. Disk fans and collars cost their actual
boundary lengths, whose total is O(g). These are the native
fillings, so the ambient manifold is the input sphere.

Cut this surface along H to an abstract disk F. Its old mesh and
the desired one-centre fan have the SAME boundary subdivision.
Triangulate the boundary of F times [0,1] with these two meshes
on its ends and compatible diagonals on its vertical rectangles.
Cone that two-sphere from an interior point, at O(g) cost.

Only then identify vertical rectangle pairs by the H-side maps,
preserving the interval coordinate. This quotient is literally
the surface product collar, including all repeated vertex and edge
occurrences. Side diagonals can use each H-edge's fixed 1-to-2
orientation. Perform this construction on both sides relative to
the old outer collar. The central surface is now the exact S_pi,
unsubdivided, in an O(N)-tetrahedron ambient sphere.

In particular the closed face of H is never treated as an embedded
closed disk. All coning is in parameter balls before the prescribed
side identifications. The resulting repeated global incidences
are legitimate generalized triangulations of the product quotient.

## Relative four-colouring

Retain S_pi's colours 1,2,3, and colour every other vertex with any
of these colours. Subdivide each monochromatic physical edge once,
giving its midpoint a different colour. Each old triangle boundary
is now a properly coloured polygon of length at most six.

Such a polygon has a linear tricoloured disk filling: remove an ear
whose three vertices have distinct colours whenever possible. Its
new diagonal remains properly coloured. If no such ear exists,
the boundary alternates two colours, and a fan vertex of the third
colour finishes it. Use the same physical-face filling on both sides.
Already tricoloured S_pi triangles stay unchanged.

Cone each old tetrahedron's resulting boundary from a private
colour-0 vertex. This uses O(1) cells per old tetrahedron, fixes
S_pi exactly, and makes every tetrahedron properly four-coloured.
The face fillings are parameter disks; repeated global corners
cause no ambiguity. Every new triangle has three distinct colours
at its own corners and every tetrahedron has four.

## Surface returns and the correct anchor

Normalize colour 0 to the identity matching and mark the identity
slots dual to S_pi triangles. Around an S_pi edge, its complementary
two-colour cycle meets the selected surface at exactly the two
adjacent triangles, since the surface is embedded and two-sided.
Thus the separate return of the corresponding A,B or D exchanges
those two marked slots. The three returns recover the surface's
three fixed-point-free involutions.

The opposite-0 anchor is generally disconnected: colour-0 vertices
occur on both sides. The desired connected anchor is instead the
opposite-D anchor (0,A,B). The next exact normalization supplies it.

## D-dipoles preserve all three separate returns

The selected A/B return graph is Hamiltonian, so all marks lie in
one component of the full (0,A,B) graph. If this anchor is disconnected,
choose a D-edge joining different components, say D(i)=j from black
i to white j. The two identity slots i,j lie in different components,
so at most one is marked.

Cancel this proper colour-D 1-dipole. It preserves the sphere and
removes two tetrahedra. Its two identity edges fuse into one from
black j to white i. Call this new slot h and transfer the unique
mark to h when present.

For X=A or B, the old cycles through i and j are distinct. Write
them as (i,i1,...,ir) and (j,j1,...,js). The new cycle is

    (h,j1,...,js,i1,...,ir).

At most one old cycle contains marks, so concatenating the unmarked
other cycle preserves its exact marked first return. This includes
a mark transferred from i or j. In D, the consecutive pair i,j
simply becomes h; because at most one was marked, its marked cyclic
order is also unchanged. All other cycles retain their marks.

The move joins the two anchor components. Iterating over a tree
in the D-adjacency graph makes the anchor connected without increasing
size, while preserving all three separate returns. Its planarity is
the spherical link of the remaining colour-D vertex. The topology
uses the usual [proper complementary-residue dipole move](../positive-dipole-descendants.md#the-attachment-sites-of-a-proper-dipole).

After normalization the marked slots need not still form an embedded
surface. Their exact separate-return decoder suffices. First return
does not commute with products, so the full-rank test for selected
returns of D,A^(-1)D,B^(-1)D must not be applied to these three
separately retained involutions. With that distinction, the counts,
relative mesh, colouring, normalization and multiplicity all pass.
