# Erasing entire letter cycles in the five-return mother

Use the free mother $\Phi=F(x,y,t)$ and the five words in path order
$$
                  x,\ y,\ t,\ xy^{-1},\ xty^{-1}t^{-1}.
$$
On $n$ right cosets let the generators act by $Q,P,E$ respectively,
with function products rightmost first. Let $H$ be a point stabilizer
and $N$ the normal closure in $H$ of the based first returns of
the five words at every coset. Use the sector where both $P,Q$
and $P,E Q E^{-1}$ are transitive pairs. At a pass both are
[plane pairs](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group),
so require these two cycle equalities in advance. Put
$$
                    v=c(P)+c(Q),\qquad r=c(E).
$$
Give each $E$ cycle a letter. Let $W$ be the group with the
positive products on the $P,Q$ cycles as its relations.

**Criterion.** $H=N$ if and only if one can keep $v-1$ of the
$r$ letters, setting the others to one, and obtain the trivial
group. In particular at $r=v-1$ this is exactly the
[comparison without a full-cycle condition](dropping-the-full-cycle-by-splitting-the-action-over-two-blocks.md).
For $r>v-1$ there is a graph on $r-v+2$ vertices at every pass.
The possible deleted sets are precisely its spanning trees.
The entire unshortened group at a pass is free on the erased letters.

This gives the direct bound
$$
           \#\{\text{passing simultaneous classes}\}
                                  \le 96 S_{4n}                  \tag{1}
$$
by the [five-return count](five-returns-for-directed-walks-in-the-free-mother.md).
In particular the maximum number of $E$ at one fixed $P,Q$,
even allowing all $r$, is at most $96 n S_{4n}$. The common
centralizer acts freely on names. Conversely erasing the extra
letters costs at most an exponential factor in the inventory,
as proved below.

## The third pair of permutations

On two copies, denoted $+$ and $-$, use
$$
        J=P_+\oplus Q^{-1}_-,\quad
        A=\prod_i(+i\, -i),\qquad D=\prod_i(-i\, +E i).
$$
Write $u=J A,\ w=J D$, and $a=o(u,w)$ for the joint orbit count.
The cycle counts are
$$
     c(u)=c(w)=n+2-v,\qquad c(u^{-1}w)=2r .
$$
Indeed the first two square on the positive copy to $P Q^{-1}$
and $P E Q^{-1} E^{-1}$, and $A D$ acts by $E^{-1}$ on plus
and $E$ on minus. The pair inequality gives
$$
                      a\ge r-v+2.                               \tag{2}
$$

Make a graph on these $a$ orbits. Each $E$ cycle gives an oriented
edge from the orbit of $+i$ to that of $-i$ for a member $i$.
This is well defined by $A D$. The graph is connected since
$u,A$ generate $J,A$, already transitive by the fixed pair.
All $J$ steps of slots go between the same orbits as $A$ steps,
because $J A$ preserves the orbits. Thus the positive words on
$P$ and the inverse words on $Q$ are closed walks in this graph.
Every additive vertex potential yields edge differences satisfying
the rows. With $b$ the binary nullity of the $v$ by $r$ occurrence
matrix $M$, we have
$$
                            b\ge a-1.                            \tag{3}
$$

At $H=N$, the [directed walk presentation](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group)
has just two vertices since both pairs are connected. One of its
$v$ edges is pinned and the $r$ walk rows have incidence matrix
$M^\top$ up to deleting the pinned column and changing signs.
Thus $\operatorname{rank}_2 M=v-1$. The same rank holds if
setting any $r-v+1$ letters to one gives the trivial group,
since the remaining columns must be independent and all columns
have the signed sum dependency. In either situation
$b=r-v+1$, and (2),(3) force equality. So $u,w$ are plane on
every orbit and their orbit graph has $r-v+2$ vertices.

## Full group, including the extra generators

Suppose $\operatorname{rank}_2 M=v-1$. Use the
[four matchings](five-returns-for-directed-walks-in-the-free-mother.md#the-four-matchings)
$1,J^{-1},A,D$ with the original positive copy in that construction
called minus here. Those substitutions identify the based group
with $H/N$. After contracting the identity matching, invert the
second generator. The six families are the pure returns of $J,A,D$
and those of $u,w,u^{-1}w$, including their arrow labels. In
particular the latter three are exactly the composite equations
of the [square-root calculation](square-roots-and-one-return-in-the-free-mother.md#the-schreier-calculation).

On each orbit of $u,w$, set all their composite labels to one
by changing coordinates at the sites. This works because of
the plane equality obtained above. For clarity, the pure and
mixed walks for the two moves each traverse every move arrow
once between them in each direction. Normalize a spanning tree
of move arrows. The other arrows connect the walk lists since
a nonempty cut of walks supported on the first tree would have
even incidence at every site. The cycle equality makes this
second graph a tree, so successive leaf products force every
remaining label to one. The change of coordinates is unique
once an origin value in each orbit is given.

After that change let $z_s$ be the $J$ arrow label at site $s$.
The $A,D$ arrow labels at $s$ are $z_{A s}^{-1},z_{D s}^{-1}$.
Their pure returns give
$$
                      z_{A s}=z_{D s}=z_s^{-1}.
$$
Hence $z_{+i}$ is one letter per $E$ cycle and $z_{-i}$ is
its inverse. The pure $J$ words give exactly $W$ since the
negative copy traverses the $Q$ products backwards with inverse
letters. All these substitutions are reversible.

The residual coordinate changes are independent vertex changes
on the orbit graph, with the base vertex fixed. They act on its
edge labels by left and right multiplication at the endpoints.
For any spanning tree $T$ they uniquely normalize its edge
labels to one. Thus
$$
       H/N \cong W/\langle\!\langle T\rangle\!\rangle,\qquad
       W\cong (H/N)*F(T).                                         \tag{4}
$$
Indeed the tree labels before normalization can be prescribed
arbitrarily and recovered exactly by undoing the change along
the tree. This uses group words throughout.

Finally at this rank the kernel of $M$ consists exactly of the
additive vertex differences by dimension. An erased set of
$a-1$ edges leaves independent columns precisely when values
zero on the erased edges force a constant vertex potential.
Equivalently those edges form a spanning tree. This and (4)
prove the criterion, including necessity for every valid erasure.

## Recovering all erased letters

Keep a successful set of $v-1$ letters and take first returns
of $P,Q,E$ to their sites. No $P$ or $Q$ cycle disappears,
since the restricted matrix has rank $v-1$ and the only row
dependency uses every row. Both rotation pairs remain connected
by the same rank argument applied to each incidence graph. A
separate component would supply another dependency. The two
graphs are obtained simply by deleting the erased edges, since
their names are a union of $E$ cycles. Both remain plane, and
the positive group is exactly the one with the erasure imposed.
Hence the retained record is a balanced pass.

Fix a representative on the retained names. In the $P$ and
$Q$ cyclic lists record the number of erased slots in each gap,
at most exponentially many choices by compositions. Use the
same expanded lists in the two incidence graphs. The first graph
pairs outgoing $Q$ slots to incoming $P$ slots by identity, the
second by $E$. Both use rotations $Q^{-1}$ and $P$. The retained
pairings are known. In either graph choose a deterministic tree
of retained edges on all vertices. Join the cyclic lists along
that tree. Every remaining transposition splits a cycle by plane
equality, so the remaining pairing has at most $4^n$ choices.
The two recovered pairings give names and $E$ on the new sites
up to renaming. This proves the exponential cost of the whole
erasure, even for linearly many removed cycles.

## Noncrossing intervals

In the [interval test](noncrossing-intervals-on-one-path-of-the-mother.md)
use $P=B$, $Q=B H$, $E=J$ in its notation. The calculation there
puts all passes in the balanced sector. The pair $H,J$ recovers
the numerical order and origin, so (1) sharpens the bound to
$A_k\le 96 S_{4(2k+1)}$, with no coefficient count. The point
stabilizer in this statement is the one for $x=B H,\ y=B,\ t=J$.

[Checks of both matrices, tree erasures and the two full-group
readings](verify_five_return_erasure.py).
