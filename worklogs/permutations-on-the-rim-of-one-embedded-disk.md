# A permutation on the rim of an embedded disk in a sphere

Let the temporal polygon have vertices \(P_0,\ldots,P_{m-1}\) and the spatial polygon have \(s\) vertices, including a distinguished dummy \(D\) and a path of numbered sites \(A_1,\ldots,A_k\). Assume \(3\le m\le k<s\), with indices on the first polygon taken modulo \(m\). For every injection \(f:[m]\to[k]\) there is a triangulated sphere with exactly \(m(s+4)\) tetrahedra containing both the numbered path and an embedded disk with rim
\[
P_0,A_{f(0)},P_1,A_{f(1)},\ldots,P_{m-1},A_{f(m-1)},P_0.
\]
A single root and direction on each marked order read the injection.

Start with the polygon join, a triangulation of \(S^3\) with \(ms\) tetrahedra. Slit along the embedded disk \(D*C_m\), then fill with the cone from a fresh \(W\) on the doubled disk. This inserts a ball with \(2m\) tetrahedra. The rim stays in place, and there is exactly one true \(WP_i\) and a face \(WP_iP_{i+1}\) on every temporal edge. The original numerical path survives.

Each true \(E_i=P_iP_{i+1}\) has both \(W\) and the selected \(A_{f(i)}\) in its edge link. Perform a native \(0\to2\) between those two faces. It creates two tetrahedra sharing the two triangles \(WP_iA_{f(i)}\) and \(WA_{f(i)}P_{i+1}\). Their common diagonal is the new true \(WA_{f(i)}\). A move on another temporal edge leaves these triangles and the relevant \(WP_i\) untouched. Thus the \(2m\) triangles form the cone from \(W\) on the displayed rim: consecutive rows use the same genuine \(WP_i\). Distinctness of the scheduled sites makes all rim vertices distinct, so this is an embedded disk. Both types of move preserve the sphere.

The numerical path and the disk, each with one directed origin, use a fixed palette on actual faces, edges and flags. There are therefore at most \(\exp(O(N))\) such decorations on any \(N\)-tetrahedron sphere. In particular, for \(m=k\), a family of \(k!\) permutations with these same two marked orders in spheres of at most \(T(k)=o(k\log k)\) tetrahedra would give \(\log S_N/N\to\infty\) along a subsequence after removing the markings and pigeonholing the size. It even suffices to retain just the two ordered paths or cycles on the shared sites, without the disk interior. The single-sweep volume above is quadratic for \(m=k\).

The [face-table verifier](verify_synchronized_temporal_writes.py) traces both sides of the disk, counts the true edges along its spokes and boundary, and recognizes the completed spheres. The [open-book construction](two-hamilton-orders-one-sphere-page.md) realizes pairs of Hamiltonian orders with other geometric markings.

## A collision after two synchronized sweeps

In a variant with a separate seven-station register at each of four rows, fix the first sweep at \((1,5,2,6)\). For the second sweep take \((j,1,6,2)\), where \(j\) is any of the six unused first-row stations. All six choices yield isomorphic 244-tetrahedron spheres. An isomorphism can also preserve the eight ordered row edges that record the two sweeps.

The 168-tetrahedron starting table includes the four records of the first sweep and the new centre for the second. Four pillow insertions create the new records. Folding the two faces through each target restores the working edge and separates that target into two vertices. Two disjoint disks each meet one copy of every target on their rims. Pairing the boundaries of their slit neighbourhoods identifies corresponding target copies. The replay then cuts a nonseparating eight-triangle sphere, caps both sides and contracts the central edge on the side containing the unused stations. Sphere recognition and the cyclic links of the eight archive edges verify the topology and both sets of incident material vertices. Finally the replay applies a tetrahedron isomorphism to each entire output table and checks equality of all face pairings and all eight marked rails.

The records identify the chosen materials while the input station flags are available. Forgetting those flags sends all six original first-row positions to the same marked isomorphism class. [Starting face table and flags](fixtures/two-sweep-lens-selector.json) · [Six isomorphisms and recognition checks](verify_two_sweep_lens_collision.py)

## How much relative order a repeated write needs

Suppose a fixed number \(m\ge2\) of paths each carries \(k=b\ell\) numbered stations, and a job records one previously unused station on each path. There is a family of exactly
\[
                         (\ell!)^{b(m-1)}
\]
distinct **unordered sets of jobs** even if all rows must agree on every comparison between jobs fewer than \(b\) positions apart.

Partition each numerical path into the same \(b\) consecutive bands of size \(\ell\). Use bands \(1,\ldots,b\) in that order and repeat for \(\ell\) rounds. On each path and within each band independently, use its stations in any order. Jobs fewer than \(b\) positions apart are in different bands, so their comparison agrees on all paths. Within a band, forgetting time leaves an arbitrary perfect matching of the first row to each of the other \(m-1\) rows. These matchings determine the job set, and different bands have disjoint numerical supports. This proves the displayed count even when successive visits to a band cannot be distinguished by time. For \(b=2\) the family alternates between low and high stations in every row.

The same count survives a stronger restriction. Set \(b=2L\) and in each period visit the upper \(L\) bands in increasing order, then the lower \(L\) bands in decreasing order. Each new station is either above every one of the preceding \(L\) stations on its row or below every one of them. Indeed, earlier stations from the same run lie strictly behind it in the indicated order, and all the others in the window belong to the opposite half. For \(L=2\) this is the cyclic band order \(1,3,4,2\), up to a choice of origin.

Consequently, a uniform sphere construction that realizes this family in at most \(C_m k\) tetrahedra, with a fixed palette recovering the paths and job sets, would suffice whenever \(\ell\to\infty\). The logarithm of the displayed count divided by \(k\) is \((m-1)(\log\ell-1+o(1))\). Removing the palette and selecting one exact tetrahedron count cost \(O_m(k)\) in the logarithm. In particular taking \(\ell\) as slowly growing as an iterated logarithm would suffice. The geometric requirement is access to the prescribed bands on successive jobs, including a return to a previously visited band, with the numerical orders still recoverable in the output.

## Preserving the original numbered paths through three writes

A change to the initial books preserves a physical order. In a row with poles \(P,Q,D\), let \(A_0,\ldots,A_{k-1}\) be its stations. Each station has two copies of the tetrahedron \(PQDA_j\). The outgoing copy of station \(j\) meets the incoming copy of \(j+1\) across \(PQD\). A \(2\to3\) move on that face introduces the edge \(A_jA_{j+1}\). The \(k-1\) moves have disjoint tetrahedron interiors because the incoming and outgoing copies at each station are different. Their replacements retain the boundary faces \(PDA_j,QDA_j,PQA_j\). The resulting ordered path costs exactly \(k-1\) additional tetrahedra per row.

Here is a three-write example with four rows and seven stations per row. The table gives the actual stations seen on the four new archive edges after each job. The station identities come from the same numerical paths at every stage.

| Job | Stations on its four archive edges | Tetrahedra |
| --- | --- | ---: |
| 1 | 5, 4, 6, 5 | 184 |
| 2 | 1, 0, 1, 2 | 268 |
| 3 | 3, 2, 3, 4 | 352 |

The verifier starts at the first output and reconstructs both later writes. In the final sphere it checks that the 28 numerical vertices are distinct, that all 24 consecutive numerical edges exist, and that each of the 12 archive edges has exactly the indicated station from its row in its link. Specifying the four directed paths and the three four-tetrahedron caps identifies the jobs in this example. The checks retain the cap flags from one operation to the next. [Starting table and exact face flags](fixtures/registered-numerical-path-sweeps.json) · [Native replay and sphere recognition](verify_registered_numerical_path_sweeps.py)

Opening the clock fan for job 2 splits its old central vertex into two. In each row the triangles from one daughter to both poles and a numerical station exist precisely for stations up to and including job 1's choice. The other daughter gives the complementary inclusive upper interval. Job 2 uses the lower interval in all four rows. Job 3 uses a numerical donor off the working edges, with a separate vertex supporting the clock fan. Thus retaining the numbered paths permits a later return to the interval between two previous choices. Counting an asymptotic family would require control of the common donor intervals as the number of jobs grows, or a separate way to read additional chronological information.
