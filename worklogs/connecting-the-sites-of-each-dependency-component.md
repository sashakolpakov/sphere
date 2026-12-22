# Connecting the sites of each dependency component

In the [flag mother](one-free-involution-in-the-flag-mother.md)
$\Gamma=A_4*_{C_3}S_3$ fix the balanced $A,B$ on $2q$ names.
Suppose only the binary test has full rank, and $C$ is a perfect
matching compatible with each fixed permutation. Choose the two
trees as in the [path test](path-queries-in-the-flag-mother.md).
For each strongly connected component $S$ of the opposite-path
dependencies write $m_S=|S|$, counting pairs, and put
$$
                         B_*=\sum_S m_S\log_2 m_S.
$$
The number of matching actions admitting a tree choice with
$B_*\le L$ is at most
$$
                              2^{O(q+L)}.                         \tag{1}
$$
In particular a bounded mean of $\log m_S$ at a random pair
suffices for an exponential bound. There may be linearly many
disjoint cycles of dependencies. Neither membership nor order
of the components is supplied. The proof uses the two known
rotations and does not need the compatibility test on $A,B$.

## A connected graph on the individual sites of a component

Use the red and blue trees and the directed dependencies of
[the path queries](path-queries-in-the-flag-mother.md). Take the
strongly connected components in dependency-first order. Thus
an edge of a component $S$ depends only on edges of $S$ and on
earlier edges. Fix $S$ temporarily, and contract the earlier red
tree edges in $T_A$ and the earlier blue tree edges in $T_B$.
No contraction of an edge of $S$ is allowed in this step.

The projected path of a blue pair of $S$ runs through red edges
of $S$ only. The same holds with the colours exchanged. A
projected path can be empty. Build a graph $J_S$ on the **two
distinct sites** of each pair of $S$. For each blue pair, start
at its blue site and follow its original route in $T_A$ to its
other blue site. At every red edge of $S$ encountered, cut the
route just across that edge, leaving a terminal on either side.
Use the site of that red edge on the corresponding side as the
name of the terminal. Add a link between the two terminal sites
of each resulting stretch, including the original blue sites at
the two ends. Thus a path using $k$ red edges of $S$ gives $k+1$
links. With no such edge the sole link directly joins the two
blue sites. Do the same for red pairs and $T_B$. Each stretch
uses only earlier tree edges internally. In particular, distinct
links can be marked as pairs of individual strands at the cut
incidences, or as strands ending at the original leaves. There is
no link across the cut itself.

**Lemma.** $J_S$ is connected.

First the binary gradients of the two contracted trees restricted
to $S$ are complementary. To see this, assign a bit to each
original tree edge by taking differences of vertex values on
that tree. On each bank the edge bits are arbitrary and determine
vertex values up to a constant. The original equation for a pair
is then its edge bit plus the sum of the bits along its opposite
tree path. These equations make a nonsingular square matrix over
the binary field by the full rank assumption. It is block lower
triangular in the chosen component order. In the diagonal block
at $S$ the sums therefore use precisely the projected paths and
the block is nonsingular. In particular, a vector on $S$ whose
sum is zero on every projected fundamental cycle in either bank
must vanish. These cycles consist of the non-tree pair and all
the tree pairs along its projected path, and their indicators
are just the rows of this diagonal block.

Give the sites arbitrary bits constant along the links of $J_S$.
On each pair take the sum of the two site bits. The resulting
vector has sum zero along each projected fundamental cycle.
Indeed on the original route each site of that cycle occurs
once as a terminal of a stretch, and each stretch contributes
two equal bits. Thus all pair sums vanish. Applying this to a
component indicator of $J_S$ shows that the two sites of each
pair are in the same component. Starting with any pair, its
stretches now put every pair on its projected path in the same
component as well. This includes every dependency within $S$.
Strong connectivity proves the lemma.

Choose a spanning tree of $J_S$, retaining one witnessing stretch
for each of its $2|S|-1$ links. All its terminals are original
leaves or cut incidences of $S$ itself, and all its internal
tree traversals are earlier. Over all components there are fewer
than $2q$ selected stretches, even if some original routes contribute
many of them. The selections require no identification of
terminals across a missing tree edge.

## Marking a strand in an unknown edge

Use the [trivalent expansion and labels](path-queries-in-the-flag-mother.md#local-labels-for-a-noncrossing-matching)
in each bank. For a selected stretch mark its two terminal sites.
At an original leaf there is just one strand. At a cut incidence
mark the rank of the strand on that port of the trivalent vertex,
counted from the nearer end of the ordered list, and which end to
use. Ranks start at one. A single site can have many marks. The
two incidences of an unknown edge are treated separately.

The log cost of the ranks is $O(q+B_*)$. To prove this, write
$R_S$ for the largest rank marked for $S$, including a default
one. We claim
$$
                         \sum_S\sqrt{R_S}=O(q).                   \tag{2}
$$
Retain one witness achieving each maximum greater than one.
Each is a tree edge of $S$ in one of the banks. In particular
**the witnesses have distinct priorities**, using the previously
chosen total order of components. The strand witnessing a maximum
never traverses a later witness, because it belongs to a pair
of $S$.

Recall the light port and its load $t_v$ at each trivalent vertex.
We have $\sum_v\sqrt{1+t_v}=O(q)$, by charging each leaf of a smaller
branch of size $s$ the amount $\sqrt{1+s}/s$ with geometrically
increasing sizes along its path. An edge light at one end has
rank at most that load even at its other end. These witnesses
therefore satisfy (2).

For the remaining witnesses use the paths of trivalent vertices
linked by edges large at both ends. Give vertex $v$ weight
$w_v=1+t_v$ plus the loads at any large ports ending the path
there. Each such extra port meets a leaf or a light port across
its edge. Thus $\sum_v\sqrt{w_v}=O(q)$ over all paths.

Split each path recursively at its latest witness edge, stopping
when no witness remains. At a split let $L',R'$ be the sums of
weights of the two resulting subpaths. The witnessed strand must
exit the large-port path **on each side** before any previous
split, as those edges have later priority. Therefore
$$
                             R_S\le\min(L',R').
$$
Indeed if the strand exits at a light turn it is within $t_v$
of one end there, and moving back to the witness increases its
distance from that end by at most the intervening light loads,
with list ends transported through reversals. Exit via the end
of the whole path costs at most the extra load included there.

The sum of the square roots of these minima is $O(q)$.
At a split of smaller weight $M$, charge $w_v/\sqrt M$ to each
vertex on that side. Upward through splits where it is charged,
$M$ starts at least at $w_v$ and at least doubles. Its total
charge is $O(\sqrt{w_v})$. This proves (2).

There are at most $4m_S$ marks for $S$, so the claimed log cost
now follows from
$$
 m_S\log_2(1+R_S)
     \le 2m_S\log_2 m_S+O(\sqrt{R_S}).
$$
For instance use $\log(1+x)\le x$ with $x=\sqrt{R_S}/m_S$.
List lengths in site order cost only $O(q)$ by unary coding.

## Queries between two specified strands

In the sampling part of the [path lemma](path-queries-in-the-flag-mother.md#sampling-the-third-turn)
use weight $1+t_v$ increased by the largest marked rank at
a port at $v$, or zero extra if none. This increase is only
for the samples, independent of the weights proving (2).
The cost of larger sample thresholds is $O(q+B_*)$ by the
rank estimate. A query now starts and ends at either a leaf
or the specified rank and end on the **near** side of a
missing edge. The path must be known between those ports.
It may not use a missing edge.

Use the same intervals as for a leaf query, with known
boundary loads when available. For a marked cut port on the
boundary we do not assume the load at the other end is
available. If the port itself is light, its stored load
suffices. In an overflow interval each boundary is either
an ordinary light turn or a specified rank at a large port.
With $W$ the sum of increased weights, all true through
counts exceed $6W$ as before. The starting and final ranks
from the specified ends are included in the budget $W$,
as are all changes coming from light turns. For a strand
tracked from one end the rank from that end never exceeds
$W$, so it cannot match a requested small rank at the
opposite end. At the same end the exact ranks are compared.
This also works for a single vertex with both large ports
specified. Thus replacing the unknown through counts by
ones with minimum $6W$ still answers the query correctly.

## Decoding without the component order

Give the two colours of sites, the trivalent labels and selected
marks in the known site order in the two banks. Give at each site
its pair number in $1,\ldots,m_S$, with numbers distinct only
within $S$, and the value $m_S$. This uses $O(q+B_*)$ bits.
The trees themselves are initially missing all their coloured
edges. As in the original path decoder, the expansion along each
cycle of $A$ and $B$ is known.

Maintain that every installed component is complete and all
installed pairs are correct. For each bank try the marked
terminal queries between distinct uninstalled sites whenever
the intervening path is known. Place a link between sites on
a positive answer. Every such link stays within one true
component. In fact both marks are on the same original strand,
and a strand of a pair of $S$ was marked only at sites of $S$.
This argument needs no knowledge of the strand beyond the
queried path.

As soon as a connected set of found links has $2m_S$ distinct
sites, using the size on any one of them, it is a whole component.
The two copies of each local number now give the actual pair.
Install all these tree edges on their respective sides and
remove all marks of this component from future queries, retaining
the vertex labels needed on paths. Repeat. Some component is
always ready if any remain. Indeed take the earliest missing
one in the original order. Every chosen stretch in its spanning
tree uses only earlier edges internally, so all are found. The
count (1) follows.

[Checks of marked paths](verify_marked_paths.py) · [Checks of the component links](verify_port_connect.py).

The [alternating chain](one-dependency-component-in-every-tree-colouring.md) has a single component in every tree colouring, so the component sum in (1) can be $q\log_2 q$ even with the full group test.
