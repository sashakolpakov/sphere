# Two active rails and a material station path

For integers \(g\ge 2\) and \(1\le p\le g\), there is a face-pairing triangulation of \(S^3\) with \(4g+6p-2\) tetrahedra with the following properties.

* The material vertices \(A,z,U\) support two distinct true \(AU\) edges \(S,T\) and one true \(zU\) edge \(L\).
* There are \(p\) distinct material stations \(C_0,\ldots,C_{p-1}\). Each has one \(AC_j\), one \(zC_j\) and **two** true \(UC_j\) edges. Each of \(S,T\) supports one triangle \(AUC_j\). They use different \(UC_j\) edges. Both of those edges also appear on \(zUC_j\) triangles at \(L\).
* The subgraph induced on the material stations is the path \(C_0C_1\cdots C_{p-1}\). Marking the station set and the first endpoint orders all stations. For \(p=g\), one may instead close the path into a marked cycle at the cost of two tetrahedra.
* The other \(g-p\) true \(Az\) edges each still have two \(AzU\) faces, one involving \(S\) and one involving \(T\), both involving \(L\).

In particular, a linear construction can realize arbitrarily many stations with two physical source directions and a separate material order. The two rail orders in this seed are fixed.

## The four-colour face pairing

Initially use \(4g\) tetrahedra \((j,h,s)\) with \(0\le j<g\), \(h,s\in\{0,1\}\). The four vertex colours, in local order, are \(A,z,U,b\). Each gluing preserves the colours and pairs opposite values of \(s\). For an ordered cycle \(D\) of pairs \((j,h)\), a gluing on colour \(c\) with side \(s\) identifies the face opposite \(c\) of \((D_i,s)\) with that of \((D_{i+1},1-s)\). Use the cycles

\[
 D_0=((0,0),\ldots,(g-1,0)),\qquad
 D_1=((g-1,1),\ldots,(0,1)).
\]

Use the following four pairings.

| Opposite colour | Pairing |
| --- | --- |
| \(b\) | At each \((j,h)\), pair side 0 with side 1. |
| \(U\) | For each \(j\), use the two-cycle \(((j,0),(j,1))\) on side 0. |
| \(z\) | Use \(D_0,D_1\), each on side 1. |
| \(A\) | Reverse the concatenation \(D_0D_1\), and use that cycle on side 0. |

There is one vertex of each colour \(A,z,U\). For example, away from the face opposite \(A\), the first three pairings move between sides, switch rails at fixed station, and reach all stations on either rail. At \(z\), the switch at fixed station and the cycle through all pairs give the same connectivity. At \(U\), the common side pairing, the two long rail cycles and the cycle through both rails suffice. The remaining material vertices are \(b_i\), with indices read modulo \(g\). The four cells incident with \(b_i\) are

\[
 (i,0,0),\ (i,1,1),\ (i-1,0,1),\ (i-1,1,0).
\]

For completeness, the counts of **true** edges from the face pairing determine all the link types.

| Endpoints | True edges |
| --- | --- |
| \(Az\) | \(g\), one \(B_j\) on all four tetrahedra at \(j\) |
| \(AU\) | Two, specified by \(h\) |
| \(zU\) | One |
| \(Ab_i\) | One for each \(i\) |
| \(zb_i\) | One for \(i\ne0\), two for \(i=0\) |
| \(Ub_i\) | Two for \(i\ne0\), one for \(i=0\) |

To obtain the last three rows, restrict to the four cells displayed for \(b_i\). The faces opposite the other two colours generate the orbit partition for the indicated edge. For \(zb_i\) these are the pairings opposite \(A,U\). They connect the four cells except at the change of rail in \(D_0D_1\), where they pair them twice in the same way. For \(Ub_i\) the pairings are opposite \(A,z\), with the two cases interchanged. For \(Ab_i\) the pairings opposite \(z,U\) join the four in a cycle.

The vertex links are connected closed orientable surfaces. Indeed every face is paired, true edge links are cyclic, and all gluings preserve colours and reverse the assigned side. Each link of \(A,z,U\) has \(4g\) triangles and \(2g+2\) vertices. Each link of \(b_i\) has four triangles and four vertices. Their Euler characteristics are all 2, so the pairing gives a closed orientable 3-manifold.

Its subcomplex on \(A,z,U\) consists of the edges \(B_j,S,T,L\) and two triangle relations per station. Orient the edges so these relations are \(B_jL=S\) and \(B_jL=T\). After contracting the tree \(B_0,L\), the relations kill \(S,T\) and every \(B_j\). The whole manifold is obtained by attaching the open stars of the \(b_i\) as 3-cells along their sphere links. Every tetrahedron contains exactly one such corner, so no further cells in dimensions at most two are required. The fundamental group is trivial. The Poincaré theorem gives \(S^3\).

## Adding the independent station path

Stellarly subdivide \(B_j\) at \(C_j\) for \(0\le j<p\). Each has degree four and each tetrahedron contains just one \(B_j\). The total increase is \(4p\). In the edge link of \(B_j\), the two former \(AzU\) faces were distinct points labelled \(U\), one from each rail. They produce two genuine \(UC_j\) directions. The two daughter triangles of each old face have third vertices \(A,z\) respectively, and use that same true \(UC_j\). The unsplit edges retain both old faces.

For \(1\le i<p\), the true edge \(zb_i\) supports both faces \(zb_iC_{i-1}\) and \(zb_iC_i\). Apply a positive 0–2 move at those two angles. It inserts the material edge \(C_{i-1}C_i\). Its two tetrahedra use the four distinct vertices \(z,b_i,C_{i-1},C_i\). The equivalent site on \(Ab_i\) would work as well. Different jobs split different axes. The moves preserve all the stated \(A,z,U\) rail and station triangles, since none is cut. Initially no tetrahedron contains two station vertices. Each move adds just its specified station-to-station edge. This proves the induced-path assertion including both endpoints.

When \(p=g\), the two angles needed to join \(C_{g-1}\) to \(C_0\) are on **different** true \(zb_0\) edges. They are on the same \(Ab_0\) edge. A single 0–2 there gives the closing edge, making the size \(10g\). At \(g=2\) the resulting cycle has two parallel edges. The open path always uses only the \(z\) side.

The native checker constructs the pairing, performs the simultaneous true-edge subdivisions and the actual 0–2 moves, and verifies the material path, both \(UC_j\) directions, remaining targets, endpoint availability and sphere topology. [Regina verifier](verify_two_active_rails_with_named_stations.py)
