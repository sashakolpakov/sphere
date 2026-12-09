# A standard filling of the alternating three-disk surface

This supplies a topology repair for a particular simultaneous-hub interface. It does not yet give the incremental mesh bound or preserved daughter charts required by the lower-bound construction.

Take three oriented disks D_A,D_B,D. Around D mark disjoint boundary intervals in the cyclic order

    A_1,B_1,A_2,B_2,…,A_m,B_m.

Glue the A intervals to m intervals on D_A in the opposite cyclic order, and the B intervals similarly to D_B, using orientation-reversing interval maps. Keep the remaining boundary intervals free. The connected oriented surface F has Euler characteristic 3−2m and one boundary component: in the ribbon graph replacing the disks by vertices, the boundary walk uses all 4m half-edges (after four steps its A index decreases by one modulo m). Hence F has genus g=m−1.

Cap its boundary by one disk to obtain the closed surface Σ_g.

## Two complete disk systems

For 1≤i<m take α_i along the cycle through adjacent A_i and A_(i+1) seams, joining them once in D_A and once in D. Define β_i using B_i,B_(i+1), D_B and D. Parallel tracks in a shared seam separate neighbouring curves of one family. The α curves are the g inner boundary classes of the planar A-only two-disk subsurface; the β curves have the analogous description. Thus each family is disjoint.

Each family is homologically independent. In the three-vertex ribbon spine, the α classes have independent edge vectors A_i−A_(i+1), and the β classes use the corresponding B vectors. Capping the sole boundary does not change H_1. Each family of g disjoint curves is consequently a complete cut system on Σ_g.

Choose the joining arcs in D as adjacent chords of its alternating seam order. Their only intersections are

    α_i with β_i,             1≤i≤g,
    α_(i+1) with β_i,         1≤i<g,

one in each listed pair. All remaining arcs lie in the separate disks D_A,D_B. Slight parallel separation at repeated seam intervals preserves this pattern. There are 2g−1 intersections for g≥1; at g=0 both systems are empty.

Let H_A and H_B be the handlebodies with these complete meridian systems, glued by their common marked Σ_g. In the group presentation using the α meridians, β_g gives x_g^±1. Each preceding β_i gives a two-letter relator using x_i and x_(i+1), each once with some sign. Backward elimination kills every generator. The closed orientable manifold is S³ by the Poincaré theorem. This uses the actual complete curve systems, not unimodularity alone.

Glue H_A and H_B along F only, leaving the two cap disks on the boundary. The result is a 3-ball: it is the preceding S³ cut open along the cap disk, equivalently the complement of an open regular neighbourhood of that disk. Its boundary is the union of the cap disks along ∂F.

## Mesh scope

If the prescribed free boundary subdivisions have total size L, a surface triangulation adapted to these curves and seams has O(m+L) cells. The arcs in D have O(m) crossings, and the other disk drawings are planar. Thickening, attaching meridian disks and capping spheres gives an O(m+L)-tetrahedron filling. The two outer cap disks can have specified fan triangulations with identical labelled boundary maps.

This is a total-size bound. It does NOT show that an existing suspension-like chart can be repaired with only O(m) extra tetrahedra when L is large. It can change the internal triangulations of all three disks, and does not retain coherent cone centres behind the daughter mirrors. Repeated use in the counted family still requires a relative table preserving long old strips, a subentropy total cost, and a composable daughter interface. The physical application must also verify the stated alternating seam order and occurrence maps.
