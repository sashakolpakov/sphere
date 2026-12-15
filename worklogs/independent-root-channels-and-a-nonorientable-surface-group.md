# Two independent rotations on the same block generators

The [paired-block construction](two-exposed-root-gates-on-factorially-many-paired-blocks.md) can put the two root modifications on different star positions, each carried to itself by the block transport. This realizes two sets of orbit relators on the same generators. On a sparse order-three action a reflection in the second position changes the exact group from a free product with an orientable surface group to the group of a closed nonorientable surface of half the orientable double cover's genus parameter.

## Four stars per block

Put the angular blocks in order
\[
 L_0,\ldots,L_{m-1},R_{m-1},\ldots,R_0 .
\]
For an involution \(t\) of the index set, pair \(L_i\) with \(R_{t i}\). Use four stars in each block, numbered \(0,1,2,3\). As before the slots 0 and 1 of each star belong to the large root. The private red vertices pair stars by \(H=(0\,1)(2\,3)\). The involution on stars, denoted by \(\rho\), crosses the paired blocks and acts on positions by \(\phi=(1\,3)\). The opposite plane has pairing \(\phi H\phi=(0\,3)(1\,2)\). Their union is connected on the four positions. Both radial diagrams are planar by the noncrossing-pair argument of the six-star construction. The first diagram exposes positions 0 and 2 on the common outside face. The second exposes position 0.

Use the first gate \(p\) on the root slot 0 of stars at position 2, and the second gate \(b\) on the same root slot of stars at position 0. Each gate can be any noncrossing permutation in the indicated angular order. Their supports are disjoint. Both positions are fixed by \(\phi\). The unchanged slot-1 relators identify all private stars of \(L_i\) with \(x_i\) and those of \(R_{t i}\) with \(x_i^{-1}\). The first active position now contributes one word per orbit of \(\rho p\), the second one per orbit of \(\rho b^{-1}\). Read the letters from the block and shore of each visit. All other relators hold already. Connectivity of the red and return permutations still follows from the unchanged 0-to-2 steps. The [disk exterior](realizing-connected-red-diagrams-by-disk-exteriors.md) has \(p_{\mathrm{sites}}=32m\) and uses \(128m\) tetrahedra. Recover \(t\) from the cyclic root order and the image, under the second star transport, of each star's root slot 0. That image is still the private slot 3 of its paired star. Thus the pairing is recoverable up to polynomially many starts and colour readings, uniformly over both gates.

## The mirror and the angular rotation

Let \(s=(0\,1\,\cdots\,m-1)\). On the first position, let \(p\) act by \(s\) on the left indices and \(s^{-1}\) on the right indices. Both cycles follow the forward physical order in their respective banks. On the second position, let \(b\) be the mirror pairing \(L_i\leftrightarrow R_i\). Its chords are nested. This second channel gives exactly
\[
                        x_{t i}=x_i^{-1}.
\]
On the first channel the two-step return on the left is \(w=t s^{-1}t s\). Its word along a cycle is the ordered product of \(x_i x_{s i}^{-1}\).

Take \(m=2q\), with \(q\) odd. Write \(e_i=2i\), \(o_i=2i+1\) and \(c(i)=i+1\pmod q\). Let \(\tau\) be a full cycle on the \(q\) indices and set
\[
 t(e_i)=o_{\tau i},\qquad t(o_i)=e_{\tau^{-1}i},\qquad
                  P=\tau^{-1}c^{-1}\tau^{-1}.
\]
The return on the even indices is \(P\). Write \(x_{e_i}=a_i\), so \(x_{o_i}=a_{\tau^{-1}i}^{-1}\). Each even return cycle therefore has word
\[
               \prod_{i\in C}^{P\text{-order}} a_i a_{\tau^{-1}i}.             \tag{1}
\]
All odd return cycles are accounted for. Indeed \(twt=w^{-1}\) and \(s t w=t s\). The factor of the orbit starting at \(tw i\) becomes \(x_{w i}^{-1}x_{s i}\). Reading these in the reversed orbit gives a cyclic conjugate of the inverse of the even word. Thus (1), one word per \(P\)-cycle, is the entire remaining presentation.

## Identifying the surface

Take one polygon for each word (1). Glue the two occurrences of each letter \(a_i\) following their arrows. Write \(A_i\) for the start of \(a_i a_{\tau^{-1}i}\) and \(M_i\) for the midpoint. The two arrows for \(a_i\) identify
\[
                    A_i=M_{\tau i},\qquad M_i=A_{P\tau i}.
\]
Consequently the vertex count is \(c(P\tau^2)=c(\tau^{-1}c^{-1}\tau)=1\). The side-pairing of the polygons gives a closed surface. Its vertex link is a circle since the polygon corners are joined in pairs end to end with one cyclic class at this vertex. Its usual one-vertex presentation is exactly (1).

If \(P\) has \(r\) triples and \(q-3r\) fixed points, this surface has \(q-2r\) faces, \(q\) edges and one vertex, giving \(\chi=1-2r\). It is nonorientable. An orientation would assign signs to the polygon cycles at \(i\) and \(\tau i\) that are opposite, since both arrows point in the displayed direction. Going around the full odd-length cycle \(\tau\) contradicts this assignment. Thus the exact group is
\[
                \pi_1(N_{2r+1}),\qquad
                H_1=\mathbb Z^{2r}\oplus\mathbb Z/2 .
\]
Here \(N_h\) is the closed nonorientable surface with \(h\) crosscaps. When \(r=0\) the group is exactly \(C_2\). At positive \(r\) the rank of the remaining free abelian summand is half the genus contribution before the mirror channel. A further registration or modification must account for these remaining generators to obtain a sphere.

The [verifier](verify_nonorientable_surface_channel.py) checks the full even and odd orbit words and the single-vertex gluing for every full cycle through seven indices. It also constructs the full red diagram for one representative of each triple count in those sizes and compares its integral homology. At sizes one and three it additionally builds the tetrahedra and checks their native homology and sphere status.
