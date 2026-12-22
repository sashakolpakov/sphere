# Two planar products for all prism layers

Use the [prism conditions](prism-windows-in-the-positive-mother.md) on
$b=2k\ge 4$ permutations $\sigma_0,\ldots,\sigma_{b-1}$ on $h$ names.
Products act rightmost first. The list generates transitively. Use cyclic
indices for $\sigma$, and write
$$
 \lambda_0=1,\quad \lambda_{i+1}=\lambda_i\sigma_i,\quad
 \phi=\lambda_b,\quad o_i=o(\sigma_i,\sigma_{i+1}).
$$
Here $c$ counts cycles, $o$ counts joint orbits and $|p|=h-c(p)$.
Assume all local equalities
$$
 c(\sigma_i)+c(\sigma_{i+1})+c(\sigma_i\sigma_{i+1})=h+2o_i .
$$
Set
$$
 E=\sum_i c(\sigma_i),\qquad O_\epsilon=\sum_{i\equiv\epsilon\bmod 2}o_i,
 \qquad O=O_0+O_1 .
$$

## The test and the conclusion

At level $i$ write $H_i(j)$ for the joint orbit of
$\sigma_i,\sigma_{i+1}$ containing $j$, with the level retained.
Use one edge per $\sigma_i$ cycle, directed from $H_{i-1}(j)$ to $H_i(j)$,
with label $D_{i,j}$ constant on the cycle. The graph is connected since
a name can traverse all levels and change within every indicated orbit.
There are two lists of words
$$
 \prod_{i=0}^{b-1}D_{i,j},\qquad
 \prod_{y\text{ along a cycle of }\phi^{-1}}
       \left(\prod_{i=0}^{b-1}D_{i,\lambda_i^{-1}y}\right).
 \tag{1}
$$
The group test sets all words and a spanning tree of edges to one and
requires the trivial group. Without pinning the tree it says that every
solution has the form $D_{i,j}=g_{H_{i-1}(j)}^{-1}g_{H_i(j)}$.

Form the two products of $k$ factors in increasing index order, with
$$
 U_i=\sigma_{2i}\sigma_{2i+1},\qquad
 V_i=\sigma_0(\sigma_{2i+1}\sigma_{2i+2})\sigma_0^{-1}.
$$
Both products equal $\phi$. Write $a,a'$ for their respective numbers of
joint orbits of the factors, $r$ for the joint orbit count of all $2k$
factors together. In an arbitrary field let $j_0$ be the dimension of
the functions on the names whose sums vanish on every cycle of every
$\sigma_i$.

If the group test holds, or just its additive version over the chosen
field, then
$$
 \begin{aligned}
 r&=j_0+1,\\
 c(\phi)&= E-2O_0-h+2a=E-2O_1-h+2a'. \tag{2}
 \end{aligned}
$$
In particular the two products are planar on each of their own joint
orbits, including when no pair of layers is transitive. Every function
in the definition of $j_0$ has the form $f(\sigma_0 x)-f(x)$ with $f$
constant on the joint orbits of all $U_i,V_i$. This extends the
[tree partition in matching layers](matching-layers-in-the-prism.md).

For the nonabelian test there is a direct reduction to four matchings
on $2bh$ names, and then to **four prism layers** in the matching and
full cycle case on
$$
            2d\ \text{names},\qquad
            d=2bh+4-E-2(a+a').                                  \tag{3}
$$
Both reductions cost at most exponential multiplicity in $bh$.
In particular, at fixed $b,h$ the simultaneous count of passes is
at most $48 C^{bh}S_{4bh}$ for an absolute $C$.

## Proof of the product equalities

For an ordered list $W$ with product $\phi$ and $u$ joint orbits,
$\sum |W_i|+|\phi|\ge 2(h-u)$. Indeed factor each permutation and
then $\phi^{-1}$ into shortest transposition lists. At least $h-u$
transpositions first join disconnected sets of sites, thus merging
cycles, and equally many splits are needed to finish at the identity.
The half excess is a nonnegative integer, additive on the joint orbits.
Write $g,g'$ for the two half excesses here. The local equalities give
$$
 \begin{aligned}
 c(\phi)
 &= E-2O_0-h+2a-2g\\
 &= E-2O_1-h+2a'-2g'\\
 &= E-O-h+a+a'-g-g'.
 \tag{4}
 \end{aligned}
$$

Put $C_i=\sigma_0\sigma_{2i}^{-1}$, so $C_0=C_k=1$ and
$V_i=C_iU_i C_{i+1}^{-1}$. Hence the joint group contains all $C_i$.
For any $f$ invariant under the joint group,
$$
 f(\sigma_{2i}x)=f(\sigma_{2i+1}^{-1}x)=f(\sigma_0 x).
$$
Indeed $\sigma_{2i}=C_i^{-1}\sigma_0$ and
$\sigma_{2i+1}^{-1}=U_i^{-1}C_i^{-1}\sigma_0$. The differences
$f(\sigma_0 x)-f(x)$ sum to zero on all layer cycles. They vanish
identically only for constants by transitivity, proving $j_0\ge r-1$.

On the $E$ edge labels, the first list has rank $h-j_0$ by transposition.
On its kernel, the second list has rank at most
$c(\phi)-a-a'+r$. To see this, each term in a second word may be read
using either $\lambda_i$ or $\lambda_{i+1}$ in (1), because its
letter is $\sigma_i$-constant. Use the even subscript in every term.
All $\lambda_{2i}$ are prefixes of the product of the $U_i$, hence
preserve each $U$ orbit. Summing the second words on such an orbit
recovers the first words summed over its names, giving zero.
Alternatively use the odd subscript throughout.
Each $\lambda_{2i+1}\sigma_0^{-1}$ is a prefix of the product of
the $V_i$. Thus the sum over a $V$ orbit recovers the first words
summed on its image under $\sigma_0^{-1}$. The dependencies just
obtained form the vertex rows of the bipartite graph on the two
orbit partitions with one edge per cycle of $\phi$. Its component
count is $r$, so these rows have rank $a+a'-r$ in any field.

The nullity of the two lists beyond the $O-1$ vertex differences is
therefore at least
$$
 E-(h-j_0)-(c(\phi)-a-a'+r)-(O-1)
              =j_0+1-r+g+g'.
$$
Both the first gap and the two half excesses are nonnegative. Vanishing
forces (2), the stated description of the common kernel and equality
on every joint orbit of each product.

## Direct four matchings from occurrences

Use the [bipartite walk construction](a-single-walk-group-in-the-three-layer-action.md#the-two-matchings)
on the graph of the $H_i$ with the two lists (1) as walks.
Its bipartition is the parity of the level. Read the edge labels upwards
in increasing level, inverting the variables on alternate levels if using
the left-to-right convention. There are two slots for each $(i,x)$.
Use $F_{i,x}$ for the first-list occurrence at name $x$ and $S_{i,x}$
for the second-list occurrence at current name $x$, i.e. at
$y=\lambda_i x$. Successors are
$$
 F_{i,x}\longmapsto F_{i+1,x},\qquad
 S_{i,x}\longmapsto S_{i+1,\sigma_i^{-1}x}.
$$
This includes the seam since $y$ then advances by $\phi^{-1}$.
Use the same rotation $t$ at both ends of each edge,
$$
       tF_{i,x}=S_{i,\sigma_i x},\qquad tS_{i,x}=F_{i,x}.
$$
Its cycles are exactly the indicated edges. At level $i$ the turn
$F_{i,x},F_{i+1,x}$ and the turn $S_{i,\sigma_i x},S_{i+1,x}$ join
the same pair of incident edge ends. They are adjacent in both
rotations and in opposite orders. Each pair therefore supplies one
digon, and retaining only its $F$ turn gives the incidence rotation
pair $\sigma_i,\sigma_{i+1}$ on the original names. More explicitly,
on a local orbit of size $l$ the face count after doubling is
$l+c(\sigma_i\sigma_{i+1})$ with the last count restricted to the
orbit. Connectivity and plane equality follow.

Let $p$ pair turns at even levels and $q$ at odd levels. The walk
construction now gives the four matchings $1,t^{-1},p,q$ on $2bh$
names. The group with all two-colour returns is exactly the group of
(1) with its spanning tree set to one. The two directions of a walk
impose equivalent words. This gives the asserted $4bh$ size by the
[four-colour transfer](a-single-walk-group-in-the-three-layer-action.md#the-mother-and-the-three-blocks).

Recovery uses bounded marks. Mark the $F$ slots, their level-zero
subset, and the remaining slots as $S$. Start the $h$ names at the
marked level-zero slots. Follow $p,q$ alternately on $F$ to recover
all levels of each name. Then $t^2F_{i,x}=F_{i,\sigma_i x}$ recovers
the list up to simultaneous naming. These marks cost at most
$3^{2bh}$ choices, including for unbounded $b$.

## Contracting to four layers

Here are the component counts on deleting one matching from
$1,t^{-1},p,q$. The three-colour systems with $1,t^{-1}$ have
$O_0,O_1$ components by the turns. The one with $1,p,q$ has
$h+c(\phi)$ components, one per walk, and is plane by the two
opposite traversals of each walk. The last system is measured by
$tp,tq$, equivalently $pt,qt$ by simultaneous conjugation.
In its graph all $F$ sites of even level and $S$ sites of odd level
form one invariant subset, and the remaining sites form the other.
From $S_{i,x}$ the two maps $pt,qt$ go to $F_{i-1,x}$ and
$F_{i+1,x}$ in some order. From $F_{i,x}$ they go to
$S_{i+1,x}$ and $S_{i-1,\sigma_{i-1}\sigma_i x}$. Consequently on
the even $F$ subset the component relation is generated on the
names by all $\sigma_{2i+1}\sigma_{2i+2}$, and on the odd $F$
subset by the $U_i$. This gives $a'+a$ components.

The last system is plane on each component. Indeed
$$
 \begin{aligned}
 c(pt)&=2bh+2O_0-E-bh=bh+2O_0-E,\\
 c(qt)&=bh+2O_1-E,\qquad c(pq)=2(h+c(\phi)).
 \end{aligned}
$$
The first two equalities use the local plane tests on $2bh$ sites
and $c(t)=E$, $c(p)=c(q)=bh$. Adding gives $2bh+2(a+a')$ by (2),
so the componentwise inequalities are all equalities.

Cancel only proper one-dipoles until every three-colour system is
connected. The [positive dipole bound](../positive-dipole-descendants.md#counting-additions-with-arbitrary-colours)
limits the number of original tables per terminal table to
$C^{bh}$. For clarity, if deleting colour $i$ disconnects a table,
take an $i$ edge joining two different components of the remaining
three colours. Delete its endpoints and splice the three other
matchings. In the system omitting $i$ this merges the two components.
Each remains connected after removing its selected vertex because
any two of its neighbours are linked by the rest of their alternating
two-colour cycle. Each other three-colour system retains its component
count. In fact, in a system containing $i$ and two other colours, the
two different alternating cycles of the other colours through the two
endpoints join into one, performing just the connection already supplied
by the deleted $i$ edge. No cycle of $i$ with one other colour is lost,
since the two endpoints belonged to different complementary components.
These updates preserve the plane equalities. The three-colour system
omitting $i$ loses three bicoloured cycles and each other system loses
one, exactly as required.

This also preserves the group test directly. After independent changes
of coordinates at vertices one can take all arrows of the three other
colours bare on every component, by the
[plane pair argument](a-single-walk-group-in-the-three-layer-action.md#elimination-on-two-rotation-pairs).
The remaining coordinate choices are one per component. Set the chosen
$i$ edge to one by identifying those two coordinate systems. Every
remaining $i$-arrow label and all products around mixed cycles now
agree with the smaller table, with exactly the remaining coordinate
freedom. Thus triviality transfers.

The number of cancellations is $O+h+c(\phi)+a+a'-4$.
Subtract from $2bh$ and use (4) with $g=g'=0$ to obtain (3).
The result is a contracted pass of the six returns on four matchings.
Taking one of the matchings as the identity gives its three permutations
up to simultaneous conjugacy. The
[central-part realization](matching-layers-in-the-prism.md#realization-with-one-central-part)
and [contracted dictionary](matching-layers-in-the-prism.md#relation-to-the-contracted-free-mother)
now yield the stated four-layer list on $2d$ names. The construction
there needs only a marked site of the central part for its inverse.
Thus neither the contraction nor this final realization requires a
factorial record of an order of moves or of the input layers.

[Checks of the two products, direct matchings, erasure and contraction](verify_prism_products.py).
