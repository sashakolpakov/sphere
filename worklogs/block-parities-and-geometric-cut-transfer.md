# Block parity, handle removal, and the cost of preserving the two orders

In the [two-register surface](two-recoverable-cyclic-orders-and-the-projective-plane-sphere-test.md) let $A,B$ be cyclic orders on $k$ blocks. Replace each block $i$ by the same forward run of $t_i\ge1$ stations in both orders, giving $\alpha,\beta$ on $s=\sum t_i$ stations. Assume $s$ odd. Let $J=\{i:t_i\text{ odd}\}$ and let $A_J,B_J$ be the orders induced on $J$ by skipping the other blocks. In particular $J$ has odd cardinality and is nonempty.

The two face counts and the Euler characteristic are exactly
\[
\begin{aligned}
c(\alpha\beta^{-1}) &=s-k+c(AB^{-1}),\\
c(\alpha\beta)&=c(A_JB_J),\\
\chi(\Sigma)&=c(AB^{-1})+c(A_JB_J)-k.
\end{aligned}
\]
Thus on a fixed list of coarse orders and parities, the number of orientable handles above the projective plane is $(k+1-c(AB^{-1})-c(A_JB_J))/2$.

In the negative return every noninitial station of a block is fixed by $\alpha\beta^{-1}$; on initial stations it gives $AB^{-1}$. For the positive return, trace an alternating walk, including in its state the next colour to take. At the first station of a block, advancing to the first station of the following block takes $t_i$ steps. If $t_i$ is even, the next colour stays the same and the walk continues along the order of the *other* colour to the next block. If $t_i$ is odd, it exits along the order of its entering colour and switches the next colour. Consequently the first return on odd block entries alternates exactly along $A_J,B_J$. Every walk encounters an odd block, since until then it follows the same full cyclic block order. The cycles of the alternating walk correspond bijectively to cycles of its two-letter product.

## A handle can be removed by choosing block lengths

Suppose first that $AB$ has one cycle. The coarse alternating positive walk gives one oriented circle with two block-entry states at each block $i$, one for each next colour. Run the preceding construction first with all $t_i$ odd. Making a block even interchanges the outgoing continuations at those two states. For a set $E$ made even, draw its chords between the corresponding pairs of occurrences on the circle. Write $I_E$ for the matrix over $\mathbb F_2$ with zero diagonal, and entry one for chords with alternating endpoints. Then
\[
                 c(A_JB_J)=1+\operatorname{nullity}_{\mathbb F_2} I_E .
\]
Indeed, attach untwisted bands to an oriented disk at the chord endpoints. Its boundary traces precisely the switched circuits. Each band closed by a disk chord supplies a basis element in first homology, and the intersection form of this basis is $I_E$. For a connected compact orientable surface the radical of its intersection form has dimension one less than its number of boundary components. This proves the formula directly.

For odd $k$, choosing $2j$ pairwise noninterlacing switches reduces the handle count by exactly $j$ relative to the all-odd choice. The total degree can be held fixed if length slack is available, for instance by starting with all lengths odd and at least three, increasing $j$ chosen lengths by one and decreasing the other $j$ by one. This removes handles geometrically from the surface that must be filled; a dual cut system is still needed for those remaining.

## Inflating a block without enlarging the cut system

Use a core of length one at an odd block and two at an even block. The total core size is at most $2k-1$. The inflated mixed surface is homeomorphic to this parity core, by a homeomorphism outside disjoint parameter disks where only the two primary arcs change. At an existing transverse crossing, keep the four boundary ports of its small disk. Replace the two arcs by two properly embedded arcs crossing $1+2h$ times in the same order along both. For example keep the red arc straight, and route the green arc through the successive crossings with alternating small semicircles on the two sides. The added negative mixed faces are the $2h$ intervening bigons. In each old mixed face its affected corner portions are merely prolonged, so it remains a disk.

One can verify the signed exterior data independently of the picture. The old negative mixed walk skips the new negative bigons because every internal nonfirst position is fixed by $\alpha\beta^{-1}$. At the positive turns the alternating walk crosses the entire odd replacement chain, arriving at the same outgoing colour and the same exterior arrow. Thus the four exterior mixed sectors glue back exactly as before. Applying this replacement to one crossing in each parity-core block gives all prescribed lengths. For even blocks the other crossing in the two-station core is retained.

A given collection of geometric cancelling curves may be placed in general position away from the finitely many designated crossing points before choosing the disks. Inflation then adds no intersections with any such curve and preserves all disjointness and triangular geometric intersection conditions between the curves. A linear-size chart for each disk is obtained from the two arcs, the complementary polygons, and their boundary ports. If the core and a repair already have a retained equatorial marking and total cost $O(k+W)$, this local refinement gives the inflated record at cost $O(s+W)$ in a construction that thickens the marked surface or its orientable parity double. In the latter case each parameter disk has two lifts, both modified relative to their boundaries, at the same asymptotic cost. The qualifier matters for native permutation moves restricted to a prescribed list of operations: this argument constructs the local surface chart and its product in a collar, without asserting such a restricted move sequence.

## Which block boundaries survive without marks?

Fix the cyclic start at the distinguished old station. Require $B(i)\ne A(i)$ at every block end. Then $\alpha(x)=\beta(x)$ holds exactly at the nonterminal stations of the blocks. The maximal common directed runs identify all boundaries, run lengths, and the coarse order with no auxiliary markings. With $A$ fixed, a positive constant fraction of the $(k-1)!$ choices of $B$ satisfy this. For any proper subset of $q$ prescribed forward adjacencies, contracting their paths gives $(k-q-1)!$ possible cyclic completions. Inclusion–exclusion, or the Bonferroni bounds at any fixed order followed by their limit, gives fraction $e^{-1}+o(1)$. With $k,s$ odd and $s\ge k$, allowing any odd composition of $s$ contributes the further factor
\[
                      \binom{(s+k-2)/2}{k-1}.
\]
The handles and geometric cut data of each coarse record work uniformly for all these length choices. This isolates the cost that remains: for a factorial stock of coarse orders, inflation itself need not make any existing geometric cut more expensive. A sublogarithmic-in-$k$ average cost per coarse handle for a sufficiently numerous stock remains unproved.

[Direct permutation checks](verify_block_parity_surfaces.py) test 50,363 block-order, length and parity combinations through seven coarse blocks and verify the binary interlacement formula on all 11,653 applicable cases.
