# One moving edge type and three turns in the cubic mother

Use the [four-copy cubic system](four-copies-per-edge-of-an-arbitrary-cubic-schreier-graph.md). Take any connected bipartite cubic graph with a proper edge colouring \(0,1,2\), putting these colours in the same cyclic order at every vertex. On colours 1 and 2 use parameter zero. On colour 0 use either zero or two, independently. The full return group of this family has the following equivalent description.

Take an arbitrary connected rotation graph \(H\) on \(2n\) darts, with vertex rotation \(\tau\) and edge involution \(J\) without fixed darts. From a dart, move by \(\tau^{-1}\) and cross its edge by \(J\); next move by \(\tau\) and cross; next move by \(\tau^{-1}\) and cross. Repeat until returning to the starting dart **at the same phase**. In the free group of the graph, fill the ordinary edge word along every such circuit. This is precisely the cubic return group. There is no restriction on the valences, loops or multiple edges of \(H\). Each distinct unlabelled \(H\) has a realization on \(2n\) cubic vertices, with at most exponentially many distinct readings per unlabelled cubic graph. Thus superexponential inventory among the passing \(H\) would suffice for the sphere bound.

## The two tracks from each shore

Contract the colour-zero matching and name its \(n\) edges as sheets. The other colours give arrows \(x,y\) from the left shore to the right, hence two permutations of the sheets. Write \(M\) for the zero-parameter sheets on colour 0. In path words read from left to right, writing \(X=x^{-1},Y=y^{-1}\). The crossing parity rule selects one orientation for each circuit: use even departing slots on the left and odd ones on the right. Here is the complete first return to a colour-zero dart when \(i\notin M\), recording the word and the next track.

| Departing shore and slot | Word | Next shore and slot |
|---|---|---|
| Left 0 | \(XyX\) | Left 2 |
| Left 2 | \(YxY\) | Left 0 |
| Right 1 | \(y\) | Right 1 |
| Right 3 | \(x\) | Right 3 |

The turn sends slot \(s\) to \(3-s\), advancing to the next half-edge if \(s\ge2\) and taking the previous one otherwise. This gives all four entries, independent of the sheets visited on colours 1 and 2. At \(i\in M\), interchange the two entries on the same departing shore. Indeed the crossing changes the receiving slot by two. All directed states reach this table since the four walks use respectively four, four, two and two departing states of the lifted template, exhausting all twelve per sheet.

On the right the two circuits of the base give a system of circuits on the cover, jointly using every directed arrow of colours 1 and 2 exactly once. At each sheet there are two corners, named by their outgoing arrow type, with bits 0 for \(x\) and 1 for \(y\). The corner with outgoing bit \(e\) at sheet \(i\) has incoming bit \(e\oplus 1_M(i)\). Write \(p_0=x,p_1=y\). The rotation on these corners and the sheet pairing are
\[
 \tau(i,e)=(p_e(i),e\oplus 1_M(p_e(i))),\qquad J(i,e)=(i,1-e).
\]
The cycles of \(\tau\) are the right circuits.

After filling their words, one may replace each right circuit by a vertex and its occurrences by spokes to the old sheet vertices. For a direct groupoid check send an original directed arrow with initial corner \(v\) to the spoke from its sheet to the new vertex followed by the inverse spoke at \(\tau v\). This kills the circuit word by telescoping. Choosing one spoke per new vertex as tree edge gives the inverse substitution along the original circuit, with consistency exactly its filled return. The old sheet vertices have two spokes and may now be suppressed. This gives the graph \(H\) above. Traversing a sheet between different corners reads its edge; staying at a corner reads the empty path. This substitution uses arrow identities even when the two permutations have identical images or an arrow fixes its starting sheet.

## Reading the remaining group

Name left track 0 or 2 by its bit \(e\), respectively 0 or 1. At sheet \(i\) it starts at the corner \(v=(i,e)\). The first arrow goes backwards with type \(f=e\oplus 1_M(i)\), the middle one forwards with the other type, and the last one backwards with type \(f\). A step backwards within one circuit reaches \(\tau^{-1}v\), and a step forwards reaches \(\tau v\). At either internal join the two arrows of distinct types are both original incoming arrows or both original outgoing arrows, hence the walk changes corner there. The last backwards step reaches an outgoing corner of type \(f\), while the next left track has bit \(1-f\), also requiring the crossing \(J\). This proves the claimed three-turn rule, including every sheet edge read and its direction.

For any connected \(H\), colour its darts with bits \(\epsilon\) so that both \(J\) and \(\tau^{-1}J\tau\) interchange the two bits. Such a colouring exists because the union of two perfect matchings consists of alternating even cycles, including doubled edges. Take the edges of \(H\) as sheets. From each dart \(v\) prescribe an arrow of type \(\epsilon(v)\) from \([v]\) to \([\tau v]\), where brackets denote a \(J\)-pair. The two bit conditions give one outgoing and one incoming arrow of each type at every sheet. Put \(1_M([v])=\epsilon(v)\oplus\epsilon(\tau^{-1}v)\), independent of the dart chosen on its edge. The resulting graph is connected by transitivity of \(\langle\tau,J\rangle\), and reconstructs \(\tau,J\) under the preceding formulas. Conversely a cubic graph recovers \(x,y,M\) and \(H\) from its choice of shore, three edge colours and one bit per colour-zero edge. There are at most \(2\cdot3^{3n}2^n\) such markings. No separate label ordering is needed.

## One exponent-two comparison

Use ordinary right-to-left permutation composition here. In \(F=\langle d,j\mid j^2=1\rangle\) let \(j\) act as \(J\) and \(d\) as \(J\tau^{-1}\). The graph group above is exactly the point stabilizer filled at the first returns of the three words
\[
                       j,\qquad d^{-1}j,\qquad d^2j d^{-1}j .
\]
Indeed \(d^{-1}j\) acts by the vertex rotation and its returns collapse the rotations to graph vertices; the \(j\)-arrows are its unoriented edges. The three-step walk is \(d(jd^{-1}j)d\), cyclically conjugate to the last displayed word, including its edge readings in this presentation. Thus the last word compares \(d^2\) with \(jdj\).

If all valences are even and the residual group is trivial, the point stabilizer lies in the kernel of \(j\)-exponent parity in this basis. All \(j\)-returns have length two, all vertex returns have even length, and the third peripheral has even \(j\)-exponent already. Hence that parity descends to the residual and is zero there. The action consequently has two blocks exchanged by \(j\) and preserved by \(d\). In the parity subgroup, free on \(d,jdj\), the peripheral systems reduce to
\[
                      ab,\qquad a^2 b^{-1},\qquad b^2 a^{-1},
                      \qquad a=d,\ \ b=jdj .
\]
Here the vertex first returns come from \((d^{-1}j)^2=a^{-1}b^{-1}\), and the other shore gives the same family up to conjugacy and inversion. Odd valences allow actions outside this two-block reduction.

[Literal cubic-word and inverse-construction checks](verify_one_moving_cubic_edge_type.py)
