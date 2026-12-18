# Disjoint stopping pairs in successful quartic coset actions

For every \(m\ge1\) there is a successful action of the [quartic mother \(C_4*S_3\)](one-quartic-permutation-on-a-fixed-dihedral-schreier-cycle.md) with \(k=8m-1\) quartic cycles and \(t=3m\) hexagons. Both planar marginals are connected. Their [registration graph \(J\)](one-factorial-for-the-hexagons-in-the-quartic-mother.md) has two vertices and \(2m+1\) parallel edges, so its free rank is \(r=2m\).

Consider the native path inference used in the odd-pivot bound. In one hexagon it registers an unknown common piece by traversing between two occurrences of that piece on opposite shores, through already registered pieces. The traversed length is even. In the actions below there are \(m\) disjoint pairs of common pieces such that, even with every piece outside a given pair registered, this rule cannot recover its first member. Consequently every choice of spanning tree for \(J\), followed by arbitrarily many native path inferences, requires at least \(m-1=r/2-1\) further registrations supplied or inferred by a different rule. This is a limitation of that inference. It gives no lower count for the number of possible registrations: the relations in this example admit an immediate simultaneous simplification.

## Quartic permutations and the three relations

Use a seed on 28 sites. Its quartic permutation \(A\) has cycles
\[
 (0,1,11,18),\ (2,3,7,20),\ (4,10,9,22),\ (5,15,16,19),\
 (6,21,8,17),\ (12,13,14,23),\ (24,25,26,27).
\]
On each of the intervals \(6j,\ldots,6j+5\), \(j=0,1,2\), let \(B\) pair positions \((0,1),(2,3),(4,5)\), and \(C\) pair \((1,2),(3,4),(5,0)\). On the remaining sites they have the identical pairs
\[
 (18,19),\ (20,27),\ (21,24),\ (22,23),\ (25,26).
\]
The seed has output pair \((25,26)\). The repeat tile on 32 sites adds \((28,29,30,31)\) to \(A\) and replaces the identical pair \((18,19)\) by \((18,28),(19,29),(30,31)\) in both matchings. Its input pair is \((18,28)\) and its output pair is \((30,31)\).

In either piece \(\langle A,B\rangle\) and \(\langle A,C\rangle\) are transitive. Each of \(A^{-1}B,A^{-1}C\) has nine cycles on the seed and ten on the tile, giving the connected planar Euler equalities. With only the identical pairs kept, the \(A\)-cycles form three connected common pieces. Writing them as \(a,b,c\), the successive common-piece labels on sites \(0,\ldots,17\), grouped by hexagon, are
\[
  (a,a,b,b,c,a),\quad (b,b,b,c,c,a),\quad (c,c,c,a,a,b).
\]
This list is the same in both pieces. Each resulting cyclic word in the dipole has one run of each name, of lengths three, two, one, in that order up to rotation. Since crossing signs alternate, a run of two cancels and a run of three leaves one crossing. The three rows therefore equate all three dipole edges as groupoid arrows. This kills the rank-two free group integrally and nonabelianly.

## Connecting the pieces and preserving the single dihedral polygon

Take a seed followed by \(m-1\) repeat tiles. To join an output pair \((s_0,s_1)\) to the next input pair \((d_0,d_1)\), replace these two pairs by \((s_0,d_0),(s_1,d_1)\) in **both** matchings. Keep \(A\) fixed. This preserves every hexagon. The outgoing pair is an internal loop at one quartic vertex, hence removing it keeps its common piece connected. After deleting the incoming pair, each component of its old common piece contains one of its ends unless that piece is still connected. The two new pairs thus merge precisely the two incident common pieces. The input and output of every repeat tile belong to the same common piece. Altogether one central piece is shared by all units, with two private pieces per unit. Each marginal stays connected and satisfies the planar Euler equality. Indeed \(A^{-1}B\) in the output chart fixes \(s_0\), since \(A s_0=B s_0=s_1\); the outgoing sites therefore lie in distinct face cycles. Re-pairing right-multiplies the old face permutation on the disjoint union by the two transpositions \((s_0,d_1)(s_1,d_0)\). Both merge face cycles, even if the incoming sites lie in one cycle. The face count drops by two, as required for the union of two connected planar marginals to become one. The identical calculation holds with \(C\) in place of \(B\). All hexagon relations together identify each private piece with the common central one, proving triviality of the filled stabilizer for every \(m\).

It remains to check the additional single-polygon condition for \(C,Q=A^{-1}BA\). At a marked pair \((x_0,x_1)\), open the \(C\)-edge and the \(Q\)-edge corresponding to that same \(B\)-pair; call their halfedge ends \(C_i\) at \(x_i\) and \(Q_i\) at \(A^{-1}x_i\). A prefix opened at its output consists of two paths pairing \(C_0\) with \(Q_1\) and \(C_1\) with \(Q_0\), with no other components. On the seed this follows directly from the two matchings. With both ends of the repeat tile open, its four paths pair the following terminals (superscripts distinguish input and output):
\[
 (C_0^{\rm in},C_1^{\rm in}),\quad (Q_0^{\rm in},Q_0^{\rm out}),\quad
 (Q_1^{\rm in},C_1^{\rm out}),\quad (C_0^{\rm out},Q_1^{\rm out}).
\]
They exhaust the tile. Sewing the last prefix to the input joins equal indices and equal colours across the seam. The first three tile paths together with the two prefix paths connect \(Q_0^{\rm out}\) to \(C_1^{\rm out}\); the fourth is unchanged. Induction gives the stated prefix pairing. Closing the last \(C\)- and \(Q\)-edges makes one alternating polygon. Consequently these are actual actions on the prescribed numerical dihedral cosets after relabelling along that polygon.

## Why the native pivot stops

Fix one unit with private names \(x,y\) and suppose both are unknown. Even if its central name is registered, each of the three hexagons has only a single contiguous run of that central name. The two ends of this run meet the two **different** private names. Every successive occurrence of an unknown name after skipping registered sites therefore either has a different name or follows an identical name in a single step within its run. In the latter case both sides of the step belong to one marginal; an even path returning to that unknown name cannot be read. No other hexagon uses either private name. This proves the stopping assertion for this pair independently of all the others. A tree of the two-vertex dipole registers only one name and hence touches at most one of the \(m\) private pairs.

[Verification of the two finite transition tables and the joined actions](verify_quartic_stopping_pairs.py)
