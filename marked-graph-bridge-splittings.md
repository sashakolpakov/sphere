# Heegaard spines and knot bridge positions from a physical opening

Open a triangulation of a closed connected orientable three-manifold \(M\) on a spanning tree of its tetrahedron dual. Write \(B\) for the resulting stacked ball. Let \(A\) be any spanning subgraph of the true primal graph, including all its vertices. Write \(f=c(A)\), \(c=c(\widetilde A)\) for its full physical preimage in \(B\), \(q=\beta_1(A)\), and \(k=c-f\). Generalized face tables of manifolds are allowed.

If \(\widetilde A\) is connected, a regular neighbourhood of \(A\) and its exterior form a genus-\(q\) Heegaard splitting of \(M\). In the exterior **all** unmarked primal edges, truncated at the vertex balls, form a simultaneously boundary-parallel system of arcs. For every simple edge knot \(K\), this splitting gives

\[
                    b_q(K)\le |E(K)\setminus E(A)|.
\]

Here \(b_g\) minimizes the number of bridges over genus-\(g\) Heegaard positions, with \(b_g=0\) permitted when the knot is isotopic onto the surface. For arbitrary \(A\),

\[
        g_{\mathrm{Heeg}}(M)\le q+k,\qquad
        b_{q+k}(K)\le |E(K)\setminus E(A)|.
\]

These statements concern the physical marked graph \(A\). The optimized orientable genus of the abstract all-marked corner graph \(S\cup D\) also permits spanning trees without this description. [Primal-graph marking and exact colour budget](marked-primal-cycles-and-corner-pairings.md#a-spanning-tree-of-the-opened-ball)

## The exterior of the marked graph

First assume that \(\widetilde A\) is connected. Its image \(A\) is connected. Let \(U=\nu(A)\), a genus-\(q\) handlebody made of vertex balls and one tube for each marked edge, and let \(W=\overline{M\setminus U}\). The exterior is connected since \(M\) and \(\partial U\) are connected.

Use the collar construction of the [primal-tree bridge proof](stellar-primal-tree-witnesses.md#a-bridge-sphere-from-the-opened-ball). Its geometric input is connectedness of \(\widetilde A\); cycles in \(A\) do not affect the construction. Every old edge of the stacked ball lies on \(\partial B\). Choose the sublevel neighbourhood \(U\) obtained by assigning value zero to barycentres of old cells in \(A\), value one to the others, extending linearly on flags and cutting at \(1/2\). On parameter simplices this respects all affine face gluings, including repeated occurrences. At a true vertex it gives a ball, and along each marked open edge it gives a product tube, with distinct attaching disks for the two germs of a loop edge. On \(\partial B\) its preimage is a surface regular neighbourhood of the entire connected graph \(\widetilde A\) and has complementary disks. Push \(\partial B\) slightly into its injective interior by a collar respecting this regular level. The images of the complementary disks are now disjoint properly embedded disks in \(W\).

Choose one lifted occurrence of every unmarked true edge. Its truncated middle is a proper arc of the complement of the marked neighbourhood on \(\partial B\). The arcs have distinct endpoints at distinct edge germs and disjoint interiors. The collar simultaneously isotopes them onto the proper disks in \(W\), with endpoints moving on \(\partial W\). The inward collar rectangles have disjoint interiors, and the quotient embeds them away from their original edge arcs. Arcs lying on disjoint proper disks are simultaneously boundary-parallel, by cutting off outermost arcs on each disk and using parallel copies for nested subdisks. This uses no assumption on the topology of \(W\).

Drill regular tubes of all these arcs from \(W\), to obtain \(H\). Together with \(U\), the tubes form a regular neighbourhood of the full primal one-skeleton. Its complement \(H\) is the usual dual handlebody, with one ball for each tetrahedron and one handle for each paired face. Conversely, drilling a boundary-parallel arc adds a one-handle to \(W\); the part of a bridge disk left after drilling is a cocore of this handle. This follows in the product neighbourhood of the bridge disk, where cutting along the truncated disk removes the drilled tunnel up to a boundary collar. The disjoint bridge disks give disjoint cocores whose simultaneous cut in \(H\) recovers \(W\). Cutting a handlebody on disjoint properly embedded disks leaves handlebodies. Thus \(W\) is itself a handlebody, of genus \(q\) by its boundary. [Hensel, *A Primer on Handlebody Groups*, §2, p. 6](https://www.math.lmu.de/~hensel/papers/hno4.pdf#page=6)

## Knots and disconnected physical preimages

For a simple edge knot \(K\), set \(m=|E(K)\setminus E(A)|\). If \(m>0\), its exterior tangle consists of a subset of the already trivialized arcs. Its interior tangle follows vertex-disjoint subpaths of \(A\), with end spokes in vertex balls. Isolated vertices count as paths of length zero. Each path has a bridge disk obtained by taking a strip along each edge tube and coning a joining arc on each intervening punctured vertex sphere. The components use disjoint vertex balls and tubes. This proves the \(m\)-bridge bound. If \(m=0\), the embedded cycle itself lies in the spine \(A\). Pick a side strip along each of its tubes and connect consecutive strips by coning a simple arc on each punctured vertex sphere. These assemble into an annulus from the cycle to a curve on \(\partial U\); for a loop edge its two attaching disks are distinct. This gives the zero-bridge case. The curve is even primitive on the \(U\) side, since it meets the transverse disk of any one of its edge tubes once.

For general \(A\), join the \(c\) components of \(\widetilde A\) by successively marking the true colour of an edge of the connected physical ball graph whose endpoints lie in different components. This uses \(j\le c-1\) additional true edges. The resulting graph \(A'\) is connected and has connected physical preimage. Its cycle rank is \(h=q+j-(f-1)\le q+c-f\), since exactly \(f-1\) edge additions merge true components. Its Heegaard surface uses at most \(m\) bridges for \(K\). Stabilize away from the knot and its bridge disks to reach genus \(q+k\), if needed. In the zero-bridge case take the stabilization disk away from the surface curve. This proves both bounds for disconnected physical preimages.

For a supplied opening and marked graph these upper bounds can be certified in \(O(N)\) word operations. Traverse the true edge classes and the physical marked graph to compute \(q,f,c\). To obtain \(A'\) without repeated connectivity tests, contract the initial physical marked components, choose a spanning tree of their connected quotient graph, and mark the true colours of those at most \(c-1\) physical edges. Marking every occurrence of the selected colours still takes \(O(N)\) time. The resulting full preimage is connected, and \(\partial\nu(A')\) specifies the proved Heegaard surface. This assumes a valid closed orientable manifold table and supplied opening; it does not find marks minimizing \(q+k\), or claim linear-time sphere recognition for arbitrary inputs.

## A linear lower bound for every opening, with a refinement tradeoff

Write \(\sigma(T)=\min(q+k)\), minimizing over the marked graph and the opening. Let \(K_r\) be the \((3,2)\) torus knot followed by \(r\) successive \((3,2)\) cablings in Zupan's meridian–longitude convention. His slope hypothesis is \(|3-3\cdot2\cdot2|=9>1\). In genus \(g<r\) the recursion doubles the previous bridge number, in genus \(r\) it gives \(\min(9,2)=2\), and above genus \(r\) it gives zero. Starting with the trefoil spectrum \((2,0)\), this yields

\[
 b_g(K_r)=2^{r+1-g}\quad(0\le g\le r),\qquad b_g(K_r)=0\quad(g>r).
\]

[Zupan, *Bridge spectra of iterated torus knots*, Theorem 6.1](https://arxiv.org/pdf/1301.7689#page=26)

There are honest spheres \(T_r\) of size \(\Theta(r+1)\) carrying \(K_r\) on a fixed number \(e_0\) of edges. Use a fixed trefoil exterior, \(r\) copies of the marked cable space \(C_{3,2}\), and a fixed solid torus attached meridian to meridian at the last knot exterior. Its core is the marked knot. Zupan's decomposition identifies the longitude–meridian bases on each successive interface, so the same parametrized torus chart suffices at every copy. Choose finite relative triangulations of these fixed blocks with that common chart and with the cap core an edge cycle. A common derived subdivision makes each boundary a full subcomplex, so gluing independent copies with disjoint interiors gives a simplicial complex. The repeated block sizes and the core edge count are now constants. No slope of increasing description length is supplied at an interface. [Zupan, §3, pp. 8–9](https://arxiv.org/pdf/1301.7689#page=9)

The bridge bound applied at \(g=\sigma(T_r)\) gives

\[
                   \sigma(T_r)\ge r+1-\log_2(e_0).
\]

For any actual simplicial refinement \(T'\) on \(s\) tetrahedra, the same knot remains an edge cycle, now of length at most \(6s\). The same argument, including the immediate case \(\sigma(T')>r\), gives

\[
                   \sigma(T')+\log_2(6s)\ge r+1 .
\]

Thus bounded \(\sigma\) requires exponential refinement size. More generally if \(\sigma(T')\le C s/\log(s+1)\), then \(s=\Omega_C(r\log(r+1))\). Indeed \(s\ge |T_r^{(3)}|=\Theta(r+1)\). For \(s\le r^2\), the logarithmic term in the displayed inequality is \(O(\log r)\), and rearranging gives the claim. Larger \(s\) already satisfies it. This topological obstruction applies to every opening and every mark on an honest input and to arbitrary adaptive refinements. The [bounded-valence colour obstruction](marked-primal-cycles-and-corner-pairings.md#a-spanning-tree-of-the-opened-ball) concerns the number of physical edges covered by each true colour on a one-vertex table. The unrestricted corner genus remains a separate parameter.

## The full sphere count persists where this cost is linear

The obstruction need not be confined to the displayed cable family. Let \(Z\) be any honest \(n\)-tetrahedron sphere. Choose the module \(T_n\) above with an ordinary tetrahedron disjoint from its marked knot; a fixed subdivision in a fixed end block supplies one if necessary. Remove its interior and the interior of one tetrahedron of \(Z\), and identify the two tetrahedral boundaries. The result \(Y\) is an honest sphere with \(m\le an\) tetrahedra for an absolute constant \(a\). Its marked knot is still \(K_n\) on \(e_0\) edges: connected sum with a sphere, performed away from the knot, preserves its ambient knot type. Consequently

\[
                 \sigma(Y)\ge n+1-\log_2(e_0)\ge\delta m
\]

for some fixed \(\delta>0\) and all sufficiently large \(n\).

For the inverse mark the \(n-1\) surviving tetrahedra of \(Z\) inside \(Y\). Their induced subcomplex is \(Z\) minus an open tetrahedron. Its four exposed boundary faces are recovered from the marked subset; adding one tetrahedron on that boundary recovers \(Z\). There are at most \(2^m\) subset marks. No matching of the knot or of individual cable blocks is needed. Writing \(S_n^{\mathrm{simp}}\) for honest sphere triangulations and \(S_m^{\sigma\ge\delta m}\) for this restricted class gives, after adjusting constants for finitely many small sizes,

\[
 S_n^{\mathrm{simp}}\le C^n\sum_{m\le an}S_m^{\sigma\ge\delta m}.
\]

Together with inclusion in the full sphere class this preserves the exponential-versus-superexponential growth question. The [fixed derived subdivision and parent inverse](sphere-reduction.md) give the same growth-scale conclusion for generalized inputs. Thus discarding the sector with linear \(\sigma\) would discard an equivalent counting problem. This makes no lower bound on the actual growth rate and no lower bound on the unrestricted corner genus \(p\).

## Partial destabilization and the cost of standardizing disk systems

There are \(N\)-tetrahedron generalized triangulations of \(S^3\) on which **every pair of complete standardizing disk systems** for the native Heegaard splitting has \(\Omega(N)\) individual meridians on the primal side, each crossing the native primal disk system at least \(2^{cN}\) times in geometric minimal position. This holds for every choice of the native spanning trees. Consequently an inverse record that writes each of these intersection numbers separately in binary can require \(\Omega(N^2)\) bits. The estimate measures these particular records and leaves shared descriptions of the disk systems open.

Let the primal handlebody be \(H\), its complementary handlebody \(H'\), and their common genus \(g\). Write \(\beta\) for the boundaries of the native complete meridian disks of \(H\), one transverse to each primal edge outside a spanning tree. Suppose the knot \(K\) is a single loop edge. Every primal spanning tree omits that edge. Let \(D_1,\ldots,D_g\) in \(H\) and \(E_1,\ldots,E_g\) in \(H'\) be complete systems with geometric intersections \(|\partial D_i\cap\partial E_j|=\delta_{ij}\), the standard position supplied by Waldhausen. Put \(w_i=\max\{1,i(\partial D_i,\beta)\}\). For **every** subset \(J\) we have
\[
                     b_{g-|J|}(K)\ \le\ \max\Bigl\{1,\sum_{i\in J}w_i\Bigr\}.
\]

Put the disjoint \(D\)-boundaries simultaneously in minimal position against \(\beta\), carrying the \(E\)-boundaries along by the same surface isotopy. Separate parallel curves. Cutting \(H\) along its native disks leaves a ball, with paired spots for the two sides of each disk. On its spotted boundary sphere, \(\partial D_i\) contributes \(i(\partial D_i,\beta)\) disjoint arcs if it meets \(\beta\), or one circle otherwise. Choose corresponding generic points on the rims of the two spots for \(K\). Join them across the complementary regions of the selected arcs and circles using a simple path in the region adjacency graph. A connecting arc can be taken embedded inside each visited region. Each selected piece is crossed at most once. Regluing at the corresponding endpoints gives a simple boundary representative \(k\) meeting the selected \(D\)-boundaries at most \(\sum_{i\in J}w_i\) times. It represents the actual knot in \(H\). Indeed cutting the single primal loop at its native transverse disk gives a single boundary-parallel arc in the cut ball, following its two edge stubs to the primal vertex. Any boundary arc joining the corresponding spots, pushed into the ball and continued across that one handle, gives an isotopic knot.

Transfer disjoint collars \(D_i\times[-1,1]\) for \(i\in J\) from \(H\) to \(H'\). Cutting \(H\) along these disks gives a genus-\((g-|J|)\) handlebody. Attaching the corresponding 2-handles to \(H'\) cancels the \(|J|\) distinct 1-handles dual to \(E_i\), giving a handlebody on that side as well. Choose the collars thin enough that at each crossing \(k\) runs straight across the collar. If there are \(m>0\) crossings in total, the remaining \(m\) arcs of \(k\) lie on the compressed surface and admit mutually disjoint bridge disks after a small push to the \(H\) side.

On the other side, consider one attached \(D_i^2\times[-1,1]\) carrying \(m_i>0\) strands. Move these parallel cocore arcs slightly into the handle. Take \(m_i\) disjoint parallel copies of \(E_i\) meeting the attaching annulus in parallel intervals near its single intersection with \(\partial D_i\). Their positions may be chosen in a small interval avoiding the strand positions. Disjoint chords of \(D_i^2\) connect the strand positions to the parallel-copy positions in reverse boundary order. The products of those chords with \([-1,1]\), joined to the corresponding \(E_i\) copies, are mutually disjoint bridge disks. Their boundaries outside the strands lie in the compressed surface. Different indices use disjoint handle collars and disjoint disk neighbourhoods in \(H'\). This realizes an \(m\)-bridge position. If \(m=0\), the knot lies on the compressed surface and a local perturbation suffices for the displayed bound.

For the application use the repeated cable \(K_r\) and fixed blocks above. A fixed generalized meridional cap can be chosen with its core a single loop edge. Triangulate \(D^2\) with an interior vertex \(u\), triangulate its prisms over \([0,1]\) with a consistent vertex order, and identify the end disks by the identity. The vertical edge \(u\times S^1\) is the core. A fixed boundary collar accommodates the parametrized torus chart of the cable exterior without changing this edge. Thus \(N=\Theta(r+1)\) and \(g=N+1\). Put \(h=\lfloor r/2\rfloor\) and order the \(w_i\) increasingly. Apply the inequality to the \(g-h\) least expensive disks. The cable bridge spectrum gives
\[
                    2^{r+1-h}=b_h(K_r)\le(g-h)w_{g-h}.
\]
Here \(g>r\), since the core knot lies on the native genus-\(g\) surface and has \(b_j(K_r)>1\) through genus \(r\). The same choice of the \(g-h\) cheapest disks gives \(w_{g-h}\ge 2^{r+1-h}/(g-h)\) for each \(0\le h\le r\). For \(h=\lfloor r/2\rfloor\), at least \(h+1\) widths meet this bound. Consequently
\[
                    \sum_{i=1}^g \log_2\!\bigl(1+i(\partial D_i,\beta)\bigr)=\Omega(N^2)
\]
uniformly over both standardizing disk systems and the native spanning trees. This is the cost of separate binary width fields on the original Heegaard surface, before any assignment of reconstruction costs to handleslide histories. It does not bound the number of native sphere triangulations. [Zupan, Theorem 6.1](https://arxiv.org/pdf/1301.7689#page=26)
