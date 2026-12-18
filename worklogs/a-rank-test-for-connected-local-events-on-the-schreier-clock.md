# Which local changes can retain normal generation on a Schreier clock?

Consider the native \(F(X,Y)\) test with returns \(X,Y,[X,Y]\). Take \(q\ge2\) grades of \(r\) sites, \(X(i,t)=(i+1,t)\) cyclically, and \(Y(i,t)=(i,Y_i t)\). Write \(c_i=c(Y_i)\), \(b_i\) for the number of joint orbits of \(Y_i,Y_{i+1}\), and \(U_i\le\mathbb Q^r\) for the span of the indicator vectors of \(Y_i\)-cycles. Let \(g_i\) be the sum of the genera of the bipartite rotation systems on the joint orbits with rotations \(Y_i,Y_{i+1}^{-1}\). Assume the full action transitive.

If the filled stabilizer is finite, every \(g_i=0\), and
\[
            \dim\Big(\sum_i U_i\Big)=1+\sum_i(c_i-b_i).
\]
In particular if \(Y_0\) is a full naming cycle, **at every time**
\[
         U_{i+1}\cap(U_0+\cdots+U_i)=U_{i+1}\cap U_i
                       \qquad (0\le i\le q-2).
\]
Once the indicator of a packet lies in the linear span of earlier cycle indicators, that packet cannot be released as a union of new whole cycles unless it was already a union of immediately preceding cycles. This rules out resetting a separate travelling registration after visiting a named packet whenever the reset violates the displayed equality.

## Proof on the coset tables

The commutator on grade \(i\) acts up to conjugacy and inverse as \(Y_i^{-1}Y_{i+1}\). After capping the commutator cycles, the standard [square permutation chart](origami-sphere-lifts-on-one-four-cube-base.md) gives a connected oriented surface with genus
\[
 g=1+\tfrac12\sum_i(r-c(Y_i^{-1}Y_{i+1}))
   =1+\sum_i(c_i-b_i)+\sum_i g_i .
\]
The second equality is the Euler characteristic of each two-permutation rotation system. Horizontal and vertical return classes within their respective families have zero pairwise intersection, and the matrix between the two families has exactly the cycle indicators as columns, one coordinate for each \(X\)-orbit. If the filled group is finite these two isotropic subspaces span the rational first homology before filling. Each then has dimension \(g\), and their pairing has rank \(g\).

Independently, construct the graph with one vertex per successive-pair orbit and an edge per cycle of \(Y_i\) between its two consecutive vertices, retaining incidences at the cyclic join. The graph is connected by transitivity. At each vertex, the sum of the incoming cycle indicators equals the sum of the outgoing cycle indicators. The signed graph incidence matrix has rank \(\sum_i b_i-1\). Thus the span of the \(\sum_i c_i\) columns has dimension at most \(1+\sum_i(c_i-b_i)\). Comparing with its required rank \(g\) proves both claims about the genera and total dimension. For the time-by-time claim, \(U_i\cap U_{i+1}\) consists of functions constant on every joint orbit and has dimension \(b_i\). When \(Y_0\) is full we have \(c_0=b_{q-1}=1\). The dimension increase on adjoining \(U_{i+1}\) is at most \(c_{i+1}-b_i\); the proven total dimension attains the sum of all these upper bounds. Therefore every individual increase attains its upper bound.

When all \(g_i=0\) there is also an exact group test: use this orbit graph and the length-\(q\) circuit per conserved site \(t\), crossing the edges of its successive cycles in order. The chart presentation with first returns is the one in the [wheel construction](cyclically-shifted-prefix-increments-on-two-long-native-coset-orbits.md#moves-on-a-contiguous-part-of-each-packet). Concretely one can collapse the \(X\)-cycle of each conserved site after filling it. This identifies its sheet points across the grades. Each commutator relation becomes the corresponding alternating comparison between two successive \(Y\)-tables, and the \(Y_i\)-cycle relations are unchanged. This is exactly the presentation of the wheel on \(r\) sites.

## A connected ternary registration

Suppose every packet has three slots, visiting the three banks in order in a single \(Y_i\)-cycle. Transfer slot one by a permutation \(\alpha\) of packet names, slot two by \(\beta\), and keep slot zero in its named packet. Read the new cycles in the same order. On the three banks the consecutive comparison has total transposition length
\[
             \|\alpha\|+\|\alpha^{-1}\beta\|+\|\beta\|.
\]
This follows by looking at the two old and new identifications adjoining each bank. In particular \(\alpha=(a\,b), \beta=(b\,c)\) ties two distinct switches in a connected nine-site event. The local transposition length is four. The old chart and the new chart each have three cycles on these sites, and there is one joint orbit, so this event is planar and attains the necessary local equality.

There is a restriction if each bank's sequence of switches is separately a minimal transposition factorization of a prescribed full cycle and the slot-zero names persist throughout. The two underlying edge trees are noncrossing in the respective target circular orders, so each has only exponentially many choices. To check the fixed-tree order rule, draw the disk factorization as a branched cover of the disk with the minimal number of transpositions; each sheet vertex carries a cyclic star of its incident branch cuts in time order. Upon contracting the cuts to tree edges, the boundary follows the prescribed full cycle, visiting each sheet in the order of its boundary roots. Equivalently reverse the factorization, splitting each current cycle at the two endpoints of its next transposition. Every split yields its two cyclic intervals, so subsequent edges stay in either one. At a vertex the cyclic order of its incident edges is therefore the order of their opposite ends on the target circle, up to global reversal and a choice of origin. This last assertion also follows directly by retaining the part of the current cycle containing the vertex after every incident split: each such split discards a terminal interval, and the subsequent incident opposite ends lie before the discarded cut. Nonincident splits only shorten the retained interval without changing its induced order.

Assign each synchronized pair of distinct tree edges to its shared endpoint. Mark this endpoint on each edge in both trees. At each vertex the two marked subsequences are matched in their time order, so only their cyclic origins need be recorded beyond the two marked trees. The product of all degrees in either tree is at most exponential in its size. The resulting intrinsic edge-pair registrations thus have at most exponentially many values for this sector. This bound concerns the pairing of the two trees; a more elaborate history can also record the order of independent events sharing other parts of their support.
