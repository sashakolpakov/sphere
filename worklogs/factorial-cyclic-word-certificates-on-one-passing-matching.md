# Factorial cyclic-word certificates on one passing matching

In the [single-clock return test](a-single-cyclic-word-for-the-involution-commutator.md), a word symbol may cover a union of alternating circuits. For infinitely many sizes one matching with **trivial full return group** has factorially many such certificates up to symbol renaming. The construction also permits joining the three circuits of a specified symbol and its successor. Simultaneous joins have an exact noncrossing criterion.

## The clock and the factorial choice

Composition is right to left. Let \(h=2\ell+1\ge7\). Give a fixed cycle on \(h\) names two adjacent arc lengths \(\ell,\ell+1\), and orient each arc from its common endpoint \(b\) to the other endpoint \(a\). Call the two paths \(H_1,H_2\). Let \(a\) represent blank. Choose a directed Hamilton path \(E\) from \(a\) to \(b\) through the other names in any order. Write \(k=|E|=h-1\), \(d=2k+h\), and read the cyclic walk
\[
                         E\,H_1\,E\,H_2 .
\]
On the clock \(\mathbb Z/2d\) with shift \(D\), write the source name of edge number \(t\) of this walk at \(2t\) and \(2t+d\). Successive edges in the walk correspond to clock steps of two. The prescribed ranges for \(H_1,H_2\) determine the names up to renaming, so the rooted words give \((h-2)!\) distinct choices. Forgetting the starting position costs at most \(2d\).

Take the following matching \(J\). Each \(H\)-edge joins the two positions at distance \(d\) that record it. For an \(E\)-edge the two walk occurrences differ by \(k+\ell=(d-1)/2\). Join the position of each first occurrence to its immediate predecessor, which records the other occurrence. This pairs all its four positions in two consecutive ears. In each half-clock there is one interval of \(2k\) sites with ears and one interval of \(h\) sites with antipodal chords. These intervals and the matching are independent of the choice of \(E\).

Let \(r=h-1\). The word form \(BMB^\top\) is nonsingular. In the formula \(XPX^\top+\frac12XX^\top\), the two halves of \(X\) agree and their individual column sum is zero by telescoping. Hence the first term vanishes. The second adds one outer product for each edge of the base walk, giving the adjacency matrix of the \(H\)-cycle over \(\mathbb F_2\) after removing blank. Indeed the \(E\)-path occurs twice and every base degree is even. The resulting even-order path has a unique perfect matching and nonsingular adjacency matrix.

Take \(F\) to consist of all but one \(H\)-chord. Their word columns are independent by the tree incidence matrix on the names with blank omitted. The complement is noncrossing in \(DF\). To see this, \(F\) consists of an even number of pairwise alternating diameters. On the \(2r\) endpoints the first return of \(DF\) advances by \(r+1\), coprime to \(2r\), giving one cycle. Between such endpoints it follows \(D\). Every consecutive ear therefore remains a consecutive pair, and after removing them there is only the one remaining chord. This verifies the converse's free-reduction requirement explicitly.

## Full group of the matching

Use the Schreier generators \(d=uj,j\) with permutation \(D=UJ\). Set every \(D\)-arrow but one to one in the cycle tree. Put the remaining label \(\delta\) on an edge between two internal ears of the second half, at distance at least two from both ends of its ear interval. The \(j\)-returns identify inverse labels on each chord. Each ear has a singleton \(U\)-return, killing its chord label.

Rotate the clock so that \(0,\ldots,h-1\) and their translates by \(d\) are the two \(H\)-intervals. Orient each diameter label \(x_i\) from the first interval to the second. For \(2\le i<h\) the doubled overlay circuit of \(J,D^2JD^{-2}\) gives \(x_i=x_{i-2}\). At \(h,h+1,h+d,h+1+d\), the overlay has a four-circuit through two ears and the translates of the last two diameters. Its equation is \(x_{h-2}=x_{h-1}\). None of these walks uses the exceptional \(D\)-edge. Thus all diameters have one label \(x\).

Apart from the singleton returns there are two \(U\)-cycles. Each runs through the \(h\) diameter positions once modulo \(d\), alternating chord direction. After the last diameter it traverses alternate sites of an ear interval to the next half. The odd number of diameter switches together with this change of half closes the walk. Exactly one of the two cycles meets the exceptional \(D\)-edge. The other gives \(x^{\pm1}=1\). The last return now gives \(\delta=1\).

## Joining the circuits of a name

Subdivide the departures from some internal names \(v\) of the \(H\)-paths by \(v\to v'\) followed by the old destination; make the same subdivision on \(E\). Each \(v'\) is new. Choose equally many subdivisions on \(H_1,H_2\), so their lengths still differ by one. The enlarged \(H\)-cycle still has odd length, and the preceding proofs apply with the new lengths and \(r=|H_1|+|H_2|-1\). At a shared transition \(v\to v'\), name its six positions \(0,1\) for the two physical copies of the first \(E\)-occurrence, \(2,3\) for those of the second, and \(4,5\) for those of \(H\). A copy of a walk occurrence at index \(t\) starts at \(2t\bmod 2d\), the other at \(2t+d\bmod 2d\).

The old local matching is \((0\,3)(1\,2)(4\,5)\). Choose either of
\[
                 (0\,1)(2\,5)(3\,4),\qquad (0\,5)(1\,4)(2\,3).
\]
At \(v\), the incoming matching transported by two steps is the old matching in these six roles. The union of either replacement with it is a six-cycle. At \(v'\) the same holds with incoming and outgoing exchanged. Thus each of these two symbols now occupies one actual circuit. Both choices record a physical connection between the \(E\) position and the \(H\) position of this name. These operations have disjoint support and distinct incident names, so the circuit assertion holds simultaneously.

For \(b_0\) repaired transitions, remove their \(2b_0\) old singleton \(U\)-cycles at roles \(0,1\). On the remaining old \(U\)-cycles mark the two comparison pairs \((2,4),(3,5)\) at each repair. Then the resulting group has zero binary homology **if and only if each comparison lies on one of these old cycles and the comparisons within each old cycle are noncrossing**.

Indeed \(U_{\rm new}=U_{\rm old}(J_{\rm old}J_{\rm new})\). At a repair the last factor is \((0\,2\,4)(1\,3\,5)\) or its inverse. Suppressing \(0,1\) in the new permutation thus multiplies the remaining old \(U\) on the right by \((2\,4)(3\,5)\). No cycle vanishes under the new suppression, because \(0,1\) no longer form cycles among themselves. To restore the old number of cycles, each of the \(2b_0\) transpositions must split a cycle. This is exactly the stated noncrossing condition.

For necessity in the **full** binary test, all actual circuit rows act on \(\ker A\) through the \(r\) nonblank word rows. At the ends \(a,b\) the two occurrences per base walk already form a single four-circuit. At a repaired pair of names there is one circuit per name. At an unrepaired internal name one circuit compares its two \(H\)-chords; each additional circuit involves only unchanged ears and its binary row vanishes by the corresponding singleton \(U\)-returns. The sum of all circuit rows is zero because both overlaid matchings are perfect, so the blank row is redundant. The word form still has rank \(r\), independently of the choices. Thus for the number \(m\) of chords,
\[
             \dim H_1(R;\mathbb F_2)=m+1-\kappa(U_{\rm new})-r .
\]
This proves the criterion. Given the old matching and its \(U\)-cycles, the comparison pairs at zero binary homology can be stored in exponential size of inventory by their marked endpoints and noncrossing pairings. The first marked site, its role in its six-position gadget, and its partner determine the two corresponding occurrences including their antipodes and the immediately preceding ear endpoints. Bitmaps of roles and the choice of one of the two repair matchings per packet therefore suffice to reconstruct \(J_{\rm new}\). In particular several individually legal joins need not retain a freely permutable order.

[Word, matching, full-group and simultaneous-switch checks](verify_factorial_cyclic_word_certificates.py)
