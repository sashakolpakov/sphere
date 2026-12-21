# An exponential bound from long chains of tight prefixes

Use a fixed transitive plane pair $A,B$ on $n$ sites. Let $C$
be a [contracted partner of full rational return rank](the-joint-cycle-event-for-a-fixed-schreier-pair.md).
A prefix $\tau$ of $C^{-1}$ in transposition length is
[tight](all-parallel-classes.md) if
$$
 r_A(\tau)+r_B(\tau)=|\tau|,
 \qquad r_A(\tau)=c(A)-o(A,\tau),
$$
and similarly for $B$. Here $o$ counts joint orbits.
Equivalently $A\tau,B\tau$ are plane. Products act rightmost first.

A chain of length $s$ consists of $s$ transpositions whose
successive partial products are tight prefixes, increasing by
one in length. If $C$ has such a chain with $s\ge |C|-k$,
then it belongs to a set of at most
$$
                          K^n n^{2k}                            \tag{1}
$$
partners of $A,B$, for an absolute constant $K$. In particular
an exponential bound holds when $k=O(n/\log(2n))$. The chain
need not be unique, and the orders of its transpositions need
not themselves have exponential inventory.

The same proof counts distinct products of arbitrary chains of
transpositions $t_1,\ldots,t_s$ satisfying just two conditions.
Each step splits a cycle on one side of the current pair and
merges two on the other side. Each merge joins distinct
components formed from the original cycles of its side by all
previous steps. No plane hypothesis is needed in this version.

## The two merge forests and the layers

At a tight step, write $t_j$ for the next transposition. The
partitions into joint orbits of $A$ with the successive partial
products are obtained from the initial $A$-cycles by adding
the preceding transposition edges. Indeed the partial product
is reduced in transposition length, so its cycles are the
components of those edges. Call these joint orbits the coarse
$A$-blocks, and do the same for $B$. The current cycles refine
the coarse blocks.

The equality defining tightness means exactly one of the two
coarse partitions changes at the step. On its side the step
merges two current cycles. The connected plane equality for
the two products has constant difference cycle count, namely
$c(A^{-1}B)$. Thus on the other side the step splits a current
cycle. Call the two types $A$-splits and $B$-splits according
to which side splits.

Draw the $A$-merges as edges on the original $A$-cycles,
using both endpoints of the transposition. These form a forest
since they join distinct coarse blocks. They alone generate
the coarse blocks, as the $A$-splits have both endpoints in
a single block. Make the other forest on $B$-cycles.

Give each step the following predecessors.

* Include all earlier steps sharing an endpoint.
* For an $A$-split, include the edges of the unique path
  between its endpoints' original $A$-cycles in the $A$-merge
  forest. Use the $B$-merge forest for a $B$-split.

All the predecessors are earlier steps, including all edges of
the indicated paths. Give steps with no predecessors layer one,
and each other step one plus the largest layer of its predecessors.

Reorder by increasing layer and arbitrarily within each layer.
Any two steps whose relative order changes have disjoint supports,
so the product is unchanged. Each merge still joins distinct coarse blocks, and
each split still has both ends in one coarse block, by the forests
and the path constraints. Hence every new prefix is tight.
In fact the same split and merge types persist even under the
two abstract conditions alone. Every planned merge must merge,
and the final cycle count on each side is fixed by the product,
so every planned split must split.

## The marks for one layer

Mark all sites initially. From the second layer onward the marks
are exactly the endpoints of the preceding layer. Within a layer
all transpositions are disjoint. Encode the $A$-splits in the
$A$ permutation at its start, as if they were done before the
$A$-merges of that layer. Encode the $B$-splits independently
in the starting $B$ permutation, also before the merges on their
own side. Both orders are valid by the reordering argument.

On each starting cycle the split chords are noncrossing.
Otherwise doing two crossing chords first would give a merge.
For every chord, **both closed arcs between its endpoints
contain a marked site**. This holds if the chord itself has a
marked endpoint. Otherwise, in layer $h>1$ a predecessor of
layer $h-1$ must be on the merge path. For an $A$-split, the
endpoints therefore belonged to distinct coarse $A$-blocks
before layer $h-1$. Colour all sites by these old blocks.
Before layer $h-1$ each arrow preserved the colouring, and
that layer changed outgoing arrows only at marked sites.
Traversing either arc between the two distinct colours must
therefore pass a mark. The same argument works on $B$.

## Coding noncrossing splits using the marks

Let a cycle have length $L$, with $m$ disjoint noncrossing
chords. After applying these chords it has $m+1$ cycles of
lengths $s_v$. With $M$ marked sites satisfying the arc property,
the description costs
$$
 O\left(M+1+m+\sum_v\log s_v-\log L\right)                      \tag{2}
$$
bits, using the starting cycle and the marked positions. Here
and below logarithms have base two.

Draw the chords in cyclic order. Each region corresponds to a
resulting cycle, of length the number of original boundary
arrows in that region. This follows by a single split, which
exchanges the two outgoing arrows at its ends, then induction
on the remaining chords. The dual tree of the chords is a
plane tree on those regions. Root it at a region of largest
length, choosing one starting corner. Record its rooted ordered
shape in $O(m+1)$ bits by a parenthesis traversal.

For $m>0$ each nonroot leaf has an arc with no other chord
endpoint in its interior. Choose one marked site on that
closed arc. These arcs are disjoint. Mark the chosen subset
among the $M$ marked sites. The cyclic order of these sites
is the cyclic order of the leaves in the tree traversal, since
each subtree occupies one boundary interval. Specify which
chosen site corresponds to the first leaf at cost $O(m+1)$.
A fixed orientation is used for all traversals.

Now read the chords from leaves to root. For each nonroot node
$v$, the chord to its parent cuts off a consecutive arc in the
remaining cycle after all descendant chords have been performed.
The arc has $s_v$ arrows. At a leaf the chosen mark supplies
a site on this closed arc. At an internal node use a site at
the seam of its first child. More explicitly, after splitting
off a child arc from $i$ forward to $j$, the parent side
retains the site $i$, with its outgoing arrow changed to the
former outgoing arrow of $j$. This site persists on the arc
of $v$, since the chord endpoints are disjoint and the child
intervals are nested or disjoint. From this anchor give the
two nonnegative distances backward and forward to the two
ends of the arc. Both are at most $s_v$. Prefix codes for
the two integers take $O(1+\log s_v)$ bits, for instance by
giving the binary length of one plus each integer in unary
and then its binary expansion. This identifies the parent
chord and which side to remove. Splitting it updates the
remaining cycle for the next step.

The sum of the logarithms for the nonroot nodes is at most
$\sum_v\log s_v-\log L+\log(m+1)$ by the choice of root.
This proves (2). An empty chord family just takes a flag.

## The cost summed over layers

Only cycles with a mark can have splits. List those cycles
in a fixed order and give an empty or nonempty flag for each.
There are $n$ initial marks and at most $2s$ later marks, so the
constant, marking and tree terms of (2) sum to $O(n)$ on both
sides. A stop bit per layer also suffices. Each layer is now
read from the current two permutations, after which its product
and the next marks are known.

On the $A$ side use the potential $\Phi=\sum_Z\log|Z|$ over
the current cycles. The logarithmic term of (2) is its change
across the splits of the layer. The subsequent merges join two
current cycles of sizes $p,q$ in distinct coarse blocks of
sizes $P,Q$. The potential loss at such a merge is
$$
 \log p+\log q-\log(p+q)
 \ \le\ \log P+\log Q-\log(P+Q),
$$
because $pq/(p+q)$ is increasing in both variables. The right
side telescopes for the potential on the coarse blocks, which
never split. Thus the sum of the split changes is bounded
above by the final cycle potential plus the initial coarse
potential, both $O(n)$. The $B$ estimate is identical.
This proves an exponential bound for the products of the chains.

Finally $|C|=n-c(A^{-1}B)$ is known. Shorten a witnessing chain
to exactly $\max(0,|C|-k)$ steps and supply a reduced suffix
to $C^{-1}$ in at most $n^{2k}$ ways. This proves (1).

[Checks](verify_tight_chains.py) enumerate all abstract chains
through four sites and sample greedy chains on larger recursive
triples up to 64 sites. The decoder receives the tree shape,
leaf mask, first leaf and distance pairs for each marked
cycle. It recovers 21,445 split chords in 7,877 chains,
including 897 internal nodes. The longest layering has eleven
layers. The script also checks the two telescoping bounds
and equality of the original and reordered products.

[Sorting double merges](sorting-double-merges-in-the-free-mother.md)
improves the exponent $2k$ in (1) to $\lfloor k/2\rfloor$ and
also works for factorizations with no long initial chain of
tight prefixes.
