# Staggered markers between two protected clocks

Consider a closed walk of exactly \(2(m-1)\) transpositions on permutations of \(m\) names. Each snapshot supplies its positive cyclic words. The [six-word transfer](realizing-selected-permutation-cycles-in-the-six-word-action.md) realizes selected words when the switches generate a transitive subgroup.

## A marker triangle through each neutral name

Take \(h\) neutral names \(f_i\), \(h\) old marked names \(w_i\) and \(h\) new marked names \(z_i\). At snapshot \(B\) the clock sends \(f_i\mapsto w_i\mapsto f_{\nu i}\) and fixes every \(z_i\). At snapshot \(T\) it sends \(f_i\mapsto z_i\mapsto f_{\kappa i}\) and fixes every \(w_i\). Both \(\nu,\kappa\) are full cycles. These indices name each marked site by its neutral predecessor on its own clock.

Suppose a third snapshot \(M\) has disjoint three-cycles containing one name of each kind at \(h-d\) specified neutrals. Denote their other two names by \(w_{L(i)},z_{R(i)}\). Up to simultaneous renaming there are at most \(C^h h^{O(d)}\) triples of snapshots of this form, including the partial correspondence, its orientations and the remaining cycles. Thus \(d=O(h/\log(2+h))\) gives exponential inventory on these three snapshots.

Complete the specified cycles arbitrarily to \(h\) triangles, giving \(M_*\) and permutations \(L,R\). This changes at most \(3d\) sites, so the transposition distance \(|M_*^{-1}M|\) is at most \(3d\). Erasing all \(z\)'s from \(M_*\) leaves the dimers \((f_i,w_{L(i)})\). Putting each \(z\) back in either orientation increases the distance from \(B\) by one since \(B\) fixes it. On old names the difference permutations are \(L\) on the neutral sites and \(\nu^{-1}L^{-1}\) on the old marked sites. Applying the same calculation at \(T\) gives
\[
 |B^{-1}M_*|=h+|L|+|\nu^{-1}L^{-1}|,\qquad
 |T^{-1}M_*|=h+|R|+|\kappa^{-1}R^{-1}|.
\]
The difference \(B^{-1}T\) sends \(f_i\) to \(z_i\), then to \(w_{\nu^{-1}\kappa i}\), then to \(f_{\nu^{-1}\kappa i}\). Thus \(|B^{-1}T|=2h+|\nu^{-1}\kappa|\). The three pairwise distances around the original snapshots total at most \(6h-2\). Writing
\[
  2g_L=|L|+|\nu^{-1}L^{-1}|-(h-1),\qquad
  2g_R=|R|+|\kappa^{-1}R^{-1}|-(h-1)
\]
gives \(|\nu^{-1}\kappa|+2g_L+2g_R\le 6d\).

Fix the numerical order \(\nu\). At most \(6d\) transpositions specify \(\kappa\) with \(h^{O(d)}\) possibilities. The pair \(L^{-1},L\nu\) has product \(\nu\), hence defines a connected bipartite rotation system with one face, \(h\) edges and \(h+1-2g_L\) vertices. A spanning tree has \(2g_L\) omitted edges. Record the rooted plane tree and restore the omitted edges by their two endpoint sectors in one chosen restoration order. This takes at most \(O(h)^2\) choices per restored edge and \(O(h)\) for the rooted face alignment. The named \(L\) is recovered using the fixed face permutation. Thus there are at most \(C^h h^{O(g_L)}\) possibilities, and similarly for \(R\) in the \(\kappa\)-order. Choosing the missing triangles and restoring all unused cycles costs at most \(2^{O(h)}(3d)!\). For \(d=0\), \(\kappa=\nu\) and each of \(L,R\) belongs to a Catalan geodesic interval. Triangle orientations add at most \(2^h\).

## One singleton interval at every eligible projection

Let \(F\ne\varnothing\) be retained. Suppose each name outside \(F\) is a singleton at some snapshot and shares a cycle with a name of \(F\) at some snapshot. Assume the first-return permutations on \(F\) jointly act transitively. Suppose the positive cycle words selected from the schedule have trivial group. At every \(H\supseteq F\) take first returns on \(H\) and suppress repeated consecutive states. The projected walk has **exactly \(2(|H|-1)\) transpositions**. Every \(a\in H\setminus F\) is a singleton for one interval of times on the time circle, at every such projection containing it.

The positive cycle presentation on \(H\) is still trivial since it is the quotient setting all other names equal to one. We may include every snapshot word. The union of its permutations acts transitively: the sites of \(F\) are still linked, and every extra site meets \(F\). Let \(P\) be the initial snapshot and write the others as \(PV_t\). If the switches have several orbits, assign a potential \(q_i\) constant on each orbit. Sending the letter at \(i\) to \(q_{P^{-1}i}^{-1}q_i\) satisfies all relators by telescoping since \(q_{V_ti}=q_i\). Some \(P\)-edge runs between different switch orbits by transitivity of the snapshots, so distinct potentials on those orbits give a nontrivial assignment. This contradiction proves transitivity of the switches. A transitive closed factorization into transpositions has at least \(2(|H|-1)\) steps. Starting at the identity, each of the at least \(|H|-1\) merges of previously separate orbits decreases the cycle count, and the final cycle count equals the initial one.

Deleting one name gives a transposition or no change at each step. When that name switches between fixed and nonfixed the step becomes invisible since one name was spliced at or removed from a single arrow. Both changes must occur by the hypotheses with \(F\). Hence each deletion spends at least two steps. The original length and the lower bound on \(F\) force every possible deletion order to spend exactly two per name. Two separated singleton episodes would spend at least four.

## A single staggered bigon

Keep two marker names \(w,z\notin F\) and take first returns on \(F\cup\{w,z\}\). Suppose \(B\) has \(w\) on a cycle with \(F\), and \(T\) has \(z\) on a cycle with \(F\). There cannot be an intervening isolated bigon \((w,z)\) at \(M\) with a \(z\) singleton between \(B\) and \(M\) and a \(w\) singleton between \(M\) and \(T\), in that time order. Such a bigon would have allowed the [singleton erasure](projecting-chord-relations-along-a-spanning-tree-of-pins.md#local-version-at-a-singleton-relator) to reach the complementary time arc for both markers.

Let \(E\) be the set of times of the pure bigon, and \(I_z,I_w\) the respective singleton times before deleting either marker. By the interval result \(I_z\cup E\) is one interval avoiding \(T\) (erase \(w\)), and \(I_w\cup E\) is one interval avoiding \(B\) (erase \(z\)). From the preceding \(z\) singleton up to \(M\) the former interval contains the entire segment. Hence the entry to the consecutive episode of \(E\) containing \(M\) comes from a \(z\) singleton. Creating an isolated \((w,z)\) by one transposition from a \(z\) singleton requires that \(w\) was fixed as well. Likewise the exit from this episode towards the later \(w\) singleton leaves both names fixed. These joint singleton times lie on opposite sides of \(M\) and of \(B\), at neither of which \(w\) is fixed. This contradicts connectedness of \(I_w\).
