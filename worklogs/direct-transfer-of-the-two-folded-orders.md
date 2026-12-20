# Direct transfer of the two folded orders

There is a shorter transfer in which **any permutation of the
interior positions** is available. In the
[two folded orders](two-folded-orders-for-a-matching-of-odd-and-even-positions.md)
take any $d\ge1$, not necessarily odd. Take any permutation $f$ of
$0,\ldots,d$ preserving $\{0,d\}$ as a set. Choose independently
for each interior position how its two visits are sent to the two
visits of its image.

For clarity here is the whole test. Number visits cyclically by
$i\in\mathbb Z/(2d)$, write $L i=i+1$, $Ui=-i$, and put
$v(i)=\min(i,2d-i)$ using representatives from 0. Thus $v$ gives
the position at a visit, and $U$ exchanges the two visits where
there are two. The chosen map of visits is a permutation $\alpha$
satisfying
$$
               v(\alpha i)=f(v(i)),\qquad U\alpha=\alpha U.
$$
At each visit of each of two circles put two successive intervals
of slots, allowing either to be empty. Pair the intervals between
circles as follows, identifying slots within each pair in **reverse
order**.
$$
  (i,1)\longmapsto (\alpha i,1),\qquad
  (i,2)\longmapsto (U\alpha i,2).
$$
The slots at $i$ on the first circle have label $Z_{v(i)}$,
and on the second $Z_{f^{-1}(v(i))}$. Thus the two occurrences
of each slot agree. This also gives exactly the original test for
an odd-even matching exchanging the endpoints. The four old slots
of a block flatten into one interval since their order and every
individual expansion order are both reversed.

Take a noncrossing perfect matching on each circle of slots.
On each alternating cycle read the labels once in alternating
signs starting positive with a first-circle step. Require that
the resulting relators with $Z_0=1$ present the trivial group.
Write $M(d,l)$ for the number of distinct $f$ admitting a pass
with $l$ slots on each circle. For an absolute constant $C$,
$$
             M(d,l)\le C^{d+l} S_{40d+4l}.                       \tag{1}
$$
For $n=N+1$ and $d=8n+1$, one also has
$$
             S_N\le C^N\sum_{l\le 5d/2}M(d,l),                  \tag{2}
$$
even using at most six slots per interval on the right.
In particular the new test with these length restrictions is
equivalent for unbounded logarithmic rate to the unrestricted
sphere count.

## Two circuits and their walks

Use two vertices 0 and 1. Orient $4d$ edges from 1 to 0. In
order at vertex 0 write the edges as
$$
                  \ldots,A_i,B_i,A_{Li},B_{Li},\ldots .
$$
Use the same list of **places** at vertex 1. The edge $A_i$ goes
to place $A_{\alpha i}$ and $B_i$ to place $B_{U\alpha i}$ there.
Use a turn for every adjacent pair in each listed circuit. Across
each edge match its predecessor turn to the successor turn at
the other end and vice versa. This pairs occurrences and hence
defines closed walks. There are two occurrences per edge.

Write $\pi=LU$ and $t=\alpha^{-1}\pi\alpha$, both fixed-point-free
involutions. A turn $A_i$ to $B_i$ at 0 continues from place
$B_{U\alpha i}$ to place $A_{\pi\alpha i}$ at 1 and returns
to $A_{t i}$ at 0. The other type of turn $B_{L^{-1}i}$ to $A_i$
at 0 continues from place $A_{\alpha i}$ to place $B_{\alpha i}$
at 1, returning to $B_{Ui}$ at 0 with successor $A_{\pi i}$.
Thus the walks are exactly
$$
 \begin{array}{ll}
 A_i B_i^{-1} A_{t i} B_{t i}^{-1}, & \text{one per }t\text{ pair},\\
 B_{L^{-1}i} A_i^{-1} B_{Ui} A_{\pi i}^{-1},
                       & \text{one per }\pi\text{ pair}.
 \end{array}                                                       \tag{3}
$$

There are two sides of the circuit at each vertex. The side
between predecessor and successor in the rotation at each end
corresponds to the same side at the other vertex, since the
two old occurrences exchange roles and the edge-end orders
are opposite. On this side add $A_iB_i^{-1}$ for one $i$ in
each $t$ pair. At 0 the turns are adjacent. At 1 they form a
subset of the matching of places $A_j$ to $B_{Uj}$.
This is noncrossing. The fixed visits use adjacent places
and the two chords at each other $U$ pair nest, with distinct
pairs nested by the reflection. Reserve the other side at both
vertices for the two input matchings. The slots expand in reverse
orders across an edge as specified above. Each local graph is
connected by its original circuit. Each new turn splits a circuit
of the rotation followed by turn reversal, so both local graphs
are plane.

## The resulting group

The added digons and the first family of (3) give $A_i=B_i$
everywhere. In the second family use $L^{-1}=U\pi$ and put
$W_i=A_i^{-1}A_{Ui}$. Then the second word is one exactly when
$$
                   W_i=W_{\pi i}^{-1}.
$$
This holds for both indices of the pair. Also $W_{Ui}=W_i^{-1}$,
and $W_0=1$. Since $\pi U=L$ is full, all $W_i$ are one.
Conversely taking $A_i=B_i=Z_{v(i)}$ satisfies every word of
(3) and every added digon. These identifications therefore
leave precisely the position letters. The tree edge $A_0$
pins $Z_0$. The unused-side walks switch between vertices and
read exactly the prescribed alternating words.

The total length is $8d$ in (3), $2d$ in the digons and $l$
in the given slots. The
[signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
gives size $40d+4l$. To recover $f$, identify the two vertices,
mark the walks of (3) among all walks and give an initial place
and direction on each of the two resulting circuits. Then
the edges read off $\alpha$, determining $f$. These bounded
marks per occurrence and the at most 48 readings are absorbed
by (1).

## One copy of the staggered triples suffices

Use the [three-occurrence template](three-occurrences-per-variable-in-the-free-mother.md)
with $n$ sources, $n$ targets, and $b\le3n$ neutral slots. Reverse
the whole second circle, starting at visit $d$. Put $R(u)=d-u$.
In these coordinates positions now transfer by $g=Rf$ and the
order inside each interval agrees. At the interior positions of
the path use the groups of four
$$
                L_j,M_j,R_j,V_j\qquad (1\le j\le 2n)
$$
in order, with $V_j=4j$. Take $g$ on the source $V$ positions
to be the prescribed registration to the targets, and on the
target $V$ positions the increasing bijection back to the sources.
Fix everything else. This defines $f=Rg$, preserving the endpoint
set. Use the two increasing traversals for the template. Put
the neutral slots at $M_j$ and the triples at the prescribed
$V_j$. The two matchings are unchanged there.

Here are the extra two-letter equalities, using one slot per
endpoint matched in both circles. Call the unoccupied $V$ positions
in either list dummy positions. They correspond in order. Join
zero and the dummy positions in order on the two decreasing
traversals. Call every position outside the $V$ set neutral.
Join all the neutral positions in order starting at zero. For
consecutive indices use both decreasing traversals. To cross a
gap containing a $V$, use the decreasing traversal on the list
with a triple there and the increasing traversal on the other.
This also applies at the final gap just before $d$.

For the order at a shared endpoint, the first interval is
available before the second on the first circle, and after
it on the reversed second. At either interior end of a gap
crossing, one tie is on both decreasing traversals, and the
other on a decreasing and an increasing traversal. These use
different intervals. Choose the visit bit there to put the gap
tie before the internal tie at the smaller endpoint on its
decreasing traversal, and after at the larger endpoint. The
bits are independent because $\alpha$ need only commute with
$U$. No position borders two such gaps. Any two ties sharing
an interval point to neighbours in identical order on the two
circles. Put them in their noncrossing order, including the
two ties from zero. At $d$ there is just one tie and either
interval matching the desired traversal at the other vertex
may be used. The short edges enclose no active template slot
or dummy tie endpoint, so no crossings are introduced.

Thus all neutral and dummy letters equal $Z_0$, and after their
removal the remaining presentation is precisely the template
presentation. This uses at most six slots per interval. With
$d-2n$ neutral ties and $n$ dummy ties,
$$
              l=3n+b+2(d-n)=2d+n+b\le 5d/2 .
$$
For a fixed template the map $g$ recovers the registration.
The template bound proves (2).

[Checks of the short walks, both rotations and the template embedding](verify_direct_folded_orders.py)

## Arbitrary noncrossing partitions in place of the path

Use two copies of the cyclic visit list $L$ on $m$ indices.
Take $D,V$ on the respective lists with $D,V^{-1}$ noncrossing
in their list orders. This means that the cycles are noncrossing
blocks read in the indicated order, equivalently
$$
          c(D)+c(LD^{-1})=c(V)+c(LV)=m+1 .
$$
Choose **any** registration $\alpha$ satisfying $\alpha D=V\alpha$.
Use one generator per $D$ cycle, pinning the generator of the
first visit. The second list has the same generator on the
corresponding $V$ cycle. Pair the two intervals per visit by
$\alpha,V\alpha$ respectively, reversing slot order as above.
Thus a variable may have any number of visits. Its visits agree
in reversed cyclic order across lists, with the second interval
using a one-step shift.

For fixed $m,l$, the number of triples $(D,V,\alpha)$ for which the
same alternating words give the trivial group satisfies
$$
 \#\{(D,V,\alpha)\text{ passing with }c(D)=a\}
             \ \le\ C^{m+l} S_{16m+8(a-1)+4l}.                  \tag{4}
$$
The folded paths are $m=2d$ and $D=V=U$. Another case uses one
distinguished block on each side and all other blocks singletons.
Pinning that block and using only first intervals allows the
[neutral symbol orders](signed-words-between-two-orders-with-neutral-letters.md)
by reversing the second list.

To prove (4), give the $A,B$ edges the same registrations as
the two intervals. Tracing from $A_i$ to $B_i$ at 0 continues
at 1 from $B_{V\alpha i}$ to $A_{LV\alpha i}$. Hence the first
family of walks reads the products of $A_i B_i^{-1}$ around
the cycles of $t=\alpha^{-1}LV\alpha$. Impose $A_i=B_i$ by
a digon at every index except one in each $t$ cycle. This costs
$m-c(t)=a-1$ digons and forces the omitted equalities too.
The added turns at 1 are a subset of the chords from place $A_j$
to place $B_{V j}$. They are noncrossing because $V$ goes to
the preceding visit of its block. Indeed each such chord joins
the last place of one visit to the first place of its next
visit in that block. All intervening visits are unions of whole
other blocks.

The second family starts from $B_{L^{-1}i}$ to $A_i$ at 0,
continues at 1 from $A_{\alpha i}$ to $B_{\alpha i}$ and returns
to $B_{D^{-1}i}$ at 0. After the equalities, this imposes
$$
          \prod_{i\in W} A_i^{-1} A_{D^{-1}i}=1
                           \quad (W\text{ a cycle of }LD^{-1}).
$$
The factors also multiply to one around $D^{-1}$ cycles by
telescoping. Take the bipartite incidence graph between $D^{-1}$
and $LD^{-1}$ cycles with one edge per visit. It is connected
by $L$ and has $m+1$ vertices, hence is a tree. Removing leaves
forces every factor to be one. Conversely any values constant
on $D$ cycles satisfy all these equations. This gives exactly
the stated test.

The other sides carry the input matchings as before. The total
length is $4m+2(a-1)+l$. The ordered circuits of the two core
families recover the edge registrations $\alpha,V\alpha$ and
hence $D,V$. This proves (4), including the case of singletons.
