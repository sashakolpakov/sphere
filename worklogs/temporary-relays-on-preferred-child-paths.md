# Temporary relays on preferred child paths

Use the [insertion and deletion test for the six-return mother](inserting-and-deleting-free-factors-in-the-six-return-mother.md).
Fix an ordered full binary tree with $h$ leaves. Take **any** word of
$k$ visits to these leaves, including repeats. Write $s$ for the sum
over internal nodes of the number of changes of child in the subsequence
of visits below that node.

## Dormant periods

At each leaf $i$ place one payload for each visit in order, followed
by a protected dummy. Give every nonempty suffix its own independent
letter $X_{i,j}$, with value one for the empty suffix. The payload
at $j$ is the factor $X_{i,j}X_{i,j+1}^{-1}$. The cursor at a leaf
is before the remaining stack.

Initially make every nonroot subtree dormant, children before parent.
An unvisited internal node has its cursor between its two dormant
children. After a visit its cursor is the cursor of its most recently
visited child, called preferred. While the node is open its preferred
child is open, with the other child dormant. Freezing a node suspends
its entire state until reopening.

For each visit descend from the root. On first use of a node open
the indicated child. On a change of child first freeze the old child
at the current cursor and then open the new child at its stored cursor.
On an unchanged choice simply descend. Delete the first remaining
payload at the indicated leaf. This specifies the order even when
several preferences change in a single visit.

There are $2h-2+s$ dormant periods, including the initial periods
and periods still in effect after all visits. At each freeze $e$,
including initialization, form the products $L_e,R_e$ inside the
subtree strictly to the left and right of its cursor.

* For a visited subtree, $L_e$ lists the dormant left siblings down
  the preferred path in top-down order. $R_e$ starts with the current
  suffix at the leaf, then lists the dormant right siblings bottom-up.
  Each sibling contributes the value of its current dormant period.
* Initially an internal node uses the two child values as $L_e,R_e$.
  A leaf always uses one and its current suffix.

Choose any subset of periods as fresh. In a fresh period insert
$$
               L_e^{-1}Z_eR_e^{-1}
$$
at the cursor with a new independent letter $Z_e$. The subtree now
has value $Z_e$. Delete this factor on reopening. In every other
period insert nothing and use $L_eR_e$ as the value. Even a leaf with
no actual visits may have a fresh period.

## Price and recovery

In any common free basis for the $X$ and the fresh $Z$ put
$$
 B=h+\sum |X|+\sum_{e\text{ fresh}}|Z_e|
                  +\sum_{e\text{ all}} (|L_e|+|R_e|).
$$
For an absolute $C$ the number of distinct words admitting price at
most $b$ satisfies
$$
             \#\{\text{words}\}\le C^b\sum_{1\le j\le Cb} S_{4j}.
$$
The same bound permits omitting any subset of the dummies, with
empty stacks still allowed fresh periods.

Indeed, first insert all initial payloads left to right, then
initialize the dormant periods, perform the visits and finally
delete all survivors left to right. The payloads are a basis of the
suffix group by telescoping. Each fresh factor adjoins one new letter
multiplied on both sides by earlier words, so the entire factor list
is a basis. Its total length $F$ is at most $2B$.

To check cursor motion use the gap immediately before an inserted
factor and the merged gap after deletion. Distances between gaps in
an unchanged list are the reduced lengths of the intervening products
and satisfy the triangle inequality. Traverse the initial payloads
once to insert them, then return to the beginning. Initialize by a
left-to-right recursive traversal. For each child completed from
its left end to its right end the parent need only return from the
end of its right child to the middle, install its optional factor,
then go back to the right end. This costs at most twice the initial
$|R_e|$ plus the new factor length. At a leaf use the same rule, or
install at the left end before crossing the stack. At the root stop
in the middle after completing the children, or at the start for a
single leaf. This last repositioning costs at most $F$.

On any later freeze, go from the cursor to the end adjacent to the
other child. On opening, enter from the adjacent end and reach the
stored cursor before deleting the optional factor. Each trip costs
at most $|L_e|+|R_e|$ plus the factor length, even on entering from
the right, since all underlying factors stayed unchanged. Each
period pays for at most one exit and one entry. A visit ends exactly
at the cursor for the next visit. The final return to the beginning
costs at most $F$ and the deletion sweep has zero prefix motion.
These paths bound the sum of consecutive prefix distances by
$O(B)$, including moves through gaps with no edit.

Mark the instant before the deletion sweep. The initial $h+k$
insertions are the payloads. Among these the survivors at the mark
are exactly the dummies, hence the stacks are delimited. Reading
the earlier deaths of payloads recovers the word. Without all dummies,
store stack sizes and dummy bits in $O(h+k)$ bits. The tree itself
may also be stored in $O(h)$ bits. Applying the insertion and deletion
test and summing over the number of factors gives the displayed bound.
The empty word needs no construction.

## A sufficient forest condition

Expand the two lists during each freeze in the positive alphabet
of suffix and fresh letters. Choose ordered adjacent letter pairs,
one orientation per unordered pair, with underlying simple graph
a forest. Let $d$ count **occurrences** of adjacencies outside this
selection. Then some basis gives
$$
                        B=O(h+k+s+d).
$$
Give each letter a separate directed edge. For every selected pair
join the head of the first edge to the tail of the second by a
temporary link. The result is a forest since contracting the separate
letter edges leaves a forest. Contract the temporary links instead.
Pin one vertex of each resulting tree to one, give every other vertex
a separate generator $g_v$, and express each letter as
$g_{\rm tail}^{-1} g_{\rm head}$. These differences are a basis by
reading tree paths from the pins. Any run of selected adjacencies
has product of length at most two, so each list costs at most twice
one plus its unselected occurrences. Repeated uses of the same
ordered adjacency incur no further break.

[Direct check of edit order, prices and recovery](verify_temporary_relays.py)
