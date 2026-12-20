# Cancelling two gap lists in an arbitrary free basis

Use the [two-gap shuffle](two-gap-products-at-a-shuffle-in-the-free-mother.md)
on an ordered full binary tree with $n$ leaves, each supplying two
consecutive values. Take price (3) there, including the uncut leaves,
in **any common free basis**. We can charge the remaining freedom in
the registration to cuts which keep at least three letters after a
local cancellation. This uses the two lists of the
[ancestor decoder](noncrossing-decoder-for-ancestor-shuffle-prices.md)
and the forest argument for
[short pairs](one-walk-in-a-free-group-for-the-unrestricted-mother.md#where-a-factorial-number-can-enter).
There is no restriction to substitutions in ancestor order.

## The local test

At a node with order $L_0 H_0\cdots L_k H_k$, number the cuts in
the two children alternately. Their pairs of words are
$$
 \begin{array}{c|c|c}
       s &\text{cut after}&(D_s,C_s)\\ \hline
       2j& L_j &(d_j,g_j)\\
       2j+1& H_j &(h_j,c_j)
 \end{array}
 \qquad (0\le j<k).
$$
The products $d_j,c_j$ use only strict ancestors. The $g_j,h_j$
are new members of the abstract free basis at the node. Take the
reduced words of all these elements in the chosen measuring basis.

For one pair, read its two words in either direction independently
and shuffle the two lists preserving their chosen directions.
Allow a noncrossing partial matching of the resulting positions
such that matched letters are equal **up to sign**. Let $\delta_s$
be the smallest number of unpaired positions over these choices.
It also suffices to use any particular witnesses.

**Theorem.** Allow the tree to vary. The number of distinct orders
admitting price at most $b$ with at most $K$ cuts satisfying
$\delta_s\ge3$ is bounded by
$$
                               e^{O(b)} K! .                       \tag{1}
$$
In particular an unbounded ratio of log count to the price would
require $K\log(K+1)/b$ unbounded.

One convenient sufficient test for $\delta_s\le2$ is a common
subsequence of $D_s,C_s$ leaving at most two positions in total.
Ignore signs, concatenate $D_s$ and the reversal of $C_s$, and join
the common subsequences in nested pairs. For the time words
$$
              (q_0,\ldots,q_{2k})=(p_0,r_0,p_1,\ldots,r_{k-1},p_k)
$$
the two-gap equations give
$$
                D_s=q_s C_s q_{s+1}^{-1}.
$$
Multiplication at either end by a single letter inserts or deletes
one position in the reduced word. Thus the number of deletions
needed from the two words to reach a common subsequence is at most
$|q_s|+|q_{s+1}|$. In particular if all these time words have
length one, (1) holds with $K=0$, even for long gap products.

## Two global lists

In each list read the tree in the order left subtree, node
boundary, right subtree. At a leaf cut by an ancestor at index $s$
place $D_s$ in the first list and $C_s$ in the second. An uncut
leaf contributes nothing. At a node the boundary words are
$$
       (d_0h_0\cdots d_{k-1}h_{k-1})^{-1}, \qquad
       (g_0c_0\cdots g_{k-1}c_{k-1})^{-1}.
$$
Use the literal concatenations of the indicated inverse words,
retaining the slots even for empty factors. Thus in each list the
indices at the boundary are $2k-1,\ldots,0$. Each paired slot,
one word in each list, occurs once at a leaf and once inverted at
a boundary. The unknown bijection between these two sets of slots
is the registration.

Both lists represent one. Indeed the product of a subtree equals
the product of its input gaps in time order. This holds at a leaf
by the gap rule. For the induction let $D(R),C(R)$ be the two
products inside run $R$. In the first list the left child's
$D(L_j)$ are separated by the intervening $d_j=D(H_j)$. The
right child's product is
$$
                d_0 h_0\cdots d_{k-1}h_{k-1} D(H_k).
$$
The boundary cancels its initial segment. In the second list the
left child's product is
$$
                C(L_0)g_0 c_0\cdots g_{k-1}c_{k-1},
$$
and the right child's $C(H_j)$ are separated by $c_j=C(L_{j+1})$.
The boundary cancels the terminal segment of the left product.
The input gaps across switches are trivial. This proves the
induction, including $k=0$, and the root has trivial inputs.

## Removing matched positions

Take a noncrossing inverse-letter matching on each complete list
by free cancellation. Record both matchings without the letters.
At every paired slot record a local partial matching as in the
test. Use the same choices at its two occurrences, undoing the
inversion of the boundary words first. These choices are recorded
at **both** occurrences so they can be read before the registration
is known.

The parity columns
$$
                            [D_s]+[C_s]                            \tag{2}
$$
are independent over $\mathbb F_2$, with $s$ ranging over all cuts
at all nodes. In the abstract generating system each column has
one distinct new letter $g_j$ or $h_j$ plus letters introduced at
strict ancestors. These generators, the node letters $p_0$ and the
uncut leaf letters form a basis by the two-gap inverse. Independence
is preserved on changing basis. The column is the sum of the
unsigned unit vectors of the positions remaining after the local
matching. In particular every occurrence has at least one such
position.

For the exceptional slots with at least three surviving positions
give the registration explicitly. These slots are recognizable
at both ends from the partial matchings. Connect their remaining
positions to their counterparts by this registration. Together
with all the local partial matchings this gives a matching on the
positions to be removed. Superimpose it on the two global matchings.
Discard cycles and connect the two surviving ends of each path.
The resulting links are known and preserve the unsigned letter.
They form a perfect matching on the remaining positions.

## Inverse for the short slots

For the proof only, add the true registration matching on the
remaining positions, identifying corresponding positions of each
slot with those of its inverted copy. Its union with the links
consists of circuits, each with a single unsigned letter.

Build a graph with these circuits as vertices, plus one vertex
$*$. Each two-position slot contributes an edge joining its two
circuits. Each one-position slot joins its circuit to $*$. This
uses one edge per registration pair. Its binary incidence columns
with the row of $*$ omitted map to (2) for the remaining cuts by
sending each circuit to the unit vector of its letter. Thus the
incidence columns are independent. The graph is a forest, with
no loops or parallel pairs.

The decoder uses only the known links. Regard the slot occurrences
as vertices of degree one or two and the links as edges. Traverse
each component in a fixed order and direction, starting at an
endpoint for a path. Each traversal gives a closed walk on the
forest. A visit to a two-position occurrence traverses its edge
from the incoming circuit to the outgoing circuit. Links preserve
the circuit. A path starts and ends at $*$ by the two one-position
occurrences. A cycle closes at its starting circuit.

Each edge is used exactly twice over all these closed walks.
Deleting it separates its ends, so a walk uses it an even number
of times. Its two uses therefore belong to a single traversal.
Between them the walk stays on one side of that edge and during
the remainder it stays on the other. No other edge can have
one use in each part. Thus the missing registrations form a
noncrossing matching of the visits in each traversal. Record one
opening or closing bit per visit. The decoder reads the pairs
by a stack, without needing any letter names or the forest itself.

At each node its ordered boundary slots now give the two ordered
lists of cut leaves. Recover the child orders first, split each
at the named pairs and interleave the runs as prescribed. This
recovers the whole order.

## Record size

The sum of the lengths of both lists is
$2\sum_s(|D_s|+|C_s|)\le2b$. Also $b\ge 2n-1$, since each node
has a nontrivial $p_0$, each cut contributes at least one letter
and each uncut leaf contributes at least one. Record the tree,
the $k$ values, the cut flags on the leaves, and the two lengths
of every paired slot in $O(b)$ bits by tree and unary codes.
The global matchings use one bit per position. The local
directions, two-way shuffles and partial matchings use $O(b)$
bits as well, using an opening, a closing or a skipped position.
The final traversals use $O(n)$ bits. The exception bijection
has at most $K!$ possibilities. This proves (1).

[Checks of the words, arbitrary basis changes, short time words and anonymous decoding](verify_arbitrary_gap_cancellations.py)
