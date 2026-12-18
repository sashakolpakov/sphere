# Signed first returns on matched packets separated by fixed cosets

Take the [reflected two-half action](reflection-on-the-two-half-imprimitive-family.md) with positive addresses $1,\ldots,4s$. Partition consecutive addresses into $2s$ packets, each a fixed guard followed by a live address. On the guards put $g=1$. On the live addresses use an arbitrary perfect matching $p$ of the packets. There are $(2s-1)!!$ possible registrations. In each packet permit any oriented noncrossing partial matching of the eight doubled sites belonging to this packet and its mirror. The [ordinary signed splice](switching-signed-returns-across-numerical-schreier-intervals.md#arbitrary-nested-pairs-with-the-direct-positive-path) implements these local patterns simultaneously. Patterns in different packets are noncrossing since the reflected packets occur in reverse order.

A single layer can independently install either of two inverse four-cycles at every matched packet pair. Some choice of local returns leaves a finite filled stabilizer precisely when its chord intersection graph is bipartite. In that case a single layer gives the trivial group. The same characterization holds if all return systems of an arbitrary inclusion chain of local layers are imposed together. At most $16^s$ of the $(2s-1)!!$ registrations qualify. The proof below grants the entire chain of rows whether or not the layers admit simultaneous realization. Two chords intersect in the intersection graph when their endpoints alternate in the numerical order.

## Signed words as a rotation on a path quotient

Retain the three original word systems $W(\pi),W(T\pi),W(\lambda^{-1}\pi)$ and use the mixed system with $Q=T\pi$. Here $\pi$ is the doubled-site matching, $T$ its numerical clock and $\lambda$ the reflection. The elementary [pair elimination](reflection-on-the-two-half-imprimitive-family.md#reading-the-two-complementary-returns) identifies the doubled names on either shore with $X_i$ at live addresses of packet $i$, with $X_{p i}=X_i^{-1}$, and with the unit at guards. Indeed the reflection adds exactly $W(g;Y)$, singletons on guards and pairs on live addresses. In the unused even $T\pi$ rows, the [commutator formula](the-old-endpoint-rows-as-a-single-permutation-commutator.md) has two disjointly supported involutions $g$ and $ugu^{-1}$, since $u$ advances one address, including the fixed origin. Their rows duplicate $X_i X_{pi}=1$ or read the unit. Thus the initial group is exactly $F_s$.

Number the eight sites of each owner by $0,\ldots,7$. In increasing numerical order on its left bank they are guard, guard, live, live (slots 0 through 3). On its right bank they are live, live, guard, guard (slots 4 through 7). For a matched pair of owners label the members $a=0,1$. The doubled-site action is
$$
 (a,j)\stackrel{\pi}{\longmapsto}
       (a\mathbin{\oplus}\mathbf 1_{2\le j\le5},7-j).
$$
There is one numerical junction at each bank end. The negative state $N_r$ goes to $N_{\pi r}$ and reads $A_r^{-1}$. The positive state $P_r$ goes to $P_{T\pi r}$ and reads $A_r$. A native spoke $r\to\ell$ redirects $N_r\to P_{T\ell}$ and $P_{\pi\ell}\to N_{\pi r}$. Leaving slot 3 or 7 through $T$ exits the packet. These formulas determine the four port returns without using the other registrations.

Write $U_0=1,U_1=X$, with $X$ the name at member 0, so $X_a=U_a^{-1}U_{1-a}$. At fixed packet junctions give each site the potential $U_a$ of its owner. A negative segment starts at owner $\pi r$ and ends at owner $r$. A positive segment starts at owner $r$ and lands at owner $\pi r$ before its numerical step. Both labels are the inverse start potential times the end potential. Each splice glues ends at equal potentials. The numerical junctions cut the walk between different packets. Hence an internal cyclic word is the unit, and every traversal between ports reads the potential difference of their owners. This calculation also permits a cut target at the last slot of a bank.

Construct $G$ from a numerical open path, with two endpoints and $2s$ interior sites in their original order, identifying the two sites of each matched pair. It has $s+2$ vertices and $2s+1$ edges. The positive clock travels the path in one direction on the left bank and back on the right. At either end it turns around at an endpoint. The dummy doubled origin at the outer junction has unit labels, one through passage and a separate unit cycle. With ports ordered as left 0, left 1, right 0, right 1, the reversal mapping an incoming port to the reverse outgoing dart is $J=(0\,2)(1\,3)$. If $P$ is the four-port return from incoming indices to outgoing ones, use local rotation $PJ$ on outgoing darts. The global mixed cycles are the face permutation (dart reversal followed by rotation) on $G$, with the potential-difference words above. The two endpoint vertices have their unique rotation.

This signed reading identifies $\pi_1(G)$ with the initial $F_s$, up to the usual conjugacy of unbased words. Indeed, split the two visits at each paired vertex and join them by a new edge bearing its generator. The numerical path is now a spanning tree and each connecting edge gives one basis element. Contracting the connecting edges retrieves $G$. Traversing from one visit to the other reads exactly its potential difference.

## Which turns coexist on one matched pair

Each row below gives a possible $P$, in one-line notation, and all $P'$ obtained by deleting any collection of spokes from a pattern with that return. Thus the table tests inclusion of the actual spokes.

| $P$ | Possible $P'$ |
|---|---|
| 0132 | 0132, 0312, 2130, 2310 |
| 0312 | 0312, 2310 |
| 1023 | 1023, 1320, 2013, 2310 |
| 1320 | 1320, 2310 |
| 2013 | 2013, 2310 |
| 2130 | 2130, 2310 |
| 2301 | 2301, 2310 |
| 2310 | 2310 |
| 3201 | 2301, 2310, 3201, 3210 |
| 3210 | 2310, 3210 |

For a reproducible finite verification, omit the first of the eight slots or match it in either direction to $j$, and recurse on both resulting intervals. This produces 1961 distinct oriented partial matchings. On each of the $1961^2$ pairs use the displayed next-state formulas until each of four incoming ports exits. In increasing order of spoke count, the set of subpattern returns is the union of the current type and the corresponding sets for its one-spoke deletions. The [complete verifier](verify_guarded_packet_turns.cpp) implements these recurrences. In particular $P=0132,1023$ supply respectively $PJ=(0\,3\,1\,2),(0\,2\,1\,3)$.

Suppose first that some last-layer $P$ is one of 2301, 2310, 3201, 3210. All its subpattern rotations $P'J$ preserve $\{0,1\}$ and $\{2,3\}$ separately. These are respectively the two outward numerical darts and the two backward darts. Split just that vertex of $G$ between those sets. Every imposed closed walk lifts to the split graph. Its two new halves are still connected by the numerical path from the first to the second visit of this packet pair. Reidentifying them therefore adds a free letter. Killing the entire group of the split graph leaves an infinite cyclic quotient in which every mixed row vanishes.

In the other six terminal cases the table gives a refinement chain. For example, below $0132$ the rotations go from $(0\,1)$ to either $(0\,1\,2)$ or $(0\,3\,1)$ and then to $(0\,3\,1\,2)$, omitting stages as appropriate. Each transition merges cycles along a transposition. The other full cycle gives the inverse orders and the three-cycle endpoints truncate these chains. Thus all the installed global rotations lie, in chain order, on one transposition geodesic from the identity to the last rotation $R$. This is a statement about permutations of the darts at each vertex.

## Rank and count

More generally let $G$ be any connected graph with $e$ edges and $v$ vertices, $\tau$ its dart reversal. At the identity rotation, the $e$ face words of $\tau$ are backtracks. Install all face words along a geodesic ending at a rotation $R$ with $c=c(R)$ local cycles and $f=c(R\tau)$ face cycles. The number of transpositions is $2e-c$. Every transposition either joins two face cycles or splits one. For a join, the new abelianized row is the sum of two old ones. For a split, the two pieces sum to the old row and contribute at most one new independent equation. There are exactly $(e-c+f)/2$ splits, by the net change in face count. Hence the original $e-v+1$ generators leave rational rank at least
$$
                 (e-2v+2+c-f)/2.
$$

Split each original vertex according to its cycles in $R$. Let $d$ be the number of components of this split graph and let $g_R=(2d-c+e-f)/2$ be the sum of the rotation genera. The bound equals $g_R+c-v+1-d$. Both terms $g_R$ and $c-v+1-d$ are nonnegative, since $c-v$ identifications connect the $d$ components. Finiteness forces $g_R=0$ and $c-v=d-1$. The split graph therefore has planar rotation, and all the identifications needed to restore the original graph join different components. The original $G$ is planar as well.

## Exact criterion on the original matching

Complete each three-cycle in a potentially finite terminal rotation to the full four-cycle above it in the table. All $c-v=d-1$ resulting identifications join different components, since their endpoint is the connected $G$. Concatenate the two planar vertex orders at each such join in the prescribed transposition order. This preserves planarity. The resulting full rotation at each matched pair is either $(0\,3\,1\,2)$ or $(0\,2\,1\,3)$, and each may be physically installed there in a single layer.

In either order darts 0 and 2 are adjacent, as are 1 and 3. Expand the vertex into the two numerical visits joined by a chord edge, preserving the indicated plane rotation. This gives the original numerical path, drawn without self-intersection, with one additional chord per pair. The two ends of each chord attach on the same side of the oriented path. Indeed if a chord attaches on the left at a visit, the rotation starting just after the chord dart lists the incoming and outward numerical darts in one order. Attachment on the right lists them in the opposite order. Contracting the chord concatenates those two lists. The admitted four-cycles alternate incoming and outward darts, which requires the two lists to have the same order.

A small regular neighborhood of the numerical path is a disk. Its complement in the sphere is another disk with all the chord edges as disjoint arcs, each joining two points on the left portion or two on the right portion of its boundary. Thus two chords with alternating numerical ends must attach on opposite sides. Conversely, two-colour the chord intersection graph. Draw matching chords above a straight numerical path for one colour and below it for the other. Each colour is noncrossing. Contract the chords in the resulting plane graph. The full rotations alternate outward and inward numerical darts, so they are exactly the two available orders and one layer installs them independently. The face rows of a connected plane rotation normally generate the graph group. For instance contract a primal spanning tree and eliminate the remaining edges from the leaves of its dual tree. The one-layer filled group is therefore trivial.

Choosing the $2j$ endpoints on one side, then noncrossing pairings on the two sides, gives at most
$$
   \sum_{j=0}^s \binom{2s}{2j}\operatorname{Cat}(j)\operatorname{Cat}(s-j)
   \ \le\ 16^s .
$$
This bound counts registrations that work for at least one choice of all the local spokes.
