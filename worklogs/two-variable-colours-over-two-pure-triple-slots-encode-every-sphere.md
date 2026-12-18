# Two variable colours on two slots encode every sphere with a full clock

Use the [tree port donor](simultaneous-switches-on-a-tree-of-pure-triple-ports.md) on two slots joined by one tree edge. Keep the reference identity and the matching d interchanging slots, with unchanged fibre indices. The other two colours may vary independently over both slots. This problem contains the unrestricted sphere count, even when one of these colours uses inverse permutations on the two slots.

## Exact group

Start with any connected four-colour table (I,A,B,C) on b indices. On two copies use
\[
               (I,d,s,u),\qquad d(i,j)=(i,1-j),\quad
               s=(A,A^{-1}),\quad u=(B,C^{-1}),
\]
with the last two ordered pairs acting on layers zero and one respectively. These lift the fixed two-slot donor. The original and doubled six-return groups are isomorphic.

Contract the reference edges. The d-return digons equate opposite vertical edges to inverses; contract the resulting vertical matching to identify each pair of copies. The s,d comparisons impose for every i that the zero-layer A-edge is inverse to the layer-one edge starting at Ai. This identifies every layer-one s-edge. Read the layer-one u-edges reversed as positive C-edges. The individual s,u returns give the individual A,B,C rows, with A duplicated. The within-layer s,u comparisons give A,B and A,C respectively: simultaneous reversal gives the same peripheral conjugacy class up to inversion. Finally the d,u comparisons alternate a positive B-step with a negative C-step and give all B,C comparisons. These are precisely the original rows.

The product dus exchanges layers and its square on layer zero is \(w=C^{-1}A^{-1}BA\). It is therefore a full clock whenever w is full.

## Joining all circuits before doubling

For black-to-white maps with arbitrary reference matching \(f_0\), take \(A=f_0^{-1}f_a,B=f_0^{-1}f_b,C=f_0^{-1}f_c\). The alternating colour walk for w repeats a,0,b,a,0,c, starting at a black site. Its three incoming/outgoing colour pairs at white chambers are a–0,b–a,0–c. At black chambers they are c–a,0–b,a–0. At either shore these turns are the edges of a path on the four colours. Each chamber receives all three of its phases, and the walk covers every colour edge.

At a chosen chamber assign a bit g_j to each colour. Replace the chamber by two same-shore chambers and one new opposite-shore centre. An exterior edge of colour j attaches to the chamber of bit g_j. The other same-shore chamber meets the centre in colour j. For nonconstant bits this is substitution of a two-site sphere punctured at one chamber. Indeed its four matchings are the identity or the transposition according to the bits. A split into one colour and three gives the three-edge dipole sphere; a split two and two gives the join of two two-edge circles. These are the standard [two-site coloured patches](a-rigid-pair-and-one-free-permutation-for-the-sphere-count.md#splicing-the-two-returns-through-the-same-sheet). Therefore replacing a chamber preserves the represented manifold.

Let J be the phases where the incoming and outgoing bits differ. At a phase outside J, an exterior arrival immediately takes the old exit. At a phase in J it passes through the centre and reaches the next phase on the complementary copy of its incoming bit. On complementary copies the walk exits exactly at the next member of J, passing through the centre at all intervening phases. Thus the patch permutes the exits of the members of J in their cyclic order. Whenever J is nonempty, all three internal phases belong to these rerouted segments, leaving no additional circuit. Prescribing arbitrary bit differences along the three edges of the turn path is consistent. Hence one can select any two phases or all three.

The incidence of old circuits with chambers is connected, since the old walk covers all edges of the connected table. Start with one circuit. At a chamber meeting both the joined set and new circuits select one phase from the joined set and one phase from each distinct newly encountered circuit there. The patch merges those two or three circuits. That chamber need not be used again. The full schedule acts on the entrances and exits at distinct original chambers, including adjacent ones: their old common edge joins the indicated exterior ends of their disjoint patches. At most b−1 substitutions suffice. The resulting table has \(b'\le 2b-1\) indices and w is full. One bit per chamber marks the new centres for the inverse. Each centre identifies the two other chambers of its patch by its incident edges. Collapse each such triple and recover its four external incidences.

## Size and recovery

Start with the rank-flag table on b=12N indices of any unmarked N-tetrahedron sphere. The repaired doubled table has \(2b'\) triple indices with \(12N\le b'\le24N-1\). Its full product gives a successful [pure-triple record](recoverable-mergers-and-the-pure-triple-sphere-fraction.md), hence also the [fixed two-rail coset action](the-universal-two-rail-involution-path-in-the-mother-group.md) of the three-involution mother. The smaller four-colour realization of that record has \(4b'\) tetrahedra.

For the inverse, choose the colour names, shore and indicated product order at bounded cost. After reference contraction, orient each d-pair to indicate its layer-zero site. The at most \(2^{b'}\) choices recover A,B,C up to common labelling, by the two zero-layer moves and the reversed layer-one u-move. Marking the centres and collapsing their patches recovers the original rank-flag table, which determines the input triangulation. The inverse loss is thus only exponential. A named full clock adds at most one choice of origin per site. An exponential bound for successful registrations in this two-colour class would imply the unrestricted exponential upper bound. An unbounded logarithmic rate for its successful full-clock records would imply the superexponential lower bound by the pure-triple transfer.

[Six-step circuit splices, their inverse and the doubled full-clock verifier](verify_two_colour_tree_fibre_clock.py)
