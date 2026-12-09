# Four-face restoration and exact reset of the working link

This gives an all-stage geometric reset for the lazy bin operation. The pole A has one corner in each tetrahedron. Chosen working nodes have distinct true names and are distinct from A, all archives and all completed bins. Each chosen working edge is an actual triangle AXY, and these edges form a tree. Every archive retains a chosen actual parent page AXT. Source data avoid the disposable working vertices.

The operation pools any chosen archive leaves whose parents lie in a connected working subtree S, then restores the entire original triangulated link of A, including its literal triangle adjacency permutations. Completed archive tips share one permanent bin name; working nodes receive fresh names. No historical degree at A accumulates.

The finite audit is [verify_four_face_tree_restoration.py](verify_four_face_tree_restoration.py). It contracts a four-node path and a four-node fork, subdivides the common radial, pools three archives, restores every helper and removes every A-helper pillow. The final sizes are 150 and 158. Both are recognized spheres. Six sequential edge flattens succeed in each case. The verifier compares every original A-corner tetrahedron's three link-face neighbors and their full corner permutations with the original table, and checks the chosen original archive-parent faces return to distinct working tips. This is a constant template audit, not a census. Root independently executed the six flattenings and compared the complete link isomorphism signatures before the literal table audit was added.

## The helper lives in the R-link

Contract the tree edges using the two-cell whole-owner merger with pole A. The tips are distinct at every step because the merger graph is a tree. Let R be the resulting true working tip and AR its common physical radial. For each tree edge retain its fresh private helper t.

In the two surviving helper tetrahedra p and q, the parameter corners are A,R,R,t. The two faces ART within p are identified to each other; those within q are likewise identified. These give two DIFFERENT physical ART faces. The physical AR and Rt are common to both, but the two At directions are distinct. Thus the two faces give an embedded two-edge bigon between the AR and Rt directions in lk(R). This bigon is not in lk(A).

Different helpers have different true names and different Rt directions. Their bigons share only the AR vertex of lk(R). Later working mergers use no helper face. The embedded planar graph of all these bigons forces their pairs of edge germs around AR to be noncrossing: alternating pairs would give disjoint arcs with alternating boundary ends in the complement of a small disk about AR, which is impossible.

## Midpoint and archive pooling

Apply the relative midpoint replacement to the physical AR, with pole A and fresh U. Its A-corner table is unchanged, with R renamed U there. The replacement accepts multiple AR occurrences in an old tetrahedron; see [the explicit clipping template](stellar-router-reset-with-permanent-bin-vertices.md).

Each old ART face becomes both an AUT face and a URT face. Use the latter to merge each selected archive T into R with pole U. These moves identify the chosen UR and UT directions. They do not alter AU, any helper face or the A-corner table. The resulting R is permanent bin data. Other physical UR directions may exist: the move must keep the chosen physical shadow UR reference, not look it up solely by endpoint names.

For each private t, its two old ART faces now give exactly four retained faces:

    A U t(1), U R t(1), A U t(2), U R t(2).

The two Ut directions are physically distinct, despite having the same true endpoint t. These are the simple four-cycle

    AU -- Ut(1) -- UR -- Ut(2) -- AU

in lk(U). All its four vertices are distinct. Archive mergers preserve this actual four-cycle. A length-two cycle after midpoint subdivision would be the wrong geometry.

## Restoring every tree edge

Choose a helper whose station pair is innermost in the noncrossing order around AU. Split the true U along its four-cycle by cutting the four represented faces and inserting one tetrahedron U0 U1 x y for each cycle edge xy. Glue the inserted side faces using the physical Ux direction represented by each cycle vertex. In particular the two true-name-equal t directions must be matched separately.

The cycle bounds two disks in the spherical link. The split replaces U by two true vertices U0,U1, costs four tetrahedra, and leaves every other true vertex, including the permanent bin R, intact. Both AU and UR split into their two daughter directions.

Every other helper's two AU germs lie on one side of the chosen innermost pair. Its two paths to UR cannot cross the selected circuit, so its whole four-cycle lies on that same daughter. It remains an intact four-cycle there. Repeat on the remaining noncrossing pairs. No assumption that an arbitrary chronological reverse order works is needed.

The helper bigon from a working merger separates the old corner sectors of its two input tips. Consequently these splits recover the original corner partition for every working node and return every old external working or archive page to its original parent. A precise way to see this is to reverse the tree identifications on the retained original A-corner sectors: each helper supplies exactly the separating cut for one tree edge. Removing innermost cuts peels leaves of this cut tree. The new names are immaterial. The chosen archive-parent face is the custody object; other faces with the same true endpoint names need not be unique.

## Removing both temporary A-helper pillows

For a restored helper t, each of its two physical At edges has degree two. Its two incident tetrahedra are:

* the old A-corner child of p, or respectively q, now with corners A,t,U0,U1;
* the new A-side split-cap tetrahedron, with the same four true names.

The tips U0,U1 are distinct. Each pair is a 2-to-0 edge pillow. The two old midpoint-side U0U1 edges are physically distinct: they come from the two distinct ARR bank faces of the merger. The split introduces a third physical U0U1 bridge. The first flatten merges one bank edge with this bridge; the second merges the other bank edge with their union. Therefore the opposite-edge condition remains valid for the second flatten too.

The two faces containing A opposite t are the respective old working bank and the new split-cap bank. They are distinct. The other two faces, opposite A, are the old midpoint remainder face and its new R-side split-cap face. They too are distinct. A-side and t-side faces cannot coincide since A and t are distinct. These are exactly the edge-flattening conditions, and the second flatten has the same external-face description after the first. Both are relative sphere-preserving moves.

The external maps restore the original link table literally. In lk(A), the working merger replaced the old XY edge by its two loop banks at R, each capped by a triangle with a private At direction. Midpoint subdivision only renames R to U in this table. The four-face split restores the two working tips and puts a second triangle on each of those caps. Flattening At removes each pair and glues its bank to the common bridge with the old parameter-corner correspondence. After both, the original two sides of XY are joined by precisely their old map. Away from those banks no A-corner gluing changed. Private helpers from other tree edges are untouched, so this argument applies to the entire noncrossing restoration sequence.

The new R-side split caps and midpoint remainder stay outside A. Their geometry is deposited history and remains to be priced for compression. This lemma removes historical WORKING-LINK degree, not all historical tetrahedra.

## One-bin and repeated cost

Let s be the number of working tree edges contracted, r the number of selected archive tips, and d_v the current physical degree of the chosen A-radial at working node v in S. Counting occurrences, the common AR has

    D = sum_(v in S) d_v + 4s.

The four extra occurrences per merger are its two A,R,R,t tetrahedra. Original occurrences are simply united, even if one tetrahedron has several selected radial corners.

The working mergers cost 2s tetrahedra; midpoint replacement costs at most 14D; archive mergers cost 2r; restoration costs 4s; cleanup removes 4s. Hence the net increase is at most

    14 sum_(v in S) d_v + 58s + 2r.

After the operation the literal A-link is restored, with fresh working names and changed true-name aliases only at the archive data directions. Thus every future working radial has its original degree. This is a reusable all-stage invariant, not a one-bin estimate.

Combining with [the actual initial radial inventory](initial-radial-degrees-in-the-extraction-tree.md) and [the full-entropy connector estimate](degree-weighted-volume-of-bin-connector-trees.md) gives raw O(m log(g+1)) tetrahedra for at least half of the balanced g-bin assignments, while keeping the exact source partition. This still matches their entropy scale. Obtaining O(m log log g), or any other subentropy size, requires a further compression theorem for the deposited off-A region. A linear number of mixed rows and bank runs, and bounded physical multiplicity there, are not asserted by this reset lemma.

## Independent root audit

Root checked the actual chart used for each helper: its original bigon
is in lk(R), with common AR and Rt and two distinct At directions.
The midpoint produces two distinct Ut directions, hence the four-face
circuit. Its represented faces each have one U corner even when their
incident tetrahedra have two. The vertex split therefore has the stated
parameter form. Noncrossing helper pairs allow successive innermost
splits without destroying another helper's circuit.

Root also checked both cleanup conditions. The two old midpoint-side
working edges are different physical bank edges, while the split bridge
is fresh; merging one bank with that bridge leaves the other distinct.
The A-side banks and the midpoint/R-cap banks remain distinct faces.
Thus the second degree-two removal is not justified merely by a shared
pair of endpoint names. In the A-link the two removals reverse the two
temporary caps with their original corner maps.

The exact table assertion concerns the THREE faces containing A in
each A-corner tetrahedron, with their complete gluing permutations.
The opposite face may meet deposited history and is not asserted to
return to its original exterior neighbour. That distinction is why
the access degrees reset while the ambient cell count grows.

Root read the final verifier and independently ran it to exit zero.
Both fixtures retained their literal original three-face tables and
archive-parent assignments through all six sequential removals, at
150 and 158 tetrahedra. This supplements the parameter proof; the
finite fixtures alone would not prove its all-stage scope. The
[summed cost consequence](pooling-cost-from-an-exact-working-link-reset.md)
uses this exact table, not only a tree isomorphism.
