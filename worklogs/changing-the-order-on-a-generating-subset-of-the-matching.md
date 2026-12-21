# Changing the order on a generating subset of the matching

Use $n=2m$ sites and [pairwise compatible permutations](two-orders-of-one-red-and-blue-matching-in-the-free-mother.md)
$U,W,R$. Here $R$ is a perfect matching and $c(U)+c(W)=m+2$.
Our bound also applies before the full group test. In the
[four-return mother](two-hamilton-cycles-in-the-four-return-mother.md)
one can take
$$
                     U=A,\qquad W=XA,\qquad R=Y .
$$
Indeed $U,W$ differ on the left by $X$. Compatibility on the
other two sides uses the cycle counts of $AY,XAY$.

## Generating sets and orders

Put $E$ equal to the $m$ pairs of $R$. A set $F\subseteq E$
generates if, starting with $F$, we can add every pair by this
rule. Add $(i,j)$ whenever its endpoints are already in the same
component on **either** the $U$ or the $W$ side. Components are
the joint orbits of the indicated permutation with the individual
pairs known so far. This is the [dual bridge hitting condition](hitting-simultaneously-bridgeless-sets-in-a-strict-matching.md).
It includes a spanning tree on either side.

With full binary rank one can also delete successive bridges on
either side, then take a spanning forest on one side of the
residue. Indeed every bridge removal drops the sum of the two
graphic ranks by exactly one. On each subset the sum of ranks
is at least its size by column independence of the stacked
incidence matrix, with equality at the start. Thus the edge
deleted was a nonbridge on the other side. Generate the residue
and restore the deleted edges backwards using that other side.

For the indicated four-return choice this rank follows directly
from the square relations. If $u,w$ are binary lists constant on
$A,XA$ respectively with $v=u+w$ constant on $Y$, then
$v_i+v_{A^{-1}i}=w_i+w_{Xi}$ is constant on $X$ pairs.
This is the transpose of the square system on the $m$ pair
variables, which also has rank $m-1$. Thus $v$ is constant and
so are both lists by transitivity of $A,XA$.

Colour only a generating set. For each nonempty class of $s_i$
**sites** ($s_i/2$ pairs) choose a full cyclic order $L_i$
independently. Allowed choices include the following.

* Any common upper order of $U,W$ in transposition length.
* When $X=WU^{-1}$ is a matching, any full $XB$ with $B\le U$,
  and likewise with $W$ in place of $U$. These include the
  [simultaneous prefix orders](a-simultaneous-prefix-for-the-four-return-mother.md).

More generally the [separator bound](sparse-restrictions-of-orders-in-the-mother.md)
allows any fixed finite list of such order families on connected
compatible pairs determined by $U,W$. Let $r_i$ be the binary
interlacement rank on just the pairs of the class in $L_i$.
Define
$$
        b=\sum_i\left(s_i\log(2n/s_i)+\log(r_i!)\right).
$$

**Theorem.** The number of simultaneous classes admitting $b\le M$
is at most $\exp(O(n+M))$. In particular one may take successive
classes containing a fixed fraction of the remaining pairs of
$F$, each with rank $O(s_i/\log(2s_i))$, in unrelated orders.
This gives an exponential bound even when $|F|$ is linear and
neither side is connected on $F$.

First record $U,W$ up to simultaneous renaming in $\exp(O(n))$
ways by their cycle equality. Record the ordered sizes of the
colour classes by a composition, with an extra part for unused
sites. The [restricted orders and matching estimate](sparse-restrictions-of-orders-in-the-mother.md#changing-the-order-with-the-colour)
give the pairs of $F$ in these fixed coordinates in $O(n+b)$
bits. It remains to show a uniform exponential bound for the
possible completions.

Read the edges of $F$ first in arbitrary order and then the
others in an order witnessing closure. A read pair multiplies
both current permutations on the right. On each side a pair
merges two current cycles if it joins distinct components and
splits a cycle otherwise. Indeed all component joins must merge
cycles. Their total number is $c(U)-1$ on the first side,
accounting for every merge since $c(U)+c(UR)=m+2$. The same
holds on the second side. Thus every double merge is in $F$.

Move all double merges to the beginning and all double splits
to the end by [sorting the three types](sorting-double-merges-in-the-free-mother.md#three-consecutive-blocks).
For disjoint pairs this just commutes adjacent steps. An earlier
double split has no effect on the component partitions. A later
double merge can be taken first since it still joins components
on both sides, and the net rank changes keep the other step's
type. Supply the subset of $F$ used as double merges in at most
$m$ bits. This gives the first product. The middle product
has only a merge on one side and a split on the other, every
merge joining distinct components even after restarting the
component partitions at this point. The [marked split bound](tight-chains-of-prefixes-in-the-free-mother.md#the-two-merge-forests-and-the-layers)
for arbitrary starting permutations gives $\exp(O(n))$ possible
middle products. The final product splits cycles on both sides
and is a noncrossing prefix of the current first permutation
since these pairs commute and are involutions. It costs at most
$4^n$ choices. The three products determine $R$ without recording
the reading order. This proves the bound. The geometric decay
condition gives $b=O(n)$ by the sum in the separator bound.

## A necessary obstruction

Fix $0<\epsilon<1$ and $D>0$. If the normalized logarithms of the
counts of unmarked spheres are unbounded, then for each size
threshold there is a passing four-return action for which **every
generating set** contains a subset $J$ above the threshold with
this property. Every $J'\subseteq J$ of at least $\epsilon |J|$
pairs has rank greater than $D |J'|/\log(2|J'|)$ in every
allowed order. Indeed if some generating set could always be
reduced by such choices down to bounded size, one could pay for
the last few pairs individually and apply the theorem and the
linear index reduction. The same argument works after minimizing
over all four corners of the action. A set $J$ here depends on
the generating set but is independent of the order.

## Crossing forced at all four corners with an empty generating set

Use the [two Hamilton cycles](two-hamilton-cycles-in-the-four-return-mother.md)
in the mother $G=\mathbb Z*C_2*C_2$, with left permutations.
Here is a passing action with $m=28$ where the following selection
is impossible at **all four** corners
$$
             U\in\{A,XA,AY,XAY\},\qquad W=XU.
$$
Take any $B\le U$ of length $m-1$ with $XB$ full. Take a subset of
the pairs of $Y$ forming a spanning tree on the $W$ cycles, and
write $T$ for its product. Then the tree contains two pairs alternating
in $XB$. There is no assumption that $YB$ be full.

Use $X=(0\,1)(2\,3)\cdots(54\,55)$ and let $Y$ pair every odd site
with its successor modulo 56. In image order from zero take
~~~
A = (53,17,4,6,2,1,7,3,5,13,11,15,9,12,
     8,10,19,14,0,28,18,24,22,26,20,25,21,23,
     30,27,41,29,31,35,37,33,39,32,36,43,34,16,
     38,42,52,46,48,44,50,45,49,54,47,40,51,55).
~~~
All four cycle counts are 15. The second polygon on the indices
of the $X$ pairs reads cyclically
$$
   0,7,4,6,5,9,14,15,11,12,10,13,20,25,
   22,24,23,27,26,21,17,18,16,19,8,2,1,3 .
$$
For the group test write the rows as
$z_i z_{p_i}^{-1} z_{i+1} z_{q_i}^{-1}=1$ for
$p_i=\lfloor A(2i+1)/2\rfloor$ and
$q_i=\lfloor A(2i+2)/2\rfloor$ with modular indices.
Read rows $1,2,0,3,4,\ldots,26$ in that order. In each row two
cyclically adjacent factors cancel using the identifications already
made, leaving a new equality. Thus all 28 letters agree and one pin
kills the group.

Write $b=c(W)-1=m+1-c(U)$. Put $P=B^{-1}U$, so $P\le U$,
$|P|=b$ and $XB=WP^{-1}$. Both $TW$ and $XB$ are full.
Noncrossing of the selected tree is equivalent to
$$
  T\le XB
  \quad\Longleftrightarrow\quad c(T W P^{-1})=1+b
  \quad\Longleftrightarrow\quad P\le T W.                     \tag{1}
$$

Number the four corners $h=0,1,2,3$ in the displayed order. All local
names in what follows stand for the printed number **plus** $12h$.
The two indicated $U$ cycles and the two $W$ singleton cycles are
$$
        (9\,13\,12),\qquad (10\,11\,15),\qquad
        (13),\qquad(10).
$$
One other $W$ cycle contains, in cyclic order,
$$
                  9,\quad12,\quad15,\quad11,\quad14.
$$
The singleton vertices force both pairs $(13,14)$ and $(9,10)$
of $Y$ into every tree. Multiplication by them on the left inserts
13 before 14 and 10 before 9. All other tree edges join distinct
components, preserving the induced cyclic order on each earlier
component. Hence $TW$ contains
$$
                  9,\quad12,\quad15,\quad11,\quad13,\quad10
$$
in cyclic order. Since $W P^{-1}$ is full, $P$ must move both 13
and 10. As $P\le U$, it must put 13 with 9 or 12 and 10 with 11 or
15, in distinct blocks. Every such choice alternates in the displayed
order. This contradicts (1).

In this very action the empty set generates at every corner.
Starting from no pairs, add all eligible pairs simultaneously
in each round. The successive batch sizes are $10,13,4,1$ in
the first two corners and $11,12,3,2$ in the other two. Thus
the generating set condition handles the obstruction to a
single noncrossing tree.

[Checks](verify_ordered_generating_sets.py) verify the square
relations, the four forced patterns and the closure layers.
