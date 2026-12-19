# Involutive registrations at and near the unrefined prefix

Take a matching with singletons, i.e. an involution $D$, in the
[three-block flag-mother transfer](reading-the-twisted-square-error-around-its-cycles.md).
Products act rightmost first. Write $p=YD$, $q=Z$, $r=KD$ and let $c$ count cycles.
For $K=Y$ there is a necessary and sufficient test for the full nonabelian
quotient to be trivial:

1. $p$ is an absolute-order prefix of $q^{-1}$.
2. The group on letters $k_i$ with $k_i=k_{pi}k_{Yi}$ for every $i$ is trivial.

In particular there are at most $4^n$ passing $D$ for fixed $Y,Z$ here.
For $|KY^{-1}|=s$, the corresponding bound is $C^n n^{2s}$ for an absolute
constant $C$, with $|\cdot|$ transposition length. In particular varying the
first prefix by $O(n/\log n)$ still permits only exponential growth among
involutive registrations. The proof gives a sharper bound on the defect
of an individual permutation before counting.

## Dependencies that force the prefix

The first native permutation is $r^{-1}$ and the second is $DqpD$.
Put $b_j=x_{Dj}$. Starting the second words at $Dj$ reads
$b_j x_{pj}^{-1} b_{pj}^{-1}$ with next index $qpj$. Move $b_j$ to the
end of the preceding segment around each word and reindex by $pj$.
Thus the native presentation is exactly
$$
       W(r^{-1};x),\qquad W(pq;\ x_j^{-1} b_j^{-1} b_{qj}).
$$
Here $W$ gives one ordered relation per cycle. The reindexing is valid
for every first prefix.

First take $r=p$. In each orbit of $\langle p,q\rangle$ the sum of all
second exponent rows is $-\sum_jx_j$ over that orbit. This cancels the sum
of its first rows. These dependencies on the rows are independent since
different orbits have disjoint row indices. If there are $o$ orbits, write
$$
  2g=n+2o-c(p)-c(q)-c(pq).
$$
This is a nonnegative even integer by the permutation cycle inequality
and sign. Over every field the abelianization has dimension at least
$$
 n-c(p)-c(pq)+o=c(q)-o+2g.
$$
On a pass this gives $o=c(q)$ and $g=0$. Equivalently $|p|+|pq|=|q|$,
the asserted prefix condition. Each $q$ cycle of length $a$ permits at
most the $a$-th Catalan number of restrictions of $p$, and $D=Y^{-1}p$.

## Ordered elimination on the prefix

The first words have precisely the solutions
$x_j=k_{pj}^{-1}k_j$, where the $k_j$ may all be left multiplied by
one common element on each $p$-cycle. Put $e_j=k_{pj} b_j^{-1}$.
The second words above become $W(pq;e_j e_{qj}^{-1})$, by moving the
initial $k_j^{-1}$ of each segment to the previous one. The adjacent
terms in these words across a segment boundary are
$e_{qj}^{-1}e_{pqj}$. Thus they give $W(qp;y)$ for
$y_j=e_j^{-1}e_{pj}$. We also have $W(p;y)$ identically.

The bipartite incidence graph of the $p$- and $qp$-cycles has $o=c(q)$
components, $n$ edges, and $c(p)+c(qp)=n+c(q)$ vertices. It is a forest.
Both word systems force $y_j=1$ at leaves and hence at every edge, in
any group. Now $e_j$ is constant on each $p$-cycle and transforms by
the same left multiplication as $k_j$. There is a unique choice of the
potentials with $e_j=1$ for all $j$. In this choice $x_{Dj}=k_{pj}$,
or $x_i=k_{Yi}$. The first formula for $x$ gives exactly
$k_i=k_{pi}k_{Yi}$. Conversely these relations with $x_i=k_{Yi}$
give $e=1$ and both native systems. This proves the test, including the
isomorphism of the two presented groups.

For example when $Y$ preserves each $D$-orbit setwise, on each orbit
either $Y$ or $p$ is the identity and the displayed relations kill all
letters. In particular for $Y=K=1$ precisely the matching prefixes of
$Z^{-1}$ pass. The first test alone can fail to suffice: for
$D=1$, $Y=K=Z=(0\,1)$ the group has $k_0=k_1^2$, $k_1=k_0^2$ and is
cyclic of order three. Extra fixed sites extend the example to $n\ge3$.

## Allowing the first prefix to move

Take a shortest transposition sequence from $p$ to $r$, of length $s$.
There are $t=(s+c(r)-c(p))/2$ splits and $s-t$ joins of cycles. On
abelianization a join replaces two first rows by their sum, and a split
adds at most one independent condition. The second rows are unchanged.
The original rank defect therefore gives on every pass
$$
                    d+2g\le t,\qquad d=c(q)-o .
$$

Here is the count using only permutations and cyclically ordered graphs.
If some orbit of $\langle p,q\rangle$ contains two $q$-cycles, a
$pq$-cycle meets two of them, since $q,pq$ generate the same action.
Choose sites in these distinct $q$-cycles but one $pq$-cycle and multiply
$q$ on the right by their transposition. The new $q$ joins these cycles,
$pq$ splits one cycle, and the joint orbits do not change (the new
$q$-cycle contains both old ones). Repeat $d$ times. The ordered list
of chosen pairs costs at most $n^{2d}$ choices. Its resulting $q'$ has one
cycle per joint orbit and the same total $g$.

For fixed $q'$, the pair of permutations $p^{-1},pq'$ specifies a bipartite
graph with a cyclic order at each vertex, one edge per site, and product
$q'$. On each component the product is full. The graph has altogether
$n+o-2g$ vertices and $n$ edges, so deleting $2g$ non-tree edges leaves a
spanning tree in each component. Root each component in its order as a
$q'$-cycle. A rooted tree with cyclic orders and distinguished bipartition
has at most exponentially many unnamed encodings in its number of edges.
Restore each discarded edge by recording an insertion corner on each side
of the bipartition. Each corner has at most $2n+2$ choices. Mark the edge
corresponding to the least site on each resulting component, costing at
most the product of the component sizes, at most $2^n$. Reading the
full product from this mark in the prescribed $q'$ order assigns all
names. Component sizes and the distributions of tree and non-tree edges
can be recorded by compositions using $O(n)$ bits. This bounds the count
for given $d,g$ by $C^n n^{2d+4g}$. Summing gives the claimed estimate
since $d+2g\le t\le s$.

[Ordered word rebases and direct noncommuting assignment checks](verify_involutive_prefix_registration.py)
