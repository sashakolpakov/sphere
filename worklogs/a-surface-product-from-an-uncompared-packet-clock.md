# A surface product from an uncompared packet clock

Let \(n\ge3\) be odd and let \(C(i)=i+1\) on \(\mathbb Z/n\). For every solution
\[
                 \sigma\rho\sigma^{-1}\rho^{-1}=C
\]
there is a marked packet panel of linear size whose material manifold, after spherical boundary components are capped, is \(\Sigma_{(n+1)/2}\times I\). This includes permutations \(\rho\) with many equal-length cycles and arbitrary choices of the conjugator between \(\rho\) and \(C\rho\). Each of its two positive-genus triangulated ends individually recovers the simultaneous conjugacy class of \((\rho,\sigma)\) using a constant number of dart colours. These particular panels therefore have at most exponentially many possible registrations on any fixed uncoloured end.

## Permutation table

Use the [cyclic packet suspension](permuting-the-free-basis-in-a-cyclic-packet-suspension.md), delete **every** even-\(V\) comparison digon, and close the even-\(U\) comparison path to a cycle with one redundant digon. The following list specifies every row. The subscript is its sheet, \(\psi=\sigma\rho\sigma^{-1}\), and \(e,o\) denote even and odd addresses respectively. For example \(L_e(i)=L_{2i}\) and \(L_o(i)=L_{2i+1}\).

| row | letters in cyclic order at sheet \(i\) |
| --- | --- |
| 0 | \(L_e(i),U_e(i),V_e(i),P_e(i)\) |
| 1 | \(L_o(i),U_e(i),V_o(i),P_o(i)\) |
| 2 | \(L_o(i),U_o(i),V_o(\sigma i),O_o(i)\) |
| 3 | \(L_e(Ci),U_o(i),V_e(C\sigma i),O_o(\rho i)\) |
| 4 | \(U_e(i),U_e(Ci)\) |
| 5 | \(P_o(i),P_e(C\rho^{-1}i)\) |
| 6 | \(V_o(i),U_e(i)\) |

Let \(a\) pair adjacent slots starting with slots 0 and 1 in each row. Let \(b\) do the same starting with slots 1 and 2, wrapping around. Form \(c\) by cycling all occurrences of a common letter. The only nontrivial rotation choices occur at \(U_e\) and \(V_o\). At \(U_e(i)\) cycle successively through row 0, row 6, row 1, row 4 starting there, and row 4 ending there. At \(V_o(i)\) take row 1, row 6, row 2. All remaining letters have valence two.

The \((a,c)\) incidence chart is connected. Its \(L,U\) ring supplies all numerical stations and each odd \(V\) meets its station. The \(P\)-paths from the odd \(V\)'s reach every even \(V\). The \((b,c)\) chart has its main numerical \(U,V\) ring, plus one two-ended auxiliary component for each odd \(L_o(i)\). Its two \(P\)- and \(O\)-paths both reach \(L_e(C\rho^{-1}i)\). These descriptions also apply when the two permutations have short cycles.

There are \(22n\) darts, \(11n\) cycles of each slot involution and \(9n\) cycles of \(c\). On the 22-dart template, the \(ac\)-face returns consist of two identities and two conjugates of \(C^{\pm1}\). The \(bc\)-face returns consist of four identities and two conjugates of \(C^{\pm1}\). The resulting Euler characteristics are \(2\) and \(2n+2\). With the component counts above, all charts at these two poles are planar. The finite word traces are supplied below.

## The native presentation

Contract \(U_e(0)\) and every odd \(L_o(i)\) as a maximal tree between the two pole sets. The digons give \(U_e=V_o=1\). Row 1 then kills \(P_o\), and row 5 kills \(P_e\). Set \(h_i=V_e(Ci)\), \(u_i=U_o(i)\). Rows 0 and 2 give \(L_e(Ci)=h_i^{-1}\) and \(O_o(i)=u_i^{-1}\). Row 3 leaves exactly
\[
                   u_{\rho i}=h_{\sigma i}^{-1} u_i h_i .
\]
Along each cycle \(i,\rho i,\ldots,\rho^{s-1}i\) eliminate all its \(u\)'s except one. The surviving annulus relation is
\[
 u_i(h_i h_{\rho i}\cdots h_{\rho^{s-1}i})u_i^{-1}
       =h_{\sigma i}h_{\sigma\rho i}\cdots h_{\sigma\rho^{s-1}i}.
\]

To see the surface directly, form positive polygons in the cyclic orders of \(\rho\) and negative polygons in the cyclic orders of \(\psi\). Identify equally labelled sides \(h_i\) with opposite boundary orientations. The polygon vertices are the cycles of \(\psi\rho^{-1}\), which is the full numerical clock. For instance, going forwards in the positive polygon and backwards in the negative polygon compares the beginnings of \(h_{\rho i}\) and \(h_{\psi i}\). Consequently there is precisely one vertex. Excise a disk in each polygon and join the two new boundary circles of each corresponding polygon pair by an oriented annulus. A joining arc based at the chosen corners gives its letter \(u_i\), with exactly the displayed relation. This connected orientable surface has Euler characteristic \(1-n\), and its whole group is the native presentation.

For completeness, cap spherical components of the boundary of the material orientable manifold. Its closed orientable surface group is freely indecomposable and noncyclic. Prime decomposition and Poincaré give irreducibility; a compressing disk for a remaining boundary would give a nontrivial free splitting or be boundary-parallel, by irreducibility. The material manifold is aspherical. Every positive boundary component injects with finite index in its surface group, since an infinite-index subgroup is the group of a noncompact covering surface and is free. The finite-index boundary theorem makes this manifold an interval bundle. An orientable total space with a closed orientable surface group has orientable base (in particular its group has integral second homology \(\mathbb Z\)), hence the interval bundle is the product. The two positive boundary components can also be obtained directly from the orbits below. [Canary–McCullough on the finite-index boundary theorem](https://www2.math.ou.edu/~dmccullough/research/pdffiles/cm.pdf#page=27)

## Inventory and restrictions to an end

Even if \(\rho\) is restricted to a full cycle, the exact number of admissible \(\rho\)'s with fixed numerical clock is \(2(n-1)!/(n+1)\), by factorization of an odd full cycle into two full cycles. Each admits \(n\) conjugators. With numerical labelling forgotten up to simultaneous conjugacy there are at most \(n\) possible rotations of the clock. More generally, at fixed \(\rho,\psi=C\rho\) of type \(s^d\) the conjugator stock has \(s^d d!\) elements. [Cangelmi on full-cycle factorizations](https://www.sciencedirect.com/science/article/pii/S0195669803001070)

A fourth-pole boundary link is described by the two permutations \(ab,ac\). Projecting to the row and position, its base components contain 10, 11 and 1 darts respectively. Edges along \(ab\) preserve the sheet. If \(c\) replaces one occurrence at sheet \(i\) by another, let \(w\) and \(w'\) be the two functions that give their common letter's physical address from the respective row sheets. The second sheet is \((w')^{-1}w(i)\). The subsequent slot switch \(a\) stays on that sheet. Thus each base walk carries a fixed free word in \(r=\rho,s=\sigma\) and their inverses. The one-dart component carries the full numerical clock and gives a spherical link.

The [22-dart checker](verify_quadratic_packet_product_ends.py) uses left-to-right word evaluation and capitals for inverses. The clock word is then `RSrs`. It computes spanning-tree return words on each of the two larger components and folds each finite family. Each fold gives a single vertex with the two loops \(r,s\). In particular, rooted walks *in either one boundary* induce \(\rho\) and \(\sigma\) on its set of sheets at a fixed dart type. Giving a triangulated end its finitely many row/slot colours, an orientation and a starting type therefore recovers the full pair up to conjugacy. For a boundary of linear size there are only \(\exp(O(n))\) choices of those data, uniformly in the cycle lengths of \(\rho\). The factorial inventory here concerns products with varying interfaces. Passing to spheres requires an additional compatible construction.
