# A second cusp with a prefix-word filling presentation

The [reference-row group](the-chord-surface-group-of-the-reference-filling.md) is free of rank \(2h\), where \(h\) is the genus of the partner chord diagram. For \(h>0\) the reference filling is a handlebody with one boundary surface of genus \(2h\). That surface has a different triangulation from the original guarded boundary, with long chord-face cycles. A noncrossing row in these faces imposes relations involving arbitrary prefixes of the long face words at a cost linear in \(g\).

## The new boundary

Use the three fixed rows \(f_0,f_1,f_3\) on the original boundary and write \(K=(RJ,VA^{-1})\) for the reference cap. Its new boundary is the colour-3 link in the middle table, with rows \(f_0,f_1,K\). On white sites put \(d_0=f_0K^{-1}\) and \(d=f_1K^{-1}\). This link is connected. Indeed \(d\) changes banks and \(d^2\) restricts on the old bank to \(AVR\). On the old bank \(d_0=J\), and transporting the new-bank \(d_0\) action across \(d\) gives \(RAVR\). The last two longer permutations generate \(R,AV\). Red connects the two sites at each red position. From an active site \(AV\) crosses the numerical gap to its physical guard, since \(A\) fixes the guard. Every gap of the alternating path is reached.

There are \(4p\) triangles in the link. Write \(c=c(M(\gamma')^{-1})=g+1-2h\) for the chord face count from the reference-row proof. Then \(c(d_0)=p+2\) because the old \(J\) has \(p-2g\) cycles and the new \(AV\) has two per triple plus two endpoints. The \(AVR\)-cycle splicing gives \(c(d)=2g+2c-1\). Finally \(c(f_0 f_1^{-1})=c(JR)=8g+1\), by following two steps across the banks. Thus the link Euler characteristic is
\[
              (p+2)+(2g+2c-1)+(8g+1)-2p=2-4h.
\]
Its boundary genus already equals the first Betti number of the truncated reference union. Duality forces every other link spherical. For \(h>0\), irreducibility and boundary disk compression, as in the [guarded handlebody proof](paired-guards-for-chapuy-triple-gluings.md#one-remaining-generator-per-freely-placed-third-partner), identify the resulting manifold as a handlebody. For \(h=0\) the union gives \(S^3\).

## Noncrossing rows inside the chord faces

The white-endpoint words of \(f_0,f_1,K\) are \(1,b_i,c_i\). Here \(b_i\) is the previously solved old or new site letter. At old sites \(c_i=1\), and at new sites \(c_i=b_i\), by the reference elimination. Within each \(d\)-cycle define a prefix \(P_i\), starting at one at a chosen root and continuing by
\[
                  P_{di}=P_i c_i^{-1} b_{di}.
\]
This closes in the reference group because the chord face word is already a relator.

Choose a permutation \(s\) preserving the \(d\)-cycles and noncrossing in the circular order of each cycle. Take the second missing-colour row \(L=sK\). After the edge generators of the second cap are eliminated, one simply adjoins to the reference group, for each cycle of \(s^{-1}d_0\), the product in that order of the letters
\[
                     a_i=P_i c_i^{-1}P_{d_0 i}^{-1}.
\]
This permits tests directly on the \(g\) original chord generators, with no new free generators.

For the elimination, assign to white \(i\) the potential \(P_i\) and to black \(K^{-1}i\) the potential \(P_i c_i^{-1}\). The \(f_1\) and \(K\) edge words are exactly differences of these potentials, so the new \(L\)-edge into \(i\) can be assigned \(c_{s^{-1}i}P_{s^{-1}i}^{-1}P_i\). This assignment is forced by its two alternating bigon families. Within a \(d\)-cycle of length \(m\), the incidence graph between the \(s^{-1}\) and \(ds^{-1}\) cycles has \(m\) edges and is connected. Noncrossing gives \(c(s^{-1})+c(ds^{-1})=m+1\) there. Leaf elimination on the resulting tree determines every new edge, since each occurs once in each incident word. The displayed assignment also satisfies the final redundant vertex word. The remaining bigons have return \(d_0s^{-1}\) and traverse the inverse new-edge letters. Relabelling their cycle and cyclically cancelling adjacent prefixes gives exactly the \(a_i\)-words.

## Material size and explicit reflecting rows

Use three four-row tables, with black-to-white rows respectively
\[
          (f_0,f_1,1,f_3),\qquad(f_0,f_1,K,f_3),\qquad(f_0,f_1,K,L).
\]
Truncate colour 2 in the first, colours 2 and 3 in the middle, and colour 3 in the last. Glue matching truncation triangles at the two interfaces. Cut each corner at barycentric coordinate \(2/3\) so the two middle cuts are disjoint. A pulling triangulation in the order of vertex tags (source corner, adjacent corner) gives respectively three, five and three tetrahedra per original chamber. The two interfaces consist of triangles and the four original face directions respect the tags. The complete union has \(44p\) tetrahedra. A fixed number of decoration bits per tetrahedron recovers all three tables by marking these polyhedral templates and the two interfaces, sufficient for a superexponential count if the supply of successful partner orders is superexponential.

For a single explicit noncrossing permutation, let \((v_0,\dots,v_{m-1})\) be the longest \(d\)-cycle rooted at its least site. Retain the indicated subsequence, relabel its positions consecutively from zero, and reflect position \(j\) to \(k-j\pmod m\), with \(m\) now the retained length. Fix all other sites. The reflection is noncrossing. In the following cases the resulting group is trivial and the closed union is \(S^3\).

| Partner order, starting at zero | Sites retained from the longest face | Reflection shift \(k\) |
|---|---|---:|
| 01 | All | 6 |
| 0123 | All | 14 |
| 0231 | All | 26 |
| 41270563 | \(b_i=1\) | 47 |

In the last row \(\pi=r\tau\) for reversal \(r\) and \(\tau=(0\,3)(1\,6)(2\,5)(4\,7)\). The matching \(\tau\) itself has genus one in its numerical cyclic order. Thus a single reflection can pass a crossing in this symmetric input. The [verifier](verify_second_guarded_filling.py) checks all four complete presentations. The option `--native` assembles the three truncated triangulations and independently checks the resulting manifolds in Regina. These rows establish existence on specified inputs. A counting theorem for the desired range of partner orders would require controlling the noncrossing choices on a growing family.
