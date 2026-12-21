# Transporting internal arrows after the first six-crossing joins

Use the [two transitive pairs](two-permutation-pairs-and-the-six-crossing-equations.md)
for $K^2=YKZ$. The banks have factor pairs
$(Y^{-1},Z)$ and $(C_0,A_0)$ with respective products $W,W_0$.
The matching $\sigma$ sends the second bank to the first,
intertwines the products and transports $C_0$ to $C=Y^{-1}K$.
The two pairs are known up to their respective names at cost
$O(n)$ bits under the hypotheses there.

Start with individual product cycles on the six cyclic entries
$$
                  i,\ Ci,\ Ki,\ CKi,\ CZi,\ Zi .
$$
Form blocks by the two disjoint adjacent cancellations of (3)
in that note. **Repeat** using block equality in place of cycle
equality. Simultaneously join all the indicated pairs at each
round, then take connected components. Let $q_2$ be the number
of blocks after the second round. For a family with $q_2\le q$,
the number of roots for fixed coefficients is at most
$$
                           \exp(O(n))\,q!.
$$
We allow unbounded cycle and first-round component sizes.

## Short walks in one bank

Write $S,T$ for a bank's two factors, $W'=ST$ for its product.
Use the permutations $S,W'$ as generators. They suffice since
$T=S^{-1}W'$. As a further partial generator take the transported
first factor of the other bank on arrows internal to individual
product cycles. Use inverses as well. This includes internal
arrows of the transported second factor by the same formula.
These partial generators were recorded in the first round.
For a fixed integer $R$, the following data on any set of $m$
starting sites have only $\exp(O_R(m))$ types up to renaming:

* The sites and any bounded marks on them.
* For every word of length at most $R$, the partial map obtained
  by following it, retaining just arrows with both ends in the set.
  Intermediate names need not be in the set.

To see this take the whole radius-$R$ neighbourhood, of size
$O_R(m)$ by the degree bound. Keep the induced arrows with
retention flags. The two permutations $S,W'$ restricted by
skipping outside names still have equality in the permutation
cycle inequality on each orbit, in the convention using
$S^{-1},W'$, whose product was $T$. Their types therefore cost
linear space by the connected two-permutation count applied to
each orbit. Supply the mark of the original set as well.
On each skipped $W'$ cycle the retained extra partial generator
is still a subset of arrows of a noncrossing permutation in its
cyclic order. Indeed restricting a noncrossing partition to a
subset preserves this property, and any originally consecutive
retained arrow remains consecutive within its part. This costs
linear space by the opening and closing marks of the first round.
Thus the whole marked neighbourhood suffices.

Here are details on the equality under skipping. For permutations
$P,Q$ the incidence graph has vertices the $P,Q$ cycles and
one edge per name. Its third cycle count is $c(PQ)$.
Deleting a name at a singleton end removes the vertex and
keeps the product cycle count, except when the entire component
disappears. Otherwise removing an edge either splits one product
cycle or joins two, by exchanging the two continuations in the
alternating traversal. At a bridge only a split is possible.
The two directions of a bridge are in one traversal since a
closed walk crossing the cut must return. At a nonbridge a split
would violate the cycle inequality on the unchanged component.
Thus in each case the equality with $2$ per component persists.


## Naming the two copies together

Record a spanning forest of the first-round joins in the following
form. Each joining equation leaves two crossings. Between them
on either side is a bounded word of the preceding alphabet.
Indeed each cancelled pair uses just one transported internal
step, and ordinary intervening steps are factor arrows. Thus
the join supplies a pair of corresponding links, one per bank.
Their endpoints correspond **as sites**, since each of the two
remaining crossings is an actual $\sigma$ arrow or its inverse.

In each bank mark those links by the word at the initial site.
Mark the reverse readings too. Add labels from a fixed palette
so that a link and its counterpart have the same local port
at each corresponding site and distinct incident links have
distinct ports. This is possible since only boundedly many
words are allowed and duplicate links between the same cycles
are unnecessary. These marks cost $O(n)$ in the named banks.
Include also the directed product arrows. On the sites in one
first-round block this marked graph is connected. It has at
most one neighbour for each step label, and the actual matching
takes it to the corresponding graph preserving labels. Mark one
pair of corresponding root sites per block by a bit on each
side. Hence a deterministic traversal gives the same local names
in both copies, even though the global pairing of blocks has
not been sent.

At each block of the first bank give an anonymous copy of the
second bank's diagram on its counterpart, using the short-walk
bound with a fixed radius large enough to include the link
words. Include the link and root marks. This costs $O(m)$
bits on $m$ sites. In particular the opposite copy's own
factor arrows with both ends in the block are present.
Traverse from the marked root to place these arrows in the
local names here. Do the same in reverse. This describes
all the internal transports in $O(n)$ bits without paying
for a permutation of the first-round components.

## Using the second round

The first-round components and their local names are known on
both shores from the marked links. A pair of adjacent crossings
belonging to the same first-round block can now be replaced by
the transported internal step, regardless of whether the individual
product cycles agree. After two such disjoint replacements there
are once again two crossings. If one block is matched, a bounded
path from a marked site identifies the other block. One matched
site determines that entire block by the common local names.

Choose a spanning forest on the first-round blocks using these
second-round equations. Record the instructions at a site of
each target block and one seed block pair per component, as in
the first round. This costs at most $\exp(O(n))q!$ possibilities.
It is also possible to charge only the factorials of the numbers
of seeds of each particular marked block type.

This argument uses the short-walk bound for the individual-cycle
transports. Applying it to a further round would require a bound
for restrictions of the new block transports, which may join
different product cycles.

As a check that the second closure is stronger, take image lists
on names starting at zero,
\[
 Y=(5,3,1,2,0,4),\qquad Z=(0,2,1,4,5,3),\qquad K=(1,3,4,0,2,5).
\]
The native matrix is invertible modulo two. The three product
cycles are $(0\,4),(1\,3\,5),(2)$. The first round joins the
two nonsingletons, and the second adds the singleton.

[Local names and second-round replay](verify_second_crossing_joins.py)
