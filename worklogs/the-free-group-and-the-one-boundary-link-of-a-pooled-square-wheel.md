# Arbitrary permutations of blocks with exactly one positive-genus link

For \(k=gh\ge3\), every permutation of \(g\) consecutive blocks of width \(h\) has a \(24k\)-tetrahedron coloured table. Its vertex-truncated group is exactly \(F_g\). One vertex has a genus-\(g\) link, and every other link is a sphere. The marked table recovers the block permutation. Thus the number of unmarked tables is at least \(g!/\exp(O(k))\). At fixed width this is superexponential for the indicated truncated groups. A sphere construction would need to fill the remaining link while retaining the permutation at sufficiently low cost.

## Squares, their two graphs, and their equations

Use four sites per square, numbered \(0,1,2,3\) in cyclic order. On every square put \(A=(01)(23)\) and \(B=(03)(12)\). Give each site a label and let \(C\) cyclically permute the sites of each label. Use the four black-to-white matchings \(A,B,C,1\). The \(A,C\) link graph connects the two labels at each \(A\)-pair, with the intervening bivalent \(A\)-vertex suppressed. The \(B,C\) graph does the same for \(B\). Each square has its own spherical \(A,B\) link component. [Triangular spine and physical matchings](native-sphere-tables-from-three-set-partitions.md)

After truncating all colour-3 vertices, the triangular spine has one vertex at the middle of each square, with four triangles incident to it. Removing these middle vertices and using the squares as disks gives an equivalent cellulation. Its other vertices are the components of the two link graphs. A label is an edge directed between its two graph components. The boundary of a square with cyclic labels \(z_0,z_1,z_2,z_3\) reads \(z_0z_1^{-1}z_2z_3^{-1}\), up to inverting the entire walk and choosing a cyclic start. In particular edges of a spanning tree in this component graph must be set to one. This accounts for disconnected link graphs in the actual group.

Let the indices run modulo \(k\), and put
\[
 P_i=(a,V_i,V_i,U_i),\qquad
 R_i=(a,V_{i+1},V_{i+1},U_i),\qquad
 Q_i=(U_i,K_i,V_{\pi i},L_{\lfloor i/h\rfloor}).
\]
Here \(\pi(bh+r)=h\tau(b)+r\), where \(\tau\in S_g\) and \(0\le r<h\). The \(A,C\) graph is connected. Its cycle on the \(U,V\) vertices traces \(V_i,U_i,V_{i+1}\) in turn. There are two spokes from \(a\) to each \(V_j\), a leaf \(K_i\) at each \(U_i\), and an \(L\)-vertex incident to the \(V\)'s of each target interval. The \(B,C\) graph has one main component on \(a,U,L\), with two \(a,U_i\) spokes for each \(i\). Each pair \(K_i,V_{\pi i}\) is a further component, with two loops at its \(V\)-vertex.

In the component graph the labels \(a,K_0,\ldots,K_{k-1}\) form a spanning tree. After setting them to one, the \(P,R\) squares kill every \(U_i\), and each \(Q_i\) identifies \(V_{\pi i}=L_{\lfloor i/h\rfloor}\). This leaves precisely the free basis of \(g\) letters \(L_b\).

## Simultaneous plane rotations

Write \(X^j\) for slot \(j\) in a named square \(X\). Install these cycles of \(C\).

* At \(a\), use \(P_i^0,R_i^0\) in increasing \(i\).
* At \(U_i\), use \((P_i^3,Q_i^0,R_i^3)\).
* At \(V_j\), use \((P_j^2,P_j^1,R_{j-1}^1,R_{j-1}^2,Q_{\pi^{-1}j}^2)\).
* Each \(K_i\) fixes \(Q_i^1\). At \(L_b\) use the slots \(Q_i^3\) in decreasing order within the source block.

In the first graph draw the \(U,V\) cycle on a circle and put \(a\) inside. The two spokes to \(V_j\) are adjacent, and their order facing the rim gives exactly the four old slots listed there. The \(Q\)-slot at \(V_j\) faces the exterior. The \(K_i\)'s are pendants. Outside the rim, each \(L_b\) fans into its own consecutive target interval, in the reverse boundary order specified above. Every block has the same internal registration, so permuting whole intervals preserves these rotations.

In the second graph, the two spokes to \(U_i\) are also consecutive at \(a\). The \(Q\)-slot at \(U_i\) faces the common exterior of these digons. In that exterior, each \(L_b\) fans over its own consecutive source interval, again with reversed boundary order. At each remaining \(V_j\) the two loop pairs are consecutive in its five slots, and \(K_{\pi^{-1}j}\) is a pendant. Thus all components in both graphs are planar. The \(A,B\) squares and their incidence with the connected first graph give a connected full table.

Distinguish the three square roles and their four slots with a fixed palette. The \(P,R\) records recover the alternating rim and pair \(U_i\) with \(V_i\). One starting position and orientation give the numerical names. Every \(Q_i\) then recovers its \(V_{\pi i}\). Root choices and the cost of all marks are at most \(\exp(O(k))\) per unmarked triangulation.

## The fourth link

On one shore the fourth link has orbits of \(AB,AC\). Contract each \(AB\)-pair in a square \(X\) to \(X^{\rm even}\) or \(X^{\rm odd}\) according to slot parity. The displayed rotations show that \(P_i^{\rm even},R_i^{\rm odd}\) form their own component for every \(i\). On its four uncontracted flags \(AB,AC,BC\) have respectively two, one and three cycles, so its Euler characteristic is \(2+1+3-4=2\).

All other flags belong to one component. The rotation at \(a\) joins \(P_i^{\rm odd}\) to \(R_{i-1}^{\rm even}\). The fixed slot at \(K_i\) joins \(Q_i^{\rm even}\) to \(Q_i^{\rm odd}\). The \(U_i\) transitions include \(P_i^{\rm odd}\!-\!Q_i^{\rm odd}\) and \(Q_i^{\rm even}\!-\!R_i^{\rm even}\), joining consecutive \(P,R\) pairs round the entire numerical cycle.

The square spine has \(k+2\) vertices, \(3k+g+1\) label edges and \(3k\) squares. Its Euler characteristic is \(k+1-g\). The orientable compact manifold obtained by truncating the fourth-colour vertices has twice this Euler characteristic on its boundary, by doubling. The \(k\) components just found are spheres, so the remaining component has genus \(g\). Truncating the other ordinary vertices just creates sphere punctures.

The checker traces the link components and evaluates their Euler characteristics directly in the literal matchings. It checks 2,615 tables across widths one through three. Regina independently simplified the groups to free presentations with respectively three, three and five generators and no relators on examples of 72, 216 and 240 tetrahedra. [Permutation checker](verify_pooled_square_wheel.py)

## The quotient for repeated records

Keep \(P,R\) and use any list of squares \((U_i,K_s,V_j,L_t)\), allowing arbitrary repetitions. Suppose every displayed label occurs and every \(V_j\) has a record. Whenever both link graphs have compatible planar rotations, the same square presentation applies. Form the bipartite multigraph on \(K_s,V_j\) with an edge labelled \(L_t\) for each record. Its components are precisely the private components of the second link graph. Set one \(K\) in each to one using the component tree, along with \(a=1\). Then
\[
                        V_j=K_s L_t
\]
on every edge. Integrating along a spanning forest eliminates all \(K,V\) variables. The native group is presented on the \(L_t\) by the based cycle words of the multigraph, reading \(L_t\) from \(K_s\) to \(V_j\) and its inverse on return. In particular two records at the same \((K_s,V_j)\) with different \(L\)-labels give an actual equality. The geometry still has to realize both plane rotations after adding those records.
