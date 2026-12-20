# Cutting mixed definitions in the two radial lists

Use the [tree on the gaps](a-tree-on-the-gaps-of-static-intervals.md),
with all queries through a common position $c$. This includes the
two stars. Start with the joined walks there, including both lists
in every joined base walk. Use the displayed product choices with
their start at the first path position of the query.

**Bound.** Among the ordered inputs admitting literal ordered
substitutions with final length at most $B$, there are at most
$C^B$ choices, with $C$ absolute. This includes arbitrary signed
subwords crossing the $F$ letters, crossing a cyclic cut, occurring
in other definitions, or containing the outputs of earlier
substitutions. The proof does not require the joined walks to
admit an elimination by one unknown occurrence per word.

Here the lengths include the definitions. More explicitly, the
hypotheses on the final record are as follows.

* Each helper has one cyclic defining word, read as $z^{-1}U$,
  where $U$ is a nonempty signed list of older letters in some
  acyclic dependency order. Expanding in the main words gives
  the prescribed joined and product words, up to cyclic start
  and inversion. This is literal expansion without free reduction.
* The final turn graphs have plane rotations and the two ends
  of each letter have the same order of occurrences up to
  reversal. The number of components is unrestricted.
* Expansion restores the original occurrence orders by the
  ordered substitution rule. At each child occurrence in the
  defining list of $z$, insert the list of uses of $z$ beginning
  just after its defining occurrence, in either direction.
  One bit per occurrence in a defining list is allowed to specify
  this direction. Iterate in reverse dependency order. In fact
  only the orders of visits by product words at position $c$
  need be restored.

The [ordered pair operations](charging-the-two-signed-runs-once-per-cycle.md#a-substitution-on-the-ordered-occurrences)
have this order property because they collapse corresponding
consecutive lists of uses. The order rule also allows a different
direction at each occurrence of a repeated child. Use the cut at
the parent's defining occurrence when the parent is itself used
in a definition. The expanded list is well defined independently
of how unrelated helpers are scheduled.

## Two paths of letters

Put $X_j=A_j$ for odd $j$ and $X_j=B_j$ for even $j$. Write $Y_j$
for the other letter at $j$. Give $X_j$ the abstract endpoints
$(X,j-1),(X,j)$ and give $Y_j$ the endpoints $(Y,j-1),(Y,j)$.
Use the original signed letter convention for reading these
arrows. These are names of gaps, separate from the vertices of
the walk presentation.

Each joined base walk consists of two static intervals on the two
paths, separated by $F$ occurrences. Indeed advancing along the
$D$-list increases the position by one and alternates the type
$A,B$. One list is read backwards with inverse letters.
Each even length product is one interval on a single path.
Each odd length product has one $F$ and one such interval.

In a literal expansion break the list at each $F$ occurrence,
discarding that occurrence, and wherever adjacent remaining
letters fail to continue a consecutive run in one direction on
one path. A run is either positive in increasing order or negative
in decreasing order. Apply this convention cyclically to main
words and linearly to the expansions of helper outputs. A product
has exactly one interruption and becomes one nonempty strand.
For an even length product the interruption is between the last
and first positions. Each joined base word gives two strands.
No matching of those two strands will be needed.

## Splitting a definition without expanding its uses

The following construction gives a record of size $O(B)$.
Classify each letter by its full linear expansion in its positive
direction. Keep a letter expanding to one uninterrupted run.
For any other letter $z$ keep two separate names when applicable.

* The initial piece represents the uninterrupted prefix before
  the first interruption. It is absent if the expansion starts
  with an $F$.
* The final piece represents the uninterrupted suffix after
  the last interruption. It is absent if the expansion ends
  with an $F$.

Thus an original $F$ leaves no name. A positive broken occurrence
is replaced by its initial piece, a break and its final piece.
Reverse the order and signs for a negative occurrence. Keep the
break even if a piece is absent. At an old turn insert a break
if its expanded boundary letters fail the consecutive run test.
These rules use only a bounded number of marks per original
occurrence.

Apply the replacement to a defining list $U$. If its output is
unbroken, keep its whole definition. Otherwise the first fragment
up to the first break defines the initial piece if present, and
the last fragment defines the final piece if present. Retain any
other nonempty fragments as loose strands. These fragments need
no interpretation in the inverse. A fragment's ends at a break
are dangling unless it was closed into a definition. In particular
no identification of pieces across a break needs to be recorded.
All resulting definitions are acyclic, and are definitions of
paths with matching endpoints. Total length including the new
defining occurrences is at most $2B$.

To check planarity, keep the old source pole of an initial piece
and the old target pole of a final piece. Each gets a fresh pole
at its other end. At an inherited pole use the original rotation,
including the occurrence in its own definition. At a fresh pole
copy that order with the appropriate reversal. Delete discarded
poles and cut old turns where necessary, leaving ports in the
surviving rotations. This retains all required turns except for
one closing link per new piece definition. For example, for the
initial piece the link from its old source to the first child of
$U$ is inherited. The end of its defining fragment is to be
joined to its fresh target.

Insert those closing links in dependency order. Each introduces
one new pole with a single link to an existing pole, possibly a
fresh pole from an earlier definition. All its other ports are
dangling at that stage. Such a leaf can be added in the specified
corner with any prescribed order of its dangling ports. Later
insertions can add children at those ports. This proves planarity
even if several broken definitions end inside the same earlier
broken definition. At both ends of each new name the occurrence
lists match up to reversal. No condition on the order previously
used at a discarded $F$ pole is needed.

## Decoding the forest

Take the components of the resulting turn maps, including
isolated poles, and join the two poles of each letter by an edge
between the corresponding components. Every turn is internal to
one abstract gap on one path. Thus each component has just one
gap label. A gap may have **several** components.

In this graph the original letters form a forest. A cycle of
distinct original edges would project to a closed trail of
distinct edges of the two paths. Such a trail is impossible.
Keep all component vertices when forming this forest. In
dependency order, the endpoints of each helper already lie in
one tree of the forest, by following its defining path. Thus
the forest spans every connected component of the full graph.
This argument needs no cost for naming or reassembling split
gaps.

Use the [tree registration code](reading-generator-pairs-after-one-cut-on-each-return.md)
on each tree. Here are details for the disconnected case.
Record each plane component with its dangling ports by attaching
marked leaves and using a rooted plane tree, the positions of
the remaining ports and a noncrossing matching. This uses linear
space in bits, including delimiters and bounded occurrence marks.
Mark the ends of original letters. Root each tree of components,
mark its parent ends and transmit its component records in tree
order, ordering children by their marked ends in the local scan.
Transmit separate trees as a list. Arbitrary choices of the
roots and of an order of this list suffice. There are no external
component names to send. A cyclic offset and a reversal bit
per original letter cost at most linear total bits, since the
product of the degrees is at most two to their sum.

For every defining word mark the departure and arrival adjacent
to its output occurrence. Starting from the departure, follow
the word using already paired letters until reaching an arrival
mark, deferring blocked scans. A completed scan pairs the two
poles of the same output and gives one port correspondence.
A direction bit registers the rest. All definitions are uncut,
so the acyclic dependency order guarantees completion. This
recovers the remaining pole pairings and every strand, including
a one-letter strand with two dangling ends. The order of the
definitions need never be supplied. Any extra fixed alphabet
of marks costs only a linear number of bits.

## Recovering the queries

Mark the product strands and their directions. Each still expands
to the original interval. Indeed if a helper used on a product
has an interruption, that interruption is the sole one of the
product, so none of the product's path letters is in an omitted
middle fragment. Mark the original letters at $c$ on both paths
and mark which original letters belong to each path. The position
of the marked center in the expanded product, together with its
length, recovers both numerical endpoints. Giving $c$ itself
costs $O(\log(2B))$ bits since all the original path letters occur.

Read the expanded orders at the two center letters by the order
rule, keeping just the product visits. To see why this works
after splitting, each surviving piece inherits the full order
of uses of the corresponding helper at one pole. Its own
defining occurrence supplies exactly the old cut. A child in
the defining fragment receives this same ordered list of uses,
with a reversal bit if needed. Dropping nonproduct entries
commutes with inserting these lists and with reversing them.
No discarded middle part could have contributed a product visit.
This also handles uses in inverse direction. Hence the two
restricted orders are the original orders of the two sets of
queries at $c$.

Reverse if necessary, choose a cyclic start for each list and
interleave the lists using at most $k$ bits plus the starts.
Every product visits $c$ exactly once. This recovers the whole
chronology. Nothing in this reading requires a pairing of
dangling ports of the joined base walks, or the discarded $F$
orders. The total description uses $O(B)$ bits, proving the
bound. Extra rows outside the grammar can be deleted before
the scan, provided the restricted occurrence orders still give
the required reading. Deletion removes their turns and ports,
preserving planarity of the remaining rotations. A precomputed
dictionary of total defining length $f$ need only be charged
once. If the remaining cost is $B_0$, the bound is then
$C^{B_0+f}$, independently of how many times those definitions
are used.

The argument leaves room for changes of the expanded products
or of the order rule. It does not charge general group
substitutions followed by cancellations as literal definitions.

[Mixed definition, plane forest and chronology checks](verify_mixed_radial_list_cuts.py)
