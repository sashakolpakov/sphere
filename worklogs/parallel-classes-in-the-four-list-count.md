# Registering parallel classes in the four-list count

Use the [four lists in the cubic mother](the-cubic-mother-at-six-tetrahedra-per-sheet.md#one-full-square-and-two-independent-prefixes).
On $m$ names with fixed full cycle $D$, take prefixes $R,T\le D$.
Count permutations $X$ for which the positive words of
$$
                  X,\quad RX,\quad TX,\quad RD^{-1}TX
$$
give full binary rank, as required for the trivial stabilizer quotient.
The test below depends only on the two prefixes.

Use two disjoint vertex sets, the cycles of $R$ and of $RD^{-1}$.
For a name $i$ put
$$
       d(i)=([i]_R,[i]_{RD^{-1}}),\qquad
       e(i)=([i]_R,[RD^{-1}Ti]_{RD^{-1}}).
$$
The $m$ pairs $d(i)$ are the edges of a tree. Let $t$ be the
number of **distinct** pairs among the $e(i)$ outside this tree.
For an absolute constant $K$ the count is at most
$$
                              K^m\max(0,t-1)! .                  \tag{1}
$$
In particular it is exponential for $t=O(m/\log(2m))$. We may
also use the smaller parameter from $(D^{-1},T^{-1},R^{-1})$
by [inverting and conjugating the four lists](the-forced-parity-of-the-two-bank-conjugator.md#two-first-returns-in-the-unrestricted-count).
The argument extends [the parallel class method](all-parallel-classes.md)
to disconnected pairs of lists. The number of joint orbits enters
both the rank calculation and the cost of matching components.

## Two permutations on each colour

Use the [two-bank comparison](the-two-banks-with-an-involutory-final-return.md)
and its [parity correspondence](the-forced-parity-of-the-two-bank-conjugator.md).
On $2m$ slots take the full cycle $P$ sending $a_i$ to $b_i$
and $b_i$ to $a_{D i}$. Set
$$
          F a_i=b_{R^{-1}i},\qquad E a_i=b_{D^{-1}Ti}
$$
with both $F,E$ perfect matchings. These are noncrossing on $P$.
Write $W=P^{-1}F$, so that $P^{-1}=WF$. The unknown $U$
preserves the colours and satisfies $UF=EU$, $Ua_i=a_{Xi}$.
On the $a$ slots $W$ acts by $R^{-1}$, and in the $b$ positions
numbered by $F a_i$ it acts by $RD^{-1}$. Thus the $W$ cycles
are precisely the displayed vertices, $F$ supplies the $d(i)$
and $E$ the $e(i)$. The $F$ graph is connected by $WF=P^{-1}$
and has $m+1$ vertices, proving the tree assertion.

Put $o=o(U,W)$, counting joint orbits on both colours together.
By the two-bank rank argument the pair $U,W$ is plane in the
difference convention on each orbit. Its equation (3) on the
$W$ cycles takes the following binary form. Denote by $\partial$
the incidence matrix of the simple bipartite graph $S$ on all
the $m+t$ distinct pairs, over the binary field. The $m$ columns
$$
                \partial_{d(i)}+\partial_{e(Xi)}                 \tag{2}
$$
have rank $m+1-o$. Indeed they are the transpose of the equations
on the $m+1$ potentials before pinning. The only solutions are
constants on the $o$ orbits.

## Which slots must stay together

Form a directed graph $L$ with one vertex per edge of $S$ and
an arrow $d(i)\to e(Xi)$ for each name. Call its number of weak
components $r$. Each tree-edge vertex has one outgoing arrow and
each of the other $t$ vertices is a sink. Every vertex is used.
Each component ends in a sink or a directed cycle, so $r=t+z$
with $z$ the number of directed cycles including loops.

Every such cycle gives a dependence of (2) on its own set of arrows,
by telescoping. These dependences are independent and the kernel
has dimension $o-1$. For $t>0$ the sum of **all** columns is
another independent dependence. The sum vanishes since $F$ and
$E$ both have degree the length of the $W$ cycle at every vertex.
A sink has an incoming arrow outside every directed cycle. Thus
$$
                     r+1-o\le\max(0,t-1).                      \tag{3}
$$

## Recovering the correspondence

Supply separately the two colours of $U,W$ on their joint
orbits, up to naming. This costs $O(m)$ bits in total for
the rooted plane pairs, using the
[two-tree count](two-factorial-tails-for-the-third-permutation.md#upper-bound).
The order in which the orbits are sent will be specified below.

On each $W$ cycle consider two copies of its slots, one for $F$
and one for $E$. We need the partition of these incidences by
their opposite $W$ vertex. This is available at exponential cost
on each colour separately. Here are details of the order argument.

Split each slot $i$ into consecutive slots $i_E,i_F$ in the
$W$ rotation. Pair the $F$ copies by $F$ and the $E$ copies by
$E$. This is a connected plane rotation. Indeed after just the
$F$ transpositions the product with the rotation is full, since
they form a spanning tree. Its first return on the $E$ copies
sends $i$ to $WF i=P^{-1}i$. The $E$ transpositions are
noncrossing in that cycle, hence all split. This gives the
plane equality.

Thus the classes of parallel incidences at each vertex form
a noncrossing partition, and the cyclic orders within one
class at its two ends are reverse to one another. For the
first assertion two interlaced classes would restrict to two
alternating pairs at a common vertex joined to two different
neighbours, violating the plane equality. Restricting to one
class gives the second assertion, since with two vertices every
return then has length two. Restriction preserves the equality
on each component by [edge deletion](all-parallel-classes.md#orders-visible-from-either-side).
All local partitions therefore cost $O(m)$ bits together.

In each anonymous orbit join incidences in each recorded class
and join $i_F$ to $(Ui)_E$. These are local operations in the
supplied permutations. The resulting components on each colour
are copies of the components of $L$, with the class vertices
expanded into their incidences. Indeed $UF=EU$ pairs the two
colours respecting the second kind of join and the classes
correspond to the same unordered pairs of opposite vertices.
Each component on one colour has a unique extension of a chosen
initial incidence image to a matched component on the other,
if any. Propagate by the second joins and by reversing the
cyclic order in the first joins.

There are $o$ anonymous orbits, with $r$ connections between them,
one per component of $L$. This graph is connected since the $F$
edges alone already connect the $W$ cycles. Use a spanning tree
as in the [four-list tree registration](deleting-a-list-from-a-four-term-permutation-tour.md#recovering-the-registration).
Send the orbits in rooted tree order, with the parent component
and the components off the tree marked in each orbit. The children
are visited in the order of the remaining components in that
orbit's code. The marks and sizes cost $O(m)$ bits. The unmatched
components on each side now number $r+1-o$ and can be paired at
a cost of $(r+1-o)!$. For each matched component, give the image
of one distinguished incidence. The product of the component sizes
is at most exponential.

The recovered pairing gives $F,E$ and hence $P=(WF)^{-1}$, whose
initial $a$ position costs at most $m$ choices. This restores all
names and $X$, proving (1) by (3). It also gives the sharper
factorial $(r+1-o)!$ when the component counts are specified.

## Both diagonal lengths can be linear

For $m=3h$ split $D$ into successive triples $a_j,b_j,c_j$,
now writing these for the original names. Take $R$ to swap
$a_j,b_j$ and $T$ to cycle $a_j,b_j,c_j$ in every triple.
These are prefixes. The cycles of $RD^{-1}$ are the singletons
$b_j$ and the one cycle on all $a_j,c_j$. For $i=a_j,b_j,c_j$
the pair $e(i)$ equals $d(b_j),d(a_j),d(c_j)$ respectively.
Thus $t=0$. Yet $R^{-1}T$ has length $h$ and $RD^{-1}T$ has
length $2h-1$, since it transposes each $a_j,b_j$ and sends
$c_j$ to $c_{j-1}$ with indices modulo $h$. The bound applies to every passing $X$ for these
prefixes. There is always at least the pass $X=1$.

[Checks of the local orders, component identifications and rank](verify_four_list_parallel.py)

## The same factorial counts the free letters before the last relations

There is an exact group test in the same data. Assume the two-bank
orbit and cycle equalities and the prescribed colour action, without
assuming full rank. Write $\Delta$ for the graph on the $o$ orbits
with its $r$ edges just constructed. Orient every edge of $S$ and
$\Delta$ from colour zero to colour one. Send a vertex of $S$ to
its orbit and an edge to its component in $L$. This is a graph map
$\phi:S\to\Delta$, since in each arrow of $L$ the corresponding
endpoints belong to the same orbits.

Take one generator per edge of $\Delta$ outside a spanning tree,
putting tree letters equal to one. Impose the images under $\phi$
of a free basis of closed walks of $S$ based at one vertex. This
gives precisely the four-list group. In particular the numbers
of generators and relations are
$$
                              r+1-o,\qquad t .
$$
Thus the factorial parameter in the reconstruction is exactly the
number of generators in this presentation. One can use the $t$
walks given by the edges outside the tree $d(i)$. Alternatively
one can use all but one of the $t+1$ rotation circuits of $S$,
at total length at most $2(m+t)$ before any cancellations.

To prove this use (3) of the two-bank comparison. Invert the
potential at each vertex of $S$, writing $g_v=z_v^{-1}$. On an
edge $v\to w$ take $g_v g_w^{-1}$, reading products in traversal
order. The equations say exactly that these edge labels are
constant on each component of $L$. Conversely the labels integrate
to such potentials if and only if the indicated closed walks have
product one. Indeed set one potential to one, solve along a tree
in $S$, and check each other edge by its tree walk. The rotation
circuits suffice as well. The rotation of $S$ is plane by
restriction of the doubled rotation above. Normalize the edge
labels on a spanning tree of $S$ by independent changes at the
vertices for this check. The complementary edges form a tree on
the rotation circuits, since contracting the spanning tree leaves
one rotation and the count is exact. Remove leaves towards the
one omitted circuit to show every normalized label is one.

Finally, the change $g_v\mapsto h_{\phi(v)} g_v$ preserves the
equations and acts on the edge labels by the changes of basis at
vertices of $\Delta$. Fix the potential at one root in $S$ and
hold its orbit change at one. The remaining changes uniquely
normalize either one potential per remaining orbit or one label
per edge of a spanning tree of $\Delta$, by solving outwards from
the root. These are reversible word substitutions. They identify
the originally pinned group with the walk presentation. In
particular $r=o-1$ gives triviality immediately, and $r=o$ gives
a cyclic group determined by the gcd of the signed counts of
the one surviving edge.
