# Independent solutions of a fixed connected twisted square

For every $r\ge1$ there is a **single transitive pair** $Y,Z$ on $8r$
indices with a common full cycle above both in transposition length
for which
$$
       D^2=YDZ,\qquad
       \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1                 \tag{1}
$$
has at least $2^r$ different solutions $D$, even with the entire cycle
type $8^r$ prescribed. Only $D$ varies. The [three-block formula](a-twisted-square-in-the-three-block-mother-action.md)
therefore supplies at least $2^r/(8r)$ conjugacy classes of passing
point stabilizers in the free colour kernel of the flag mother, with
$S_{48r}\ge 2^r/(384r)$. The point of the bound is multiplicity for
one fixed right side pair including both full permutations.
The rate obtained by this product alone is exponential.

## The eight indices

Use the following arrays of images, starting at zero, on each copy.
$$
\begin{array}{c|rrrrrrrr}
 i&0&1&2&3&4&5&6&7\\\hline
 Y_0&1&3&4&0&2&6&7&5\\
 Z_0&2&1&0&3&5&4&6&7\\
 D_+&1&5&7&0&2&6&4&3\\
 D_-&1&2&4&7&3&6&0&5
\end{array}
$$
Both eight-cycles satisfy $D^2=Y_0 D Z_0$ by substitution.
They agree on the two arrows $0\mapsto1$ and $5\mapsto6$.
The numbers of cycles of $Y_0,Z_0$ are three and six, and
$Y_0^{-1}Z_0$ has the single cycle $(0\,4\,7\,6\,5\,2\,3\,1)$.

On each copy the variables $x_0,x_5$ vanish **without using
the rows at 2 or 4**. For $D_+$ use the fixed sites 3 and 1 of
$Z_0$. For $D_-$ use 6 and 7. Once the right sides in rows 2
and 4 are also trivial all letters vanish, as follows.

* For $D_+$ the other fixed sites 6 and 7 kill $x_4,x_3$.
  Row 4 kills $x_2$, then row 2 kills $x_7$. Rows 0 and 5 give
  $x_1=x_6=1$.
* For $D_-$ sites 1 and 3 kill $x_2,x_7$. Row 2 kills $x_4$,
  then row 4 kills $x_3$. Rows 0 and 5 again kill $x_1,x_6$.

These are cancellations in a group, without abelianization.

## Joining all copies

Use $Y_0,Z_0$ also for their disjoint unions, and let $D$ act
independently by either choice on every copy. For each $j<r$
interchange position 5 of copy $j$ with 0 of copy $j+1$.
Let $\sigma$ be the product of these disjoint transpositions.
Then $\tau=D\sigma D^{-1}$ pairs position 6 with position 1
in the same pattern, independently of all choices. Set
$$
                     Y=Y_0\tau^{-1},\qquad Z=\sigma Z_0 .
$$
Thus $YDZ=Y_0DZ_0=D^2$. The only possibly changed relations
in (1) are at the preimages of 0 and 5 under $Z_0$, namely
2 and 4. Their right sides are still variables at 0 or 5.
The calculation above therefore proves the full test.

Each transposition joins cycles in previously separate parts of
both permutations, so $c(Y)=3r-(r-1)$ and $c(Z)=6r-(r-1)$.
The two original $Y_0,Z_0$ orbit partitions are only coarsened
by these joins, and the resulting pair is transitive. To count the
third permutation write
$$
 Y^{-1}Z=\tau (Y_0^{-1}\sigma Y_0)(Y_0^{-1}Z_0).
$$
On a link the parenthesized transposition joins 7 of the earlier
copy to 3 of the later one. These are immediately followed in
their respective original cycles by 6 and 1. The transposition
from $\tau$ switches those successors. Together the two operations
just exchange the positions of the two elements 7 and 3 between
the original cycles. All the designated adjacent pairs in each
cycle are disjoint. Equivalently $Y^{-1}Z$ is conjugate to
$Y_0^{-1}Z_0$ by $Y_0^{-1}\sigma Y_0$, so has $r$ cycles.
Hence $c(Y)+c(Z)+c(Y^{-1}Z)=8r+2$.

Choose a common full cycle by successive transposition merges
as in the [seven-block proof](seven-block-lifts-of-the-twisted-square.md).
Choose it just once, since $Y,Z$ are fixed. The simultaneous
centralizer of the two fixed permutations on the three blocks
acts by the common rotations on these $8r$ indices. This proves
the stated multiplicity and the unmarked bound.

The [check](verify_seven_block_lifts.py) tests the two
cancellations and the first-return substitutions on joined systems.
