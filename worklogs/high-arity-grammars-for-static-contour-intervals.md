# Shared interval grammars below the binary-depth cost

The variable-arity refinement below gives the stronger static bound
O(K + q log log(K+4)), with only O(K) total local interval-library
stock. It does not solve lifetime filtering or the relative attachment
of those libraries to the sphere construction.

Let W be a fixed word of K occurrences, and prescribe q intervals of W.
An occurrence can carry an oriented material-edge label, but this lemma
is about words. There is a binary concatenation grammar for all the
requested words with

    O(K g + q(1+log_g K))

nodes, for any integer 2 <= g <= K. Its leaves are the original K
occurrences. Every internal rule concatenates two adjacent disjoint
intervals of W; every node therefore has a definite occurrence interval.
Repeated edge labels introduce no additional assumptions. Cyclic
intervals satisfy the same bound after splitting at one fixed origin.

## Construction

Build a balanced hierarchy on the occurrence positions. A node with
more than one position splits its interval into at most g consecutive
nonempty children of sizes differing by at most one. The height is at
most ceil(log_g K). Denote its ordered child words by X_1,...,X_d.
For every i <= j precompute the consecutive child-block word

    X_i X_(i+1) ... X_j.

The one-child words are already present. Extending the right end one
child at a time constructs all longer words in at most d(d-1)/2 binary
joins at this node. A hierarchy with K leaves and no unary internal
nodes has total child incidences at most 2K-2. Since d <= g, the sum of
these local costs is O(K g). In particular there is no need to pad to
a complete g-ary tree with as many as gK leaves.

For a requested interval, find the lowest hierarchy node containing
both its end positions. If it is a leaf there is nothing to build.
Otherwise the interval consists of a suffix of its first child, a
possibly empty consecutive run of whole middle children, and a prefix
of its last child. The middle run is already present. To obtain the
suffix, descend the unique path to its first position. At each level,
join the required child suffix to the precomputed run of all later
children. This requires at most one join per level. The prefix has
the symmetric construction. At most two further joins assemble the
query. Thus the additional cost is O(1+log_g K) per query. Shared query
subwords may reduce this count but are not needed for the estimate.

For q=O(K), take g of order sqrt(log K), with a minimum of two. Then

    number of grammar nodes = O(K log K / log log K).

This is a genuine unbounded improvement over O(K log K) nodes. It uses
the fact that the many queries share one fixed occurrence order; it
does not shorten arbitrary unrelated words at that cost.

## Linear stock with doubly logarithmic query length

There is a stronger choice of hierarchy in which the arity changes
with the interval size. At a node containing s >= 8 occurrences, set
d=floor(s^(1/3)) and split into d consecutive nonempty children whose
sizes differ by at most one. Stop at blocks of size at most seven,
where all literal subintervals are precomputed at constant cost per
occurrence. As before, precompute all consecutive child-block words
at each internal node, using at most d(d-1)/2 binary joins.

The total stock of these internal-node words is O(K), despite the
unbounded root arity. Here is an explicit amortization. Let
P(s)=s^(2/3), and let s_1,...,s_d be the child sizes. Since d >= 2,

    max_i s_i <= ceil(s/2) <= 9s/16,                 s >= 8.

Consequently

    sum_i P(s_i)
      = sum_i s_i / s_i^(1/3)
      >= (16/9)^(1/3) P(s).

Put delta=(16/9)^(1/3)-1 > 0. Since d^2 <= P(s), the local quadratic
stock cost satisfies

    d^2 <= (sum_i P(s_i) - P(s)) / delta.

Summing over all internal nodes telescopes: every internal child's
potential is subsequently subtracted at that child. The remainder is
the sum of the terminal block potentials minus P(K). The terminal
blocks partition the K occurrences and P(s) <= s for positive integer
s, so the sum is at most K. The small-block stock is also O(K).
This proves a linear total, including the child references and literal
leaves. No padding to a complete tree is used.

The depth is O(log log(K+4)). For s >= 8 the arity satisfies
d >= s^(1/3)/2, so a child has size at most 3s^(2/3). For s >= 729 this
is at most s^(5/6). Thus the logarithm of the current block size drops
by a fixed factor until it is below 729. Below that fixed threshold,
the balanced split into at least two children reaches size seven in
a bounded number of steps. The suffix/prefix construction above
therefore assembles each requested interval with O(log log(K+4))
further binary joins. The full static grammar has

    O(K + q log log(K+4))

nodes. Splitting cyclic queries at one fixed origin changes only the
constant.

The same amortization applies to the genuine local balls in the
[cyclic-polytope interval library](cyclic-polytope-library-for-contour-intervals.md).
The ball for a node with d children costs O(d^2) tetrahedra and contains
every child-block shortcut and its fan disk. Hence the SUM of the
sizes of these separate local balls is O(K); the constant-size
terminal libraries add O(K). The later
[linear hierarchy ball](linear-ball-for-a-hierarchy-of-contour-intervals.md)
now supplies actual recursive attachments using unused root ports
in lower cyclic balls. It retains monotone physical interval paths
and embedded comparison disks at the same O(K) stock cost. Attaching
overlapping query lanes with their prescribed banks is still absent.

## What is still geometric

The [master-contour theorem](shared-vertical-walls-for-annular-exchanges.md#one-master-contour-for-all-exchanges)
gives intervals in a word whose occurrences are also filtered by their
birth or expiry times. Their contents are not generally intervals of
the unfiltered word. The present lemma applies directly only when the
surviving word is fixed. A varying block state needs its own sharing
argument; treating every version as an independent static word can
erase the saving.

Moreover a grammar node is not an available physical shortcut. To use
this bound for the sphere construction, the relative three-dimensional
replacements must realize shared nodes with the actual bank orders and
outside face maps, at a uniform cost per node or another comparable
total cost. An arbitrary pointer from a row to an abstract grammar node
has no such geometric justification. Rectangle replacements currently
leave true loop helpers, and the working-forest contraction does not
remove those loops. Both lifetime sharing and this material realization
remain open. No sphere count is concluded from the word lemma alone.

Root proved both hierarchy constructions, the fixed-arity child-incidence
bound and the variable-arity telescoping bound. The improved static
target is O(K + q log log(K+4)) grammar nodes with O(K) local-ball stock.
Its intended use is a complete sphere construction below m log m
retaining factorial-scale information; that geometric implication has
not been established.

The routing agent independently checked the cube-root refinement:
the child-size bound gives the stated positive potential increment,
the terminal-block sum is at most K, and the fixed-power shrink above
a fixed threshold gives doubly logarithmic depth. This audit concerns
the static grammar and sum of local library sizes only.
