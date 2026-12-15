# Halving the genus of every doubled partner order

Let \(A\in S_m\), index from zero, and set \(\pi(2i+j)=2A(i)+j\) for \(j=0,1\). The [second-cusp construction](a-second-cusp-and-prefix-words-in-its-chord-faces.md) admits a row that reduces the remaining boundary genus from \(2m\) to \(m\) and the fundamental group from \(F_{2m}\) to \(F_m\). The choice works simultaneously for every \(A\). All \(m!\) partner orders remain recoverable from the decorated interior at linear material cost. A cap for the remaining genus is still needed to count spheres.

## A single long face and its sixteen sites per pair

Write \(a_i=h_{2i}, b_i=h_{2i+1}\) for the two original letters. The reference chord diagram is unicellular. To see this, temporarily take numerical predecessor cyclically within each of its two banks separately. Two applications of the chord-face return on the numerical bank act by the reverse numerical cycle on the even tokens and the conjugate by \(A\) of the reverse numerical cycle on the odd tokens. This follows since the predecessor of odd token \(2i+1\) is \(2i\) within its pair in both banks. Restoring the single cyclic numerical order interchanges the predecessors at the two bank starts. The affected starts lie in different cycles, since the even numerical starts alternate with odd remote sites and the odd numerical starts alternate with even remote sites. Thus the two cycles join. The reference surface has genus \(m\), and its handlebody boundary has genus \(2m\).

Use \(d=f_1K^{-1}\), \(d_0=f_0K^{-1}\) and the prefixes \(P_x\) of the second-cusp presentation. In the long \(d\)-face retain the new-bank sites except the two physical endpoints. In circular order their packets run successively through
\[
 (0,\ldots,m-1),\quad (A^{-1}(0),\ldots,A^{-1}(m-1)),\quad
 (A^{-1}(m-1),\ldots,A^{-1}(0)),\quad (m-1,\ldots,0).
\]
Each appearance of a packet has four consecutive retained sites. The sixteen slots of packet \(i\) are numbered \(0,\ldots,15\) in the respective appearances. Define
\[
 U_i=\prod_{j<i} a_jb_j^{-1},\qquad
 V_i=\left(\prod_j a_jb_j^{-1}\right)
       \left(\prod_{A(j)<A(i)}a_j^{-1}b_j\right).
\]
The first products run in numerical order and the second product in remote order. Put
\[
 X_i=U_i a_iV_i^{-1},\qquad Y_i=U_i a_i b_i^{-1}a_i V_i^{-1}.
\]
The first return of \(d_0\) to the retained sites preserves each packet and has cycles
\[
 (0\ 11\ 4\ 15)(1\ 14\ 5\ 10)(2\ 9\ 6\ 13)(3\ 12\ 7\ 8).
\]
Denote the union of these returns by \(\delta\). For any noncrossing permutation \(s\) of the retained sites in their long-face order, extended by the identity elsewhere, take the cycle words of \(s^{-1}\delta\). The letters at the sixteen slots are respectively
\[
 (X_i,1,Y_i,1, X_i^{-1},1,Y_i^{-1},1,
   Y_i^{-1},1,X_i^{-1},1,Y_i,1,X_i,1).
\]
Adjoining these words to \(F_{2m}\) gives the full group. This formula includes cycles of arbitrary length in \(s\).

Here is the substitution verifying the face order and words. In a packet use lower-case \(u,v,w\) for the first triple and upper-case \(U,V,W\) for the second, distinct from the prefix symbols with subscripts. A subscript \(L,R\) designates the active site; an overbar denotes its physical blue mate. In the last two columns suppress the subscript on \(a_i,b_i\). The prefix offset is multiplied on the right of \(U_i\) on sweeps one and four or \(V_i\) on sweeps two and three. The last column gives the product of the inverse reference-row letters from the current site up to, excluding, the returned site.

| Slot | New-bank address | Returned slot | Prefix offset | Intervening word |
|---|---|---:|---|---|
| 0 | \(u_L\) | 11 | 1 | 1 |
| 1 | \(\overline{v_R}\) | 14 | 1 | \(a\) |
| 2 | \(W_L\) | 9 | \(a\) | \(b^{-1}\) |
| 3 | \(\overline{U_R}\) | 12 | \(ab^{-1}\) | 1 |
| 4 | \(w_L\) | 15 | 1 | \(a^{-1}\) |
| 5 | \(\overline{u_R}\) | 10 | \(a^{-1}\) | 1 |
| 6 | \(U_L\) | 13 | \(a^{-1}\) | 1 |
| 7 | \(\overline{V_R}\) | 8 | \(a^{-1}\) | \(b\) |
| 8 | \(W_R\) | 3 | \(a^{-1}b\) | \(b^{-1}\) |
| 9 | \(\overline{V_L}\) | 6 | \(a^{-1}\) | 1 |
| 10 | \(v_R\) | 1 | \(a^{-1}\) | 1 |
| 11 | \(\overline{u_L}\) | 4 | \(a^{-1}\) | \(a\) |
| 12 | \(V_R\) | 7 | \(ab^{-1}\) | 1 |
| 13 | \(\overline{U_L}\) | 2 | \(ab^{-1}\) | \(b\) |
| 14 | \(w_R\) | 5 | \(a\) | \(a^{-1}\) |
| 15 | \(\overline{v_L}\) | 0 | 1 | 1 |

For example, on new physical sites the one-step same-bank return is \(d_0=AV\) in the guarded-chart notation (here \(A\) is the site permutation of triples and \(V\) the blue involution). A \(d\)-step from a new site is \((AV)^2\) into the old bank and a step back from an old site is \(VA^{-1}R\). Applying the latter two steps to the address column visits successive slots of each sweep; after a packet it visits the next packet of the displayed order. The two exceptions are the final physical endpoint between sweeps two and three and the initial physical endpoint between four and one. Applying \(AV\) until the next retained address gives the returned slot and the last-column product. The other \(d_0\)-cycles lie on old sites, where the reference letter is trivial, or on the two fixed new endpoints, also with trivial letters. Along a retained segment the two endpoint prefixes multiply the last-column word on the left and on the right by the inverse ending prefix. This gives the sixteen letters in the formula.

## An explicit row leaving exactly one generator per packet

In every packet use the two transpositions \((0\ 2)(4\ 6)\). Their interiors lie inside the first and second appearances of that packet, so all transpositions together give a noncrossing permutation. In the first and third rectangles of \(\delta\) the resulting returns include \((0\ 11\ 6\ 13)\) and \((2\ 9\ 4\ 15)\), giving \(X_iY_i^{-1}\) and its inverse up to cyclic order. The two remaining rectangles already have trivial words. In particular the presentation identifies \(a_i=b_i\) for every \(i\), since \(Y_iX_i^{-1}=U_i a_i b_i^{-1}U_i^{-1}\). These are all the relations. Every \(U_i,V_i\) is now one and \(X_i=Y_i=a_i\). The group is freely generated by the \(m\) resulting letters.

Write \(L=sK\). The new boundary link, with rows \(f_0,f_1,L\), has \(2m\) more faces than its predecessor. Each of the \(2m\) swaps splits the long \(d\)-face. In each packet the first swap joins two \(d_0\)-cycles and the second separates the result, so its total cycle count stays fixed. Vertex and edge counts in this two-permutation link give
\[
 \chi=c(f_0f_1^{-1})+c(f_0L^{-1})+c(f_1L^{-1})-2p=2-2m.
\]
The link is connected. Its outer face still contains slots \(0,3,4,7,8,\ldots,15\) from each packet. Its new \(d_0s^{-1}\)-cycles have retained returns \((0\ 9\ 6\ 15),(1\ 14\ 5\ 10),(2\ 11\ 4\ 13),(3\ 12\ 7\ 8)\). In particular both ends of every swap lie in the outer face's joint orbit. Every joint orbit after the change is therefore also preserved by \(s\), hence by the two original returns. The original link was connected. This establishes the asserted genus. Truncating this remaining link retains the calculated group, as in the second-cusp construction whose presentation uses the dual 2-skeleton. All other links are spherical by the boundary genus bound from duality.

The [verifier](verify_doubled_partner_genus_halving.py) constructs the material addresses from the guarded permutations and checks the complete signed segment word at every retained site, the omitted returns, connectivity and Euler characteristic. It tests all orders through \(m=5\) and independent larger orders.
