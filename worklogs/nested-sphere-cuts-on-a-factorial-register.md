# Linear-size sphere surgery on every registered permutation

For every permutation \(\lambda\) of \(m\) stations, the baseline [return-packet construction](sparse-return-tests-on-a-registered-permutation.md#several-tests-on-the-same-generators) has a nested planar seed with an explicit system of disjoint material spheres. Cutting a computable subset and capping produces a triangulation of \(S^3\) with \(O(m)\) tetrahedra. In particular the \((m-1)!\) full cycles all pass the topological test at linear cost. The count of distinct *outputs* depends on recovering which caps were paired before surgery.

## The intersection matrix

Take no extra test rows. The \(i\)th old triple is \((a_i,b_i,c_i)\). The old registration is the identity and the rooted circular order is
\[
               a_1,\ldots,a_m, b_m,c_m,b_{m-1},c_{m-1},\ldots,b_1,c_1 .
\]
The old triples are nested and oriented noncrossing on both hemispheres. Insert the consecutive packet of \(E_i\) before \(c_{\lambda i}\), in order \(E_{i,c},E_{i,a},E_{i,b}\), and use the baseline arrows. The two selected bigons for station \(i\) each read \(E_i x_i\). The remaining words reduce to one positive product per \(\lambda\)-cycle, up to inversion and duplication. The group of the thickening \(M\) is therefore free of rank \(r=m-c(\lambda)\), where \(c(\lambda)\) counts all cycles.

The two selected bigons at station \(i\) give a normalized sphere \(S_i\) with two vertices, two edges and two faces. At one vertex its link is the circle formed by the two hemisphere arcs from \(a_i\) to \(b_i\). At the other it is the circle formed by the arcs from \(E_{i,a}\) to \(E_{i,b}\). The latter encloses a sector with no equatorial slots. All these link circles are disjoint. The [relative triangulation of the vertex ball](projective-plane-cuts-for-registered-returns.md#installing-the-cuts-at-the-presentation-vertex) spans them with disjoint proper disks and makes the \(S_i\) disjoint material spheres. Its size is linear even at nesting depth \(m\), since each link disk is used on exactly two chamber boundaries.

Use \(D_i=\{i+1,\ldots,m\}\). On omitted old slots the indicator of the \(a_i\)-to-\(b_i\) sector is precisely \({\bf1}_{D_i}\). A loop representing \(x_j\) can traverse its omitted tube strip from the incoming equatorial site \(c_{\lambda j}\) to the outgoing site \(c_j\), and close in the vertex ball. The strip is disjoint from the selected sheets. For a spanning disk in the ball the intersection parity of the closing path is the difference of the endpoint-side indicators. Neither endpoint is in the packet's empty sector. Thus the mod-two intersection is
\[
             S_i\mathbin{\cdot}x_j
               ={\bf1}_{D_i}(j)+{\bf1}_{D_i}(\lambda j).
\]
This uses the omitted strip also when \(i=j\), so the loop never has to be placed on its own selected sphere.

The suffix rows for \(1\le i<m\) form a basis of station functions modulo constants over \(\mathbb F_2\). The kernel of \(f\mapsto (f(j)+f(\lambda j))_j\) consists of functions constant on each cycle. Hence the intersection matrix has rank \(r\). Choose any \(r\) independent rows, for example the first independent rows in the fixed nested order. For a full cycle every row with \(i<m\) is used.

## Surgery and the cost of its inverse

Cut \(M\) along the selected \(r\) spheres. The complement is connected. Otherwise its connected dual graph has a nontrivial cut, and every closed path crosses that cut evenly, giving a nonzero linear dependence among the selected intersection rows. Reattaching disjoint pairs of simply connected sphere boundaries to the connected cut manifold \(Y\) gives, by van Kampen,
\[
                         F_r\cong\pi_1(Y)*F_r .
\]
The factor \(\pi_1(Y)\) is a subgroup of a free group and therefore free. Abelianization now forces it to have rank zero. Consequently \(Y\) is simply connected. Duality and the exact sequence of \((Y,\partial Y)\) give \(H_1(\partial Y;\mathbb Q)=0\), so every boundary component is a sphere. Capping gives \(S^3\) by the Poincaré theorem. Cutting along material triangles and coning both the new and original sphere boundaries costs \(O(m)\) tetrahedra in total.

Before cutting, the rooted equator and finite-role markings read \(\lambda\). Every selected sphere meets this equator at four slots, two old and two in its packet. After cutting, following an equatorial interval through one of these slots would require crossing to its mate on the other boundary copy. Retaining the interval pieces and the cap roles alone supplies no such instruction.

There is a safe inverse bound. Mark the cap types and the cells used by the original decoder on the quotient-size table, at \(\exp(O(m))\) cost. Pair the \(2r\) surgery caps in at most \((2r-1)!!\) ways. Each gluing map between triangulated spheres is determined by the image of one triangle flag. The product of these choices costs \(\exp(O(m))\) since the boundaries have linear total area. This yields a counted forward construction, with at most \((2r-1)!!\exp(O(m))\) registered preimages per unlabelled triangulation for fixed \(m,r\).

Merely lowering \(r\) in this bound cannot give the desired gain. The number of permutations at that rank is the unsigned Stirling number \({m\brack m-r}=e_r(1,\ldots,m-1)\), by the cycle-count generating function. Consequently
\[
       \frac{{m\brack m-r}}{(2r-1)!!}
        \le \frac{[m(m-1)]^r}{(2r)!}
        \le \exp(m) .
\]
The first inequality expands the \(r\)th power of the sum of the elementary variables. The second follows by taking the \(2r\)th term of the exponential series for \(m\). This compares the source with the generic pairing allowance. It leaves open a smaller actual fibre. For example, a uniform fibre bound of \((m-1)!/h(m)^m\) for finite-role marked outputs along full cycles, with \(h(m)\to\infty\), would survive the additional exponential loss on forgetting the markings. The factor can grow arbitrarily slowly.

## What the cut chambers record

Temporarily split along all \(m\) of the \(S_i\) to inspect the two sides of every tube. Let \(R_0,\ldots,R_m\) be the main chambers of the cut vertex ball, with \(c_i\) in \(R_{i-1}\), and let \(F_i\) be the empty pocket enclosed by the small disk at packet \(E_i\). A small pocket lies just before \(c_{\lambda i}\). At both ends of a tube its third, omitted strip determines which side is outside the selected sheet. Thus the outside halves of both \(x_i\) and \(E_i\) join \(R_{i-1}\) to \(R_{\lambda i-1}\), and both inside halves join \(R_i\) to \(F_i\). This describes the incidence of the actual cut tubes with the vertex chambers.

For a full cycle, collapsing the parallel copies of each connection leaves a cycle on the \(m\) main chambers \(R_0,\ldots,R_{m-1}\), a pendant pocket at \(R_i\) for \(1\le i<m\), and the separate pair \(R_m,F_m\). In this graph the rooted cycle can be read, but which vertex was the next in the original *nested* order cannot be read from the pendant pockets. Distinguishing the side of \(S_m\) to be restored only marks its location. A proof of small inverse fibres would have to use more of the triangulation, or carry a further registration through surgery.

Keeping every cut equator interval also admits an explicit check. Denote the outer and inner cap of \(S_i\) by \(U_i,V_i\) and put \(\rho=\lambda^{-1}\). Collapse each cap to one marked vertex in this auxiliary graph. The interval starting at \(b_i\) reaches the outside of packet \(E_{\rho i}\), giving a direct edge \(U_i U_{\rho i}\). For \(i>1\), the intervals from \(a_{i-1}\) to \(a_i\) and from \(E_{\rho i,b}\) through \(c_i\) to \(b_{i-1}\) give a second path between the same two outer caps, via \(V_{i-1}\). At \(i=1\) this second path is direct by cyclic wraparound. Each \(V_i\) carries the short interval inside its packet as a loop, and the interval from \(a_m\) to \(b_m\) is a second loop at the separate \(V_m\). The result for a full cycle is a cycle of identical triangles, except for the doubled end edge, with one loop on each intermediate inner vertex. Rooting it and remembering the location of the uncut seam distinguishes at most polynomially many positions. This calculation concerns the interval graph and leaves open an inverse using other material cells.

The [finite verifier](verify_sparse_return_packets.py) reads the old and new lens intervals, omitted arrows and chamber incidences directly from the expanded slot tables. It checks the intersection rank and the doubled edge formula on all 5,913 permutations through seven stations, including 874 full cycles.

    python3 -B worklogs/verify_sparse_return_packets.py --nested-max 7

The [exact count of retained orders](counting-the-orders-retained-by-nested-sphere-cuts.md) determines the fibre when every surviving piece of the old order is used. The [block construction](sphere-cuts-that-preserve-block-registrations.md) moves the surgery spheres onto auxiliary stations and keeps the real port lists and their edge pairing.
