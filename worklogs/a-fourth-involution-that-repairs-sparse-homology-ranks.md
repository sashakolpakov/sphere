# Repairing an unbounded first Betti number with a fourth involution

In the [cubic imprimitive parent](every-four-colour-sphere-action-inside-one-cubic-fibre.md), choose four involutions \(a,b,c,d\) on an \(e\)-sheet fibre; fixed points are allowed. In addition to their single-generator first returns, the exact remaining words in this sector are
\[
                    ab,\quad bc,\quad abd,\quad bcd,\quad acdb.
\]
This is a single parent, and the projection reads each named involution up to simultaneous conjugacy. Word paths in this note are read from left to right. There is an explicit family with \(e=8j+2h\), \(j\ge1,h\ge0\), with all these groups vanishing. The support of \(d\) has only \(8j\) sites and the same named choices with \(d=1\) have first Betti number at least \(j\). After the repair at least \(24^j\binom{h+j}{j}/48\) distinct cubic actions survive forgetting the parent. The \(576e\)-tetrahedron sphere transfer incurs its usual additional polynomial forgetting cost. This repairs arbitrarily sparse defects while preserving a recoverable word of choices.

## The peripheral basis certificate

Use 1-based edges and faces in the lexicographic matrix numbering of the cubic parent. Take the edge tree \(2,3,7,12,14,18,24\). Read the triangular face pivots in this order:
\[
2,15,14,3,24,18,1,10,22,13,12,21,11,16,6,19,8 .
\]
At every pivot the face word contains just one edge not yet solved, occurring once. Declare its face word to be a new generator and solve for that edge. These substitutions give a free basis of 17 peripheral words; the other seven are checks. Give faces \(10,15,16,24\) the transports \(a,b,c,d\) respectively and give every other basis element identity transport. In the stabilizer quotient the identity-transport basis letters are killed at each site and the involution letters are undirected edges with their fixed loops killed. Cyclically reducing the other seven face words in these coordinates, in increasing face index order, gives
\[
                       bdc,\ acdb,\ ba,\ cb,\ 1,\ bda,\ d .
\]
Cyclic permutations and inverses of a return give the same normal relations; these are the declared five checks. The [verifier](verify_fourth_involution_rank_repair.py) reconstructs the signed substitutions on the parent and computes these reductions directly.

## The two groups before the last word

Suppose each transposition of \(d\) joins two sites in the same directed \(ab\)-cycle, and that they form a noncrossing partial matching in each such cycle. Require the parallel condition on \(bc\). The order reversal conventions for an entire cycle have no effect on noncrossing.

The subcomplex for \(a,b,d\) with the \(ab,abd\) returns has simply connected components. After filling single-generator returns, each alternating \(a,b\)-component is a path or polygon; its \(ab\)-returns kill its fundamental group. Contract its paths in the groupoid. Each new \(d\)-transposition becomes a loop and the \(d\)-fixed loops are killed. On a single \(W=ab\) cycle, the returns of \(Wd\) run along the boundaries of the regions of the disk cut by the noncrossing chords, alternating unchanged boundary arcs and \(d\)-steps. A chord is traversed once on each of its two sides with opposite orientations. Omitting fixed sites, the component model also follows by taking the cyclic rotation on the paired endpoints and the chord matching. A leaf region gives a single-letter relation and deletes its chord. Repeating kills all these generators. At a fixed point or an uncut cycle there are no chord letters to kill. Different \(W\)-cycles can share their collapsed \(a,b\)-component, but the eliminations use disjoint sets of letters. The blue \(b,c,d\) subcomplex is handled by the identical calculation with \(W=bc\).

More generally the same group calculation allows arbitrary \(d\). Take one vertex per directed \(W\)-cycle, put transposition ends in that cyclic order, and form the oriented ribbon graph with the transpositions as edges. Cap every boundary circuit, or ignore a sphere without edges on a completely unpaired \(W\)-cycle. Its groupoid, after identifying vertices whenever the two \(W\)-cycles belong to a single alternating polygon, is the precomputed bank groupoid based at the old alternating components. Indeed the cyclic boundary list with the unpaired sites skipped reads the \(Wd\) returns after the old paths have been contracted. Hence all components of the bank have trivial group exactly when all capped ribbon maps are planar and the additional vertex identifications among their components introduce no cycle; identifying two vertices already in the same component introduces a free generator.

With simply connected banks the residual free group before \(acdb\) is the group of their bipartite incidence graph. The red vertices are \(\langle a,b,d\rangle\)-orbits, the blue vertices \(\langle b,c,d\rangle\)-orbits and its edges \(\langle b,d\rangle\)-orbits. The intersection of the banks has precisely those components; they need not themselves be simply connected. Van Kampen with a spanning tree gives the incidence group since the inclusion of each intersection group is trivial on either side. Orient edges from blue to red and write \(D_i\) for the edge containing site \(i\). Reading one \(acdb\)-step switches red to blue at \(ai\); the \(d,b\) steps remain in the intersection. Thus the last check reads \(\prod_i D_iD_{ai}^{-1}\) around each \(acdb\)-return, after tree-edge deletion. An incidence tree suffices with no further condition.

## The counted repair

Use a path of tiles. An active tile has eight sites named 0 through 7 with
\[
 b=(1\,2)(3\,4)(5\,6),\qquad d=(0\,1)(2\,3)(4\,5)(6\,7).
\]
Choose perfect matchings \(a,c\) so that \(ab,bc\) are full cycles, \(d\) is noncrossing on both, and \(acb\) has at most three cycles. There are 24 ordered choices: this finite constant follows by running over the 105 perfect matchings on eight sites, retaining the ten possibilities per bank by the cycle tests and checking the last product. One example is
\[
                    a=(0\,1)(2\,3)(4\,6)(5\,7),
 \qquad c=(0\,5)(1\,3)(2\,7)(4\,6).
\]
An inactive tile has two sites, connected by \(a\), with \(b,c,d\) all identity. Place the tiles in any order and join consecutive tiles by a \(b\)-transposition of the old right and new left endpoints; these endpoints were \(b\)-fixed.

At each join the two old \(ab\) return cycles through the selected ends (or their shifted indices according to convention) splice into a single cycle, concatenating the two old cyclic orders. The analogous assertion holds for \(bc\), via either left or right multiplication by a transposition. In either case the two selected old cycles are in disjoint partial assemblies, and the old orders within them survive. Thus all \(d\) chords remain noncrossing in both banks. Every active tile is a single \(b,d\)-path. The two sites of an inactive tile are independent \(b,d\)-components before the join, and \(c\) fixes them; thus \(c\) preserves each \(b,d\)-component even after joining. Every blue incidence vertex therefore has just one incident edge. The union is connected because active tiles are connected by \(b,d\), inactive tiles by \(a\) and consecutive tiles by \(b\). Its incidence graph is a tree and the full repaired action is spherical.

Erase \(d\) on the same sites. Before joining, each active tile has two simply connected banks \((a,b)\) and \((b,c)\) and five common \(b\)-components. Their incidence rank is four. The last word now has at most three cycles, so its quotient still has first Betti number at least one. Joining leaves a surjection from the new unrepaired group to the free product of the old unrepaired groups. To see this, send the new bridge edge to identity and contract a tree in each old piece. The \(ab,bc,acb\) words each traverse \(b\) exactly once per step, and the only change in each return permutation splices a cycle from each old piece. The new merged boundary runs through both old boundaries, crossing the new bridge and returning along it. With the bridges trivial it is null in the free product. All other old edges and presentations give its generators. The unrepaired first Betti numbers thus sum to at least \(j\).

For recovery, extend \(d\) on its fixed set by the restriction of \(a\) there, obtaining a matching \(d^*\). The union of \(b,d^*\) is one path through all sites. Its two possible orders give the full tile record: runs of sites moved by \(d\) break into blocks of eight, and fixed runs into blocks of two. The orientation and the known positions recover every matching choice. This gives at least \(24^j\binom{h+j}{j}/2\) equivalence classes over the named parent and at least a further \(1/24\) survive forgetting it. The fourth involution retains all these data through the repair. The estimate is exponential in tile count; it does not supply a factorial matching between tiles.

The checker verifies the 24 choices directly and compares native homology and simplified groups on single and joined tiles before and after the repair.
