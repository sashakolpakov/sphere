# Recovering Schreier registrations by deleting cofactors

Take $\Gamma=A_4*_{C_3}S_3$ in the [flag coordinates](mother-group-permutation-coordinates.md),
$p=b^{-1}t$, and a subgroup $H$ of index $12N$ on whose cosets both factors act freely.
Let $R_H$ be the normal closure in $H$ of the based first returns of $p$.
The number of conjugacy classes satisfying
$(H/R_H)_{\rm ab}\otimes\mathbb Q=0$ is at most
$$
 \exp\left(\frac{154673}{557445}\,N\log N+O(N\log\log N)\right).
$$
In particular this holds for $H=R_H$ and for the ordinary unmarked
sphere count $S_N$. A root costs at most $12N$, so it holds for actual subgroups too.
This improves the [previous coefficient](four-vertex-mergers-and-sub-0285-sphere-bounds.md)
$0.2849301004976786\ldots$ to $0.2774677322426427\ldots$
at the initial tetrahedron count.

## An arbitrary nonsingular matrix

Use any field. Give each row $i$ of an invertible matrix $A$ credit
$$
                  f(d_i)=\min(1,2/d_i)
$$
where $d_i$ is its current number of nonzero entries. Attach to each
column a full vector, initially the corresponding input column with
any extra coordinates suppressed in forming $A$ restored. Modify
the full vectors too. At every step the current matrix consists of
the remaining rows of the current full columns. We can recover at
least $\sum_i f(d_i)$ of the initial rows by the following operations.
Call the other rows seeds.

1. At a row of degree one record its column as a witness, then remove
   both the row and the column.
2. At a row of degree two record either incident column as a witness.
   Replace the two incident columns by their linear combination
   cancelling that row, using both coefficients nonzero. Delete the
   row. This is an invertible column operation followed by expansion
   at a singleton. In both steps the other degrees weakly decrease,
   so the recovered row pays the full possible drop in credit.
3. Otherwise every row has degree at least three. Take a nonzero
   determinant term of **the inverse**. It pairs each column $j$ to
   a different row $i(j)$ with $(A^{-1})_{j,i(j)}\ne0$. Thus every
   single deletion of $j$ and $i(j)$ leaves a nonsingular matrix,
   whether or not $A_{i(j),j}$ is zero. Across these alternatives,
   each row of degree $d$ disappears once and loses one entry while
   surviving at least $d-1$ times. Its summed credit change is at least
   $$
      (d-1)\left(\frac{2}{d-1}-\frac2d\right)-\frac2d=0.
   $$
   Choose **one** deletion with nonnegative total credit change.
   Seed its deleted row, discard its column and recompute on the
   remaining matrix.

Induction proves the credit claim. Every witness is nonzero in its
own row and vanishes in all previously recovered rows, since
operations 1 and 2 clear a row on all succeeding full columns.
Consequently with seeds installed one can read the witnesses in
reverse order.

## Controlling large combinations

The column history is a forest of binary trees on disjoint sets of
original columns. Fix $K\ge1$ and call a subtree small if it has at
most $K$ leaves. At a merge take a small child as witness whenever
possible. When both children are large, seed the row too, while
carrying out the same algebraic merge. This costs at most $n/(K+1)$
extra seeds on an input of order $n$. Indeed these mergers are the
branch points of the forest of large nodes. Its leaves are disjoint
and each has at least $K+1$ original leaves below it.

Every retained merge witness is contained in an inclusion-maximal
small subtree. These subtrees have **disjoint** leaf sets. The
degree-one witnesses, even when large, have disjoint leaf sets
among themselves because their columns are removed outright.

## Application to the flag action

Use the [native reconstruction](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale)
and its [signed projection](signed-polygon-walks-for-the-sphere-upper-bound.md#a-counted-recovery-rule).
The [flag test](mother-group-permutation-coordinates.md) and rational
rank condition give the hypotheses of that reconstruction.

* After normalization there are $g=N+O(1+N/\log N)$ paired rows
  and $g$ columns. Take the degree cap $D$ of order $\log N$ and
  patch size $B$ of order $(\log N)^6$. At most $b_0=O(g/(\log N)^2)$
  columns cross the partition. Local data and inverse use
  $O(g\log(2+B))$ bits.
* Each pair of local classes between patches registers a bundle of
  one or more actual row pairs. Project rows onto oriented bundles.
  Every remaining nonzero column is a signed triangle circulation
  on the graph of patches. Keep one per triangle, since repeats are
  proportional. Row corank is at most $b_0$ by surjectivity of
  projection and deletion of at most $b_0$ original columns.
* Peel degree-one rows with their columns and seed zero rows.
  Peeling preserves row corank and dropping a zero row consumes one
  unit. Let $e_d$ count residual bundles in $d$ triangles. Then
  $$
               \sum_{d\ge2}e_d=e\le g,\qquad
               \sum_{d\ge2}d e_d\le3g.
  $$
  Each surviving triangle is a circulation on the remaining graph.
  Peeled rows can be recovered in reverse order.
* Specifying $s$ free pairs costs at most $\log(2^s s!)$ nats
  besides subset marks. A walk of length $l$ on installed edges
  between endpoints of a missing pair registers it for
  $O((1+l)\log(2+B))$ bits. Record its source class, successive
  local class indices, and target class at the end. Instructions
  are monotone, so repeatedly executing any available instruction
  suffices if a successful order exists.

Take a nonsingular minor of full rank on the residual matrix and
seed the other rows. Its degrees are no greater than the $d$ above.
Apply the elimination, retaining full circulations on **all** residual
edges. A witness nonzero on its target edge gives a path between
its endpoints avoiding that edge on the rest of its support.
Otherwise summing the circulation on one component after removal
gives nonzero flux. In reverse order such a path uses only installed
edges. Degree-one witness paths have total length at most $3g$ by
disjointness.

### Reading all small witnesses with local colours

Take $K=\lceil\log(2+g)\rceil$. For each maximal small subtree,
make a cluster of all the edges and patches of its original
triangles. Use the original patches throughout this decoder.
There are at most $3K$ patches per cluster. Each patch belongs
to at most $BD$ clusters since it contains at most $B$ local
spots with at most $D$ turns each and the triangle lists are
disjoint. The total number of cluster-edge incidences is at most
$3g$.

Colour clusters so that intersecting ones have different colours.
Separately colour patches so that patches of any one cluster have
different colours. Each conflict graph has maximum degree at most
$3KBD$, so greedy colouring uses $O(KBD)$ colours. Store the patch
colours, and tag the ends of every cluster edge with the cluster
colour, allowing lists. For each small merge witness store at
its source class the enclosing cluster colour, the target patch
colour and the local class index at the target.

Starting at the source, search through installed edges with the
specified tag. The search stays in the true cluster because two
clusters of that colour share no patch. A reached patch of the target
colour is therefore the true target. The witness path guarantees
eventual success. The decoder needs no inverse matrix, coefficients
or triangle lists. The colours and all instructions together use
$O(g\log(2+KBD))$ bits. Lengths of tag lists can be recorded in unary.

Thus with this bit allowance the minimum seed count satisfies
$$
 s\le\sum_{d\ge2}(1-2/d)e_d+O(b_0+g/K).                            \tag{1}
$$

## Combining the two bounds

Here we use only the local counting lemmas of the
[four-vertex merger argument](four-vertex-mergers-and-sub-0285-sphere-bounds.md).
For clarity we give the inequalities with their signs. Split each
patch according to the components of its residual link. In each
component the vertices are incident bundles and a triangle gives
an adjacency. After splitting there are $O(b_0)$ nonempty links.
Indeed the residual circulations have row corank at most $b_0$
and all annihilate vertex differences on the split graph. Each
component of this graph has at least two vertices. Thus its number
of vertices is at most twice its incidence rank, which is at most
$b_0$.

In each link start at one root and repeatedly choose a vertex
maximizing the number $r$ of earlier neighbours. Write $d$ for its
degree and omit roots from local sums. Define
$$
 p(r)=\frac1{(r+1)(r+2)},\qquad
 G_t(d,r)=
 \begin{cases}d-2r&r\le t,\\-(t+1)&r>t,\end{cases}
 \qquad W(d,r)=\mathbf1_{r\ge3}-(d-3)_+\mathbf1_{r=1}.
$$
The [greedy inequalities](percolation-mergers-and-cutoff-free-polygon-bounds.md)
give $\Sigma_t=-\sum G_t\ge0$ for each link.
Lemmas 1 and 2 of the four-vertex merger argument bound the expected
seed charge of this link by
$1/2+\sum p(r)-J/30$, where $J\ge0$ and $J+\Sigma_1\ge\sum W$.
Hence for any nonnegative $\lambda_t$ and $0\le w\le\min(\lambda_1,1/30)$
the same expectation is at most
$$
 \frac12+\sum\left(p(r)-\sum_t\lambda_tG_t(d,r)-w W(d,r)\right).
$$
Indeed the correction beyond $\sum p(r)$ is at least $-wJ$.
The global seed count is at most the sum of these expectations plus
the seeded zero rows. This is a second bound on the same minimum $s$.

Use the integers
$$
 L=909720,\qquad (\ell_1,\ldots,\ell_7)=(13526,11300,2530,1092,889,0,1805),
 \qquad \lambda_t=\ell_t/L,\qquad w=\lambda_1.
$$
For every $d\ge2$ and $1\le r\le d$ we have
$$
  2L p(r)-2\sum_{t=1}^7\ell_tG_t(d,r)-2\ell_1 W(d,r)
       +205170(1-2/d)\ \le\ 291028+6106d.                            \tag{2}
$$
Here is a short arithmetic check. For $r\ge8$ the left side is
largest at $r=8$ with $d$ fixed. For $d=2,\ldots,8$ the minimum of right minus left
over admissible $r$ is respectively $0,0,1779,0,0,0,445/2$ by
substitution. For fixed $1\le r\le 8$ and $d\ge8$ the slack
increases from $d$ to $d+1$ by at least
$6106-410340/(d(d+1))>0$. In fact the $G_t$ terms have nonnegative
slope in the slack and at $r=1$ the $\ell_1$ term alone compensates
the negative slope from $W$.

Multiply the link estimate by $L$ and (1) by $205170$. Each edge
has two local ends, so sum (2) with half weight per end. Missing
root terms change the inequality by at most $O(b_0)$ in the upper
direction, since $291028+6106d-205170(1-2/d)$ is positive.
This gives
$$
 1114890\, s\le 291028 e+6106\sum_d d e_d+O(b_0+g/K)
           \le 309346\,g+O(b_0+g/K).
$$
The ratio is $154673/557445$. The seed cost is at most $s\log N+O(N)$
and all extra costs are $O(N\log\log N)$, as claimed.

The [verifier](verify_flag_cofactor_deletions.py) checks the arithmetic,
the inverse choices and the local reconstruction. The
[four-colour version](linear-combinations-recover-four-coloured-polygon-ports.md)
applies the elimination directly to a different return matrix.

## A shorter code for the coloured return matrix

In the [four-colour argument](linear-combinations-recover-four-coloured-polygon-ports.md)
the mass of a leaf is the raw length of its circuit. Keep the same
seeds, including all ports of perimeter greater than $D$. Form
maximal small subtrees by **total mass** at most $K$. Their sets of
original circuits are disjoint. Tag each native strand belonging to
one of these sets with the colour of its set.

Here the objects playing the role of patches are the ports initially
left unpaired by the seed record, even after some have been installed.
A set touches at most $2K$ such ports and each such port touches at
most $D$ sets. As above, colour sets sharing such a port differently
and give all such ports in any one set distinct colours. These palettes
have size $O(KD)$.

For a small witness at one port store its set colour and the colour
of the destination port. Follow strands bearing the set colour,
allowing crossings at installed pairs and jumps between equally
tagged ends of an initially unpaired port. An installed crossing
stays within a single original circuit. A jump cannot change the set
by its colouring. Thus there is only one possible destination of
the indicated colour. The weighted-chain argument in the four-colour
proof supplies a path when the necessary preceding pairs are installed.
The search never loses a permitted step. No jump is needed at any
high-degree seed port.

Use the original literal programs for degree-one witnesses. Their
total mass is at most $2n$, so the added bit cost, tags included,
is $O(n\log(2+DK))$. With both thresholds of order $\log n$ the
full coloured estimate thus has error $O(n\log\log n)$.
In particular the passing count $h_m$ in the
[nine-block alternating image](onto-a-fixed-nine-block-alternating-wreath-product.md)
satisfies
$$
 \log h_m\le \frac{2m}{9}\log m+O(m\log\log m),\qquad
 \log\frac{h_m}{(m!)^2}\le-\frac{16m}{9}\log m+O(m\log\log m).
$$
Indeed the pure triple record has a four-coloured action on $2m$
tetrahedra and at most $48m$ readings there.
