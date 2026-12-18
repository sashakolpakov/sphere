# Pinning redundant positive rows at maximal commutator nullity

For a connected [positive pair of the flag mother](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md), let $t,v$ each have $q$ cycles on $m$ sites. Treat the $v$-cycles as letters and the cyclic $t$-words as relators. Write $K=t^{-1}vtv^{-1}$. Suppose the following hold for $z$ distinct rows.

* Deleting these rows simultaneously leaves the presented group unchanged via the identity on all generators.
* A selected letter occurrence in each deleted row gives $z$ elements normally generating this group.
* The commutator has $c(K)=m+2-2q+2z$ cycles.

Double each selected occurrence in place, consecutively in its row and in its letter cycle. The resulting positive pair gives a sphere on $30(m+z)$ tetrahedra. In particular this repair allows the preexisting group to have positive rank growing linearly with the number of sites.

Keep all unmarked relators. In their quotient each marked old relator is already trivial. Replacing one occurrence $x$ in $p x r$ by $x^2$ changes the corresponding element from $1$ to $p x p^{-1}$. Imposing the new relators therefore kills precisely the normal closure of the selected letters. This proves triviality of the final full group.

For a single operation at site $a$ use the new site $n$, initially fixed by both permutations, and set $\sigma=(a\,n)$. The new permutations are $t\sigma,v\sigma$ and their commutator is
$$
 K'=\sigma\, (t^{-1}v)\sigma(t^{-1}v)^{-1} K
    =(a\,n)(t^{-1}v a\,\,n)K.
$$
Here $K$ fixes $n$. If the two old sites belong to the same $K$-cycle, $c(K')=c(K)+1$, including when they coincide. If the old sites belong to different cycles, $c(K')=c(K)-1$. The old joint orbit remains connected since skipping $n$ in either permutation restores the old arrow, and the new site belongs to that orbit. Neither number of row or letter cycles changes. Thus $m+2-2q-c(K)$ increases by zero or two each time. It starts at $-2z$ and must finish nonnegative by the incidence-rank inequality for the trivial final group. All $z$ operations therefore increase it by two and the final pair passes the exact commutator criterion.

Conversely marking the new sites in the final pair recovers the old one by deleting them from both permutations. The selected old site is their common immediate predecessor, since at most one site per old row is chosen. At a given $m,z$ this recovery loses at most $\binom{m+z}{z}$, followed by at most 48 for the unmarked flag construction.

## A cyclic family where the cost is exactly one pin

Take $2k$ letters $X_i,Y_i$, indexed cyclically, and the $2k$ positive rows $X_iY_i$, $X_{i+1}Y_i$. Order the two occurrences of each letter cyclically. Both rotations are products of transpositions, and their incidence graph is one circuit. The two alternating orders of traversing it give two cycles of $tv$, each of length $2k$. As $t^{-1}vtv^{-1}=(tv)^2$, its cycle count is four. Here $m=4k$, $q=2k$ and the group is free cyclic. Deleting one row leaves an alternating path of equations and gives the same group. Doubling one occurrence there kills the free generator. Thus the pin lemma applies with $z=1$ for every $k$.

For a factorial construction one can instead seek connected nonisomorphic initial pairs at the stated extremal commutator count with many independent redundant cyclic rows. The proof needs normal generation only on the selected natural actions. It does not require the corresponding groups on the regular representations to vanish.

## A simultaneous spanning-tree test for a free input group

Suppose the group is known to be free of rank $z$ and the same extremal equality $c(K)=m+2-2q+2z$ holds. There is then a purely graphic sufficient condition for all the pin hypotheses. Form the two graphs below.

* Form the turn graph with outgoing and incoming copies of all letters, drawing an edge from the outgoing copy of the letter at $i$ to the incoming copy of the letter at $ti$. On its components make a graph $D_v$, with an edge for each letter joining the components of its two copies.
* Interchange $t$ and $v$ in this definition, obtaining $D_t$ with an edge for each row.

Both component graphs are connected, since identifying all copies with their mates gives the connected incidence system of the original permutations. Both have exactly $z+1$ vertices. Indeed the two rotations of the first turn graph are $v$ and $t^{-1}v^{-1}t$ on edge names, with product having $c(K)$ cycles. With $a$ components its total genus by the permutation Euler formula is $(2a-2q+m-c(K))/2=a-z-1$. Thus $a\ge z+1$. On the other hand, independent potentials on its components give letter values by outgoing and incoming component differences. The differences telescope along every $t$-word. The only constant ambiguity is global by connectedness of $D_v$. Hence $a-1$ is at most the nullity $z$ of the abelian relation matrix. The transpose gives the same result for the second turn graph. In particular both total genera vanish.

A spanning tree in $D_v$ gives a normally generating set of letters. To see this nonabelianly, assign potential $y_H$ to component $H$, setting one root to one and choosing the others as a free basis. Map each letter to $y_{H_{\rm in}}^{-1}y_{H_{\rm out}}$. Consecutive letters in a row have matching components, so these are group values. Tree edges already generate the free group on the nonroot potentials by following tree paths. This surjection between free groups of the same finite rank is an isomorphism, since finitely generated free groups are Hopfian. Consequently the original tree letters generate the input group.

A forest in $D_t$ gives redundant relators. To prove this take one forward and one inverse polygon for each cyclic row word. Pair the side $i$ on the forward shore with the side $vi$ on the inverse shore, which carries the same letter in reverse. The polygon adjacency graph has vertices the two copies of the rows and, for each site $i$, an edge from the row of $i$ to the inverse copy of the row of $vi$. This is exactly the turn graph used to define $D_t$. There are $2q$ polygons, $m$ pairs of sides, and $c(K)$ corner classes by following the two row rotations after the pairing. Each component separately has Euler characteristic two by the preceding equality. In each component the cyclic word of any polygon follows from the others: concatenate along a dual spanning tree, then the remaining paired sides trace a connected graph on all corner classes. Since the Euler characteristic is two, this graph is a tree and the resulting word freely cancels. A leaf of any forest of omitted rows has exactly one still missing polygon in its component, so its relator can be restored. Leaf removal proves the assertion for the entire forest.

It suffices, therefore, to find $z$ sites whose letter edges form a spanning tree of $D_v$ and whose row edges form a spanning tree of $D_t$. This is ordinary graphic matroid intersection on the set of sites, with parallel copies for repeated occurrences of a row or letter. These sites meet both original pin hypotheses. This criterion accommodates cyclic presentations whose redundant rows are consequences only after a sequence of nonabelian eliminations.
