# Cutting long side cycles in the one-polygon mother

Use the [fixed alternating polygon](four-return-families-on-one-fixed-dihedral-polygon.md). The even mother is $F(a,y)$, on $k$ sites with $ay=t$ a prescribed full cycle. Fill the first returns of $a,y,[a,y]$. A choice of $a$ determines $y=a^{-1}t$.

For $j\ge3$, prescribe $m_j$ cycles of length $j$ in $a$, with $h=\sum_{j\ge3}jm_j$. The number of passing named $a$ of this profile is at most
$$
            C^k\frac{h!}{\prod_{j\ge3}j^{m_j}m_j!}
$$
for an absolute $C$. Fixed points and transpositions are unrestricted. For $m_j=0$ for every $j\ge3$ there is an exact test: the surface of the side pairing below must be a sphere or a disk. Thus the sector with cycles of lengths one and two is exponential, while the [pure triple encoding](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#encoding-all-sphere-triangulations-with-triples-only) already includes every sphere up to a linear change of size, on exchanging the two generators if necessary.

## Return groups and side identifications

For each $y$-cycle take its cyclic word of directed sides, the side at $i$ running from $i$ to $yi$. Identify sides in each $a$-cycle respecting their directions to make a connected polygonal complex $Z$. Its vertex set is the orbit set of $(a,b)$, $b=yay^{-1}$. Its directed edges correspond to $a$-orbits, each oriented from the vertex containing $i$ to the vertex containing $yi$. The $y$-cycles give its polygon words.

The filled stabilizer surjects onto $\pi_1 Z$. To see the precise comparison, write the free mother as the HNN extension of $F(a,b)$ by $y$, identifying $a$ with $b$. On the given Schreier action its vertex charts have orbit sets of $(a,b)$ and its edge charts have orbit sets of $a$. Fill the vertex returns of $a,b,ab^{-1}$. These are exactly the $a$- and commutator returns, including conjugations and changes of base path. The edge return groups die. Killing every remaining vertex group gives the fundamental group of the indicated directed graph, and each $y$-return now reads its successive sides at their common vertices. This proves the quotient assertion. Equality holds whenever the vertex charts $(a,b^{-1})$ are planar: filling their three rotation returns gives the closed orientable surface groups of those charts, all trivial in that case.

If $a$ is an involution, each chart is planar because two involutions on an orbit give an alternating path or cycle. The link of a vertex in the side gluing has one corner per site at that vertex. Its two endpoint identifications are exactly $a$ and $b$; a fixed point leaves that end unjoined. Thus each link is a circle or an interval, including the one-corner case. A side in a two-cycle has two incident sectors and a fixed side has one. The complex is a compact connected surface with possible boundary, with its exact surface group. Among such surfaces precisely the disk and sphere have trivial group.

## Counting the planar pieces before the long cycles are restored

From any input reset the $h$ sites in long $a$-cycles to fixed points, retaining the other arrows and all $y$-cycles. The resulting side complex is a disjoint union of compact surfaces with boundary. All further identifications needed to reconstruct $Z$ occur wholly on their boundary sides. For each surface $T$ its capped surface $\overline T$ has fundamental group a quotient of $\pi_1Z$. Indeed map every other piece to one point, and map $T$ to $\overline T$ after first collapsing each boundary circle to its own point. Those finitely many marked points can be joined by an embedded tree and that tree contracted, preserving the capped surface. The resulting continuous map is constant with the same value on every boundary and descends through all the prescribed side identifications. Loops in the interior of $T$ map onto the capped surface group. Therefore a passing input has only genus-zero capped pieces, also in the nonorientable case.

Cap the boundary components as marked faces. Root and list the resulting plane maps. The number of possible lists is exponential in $k$, since the total edge count is at most $k$. For example a plane spanning tree, the noncrossing pairing of the remaining attachments in its contour, and their corner slots use a linear number of bits. Mark the disk faces used as caps and flag the $h$ boundary sides to be reidentified. Record the reading direction of the original polygons; each two-sided edge identifies its two occurrences. The resulting data recover the named side slots up to a joint renaming. The only missing datum is a permutation of the $h$ marked slots with the prescribed long cycles, giving the displayed factor. After restoring it, $ay$ must be full, so choosing the image of one site yields at most $k$ numerical readings, absorbed in $C^k$.

The [check](verify_polygon_side_quotient.py) compares the free-mother presentation with the polygon edge words, including an involution giving a projective plane.
