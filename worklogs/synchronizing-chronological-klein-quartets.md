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
