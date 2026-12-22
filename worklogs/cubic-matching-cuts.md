# A cut of size two crossed by every triple match

Use the [free cubic comparison](free-cubic-actions-and-two-transversal-trees.md)
with rightmost-first products. Besides $V=XKX^{-1}$ put
$Y=KXK^{-1}$. Let $G$ be the bipartite graph with vertices the
cycles of $X$ and $Y$, one edge per site with endpoints its two
containing cycles. Match each $X$ cycle to its image under $K$ on
the $Y$ side. Write $D$ for this matching.

For every even $n\ge4$ there is a passing example with $n$ triples,
$c(K)=n+1$ and a cut with
$$
                       |\partial G|=2,\qquad |\partial D|=n .
$$
The same counts hold in the [one-pin version](a-universal-order-three-conjugator-with-one-fixed-site.md)
with $G$ plane. Even the sum of unweighted distances between
matched vertices is at least $n^2/2$ in both versions. The matching
can nevertheless be recovered up to four choices from the two
shores and the multigraph.

## Coefficients and words

On $1,\ldots,n$ set
$$
 A=(1\,2)(3\,4)\cdots(n-1\,n),\qquad
 B=(2\,3)(4\,5)\cdots(n-2\,n-1),\qquad C=(1\,2\,\cdots\,n).
$$
Thus $B$ fixes the two endpoints. The pair $A,B$ gives a path.
Each is a product of disjoint adjacent transpositions in $C$,
hence a prefix of $C$. In particular every pair is transitive
with cycle equality, and $c(A)+c(B)+c(C)=n+2$.

Use three copies $a_i,b_i,c_i$ and let $X$ rotate each row in
that order. Set
$$
                  K=(a_1\,b_1)\operatorname{diag}(A,B,C).
$$
Before joining, the pair with its $X$-conjugate has three
connected plane components, one per copy. The join in $K$
merges the first two components and the join in $V$ merges in
the third. In the product $KV^{-1}$ the right transposition
$(b_1\,c_1)$ first joins their two cycles, then the left one
$(a_1\,b_1)$ joins that cycle to the one at $a_1$. Thus the
cycle equality survives, $a_1,Xa_1$ lie on the same product
cycle, and $c(K)=n+1$.

For the positive words, write the cycle letters at $a_1,b_1$
as $g$. The common $c$ letter is $g^{-2}$ by the first row.
Every row therefore has $a_i b_i=g^2$ in the letters. Along
the $A,B$ path, either known value $g$ forces the other to be
$g$, so all $a,b$ letters are $g$. These assignments work for
arbitrary $g$ and the group is infinite cyclic as required.

For the pinned version extend $X,K$ to fix a fresh $o$ and then
replace $K$ by $(o\,a_1)K$. The same-cycle condition gives
the cycle equality by the pin insertion in the linked comparison.
The pin kills $g$ and the words give the trivial group.

## The cut and the distances

Call the two vertices of row $i$ in $D$ respectively $L_i$ and
$R_i$ on the $X$ and $Y$ shores. Each $K$ arrow from row $i$
to row $j$ gives an edge $R_i L_j$. The join swaps targets
in a common row. Thus before pinning the three neighbours
of $R_i$, including repetitions, are $L_{Ai},L_{Bi},L_{Ci}$.
After pinning replace $R_1 L_1$ by $R_1 L_o$ and $R_o L_1$.

Take all even $L_i$ and all odd $R_i$ in the cut set, leaving
both singletons outside when present. Every matched pair on
ordinary rows crosses. The only edges of $G$ crossing in the
free case are the two endpoint edges of $B$. Pinning replaces
one of these by two edges of which exactly one crosses.

Away from rows $1,n$ all steps change the row number by one.
A path from $L_i$ to $R_i$ must reach an endpoint row before
its first cut edge, and an endpoint row after its last cut
edge, counting the endpoints of those edges themselves.
The two singleton vertices are leaves. Thus
$$
       d_G(L_i,R_i)\ge 1+2\min(i-1,n-i),\qquad
       \sum_{i=1}^n d_G(L_i,R_i)\ge n^2/2.
$$
In the free case following the $A,B$ edges to the nearer
endpoint, crossing and returning attains equality.

## Recovery using the two-cycles

In $G$ each $R_iL_{i+1}$ for $i<n$ is a pair of parallel
edges. There are no other two-cycles. Collapse each such
pair to a single edge. The only degree-three vertices left
are $L_1,R_n$, so both can be named by shore. Remove their
common edge, the step of $C$ from $n$ to $1$.

In the free case specify which one of the two remaining
neighbours of $L_1$ is $R_1$, and likewise which neighbour
of $R_n$ is $L_n$. In the pinned case $R_1$ is the neighbour
of the singleton $L_o$. Remove the singleton vertices if
present and erase the endpoint $B$ edges still present.
The result consists of two paths, each visiting the rows in
order, one starting at $L_1$, the other at $R_1$. Match vertices
at the same depth. This recovers $D$ with at most two binary
choices. At fixed $X,Y$ a matched pair of triples has only three
possible registrations by $K$, since $KX=YK$. Thus the large
cut ratio here still permits an exponential bound.

[Checks of the group substitutions, cut, distances and recovery](verify_cut_failure.py).
