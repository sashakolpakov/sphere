# Sliding two positive native relators that differ in one slot

Consider a native positive presentation on occurrences with relator permutation $f$, outgoing variable rotation $r$, and incoming rotation $s=f^{-1}rf$. Its rotation map has black rotations $r$ and white rotations $s^{-1}$. Planarity of each component supplies a common oriented noncrossing column order for $r,s$. [Rotation criterion and local erasures](projecting-chord-relations-along-a-spanning-tree-of-pins.md#local-version-at-a-singleton-relator)

Suppose two distinct cyclic relators, with cuts chosen, read

$$
                          Ux,\qquad Uy .
$$

Here $U$ is nonempty; assume for this statement that its names and the two names $x,y$ are all distinct. For each slot $i$ of $U$, let $p_i,q_i$ be its respective physical occurrences in the two rows. Require $r(p_i)=q_i$ for every $i$. Other rows may intervene in time if none interrupts these adjacencies. The replacements are

$$
                  Ux,\ Uy\quad\longmapsto\quad Uy,\ xc,\ yc ,
$$

with $c$ a fresh variable. The whole later row $Uy$ and the original $x$ occurrence survive. The earlier $U$ occurrences are erased. Add two $c$ occurrences and a new $y$ immediately **before** the surviving $y$ in its variable rotation. Keep all the other old variable orders by first return. Algebraically the two new bigons say $x=y=c^{-1}$, exactly the identification implied by the two original rows in the presence of $Uy$.

To verify planarity, index each turn edge by its start occurrence. A transition from a variable $v$ to a variable $w$ in a relator is an edge from black $v$ to white $w$. The internal old transitions in $U$ have parallel copies in the surviving row. Delete their old edges. At the beginning of $U$, the old $x$ and surviving $y$ each have an edge to white $U_1$, adjacent there since $r(p_1)=q_1$ and the white rotation is reversed. Follow the old $x$ edge into this corner and alongside the $y$ edge to black $y$. Subdivide this new $x$-to-$y$ arc by white $c$, leaving the original $y$ edge in place. At the other end, the old edge to white $x$ and the surviving edge to white $y$ are adjacent at black $U_{\rm last}$. Make the analogous arc between those white ends, subdividing it by black $c$, again keeping the surviving edge to white $y$. These two operations use disjoint endpoint corners (different colours even for $|U|=1$), and distinct old and surviving edges. Each arc can be drawn in a thin neighbourhood of the indicated two edges and their intervening corner.

The new edge at black $y$ occupies the slot before its surviving old edge under $r$: at the opposite white corner the order takes the surviving $y$ edge to the old $x$ edge in $s^{-1}$. At white $y$ the induced order is the opposite one in the plane map, since the old edge preceded the surviving one at black $U_{\rm last}$. Equivalently the new edge is **also** before the surviving incoming occurrence in $s$. This is exactly the incoming position corresponding to the new outgoing $y$ occurrence. The two new degree-two vertices have unique rotations. The edges and rotations thus represent the displayed positive relators, proving the native slide. This proof supplies existence of a new common circular order; recovery arguments needing a particular order on deleted anchors require a separate inverse.

For a sequence of width-$d$ cyclic rows, each replacing one name in a fixed slot, assume the unchanged slots have consecutively aligned occurrences between every successive pair of rows. No condition is imposed on the changed slot's other uses. Process the updates chronologically. The new $y$ copy inserted before the retained one leaves its successor intact, and all unchanged sites of the latest row remain. Consequently the next slide still meets the alignment condition. For $t$ updates the original $t+1$ long rows now cost exactly $d+4t$ letters, including both defining bigons at every step. Other selected rows retain their original words. This registers a chain of variable equalities at each updated slot. Recovering the temporal interleaving of updates at distinct slots needs information in other rows when that interleaving is to be counted.

The [checker](verify_rotor_point_slide.py) constructs the modified $r,f$ and tests the Euler equality for the resulting plane maps. It checks 2,284 one-step cases with other occurrences and a separate set of four-step update histories.
