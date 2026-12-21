# Two ternary orders for the four returns of the free mother

Use the free mother $F_2=\langle p,y\rangle$ with the four
[stabilizer returns](one-common-insertion-in-the-four-returns-of-the-free-mother.md)
of $p,y,py,p^{-1}y$. All permutations act rightmost first.

Take an ordered full ternary tree with $r-1$ internal vertices,
$r\ge2$. Give each internal vertex a bit. Label its $2r-1$ leaves
from $1$ to $2r-1$ in their original order. Add a root end $0$.
Let $A=(0,1,\ldots,2r-1)$ and let $B$ start at $0$ and then
read the same tree, visiting the three child subtrees at each
vertex in order $123$ or $321$ according as its bit is zero or
one. Every leaf stays in a position of its original parity,
because the three subtrees have odd sizes.

**One free permutation.** On $r$ letters take $\pi$ arbitrary.
Use the involution $h$ pairing $2i$ with $2\pi(i)+1$. Give
these two ends letters $x_i$ and $x_i^{-1}$ respectively.
Take the cyclic words in the orders of the cycles of
$$
                            Ah,\qquad Bh.                         \tag{1}
$$
Write $D_r$ for the maximum, over the bit-labelled trees, of
the number of $\pi$ giving the trivial group.

For the unmarked sphere counts,
$$
     S_N\le 16^{12N+1}D_{12N+1},\qquad
     D_r\le C^r\sum_{m=2r-2}^{4r-4} S_m .                         \tag{2}
$$
Thus it is enough to make the number of passing permutations
on **one tree per size** have unbounded logarithmic rate.
Conversely some such sequence is necessary. The tree can
be required to have alternating bits down every branch in
the first inequality.

Here is the positive version. Write
$$
 B(2i)=2U^{-1}(i)+1,\qquad B(2i+1)=2V(i),\qquad
 T(i)=i+1\bmod r.
$$
A cycle of $Ah$ on the even ends follows $T\pi$. On odd
ends indexed by their even partners it follows $\pi^{-1}$ and
reads inverse letters. Invert those words. Applying the same
rule to $Bh$ gives precisely the four positive systems
$$
              W(\pi),\quad W(T\pi),\quad W(U\pi),\quad W(V\pi).     \tag{3}
$$
Here $W(P)$ reads the $x_i$ once each around the cycles of $P$.
In particular the two opposite pairs each have full relative
permutation, since $VU^{-1}$ is the restriction of $B^2$ to
the even ends. The same alphabet is used in all four systems.

## From a Schreier action to the tree

Use the [order-four mother](two-rotations-on-a-cubic-graph-of-squares.md).
In a passing action on $4k$ sites, $p$ and $y$ each consist
of $k$ four-cycles. Make the connected bipartite graph on these
cycles with site edges. The pure returns give its free path
group, as in the four-return reduction. Give the vertices the
cyclic orders $p,y$ for the first reading and $p^{-1},y$ for
the second. In either reading, cross an edge, then take the next
edge in the cyclic order at the arrival vertex. The two-step
returns from the $p$ side are just $py$ and $p^{-1}y$.
The word on a walk is the product of the traversed edge letters,
inverting on reverse traversal.

Choose a spanning tree. Give all its edges the identity.
Cut the other $r=4k-(2k-1)=2k+1$ edges into ends, and choose
one end as $0$. Every internal vertex now has a parent edge
or the root end, followed in its first cyclic order by three
children. In the second reading this child order reverses on
the $p$ side only. Hence the two orders of encounters with ends
are precisely $A$ and $B$ as defined above. Indeed entering
a subtree through the parent edge reads its three children
in order and exits along the parent edge. Traversing a cut edge
first takes its mate, so the returns after erasing tree steps
are exactly (1). No walk is lost, since a walk on tree edges
alone would have to backtrack and the cyclic successor has
no fixed points.

The two ends of each cut edge have opposite parity. In fact
the action has a bank bit on sites toggled by both generators.
To see this, send both free generators to $1$ in $C_2$.
Every return dies, so the character kills the stabilizer.
At each end add the bit of its vertex type to its bank bit.
This sum toggles between consecutive ends of the tree contour.
A path with $d$ internal tree edges uses $d+1$ cyclic successors
and changes type $d$ times. Across mates the bank stays fixed
and the type changes. Thus the pairing has the required form.
Orient every cut edge from its even end, which is a free choice
of basis.

Given the tree, bits and matching we can restore the action.
The internal vertices with bit one give the cycles of $p$ and
the others give those of $y$. The first order restores both
cyclic permutations on the rejoined graph. Hence the number of
simultaneous classes is bounded by the sum over these trees.
A preorder code uses $3r-2$ bits for internal vertices versus
leaves and $r-1$ further bits for the choices. The comparison
$S_N\le 2 X_{24N}$ with order-four actions proves the first
inequality of (2).

## Realizing arbitrary bits and permutations

Keep bit one for type $p$ and bit zero for type $y$. Rejoin
the ends even when the two types agree. Subdivide **each**
edge between like types once, giving the new vertex the other
type. This includes loops and also applies to internal tree
edges. Now $p,y$ are the two rotations on the site edges,
with cycles of lengths two and four. They act transitively.
The $r-2$ internal edges and $r$ rejoined edges give a total
of $m$ sites with $2r-2\le m\le4r-4$ after subdivision.

Each bivalent vertex has the same successor in the two readings.
A walk entering it takes the other edge. Contracting a subdivided
path to its original edge preserves both words with a common
choice of basis. Explicitly take both halves of a subdivided
internal edge in the spanning tree and just one half of each
subdivided cut edge. The surviving letters read exactly (1).
This proves equality of the full group tests for every input.

On a pass, the bank character argument again gives two shores,
since all pure cycles are even. The four matchings out of the
first shore are $p,p^{-1},y,y^{-1}$. Their six alternating
circuits give precisely the four return systems, separated
according to starting shore for the two mixed returns. By the
[six-word comparison](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
there are at most $48 S_m$ passing named tables up to relabelling.
To recover the original data suppress the bivalent vertices,
mark the internal tree edges of the resulting graph and mark
the root end. This costs at most $2^{2r-2}(2r)$ choices.
The types and orders at the remaining vertices give the bits
and the ordered tree. The paired ends now recover $\pi$.
This proves the second inequality of (2).

## Testing the changes of order

Work over $\mathbb F_2$. Let $K_D$ have a zero diagonal and
entry one at $i,j$ if the two pairs alternate in the cyclic
order $D$, for $D=A,B$. At an internal vertex $v$ define
three column vectors $a_v,b_v,c_v$ by taking the parity of
the number of ends of each letter in its first, second and
third child subtree in the original order. Put
$u\wedge v=uv^\top+vu^\top$. Then
$$
       K_A+K_B=\sum_{\text{bit one}}
                   (a_v+b_v)\wedge(b_v+c_v).                      \tag{4}
$$
Indeed alternating parity for two pairs is the parity of the
number of inversions between the two sets of ends. Reversing
the order of three blocks changes this by
$a_v\wedge b_v+a_v\wedge c_v+b_v\wedge c_v$. This is independent
of the internal order in each child. The sum over **all**
vertices vanishes since reversing every vertex reverses the
order up to cyclic shift.

The binary abelianization is zero exactly when
$$
      \operatorname{rank} K_A+\operatorname{rank} K_B
                            =\operatorname{rank}(K_A+K_B).       \tag{5}
$$
To see this, a choice of return cycles of $Dh$ is an assignment
of bits $z_i$ to ends constant on those cycles. Thus
$z_{D i}=z_{h i}$. Its exponent vector has entries
$x_{[i]}=z_i+z_{h i}$, with $[i]$ the pair containing $i$.
Starting anywhere, integrate $z_{D i}=z_i+x_{[i]}$ around $D$.
The two copies of each change give consistency. The condition
$z_{h i}=z_i+x_{[i]}$ is exactly that the changes strictly
between the two ends sum to zero. This is $K_D x=0$. Hence
the exponent span is $\ker K_D$. The two spans fill exactly
when the images of the two symmetric matrices intersect
trivially. This is equivalent to (5), since for disjoint images
the kernel of the sum is the intersection of the kernels,
and conversely the image of the sum lies in the sum of images.

Write $s$ for the smaller bit count among the $r-1$ internal
vertices. Every passing $\pi$ satisfies
$$
  \operatorname{rank} K_A+\operatorname{rank} K_B\le 2s,\qquad
  c(\pi)+c(T\pi)+c(U\pi)+c(V\pi)\ge 2r+2-2s .                      \tag{6}
$$
Here the kernel calculation gives $c(Dh)=1+\dim\ker K_D$,
the extra bit being the starting value. In particular all
but at most $s$ of the paired letters can be specified by
noncrossing data in a suitable modified order, as follows.

Choose $D$ of smaller rank $d\le s$ and select a principal
submatrix of rank and order $d$. Such a submatrix exists by
taking any coordinate basis modulo the radical of the form.
Record its $2d$ ends and their matching $h_0$, fixing all
other ends. The same integration with changes allowed only
at those ends gives a single cycle for $Dh_0$. The remaining
$r-d$ pairs turn that order into $r-d+1$ cycles, the maximum
possible. They are therefore noncrossing in the new order.
Indeed two crossing pairs, applied first, would split and
then rejoin. A parenthesis bit per remaining end suffices.
For a fixed tree the number of possible permutations is thus
bounded by
$$
                 2\sum_{d=0}^s {2r\choose 2d}
                      (2d-1)!!\,4^{r-d}
                    \le C_0^r (2r)^s .                            \tag{7}
$$
The empty matching has count one. In particular $s=O(r/\log r)$
permits only exponential counts. Condition (5) by itself
does not verify the nonabelian test in (2).

[Check of the two contour orders, full signed return words,
four positive systems and branch matrices](verify_ternary_orders.py)
