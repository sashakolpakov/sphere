# Retaining only the coset sets of independent alternating circuits

Take the [matching reduction](eliminating-both-fibre-permutations-by-two-schreier-forests.md) of the four fibre permutations on the odd $m$-site path in the flag mother. Write $2g=m-c(BYXA)$. From a passing pair $X,Y$ keep any $g$ alternating circuits of $B,X$ and $g$ of $A,Y$ on which the [signed overlap matrix](signed-intersections-of-alternating-coset-cycles.md) has odd determinant. Such a choice always exists. Take each circuit's **set of sites**. Forget the order around every circuit and all data on both remaining complements, including their component partitions.

**Theorem.** Every such pair of partial partitions has at most $C^m$ passing completions, including all choices of the original permutations $P,Q$. The result even holds assuming only zero binary first homology.

Each retained set is a union of prescribed ordinary pairs of $B$ or of $A$ respectively. For the theorem one may even mix several of these sets in a common mask, recording only the union on its bank. If mask $i$ comprises $d_i$ ordinary pairs and covers $b_i$ selected circuits, the number of completions at this profile is at most
$$
                     C^m \prod_i (2d_i)^{2b_i}.                 \tag{1}
$$
In particular the bound is exponential if the sum of $b_i\log(2d_i)$ is $O(m)$. For the stated partial partitions $b_i=1$ and $\sum_i d_i\le m-1$. There is no bound on the sizes of the selected circuits, their internal orders, or the amount of omitted data.

## Adding chords at known slots

On a fixed circle suppose an old matching has been specified. Consider a disjoint set of $2d$ slots to receive $d>0$ new chords with both ends in this set. Let $\Delta$ be the increase in binary rank of the interlacement matrix after adjoining them. For any old matching the number of extensions with this increase is at most
$$
                          C^d (2d)^\Delta .                    \tag{2}
$$

Choose an invertible principal submatrix of the old matrix of order equal to its rank, deterministically. This is possible by pivoting on two coordinates with mutual entry one and continuing on the alternating Schur complement. Retain these old chords alone. Switch the circular continuations at the two ends of every retained chord. There is just one circle after these switches, since for $a$ switches with interlacement rank $r$ the number of circles is $1+a-r$ by the [gap-jump proof](signed-intersections-of-alternating-coset-cycles.md). The new slots therefore have a single known cyclic order. In it, the rank of the added matching is exactly the increase in rank over the retained old submatrix, by comparing the same circle count before and after the $d$ additional switches. This is at most $\Delta$, since deleting the other old chords did not change the starting rank.

On a single known order of $2d$ slots the number of chord matchings of rank $l$ is at most $C^d(2d)^l$. Indeed let $L$ advance the circle and $J$ pair the slots. Use $LJ$ as the star rotation and $J$ as dart reversal. The graph is connected since $L$ is full. There are $1+d-l$ vertices, leaving $l$ edges outside a spanning tree.

Encode the ordered tree and counts of extra ends in its corners at $C^d$ cost, using one corner for an isolated vertex. Pair those $2l$ ends in at most $(2d)^l$ ways. One distinguished dart recovers all names via $L=(LJ)J$. Summing over $0\le l\le\Delta$ gives (2).

## A simultaneous budget for all large masks

Use the interlacement circle with slots $X_j,Y_j$ in $AB$ order, recording the two fixed sites in advance. Order all masks together by nondecreasing $d_i$ with deterministic ties. At step $i$ add the matching on its slots, and write $\Delta_i$ for the rank increase.

At every stage let $b$ be the number of selected circuits still missing. The matrix of signed interlacements between the sums of the already present selected circuits is obtained by deleting $b$ rows and the corresponding columns from an invertible alternating matrix of order $2g$. Indeed the original matrix on those $2g$ sums has zero diagonal blocks and the chosen odd minor as cross block. Its remaining rank is at least $2g-2b$. The actual partial chord matrix has at least this rank since it contains all the chords in the surviving sums. Its rank never exceeds the complete rank $2g$. This reasoning requires no knowledge of the missing orders or of the subdivisions inside a mask.

Thus once all masks are in, the remaining slots must be filled at zero rank increase. Formula (2) bounds every such completion together by $C^m$ even if we forget the bank condition on those slots. Moreover for each suffix,
$$
                       \sum_{i\ge j}\Delta_i\le 2\sum_{i\ge j}b_i.
$$
Multiplying these inequalities by the successive nonnegative differences of $\log(2d_i)$, starting at zero, gives
$$
            \sum_i\Delta_i\log(2d_i)
                 \le 2\sum_i b_i\log(2d_i).
$$

The number of possible lists of rank increases is at most exponential by weak compositions of $2g$. Multiplying (2) over all steps and allowing the original tree weights proves (1).

## An equivalent target for this action

Let $M_m$ count pairs of partial partitions obtained by retaining just the independent circuit sets as in the theorem, taking the union of the possibilities over all successful inputs. An input contributes at least one such pair and at most $2^{m-1}$ by circuit selection. Consequently
$$
                   2^{-(m-1)} M_m\le H_m\le C^m M_m.
$$
A superexponential lower bound in this family is equivalent to unbounded $\log M_m/m$. No particular cyclic ordering or successful completion is required in a record, but at least one such completion must exist.

[Checks of the single-circle switch, the suffix budget and the omitted matching](verify_independent_circuit_masks.py)
