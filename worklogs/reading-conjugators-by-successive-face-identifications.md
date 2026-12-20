# Reading conjugators by successive face identifications

Use the [two noncrossing orders](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md).
Fix $U,X,S$ on $n$ sites, with $U$ full, both $X,S$ noncrossing in
$U$ and $\langle X,S\rangle$ transitive. Let $g=c(X)=c(S)$,
$F=S X^{-1}$ and vary $V$ with
$$
                VS=XV,\qquad c(V)=g.
$$
There is one label $h_i$ per $F$-cycle, with $h_0=1$. The test uses
$$
           h_i^{-1}h_{Ui}=h_{Vi}^{-1}h_{UVi}.                    \tag{1}
$$
The equations omitted on a spanning tree follow from the other
equations, so here one may use all sites.

## A counting bound

Use the $F$-cycles as vertices. There is one directed edge $i$
from the vertex of $i$ to the vertex of $Vi$. Group the edges
by the $S$-cycles of their source names. For a count allowing $p$
seeds use this procedure.

* Install all edges of $p$ chosen $S$-cycles.
* Whenever an uninstalled cycle contains an edge whose two ends
  are already in the same connected component, install the entire
  cycle. Use undirected connectivity throughout.

Count the $V$ for which some such procedure ends with all vertices
connected. Then all cycles can be installed. For an absolute $C$
the number is at most
$$
                               C^n p! .                           \tag{2}
$$
In particular the same exponential bound holds with at most
$O(n/\log n)$ seeds. No order of installation is needed as input
to the decoder.

At $p=0$ this is exactly the successive cancellation method that
matches $h_i$ with $h_{Vi}$ or $h_{Ui}$ with $h_{UVi}$ in (1) and
deduces the other equality. Indeed $h_{Ui}=h_{Si}=h_{Xi}$ and
$VS=XV$, so (1) states that
$$
                        h_{Vi} h_i^{-1}
$$
is constant on the $S$-cycle. One match gives all the matches there.
The connected outcome at $p=0$ kills the group. Conversely any
sequence using these cancellations to identify all labels can be
accelerated by installing the whole cycle immediately. At $p>0$
the seeds are information supplied in the count. Installing them
need not be justified as a deduction in the group.

Every pass has connected full edge graph, since otherwise arbitrary
labels constant on each component satisfy (1). Estimate (2) does
not assume that all passes follow from the displayed cancellations.

## The plane graph with known rotations

For a directed edge $i$ write its two ports as $a_i$ at the source
and $b_{Vi}$ at the target. Around a vertex read the pairs
$a_i,b_i$ in $F$ order. These rotations are known even before
choosing $V$. Following a link and then a rotation gives $FV$
on the $a$ ports and $V^{-1}$ on the $b$ ports. Since
$FV=SVS^{-1}$ and $c(F)=n+2-2g$, the connected graph has
$$
         c(F)-n+c(FV)+c(V)=2.
$$
Thus the rotations are plane. This holds for every candidate of
the count, including those with positive seed cost.

## Witnesses and the spanning tree

In one successful order choose a witness edge for every nonseed
$S$-cycle, with both ends already connected when that cycle is
installed. Also choose a spanning tree by taking exactly the
edges joining distinct components as each cycle is installed.
The tree contains no witness. At each installation all earlier
connectivities are already realized by earlier tree edges.

Mark the tree edges at their source ports and both ports of every
witness without specifying their pairing. Supply one aligned pair
of ports per seeded cycle. Specifying the two sets of $p$ ports
costs at most $2n$ bits and their matching costs $p!$ choices.
A known pair $a_i,b_j$ determines $V(S^t i)=X^t j$ for the
entire cycle. This applies to each witness as soon as it is read.

Maintain a partial plane graph of just the tree edges already
processed and the witnesses already read. Keep unused ports in
their rotations. In particular determining the whole assignment
of an $S$-cycle does not draw all its edges in this graph.
At each step process a known unprocessed tree edge, choosing
for instance the least source name. After every step read
**all** witnesses internal to the new component. Initially
read all witness loops at individual vertices.

This deterministic scheduling suffices. If it stopped before all
cycles were known, consider the first unknown cycle in the
original successful order. All earlier tree edges would have
been processed, so its witness would already have been read.
The original order is used only to prove progress.

## Coding the new internal witnesses

In each component use the cyclic lists of unused ports on its
face boundaries, with the single cyclic list at an isolated vertex.
Call these lists contours. Only the still unused witness ports need
be counted for the codes. The positions of the other ports,
including those needed for further tree joins, are kept as well.

An edge within a component must have its ends in one contour,
and adding it splits that contour. This follows from the plane
equality on the enlarged connected subgraph. An edge joining
distinct components concatenates the two involved contours,
cut at its ports. These are the two possible circuit operations
on adding one edge. In particular pairs on a common contour
cannot alternate. Initially the witness loops are encoded by
marking their endpoints and giving a noncrossing parenthesis
code at each vertex, using $O(n)$ bits altogether.

Immediately before a tree join, no unread witness is internal
to either component. Thus each newly internal witness runs
between the two joined contours. In their concatenation it
separates the two known joining gaps. Read these witnesses
recursively.

* Give a stop bit if none remain in this contour. Otherwise
  select any one of them. Let $a,b$ be the numbers of unused
  witness ports on the two resulting contours, excluding the
  selected pair. On the side with the smaller count there is
  exactly one of the two distinguished gaps.
* Name that gap with a bit. Count the unused witness ports
  strictly between it and the selected endpoints in the two
  directions. These two nonnegative integers sum to
  $\min(a,b)$. Give them by a prefix code of total length
  $O(1+\log(1+\min(a,b)))$, for example coding each integer
  plus one by unary binary-length followed by its binary digits.
  Counting from the gap now gives the two endpoints exactly.
* Insert the chord, reading the corresponding $S$-cycle. Each
  child contour retains one old distinguished gap and gets
  one new gap at the chord. Recurse on both in a fixed order.

Indeed each remaining newly internal pair lies wholly in a
child contour by noncrossing. Within that contour it still has
one end on each original list, so it separates the inherited
gap from the new gap. This remains true when a list has no
other witness ports. External witness ports interspersed among
the selected ones are counted in the distances. They never
need to be marked separately as external. The number of
recursive calls is linear in the numbers of joins and witnesses.

## Summing the code lengths

Take base-two logarithms. Use potential
$\sum \log(1+t)$ over contours with $t$ unused witness ports.
On a split its increase is
$$
             \log\frac{(1+a)(1+b)}{3+a+b}
                   \ \ge\ \log(1+\min(a,b))-\log 3 .
$$
On a tree join the drop is at most $\log(1+\min(A,B))$,
where $A,B$ are the total **original** witness port counts in
the two components, since the two contour counts are at most
those weights. The sum of these drops is linear. In fact
$$
 \log(1+\min(A,B))\le
  1+\log(1+A)+\log(1+B)-\log(1+A+B).
$$
These latter differences telescope over the tree joins, and the
sum of initial vertex weights is at most $2n$. The contour
potential is always between zero and $2n$. The total split
code length is therefore $O(n)$, proving (2).

[Checks of rotations, scheduling and decoding from the two distances](verify_successive_face_identifications.py)
