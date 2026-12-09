# Extremal bin order gives factorial wall-exchange fibres

This concerns the ordinary finite-marked triangulation in
`complete-row-certificate-after-uncontracted-wall-exchange.md`.
It does not retain deleted identity rungs, their endpoint flags,
or an externally supplied membership array. The finite marks are
the structural row/pole roles, ordered sources, original bank
matches, own-bin owner sectors, and bounded initial/end sectors
specified in that certificate.

For fixed numerical extraction priorities, process the bins in
increasing or decreasing numerical order. The entire marked face
table after the paired-cone wall exchanges is determined by the
ordered tied-minimum extraction shape (including source and guard
positions and local archives), the lengths k_v=|C_v|, and the choice
of increasing or decreasing processing order. Relative ranks of
bins in different descendant subtrees need not survive.

## The canonical face table

Fix the extraction shape and deterministic padding and template
choices. Replacements in incomparable surviving source intervals
have disjoint tetrahedron interiors and preserve their whole
external face tables. They commute even when their boundary
working directions agree. Ancestor replacements have a prescribed
partial order. Thus the completed initial marked sphere depends
on the extraction shape, not the numerical-time interleaving of
incomparable visits.

At node v write its physical cohort chain as

    v^0, v^1, ..., v^(k_v).

The first tip is its initial old working tip and the last its final
live tip. Clone i deposits physical edge v^(i-1)v^i. Uncontracted
pooling never identifies old tips of different nodes. The own
archive label is the minimum of C_v, so its owner move identifies
T_v with v^0 in increasing order, or v^(k_v-1) in decreasing order.
Its fresh owner pole is v^1 or v^(k_v), respectively. All helper
incidences and bounded own-bin fixed sectors are specified by k_v.
The artificial original root has no archive and causes no extra
rank datum.

Every initial one-working-node A-corner cell deposits its usual
row on this chain. Its red core, initial and final attachments,
and bank matches are fixed by the initial table. Across an initial
A U_v x face the two rows share the SAME physical cohort edge of
v at each rank. Archive-bank matches are also between rows of the
same v. These maps compare equal ranks in one chain; they do not
identify ranks in different chains.

For working edge e=(p,v), the cone exchange retains only

    W_p, final live edge, reverse(W_v),
    initial child-to-T_v edge, initial T_v-to-parent edge.

The final edge joins p^(k_p) and v^(k_v). The two initial cap edges
use v^0, p^0 and the CHILD archive T_v. Its alias is the already
specified extremal station of W_v. No parent-chain station records
the rank of that archive in C_p. Inter-node membership information
was in the deleted rungs and the deleted polygon triangulation.

Fine banks keep their original whole-W_p and whole-W_v maps. The
wall row has 3+k_p+k_v sectors, with bounded end/alias marks fixed
by the same data. Static cells, passive source order, source spokes
and final A-side cap attachments were fixed by the initial shape.
This exhausts the cells and face pairings of the row certificate.

The claim concerns physical cells and their corner maps. It does
not conflate physical edges that share true endpoint names. The
initial cap edges remain their own physical edges even when T_v
acquires the name v^0.

## A balanced family in one fibre

Take g=2^h and n=g-1. Fix the perfect ordered binary tree T on n
source positions. The number H_g of permutations of labels 2,...,g
with min-Cartesian tree T is

    H_g = n! / product_(u in T) |T_u|.

Indeed the root gets the smallest label, the remaining labels are
partitioned into the two prescribed child sizes, and one recurses.
The binomial recurrence telescopes to this formula. At depth d
there are 2^d subtrees of size 2^(h-d)-1, giving

    log product_(u in T) |T_u|
      <= log(2) sum_(d=0)^(h-1) 2^d (h-d)
      <= 2g log(2).

Thus H_g >= (g-1)!/4^g and

    log H_g = (g-1) log(g-1) - O(g).

Use balanced length-m words, m=gr, of the form

    (1 sigma_1)(1 sigma_2)...(1 sigma_r),

where each sigma_i is one of these H_g permutations. Every label
occurs r times. Tied-minimum extraction removes the r displayed
1 sources at one root visit. Its r remaining source intervals all
have shape T. At each block node, k_v is its subtree size; the tied
root and artificial root have k_v=g. Therefore all source/guard
associations, the extraction shape, and all k_v are fixed across
H_g^r inputs. Their wall-exchanged ordinary finite-marked spheres
are isomorphic relative to the ordered source footprints.

Fix sigma_1 to one chosen labeling. The remaining H_g^(r-1) words
give DISTINCT unlabelled source partitions: a global label
permutation preserving the first block must fix every label. This
loss is not merely the g! choice of bin names. At fixed g, their
partition entropy per source as r tends to infinity is

    (1/g) log H_g = log g - O(1).

Every such input has source depth O(log g). Block nodes have bounded
initial radial degree; the tied root has degree O(r) and is visited
g times, costing O(rg)=O(m). Block charges sum to O(m log g).
Hence this fibre lies entirely in the quantitative regime of the
proved geometric row certificate.

The essential identity junctions also have fixed locations in this
family. Inside one permutation block, a label occurs once, so its
connector is a single path ending at its own source. Every internal
non-source station on that path has identity degree two. At the
tied root, each label 2,...,g occurs in every block, so its branch
station has the SAME set of child-wall incidences in every input.
The factorial variation is therefore carried by source-free
degree-two routing within the blocks, not by variable positions
or variable child incidences of the essential branch vertices.

## Consequence and scope

Any deterministic shortening selected from this ordinary marked
table gives the same shortened sphere for the whole fibre. Bounded
finite marks on its O(m log log g) cells provide only
exp(O(m log log g)) possibilities. An inverse distinguishing these
source partitions must retain their missing entropy elsewhere.

A per-parent-station full/partial bit, or a flag for each deleted
rung endpoint, supplies additional information. These are NOT the
finite structural marks audited above. Their raw inventory can be
O(m log g), and affordable transport would require another proof.

A simultaneous surface carrier must genuinely carry the missing
subtree-rank shuffles. This note does not say an initial surface
embedding is impossible. It does show why common numerical order,
local noncrossing chords and the ordinary bank certificate do not
by themselves supply its inverse or description budget.

This is an obstruction for this particular forgetful exchange, not
an upper bound for sphere triangulations or other constructions.

## Adaptive order and the cost of an inverse on this family

The same reconstruction works for an arbitrary processing permutation
after specifying one integer per archive node. If its own bin has local
rank j_v in the restricted processing order, insert the owner at the
pair of tips with indices j_v-1 and j_v. This also determines the initial
wall pole's final alias and the two adjacent fixed sectors. Every other
long face map pairs ranks of the same working node. Thus all structural
marks and physical face maps follow from the fixed shape, the k_v and
the j_v. This allows the order to depend on the entire input.

In the balanced block family, the tied root permits at most g choices.
Each block contributes at most product_(v in T) |T_v| choices, even
allowing independent ranks at every node. The product estimate above
therefore bounds the number of ordinary marked outputs across ALL input
partitions and processing permutations by g times 4^(gr). The first
reference block names the classes, giving H_g^(r-1) distinct partitions.
For any rule choosing one processing order per input, some marked table
therefore has at least H_g^(r-1)/(g 4^(gr)) preimages. For fixed g as r
grows this loses only an absolute constant in entropy per source, before
letting g grow. This is a bound on the image of the specified exchange.

There is a further consequence for small-weight decorations on a common
surface. Suppose each input in such a fibre admits an embedded decoder on
one surface prescribed by the structural table, with junctions in fixed
charts. Suppose also that the decoder transfers through ANY admissible
shared-turn schedule on that table with a uniform weight estimate. Choose
one successful short schedule per table, independently of the preimage.
If the resulting sphere has N cells, a bounded palette, O(N) integer
slots and K total logarithmic weight, then it supports at most exp(O(N+K))
decoded partitions. Summing over the at most g 4^(gr) tables preserves
this estimate up to exp(O(m)+log g). For N=O(m log log(g+4)) and
K=O(m (log log(g+4))^2), its exponent per source is o(log g). The block
family has exponent per source log g-O(1) in the iterated limit.
Consequently the uniform surface, transfer and weight hypotheses cannot
all hold across this family. The same calculation bounds the number of
members for which they can hold. An input-dependent change of the
underlying geometry before this erasure has a different fibre problem.

Root independently checked the canonical face reconstruction, the heap
labelling recurrence, anchoring by the first permutation, and the
degree-volume bound. Root derived the adaptive-order extension and the
common-schedule counting consequence. These statements concern this
construction and its specified structural marks.
