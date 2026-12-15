# Two independently movable sets of root slots on a factorial family

There are \(2m\) angular blocks, in the order \(L_0,\dots,L_{m-1},R_0,\dots,R_{m-1}\). Pair \(L_i\) with \(R_{\pi(i)}\) for an arbitrary permutation \(\pi\). The construction below has \(p=48m\) red sites and has a [disk exterior](realizing-connected-red-diagrams-by-disk-exteriors.md) using \(192m\) tetrahedra. It keeps track of the arbitrary pairing after two planar modifications. The exact group criterion involves \(m\) generators and the cycles of a single permutation.

## The ungated maps

Number six stars in each angular block by \(0,\ldots,5\), and give each star four sites \(t=0,1,2,3\). Each star's first two sites belong to a common red root \(z\), in order of star around that root, with 0 before 1. Pair the stars *within* each angular block by \(H=(0\,1)(2\,5)(3\,4)\). The paired stars \(s,s'\) have a common private red vertex with rotation \((s_2,s_3,s'_2,s'_3)\). Write \(R\) for the resulting rotations. In particular the \(12m\) stars are distinct from the \(6m\) private red vertices. Write \(\phi=(1\,3)(2\,4)\). The involution \(\rho\) sends star \(s\) to \(\phi(s)\) in its \(\pi\)-paired angular block, and conversely. Define
\[
       Q(s,t)=(s,t+1\bmod4),\qquad A(s,t)=(\rho s,3-t).
\]
The two coloured maps \((R,Q)\), \((R,A)\) are connected and planar for every \(\pi\). For the first, the little graph for one private vertex consists of two four-valent stars joined by doubled spokes to \(z\) and to the private vertex. Each bundle has its compatible opposite orders under the rotations \(R^{-1},Q\). The two occurrences of each private vertex make the noncrossing pairs \(H\) at \(z\), so the pieces fit in the plane. For the second, \(A\) joins each private slot directly to a root slot. Each private vertex thus has four edges to \(z\), two from each of a pair of star positions. These pairs at \(z\) are \(H'=\rho H\rho=(0\,3)(1\,2)(4\,5)\) in each angular block, also noncrossing. The reversal \(3-t\) gives the compatible slot orders. As a check on the face calculation, for exterior target slots \((s,0)\) the outer face of \(QR^{-1}\) sees star positions \(0,2\) in each block in reverse angular order. The outer face of \(AR^{-1}\) sees positions \(0,4\) in reverse order. These statements follow by alternately following the predecessor at a red vertex and the star rotation or paired edge. At the root the outer corner enters a star at the beginning of an outermost interval of the respective pairing. The maximal intervals of \(H\) are \([0,1],[2,5]\); those of \(H'\) are \([0,3],[4,5]\).

## Exact group after the two modifications

Choose independent noncrossing permutations \(\tau,\theta\) in the **forward** angular order of the corresponding exposed slots, fixing all other sites. The allowed slot sets are \(t=0\) at star positions \(0,2\) for \(\tau\), and \(t=0\) at positions \(0,4\) for \(\theta\). Replace \(Q\) by \(\tau Q\) and \(A\) by \(\theta A\). Each selected slot belongs to a different original star or paired edge. Thus postcomposition reduces the corresponding number of vertex cycles by the transposition length of the modification. On the common outer face the same noncrossing modification splits that face the maximum number of times, preserving planarity. Connectivity is unchanged since the modifications move only root sites.

Read \(\tau,\theta\) also as permutations on the \(12m\) star labels. The alternating return \(U'=(\theta A)^{-1}\tau Q\) coincides with \(AQ\) away from \(t=3\); on the sites \(t=3\) it sends \(s\) to \(\rho\theta^{-1}\tau s\). In particular the unaffected 0-to-2 and 2-to-0 steps meet \(z\) and all private red vertices, so \(\langle R,U'\rangle\) is transitive. Root the red presentation at \(z\). The old 0/2 cycles give trivial words. The cycles at slot 1 are the \(\rho\)-pairs and give \(g_{v_{\rho s}}=g_{v_s}^{-1}\), where \(v_s\) is the private vertex incident to \(s\). The other cycles read the positive letters \(g_{v_s}\) in order of \(\rho\theta^{-1}\tau\).

Since \(H,H'\) together connect all six labels within a block, the slot-1 relations identify **all** left-block private generators with one generator \(x_i\), and **all** private generators on its paired right block with \(x_i^{-1}\). There is no further relation at slot 1. The resulting actual presentation therefore has one generator \(x_i\) per matched block pair. In each cycle of \(\rho\theta^{-1}\tau\) use \(x_i\) at a left star in \(L_i\) and \(x_i^{-1}\) at a right star in \(R_{\pi(i)}\). The group is trivial exactly when this red diagram gives a sphere under the disk-exterior construction.

With both modifications equal to the identity the group is \(F_m\). The same radial construction on a single alternating \(H,\rho\) circuit with \(k\) private vertices gives the relation \(x=x^{(-1)^k}\) at slot 1; slot 3 duplicates it. This follows by propagation along the circuit, reversing the exponent at each paired edge. For example order \(2k\) stars at the root, pair adjacent stars by \(H\), and pair opposite stars by \(\rho\), with \(k\) odd. Then \(H'=\rho H\rho\) is also a cyclically adjacent matching and the red group is \(C_2\). This realizes torsion with two planar maps. A joint sphere construction using the large factorial family still needs relations that suffice on enough paired blocks.

## Certificates at every permutation through nine blocks on each side

For each pair \(L_i,R_{\pi(i)}\) choose either direction, writing \(b_i\) for the source block and \(d_i\) for its mate. Pick distinct midpoint blocks \(u_i\) among all \(2m\) blocks. In the first modification swap the exposed 2-slot of \(b_i\) with the exposed 0-slot of \(u_i\). In the second swap the exposed 4-slot of \(d_i\) with the very same 0-slot of \(u_i\). If these two sets of chords are each noncrossing, they are valid simultaneous gates. For the selected source star \(s=(b_i,2)\), the site \(\theta^{-1}\tau s\) is exactly \(\rho s=(d_i,4)\). Hence the cycle permutation fixes \(s\) and the full presentation has the singleton relator \(x_i^{\pm1}\). This is a certificate of triviality of the group for every pair of such chord systems.

The [exhaustive search](census_two_exposed_root_gates.cpp) tested all block permutations and all necessary directions and distinct midpoint choices until a certificate was found. In either angular slot set the chord joins position \(2b+1\) to \(2u\) in the induced cyclic order. It tests ordinary endpoint interleaving in each order. Compile with a C++17 compiler and run with the largest size as the only argument.

A second test leaves one block pair \(k\) out of the singleton construction. Extend each gate by at most one additional transposition on unused exposed slots. The extensions preserve every existing singleton. The group is now cyclic, generated by \(x_k\), and its *exact* order is the gcd of the integers
\[
  e_C=\#\{s\in C:s\in L_k\}-\#\{s\in C:s\in R_{\pi(k)}\}
\]
over the cycles of \(F=\rho\theta^{-1}\tau\), with gcd zero denoting the infinite cyclic group. Indeed, quotienting by the available singleton relators leaves the actual words \(x_k^{e_C}\). Slots at star positions 1, 3 and 5 contribute only unchanged two-cycles with cancelling letters, so the computation keeps positions 0, 2 and 4. A gcd of one certifies the sphere. The program tries this test whenever the direct search fails. It takes the first partial singleton assignment for each possible omitted pair and enumerates every allowed additional transposition in either gate.

| \(m\) | Block permutations | All generators killed by singletons | Additional cyclic certificates |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 0 |
| 3 | 6 | 6 | 0 |
| 4 | 24 | 24 | 0 |
| 5 | 120 | 120 | 0 |
| 6 | 720 | 720 | 0 |
| 7 | 5,040 | 5,040 | 0 |
| 8 | 40,320 | 40,320 | 0 |
| 9 | 362,880 | 362,857 | 23 |

Recovery does not require marking the chosen midpoints. The large root is distinguished by its degree. Among its two slots in each star, the 0-slot is characterized by a root-to-root step of the modified \(Q\). The next three sites on the star are still found by following this permutation. The modified \(A\) sends the 0-slot of \(s\) to the **unchanged** 3-slot of \(\rho s\). Thus one recovers the circularly ordered star list and its full involution. Choosing the start of the left bank and the six-star grouping has at most \(12m\) possibilities in this circular list, and forgetting the tetrahedron colours and shores costs at most 48. The encoding of red triples in the disk exterior recovers \(A\) and \(Q\) from the transported table. The finite counts concern distinct recoverable block permutations up to this polynomial loss.

For \(m=9k\), arrange groups of nine left blocks in order and place their corresponding groups in reverse order on the right. The two arcs of the circle occupied by any two such pairs of groups do not alternate. Thus arbitrary certificates chosen separately in the \(k\) groups are simultaneously noncrossing, giving at least \((9!)^k\) successful recoverable assignments. The class certified by these specific singleton chords has at most exponentially many block permutations: each modification is a noncrossing diagram on \(4m\) exposed slots, and each common midpoint and its two mates explicitly encode a paired left/right block. The full cycle presentation allows arbitrary noncrossing modifications on both exposed sets and does not require this particular certificate.

The [native verifier](verify_two_exposed_root_gates.py) constructs the two red maps for every permutation through size four and compares the reduced presentation against the full red group, before and after gating. For all three permutations in sizes one and two, it also constructs the actual tetrahedra and compares native Regina homology and sphere recognition in both states.
