# Reading generator pairs after one cut on each return

Consider signed cyclic words with a connected plane graph of
turns. Each letter pairs two vertices, its source and its target.
The registrations of their ports respect cyclic order up to
reversal. This includes both the same orders in the paired
comparison and the opposite orders in the
[one-vertex walk test](a-single-walk-group-in-the-three-layer-action.md).
The total number of occurrences is $B$. Retain the system up to
renaming. In the positive case its two permutations are the
word permutation and the rotation of the occurrences per letter.

Choose any subset of the words and delete **one turn per chosen
word**. Retain the dangling ports in their old rotations, without
pairing them. Use the components of the remaining turn graph as
vertices of a graph $T$. Include isolated vertices. The two ends
of each letter give one edge of $T$, loops allowed. Suppose $T$
is connected.

Let $h$ be sufficient for the following procedure.

1. Supply the letters of some spanning tree of $T$ and $h$
   further letters.
2. Using only uncut words, determine the rest. A word determines
   a letter if it has just one undetermined occurrence.

The number of systems admitting any such choice is bounded by
$$
                            C^B (2h-1)!!                          \tag{1}
$$
with the last factor interpreted as one for $h=0$. Arbitrary
bounded marks per incidence are allowed. Neither the number of
cuts nor the number of tree letters costs a factorial factor.

## The inverse

Encode the components separately. Each connected plane map with
dangling ports costs a linear number of bits. For instance add
marked degree-one ends for missing links and use the spanning
tree, positions of remaining ports on its contour, and a
noncrossing pairing. Retain the original directed turns and the
direction at each dangling port.

Root the chosen tree of $T$. At each component mark the end of
the parent letter, if present, and the ends of the child letters.
Use the order of these child ends in a fixed scan of the component
record to name the children. Transmit the components in that
tree order with linear cost for delimiters. The end at child
number $i$ is paired with the marked parent end in that child's
record. This is why the components must be sent before specifying
any names for the missing turn links. Pair the $2h$ marked
additional ends explicitly. For each of these and the tree
letters, allow one cyclic offset and a reversal bit. At degree
$d$ this costs at most $2d$ choices, exponential in the summed
degrees.

Recover the remaining pairs by the
[signed scan](signed-pole-pairings-for-triangular-free-presentations.md).
Mark the two turns leaving and entering the unknown occurrence
on each witnessing word. They are present since the word is
uncut. Start at a departure mark, following turns through
installed pairings until reaching an arrival mark. The two
marks give an actual paired occurrence, hence give the whole
registration with the orientation bit. Retry blocked scans
until finished. The existence of the specified procedure
ensures progress. A word witnesses at most once, and turns
from other words never enter this scan.

All missing turns are now forced. Starting at a dangling initial
port, traverse its letter, and then continue through links and
letters until reaching a dangling final port. Restore this one
link. There is no ambiguity since only one turn was removed on
this walk. This proves (1). It works even when two missing turns
had incident ports at the same vertex or when a cut word has
length one.


## Consequences for paths and interval grammars

In the [tree of open returns](closed-walks-and-a-tree-of-open-returns.md)
cut at each closing link of an open walk. The components are
exactly the specified local graphs. Thus $T$ there is recovered
by the procedure above. Arbitrary branching of the underlying
tree with no closed walks gives at most exponential inventory at
the literal length. For general $T$ one can always take
$h=|E(T)|-|V(T)|+1$. Only the letters still undetermined
after supplying a spanning tree and reading the closed walks
need be counted in $h$.

There is a stronger consequence for attempts to shorten the
intervals by using just the original positive words. In the
[gap tree](a-tree-on-the-gaps-of-static-intervals.md), take the
words
$$
                      x_a x_{a+1}\cdots x_b
$$
for the edges $\{a-1,b\}$ of the given tree on $0,\ldots,k$.
These alone kill the group, since they identify the prefix values
along a tree. They give connected plane turns with opposite orders
by using chronological order on each source and reverse order
on each target. At each gap the internal links form a parallel
bundle in opposite orders, and the closing links join these
components along the tree. The rotation at a common position
recovers chronology up to a choice of starting port.

Allow arbitrary acyclic definitions, each naming a directed path
of letters with matching endpoints, including inverse letters
traversed backwards. Regard $x_j$ as an arrow from gap $j-1$ to
gap $j$. A defined letter goes from the start to the end of its
defining path. Use one cyclic word for the definition, the path
times the inverse new letter. Replace each interval word by any
path on these arrows with the same two endpoints. This even
allows changes in the expanded words by free reductions and
insertions. Require only that the final turns give a connected
plane graph with compatible orders. Let $B$ include the definitions.

Then **the final inventory is at most exponential in $B$**, even
when the orders used at the end are chosen afresh. Indeed cut
each query at its closing turn. Every remaining link is internal
to one gap. There are at least $k+1$ components, since the original
letters occur and represent all gaps. There are at most $k+1$
since the original graph was connected and just $k$ links were
cut. Thus the components are the gaps. The original path is
a spanning tree of $T$, and every definition determines its new
letter in dependency order. Apply (1) with $h=0$. If the path
order is required, mark its tree and one end. Its vertex order
is recovered by traversal. Any original query orders readable
with $O(B)$ bits of marks still count at most exponentially.

This conclusion allows every path library with the indicated
endpoints, regardless of its abstract grammar complexity. It is
a restriction on the direct interval words. The paired two-list
words have additional occurrences and need a separate analysis.

[Inverse on signed definitions and anonymous cut components](verify_cut_turn_registrations.py)
