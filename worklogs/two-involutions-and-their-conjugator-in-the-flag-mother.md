# Two involutions and their conjugator in the flag mother

Use the [order-two test](one-conjugation-and-an-order-two-group-in-the-flag-mother.md)
for the coset actions of $\Gamma=A_4*_{C_3}S_3$. Products act
rightmost first. Write $c(X)$ for cycle count, $|X|=m-c(X)$ for
transposition length on $m$ sites, and $o(X,Y,\ldots)$ for joint
orbit count. Set
$$
 m=2r,\qquad G=FD^{-1},\qquad N'=DND^{-1},\qquad K=NGN'.
$$
At a pass the [dual test](a-matching-between-two-plane-registrations-with-an-order-two-quotient.md#the-dual-test-for-arbitrary-g)
gives
$$
 c(K)=c(G)=r+o,\qquad o=o(K,N,N'),\qquad c(F)+c(D)=|K|+2.
$$
The $K$ cycles are vertices, and each pair of $N$ is a red edge,
each pair of $N'$ a blue edge. There are $o$ connected components.

Two statements isolate the counting problem.

* Up to simultaneous conjugacy **all** triples $K,N,N'$ at a pass
  together have only $\exp(O(m))$ possibilities.
* Merge as few vertices as possible so that the red and blue
  multigraphs become identical, including multiplicities. Write
  $\delta$ for the number of merges, each identifying two vertices.
  The number of passing **quadruples** $K,N,N',D$ up to simultaneous
  conjugacy with $\delta\le d$ is at most
  $$
                       \exp(O(m))\,m^{O(d)}.                   \tag{1}
  $$

In particular $\delta=O(m/\log m)$ gives an exponential bound. The
second estimate allows a merge of two high-degree vertices to correct
arbitrarily many different endpoint pairs. It applies separately with
$G$ in place of $K$, by changing $F$ to $NFN$ and keeping $D,N$.
Indeed the second pair condition is interchanged with the first by
conjugation, and the products in the original relations become
$y_{Ni}x_i y_i x_{Ni}=1$ after renaming. Inverting all individual
letters gives precisely the old relations up to inversion and cyclic
shift.

## The two involutions

The dual test gives two colours preserved by $K,G$ and swapped by
$N,N'$. Name the two colours $+,-$ using $N(+i)=-i$ on $r$ pairs.
There are permutations $a,b,p$ on the pairs with
$$
   K=(a,b),\qquad N'(+i)=-p i,\qquad G=(bp,ap^{-1}).
$$
Thus $o=o(a,b,p)$, and
$$
     c(a)+c(b)=c(ap^{-1})+c(bp)=r+o.
$$
Use $o_a=o(a,p)$ and $o_b=o(b,p)$. For any two permutations
$X,Y$ on $s$ sites,
$$
 c(X)+c(Y)+c(XY^{-1})\le s+2o(X,Y).                        \tag{2}
$$
Indeed concatenate reduced transposition lists for $X,Y^{-1}$ and
the inverse of their product. Each transposition joining previously
disjoint components of the accumulated edges merges cycles. There
are $s-o(X,Y)$ such joins and at least as many splits to return
to the identity. Call equality in (2) the plane condition on each
orbit.

Apply (2) to $a,p$ and to $b,p^{-1}$ and add. This gives
$o+c(p)\le o_a+o_b$. The incidence graph with vertex sets the
two lists of joint orbits and edges the cycles of $p$ has $o$
components. Thus $c(p)\ge o_a+o_b-o$. Both inequalities are
equalities. Consequently **both pairs satisfy the plane condition
on every orbit and the incidence graph is a forest**.

To count, root and order the trees. Each vertex carries one transitive
pair satisfying equality in (2), given up to names in linear bits
by [two noncrossing prefixes of a full cycle](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
Its incident edges have ordered slots given by the cycles of its
second permutation in these names, ordered by least member. Specify
the parent slot where applicable and list the children recursively in
the remaining slot order. Each edge identifies two cycles of the same
length with opposite directions, up to one rotation. The sum of the
vertex action sizes is $2r$, the sum of edge lengths is $r$, and all
sizes, slot choices and offsets together cost $O(m)$ bits. Gluing
recovers the actions $a,b,p$ on the same names. This proves the first
statement even when $o$ grows linearly.

For a fixed triple the remaining count is exactly the orbits under
$C_{S_m}(K,N,N')$ of the following conjugators $D$.

1. $DND^{-1}=N'$, so $D$ ranges in one coset of
   $C_{S_m}(N)\cong C_2\wr S_r$.
2. $G^{-1},D$ and $K^{-1},D$ are transitive pairs with equality
   in (2). Here $F=GD$ and $KD=NFN$.
3. With $z$ constant on $K$ cycles and one $z$ pinned per joint
   orbit, the relations
   $$
          z_i^{-1}z_{Di}=z_{Ni}^{-1}z_{DNi}                 \tag{3}
   $$
   give the cyclic group of order two.

Here the fixed triples are taken to satisfy the two cycle counts
$c(G)=c(K)=r+o$. The converse is exactly the dual test. When $o=1$
the centralizer costs at most $m$ by transitivity. For general $o$
it is important to count orbits.

## Binary characters of the conjugator

Equivalently,
$$
 \delta=\min_{PNP^{-1}=N'} \big(c(K)-o(K,P)\big).
$$
Indeed each $P$ maps red pairs to blue pairs preserving the partition
into $\langle K,P\rangle$ orbits. Conversely, given a partition with
equal edge multiplicities, match corresponding edges and then their
ends within each part. This gives such a $P$.

Choose a minimizing $P$ and put $D=PE$. Thus $E$ commutes with $N$.
Write $\bar E$ for its permutation of the $r$ pairs of $N$. Then
$$
                    c(\bar E)\le \delta+1,\qquad
                    c(E)\le 2\delta+2.                           \tag{4}
$$
To see this, take binary characters of (3), requiring in addition
that $z$ be constant on each merged vertex. There are $r+o-\delta$
variables before the $o$ pins. The equations are now simply
$t_i=t_{Ei}$ for $t_i=z_i+z_{Ni}$, since $P$ preserves merged
vertices and $E$ commutes with $N$. These equations have rank at
most $r-c(\bar E)$, even if the $t$ are regarded as independent
pair values. At least $c(\bar E)-\delta$ dimensions remain.
The cyclic group of order two has only one binary dimension.
Finally each cycle of $\bar E$ lifts to at most two cycles of $E$.

## The length inequality

One also has
$$
                 0\le |KP|+|P|-|K| \le 4\delta.                  \tag{5}
$$
Put $X=KP$ and $Y=NP^{-1}N$. Then $XY=KN'N=NGN$ has length
$|K|$. For arbitrary $X,Y$ the excess $|X|+|Y|-|XY|$ is at most
twice the cycle rank of the incidence graph of their cycles. Indeed
the graph has $m$ edges indexed by sites, $c(X)+c(Y)$ vertices
and $o(X,Y)$ components, so this is (2) applied to $X,Y^{-1}$.

On merging vertices as above, the graph of the red edges has
$r+o-\delta$ vertices and $r$ edges. It has at most $o$ components
since blue edges now have the same ends as red edges. Its cycle rank
is therefore at most $\delta$. Take its bipartite double, using
two copies of each vertex and the edges from the left class of $i$
to the right class of $Ni$ for all sites $i$. This at most doubles
the cycle rank, since each component lifts to at most two components.
Now $X$ preserves the merged classes and $Y$ preserves their
translates by $N$. Hence the incidence graph for $X,Y$ is obtained
from the double by splitting vertices. Such a split cannot increase
cycle rank, proving (5).

## Recovering the conjugator up to names

First encode $N,E$ up to names. Each cycle of $\bar E$ has one
length and one sign recording whether its lift interchanges the two
sites on return. To reconstruct, follow one site under $E$ once
around the cycle, name its mates by $N$, and use the sign for the
last step. This costs $O(m)$ bits over all cycles.

Next encode $P$ and $KP$ in these same names. For $T=P,KP$ use
the two factorizations $T^{-1}(TE)=E$. Their total length excess is
$$
 \sum_{T=P,KP}(|T|+|TE|-|E|)
    = |P|+|KP|+2c(E)-c(D)-c(F)
    \le 8\delta+2,
$$
since $PE=D$, $KPE=NFN$ and $c(D)+c(F)=|K|+2$.
For prescribed $E$ the [shortest prefix count](two-involutions-in-the-four-permutation-test.md#two-counts-for-the-unrestricted-number-of-cycles)
bounds the two choices together by $\exp(O(m))m^{O(\delta)}$.
Recover $K=(KP)P^{-1}$, $N'=PNP^{-1}$ and $D=PE$. These determine
$G,F$. This proves (1) without charging any separate cost for choosing
the identifications or naming the involutions.

When $\delta=0$ the red graph is a forest, since it has $r$
edges and $r+o$ vertices in $o$ components. With one vertex pinned
per component, the oriented edge differences freely generate by
successive substitution along this forest. Relation (3) equates each
difference to the next one along $\bar E$, with the sign given by the
lift of $E$. Indeed $P$ preserves the original vertices. By (4) there
is a single cycle on the pairs. A positive return gives an infinite
cyclic group, so at a pass the return must be negative. Hence $E$
is a full cycle, $N=E^r$, and the two length excesses are exactly zero.
Both $P^{-1}$ and $(KP)^{-1}$ are noncrossing prefixes of $E$.

[Checks](verify_signed_conjugator.py) exercise the orbit equalities,
the character and length bounds, and the two factorizations.
