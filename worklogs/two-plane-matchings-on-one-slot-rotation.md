# Two plane matchings on one slot rotation

Use permutations acting rightmost first. On $l>0$ slots let $R$ be
a permutation and let $M,N$ be fixed-point-free involutions.
Write $c$ for cycle count, and $a=c(R)$. Require both $R,M$ and
$R,N$ to be transitive pairs with plane equality
$$
              a+l/2+c(RM)=a+l/2+c(RN)=l+2.                    \tag{1}
$$
Use one letter $x_i$ per $R$ cycle, so $x_{Ri}=x_i$. Pin any
one letter. For each component of $M,N$ start at one slot, take
an $N$ step first and then an $M$ step, repeating until back at
the start. Read the letters visited with alternating exponents
starting positive, once around. Impose the resulting product
equal to one. Reversing or changing the start only inverts or
cyclically shifts the relation. Pin choice is immaterial since
common right multiplication of the letters cancels in each product.

Let $H_l$ count the simultaneous conjugacy classes of triples
with trivial group. For an absolute constant $C$ and $n=N_0+1$,
$$
           H_l\le96S_{4l},\qquad
           S_{N_0}\le C^{N_0}\sum_{l=3n+1}^{6n}H_l .            \tag{2}
$$
In the second bound one may restrict to $R$ with $n$ triples
and one more cycle of length $l-3n$. Thus only one cycle needs
unbounded multiplicity. A variable occurs in the products as
many times as the length of its cycle.

## Direct transfer

Use two vertices and one directed edge between them per $R$ cycle,
all oriented alike. Its occurrences are the slots in the cycle.
At the terminal vertex use rotation $R$ and turns $N$. At the
initial vertex use rotation $R^{-1}$ and turns $M$. The local
graphs are connected and plane by (1), since $c(R^{-1}M)=c(RM)$.
Following the edges and turns gives exactly the prescribed walks
and the single-edge spanning tree gives the pin. Their total length
is $l$. The [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
gives at most 48 readings at size $4l$. For either choice of terminal
vertex the occurrences, their cyclic orders and the turns at the two
ends recover the triple without naming individual slots. This
proves the first bound.

## How much information is lost by forgetting two orders?

Put $|P|=l-c(P)$ and use transposition distance. A permutation
$P$ is a prefix of $Q$ if $|P|+|P^{-1}Q|=|Q|$. Equivalently,
its cycles partition each $Q$ cycle into noncrossing blocks in
the induced order. Indeed a shortest path back to the identity
from $Q$ only splits cycles, each split preserving order in two
complementary arcs. Conversely one may split off successive
interval blocks in a noncrossing partition. Thus there are at
most $4^l$ prefixes, by the Catalan count on each cycle.

If $R,M$ are transitive together and both prefixes of a full
cycle $C_0$, then
$$
  |R^{-1}C_0|+|C_0^{-1}M|=c(R)+c(M)-2\le |R^{-1}M| .
$$
The inequality is the permutation pair inequality. The reverse
one is the triangle inequality. Consequently the pair is plane
and $R^{-1}C_0$ is a prefix of $R^{-1}M$. There are at most
$4^l$ choices of $C_0$ on the given slots. Conversely a plane
transitive pair admits such a full cycle. Starting at $P=R$,
while $P$ has more than one cycle, find a cycle of $P^{-1}M$
meeting two $P$ cycles and multiply $P$ on the right by a
transposition between those parts. This shortens $|P^{-1}M|$
by one and joins two $P$ cycles. It is possible by joint
transitivity, preserved by the coarsening of the $P$ cycles.
The plane count makes $M$ a prefix at the end, and $R$ stays
a prefix throughout.

Now use the [arbitrary noncrossing partitions](direct-transfer-of-the-two-folded-orders.md#arbitrary-noncrossing-partitions-in-place-of-the-path)
with $m$ visits on each circle and $l>0$ slots. Let $R$ rotate
the occupied slots of each generator in first-circle order,
and let $M,N$ be the two slot matchings. A pass forces each
generator to occur and each matching separately to connect the
generators. Otherwise assign a common value in each component,
using a nonidentity value off the pinned component. The terms
cancel along that matching in every alternating word.

The two induced rotations on the slots of one generator are
opposite. In the notation of the partition test the first order
uses the two intervals at $i$, then the two at $Di$. The second
order proceeds through visits by $V^{-1}$. Thus the first interval
at $i$ is followed there, after reversal, by the reversed second
interval from $D^{-1}i$, then the reversed first interval from
$D^{-1}i$. Here $\alpha D=V\alpha$ and the second interval at
$j$ transfers to $V\alpha j$. Empty visits cause no change.
The blocks of each generator are noncrossing since the visits
were. Thus $R,M$ are prefixes of the first slot circle and
$R^{-1},N$ are prefixes of the second. Both satisfy (1).
This proves that the projection preserves the group test.

Conversely, given the triple on abstract slots use the two
prefix bounds to recover both expanded circles in at most
$4^{2l}$ ways. Choose their starts. On each circle supply the
$2m$ interval sizes with total $l$, costing at most $2^{l+2m}$
choices apiece. The two original noncrossing partitions of
visits cost at most $4^{2m}$ choices together. The occupied
slots identify which block of one partition corresponds to
each block of the other, including when some visits are empty.
All blocks occur. Within blocks the remaining ambiguity in
$\alpha$ is at most one cyclic shift per block, hence at most
$2^m$ choices altogether. In particular the number of passing
triples $(D,V,\alpha)$ at these sizes is at most
$$
                              C^{m+l}S_{4l}.                    \tag{3}
$$

## A single large cycle suffices

Apply the same projection directly to the
[three-occurrence template](three-occurrences-per-variable-in-the-free-mother.md).
Use one vertex for the neutral symbol, pin it, and use one
vertex per variable. There are $3n$ active slots and $b\le3n$
neutral slots. A pass has $b>0$, since otherwise all active
variables could be equal and nontrivial. In the first order
use the induced rotation at each vertex. In the second order
reverse the whole circle. These rotations are opposite since
the neutral order is common and each variable triple was
identified in order. Each partition is noncrossing, since all
blocks except the neutral block are contiguous. As before
the group test gives connectivity and the prefix bounds apply.
Neutral terms disappear after the pin.

For a fixed template restore the two circles and their starts.
The template then designates every active triple and neutral
position and the recovered slots give the registration, with
the second reversal undone. Hence the number of registrations
passing any fixed template is at most $l^2 4^{2l}H_l$, with
$l=3n+b$. The maximal-template bound in the cited calculation
gives the second inequality of (2).

## Exact number of redundant rows

Put $s=c(MN)/2$, the number of alternating words. Let
$P=RM$, $Q=RN$ and let $o$ be the number of joint $P,Q$ orbits.
For a pass one has
$$
        o=s-a+2,\qquad c(P)+c(Q)+c(P^{-1}Q)=l+2o .                \tag{4}
$$
Triviality of the rational abelianization suffices for (4).

Indeed $P^{-1}Q=MN$. By (1) the componentwise permutation
inequality gives $s-a+2\le o$. For any rational function $f$
constant on joint orbits, put $w_i=f_i-f_{Ri}$. It changes sign
under both $M$ and $N$, since $f_{Mi}=f_{Ri}$ and
$f_{RMi}=f_i$, and similarly for $N$. Also the sum on each
$R$ cycle vanishes. Thus $w$ gives a dependence among the
alternating rows, choosing the coefficient on each component
with its starting sign. The kernel on $f$ consists of constants
since $P,R$ generate a transitive group. There are at least
$o-1$ independent dependences. Rank $a-1$ gives the other
inequality and proves (4).

In fact (4) suffices to erase exactly $o-1$ rows without
changing the **group**. Give an alternating word the endpoints
$[i],[Ri]$ in the set of joint orbits. This unordered pair
does not depend on its occurrence $i$, since $M,N$ each
exchange the endpoints. Loops are allowed. The graph is
connected by transitivity with $R$. Omit the words of any
spanning tree in this graph.

For the proof work on a single joint orbit. Use the bipartite
graph on $P,Q$ cycles with an edge $i$ between its two cycles.
Orient edges from $P$ to $Q$ and label them $x_i$. With rotations
$P^{-1},Q$ the circuit steps from $i$ use $i$ forward and $Qi$
backward, continuing at $P^{-1}Qi$. The label is
$x_i x_{Qi}^{-1}=x_i x_{Ni}^{-1}$. These circuits read the original
alternating words once at each of their endpoints, possibly in
opposite directions. In detail the two $MN$ cycles of a word
contain alternate slots and give its two readings up to cyclic
start and inversion.

In each orbit all circuit equations but one imply the remaining
one. Choose a spanning tree of the bipartite graph. Its complement
connects the circuits, since a cut supported on the tree would
be a nonempty even subgraph of a tree by adding the circuits
on one side modulo two. The full circuit graph is connected by
transitivity on the orbit. By (4) there is equality on each
orbit, so the complement forms a tree on the circuits. Change
vertex coordinates along the first tree to give its edges the
identity label. This conjugates circuit products. Peel leaves
of the circuit tree toward the one unchecked circuit. Each
checked leaf forces its remaining edge to have identity label,
so the last circuit is also checked. Now peel the omitted
spanning tree on joint orbits. At each leaf there is exactly
one unchecked circuit since an omitted edge joins different
orbits. This restores every omitted word and leaves exactly
$a-1$ retained equations.

[Checks of the prefix recovery, projection and two trees](verify_two_plane_matchings.py)
