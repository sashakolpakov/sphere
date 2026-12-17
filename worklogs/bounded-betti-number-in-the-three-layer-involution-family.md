# Counting the entire three-layer involution family at bounded first Betti number

Let `m` be the number of indices in the three-layer permutation chart. Write \(b=\dim H_1(Q;\mathbb F_2)\) for the group given by its original return equations. For every \(B\ge0\), the number of simultaneous-conjugacy classes with planar comparison and \(b\le B\) is at most
\[
                           C^m(B+1)^{O(B)} .
\]
This includes disconnected contour systems, orientable sewn components and arbitrarily many cyclic index graphs. In particular a fixed group, finite or infinite, has exponential inventory in this family. The constant in the exponential part is absolute. The same estimate is exponential when \(B\log(B+1)=O(m)\).

### The row dependencies for arbitrary components

Use the [three-layer permutations and sewn map](paired-contours-in-the-three-layer-braid.md). Thus \(R\) is a cycle, \(F=KR^{-1}\), \(\delta=\mu F=\tau^2\), and the comparison chords \(\nu=\tau R\mu R^{-1}\tau^{-1}\) are noncrossing inside the individual \(F\)-vertices. The incidence graph of \(K\)- and \(F\)-cycles with one edge per site is a tree. Put \(t=c(\langle F,\mu,\tau\rangle)\) for the number of orbits, \(v=c(F)\), and \(E\) for the number of transpositions of \(\mu\). In the graph with vertices the \(K\)-cycles, edges the transpositions and legs the fixed sites, write \(\ell\) for the number of connected components without legs.

Sew the ribbon contours in pairs or antipodally as prescribed by \(\tau\). This gives \(t\) closed components with total binary first Betti number (total Euler genus)
\[
                         e=2t+E-v .
\]
Label the band edges by \(s_j\) and the seam edges by \(q_i\). Let \(L\) be the binary edge space modulo the sewn-map face boundaries. The boundary map on \(L\) has rank \(v-t\) and its kernel is \(H_1(X;\mathbb F_2)\). The native group homology is the quotient of \(L\) by the remaining \(E\) rows \(h_j=s_j+q_{Rj}+q_{R\mu j}\), written once per transposition. Fixed sites have no additional row. These are the original group relations in the edge coordinates of the sewn map.

The boundary of a sum of rows can be read before performing the sewing. Mark both sites of every selected transposition, giving a dart indicator \(z\). Its row boundary is the sum, over marked \(j\), of \([j]+[Kj]\), where brackets denote \(F\)-vertices. Indeed the two target corners \([\tau Rj],[\tau R\mu j]\) coincide and \([Rj]=[Kj]\). The incidence map \(j\mapsto [j]+[Kj]\) has rank \(v-1\) because its graph on the \(F\)-vertices is connected. Its nullity is \(m-v+1=c(K)\). The disjoint indicators of the \(K\)-cycles are that many independent kernel vectors. A row combination is therefore closed precisely when its marked sites are a union of entire legless \((K,\mu)\)-components. The row-boundary rank is \(E-\ell\).

Let \(W\) be the subspace of \(H_1(X;\mathbb F_2)\) represented by these closed row combinations. Then
\[
             b=d+e-\dim W,\qquad d=v-t-E+\ell\ge0 .
\]
For each legless component \(C\), sum its rows. At its source end the path for \(q_{Rj}\) uses the port \(FRj=Kj\). These ports run through \(C\) exactly once. The two half-band paths and their band core represent one transverse arc at each chosen band. At their other ends use the comparison chords between \(\tau Rj\) and \(\tau R\mu j\). All endpoints line up after sewing since \(\tau R(C)=\tau^{-1}C\), by \(\tau^2R=\mu K\). Distinct components use disjoint bands, disjoint comparison chords and distinct seam ports. The seam reverses the local orientation of the oriented ribbon pieces on each passage. Thus evaluation of the orientation character on the entire representative is \(|C|\bmod 2=0\), since its sites are paired by \(\mu\). This evaluation equals its mod-two self-intersection, also when the circuit union has several components. This extends the [transverse-arc calculation](paired-contours-in-the-three-layer-braid.md) to components with cycles. The form on \(W\) is identically zero, so nondegeneracy on the direct sum of the closed surfaces gives
\[
                        b\ge d+\lceil e/2\rceil .
\]
Also \(t\le b\). In the native presentation, kill the bands and send each \(q_i\) to its orbit's coordinate in \((C_2)^t\). The two \(R\)-sites compared at a band lie in the same orbit via their two \(\tau\)-images in a common \(F\)-vertex.

### Recovering all index permutations at this cost

For a \((K,\mu)\)-component \(A\), let \(\beta_A\) be its graph cycle rank and \(f_A\) its number of legs. Then
\[
       u=\sum_A\bigl(\beta_A+\max(0,f_A-1)\bigr)
        =v-1-E+\ell=d+t-1\le 2b-1 .
\]
The middle identity follows by summing edges minus vertices plus one and using \(c(K)=m+1-v\), \(\sum f_A=m-2E\). Thus both the total sewn Euler genus and the departures from the tree condition have bounds from the original Betti number.

Choose a rooted map on each sewn component. A plane tree with marked attachment slots and at most \(e\) surplus edges across the components encodes their one-face cores. The omitted dual-tree edges are noncrossing inside their respective faces. Edge signs allow nonorientable components. Marking the roles of the triangles, bigons and their sides recovers \(F,\mu,\tau\) by reading band and seam adjacencies. The tree/slot records, an order on components used for concatenation, and noncrossing chords have an inventory of size \(C^m\) before labelling. The exceptional ends pair in at most \((2e-1)!!\) ways (one way for \(e=0\)). This is the [sewn-map decoder](paired-contours-in-the-three-layer-braid.md#inventory) applied component by component. On the known \(F\)-cycles the noncrossing comparison \(\nu\) has at most \(C^m\) readings. It determines \(\eta=K\mu K^{-1}=F\tau^{-1}\nu\tau F^{-1}\). Use the resulting traversal to number the sites in the record.

For each component delete the two darts of every edge off a spanning tree, and all fixed legs except one if present. The deleted set \(D\) is \(\mu\)-invariant and \(p=|D|\le2u\). Record its sites as a bitmap. Restrict \(K\) by skipping deleted darts in its cyclic orders, yielding \(K'\), and restrict \(\mu\) to the survivors, yielding \(\mu'\). Every surviving component is a tree with at most one leg. A one-vertex component which loses every dart can later be reinserted.

Restrict \(\eta\) by skipping the deleted darts. On the survivors the resulting involution differs from \(\eta'=K'\mu'K'^{-1}\) on at most \(3p\) inputs. Indeed the restricted inverses skip a dart at at most \(p\) surviving inputs, shortcutting \(K\) changes at most \(p\) surviving outgoing steps, and skipping deleted partners of \(\eta\) changes at most \(p\) values. Since both final maps are permutations, the values at all positions of disagreement can be restored by permuting the old values at just those positions. Another bitmap and a permutation on at most \(3p\) symbols specify the correction.

Now \((\mu',\eta')\) is known on the named surviving sites. Its orbits are exactly the individual tree supports by the [tree alignment lemma](cotree-relations-for-odd-full-cycles-in-the-three-layer-braid.md#where-non-exponential-counts-can-occur-in-this-model). On each orbit record a rooted plane tree with the optional leg and the image of one dart. The named involutions propagate that one choice to every other dart. The product of the numbers of possible roots is exponential in the total size. This recovers \(K'\). Reinsert the deleted darts as ordered runs in marked gaps of \(K'\) and as whole new cycles. A permutation of those \(p\) darts, dividers between runs or cycles, and bitmaps of the occupied gaps suffice. Hence the total cost of the deletions, corrections and reinsertion is \(C^m(p+1)^{O(p)}\). Finally \(R=F^{-1}K\) and \(\pi=R^{-1}\tau R\). Combining the estimates proves the count.

[The verifier](verify_betti_three_layer_count.py) evaluates the four-term native rows and the boundary kernel independently, checks the Euler-genus and defect inequalities, and recovers every surviving tree support after correcting the involutions. It exhausted the planar comparisons through seven indices. At seven there are 5,812 planar inputs, of which 4,390 have disconnected contour systems and 5,090 have positive forest defect. These are counts with a chosen index order.

The exponential bound also holds for all transitive block quotients when the Betti bound is imposed downstairs alone. In degrees coprime to three these quotients admit an exact description by a second involutive word. [Quotient classification and counting proof](block-quotients-of-the-three-layer-braid.md)
