# Sentinel ear pages and cursor words

A single numerical bank can carry an arbitrary permutation. The price below depends on its order of deletion from a list. It comes from registering an embedded graph in the boundary of the retained material. It applies to the terminal run exchanges, after the chronological sphere has already been built.

## The stock and its two pages

Take $b\ge1$ low sites with distinct heights $h_1,\ldots,h_b$, a permutation of $1,\ldots,b$. Interleave the strictly increasing sentinels $b+1,\ldots,2b+1$ with the specified permutation, starting and ending with a sentinel. Put $p=2b+1$. In four blocks of $p$ sites, the two writes for height $h$ at index $r=0,\ldots,p-1$ are $(p-1-r,3p-h)$ and $(p+r,3p+r)$. Numerical roots are three times the site numbers. Select the numerical rim route on each arm, going past a virgin tip along its guard diagonal. Use the direct lower cap and rear seam filling. Leave the first lower centre in the retained material. Split each other lower centre into its AB and CD halves, bisect the split edge at a retained vertex, then exchange each maximal disk of common numerical triangles. These are the native moves of the [crossing-ear construction](crossing-ear-matchings-with-a-geometric-cost.md) and the [centre split](splitting-terminal-ear-cap-centres.md).

Write $Z_j$ for CD centre number $j=1,\ldots,4b+1$, in chronological order. The CD graph has the chronological path and one additional edge $PJ$ for each low, where

$$
(P,U,V,J)=(Z_{4i-3},Z_{4i-2},Z_{4i-1},Z_{4i}).
$$

Indeed the numerical CD route is a bar from its C endpoint to its D endpoint. All bars reach the common pivot. A new high pair reaches beyond every earlier C endpoint. A low pair falls short only on the C side. Beyond that low, precisely the last bar before the pair and the first bar after the pair become neighbours. Their common run ends at the far guard of the low's ear. Consecutive chronological bars have one common run. At a spent site the numeric route goes through its tip, with future runs on that route. The old guard bypass remains on the earlier side. This accounts for the two different routes at the endpoint of a low. The AB heights grow on both sides and give a separate chronological path.

Colour the terminal centres red and the other vertices blue. Consider the mixed boundary $S=\partial N(C)$ of the CD graph $C$, cut out at red barycentric weight $1/2$. The blue ends of its mixed vertices are either numerical or nonnumerical. The latter include the two true directions to $m$, the middle $h_j$ of the current weld and the private bisection vertex $d_j$. **The two types of blue ends determine two ribbon surfaces on $S$**. At a centre before run exchanges its link is the suspension, from the two $m$-directions, of the numerical arc closed by the return through $h_j,d_j$. The numerical subcomplex is an interval. The nonnumerical subcomplex is the disk formed by coning the edge $h_jd_j$ from both $m$-directions. In the link, an exchange replaces one fan disk $m^{\pm}*L$ by the cone from the neighbouring red dart on its boundary. The circle around this dart has one numerical interval $L$, the nonnumerical direction $m^{\pm}$, and one change of type at each end of $L$. Consequently each vertex ball has one disk on either side of the page boundary, with one edge attachment per red dart on each disk. Each red tube continues those disks by two bands. Equivalently one can thicken the numerical arc and its complementary disk in each original link and draw their common boundary through the interior of every run disk before removing a small disk at its dart. Disjoint run interiors along each shore make these choices compatible.

The numerical page has the planar order of the bars. For a fixed rim edge, choose the side of its $m$-face adjacent to $v$, or to the unspent tip across a guard diagonal. Along a single bar these choices point to the same side, towards the numerical fan. Repeated caps insert against that designated side, so earlier neighbours lie on one shore and later neighbours on the other, each in numerical order. Draw the bars in chronological order and connect consecutive covering bars by a transverse segment in each common run. Contract the bars. This gives the indicated rotation, preserves each edge strip, and displays $b$ bounded faces. The C end of the bar $U$ enters the face between the short pair $U,V$ and the $PJ$ segment beyond it. The D end of the last bar enters the outside face. The private page has the same boundary circles and retracts onto the same red graph. Both pages are planar. The first is visibly so, and the second is orientable with Euler characteristic $1-b$ and $b+1$ boundary circles.

## One port per boundary circle

Call the far guard, tip and near guard of a low C site $a,R,c$, respectively, in increasing numerical order. Write $P_c$ for the mixed vertex on the true edge $Pc$. The numerical page contains the seven-edge loop

$$
P_c,U_c,V_c,J_c,J_R,J_a,P_a,P_c.
$$

The edges use the three chronological contacts at $c$, the two numerical edges through the spent tip on $J$, the $PJ$ contact at $a$, and the old bypass on $P$. Its projection traverses its own red cycle once. Join $J_c$ to the last centre over the same guard $c$. This is the chronological path in the link of $c$, with a bypass exactly when a future low misses $c$. The last numerical bar connects all these paths and also reaches the last D endpoint. The resulting numerical graph is connected and maps onto the first homology of the numerical page, since its $b$ loops project to a basis of the CD graph. On the private page keep the nonnumerical $m,h_j,d_j$ mixed steps and the $m$-direction across each exchanged run. They give a connected graph projecting onto the same basis. Each row contributes boundedly many steps.

Join the two graphs at the following ports. For each low take the single mixed segment of $Uch_U$, from $U_c$ to $U_{h_U}$. For the outside take the corresponding last-centre face containing its D end guard and its middle. In the bar drawing these cross the $b+1$ distinct page boundary circles. Thus the joined graph surjects onto $H_1(S;\mathbb F_2)$. In Mayer–Vietoris, cycles joining pairs of ports span the reduced $H_0$ of the common boundary, and the page graphs supply the image of the two page homologies. Equivalently the connected graph has disk complements on the closed surface. The AB component has a sphere boundary.

On the blue side the last bar costs $O(p)$ numerical steps. The only potentially long arc per low is the path at $c$. Its interior lies in a single blue vertex link, disjoint from the retained link flags. Distinct lows use distinct guards. At its own guard only its bounded-size event patch also needs registration. Thus these arcs require $O(p)$ marked blue-link flags in total. The blue subcomplex itself has size $O(p)$. Aside from the linear stock, seed, rear caps and private corners, the lower caps contribute numerical faces and spokes. Every face shared by two different cap centres is removed in a common run. The remaining exposed faces occur on the stock or the seed. Each run contributes at most its two end spokes. Numerical rim edges and guard diagonals come from the original stock. There are linearly many runs on the two banks.

## Registering the red words

Contract the chronological red path. Give the bypass at low $i$ the letter $x_i$ in forward time. For height $s$, let $W_s$ be the chronological product of the $x_i$ with $h_i\le s$, and set $y_s=W_{s-1}^{-1}W_s$, with $W_0=1$. If $h_i=s$, the chronological word $W_s$ inserts $x_i$ into $W_{s-1}=A_iB_i$, where $B_i$ is the product after time $i$. Hence $y_s=B_i^{-1}x_i B_i$. These $y_s$ form a free basis, since the conjugating word uses only smaller heights. In this basis,

$$
 B_i=\prod_{\substack{s<h_i\\ \operatorname{time}(s)>i}}^{\text{increasing }s} y_s .
$$

For the identity, apply the insertion rule to the subword of $W_s$ with time greater than $i$. At height $s$ its right quotient is $1$ if the inserted time is already past, and $y_s$ otherwise. All smaller-height letters to the right of that insertion still occur in the subword.

Base the private four-row packet of low $i$ and its seven-edge numerical loop by $B_i$. The bypass edges in that packet now read $y_{h_i}^{\pm1}$. Its chronological and blue steps read the identity. The port endpoints have the same basing. The fixed-guard path from $J_c$ to the last bar reads exactly $B_i$ before rebasing, because the future lows it bypasses have height less than $h_i$. Its last endpoint has trivial basing, so its new word is empty. The last packet has $B_b=1$, which handles the final centre and the outside port. The one private chronological transition from packet $i$ to packet $i+1$ reads $B_i^{-1}B_{i+1}$. There is no transition before packet one.

Consequently, for any free basis $D$ of the red group, the total boundary word registration has cost

$$
O\!\left(p+\sum_{s=1}^b |y_s|_D + \sum_{i=1}^{b-1} |B_i^{-1}B_{i+1}|_D\right).
$$

The second sum records the movement between consecutive deletion positions in the surviving spatial word. Let $L(\pi)$ be the minimum of the two displayed sums over free bases $D$. The [boundary-word filling theorem](filling-a-matching-exterior-from-a-short-free-group-map.md) now produces a three-sphere of size $O(p+L(\pi))$ with the marked blue readout. For every integer $d$ and $M=\#\{\pi:L(\pi)\le d\}$ this gives, for absolute constants $c,C$,
$$
\sum_{n\le C(p+d)} S_n \;\ge\; M\,\exp[-c(p+d)].
$$
Indeed the ordered low sites recover their permutation from the retained rail, and a fixed palette on a triangulation of this size has at most exponentially many readings. Thus a purely free-group estimate $\log M/(p+d)\to\infty$ along any sequence suffices. The geometric transfer imposes no restriction on which free basis is used for each permutation.

The [native verifier](verify_sentinel_ear_cursor.py) rebuilds the $p=7$, $h=(2,1,3)$ example, exchanges all AB and CD runs, and rechecks the numerical rail. It cuts the actual dual surface graph at the final bar, fixed-guard tails, seven-edge loops, private page graph and specified ports. Without the outside port the image has rank five. The full graph has 156 native mixed edges, 30 complementary regions and rank six. The same native helpers give rank two for one low (54 edges, 12 regions) and rank ten for five lows in the order $(4,1,5,2,3)$ (268 edges, 48 regions). For a connected graph of $E$ edges and $V$ vertices on a connected closed surface, the image rank is $E-V+2-r$ when there are $r$ complementary regions. The sums of the faces of those regions give all relations on the graph cycles, with one dependence. The cost formula counts each fixed-guard arc in its blue vertex link and its freely reduced red word.
