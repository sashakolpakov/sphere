# A single dependency component in every tree colouring

Start with the [six-pair block](path-queries-in-the-flag-mother.md#a-full-rank-pass-without-an-initial-identification) in the flag mother.
Use its site numbers, cycle numbers and matching throughout.

## One strongly connected component in every colouring

There is a stronger chain using the same block. For any $m\ge1$
take $m$ disjoint copies, joining successive neighbours by seams of
alternating types, starting with the first. At a seam use the following
three indices in each copy, with a prime for the second copy.
$$
\begin{array}{c|rrr}
 &r&j&k\\\hline
 1&1&0&4\\
 2&4&9&1
\end{array}
$$
In both cases $(j,k)$ is a pair in the original $C$. Right multiply
both current rotations $A,B$ by $(r\ r')$. Conjugate $C$ by
$(j\ j')$, so the pairs $(j,k),(j',k')$ become
$(j,k'),(k,j')$. The next seam always uses a pair untouched by
all preceding steps. We claim that this gives balanced passes with
$q=6m$ and **one strongly connected component of size $6m$
for every choice of the two trees** in the
[path queries](path-queries-in-the-flag-mother.md#a-bound-using-both-trees).

### Cycle and group tests

The joins make one vertex identification per shore at each step, so
$c(A)=c(B)=3m+1$. As before $AB^{-1}$ is unchanged on the union,
and each pair of rotations is transitive. For the latter assertion
about a shore and $C$, a more precise argument is given below.

Let $D$ be either $A$ or $B$. On a single copy the cycles of
$DC$ are respectively
$$
\begin{aligned}
 &(0\,5\,9\,2\,11)(1\,7\,4)(3\,10)(6\,8),\\
 &(0\,10\,9\,7)(1\,2\,8)(3\,5)(4\,6\,11).
\end{aligned}
$$
Before a seam put $t=Cr$, using the **current** matching. On the
terminal block of the existing chain we maintain that $t,j$ lie
on the same $DC$ cycle while $k$ lies on a different one.
This holds initially, as well as on the new copy with primed names.
The seam right multiplies $DC$ by
$$
                  (t\ t')(j\ j')(k\ k').
$$
In that order, a merger is followed by a split and another merger.
After the split, $j$ and $t'$ lie together, since the path from
$j$ follows the old successors from $j'$ up to $t'$.
The last merger avoids this cycle. On the fresh copy $r'$ was
outside the cycle of $t',j'$ and remains outside the cycle of
$j,t'$. For the next seam the three indices $(r,j,k)$ become
$(k',t',r')$, and the new partner of $k'$ is $j$.
This proves the invariant and gives $c(DC)=3m+1$.

For the group proof write $d_i=x_i y_i$ at a site, using letters
indexed by its two cycles. Even omitting the equations at
$(0,4),(1,9)$, the four other equations in a copy imply
$d_9=d_4$. To check this normalize $x_1=y_3=1$ in that copy,
now using the cycle subscripts of the original display. Then
$x_0 y_2=x_3,\ x_0=x_3 y_1,\ y_1=x_2$, so
$x_2 y_2=1$. Removing this normalization preserves product equality.
At each type 2 seam $d_4=d_{4'}$ by the joined vertices. Hence
$d_9=d_{9'}$, and the crossed equations restore $d_1=d_9$
within both copies. This equality already holds in copies without a
type 2 seam. Thus $d_1=d_4$ throughout each block. At each type 1
seam $d_1=d_{1'}$ by the joined vertices, so the crossed equations
now restore $d_0=d_4$ within both copies. All original equations
hold, giving separate constancy first in each block and then globally.
This also proves transitivity of each $D,C$ pair. Otherwise set all
letters of the other shore to one and choose different constants on
the components of this shore. The cycle tests and balance follow.

## Strict rank on all proper subsets

For any set of pairs $W$, let $r_D(W)$ be the forest rank of the
edges on $D$-cycles. On every nonempty proper subset of the chain,
$$
                       r_A(W)+r_B(W)>|W|.                         \tag{1}
$$
For a single copy this is checked on the two lists of edges, in
the original order of the pairs:
$$
  01,02,03,03,12,12 \quad\text{and}\quad
  03,12,23,31,13,01 .
$$
For sizes one through five the minimum sums of ranks are
$2,3,4,5,6$, respectively.

To see preservation, call the two inputs to a seam $X,Y$, their
removed edges $e_X,e_Y$, and the two new crossed edges $f,g$.
On each shore, vertices of the inputs are joined only at the two
roots of that shore, made into a single vertex. In particular ranks
add on a union of untouched subsets $I,J$ of $X,Y$.
No two vertices within one original block are ever identified on
the same shore. In particular neither endpoint site $j,k$ of a
seam pair represents the root on *both* shores in its own input,
since the original ordered products were distinct. The two crossed
edges are nonloops and nonparallel on each shore. Indeed the endpoint
types relative to the root coincide in the two copies and $j,k$
are distinct vertices on each shore. This proves (1) if $W$
uses only new edges.

Write $I,J$ for the untouched parts of $W$. If only $I$ is
nonempty, its sum of ranks has at least one unit of slack by induction.
Adding one crossed edge increases rank on at least one shore since
its endpoint in $Y$ is not the root on both shores. Adding both
increases the sum by at least two, since in each shore at least one
of their endpoints in $Y$ differs from its root. The same holds
interchanging the inputs. If both subsets are nonempty there are
at least two units of slack. A failure of strictness requires both
crossed edges and no rank increase on either shore. Then on each
shore both endpoints of $e_X$ are connected to the root by $I$,
and likewise for $e_Y$ by $J$. Consequently
$r_A(I\cup\{e_X\})+r_B(I\cup\{e_X\})=|I|+1$, forcing
$I\cup\{e_X\}$ to be all of $X$ by induction. The same holds
for $Y$, so $W$ was the full set.

Finally, any nonempty set $W$ closed under outgoing dependencies
of a tree colouring satisfies equality in (1). Indeed its red tree
edges span all its edges in the first graph, so their number equals
$r_A(W)$, with the blue count equal to $r_B(W)$ in the other.
A sink strongly connected component is such a set and hence must be
the entire graph.

## A linear number of feedback deletions

For every such colouring **at least $\lfloor m/3\rfloor$ pairs**
must be removed to destroy all directed cycles. Indeed take a window
of three consecutive blocks. By reversal we can assume its two seams
are of types 1 and 2 respectively. Its interior consists of the four
untouched common pairs in each block and the four pairs in the two
seams, hence sixteen edges. We show some directed cycle is entirely
in this interior.

Install all other edges of the two trees in advance. On an exterior
side consisting of $l>0$ blocks there are $6l-1$ edges within
those blocks and two crossing the boundary. On the two shores taken
together there are $6l$ vertices outside the window on this side,
since one vertex on each shore is shared at the join. All components
of the installed forests there touch the window by connectivity of
the final trees. On contracting these forests the number of
identifications among window vertices is therefore
$(6l+1)-6l=1$, summed over the two shores. The identification is
between two of the vertices at the three boundary slots $r,j,k$
on a single shore. When $l=0$, install the unused end pair
$(j,k)$ instead, which gives the same rule. The two exterior sides
attach in the first and last blocks respectively.

If the interior were acyclic, a prerequisite-first ordering of its
edges would succeed with those identifications given for free.
For each processed edge, identify its endpoints on one shore if
already equal on the other. This rule uses no tree colours. It can
only increase what is available, since any already installed path
implies the corresponding endpoint equality.

Here is the complete short check of the possible starts. Denote
cycle numbers within one block by $x_0,\ldots,x_3,y_0,\ldots,y_3$
as in the first calculation. Write $X_{ij}$ for identifying
$x_i,x_j$ and similarly $Y_{ij}$. Let $L,R$ denote all four
ordinary pairs in the left or right block, respectively. Let $e$
denote the first seam's pair $(4,0')$, with site 4 on the left.
Depending on the identification in the left block, the edges
processed are the union of the two following contributions.
$$
\begin{array}{c|c@{\qquad}c|c}
 \text{left identification}&\text{contribution}&
 \text{right identification}&\text{contribution}\\\hline
 X_{12},Y_{23},Y_{13}&L&Y_{01},Y_{13}&R\\
 X_{01}&\{e\}&X_{01},Y_{03}&\varnothing\\
 X_{02},Y_{12}&\varnothing&&
\end{array}
$$
For verification the four ordinary pairs on the two shores have
endpoint lists
$$
         (03,23),\ (03,13),\ (12,13),\ (12,01).
$$
These give the indicated ordinary closures. The left input
$X_{01}$ enables $e$ via the shared first-shore root $x_0$,
and gives no further equality within the middle block. The other
first-seam pair cannot fire, since its first and second endpoints
in the middle block both differ from the respective shared roots
$x_0,y_1$. For the second seam neither crossing has an endpoint
at either middle-block root $x_1,y_3$. In particular no pair
within the middle block can be processed. This proves the obstruction,
and disjoint three-block windows give the claimed bound.

[Checks](verify_path_obstruction.py)
