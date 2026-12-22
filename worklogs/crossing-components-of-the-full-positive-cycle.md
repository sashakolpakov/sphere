# Noncrossing blocks of the full positive cycle

Use the [full numerical cycle](a-full-numerical-cycle-for-two-positive-lists.md)
with perfect $h,p$, and its
[doubled order](two-isotropic-families-in-the-full-positive-cycle.md#fixed-and-variable-chords).
Write $d=2m$, so there are $4m$ slots. On them $C$ reads
$H_i,P_i,H_{Di},P_{Di},\ldots$ with $D$ full. The fixed
matching $E$ pairs $H$ slots by $h$ and $P$ slots by $p$.
It has two pages, each noncrossing in $C$. The unknown matching
$M$ takes $P_i$ to $H_{Ai}$ and commutes with $E$, preserving
pages. Each joint orbit of $E,M$ is a four-set carrying a pair
of $E$ chords and two $M$ chords.

Take **any noncrossing partition** of the slots into nonempty
unions of $E$ chords. Here noncrossing means no two distinct
blocks have alternating slots. Let $b$ be its number of blocks.
Then the count of $A$ at full binary rank of the positive words
is at most
$$
                               C_1^d (m-b)! .                    \tag{1}
$$
No bound on the lengths of the word cycles is needed.
In particular this is exponential when $m-b=O(d/\log(2d))$.

One may take a block per connected component of the graph of
crossings of the $E$ chords. In particular, when the matrix $T$
of crossings between pages is a permutation matrix, $b=m$
and the bound is exponential. We also give an equivalent growth
problem in terms of connected directed graphs with specified
permutations at their vertices, using the full group condition.

## The permutations on blocks

To check the indicated partition by crossing components, fix
one component. A chord outside it cannot separate its chords
into two nonempty parts on opposite sides. This would separate
the crossing graph of the component. Thus both ends of the
outside chord lie in one gap between consecutive slots of the
component. Chords crossing that chord and in the same outside
component must occupy the same gap, proving the assertion.

For any of the permitted partitions each block alternates
$H,P$. Indeed every gap between consecutive slots of a block
is a union of whole other blocks, hence has even size. A block
therefore contains equally many $H$ and $P$ slots, each set
paired within the block. In particular each block has size
a positive multiple of four.

Write $R$ for the rotation by first return of $C$ within each
block and put
$$
                        Q=C R^{-1},\qquad S=R M .
$$
Then $|Q|=b-1$ in transposition length and $Q$ preserves the
two banks. For the length formula successively remove a block
that is an interval, available by noncrossing. On restoration
$Q$ fixes every new slot except the first, and inserts that
first slot in the previous $Q$ cycle at the cut. This adds one
to its length, starting at zero for a single block. Any shortest
factorization of $Q$ gives a tree on the blocks, since together
with $R$ it generates transitively.

Make a directed graph $G$ on these $b$ blocks with one edge for
each four-set, directed from the block of its $P$ pair to the
block of its $H$ pair. Give it the generator of its $h$ pair.
For a slot $x$ write $e(x)$ for its edge. The $S$ cycles are
closed walks in $G$. At a $P$ slot read $e(x)$ forwards and at
an $H$ slot backwards. Use the same signed alphabet for $CM=QS$.
Its $P$ cycles read the positive $A$ words up to cyclic starts,
since $P_i$ has letter $[Ai]_h$ and is sent to $P_{Ai}$. Its
$H$ cycles read the inverses of the $B_0=A D^{-1}$ words,
since $H_i$ has inverse letter $[i]_h$ and is sent to
$H_{D A^{-1}i}$. These identifications apply over arbitrary
groups.

## Equality in the number of joins

Let $u$ be the number of connected components of $G$.
The $S$ words have binary rank at most $m-b+u$, since each
is an even edge set in $G$. Apply the $b-1$ transpositions of
$Q$ to $S$ by left multiplication. A join of cycles cannot
increase rank, and a split can raise it by at most one, by
adding their two incidence rows. At least $u-1$ joins are needed,
since the tree on blocks must connect those components.
At full final rank $m$ this accounts for all the joins. In
particular the initial rows span the whole binary cycle space
of $G$.

Write $s=c(S)$ and $v=o(S,Q)$ for the number of joint orbits.
Make a bipartite graph with the $u$ components of $G$ and the
$v$ joint orbits as vertices, one edge per $S$ cycle joining
the two parts containing it. The graph is connected since the
components of $G$ correspond to the orbits of $R,M$ and
$R,Q$ together generate transitively. Hence $s\ge u+v-1$.
On the other hand at least $s-v$ joins are needed to connect
the $S$ cycles in the joint orbits, so $s-v\le u-1$.
Consequently the incidence graph is a tree, and the pair
$S,Q$ satisfies the plane equality on every joint orbit.
Indeed
$$
     c(QS)=s+b-1-2(u-1),\qquad
     c(S)+c(Q)+c(QS)=4m+2v .                                    \tag{2}
$$

## The count from two families of components

Each joint orbit of $S,Q$ with its two permutations, up to
names, has exponential inventory in its size by (2).
For example put one dart on each end of every site-edge
joining the rotations $S$ on one side and $Q$ on the other.
Applying the matching that flips edges to the two rotations
gives $c(QS)$ cycles, so this is the
[plane map count](two-isotropic-families-in-the-full-positive-cycle.md#a-page-as-a-connected-graph-of-plane-maps).
Root each component to have a deterministic order on its
$S$ cycles.

At a component $G_i$ of $G$, keep $R,E,M$, the banks and
the pages, up to names. This gives the order $S=RM$ and
after choosing a root also a deterministic list of its
$S$ cycles. Let $m_i,b_i$ be the edge and vertex counts
of $G_i$. These data cost at most
$$
                     C_2^{m_i}(m_i-b_i+1)! .                    \tag{3}
$$
Indeed each vertex has a cyclic list of slots given by $R$.
Mark a start there, record the banks and the page of every
slot, and record the two noncrossing submatchings of $E$
in this list by parentheses. These choices together cost
linearly many bits. Each $E$ chord gives one dart of the
directed graph, outgoing on $P$ and incoming on $H$.
Use their first occurrences to define cyclic orders of the
darts. A rooted ordered spanning tree of this connected
graph with the other dart slots recorded in the corners costs
linearly many bits. There remain $m_i-b_i+1$ edges, whose
arbitrary pairing costs at most $2^{m_i-b_i+1}(m_i-b_i+1)!$.
Specify the start of each vertex dart list, using at most
exponentially many choices since positive degrees sum to
$2m_i$. Each edge needs just one more bit to recover the
two $M$ matches across that edge. This proves (3), including
loops and parallel edges.

Root and order the incidence tree by the deterministic lists
on both families of components, marking the parent position
in each list. The tree, the parent positions and the component
sizes have at most exponential cost since the sum of all
degrees and sizes is linear. Attach anonymous component
descriptions in tree order. At each tree edge identify the
two corresponding $S$ cycles by one cyclic shift. These shifts
also have at most exponential cost since the sum of the cycle
lengths is $4m$. This restores $R,E,M,Q$, and $C=QR$ restores
the numerical order after one origin is given.
The product of (3) is at most $C_3^d(m-b)!$, since
$m_i\ge b_i$ and $\sum_i(m_i-b_i)=m-b$. This proves (1).

## The full group on the directed graph

On each $G_i$ use the based graph group with all $S$ walks
imposed. Equivalently use one generator per directed edge,
pin a spanning tree to the identity and impose the signed
walk words. Triviality means that any assignment of labels
in an arbitrary group satisfying the walks consists of
vertex differences. This follows by normalizing any tree
by vertex gauges.

**Necessity.** If the $CM$ group is trivial, all the based
groups of $G_i$ are trivial. Start with arbitrary edge labels
killing every $S$ walk. At each step of applying $Q$ let the
vertices be the clusters formed by the transpositions already
used on the blocks. The current words are closed walks in
this contracted graph, since every switch so far joined two
vertices now identified. Assume all these words have product
one. A join automatically preserves the products. A split
cuts a cyclic word into two paths between distinct current
vertices, since the transpositions form a tree. The two path
products are inverses. A common gauge at one of these vertices
makes both products one, without disturbing any closed word.
This is just a vertex gauge on the original graph constant
over that cluster. Continuing gives labels killing $CM$, hence
all one by hypothesis. Thus the original labels were vertex
differences.

**Converse for the count.** Take a connected graph of this
form, given only by $R,E,M$ with the banks and pages. That is,
each $R$ cycle alternates banks, $E$ is a perfect matching
within the cycles and within the banks, its two pages are
noncrossing separately on each cycle, and $M$ commutes with
$E$, exchanges banks and preserves the pages. Assume the based
group just defined is trivial. We may require the crossing
graph of $E$ in each $R$ cycle to be connected.

Choose a spanning tree of $G$ and initially set $Q_0=1$.
For each tree edge choose one of its $P$ slots $x$. Take
$y=Q_t S x$ at the current stage, and put
$$
                         Q_{t+1}=(x\,y)Q_t .
$$
The two slots are in different cycles of $Q_t R$, since $x$
is in the source cluster and $y$ in the target cluster of
this tree edge. Both slots are on the $P$ bank. Thus the
step joins two alternating cycles of $Q_t R$ and splits
$x$ off as a singleton of $Q_t S$. In particular the new
word equations imply the old ones and set this tree label
to one. At the end $C=QR$ is full and every $CM$ solution
kills the $S$ walks and all tree labels. The based group
condition therefore gives the desired trivial positive
presentation. Joining cycles by a transposition concatenates
their cyclic orders, so the $R$ cycles are a noncrossing
partition in $C$ and each page of $E$ remains noncrossing.
Read numerical names from $C$ as in the full-cycle test.
That test applies here with no length restriction for the
forward comparison to spheres.

The $R$ cycles can be recovered as the crossing components of
$E$ under the local connectivity condition. Thus if $L_m$
counts these connected, locally crossing-connected data with
trivial based group up to names, then
$$
 L_m\le C_4^m S_{96m},\qquad
 \sup_N\frac{\log(1+S_N)}{N}<\infty
 \quad\Longleftrightarrow\quad
 \sup_m\frac{\log(1+L_m)}m<\infty .
$$
For the first inequality there are exponentially many numerical
page data and at most $1152\,d\,S_{48d}$ passing $A$ at any
one choice. For the reverse implication apply the full-cycle
reduction with the partition into crossing components.
Necessity above gives the based condition on every $G_i$.
Use the hypothesized exponential bound instead of (3) and
the same tree reconstruction. No order bound on $A,B_0$
is asserted in the converse construction.

[Checks of ranks, joins, gauges and reconstruction](verify_positive_cycle_blocks.py)
