# Cactus packing improves the homology-restricted upper bound

Allowing two cycles to share a whole dual edge gives the stronger bound \(C^N N^{(1/3-1/126)N}\) at zero first Betti number and \(\delta_\theta=(1/3-\theta)^2/14\) for the general lower tail. [Shared-edge packing theorem](shared-edge-meridian-packing.md)

Let \(R_N\) count connected uncoloured generalized triangulations of closed rational homology 3-spheres with \(N\) tetrahedra. Then, for an absolute constant \(C\),
\[
                    R_N\le C^N N^{(1/3-1/198)N}.
\]
More generally, for each fixed \(0\le\theta<1/3\), the number of connected closed 3-manifold triangulations with \(b_1(M;\mathbb Q)\le\theta N\), allowing either orientability, is at most
\[
 C_\theta^N N^{(1/3-\delta_\theta)N},\qquad
             \delta_\theta=(1/3-\theta)^2/22.
\]
This doubles the saving in the [signed-port bound](signed-port-count.md). The low-rank encoding there is unchanged. In the high-rank encoding, replace vertex-disjoint meridian cycles by a collection whose intersection multigraph is a forest. Their union is a cactus, which still admits exponentially many encoding records. No exponential upper bound for the full sphere class follows.

## Choosing independent simple cycles

Use the [partitioned spherical links and split dual graph](homology-palette-saving.md). Write \(G\) for the dual graph, \(G_0\) for the split graph after deleting the \(b\) exceptional edges, \(I\) for the incidence graph, \(h=b_1(I)\), and \(t=b_1(M;\mathbb Q)\). The images of the edge-meridian walks span at least \(h-t\) dimensions in \(H_1(G;\mathbb Q)/H_1(G_0;\mathbb Q)\). Choose an independent family of such images. Discard walks using exceptional edges. Since each dual edge is traversed by three meridian strands in total, at most \(3b\) chosen walks are discarded. There remain \(m\ge h-t-3b\) independent images, when the latter quantity is positive.

Decompose each remaining oriented walk into oriented simple cycles by cutting at repeated vertices, omitting backtracking terms. We can choose one simple cycle from each walk while retaining independence of their projected vectors. Indeed the nonzero exterior product of the \(m\) original independent vectors expands multilinearly into a sum of exterior products of their simple-cycle summands. At least one summand is nonzero. In particular all chosen cycles are distinct, including any loops, and each has a nonzero projection. Each therefore passes between different corner parts at some tetrahedron. All its edges are nonexceptional.

A chosen simple cycle uses one visit at each of its tetrahedra. These visits come from different original meridian walks, whose total visits number \(6N\), exactly six per tetrahedron. If \(q_T\) chosen cycles visit tetrahedron \(T\), then \(q_T\le6\) and \(\sum_Tq_T\le6N\).

## A forest in the intersection multigraph

Make a loopless multigraph \(J\) on the \(m\) chosen cycles. For every common tetrahedron of two different cycles add one edge between them. Thus parallel edges record multiple intersections. Its degree sum satisfies
\[
          \sum_i d_i=\sum_Tq_T(q_T-1)\le30N.
\]

Order the vertices of \(J\) uniformly at random, and retain each vertex with at most one incident edge to earlier vertices, counting parallel edges separately. The induced multigraph on the retained vertices is a forest: the latest vertex on any cycle, including a cycle of two parallel edges, would have at least two earlier incident edges.

For a vertex with \(s\) neighbours joined by a single edge and \(r\) neighbours joined by multiple edges, put \(k=s+r\). If \(k>0\), its probability of retention is
\[
 \frac1{k+1}+\frac{s}{k(k+1)}
 =\frac{k+s}{k(k+1)}
 \ge\frac2{s+2r+2}\ge\frac2{d_i+2}.
\]
For the first inequality the difference after clearing denominators is \(s(r+2)\ge0\). An isolated vertex is retained with probability one and satisfies the same bound. Consequently some induced forest has order
\[
 p\ge\sum_i\frac2{d_i+2}
   \ge\frac{2m^2}{\sum_i d_i+2m}
   \ge\frac{m^2}{15N+m}.
\]
The simple-graph random-order method is classical; the displayed calculation accounts explicitly for multiple intersections. [Alon–Kahn–Seymour, *Large induced degenerate subgraphs*](https://www.cs.tau.ac.il/~nogaa/PDFS/Publications/Large%20induced%20degenerate%20subgraphs%20in%20graphs.pdf)

## Encoding a spanning cactus

In the selected family two cycles meet in at most one tetrahedron, no three meet at a tetrahedron, and the graph of intersections is a forest. The cycles share no edge. A shared nonloop edge would give two common tetrahedra; a shared loop would mean the two simple cycles were the same loop, excluded by independence. In each component, successively attach leaf cycles along their unique common tetrahedron. This shows that the union is a cactus with precisely the \(p\) selected cycles as its cycle blocks.

Include every unused tetrahedron as an isolated vertex and add edges of \(G\) joining the resulting components along a spanning tree. The result is a connected spanning cactus with \(N\) vertices and \(N-1+p\le2N\) edges. Every exceptional edge in it is a bridge. Let their number be \(b'\le b\).

There are at most \(C^N\) records for this skeleton. A cactus is planar, so choose an auxiliary rooted plane embedding and encode its vertex/block incidence tree, with the vertices of each cycle listed in their cyclic order. Equivalently use the exponential count of rooted plane maps with at most \(2N\) edges. This auxiliary embedding is not an assumption about an embedding of the dual graph. It gives a numbering of the tetrahedra. At each tetrahedron assign the incident half-edges to its four distinct faces and record its corner partition. At each skeleton edge record its affine face gluing and whether it is exceptional. These local choices are bounded independently of \(N\). No permutation of the cycle blocks or attachment vertices is left unrecorded.

## The colour saving survives shared tetrahedra

As in the original slot encoding, every tetrahedron has four formal slot variables. Their actual global labels are all distinct: repeated occurrences of a cluster use its distinct slot positions. A nonexceptional face gluing equates three pairs of variables and respects these global labels.

On a selected cycle of length \(a\), the equality graph has \(4a\) vertices and \(3a\) edges. Direct the equalities around the dual cycle; every variable has at most one incoming and one outgoing edge. At the tetrahedron where the cycle changes corner part, its two incident faces omit different slots. At most two equality circuits can pass around the full cycle. Hence this equality graph has at most \(a+2\) components, exactly as in the vertex-disjoint argument.

For a connected cactus with no exceptional edge, start at one tetrahedron and build along its block tree. A bridge attaches one new tetrahedron and equates three distinct old components with three distinct new components, adding one component in total. A cycle block of length \(a\) attaches along one existing tetrahedron. The four slots at that tetrahedron belong to four distinct equality components on each side, because every equality respects their distinct true labels. Joining the two pieces therefore subtracts exactly four components. The cycle adds at most \((a+2)-4=a-2\) components while adding \(a-1\) new tetrahedra. It saves one component compared with bridge attachments. Thus the equality graph has at most \(N+3-p\) components.

Delete the \(b'\) exceptional bridges of the full skeleton. Apply the preceding argument to its \(b'+1\) components and add their bounds. Ignoring equalities on those exceptional bridges leaves at most
\[
                         N+3-p+3b'
\]
formal components. This argument uses true global labels only to prove the bound; the decoder does not store those labels.

For each nonexceptional skeleton gluing record also the bijection between its three formal face slots induced by equality of the true global labels. There are at most six choices. With repeated cluster occurrences this need not be the same as the affine vertex bijection, so it is separate data. These choices cost only \(C^N\) and let the decoder reconstruct the formal equality components.

Give the global slots independent colours from a palette of size \(\lceil N^{1/3}\rceil\). As in the [original colour argument](homology-palette-saving.md#colour-equalities-around-the-packed-cycles), some colouring leaves only \(O_D(N)\) candidate nonexceptional face pairs with matching colour multisets. Store a colour on each formal component, select the remaining nonexceptional gluings from this candidate list, and pair the remaining exceptional faces. For fixed cluster bound \(D\), the resulting count is
\[
                C_D^N N^{(N-p)/3+b},\qquad
                p\ge\frac{m^2}{15N+m},\quad m\ge h-t-3b.
\]

## Combining the two ranks

The low-rank signed-port count is \(C_D^N N^{(2h+t)/3}\). Set \(s=1/3-\theta\) and \(\delta=s^2/22\). Choose fixed \(D\) sufficiently large that \(b/N\le\delta/100\). If \((2h+t)/3\le(1/3-\delta)N\), use that count.

Otherwise \(t\le\theta N\) gives
\[
 h-t-3b\ge(1.5s-1.53\delta)N=cN.
\]
Since \(s\le1/3\), we have \(c\ge1.476s>0\) and \(c\le1/2\). The function \(x^2/(15N+x)\) is increasing for \(x\ge0\), so the cactus packing gives
\[
 \frac p3-b
 \ge\left(\frac{1.476^2}{46.5}-\frac1{2200}\right)s^2N
 >\frac{s^2}{22}N=\delta N.
\]
Apply the high-rank colour count. Summing over the possible integer values of \(h,t\) costs only an exponential factor. At \(\theta=0\), \(\delta=1/198\), proving the assertion.

The same bound applies to the number of actual free subgroups giving rational homology spheres and to their positive determinant sum: each oriented triangulation has at most \(12N\) based flags, and its determinant weight is at most \(9^{N+1}\). It therefore also sharpens the upper estimate for the positive wreath-product event in [positive-homology-count.md](positive-homology-count.md). These are consequences of the incidence-sensitive encoding, not an evaluation of the full character sum. Historical priority for the resulting triangulation exponent is not asserted.

## Limiting exponent from the same two estimates

For fixed \(s=1/3-\theta>0\), the coefficient \(b/N\) can be made arbitrarily small by choosing a sufficiently large fixed cluster bound \(D\). For a candidate saving \(\delta\), failure of the low-rank estimate to reach the target gives \((h-t)/N>3(s-\delta)/2\). In the limit \(b/N\to0\), the high-rank saving supplied at this threshold is
\[
         \frac{(s-\delta)^2}{2(10+s-\delta)} .
\]
For every \(0<\delta<\delta_*(s)\), this exceeds \(\delta\) strictly, so continuity allows a positive fixed \(b/N\) tolerance and a fixed \(D\). Here \(\delta_*(s)\) is the smaller root of \(3\delta^2-(20+4s)\delta+s^2=0\), namely
\[
        \delta_*(s)=\frac{10+2s-\sqrt{100+40s+s^2}}{3}.
\]
In particular,
\[
 \limsup_{N\to\infty}\frac{\log R_N}{N\log N}
       \le \frac{\sqrt{1021}-29}{9}\approx 0.328121 .
\]
For every fixed \(\varepsilon>0\) this argument gives \(C_\varepsilon^N N^{((\sqrt{1021}-29)/9+\varepsilon)N}\). The point-intersection argument in this note gives the explicit strict saving \(1/198\) with an exponential remainder. The shared-edge argument gives a smaller exponent with an exponential remainder. [Shared-edge bound](shared-edge-meridian-packing.md#the-global-bound)
