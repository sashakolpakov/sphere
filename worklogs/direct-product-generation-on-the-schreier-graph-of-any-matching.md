# Direct product generation on the Schreier graph of any matching

Let $U=(0,\ldots,2r-1)$ and take **any** fixed-point-free
involution $\lambda$ on these positions. This is a rooted action
of $C_\infty*C_2$. Put $P=U\lambda$, with permutations acting
rightmost first. Collapse the $P$ circuits of the Schreier graph
in the generators $P,\lambda$. The resulting graph $\Gamma$
has a vertex $[i]$ per $P$ circuit and a dart $i$ from $[i]$ to
$[Ui]=[\lambda i]$ with reverse dart $\lambda i$. In particular
$U$ reads a walk through every dart, so $\Gamma$ is connected.
Set
$$
                c=c(P),\qquad 2g=r+1-c .
$$
This is the free rank of the based graph group. It is even by
the sign of $P$. The single-vertex case is the
[one-cycle criterion](two-free-factors-on-a-matching-in-the-six-return-mother.md).

Give dart $i$ two words $v_i,w_i$ in separate copies of $F_g$,
inverting both on the reverse dart. The only tests are
$$
  \prod_{i=0}^{2r-1}(v_i,w_i)=(1,1),\qquad
  \operatorname{im}\big(\pi_1(\Gamma,[0])\longrightarrow
                       F_g\times F_g\big)=F_g\times F_g.         \tag{1}
$$
The arrow is multiplication of labels in traversal order.
To use the second test, choose a spanning tree and read the
$2g$ based loops from the remaining edges. Their paired values
must generate the product. The length of these based readings
is **not charged**.

Let $D(r,L)$ count the matchings admitting (1) at total length
at most $L$, charging $|v_i|+|w_i|$ **once per edge**. Then
for an absolute $C$ and $n=N+1$,
$$
 \begin{aligned}
          D(r,L)&\le C^{r+L}\sum_{j=2r}^{2r+L} S_{4j},\\
             S_N&\le C^N D(3n-1,7n).
 \end{aligned}                                                   \tag{2}
$$
Thus superexponential growth for the unrestricted problem is
equivalent to unbounded $\log(1+D(r,3r))/r$. In the converse
the words can even have uniformly bounded lengths as described
below. The labels serve as witnesses. No labelling of the
matching is counted.

## The group of the two matchings of slots

Use two systems of slots, one per coordinate. In either system
put the slots of a word in order at dart $i$, with the same slots
in reverse order at $\lambda i$. Let $I$ exchange the two uses
of every slot. On the full expanded order take a noncrossing
matching $J$. For (1) take the pairs of any free cancellation,
so both $I,J$ pair inverse letters. We also treat arbitrary
such matchings without preassigned letters. Empty lists of
slots are allowed.

Use generators $Y_i$ with $Y_{\lambda i}=Y_i^{-1}$. Impose the
products in $P$ order around every $P$ circuit. In each of the
two slot systems take one word per alternating component of
$I,J$. Traverse by $I$ first, then $J$, repeatedly until back
at the start. At each $I$ step use $Y_i$ from the starting dart
of the step. Impose this product once. Call the resulting group $G$.

This is a [signed walk system](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
in the free mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$.
It has one graph vertex and a loop per pair of darts.
At end $i$ take the rotation
$$
     (\text{start marker},\ v\text{ slots in order},
        \text{end marker},\ w\text{ slots in reverse order}).
$$
Match start to end across $\lambda$ and match the slots by $I$.
The rotations at the ends are opposite. The turns join the end
marker of $i$ to the start marker of $Ui$, and join the slots
by their respective $J$. This gives precisely the walks above.
The turn graph is connected by the polygon in order $U$. Each
slot matching splits one of the two polygon circuits successively
by noncrossing. Hence the rotation has the plane cycle count.
With $d_1,d_2$ slots counted once per edge in the two systems,
the $P$ walks use both markers of each edge, once in each
orientation. The total walk length is $j=2r+d_1+d_2$.
If $G=1$, the signed
walk transfer gives size $4j$ and at most 48 readings. In a
reading, mark the polygon turns and choose its direction and
origin. This uses at most $2^{O(j)}$ choices. The polygon gives
the numerical order, and the loop ends recover $\lambda$.

## The free group in one slot system

In the next two sections use just one of the systems, with $d$
slots, so $2d$ uses. At each dart take all its corners, including
the initial and final gaps. Identify the final gap at $i$ with
the initial one at $Ui$. Identify the corners before and after
each use with those after and before its $J$ mate, respectively.
There are $d+1$ resulting gap classes by noncrossing, removing
adjacent pairs successively. For $d=0$ there is just one.

Form a graph $T$ on these gap classes. At every corner of a dart
$i$ put an edge to the corresponding reversed corner of
$\lambda i$, counting the edge once. We have $d+r$ edges.
Let $b$ be the number of components of $T$.

Form a graph $L_*$ with vertices the components of $T$.
Each alternating component gives one edge. Indeed each slot use
runs from the component before it to the component after it,
and both involutions reverse this pair of components. Two-colour
the alternating component and read the corresponding edge in
opposite directions on its two colours. Let $h$ count these edges.
The graph $L_*$ is connected by the expanded order. Its based
free group $H$ has rank $h-b+1$. A dart now reads a path in
$L_*$. The $P$ circuits have a common initial vertex for all
their darts, one per circuit, since the initial gap of $i$ is
joined in $T$ to the final gap of $\lambda i$, which starts
$P i$. Thus the dart paths give a map of graphs from $\Gamma$
to $L_*$.

The induced homomorphism
$$
                   \phi:\pi_1(\Gamma,[0])\longrightarrow H
$$
is onto. To prove it, work in the free group on the $h$ oriented
edges and take right cosets of the image. Label every gap by
the coset of the path so far from the start of $U$. The full
path cancels, and opposite corners of $J$ mates have the same
coset by noncrossing. The starting cosets at $i,P i$ coincide
because the intervening darts read a loop at the same vertex
of $\Gamma$, conjugated by the access path. This gives equal
cosets also across each edge of $T$, following the two inverse
paths from their corresponding ends. The cosets are therefore
well defined at vertices of $L_*$. Every based loop there returns
to the initial coset, proving surjectivity.

## Rank and integration

Orient each corner edge of $T$ from dart $i$ to its mate and
place $Y_i$ on that direction. Reversing gives the inverse.
There is one closed walk on $T$ per $P$ circuit, using initial
corners. Each alternating component gives two more, one using
the preceding corner on one colour and the following corner on
the other, and one using the complementary corners. Both read
its alternating word since each $I$ step reverses corners and
the $J$ step identifies the next corners. Every edge is used
twice by these $c+2h$ walks. The two ends of a slot account
for the adjacent corners, and a missing slot at either end of
a list gives a use on an endpoint walk. This includes zero
length, when both uses are on endpoint walks.

Make a graph on the walks by joining the two uses of each
edge. It has $b$ components. Indeed two incidences at the same
vertex of $T$ are connected by a chain of the defining gap
identifications. Each identification makes two incidences
consecutive on a walk. Conversely each walk stays within one
component of $T$. Remove from the graph on walks the edges of
any spanning forest of $T$. No component splits, since a cut
would give a nonempty even subgraph of that forest by taking
the binary sum of the walks on one side. Counting the remaining
edges gives
$$
       r-1+b\ \ge\ c+2h-b,\qquad
                     \operatorname{rank}H=h-b+1\le g .          \tag{3}
$$
If equality holds, the remaining edges form a forest on the
walks. In this case any values of $Y_i$ in a group satisfying
these walk products admit potentials $F$ on the vertices of $T$,
with $F_{\rm end}=F_{\rm start}Y_i$ across every edge from $i$.
Propagate along the first forest. A leaf of the remaining forest
on walks forces its one unchecked edge. Continue until all edges
are checked. Potentials are unique up to common left multiplication
in each component.


Equality holds for both systems whenever (1) holds. Indeed,
the given labels on slots factor the corresponding projection
through $H$, which is therefore free of rank $g$ and maps
isomorphically to $F_g$ by Hopficity.

Equality also holds for both systems if we start instead with
$G=1$ and arbitrary matchings. To see this, work over the
rationals. The $P$ rows span the space of differences of vertex
values on $\Gamma$, of rank $c-1$. The alternating rows of
one system span the space of edge functions on $\Gamma$ obtained
by summing signed edge values on $L_*$ along its dart paths.
Indeed a given oriented edge of $L_*$ gives just its alternating
row, up to an overall sign. Differences of vertex values on
$L_*$ pull back to differences on $\Gamma$. Thus the extra
rank modulo the $P$ rows is at most $h-b+1$. Full rank $r$
for $G$ requires the two systems to supply $2g$ additional
dimensions, forcing equality in both instances of (3).

## Comparing the two projections

Assume equality and distinguish the two maps by subscripts 1
and 2. We prove
$$
           G=1\quad\Longleftrightarrow\quad
           (\phi_1,\phi_2)\text{ is onto }H_1\times H_2 .       \tag{4}
$$
Since the maps are onto separately, the right side is equivalent
to there being no nontrivial common quotient in which the two
maps agree. Indeed the universal common quotient is the based
group of $\Gamma$ modulo the product of the two kernels,
as in the [single-vertex calculation](two-free-factors-on-a-matching-in-the-six-return-mother.md#specializing-to-a-matching).

Start with values satisfying $G$ in any group. In each system
use the potentials just constructed with initial value one
before dart zero. Read through a slot from corner $a$ to corner
$b$ the element $F_a F_b^{-1}$. Both $I,J$ give inverse readings,
since right multipliers cancel. This labels the edges of $L_*$
and defines a homomorphism out of $H$.

Write $F_i$ for the value at the start of dart $i$. The label
read on its path is $F_i F_{Ui}^{-1}$, and $F_{P i}=F_iY_i$.
Consequently
$$
              F^{(1)}_i(F^{(2)}_i)^{-1}
$$
is constant on each $P$ circuit, and one on $[0]$. The dart
labels thus differ by left multiplication by this constant
at the starting vertex and right multiplication by its inverse
at the terminal vertex. The two readings agree on every based
loop of $\Gamma$. Under joint surjectivity both must be trivial.
Following $U$ from zero up to $i$, then back along the inverse
of the prefix up to $P i$, gives a based loop with reading
$F_i^{-1}F_{P i}=Y_i$. So all $Y_i$ are one.

Conversely suppose we have maps out of $H_1,H_2$ that agree on
based loops after precomposition. In each graph $L_*$ label its
edges in the common target using paths in a spanning tree from
the base and the given map on loops. Use the inverse of the
prefix product along the expanded $U$ as $F$ at each gap.
These values agree at identified gaps by free cancellation.
Set $Y_i=F_i^{-1}F_{P i}$. This is the reading of the based
loop above, so gives the same value in the two systems.
Along the slots of $i$ and the reversed slots of $\lambda i$
the same left multiplications take the paired potentials to
the next ones. Thus the right multiplier $Y_i$ holds at every
corner, and $Y_{\lambda i}=Y_i^{-1}$. The potentials give all
walk products, yielding a solution of $G$. If all $Y_i$ are
one, $F_i$ is constant on each vertex of $\Gamma$, so all
based readings are trivial. This proves (4) since both $\phi$
maps are onto.

Starting from (1) we therefore have $G=1$, proving the first
bound of (2). Starting from $G=1$, read each graph $L_*$
in a tree basis, omitting all tree steps. This gives words
for (1) of length at most the number of slots at the dart.
The boundary products are one by the matchings and generation
follows from (4).

## The unrestricted converse

Apply the [three-slot extraction](three-occurrences-per-variable-in-the-free-mother.md)
with $n=N+1$. There are $2n$ neutral symbols in common cyclic
order in two lists. Each of the $n$ variables has one position
in each list, and each of the $2n$ gaps between neutrals has a
variable on exactly one list. Every variable has three slots,
and there are at most $3n$ neutral slots in total with at most
six per neutral. The slots occur in the same order at the two
copies of a symbol. Each expanded list has a noncrossing matching.
The alternating relations, erasing neutrals, give the trivial
group. The extraction needs only $O(N)$ bits besides the
registration between the variable positions.

Start both lists at the same neutral $Z$. Delete $Z$ from both
and form $U$ by taking the rest of the first list **backwards**,
then the rest of the second forwards. Match the two occurrences
of each remaining symbol by $\lambda$. This has $r=3n-1$.
Given the two lists of types and the matching one reads the
entire registration.

In the first slot system take a single slot at each surviving
neutral, none at variables. Pair the two uses of each such slot.
This is noncrossing by reversal, and the resulting alternating
relations kill all the neutral $Y$ letters.

In the second system take the original slots at all remaining
symbols, reversing their order on the reversed list. Join the
two given matchings through the slots of $Z$, identifying its
two copies slot for slot. To verify noncrossing, first reverse
one whole expanded order and concatenate the two circles so
the two $Z$ blocks are adjacent. Suppress the two bordering
slots of $Z$ by connecting their partners. Removing two adjacent
positions this way preserves noncrossing. When they are already
paired just delete them. Repeat until $Z$ is gone. This also
accounts for alternating circuits entirely at $Z$.

The resulting alternating words after the neutral relations
are exactly the original ones up to inversion and cyclic start.
Indeed traversals from the forward to the backward list give
one sign and those from backward to forward the other. Putting
back any suppressed $Z$ steps gives the original alternation
before erasing the neutrals. Consequently $G=1$, even without
using its $P$ words. The two systems have $2n-1$ and at most
$6n$ slots, respectively.

Here $c=n$. Indeed, with just the reversed neutral pairs the
$2n$ vertices of the graph are the $2n$ gaps in the common
neutral order, including the one at the cut. This follows by
matching the initial corner of each neutral to the terminal
corner of the other copy and conversely. Each active pair
identifies two of these gap vertices, joining distinct vertices
since every gap is used exactly once. Thus $g=n$. Every edge
of the first $L_*$ is used exactly once when counting once
per pair, since $I=J$. After omitting the tree edges its cost
is exactly $n$. The total cost is therefore at most $7n$,
with the first word of length at most one on every edge and the
second of length at most six. The $O(N)$ bits also include the
list types and origin. This proves the second inequality in (2).
For $n\ge2$ we have $7n\le3(3n-1)$, giving the claimed
equivalence.

[Checks of the corner calculation, projections and elimination of a neutral](verify_matching_direct_product.py)
