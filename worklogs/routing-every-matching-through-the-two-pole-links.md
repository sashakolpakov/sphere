# Every matching can be written using the two pole links

For every \(n\ge 2\), **all \(n!\) matchings** of the two ordered station paths can be written by the [relative cap and its two disk switches](matching-writes-along-two-face-bridges.md). At each write either pole can be chosen as the active vertex, including a choice depending on the matching. Each pair is recovered from the two permanent material edges at its receipt vertex. No prefix codes on the individual stations or written pairs are required.

The remaining counting variable is the number of hops used to connect the two chosen stations. Holding the active pole fixed gives the unconditional total bound \(n(n-1)\) on the number of hops. That bound establishes reachability for arbitrary inputs. The volume threshold for superexponential growth is much lower.

## The graph of available hops

Call the two common poles \(u,v\). Make a bipartite graph for the choice of \(u\) as active pole. On one side put all true \(uv\) edges, on the other all true \(uX\) edges to previously created receipt vertices \(X\). A true triangle \(uvX\) gives an incidence between the two sides. A hop takes two incidences through the same **true** \(uX\). Measure the distance between \(uv\) nodes in hops. The second choice of active pole has the same \(uv\) nodes and uses \(vX\) edges as helpers instead. The initial stock has just one \(uv\) node.

The two unspent private tetrahedra specify one \(uv\) node each. When they are in the same component, take a shortest path. It visits distinct \(uv\) nodes and distinct true helper directions. Two distinct helpers may end at the same material \(X\). They are distinct vertices of the parameter link, so this creates no intersection on the path. Its interior misses the two triangular pockets. Indeed the helper materials are old receipts whereas the other vertices of the two pockets are the distinct bank poles and the two virgin stations. A shortest path meets the endpoint \(uv\) directions only at its ends. The two private pocket interiors are single link triangles. The relative construction thus applies to every shortest path, including the length-zero case where the two pockets meet at one direction.

## The new receipt joins all the visited directions

Consider one write with \(u\) active and new receipt \(Y\). For a true edge before the write, call its surviving directions after cutting and switching its daughters. The sectors of its old cyclic rotation specify which old tetrahedron corners belong to each daughter.

* All the visited \(uv\) nodes have two daughters. These daughters, over the **entire** path, are incident to one true \(uY\), so they make a clique in the hop graph. At an interior \(uv\) node two path darts split its rotation into two sectors. Both sectors belong to the exterior region of the two pockets and connecting path. At an endpoint of a positive-length path there are three sectors. Two are exterior. The switch at its direct pocket face joins the pocket's interior sector to an adjacent exterior sector. For a length-zero path there are four sectors at the common point. The two switches join each pocket interior to an exterior sector. This leaves two daughters in each case. The cap vertex for the exterior region gives the **same** exterior \(uY\) for all of them. In a normalized exterior disk even repeated boundary positions are joined to its one coning tip.
* Every visited helper \(uX\) splits at the two path darts. Each daughter still has an incidence to a daughter of a visited \(uv\) node. At either cut there is a copy of the old \(uvX\) face on both shores, and the subsequent guard switches use the bank pole. Unvisited \(uv\) nodes and helpers keep their own directions. Every old incidence has at least one descendant incidence. In particular, an edge joining two unvisited vertices in the bipartite graph persists.
* In the graph for the **passive** pole each pair of daughters of a single old \(uv\) already has a common helper. Namely the true \(vY\) at that vertex of the parameter link belongs to all its boundary sectors. The true \(vX\) edges at old receipts stay intact. They lie on the fixed outer boundary of the parameter ball wherever that ball meets them, and neither disk switch cuts such an edge. Old incidences at these helpers therefore persist on at least one daughter.

These conclusions refer to true rays on the indicated side. There can be several true \(vY\) at one material \(v,Y\) even when the active side uses a single exterior \(uY\).

## Connectivity and a worst-case cost

For the active side, lift any old path between \(uv\) nodes to connect prescribed daughters at its ends. Outside the visited route its vertices and edges survive unchanged. Keep the portion up to its first meeting with the route and the portion after its last meeting. The end of either retained portion lands on some descendant of the old meeting vertex. If it is a \(uv\) node, its daughter is at bipartite distance one from the exterior \(uY\). If it is an old helper, its daughter is at distance at most two, through a \(uv\) daughter. The two retained portions can therefore be joined by at most four bipartite edges. The same argument applies when a path starts or ends on the route, including when both new endpoints have the same parent. All new \(uv\) nodes are daughters of old ones. Thus the active graph stays connected, and its \(uv\)-diameter measured in hops rises by at most two.

For the passive side, follow an old path. At each old \(uv\) node its entering and leaving incidences may now use different daughters. Join those daughters through their common \(vY\) helper, using the third observation above. This also joins prescribed daughters at the two endpoints. Thus the passive graph stays connected as well.

Both graphs start connected, which proves the assertion for arbitrary choices of the active pole and arbitrary matching order. If one always uses the same pole, before write \(i+1\) the active diameter is at most \(2i\). Writing all \(n\) pairs costs at most \(n(n-1)\) hops. More precisely the resulting sphere has exactly
\[
                         N=36n-2+4\sum_i d_i
\]
tetrahedra, where \(d_i\) are the actual hop counts. The fixed vertex colours and the two path starts suffice to decode the matching in the final sphere. Consequently the number of possible readings per unmarked sphere of size \(N\) is at most \(\exp(O(N))\). To obtain the target bound it would suffice, for instance, to route \(\exp(\Omega(n\log n))\) different matchings using \(o(n\log n)\) total hops each. The connectivity argument removes any possibility that a requested pair is unreachable, while leaving this amortized estimate to be determined.

## What choosing a route records

The route choices can add information independently of the permutation. Write the left stations in numerical order and let \(Y_i\) be the receipt of position \(i\). Let \(H_i\subseteq\{1,\ldots,i-1\}\) be the set of indices of old receipt materials used as helpers at this write. Then the marked finished sphere recovers the whole object
\[
                       (\pi,H_1,\ldots,H_n).
\]
Indeed the left station neighbour identifies \(Y_i\) and the right station neighbour gives \(\pi(i)\). For \(j<i\), the final material edge \(Y_iY_j\) exists precisely when \(j\in H_i\). Coning the cut graph gives \(Y_i\) an edge to precisely the older receipts occurring as vertices of that graph. The disk switches involve only the two poles and a bank pole. A later cap introduces edges incident to its own fresh receipt and preserves true edges between old receipts on the outer boundary of its parameter ball. Thus later writes neither add nor erase \(Y_iY_j\). This read also works for nonshortest simple routes. It recovers the set of helper materials regardless of their order or of which true direction to a material was used.

Let \(E_n(q)\) count distinct such tuples that can be written in at most \(q\) total hops. With \(L=36n-2+4q\) and an absolute constant \(C\), the colouring bound now gives
\[
                 \max_{N\le L}\log S_N
                   \ \ge\ \log E_n(q)-CL-\log(L+1).
\]
In particular one can count different routes even for a fixed endpoint matching when their sets of older neighbours differ. An unbounded ratio \(\log E_n(q)/(n+q)\) would suffice. This criterion allows long routes if they record enough distinct choices per traversed helper. It requires an estimate on the actual recoverable sets; different geometric routes with the same sets contribute a single tuple.

The [native checker](verify_matching_writes_along_two_face_bridges.py) tracks every original tetrahedron sector on each visited \(uv\) edge through the write. It checks the two daughters, their common exterior helper in the active chart, their common helper per parent in the passive chart, the sphere topology, and the reads of the permutation and all helper sets from the material edges.
