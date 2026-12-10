# Directed Euler tours retained by reference-face splices

Let $B_m$ be the set of black-rooted, colour-named four-colour sphere
atoms on $m$ black and $m$ white tetrahedra. An atom has no two-edge
cut in its dual graph. Fix colour zero as reference. Contract its
matching and call the three directed nonreference matchings on the
$m$ sites $P_0,P_1,P_2$, directed from black to white before the
contraction. Write $t(G)$ for the number of directed spanning trees
pointing to the root in this graph, counting colours of parallel arcs.
Let $c_k$ count the named pure-triple sphere records with one contour
and connected crossing graph.

For $m\ge3$,
$$
                 \sum_{k=m}^{3m} c_k
                  \ \ge\ 2^m\sum_{G\in B_m}t(G).
$$
The construction encodes every directed Euler tour of the contracted
graph. Both the original rooted atom and the entire tour are
recoverable. On any one input with $r$ ordinary product circuits, one
can also produce a crossing-connected record on at most $m+2(r-1)$
pairs. These estimates apply to the full stock of sphere atoms
regardless of whether their original product had one circuit.

## What crossing connectivity detects

A pure-triple record with the three residue phases is the four-matching
table $1,P_0,P_1,P_2$. Its contour successively traverses the three
nonreference colours in cyclic order, crossing the reference matching
after each such colour. Every nonreference arc is used once. Each
column is one oriented triple. [Four-matching realization](recoverable-mergers-and-the-pure-triple-sphere-fraction.md)

In a one-contour record, crossing connectivity is equivalent to the
absence of a two-edge cut of a nonreference colour. Indeed all
two-edge cuts in a bipartite union of four perfect matchings are
monochromatic. For either side the difference of its black and white
counts is the signed crossing count in *each* colour. At least one
colour is absent from the cut, so every such signed count is zero.
A nonreference two-edge cut leaves whole reference pairs on each shore.
The contour enters one shore once and leaves it once. That shore is
therefore an interval of complete triples. Conversely a proper nonempty
interval of complete triples gives precisely two crossing transitions,
both of the same nonreference colour because the interval length is
divisible by three. Such an interval exists exactly when the crossing
graph is disconnected, by its noncrossing component decomposition.
[Component and gap decomposition](noncrossing-factorization-of-pure-triple-sphere-records.md)

## Routing at a reference edge

Slit an embedded reference triangle in each of two sphere tables and
exchange the face partners. The triangle has three distinct vertex
ranks. Its slit is a puncture with two faces on the boundary sphere.
The switch gives the connected sum, hence another sphere. Along the
reference edge one can insert any chain of such punctured sphere
blocks by repeated switches. All nonreference face partners within
the old table and within each block are kept.

Label an arrival at a reference site by the nonreference colour just
traversed. With no insertion the outgoing colour is the cyclic
successor $\tau=(0\,1\,2)$ of the arrival colour. Fix a reference
site in a block and read the first return of its contour on the three
arrival colours there. If every contour cycle meets the site, this is
a permutation $\alpha$ on the colours. On inserting the block, each
excursion emerging from the old core returns in state $\alpha(j)$
after arrival $j$. The next old outgoing colour becomes
$\tau\alpha(j)$, with no closed circuit hidden in the inserted block.

The double of one tetrahedron has one column, with all three
permutations trivial; its return is $\tau$. For each choice of two
nonreference colours, take two columns, use their transposition in
those two colours, and use the identity in the remaining colour.
Together with the reference these give two identity matchings and two
transposed matchings. This is the join of two circles each triangulated
by two edges, hence a sphere on four tetrahedra. Its two contour
cycles both pass column zero. The first return swaps two arrival
colours and fixes the third, with the three choices giving the three
transpositions.

Thus zero, one, or two copies of the one-column block give all three
even routing permutations. One suitable two-column block gives any
odd routing permutation. Each local routing costs at most two new
column pairs. The choices use just one reference site per inserted
block and fixed ordered chains of length at most two.

An Euler tour pairs each incoming arc at a site bijectively to the
next outgoing arc. Install those routings at the reference sites. The
old arcs now occur in the order of the tour, and the excursions
exhaust the new arcs. Thus there is one contour. For the small-cost
variant, start with the ordinary circuits. Whenever at least two
remain, some site is visited by distinct circuits since the contracted
graph is connected. Swap two outgoing choices there to merge the
circuits. After $r-1$ such changes at most $r-1$ sites have a routing
different from the original. Installing their final routings proves
the asserted cost.

There is also an exact multiway splice for full-contour inputs. Cycle
the reference partners of one selected face in each of $s$ different
spheres. Their slit balls meet cyclically around the common boundary
triangle, yielding a sphere; equivalently append the balls by
successive reference switches. Each chosen first return is
$\tau^{\epsilon_i}$ with $\epsilon_i=\pm1$. A circuit visits all $s$
blocks before returning to its first marked site, with first return
$\tau^{\sum_i\epsilon_i}$. The output therefore has one contour
when the sum is nonzero modulo three, and three otherwise. For a
single contour the $s$ marked triples alternate pairwise. When the
inputs are crossing-connected, the output is also crossing-connected:
any two removed nonreference edges leave the closed inputs connected;
if both belong to a single input, the remainder of the cycle supplies
the missing reference path there. If the removals lie in different
inputs, their open blocks stay connected, since a separating pair
containing one reference and one nonreference edge is impossible.

## Recovering the atom and the tour

The old atom and both types of inserted blocks have edge connectivity
at least four. In the assembled dual graph, partition vertices by
whether a two-edge cut separates them. All chambers of the old atom
remain in one class: its edge-disjoint paths lift through their
respective inserted chains without sharing edges. The chambers of
each individual block also stay together, since a deleted reference
edge can be replaced by one path through the rest of the assembly.
The two exterior reference edges isolate that block from the rest.
Consequently its class has two or four chambers, and the old core
is the unique class larger than four.

Any two-edge cut separates off inserted material only across reference
edges. More explicitly, deleting two nonreference edges leaves every
inserted block connected even with its reference port open, by its
original edge connectivity of four. Any deleted old nonreference edges
leave the core connected, and its reference paths still run through
the chains. The one-contour output is therefore crossing-connected by
the characterization above.

Start the output contour at the old black root in phase zero and number
its sites consecutively. The resulting named triple record recovers
its ordered four-matchings and its starting chamber. Identify the
unique large class. Restrict the contour to nonreference arcs inside
that class. After each arrival at an old white chamber, the next
retained arc leaves from its originally matched black chamber. This
recovers the reference matching. The retained arc order simultaneously
recovers the Euler tour, with its start fixed by the distinguished
outgoing colour at the root. Thus all inputs and tours in the displayed
sum have distinct named records.

For completeness, fix the first outgoing arc at the root. The last
exits of an Euler tour at the other sites form a directed spanning
tree pointing to the root. Conversely, reserve these last exits and
choose the order of the remaining exits at every site, fixing the
first exit at the root. Following these lists traverses every arc:
a closed partial walk leaving unused arcs would leave unused last
exits along the tree all the way to the root. This gives $2^m t(G)$
tours. The [native verifier](verify_reference_euler_tour_splices.py)
checks every local routing rule, and recovers all 32 and 128 tours for
three- and four-pair atoms with two shift matchings and one identity.
Regina recognizes every resulting table as $S^3$. Since the
outdegree is three, $t(G)\le3^{m-1}$; the gain per fixed atom is
exponential and the global superexponential lower bound remains open.
