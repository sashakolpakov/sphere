# Simultaneous hexagon attachments with an unmarked inverse

For every $m\geq1$, at least
$$
                 \frac{2^m}{96m(m+1)}\binom{2m}{m}
$$
unlabelled generalized triangulations of $S^3$ on $60m$ tetrahedra
encode a noncrossing matching and one independent bit on each pair.
The inverse uses the final triangulation and a choice of cyclic start
and direction. It needs no marked donor components or insertion order.

Use the cyclic $6m$-cube host and the six-cube attachments of the
[quadratic pair construction](quadratically-many-sphere-preserving-triangle-pairs.md).
Select the $2m$ slots $0,3,\ldots,6m-3$. A noncrossing perfect matching
of these cyclically ordered slots joins even indices to odd indices
because the interval cut out by a chord contains an even number of
slots. No two selected slots are neighbors in the host. Order each
pair with its even cube first, use the chart $(0,2,1)$ there and the
identity at the odd cube. The bit chooses $(0,1,1,1)$ or $(2,0,2,2)$
in the phase coordinates of the
[marked solid-torus theorem](marked-solid-torus-for-the-off-diagonal-splice.md).

## All attachments in the batch exist

At each of the three certified phases the six true middle vertices of
the old marked pair survive bijectively. To check this local assertion,
take all exposed rank-1 and rank-2 triangle corners on both cut tori,
identify corners within each cut boundary, and then identify them by
the four actual phase maps. The six old vertex classes each map to one
class, and these six image classes are distinct. This computation,
which only uses the fixed marked torus, is included in the
[batch verifier](verify_noncrossing_hexagon_batch.py).

Each move splits two of the four common edges into their two cyclic
intervals, rejoins the pieces of the other two, and preserves all
distinct old edges. On each resulting edge, the untouched incidences
keep their induced circular order. Indeed the old parts of an edge link
are two oriented intervals. The ambient orientation and the direction
from rank 1 to rank 2 give the same link orientation on both surviving
parts, so joining them into one circle preserves their order.

For an untouched matched pair, its endpoints lie on the same side of
every previous chord. Consequently they remain together on each of the
four required edges, even if that edge's link has split several times.
The initial other two sides at each slot stay nonshared. The six middle
vertices stay distinct by the preceding vertex calculation. At each
common side the agreement of the two lower half-germs is preserved.
It depends only on the signs with which the two oriented hexagons pass
through the oriented edge link. Those signs agree because the local germs
in untouched cubes keep their original orientations. Thus the cut again has the
same four shared side pairings, including their half labels. The two
properly embedded hexagons meet along the same two intervals as before.
The vertex-link and edge-link cut argument of the quadratic pair
construction gives a compact exterior, so the whole marked torus
criterion applies. Induction certifies every matching and every
assignment of bits, in any insertion order. The result has $10m$ cubes.

## Reading the matching and all its bits

Fix an admissible ranking. The $03$ diagonals and their six incident
tetrahedra recover the cubes. In the cube dual multigraph, the surviving
stock cubes are exactly those with three faces glued to a single
neighbor. Their runs have length two. Within each run the original
triple adjacency remains. At its other end the neighboring selected
slot was replaced by a donor.

Delete the stock cubes from this multigraph. Each component consists of
six cubes from a single attachment. These local facts have the following
finite check. At either allowed phase no donor cube has a triple
adjacency. Its six-cube graph is connected, and the numbers of faces
leading to stock at its six cubes are $(1,1,1,1,4,4)$ in increasing
order. The two cubes with four faces leading to stock are precisely
the two orphan registrations. Each sees the two old stock neighbors of
one selected slot. These numbers and incidences use only the square
tables of the donor and the immediate neighbors of the two selected
slots. Since selected slots have distance at least three, their
attachments do not share any of these neighboring cubes or acquire a
direct adjacency to another attachment. The verifier reads the stated
incidences directly from the final square tables.

Put one slot at each orphan, join it to its two stock neighbors, and
keep the triple adjacency in each two-cube run. This recovers the
initial circle. The two orphan slots in each recovered component give
its matched pair. Choose a slot as zero and one of the two directions
around the circle. To read the bit, inspect the stock cube immediately
after the even slot of its pair. Its two faces adjoining the orphan
are opposite for $(0,1,1,1)$ and adjacent for $(2,0,2,2)$. In the
original chart the two face sets are $\{x=0,x=1\}$ and
$\{x=1,y=0\}$ respectively. The test only uses opposite faces of an
actual cube.

There are at most 24 rankings, since the coloring on a tetrahedron
propagates across the connected face pairing. There are at most $4m$
choices for the cyclic start and direction. The $2^m$ bit assignments
and the $\binom{2m}{m}/(m+1)$ noncrossing matchings give the stated
lower bound. For $m=1,2,3,4$ the verifier constructs and decodes all
2, 8, 40 and 224 patterns, respectively, and runs sphere recognition
on every resulting face table. The recovery accounts for the
unmarked multiplicity for every $m$. The resulting rate is exponential.
