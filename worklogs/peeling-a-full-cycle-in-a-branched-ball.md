# A branched ball whose ramification tree records the order of sheet deletions

For each \(d\ge3\) there is a fixed properly embedded branch tree in a ball and a family of degree-\(d\) covers with ball source. There are exactly \((d-1)!/2\) isomorphism classes in this family over the fixed base. A finite marking upstairs recovers the order in which \(d-2\) sheets were removed from the initial cycle, even after the projection and all intermediate levels are forgotten. The ramification tree itself records the chronology. The two sheets still present at the end form an unordered pair.

## A single fork

Use \(D\times[0,1]\) as a block. Embed an unknotted tripod with one endpoint in the lower disk, one in the upper disk and one on the lateral annulus. Concretely, an incoming branch splits at an interior point. One outgoing arc goes up to the upper disk. The other goes up and out to the side, meeting the side transversely. The tripod and its endpoints can be carried to three radii of a ball by a PL homeomorphism. Keep one station \(b\in\partial D\) away from the exit, the vertical section \(b\times[0,1]\), and a short interval of the lateral circle at the exit height running from that section to the exit. Its open interval misses the section and the other branch germs. Use the same chart in all blocks.

Suppose the incoming disk has one active cycle \(X\) of length \(k\ge3\) and fixes all other sheets. Choose the sheet \(i\) to remove, put \(p=X^{-1}(i)\), and take

\[
 t=(p\ i),\qquad A=Xt,\qquad At=X.
\]

Here permutations act rightmost first. The permutation \(A\) fixes \(i\) and sends \(p\) to \(X(i)\). It preserves the inherited cyclic order on the other \(k-1\) active sheets. On the boundary sphere of the block choose meridian paths in pair-of-pants order, with product relation \(X^{-1}At=1\). The three permutations give the incoming, upper and lateral germs respectively. The lateral meridian uses the short interval from the section. These conventions can be fixed once. Reversing the order of the two upper-side meridians instead gives the equivalent formula using the successor of \(i\).

Over the punctured boundary sphere the active component is connected because \(X\) is transitive there. After cyclic completion at its three branch values, its total ramification deficit is

\[
(k-1)+(k-2)+1=2k-2.
\]

Riemann–Hurwitz gives Euler characteristic \(2k-(2k-2)=2\); this connected orientable closed surface is a sphere. The inactive sheets give separate spheres of degree one. Cone these boundary covers into the block. The active piece is a ball, with one true fork at its centre and one ramification edge along each of the three radii. Each inactive piece is an ordinary ball. At the side exit the local model on the completed boundary surface is a disk of local degree two. A collar into the ball gives the half-space model \((z,u)\mapsto(z^2,u)\), \(u\ge0\), up to PL equivalence. Thus the transverse termination of the simple branch on the side gives an ordinary boundary point upstairs. There are also the separate unramified lifts of that point.

The incoming disk in the active piece is one disk, covering a disk with one totally ramified point. The upper disk in this piece has *two* disk components, one of degree \(k-1\) and one of degree one. Every inactive block has one lower disk and one upper disk. The section along the side identifies the incoming and outgoing names at \(b\) and singles out \(i\) as the newly isolated sheet.

## The whole ball and its equivalences

Start with \(X=(0\ 1\ \ldots\ d-1)\) and concatenate forks at \(k=d,d-1,\ldots,3\). Glue the upper disks at each seam to the next lower disks with the indicated fibre names. Their based one-point disk covers agree because the outgoing permutation is the next incoming permutation. The total space remains a ball. At a new stage each new component is a ball meeting the existing total space along exactly one disk, and these attaching disks are disjoint. This is also true for the unbranched copies that continue previously isolated sheets. Attaching along the disks in any order proves the assertion by induction. The last active upper disk has degree two and the other \(d-2\) upper disks have degree one.

There are \(d!/2\) ordered choices with these fixed initial sheet names. An isomorphism over the fixed base gives a common conjugacy of all the based meridians at the original station, transporting names through the vertical section. Conversely a simultaneous conjugacy identifies the unbranched covers on the complement, the cyclic completions along the open arcs and their coned vertex links. With the initial cycle fixed the conjugating permutation is a power of \(X\). The unique sheet lost from the support at each fork is determined by the two consecutive active permutations, including at \(k=3\). Thus conjugation carries one deletion list to the corresponding rotation of its entries. Every common rotation does give an isomorphism, and the action on lists is free since there is a first deleted sheet. This gives \((d-1)!/2\) classes over the base.

## Reading the history without the projection

The ramification locus upstairs is a trivalent tree. Its distinguished initial and final boundary endpoints determine one path containing every fork in temporal order. The other edge at each fork runs to a side exit. At the last fork both forward local indices are two; marking the final endpoint makes the continuing path unambiguous there as well.

Mark the boundary circle of the initial covering disk and its \(d\) stations over \(b\). Their cyclic order is the initial full cycle, with a fixed choice of traversal direction. For each removed sheet retain its lift of the vertical section only up to that sheet's exit height. There join it to the ramification endpoint by the lift of the short lateral interval on the newly isolated sheet. Two lifts of this interval end at the simple ramification point, starting on \(p\) and \(i\); use the one on \(i\). The vertical continuation at the same station lies in the newly isolated upper component and verifies which lift was used. The retained arcs are all on the boundary of the total ball and have disjoint interiors. Different vertical sections are disjoint, and the open short intervals lie at different heights and miss the vertical sections downstairs. Only the chosen short interval reaches the corresponding marked exit upstairs.

Use one role for the initial circle with its station set, one for the boundary tracks and one for the ramification tree. Distinguish the initial and final tree ends. With one initial station and one direction on the circle distinguished, following the tree path and then its side twigs and boundary tracks gives the complete ordered list of deleted sheet names. The two stations with no track are exactly the final sheets. Even if the station root and orientation are erased, at most \(2d\) lists can give one such record. This argument uses only incidence, the marked cyclic order and the two tree ends. In particular it does not read a ramification index or retain a name for an intermediate page.

## Removing a whole set at one true fork

Let \(S\) be a set of \(r\ge1\) mutually nonconsecutive stations of the current cyclic order of length \(k\), leaving \(k-r\ge2\). Put

\[
 t_S=\prod_{i\in S}(X^{-1}(i)\ i),\qquad A=Xt_S.
\]

The factors are disjoint. The permutation \(A\) fixes all of \(S\) and is a single cycle in the old order on the remaining active sheets. Use the same three-germ downstairs block with \(t_S\) at the lateral germ. The active link remains connected, and its three deficits have sum

\[
 (k-1)+(k-r-1)+r=2k-2.
\]

The active preimage is again one ball. It has one bottom disk and \(r+1\) top disks, with one large active disk and one singleton for each removed sheet. The lateral exit has \(r\) distinct simple ramification points upstairs. The ramification locus at the centre is the cone on its \(r+2\) ramification directions. In particular there is **one true vertex** with one incoming main edge, one continuing main edge and one separate twig to each of the \(r\) side exits. The boundary tracks above can be chosen simultaneously. At the same lateral base interval the \(r\) selected lifts land at different ramification points, because the transpositions have disjoint supports. The repeated disk-gluing argument still gives a ball after any sequence of such batches.

The entire main spine can also be omitted from the marked graph. Keep all the twigs of each fork, its centre, and their boundary tracks. Distinct centres and their retained stars are disjoint. The connected components then recover the **unordered collection of removed sets** on the marked initial cycle. No fork names or times are needed for this weaker record. The faithful mesh uses \(O(dh)\) tetrahedra for \(h\) batch levels, by lifting the constant-size block at each level. This bound counts every ordinary sheet.

For example, start with \(d=2m\) stations and retain every odd station permanently. Partition the \(m\) even stations into \(h=m/r\) unordered sets of the same size \(r\), assuming \(r\mid m\) and \(m\ge2\). At every stage two remaining even stations are separated by an odd station, so any ordering of the sets gives admissible forks. With a rooted oriented initial circle there are exactly \(m!/((r!)^h h!)\) resulting partitions. Erasing its root and orientation loses at most a factor \(2d\). For fixed \(r\ge2\), their logarithmic count is \((1-1/r)m\log m+O_r(m)\). These distinguishable records use only the initial circle and the disjoint cohort stars attached to its stations.

## What the construction costs

A fixed triangulated fork block carries its tripod, the lower and upper marked disks, the vertical section and the short lateral interval. Their terminal charts agree under stacking. A fixed subdivision makes all these sets subcomplexes. There are \(O(d)\) base tetrahedra, each with \(d\) open lifts. Completing and, if needed, subdividing the lifted simplex flags gives the actual marked source ball in \(O(d^2)\) tetrahedra. Doubling gives an ordinary PL three-sphere, with one donor and the displayed records selectable by a fixed palette.

The archive one would like to realize more cheaply consists of an interior caterpillar and a boundary circle addressing its tips. Each fork removes just one station from the cyclic order on the active disk. Clipping that station as a polygon ear takes one triangle but removals in disjoint ears can give the same polygon triangulation in either order. Ear clipping alone therefore does not preserve the caterpillar read. The construction above certifies ball topology, factorial multiplicity of the marked records and their faithful quadratic mesh. A sphere mesh of \(o(d\log d)\) for factorially many of the records would give a superexponential sphere lower bound.
