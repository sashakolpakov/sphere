# One contour from the registration rows of the flag mother

Use the [link model](linear-decoder-for-cubic-parity-pruning.md) with
at most three ports per site. Fix the links and count the possible
registrations of the sites in pairs, including their port correspondences.
There are \(n\) pairs. Take the signed matrix with pairs as rows and
alternating circuits as columns. Assume full row rank over a field. This
includes the binary version with unsigned counts.

Here is a reduction using one local bypass per site. It allows the
same bypass to be traversed arbitrarily often when reading an unknown
registration. Only one global ordering problem remains per block.

## The ordering problem

The known input is a collection of paths with \(2t\) endpoints in total.
Each path has an ordered list of positions, possibly empty. Every endpoint
owns one distinct position on some path. There may also be positions
without owners. Choose an orientation of each path, supplied by a bit.

Choose a **cyclic order of the paths**. Match each exit to the next
entrance, including the closing step. In the concatenation of the lists,
the corresponding pairs of owned positions must be noncrossing. Pair all
the unowned positions too, with no interlacing in the combined matching.
An additional bit per position and a marked start give the entire
matching once the cyclic order is known, by ordinary parenthesis reading.
The start may always be put between lists. If \(t=0\), there is instead
one known circle of positions and no order to choose.

**Reduction.** At a cost of \(O(n)\) bits, the full registration reduces
to a succession of these problems of total size \(O(n)\). There is no
need to name the blocks, supply their processing order or charge the
lengths of the earlier bypasses. In the binary case one can additionally
require the incidence test below in each problem. Thus a uniform exponential bound on
the number of passing orders, in the combined size of endpoints and
positions, suffices for an exponential bound on all registrations of
full row rank. In particular the
[flag mother comparison](forward-queues-in-the-flag-mother.md) then
gives the exponential upper bound at the original index. This is a
sufficient test. The reduction alone gives no such uniform bound on
the cyclic orders.

## Reading the blocks

Select a nonsingular square minor on all rows and mark its ports. Fix a
perfect matching in its nonzero pattern. Contract matched row-column
pairs and draw an arrow from the row class to the column class for
**each occurrence**, including repetitions with zero total coefficient.
Take the strongly connected components. The square diagonal blocks
are nonsingular by block triangularity. Mark each selected port internal
if its row and column are in the same block, and external otherwise.
Also record the bounded port permutation at each site.

A column of a block uses only its own rows and rows of predecessor
blocks. Suppress the predecessor registrations by following their
actual crossings through the links. This gives fixed links on the
internal ports of the block. Each column still has an internal
occurrence. The signed circuit counts on the internal rows are the
same as in the diagonal block.

The graph on all sites of this block, with the new fixed links as
edges, is connected. Indeed the indicator of a component
has a difference across each registration, in the source minus
destination convention. The vector of differences annihilates every
column by telescoping around it. Nonsingularity forces all differences
zero. Each row thus lies in one component, as does each circuit.
Strong connectivity forces a single component.

This is also a discovery rule for the decoder. Starting at an
uninstalled site, traverse all internal links in its putative block,
using installed crossings en route. Abort if a link reaches an
uninstalled external port. If the traversal closes, it is the whole
true block. In fact each successful trace belongs to the projected
links above, since installed sites have so far been removed in whole
blocks, and a link of the projected block cannot need any internal
crossing of another block. The connectedness just proved prevents a
proper closed subset. A minimal remaining block always succeeds.
Use a deterministic first success. The argument inducts without
requiring that all predecessors of the block chosen have already been
decoded.

## A tree with one edge per row except one

Mark a single seed row in each block, at both its sites. These two
sites find each other within the discovered block. A singleton block
is now finished. In a larger block of size \(m\) every row and column
has at least two distinct neighbours. In fact every nonempty proper
subset \(I\) of its rows sees at least \(|I|+1\) distinct columns. It
sees the matched columns and at least one more by an outgoing arrow
within the strongly connected block.

On the \(m\) columns choose a tree using each nonseed row once as an
edge joining two of its neighbouring columns. Here is an elementary
existence proof. There are \(m-1\) sets of neighbours and any nonempty
subfamily has union size at least one more than its cardinality. If a
proper nonempty subfamily is tight, choose its tree by induction,
contract its union to one point, and use induction on the remaining
sets. A subfamily meeting the contracted set keeps the inequality by
applying it to its union with the tight subfamily. If there is no
proper tight subfamily, take any edge from one set and contract its
two points. Each remaining nonempty union loses at most one point,
which the strict bound allows. The assertion for one set is immediate.

For each tree edge designate the two corresponding crossings, choosing
one occurrence each. Replace the two crossings by joining their two
ports **at each site separately**. Record these local joins on the
sites. The remaining crossing at a three-port row is called free.
At the seed keep all actual crossings. The resulting alternating
system is one circle. Indeed, in any order the next tree edge joins
two circuits in different current components of the forest, and
either way of joining them makes one circuit.

Every nonseed site contributes one position, namely its local join.
The two positions of the same row are paired. This pairing is
noncrossing on the circle. To see this, reverse the operations in any
order. Each reinstatement must split one circle, as there are exactly
\(m-1\) operations and \(m\) final circuits. If two pairs interlaced,
reinstating the first would separate the two positions of the second.
Reinstating the second next would therefore merge circles.

Cut out the free crossings. The remainder is known from the local
joins, fixed links and seed. Its free port at any site owns the
position at that same site. A pair of owned positions comes from the
registration at the two ends of a removed free crossing. A pair of
unowned positions comes from a row with two internal ports. This
is exactly the stated ordering problem, and the recovered positions
identify all the registrations. If desired, require each reinstatement
to split and check all local port instructions directly.

For the bit count, a block of size \(m\) has \(2(m-1)\) positions and
at most \(2(m-1)\) endpoints. Local marks cost a constant per original
port. Whenever an order needs to be supplied, send its index among the
eligible orders on the discovered input. All costs add even when the
next input depends on the order just read.

## The binary test on the gaps

Over \(\mathbb F_2\) choose a seed having three internal occurrences
in any nonsingleton block. Otherwise all rows have two and the
all-ones vector is in the kernel. Number the faces of the noncrossing
matching by the final circuits. The tree has one vertex per face
and each chord joins its two incident faces. These statements also
follow by splitting circles one chord at a time. An assigned free gap
lies in the face where its remaining crossing is read. Mark the seed
crossings in their actual positions too.

A nonseed row has ones at the endpoints of its tree edge, toggled at
its assigned gap face if it has one. The seed row is the parity of
its three marked faces. To check rank, root the tree anywhere. For a
chord \(f\) let \(I_f\) be the contour interval on the side away from
the root. For chords \(e,f\) with owned positions, set
\[
 J_{ef}=[\text{the gap assigned to } e \text{ lies in }I_f],
 \qquad s_f=\#\{\text{seed marks in }I_f\}\pmod2 .
\]
The exact nonsingularity test in this block is
\[
                   I+J+\mathbf 1s^{\mathsf T}
                   \quad\text{invertible over }\mathbb F_2.
\]
Indeed use the constant vector and the indicators of the subtrees
cut off by all edges as a column basis. Edge endpoints evaluate to
the identity on subtree columns. The seed evaluates to one on the
constant column. Subtract its row from every three-occurrence nonseed
row, then remove the two-occurrence unit rows and their columns. The
remaining matrix is the one displayed. In the cubic case with three
internal occurrences per column as well, each face has exactly three
incidences in the total of chord sides, free gaps and seed marks.

[Replay, tree and interval checks](verify_one_contour_registration.py)

The rank condition matters even for lists of length two. Put the
positions owned by each entrance and exit on their own path, in that
order. Every cyclic order gives noncrossing pairs around the gaps.
With the common outside face as root, the matrix \(J\) is the identity,
so the test has rank at most one regardless of the seed marks. Thus
merely counting noncrossing orders would already allow
\((t-1)!\) on this input.

## Decoding a batch with one additional free crossing

There is another way to use the bypasses which does give a linear
record without asking for any path order. Here use trivalent rows
and binary witnesses. At each row choose one aligned free crossing
and join the other two ports locally at each site. For a target
row \(i\) suppose a union of complete circuits has odd count at
\(i\), even count at the other active rows, uses the free crossing
of \(i\), and uses the free crossing of **at most one** other
active row. Call this a qualifying witness.

**Batch lemma.** With \(r\) active rows one can install all rows
having qualifying witnesses, possibly with some extra rows, in
\(O(r)\) bits, regardless of the lengths of their witnesses. The
witnesses and their order are never supplied. If the free choices
can be made afresh at each stage so a fixed positive fraction of
the remaining rows qualify, the total cost is linear.

The fixed links may include paths through already installed
registrations. The local bypasses give paths matching the free
terminals by a known involution \(R\), and possibly circles. First
install every actual pair of sites whose free terminals meet by
\(R\), continuing until no such pair is left. To do this, keep
a bit on each current edge of \(R\) for whether it is such a pair.
Take a deterministic first success and update the bits on the
changed edges. An installation only changes transitions at two
sites and thus changes a bounded number of terminal edges.
At most \(O(r)\) bits in all are needed. The remaining witnesses
still work, since actual crossings preserve every union of circuits.

On the remaining fixed paths and circles mark a link by one if
it belongs to the witness of a qualifying target \(i\). At any
site of a row not using its free crossing the two bypass ports
have equal bits. The same holds at \(i\), by odd parity. There
has to be an additional row \(j\) using its free crossing, since
otherwise the two terminals of \(i\) would meet by \(R\). Exactly
at the two bypass positions belonging to \(j\), the bit changes.
Exactly the four terminals of \(i,j\) have bit one.

If the two changes are on distinct paths, each path has exactly
one marked terminal and the other two marked terminals meet
by \(R\). This last pair consists of one terminal from each
row, say \(x\) at \(i\) and \(y\) at \(j\). From \(x\) follow
\(R\) to \(y\), then take either end of the path containing
the bypass position of the site at \(y\). One choice reaches
the other terminal of \(i\), or reaches the other terminal of
\(j\), from which one more such choice reaches the other terminal
of \(i\). Thus a mark at \(x\) and a bounded choice suffice.

If both changes are on the same path or circle, \(R\) matches
the four marked terminals internally. With direct pairs already
removed these form a four-cycle under \(R\) and the true pairing.
It suffices to record the two bypass positions of \(j\) as a
pair within their path or circle. This gives the two sites of
\(j\) and their \(R\) neighbours are the two sites of \(i\).

Use just one such record per participating four-cycle. On any
one path or circle all the recorded pairs are noncrossing.
Indeed, use the witness of one of them. At both sites of any
other recorded pair on it, the bypass values are constant through
the site and equal at the two sites. This is because the other
pair belongs to a disjoint four-cycle and the bits are constant
across actual crossings. Alternation with the first pair would
put the two positions on opposite sides of a bit change. The
records therefore take one bitmap and parentheses, with a
deterministic cut on a circle. All these marks and bounded
choices can be read simultaneously on the same frozen state.
This proves the batch lemma.

The one-additional-crossing hypothesis is a restriction. Full
binary row rank supplies unit witnesses, but their restrictions
to the free crossings can have large support.

A simple family illustrates the difference between witness length and
this batch cost. Let \(r\) be even, number the rows from zero and their
two sites by signs. Join the free terminals of rows \(2a,2a+1\) in
each sign separately. Along one of these paths put all the bypasses in
the order
\[
       0^+,1^+,\ldots,(r-1)^+,(r-1)^-,\ldots,1^-,0^-,
\]
with corresponding bypass ports in reverse order at the negative
sites. All other paths have no internal positions. This describes the
fixed links, with each position representing a local join.

For target \(i\), use the other row in its consecutive pair as \(j\).
Give the four terminals of these two rows bit one, all others zero.
Extend along the paths, flipping at both positions of \(j\) only.
This is consistent on the paths and across true crossings by nesting
and the specified port order. It supplies every binary unit witness,
so the matrix has full row rank. The displayed witnesses use
\(\Theta(r^2)\) links in total, and no direct terminal contact is
initially present. The noncrossing part of the batch costs only
\(O(r)\) bits. The example concerns these particular witnesses,
without a lower bound on the cost of other decoding methods.
