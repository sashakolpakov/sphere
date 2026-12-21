# Removing every parallel class of one pair in the free mother

Use the six returns of $F_3$ on the matchings $1,A,B,C$.
Compose rightmost first. Count simultaneous conjugacy classes in
the contracted test. Thus $A,B,C$ pass the three pair tests
(transitivity and $c(P)+c(Q)+c(P^{-1}Q)=n+2$), the three
cycle counts sum to $n+2$, and the return quotient is trivial.
These conditions give the fourth transitive pair test too.
Indeed for $X=A^{-1}C,Y=B^{-1}C$ we have the cycle equality by
substitution. A function constant on $X,Y$ orbits satisfies
$u_{A^{-1}i}=u_{B^{-1}i}=u_{C^{-1}i}$. Thus $u_i-u_{C^{-1}i}$
sums to zero on every $A,B,C$ cycle. The pinned triangle matrix
is nonsingular, so the differences vanish and $u$ is constant.

Let $T_n$ count the passing classes and $D_n$ the ones where
each $A$ cycle and $B$ cycle meet at most once. Call this last
condition simple. If the $A,B$ incidence graph has $b=n-r$
distinct edges after merging parallel edges, the count at this
value of $r$ is at most
$$
               \binom{n-1}{r}\binom{2n}{2r}^{\,3} D_{n-r}.
                                                                  \tag{1}
$$
Thus an entire set of parallel classes costs
$O(r\log(en/r))$ in the logarithm, zero at $r=0$.
The size drops by precisely the excess multiplicity. There
is no assumption on how many other vertices separate parallel
sites in the cyclic orders.

This gives a version of the
[edge partition reduction](edge-partitions-of-a-simple-schreier-incidence-graph.md)
using **one occurrence per edge**. It may change which vertices
are joined. Among the simple ordered graphs one only needs to
count partitions admitting a cyclic order on each part which
passes the two pair tests directly, together with the triangle
group test. No extra occurrences need be permitted when taking
the maximum over all simple ordered graphs.

## Separating the sites

Use $J$ for the common rotation on the $A,B$ parallel classes.
It is a prefix of both $A$ and $B$ in transposition length,
and the incidence graph of $J,C$ is a forest, as in the
[common-order argument](all-parallel-classes.md#the-forest-of-common-orders).
In particular $|J|=r$. Put
$$
                 P=J^{-1}A,\qquad Q=J^{-1}B,\qquad U=J^{-1}C.
$$
In the following direct verification use a shortest word for
$J$ and successively multiply all three columns on the left by
its transpositions in order, giving the displayed triple.

Each step with $(i\,j)$ splits a cycle of each of the first
two columns and merges two cycles in the third. For the splits
use prefix length. For the merges, replacing the $J$ stars by
the transposition trees on their incident $C$ vertices leaves
a forest. Thus $|U|=|J|+|C|$.

Throughout, the two pairs involving the third column stay
connected at equality. Indeed on one such pair the merge in
the third column keeps $i,j$ together, and hence the new
joint partition contains the old one. The difference permutation
stays fixed and the two cycle counts change oppositely.
The first two columns retain equality componentwise and their
component count increases by one each step. In fact the difference
again stays fixed. The two cycle counts now increase by one
each, so the permutation Euler inequality requires at least
one more component. Relinking $i,j$ alone recovers the old
connectivity, giving at most one more component. Thus $i,j$
belong to distinct new components.

The $P,Q$ graph is simple. Its edges with the same endpoints
would have belonged to one original packet and thus to one
$J$ cycle. But $P,J$ have tree incidence on each $A$ cycle.
Indeed their join is the $A$ partition and
$c(P)+c(J)=n+c(A)$. In particular no two sites can belong
to the same cycles of both $P$ and $J$.

## Joining components with one fewer site per join

For clarity keep the names $P,Q,U$ for the current columns.
While there are at least two $P,Q$ components, choose $i$ with
$j=Ui$ in another component. This exists by transitivity of $P,U$.
Use $t=(i\,j)$ and replace the columns by
$$
        \operatorname{ret}(Pt),\quad \operatorname{ret}(Qt),
               \quad\operatorname{ret}(U),
$$
where the return discards $j$. In the incidence graph this
identifies edge $i$ and edge $j$ and their corresponding ends.
It joins exactly two components and preserves simplicity.
Indeed any new parallel edges would both have to span the two
identified vertices, where each old component had only its
specified edge.

Here are the cycle checks. One can first replace $P,Q$ by
$$
               P_*=(Pi\,\,j)P,\qquad Q_*=(Qi\,\,j)Q.
$$
The first return of $P_*$ is the first return of $Pt$, including
when $i$ or $j$ started as a singleton. Both give the cycle
beginning at $i$, then the old $j$ list without $j$, then the
old $i$ list without $i$. The same holds for $Q_*$. The $P,U$
test persists, since two $P$ cycles merge and a cycle of $UP^{-1}$
splits at $Pi,j$ (the former goes to the latter). Similarly for
$Q,U$.

For $P_*,Q_*$ the difference count is unchanged. In
$Q_*P_*^{-1}=(Qi\,\,j)QP^{-1}(Pi\,\,j)$ the right switch
merges two cycles across components. The left switch splits
the joined cycle since $QP^{-1}$ originally sent $Pi$ to $Qi$.
Thus the pair remains at equality with one fewer component.
All three columns now send $i$ to $j$. Deleting $j$ keeps the
vertex counts and all component counts and removes one cycle of
each difference. Indeed for two such columns $V,W$ the difference
$V^{-1}W$ fixes $i$ and the new difference is obtained by dropping
that fixed site and renaming $j$ to $i$. This finishes the checks.

## The group throughout both operations

Use the [triangle presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md)
with one letter per cycle and $x_i y_i z_i=1$ at every site.
At the intermediate stages there is one vertex per $P,Q$ component
and the two other pair vertices are singletons. A spanning tree
is obtained by pinning any one $z$ and one $x$ per $P,Q$
component. These pins give the same group for every choice,
by changing the tree paths in the presentation.

At a separating switch pin the old common $x$ of $i,j$, and
afterwards pin both its pieces, one in each new component.
The old $y$ was also common, so the old rows at $i,j$ already
equated the two $z$ letters which are being merged. Conversely
the new $z$ is common and the two new $x$ letters are pinned,
so those rows equate the two pieces of $y$. Making these implied
identifications gives exactly the same presentation, deleting a
duplicate row. The $z$ pin is retained on its image.

At a joining step pin $x_i,x_j$ in the two separate components
and then their common image in the joined one. The letters
$z_i,z_j$ coincide since $Ui=j$. Thus the two old relations
imply $y_i=y_j$, and after that identification are identical.
Deleting the second gives the new presentation, including when a
cycle initially had just one site. All groups have been preserved
over arbitrary coefficients.

After $r$ joins the degree is $n-r$ and the three counts are
$c(A),c(B),c(C)-r$. All three pairs are transitive at equality,
the sum is $n-r+2$ and the first pair is simple. This is an
output counted by $D_{n-r}$.

## Inverse without a history

Fix one named representative of the output. Each deleted site
was amalgamated with its current predecessor in the third order.
Thus the old sites in each fibre of this map form a consecutive
list in $U$, beginning with the surviving site. These lists
are specified up to renaming by their positive lengths, costing
$\binom{n-1}{r}$. Expand **all three** output permutations by
replacing the surviving names by these lists in that order.
The third expanded permutation is $U$.

Both $P,Q$ immediately after separation are prefixes of their
respective expansions, shorter by $r$. For one inverse step,
inserting $j$ after $i$ in the first output gives exactly $P_*$,
so a single split recovers $P$. To iterate, insertion after
$i$ in a permutation $V$ is extension fixing $j$ followed by
right multiplication by $(i\,j)$. Any previously made left
multiplications on old sites commute past this insertion, by
extending them to fix $j$. Hence all insertions can be made
first and then all the left switches. The net increase of $r$
cycles ensures all are splits. This also proves independence
of any interleaving of the inverse steps for the stated prefix
bound. Finally $J^{-1}$ is a prefix of $U=J^{-1}C$ of length
$r$. Knowing it recovers $A,B,C$ by common left multiplication
by $J$.

There are at most $\binom{2n}{2r}$ prefixes of length $r$
of a given permutation. Start each ambient cycle at a fixed
site and use the noncrossing partitions in that linear order.
Connect consecutive members of each part, omitting the closing
link. Mark one opening and one closing position per link,
with the closing position first at each site. The $2r$
positions determine all links by stack matching and hence the
prefix. A prefix shorter than the ambient permutation by $r$
has the same bound by taking the complement in the product.
The three prefix records prove (1).

## Simultaneous restrictions on all four references

One can take any of the four arrows as reference and any two of
the others as the pair. Indeed changing reference translates the
arrows by a common inverse and permutes the six return words
up to conjugacy and inversion after changing free basis.
There are twelve reference and pair choices. Each satisfies
the same bound (1) by bijection. If $T_n$ has unbounded
normalized logarithm, then for **every** fixed $\epsilon>0$
so does the subfamily where each of the twelve pairs has
fewer than $\epsilon n$ excess sites.

More quantitatively take records of
$h_n=\log(1+T_n)/n$, meaning $h_j\le h_n$ for $j<n$. At
such an index the fraction with at least $s$ excess sites in
some pair is at most
$$
 24\sum_{r=s}^{n-1}
     \exp\{r(7\log(en/r)-h_n)\}                                \tag{2}
$$
when $T_n>0$ and $s\ge 1$. Apply (1),
$D_{n-r}\le \exp((n-r)h_n)$ and the elementary binomial bounds.
In particular at records with $h_n\to\infty$ almost all passing
classes have fewer than $\lceil en\exp(-h_n/14)\rceil$ excess
sites simultaneously in all twelve tests. Taking records uses no
regularity assumption on the rate.

Summing (1) gives $T_n\le K^n\max_{j\le n}D_j$, and
$D_j\le T_j$. Thus by the
[contracted reduction](one-colour-sphere-switch-action.md)
the simple first pair alone retains the unrestricted growth
question. On each fixed simple pair count only the partitions
into $n-c(A)-c(B)+2$ parts admitting at least one simultaneous
order and passing the triangle test. The
[cycle-order bound](a-spanning-forest-for-all-orders-of-the-third-permutation.md)
costs at most $16^n$ for the remaining orders and there are only
exponentially many fixed pairs up to renaming. Conversely each
simultaneous class has at most $n$ readings on a fixed pair
by transitivity. This proves the partition assertion.

[Checks](verify_parallel_class_removal.py) compare the groups,
cycle counts, component changes and inverse prefixes.
