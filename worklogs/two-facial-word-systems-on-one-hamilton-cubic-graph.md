# Two facial word systems on one Hamilton cubic graph

Take a numerical circle on \(2m\) sites with a perfect matching of sites of the same parity, so \(m\) is even. Add the matching as chords to make the cubic graph \(G\), marking the Hamilton circuit \(H\). Choose a bit \(u\) per chord, read at both ends, and put \(v_i=u_i+(i\bmod 2)\) over \(\mathbb F_2\). For either list of bits form an ordinary orientable rotation graph on \(G\). At a vertex with bit zero use the cyclic order (previous Hamilton edge, next Hamilton edge, chord), reversing it for bit one. Let \(\mathcal F_u,\mathcal F_v\) be the two lists of directed face walks. One direction per face suffices.

**Positive criterion.** If the based normal closures of \(\mathcal F_u,\mathcal F_v\) together generate the free group of \(G\), the construction gives an unmarked sphere with \(18m\) tetrahedra. Each unlabelled graph that admits such choices is recovered from its three-matching action. Hence \(s\) inequivalent graphs give at least \(s/12\) unmarked spheres at this size. Equivalently one may count all numerical chord lists and bits with a loss of at most \(K^m\), since in a cubic graph the omitted Hamilton half-edge at each vertex, a starting point, orientation and chord bits can be specified at that cost. The argument supplies the two normal families simultaneously with six copies of each graph edge.

## Three involutions with six sites per half-edge

Give a cubic vertex the cyclic order above with bit zero. There are three half-edges, each carrying a rotation \(h\) of six slots numbered modulo six. For a half-edge \(a\) and its successor \(b\) the matching \(V\) makes the three turns
\[
                  (a,3+j)\ \longleftrightarrow\ (b,2-j),
                 \qquad j=0,1,2 .
\]
Across each graph edge another involution \(R\) sends slot \(i\) to \(t-i\) at its mate. The parameter \(t\) may be chosen separately at every edge. The third involution is \(T=hR\) in path order, so \(TR=h\). They are fixed-point-free and transitive together.

In the [three-matching subgroup of the flag mother](three-perfect-matchings-over-the-three-point-flag-action.md) use the three native words \(TR,RV,TVR\). These agree with the cited words after inversion or cyclic shift. In generators \(h,V,R\) the involution law on \(T\) becomes \(RhR=h^{-1}\). The first and third native families fill \(h,h^{-1}V\) respectively. The components of the \(h,V\) rotation graph are three six-valent vertices joined in a triangle with three parallel edges per side, in the plane orders prescribed by the turns. The opposite order of each group of three at its two ends makes consecutive parallels bound digons. Swapping all rotation senses leaves this planar. Thus these two native families kill the entire based group in each component. One can contract a spanning tree after filling the \(h\) cycles, then eliminate the other edges using a dual tree through the face words.

In this gauge \(RhR=h^{-1}\) identifies the six crossing arrows of one cubic edge, and \(R^2=1\) reverses its letter at the other end. Collapsing one chart to each cubic vertex therefore leaves exactly the graph group of \(G\). The remaining \(RV\) returns are the alternating circuits of crossings and turns, read in oriented cubic-edge letters. The two directed returns on each alternating circuit are inverses up to basing. This proof is for the full group. It uses the general three-matching transfer, which allows the \(h,V\) rotation charts to be disconnected. The [auxiliary single path construction on the reflected clock](one-perfect-matching-on-the-reflected-clock.md) has an extra transitivity hypothesis when applied directly.

There are \(36m\) sites, so the cited transfer uses \(18m\) tetrahedra. In the inverse direction the \(h,V\) components recover the vertices, their \(h\) cycles the half-edges, and \(R\) their actual pairings. The factor 12 in the criterion comes from the same subgroup and orientation comparison.

## Separating the two words on a Hamilton circuit

Call the two triples of slots on a half-edge its two sides. A turn reverses the within-side number \(j\mapsto 2-j\). A reversal of parameter 0 or 3 maps the \(j=0\) slot on each side to the opposite target side from the other two slots. A reversal of parameter 1 or 4 does the same at \(j=2\). The exceptional position agrees at the two ends. At parameters 2 and 5 each whole side goes to one side, reversing its order.

On the Hamilton edge \(i\to i+1\) write \(d=u_i+u_{i+1}\). For even \(i\) use \(t=0,3\) for \(d=0,1\) respectively. For odd \(i\) use \(t=4,1\) for \(d=0,1\) respectively. On every chord use \(t=5\).

Mark the exceptional position in each of the two sides at every Hamilton half-edge. The two Hamilton half-edges at a vertex have opposite exceptional positions, hence their mutual turn preserves the marks. Transfer the marks onto the two sides of the chord half-edge by its two turns. These two positions are 0 and 2 in their respective within-side orders. At endpoints of equal parity the same type of side has the same marked position. Since \(t=5\) exchanges sides and reverses each list, chord crossings preserve the marks too.

There is one marked slot per turn and there are two unmarked slots. For the latter, a Hamilton edge exchanges sides when \(d=0\) and preserves them when \(d=1\). For the marked slots these choices are reversed. At a chord both systems exchange sides. The system which exchanges sides on all edges is the face walk system of the orientable rotation with the given vertex orders. When both ends of a slot correspondence are viewed in possibly reversed local orders, reversing the order at a vertex exchanges its sides. Reverse at the vertices with \(u_i=1\) for the unmarked system and at the vertices with \(v_i=1\) for the marked one. For each system every Hamilton edge and every chord then exchanges sides, exactly as in the claimed orientable rotations.

In the original two-unmarked-slot lists every edge and every turn reverses the order of the surviving pair on its side. Since a face makes equally many edges and turns, it closes separately on both copies. Thus on the original signed edge letters the full native set consists of \(\mathcal F_u\) repeated twice and \(\mathcal F_v\) once. There are no powered face words to remove.

[Signed cyclic word checks](verify_two_rotations_on_a_hamilton_cubic_graph.py) construct the six-slot walks and both orientable rotations separately without contracting a tree. They compare all words up to cyclic start and traversal direction.

## A change of basis available to a four-class construction

The pairs of bits \((u,v)\) give four chord classes. The two rotations collect classes by their first or second bit respectively. The following operation can help build a neighbouring class for a chord diagram. It concerns an individual pair of classes.

Suppose \(q\) chords at one cyclic order give an orientable one-vertex, one-face rotation, so \(q\) is even and the capped rotation has genus \(q/2\). Read its one signed face word \(W\) from a marked corner. For each chord mark the corner just after its first occurrence in \(W\). Put one new end in each marked corner and the other \(q\) ends at the root corner, using the root cut to order any coincident marks appropriately. In the old face attach the new chords in the reverse respective orders at the root and on the boundary, so they are disjoint. The enlarged rotation has the same genus and has \(q+1\) faces.

Cutting off its successive face sectors expresses the oriented new edges as the successive prefixes of \(W\) through the marked first occurrences (choose the direction giving these prefixes). The old full face word remains. Conversely the old full face word and these definitions give all the enlarged facial rows by subtraction of successive prefixes. On the free old letters the prefixes form a basis. In first-occurrence order each is a word in earlier letters followed by the one new letter or its inverse. The new chord diagram by itself therefore has maximal genus too. Indeed its classes form a basis in the capped enlarged rotation over \(\mathbb F_2\), whose binary intersection form is nonsingular of rank \(q\). The intersection form on the new edges is computed in their inherited vertex order. Its rank already equals \(q\), forcing them to have one face after restricting to those edges.

This permits nonlocal words in a change of basis while the input class can be any maximal-genus diagram. It gives one adjacent comparison. A lower bound from the four classes would require simultaneous numerical orders for all comparisons and normal generation by the two full face lists.
