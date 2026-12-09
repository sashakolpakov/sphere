# Fixed Cartesian blocks and a sparse-registration target

Permutation blocks isolate a potentially useful compression target:
one depth-d frontier has only O(g) ports but the allocation of globally
registered bins to that frontier carries Theta(g d) bits. Realizing
that allocation at O(g) cost would give a diverging ratio. A common
Cartesian shape does not itself perform the registration.

## A full-entropy family with one fixed shape

Let g=2^h-1 and let T be the complete ordered binary tree of height h.
Put the g distinct labels at its nodes, with every parent smaller than
its children, and read them in inorder. The resulting permutation has
Cartesian tree exactly T. Its number is

    H(T) = g! / product_(v in T) s_v,

where s_v is the size of v's subtree. At depth l there are 2^l nodes
with s_v=2^(h-l)-1. Hence

    sum_v log s_v <= 2(g+1) log 2,
    log H(T) = g log g - O(g).

The formula follows recursively by choosing the labels assigned to
the left subtree after its parent has taken the minimum. The product
bound follows by summing 2^l(h-l)log 2. No probabilistic selection or
varying tree shape is involved.

Take r independent such blocks, separated by one smaller sentinel
label. Recursive extraction first removes all sentinels, and each
remaining block has the same T. There are H(T)^r ordered words.
The passive source order retains block order. Forgetting the names
of the g ordinary bins identifies at most g! words, ONCE for the
entire sequence, so the number of indexed source partitions is at
least H(T)^r/g!. At fixed g their entropy rate per ordinary source
tends to log H(T)/g=log g-O(1).

Using exactly the word (0 sigma_1)(0 sigma_2)...(0 sigma_r) makes
all g+1 labels occur r times. The sentinel extraction node has
c_v=r and at most r nonempty children; every within-block node
has c_v=1 and the fixed binary shape. The sentinel contributes
O(rg) initial degree volume, and the within-block nodes contribute
O(rg h), since the sum of subtree sizes in T is O(g h). Thus this
entire explicit family, not merely a selected half, has the
required O(m log(g+1)) original connector inventory.

## The precise depth-d allocation count

Fix 1<=d<h and retain all label-set split decisions at depths less
than d, but forget the heap orders within the 2^d frontier subtrees.
Every frontier subtree has s=2^(h-d)-1 nodes. The number of possible
top allocation tables is exactly

    A_d = H(T) / H(T_s)^(2^d)
        = product_(l=0)^(d-1)
          binomial(2^(h-l)-2, 2^(h-l-1)-1)^(2^l).

The central-binomial estimates give

    log A_d = R_d log 2 - O(g),
    R_d = d(g+1) - 2^(d+1) + 2.

Here the O(g) constant is absolute: the accumulated error is at most
sum_v log s_v. Thus a growing number d of levels retains Theta(g d)
bits, while all frontier subtrees together contain

    F_d = g+1-2^d = O(g)

ordinary source positions. The removed top-node sources also have
only O(g) positions. Independent blocks and the single g! naming
loss retain this allocation entropy as r tends to infinity.

## Exact raw-rung price and the missing relative map

In the uncontracted shadow model, an edge into a child subtree of
size s has exactly s bin-identity rungs within this permutation
block: each such bin occurs once below that edge. Keeping every
rung on the top d levels therefore costs exactly

    sum_(l=1)^d 2^l (2^(h-l)-1) = R_d.

Consequently literal retention throughout those levels has constant
entropy per retained rung. The useful proposed saving is to retain
only the O(g) frontier ports and replace the intermediate registry
by an actually recoverable relative construction. The displayed
count shows how much information that construction must preserve;
it does not supply the construction.

For two independently labelled blocks, the same abstract address
in T need not contain the same bin, nor even the same set of bins
below it. Cancelling their root-to-frontier paths by matching tree
addresses would silently impose precisely that missing equality.
The common global processing order gives each subtree a monotone
subsequence, but it does not say which subsequence: the allocation
tables counted by A_d are these choices. A single global renaming
cannot independently remove their choices in different blocks.

The same observation separates two possible restrictions. If every
block uses one common address-to-bin assignment, only the first
assignment remains and the entropy rate in r vanishes. If blocks
can differ only by automorphisms of the fixed binary tree, there
are at most 2^g choices per block, which gives only O(1) bits per
source. Neither realizes the Theta(g d) allocation target.

This is not a lower bound on the cost of every geometric registry.
It leaves open a simultaneous three-dimensional construction, an
initial interface-surface carrier, or a genuinely shared registry
whose material endpoint maps preserve these independent allocation
tables at O(g a_g) cost with a_g=o(d). Any such construction must
explain the root-to-frontier map, rather than recover it from the
fixed tree shape alone.

## A concrete partial-pooling version of the target

After choosing a top-d allocation table, fill each frontier subtree
by ONE deterministic heap order on its assigned set, for example
increasing ranks in breadth-first order. There are still exactly
A_d choices per variable block. Its entire word is now recoverable
from the frontier label sets and the labels at the top nodes; no
independent lower-subtree identity data remain.

Reserve one canonical reference block. Use the native clone-first
operation, but in a variable block collapse a bin's old shadow edges
only strictly above the depth-d frontier. Collapse also its edge
from the global sentinel node into the block. Below the frontier
leave the old shadow edges uncontracted. In the reference block
collapse the whole bin connector. This is a contraction of a
specified subforest of the current shadow tree. The clean-star
proof works for any such subforest: its edge stars have disjoint
tetrahedron sets and no third shadow tip. The subsequent owner
merger is made into that archive's actual shadow component at its
fresh local live pole, as in the uncontracted variant.

For every bin occurring below a frontier node, its frontier edge
now has one endpoint at the actual global root-bin vertex and one
at its uncontracted frontier tip. A top-node archive is merged
directly into the global root-bin vertex. The reference block's
g source packets register those root vertices by reference source
position. This costs fixed-g setup and uses existing retained
source directions; it does not require fixing a whole high-degree
root star. In particular, the initial O(m) root-star size may NOT
be substituted for its final size after partial contractions.

If these material frontier edges and reference-source endpoints
survive a subsequent cap simplification, they recover each frontier
set. The fixed relative heap pattern then recovers every lower
source label, and the top archives recover the remaining labels.
Thus all lower identity rungs can be forgotten in this restricted
inverse. This is a precise inverse for the partial-pooling target,
not an assertion that the remaining caps have been compressed.

There are F_d frontier edges per variable block, hence O(m) in
total. The top partial-pooling history has O(m(d+1)) sectors;
within one variable block a bin follows only one root-to-frontier
path, with no internal branching. Global branching between blocks
and the reference source packets remains physical. This isolates
the desired improvement to a relative cap construction preserving
those endpoint identifications. An O(m[1+log(d+1)]) cost there,
plus the ordinary lower-subtree mesh, would be a useful gain if
the latter's total cost is smaller than the retained Theta(md)
entropy. No such cap bound is proved here.
