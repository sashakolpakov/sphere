# Four distinct names are needed for a factorial pairing sum

Take a [raw signed edge-pairing presentation](inverting-the-signed-presentation-by-chord-two-colouring.md) with \(m\) names, all rows of length two or four, and mod-two exponent-sum rank \(m-1\). For an orbit \(D\) of the rotation and the pairing \(A,h\), let \(q_D\) count its rows involving **four distinct variable names**, with signs ignored. Put
\[
               s=\sum_D\max(q_D-1,0).
\]
Across all plane maps on \(4m\) darts the number of unlabelled pairings of this type with \(s\le s_0\) is at most \(C^m(s_0+1)!\). The same bound holds on any single named map. In particular, when each local orbit has at most one four-name row, the inventory is exponential. In terms of just the total \(q=\sum_Dq_D\), a bound is \(C^m\max(1,q)!\).

Every success has the stated binary rank. By the [bounded universal transfer](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md#a-fixed-bounded-degree-map-and-a-further-commutation-law), a superexponential lower bound therefore requires a stock in this quadrilateral sector with \(s\log(m+1)/m\) unbounded. The bound still allows the four-name rows to have linear density.

## What a four-letter row records

Use the [Whitehead graph](whitehead-graph-comparisons-in-the-symmetric-pairing-sum.md) of the raw template, with one vertex for each signed literal, an edge \(\{-a,b\}\) for each cyclic succession \(a,b\), and unknown inverse-pairing \(v\leftrightarrow-v\). At any realization its four-valent graph has a plane embedding. Cyclic free reduction of a row replaces adjacent edges by a trail through its cancellation and discards a loop. The surviving Whitehead edges of a single reduced row have edge-disjoint representatives using at most four original successions, including when the row shortens to length two.

A row with exactly two odd-multiplicity names \(u,v\) gives one of two records of bounded total length, using only its own successions. One record matches the two signed literals of \(u\) to the two of \(v\) by two paths. The other joins the two literals of \(u\) to each other and likewise those of \(v\). Signs can be absorbed in the choices of positive literals for this verification.

* For a cyclically reduced two-letter row \(u v\), its successions join \(-u\) to \(v\) and \(-v\) to \(u\). A reduced three-plus-one row \(u^3v\) has the same two cross-name successions.
* With a different repeated name \(x\), two adjacent occurrences of it have the same sign after cyclic reduction. In \(u v x x\) the edge \(-u,v\) is complemented by the path from \(u\) to \(-v\) through \(-x,x\).
* In \(u x v x\) there is a path \(-u,x,-v\) and another \(u,-x,v\). In \(u x v x^{-1}\) the paths are \(-u,x,u\) and \(v,-x,-v\).

These exhaust the possible cyclic orders and signs. The two paths use different successions, so their combined length stays at most four on the original graph even after lifting through cancellations.

## The binary rank counts the missing matches

Let \(G\) be the graph on the \(m\) names with an edge \(uv\) for each two-odd row. Loops from zero mod-two rows are unnecessary. The span of those row vectors has dimension \(m-c\), where \(c\) counts the components including isolated names. Contracting the components kills those vectors. All remaining possible nonzero rows come from four distinct names. Within each local orbit \(D\), the binary sum of **all** its rows is zero. The chosen cycle on each alternating circuit selects one dart from each \(h\)-pair, and its \(A^{-1}\)-preimages do so too because the same selection takes one dart from every \(AhA^{-1}\)-pair. Both lists lie in \(D\). Thus each local signed edge name occurs equally often modulo two in the initial and terminal positions. After contraction each nonempty family of \(q_D\) remaining rows has rank at most \(q_D-1\). Using the original rank \(m-1\) gives \(c\le1+s\). [Local binary dependency in the dart coordinates](the-surplus-registrations-on-the-dual-universal-flag-map.md#a-separate-bound-using-the-distribution-of-nontrivial-local-returns)

## The encoding

Start with the rooted plane Whitehead graph. Retain only the comparison edges of \(G\) which give paths matching \(u\) to \(v\), and take a spanning forest of those edges. Record both literal paths per forest edge, without recording which paths belong together. Of the resulting components on names, mark one inversion path at a vertex in each component incident to a two-odd row of the second type. Such a path is supplied by that row. If it marks both components, its two inversion paths still use at most four successions altogether. Each forest component that receives no mark is an entire component of \(G\), so there are at most \(c\) unmarked ones.

The paths and their tags use \(O(m)\) bits. At each vertex of a rooted degree-four graph write down the outgoing path descriptions starting there, using local ports for each step. There are \(O(m)\) vertices, paths and traversed edges altogether. Replacing each forest path by an abstract edge between its ends gives a union of twin trees, two disjoint lifts of each tree of names. Every tree has maximum degree four, since a name occurs exactly four times across all raw rows. Each recorded inversion path determines its pair of trees and one matched pair of root vertices. The two trees can then be matched by giving the bounded local permutations of child edges. The remaining \(2b\) trees with \(b\le c\) can be paired in \((2b-1)!!\le2^b b!\) ways. Root each first tree canonically and choose its root image in the mate. The product of the mate sizes is at most exponential in the number of literal vertices. The same local child permutations finish the reconstruction of the inverse pairing.

With literal inverses known, the orientations and pairwise transitions of the four local ends recover the cyclic rows at exponential cost. Marking factor parity and making the predecessor switches costs at most another exponential factor by the [inverse presentation theorem](inverting-the-signed-presentation-by-chord-two-colouring.md). On a fixed map a root dart pins any isomorphism, so at most \(4m\) additional choices are needed. This proves the bound.

[Local path and rank checker](verify_four_distinct_pairing_bound.py) independently searches for the two edge-disjoint paths in all 984 raw two-odd words of lengths two and four on three signed names. It also checks the binary sum on each host and the rank gain on 30 universal flag transfers. For the one-tetrahedron sphere its three four-name rows add exactly one rank after the two-odd comparisons, attaining the host surplus one. The three-tetrahedron sphere tested attains a rank gain and surplus of five with eleven four-name rows.
