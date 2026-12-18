# A maximum matching controls the commutator in the cubic mother

Use the mother $\Lambda=C_3*C_3=\langle P,Q\mid P^3=Q^3=1\rangle$
on $9p$ cosets, with both factors free on the sites. The condition
is normal generation of the stabilizer by the based first returns of
the single word $PQP^{-1}Q^{-1}$. The actions below have nine blocks
of size $p$ with block image $C_3^2$.

The entire growth problem survives all the following restrictions.
In the [nine-block coordinates](one-and-two-exceptional-rectangles-in-the-cubic-mother.md)
use the table
$$
 F=\begin{pmatrix}1&1&1\\1&L&V\\1&U&T^{-1}\end{pmatrix},
 \qquad L=UV^{-1}U^{-1}V.
$$
* $U,V$ are rotations of a bipartite tree with $p=2m+1$ edges, made by
  adding exactly one new leaf to **each** vertex of an arbitrary
  $m$-edge tree.
* Both $UV$ and $L$ are full cycles. Both $U,V$ are noncrossing in
  both full orders.
* The rotations $TUT^{-1},V$ give a second tree of the same form.
  In particular their product and their commutator are also full cycles.

There is an exact factorial count of candidate $T$ on every such fixed
template. The test on those candidates is the four positive cycle systems
below. The counting reduction does not assume that a positive fraction
of candidates pass.

## The matching identity

First let $U,V$ rotate the edge set of any bipartite tree $D$ on $p$
edges, one rotation per colour. Its $U$ and $V$ stars include the
singletons. Write $\nu$ for the maximum number of pairwise disjoint
edges. Then
$$
                    c(UV^{-1}U^{-1}V)=p+2-2\nu.
$$
In particular the commutator is a full cycle exactly when $D$ has a
perfect matching. The identity is independent of all local orders.

More generally the same computation works over **any field**. Use
permutation matrices. Put $X=U-I$, $Y=V^{-1}-I$. Their images consist
of the vectors summing to zero on the respective stars. They intersect
trivially by leaf removal. The map $z\mapsto(Xz,Yz)$ is onto the direct
sum of these images. Indeed its kernel consists of constants by
transitivity and the sum of the image dimensions is $p-1$.

Let $r,s$ be the numbers of stars of the two colours. A vector in
$\operatorname{im}Y\cap\ker X$ is specified by $r$ star constants whose
sums at the $s$ opposite stars vanish. The $s$ by $r$ biadjacency
matrix has rank $\nu$. A nonzero minor requires a matching, and the
endpoints of a maximum matching give a minor of determinant $\pm1$
because an induced forest cannot have two perfect matchings. Hence
$\operatorname{rank}(X|_{\operatorname{im}Y})=p-s-(r-\nu)=\nu-1$,
and likewise with $X,Y$ exchanged. By the direct sum and surjectivity,
$$
 \operatorname{rank}(L-I)
 =\operatorname{rank}(UV^{-1}-V^{-1}U)
 =\operatorname{rank}(XY-YX)=2\nu-2.
$$
The kernel of $L-I$ has dimension $c(L)$, proving the formula.

The least number of leaves to add to make $L$ full is precisely
$p+1-2\nu$. Every extra vertex increases the matching number by at most
one. Conversely add a leaf at each vertex missed by a maximum matching.
The product $UV$ was already full, since expanding each star as a tree
of transpositions gives a connected tree of $p-1$ transpositions on
the edge names. If $L$ is full, $r=s=(p+1)/2$. In transposition length
$|U|=|V|=(p-1)/2$ and
$|U^{-1}L|=|U|$, $|V^{-1}L|=|V|$ by conjugacy. This verifies both
geodesic equalities at $L$ and at $UV$.

## The normal-generation test on the nine blocks

Use sites $(i,j,h)\in C_3^2\times\{1,\ldots,p\}$. Let $P$ advance $j$
and fix the other coordinates. Let $Q$ advance $i$ while keeping $j$
and $F_{ij}h$ fixed. Both have only 3-cycles. Collapsing the two types
of generator returns gives the graph on three rows and three columns
of fibres with the nine named matchings $F_{ij}$. Each commutator return
follows one rectangle. There are nine rectangles since all pairs are
adjacent in a 3-cycle. Collapsing the five reference matchings leaves
the four generators $L,V,U,T^{-1}$ on the fibre. The rectangles give
their four first-return families, the four row or column differences,
and the cyclic path $L,U^{-1},T^{-1},V^{-1}$ in traversal order.

The action is transitive since $L$ is full. Gauge its arrows to one by
a spanning path and the closing return. The $U$ arrows are killed by
the $U$ and $L^{-1}U$ returns. In fact the cycles of these permutations
on the common names of the departing $U$ arrows form an incidence tree,
by transitivity and the geodesic equality. Its leaves kill the arrows
successively. The same proof kills the $V$ arrows. Write $y_i$ for the
remaining forward $T$ arrow at $i$, and $\mathcal W(Z)$ for the set of
positive words reading these letters around all $Z$-cycles. The full
remaining presentation is
$$
 \langle y_i\mid \mathcal W(T),\ \mathcal W(UT),\
                    \mathcal W(VT),\ \mathcal W(UVT)\rangle. \tag{1}
$$
Indeed the two differences involving $T^{-1}$ can be read starting
with a positive $T$ step. Reverse the last path and start with $T$.
Its permutation is $V L^{-1}U T=UVT$. Each of these steps contributes
exactly its departing letter, so no abelianization has been taken.

## Two perfect matchings at once

In the [universal tree coordinates](a-universal-tree-presentation-for-the-sphere-count.md)
put $U=V_{\rm old}$ and $V=R_{\rm old}^{-1}$. Conjugating the four
cycle permutations by $T^{-1}$ gives (1) by a common renaming. The
two incidence trees use $U,V$ and $TUT^{-1},V$, respectively, as one
also sees from the four named matchings $(V^{-1},TU,1,T)$.

Start with an arbitrary $m$-edge two-tree input from the
[simultaneous tree reduction](simultaneous-tree-shores-for-sphere-triangulations.md).
Add one new edge at each vertex of the first tree in any corner, extending
the corresponding rotation there and fixing that site in the opposite
rotation. Extend $T$ to fix every added edge. These are exactly one
leaf per old vertex in the second tree too. Indeed an old $U$-star
$C$ corresponds to $T C$ in the second tree and a $V$-star stays in
place. Thus both commutators are full on $p=2m+1$ sites.

Every new letter dies by its singleton in $\mathcal W(T)$. Inserting a
site in one rotation just subdivides one arrow in any product containing
it once, if the other factors fix that site. Deleting all the new letters
therefore restores (1) verbatim up to cyclic basing and empty words.
This also proves group preservation for the minimum one-tree completion.
In the simultaneous construction no marks are needed to recover the old
edges. They are exactly those with both endpoints of degree at least two.
Restrict $T$ and take first returns in $U,V$ there.

Let $B_m$ count passing triples of the stated simultaneous form up to
common renaming of the $p$ sites, permitting any $T$ making the second
tree of the required form. The nine-block actions recover the triples
up to at most nine choices. A map to the named quotient $C_3^2$ is
determined by the image of one coset. The five reference matchings
then identify the fibres up to a common renaming. Consequently the
subgroup-conjugacy count lies between $B_m/9$ and $B_m$.

The same four named matchings and the simultaneous reduction give
$$
      B_m\le 48 S_{4m+2},\qquad
      S_N\le \exp(O(N))\sum_{m\le48N-4} B_m .
$$
The first uses at most 24 propagated colourings and two shores.
The second uses the recoverable extension just proved and the original
linear-size encoding with exponential inverse bound.

## Counting the remaining permutations

Fix the first extended tree. Let the original two lists of degrees be
$d_1,\ldots,d_r$ and $e_1,\ldots,e_s$, so $r+s=m+1$.
The number of named $T$ with a second perfectly matched tree, before
the group test, is exactly
$$
 F(D)=r!s!(r-1)!(s-1)!\,
       \prod_i d_i(d_i+1)\prod_j e_j(e_j+1).
$$
In fact the white edge at $Ti$ joins the $U$-star of $i$ to the
$V$-star of $Ti$. Thus $T$ matches the individual slots of the two
star lists. There are $m+1$ leaves and $m+1$ other vertices. A perfect
matching in a connected tree of this size must use one leaf at each
other vertex. Choose one of the $d_i+1$ or $e_j+1$ slots there and
match the leaves by the $r!s!$ bijections. The remaining slots must give
a tree with the prescribed original degrees, yielding
$(r-1)!(s-1)!\prod_i d_i\prod_j e_j$ by the
[tree slot count](a-universal-tree-presentation-for-the-sphere-count.md#exact-stock-when-the-white-shore-must-also-be-a-tree).
This count can also be sampled by first choosing the leaf slots and
their two bijections uniformly and then a uniform tree on the remaining
slots.

In particular $p!/4^p\le F(D)\le p!$ since the four factorial arguments
sum to $2m=p-1$ and $p\le\prod_i d_i(d_i+1)\prod_j e_j(e_j+1)$.
For this first tree let $q_D$ be the fraction of those $F(D)$ permutations
passing (1). The number of possible first trees grows at most exponentially
by rooted tree coding, and the centralizer of the first rotations has
order at most $p$ by transitivity. Thus the desired superexponential
bound is equivalent to
$$
                     \limsup_m p\,\max_D q_D^{1/p}=\infty.
$$
The number of successful choices is at least
$\max(\prod_i {\rm Cat}_{d_i+1},\prod_j {\rm Cat}_{e_j+1})$ on every
template. For example, on each $U$-star take $T^{-1}$ independently
noncrossing in the star order. The second incidence tree is unchanged.
The $T$ and $UT$ cycles alone give a tree of relations on each star
by the cycle equality. This proves normal generation. It gives a
finite exponential lower rate. The exact factorial supply counts the
actions subject to both tree restrictions, leaving normal generation
on their registrations as the remaining counting problem.

The [checker](verify_perfect_matching_cubic_mother.py) compares the
matching identity, the literal coset returns and the reduced words.
