# Recovering two full permutation arrays from an unmarked sphere

For every q≥7 the cycle join gives a family of uncoloured generalized triangulations of S³ with exactly 8q² tetrahedra. Write C_q^* = binom(2q,q)/(q+1) for the Catalan number. The number of distinct spheres in this family is

    (C_q^*)^(2q) / (8q²) · (1 + O(q² (C_q^*)^(1−q/2))).

All q² input cells carry both a row output and a column output. The physical edge degrees make both outputs readable even when an output equals an old neighbour. This removes the separation restriction in the [sparse inverse](opposite-edge-reads-with-unlabelled-cell-coordinates.md).

## The two degree-two edges

Stellar subdivide cell (i,j) of the join of two q-cycles at t_ij. Its four anchor edges join t_ij to a_i,a_(i+1),b_j,b_(j+1) and have degree three. On the physical edge a_i a_(i+1) the initial tips are b_0,t_i0,b_1,t_i1,… in alternating order. On each row circle choose a noncrossing perfect matching of those 2q positions. Both sides of every chord contain an even number of other endpoints, so it pairs a token to an original site. The matching is exactly a permutation π_i, with t_ij paired to b_(π_i(j)). Make an independent choice ν_j on each column circle. The two collections may be interleaved. Each native 0→2 pillow splits its own physical edge into the two closed arcs cut off by its chord. All unused chords on that circle remain available. Row pillows have only one B corner and leave every column carrier intact. The symmetric statement holds for columns.

At a token a row read introduces one physical edge to its B output and a column read introduces one to its A output. Each new edge has degree two. The row core belongs only to two tetrahedra with a single B corner. In particular it is absent from the original two-B token face used by the column read. Even when the row core and an old anchor have identical true endpoints, the column read uses the old anchor. Other tokens' events do not involve this token. Thus both new cores retain degree two and the four original token edges retain degree at least three. This proof also works for sparse schedules and for repeated targets whenever the physical reads are legal.

Simple graph degree greater than six identifies the original sites. The complement of their induced graph separates the two cycles. At each token, deleting its two degree-two incident edges from its list of physical edges leaves exactly the two consecutive anchors in each cycle. This gives the cell coordinates. The endpoints of the two deleted edges give the outputs. Keeping multiplicities is essential when an output agrees with an anchor. The proof uses neither construction marks nor a chronology.

## Counting the actual unmarked outputs

In this dense model the pairing of the original face occurrences determines the final table. Each matched pair opens precisely its two original face gluings. The two inserted tetrahedra attach crosswise to their consecutive circle banks and to each other along their two tip faces. Distinct matched pairs open distinct gluings, including across the two axis families. Thus their final face maps are independent of the permissible insertion order. Rotating or reflecting either seed cycle, or interchanging the factors, carries the complete decorated construction to the one on the transported matching table. A reflection transports both the sites and the intervening token positions as positions on the circle.

The inverse therefore identifies unmarked sphere types exactly with the orbits of the two arrays under these 8q² symmetries. The identity fixes (C_q^*)^(2q) arrays. If a factor-preserving symmetry acts nontrivially on one factor, it has at most q/2+1 cycles on the edges of that factor. Invariant assignments of the corresponding row or column matchings have at most C_q^* choices per cycle, even with the other alphabet moving. The opposite assignment has at most (C_q^*)^q choices. A factor-exchanging symmetry determines the columns from the rows, giving at most (C_q^*)^q fixed points. Burnside's lemma gives the formula above. Its logarithm is linear in the tetrahedron count.

The [native verifier](verify_opposite_edge_cell_records.py) reads the records back from anonymous isomorphism signatures. The full-grid tests have 392 and 648 tetrahedra and respectively 67 and 105 new edges parallel to old token anchors. It also retains the original sparse tests.

## The corresponding subgroup classes can all have the same expanding backbone

Use Ω=(Z/q)² and take the transitive action of one fixed free group on seven named generators. Four act by the two unit translations and the two elementary shears (i,j)↦(i+j,j),(i,j)↦(i,i+j). A fifth transposes (0,0),(1,0) only. The last two act by (i,j)↦(i,π_i(j)) and (i,j)↦(ν_j(i),j). These assignments work just as well for arbitrary crossing permutations as for the Catalan sector. The named undirected Schreier graphs expand uniformly because their fixed four-generator subgraph is the Margulis–Gabber–Galil expander. [Lee, exact four-generator formulation](https://arxiv.org/pdf/1301.6296#page=1)

The translations force every intertwiner between two indexed actions to be a translation. Commuting with both shears forces its displacement to vanish. Thus each different indexed array gives a distinct conjugacy class of index-q² subgroups, with no remaining simultaneous sheet renaming. Conjugates of the fixed transposition by translations swap horizontal unit neighbours. The linear maps generated by the two shears carry the horizontal unit vector to the vertical one by an elementary change of basis, so vertical neighbours can also be swapped. Transpositions on a connected graph generate the symmetric group. All these actions have full symmetric monodromy, hence maximal point stabilizers, including for composite q.

The sphere encodes these actions up to the explicit 8q² coordinate choices. Expansion here refers to the named Schreier graph. The four fixed coordinate maps have independent linear-size geometric ports when a material realization of the background transports is wanted. Each shear is a cyclic shift on each of q rows or columns. [Protected-grid sphere construction](grid-braid-page-expanders.md)

To include every permutation at native linear size one can perform the crosswise face pairings formally. Their exact link defects and a sphere filling with a remaining transition cost are given in [the suspended matching construction](crossing-row-singularities-and-open-book-fillings.md).
