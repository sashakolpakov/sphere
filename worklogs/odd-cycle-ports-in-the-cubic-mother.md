# Odd cycles as permutation ports in the cubic mother

Take the [arbitrary square root test](cycle-incidence-for-square-roots-in-the-cubic-mother.md#all-square-roots-without-a-numerical-triple-constraint),
composing permutations rightmost first. Use $W=T^2$, $D=Z^{-1}$,
$Y=W^{-1}Z$, $K=DT$. Its numerical conditions are
$$
      \langle D,W\rangle\ \text{transitive},\qquad
      c(D)+c(W)+c(WD)=m+2.                                      \tag{1}
$$
Give a set $E$ of $n>0$ active names a fixed permutation $W_E$.
On a disjoint auxiliary set use odd cycles of $W$. There $T$ is the
unique square root preserving each cycle and initially the slopes are unmarked.
On $E$ any $T_E^2=W_E$ is allowed. The port permutation $C$ is the
first return to $E$ of $D(1_E\oplus T_{\rm aux})$. Require all its
cycles to meet $E$. Equivalently every auxiliary slot lies on a
route from an active name to an active name. The first return of
$K$ on $E$ is then $CT_E$ and there are no other $K$ cycles.

**Port lemma.** Every $C$ can be realized under (1), independently
of the eventual choice of $T_E$. Using only auxiliary triples costs
$O(n^2)$ total names. Allowing arbitrary odd auxiliary cycles gives
$O(n\log^2(2n))$. A routing on $m$ names admits a parallel expansion
by any odd width $r$ on exactly $rm$ names. This last operation
keeps a specified bundle together. By contrast a full transpose
of $d$ rows and $N$ columns between two separated orders needs
$\Omega(dN\log\max(d,N))$ names for $d,N\ge2$. The lower bound
also holds on one interleaved order, or with separate row and
column vertices when $d,N\ge3$, as detailed below.

## Rotation operations

At each $W$-cycle use the rotation of slots
$o_i,a_i,o_{Wi},a_{Wi},\ldots$, pairing $o_i$ to $a_{Di}$.
Taking the next slot after crossing a pair acts by $WD$ on
the outgoing slots and $D^{-1}$ on the incoming slots. Thus
(1) is exactly connectivity and the plane rotation equality.
At an auxiliary cycle of length $2k+1$, $T=W^{k+1}$, so the
transition from $a_i$ to $o_{Ti}$ is to the opposite slot.
Call such a vertex a gate. A route starts at $o_i$ and ends
at $a_{Ci}$, crossing the indicated pairs and going straight
through each gate.

First work separately in each component of $W_E,C$. Link the
ends of a spanning tree of the proposed routes on the active
vertices directly and contract those edges. A contraction splices
the two rotations after deleting the chosen slots. The remaining
order alternates since one chosen slot is outgoing and one incoming.
The contraction drops one vertex and one edge and preserves the
face count. After construction undo all tree contractions.

On the resulting circular list of unlinked slots one can do either
of the following.

* Pair two consecutive slots that are the ends of the same route
  and remove them. This adds one edge and one face, with the
  empty rotation at a single vertex counted as one face.
* Reverse any consecutive odd number $s\ge3$ of slots for cost $s$.
  Attach these $s$ ends by $s$ edges to a new gate of length $s$,
  in reverse order and opposite directions. Use the opposite half
  of the gate as the new frontier. In the spliced rotation the
  corresponding ends appear reversed, with their old directions.
  Indeed the first half of the gate runs backwards through the old
  ends, and moving to opposite slots preserves their order on the
  gate. Contracting one of the $s$ edges and suppressing the other
  $s-1$ consecutive digons restores exactly the new rotation.
  These operations preserve the plane equality.

Choose a shortest interval between two mated ends. Its interior
contains $2h$ slots. Reverse three slots at a time, moving the first
end two places toward the last, and pair them once adjacent.
Repeat. With $p$ pairs left this uses at most $(p-1)/2$ triples.
Every new half-turn extends a route end. Thus the construction
never installs an auxiliary-only circuit.

For the faster version regard consecutive pairs of alternating
directions as units. Adjacent lists $A,B$ of whole units can be
exchanged at linear cost in their total size in slots, preserving
order within each. Write $A=aA'$ with a single first slot $a$.
Reverse $A'B$, then the prefix $a\,{\rm rev}(B)$, then the
remaining reversed $A'$. All lengths are odd. Length one is free.
Thus arbitrary sorting of $p$ units costs $O(p\log^2(2p))$.
Indeed a stable binary partition of a list costs $O(p\log(2p))$
by partitioning its halves recursively and exchanging the two
middle blocks. Sort by recursively partitioning by median desired
rank. Choose the desired order as follows. Each unit has one
outgoing and one incoming end, so the mates give a permutation
on units. List each cycle backwards, using units with outgoing
end first. Now the outgoing end in each unit is paired with the
preceding incoming one within its cycle, cyclically. Consecutive
deletions finish.

If there are multiple components, join any two by cutting one
directed edge in each. Add a gate with slots $0,\ldots,5$ in
cyclic order, the even slots incoming. Route one cut edge through
$0,3$ and the other through $2,5$, then a new edge $5\to4$,
then $4,1$. These are exactly opposite turns. The first component
attaches at $0,3$, the second at $1,2$, and the loop at $4,5$.
This preserves planarity. Explicitly each old rotation with one
edge cut can first be subdivided by a bivalent vertex. Join the two
new vertices by a bridge and contract it, placing the two pairs in
the stated cyclic order, then add the consecutive loop. All routes
continue to the same destinations and all gate slots are used.

## Odd parallel expansion

Replace each slot by $r$ consecutive slots of alternating directions
beginning with its old direction, where $r$ is odd. Pair the two
bundles of every old edge in reverse order. This adds only parallel
edges in opposite orders, preserving (1). The old active cycles
and gates are multiplied in length by $r$. Every gate remains odd
and its opposite map sends copy $j$ to copy $j$ at the opposite
old slot. An old route of $l$ edges lifts to $r$ routes matching
index $j$ at its first end to $j$ at the last for even $l$, and to
$r-1-j$ for odd $l$, indexing from zero. Even indices go in the
old direction, odd indices the other way. This uses $r$ times the
old cost, without a separate list of internal connections.
If the old active cycles had a square root then their lengthened
copies do as well, since every even length still occurs with even
multiplicity.

## The group at a gate

Write $U_i$ for the product of the $x$ letters around the $K$-cycle
starting at $i$. At all slots impose $U_i=d_i^{-1}x_i x_{Ti}$,
$d_{Ti}=x_i^{-1}d_i x_i$ and the chosen slope. At an unmarked gate
of size $2k+1$ the slope says $d_i^k=x_i x_{Ti}\cdots x_{T^{2k}i}$.
The equations there are equivalent to the substitutions
$$
 x_i=(U_{W^{-k}i}\cdots U_{W^{-1}i})^{-1},\qquad
 d_i=(U_i U_{Wi}\cdots U_{W^{2k}i})^{-1}.                         \tag{2}
$$
For the forward implication write $h_s=x_i\cdots x_{T^{s-1}i}$,
$h_0=1$. Then $h_{s+2}=d_i h_s U_{T^s i}$. In $h_{2k+1}=d_i^k$
start this recurrence at $h_1=x_i$, obtaining the formula for
$x_i$ since $T^{2j+1}=W^{k+1+j}$. The formula for $d_i$ follows
by substitution. Conversely the displayed $x_i x_{Ti}$ equals
$d_i U_i$. Conjugation of $d_i$ by $x_i$ shifts its starting
site to $Ti$. The product of all $x$ in $T$ order concatenates
$2k+1$ strings of length $k$ in consecutive reverse $W$ order
starting at $W^{-1}i$, giving $d_i^k$. This proves both directions
in arbitrary groups.

In particular a triple has **$x_i=U_{Ti}^{-1}$**. The outgoing
value at $o_i$ is the product based at the incoming slot at the
other end of its edge. Put $V_i=U_{Di}$. In general
$$
 V_i=B_i U_{W^ki}B_i^{-1},\qquad
 B_i=U_i\cdots U_{W^{k-1}i}.
$$
Indeed $Di=K(T^{-1}i)$, so conjugate $U_{T^{-1}i}$ by the
letter at $T^{-1}i$. For a triple $V_i=U_i U_{Wi} U_i^{-1}$.
Any consecutive half of the gate's boundary values determines the
other half. With indices in $W$ order, if given $V_0,U_0,\ldots,
U_{k-1},V_k$, solve successively for $U_k,\ldots,U_{2k}$ from
$V_0,\ldots,V_k$. If given $U_0,V_1,\ldots,V_k,U_k$, start at
$V_1$ instead. Compute any remaining $V$ directly. These local
rules propagate conjugacy. When using them as a global presentation
retain the definition of the product at one site on every $K$ cycle.

Every $K$ cycle is now based at an active slot. Triviality of $U$
at any point of a route propagates along the entire route by
conjugation. At any stage mark the already trivial $K$ cycles.
An auxiliary letter at $i$ is now known to be one whenever the
$k$ slots $W^{-k}i,\ldots,W^{-1}i$ all lie in marked cycles.
For a triple this asks only for the cycle at $Ti$. Consequently
the two-slot erasure can use an interval of a $K$-cycle filled by
such auxiliary letters. Its product is already one, so the same
proof as for adjacent slots applies. Repeat this update after each
newly trivial cycle. If the active column elimination kills all
$U$ then (2) eliminates all gate letters. Conversely, with all
$U=1$ the remaining products are precisely those in the active
order $CT_E$. The abelian incidence matrix is unchanged, since
no gate supplies a column. For the nonabelian two-slot erasure
the actual intermediate word on the expanded cycle must still
be accounted for. Adjacency in the induced order alone does
not remove the intervening gate letters.

## Changing which letters occur in a gate

There is an independent integer parameter $t$ at each auxiliary cycle.
Let $l=2k+1$, $C_i=U_i U_{Wi}\cdots U_{W^{l-1}i}$, and let $x_i^0$
denote the first expression in (2). Use the primitive pair
$$
                (a,b)=(lt-k,1-2t),\qquad 2a+lb=1 .
$$
The **exact substitutions** become
$$
         x_i=C_i^t x_i^0,\qquad d_i=C_i^{2t-1}.                  \tag{3}
$$
In fact these are all the slopes with $|2a+lb|=1$ up to reversing
the word. For the proof, at any starting site $i$ put
$B=x_i x_{Ti}\cdots x_{T^{l-1}i}$. Transport gives $[d_i,B]=1$.
The recurrence used in (2) gives $B^2=d_i^l C_i$ and
$B=d_i^k x_i (x_i^0)^{-1}$. Combining the first identity with
$d_i^a B^b=1$ gives $d_i=C_i^{-b}$ and $B=C_i^a$, hence (3).
Conversely $(x_i^0)^{-1}C_i x_i^0=C_{Ti}$ by (2).
Thus each inserted power $C^t$ moves back to the starting site
in a product of consecutive $x$ letters. Two letters give
$x_i x_{Ti}=C_i^{2t-1}U_i$, the full cycle gives $B=C_i^{lt-k}$,
and transport persists. This proves the converse in every group.

Two choices have cost at most $2l$ in the weight of the
[return transfer](independent-return-replacements-in-the-cubic-mother.md#a-return-on-each-cycle).
They may be chosen independently at different gates, with a
single choice applying at **all** visits of any one gate.
$$
 \begin{array}{c|l}
       t&x_i\\ \hline
       0&(U_{W^{-k}i}\cdots U_{W^{-1}i})^{-1}\\
       1&U_i U_{Wi}\cdots U_{W^ki}
 \end{array}
$$
Both eliminate exactly the same coordinates once the $U$ are
trivial. There is also a use before that stage. At a gate on a
$K$-route, if the preceding $k$ sites in $W$ order have known
trivial $U$, choice zero gives $x_i=1$. If the following $k$
have known trivial $U$, choice one gives $x_i=U_i$. In either
case $U_{Ki}=x_i^{-1}U_i x_i=U_i$. More generally any consecutive
segment on which $x_i$ commutes with $U_i$ transmits the very same
element along the segment.

In particular in the alternating column test one may erase
opposite remaining slots $r,s$ of the same $K$-cycle when
$x_{Tr}=x_s$ as in that test, if **either** open interval between
them along $K$ transmits $U$ unchanged. For the interval from
$r$ to $s$ this gives
$$
                 U_s=U_{Kr}=x_r^{-1}U_r x_r=x_s x_r
$$
because $U_r=x_r x_s$. For the other interval,
$U_r=U_{Ks}=x_s^{-1}U_s x_s$ gives the same conclusion.
Hence $x_{Ts}=x_r$ as required. In reverse elimination the two
slot letters cancel if the intervening sites are auxiliary, since
all auxiliary letters are then one. For longer intervals with
active slots the reverse cancellation must also be justified.
Choosing $t$ from $\{0,1\}$ throughout thus keeps the linear
transfer bound while allowing these erasures across routed pairs.

## A cost obstruction for transpose

Consider any routing satisfying the opposite rule at every
auxiliary vertex, even allowing repeated visits along one route.
Take two disjoint families of $s$ routes each. Over $\mathbb F_2$
the matrix counting interlaced visits of a route from the first
family and one from the second at the gates is a sum
$$
                            M=\sum_v a_v b_v^\top .                 \tag{3}
$$
Here $(a_v)_i$ and $(b_v)_j$ are the parities of the numbers of
visits. Distinct visits at a gate interlace since both turns are
opposite. The sum of the support sizes in (3) is bounded by the
total number of gate names. A route may also be a concatenation
of several paths with a specified turn at an active vertex, as
long as no edge is used twice among all routes. Count interlacings
at active vertices separately.

Two edge-disjoint closed walks in a plane rotation have an even
total number of interlaced turns. Here is an algebraic verification.
At each vertex count ordered pairs of visits to slots, one from
each walk, with the second walk's slot before the first's in a
linearization. Parity is independent of the cut and equals the
interlacing parity by grouping slots in pairs along the walks.
Contract a nonloop edge, placing the removed slots first in both
orders before splicing. The removed terms and cross terms vanish
modulo two because at least one walk has even remaining degree
at both ends. At a single vertex the edges pair noncrossingly
by the plane equality. Indeed an interlaced pair alone would
give one face instead of three, and each subsequent pair can
increase the count by at most one. Pairing the walk slots along
edges therefore gives zero.

If $M$ is a triangular matrix of ones, allowing either orientation,
with or without the diagonal, even up to a bounded-rank correction,
then (3) costs $\Omega(s\log s)$. To see this sample rows and columns
independently with probability $p=2^{-j}$, $1\le j\le\lfloor\log_2 s\rfloor$.
In each full consecutive block of $1/p$ indices, the probability
of sampling a row in the first half and a column in the second
is at least $(1-e^{-1/2})^2$. Exchange the halves for the other
orientation. One such pair per successful block gives a nonsingular
triangular minor before the correction. The expected rank is at
least $csp-O(1)$. A term with support sizes $a,b$ contributes at
most $\min(1,pa)\min(1,pb)$ in expectation. Divide by $p$ and
sum over dyadic probabilities. For one term the sum is $O(a+b)$
by bounding the summand by $\min(1/p,p\max(a,b)^2)$. The bounded
rank loss sums to $O(s)$, proving the claim.

Apply this to the following precise transpose requests.

* **Two separated orders on one boundary.** Take $dN$ disjoint
  routes with first ends in row-major order and other ends in
  column-major order, allowing other slots between the ends.
  Pair disjoint rows. For two rows the matrix of interlacings
  at their common active vertex, indexed by the two column numbers,
  is triangular. Close each route there and apply the closed-walk
  parity to identify this matrix with (3). Summing over the row
  pairs gives $\Omega(dN\log N)$, since the route supports are
  charged disjointly. Exchanging rows and columns gives the other
  bound.
* **One interleaved order.** In a single active rotation on $dN$
  names use $C(iN+j)=jd+i$ for zero-based indices. For $d\ge3$
  pair consecutive rows among the first $\lceil d/2\rceil$ rows.
  Restrict both column indices to the last eighth of the columns,
  rounding down. All their target sites then follow all their
  source sites, giving the same triangular matrices on a constant
  fraction of the columns. For $d=2$ instead take both column
  indices strictly between $2N/5$ and $3N/5$. Both sets of targets
  occur between the first-row sources and the second-row sources,
  again giving a triangular matrix. Interchange the roles of
  source and target for the symmetric bound.
* **Separate row and column vertices.** Let $d,N\ge3$ and require
  one edge-disjoint route for each cell between its row and column
  vertices. The column labels around each row and the row labels
  around each column are in the corresponding natural cyclic
  orders, with either orientation allowed. Group the rows in
  disjoint triples $a,b,c$. For an even column $j$ concatenate
  the $a,j$ and $b,j$ paths at that column, obtaining a path from
  $a$ to $b$. Use odd columns and $a,c$ for the other family.
  Crossing parity ignores the directions of traversal here.
  The two families share only $a$ among active vertices. Close
  each path against a reference path of its own family. The
  interlacing count at $a$ is given by the alternation of the
  four column indices. Thus, writing $H_{ij}$ for the indicator
  that even index $i$ precedes odd index $j$, closed-walk parity
  gives
  $$
   (M+H)_{ij}+(M+H)_{i0}+(M+H)_{0j}+(M+H)_{00}=0
  $$
  with $0$ denoting the respective reference paths. Hence $M$
  differs from the triangular array $H$ by rank at most two.
  Use equally many even and odd columns, discarding an extra one.
  Sum over triples, then transpose the argument.

These obstructions concern actual paths through the auxiliary
rotations. They impose no charge on a registration supplied by
the unknown square root itself.

[Checks of the routing, expansion, group and rank identities](verify_odd_ports.py)
