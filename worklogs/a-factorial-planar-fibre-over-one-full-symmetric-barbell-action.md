# A factorial planar fibre over one full symmetric barbell action

For \(d=12g-1\), \(g\ge1\), fix the numerical successor \(X\) and the permutation \(Z\) which fixes site 0 and is the reverse cycle on \(1,\ldots,d-1\). Then \(XZ=(0\,1)\), so these specified permutations generate the natural \(S_d\). The number of inequivalent extensions \(Y\) of this single planar barbell action satisfies
\[
                   \log \#\{Y\}\ \ge\ (d/12)\log d-O(d).
\]
In the constructed family every native filled group surjects onto the closed genus-g surface group. Thus the factorial rate can occur after prescribing the full symmetric action and the entire planar restriction and forgetting all sheet labels. A different fixed symmetric page has an [exponential inventory of actual spheres](full-symmetric-fibres-of-the-six-edge-barbell.md).

## A one-face permutation construction

Start with \(4g\) darts in cyclic vertex order
\[
 A_0,B_0,D_0,\ldots,A_{g-1},B_{g-1},D_{g-1},F_0,\ldots,F_{g-1}.
\]
For any permutation \(\pi\) of the g indices pair \(A_i,D_i\) and \(B_i,F_{\pi i}\). This is an orientable one-face map with one vertex. Indeed apply the vertex successor followed by the pairing. Its orbit starts with all the \(D_i\) in increasing order, then follows \(B_{\pi^{-1}j},A_{\pi^{-1}j},F_j\) for each successive j and closes. The Euler characteristic is \(2-2g\).

Replace the vertex by a trivalent plane tree inside its disk with the external darts in that cyclic order. It has \(4g-2\) internal vertices and \(4g-3\) internal edges. Subdivide one edge and attach one leaf at the subdivision point in the sole face. This preserves the face and genus. Write T for the vertex permutation and U for edge reversal. There are \(m=12g-2\) darts. All T-cycles have length three except the unique fixed leaf i, and \(X_0=TU\) is full. Composition applies the rightmost function first.

These maps retain at least \(g!\exp(-O(g))\) unmarked possibilities. Mark the leaf modification to reverse it. Mark the edges of the expanded tree and contract them. A root dart and an orientation read the old names and hence the permutation. All these choices together cost at most exponentially many readings.

Set \(Y_0=X_0T\). Its restricted permutation is \(Z_0=T^{-1}X_0T^2=UT^2=X_0^{-1}\). In particular \(Y_0\), conjugate to \(Z_0\), is also full. Insert a new sheet just after the old leaf in the \(X_0\)-circle and fix it under \(Y_0\). Name the old leaf 0 and its inserted successor 1. On the enlarged set take X to be that new numerical cycle and Y the extension of \(Y_0\). If \(a=X_0 i\) and the new sheet is *, then \(X=(*,a)X_0\) after trivially extending old permutations. Since \(Y_0 i=a\),
\[
 Z=Y^{-1}XYX^{-1}Y=(*,i)Z_0(*,i).
\]
This is the announced Z, planar by the [full-cycle criterion](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md#exact-test-when-the-first-permutation-is-a-full-cycle). From the named action delete sheet 1, shorten X, and recover \(T=X_0^{-1}Y_0,\ U=T^{-1}X_0\). Any conjugacy fixing X,Z is the identity since they generate \(S_d\). This proves the count.

## What inserting fixed sheets can change

Start more generally with \(X_0=TU\) full on \(m>6\) old sheets, \(U^2=T^3=1\), and \(Y_0=X_0T\). Insert any number of new Y-fixed sheets in any gaps of the X-circle. For a planar restriction every nonempty insertion gap must immediately follow a T-fixed site.

Indeed write \(X=D X_0\) after extending the old permutations trivially on all new sheets. At each used gap D cycles all its new markers together with the old successor a. Thus \(Z=(Y^{-1}DY)Z_0(Y^{-1}DY)^{-1}\). In the reverse full cycle \(Z_0\) this replaces the old site \(i=Y_0^{-1}a\) by one marker in that gap. All other new or displaced sites are fixed by Z. For Z to be reverse noncrossing the replacement sites must preserve the cyclic order of the old sites.

Let B be the old sites replaced. If B is proper, follow any consecutive run of k of them between unchanged sites. In their required order, their markers occupy k distinct gaps out of the k+1 possible gaps between those unchanged sites. The old successor a for each marker is consequently either its old site i or \(X_0 i\). Since \(Y_0\) is full, \(Y_0 i=i\) is impossible. Hence \(Y_0 i=X_0 i\), giving \(Ti=i\). With one unchanged site use it as the cyclic origin. If all old sites were replaced, order preservation would make \(Y_0\) a rotation of \(X_0\). Both T and U would then be powers of \(X_0\) of respective orders dividing three and two. Their product \(X_0\) would have order dividing six. This excludes the case for \(m>6\).

For the initial trivalent maps U has no fixed darts. Use the ordinary dual cell presentation with one vertex, since there is one face in the original map. Its dart values \(q_j\) have \(q_{Uj}=q_j^{-1}\), and the product of the values around each T-cycle is one. These are the edge and oriented face relations of the dual surface. They generate its full genus-g surface group. In particular \(q_i=q_{Ui}=1\) at each leaf. They satisfy the original barbell rows, since \(q_{Uj}=q_{Tj}q_{T^2j}\) on every triple and at every leaf. Reindexing by \(Tj\) identifies these with \(q_{Z_0 l}=q_l q_{Tl}\).

After any plane-preserving insertion, give all inserted sheets height one. The new \(X^{-1}Y\) differs from the trivially extended T by left multiplication by \(X_0^{-1}D^{-1}X_0\), which only permutes inserted sheets and selected old leaves. Conjugating \(Z_0\) to Z likewise moves only markers and selected old leaves. Away from those sites the height equations evaluate as before. At a moved site its height and the height at its new T-image are one, while its new Z-image has height one as well: the old Z-image of any selected leaf i is \(Ui\), and its value is one. The dart values still generate, yielding a surjection of the new filled group onto the same surface group. For the first family this leaves at least \(2g\) independent integral homology classes.

The [checker](verify_almost_inverse_symmetric_barbell_pages.py) builds the trivalent charts, inserts the leaf marker, and tests the exact same named Z in every reading. Through \(g=5\) it finds respectively 1, 2, 6, 24 and 120 distinct extensions, with binary first Betti number at least \(2g\) throughout. The dart presentation proves the surviving quotient independently of these checks.
