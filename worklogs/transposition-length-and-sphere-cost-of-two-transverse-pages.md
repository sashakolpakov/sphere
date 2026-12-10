# Two permutation lengths control the cost of a sphere filling

There is a factorial family of marked handlebodies for which the genera of **both** surfaces used in a sphere filling can be calculated from three permutations on \(n\) letters. The calculation prices an actual filling and preserves the permutation record in the completed sphere.

Fix full \(n\)-cycles \(\gamma,\delta,\tau\), with \(n\ge2\), on a set with distinguished element \(0\). Write \(|u|=n-\#\mathrm{cycles}(u)\) for transposition length, including fixed points in the cycle count. Set
\[
c=\tau^{-1}\gamma\tau,\qquad s=\tau^{-1}0,\qquad
L=|\gamma^{-1}\delta|+|c^{-1}\delta|.
\]
The construction below gives a triangulated \(S^3\) with the original registered root in it, using
\[
                        O(n+L\log(2+L))
\]
tetrahedra. Its incoming selected surface has genus \(|\gamma^{-1}\delta|/2\). Its outgoing selected surface has genus
\[
 \frac{|c^{-1}\delta|}{2}
 + {\bf 1}\{s,\ c^{-1}s\text{ are in different cycles of }c^{-1}\delta\}.
\]
In particular the one discrepancy introduced by closing the cycle of sheets has an exact cost.

## The physical rotations

Use \(2n\) active tags \((i,b)\), \(b=0,1\). Put \(P(i,b)=(i,1-b)\). The A and B stationary pairings send \((i,1)\) to \((\gamma i,0)\) and \((\delta i,0)\), respectively, and act inversely on phase zero. Each pairing together with \(P\) forms an alternating Hamiltonian cycle. The full root
\[
 Y(i,b)=(\tau i,b\mathbin{\oplus}{\bf 1}_{i=s})
\]
satisfies \(Y^n=P\). Its first \(n\) iterates starting at \((0,0)\), including that starting point, select exactly the phase-zero tags. The [two-strip theorem](two-strip-primitive-pages-for-transverse-paired-banks.md) supplies the primitive boundary subsurface \(F\). Each end of \(F\) keeps all \(f\) bands except one, along with one \(g\) band per \(P\)-pair. Two disjoint rectangles from the original boundary join these ends.

For the incoming end temporarily restore its one omitted band. Denote the two \(X\) slots at \(i\) by \(U_i,V_i\) in phase order, and the retained \(E\) slot by \(Z_i\) in phase zero. On the common set of \(3n\) slots the A and B permutations have the following cycles, one per site on each shore:
\[
 A:\ (Z_i,U_i,V_{\gamma^{-1}i}),\qquad
 B:\ (Z_i,V_i,U_{\delta i}).
\]
Indeed the stationary rotation sends \(E_x\) to \(X_x\) and \(X_x\) to \(E_{\alpha x}\) on A. On B it is the analogous rotation for \(\beta\), conjugated by the \(E\)-bank permutation \(P\). Skipping the unused \(E\) slots gives the displayed cycles. Boundary curves are the cycles of \(AB\). On the three slot types they act by \(\gamma,\delta^{-1},\gamma^{-1}\delta\), respectively in order \(Z,U,V\). Thus the connected surface has \(2n\) vertex disks, \(3n\) bands and \(2+\#\mathrm{cycles}(\gamma^{-1}\delta)\) boundary curves. Euler characteristic gives the first genus formula.

The omitted band is \(V_0\). Its two sides are on the faces containing \(V_0\) and \(A(V_0)\): in the \(AB\) convention the latter is in the face of \(B^{-1}(V_0)\). Since \(A(V_0)\) is of type \(Z\), the two faces are distinct. Deleting the band joins the two boundary curves and preserves the genus. Connectivity also follows directly from the two-strip theorem.

## The phase correction on the outgoing end

The top retains \(E_{Yx}\) for each phase-zero \(x\). Relabel its \(E\) slots by \(E_{Yx}\mapsto E_x\), leaving all \(X\) slots fixed. In these coordinates A is stationary for \(\alpha'=Y^{-1}\alpha Y\), and B is the incoming B rotation. To check the conjugation, write \(Y_X,Y_E\) for the two separate bank permutations, \(C_\alpha,C_\beta\) for the stationary rotations, and \(\sigma=P_E\). The physical top rotations are \(Y_X^{-1}C_\alpha Y_X\) and \(\sigma^{-1}Y_E C_\beta Y_E^{-1}\sigma\). Conjugating by the relabelling gives the stated pair because \(Y_E\) commutes with \(\sigma\).

If \(Y\) preserved phase everywhere, the result would be the incoming computation with \(\gamma\) replaced by \(c\). For the actual root the pairing differs from this ideal pairing by conjugation with the transposition of the two tags at \(s\). Set \(r=c^{-1}s,\ t=cs\). The only altered A cycles are
\[
 (Z_s\,U_s\,V_r)(Z_t\,U_t\,V_s)
 \quad\longrightarrow\quad
 (Z_s\,U_s\,Z_t\,U_t)(V_s\,V_r).
\]
This also holds at \(n=2\), when \(r=t\ne s\). Accordingly the actual face permutation is the ideal one multiplied on the left by \((Z_t\,V_r)(Z_s\,V_s)\). One of these swaps joins the unique \(Z\) face to a \(V\) face. The other splits that joined face if \(V_r\) and \(V_s\) belonged to the same ideal face, and joins a second \(V\) face otherwise. Vertex and edge counts are fixed. This proves the outgoing formula before deleting \(U_0\). After the swaps the \(U\) face is still separate, while \(A(U_0)\) has type \(Z\) or \(V\). The deletion again preserves the genus.

The [rotation verifier](verify_transverse_page_lengths.py) reads the physical four-cycle permutations before relabelling and checks connectivity, vertex count and genus before and after both deletions. It exhausts all \(1+4+36+576+14{,}400=15{,}017\) pairs \((\delta,\tau)\) at \(2\le n\le6\) with standard \(\gamma\). The algebra gives the all-degree result.

## From the surface to triangulations and counts

The first joining rectangle gives a boundary connected sum. The second preserves genus or increases it by one, depending on its attaching cuffs. Consequently the genus \(h\) of \(F\) satisfies \(L/2\le h\le L/2+2\). Cap each cuff by a disk. The original disks and bands give a connected cellular ribbon graph with \(O(n)\) edges on this closed surface. The [Heegaard-surface construction](../surface-map-heegaard-embedding-cost.md) realizes the marked graph in a triangulated \(S^3\) with \(O(n+h\log(2+h))\) tetrahedra. Its ribbon neighbourhood recovers \(F\) with the correct rotations, including the two rectangles. This single construction installs the whole connected surface. The [relative product substitution](a-boundary-product-and-sphere-fillings-for-fixed-power-roots.md#embedding-the-repaired-face-and-closing-the-actual-piece) replaces its neighbourhood by two copies of the original handlebody glued along the complementary face. Matching corresponding disks, bands and cuff collars costs \(O(n)\) plus the hosted surface chart. The resulting sphere retains one whole marked input handlebody.

One can fix \(\gamma=\delta\) for every \(n\) and still recover the \((n-1)!\) possible \(\tau\)'s up to a factor \(O(n)\) from those marked outputs. In the original handlebody the \(D_X\) perimeter gives \(Y\) up to reversal, its labelled-role slots give the stationary A pairing, and \(Y^n\) gives \(P\). An isomorphism of the two-coloured alternating Hamiltonian cycle \(\alpha\cup P\) is determined by the image of one tag. The possible reversal of \(Y\) costs at most a factor two. Reading its action on \(P\)-pairs then recovers \(\tau\) in that frame. No Hamiltonian hypothesis on \(\alpha\cup\beta\) enters this inverse. The retained subcomplex and the finite palette have at most \(\exp(O(T))\) choices on a \(T\)-tetrahedron output. This is the loss to charge when counting bare spheres.

For this aligned subfamily \(L=|\tau^{-1}\gamma^{-1}\tau\gamma|\). Restricting \(L\) to at most \(q\) makes the generic genus estimate cheaper, but the number of possible roots also drops. Given \(\tau^{-1}\gamma\tau\), there are at most \(n\) conjugators \(\tau\), since the centralizer of a full cycle has order \(n\). There are at most \(\sum_{j=0}^q\binom n2^j\) permutations of length at most \(q\). The logarithm of the resulting root count is \(O(\log n+q\log n)=O(n+q\log(2+q))\) for \(0\le q\le n\), using \(q\log(n/q)\le n/e\) for \(q>0\). Thus the proved genus-based cost alone gives no superexponential lower bound. A smaller spatial realization for sufficiently many of these particular surfaces would improve the comparison.
