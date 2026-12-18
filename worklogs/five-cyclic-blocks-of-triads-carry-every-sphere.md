# Five cyclic blocks suffice even with every moving cycle of length five

In the [three-site section of the mother group](three-sheet-square-packets-and-their-two-red-rotations.md), take five blocks, each with $2m$ copies of the natural three-site action of two adjacent transpositions. The third permutation advances by one block and has order five. Let $E_m$ count simultaneous-conjugacy classes passing the square stabilizer test in this family. Then
$$
                    S_N\le E_{36N},\qquad E_m\le96S_{120m}.
$$
Thus the [upper bound of five](imprimitive-quotients-of-the-three-site-square-action.md) on blocks fixed by both transpositions is sharp, even for a subfamily carrying the whole counting problem. The [role-uniform exclusion](three-and-four-cyclic-triad-blocks-carry-the-pure-pair.md) at five still applies. Here two different triples in a block have different transitions between roles.

In fact one fixed 30-site quotient suffices. Its lifts below have exactly the full filled stabilizers of arbitrary pure permutation pairs on $m$ letters. Their simultaneous-conjugacy classes recover those pairs without any counting loss. This statement applies before testing normal generation.

## The base action and the words

Use the [phase graph calculation](three-and-four-cyclic-triad-blocks-carry-the-pure-pair.md) first with the reference permutation $P$ that simply advances the five phases at slots $0,\ldots,5$. Each line gives two ordered triples of slots. In a triple $(u,v,w)$ put $R=(u\,v)$, $S=(v\,w)$ and $T=RSR=(u\,w)$.

| Phase | First triple | Second triple |
|---:|:---:|:---:|
| 0 | 012 | 345 |
| 1 | 201 | 543 |
| 2 | 034 | 512 |
| 3 | 231 | 450 |
| 4 | 042 | 135 |

The $R,S$ singleton and digon returns collapse each triple to a vertex. Edge $6j+i+1$ goes from the triple containing slot $i$ at phase $j$ to the triple containing that slot at phase $j+1$ modulo five. The graph has 10 vertices, 30 edges and free rank 21. Use edges $1,4,7,8,10,13,14,19,20$ as a spanning tree.

For the four families $P,PR,PT,PRT$ in this order, number the six circuits by the slot of the first departing edge in phase zero, giving row numbers 0 through 23. To read a row follow its current edge and then do the prescribed turn $1,R,T,RT$ in the new triple. Each returns to its initial slot after five edges. Write products of edge letters in chronological order. In the following list each pair is (row, edge eliminated). In the current cyclic reduction of that row the edge occurs exactly once, with either sign.

    (9,29) (12,17) (3,16) (17,6) (23,24) (10,5) (14,3)
    (15,12) (5,15) (18,9) (6,18) (22,28) (11,11) (4,23)
    (16,27) (21,30) (8,25) (2,26) (13,2)

The remaining free letters are $x=e_{21},y=e_{22}$. All unlisted edges are one.

| Edges | Transport |
|:---|:---|
| 2 | $x^{-1}yx$ |
| 9,16,25 | $x^{-1}$ |
| 12,24 | $x^{-1}y$ |
| 18,26,28,30 | $y^{-1}x$ |
| 21 | $x$ |
| 22 | $y$ |

Rows $0,1,7,19,20$ have words
$$
 x^{-1},\qquad x^{-1}yxy^{-1}x,\qquad x^{-1}yxy^{-1},\qquad x^{-1}yx,\qquad y^{-1}.
$$
Up to conjugacy and inversion these are the two free letters and their commutator. The [verifier](verify_five_block_triad_lifts.py) derives the rows from the five slot lists and performs every elimination. In particular freeness follows from the elimination sequence as well as the explicit residual substitutions.

## The full lifted group and the change of reference

On $m$ copies of each base site let all local turns preserve the copy. Give each $P$-edge the indicated transport with $x=L,y=M$ any permutations of the copies. The tree gauges, followed by the two surviving loop transports, show that the lifted action is transitive precisely when $\langle L,M\rangle$ is transitive. The nineteen erased rows have identity transport. Every lift from every copy is a native first return, since its projection traverses exactly one base cycle. Consequently their based lifts kill the whole normal kernel of the free elimination inside the copy stabilizer. A surviving base word contributes precisely its first returns under the surviving two-letter action. The resulting group is the stabilizer in $F(x,y)$ filled at $x,y,[x,y]$. This reasoning uses the actual words, allowing nonabelian residual groups.

The six $PT$ rows all lie among the nineteen erased rows. Thus every $PT$-cycle in the lift has length five. Use the final coordinates
$$
                 P'=PT,\qquad R'=S,\qquad S'=R,\qquad T'=SRS=T.
$$
Indeed in the triple action $S=TRT$, and the four new families $P',P'R',P'T',P'R'T'$ are $PT,PRT,P,PR$ respectively. This changes no edge word after collapsing the local triple trees. At each site the outgoing edge for the new reference is the old outgoing edge at its $T$-mate. This is a bijection of directed edges preserving both endpoint triples. In these coordinates the three independent generators can already be taken in $C_5*C_2*C_2$, using the native fifth powers and the squares of the local generators. The fixed sites of the two local generators still contribute their singleton returns.

## Recognition and counting

Undo the change of reference using the named permutations. Give every site its initial colour according to which of $R,T$ fixes it, including the possibility that neither fixes it. At each round replace the colour by the tuple of the old colour and the old colours of its $P,R,T$ successors in that order. On the base, three successive rounds give 9, 28, 30 colours. In every lift the same tuples therefore determine every base site, regardless of the two copy permutations. Once these fibres are recognized, the tree edges and the local turns propagate any one labelling of the root fibre to the rest. Reading edges 21 and 22 recovers $L,M$ up to one common relabelling. Conversely a common conjugacy of the pair gives an isomorphism of the actions.

The [pure-pair injection](pure-triple-origamis-encode-sphere-triangulations.md) gives the first inequality, and the [direct square realization](four-tetrahedra-per-square-schreier-site.md) at $30m$ sites gives the second. The specific lifted stock is counted up to conjugacy by precisely the passing pair classes. Thus for the passing fraction $z_m$ among two independent uniform permutations its size lies between $m!z_m$ and $m\,m!z_m$. Its logarithmic count per site is unbounded exactly when $m z_m^{1/m}$ is unbounded. The construction fixes the quotient and reference order, leaving the estimate for $z_m$ to the two free letters.
