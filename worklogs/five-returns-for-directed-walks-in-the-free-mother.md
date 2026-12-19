# Five returns for directed walks in a free mother group

Let $\Phi=F(x,y,t)$ with words read in traversal order. On $n$
cosets prescribe the three permutations $M,C,J$ respectively.
Function products act rightmost first. Require transitivity. For a
point stabilizer $H$ take the normal closure in $H$ of the first
returns, at all cosets with access paths, of
$$
                x,\quad y,\quad t,\quad xy^{-1},\quad
                xty^{-1}t^{-1}.                                  \tag{1}
$$
Let $D_n$ count the index-$n$ subgroup conjugacy classes for which
this normal closure is $H$. Then
$$
                            D_n\le96 S_{4n}.                       \tag{2}
$$
All the actions used in (2) have an explicit two-block extension
on $2n$ names. The quotient graph below reads the group test on
the original $n$ names. No balanced word count, equality of the
two orbit counts or extra incidence tree is required.

## The four matchings

On $P_i,N_i$ for $1\le i\le n$ take
$$
   a=1,\qquad b=M_P\oplus (C^{-1})_N,\qquad
   c=\prod_i(P_i\ N_i),\qquad d=\prod_i(P_i\ N_{Ji}).               \tag{3}
$$
Use these matchings between two copies of the names. They give
a connected four-colour table. Indeed after contracting $a$,
the pair $P,N$ is a block system, and the permutations
$b,cb^{-1}c,cd$ induce $M,C,J$ on $P$. In the other direction,
any orbit of the triple on the indices gives an invariant union
of both types of names.

Contract $a$. The returns of $ac$ and $ad$ identify the two
arrows of each transposition as mutual inverses. Contract one
$c$ arrow at each index. The remaining arrows at $i$ are

* $x_i$, the $b$ step on $P_i$,
* $y_i$, the inverse $b$ step on $N_i$,
* $t_i$, the $d$ step from $P_i$.

They go to $Mi,Ci,Ji$. Thus the graph is the Schreier graph of
$\Phi$. The $ab$ returns read $x$ and $y$ up to reversal.
The $cd$ returns give the $t$ returns in both directions.
Starting on $P$ and using $b$ forward, the $bc$ and $bd$ returns
give the last two families of (1). For example two successive
pairs of $bd$ steps follow
$$
       P_i,\quad P_{Mi},\quad N_{JMi},\quad
       N_{C^{-1}JMi},\quad P_{J^{-1}C^{-1}JMi}.
$$
Both alternate the types after each pair of steps, so their
first returns agree with the indicated first returns on $P$.
These substitutions identify the full quotient of $H$.
Apply the [flag mother criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)
to this table with $4n$ vertices.

There are at most 48 colour and shore readings of an unmarked
output. On contracting $a$, assign the type of one site. The
action is transitive and the three permutations preserve or
exchange types as specified, so at most two assignments work.
On $P$ the three words given above recover the original action
up to renaming. This proves (2).

## Extracting the smaller group

Write $c(U)$ for cycle count. Call a pair $U,W$ planar if on every
orbit of size $m$ the restricted permutations satisfy
$$
                     c(U)+c(W)+c(UW^{-1})=m+2 .
$$
A pass requires both
$$
                        (M,C),\qquad (J M J^{-1},C)                \tag{4}
$$
to be planar. Full binary rank already implies this. To see it,
in (3) let $R$ be the total number of two-colour returns and $h$
the sum of component counts of the four three-colour restrictions.
The cycle inequality in each three-colour component gives
$2R\le 8n+2h$. The sum of the returns in each component is a
binary dependence. These $h$ dependencies have just one relation.
In a vanishing combination the two coefficients at every two-colour
return agree, so at every vertex the four incident components have
the same coefficient. It propagates across all edges by connectivity.
The graph has binary cycle rank $4n+1$, so a pass requires
$4n+1\le R-h+1$. This forces equality in every component. In
$abc$ the $ab$ returns count the $M,C$ cycles, $ac$ gives one
per index and $bc$ counts the cycles of $C^{-1}M$. The components
are exactly the orbits of $M,C$. In $abd$ use the $N$ indices and
replace $M$ by $J M J^{-1}$.

Assume (4). Form the [directed quotient graph](the-quotient-graph-for-two-orders-on-a-tree.md#starting-with-the-quotient-graph)
with left vertices the orbits of $(M,C)$ and right vertices the
orbits of $(J M J^{-1},C)$. Let $l(i),r(i)$ be the respective
orbit names. The edges are
$$
     P_{[i]_M}\colon l(i)\to r(Ji),\qquad
     N_{[i]_C}\colon r(i)\to l(i).
$$
Here $[i]_U$ denotes a cycle. Each $J$-cycle gives a closed walk
by taking the negative edge then the positive edge at every
successive $i$. Connectivity follows since the indices are
transitive under $M,C,J$. The group in (1) is the free group of
this graph modulo these walks, based at any vertex and with any
spanning tree pinned. In particular the two tests in (4) and
normal generation by the directed walks suffice for a pass.

Here are the word substitutions. In a planar pair $U,W$, labels
on the two sets of arrows satisfying the returns of $U,W,UW^{-1}$
(in path order for the last word) are differences $s_i^{-1}s_j$
at the ends $i,j$ of each arrow. Indeed normalize a spanning tree
in each orbit to one. The graph on the three return families with
an edge for each arrow is connected in each orbit. Each mixed
return meets the pure words of both arrows, and a step of either
permutation stays in the same component of words. Deleting the
tree arrows leaves it connected since a cut supported there would
be a nonempty even subgraph of the tree. In an orbit of size $m$
there remain $m+2$ words and $m+1$ edges. Leaf elimination now
kills the labels on all these edges. Reversing the normalization
proves the assertion, with one free left multiplier per orbit.

Apply this first to $x,y$, normalizing both to one. Apply it next
to the arrows $t^{-1}xt,y$. Their pure returns already hold, and
the mixed returns are cyclic shifts of the last family of (1).
The labels $t_i$ therefore satisfy
$$
 t_i^{-1}t_{Mi}=v_{Ji}^{-1}v_{JMi},\qquad v_{Ci}=v_i.
$$
Equivalently $t_i=p_i v_{Ji}$ with $p$ constant on $M$-cycles
and $v$ constant on $C$-cycles. These are exactly the positive
and negative edge labels. The $t$ returns give the prescribed
walks by a cyclic shift. Conversely the factorization gives all
the required returns once the walks hold.

Fix one original base index and keep the change of labels there
equal to one. The residual changes at the indices are constant on
each left orbit. The free left multiplier of $v$ in each right
orbit is the change of labels there. Together they act by
$$
     p_i\mapsto h_{l(i)}p_i h_{r(Ji)}^{-1},\qquad
     v_i\mapsto h_{r(i)}v_i h_{l(i)}^{-1}.
$$
Thus the ambiguity is exactly change of labels at graph vertices
fixing the left base. Any spanning tree removes it uniquely.
All substitutions and their inverses use group words, proving the
group identification.

## One negative edge

Take $C=U$ a fixed full cycle, $M=\theta$ and $J=F$ in the
[named two-prefix problem](noninvolutive-prefixes-in-the-cubic-mother.md).
Both pairs of (4) are transitive and the tests are exactly
$\theta,F\theta F^{-1}\le U$. Pinning the sole negative edge
leaves one letter per $\theta$-cycle and the original positive
$F$ words in their exact order. A class has at most $n$ names
with $C=U$, by the centralizer of a full cycle. Consequently
$$
                        B_n\le96 n S_{4n}.
$$
This also covers overcomplete lists. For an example where the
extra tree would fail, take $M=(2\,3\,4)$, $C=(1\,2\,3\,4)$
and $J=(1\,3\,2)$. The conjugate is $(1\,2\,4)$. Both prefixes
hold. The singleton at 4 kills the letter of $(2\,3\,4)$ and the
remaining word kills the other letter. Yet $MC^{-1}=(1\,2)$
and $J$ both fix 4, so their cycle incidence graph is disconnected.

[Permutation, return and readback checks](verify_five_directed_returns.py)
