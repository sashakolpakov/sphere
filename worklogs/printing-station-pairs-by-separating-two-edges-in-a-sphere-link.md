# Printing station pairs by separating two edges in a sphere link

A pair of permanent station labels can be joined by a new true edge at a cost of $1+2L$ tetrahedra. Here $L$ is the length of a separating circuit on an **ordinary triangulated two-sphere before the move**. A minimum cut on its dual graph supplies such a circuit whenever the constrained cut is finite. This gives a lower-bound problem on two changing plane graphs. It applies only to pairs satisfying the incidence and separation hypotheses below. [Native construction and separator search](verify_alternating_link_separators.py)

## Initial stations

Join a spatial circle of $3(p+2)$ vertices to the six-cycle $m,K,u,a,t,H$. Designate $p$ interior sites indexed by $1\le i\le p$. Collapse each radial edge from the original vertex $a$ to $q_{3i}$, carrying its material name $a$ forward. At every unused site the four tetrahedra on its radial edge are the original four sectors, one for each choice of a spatial flank and a temporal neighbor $u,t$. No other selected guard occurs in these sectors. Their four rim vertices and the two radial endpoints remain distinct. The four tetrahedra therefore still form an embedded ball, the join of the radial interval with its four-cycle. The collapse removes this ball and folds its two boundary hemispheres onto each other by the flank and temporal coordinates. A collar of the folded boundary is a ball, so this preserves the ambient sphere. Another site can acquire parallel edges to previously used materials in this process; its four actual sectors remain intact. Each contraction deletes four tetrahedra. This gives $14p+36$ tetrahedra.

There is one true $Ku$ and one true $ua$. Each site supplies its own true $Ka$ edge and its own $Kua$ triangle; its opposite tetrahedron corners are the two private vertices $q_{3i-1},q_{3i+1}$. The $Ku$ and $ua$ circles run through all these flags. The separate $tH$ edge retains the original spatial word with only the designated guard materials identified. In particular its positions still distinguish all private flanks. These facts follow either by following the two triangles at the original $a q_{3i}$ with opposite corner $u$, or from the original join on the $K$ side, which is disjoint from those radial collapses.

Start the printing with a $0\to2$ move on the true $ua$ between the faces at two chosen private flanks. This gives an edge between the old flanks, splits $ua$ into two true edges, and leaves one true $Ku$. The increment is two tetrahedra. Each untouched site's $Kua$ triangle still has its original two private opposite corners.

## One alternating step

Select two untouched site triangles. Require them to share exactly one of their three true edges, either $Ku$ or $ua$, with the other two kinds of sides distinct. Let $h$ be the opposite material, respectively $a$ or $K$. In the spherical link of $h$ the triangles give two disjoint edges $e_1,e_2$. Suppose there is a simple edge circuit $C$ missing both edges and their endpoints and separating them in that sphere. Use a circuit that avoids all directions to $u$ and the opposite public pole, to preserve the two public edge counts. Keeping faces at the permanent $tH$ edge off the circuit preserves its exact circular readout. All costs below include the filling.

Switch the two face gluings, matching opposite oriented shores. Their union before the switch is the two-triangle disk with a doubled corner at $h$; the sides not shared by the two triangles are pairwise distinct as true edges. The [relative local tube model](removing-both-passive-arcs-after-an-original-site-write.md#the-restoring-slope) identifies the resulting torus link and its restoring meridian. In the original sphere link, remove a thin disk about each $e_i$. The remaining surface is an annulus. Its two boundary circles are identified in the cross-switch. A circuit separating the original edges is an essential circle of this annulus, so it represents exactly the restoring meridian in the torus. Filling along its $L$ edges adds $2L$ tetrahedra and restores the original ambient sphere relative to the tube exterior.

Each of the two switched seam faces lies between a private flank of the first site and a private flank of the second. Choose one, and apply the $2\to3$ move. This adds one tetrahedron and prints a genuine edge between those permanent vertices. The move is legal because the two tetrahedra are distinct and the private corners are distinct. No old tetrahedron at the numerical edge is among them. An earlier printed edge survives every step because the only edges that the switches or fills split or join have a public endpoint. The Pachner move removes a face. In particular, all previously printed pairs remain readable from their permanent numerical positions if we mark the printed edges.

The one shared true edge becomes two, and the previously distinct pair of the other public kind becomes one. Filling avoids their directions; flipping a seam face preserves these edges. Thus within the unused stations the two public roles alternate. The exact size after $d\ge1$ pairs is

$$
14p+38+\sum_{j=2}^{d}(1+2L_j).
$$

For the dual minimum-cut computation, make each triangle of the original sphere link a dual vertex. Give a primal edge unit crossing cost, or prohibitive cost if a circuit using it could hit a forbidden direction or the numerical register. Choose source and sink in triangles incident to $e_1,e_2$. Since the whole stars of their endpoints are forbidden, the two sides of each slit stay together. A finite dual cut has an even boundary in the primal graph. Split it into simple circuits. At least one separates the two slits by mod-two intersection with a path between them. This applies with multiple edges and repeated materials, using true link vertices and edges throughout.

With $p=16$, the replay uses the pairs $(1,9),(5,13),(4,12),(7,15)$. The first pair uses the two-tetrahedron move. The others have separator lengths $3,3,6$ on the successive links of $a,K,a$. The final size is 289. The code verifies all four physical printed edges on the original numerical register, and independently recognizes each filled sphere in Regina.

## A sufficient asymptotic estimate

On the link of $u$, the untouched site edges form two sets of parallel arcs connecting a common direction to two other directions. Their two sets form contiguous blocks in circular order at the common direction. Otherwise two spokes to one of the remote directions enclose some but not all spokes to the other, contrary to disjointness in the sphere. After selecting one site per block and performing a step, the two intervals between the selected positions give the two new sheets. A cut at a middle-third position in each old block leaves at least a third of the remaining positions on either side, up to an additive constant. In particular if both old blocks contain at least a quarter of the fresh sites, there are order $p^2$ balanced continuations as long as a fixed fraction of the sites remain. Maintaining both public counts and avoiding their directions keeps these statements independent of the choice of separating circuit.

Initialize with roughly antipodal sites. Suppose that for $d=\lfloor\delta p\rfloor$, $0<\delta<1/2$, there are at least $(c p^2)^{d-1}$ admissible ordered histories with total separator length at most $f(p)=o(p\log p)$. Then the obtained unmarked spheres have an unbounded exponential base. Indeed each spatial pair can be recovered by marking its printed edge and flagging the numerical register. Marking a subset of edges takes at most $2^{6N}$ choices and the numerical flag at most $24N$. From the resulting matching at most $d!$ chronological orders need be considered. Pigeonholing over the $O(p+f(p))$ possible sizes costs another polynomial factor. Consequently some size $N=O(p+f(p))$ has

$$
\log S_N\ge (d-1)\log(c p^2)-\log(d!)-O(N+\log p)
             \ge \delta p\log p-o(p\log p).
$$

The outstanding estimate is on the lengths of the plane separators across these histories. A short circuit cannot simply be reused as a spherical triangle indefinitely. Capping through one outer direction splits that particular true direction, and a later three-letter material word can cease to be a circuit. The six-edge step in the replay already uses two distinct directions to the same outer material.

## Factorially many cheap schedules and the loss of their order

There is a family where the lengths are all three. Place the following $4b+2$ distinct stations around the circle, with a superscript distinguishing the two ends of a chord:

$$
L^-,\ B_1^- A_1^- B_1^+,\ldots,B_b^- A_b^- B_b^+,\ L^+,\ A_b^+,\ldots,A_1^+ .
$$

Launch on $L$ and then perform $A_i,B_i$ consecutively, taking the $b$ blocks in any order. Each $A_i$ crosses $L$ and $B_i$. There are no other crossings. The two public-edge counts alternate for **every** block order. One way to verify this is to follow the circular sectors about $u$. Switching two faces exchanges the continuations at their two site positions in each public rail. A flip on a switched face removes the spent flag and preserves its rail. The $Ku$ rail thus has the circles obtained by smoothing the fired chords after $L$. The $ua$ rail includes the smoothing for $L$ as well. The two launch flags are just off the corresponding site centers, which leaves the cyclic order relative to every other used site unchanged.

For a set of $j$ smoothed chords the number of these circles is one plus the nullity of their mod-two interlacement matrix. Attach one untwisted band per chord to an oriented disk. The circles are the boundary components. The chord loops form a basis of its first homology; two different basis elements intersect mod two exactly for alternating ends. For a connected orientable surface with $c$ boundary components, the radical of this form has dimension $c-1$.

After completed blocks, omitting $L$ gives one nonsingular two-by-two summand per block. Including $L$ instead gives nullity one, with radical generated by $L$ plus the completed $B_i$. The next $A_j$ pairs nontrivially with this radical. It is isolated in the system omitting $L$. The complementary split and merger are therefore exactly those required for firing $A_j$. Adding $B_j$ completes the next two-by-two summand and returns to the first state. In each case the two untouched $Ka$ sides are distinct.

Use as separator the triangle through the **previous** printed edge and the outer pole $t$ at $a$, or $m$ at $K$. To see why it persists here, consider a station before the preceding switch, in the link which is about to acquire the two $u$ directions. Its private flanks lie on the rim of the single $u$ direction. For two selected stations, the two flanks joined by the print are on the two crossed shores. The exterior two-edge path from one to the other through the outer pole misses that open star. After the switch the printed diagonal and the exterior path make a circle separating the two $u$ directions. The same assertion for the launch follows by tracing the two sectors in the $0\to2$ move. It suffices that the two original outer spokes still use the same true outer direction. In the $a$-link the cuts at $t$ are $L$ and the short $B_i$. These chords are disjoint. In the $K$-link the cuts at $m$ are the nested $A_i$. A cut splits one circular order at its two flanks and inserts its cap center on the two shores. The two ends of every other chord of the same family stay together. No switch touches a tetrahedron at the outer edge and no previously used flank belongs to a future station. This gives the required common direction by induction.

There are $b!$ ordered schedules at the same final size $70b+66$. This is a count of schedules. On three blocks the six schedules produce exactly three unmarked isomorphism signatures in the replay with shortest separators. Swapping the first two blocks and keeping the last yields the same sphere. A lower bound from the scheduling freedom would require an additional incidence that records transitions between blocks. The ordinary printed edges recover the fixed set of chords.

## A marking that connects two different writes

Suppose a previous write printed the edge $PQ$ and a subsequent filling at $h$ used its true $hPQ$ face. Write $h'$ for the other member of $\{a,K\}$ and $C$ for the cap center. On a shore with the old $huPQ$ tetrahedron opposite the new $ChPQ$ tetrahedron, the following three $2\to3$ moves are possible when the indicated true faces and opposite corners are present.

| Face | Opposite corners |
| --- | --- |
| $hPQ$ | $C,u$ |
| $uPQ$ | $C,h'$ |
| $CuP$ | $h,h'$ |

After the first two moves, $CuhP$ and $Cuh'P$ meet at $CuP$. The third move puts $Cuhh'$ and $Puhh'$ on the two shores of a new $Kua$ gate. Its selectable flanks are the earlier filling center and an earlier *numerical* station vertex. Switching this gate with a fresh station and choosing the appropriate resulting seam can print either $C$ or $P$ directly to a private flank of that fresh station. The $P$ choice makes an actual edge between stations in different writes, with both endpoints permanently labelled by the numerical circle. All three preparatory moves preserve the previous $PQ$ edge.

The [receipt-gate verifier](verify_cross_block_receipt_gate.py) starts with the first three writes of the 16-station fixture above. It constructs that gate in three additional tetrahedra. At each of five distinct untouched sites it verifies the six-edge separating circuit, separately prints from either of the two prescribed flanks, and recognizes the result as $S^3$. Each of the ten resulting tables uses 292 tetrahedra. It checks that the chosen cross-block edge was absent before this step, carries the complete earlier spatial readout, and verifies the original numerical circle after the step. The local three-move construction supplies the cross-block mark; an asymptotic count requires a lower bound on how often such gates can be renewed with enough choices at the required cost.

### Recovering the whole path from one rooted edge

The [five-block certificate](verify_five_block_receipt_path.py) uses the order $1,0,4,2,3$. The first incoming write uses both original stations of its block. Each subsequent incoming write takes its source from the preceding receipt gate and its destination from the near numerical station of the new block. The private write still uses the two original stations bracketing that near station. Four applications of the three-move construction prepare the successive gates. The two separators of each block have lengths

$$
(3,3),\quad(3,5),\quad(3,8),\quad(3,5),\quad(3,5).
$$

This gives 450 tetrahedra including every cap. Starting from the based, oriented numerical edge, read the two private flank vertices of each block by their fixed positions. Join two different block indices precisely when the output contains an edge between their flank sets. The resulting graph has exactly the edges $01,04,24,23$. It recovers the entire visiting order up to reversal without colouring any tetrahedron or choosing a cap center. Regina recognizes the resulting closed table as $S^3$.

More generally, for a history of $b$ visited blocks in a stock with $p=4b+2$ stations, this prescription would cost $14p+38+2b+3(b-1)+2\sum L$, with the sum over its two separators per block. If at least $\exp(\delta b\log b)$ visiting orders, for fixed $\delta>0$, have total separator length $o(b\log b)$ and this induced graph readout, then size pigeonholing, reversal and the $24N$ choices of numerical flag leave an unbounded exponential base on unmarked spheres. Here there is no $b!$ loss for erasing the time marks: the final graph itself supplies the order. The certificate verifies the readout for the displayed order; it does not bound the cost or availability of those separators for a growing family.
