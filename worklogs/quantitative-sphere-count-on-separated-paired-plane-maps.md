# The unrestricted count on paired plane maps with a one-vertex separator

Let \(P_m\) count unrooted connected bipartite plane maps \(H\) with \(m\) edges, directed from the first colour to the second, and with a fixed-point-free involution pairing the edges. Identify paired edges respecting direction and write \(q:H\to Q\) for the quotient. Retain the oriented rotations, require both endpoint track maps to be componentwise planar, and impose
\[
                    \langle\!\langle q_*\pi_1(H)\rangle\!\rangle=\pi_1(Q).
\]
Also require that deleting some degree-two vertex separates \(H\) into two connected pieces each retaining at least \(m/3\) edges, and that every edge pair with disjoint endpoints has an edge in each piece. The separator itself is unmarked.

For the unrestricted number \(S_N\) of unmarked generalized sphere triangulations,
\[
 \boxed{\quad S_N\ \le\ 2\sum_{v=1}^{N+3}P_{50N+2(v-1)},\qquad
                      P_m\ \le\ 48 S_{2m}.\quad}
\]
A uniform exponential upper bound and an unbounded exponential lower rate are therefore each equivalent on the two inventories. Since rooted bipartite plane maps themselves have exponential inventory, an unbounded rate must occur in the number of inequivalent perfect matchings over individual plane maps of growing size.

For the first inequality apply the [separated construction](a-universal-paired-edge-map-with-one-separator.md) to the \(24N\) rank flags. There are \(N\) links of colour 3 and \(v\) of colour 0. This gives exactly \(50N+2(v-1)\) edges, with \(v\le N+3\). The central bridge midpoint separates two banks each retaining at least \(24N\) edges. Each connector pair shares an endpoint, and each original pair runs between banks. The unrooted directed rotation map recovers the flag action after choosing one of the two banks as first. Choosing any construction for every input thus loses a factor of at most two.

For the second inequality let \(p,b^{-1}\) be the rotations on the two shores, as permutations of the \(m\) edge sites. Apply the [four-colour construction](proper-normally-generating-folds-and-the-small-barbell.md) with black-to-white matchings \(1,\rho,p,b\). Planarity of the three prescribed residues and the group equality give a sphere on \(2m\) tetrahedra. Conversely a coherent colouring on a connected triangulation is determined at one tetrahedron, with at most 24 choices. Its two tetrahedron shores have at most two choices. Renaming the black tetrahedra simultaneously conjugates the three permutations once the colour-0 matching identifies the shores. This recovers precisely the same directed paired map. Forgetting colours and shores costs at most 48.

## What the quotient can contain on actual spheres

For all \(p,q\ge4\) there are such sphere registrations with \(50pq+2(p+q-1)\) edges whose quotient contains a subdivision of \(K_{p,q}\). Use the polygon join \(C_p*C_q\) with vertices \(a_i,b_j\). The old quotient vertices are the original edges and triangles, by flag ranks 1 and 2. Each inclusion of an edge in a triangle gives an edge in \(Q\). The connectors add leaves. For each \((i,j)\) take the path of incidences
\[
 (a_i a_{i+1}),\quad (a_i a_{i+1} b_j),\quad (a_i b_j),\quad
 (a_i b_j b_{j+1}),\quad (b_j b_{j+1}).
\]
Its three internal vertices are specific to that pair. These are \(pq\) internally disjoint paths between the two sets of polygon edges. The [verifier](verify_complete_bipartite_flag_quotients.py) reads their endpoints from the actual orbit partitions of the constructed permutations.

The minimum Euler genus of \(Q\) is at least \((p-2)(q-2)/2\). A minimum-genus cellular embedding of the simple bipartite \(K_{p,q}\) has at most \(pq/2\) faces by their lengths, giving this inequality by Euler's formula and minor monotonicity. For \(p=q\) this is linear in the chart size. No fixed graph is excluded as a minor of every successful quotient, since the subdivision of any simple graph obtained by subdividing each edge once embeds in some complete bipartite graph.

This forces a linear rank loss in the [paired-edge facial selection bound](cancelling-facial-words-in-the-paired-edge-quotient.md), even with its within-face cancellations. If its deficit is \(k\), split the quotient vertices by the reduced links. The total capped Euler genus of the pieces plus the cycle rank of their incidence graph is at most \(k\). Rejoin pieces along an incidence forest at no additional genus by wedging at the specified points. For each remaining join a tube registers the two vertices in a connected piece and merges them, adding at most two to Euler genus. This embeds the full quotient graph in Euler genus at most \(2k\). Our examples thus require \(k\ge(p-2)(q-2)/4\) despite their one-vertex separator in \(H\).

This supplies one structured input per pair of sizes. An unbounded rate for \(P_m\) requires enough distinct successful registrations at comparable \(m\).
