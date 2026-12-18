# A single negative letter per row in the flag mother

The [four-site path criterion](four-site-involution-blocks-and-the-two-binary-operations-in-the-flag-mother.md)
admits a further exact reduction. Both kinds of binary trees can
be forgotten. There is just one unknown bijection on a prescribed
plane map, with the group condition expressed by uniqueness of
its lifts. Here is the word version first.

Take $k$ letters $x_i$. Take $k$ **linear** words $W_i$ with a
total of $m$ positive occurrences, with every word length and
every letter multiplicity at least two. Give the occurrences
of each letter a linear order independently of their order in
the words. Require the letter incidence graph, with edge $ij$
for $x_j$ occurring in $W_i$, to be connected. Put $n=m-k$.
The tests are
$$
                 \langle x_i\mid x_i=W_i\rangle=1
$$
and planarity of the following specified rotations.

For each positive occurrence $a$ use a departing dart $R(a)$
and an arriving dart $L(a)$. There is also one negative occurrence
$x_i^{-1}$ per row. Write $N_i$ for its arriving dart and $M_i$
for its departing dart. Along the cyclic row $x_i^{-1}W_i$ pair
each departing dart with the next arriving dart. This is the edge
involution $E$. For the linear column list $a_1,\ldots,a_l$ of
$x_i$, the two vertex rotations are
$$
  (N_i,R(a_1),\ldots,R(a_l)),\qquad
  (M_i,L(a_l),\ldots,L(a_1)).
$$
Write $R_*$ for the permutation of all these rotations.

The rotation graph is connected under the group and incidence
hypotheses. Component potentials give an additive character by
subtracting incoming from outgoing at each letter, since the
negative occurrence exchanges these two roles. The character
vanishes, so both copies of each letter are in the same component.
Incidence connectivity finishes the proof. With $2k$ vertices
and $m+k$ edges the planar equation is $c(R_*E)=n+2$.

Let $s_n$ count these systems up to renaming, including all choices
of column order. For the port count $f_n$ we have
$$
                      s_n\le f_n\le 16^n s_n.                    \tag{1}
$$
Consequently a uniform exponential bound on $s_n$ is equivalent
to one on the sphere count, and unbounded rate transfers in both
directions.

## Contracting two forests

Use the directed wires of the four-site criterion. An all-$A$
directed cycle admits a nonzero character of the wire group.
Give its wires value one additively and all others zero. An all-$B$
cycle gives a dependence of the abelian relations. At each such
vertex take the equation equating the incoming cycle wire to the
outgoing cycle wire, then sum around the cycle. This is a nonempty
dependence and the matrix is square. Thus neither cycle occurs
in a passing graph.

There are $k$ wires going from $B$ to $A$. Each supports one
ordered binary tree of $A$ vertices, directed outwards, and one
ordered binary tree of $B$ vertices directed inwards. Indeed every
$A$ has exactly one entering wire and every $B$ exactly one
leaving wire, and following these backwards or forwards must reach
such a root. The remaining wires from $A$ to $B$ form a bijection
between the leaves of the two forests. There are $n+k=m$ of them.

The $B$ equations identify every wire of its tree with the root
$x_i$. The $A$ equations express its root as the ordered product
of leaf letters. Thus the $A$ leaf lists are the rows and the
$B$ leaf lists are the columns. Connectivity is exactly that of
the incidence graph. Conversely one can expand every list by an
arbitrary ordered full binary tree. Their total number for a fixed
system is at most $4^n$ on each side since a tree with $j$ internal
vertices has at most $4^j$ shapes.

## Tracing the four permutations without the trees

Each internal node corresponds to the unique gap between the
leaves of its left and right subtrees. The unused output for choice
$i=0$ at an $A$ node leads to the leaf immediately right of that
gap, since after taking the right branch one always takes the left
branch. Choice $i=1$ leads to the leaf immediately left of the gap.
The root leads to the first or last leaf, respectively. On the $B$
side the precise reverse rules apply for input $j$. These bijections
describe every leaf once at each choice.

Thus $P_{ij}$ starts at a row gap, uses the above leaf bijection,
and ends on a column gap. If it reaches a column root, continue
at the paired row root. Closed paths confined to roots contribute
$C_{ij}$. Equivalently, identify the $k$ roots on both sides by
index and the two sets of $n$ gaps by any fixed correspondence.
The $m$-site leaf bijection is a permutation. Its first return
on gaps gives $P_{ij}$ and its cycles avoiding gaps give $C_{ij}$.

Follow a face by alternating $E$ with $R_*$. Write left and right
for the two leaves next to the current gap in its own list. The
following table gives the passage from gap to gap.

| Starting dart | First step | Terminal dart | Bijection |
|---|---|---|---|
| $L(\text{right of row gap})$ | $R_*$ | $L(\text{left of column gap})$ | $P_{00}$ |
| $L(\text{left of column gap})$ | $E$ | $R(\text{left of row gap})$ | $P_{01}^{-1}$ |
| $R(\text{left of row gap})$ | $R_*$ | $R(\text{right of column gap})$ | $P_{11}$ |
| $R(\text{right of column gap})$ | $E$ | $L(\text{right of row gap})$ | $P_{10}^{-1}$ |

Indeed in the first line the rotation takes a step backwards
in the column. If already at the first leaf it goes to $M_i$,
then $E$ goes to the first leaf in row $i$. In the second line
$E$ moves back in the row or reaches $M_i$, after which the
rotation takes the last column leaf. In the third line the
rotation advances in the column or reaches $N_i$, followed by
$E$ to the last row leaf. In the fourth line $E$ advances in the
row or reaches $N_i$, followed by the rotation to the first
column leaf. Thus in each line a path without a gap is exactly
a root-only circuit of that routing, reversed in the two inverse
lines. These alternatives exhaust all faces, distinguishing a
dart about to take an edge from one about to take a rotation.

A full lap of the table acts on row gaps by
$P_{10}^{-1}P_{11}P_{01}^{-1}P_{00}$. Its inverse is a cyclic
rearrangement of $P_{11}^{-1}P_{10}P_{00}^{-1}P_{01}$. This proves
the identity
$$
       c(R_*E)=\sum_{i,j} C_{ij}
                   +c(P_{11}^{-1}P_{10}P_{00}^{-1}P_{01})
$$
and (1).

## A single unknown bijection and its lifts

Keep the plane map with its incoming and outgoing vertex types
and marked $M,N$ darts, forgetting all names. There are at most
$C^n$ such rooted records since $k\le n$ and there are at most
$3n$ edges. For example one can encode a plane spanning tree,
counts of remaining ends in its corners and their noncrossing
pairing. Regard the unmarked darts as ports ordered from the
marked dart in the prescribed directions, reversed at incoming
vertices. An edge connects $M$ to a left port, a right port to
$N$, or a right port to a left port. Require that every walk
starting at an $M$ visit at least two positive occurrences.

Choose a degree-preserving bijection $P$ from incoming to outgoing
vertices. It pairs the positive ports by ordinal. Start at the
$M$ of an incoming vertex $i$ and follow its edge. Whenever a
left port is reached, use $P$ to pass to the corresponding right
port, and follow its edge. End at an $N$ dart. Require all ports
to be covered by these walks, with no closed leftover circuit.
Their endpoint bijection $\Phi(P)$ must satisfy
$$
                              \Phi(P)=P .
$$
Thus the $N$ reached from the $M$ of $i$ is exactly the one for
the negative occurrence of the same letter. This test recovers
all the rows and columns, naming a letter by its incoming vertex.


Take identical copies of this record on an arbitrary set of sheets.
For each incoming vertex $i$ allow a permutation $h_i$ of the
sheets when going to its $P$ mate, the same at every ordinal.
Edges of the record preserve the sheets. The lifted endpoint
equation says exactly
$$
             h_i=h_{j_1}\cdots h_{j_l},\qquad
                  W_i=x_{j_1}\cdots x_{j_l},
$$
using right actions. Thus the full group test is equivalent to
the identity lift being the unique solution on **every** sheet set.
Indeed a nontrivial presented group acts on itself by right
multiplication. Finite sheets alone would require a separate
argument. For the abelian test it suffices to use translations
of a rational vector space. Their linear system has coefficient
matrix $I-(|W_i|_{x_j})_{ij}$.

It follows that the growth question is equivalent to bounding
the maximum number of these fixed bijections with unique lifts on
one marked plane map. A root kills all map automorphisms by
propagation, and forgetting it costs at most $6n$ choices.
This isolates the unknown permutation even when the two directed
forests have arbitrarily different shapes.

[Checks of the forest compression and the face identity](verify_negative_letter_returns.py)
