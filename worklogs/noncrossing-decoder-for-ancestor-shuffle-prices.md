# Two noncrossing matchings decode the ancestor shuffle price

Consider [the ancestor-product criterion](ancestor-products-for-sparse-shuffles-in-the-free-mother.md)
on any ordered full binary tree with $n$ leaves, each supplying one
pair of consecutive values. At a node the order is
$L_0H_0L_1H_1\cdots L_kH_k$. The $k$ cuts in each child use
previously unused pairs. Write $E$ for the sum of the distances
to the chosen shifts in (3) of that criterion, including repetitions.

**Theorem.** The number of orders with $E\le e$ is at most
$C^{n+e}$ for an absolute $C$, allowing the tree and all the shifts
to vary. This includes all choices of anchors in (5), even if
chosen using the entire input. The hypothesis is the triangular
one of (3). A shift at a node is a word on strict ancestors,
and the local letters introduced after shifting are fresh.
No conclusion about unrestricted free changes of basis follows.

## Two lists of tokens

Use a separate list for each of the two products $D,C$.
Call a basis letter or its inverse a token. At the input to a node,
the values $U(x)$ on points are the strict ancestor products in the
list being considered. A gap from $x$ to $y$ in time order carries
$U(x)U(y)^{-1}$. Initially the values are all one. A gap between
different leaves has trivial word since the adjacency is preserved
at all strict ancestors. Only a gap within a pair can acquire a
word. When that happens, both members stay adjacent on the way
down to their leaf, and the gap word stays unchanged.

In list $D$ use the runs $H_j$, and in list $C$ the runs $L_j$.
For the chosen runs put $U_j^-,U_j^+$ for their first and last
values, and write the local multiplier as $Z_j^{-1}v_j$, with
$v_j$ fresh. We reuse the symbols separately in the two lists.
Define reduced words
$$
           A_j=U_j^- Z_j^{-1},\qquad B_j=Z_j (U_j^+)^{-1}.
$$
Thus the input gap product inside this run is $A_j B_j$ as a
group element. Between consecutive chosen runs, the gap in their
child receives
$$
               B_j^{-1}\ v_j v_{j+1}^{-1}\ A_{j+1}^{-1}
                    \qquad (0\le j<k).                           \tag{1}
$$
It is the ratio of the new endpoint values. In the other child
the gap cutting across a chosen run receives $A_j B_j$, since the
two intervening switches join different leaves and have trivial
input gaps. These are also the
[two gap rules](two-gap-products-at-a-shuffle-in-the-free-mother.md).
Record each displayed block literally. In particular **do not
reduce across** $A_j B_j$ when recording its tokens.

Put one slot at each leaf and one boundary slot at every internal
node in the ordered tree. Read the left subtree, the boundary,
then the right subtree. In a leaf slot put the word of its gap,
empty at an unused leaf. For each node and $0\le j<k$ use the
following slots, indexed by the cut between runs $j$ and $j+1$.
The two sets of arms and fresh letters in the table are local
to their respective lists.

| List | Leaf cut in $L$ | Leaf cut in $H$ | Boundary of the node |
|---|---|---|---|
| $D$ | $A_j B_j$ | (1) | $A_k\ v_k v_0^{-1}\ A_0^{-1}$ |
| $C$ | (1) | $A_{j+1} B_{j+1}$ | $B_k^{-1}\ v_k v_0^{-1}\ B_0$ |

Only one boundary word is used per list at the node. The table
allows nonempty arms $A_k$ in $D$ and $B_0$ in $C$, including
$k=0$, when the boundary words represent one.

## Why both lists cancel

For each subtree the product of its slots equals the product of
the input gaps in its time order. This is true at a leaf. In list
$D$, write $D(R)$ for the input product inside a run $R$.
The left child has the products $D(L_j)$ separated by
$D(H_j)=A_j B_j$ for $j<k$. In the right child the run products
are separated by (1). For $k>0$ its product reduces to
$$
               A_0 v_0 v_k^{-1} A_k^{-1} D(H_k).
$$
The boundary immediately before this child cancels the initial
four factors. This proves the induction in $D$. In $C$ the left
child has the separators (1) and reduces to
$$
               C(L_0) B_0^{-1} v_0 v_k^{-1} B_k .
$$
The boundary immediately after this child cancels the last four
factors. The right child has the $C(H_j)$ separated by $C(L_{j+1})$.
The induction also holds at $k=0$ by direct concatenation.

At the root both lists therefore represent one. On each take a
noncrossing perfect matching of tokens with inverse labels, obtained
by successively cancelling adjacent inverse letters.

## Record and inverse

Record the ordered tree, the $k$ values, each leaf's role (unused,
cut in $L$, or cut in $H$), the lengths of the parts of its two
slots and of each boundary, and both matchings. The two consecutive
fresh tokens in (1) and at the boundaries are distinguished by
their positions. **No letter names, signs or ownership of leaf
cuts are recorded.**

Process the nodes after both children. Keep a matching on the
remaining tokens in each list. Its invariant is that it matches
inverse actual labels. The actual labels are used in the proof
only. Slots of processed nodes and of the leaves cut at those
nodes have been removed. All other slots retain their original
tokens in order. The current matching need not be noncrossing.

At the current node all descendant slots have been removed.
In list $D$ each $v_j$ of this node now occurs only twice,
once positively and once negatively. In fact every other live
node is an ancestor or lies in another branch, and its arms
cannot use this node's fresh letters. The same holds for the
arms of the current node. Start with the second fresh token
$v_0^{-1}$ in the boundary. Its mate is the first fresh token
of (1) for the first cut in $H$. From the second fresh token in
this leaf follow its mate to the next cut, continuing in order
until reaching the first fresh token $v_k$ in the boundary.
When $k=0$ the two boundary tokens are paired directly.
The identical rule in $C$ finds the cuts in $L$.

The two cut lists now specify the owner of all slots in the
table. This also gives the interleaving of the already recovered
child orders. To remove the node, delete its matched fresh pairs.
Each remaining arm in its slots occurs with a specified inverse
copy in the table. In $D$, for example, $A_j$ at the low cut for
$j<k$ faces $A_j^{-1}$ at the preceding high cut if $j>0$, or
in the boundary if $j=0$. The extra $A_k$ in the boundary faces
the last high cut. At $k=0$ the two copies are both in the boundary.
All $B_j$ for $j<k$ face the high cut with the same index.
In $C$ the copies of $A_{j+1}$ face the low cut of index $j$,
and the $B$ copies follow the table, including both boundary
ends. Pair the tokens of each such arm and inverse arm **in
reverse order**.

Splice these extra pairs out of the live matching. Equivalently
superimpose the extra pairs on the matching. Discard components
that are cycles on removed tokens. Match the two surviving ends
of each path, including unchanged matching edges. Every such path
has odd length since it begins and ends with matching edges.
Every edge in the path matches inverse labels. Thus its ends
have inverse labels, proving the invariant. This step is needed
even if the original cancellation paired occurrences with copies
in many different subtrees.

## Size

At a node the $D$ slots contribute $2k+2$ fresh tokens and
$$
       2\sum_{j<k}(|A_j|+|B_j|)+2|A_k|
$$
arm tokens. This is exactly the $D$ contribution to $E$ by the
endpoint multiplicities. In $C$ the arm count is
$2\sum_{j>0}(|A_j|+|B_j|)+2|B_0|$, again the exact contribution.
The two lists thus have total length $E+4\sum k+4(n-1)$.
Since $2\sum k\le n$, the tree, slot lengths and $k$ values can
all be given in $O(n+E)$ bits using unary lengths. Each original
noncrossing matching needs only one opening or closing bit per
token. This proves the theorem.

## Corollary for the unit prefix basis

In the [two-gap calculation](two-gap-products-at-a-shuffle-in-the-free-mother.md#separating-the-prefix-charge)
take the basis in which all nonempty local prefixes
$$
   \mathcal A_i=\prod_{j<i}d_j h_j,\qquad
   \mathcal B_i=\prod_{j<i}g_j c_j
$$
are unit letters. If the sum of the lengths of all $d_j,c_j$
in this basis is at most $b$, the number of orders is at most
$C^{n+b}$.

Indeed at each node send $\mathcal A_i$ to $v_0v_i^{-1}$ and
$\mathcal B_i$ to $w_0w_i^{-1}$ in disjoint fresh alphabets
for the two lists. Use new letters for the other generators.
Each word gains at most a factor two in length. The empty
prefixes map to one. Successive differences now give, writing
primes for images,
$$
        h'_j=(d'_j)^{-1}v_jv_{j+1}^{-1},\qquad
        g'_j=w_jw_{j+1}^{-1}(c'_j)^{-1}.
$$
These are exactly the gap updates with $D$ anchored at the first
point of each $H_j$ and $C$ at the last point of each $L_j$.
In fact (1) has trivial $A$ arms in $D$ and trivial $B$ arms
in $C$. Since the initial gaps are empty and the other gap
updates are unchanged, induction identifies every $d'_j,c'_j$
with its corresponding run product. The endpoint formula gives
$$
          E=2\sum (|d'_j|+|c'_j|)\le 4b .
$$
The theorem applies. This corollary concerns the stated unit
basis only.

[Direct checks of the slot products, sizes and inverse without letter names](verify_ancestor_shuffle_decoder.py)
