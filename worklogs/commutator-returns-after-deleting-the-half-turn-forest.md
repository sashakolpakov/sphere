# Commutator returns after deleting the half-turn forest

Take the [half-turn reduction](the-half-turn-forest-and-its-integral-alternating-matrix.md).
Write $B=A^q,\ Uo=Bo,\ V=AU,\ W=BV$ on $2q$ names with $A$ full.
Assume $B,V$ are transitive together and the graph of the $U$
cycles joined by $B$ pairs becomes a forest on deleting the loop
at $o$. Both are necessary under the binary test at the prescribed
cycle sum. Write
$$
              B'=V^{-1}BV=U^{-1}BU,\qquad L=BB' .
$$
Use traversal order for products of labels and rightmost-first
order for permutations.

## A second mother with no tree data

Use the index-$2q$ action of
$$
           \Lambda=C_2*\mathbb Z=\langle b,v\mid b^2=1\rangle,
            \qquad b\mapsto B,\quad v\mapsto V .
$$
The **positive quotient** of the three-copy action is exactly
the following quotient of the point stabilizer in $\Lambda$.
Kill the first returns with all access paths of

* $v$ on every cycle,
* $bv$ on every cycle except the one at $o$,
* $bv^{-1}bv$ on every joint orbit of $B,B'$ except the one
  at $o$. Use either of the two $L$ cycles on such an orbit.

These returns describe the entire group over noncommuting labels.
In particular for prescribed $B,V,o$, every compatible choice
of $U,A$ satisfying the forest assumptions gives the same positive
quotient. This is the quotient obtained by setting the auxiliary
letters of the [independent exponent test](independent-exponents-in-the-free-mother-return-test.md)
equal to one. Its sufficiency in the restricted
[three-copy construction](three-shifted-copies-with-fixed-coefficients-in-the-free-mother.md#a-converse-using-only-the-positive-quotient)
uses the converse there.

Collapse the $b$ pairs. The directed $v$ arrow labelled $h_i$
goes from the pair of $i$ to the pair of $Vi$. Pin a spanning
tree of this connected graph. The first two families are precisely
the positive products of $h$ on the indicated cycles of $V,W$.
One step for the third has product
$$
                         h_i h_{B'i}^{-1}
$$
and ends at $Li$. The other $L$ cycle reads the inverse product
up to cyclic shift, including when $B,B'$ agree on a pair.

## Eliminating the variables

Start with one letter $x_i$ per name other than $o$ and positive
products around the $U,V,W$ cycles avoiding $o$. Introduce $x_o$
and the $V$ product through $o$ as its definition. Replace
$$
                   x_i=z_i^{-1} h_i z_{Vi},\qquad z_i=z_{Bi}
$$
with $z_o=1$ and $h_i=1$ along the chosen spanning tree.
This is an invertible change of free generators by solving the
tree first. The $V,W$ products now use $h$ alone since
$z_{Vi}=z_{Wi}$.

Use new variables $y_i=z_{Ai}z_i^{-1}$ on the pairs. The $q-1$
variables other than $y_o=y_{Bo}$ are freely interchangeable
with the unpinned $z$'s. Indeed $A$ induces one cycle of the
pairs and we omit one step. At each $U$ cycle other than the
one at $o$, moving the initial $z$ factor around the product
leaves the cyclic word
$$
                             \prod_i y_i h_i .
$$
The missing $y_o$ never occurs. Every other $y$ appears at the
two ends of one forest edge, once at each.

Strip the tree at $o$ toward its missing row. This defines all
its edge letters and leaves no relation. In each other tree
take the displayed products at one part of the bipartition and
their inverses at the other. Eliminate one edge variable at a
time, joining the two cyclic words at its opposite occurrences.
A tree leaves exactly one word, and no choice of order affects
its cyclic reading. Indeed after $h_i$ on the positive side,
the occurrence $y_{Ui}$ is joined to its inverse at $BUi$.
This is followed by $h_{U^{-1}BUi}^{-1}$ and then the inverse
of the $y$ at that same name. The next positive letter is
$h_{BU^{-1}BUi}$. Thus the remaining word is exactly the indicated
$L$ return. The [two-matching orbit calculation](the-half-turn-forest-and-its-integral-alternating-matrix.md#counting-from-either-end)
shows these are all the orbits outside the root. All eliminations
were by free substitutions, proving the claimed identification.

## A balanced presentation of order r

Assume $c(U)+c(V)+c(W)=2q+2$ and put $r=c(U)-q$.
There are exactly $r$ third-family words after the omission.
The stabilizer quotient can be written on $r$ generators with
these $r$ words as its only relations.

Use the bipartite graph of $V$ and $W$ cycles with edge $i$.
It is connected and stays connected when the edges indexed by
the pinned tree are deleted. Otherwise take the edges of a
nontrivial cut in that tree. They form a nonempty binary sum
of closed walks on the $B$ pairs, impossible for a tree.
Choose a spanning tree of this remaining graph of cycles,
rooted at the omitted $W$ word. Eliminate the edge generators
from leaves first using the $V,W$ words. Each occurs exactly
once at the corresponding leaf and once at its parent.
The number of remaining generators is
$$
             2q-(q-1)-(c(V)+c(W)-1)=r .
$$
There is no cost assertion about the length of fully expanded
words. Keeping definitions for the eliminated letters uses
linear total length, since every cycle word is used once.

## A version with every return, at smaller index

There is also an exact count using $\Lambda$ **without omissions**
or auxiliary letters. On $2m$ names take $B$ fixed-point-free
involutory and $V$ arbitrary, with $B,V$ transitive together.
Set $W=BV,\ B'=V^{-1}BV$. Require
$$
 c(V)+c(W)+o(B,B')=m+4 ,
 \qquad\text{all cycles of }V,W\text{ even}.                        \tag{1}
$$
Require normal generation in a point stabilizer by the returns of
$v,bv,bv^{-1}bv$. Count the simultaneous conjugacy classes by $E_m$.

On a pass, the point stabilizer is contained in the kernel of
$\Lambda\to C_2^2$ sending $b,v$ to the respective basis vectors.
Indeed each indicated return and each conjugate maps to zero.
Thus the names admit two bits, with $B$ changing just the first
and $V$ just the second. They are determined up to four choices
by transitivity. Index the names with first bit zero by $i$ and
name their $B$ partners correspondingly. We get
$$
                      V=(p,y)
$$
where $p,y$ are permutations on $m$ names both exchanging the
second-bit classes. In particular $m$ must be even. In the
collapsed $B$ graph these are exactly the two free generators.
The $V$ returns read the pure cycles, the $W$ returns read the
alternating cycles of $py$, and the third family reads the
cycles of $p^{-1}y$ by starting on the $y$ side. The two copies
of the last family are inverse as before.

Conversely every such two-generator pass with total cycle count
$m+4$ gives these permutations. By the
[four matching dictionary](one-common-insertion-in-the-four-returns-of-the-free-mother.md#the-four-matchings-and-the-two-omissions)
this identifies the count with that of contracted passing
four-colour tables up to a factor of at most four, from the
choice of bits. In particular
$$
 E_m\le48 S_m,\qquad
              S_N\le C^N\sum_{d=1}^{12N} E_{2d} .
$$
The second bound absorbs the constant choice of bits in the
contracted-table comparison. Here $2m$ is the coset index in the
two-generator mother with a single involution.

[Checks of the group presentations and the full-return dictionary](verify_half_turn_group.py)
