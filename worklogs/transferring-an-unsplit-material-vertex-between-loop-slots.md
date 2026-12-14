# Transferring a material vertex between two slots of a loop

One marked vertex can change position across an arbitrarily long interval in a true edge link of a triangulated 3-sphere at a cost of 21 tetrahedra, including the initial creation of the mark. The original numerical cycle also survives. The mark's new position and its attachment to the old cycle are separate incidence questions.

## The transfer

Let \(J_n=C_1*C_n\), where \(C_1\) is the circle with one vertex \(q\) and one edge \(E\), and \(C_n\) has vertices \(L_0,\ldots,L_{n-1}\) in cyclic order. This generalized triangulation of \(S^3\) has \(n\) tetrahedra. The link of the true loop \(E\) reads the circular word \(L_0,\ldots,L_{n-1}\). Take \(0<a\), \(a+2\le b\) and \(b+2<n\).

Stellar subdivision of \(qqL_bL_{b+1}\) creates a material vertex \(Y\) whose occurrence in the link of \(E\) is between \(L_b\) and \(L_{b+1}\). Three \(0\to2\) moves and a four-face disk fold give a triangulation with the following properties.

* Its space is \(S^3\), and the tetrahedron count is \(n+3+6+12=n+21\).
* There is a single true loop at \(q\). In its link, retain only \(Y\) and the \(L_i\) with \(i\notin\{a,b,b+1\}\). Up to cyclic shift and reversal the resulting word is
  \[
  L_0,\ldots,L_{a-1},Y,L_{a+1},\ldots,L_{b-1},L_{b+2},\ldots,L_{n-1}.
  \]
* The sole old vertices that split are \(L_b,L_{b+1}\). One can choose one daughter of each so that all \(n\) original numerical edges still form a single cycle in their original order. In particular \(Y\) before and after the operation is the same material vertex.

Here a daughter is identified by the original tetrahedron corner from which it descends. The statement about the cycle requires using the same daughter for both incident cycle edges at each split vertex.

## A finite local certificate and its extension

First perform a \(0\to2\) move between the \(qqL_a\) and \(qqL_b\) sectors of \(E\). This produces two loop edges. At the true \(qL_b\) edge, choose the \(q\) sector between \(L_{b-1}\) and \(L_a\), together with the \(L_{b+1}\) sector, for the next \(0\to2\). At the degree-eight \(qL_{b+1}\) edge use the \(L_{b+2}\) sector and a suitable \(L_b\) sector for the last \(0\to2\). The return disk has four faces. Its two ends are \(qqL_b\) on the first loop and \(qqL_{b+1}\) on the second. Its two middle faces \(qL_bL_{b+1}\) share a true \(L_bL_{b+1}\) edge. Each end attaches to the middle along two distinct true spokes. The two formal occurrences of \(q\) have disjoint arcs in the vertex link. The resulting disk fold identifies the two boundary loops and adds two six-tetrahedron caps. The [disk-fold implementation](verify_folding_an_embedded_bigon.py) gives the face identifications in both caps. The six-station output is recognised as a 3-sphere. The subdivisions described below preserve its space.

For the six-tetrahedron input take \((a,b)=(1,3)\). The following witnesses use zero-based sectors with the native tetrahedron ordering of the verifier.

| Operation | Circular link in the indicated orientation | Sectors |
|---|---|---|
| First spoke move, at \(qL_3\) | \(q,L_2,q,L_1,q,Y,L_4,Y,q,L_1\) | 0 and 6 |
| Second spoke move, at \(qL_4\) | \(L_5,q,Y,L_3,q,L_3,Y,q\) | 0 and 3 |

The return faces are `24, 19, 21, 8` with this choice. The surviving marked subword is \(L_0,Y,L_2,L_5\). The [verifier](verify_transferring_an_unsplit_vertex_on_a_loop.py) builds the face pairings, checks the disk and both link arcs, traces old corners through the fold, and checks the numerical cycle and the marked subword.

The six-tetrahedron case gives the general construction by two subdivisions. Subdivide the true numerical edge \(L_aL_{a+1}\) to lengthen the forward interval, or \(L_{b+2}L_{b+3}\) to lengthen the complementary interval, with numerical subscripts read cyclically. Each such edge occurs opposite \(E\) in a single old tetrahedron. None of the three cuts or the four return faces contains that numerical edge. Subdivision inserts one unused stationary vertex in the corresponding link interval, leaves the participating faces and prescribed sectors in place, and subdivides the surviving numerical cycle at that same edge. Iteration and cyclic reindexing give precisely the indicated range of interval lengths.

## What the numerical cycle records

The output has both an ordered cycle on the old stations and the displaced occurrence of \(Y\). In the displayed six-station certificate, \(Y\) meets the other daughters of \(L_3,L_4\). Its old position is therefore not identified by an edge to either of the two daughters on the surviving numerical cycle. The same incidence persists under the two subdivisions above. A construction counting independent transfers would need to recover the association of a transported mark with its source and preserve the next return disk. This one-transfer result establishes neither property for a sequence of transfers.

For a regression check, the verifier passed all 286 admissible triples with \(6\le n\le16\), and \((n,a,b)=(137,17,129)\) gave 158 tetrahedra.
