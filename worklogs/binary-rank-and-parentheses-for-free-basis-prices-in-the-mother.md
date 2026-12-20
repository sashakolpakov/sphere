# Binary rank and parentheses for free basis prices in the mother

For the [live list](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
and [direct crossing](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
tests in $F(t,p,q)$, one can choose cancellation pairs **before**
choosing a free basis. A bipartite graph and an ordinary binary
matrix suffice to test them. The minimum price is exact. The
argument uses the fact that the comparisons read paths on a
bouquet of loops. It does not replace normal generation by a
homology test in arbitrary actions of the mother.

## The combinatorial minimum

Let $\mathcal Q$ be any list of positive words on $1,\ldots,n$.
Repeated and empty lists are allowed. For a free basis
$w_1,\ldots,w_n$ of $F_n$ in any measuring alphabet, put
$$
        B(w)=\sum_i |w_i|+\sum_{q\in\mathcal Q}|q(w)|.
$$
Take $n$ nonempty ordered blocks with $s$ slots in total. A
query $q$ concatenates **copies** of its indicated blocks.
In each copy list draw a partial noncrossing matching. Each
pair must enclose only matched places, so the record is a
sequence of balanced parenthesis strings separated by unmatched
places. Let $h$ count all unmatched places with multiplicity
over the queries.

Make one graph on the $s$ **original** slots, joining the
originals of each matched pair. Keep isolated slots. With one
column per connected component make the binary matrix
$$
      M_{iC}=\#\{\text{slots of block }i\text{ in }C\}\pmod 2.
$$
There are just two conditions.

1. The graph is bipartite.
2. $\operatorname{rank}_{\mathbb F_2} M=n$.

Then
$$
                     \min_w B(w)=\min (s+h).                    \tag{1}
$$
One may even require exactly $n$ components, making $M$ square
and invertible. There are then exactly $s-n$ component joins
as all the pairs are added. Every other cancellation uses a
previously forced identification. There is no charge for
the number of times one identification is reused.

## From words to the two checks

Spell out each reduced $w_i$. In each query take the usual
free cancellations, pairing the two occurrences deleted at
each step. They give the prescribed parentheses. Sign gives
the bipartition. Each component carries just one unsigned
measuring letter. Adding columns belonging to the same letter
gives the exponent matrix of the basis modulo two. Thus $M$
has rank $n$, and $s+h=B(w)$.

## From the two checks to a basis

Make a graph $G$ of $n$ loops at one root, subdividing each
loop into its block of directed slots. Its rank is $n$ and it
has $s-n+1$ vertices. Regard each query as a walk through this
graph. Give the two parts of each slot component opposite signs
and give each component a separate formal letter.

Process pairs innermost first within each query. Fold the first
edge of the pair onto the reverse of the second, identifying
their opposite ends. This is possible because the intervening
walk has already become a concatenation of backtracks up to free
reduction. In particular the end of the first edge and the start
of the second are the same vertex. The letters agree in the two
directions being folded. If the edges have already been identified
they are opposite traversals by bipartiteness, so do nothing.

Each genuine fold removes one edge and at most one vertex. The
rank cannot increase. In the final graph there is one edge per
component. The original $n$ loops still give closed walks and
their binary edge vectors are exactly the rows of $M$. Their
independence forces the final cycle space to have dimension
at least $n$. Hence every genuine fold removed one vertex as
well as one edge.

The original loops generate the graph group throughout. Indeed
a fold identifying two distinct outer vertices lets a walk
switch between their preimages. Insert the two-edge walk via
the common vertex at each such switch, including at the root if
necessary. Its image immediately backtracks. This lifts any
based walk up to free reduction and proves surjectivity.

Contract a spanning tree of the final graph and read the $n$
other oriented edges as free letters. The images of the original
loops generate $F_n$, hence form a free basis by Hopficity.
All recorded pairs still cancel or have both sides erased.
Thus $B(w)\le s+h$. Furthermore if there are $d$ slot
components, the tree erases $d-n$ edges, each with at least one
original slot. This gives the stronger inequality
$$
                         B(w)\le s+h-(d-n).                     \tag{2}
$$
The minima agree, and a minimizing record necessarily has
$d=n$. In that case the slot graph itself specifies the basis
up to inverting and permuting the measuring letters.

## A test while making the pairs

One can keep just two equivalence relations, on the directed
slots with signs and on the $s-n+1$ corners of the subdivided
loops. For a proposed pair, first verify that everything
between its ends has already been paired there. Perform these
steps on the original occurrences, allowing for identifications
already made.

* If the edges coincide, require opposite directions.
* Otherwise require that the two outer corners are still
  distinct. Join these corners and identify the two edges with
  reversed directions.

These rules also suffice. They preserve rank and give the
same spanning-tree construction, so the final matrix has full
row rank. A failure can never be remedied by adding pairs.
The order among currently available pairs is immaterial to
feasibility of a prescribed matching. At the minimum the genuine
joins of corners form a tree on the original corners. Consequently
one can test an arbitrarily large collection of proposed
cancellations with two disjoint-set structures, without matrix
elimination or a search over free group generators.

## Reading the mother tests

For the direct crossing test take $n=m-1$. Query $k$ reads,
in decreasing time order, just the steps between the positions
of $k,k+1$ that straddle their value gap. This gives exactly
the direct price of a permutation of $m$ entries. The
[four-position construction](removing-the-endpoint-gauges-in-four-positions-per-site.md)
also transfers the optimized test into this one within constant
cost and size factors.

For the live test choose any matching of $2n$ instants. At
first occurrences insert factors in chosen gaps, and at second
occurrences delete them. Between edits use the part of the
current list between the two editing prefixes, reading from
left to right even for a move to the left. Inversion of a
whole query preserves length. These $2n-1$ queries give exactly
the price of that schedule. The special case of insertions
alone gives the insertion price when the terminal deletion
steps are omitted.

In particular let $T_{n,b}$ count the **matchings of instants**
for which some schedule, positive block lengths and parentheses
satisfy the two checks with $s+h\le b$. The live test gives
$$
      T_{n,b}\le K^{n+b}\sum_{j=7n-2}^{7n-2+b} j\,S_{4j}.       \tag{3}
$$
Indeed the six first returns $t,p,q,pt,qt,qp^{-1}$ in that
construction use degree $7n-2+B(w)$. Thus it suffices to have
unbounded $\log T_{n,b}/b$. Neither different witnesses for
one matching nor different ways of naming components contribute
to this count.

For example take blocks of lengths $1,2,1$ in that order.
Use both queries $12,23$ and pair the first two slots in $12$
and the last two in $23$. The two rows for the outside blocks
then add to the middle row. Either cancellation alone passes,
but both together fail. Changing the middle length to three
allows both cancellations, using a third component at its
middle slot. One resulting basis is $a,a^{-1}bc^{-1},c$.
Copies of the queries can now reuse the same two cancellations
in any order.

[Checks of folds, ranks, repeated cancellations and prices](verify_binary_cancellation_prices.py)
