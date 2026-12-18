# Three ordered pools and a factorial return calculation

Here is a finite algebraic target for repairing a packet. Its counting and group conclusions hold exactly in the weighted return model below. A sphere lower bound would additionally require a bounded-cost realization of these weights and independently variable orders by the actual mother-group returns.

For an index set of size \(k\), use three ports \(A_i,B_i,C_i\) for each index and put
\[
  V(A_i)=X_i,\qquad V(B_i)=V(C_i)=1
\]
in the free group on \(X_1,\dots,X_k\). The packet transition \(L\) cyclically sends \(A_i\) to \(B_i\) to \(C_i\) to \(A_i\), with unit weight. Let \(f,g,h\) be full index cycles satisfying \(hgf=1\), composing as functions. Initially let \(R_0\) run through the three pools separately in these orders, and give a clock step from \(d\) to \(R_0d\) the weight \(V(d)^{-1}V(R_0d)\).

The returns of \(LR_0\) are three-step circuits. The one starting at \(A_i\) visits \(B_{fi},C_{gfi}\) and returns to \(A_i\). Its entire weight is \(X_i^{-1}X_{fi}\); the other two clock steps use only unit values. Hence this preliminary circuit family identifies every \(X_i\) with the same generator.

A single full clock can enforce triviality as well. Choose one \(i\) and reassign the following three outgoing clock steps, leaving all others as in \(R_0\).
\[
     R(A_i)=C_i,\qquad R(B_{fi})=A_{fi},\qquad
     R(C_{gfi})=B_{gfi}.
\]
These are the three original targets in cyclically permuted order, one from each of the three previously disjoint clock cycles. Consequently \(R\) is one cycle on all \(3k\) sites. Now weight a clock edge by \(V(d)^{-1}V(Rd)\). The three indicated sites are fixed points of \(LR\). Their weights are \(X_i^{-1},X_{fi},1\), respectively. The other \(k-1\) three-step circuits persist with all their weights. Thus the actual positive-direction first-return products in this weighted model normally generate the whole free group. There are \(3k\) clock steps.

## An explicit factorial family of three long orders

For \(k=2m+1\), fix \(f\) as follows. Take the even and odd sites in cyclic order on \(\mathbb Z/(2m)\), and an extra site \(*\). Let \(f_0\) advance cyclically on the first \(2m\) and fix \(*\). Put \(f=(*\ 0)f_0\). On the even sites choose any \(m\)-cycle \(\pi\), numbering each even or odd pool by \(0,\ldots,m-1\). Define \(b_0\) to act by \(\pi\) on the evens, by \(\pi^{-1}\) on the odds and to fix \(*\). On the ordinary sites \(b_0f_0\) exchanges parity. Its square on the even pool is \(\pi t\pi^{-1}\), where \(t\) is their cyclic successor in the numerical indexing. It therefore has one \(2m\)-cycle on the ordinary sites.

Set \(g=(*\ 1)b_0(*\ 0)\). The first transposition applied on the right joins the extra site to the even cycle, and the one on the left joins the resulting cycle to the odd cycle. Thus \(g\) is full. So is \(gf=(*\ 1)b_0 f_0\), since it joins the extra site to the ordinary \(2m\)-cycle. Take \(h=(gf)^{-1}\). This gives \((m-1)!\) different numbered triples over the single fixed \(f\); recovering \(g\) recovers \(b_0\) and \(\pi\).

With the three roles named, \(L\) identifies the indices across the pools. The three cross-pool steps of \(R\) are exactly the replaced steps. Reconnecting their departures and arrivals within each pool recovers the three original full cycles. An unrooted simultaneous relabelling preserving fixed \(f\) costs at most \(k\), its centralizer order. Thus even the unrooted abstract input inventory is factorial at linear size.

## What a physical packet must retain

In the [actual geodesic-prefix comparison groupoid](preserving-the-exact-group-when-local-clocks-are-joined.md) a free symbol starts on every fourth-row arrow. The weighted source above instead starts with only the \(k\) surviving generators \(X_i\). A physical realization must derive the two unit pools and the displayed arrow weights from its old return relations, keep the three orders recoverable, and realize the stated packet and clock transitions. Merely assigning the unit values by hand gives a quotient and cannot establish finiteness of the physical stabilizer.

In the [sextuple's short-cap presentation](factorial-registrations-at-three-interior-corners.md), one can choose the common coordinate on \(B_{\pi i},C_{\pi i}\) to be one; the other register carries its remaining free generator. That construction obtains the equality from a cap using consecutive exterior visits at \(B_j,C_j\). With three separately ordered contiguous pools of visits this does not permit the two independent free cyclic orders used in the factorial family above. The unresolved task is to derive neutral transport in both orders at the same time.

## Neutral cycles can all have lengths two and three

Only \(f\) needs to be a full cycle. Take arbitrary \(g\), put \(h=(gf)^{-1}\), and again start with the separate clock cycles of \(f,g,h\) in the three pools. The returns of \(LR_0\) are the same \(k\) triangles. Make the bipartite graph with a vertex for every \(g\)- and \(h\)-cycle and one edge named \(t\) linking its two containing cycles. The graph is connected since \(\langle g,h\rangle\) contains \(f\). Choose a spanning tree with edge set \(K\), and write \(J=g^{-1}(K)\).

For a distinguished tree edge \(t=g j\), make the previous three-way splice at the triangle starting at \(A_{f^{-1}j}\). For every other tree edge \(t=g j\), interchange the two neutral clock targets previously used by \(B_j,C_t\). Their new successors are \(C_{f^{-1}j}\) and \(B_t\), respectively. Each such operation merges two distinct current clock cycles since the selected edges form a tree. In the return permutation it splits its own original three-step triangle; the different triangles have disjoint sites and target sets. The two changed clock steps have weight one both before and after. Hence the two new return words imply the old triangle word. The distinguished splice kills the two generators at its ends, as above. We obtain one full clock and a trivial group for every \(g\).

The splices cost at most \(4^k\) in inverse multiplicity, even when their number is linear. The roles and \(L\) register sites across the three pools. The unique interrupted \(A\)-successor is recovered using the unique step \(B_j\to A_j\), so \(f\) is recovered. Read \(J\) from the \(B\) sites leaving that pool, read \(K\) from the \(C_t\to B_t\) steps, and read \(g\) off \(J\) and \(h\) off \(K\). Choose an arbitrary reference extension \(g_0\) by sending \(J\) bijectively to \(K\); put \(h_0=f^{-1}g_0^{-1}\). Every candidate pair is \(g=\tau g_0, h=h_0\tau^{-1}\), with \(\tau\) supported on \(K\).

Let \(G,H\) be the first returns of \(g_0,h_0\) to \(K\). The actual first returns of \(g,h\) to \(K\) are \(\tau G,H\tau^{-1}\). For the first permutation only the final arrival in \(K\) changes; for the second only the starting position in \(K\) changes. Their product \(HG\) is fixed. These are exactly the two vertex rotations on the selected tree, obtained by retaining only its edge names in each old cycle. A tree with any vertex rotations has one face, so \(HG\) is full. Moreover the two numbers of cycles sum to \(|K|+1\), the vertex count of the tree. Therefore \(\tau G\) is a geodesic prefix of \(HG\) and has at most \(\operatorname{Cat}(|K|)\) possibilities. It determines \(\tau\) and the entire pair. Equivalently, once rooted on its face this is the plane-tree bound. Fixing an origin of the full \(f\) costs at most \(k\) on passing to unrooted records.

In particular one can give every \(g\)-cycle length two and every \(h\)-cycle length three and still retain a factorial inventory. To see this without an asymptotic enumeration formula, use the pairs of full cycles \(f,g\) on \(2m+1\) labels constructed earlier, with \(gf\) full. Draw the abstract orientable dipole map with two vertices, these two cyclic rotations on its named edges, and each edge joining its two copies. Its face traversal on one set of edge ends has permutation \(gf\), up to cyclic conjugacy, so it has one face. Rooting and naming the two vertices cost only a polynomial factor for the dipole count. Expand each vertex into a trivalent plane tree in the same disk, distributing its original ends on the tree in their cyclic order. For \(m\ge1\), a vertex of degree \(2m+1\) gives \(2m-1\) trivalent vertices and \(2m-2\) internal tree edges. This operation keeps the face permutation a single cycle on all new darts because the expanded tree neighborhood is still a disk with the same boundary. Equivalently the face walk detours along both sides of the added tree edges. The expanded map has \(n=12m-6\) darts. Marking the two trees costs \(O(n)\) bits and recovers the old dipole by contraction.

Now take the edge reversal as \(g\) on the darts and the trivalent vertex rotation as \(h\); their product \(hg\) is the sole face cycle. Number the darts along its inverse to put \(f=(hg)^{-1}\) in a fixed cyclic order. The resulting bounded-length neutral systems provide at least \((m-1)!/\exp(O(m))\) distinct unrooted weighted records after the single-clock splices and their inverse accounting. A physical realization may therefore use separate two-site and three-site neutral cycles. It must still realize their simultaneous incidences, gauge the actual arrow labels correctly, and preserve recovery of the weighted record.

## An actual nine-comparison realization with only cotree variables left

The weighted normalization can be partially derived in the physical mother on the very same dart set. Take the full clock \(s=R^{-1}\) and variable row \(p=L^{-1}\), with \(R\) the tree-spliced order above. Each of the two tip rows may be a matching inside the triples \(A_i,B_i,C_i\), with no more than one pair selected per triple in each tip. Require each matching individually noncrossing in the full order \(R\). The identity is also allowed. The tips are geodesic prefixes both of \(p\) and of the reverse clock. By the [actual geodesic-prefix presentation](two-geodesic-prefixes-in-the-nine-comparison-mother.md#common-arrow-coordinates-and-the-remaining-first-returns), begin with one site potential \(z_d\) per site, normalized once in each triple. Each selected tip pair equates its two potentials. A \(p\)-arrow at \(d\) has weight \(z_d^{-1}z_{L^{-1}d}\).

The remaining physical clock words can be read exactly in the weighted convention above. Reverse and invert each return for \(sp=(LR)^{-1}\). A forward step \(d\to LRd\) now contributes \(z_{Rd}^{-1}z_{LRd}\). Cyclically moving the last vertex factor to the front gives the same relator as the product of \(z_d z_{Rd}^{-1}\) around that orbit. Set \(V(d)=z_d^{-1}\), choose \(V(B_i)=1\), and write \(V(A_i)=X_i, V(C_i)=Y_i\). At this point the \(Y_i\) are actual generators.

Write \(j=f i\) and \(t=g j\). If \(t\notin K\) the three-step return reads \(X_i^{-1}X_jY_t^{-1}Y_i\). At an ordinary tree edge the split into two cycles gives \(Y_t^{-1}\) and \(X_i^{-1}X_jY_i\). At the distinguished tree edge, with departure labelled by \(i_*\), the three singleton words are \(X_{i_*}^{-1}Y_{i_*},X_{f i_*},Y_{gf i_*}^{-1}\). These words give the following exact physical presentation before any tips are used:
\[
   Y_t=1\ (t\in K),\qquad X_{f i_*}=1,\qquad
   X_{f i}=X_iY_i^{-1}Y_{gf i}\ (\text{all }i).
\]
The full cycle \(f\) eliminates every \(X\) by successive substitution. There is one closing word, with zero exponent sums since both index orders use every \(Y_i\) once. Consequently the initial free abelian rank is exactly \(k-|K|\). At a surviving cotree index \(t\), the negative occurrence of \(Y_t\) is at \(f\)-clock position \(i=t\) and its positive occurrence is at \(i=h t\).

No comparison tip has been spent to kill the tree variables. Each permitted tip pair imposes one of the genuine relations
\[
       A_iB_i:\ X_i=1,\qquad A_iC_i:\ X_i=Y_i,
       \qquad B_iC_i:\ Y_i=1 .
\]
Here the two displayed site names denote the selected transposition. These two noncrossing matchings may be chosen independently and according to the input. For the trivalent one-face map with \(k\) darts, \(|K|=k/2+k/3-1\); only \(k/6+1\) cotree variables remain. Selecting permissible pins whose prefix equations normally kill these variables on a superexponential stock would finish the sphere transfer.

There is exponential inverse cost at most for this physical version, even if its tips are used. From the named \(p,s\) one recovers \(L,R\). Giving each site one of the three pool roles costs \(3^{3k}\) assignments, and the \(L\)-cycles join the three roles at each label. The existing tree-splice inverse then applies. Thus the physical count would retain a gain unbounded in the logarithm per dart, however slowly it grows. The pin equations have not been proved to succeed on the full factorial inventory.
