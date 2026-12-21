# Tight jumps for square systems with two independent orders

Use the two plane banks of
[the tight-chain calculation](tight-chains-for-square-systems-with-two-independent-orders.md).
There are $v$ vertices of degrees $d_x$ and $n=4(v-1)$ slots.
Each square is one alternating circuit of four slots, two edges
from each matching. Assume binary independence of the square rows,
one row per square given by summing its four vertex indicators.
As before a subset $F$ is tight when
$$
                    r_A(F)+r_B(F)-r_G(F)=|F|,
$$
where the ranks count component joins in bank A, bank B and their
union. Take a maximal chain of tight subsets from empty to full.
Call its successive differences jumps and write $l_j$ for their sizes.

The input up to renaming has a description of length
$$
            O\left(\sum_x d_x\log(2d_x)+\sum_j l_j\log(2l_j)\right).
                                                                    \tag{1}
$$
The jump sizes need not be prescribed. In particular the bound
is exponential at bounded degree if the second sum is linear.
We show how to use arbitrary jumps in the layers. A useful point
is that the locations of a jump inside a previously assembled
component can be found together, although the two old bank graphs
there need not be connected separately.

## The slots of a jump

Let $J$ be a jump of size $l$ after an old prefix $F$. Use the
bank blocks and joint components at $F$. Write $d_A,d_B,q$ for
the increases in the three ranks when adding $J$, so
$$
                            d_A+d_B=q+l.
$$
On either bank make the quotient graph whose vertices are old
bank blocks and whose edges are the edges of $J$ on that bank.
Link two incident slots at a block whenever their edges follow
one another on a simple cycle in this graph. Include both a
loop linking its two slots and cycles of length two from parallel
edges. Take the components of all these links from the two banks
on the $4l$ slots. Call them groups.

**Grouping assertion.** There is one group at each touched old
joint component. Thus the number of groups is $q+1$.

For a proof use binary functions on the vertices. Let $U_A,U_B,U_G$
be the functions constant on the old A blocks, B blocks and joint
components respectively, and use primes for the same spaces after
the jump. In particular $U_G=U_A\cap U_B$. Write $C_J$ for
evaluation of the $l$ square rows. On
$$
             U_A/U_A'\ \oplus\ U_B/U_B'
$$
consider the map $(a,b)\mapsto C_J(a+b)$. This is well defined,
and it is surjective. Indeed the common annihilator of $U_A,U_B$
is the intersection of the two old edge spans, precisely the
old square span by tightness. No nonzero combination of the new
rows is there by independence. Hence the kernel has dimension
$d_A+d_B-l=q$. It already contains the diagonal copy of
$U_G/U_G'$, of that same dimension.

Now let $f$ be the indicator of any one group on the slots.
In bank A the sums $f_i+f_{si}$ across the edges have zero
sum on every quotient cycle, by the links at the successive
vertices. They are differences of a function $a\in U_A$, by
integration on a spanning forest. Similarly $f_i+f_{Xi}$ come
from some $b\in U_B$. Counting the four slots of each square
gives $C_J a=C_J b$. By the kernel calculation both edge
systems therefore come from a common $c\in U_G$. It follows
that on the $4l$ slots
$$
                       f_i=c_{\mathrm{joint}(i)}
                                  +z_{\mathrm{square}(i)}.       \tag{2}
$$
Indeed after subtracting $c$ both edge differences vanish.

Make a bipartite graph on the groups and the squares, joining a
square to every group where it has slots. Take its connected
components $L$. Each group lies within a single old joint
component by definition. Two different groups at the same old
joint component cannot belong to the same $L$. More fully, in
each $L$ the quantity $f_i+c_{\mathrm{joint}(i)}$ is constant
on each group and each square, hence constant throughout $L$.
So every group indicator is a sum of a function of the old
joint component and one of $L$. In the bipartite multigraph on
old joint components and parts $L$, with one edge per group,
every edge indicator is consequently a cut. This graph is a
forest, proving the distinctness just claimed.

The increase $q$ in joint rank is thus additive over the parts
$L$, each part joining all the components it meets. The bank
rank increases are additive too, since every simple quotient
cycle stays within one $L$ by construction. For any part the sum
of the two bank increases minus its joint increase is at least
its number of squares, by the rank inequality applied above $F$.
Equality for $J$ forces equality for each part, so there is only
one part by maximality of the tight chain. This proves the
grouping assertion.

## The virtual splits of one bank

At an old bank block, the classes of incident slots under the
links on that bank alone have a direct description. A loop is
a class of two slots. For the other edges take one class for
each component met after deleting the block vertex from the
quotient graph. Thus these are the incident sets of the usual
blocks of the quotient graph in the sense of biconnectivity.
We count each bridge and loop separately as a one-edge block,
and allow a block of two vertices with parallel edges.
Equivalently the edge sets of these blocks are generated by
putting the edges of each simple cycle together. We call these
edge sets pieces to distinguish them from the old bank blocks.

Each local class lies on one current contour, meaning a cycle
of the vertex rotation multiplied by the old partial matching.
In fact any two slots in the class are joined by a path through
other old blocks, or by a loop. Keeping only that path and the
old matching, the path joins distinct blocks until its last
edge. This last edge must split by the plane equality. So the
two contacts were on the same contour. Two different classes
on one contour cannot interleave. The corresponding two paths
away from the old block may be chosen disjoint in the quotient,
by the description after vertex deletion. Closing the first
path would separate the contacts of the other and make its
last edge merge, a contradiction.

Multiply each contour on the right by the **reverse** cyclic order
of each local class on it. Write $V$ for these permutations on
the bank, ignoring singleton classes. They are successive splits
by the noncrossing property. For a piece of $m$ edges at $b$
old blocks the number of these virtual splits is $2m-b$.

Let $M$ be the actual matching of this bank in the jump. After
the splits the correction is $V^{-1}M$. On each piece its cycles
are the face circuits for that piece with the indicated local
orders, since $V^{-1}$ advances in those orders. This map is plane.
Indeed keep only that piece and the old edges. At each of its
$b$ old blocks there is just one touched contour, and first
return to the new slots gives exactly $V^{-1}M$ on the piece.
The cycle increase on the full bank is $m-2(b-1)$, so the face
count is $m-b+2$.

Each face circuit visits any one old block at most once.
This is immediate for a bridge or loop. For a larger piece,
deleting any vertex leaves a connected graph. Deleting a vertex
of degree $k$ and its incident edges reduces the face count by
$k-1$ by plane equality. If two of the $k$ visits were to the
same face, there would be at most $k-1$ incident faces and the
decrease would be at most $k-2$. Here an isolated surviving
vertex counts with one face. This proves the claim.

## Making layers

For each bank mark a merge forest in the original order, choosing
a spanning forest of the quotient at each jump. At every local
class take consecutive pairs along its contour in order, omitting
the last-to-first pair. The resulting paths through the classes
generate exactly the same groups on the slots as all the links.
For each pair put the jumps of the earlier bank forest path
between its endpoints before the present jump. As in the tight
chain, take layers by one plus the maximum layer of such
predecessors.

Under this reordering the marked edges still form a forest.
Every simple cycle of a jump quotient retains its contacts at
every old block by the path requirements. In particular, each
nonforest edge still closes its fundamental cycle of marked
edges within its jump, after contracting earlier layers.
The cycle spaces of a layer quotient are exactly the direct
sums of the prescribed cycle spaces of its jumps. Indeed all
of these cycles persist and all marked edges remain a forest.
Thus the simple cycles, the pieces and their sets of incident
slots are preserved. For example a prescribed simple cycle is
a minimal nonzero support in the cycle space. Its paired contacts
remain together and no extra contacts can be identified on it
without destroying minimality. Local classes from different
pieces can lie at the same block, but remain distinct classes.

For joint components mark a tree joining the $q+1$ groups of
each jump by actual edges. These trees together form a forest
in the original order. In layer order all slots within each
group are already connected by earlier edges at the start of
their layer. As in the tight-chain proof the joint components
are exactly the components of the preceding marked joint forest.
In particular the incidence graph of the layer's input components
and joining jumps, incident once per group, is a forest. This
also proves that each group occupies a distinct input of its
jump.

## Reading the splits with a linear number of marks

In the actual layer use the current contour orders for the paths
within each local class, even if the order has changed. A group
is active if one of its local classes contains two sites in
different bank blocks before the preceding layer, on the bank
of that class. At layer one call every nonsingleton group active.
Every jump above layer one has an active group, by its predecessor
of maximum layer. In an active class some consecutive pair on its
current path still changes the previous block. Thus both closed
arcs of that chord contain a mark from the preceding layer, since
only the outgoing arrows at sites used in that layer have changed.
In the first layer mark every site.

To have disjoint pairs, double the sites in their cyclic order
temporarily. A class with slots $x_1,\ldots,x_k$ in order uses
chords joining the second copy of $x_i$ to the first copy of
$x_{i+1}$ for $1\le i<k$. These chords are disjoint and
noncrossing. Mark both copies of marked sites. On suppressing
the second copies by first return, the product of the chords
does exactly the virtual split on this class. From a first copy
the next first copy reached is the original successor of the
previous member of the class, with a wrap at the first member.
Every resulting cycle meets a first copy, since a path visiting
second copies without a first copy must increase the index at
each step in one class.

Use the marked split code as in the
[tight layers](tight-chains-for-square-systems-with-two-independent-orders.md).
Begin each active group with one of the indicated marked chords.
Give every passive group one paid anchor as there. Then at each
round mark both copies of the newly reached slots and read all
unread incident chords in both banks. A marked endpoint suffices
for the two-arc condition. Only a constant number of marks and
flags per slot is needed, since each slot is reached once, besides
the initial and preceding-layer marks. There are at most linearly
many nonempty rounds in total. This reads the groups by their
chords. As before one can work separately within each input
component.

## The potential cost for a large jump

Use the sum of logarithms of cycle lengths on each bank.
The virtual splitting costs its potential change plus linear
mark and chord terms. Doubling temporarily gives the same
estimate. At the start of splitting a doubled cycle has twice
its length. At the end, after projecting to first copies, the
sum of absolute deviations of the doubled lengths from twice
the projected lengths is $O(1)$ per chord. Indeed outside the
ends of chords both copies of a site remain in the same cycle.
For positive lengths the logarithmic error is at most a constant
times that absolute deviation. The change in cycle count is
at most the number of chords, giving the same error bound for
the factors of two.

After all virtual splits in a layer, process $V^{-1}M$ piece by
piece. These operations consist entirely of merges. In fact the
length of the correction permutation for one piece is
$2m-(m-b+2)=m+b-2$. If every step merges, the net cycle change
is $m-2(b-1)$, and these net changes add to exactly the change
required by plane equality. Thus no split is possible in any
reduced correction.

For a piece meeting $b\ge2$ old blocks, take their current
coarse components, joining coarse components as each earlier
piece is corrected. These $b$ components are distinct since a
path through other pieces between two vertices of this piece
would contradict the cycle decomposition. Let $s$ be the
second-largest of their sizes in slots. A face circuit in the
correction visits each component at most once, and all cycles
before starting this piece are contained in individual components.
Consequently the loss of potential at that face is at most the
number of its contacts times $\log(2s)$. To see this, the
face merges the cycles at all its contacts into one. The contact cycles of different faces are disjoint before
this piece, as follows by induction. Immediately after the virtual
splits every local class has all its contacts in different cycles,
since its own split separates them and the others can only split
further. This persists for the unprocessed pieces. Indeed the
present piece meets each current coarse component at one of its
old blocks, using one local class there. Thus its contacts are
all in distinct cycles by the induction hypothesis. The different
faces then merge disjoint sets of cycles, and each face meets any
coarse component at most once. No two different cycles in the same
coarse component have been identified, proving the induction.
For each face at most one contact cycle can be larger than $s$,
and the largest logarithm is absorbed by the final logarithm.
A loop has no correction at all.

The total loss for this piece is bounded by
$$
              2m\log(2s)=O\big(m\log(2m)+\sqrt{s}\big).
$$
For $m\ge s^{1/4}$ this follows from $\log s\le4\log m$,
and otherwise from $s^{1/4}\log(2s)=O(\sqrt{s})$.
The first terms sum within (1), since each piece belongs to
one jump. To sum the second terms charge the $s$ sites of the
second-largest component equally. Their new component is at least
twice as large. Thus every site pays a bounded geometric sum
and the total is $O(n)$. The final cycle potential is linear,
which completes the split-cost estimate.

## Joining the groups

Apply the rooted incidence-tree code of the tight-chain calculation.
A jump on $l$ squares now has at most $4l$ groups. At each slot
give the size $l$, its position among the $4l$ slots and the
least position of its group, costing $O(\log(2l))$ bits. Use four
successive positions per square with a fixed convention for the two
matchings. These are positions local to the jump and do not identify
its other slots. Within any decoded group one can now read whether
the jump is entirely internal to that input and order the other
groups by their least positions when attaching them. The incidence
tree supplies the number of children. Matching these position
lists specifies all actual edges.

Root each output at its largest input by total slots. The sum of
$\log(2+s)$ over child inputs of size $s$ is still linear by
doubling. A passive parent group in a layer $t>1$ has an active
child input on the same jump of size at least $4(t-1)$ by the
predecessor chain. Thus the absolute layer mark and the times of
last activity are paid in the same way. In layer one mark the
needed passive anchors at constant cost. There are only linearly
many group incidences in all the layers. All other decoding and
ordering choices are as for tight chains. This proves (1).

[Checks](verify_mixed_jumps.py) compare the contact classes, ordering of layers and corrections of the virtual splits.
