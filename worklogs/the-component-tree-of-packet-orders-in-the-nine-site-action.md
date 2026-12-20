# The component tree of packet orders in the nine-site action

Use the [consecutive runs test](independent-cyclic-orders-on-the-packets-of-a-nine-site-action.md#consecutive-runs-and-a-commutator).
The number of packets need not be bounded. Their order and the
distinguished visits cost at most exponentially many choices once
the component problems below are known. In particular a single
component, even with many packets, gives at most exponentially many
passes.

## Data and counts

Use rightmost composition on $m$ visits, a full clock $C$, a
permutation $u\le C^{-1}$, and a permutation $S$ agreeing with
$u$ except at one cut per $u$ cycle. Write $g=c(S)$. On each
packet (cycle of $S$) the $u$ cycles are consecutive blocks.
Choose $V$ with
$$
 H=VCV^{-1}C^{-1}\le S,\qquad |H|=2|V|.
$$
Here $|p|=m-c(p)$ and $\le$ is the prefix order for this length.
Require triviality of the group with
$$
 a_i=a_{ui},\quad d_i=a_i a_{Ci}^{-1},\quad d_i=d_{Vi},
 \qquad a_t=1\ \text{at one chosen visit of each packet}.
$$
Use the following names, with $D$ denoting the $D_*$ of the linked
rank constraint:
$$
 D=uC,\qquad D'=V^{-1}DV,\qquad L=DVD^{-1},
 \qquad X=V^{-1}L=D'D^{-1}.
$$
Let $h$ be the number of joint $(V,L)$ orbits, called vertices,
and $o$ the number of joint $(D,V)$ orbits, called components.

**Reduction.** On every pass the following assertions hold.

1. Every vertex is contained in one packet and one component.
   The bipartite graph with these packets and components as nodes
   and one edge per vertex is a tree. Thus $h=g+o-1$.
2. Make a directed graph on the vertices. There is one edge per
   $V$ cycle, going from $[i]$ to $[Di]$, with brackets denoting
   the vertex. Its connected components are exactly those above.
   In each component the cycles of $D$ give closed directed walks,
   exactly as many as the graph rank. Pin a spanning tree to one
   and impose each walk product in traversal order. These local
   groups must all be trivial. Conversely, with the tree of
   assertion 1, the local group tests are sufficient for the
   original group test.
3. The pairs $(V,L)$ and $(D,D')$ are plane in the difference
   convention. On a joint orbit of size $n$, this means
   $c(p)+c(q)+c(p^{-1}q)=n+2$. The $(D,D')$ orbits are precisely
   the components.

Put
$$
              t=c(X)-h,\qquad b=|\{i:D^2 i\ne i\}|.
$$
Then $0\le t\le o-1$. For a fixed numerical clock the number of
passes with specified $m,t,b$ is at most
$$
                        \exp(O(m))\min(t!,b!).                   \tag{1}
$$
Thus $D$ an involution, or $o=O(m/\log m)$, suffices for an
exponential bound. The numerical conditions and the count
already hold under full binary rank, with the local group tests
then understood over the binary field.

## The group and the tree

The [rank constraint](independent-cyclic-orders-on-the-packets-of-a-nine-site-action.md#consecutive-runs-and-a-commutator)
gives
$$
    |u|+|V|=m-g,\qquad D,D'\le C,\qquad c(D)=c(V)-g+1.            \tag{2}
$$
Both $V$ and $C V^{-1} C^{-1}$ are prefixes of $S$ by length
additivity in $H$. In particular both preserve packets. Conjugate
the second by $u$ to see that $L^{-1}$ also preserves them.
This proves the containment in assertion 1. Since $DV=LD$,
the endpoints in assertion 2 are well-defined. Steps within a
vertex use $V,L$ and a walk step uses $D$, giving exactly the
stated components. The bipartite graph of assertion 1 is connected
since $S,D$ are jointly transitive: the $u$ steps stay within
packets and $C=u^{-1}D$ is full.

Temporarily omit the chosen pins. The incidence graph of the $u$
and $D$ cycles with edges the visits is a tree, since it is
connected and $c(u)+c(D)=m+1$. Now $a_{Ci}=a_{Di}$, so each
ordered product of the $d_i$ on a $D$ cycle telescopes. Conversely,
given those products one and given one value of $a$, propagate
through the incidence tree. On a new $D$ cycle use
$a_{Di}=d_i^{-1}a_i$ starting at its known visit. The last step
agrees by the product equation. At a $u$ cycle copy the known
value. This is a bijection over arbitrary groups. Imposing the
$V$ equalities on $d$ now gives precisely the directed edge labels
and walk products of assertion 2.

The original pinned test passes if and only if **every** such
edge labelling is a potential on the packets, meaning
$d_i=\lambda_{s(i)}\lambda_{s(Di)}^{-1}$ with $s(i)$ the packet
of $i$. In fact an unpinned solution can be pinned by multiplying
each $a_i$ on the left by the inverse of the chosen value in
its packet. The $V$ equalities survive because the packets at
both ends are constant on $V$ cycles. If the test passes, all old
$a_i$ were therefore constant on packets. Conversely a potential
gives $a_i=\lambda_{s(i)}$ up to a common right factor, by the
tree propagation. The pins force the identity.

Every potential on **vertices** satisfies the walk products.
Over the binary field these potentials have dimension $h-o$,
while packet potentials have dimension $g-1$. Thus
$h-o\le g-1$. Connectivity of the bipartite graph gives the
reverse inequality, proving the tree claim. On this tree any
vertex potential induces the same edge labels as a packet
potential, over every group. If the vertex values are $\mu_v$,
solve $\lambda_{s(v)}=\mu_v k_{j(v)}$ with one right factor per
component $j$. These equations are indexed by the tree edges
$v$, so propagation gives a solution. In each directed component,
all edge labellings satisfying the walks are vertex potentials
exactly when the spanning-tree-pinned group is trivial, by
normalizing labels along that tree. This proves both directions.

The total graph rank is $c(V)-h+o=c(D)$ by (2). In each
component the number of walk products is at least its graph rank
by the binary test. Equality in the sum gives equality in each.
In particular, if a component on $n$ sites is specified directly,
the two plane tests and its group test can be used independently.
In the [five-return construction](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group)
use $(M,C,J)=(V,V,D)$ in that note's notation. The left vertices
are the $V$ cycles, and contracting their negative edges is a
forest contraction. Its positive edges and walks are exactly the
ones here. Thus the number of passing component classes at size
$n$ is at most $96 S_{4n}$, independently of the availability of
any surrounding packets.

## The two plane equalities

Let $o'$ count joint $(D,D')$ orbits. Both permutations are
prefixes of $C$, hence the pair is plane in the difference
convention. Here is a direct proof. Write the four consecutive
factors
$$
             D'^{-1},\ D,\ D^{-1} C,\ C^{-1}D'
$$
as shortest transposition words. Their product is one, their total
length is $2m-2$, and they are jointly transitive. Exactly $m-1$
transpositions merge cycles. The first two factors use at least
$m-o'$ mergers to connect their own orbits, and at least $o'-1$
more mergers are needed later. Indeed joining two previously
disjoint sets of the transposition graph always joins cycles.
Thus the first two factors have exactly $m-o'$ mergers, giving
the plane equality. Equivalently,
$$
 c(X)=m+2o'-2c(D)
 \ \le\ m+2h-2c(V),
$$
where the inequality is the cycle inequality on $(V,L)$.
By (2) and $h=g+o-1$ this says $o'\le o$. The reverse inequality
follows from $D'=V^{-1}DV$. Hence both equalities hold and the
orbits agree, proving assertion 3.

Every vertex contains at least one $X$ cycle. On a packet with
$n$ visits and $j$ vertices the local plane equalities give
$c(X)=n+2j-c(V)-c(L)$ on that packet. Since
$H=V u^{-1} L^{-1}u$ is length-additive, its local length is
$2n-c(V)-c(L)\le n-1$. Thus at most $j-1$ cycles of $X$ there
are in excess of one per vertex. Summing gives $t\le h-g=o-1$.

## Counting the assemblies

First retain each component up to simultaneous renaming, keeping
$D,V,L$. The remaining assembly costs $O(m)$ bits. To see this,
give every packet an ordered list of slots in $S$ order. Mark
the cuts defining $u$. Record $V$ and $u^{-1}L^{-1}u$ on each
list, each a noncrossing prefix of its full cycle. This costs
$O(m)$ bits by the Catalan bound and supplies both $V,L$.

Use the bipartite tree of assertion 1. At a component take a
canonical naming of its record and order its incident vertices
by first appearance. Do the same on the packet lists. Root the
tree, put its children in these orders and specify the position
of the parent among the incident edges at each nonroot node. This
costs $O(m)$ bits by ordered tree encoding and the degree sum.
Now each incidence calls for an identification between two
specified transitive $(V,L)$ orbits. One site's image suffices,
and the total logarithmic cost is $O(m)$ since the orbit sizes
sum to $m$. This recovers $D,u,S,V$ and hence $C=u^{-1}D$.
The numerical origin, cuts and distinguished visits also cost
$O(m)$ bits.

For clarity, let $N_n$ count the transitive component classes
satisfying assertions 2 and 3, including the walk count. If
$M_m^*$ counts passes of the consecutive runs test, the preceding
argument proves
$$
            M_m^*\le \exp(O(m))
               \max_{n_1+\cdots+n_o=m}\ \prod_{j=1}^{o}N_{n_j}.
$$
The positive sizes, in the order of the tree traversal, cost
$O(m)$ bits. In fact (1) holds with $\min(t!,b!)$ replaced by
$$
                \prod_{j=1}^{o}\min(t_j!,b_j!),
$$
taking the maximum over allowed component profiles if these are
unspecified. Here $t_j,b_j$ are the contributions of the $j$th
component. We give two encodings of each component record and
choose the cheaper one independently.

* Store the plane pairs $(D,D')$ up to simultaneous renaming in
  their component order. Their total cost is $O(m)$ bits by
  rooted plane map encoding. They determine $X=D'D^{-1}$.
  Mark one $X$ cycle per vertex. Attach the other $t_j$ cycles
  to these marked ones by specifying their counts in unary
  and a permutation of the $t_j$ extra cycles. This determines
  the vertex sets. On each, store the transitive plane pair
  $(V,L)$ up to renaming, again for $O(m)$ bits altogether.
  Identify its $V^{-1}L$ cycles with the designated $X$ cycles.
  To avoid a second factorial, choose the marked cycle in both
  records to be the image of the first cycle in a canonical
  naming of the vertex record. The ordered list of extra cycles
  in the attachment step is already their order in that naming.
  The shifts on all cycles cost $O(m)$ bits. This recovers
  $V,L$ in the coordinates of $D$.
* Alternatively store the plane $(V,L)$ vertex records within
  each component in any order, for $O(m)$ bits. Mark the set
  $I$ of $b_j$ sites on $D$ cycles longer than two. Record
  $D|_I$ at cost at most $b_j!$ choices. This gives $E=D^2$
  everywhere. The transport laws are
  $$
              DV=LD,\qquad DL=(EVE^{-1})D .
  $$
  Hence one known image per vertex suffices. In a component
  where $I$ is empty, $D$ exchanges $V,L$ under conjugation,
  and there are at most two vertices by transitivity. Supply
  one image on each there for $O(m)$ bits altogether. In a
  component meeting $I$, every vertex meets $I$. Indeed if
  a vertex $A$ misses $I$, then $DA$ misses it as well and
  $D^2$ fixes both sets pointwise. For $i\in A$ the second
  transport law reads $DLi=E V D i$. The left side is fixed
  by $E$, so $DLi=V D i$. Together with the first law this
  makes $DA$ a whole vertex, and $A\cup DA$ a union of
  components, a contradiction. Thus the supplied restriction
  seeds every required transport.

## Linear excess in one packet

The excess $t$ can grow linearly on actual passes, even at $g=1$.
Take $r$ copies of the eight names $0,\ldots,7$ indexed cyclically
by $j=0,\ldots,r-1$. Use
$$
 D=(0\,1\,2),\qquad V=(2\,1\,3)
$$
independently on each copy, with other sites fixed. For $u$ use
$(0\,7\,3\,4),(2\,6)$ in each copy, and one additional cycle
$1_0,5_0,1_1,5_1,\ldots,1_{r-1},5_{r-1}$. Set $C=u^{-1}D$.
It moves from $0_j$ through $5,1,6,2,4,3,7,0$ in copy $j-1$,
so is full. Since $c(u)+c(D)=8r+1$, $u\le C^{-1}$.
Let $S$ list the long $u$ cycle first and then the blocks
$3,4,0,7,6,2$ in decreasing copy order. Its cuts are at
$5_{r-1}$ and all $7,2$ sites. On each copy $H$ has cycles
$(1\,3\,2)$ and $(4\,7\,6)$ and two fixed points. They are
noncrossing in $S$, since the two parts of each copy surround
all higher copies. Thus the packet test applies.

Per copy there is one vertex on $0,1,2,3$ and four singleton
vertices, all in separate components. On the four-site component,
the $D$ singleton kills the letter of the $V$ triple, then the
$D$ triple kills the other letter. The singleton components pass
as well. There is one packet, so the component tree and group
conditions suffice. Each four-site component has two $X$ cycles
giving $t=r$. This illustrates the difference between counting
by the total excess and counting by the excess within components.

[Checks of the word propagation, tree, rotations and both recoveries](verify_packet_component_tree.py)
