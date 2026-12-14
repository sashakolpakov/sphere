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
