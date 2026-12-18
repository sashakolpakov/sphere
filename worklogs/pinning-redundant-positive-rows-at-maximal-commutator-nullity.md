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
