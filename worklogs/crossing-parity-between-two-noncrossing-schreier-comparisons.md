# An exact cross-pairing test on two noncrossing comparisons

In the [four positive systems](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md), restrict the free permutation to a partial matching $J$ on a full clock $T$. The $J$-rows identify opposite names as inverses and kill names at fixed sites. The other three cycle systems then read $TJ$, $SJ$, $RJ$ with these signed names, after a common renaming if products were written in the opposite order. Take $S,R$ noncrossing in the $T$-order, with cycles oriented forward. An inverse orientation of a comparison gives the same normal closure: reverse its walks and change their origins along the neutral comparison edges.

Let $m$ be the number of transpositions and $H$ their binary interlacement matrix in the $T$-order. Put $2g=\operatorname{rank}H$. The test for zero first homology over $\mathbb F_2$ uses a matrix fixed before choosing $J$:

1. Replace each position in the $T$-circle by the four consecutive sites $O_1,O_2,I_2,I_1$. Draw an $S$-chord from $I_1(i)$ to $O_1(Si)$ and an $R$-chord from $I_2(j)$ to $O_2(Rj)$. Set $K_{ij}=1$ if these two chords alternate, and zero otherwise.
2. Let $E_S$ have one row per $SJ$-cycle, putting column $i$ in the row containing $Si$. Define $E_R$ using $RJ$. Then the four-system group has zero binary first homology exactly when
$$
             \operatorname{rank}_{2}(E_S K E_R^{\mathsf T})=g.
$$

For the proof, let $V_U$ be the matrix whose rows count modulo two the uses of each pair of $J$ by a cycle of $UJ$, for $U=T,S,R$. The $T$ rows span $\ker H$. Indeed the row space is the set of pair-jump vectors of labels constant on $TJ$-cycles. For a prescribed jump vector, integrate jumps around the full $T$-circle. The labels on the incoming arc at each pair end and outgoing arc at its mate agree exactly when the sum of the jumps strictly between the ends is zero. This sum is that row of $H$ applied to the jump vector. The integral closes since each jump occurs twice. Fixed sites have zero jump. Thus the quotient by the $T$ rows has dimension $2g$ and inherits the nonsingular alternating pairing induced by $H$. [Single-clock jump calculation](two-numerical-orders-for-the-directed-copies-of-an-involution.md)

Within each layer, join $O_l(d)$ to $I_l(Jd)$ for every $d$. These doubled $J$-chords and the comparison chords alternate around circuits. Each circuit is exactly one $UJ$-cycle. Copies of the same original $J$-chord do not cross: the orders of all four endpoints at its two ends are paired in reverse. Distinct original pairs cross precisely when their original endpoints alternate in $T$. Fixed sites have no crossing contribution with another original position.

For disjoint endpoint sets, the parity of the total crossings between one matching of each set is independent of the two matchings. Against a single chord it counts the endpoints of the other set in its open interval modulo two; apply this in both directions. In two distinct circuits of one layer, replace the $J$-chords by the comparison chords on their same endpoint sets. Those chords do not cross, by the noncrossing condition and the order $O_l,I_l$ within the layer. Hence the row space of $V_U$ is isotropic for $H$, for $U=S,R$. For a circuit from each of the different layers the replacement gives precisely
$$
                V_S H V_R^{\mathsf T}=E_S K E_R^{\mathsf T}.
$$
Each image in the nonsingular $2g$-space is isotropic and has dimension at most $g$. Their sum is the whole space exactly when their mutual pairing has rank $g$. This proves the test.

In particular one geodesic comparison in addition to $T$ leaves binary rank at least $g$. With just that one comparison the group is trivial precisely when $J$ itself is noncrossing: in that case the $TJ$ incidence is a tree of cycle rows, and removing its leaves kills all paired names. With two comparisons one necessarily has $g\le\operatorname{rank}_2 K$. Uniformly for fixed $S,R$, the number of successful matchings is therefore at most $\exp(O(n))n^{2\operatorname{rank}_2 K}$. Indeed the exceptional-pair forest encoding for $T,J$ has exactly $2g=m+1-c(TJ)$ exceptional pairs. This is exponential when $\operatorname{rank}_2 K=O(n/\log n)$, even after summing over the at most $4^{2n}$ possible comparison pairs. Large rank of the grouped matrix proves exactly the stated binary test. Normal generation still needs a nonabelian argument. [Exceptional-pair encoding](the-flow-quotient-of-permutation-square-root-registrations.md)

## Removing the involution restriction on the original free permutation

This also tests binary homology of the unrestricted four-positive presentation. Let $T$ now be a full clock on $h$ positions, let $P$ be **arbitrary**, and take the four positive systems for $P,TP,SP,RP$. Here $S,R$ are independent geodesic permutations oriented forward relative to $T$. Place the $2h$ sites $e_i,o_i$ alternately in the $T$ order, with doubled clock $U=(e_i,o_i,e_{Ti},\ldots)$. Take $J(e_i)=o_{Pi}$, with its inverse on the other shore. The $UJ$ returns on the even shore read $TP$. On the odd shore they read $P^{-1}$, using inverse names, and thus impose the $P$ words. The first pair contributes
$$
                        2g=h+1-c(P)-c(TP)
$$
to the binary dimension.

For the third comparison take the involution $L_S$ joining $o_j$ to $e_{Sj}$. This is a noncrossing matching of the doubled clock: the cycle count of $U^{-1}L_S$ is $c(S)+c(T^{-1}S)=h+1$. Equivalently its chords bound disjoint or nested intervals. The $L_SJ$ walks on even sites read precisely $SP$. The odd-site walks are reversals of the same rows. Use $L_R$ for the fourth comparison. This is a change of presentation for every $P$. [Original four-positive transfer](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#a-direct-four-side-table)

One can discard the duplicate odd-shore rows when forming the mutual pairing. In the doubled-clock construction of $K$ use only the $h$ neutral arcs leaving the sites $o_j$ in each layer. Write the resulting $h$-by-$h$ matrix as $K^+$. Thus its $(i,j)$ entry tests alternation of the arcs $I_1(o_i)O_1(e_{Si})$ and $I_2(o_j)O_2(e_{Rj})$ with the tie order specified above. In $E_S^+$ put column $i$ in the $SP$-cycle containing $Si$; in $E_R^+$ put column $j$ in the $RP$-cycle containing $Rj$. The unrestricted four-positive group has zero first homology over $\mathbb F_2$ precisely when
$$
   2\operatorname{rank}_2(E_S^+ K^+ (E_R^+)^{\mathsf T})
                         =h+1-c(P)-c(TP).
$$
This immediately bounds the number of successful free permutations at fixed $S,R$ by $\exp(O(h))h^{2\operatorname{rank} K^+}$. The map from $P$ to the doubled matching is injective, and the forest encoding costs $2g$ exceptional pairs. The full mother-group problem allows comparison pairs whose crossing rank grows linearly.

[Direct binary checks](verify_crossing_comparison_pairing.py)

## The raw crossing rank is a subgroup orbit count

Write $o(X,Y)$ for the number of orbits of $\langle X,Y\rangle$. Put $U_R=T^{-1}R$, $U_S=T^{-1}S$. Then
$$
 \operatorname{rank}_2 K^+
   =c(U_R)-o(U_R,U_S)=c(S)-o(S,R).
$$
In particular, applying the same bound with the layers exchanged gives the necessary condition
$$
 g\le \min(c(S),c(R))-o(S,R)
$$
for *every* free permutation $P$ with trivial filled stabilizer.

For the first equality, split the disk along the noncrossing $R$-chords. The dual graph of the regions is a tree with one edge per chord. Each row of $K^+$ records the edges on the path traversed by its $S$-chord. The boundary map on the tree is injective, so the rank equals the rank of the vectors pairing the two endpoint regions of every $S$-chord. By the tie order, the starting region at $o_i$ is the one facing the gap just after $o_i$. The region at $e_{Si}$ faces the gap just before that site, namely the gap after $o_{T^{-1}Si}$. Regions reached from these gaps are exactly the cycles of $U_R$: the same side of the chord from $o_i$ to $e_{Ri}$ joins the gap after $o_i$ to the one after $o_{T^{-1}Ri}$, and walking the region gives all its gaps. Thus the boundary vectors are the edge columns joining the $U_R$-class of $i$ to that of $U_Si$. The component count is $o(U_R,U_S)$. For the transpose, split along the $S$-chords. The opposite tie order puts the endpoints of the $R$-chords in the gaps after $e_i$ and after $e_{Ri}$. Their region classes are the cycles of $S$, giving the second expression.

Equivalently, write $|Z|=h-c(Z)$ for transposition length. Every successful $P$ obeys
$$
 |P|+|TP|-|T|\ \le\ |S^{-1}R|-\big|\,|S|-|R|\,\big|.
$$
The incidence graph on the $S$-cycles and $R$-cycles has $h$ edges and $o(S,R)$ components. Give its two shores rotations $S$ and $R^{-1}$. This is a planar rotation: draw the noncrossing blocks on opposite sides of their common circle, with the $i$th edge meeting it at position $i$. Its face cycles are those of $SR^{-1}$, hence $c(S)+c(R)+c(SR^{-1})=h+2o(S,R)$. The right side is consequently $2(\min(c(S),c(R))-o(S,R))$. The left side is exactly $2g$.

Comparable $S,R$ in the transposition order therefore force $g=0$. In that case the endpoint rows for $P,TP$ already generate the trivial group by the tree of cycle rows of the doubled matching. More generally, summing over *all* comparison pairs with $|S^{-1}R|-\big|\,|S|-|R|\,\big|\le D$ gives at most $\exp(O(h))h^D$ successful four-positive inputs. An unbounded logarithmic rate needs comparison pairs whose distance exceeds their difference of lengths by $\omega(h/\log h)$ along a subsequence.
