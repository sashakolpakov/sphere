# Localizing the ternary bound in the flag mother

Consider the [flag mother](mother-group-permutation-coordinates.md)
$\Gamma=A_4*_{C_3}S_3$. At the original index $12N$ use the
[transposed return rows](counting-the-slots-of-independent-flag-packet-relations.md#permutations-at-the-original-index).
For a sphere, after the initial tree has been recorded we have
$N+1$ independent columns over $\mathbb F_2$, at most three visits
per row, and $O(N)$ ports. The remaining data are the
[pairing problem](binary-components-of-ternary-returns-in-the-flag-mother.md#the-pairing-problem).
The following estimate applies directly at this size.

Choose **any** square nonsingular row basis of the remaining columns.
A basis row and a column are incident if there is at least one
actual visit, including visits cancelling in parity. Use a nonzero
determinant term to match basis rows bijectively to columns.
On the columns draw an arrow from the column matched to each row
to every column visited by that row. Form the strongly connected
components.

For a component $D$, let $r_D$ be the number of its matched rows
with **all three visits inside** $D$. A row of initial length one or
two contributes zero. Write $0!=1$. Then
$$
 S_N\ \le\ C^N
    \max_{\text{inputs}}\ \min_{\text{admissible choices}}
                   \prod_D \lfloor r_D/5\rfloor! .                 \tag{1}
$$
One may also restrict both sides to any subfamily. The minimum can
include the initial tree, and the basis and matching can depend on
the entire action. In particular an exponential upper bound follows
on any family admitting
$$
                    \sum_D r_D\log(1+r_D)=O(N).                   \tag{2}
$$
Even components of linear size are allowed in (2). Only their
remaining three-visit rows incur the logarithmic charge.

The ingredients are the [local component argument](local-pairings-from-the-first-return-matrix.md),
[aggregation along two-visit rows](ternary-returns-in-the-ordinary-and-involutive-mother-counts.md#from-a-binary-forest-to-the-fifth-bound)
and the [fifth bound](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md).
We give the combination because the unknown pairing of the poles
prevents the decoder from being handed a numerical matrix or the
names of its blocks.

## Locating a block using marks only

Work more generally with $m$ independent binary columns and $p$
ports, with the turns known and the crossings unknown. The overhead
will be $O(m+p)$ bits. A column is a pair of poles. Each visit crosses
a pair of ports, and a row is an alternating circuit of turns and
crossings. At each pole give the local ordering information so that
aligned ports have equal ordinal at paired poles. For cyclic orders
and reversals a starting point and a direction cost $O(1+\deg)$
bits per pole. We also allow already supplied ordinal alignments.

Mark both ports of every visit internal to its matched row's block.
Put the number of internal visits of that row on both marks.
These marks use constant bits per port. Every column has some
internal visit since the diagonal blocks are nonsingular by block
triangularity. The marks on the two poles correspond by ordinal.

In the proof, shorten every chosen row through all crossings
external to its block. On each block the resulting turns alone
connect all its poles. Indeed give arbitrary bits to the components
of the turn graph and put the sum at the two poles on their
column. Each row now sums to zero by following the circuit. By
invertibility of the diagonal block both poles of each column are
therefore in one component. Each row then uses just one component,
and the internal incidence graph is connected by strong connectivity.
This proves the assertion.

In the actual decoder, start at a marked port of an unsolved pole
and take its turn. Go through already known external crossings,
taking the next turn each time. On reaching a marked port stop
there, even if its crossing has been solved. At an unknown unmarked
port leave a pending path. Thus we see a subgraph of exactly the
turn graph just proved connected within each block. Any connected
component of unsolved poles with no pending path must be a whole
block. At least one always exists, by taking a sink of the remaining
dependency graph. Solve the first such component in numerical order
and repeat. This gives the blocks without recording their order or
the locations of the chosen minor.

## The charge within one block

Suppose the block has $d$ columns. Its $d$ chosen rows now have
one, two or three visits, of which $r=r_D$ have three. One-visit
rows are edges to ground and two-visit rows are edges between
variables in a forest. Indeed a loop or any cycle, including
through ground, contradicts independence of the binary rows.
There are exactly $r$ trees away from ground.

Above a tree away from ground the two-visit turns form two copies
of the tree on physical poles. Each binary edge lifts to two edges
matching the respective ends, and a tree has no cycle that could
interchange the copies. At ground, a one-visit turn identifies a
pair immediately and the two-visit turns propagate its pairing to
the whole tree. Thus these crossings are known. Each of the other
trees has two separate connected sides visible to the decoder.
Mark corresponding roots and traverse each side in local port
order. The lists of remaining three-visit ports in these traversals
correspond by ordinal, and pairing two such lists determines every
original pair in the tree. Shorten turns through the ground tree.

This leaves $r$ pairs of aggregate poles and at most $6r$ ports.
The remaining binary matrix is invertible since any assignment
to the $r$ parameters, extended constantly on each ungrounded
tree and by zero on ground, solves all the forest rows. Every
parameter occurs. Apply the fifth bound at this size to get at
most $C_1^r r^{r/5}$ options, taking one for $r=0$.
This is at most $C_2^r\lfloor r/5\rfloor!$ by the factorial
estimate. Sum the linear costs and multiply the choices, using
$\sum r_D\le m$ and one rounding bit per block. With $m=N+1$
and $p=O(N)$ this proves (1).

## A permutation form in the free mother

In the [positive return reduction](free-mother-actions-with-one-list-of-positive-returns.md)
use $K=U,\ P=V^{-1}$, so $R=PKP^{-1}=W$. Assume the $P$ cycles
have length at most three. The incidence matrix of $K$ and $P$ cycles
has full row rank over the binary field on every pass, by the
positive presentation. Take any square nonsingular column basis
of this possibly rectangular matrix. In the preceding proof the
$K$ cycles are the variables and the chosen $P$ cycles are the
basis rows. Indeed the two shores are the $K$ and $R$ cycles,
with one turn per site joining its two occurrences. The unknown
alignment between cycles is $P$, and its returns are just the
$P$ cycles. Traversing them in reverse changes no binary coefficient.

Use a nonzero term of the selected minor, with the same rule for
occurrences and arrows. In this case $r_D$ counts the selected
triples all three of whose $K$ cycles are in the block. The bound
is $C_3^n\prod_D\lfloor r_D/5\rfloor!$ on $n$ sites, with the
same freedom in choosing the basis. The plane condition here
uses $K^{-1}R$, so the fixed pair still costs $O(n)$ bits.
The universal subfamily in that reduction has $U$ cycles of
length two or four and $V$ cycles of length at most three.

In particular, to prove an exponential upper bound in the original
problem it would suffice to establish (2) for just one selection per
passing input in this universal subfamily.

[Verification of the block decoder from marked ports](verify_localized_returns.py)
