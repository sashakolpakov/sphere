# Reading the two-block presentations along the paths

In the [two block orders construction](two-block-orders-and-a-noncrossing-matching.md)
a registration of $E$ blocks to $I$ blocks gives paths $L_j\to R_j$
alternating the given noncrossing matching and the registered
pairs. Require all paths to have these endpoints, at least one
registered pair each, and no closed circuits.

There is an equivalent test with one generator $y_i$ per **block**
and one word per **path**. On the path from $L_j$ to $R_j$,
read a letter $y_i$ for each step from $E_{i,t}$ to $I_{i,t}$ and
$y_i^{-1}$ for the reverse. Impose the product in traversal order:
$$
                  \prod_{k=1}^{e_j} y_{i(j,k)}^{\epsilon(j,k)}
                          =1 .                                  \tag{1}
$$
The input passes exactly when (1) presents the trivial group.
When the common exponent matrix has full rational rank the
two groups are isomorphic, including torsion and nonabelian
relations. In particular the order of a finite group is preserved.

## Rotating the four roles

For the general paired circle with $c(PH)=r+1$, replace the roles
in each quadruple by
$$
                     (p',w',u',q')=(q,p,w,u).
$$
This preserves $P$ and interchanges the two matchings $M,N$.
The relator on cycles of $D=P H$ becomes
$h_p^{-1}h_qh_u^{-1}h_w$, a cyclic shift of the inverse
of $h_w^{-1}h_ph_q^{-1}h_u$. Take the same pin. Thus this group
is unchanged. The red and new red exponent matrices are
transposes by the crossing formula. Under full rank both rotation
graphs are connected by the additive argument in the
[paired chord proof](arbitrary-paired-noncrossing-chords-in-the-mother.md).
The exact inverse there applies to both, proving isomorphism.
Without full rank neither red presentation passes.

Now use the orders in the two-block construction. Name the
new red letters $v_j$ on the old blue chords $w_j,q_j$, with
positive jump at $q_j$. Use $t_{jk}$ on the new blue chords
$B_{jk},J_{jk}$, with positive jump at $J_{jk}$. For a positive
traversal of a registered pair in block $i$, the forward interval
from $I$ to $E$ encloses just $q_{b_i}$ among these marks.
For a negative traversal the complementary interval has inverse
product since the full walk closes. Hence
$$
                         t_{jk}=v_{b_{i(j,k)}}^{\epsilon(j,k)} .
$$
The old intervals from $p$ to $u$ give
$$
             v_{a_j}=v_{b_j}^{-1},\qquad
             v_{b_j}=t_{j,e_j}\cdots t_{j,1}\,v_{a_j}^{-1}.
$$
Indeed only the interval starting at $p_{a_j}$ contains the
reversed $J$ list at its start. The other new marks in either
interval come in complete nested pairs. Eliminating leaves one
reversed path product per $j$. Substituting $v_{b_i}=y_i^{-1}$
turns it into the inverse of (1). If padding is used the additional
path kills just its own generator.


## Imprimitive registrations

Replace each block by $d$ copies indexed by $s$. Use a
permutation $\pi_i$ of the copies of block $i$:
$$
                  E_{i,t,s}\longleftrightarrow I_{i,t,\pi_i s}.
$$
On each given matching link $\ell$ choose a permutation
$\delta_\ell$ of the copies, with the inverse on reversing that
link. Require the resulting given matching to be noncrossing in
the chosen two orders of blocks of copies. For instance with
all $\delta_\ell=1$ one can repeat the whole first list in
increasing copy order and the second in decreasing copy order.
The internal pairs stay in their own copy and links between the
lists preserve the required reverse ordering.

Read $W_j$ along the base path as in (1), including every
$\delta_\ell$ on fixed links and using $\pi_i^{\pm1}$ on
registered pairs. Act on sheets in traversal order. The lifted
paths have the required endpoints exactly when every $W_j$
acts as the identity. No closed circuit appears, since every
path of the base lifts and uses every copy of each of its steps.

Here is the full extra condition for a pass. Let $Q$ range over
arbitrary groups. Decorate each arrow of $\pi_i$ from $s$ to
$\pi_i s$ with a value $a_{i,s}\in Q$. Transport in the reverse
direction has inverse label, and all $\delta_\ell$ have identity
labels. Require that the only decoration making all $W_j$
identity on both sheets and labels is the trivial decoration.
This is exactly (1) upstairs, since all positions of a registered
block share the same letter. Equivalently each permutation
solution must have a unique lift with the given links held fixed
in every wreath product $Q\wr S_d$. The equations of this test
do not involve any unrecorded sheet identifications.

In particular if (1) holds below and all given links keep their
sheet, all $\pi_i$ are identity by applying (1) in $S_d$. The
same conclusion applies in any coordinates obtained by renaming
the sheets at entire blocks on each side, provided the same
renaming is used at $L_j,R_j$. Conversely for a base satisfying
the endpoint condition, any upstairs pass forces the base
group trivial by projecting the lifted relators to the underlying
path words.

[Word order, inverse and lifted path checks](verify_two_block_path_products.py)

## What a lift preserving the ordered slots can do

In the preceding lift suppose the entire blocks of copies occur
in two lists as in the original test, with all positions kept in
order **inside** each block. The order of blocks on either side
is arbitrary. Then every passing lift is a disjoint union of
degree-one copies as a system of matching links, block positions
and registrations. In particular at fixed lifted orders and
fixed matching links there is **at most one** passing choice of
the transports $\pi_i$.

Here are the two points in the proof.

First, form a graph $Q$ with one vertex per $E$ block and one
per $L,I,R$ block. Edges are the given matching links alone.
Write $E(i),I(i)$ for the respective vertices of block $i$.
For a passing base these two vertices lie in the same connected
component. Indeed let $a$ be any function on the components with
values in any group. In (1) put
$$
                           y_i=a_{E(i)}^{-1}a_{I(i)} .
$$
Along a path the matching links keep $a$ unchanged and the
registered steps telescope. The endpoints are on the same
vertex. Thus these values solve (1), proving the assertion.
In particular each component meets both lists. A passing lift
forces a passing base as above.

Second, let $J$ exchange the ends of each matching link, and $R$
rotate the positions in each block in their given order. Mark
the first position of every block. In any connected component
the marked positions are on one cycle of $R J$, in reverse
circular order. To prove this restrict the circle to that
component and write $H$ for its cyclic successor. If the component
has $v$ blocks and $e$ links, $H J$ has $e+1$ cycles by noncrossing.
We have $H J=C R J$ where $C$ rotates the $v$ marked positions in
circular order and fixes every other position. On the other hand
$c(R J)\le e+2-v$ by transitivity and the cycle inequality.
Hence multiplication by $C$ increases the cycle count by the
maximum $v-1$. All its marked positions must lie on a single
$R J$ cycle, since a transposition of any two of them can be
the first factor applied. The first return of $R J$ to the
marked positions must be $C^{-1}$, since the first return after
multiplication by $C$ has $v$ cycles. This gives the claimed
reverse order.

Apply this calculation upstairs. The marked positions are
exactly the preimages of the marked positions below, and both
$R,J$ commute with projection. A connected component over a
connected base component has a constant positive number $b$
of copies per vertex, by path lifting. Its marked order is
therefore $b$ repetitions of the base marked order. Around the
base order the list type changes exactly twice, because both
lists are present and each is consecutive. The lifted order
also has exactly two changes. Thus $2b=2$, giving $b=1$.

Choose sheet names constant on these degree-one components.
All matching links now preserve sheet. At each $L,I,R$ block the
same name is used at both endpoints. The argument following (1)
forces identity on every registered step in these names. This
also proves uniqueness in the original names. The proof depends
on preserving the marked first positions, in addition to the
cyclic orders of the ports.

## The action when the starting positions may move

There is a stronger description in terms of a free mother. Keep
only the graph covering on the **given matching links**. The
registration is tested separately. For each connected base
component take a spanning tree and use its lifts to name the
copies. Each edge outside the tree gives one free generator, whose
permutation records the sheet change on its oriented link. In this
paragraph even the port rotations can vary, provided the lifted
links give a noncrossing matching of whole blocks in two lists.
Assume the component meets both lists. In a connected lift of
degree $b$ the generators have the following form.

1. Every generator for a link between **different** vertices acts
   trivially.
2. There is a common order of the $b$ copies in which each
   generator for a loop acts by a product of disjoint adjacent
   transpositions. Every consecutive pair occurs for some loop.

To see this, a simple cycle with at least three vertices in the
lift must follow their circular order, up to reversal. Indeed an
edge with cycle vertices strictly on both sides would be crossed
on the remaining path between its ends. This uses only that the
endpoints on **different** blocks cannot alternate. For a simple
cycle below take an orbit of size $a$ of the cycle permutation.
Its lift is a simple cycle of $a$ times the original length,
including for loops and cycles of length two. If both lists occur
and $a>1$, at least $2a$ changes of list would occur around that
cycle, which is impossible.

For a cycle entirely in one list, choose a path in the base from
a vertex $v$ on the cycle to the other list, touching the cycle
only at $v$. In a lifted cycle of length at least three, the
other list lies in just one gap between consecutive vertices.
Every copy of $v$ on the cycle must be an endpoint of this gap.
Otherwise the edge across the gap would be crossed by the lift of
the chosen path. Thus $a\le2$, and at $a=2$ the two copies would
be consecutive on the cycle, impossible for a cycle of base
length at least two. This also excludes $a>2$ for loops. Applying
this to the cycles determined by the spanning tree proves the
first claim and the involution condition for the second.

After removing all loops of the base and their lifts, there are
$b$ disjoint connected copies, each meeting both lists. Disjoint
connected sets cannot have alternating vertices in the circular
order. For a direct proof, if endpoints of two paths alternate,
one edge of the first path changes sides relative to the endpoints
of the second, and then some edge of the second crosses it.
Consequently each copy occupies one interval in each restricted
list, in opposite orders on the two sides. A loop changing sheets
cannot skip a copy, since the skipped copy connects the two
lists and would cross the link. Connectedness now gives the last
assertion.

### A bound with just one fixed first position

Restore the assumption that the cyclic orders at vertices lift.
Allow the cut in each individual lifted block to move. Suppose
just **one** vertex $v$ of the base component has the same first
position in every copy. For each vertex $w$ in the opposite list,
the first positions of its $b$ copies project to $b$ distinct
positions at $w$.

Indeed the cycle of $R J$ upstairs containing all the first
positions projects to a cycle downstairs traversed $b$ times.
It contains all $b$ preimages of the fixed position at $v$, so
it can traverse neither fewer nor more periods. All first
positions of opposite type lie in a single interval between
successive visits to this position, by the two-list order.
This interval projects injectively, as claimed. The argument
works for a single visit as well.

In particular, fix the two lifted lists, all given links, the
projection and the pairing of base vertices $E(i),I(i)$. Require
registrations between copies of the prescribed vertex pairs,
using the actual linear slot numbers upstairs. There is no need
for the registered slots themselves to project consistently.
If each lifted component has such a fixed vertex, the number
of passing registrations is at most $\exp(3N')$, where $N'$
counts all registered slots on one side upstairs.

The telescoping assignment applied upstairs requires every
registered pair to stay in a component. Hence each component
of degree $b$ allows at most $b!$ choices per base pair there.
The opposite vertex of the pair has degree at most $d_i+2$,
so $b\le d_i+2$ and $\log(b!)\le b(d_i+2)\le3bd_i$.
Sum over pairs and components.

### An unbounded orbit with moving cuts

Here the loop permutations give a simple way to make the orbit
as large as desired with constant degrees. Use two vertices of
degrees three and five linked by one edge $c$. At the first
vertex put one loop with ports $a,a'$, and at the second two
loops with ports $f,f'$ and $g,g'$. Use cyclic orders
$(c,a,a')$ and $(c,f,f',g,g')$. Order the copies by $1,\ldots,b$
in the first list and in reverse in the second. The first loop
acts by $(1\,2)(3\,4)\cdots$, the second by $(2\,3)(4\,5)\cdots$,
and the last fixes all copies. Omit incomplete pairs.

For a transposed pair in the first list use $(c,a,a')$ at the
earlier copy and $(a,a',c)$ at the later one. In the second list
use $(g,g',c,f,f')$ at the earlier copy and $(f,f',g,g',c)$
at the later one. Use the displayed base orders at fixed copies.
Each swap gives nested links at the common boundary. The $c$
links are nested by reversal of the lists. This realizes the
transitive action for every $b$. This is a statement about the
given matching alone. The extra registration still has to satisfy
the path and group tests.
