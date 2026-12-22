# Virtual chords in both orbit tests of the free mother

Use the [two orbit tests](two-orbit-tests-for-one-bijection-in-the-free-mother.md)
with their hypotheses and conventions. Thus the two known slot sets
$L,H$ have perfect matchings $Q_L,Q_H$ and the unknown bijection
$b:L\to H$ satisfies $bQ_L=Q_Hb$. For each pair of $Q_L$ there
are four slots $l,l'=Q_Ll,h=b(l),h'=Q_Hh$. The two actual edges
are $lh,l'h'$. Both graphs $S_0,S_1$ use these edges, with their
respective vertex rotations
$$
          \rho_0=P\sqcup R^{-1},\qquad
          \rho_1=PQ_L\sqcup(RQ_H)^{-1}.
$$
Both graphs are connected plane. At a stage of the reconstruction,
on either graph take components using just the known pairs, including
isolated vertices. Call the cycles of the rotation multiplied on
the right by the known transpositions the current contours.

## A stronger generation rule

Start from $k$ known pairs. A new pair can be added whenever in
**either** graph one of the following holds.

* One actual edge has its ends in one old component.
* Both crossed contacts $lh'$ and $l'h$ have their ends in one
  old component each. These need not be the same component.

The second rule can be used even if both actual edges go between
two different components. It matters which slots lie together.
The rule does not apply to parallel edges with $l,l'$ on one
side and $h,h'$ on the other. The number of simultaneous classes
generated in this way from at most $k$ pairs is at most
$$
                              C^m k! .                           \tag{1}
$$
As before the same estimate holds at fixed $P,R$ after increasing
the absolute constant. The new rule follows from the following
more general bound, which also permits arbitrarily long cycles.

## Batches of cycles

After the seeds, allow an ordered partition into nonempty batches
of pairs. For one batch on each graph contract the old components
to vertices and use just the actual edges of the batch on those
vertices. Impose the following conditions.

1. On each graph every edge of this quotient belongs to at most
   one simple cycle. A loop counts as a cycle, as do two parallel
   edges. Bridges are allowed.
2. At each vertex of every simple cycle join the two slots where
   that cycle visits the vertex. Call this a virtual chord on
   the given graph. For a loop it is the actual edge. The virtual
   chords on **both** graphs, together with the known
   $Q_L,Q_H$ links, must connect all slots of the batch.

In particular, for a batch of one pair both quotients satisfy
condition 1 automatically. In the second generation rule, if
neither actual edge is internal, the edges are parallel between
two vertices. The virtual chords join $l$ to $h'$ and $l'$ to
$h$, giving condition 2. A loop gives condition 2 by itself
with the two known links.

For sizes $j$ of the batches after the seeds the general bound is
$$
                     C^m k!\prod_{\text{batches}} j! .           \tag{2}
$$
More precisely one can bound the product by any prescribed budget,
summing over all witnesses within that budget. No list of sizes
or schedule of batches is charged. The factorial for each batch can be
reduced to $u!$, where $u$ counts just those pairs touching
a quotient cycle of length at least three on either graph. It
can be omitted entirely if the matching of actual edges is noncrossing in a
fixed order computed from its recovered virtual chords and known
links. For example if one quotient consists of a single simple
cycle of $2j$ edges and its virtual chords together with $Q_L,Q_H$
already connect all $4j$ slots, these latter links give a single
alternating circuit. Its cyclic order can be used for this option.
The cost of the virtual chords themselves is linear even with
unbounded cycle lengths.

## The layers

Supply the two anonymous plane maps and the seeds as in the
[two orbit code](two-orbit-tests-for-one-bijection-in-the-free-mother.md#the-only-unknown-is-an-equivariant-bijection).
This costs $C_0^m k!$ choices, allowing also a smaller number of
seeds by summation. Use a spanning forest of the seeds on each
graph. In each subsequent batch extend the forest on that graph
by all actual edges except one per simple cycle in its quotient.
This is a forest since every cycle of the quotient was cut. It
spans all the components reached so far, by the other edges
around each cut cycle.

For every virtual chord of a batch, take the path in the earlier
forest of its graph between the vertices of the two slots.
Use layer zero for the seeds. Give each batch layer one plus the
maximum layer used on any such path in either graph, with
maximum zero when all paths are empty. The layers are consecutive.

The virtual chords remain exactly the ones described above when
one processes whole layers in order. To see this, contract the
components from earlier layers in a graph. Inductively these are
the components of the earlier forest. The marked forest edges of
the new layer are still a forest in this quotient. Every prescribed
cycle of a batch in the layer is still a closed trail, since the
two contacts at each visit are connected by the required earlier
path. These trails are edge-disjoint and each contains just its own
omitted edge outside the forest. So they are the fundamental cycles
of that forest, and all omitted edges stay inside its components.
In particular the trails are simple cycles. Since any binary
cycle is a sum of these edge-disjoint ones, there are no other
simple cycles, even among several batches in the layer. This
also proves the induction assertion on the components.

## Why the virtual chords split

By the plane equality an actual internal edge always splits a
contour and an edge between components merges two contours, in
every processing order. At the beginning of a layer both contacts
of each virtual chord are on a single contour. Indeed keep just
the actual edges around the rest of its simple cycle, leaving
the vertex of the chord for last. These edges join components
along a simple path. The two contacts at the last vertex must
then close a cycle by a split, so they were on the same contour
there. For a loop the split assertion applies directly.

At a given old component two different cycles cannot interleave
their contacts on that contour. Their paths away from the
component are disjoint in the quotient, since two shared vertices
would produce another simple cycle. Closing the first path
acts on the old contour by a split between its contacts with
the other contours of the path inserted. More explicitly, follow
the contour through either contact. At each other vertex of
the path it enters by one of the two contacts there and reaches
the other along their common contour. It returns through the
other contact of the starting component, continuing with its old
successor. Thus alternating contacts would be on distinct
contours after the first closure, forcing a merge instead of
a split on closing the other path. This includes loops. The
virtual chords of the entire layer on each graph are therefore
disjoint noncrossing splits on its starting contours.


## Recovering the batches

Mark every slot at the first layer. At later layers mark the
slots used by the immediately preceding layer on both graphs.
Each batch has at least one virtual chord with a mark on both
closed arcs of its contour. At layer one some chord exists by
condition 2. At higher layers take a path using an edge of
the immediately preceding layer. Its ends were in different
components before that layer, by uniqueness of the forest
path. Therefore they were on different contours, and an unmarked
arc would have been an unchanged directed path between them.

Read one such chord of each batch using the
[marked split code](tight-chains-of-prefixes-in-the-free-mother.md#coding-noncrossing-splits-using-the-marks)
on the two graphs separately. The encoder chooses these chords.
Apply just the virtual splits read so far. Close the reached slots
under the fixed $Q_L,Q_H$ links. In successive rounds mark newly
reached slots on both graphs and read all as yet unread virtual
chords incident to those slots in this layer. The marks suffice
because a marked endpoint lies on both closed arcs. The remaining
chords are still noncrossing splits on the updated contours.
After each round again use the two fixed matchings to add the
partners of all reached slots. The total number of rounds, flags
and marks over all layers is linear, since each propagation round
except the final empty one reads a new chord, and a slot is newly
reached only once.

By condition 2 the components on the reached slots using the
decoded chords and known links now give precisely the batches.
For each component, in deterministic order, one bijection of its
$j$ left pairs with its $j$ right pairs and $j$ orientation bits
give all its actual edges. If the optional noncrossing condition
holds, use a flag and a parenthesis record instead. The decoder
now updates each graph by the **actual** transpositions on the
starting contours of this layer and marks the slots just used.
The records use no identification of the old components of one
graph with those of the other. Nor do they require the decoder to
find any cycle of a hidden quotient.

## Propagation through short cycles

On one decoded batch let $V_0,V_1$ be the virtual matchings
extended by the identity on the slots of bridges, and let $M$
be the actual matching. It commutes with $Q_L\sqcup Q_H$.
On the slots of a loop, the two matchings $V_i,M$ coincide,
and on the slots of a parallel two-cycle they give the two
opposite pairings of an alternating four-cycle and commute.
On bridge slots $V_i$ is the identity, so again they commute.
Thus whenever the side-$i$ quotient cycle of a slot has length
at most two or that slot belongs to a bridge, knowing $Mx$
determines $M(V_i x)=V_i(Mx)$.

Mark on each graph the slots used by cycles of length at least
three. Supply the subsets of left and right pairs touching such
cycles on either graph, their bijection, and the alignments.
This uses $O(j)$ bits and $u!$ choices. If $u=0$, give the image
of one slot instead, at cost $O(1+\log j)$. Now every link of the
connected graph in condition 2 either has both images already
supplied or allows propagation by commutation. This recovers the
whole matching of the batch. In particular no bound on the size
of a connected batch is needed when all its cycles are loops
or parallel two-cycles.

## Paying for all virtual splits

Use the potential $\Phi$ equal to the sum of base-two logarithms
of contour lengths on one graph. The marked code costs a constant
times the number of marks, chords and marked contours plus the
change in $\Phi$ across virtual splits. It remains to bound the
total of these changes. The argument below uses just two contacts
per visited component, regardless of the length of the cycle.

Let $V$ be the matching of virtual chords in a layer, extended by
the identity elsewhere, and $M$ the actual matching of that layer.
After multiplying by $V$, the correction to the actual answer is
right multiplication by $VM$. On bridges this is a transposition.
On a simple cycle of length $d$ it is two disjoint $d$-cycles, one
for each direction, because the two matches alternate around
the cycle on $2d$ slots. Each direction uses one slot at each
visited component. For a loop the correction is trivial.

Apply these corrections piece by piece, a piece being a bridge
or a simple cycle of length at least two. When a piece is taken,
the components it visits are distinct even after the preceding
pieces have joined theirs. Otherwise an alternate path through
other pieces would put an edge on another simple cycle. In a
cycle piece, at each visited component its two contacts are in
distinct contours. The virtual split placed them on different
contours and later virtual splits only subdivided contours.
This property persists under earlier corrections. Indeed, a
bridge joins just one contour from each of two components. A
cycle correction uses two disjoint lists of contours by the
assertion being proved, merging each list to one contour.
Thus neither correction identifies distinct contours formerly
in the same component. This proves the assertion by induction.

For one piece with current component sizes $s_1,\ldots,s_d$
in slots, choose a largest, say $s_1$. The loss of $\Phi$ on
merging a list of one contour from each component is at most
$$
                           \sum_{i=2}^d\log s_i .
$$
The resulting contour is at least as large as the chosen one
from the first component, so its logarithm pays that term.
There are at most two lists per piece. Charge the other components
their respective $2\log s_i$, shared equally by their slots.
Every time a slot is charged, its component at least doubles
in size. Consequently its total charge is bounded by an absolute
constant, by summing $O((j+1)/2^j)$ over dyadic size ranges.
This works across all layers since the components only join.
The final contour potential is linear, so all virtual splits
cost $O(m)$ bits on both graphs. This proves (2) and (1).


[Virtual chords, layer recovery and commutation checks](verify_virtual_orbit.py)
