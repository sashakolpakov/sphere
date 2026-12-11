# Four tetrahedra per letter and six independent choices in a word of flagged spheres

Let \(b_n\) count generalized triangulations of \(S^3\) with \(n\) tetrahedra and one tetrahedron distinguished by an ordering of its four parameter corners. With \(B(z)=\sum_{n\ge1}b_nz^n\), the following is a coefficientwise inequality:
\[
                B(z)\ \ge\ \frac{F(z)}{1-F(z)},\qquad F(z)=6z^4B(z).
\]
In particular, a word of \(k\) specified flagged isomorphism classes gives \(6^k\) distinguishable flagged spheres on exactly \(\sum_{i=1}^k(n_i+4)\) tetrahedra. Original vertices may coincide and a face may be attached to a different face of the same tetrahedron.

## Preparing a letter

Write \(A,B,C,D\) for the ordered corners of the selected tetrahedron \(T\). On its \(ABC\) face insert a two-tetrahedron pillow. Its two copies of \(uABC\) meet along the three faces containing the new vertex \(u\); the two outside \(ABC\) faces inherit the old pairing, one at each bank. Insert a second such pillow on the internal face \(uAB\), with new vertex \(v\). Its two tetrahedra are \(vuAB\). In both pillows keep the near bank on the side of the original flagged tetrahedron. Preparing a letter costs four tetrahedra.

To see that one insertion preserves the quotient even on a folded face, take the abstract tetrahedron on the selected bank, attach the pillow ball to that outer face, and use the enlarged parameter ball in its place. Its four outside faces have the same parametrized boundary as before. The corresponding boundary homeomorphism extends over the ball and respects the original outside face identifications, including self-attachments. The new interior vertex has three different radial edges, one for each corner occurrence on the selected face; no such edge meets the outside except at its old endpoint.

Use the internal triangle \(vuA\) of the second pillow as the slit. It is an embedded disk since \(u,v\) are fresh and \(A\) is an old vertex. It is the only physical face on its **three physical edges**. Every tetrahedron incident to \(v\) belongs to the second pillow. Its other face \(vuB\) uses the distinct radial edge \(vB\), even when \(A=B\) as true vertices. The two other kinds of faces of that pillow each miss a slit edge. Slitting along this embedded disk produces a ball with two triangular boundary disks having a common rim. This follows by thickening the slit to an embedded ball in \(S^3\) and applying PL Schoenflies. The near \(vuAB\) tetrahedron gives the entry, the other the exit.

## Closing with transports and reading the word

Assign the semantic names \(v,u,A\) to the rim of each letter. Number the first rim by these names in this order. Independently assign its three numbers bijectively to the semantic names of each subsequent rim. Glue each exit to the next entry by equal numbers, cyclically. Equivalently the successive triangular gluing permutations can be chosen arbitrarily subject to their product being the identity. These are \(6^{k-1}\) transported words. The product condition makes the three global rim vertices distinct and makes the two final attaching maps agree on the common rim. The result is \(S^3\): successively joining slit balls along single disks gives a ball, and the last ball is attached along its entire boundary sphere. A one-letter word just recaps its letter. Finally flag the first entry tetrahedron by any of the six orders of its three slit corners, followed by the opposite corner.

The output flag names the entry side, the three true rim vertices, and their three physical edges. **Cut every triangle on exactly those three edges.** Joining the letters only identified edges already on the chosen slit, so the preceding single-letter test identifies every seam and excludes \(vuB\) even on folded inputs. Removing the corresponding facet pairings recovers the slit balls as separate connected face tables. Each has exactly two unpaired triangles. Starting at the marked entry side, following the other unpaired triangle to its original mate orders the letters and identifies the entry bank of each. This also handles one letter, and two letters with the same neighbour on both sides.

Recap each ball, matching its two boundary triangles by the three recorded global vertex IDs. In the recapped component recover \(v,u,A\) by their tetrahedral corner degrees. These are respectively \(2,4,\ge5\). The first pillow contributes two corners at old \(A\), the second adds two more, and \(A\) had at least one corner beforehand. Coinciding old corners only increase the last count. Comparing each local semantic order to that of the first component now recovers all \(k-1\) rim numberings and the final choice of order at the root.

The entry tetrahedron of the second pillow supplies its fourth corner \(B\). Remove that pillow, composing its two outside maps with its corner correspondence along the internal faces. On the near bank the exposed tetrahedron has formal corners \(u,A,B,C\), identifying \(C\). Remove the first pillow the same way. Its near bank gives the original tetrahedron, with \(D\) opposite the now known \(ABC\) face. These operations track individual parameter corners through face maps. In particular they distinguish the original flags even when all four of the old corners are the same true vertex.

## At a finite radius

The unused flagged outputs have a series \(E=B-F/(1-F)\) with nonnegative coefficients. For \(0<z<R=\operatorname{rad}B\), comparison gives \(F<1\). Differentiating and moving the \(B'\) term to the left gives
\[
 B'(z)\left(1-\frac{6z^4}{(1-F(z))^2}\right)
       = E'(z)+\frac{24z^3 B(z)}{(1-F(z))^2}>0 .
\]
Hence \(6z^4 B(z)<1-\sqrt{6}\,z^2\) inside the positive radius, with weak inequality at \(R>0\) by monotone convergence. A finite partial sum exceeding that right side at \(z=1/q\) certifies a growth constant strictly greater than \(q\). [Critical-radius argument and finite certificates](stellar-slit-words-and-the-critical-sphere-series.md)

The [native inverse checker](verify_pillow_slit_words.py) starts with 26 flagged input classes from four spheres and tests 292 words. Its folded fixture has \(A=B=C\) and both banks of the \(ABC\) pairing in the same original tetrahedron. It checks sphere recognition and exact size, randomizes tetrahedron and corner names, then recovers the original ordered flags, all seam transports and the choice of root order. It includes every two-letter transport and root order on the twice-repeated folded fixture.

## Two independent stacks and transparent letters

A stronger coefficientwise bound uses
\[
 a(z)=\frac{6z^4}{(1-z^3)^2},\qquad T(z)=z^2+a(z)B(z),
 \qquad B(z)\ \ge\ \frac{T(z)}{1-T(z)} .
\]
For each data letter, independently choose nonnegative integers \(i,j\). On the entry bank perform \(i\) tetrahedral stellar subdivisions, always subdividing the tetrahedron currently incident to \(vuA\). Make \(j\) such subdivisions on the exit bank. Each costs three tetrahedra. All leave the three physical slit edges intact. No new face on these three edges is created.

In the recapped letter the corner degrees of \(v,u,A\) are \(2+2(i+j),4+2(i+j),\ge5+2(i+j)\), respectively. Every stellar operation replaces one incident corner by three for each of the seam vertices; a second old corner equal to \(A\) can increase the last degree further. Thus the three ranks remain intrinsic. On a bank with an outstanding subdivision, the current tip opposite \(vuA\) is the most recent stellar vertex and has degree four. Without such a subdivision the opposite tip is the old \(B\), which has degree at least five from its original corner and the two pillows. Subdivisions on the other bank cannot decrease its degree. Peeling degree-four stellar tips on each bank recovers both heights and the prepared flag. The two independent heights give the factor \((1-z^3)^{-2}\).

A transparent letter is the two-tetrahedron ball with one interior vertex: cone over the two triangular disks of its boundary sphere. Identifying the boundary disks with each other gives the two-tetrahedron double of a simplex. Its three rim vertices all have corner degree two after recapping. This distinguishes it from every data letter. All its rim permutations act by automorphisms respecting the two banks. Insert such a letter at any word position, including the first, and let it carry the common vertex numbering unchanged.

For a word containing \(d\ge1\) data letters designate the first data letter's numbering as the reference, even if several transparent letters precede it. There are \(6^{d-1}\) relative numberings at subsequent data letters and six possible corner orders of the output's first entry flag. The physical edge triple identified by that flag still finds every seam. Traverse from the root, recover the transparent positions and the first data letter, then use its semantic order to read the reference numbering and the root permutation. An all-transparent word contributes one flagged output per positive length, using one fixed root convention. These cases give the stated word series, including rooted words beginning with a transparent letter.

If \(R>0\), differentiation as above yields
\[
  1-T(z)>\sqrt{a(z)}\quad(0<z<R),\qquad
  R^2+a(R)B(R)\le1-\sqrt{a(R)} .
\]
Here \(T<1\) by positivity. The series of unused rooted outputs has nonnegative coefficients, and the derivative on the right of the differentiated identity includes the positive term \((2z+a'(z)B(z))/(1-T(z))^2\). The basic four-tetrahedron bound already gives \(R<1\), so the two stack factors are finite at \(R\). In degrees one through seven the coefficients used by this larger word inventory are
\[
                  0,\ 1,\ 0,\ 1,\ 6b_1,\ 1+6b_2,\ 6b_3+12b_1 .
\]

The [companion native checker](verify_enriched_pillow_words.py) performs the actual one-to-four and four-to-one moves on each bank. It recognizes and decodes 69 relabelled sphere words, including all-transparent words, words rooted in a transparent letter, and independently stacked folded letters with all transports and root orders.
