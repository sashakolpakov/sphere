# Order five, imprimitive commutator actions and prism returns

Use the [commutator mother](one-commutator-equal-to-a-conjugate-in-the-mother.md)
$$
 \Gamma=\langle T,K,J\mid TK^{-1}T^{-1}K=J^{-1}TJ\rangle
$$
with first returns of $T,K,J$. A pass means that the normal closure
of all based first returns is the point stabilizer. Products act
rightmost first.

There is a fixed five-block quotient with $T$ of order five, and
a second level with a permutation $A$ on the fibre. In the sector
specified below the following distinction holds.

* If all $A$ cycles have length two the inventory is exponential.
* If all $A$ cycles have length three, the resulting actions already
  include the unrestricted growth problem. This uses the nine
  comparisons on a triangular prism.

In both cases the $T$ and $J$ returns over the five blocks have
identity transport, and we impose the same condition on one
designated $K$ return. The reduction gives no superexponential
estimate by itself.

## Passing between stabilizers

For an index-$b$ subgroup $H$ of a mother group $G$, take one
representative of each first return on $G/H$, with any access path.
These cyclic subgroups up to $H$-conjugacy are the intersections
$H\cap g^{-1}\langle w\rangle g$ for the return words $w$.
To require selected representatives to have identity transport on
the fibre, quotient $H$ by their $H$-normal closure $N$.

For $V\le H$ containing $N$, the original return quotient on $G/V$
is the return quotient of $V/N$ in $H/N$ for the **remaining**
representatives. Indeed all $H$-conjugates of the selected loops
belong to $V$ and are among the based returns, so their closure
in $V$ contains $N$. For each remaining cyclic subgroup and each
conjugate, intersection with $V$ commutes with projection because
$N\le V$. This proves the assertion with all basings. The index
multiplies by $b$. Each conjugacy class up to $G$ contains at most
$b$ classes up to $H$, by factoring the conjugator into an element
of $H$ and a coset representative.

## Two returns on the fibre

On five names start with
$$
 T=(0\ 1\ 2\ 3\ 4),\qquad K=(1\ 2\ 4),\qquad J=(1\ 4\ 3).
$$
Use the stabilizer of zero. Kill the base returns for $T$, for all
cycles of $J$ and for the singleton of $K$ at zero. The quotient is
free on $U,M$ and the two remaining returns, up to conjugacy, are
$$
                         A=UM,\qquad B=U^3M^2.                 \tag{1}
$$

Here are the ordered substitutions. Use access paths $T^i$.
Write $s_i=T^{-K(i)}KT^i$ and $t_i=T^{-J(i)}JT^i$ for the based
generators after killing $T^5$. Thus the inverses of the values
of paths use $s_i^{-1},t_i^{-1}$ in traversal order. Put
$p=K^{-1}T^{-1}K$ and $q=J^{-1}TJ$. Their image lists are
$(2,4,3,1,0)$ and $(3,0,4,2,1)$. The relation at each name gives
$s_i^{-1}s_{pi}=t_i^{-1}t_{qi}$. Set $s_0=t_0=t_2=1$,
$E=s_2$, $C=s_3$, $F=s_4$. The first four rows give
$$
 t_3=E,\qquad s_1=CE^{-1},\qquad
 t_1=F^{-1}CE^{-1},\qquad t_4=E^{-1}C .
$$
The $J$ triple is $t_1t_3t_4=1$, giving $F=CE^{-1}C$.
The last row $F^{-1}=t_4^{-1}t_1$ now holds identically.
The surviving words are $C$ and $s_1s_4s_2$.
Take $U=CE^{-1}$ and $M=U^{-2}CU$, with inverse
$C=U^2MU^{-1}$, $E=U^{-1}C$. The two words are $UAU^{-1}$
and $UBU^{-1}$. Every elimination was reversible.

Consequently every passing transitive degree-$d$ action in (1)
induces a passing degree-$5d$ action in $\Gamma$, losing at most
five under conjugacy. The $T$ cycles all have length five. In
the free basis $U,A$ the identities are
$$
             B=U^2AU^{-1}A,\qquad U^2=(BA^{-1})UA^{-1}.
$$
In particular the two coefficients can have several joint orbits.
For instance take $U=(0\ 1\ 2)$, $A=(0\ 1)$, so $B=1$.
The returns kill $A^2$ and $B$ globally. This gives $S_3$ by
$AUA=U^2$, $U^3=1$, and the remaining point stabilizer is killed
by the singleton of $A$.

## All $A$ cycles of length two

Let $P_e(d)$ count passing conjugacy classes in (1) with all
$A$ cycles of length $e$. For $e=2$, first quotient by $A^2$,
which all stabilizers contain with all conjugates. In
$G=\langle U,A\mid A^2=1\rangle$ only the $B$ returns remain.
Since killing $B$ gives $S_3$ as above, every passing stabilizer
lies in the kernel of $G\to S_3$. Thus $6\mid d$.

In the index-two subgroup with even $A$ parity take the free basis
$X=U,Y=AUA$. The two returns are $B=X^2Y^{-1}$ and
$ABA=Y^2X^{-1}$. The remaining index-three step is the kernel
of $X\mapsto1$, $Y\mapsto -1$ in $\mathbb Z/3$.
With representatives $1,X,X^2$, the $X$ arrows at $0,1,2$ have
based values $1,1,L$ and the $Y$ arrows have values $Z_0,Z_1,Z_2$.
These four non-tree values form a free basis. Here values are
ordinary based elements, with the last traversed value on the left.
The six return representatives are
$$
 L Z_1^{-1},\quad L Z_2^{-1},\quad Z_0^{-1},\quad
 Z_1 Z_2 L^{-1},\quad Z_2 Z_0,\quad Z_0 Z_1 .
$$
Set $a=Z_0^{-1}$, $d_0=Z_1Z_2L^{-1}$, $r=d_0^{-1}Z_1$,
$x=Z_2a^{-1}$ and $s=Z_1a^{-1}$. The free basis $a,r,x,s$
recovers $Z_1=sa$, $Z_2=xa$, $L=rZ_2$. Up to conjugacy the list
is $rxs^{-1},r,a,sar^{-1},x,s$. Set $y=s^{-1}r$ and replace
$a$ by its inverse. After cyclic shifts and inversion of returns
this gives
$$
                         a,x,s,\quad ya,yx,ys .
$$
These are precisely the pairwise comparisons on $K_{2,3}$ with
matchings $1,y^{-1}$ opposite $a,x,s$. It has no $K_4$ minor
(adding the edge on the two-vertex shore gives a 2-tree).
By the [comparison theorem](the-k4-minor-threshold-for-pairwise-schreier-comparisons.md),
$$
                       P_2(6m)\le A_{K_{2,3}}(m)\le C^m.
$$
Here $A_G(m)$ counts passing matching tables for the graph $G$.
The first inequality uses that every original passing subgroup
comes from this index-six kernel. Conversely such a table induces
a pass, since $A$ interchanges the two parity classes. Thus
$A_{K_{2,3}}(m)/6\le P_2(6m)$ as well. For example set $y^{-1}$
to a fixed full cycle and $a=x=s$ to any prefix of that cycle.
There are at least $\mathrm{Cat}_m/m$ classes. On each arm the two comparison lists, viewed as permutations
of the same shore, have a tree as their cycle incidence graph
(their relative product is full and the cycle counts sum to $m+1$).
Indeed the two moves $a,ya$ on the first arm have a common
potential after their pure returns by tree integration. This
determines the labels of $y=(ya)a^{-1}$ by the same potential.
Repeat with $x,s$. The three potentials agree after normalization
because $y$ is full. This proves the exponential lower estimate.

## All $A$ cycles of length three

Use $G=\langle U,A\mid A^3=1\rangle$. Write $f$ for the automorphism
of $Q_8$ cycling $i,j,k$ in order and let $a$ generate $C_3$ acting
by $f$. Map $G$ onto the group $Q_8\rtimes C_3$ of order 24 by
$$
                         A=a,\qquad U=i a .
$$
Indeed $U^3=-1$, $M=U^{-1}A=-k$ and $B=1$. Also $UA^{-1}=i$
and its conjugates generate $Q_8$. The image of every passing
stabilizer is trivial since all its generating returns project to
one. Thus $24\mid d$ for any pass in this sector. Use the regular
action of this quotient as the next block system. Each lifted $A$
cycle still has length three.

In fact the order-24 group is **exactly** the quotient by $B$.
Write $z=U^3=M^{-2}$, central, and set $I=M$, $J=UMU^{-1}$,
$K=U^2MU^{-2}$ locally. Their squares are $z^{-1}$. Since
$(MU)^3=1$ we have $IJK=z^{-1}$, hence $IJ=K$ and cyclically.
This gives $JI=z^{-1}K$ and $IK=z^{-1}J$. Associativity in
$I(KI)=(IK)I$ now gives $K=z^{-2}K$. Consequently every element
has form $z^b X U^c$ with $b=0,1$, $X\in\{1,I,J,K\}$ and
$c=0,1,2$. The surjection to the 24-element group proves equality.

In this action contract the $A$ cycles, which is valid because
their products are one by $A^3=1$. Equivalently, take two $A$
arrows per cycle into a spanning forest and eliminate the third
using the product. The resulting graph has vertices $v\in Q_8$,
representing the cycles $a^j v$. From $a^jv$ the $U$ arrow goes to
$a^{j+1}e v$ with $e=f^{-j-1}(i)$. Thus the directed edges are
$$
                         v\to e v,\qquad e=i,j,k .
$$
The underlying graph has exactly one edge between each two
nonantipodal distinct vertices. There are no other relations from
$G$ on these edges.

The 24 returns of $B$ are the triangles
$$
                         v,\quad e v,\quad f(e)v .               \tag{2}
$$
In fact read $A,U^{-1},A,U,U$ in traversal order. If the last
two forward steps start at $a^jv$, their multipliers are $e$
and $f^{-1}(e)$, with $f^{-1}(e)e=f(e)$. The reversed edge
is the one out of $a^{j-1}v$, with multiplier $f(e)$.
Each vertex has just three outgoing neighbours. All three unordered
pairs of them occur in (2) at that vertex. Thus (2) gives exactly the
triangles with a source, once each. The omitted triangles are directed
three-cycles.

Every four-clique contains exactly one omitted triangle. Multiply
on the right by the inverse of one vertex. This preserves arrows
and leaves $1,\pm i,\pm j,\pm k$ with one choice of each sign.
If all signs agree, $1$ is a source or sink opposite a directed
triangle. In the two mixed cases cycle $i,j,k$ to obtain either
$i,j,-k$ or $i,-j,-k$. The vertex $j$ in the first case is a
sink and $-j$ in the second a source, each opposite a directed
triangle.

In particular the **entire** $P_3(24m)$ inventory is given by
transitive $m$-sheet permutation assignments on these edges with
all 24 triangle returns, modulo changes of numbering at each
vertex and the action of the order-24 group. This follows by
applying the stabilizer argument to its normal kernel. Equivalently
fix the seven values on a tree to one and use simultaneous
conjugacy on the remaining 17, then take the orbits under changes
of the starting block. The following lower bound uses a subfamily.

### Keeping the nine comparisons

Require identity transport on the fibre for each of the 15
triangles in (2) avoiding $1$. Every omitted triangle avoiding
$1$ extends to a four-clique avoiding $1$, by choosing a vertex
of the unused antipodal pair. The other three triangles in that
clique have been killed. They imply the remaining triangle over
arbitrary groups by taking the three edges to the extra vertex
as a tree. Hence every triangle off $1$ has trivial product.
The vertex $-1$ is adjacent to every other vertex off $1$,
so taking its incident edges as a tree there kills all outside
edges.

Orient the remaining six edges out of $1$, inverting values where
necessary. Fix one of them as the last tree edge. The resulting
group is free on the other five edges. Each remaining return is
the comparison of two of these six values, one being the identity.
On the neighbours $i,j,k,-i,-j,-k$ the pairs are the two
triangles on the positive and negative triples, and
$$
                          -e\ \longleftrightarrow\ f^{-1}(e)
                              \quad(e=i,j,k).
$$
For the latter take $ev=1$ in (2). This is a triangular prism.
The six values are matchings after identifying the shores by
the fixed edge, so their ordinary simultaneous conjugacy classes
are exactly the independent two-shore classes. The prism is
connected, so every comparison table with transitive union gives
a transitive action on the fibre. Induction through
the 24 blocks loses at most 24 such classes.

Contract two of the three links between the triangles in the
prism to obtain a $K_4$ minor. The comparison theorem gives
$$
  A_{K_4}(m)\le A_{\rm prism}(m)\le 24P_3(24m).
$$
Let $I(d)$ count conjugacy classes of the degree-$5d$ passing
commutator actions arising from (1). Combining the two stages,
$$
  S_N\le A_{K_4}(12N)\le120 I(288N),\qquad
  I(d)\le960 S_{200d}.
$$
The first inequality uses the unrestricted inverse in the comparison
theorem, and the last one the direct commutator transfer. Thus
the order-five construction already has unrestricted strength
within its order-three fibre sector.

[Free word, block action and comparison checks](verify_imprimitive_prism_returns.py)
