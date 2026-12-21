# Connected stars for large return kernels

A return matrix can use simultaneous pivots even when every active
row has three different labels and there are no parallel links.
The query now searches a **whole small component**. Branching inside
it is allowed. The number of vertices within a given distance in a
large component plays no role.

We use the [parallel turn model](parallel-turns-and-one-cycle-in-the-twisted-square.md)
with bounded degree. Fixed links pair the ports of $n$ sites. A
registration matches the sites in pairs, with a bijection between
the ports of each pair. Put the sites into owners with the fixed
links internal to owners. Assume the owners together can be described
locally in $O(n)$ bits, as for bounded-size owners or components with
plane rotations. Use $c$ owners, and let $o$ count components of
their graph $Q$ with one edge for each registration. We count up to
renaming, with a bounded number of optional marks per site and port.

Orient the alternating circuits and choose one end of each
registration as its source. Work over any field. The signed return
matrix $M$ has one row per registration and one column per circuit.
Each crossing from the source contributes $+1$, and each crossing
to the source contributes $-1$. In particular an assignment of
coefficients to circuits defines a flow on the fixed links, in
their circuit orientations. The net inflow on the source site of
row $i$ is the $i$th matrix entry of the resulting column vector,
and the net inflow on the opposite site is its negative. In binary
the signs may be ignored.

## A test on the rows

Designate $p$ rows as seeds. Divide all other rows into ordered
nonempty batches $B$. For each batch choose a nonempty set $U_B$
of original circuits. Let $w_B$ be the number of original fixed
links on those circuits. For each $i\in B$ require an assignment
$x^i$ supported on $U_B$ for which
$$
           (Mx^i)_j=[i=j]\qquad (j\in B).
$$
There is no condition on later rows or seeds. For each nonseed
site give one fixed partition of its ports into stars, allowing
isolated ports. The partition has to work for **all** later batches.
For every site of an earlier nonseed row and every star there require

1. all its ports belong to $U_B$, or none do, and
2. the net inflow on its ports from $x^i$ is zero.

The two ends of an earlier registration can have different
partitions. This is a test with the whole action known. Neither
the field, the assignment vectors, the sets of circuits nor the
batch names will be sent.

**Bound.** Put
$$
               L=\sum_B |B|\log(2+w_B).
$$
For specified upper bounds on $L$ and $p-c+o$ the number of
registrations is at most
$$
                    \exp(O(n+L))\,(p-c+o)! .                    \tag{1}
$$
In particular $p\ge c-o$. No minor exclusion is imposed on the
fixed graph. In the original flag action one can seed a spanning
tree of the packet graph. Then $p=c-1$ and any $L=O(n)$ test
would give an exponential count. Finding such tests in general
remains a separate question.

## Coding a batch without listing its members

Let $m$ be the largest power of two at most $w_B$. At this scale
join each batch to every earlier batch of the same scale with
some site port belonging to $U_B$. There are fewer than $4m$
such earlier batches, since each of the $w_B$ links has two ports.
Colour batches greedily in their given order with at most $4m+1$
colours. Call this the routing colour. Give each site the scale,
routing colour, default star partition, and the subset of its
ports on the circuits of its **own** batch. Also mark the sources
and the candidate destination sites, the seeds and the bounded
port correspondence at each source.

In the query at one scale and routing colour keep all fixed links.
An installed registration pairs the corresponding ports across
the sites. On every missing site normally connect the ports of
each default star together, separately for each star. On **all**
missing sites with this scale and routing colour replace that rule
by joining together the marked subset of ports, with each remaining
port separate. A star can be viewed as just an equivalence on its
ports. It introduces no links of positive weight.

At a missing source of this tag, inspect the component at its
marked subset only when it contains at most $2m$ fixed links.
Every missing destination of the tag with its marked subset
in that component is a candidate. Each site has a nonempty marked
subset by the unit-vector condition on its own row.

After arbitrary correct installations take the last batch $B$
having any missing row $i$. Use its tag. The links in $U_B$ have
no connections to outside links.

* Every installed registration preserves circuit membership.
* Every earlier missing site with a port there uses its default
  stars by the routing colour. The first star condition applies.
* Each missing site of $B$ uses exactly its ports in $U_B$ as
  one star. There are no later missing sites.

Use the flow of $x^i$ on these links, including zero coefficients.
Every installed pairing is balanced. Every earlier default star is
balanced by the second condition. Every special star of a missing
row of $B$ is balanced except for the source and destination of $i$,
whose imbalances are $1,-1$. In each connected component the sum of
all imbalances is zero. Therefore both exceptional stars belong to
one component. Its size is at most $w_B<2m$. This proves progress
for **each** still missing row of the last batch, including after
installations from within that batch.

## Changing a giant component

Use [conflict colours](linear-decoder-for-cubic-parity-pruning.md#resolving-false-destinations-in-linear-space)
as follows. In an ideal run choose the first source seeing its
true destination. For a fixed scale draw a conflict edge between
two distinct rows if one ever sees the other's destination during
this run. This graph has $O(nm^3)$ edges. Indeed fix a routing
colour at the scale. At the start each source sees $O(m)$
destinations. Installing one row changes the connections at a
bounded number of ports. At most a bounded number of components
before and after installation can be affected. Each inspected
affected component contains at most $4m$ ports. Thus the update
can add $O(m^2)$ edges for that routing colour, even if cutting
one giant component produced several small ones, or several
small ones became part of a giant. There are $O(n)$ updates and
$O(m)$ routing colours. The argument also counts installations
of rows at other scales.

Give the two ends of a row the same proper conflict colour.
The receiver chooses the first source with a candidate of that
colour. Along the ideal run only the true destination can qualify,
so the receiver follows it exactly.

Write $v_m$ for the number of nonseed rows at scale $m$. Greedy
colouring with colours numbered from one and self-delimiting
integers costs at most
$$
           O\left(v_m\log(2+nm^3/v_m)\right)
$$
bits by concavity, including the scale and routing colours. Sum
only over nonempty scales. This is $O(n+L)$ in total. To see
this directly, use $v\log(n/v)\le v\log m+O(n/m)$, from the
bounded maximum of $t\log(1/t)$ for $t>0$, and sum over powers
of two.

A query sees only sites connected through already installed
registrations and fixed links or stars. Thus the seed edges
already have the component partition of $Q$. The
[seed forest](the-seed-forest-on-disconnected-return-graphs.md)
now gives the asserted factorial. Explicitly root a spanning
forest of the seeds and send the owner records in preorder,
with children ordered by their marked endpoints and with parent
endpoints marked. This numbers the sites before choosing the
ideal run. The remaining $p-c+o$ source and destination seed
sites require just one permutation. This proves (1).

## A sufficient calculation with coefficient spaces

Start with separate histories for the original circuits, each
carrying the coefficient space on its circuit. More generally
use disjoint histories, each carrying a linear subspace on its
own circuits. A history mass is the number of its original
fixed links. Seeds are ignored in this calculation.

At a batch of $b$ rows take all histories meeting those rows.
Restrict the row matrix to the direct sum of their spaces.
Choose a subcollection of these histories on which it has
rank $b$. Their union is $U_B$. On all the touched histories
take the kernel of the batch matrix and combine them into one
new history carrying that kernel. Its dimension is unrestricted.
One may also partition the touched histories into several groups,
without dividing any one old history. On each group keep a
subspace annihilated by the batch rows, supported only there.
A group carrying zero space can be retired.

For the default stars at the sites of the batch group ports
according to **output** groups of histories. Ports of previously
retired histories may stay separate. Later witnesses use entire
output groups or none of them because old histories are never
split. Every later vector restricts on each group to a vector
annihilating the earlier batch. Thus both star conditions hold.
Surjectivity on the chosen inputs gives the current unit vectors.
This proves the test. In particular a later step may sum several
different circuit coordinates in a single history.

Here is a linear-cost sufficient rule for batches of bounded size.
At each step partition the histories as above, retaining only
those output groups with nonzero space. Use the test if the rows
have full rank even on omitting **one largest input in each
retained group**. Include all remaining touched inputs of
positive space in $U_B$. There are only boundedly many such
inputs by the degree and batch bounds. For a retirement the
entire history mass can be charged once. For each other included
input the new parent has at least twice its mass. Hence at each
dyadic mass scale $m$ the included inputs are disjoint and
there are $O(n/m)$ of them. The batch cost is bounded by a
constant times the sum of $\log(2+\text{mass})$ over its included
inputs, giving $L=O(n)$.

In particular suppose each step meets $b$ or $b+1$ independent
one-dimensional input spaces and has rank $b$. With $b$ inputs
retire them all. With $b+1$ the kernel is one-dimensional.
Retire the histories on its zero coordinates and merge the
others with the indicated scalar coefficients. Deleting any
one column with a nonzero kernel coordinate preserves rank,
so omit a largest such history from the query. This works
with arbitrary field coefficients without encoding any of them.
The [binary colour moves](colour-mergers-before-counting-full-flag-packets.md)
use some of the one-row cases.

## A repeated ternary example

Start with $z_0$ and use three fresh columns $a_j,b_j,z_j$ in
batch $j=1,\ldots,s$. Use the three positive rows
$$
 z_{j-1}+a_j+b_j,\qquad z_{j-1}+b_j+z_j,\qquad
 z_{j-1}+z_j+a_j .
$$
End with the row $3z_s$. This is a registration system. At a row
make two sites carrying its three slots. For each column cycle
its occurrences in any order, connecting the destination port
at each occurrence to the source port at the next. Register
each row's sites by the indicated slots. The signs are all
positive, including the three occurrences on the final row.

Over $\mathbb F_5$ the three fresh columns have determinant
$\pm2$ on their batch. The kernel on the four histories has
the three fresh coefficients equal to $-z_{j-1}/2$. Each batch
therefore leaves one history. The last row kills it. The initial
matrix has full rank. The first $s$ queries use only the three
fresh circuits at each step despite the growing previous history.
Their masses are bounded since each column occurs at most five
times. The last query uses a history of mass $O(s)$.

One variant replaces every occurrence of the old input
$z_{j-1}$ and the final $3z_s$ by the use of $z_0$ and $3z_0$
respectively. Then $z_0$ has $3s+3$ slots, always omitted in the
first $s$ batches. The same signed calculation holds. In this
variant the binary nullity is $s$ since $z_0=0$ and the three fresh
variables in each batch share one unrestricted bit.

[Checks of the batch witnesses and dynamic query components](verify_connected_stars.py)
