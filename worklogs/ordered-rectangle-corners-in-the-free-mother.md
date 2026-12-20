# Ordered rectangle corners in the free mother

Choose occupied cells $S\subseteq\{0,\ldots,r-1\}\times
\{0,\ldots,c-1\}$, with $n=|S|>0$. The insertion order reads
increasing row with decreasing column to break ties. Spatial
order reads increasing column with decreasing row to break ties.
Thus the sites preceding $(i,j)$ in both orders have rows strictly
below $i$ numerically and columns strictly below $j$ numerically.

Use any ordered list of rectangles $[a,b)\times[l,h)$ within
$[0,r)\times[0,c)$. Give each rectangle a distinct free letter.
At $(p,q)$ put $A_{pq}$ equal to the ordered product of the letters
of rectangles containing that pair, with the exterior
$A_{-1,q}=A_{p,-1}=1$. One may use any common measuring basis.
The following conditions suffice.

* All corners $(a,l),(a,h),(b,l),(b,h)$ still in the array belong to
  $S$. A corner on the far edge $b=r$ or $h=c$ is simply omitted.
* At an empty site inspect the four potentials with row indices
  $i-1,i$ and columns $j-1,j$, treating exterior entries as empty.
  Every rectangle whose membership changes with row precedes
  every rectangle whose membership changes with column.
* Make a binary matrix with rows the occupied sites and columns
  the rectangles. A one means the site is a corner. Require full
  row rank.

Set
$$
 \begin{aligned}
 B_{ij}&=A_{i,j-1}^{-1}A_{ij},\qquad
 w_{ij}=B_{ij} B_{i-1,j}^{-1},\\
 W&=\sum_{(i,j)\in S}|w_{ij}|,\qquad
 R=\operatorname{Var}\bigl((A_{i-1,j-1})_{(i,j)\in S}\bigr),
 \end{aligned}                                                    \tag{1}
$$
where the variation in insertion order uses $d(x,y)=|x^{-1}y|$.
Then the [insertion price](removing-the-endpoint-gauges-in-four-positions-per-site.md#the-auxiliary-order)
is at most $W+R$. In particular if row and column counts are
fixed, a family of distinct sets whose logarithmic count divided
by this price bound is unbounded suffices for the sphere lower
bound. Indeed cutting the two orders into their known row and
column lists recovers the occupied cells. Even variable counts
cost $O(n+r+c)$ bits in unary.

## Why the checks suffice

At an empty site, split the rectangle order between the changing
row factors and the changing column factors. All four words there
are $L_p T_q$ in row $p$ and column $q$, including the factors
constant on all four entries on either side of the split. Thus
$B_{ij}=B_{i-1,j}$, giving $w_{ij}=1$. At every site the binary
letter vector of $w_{ij}$ is exactly its corner row, by the four
terms of (1). Therefore the occupied words generate a free
subgroup of rank $n$ and are a basis of it. One can see this
using a spanning tree in its right coset graph. Its rank is at
least $n$ by the independent parity vectors, at most $n$ by the
generating set, and the generating $n$-tuple is a basis by
Hopficity. Erasing that tree in the coset graph cannot increase
the lengths of any products of the occupied words.

In each column $j$, the product in decreasing row from $i$ to
zero telescopes to $B_{ij}$. Multiplying the columns through
$j$ gives $A_{ij}$. This proves the insertion prefix in (1)
and in particular puts every charged word in the subgroup.
The [four-symbol transfer](four-symbols-and-one-binary-matrix-for-the-permutation-search.md)
then applies. A crude price bound for unit rectangle letters
is three times the sum of the four surrounding depths over $S$.
For (1) it is often better to keep common factors.

A useful local bound is obtained if the four potentials admit a
split $A_{pq}=L_p K_{pq} T_q$. Then the word at $(i,j)$ is
$$
       T_{j-1}^{-1} K_{i,j-1}^{-1}K_{ij}
                     K_{i-1,j}^{-1} K_{i-1,j-1} T_{j-1}.          \tag{2}
$$
Only the **left** tail, together with the four middle words, need
be charged here. The [dyadic calculation](dyadic-rectangles-for-the-insertion-prefixes.md)
uses this asymmetry.

## Thin strips with prescribed turns

Take $r=c=2m$ and a permutation $\pi$ of $0,\ldots,m-1$.
For each $i$ let $a=2i,b=2\pi(i)$ and occupy just the four
corners of the unit square with first corner $(a,b)$ in that
pair of rows. Use three rectangles
$$
 \begin{array}{ll}
 H_i=[a,a+1)\times[b,2m),&
 V_i=[a,2m)\times[b,b+1),\\
 E_i=[a,a+1)\times[b,b+1).&
 \end{array}
$$
Order all the $H$ first, then all the $E$, then all the $V$.
At an empty site only the row of an $H$ and the column of a
$V$ can change simultaneously. Thus every crossing away from
the occupied squares contributes the identity. At any potential
there is at most one factor of each of the three kinds. In
the square of $i$ the three corner columns are the left pair,
the top pair and all four. They span exactly the even subspace
there. Consequently the rank is $3m$ on $4m$ sites. Precisely
one parity per square must still be supplied.

For example one can complete the rank with
$Q_i=[a,2m)\times[b,2m)$ for every $i$. Put these after the
$H,E$ and before the $V$, in **decreasing** $i$. At a crossing
of the row edge of $Q_i$ with the column edge of $Q_j$ away
from both corners we have $i>j$, so this order is valid.
The new column for each $i$ has only its own first corner.
For an explicit cost, any of the four potentials at a site of
square $i$ can contain $Q_j$ only for $j=i$ or for $j<i$ with
$\pi(j)<\pi(i)$. This gives
$$
                W+R=O\bigl(m+\#\{j<i:\pi(j)<\pi(i)\}\bigr).
$$
The permutation of the insertion test recovers $\pi$ since every
row and column has two sites. The bound just given allows a
quadratic contribution. The freely crossing thin strips alone
do not supply the missing rank.

[Checks of the matrix, empty crossings, price and recovery](verify_ordered_rectangle_corners.py)
