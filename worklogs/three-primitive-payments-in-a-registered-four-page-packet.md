# Three primitive comparisons in a registered four-page packet

There is a 340-tetrahedron genus-15 handlebody with both registered reads for one packet and two lookup faces for each of its fifteen remaining original page labels on one common pair of true directions. The input has nineteen pages and genus eighteen. The three comparisons identify its four transit labels \(C,A,A',B\). This result concerns the 18-original-page, one-auxiliary-page fixture. Repeating it requires control of an additional donor direction.

## The three words

Use the compact two-vertex theta presentation of the [bulk page construction](partial-bulk-compressions-and-the-meridian-inventory.md). The two old stock chambers retract to stars, with one directed material edge \(e_i:H\to D\) per glued pair of pages. The auxiliary page \(C\) uses an additional host spot before \(A\) and an additional donor spot after \(A'\). When the two stock page books have distinct registered leaves, this adds a theta edge and one genus. The independent \(B\) mark is a lune on its rim. Its two surviving \(HD\) edges represent the same old transit through the sides of that lune.

1. Compress at \(Q\) using its two bank triangles on \(C\) and \(A\). Both triangles use the same true \(QH,QD\). Their material rims differ by \(e_Ce_A^{-1}\). Quotienting identifies those two classes. In the fixture the input flags are \((140,1)\) and \((0,1)\), with material ordering in each tetrahedron supplied by the verifier.
2. Use the four transit paths and the additional donor marking twig at \(Q\). After the preceding comparison their actual polar directions give a **planar** ribbon. In this fixture it has two cuffs and one finite cap centre \(P\). Counting the oriented arms against their actual material paths gives cuff lists
   \[
       (-A,+A',-A,+A),\qquad (+A,-A',+B,-B).
   \]
   Here \(A,A'\) designate directed edges between \(H,D\), and signs indicate traversal; each displayed list is read cyclically. The two legs of the host ghost lie on one material triangle representing \(B\); the donor ghost likewise represents \(A\). The twig contributes an excursion followed by its reverse. Hence the annular attachment kills exactly \(e_A^{-1}e_{A'}\). The old large boundary now has genus sixteen. Applying the two-face move on faces 605 and 610 at the finite \(P\) replaces a ball. The subsequent finite-\(H\) split and embedded six-face disk fold also preserve the compact manifold, as in the [six-face return](filling-the-torus-from-four-transit-paths.md#restoring-every-remaining-pair-of-lookup-faces). These operations produce the 336-tetrahedron intermediate handlebody.
3. At \(Q\) use faces 409 and 537 of that intermediate triangulation. Equivalently select tetrahedron 176, facet 1, corners \((2,3,0)\), and tetrahedron 235, facet 3, corners \((1,2,0)\). These are two \(QHV\) faces at the same genuine \(QH=13,QV=228\), with distinct \(VH\) edges 261 and 316. Their comparison gives \(e_B=e_C\). The four native triangle incidences proving this last identification are

   | Face | Outer edge | Common edge | Remaining edge |
   |---|---|---|---|
   | 463 | \(VH=261\) | \(VU=268\) | \(UH=298\) |
   | 535 | \(VH=316\) | \(VU=268\) | \(UH=315\) |
   | 504 | \(UH=298\) | \(UD=305\) | \(DH=153\), the \(B\) rim |
   | 533 | \(UH=315\) | \(UD=305\) | \(DH=73\), the \(C\) rim |

   Thus, relative to the same material endpoints, both paths first follow \(VU\) and \(UD\), then traverse the corresponding native \(HD\) rim in reverse. Face 573 also compares \(UH=298\) to the other \(B\) rim, \(HD=16\), across that same \(UD\).

Each relation identifies two distinct current theta edges. For example, choose \(e_A\) for the spanning tree. The three comparisons successively eliminate three distinct basis generators. Nonzero homology of each attaching curve implies that its boundary compression is nonseparating. The final compact core has connected genus-15 boundary and free fundamental group of rank fifteen, so is a handlebody by the boundary-disk argument in the [four-path filling proof](filling-the-torus-from-four-transit-paths.md#size-exterior-marks-and-meridians). On the recorded table Regina independently simplifies its group presentation to fifteen generators and zero relators.

There is a source-side alternative to the third comparison. In the same 336 table take facet 1 in each of tetrahedra 55 and 56, giving faces 183 and 185 on \(QW=150,QD=8\). Faces 130 and 133 identify \(WD=117,119\) with paths through one \(WR=113\) and \(RD=80,82\), respectively. Faces 76 and 79 express these last two paths using one \(RH=76\) followed by \(HD=11,16\), the \(A',B\) rims. The relation is therefore \(e_B=e_{A'}\). The two alternatives have different effects on the lookup directions.

## Size and direction checks

The donor-side output retains \(S\!-\!P\!-\!T'\) at the prescribed host and donor numerical positions and the separate \(B\) edge at both numerical rails. The lists of original incident tetrahedra, in cyclic order on each of those numerical edges, are unchanged. The fifteen remaining labels each have both of their native \(QHD\) faces on one common \(QH,QD\). The additional donor ray \(QV\), however, splits into two true edges. A later donor-side comparison at \(QV\) requires its own two input flags to land on the same daughter, or a separate repair.

For a family repeating these operations within bounded supports, the word chart can be kept linear when the chart words on their input supports are uniformly bounded. Project the old chart to the theta graph with the four labels identified. The map on an attaching annulus then has trivial image on its fundamental group and lifts to the universal covering tree; it extends over the bounded handle chart. A twig extends by its old path. The finite-vertex splits and disk folds copy the old map on both banks and extend across the parameter disks in the same tree. Bounded input words and bounded local diagrams give bounded new words. With unaffected old sectors and disjoint or uniformly bounded-word supports throughout a batch, the total boundary word length is linear. The [short-meridian construction](amplifying-handlebody-inventories-with-short-boundary-meridians.md) then supplies a complete boundary-meridian chart of the same order.

The [native packet verifier](verify_prepaid_four_path_packet.py) records the incidence and read tests. A sphere-counting application requires a sufficiently large family in which the windows for all three comparisons and both marked orders remain available. The one-packet calculation establishes the topology of the individual comparisons and identifies the extra ray consumed by the donor-side choice.

## A 324-tetrahedron alternative with a pair of pants

In the same prepaid 298-tetrahedron chart, use the seven arms of step 2 and add two more through the host ghost immediately after \(B\). Their flags are \((2,3,(1,2,0))\) and \((81,0,(1,3,2))\), writing the tetrahedron, facet and ordered material corners. Now there is one connected capped ribbon with three cuffs and finite centre \(P=43\). It is a pair of pants. The new two-arm path represents **original page 3**: its legs have edges 12 and 152 and share triangle 229 with the native \(HD\) edge 18 of that page. Write \(A_+\) for its label. The three positively walked cuff words, up to independent orientation, conjugation and cyclic permutation, are

\[
 e_A^{-1}e_{A'},\qquad
 e_Ae_{A'}^{-1}e_Be_{A_+}^{-1},\qquad
 e_{A_+}e_B^{-1}.
\]

The first walk has a backtrack through the donor ghost; the second has a backtrack on the marking twig. Their true \(QP\) directions are 336, 337 and 339 in that order. After \(C=A\), these words impose exactly the two further identifications \(A'=A\) and \(B=A_+\). The map on the first homology of the pair of pants into the original theta group is injective because these two class differences are independent. Its complement on the old boundary is connected: the boundary of any other complementary component would give the zero sum of a nonempty proper subset of the cuffs in the old homology. Capping the three cuffs lowers its genus by two. The two-face fold on faces 14 and 229 returns a common lookup pair and gives a genus-15 handlebody with 324 tetrahedra. Both completed numerical reads survive in this instance.

For disjointly labelled packets, the proposed relations \(C_i=A_i=A'_i\) and \(B_i=A_{i+1}\) form a forest even with cyclic subscripts, because each \(B_i\) is a leaf. This verifies the algebraic independence of the proposed comparisons whenever the required embedded layouts persist. There is an actual incidence change in the example. The host copy of page 3 has \(HD=22\) on \(QH=19\), whereas the donor copy has \(HD=176\) on a different \(QH=179\). Both use \(QD=14\). All other unused labels 4 through 17 retain equal host and donor edges and both angular incidences with the numerical registers. At page 3 the two copies still represent the same word, but subsequent attachments have to use the physical copy at the required position.
