# Synchronizing the strong edges of chronological Klein quartets

Use the model of [simultaneous cuts](simultaneous-cuts-of-chronological-klein-quartets.md),
including the binary rank condition. Names are unlabelled, and we may
interchange consecutive packets having disjoint supports. Fix a
representative list, the **witness order**. Each occurrence of a name
after its first occurrence is old. For each packet $i$ form a graph
on its old positions, joining two positions if the edge between them
is strong in this order. This means the following, with $p,h$ the
$P,H$ products strictly before the packet.

* For a $P_i$ pair use membership in one cycle of $p$.
* For an $H_i$ pair use membership in one cycle of $h$.
* For an $A_i=P_iH_i$ pair use membership in one cycle of $p^{-1}h$.

Let $r_i$ be the number of components of this graph, counting isolated
old positions and giving the empty graph zero components. Set
$$
                   \rho=\sum_i\max(0,r_i-1).
$$
The number of classes admitting a witness order with $\rho\le b$ is
at most $C^n n^b$ for an absolute $C$. In particular, with $\rho=0$
the bound is exponential, even if consecutive packets need not meet,
and we do not pay to specify the witness order.

## Eligibility

Select a spanning forest in each of these graphs. We will execute the
packets in another order and transmit this order directly by writing
the packets as they occur. At every name preserve the witness order
of its visits. These requirements generate a partial order and any
linear extension represents the same class. Indeed one can move each
desired next packet leftward past disjoint packets. Old positions
are independent of the linear extension.

Call an unexecuted packet available when all preceding visits at its
four names have been executed. It is eligible when also all its
selected edges are strong in the current prefix. Availability and
eligibility both persist until execution. For the second assertion,
an available packet may be executed next, and either swap may be
taken first on a given track. Thus on that track a pair is strong
if and only if its two ends belong to one component of the preceding
swap graph. This follows from minimality of the three identity
factorizations proved in the simultaneous cuts note. The swap graph
can only increase. On the third track the actual ends of an $A_i$
pair $x,y$ are $p(x),p(y)$, and these stay fixed until execution since
all meanwhile executed packets avoid $x,y$. More generally each
transported double swap $B_i$ is fixed across all linear extensions.
For an interchange of disjoint packets neither conjugating prefix
changes on the packet's four names, and all later prefixes stay
unchanged.

There is always some eligible packet while any remain. The first
remaining packet in the witness order is available, and all swap
graphs contain its entire previous swap graphs from that order.
All its selected pairs are therefore strong.

## Locating a first old name

Keep a stack of records. Each executed packet produces one record
containing its four names and the **post-execution** permutations
$p,h,p^{-1}h$ at that step. A pop discards only the record and
does not undo execution.

For every eligible packet having an old name the encoder maintains
one pointer to a live record. It has one of two forms.

1. A specified name of the record is an old name of the packet.
2. A specified name of the record leads, by a signed displacement
   in a specified permutation stored in that record, to an end of
   a selected edge of the packet. The absolute displacement is at
   most the **current** shorter cyclic distance between the ends
   of that edge on its prescribed track.

Pointers are private to the encoder. Initially there are no eligible
packets with old names. On executing a packet with names $M$, push
its record. In current coordinates the three permutations change by
$$
       p\mapsto p P_i,\qquad h\mapsto h H_i,\qquad
       p^{-1}h\mapsto P_i(p^{-1}h) H_i .
$$
Thus a directed path in any new permutation avoiding $M$ at all its
vertices was already the same directed path before the change.
An eligible packet just made available has a common name with this
record and gets the first kind of pointer. If it was already available
but just became eligible, some selected edge has just acquired ends
on a common cycle. A new shorter arc between these ends must contain
a name of $M$, supplying the second kind of pointer. In a tie either
arc can be used.

For a previously eligible packet keep the pointer as long as its
bound holds. If its bound fails, the current shorter cyclic distance
has strictly decreased. The new shorter arc must again contain a name
of $M$, since otherwise this path would already have existed. Replace
the pointer using the new record and that arc. This is why a stored
permutation works even if a later change lengthens the original arc
or changes which arc is shorter.

If the stack is nonempty and no pointer uses the top record, pop it.
Otherwise execute any packet pointing to the top. With an empty
stack, all eligible packets have only new names, and one can be
executed directly. This process finishes since there is an eligible
packet whenever one is needed, and each packet is pushed and popped
at most once.

## Encoding and inverse

Give names successive numbers at their first execution, using local
packet order $a,b,c,d$ for ties. Write push and pop symbols. On a
push indicate the old positions, the selected forest and its roots.
If there is an old position, root one component at the old position
specified by the pointer. Give the pointer from the current top
record, specifying both local positions and, when needed, the
permutation and signed displacement in the stored record. For each
remaining component give the absolute number of its root, costing
$\lceil\log_2 n\rceil$ bits. Now for each rooted tree give cyclic
displacements from parent to child on the prescribed tracks in the
current pre-execution permutations, always using a shorter arc.
All local choices take bounded bits apart from the integers.
The decoder reconstructs the four names before updating the
permutations. Unused names are fixed by every prefix and therefore
cause no ambiguity in the stored records.

Encode a signed displacement $u$ by a self-delimiting code of cost
$O(1+\log(1+|u|))$. In the actual execution order every selected
edge is strong, so the short-side bound in the simultaneous cuts
note charges all tree displacements in $O(n)$ bits. Each pointer
displacement is charged to one of those same edges of its packet
at that packet's execution, with at most one extra charge per edge.
There is no transmission on pointer updates. This gives a total
of $O(n)+\rho\lceil\log_2 n\rceil$ bits and proves the bound.

This leaves a separate issue when $\rho$ is large. The procedure
provides one free root per packet with old names. Extra components of
that packet still require roots.

[Checks of the execution order, displacement updates and decoder](verify_v4_sync.py).

## Removing all costs for mergers of separate packet components

There is a stronger version. In the witness order let $q_i$ count the
previous **packet components** meeting the old positions of packet $i$.
These are components of the hypergraph with the earlier packets as
four-element edges, omitting unused names. Set
$$
             b_* = \sum_i (r_i-q_i).
$$
The number of classes admitting a witness order with $b_*\le b$
is at most $C^n n^{2b}$. Thus it is enough that the old positions
in each previous packet component are connected by strong edges.
A strong edge never connects distinct previous packet components,
since all three current permutations preserve those components.

### A weighted choice of order

For the original witness order fix the selected forests. In choosing
a new witness order we only require that these selected edges stay
strong. In particular we need not add any edges becoming strong.
The number $r_i$ of trees of the selected forest is kept fixed.
In every order the sum of $q_i$ is $n-2$ for $n>1$. Indeed form a
rooted tree with the packets as nodes. On processing a packet $i$,
its children are the roots of the previous packet components it
meets. Replace the components by their union with this packet and
make $i$ the new root. There is a single final component by rank.
Hence the total excess of selected trees over children stays fixed,
and is nonnegative separately at each node. The empty case $n=1$
needs no coding.

Give the packets weights strictly between one and two with distinct
subset sums. Write $w(X)$ for the total weight under a node $X$,
including that node. At every nonleaf the heaviest child is heavy,
all others light. Among the allowed orders choose one maximizing
$$
                    \sum_{X\text{ light}} w(X).                \tag{4}
$$
The weights serve only to prove existence and are never transmitted.
We may arrange the chosen order in recursive postorder, visiting
the heavy child first, since distinct subtrees under a common parent
are disjoint in names. To justify this even for the selected edges,
each subtree uses names untouched before their occurrence in it.
Any preceding packets outside it avoid its names, so the prefix
permutations on those names are unchanged by the rearrangement.
The component tree and (4) are unchanged.

A standard light-child estimate gives
$$
            \sum_{X\text{ light}} (1+\log w(X))=O(n).          \tag{5}
$$
Charge each term proportionally to the packet weights under $X$.
Successive light subtrees containing a fixed packet at least double
in weight, giving bounded total charge per packet. A subtree under
$X$ has at most $4w(X)$ distinct names.

### Synchronizing one heavy path

Partition the tree into maximal paths of heavy edges. On each path
read from the leaf upwards. Regard a node $E$ together with the
complete subtrees of its light children as one operation, executing
the light subtrees first, followed by the packet $E$. These operations
can be reordered on the path subject to keeping their order at every
name in their full supports. Thus each such list still represents the
original class. Recursively do the same on the light subtrees.
At an operation the names of its light subtrees have not appeared in
any prior operation on the path. The positions of its packet lying
in its original heavy child are exactly the positions already seen on
the path before this operation. Call these its path positions. They
are nonempty except in the leaf operation.

Use the preceding stack algorithm separately on each path, with the
following changes.

* Availability requires the previous operations at every name in the
  support. For eligibility require the selected edges on path positions
  to be strong. All other selected edges lie inside individual light
  children and are strong after those children execute. As before,
  eligibility persists. When an operation is available its internal
  subtrees are disjoint from the past, and we could execute them and
  the packet immediately. The same swap-component argument therefore
  applies to all the selected edges on path positions. There is always
  an eligible operation by considering the first remaining one on
  the path in the chosen order.
* A record now stores the final packet and the post-operation
  permutations. A previously available waiting operation has all its
  path positions in the pre-existing names. If a shorter arc between
  such positions is new, it meets one of the four names of the final
  packet. Indeed before this final packet the three permutations on
  the earlier names are unchanged by insertion of the disjoint light
  subtrees. A path avoiding the four names survives upon undoing the
  final packet, and a path starting in the earlier names then stays
  in them. Thus pointer replacement and newly acquired strong edges
  work as before.
* Suppose an operation $F$ becomes available and eligible just as $E$
  executes. At least one path position of $F$ is a name in the
  operation of $E$. Use a direct pointer if any path position is in
  the final packet of $E$. Also use the ordinary distance pointer if
  some selected edge on path positions of $F$ was not strong just
  before the final packet of $E$ and now is. Otherwise a pointer to
  an interior name of one of $E$'s light subtrees is needed. Store
  the light child and the number of this name within its subtree.
  This pointer remains valid without replacement.

### Paying for interior names

If the path positions of $F$ have two or more selected trees, charge
one absolute address against this excess, at most once at $F$. There
are at most $b_*$ such charges. In the remaining case all the path
positions of $F$ are joined by selected edges. Since all those edges
were already strong just before the final packet of $E$, and at
least one position is in a light child $L$ of $E$, they all lie in
that same $L$. None is in the packet $E$.

Write $l=w(L)$ and $h$ for the weight of the heavy child of $E$,
so $h>l$. Let $t$ be the weight of the operation at $F$, i.e. the
packet and all its light children together. Let $m$ be the largest
weight of a light child of $F$, or zero if absent. We claim $m\ge h$.

To see this, in the chosen postorder move the entire operation at
$F$ to just before the final packet of $E$, immediately after $L$
and the other light subtrees of $E$. This is a permissible interchange
past disjoint packets. In fact no intervening operation on the path
uses any of these positions in $L$. Such an operation would be obliged
to execute after $E$ and before $F$ in the stack order, contradicting
availability of $F$ immediately after $E$. The light children of $F$
also have disjoint names from all those earlier operations. All
selected edges at $F$ on its path positions are strong within $L$
alone, as seen just before the final packet of $E$ in the stack
order. The product on $L$ alone is the same in both orders by
commutation. So these edges remain strong at the new location.
Selected edges of intervening packets stay strong by enlargement
of their preceding swap graphs. All other selected edges persist.

In the component tree, $F$ no longer has its old heavy child.
It instead has $L$ and its old light children. Its contribution
to (4), counting the weights of its light children, decreases by
$\max(0,m-l)$. At $E$ the child $L$ is replaced by the enlarged
child of weight $l+t$, giving an increase of $\min(t,h-l)$.
Intermediate nodes on the path only increase the weights of their
already heavy children, leaving their contributions unchanged.
Above the old position of $F$ the total subtree weights are the
same. Since $t>m$ and $h>l$, if $m<h$ this strictly increases (4),
a contradiction. This proves the claim.

Thus this interior address costs $O(1+\log l)$ bits charged to
$F$'s largest light child. There is at most one such charge at
each $F$, so (5) gives a linear total.

### Reading the combined code

For each push supply the recursively encoded light subtrees in
a chosen local order, with delimiters, and then the final packet.
The decoder knows which positions are fresh, which are path
positions, and which are in each light subtree from constant bits.
Use the top record in the local path stack to recover one path
position when present. For each light child use an address local
to that child for one of its positions, at cost covered by (5).
Each further selected tree in any of the children uses one absolute
address, $b_*$ in total. Follow the selected trees by shorter cyclic
distances in the actual prefix just before the final packet.
Reconstruction of the light children takes place on fresh names.
Each recursive code can therefore run on its own, using permutations
on the names already allocated there and treating further names
as fixed. Addresses within a subtree use its order of first allocation.
The parent stack resumes after a recursive call and its new record
may refer back to any name of the just-read children by its local
index. No packet or address is duplicated to install these records.

All the shorter-distance charges are for the single final linear
extension obtained by expanding the operations recursively, so the
short-side estimate is applied only once. The delimiters and stack
moves cost $O(n)$ bits. This proves the stronger bound.

[Checks of the component mergers, the choice of order and the resulting decoder](verify_v4_heavy.py).
