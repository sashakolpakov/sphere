# Oddly many copies of one binding lookup

Let a physical edge have an actual star represented by the ball J=[A,E]*C with C a cyclic t-edge link, t≥3. Each incident tetrahedron must contain the edge just once. Use one abstract vertex x_i for each link direction when forming the parameter ball, even when these occurrences have equal true names outside it. Glue back any pre-existing exterior boundary face maps only after the parameter construction.

Its boundary S is the bipyramid A*C ∪ E*C. The cycle

    A, x_0, …, x_(k−1), E, x_k, …, x_(t−1), A

is embedded and uses every parameter vertex once, for 1≤k<t. Let L and R be the two polygon disks it bounds in S. They meet along the entire cycle, and neither contains the core edge AE.

Use three copies J1,J2,J3. Glue the full R disks of J1 and J2 by the original corner maps, then glue the full L disks of J2 and J3. The first attachment joins balls on a boundary disk. After that attachment the L disk of J2 is still an embedded boundary disk. The second attachment therefore also gives a ball. Its parametrized boundary is L from J1 and R from J3, meeting along the same old cycle with their old corner maps. In particular every old boundary edge and vertex has its original occurrence partition. Iterating with alternating choices of disk gives arbitrarily many odd copies.

All copied vertices A,E,x_i are the respective same vertices across the stack, since all are on the Hamiltonian cycle included in every gluing. The AE cores remain distinct physical edges, and each one has its own copy of the cyclic direction word x_0,…,x_(t−1). Three copies cost an additional 2t cells. An original boundary fold among different x_i is restored by the copied outer boundary maps; this cannot identify two internal AE cores. This is a relative ball replacement in a closed triangulated manifold, preserving the ambient manifold.

## What is actually preserved at a port

At a direction x_i the star subdivision did not occur: all copied core triangles AEx_i are genuine faces. A boundary spoke Ax_i lying strictly inside one of L,R, however, need not be the same physical Ax_i in every copy. At a typical x_i where the Hamiltonian cycle follows two consecutive equatorial edges, Ax_i and Ex_i belong to opposite disk interiors. Thus the first copy can retain the exterior Ax_i there and the last can retain the exterior Ex_i without either retaining both old exterior directions. The Hamiltonian cycle edges themselves are common throughout. In particular, the three lookup circles can be used to create edges between **true** named tips independently. Applying a pending inverse switch that requires two specified exterior spokes on the very same rail requires a separate port analysis.

For a possible terminal pooling application, form an auxiliary selected class E at hub A using the refunded digons, first arranging a private unmerged data station next to each auxiliary. If the resulting AE degree is t=O(number selected), all three copies of those data stations cost only O(number selected). The material data names could be joined on one scratch AE rail without consuming another physical AE rail. This does not certify that all exterior AW pieces can subsequently be restored using the untouched copy. At a removed W-separator one needs actual same-rail AEW faces and actual shared EW side spokes; the boundary-spoke qualification above applies.

The [parameter verifier](verify_stacked_binding_stars.py) checks the sphere-boundary corner partitions, the circle degree at each private copy, equality of every rim vertex and the ball test (degrees 3 and 8 with three copies, and 17 with five).

Root independently checked the two disk attachments and the restoration
of the original parameter boundary. After attaching across R, the next
L is still a boundary disk; alternating these attachments proves the
claim for every odd number of copies. Every parameter vertex lies on
their common Hamiltonian boundary cycle, so its copies coincide.
No attaching triangle contains an AE core, so no two cores become
one physical edge. A homeomorphism fixing the parameter boundary
descends through its original external face maps, including old
boundary self-identifications. Root read and independently replayed
the verifier, obtaining the stated three-core and five-core balls.
The port caveat is essential: boundary-vertex equality supplies
neither a shared Ax spoke nor a shared Ex spoke in every copy.
