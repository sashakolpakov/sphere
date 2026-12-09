# Selector guards recover a permutation without labels

Let an actual registered two-bank n-strand ball tangle have first data
order d_1,...,d_n and second order pi. Read the two banks in opposite
directions around their common rim, so chord alternation is precisely
inversion of the two displayed linear orders.

Add n-1 anchor strands a_1,...,a_(n-1) and one selector strand s. Use orders

    first:  s,d_1,a_1,d_2,a_2,...,d_(n-1),a_(n-1),d_n;
    second: a_1,...,a_(n-1),s,pi.

The resulting permutation has 2n strands. Its unlabelled inversion graph
determines at most 2n possible original permutations, without vertex
colours, a chosen selector, or an externally supplied bank order.

## Intrinsic graph decoder

Let A be the set of anchors. Direct comparison of the two orders gives

    N(s)=A,
    |N(d_i) intersection A|=n-i.

The anchors are independent. No datum is adjacent to s. Hence, given the
correct selector vertex, the remaining non-neighbours are exactly the n
data vertices. Their distinct neighbour counts into N(s), namely
0,...,n-1, recover d_1,...,d_n. The data-data edges are exactly the
inversions of pi and recover its entire linear order.

For an unlabelled graph, try every vertex as selector and reject any
candidate failing these tests or the permutation consistency test. There
are only 2n vertices, so there are at most 2n decoded permutations. This
argument permits accidental false twins or other graph symmetries; it
does not assume the selector is unique.

## The guards have a linear relative realization

Keep the old tangle in its ball. Use a fresh exterior collar of its actual
port disk, preserving the old data endpoint order and extending each old
endpoint through a private short collar chart. Insert the new endpoint
sites in the indicated bank gaps.

The anchors are noncrossing chords, so put all of them in one planar page
of the collar. Put the selector in a second page. In a common disk drawing
its chord crosses each anchor once and has no other crossings. The union
of the page drawings, their endpoint stubs and the port rim therefore has
O(n) vertices and edges. Triangulate this planar arrangement and take a
constant number of product layers. The selector and anchors occupy
different layers, while the old data strands meet the collar only through
their private endpoint extensions. All new strands are disjoint.

This construction costs O(n) beyond standard O(n)-size native port
charts. For arbitrary supplied boundary charts of size S, first use a
fresh disk-product chart transition, at O(S+n) cost. Thus a size-N native
tangle always gives a guarded tangle of total size O(N+n). No common
refinement of the old tangle interior is required, and no new matching
between independent endpoint lists is assumed.

## Why arbitrary tangle knotting does not affect parity

Cap the outside to put the guarded ball in S^3 with its port rim C an
unknot. Take the double cover branched over C. Each proper tangle strand,
whose two endpoints lie on C, lifts to one closed component. The ambient
cover is S^3.

For two distinct strands, a downstairs crossing change lifts to two
crossing changes between their lift components. It changes their linking
number by an even integer. The parity consequently depends only on the
four endpoint positions, since tangles with the same endpoint pairing
are related by crossing changes and isotopies relative to their ends.
Nonalternating pairs admit disjoint planar representatives, whose lifts
have linking parity zero. Alternating pairs have the standard one-crossing
arc picture; its double has two crossings of the same sign and is a Hopf
pair. The deck involution reverses both lift-component orientations, so
the two crossing signs agree. Their linking parity is one.

Thus the pairwise mod-two linking graph of the lifted components is
exactly the guarded inversion graph. Interior knotting of the original
strands does not change this readout. The branch cover and its local
endpoint charts have constant degree and cost O(N+n) after a bounded
subdivision.

This is a linear transfer from a registered permutation tangle to an
unlabelled pairwise-parity graph with at most 2n input permutations per
output graph. Its application to all sphere growth additionally uses the
existing native sphere-to-permutation-tangle reduction and its separately
proved inverse multiplicity bound.
