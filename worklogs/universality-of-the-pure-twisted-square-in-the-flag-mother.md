# The pure twisted square is universal in the flag mother

Let $\Gamma=A_4*_{C_3}S_3$ be the flag mother. Write $c$ for
cycle count, including fixed points. Compose permutations rightmost
first and take prefixes in transposition length. For
$L=(0\,1\,\ldots\,n-1)$ define
$$
 k_n=\max_{Y,Z\le L\,,\ \langle Y,Z\rangle\ {\rm transitive}}
 \#\left\{D\in S_n\ \middle|\
 D^2=YDZ,\quad
 \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1\right\}.
$$

In this maximum require in addition that the cycle lengths of $Y$
are at most 3, those of $Z$ at most 4, and those of $D$ in
$\{12,13,14,18,19,20,21,22\}$. An empty inventory has count zero.

**Theorem.** For an absolute $K$ and $n\ge3$,
$$
        k_n\le 48n S_{6n},\qquad
        S_N\le K^N \max_{360N\le n<420N} k_n .
$$
Thus either growth bound for unmarked spheres is equivalent to the
same bound for the largest number of rigid solutions of **one**
twisted square on a connected pair of prefixes. In the three-block
Schreier action the third permutation has order three, with all
cycles of length three. There are no additional identifications of
its letters.

The first inequality follows from the [three-block calculation](a-twisted-square-in-the-three-block-mother-action.md).
We prove the other direction. Start with the [visible component
construction](pinning-the-visible-components-of-a-universal-twisted-square.md).
The issue is that its spanning tree pins leave a matching in the cube.
We will drop one redundant old relator for each letter pinned, using
two spanning trees simultaneously.

## The two graphs of a square

Take permutations $B,C$ and set
$$
      D=CB,\qquad Z=B^{-1}CB,\qquad Y=CBC^{-1},\qquad
      W=Y^{-1}Z .
$$
On $s$ names let $u_i$ denote the orbit of $i$ under $Y,Z$, and
$g_i$ its orbit under $C,W$. Suppose both orbit counts equal $o$ and
$$
               c(Y)+c(Z)+c(W)=s+2o .                           \tag{1}
$$
Use one edge per index in each of two graphs, allowing loops.
The graphs are
$$
   \text{letter }i:\quad u_i\longrightarrow u_{Di},
   \qquad
   \text{row }i:\quad g_i\longrightarrow g_{Di}.
$$

**Row deletion lemma.** In the presentation with rows
$r_i:x_i x_{Di}=x_{Zi}$ the rows of any forest in the second
graph can all be omitted without changing the group.

To prove this, put $P=D^{-2}ZD$. Mapping names by $D$ carries
the $P,Z$-orbits to the $g$-classes, since $DZD^{-1}=C$ and
$DPD^{-1}=D^{-1}Z=C^{-1}W$. Also $P$ is conjugate to
$B^{-1}=ZD^{-1}$, and $P^{-1}Z^{-1}=D^{-1}W^{-1}D$.
Hence
$$
              c(P)+c(Z)+c(P^{-1}Z^{-1})=s+2o .
$$
For each $i$ use the cyclic word
$$
        s_i=x_i^{-1}x_{Zi}\,x_{D^2i}x_{ZDi}^{-1}.
$$
Given either of $r_i,r_{Di}$, the other is equivalent to $s_i=1$.
The row $r_j$ is used at $j$ and $D^{-1}j$, lying over the
endpoints $g_{Dj}$ and $g_j$.

In each $P,Z$-orbit any one $s_i$ follows from the others.
Here is a word proof. Pair the second side of word $i$ with the
first of word $Zi$, and the fourth with the third of word $Pi$.
Each pair has inverse letters. Identify their ends in opposite
order. The corners between sides 1 and 2 follow $Z$, those between
3 and 4 follow $P$, and the remaining corners alternate, following
$P^{-1}Z^{-1}$ every two steps. This counts $s+2o$ corner classes.

In each orbit of size $h$ concatenate the words along a spanning
tree of the word adjacencies, cancelling the $h-1$ paired sides
used. The remaining $h+1$ pairs form a connected graph on the
corner classes of that orbit, because the concatenated boundary
traverses all remaining sides and corners. There are at most
$h+2$ classes there. Summing shows equality everywhere. Thus the
remaining graph is a tree, so its closed boundary word freely
reduces to the identity. Each concatenation multiplies cyclic
conjugates of two words. Consequently if all but one word are
trivial in a quotient, the last is trivial as well. Now take a
leaf of the omitted row forest. Only one word at this leaf still
needs a missing row, and the other row of this word is present.
Recover the missing row and continue. This proves the lemma
without abelianizing.

## Two ways to eliminate a letter

For a chosen old index $i$, add a name $j$ by one of the following
insertions. All choices use distinct old indices and fresh names.

| Insertion | Change to $B,C$ | Letter set to one | Row omitted |
|---|---|---|---|
| I | Insert $j$ after $Bi$ in $C$, fix $j$ in $B$ | $i$ | $i$ |
| II | Insert $j$ after $i$ in $B$, fix $j$ in $C$ | $i$ | $D^{-1}i$ |

Both insert $j$ after $i$ in $D$. In I, $Z$ also inserts $j$
after $i$ and $Y$ is conjugated by $(Di\ j)$. In II, $Z$ is
conjugated by $(i\ j)$ and $Y$ inserts $j$ after $Ci$. Thus
in I the row at $i$ kills $x_i$ and the new row eliminates
the private $x_j$. In II the row at $i$ kills $x_j$. Its
replacement at $j$ has the former first letter set to one,
and all right-hand uses of the old $x_i$ have become $x_j$.
The remaining $x_i$ is private to row $D^{-1}i$ and removes it.
These calculations also work together. In $Z$ the operations
just insert after the I names and rename the II names by their
fresh names, making the old II names fixed. A private II letter
would conflict with the removal of an I row only if the same row
were selected twice, which we exclude.

Suppose the letters form a spanning tree of the first graph, and
the omitted rows one of the second. Suppose also that the old
presentation becomes trivial after setting the tree letters to
one. Then the new presentation is trivial by the row deletion
lemma. In the application the old $\langle B,C\rangle$ is transitive,
which is preserved by the insertions. The new $Y,Z$ are transitive
as well. Indeed, on any square the assignment $x_i=w_{u_i}^{-1}w_{u_{Di}}$
for independent free letters $w$ satisfies all the rows by
$D^2=YDZ$. Triviality forces $D$ to preserve these orbits, hence
also $B=DZ^{-1}$ and $C=Y^{-1}D$ preserve them.

In each insertion $c(Y)+c(Z)$ increases by one, and $c(W)$
decreases by at most two. For the latter, first extend by a fixed
point, then use at most three transpositions in $Y^{-1}Z$.
Writing $n=s+o-1$, (1) gives a final sum of at least $n+2$.
Transitivity bounds the sum above by $n+2$ (the connected
permutation Euler inequality). Thus equality holds. The
[cycle-joining argument](seven-block-lifts-of-the-twisted-square.md#the-block-action-and-its-first-returns)
now gives a common full cycle above the new $Y,Z$.

## The two trees on a coloured flag action

Use the four-colour action on the flags of an input sphere. Write
$m=12N$ for the number of chambers on each shore. Lowercase
$a,b,c,d$ are colours and their matching involutions on the chambers.
Use sans serif letters for residue labels. At a chamber the symbol
$\mathsf{AC}$ means its orbit under $b,d$ and $\mathsf A$ means
its orbit under $b,c,d$. In general take the colours **omitted**
by the symbol as the generators. When counting a type, use its
distinct labels over all chambers.

Two ordinary bipartite graphs $J_1,J_2$ have parts
$\mathsf A,\mathsf C$ and $\mathsf B,\mathsf D$, respectively,
and edges $\mathsf{AC}$ and $\mathsf{BD}$ with their natural
endpoints. Both are connected. Indeed adjacent chambers retain
at least one endpoint, and every vertex occurs. Choose arbitrary
spanning trees $T_1,T_2$. Make a binary matrix with rows the
non-tree $\mathsf{BD}$ edges and columns the non-tree
$\mathsf{AC}$ edges. An entry is the parity of the number of
chambers carrying both labels.

**Complementary tree lemma.** This matrix is square and invertible.
In particular we can match the unused edges of $J_1$ and $J_2$ so
each pair occurs in one chamber.

For injectivity put a binary value on each $\mathsf{AC}$ edge,
zero on $T_1$, with even sum around every $\mathsf{BD}$ edge
outside $T_2$. The sums at the $\mathsf{BD}$ edges have zero
boundary at every $\mathsf B,\mathsf D$ vertex, since its
chambers pair under $d,b$ respectively, preserving $\mathsf{AC}$.
So the sums vanish even on $T_2$.

Inside a single $\mathsf B$ residue take the graph on
$\mathsf{AB},\mathsf{BC}$ labels with an edge per $d$ pair,
valued at the corresponding $\mathsf{AC}$ value. The cycles around
its $\mathsf{BD}$ labels span the binary cycle space. Indeed on
$2h$ chambers the graph is connected, with $h$ edges, and
the three two-colour orbit counts in this residue sum to $h+2$
by the three-colour equality for flag actions. The circuits around
$\mathsf{BD}$ therefore number one more than the cycle rank. Their
only dependence is their total sum, since the graph joining
$\mathsf{BD}$ labels across $d$ pairs is connected too.
Hence edge values are vertex differences. Use such vertex values
on $\mathsf{AB},\mathsf{BC}$ and repeat at $\mathsf D$ to give
values on $\mathsf{AD},\mathsf{CD}$. At each chamber we now have
$$
     z_{\mathsf{AC}}=z_{\mathsf{AB}}+z_{\mathsf{BC}}
                    =z_{\mathsf{AD}}+z_{\mathsf{CD}}.
$$
The remaining value $z_{\mathsf{BD}}=z_{\mathsf{AB}}+z_{\mathsf{AD}}
=z_{\mathsf{BC}}+z_{\mathsf{CD}}$ is invariant under $c,a$,
respectively, and so is well-defined.

All six values are now differences of four local potentials in
each chamber. Across a matching the three common potentials
change by a single constant. These constants sum to zero around
each two-colour return by following one common potential. The
input filled stabilizer has trivial binary abelianization, so
the constants are chamber differences. Adjusting the four local
potentials by those chamber offsets gives global potentials on
the four singleton residue types. Thus $z_{\mathsf{AC}}$ is
a gradient on $J_1$ and vanishes on $T_1$, hence everywhere.
Interchanging the two graphs proves injectivity for the transpose
as well. A nonzero determinant term gives the matching.

## Realizing both trees in the permutation table

Use exactly the [thirty-dart substitution](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations)
with $B$ the reversal of each step and $C$ the rotation of the
outgoing darts at a node. Here $s=30m$. The earlier calculation
gives (1), transitivity of $B,C$, and that killing a tree in
the letter graph leaves exactly the input group. This last fact
uses the first returns on $B,C,W$ and holds for every such tree.

For clarity, the following is the local calculation of both orbit
labels. On each path the lists are in order at its successive
nodes. The $u$ value at a node labels its incoming darts and the
$g$ value labels its outgoing darts. The four old paths run from
black to white, the black connector from node 0 to 2, the white
connector from 1 to 3. Along a colour path all entries refer to
residues shared by its two chambers.

| Path | $u$ at the nodes | $g$ at the nodes |
|---|---|---|
| $a$ | C, BD, CD, C | D, CD, B, D |
| $b$ | C, CD, A, A | D, AC, CD, D |
| $c$ | A, BD, AB, A | B, AB, D, B |
| $d$ | A, AB, C, C | B, AC, AB, B |
| black | C, A | D, B |
| white | C, BD, A | D, AC, B |

The entries can be checked by applying $Y,Z$ to the first
labelling and $C,W$ to the second, using the rotations
$(a,b,u),(a,v,b),(c,d,u),(c,v,d)$ at nodes 0 through 3,
where $u,v$ here denote the two connectors. This shows constancy
on orbits. For exactness, the first list has $o$ labels by the
visible component calculation. The second list has the same
number by the complementary tree lemma. It cannot split any
further. Indeed over $\mathbb F_2$ the row matrix
$M=I+[D]+[Z]$ (where $[D]x$ has entries $x_{Di}$)
has nullity at most $o-1$ since the letter tree kills the group.
On the left every vector $(h_{g_i}+h_{g_{Di}})_i$ annihilates
$M$, now using the actual orbits for $g$. This follows also
from the paired words in the row deletion lemma. These vectors
have dimension the actual number of $g$-orbits minus one since
$C,D$ act transitively. Thus the labels are exact on both sides.

Number the local darts from 0 in the displayed path order, two
per step (forward then backward). Choose the following letters.
The last two columns give the endpoints of the letter and of
the omitted row. The labels at 24 refer to a black chamber and
at 26 to a white chamber.

| Application | Dart | Insertion | Letter | Omitted row |
|---|---:|---|---|---|
| Once per CD | 1 | I | C, CD | CD, D |
| Once per AB | 13 | I | A, AB | AB, B |
| Once per edge of $T_2$ | 4 | I | C, BD | B, D |
| Once per edge of $T_1$ | 7 | I | C, A | AC, D |
| Matched pair in black chamber | 24 | II | A, BD | AC, D |
| Matched pair in white chamber | 26 | I | BD, A | D, AC |

In each of the first four lines use any occurrence of the indicated
label on the specified colour path. Every such label occurs and
is shared across that colour. In the last two lines choose one
witnessing chamber per matched pair. These choices have distinct
letter indices. The letter graph is $T_1$ with one leaf for every
CD, AB and BD. The row graph is $T_2$ with one leaf for every
CD, AB and AC. In particular no row is omitted twice. This
proves all the hypotheses of the simultaneous insertion argument.

## A fixed list of permitted cycle lengths

In fact choose $(a,b,c,d)$ to change flag ranks $(2,1,3,0)$,
respectively. Here changing rank $j<3$ swaps positions $j,j+1$
in the vertex order, and rank 3 crosses the facet. The
two-colour returns $ad,ab,bc,cd$ on either shore have lengths
$2,3,2,2$ respectively. The only pair involving an unbounded
edge degree, ranks 2 and 3, is absent.

Choose the black chambers for darts 1 and 7 disjointly. Each
CD label occurs at three black chambers by the $ab$ return.
Each AC label also occurs at three by the $bd$ return. A chamber
belongs to at most two of these requested sets. Hall's condition
follows by counting memberships. This choice affects none of the
tree arguments.

The original $B$ pairs acquire at most one inserted name each,
since only 24 uses II. In $C$ the I insertions take place after
darts $0,12,5,6,27$, respectively for $1,13,4,7,26$. The only
two in a common node rotation could be 0 and 6, precluded by the
disjoint choice. Thus $B,C$, and hence $Y,Z$ respectively,
have cycle lengths at most three and four.

The following are the cycles of $D$ on the thirty roles before
insertion. Each circuit acts on the chambers by the indicated
pair of colours, with direction or cyclic origin immaterial for
the length. Each traversal acquires at most the listed extra steps.

| Roles | Return | Extra steps |
|---|---|---:|
| 0 2 4 26 28 23 21 19 25 | $ad$ | 2 |
| 1 6 8 10 5 3 | $ab$ | 1 |
| 7 24 12 14 16 29 27 11 9 | $bc$ | 2 |
| 13 18 20 22 17 15 | $cd$ | 1 |

This gives the claimed list for $D$.

## Inventory

There are $o-1$ insertions, with $o\le5m$ since each residue type
uses at least one chamber of each shore. Thus $360N\le n<420N$.
Forgetting the original names loses at most exponentially many
possibilities. Indeed recover $B,C$ on all names from the square.
Mark the new names and bypass them in both permutations to read
the old $B,C$. A constant alphabet of path and step marks then
recovers the four-colour action and the flag inverse reads the
input. Renumbering by a common full cycle allows numerical $L$.
There are at most $\mathrm{Cat}_n^2$ pairs of prefixes and only
linearly many sizes, all absorbed in $K^N$. This proves the theorem.

[Direct checks of residue labels, the complementary matrix, both
trees and the final square group](verify_pure_square_trees.py)
