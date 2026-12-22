# Pairing one end of each edge in the Klein mother

Use rightmost-first composition. In the
[three-bank comparison](three-banks-of-the-twisted-square-from-one-positive-conjugator.md)
we may impose **all** of the following restrictions simultaneously
without changing either growth question.

* The degree is $4d$, $Q$ is a perfect matching and $c(P)=d+1$.
* Prescribe in advance one end of every pair of $Q$. The unknown
  $E$ is a perfect matching of those $2d$ ends, fixing the others.
* More precisely, one may prescribe two sets of $d$ chosen ends
  and ask only for a bijection between the sets, extended to $E$
  by its inverse and fixed points.

Here $P,Q$ are fixed numerical prefixes of one full cycle. We can
take $P,Q$ jointly transitive. As usual the tests are
$$
                K=P E Q\text{ full},\qquad E\le K
$$
and triviality of the positive $P,Q$ words on $E$ cycles. The
length requirement is automatic since $c(E)=3d$.

There is also a version with **every $P$ cycle of length at most
three**. It uses at most $10d$ names. The extra $Q$ pairs contain
two fixed points of $E$ each.

## A tree with a prescribed degree sequence

Set $F=PQ$. Write $X$ for the **unchosen** ends and $L=QEQ$,
a perfect matching on $X$ with all other sites fixed. The following
is a direct way to generate the candidates at fixed $P,Q,X$.

1. Form a tree on the $d+1$ cycles of $F$, pairing the ends of
   $X$ at these vertices. Thus the degree at $I$ must be $|I\cap X|$.
2. In the resulting full order $F L$, the matching $Q L Q$ on
   the remaining names must be noncrossing.
3. Give one generator to each edge of the tree. Put that letter
   on both its ends and the inverse letter on their two $Q$
   partners. Use the products in the cycles of $P$ as relators.
   Require the trivial group.

In fact $c(F)=d+1$ by the prefix and transitivity conditions.
The tree requirement is exactly fullness of $K=F L$, since each
of the $d$ transpositions must join cycles. The second test is the
matching prefix condition. The third eliminates the $Q$ words
by substitution, with no commutativity assumed.

When every degree $a_I=|I\cap X|$ is positive, the exact number
before tests 2 and 3, allowing all matchings of $X$, is
$$
                         (d-1)!\prod_I a_I .                    \tag{1}
$$
The Prüfer sequence uses $a_I-1$ copies of $I$, and there are
$a_I!$ assignments of the ends at $I$. If some $a_I$ is zero
there is no candidate. One may root the tree at a prescribed
vertex and mark at every other vertex its parent end. These
marks cost at most $2^{2d}$ choices. They give the two sets
in the third restriction by transporting parent ends and their
complement through $Q$.

In particular one need only estimate a survival fraction. For
$d\ge2$ let $p_d$ be the largest fraction passing steps 2 and 3
at fixed $P,Q,X$ with positive degrees. Uniform pairing subject
to step 1 is meant here. By (1), the parent marks and (3) below,
$$
              \log M_d=\log((d-1)!)+\log p_d+O(d)
$$
whenever the counts are positive, since $\prod_I a_I\le 2^{2d}$.
Thus the precise threshold for a lower bound is
$\limsup_d(\log d+d^{-1}\log p_d)=+\infty$, taking $\log 0=-\infty$.
Even a fraction $(f(d)/d)^d$ with arbitrarily slowly unbounded
$f$ along a subsequence would suffice.

## Why every balanced action is included

Use the mother
$$
              \Xi=\langle f,q,j\mid q^2=j^2=(qj)^2=1\rangle
                   =\mathbb Z*(C_2\times C_2).
$$
Take a [balanced pass](three-equivalent-square-presentations-in-the-flag-mother.md)
with images $F,Q,J$. Thus every Klein orbit is regular of size
four, $c(F)=c(FQ)=c(FJ)=d+1$, and both $F,Q$ and $F,J$ are
transitive pairs. The square group on the $F$ cycles has a
pinned variable and equations
$$
                  h_i^{-1}h_{Qi}=h_{Ji}^{-1}h_{QJi}.            \tag{2}
$$
Its triviality also holds in binary abelianization. The binary row
of a square is the sum of the two ordinary incidence vectors of
its $J$ edges on the $F$ cycles. Delete one vertex coordinate.
The $d$ rows form an invertible matrix. Multilinearity gives
a choice of one $J$ edge in each square forming a spanning tree.

Use the tree edges as $L$ and set $E=QLQ$. Commutation gives
$J=LE$ and the supports of $L,E$ are complementary. Put $P=FQ$.
Now $P,Q$ are transitive with the cycle equality, so allow a
[common full order](two-noncrossing-orders-and-a-conjugator-in-the-free-mother.md#what-the-two-orders-give-for-free)
by the following general construction. On cycles of $P$ and
$QP^{-1}$ choose a spanning tree of incidences, with edges the
sites. Rotate its selected sites in each $QP^{-1}$ cycle in that
order, fixing the other sites, to give $A$. Then $A\le QP^{-1}$
and $A P$ is full by the tree. Since $|A|=c(P)-1$ and
$|QP^{-1}|=c(P)+c(Q)-2$, both $P$ and $Q$ are prefixes of $AP$.
Number that order.

The $L$ tree gives fullness of $K$, and $K E=F J$ has $d+1$
cycles. Hence $E\le K$ since $E$ is an involution of length $d$.
For the group calculation let $x_i=h_i^{-1}h_{Qi}$. This
inverts under $Q$, is invariant under $J$ by (2), and telescopes
on $P$ cycles since $h_{Pi}=h_{Qi}$. Conversely, $E$ invariance
and $Q$ inversion give $J$ invariance, and the products around
the $P$ cycles permit integration $x_i=h_i^{-1}h_{Qi}$ with
$h$ constant on $F$ cycles and one value pinned. Indeed integrate
first along a spanning tree of $Q$ edges on the $F$ cycles.
The other edges form a tree on $P$ cycles. To see connectivity,
a cut between $P$ cycles supported on the first tree would be a
nonempty even subgraph of that tree by summing the closed walks
modulo two. The edge count gives the tree, and leaf deletion
using the products forces the remaining edge differences. Thus
the group test is exact in both directions.

Conversely every successful record gives the balanced action by
$F=PQ,\ J=LE$. The cycle counts follow as above. Any assignment
constant on $F,J$ orbits solves (2), so the full group test
forces transitivity of that pair. The action is recovered without
even recording the tree separately.

Let $M_d$ be the maximum at fixed $P,Q$ and fixed two sets of
chosen ends as above. With $D_d^*$ the number of balanced passing
actions up to simultaneous renaming, we have
$$
      D_d^*\le 16^{4d} 3^{4d} M_d,\qquad
      M_d\le 4d\,D_d^*\le 192d\, S_{8d}.                          \tag{3}
$$
The first estimate counts the two prefixes and the three possible
site marks. For the second, $J$ determines $E$ on the prescribed
support, and a renaming preserving $P,Q$ is determined by one
site image. The last inequality and the reduction of the
one-vertex count to $D_{6N}^*$ are the
[balanced action bounds](three-equivalent-square-presentations-in-the-flag-mother.md).
This proves both growth comparisons.

## Shortening all remaining products

In a cycle of $P$ of length $k>3$ take consecutive segments
$(a,b)$ and $(c,\ldots,z)$. Replace the cycle by the two
cycles $(a,b,u)$ and $(v,c,\ldots,z)$, putting $(u,v)$ in $Q$
and fixing $u,v$ in $E$. This increases the $P$ and $Q$ cycle
counts by one each. The new equations
$$
       x_a x_b x_u=1,\qquad x_v x_c\cdots x_z=1,\qquad x_u x_v=1
$$
are equivalent to the old product with a unique extension.

For either matching $Q$ or $EQE$, multiplying on the left by
the new rotation merely inserts $u,v$ into two steps of the old
product. The same holds for $PEQ$. Indeed the old arrivals to
$a$ and $c$ are prolonged via $v$ and $u$ respectively. Hence
fullness and the two cycle equalities persist. Transitivity
of $P,Q$ persists since the added pair connects the two new
cycles, and the common order can be numbered anew. A total of
$\sum_I (|I|-3)_+\le 4d-(d+1)$ splits suffices. This gives the
stated size bound.

The split choices and the new common numbering can be fixed
using $P,Q$ alone. The matching on the initial support still
recovers the old choice, with no loss at fixed coefficients.
In the reverse growth comparison use the general three-bank
transfer at the expanded degree, or contract the prescribed
extra edges along their forest to return to (3).

[Permutation, tree and word checks](verify_three_bank_involution.py).
