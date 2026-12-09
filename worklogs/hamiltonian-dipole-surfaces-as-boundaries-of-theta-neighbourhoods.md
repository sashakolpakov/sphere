# Exact sphere-extension cost for a factorial family of Hamiltonian dipoles

Fix g>=1 and a permutation s of 1,...,g. On n=2g+1 letters
0,a_1,b_1,...,a_g,b_g use the two returns

    u=(0,a_1,b_1,...,a_g,b_g),
    v=(0,b_s(1),a_s(1),...,b_s(g),a_s(g)).

The bipartite ribbon map has n parallel edges between two vertices,
with physical rotations u and inverse v. Its face order on the slots
in the return convention is

    v u^-1=(0,a_g,...,a_1,b_s(1),...,b_s(g)).

There is one face and the surface has genus g. Number this cycle as
the standard successor R. Then pi=u in these coordinates has pi
and R pi both full cycles. Fanning the face gives the
[three-involution source surface](universal-involution-first-return-sphere-extensions.md)
on 2n triangles. Let L_s be its minimum total sphere extension
slot count. The root 0 and named rotations recover the two orders
and s. The root choice costs at most 2g+1 in counting classes.

Let b(s) be the minimum triangulated ball size with g disjoint
proper strands between two ordered terminal lists, realizing s.
Use two disk diameters or two intervals on a boundary rim. The
ordered port includes the boundary chart. Strands may be knotted.
With absolute constants, L_s is comparable to g+b(s).

## From the ball to the closed dipole

Cap the tangle ball with a second ball. Near the two ends take
separate vertex balls and attach the g strands to them in their
given terminal order. Add one axial arc between the end balls
through the unused outside ball, just before the two named lists.
This uses standard end-disk collars and O(g) tetrahedra. The
resulting spatial theta graph has g+1 edges. Its regular
neighbourhood N has boundary of genus g regardless of knotting.

At each end of this boundary there is a sphere with one hole for
each tube. Choose one fan vertex, one spoke to the axial hole and
two to each other hole, in the prescribed terminal order. Use a
hemisphere fan to the stations, duplicating each ordinary spoke
close to itself. Continue the two spokes through each ordinary
tube as disjoint longitudinal tracks. Either assignment of two
stations on the end circles is possible on the annulus, by straight
tracks or a half-turn. Use a single track along the axial tube.
Prescribe rotations u and inverse v, reversing the local fan or
the terminal order convention where required. Each ordinary tube
can register a_i,b_i at both ends by its independent half-turn
choice. The resulting dipole has the stated rotations, so its
ribbon neighbourhood has genus g and one boundary. In the
ambient genus-g surface its complement is a disk by Euler
characteristic. Fanning it gives the actual closed input chart.

A derived neighbourhood of the tangle and end balls has O(b(s)+g)
cells. Edge tubes and subdivision-vertex links along disjoint
strands have linear total incidence. Install the two tracks and
the chosen half-turn through each tube by disk/annulus charts.
Rechart the complementary characteristic disk by a prism on each
bank. The [surface-to-extension construction](universal-involution-first-return-sphere-extensions.md)
then gives the exact separate returns with connected full anchor.
The g ordinary tubes also give a complete system of cross-sectional
meridian disks in N. Cutting them leaves two balls joined just
by the axial tube. Each meridian meets two local dipole tracks.
No condition on the topology of the exterior of N is required.

## From an arbitrary sphere extension to the ordered ball

The [linear geometric converse](universal-involution-first-return-sphere-extensions.md)
extracts an embedded closed dipole chart. Take its two vertex balls
and a thin tube about edge 0. Their union thickens an interval,
so the exterior in S³ is a ball. The trimmed a_i edges are disjoint
proper strands in that ball. On each vertex sphere the surface
traces the edge-direction circle, with its cyclic order opened
at the distinguished 0 gap. The two banks now give the prescribed
linear orders up to choice of circle orientation. Join the two
opened circles along the two flanks of the 0 tube if a common
terminal rim is desired. Forgetting the b_i marks and restoring
fan ports costs linear size. This proves b(s)<=C L_s, while
L_s>=2(2g+1) by its retained slots.

The [native involution-port reduction](expanding-theta-port-reduction.md)
gives at least S_N/exp(O(N)) distinct numbered permutations on
a common number g=Theta(N) of stations with linear-size ports.
Opening the axial tube gives the two-list ball convention above.
Thus this explicit paired-letter dipole family already detects
superexponential sphere growth, with polynomial loss for its cyclic
root and exponential loss for forgetting marks on a sphere. The
generic full lift remains O(g log(g+1)). Proving a subentropy cost
on a sufficiently large subfamily would give the lower bound.
