# A bouquet of primitive page comparisons on the original boundary

Let \(n=2k\ge4\). For every permutation \(p\) of the \(n\) page positions there is a genus-\(n-1\) handlebody with the two original numerical registers and an embedded bouquet of \(k\) circles on its boundary. Petal \(i\) represents \(e_{2i}^{-1}e_{2i+1}\) in the two-vertex theta graph whose edges \(e_j\) point from \(H\) to \(D\). The two ends of that petal occupy donor positions \(p(2i),p(2i+1)\) in the rotation at the common vertex. The handlebody, the boundary bouquet and the registers together have an \(O(n)\) triangulated chart. All \(n!\) input correspondences are present before quotienting by the two choices of origin and direction on each register.

## The six triangles

Start with the two transverse polygon stocks. Subdivide every long-circle edge once in each stock, then weld host page \(i\) to donor page \(p(i)\). There are \(16n\) generalized tetrahedra before truncating the single ideal vertex \(Q\). The original material \(HD\) edge of each page still appears at its position on both exterior numerical rails. The compact core retracts to the theta graph by contracting the two stock balls to their respective stars. [Two-register construction](bulk-permutation-on-two-exterior-edge-registers.md) · [Compact theta chart](partial-bulk-compressions-and-the-meridian-inventory.md)

Work in the link of \(Q\), equivalently on the boundary after truncation. Put \(a=2i, b=a+1, x=p(a), y=p(b)\). In the native numbering the closed walk uses the following six polar triangles. The first two local corners in the third column span its material edge. The last corner is \(Q\).

| Stock tetrahedron | Opposite corner | Ordered corners |
|---|---:|---|
| \(a\) | 3 | 1, 2, 0 |
| \(9n+x\) | 1 | 2, 3, 0 |
| \(9n+y\) | 3 | 1, 2, 0 |
| \(8n+y\) | 3 | 0, 1, 2 |
| \(3n+b\) | 1 | 0, 3, 2 |
| \(3n+a\) | 3 | 0, 1, 2 |

Follow the six link edges cyclically, reversing an edge when necessary. Their successive connecting directions are \(QH,QV,Qt_y,QD,QW,Qs_a\), where \(s_a\) is the host midpoint, \(t_y\) is the donor midpoint, and \(W,V\) are the opposite short-circle vertices in their respective stocks. Both midpoint directions are private to this petal. All polar triangles in the table are distinct over all pairs.

The three host material edges give a path inside the host ball from \(H\) to the copy of \(D\) on page \(b\). The other three give a path inside the donor ball from the copy of \(H\) on donor page \(x\) to \(D\). Its page on the host is \(a\). Basing at the common direction \(QV\), whose endpoint maps to the donor star centre, gives the word \(e_a^{-1}e_b\) with a suitable orientation. Taking \(e_0\) as tree edge, replace each distinct odd generator by its product with the inverse of its even partner on the left. This is an invertible change of free basis. In particular the inclusion of the bouquet embeds its fundamental group as a rank-\(k\) free factor.

## Rounding the three other common directions

In the link surface a sector at a direction corresponds to a tetrahedron incident to that polar edge. At each of \(QH,QD,QW\), the two darts of each petal delimit the following short interval of sectors. Let \(j=(x-1)\bmod n\).

| Direction | Tetrahedra in the interval |
|---|---|
| \(QH\) | \(a,\ 12n+4j,\ 12n+4j+3\) |
| \(QD\) | \(8n+y,\ 4n+4a,\ 4n+4a+1\) |
| \(QW\) | \(4n+4a+1\) |

These lists come from the two banks of a single welded triangle. On the \(H\) end the face in original host tetrahedron \(a\) reaches the two midpoint-subdivision sectors at the preceding donor long edge \(j\). On the \(D\) end the original donor tetrahedron \(8n+y\) reaches the two sectors of host long edge \(a\), immediately before station \(b\). On the host opposite-short-edge wheel, the last sector of this interval alone connects the two host darts at \(QW\). Equivalently, one can obtain the lists by following the two incident faces around each edge using the stock vertex tuple \((r,4+i+1,r+1,4+i)\), with the two circle indices taken cyclically, and the gluing of opposite banks at \(i\) and \(p(i)\). No other station or value of the permutation enters these three interval calculations.

At each of the three directions the displayed intervals for distinct pairs are disjoint. Take disjoint small disks about these directions in the link. Replace each passage through the centre of a disk by a short arc following its own sector interval. At \(QV\) retain the common vertex. Its wheel consists cyclically of tetrahedra \(9n+r,12n+4r+3\) for \(r=0,\ldots,n-1\). The incoming end at slot \(x\) sits immediately before \(9n+x\), and the outgoing end at \(y\) immediately after \(9n+y\), in this orientation. Since every slot receives exactly one end, the resulting bouquet has the asserted donor rotation. The remaining link edges have disjoint interiors, and distinct petals have no other shared vertices.

The rounded arcs have at most three sector crossings each. Use disjoint corner neighborhoods inside the link triangles and subdivide their incident cells to carry these arcs. Each corner belongs to a bounded number of arc segments. A triangulated product collar of the link realizes the whole chart in \(O(n)\) tetrahedra and leaves both exterior register walks readable in the original compact stock.

A regular neighborhood of the bouquet is an orientable ribbon surface of some genus \(h\) with \(k+1-2h\) boundary circles. The construction supplies that surface with its inclusion and its based words. The cost and effect of filling its genus are separate questions. The [native verifier](verify_raw_pair_comparison_bouquet.py) checks the six genuine directions per petal, every tetrahedron in the three short intervals, the two exterior registers and the full donor rotation.
