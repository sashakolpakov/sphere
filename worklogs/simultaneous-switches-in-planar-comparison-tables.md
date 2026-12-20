# Simultaneous switches in comparison tables

For a [pairwise Schreier comparison graph](the-k4-minor-threshold-for-pairwise-schreier-comparisons.md)
a short circuit can determine several swaps at once, even when it
does not immediately determine a single arrow. The following test
bounds how many choices can remain. It does not require planarity.

Let $\Gamma$ be connected with $v$ named colours and $e\ge1$
comparison edges. A table has $n$ sites per shore, one perfect
matching per colour and connected union. At each comparison take
all the alternating circuits. Use the actual first returns and
count occurrences in them. A binary pass means that every assignment
of bits to the matching arrows summing to zero on every comparison
circuit is a difference of site potentials.

## The test

Start by installing the arrows of any spanning tree of the union.
One may also choose extra seed arrows. At any stage form a graph $H$
on the ends of the remaining arrows. An end is specified by an old
site and a colour, so it is known without the partner. The unknown
matching defines an involution $J$ of these ends.

For every comparison, its two colours alternate at each old site.
Using these turns and only the installed arrows, follow the paths
between remaining ends, called segments. The segment between
two uninstalled arrows at the same site can have no installed
arrow at all. Each end has exactly one incident segment for each
comparison at its colour. Include a segment in $H$ if its actual
circuit has just one or two remaining arrows.

The involution $J$ preserves $H$ with the comparison names. On a
circuit with one remaining arrow the segment connects the two
ends of that arrow. With two remaining arrows, the segments map
to one another. Whenever a component of $H$ is sent to itself,
install every pair in it, reform the segments and repeat until
there are no such components. Call the remaining components
exchanged components. At this stage let $\ell$ count circuits
with at least three remaining arrows.

**Bound.** For tables admitting choices with at most $s$ extra
seeds and at most $\ell$ such terminal circuits, the number of
binary passes up to independent site naming is at most
$$
                              C^{ne}\,s!\,\ell!                 \tag{1}
$$
with an absolute constant. The test allows the template to grow
and the degrees to be unbounded. A prescribed sequence of extra
seeds interspersed with installations gives the same conclusion.

In particular, an unbounded logarithmic rate per $ne$ would need
to escape every choice for which $(s+\ell)\log(2+ne)=O(ne)$.
This rules out growth based only on many choices of commuting
switches at an independent set of new colours with a connected,
exponentially encoded old table. In that setting install the old
arrows first. If each new comparison has order at most two on
the sites of one shore, the terminal long-circuit count is zero.

## Monotonicity

The test can use any fixed priority among available components.
Indeed compare a state with one in which more true arrows are
already installed. Every old short circuit with remaining arrows
is still short. An old invariant component untouched by the extra
installations is contained in an invariant component of the new
graph. If only part was installed, use the graph on its remaining
ends with just the old short segments. The installed set is
$J$-invariant. Every remaining connected piece has an old segment
to an installed end by old connectivity. That comparison now has
only one remaining arrow, joining an end in the piece to its own
partner by a new segment. Thus the new component containing the
piece is invariant as well.

It follows by induction that a terminal state reached with more
seeds installed at the beginning contains all installations from
any order with those seeds. The final number of long circuits
cannot increase. This justifies moving all the seeds to the start.

## Linear description of the steps

Record the initial spanning tree as a rooted ordered tree with
edge colours and root shore. Its traversal names the sites. This
costs $O(n\log(2v))$ bits. A subset of the at most $2nv$ available
ends and a bijection between the chosen shores suffice to supply
the remaining seeds, giving $2^{O(nv)}s!$ possibilities.

The decoder knows the segments at each stage but does not know
in advance which are short. Use a queue, initially of all segments.
After each batch of installations append every newly formed segment,
using any fixed order and skipping stale entries when removed from
the queue. Installing a pair of colour $i$ concatenates at most
one pair of segments per incident comparison and may instead close
a circuit. Thus the total queue length, counting stale entries,
is $O(ne)$.

Use one bit on each current queue entry to decide whether to
start a component there. In the encoder start whenever the entry
belongs to $H$ and its component is invariant. Choose a specified
endpoint $u$ of the segment. To name $Ju$, describe a simple
path from $u$ to $Ju$ inside the component. A step from an end of
colour $i$ requires only the index of one of the $\deg(i)$
comparisons and a continuation bit. The decoder knows the current
segments, hence can follow the path. The total cost of the paths
is $O(ne)$, because each path is simple, all its ends are installed
in this batch and
$$
          2n\sum_i(1+\deg(i))=2n(v+2e).
$$

Now explore the component from the known pair. At each reached
end use a bit for each incident comparison to say whether its
segment is in $H$. If the segment goes from $a$ to $b$ and
$Ja$ is known, following that comparison from $Ja$ gives $Jb$.
This recovers the whole component and again costs $O(ne)$ bits.
Keep the segments fixed throughout each exploration.

For clarity, an unaltered segment may become short without being
requeued. But its circuit then also contains a newly concatenated
segment. The new short edges on that circuit are in a common
invariant component if either lies in such a component, since
the segments are equal or partners under $J$. Consequently the
queue cannot miss an invariant component. More explicitly,
an invariant component previously present and not installed keeps
its pending short entry, since installations remove whole other
components. A newly invariant component with no previously
invariant part must have acquired a short edge. The new segment
of that circuit is in it and is queued. This proves the assertion
without recording any times at which old segments change status.

## Terminal count

Record the terminal $H$ by one bit per segment. Suppose its
components form $b$ exchanged pairs. Assign one independent bit
to every pair of components, using that bit on every remaining
arrow between them and zero on installed arrows. All short
circuits now have zero sum. Each uninstalled arrow supplies a
coordinate in this assignment and every component pair occurs.
Only the long circuits can impose further equations. A potential
difference vanishing on the installed tree is identically zero,
so a binary pass requires $b\le \ell$.

There are at most $(2b-1)!!\le2^b b!$ ways to pair these
components, using one choice for $b=0$. For each pair choose the
image of one specified end. All other images then follow along
the comparison-labelled segments, since there is only one segment
of each incident comparison at an end. These last choices cost
$O(nv)$ bits in total by summing the component sizes. This proves
(1), including for growing templates.

The bound uses actual short circuits, whereas the
[cubic parity decoder](linear-decoder-for-cubic-parity-pruning.md)
also permits formal sums of circuits in its bounded-degree setting.
