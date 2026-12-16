# One cheap chord order and a tree exchange for the other

There are factorially many distinct registered matchings for which one entire arm of the two-order certificate costs at most one extra layer. The other arm can be built on the same input by exchanging edges of two trees. Arbitrarily many exchanges may share a single paid layer when the indicated cycle test holds. Below, all lengths count actual sites remaining after the common site-tree projection.

## Completing a prescribed first order

Let $P$ and $PD$ be full cycles, with $D$ a matching. **Every prescribed order of the chords can serve as the first arm of a successful pair.** The partner can be constructed without reversing any step of the prescribed arm. Use the chord differences and the nonabelian [relative presentation](registering-one-face-chord-matchings-by-two-cyclic-layers.md).

Write $e$ for the first chord and $f$ for the earliest chord in the list crossing $e$ in the current full circle. Such an $f$ exists. Otherwise all the subsequent switches would preserve the two sets of sites of the daughters of $Pe$, in contradiction to the full final cycle. The second arm begins with $f,e$. Together, the first split on each arm kills $z_e,z_f$. The common reduced problem starts on the full circle $Pef$, deletes these two chords from the prescribed list, and has the same full endpoint as before.

To justify using this reduced problem, compare its first arm with the actual prescribed one. At a prefix after $e$ and before $f$, all other toggled chords lie within the two original daughters of $Pe$. The two sites of $f$ still lie in different cycles. Turning on $f$ concatenates two existing cycle words and changes no others. Thus the actual first-arm words imply every word needed in the reduced first arm, including its starting word. After the original position of $f$ the permutations agree. With $z_e=z_f=1$, the old prefixes $q_i$ are also valid prefixes on $Pef$, up to a common left multiplier, since $q_{ef(i)}=q_i$. The vanishing of each remaining chord difference in the reduced presentation therefore gives its vanishing in the original presentation. This proves the induction, with an empty arm as base case. In particular one is free to optimize a prescribed first arm before constructing a partner. This assertion alone gives no cost estimate for that partner.

## A factorial count with one paid midpoint

On a fixed circle $P$ with $4g$ sites, choose $g$ disjoint noncrossing chords $A$, leaving $2g$ unused sites. Write $X=PA$. It has $g+1$ cycles, since all these switches split. Let $d_v$ count unused sites on cycle $v$ of $X$. Suppose every $d_v>0$. Match the unused sites in pairs $B$, imposing just the condition that the resulting edges form a tree on the cycles of $X$. Activating all of $B$ now joins distinct cycles at every step, in any order. In particular $D=AB$ is a perfect matching with $PD$ full. Also, $A$ itself forms a tree on the same vertices, as undoing all its switches joins them back to $P$.

The number of distinct $D$ for this **fixed** $P,A$ is exactly

$$
                 (g-1)!\prod_v d_v.
$$

Indeed the abstract tree must have degrees $d_v$. Its Prüfer sequence contains $d_v-1$ copies of $v$, giving $(g-1)!/\prod_v(d_v-1)!$ choices. At each vertex its incident edges are bijected to the actual free sites in $d_v!$ ways. The completed matching determines the tree and those bijections. [Prüfer degree formula](https://cadmo.ethz.ch/education/lectures/FS13/graph_algo/solution2.pdf#page=3)

For instance, take $g$ disjoint three-site intervals with a chord on the outside sites of each. The $g$ inner cycles have one free site each and the outside cycle has $g$. This gives exactly $g!$ completions, with no division by the number of histories. A bounded-degree version uses nested chords so that the cycles of $X$ form a path under $A$. Place one free site at each terminal cycle and two at each internal cycle, by inserting sites in the corresponding gaps of the initial circle. The second tree is then a Hamiltonian path with the same prescribed ends, with $2^{g-1}(g-1)!$ possible site matchings.

Use the first order $A$ then $B$. All its words follow from the single midpoint $X$ by undoing splits on one side and doing joins on the other. These words force every $A$-difference. At each split a daughter contains one end of the new chord and every previously toggled difference has already vanished. In the presence of the protected starting word, any one midpoint cycle can be omitted. Its sister subtrees in the split history follow from their leaves, and the known parent and the sister word imply the missing daughter at each fork. This argument works after the [site-tree projection](projecting-chord-relations-along-a-spanning-tree-of-pins.md) as well.

## Paying once per compatible batch on the second arm

A mixed spanning tree $T$ consists of still-present $A$-edges and already-installed $B$-edges on the vertices of $X$. Its full circle on the original sites is $XT$, with a set of disjoint chords interpreted as their product. Start at $T=A$ and finish at $T=B$. For a forward transition to another spanning tree $T'$, add $Y=T'\setminus T\subseteq B$ and remove $T\setminus T'\subseteq A$. Both differences have the same size $k>0$. Put $M=X(T\cup Y)$. Accept the transition if

$$
                            c(M)=k+1.
$$

Starting at $XT$ this forces all $k$ insertions to split, in every order. Finishing at the full $XT'$ then forces all $k$ removals to join. Each inserted $B$-chord has a daughter containing exactly one of its ends. In the original relative coordinates its other letters come from already toggled chords, whose differences are trivial by induction, including the $A$-differences from the first arm. The daughter kills the new $B$-difference in the full group. All the split words follow from $M$ and all the following join words do too. The two arms therefore certify the matching. To construct a path, add any outstanding $B$-edge to $T$ and remove an $A$-edge on its fundamental circuit. There is an $A$-edge on that circuit because $B$ is a tree. The initial contour is full, so the one insertion splits and passes the test.

For a fixed site tree $U$ of the matching graph, let $H$ be its complement and $h=|H|=2g+1$. For a midpoint $M$, write

$$
                   w_H(M)=h-\max_{C\text{ cycle of }M}|C\cap H|.
$$

For any path of accepted batches, the exact projected whole-word cost with both endpoint layers protected is

$$
                2h+w_H(X)+\sum_{\text{second-arm batches}} w_H(M).
$$

In particular the first arm adds at most $g$ words with total length at most $h-1$. To see exactness, the lifetime graph within a batch is a split tree and a join tree connected at their $k+1$ midpoint leaves. The leaf weights are the projected cycle lengths. Each internal edge has the sum of its descendant leaf weights on its side. For any positive integer threshold, if $t\ge1$ leaves survive, the two trees still connect those leaves on each side, producing cycle rank at least $t-1$. Conversely, keeping all but the heaviest midpoint leaf as optional relators suffices by the missing-daughter argument. The threshold lower bound summed over all thresholds gives exactly their total weight. Full-circle lifetimes between successive batches are bridges, and cutting at the protected ends separates the arms. Apply the [lifetime forest formula](minimum-retained-length-from-the-cycle-lifetime-graph.md). The same argument prices the single batch on the first arm. No terminal singleton correction is needed here because both endpoint cycles are full.

For a given input and $U$ this computes the cheapest cost in the stated class by a shortest path on mixed spanning trees, graded by the number of installed $B$-edges. Assign each accepted transition the weight $w_H(M)$. Across all pairs $T,T'$, each of the $2g$ edges has only three possible membership histories, hence there are at most $3^{2g}$ candidate transitions. Minimizing also over the fewer than $2^{4g}$ site trees gives an exact search in $144^g\operatorname{poly}(g)$ time for this batch construction. The formula neither requires guessing the two chord orders nor counts different paths on one matching as distinct inputs. General successful second orders can have still smaller costs.

For the $g!$ example, obtaining second-arm weight $o(g\log g)$ on $\exp(\Omega(g\log g))$ of the actual completions would give the requested sphere bound by the [unmarked inverse](projecting-chord-relations-along-a-spanning-tree-of-pins.md). The tree inventory and the first-arm estimate are unconditional. They do not give that estimate on the second arm.

The [checker](verify_one_cheap_chord_order.py) performs signed free-group eliminations for every prescribed order on the one-face perfect matchings through eight sites. It also compares the midpoint sum with a separate lifetime-graph calculation on 533 projected exchange paths and site-tree choices, including batches of up to three exchanges.

## Counting the words when different executions have the same endpoint

Here is a second way to use the cheap first arm. Work directly on $m$ names after projection. Fix a numbered full circle $P$ and a permutation $X$ reached from it by splits only. Put $k=m-c(X)$. Starting at $P$, perform $k$ block moves. Each cuts a nonempty proper contiguous interval $L_i$ from the current circle and reinserts it into the complementary circle at any gap, allowing any cyclic rotation of the cut interval. The first transposition splits the two circles, exposing $L_i$ as a positive relator, and the second joins them. This includes leaving the order unchanged by undoing the cut.

Write $Q$ for the resulting full circle. Suppose $X$ can be joined to $Q$ by joins only. This can be tested by $|X^{-1}Q|=c(X)-1$. Suppose also that the actual group on the $m$ names with relators $W(X),W(L_1),\ldots,W(L_k)$ is trivial. Then the construction gives a sphere at

$$
                    B=2m+\sum_{i=1}^k |L_i|,\qquad N=10B.
$$

Use the block moves on one arm and the path $P\longrightarrow X\longrightarrow Q$ on the other. The resulting closed schedule has $2k+2(c(X)-1)=2(m-1)$ transpositions. Its transpositions automatically generate a transitive subgroup. Indeed, let $[i]$ be the component of $i$ under all switches and give each component any integer value $t_{[i]}$. At every snapshot $PV$ the assignment

$$
                       a_i\longmapsto t_{[i]}-t_{[P^{-1}i]}
$$

sums to zero around every cycle since $[V(i)]=[i]$. If there were two components, some edge of the full $P$-circle would cross between them. Choosing the potentials to differ there would give a nonzero homomorphism to $\mathbb Z$, contradicting triviality. This verifies the hypotheses of the [native selective realization](realizing-selected-permutation-cycles-in-the-six-word-action.md) even when $P^{-1}Q$ has several cycles.

Keep the full $P$ and $X$ layers and the cut words only. Each marked layer meets each name once; an origin on $P$ numbers all the names. The remaining relator cycles recover the **multiset of cut words in these names**, up to cyclic shifts within each word. No order of execution is assumed recoverable. If the same word occurs twice, its two occurrences contribute the same multiset entry with multiplicity two. For $M_B$ distinct word multisets at size $B$ this gives

$$
                       S_{10B}\ge \frac{M_B}{48Bm\,3^B}.
$$

Here the masks select $P$ and $X$ in a numbered native pair. The endpoint $Q$ is used only to close the schedule; it may be shared by every counted input.

For example take $X$ to consist of one singleton and $k$ bigons $(x_j,y_j)$, so $m=2k+1$. On imposing $W(X)$ the singleton dies and $y_j=x_j^{-1}$. A positive cut word containing exactly one end of pair $j$, and otherwise just complete consecutive bigons (in either orientation) and possibly the singleton, imposes $x_j=1$. If each pair serves once in this role, triviality is automatic in the full group. The unique unmatched pair identifies the row, so the other pairs it visits are recorded even without marking $Q$. Many executions giving different row assignments would therefore count separately. To obtain a superexponential bound this way, the final $Q$ must pass the join test for sufficiently many distinct assignments with logarithmic count dominating $m+\sum_i|L_i|$. Free insertion positions by themselves do not establish this.

The distinction between counting endpoints and counting rows already occurs for all $k$ at $Q=P$. Start with the bigons consecutive around $P$. At step $j$ cut either $x_j$ or $y_j$ as a singleton, then reinsert it in the same gap. This gives $2^k$ different numbered row multisets at identical cost and the very same endpoint, and $P^{-1}Q$ is the identity. This count illustrates the decoder; its rate alone is exponential.

**A short prefix can suffice.** In the bigon model perform just $t\le k$ moves, each with one end of a different pivot pair and otherwise complete consecutive bigons and possibly the singleton. A sufficient and necessary condition for finishing by moving one dart of each remaining pair is that the $t$ pivot pairs are noncrossing in their induced cyclic order at the end of the prefix. Necessity follows since the finishing moves cannot change the relative order of those $2t$ sites. For sufficiency, cut one site of an unused pair and reinsert it immediately beside its mate. No two previous pivots start crossing, and the new pivot crosses none of them. Repeat this until all the bigons are noncrossing. Now $X$ can be joined to the resulting full $Q$ in $k$ joins, by the noncrossing permutation criterion. Each singleton cut kills its remaining generator.

This gives total cost $2m+\sum_{i\le t}|L_i|+k-t$. If every prefix word has length greater than one, the prefix rows are exactly the nonsingleton optional relators, even after forgetting their chronology and the endpoint. Crossings involving an unused pair at the end of the prefix do not enter this test. The proposed target of $\exp(c\,t\log t)$ distinct constant-length records at $t\asymp k\log^*k/\log k$ is now ruled out for this one-pivot construction. The two noncrossing column permutations and a bounded marking per occurrence recover its records in $\exp(O(k+\sum_i |L_i|))$ possibilities. The earlier general counting inequality for arbitrary cut words still applies. [Decoder for complete bigon references](smoothing-complete-bigon-references-in-the-native-word-array.md)

### A prefix test for closing a sequence of moves

After $t$ moves let $R$ be the current full circle, $s=k-t$ the remaining moves, and $K=R^{-1}X$. Define the nonnegative integer $h$ by

$$
                   2h=|K|-(c(X)-1).
$$

The triangle inequality for transposition length gives nonnegativity, and permutation sign gives parity. From $R$ to either full endpoint compatible with $X$, the distance to $X$ must drop by $2h$. In the remaining $2s$ individual transpositions there must therefore be exactly $s-h$ joins of cycles of the evolving residual permutation and $s+h$ splits. A swap $w$ on the right of the current circle acts by $w$ on the left of its residual permutation.

Suppose $r$ distinct bigons of $X$ each still have their two sites consecutive in $R$, and each previous cut word contained either both sites of that bigon or neither. Then every successful completion satisfies

$$
                                r+h\le s.
$$

Orient each such bigon $(u_i,v_i)$ so that $R(u_i)=v_i=X(u_i)$. Then $K$ fixes all $u_i$. Start with the components of $K$ and add the remaining switch edges one at a time. No final component can be a nonempty set $I$ contained entirely in the $u_i$. Indeed, send each site in $I$ to $+1$, each site in $R(I)$ to $-1$, and all others to zero. This nonzero character kills $W(X)$ and the previous cut words by hypothesis. Every remaining snapshot has the form $RV$ with $V(I)=I$, hence sends $I$ bijectively to $R(I)$. On each of its cycles the two signed counts cancel. Also $W(P)$ has total zero since $P$ is full. This contradicts even finite abelianization of the selected group.

Consequently adjoining the remaining switch edges must decrease the component count by at least $r$: each of these initially isolated vertices must connect to some other initial component outside the designated set. A switch that joins two graph components also joins two cycles of the residual permutation, since each current residual preserves all current graph components. This proves $r\le s-h$. In particular, if all $s$ independent pairs left to kill have been transported as intact adjacent pairs and $h>0$, the half-built sequence cannot be closed with the allowed moves, regardless of their word lengths.
