# Splicing cyclic partitions along runs in a triangulated ball

A cyclic partition can be represented in a ball by a simple oriented cycle on its boundary and a marked forest. Every member site is a vertex of the cycle. Two sites have the same colour if they belong to the same forest component. Thus the colours can be anonymous. The construction below gives an explicit family with an unbounded amount of information per run break, and charges the actual boundary polygons used in a splice. It leaves one geometric estimate open.

## A population with uniformly long runs and few breaks

Fix an ordered binary tree with \(h=2^d\) leaves. Each leaf supplies \(b=3s\) copies of one letter. At every internal node the two child words have the same length \(3sk\). Partition each child, in its own order, into consecutive blocks of length \(3s\). For corresponding child blocks choose \(u,v\in\{0,\ldots,s\}\) independently. Take from the first block a prefix of length \(s+u\) and from the second a prefix of length \(s+v\). Output the first prefix, second prefix, first suffix, second suffix, in that order. Concatenate the outputs for successive block pairs. All runs at this merge have lengths in \([s,2s]\). The output starts on the left and ends on the right, so the run count is the same for the linear and the cyclic word.

At a node of output length \(m\) there are exactly \((s+1)^{m/(3s)}\) choices and \(2m/(3s)\) runs. Filtering the final named word to the alphabet of any subtree recovers its word. The run lengths there recover its two choices for each block pair. With \(n=3s\,2^d\), summing over all levels gives
\[
          H=(s+1)^{nd/(3s)},\qquad R=2nd/(3s).
\]
The count uses distinct words. Different processing witnesses supply no multiplicity. In particular, with \(s=d\) there are exactly \(2n/3\) internal runs in total and at least
\[
           \frac{H}{2n\,h!}\ \ge\ \frac1{2n}
                \left(\frac{d+1}{2}\right)^{n/3}
\]
cyclic partitions after forgetting all colour names, the root and the orientation. Here \(h!\le h^h=2^{n/3}\). Compared with the [earlier sparse-run family](sparse-run-permutation-source-with-linear-cohort-edges.md), every merge in this family has both a lower and an upper bound on its run lengths, including at the lowest level.

One can instead require \(v=s-u\). Then the two prefixes form exactly one output block of \(3s\) sites, and the two suffixes form the next such block. All the same bounds on run lengths hold. The exponent of \(s+1\) in \(H\) is halved. The anonymous cyclic count still has logarithm \(\Omega(n\log d)\) for \(s=d\). Thus even switches producing blocks of fixed size would suffice if they can be paid for across the hierarchy.

## Joining two opaque child balls

Equip each child ball with a boundary equator divided by its marked sites into cyclic gaps. Keep a guarded break window inside each gap. Each hemisphere is a disk tiled by ready fans, each with a disposable cone ball under its exposed surface. On a single-colour leaf one may start with the cone from an interior centre on the boundary bipyramid and mark radial edges from that centre to the member sites. The two hemisphere fans meet along their lower disks. The marked edges lie in those fixed lower interfaces. Extra collars with private backings are also possible at linear initial cost.

Suppose the child words are to be interleaved in \(q\) nonempty forward runs each. Choose the \(q\) break windows on each equator. Inside one hemisphere of each child choose a connected tree of usable polygon contacts reaching the owners of these windows. Write \(r_A,r_B\) for its tile counts. Carve a disk \(K_A\) or \(K_B\) through just these windows. On each tree edge use a buffered internal window. In each touched polygon join successive marked windows by interior arcs and protect the intervening boundary runs under ready shielding fans. The central patches form a disk by tree gluing. Both its triangulation and its perimeter have size \(O(r_i+q)\). Replacing the old fans from their old cone points costs that much **net**, even across very long unselected runs. All marked interior forest edges are fixed. These are the relative replacements in the [subtree preparation lemma](batching-doubled-bands-on-a-subtree-of-cap-tiles.md#one-disk-through-many-prescribed-windows). Use the central patches themselves as the exposed lid. They meet the old equator precisely in the break windows.

Join the two child balls by a third ball with the two actual lids on its boundary. Its remaining boundary is an annulus. On the first lid write \(a_i^-,a_i^+\) for the endpoints of the break following run \(A_i\). Thus \(A_i\) goes from \(a_{i-1}^+\) to \(a_i^-\). Use \(b_i^-,b_i^+\) on the other lid. On the annulus place the disjoint longitudinal arcs
\[
            a_i^-\longleftrightarrow b_{i-1}^+,
       \qquad a_i^+\longleftrightarrow b_i^-.
\]
The matching on the two cyclic lists of \(2q\) ends is a shift by one position. Choose the parametrizations of the two lids to preserve these angular orders. This works for \(q=1\) with two distinct ends on each lid. Subdivide each arc at constant cost. For a recursive use, five edges suffice to leave a three-edge break window between two guards. When that window becomes an attachment to the opposite old bank, its middle edge supplies a guarded tile contact. Give the initial equatorial gaps the same preparation. Fan each of the \(2q\) resulting annular sectors from a private hub, then cone the boundary sphere of the bridge from a private interior point. This gives a fresh ready tile on each sector. The two old lid triangulations need no common subdivision. The bridge size is linear in their combined sizes and \(q\).

Gluing a ball to a ball along a boundary disk gives a ball. Attach the bridge on its separate lids to the two distinct children to obtain the parent ball. The forest is the disjoint union of the old marked forests. On the new outer sphere follow \(A_i\), the arc to \(b_{i-1}^+\), then \(B_i\) and the arc to \(a_i^+\). This visits each child run exactly once, giving the intended simple equator. Its two complementary components are disks. Windows in retained gaps survive. A gap that crosses a new longitudinal arc has its new guarded window on that arc.

The child hemisphere opposite a chosen lid survives in full. Every shielding polygon, untouched old tile and new annular sector belongs to one new hemisphere. In fact one new hemisphere contains the intact opposite bank of \(A\) and the pieces behind the runs of \(B\). The other contains the intact opposite bank of \(B\) and the pieces behind the runs of \(A\). To see the attachments, the annular sector at an \(A\)-break has an edge along that break and the rest of its opposite rim along the component cut off behind the corresponding \(B\)-run. Within that component every shielding sector has a side on the lid and every off-tree branch retains its attachment to a sector. Reserve a buffered contact on every such side at birth and one along each break to the previously unused child bank. This gives connected usable contacts on both new banks. An old site or surviving outside gap never needs to be duplicated. Old lower interfaces and marked edges outside the chosen fan balls remain literal throughout.

## Computing the price from the word

Store the chosen usable contacts as a plane tree in each hemisphere. At each tile its cyclic list contains the neighbouring tiles and the gap windows it owns. Name each equator gap by the member site immediately preceding it in the oriented word. At a splice the end site of each old run names the new transition gap following it. All other gap names stay on the old pieces.

On a chosen bank the minimal connecting subtree contains exactly the tree edges that separate owners of its run breaks. At each visited tile, mark its selected gaps and the contacts of this subtree. Each populated interval between adjacent marks becomes a shielding tile in its old cyclic order, preserving the off-tree branches there. Walking once around the subtree gives the shielding tiles of each old run in contour order. On the previously unused bank of the other child, replace the break preceding this run's insertion by a contact to its annular sector. The sector's cyclic list, starting at that contact, contains the transition gap entering the run, its ordered shielding tiles, and the transition gap leaving the run. The old contacts plus those to the new sectors are again a tree. The two parent trees can differ. This explicitly prices a choice of bank at every node directly from the named word.

## What would suffice for the sphere count

For a word and a choice of lids in its entire hierarchy, put \(D=\sum(r_A+r_B)\), using the actual trees in the chosen hemispheres at the time of each merge. The final ball and its boundary have size \(O(n+R+D)\). Cone the latter from a new vertex. This gives \(S^3\) with the forest and equator retained. A fixed palette marking the cycle, member sites and forest recovers the anonymous cyclic partition. Erasing the palette costs at most \(\exp(O(N))\) at size \(N\). Consequently \(M\) named words with a common bound \(D\le B\) give
\[
     \sum_{j\le C(n+R+B)} S_j
                \ \ge\ \frac{M}{2n\,h!}\exp[-O(n+R+B)]
\]
for the number \(S_j\) of unlabelled sphere triangulations on exactly \(j\) tetrahedra.

At \(s=d\), it would suffice to exhibit \(\exp(\Omega(n\log d))\) of these named words for which \(D=o(n\log d)\) uniformly, since \(\log(h!)=O(n)\). In particular the available margin is of order \(\log\log n\) per site. What requires proof is the cost of connecting break windows **in later child banks**. Each completed splice leaves a disk made of ready tiles on either side of its equator. Treating either whole hemisphere as one fresh ready fan would remove exactly the outstanding cost without furnishing the required triangulation.

## Verification

The [source generator and inverse](verify_bounded_run_shuffle_words.py) exhaust 76,840 small named sources across both run rules. The [native splice verifier](verify_alternating_run_ball_splice.py) constructs the three balls and reads the new clock in their glued triangulation. In five fixtures the mesh increment is exactly \(2L+28q\), where \(L\) is the combined length of the two sets of exposed windows. This fixture formula uses single starting tiles and three-edge longitudinal arcs. It checks the ball, both banks, the marked interior stars and the protected lower gluings. The general subtree operation has its own [native verifier](verify_cap_subtree_promotion.py).

The [tree-price implementation](price_sparse_run_splice_trees.py) checks both parent contours at every merge. Its exhaustive small suite covers 580 word and bank-policy combinations. A separate edge-deletion test checks the priced subtree in 6,672 cases. These calculations give a deterministic construction cost for each tested word. The asymptotic estimate above remains a separate question.

A [separate relative construction](private-sector-owner-mergers-with-an-opaque-child.md) places both child fillings inside a ball with one prescribed boundary fan. Its full accounting retains tetrahedra along the long runs. It gives no discount to the connecting-tree price for the splice described here.

The [two-bank construction](two-bank-lids-and-kreweras-complement-splices.md) gives an alternative at a node. From the four partitions of windows by the tiles that own them, two connectivity tests and two refinement comparisons decide whether complementary disk lids can be carved entirely inside those tiles. A passing node costs $2L+52q$ net tetrahedra for $q$ breaks per child and combined window length $L$. The recursive count still depends on which tiles own the next breaks.
