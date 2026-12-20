# Reading signed paths after many cuts per return

The [one-cut argument](reading-generator-pairs-after-one-cut-on-each-return.md)
extends to a simultaneous change of generators and relators. In particular,
one can replace an interval by an arbitrary fixed signed word in a path
library and then compare two such words per row in an arbitrary tree.
The number of records with connected plane turns is at most exponential
in the final length, even if a comparison never has a single unknown
occurrence in the physical alphabet.

## Two alphabets

Use signed cyclic words in physical generators, of total length $B$.
The two poles of a generator are the two ends of its oriented arrow.
Each occurrence uses one port at each pole. Consecutive occurrences
in a word are joined by a turn from the end of one traversal to the
start of the next. Require a connected plane graph of turns, with
cyclic orders of ports at the two poles of each letter agreeing up to
reversal under their occurrence correspondence. Allow one-letter words,
loops in the turn graph and unreduced signed words.

Keep some words uncut. In every other word mark one or more turns
for cutting, leaving nonempty **pieces**. Require that the pieces are
literal copies, forward or inverse, of a list of words $U_i$. Each
$U_i$ is used, and they are pairwise distinct up to inversion. The
**outer words** read one signed letter $i$ per piece. No bound on
the number of pieces per word is assumed.

Deleting the marked turns leaves all ports in place. Denote the
components of this graph by $D$. There are two graphs on $D$.

* $T$ has an edge for each physical generator, joining the components
  of its poles.
* $H$ has an edge per $U_i$, joining the components of the initial
  and final poles of the word in its forward direction. These are
  well defined even for occurrences read backwards.

The paths $U_i$ are walks in $T$, and uncut words are closed walks.
Assume $H$ and $T$ have the same connected components. This is
automatic if the signed exponent vectors of the original words span
the physical generator space over the rationals. Indeed apply the
edge boundary map of $T$ to these vectors. The uncut words contribute
zero and the remaining vectors give linear combinations of the
boundaries of $H$ edges. Thus the two graphs have the same boundary
space, forcing equality of components. In particular triviality of
the original presentation suffices.

A **determination** uses a word with just one still unknown occurrence
to supply its generator. Assume both of the following.

1. From $p$ supplied outer generators, the outer words allow successive
   determinations of all the others.
2. From the physical letters in some spanning forest of $T$ and $h$
   further physical letters, the uncut words allow successive
   determinations of all the others.

Then up to renaming the number of such records is at most
$$
                     C^B (2p-1)!! (2h-1)!!                     \tag{1}
$$
for an absolute $C$, with each empty pairing count equal to one.
One can retain all the piece marks, signs and additional bounded
marks per port. The estimate counts the final records. To apply it
to an input family one must also account for any loss on reading
the inputs from those records.

## The local information at a pole

Encode the complete plane graph of turns, without any generator
pairings, and mark the cuts. Rooted plane maps cost a linear number
of bits by the ordered spanning tree and noncrossing chords code.
At the ends of every cut mark the role of the adjacent piece end,
initial or final in its **template** $U_i$. This specifies how to
look inward at the piece regardless of traversal sign. For each pole
and each of the two roles we will record which boundary ports are
ends of copies of the same template. We will also record how their
order is carried along the common word to the other end, without
naming that end. The whole cost is $O(B)$ bits.

Start with one such list of ports, in their pole's cyclic order.
Use the individual starting ports as identifiers. Follow the copies
inward, partitioning them by successively longer equal prefixes.
At a step the current identifiers occupy slots on a common pole
with a known cyclic order. The pole itself need only be known to
the encoder. Here are the instructions for one step on $d$ slots.

* Traverse the physical generator. The order at arrival is the same
  or the reverse, so one bit gives the new cyclic order. Mark the
  subset that stops here. This is one completed class when nonempty,
  since the entire inward word is then fixed.
* Of the rest mark separately the ones taking a turn back to the very
  same pole. For all others partition by the next pole. This partition
  is noncrossing in the restricted arrival order. Indeed, alternating
  links to two distinct other poles would give the three-vertex graph
  with two links to each neighbour and alternating orders at the centre.
  Its single rotation circuit violates the plane equality. A
  noncrossing partition has a linear bit code, for example by joining
  consecutive entries of each block in linear order, marking starts
  and ends of those arcs and pairing by a stack.
* Within one of these parts the links are parallel between two
  distinct poles. Their orders are opposite after restriction, since
  a plane graph of two vertices and $s$ parallel links has $s$
  circuits, each of length two. This gives the carried cyclic order
  of the identifiers on the next pole. No starting offset is needed.
* For the turns back to the same pole, two orders need not be opposite.
  Use the cyclic sublist consisting of both ports of all these loops.
  The ports are distinct. In this traversal each piece occurrence
  occurs only once, since we separated the two template roles.
  The loop pairing is noncrossing by planarity of the one-vertex
  subgraph. Give its parenthesis code, mark which ports are arrivals,
  and align one arrival with its known identifier. The other arrivals
  are then in the carried order. The pairing gives the order on the
  departure ports. The cost is linear in the number of these loops.
  This is a single continuing part.

Recurse on each continuing part, in order of first appearance after
a deterministic cut of the carried list. The decoder can always
cut at its least identifier. Empty parts need no record. At most
$O(d)$ bits have been used. Every physical occurrence in a piece is
charged once from each template role, so this remains linear with no
depth factor. The process separates precisely the distinct inward
words. Indeed a next pole specifies the next signed letter, and all
copies with that next letter pass to the same part.

Thus every endpoint of $H$ is known as a set of boundary ports,
without yet knowing which two sets are mates. Moreover on a class
at an initial endpoint we have the cyclic order of its identifiers
as they arrive at the final endpoint, expressed entirely on the
initial set. Once the mate set and **one actual port pair** are
known, this carried order specifies the entire correspondence by
alignment with the visible final order. In particular no assumption
of consecutiveness of a template's uses was made.

## The two registrations

The cut turns connect the known endpoint sets into the turn graph
of the outer words. Its plane embedding is unnecessary. Mark the
$p$ supplied pairs of endpoint sets and transmit the pairing at cost
$(2p-1)!!$, with one actual pair of ports per pair of sets. The
latter choices cost only exponentially many possibilities in total.
For each determination mark the departing and arriving turns of
the witnessing occurrence. Starting on the departure port, follow
its turn and then installed correspondences and turns until an
arrival mark or a missing correspondence is reached. No other
witness lies on this outer word. A successful scan gives exactly
the two ports of the determined occurrence, registering the two
sets by the carried order. Retry blocked scans. The assumed order
of determinations guarantees success. This recovers all of $H$,
including which two boundary ports delimit each individual piece.

Independently give a second copy of the components $D$, this time
assembled along a spanning forest of $T$. Use the
[forest encoding](reading-generator-pairs-after-one-cut-on-each-return.md#the-inverse)
in each component. Mark a root, parent poles and child poles, listing
children in a fixed scan of the local map, with one port alignment
and a reversal bit per forest edge. Supply the $h$ further pairs
at cost $(2h-1)!!$ times the same linear bit cost. Use the same
witness scan on the uncut words to register the remaining physical
letters. Now tracing from any dangling port until the next dangling
port gives exactly the other end of its piece. This traversal never
enters an uncut word.

It remains to match the two copies of $D$. Send the second forest
components in the order of the already known $H$ components. This
works because their vertex sets agree component by component.
Within each choose a starting vertex of $D$ on the first side and
specify its copy on the second. At a matched vertex, identifying
one port of its connected local map specifies the whole identification
by rotation and uncut turns, including all dangling ports. This also
works for a single pole. From any dangling port, its piece mate is
known on **both** sides. Thus the identification propagates along
the edges of $H$ until the entire component is matched. Isolated
vertices need only their starting identification. All local map
alignments and root choices together cost $O(B)$ bits, since a
choice among $s$ objects costs at most $s$ bits and each map or
component is charged once. This proves (1).

## Simultaneous changes of basis on the gaps

Take any two trees $T_0,H_0$ on the same gaps. Use one oriented
physical generator per edge of $T_0$. Add any acyclic library of
helper arrows, each defined by a path of earlier arrows with matching
ends, allowing inverse traversals. Keep these cyclic defining words
uncut. For each oriented edge of $H_0$ choose a fixed nonempty signed
path $U_i$ on the resulting arrows between its two endpoints. Use
the same path in every occurrence, up to inversion. Different edges
necessarily give distinct words up to inversion. Paths can include
backtracking and can be chosen after free reductions.

On the edges of $H_0$ and an extra symbol representing the identity,
take a third tree $F$. For each edge of $F$ equate the two corresponding
words, allowing either side to be inverted. Omit the empty side at
the identity. This is a simultaneous change on the rows and letters.
It kills the group, since $F$ first forces all $U_i=1$. Writing the
physical tree arrows as differences of gap potentials makes every
helper and hence every $U_i$ the same kind of difference. The tree
$H_0$ makes all these potentials equal.

For any compatible plane record of this type, (1) applies with
$p=h=0$. In fact $F$ supplies the outer determinations. All uncut
links are internal to individual gaps, so the vertices $D$ can only
split those gaps. The original $T_0$ arrows are therefore still a
forest in $T$ and can be extended to a spanning forest for free.
Then the uncut definitions supply all remaining registrations in
dependency order. This argument also applies to any outer presentation
with successive one-occurrence determinations starting from no seeds.
It allows products of arbitrarily many pieces in each relator.
Cancellations **between** pieces can destroy the required repeated
copies, and the proof does not assume they survive such a change.

[Checks of the carried orders, loop turns and two registrations](verify_many_cut_path_orders.py)
