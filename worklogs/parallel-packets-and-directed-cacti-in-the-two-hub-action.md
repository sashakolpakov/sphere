# Parallel packets and directed cacti in the two-hub action

Use rightmost-first composition in the [two-hub test](two-hub-rotations-in-the-four-return-mother.md).
On $m$ sites let $P,Q$ be a transitive plane pair in **product**
convention,
$$
                 c(P)+c(Q)+c(PQ)=m+2.
$$
Use an arbitrary permutation $\sigma$. On $n=2m$ sites $a_i,b_i$
take $G$ exchanging the two copies, $v=(P,Q)$, and set
$$
 F=Gv,\qquad \gamma=G,\qquad \tau=(\sigma,\sigma),\qquad L=G\tau .
$$
Thus $p=1$, $q=Lv$ and $u=L$. As $L$ commutes with $G$, both hub
plane conditions reduce to the given plane pair. Indeed
$c(F)=c(PQ)$ and $c(G)=m$. Also
$c(L)=c(\sigma^2)$ and $c(Lv)=c(P\sigma Q\sigma)$. The remaining
cycle condition is
$$
       c(P)+c(Q)+c(\sigma^2)+c(P\sigma Q\sigma)=2m+2.             \tag{1}
$$

Write $s_i=B_{a_i},t_i=B_{b_i},h_i=t_i s_i^{-1}$, using the hub lists
$A,B$. The first group equation forces $A_j=B_{Gj}$, and the second
becomes
$$
          s_{P^{-1}i}=h_{\sigma i}t_i,\qquad
          t_{Q^{-1}i}=h_{\sigma i}^{-1}s_i.                     \tag{2}
$$
Pin one $s_i$ to remove common right translation. The pinned group
always maps onto $C_2$ by setting $s_i=1$ and $t_i$ equal to a
common involution.

We prove two statements.

* When (1) holds and the pinned group is exactly $C_2$, these
  triples up to renaming transfer to unmarked spheres at size $96m$
  with at most exponential ambiguity.
* When $P,Q$ come from a tree of parallel edges as defined below,
  the condition on the pinned group has an exact criterion in terms
  of directed cycles. In this case (1) limits the number of passing
  triples up to renaming to $C^m$ for an absolute $C$, **without**
  requiring $\sigma$ to be an involution.

## The transfer for an order-two group

In the [two layers of the hub construction](two-hub-rotations-in-the-four-return-mother.md#construct-the-two-layers)
the permutations $U,X,Y$ have $12n$ sites and the four cycle counts
sum to $12n+4$. The square rows there give the pinned group (2)
by reversible substitutions. To apply the transitivity argument use
rational coefficients. The group $C_2$ has no nonzero character to
the additive rationals. Thus before pinning the only vectors in the
square kernel are the constants. All four connectivity tests in
the [square argument](two-hamilton-cycles-in-the-four-return-mother.md#why-test-3-supplies-the-joint-transitivity-conditions)
still hold. Indeed functions on $(U,X)$ or $(UY,X)$ orbits solve
the rows, and the rows
$$
                  x_i-x_{Ui}+x_{Yi}-x_{UYi}
$$
sum to zero over the $Y$ pairs of any $(U,Y)$ orbit. There is just
one row dependency. The replacement $U,Y\mapsto UX,XYX$ gives the
fourth test. Hence the required plane equalities hold, and
[integration of the square labels](two-hamilton-cycles-in-the-four-return-mother.md#from-first-returns-to-the-three-tests)
identifies the six-return quotient of the stabilizer with $C_2$.

Let $H$ be that point stabilizer in the free mother and $K$ the
normal closure in $H$ of the based first returns. Take the action
on cosets of $K$, doubling the degree. Every return at every site
lifts with the same length since all its based conjugates belong
to $K$. The lifted based returns include the original ones with
both choices of access sheet. Their normal closure in $K$ is the
whole of $K$, since the original $H$-conjugations decompose into
the two cosets of $K$ followed by $K$-conjugations. Thus the
[six-word transfer](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
gives a sphere with $2\cdot 24n=96m$ tetrahedra.

There are at most 48 choices for the colour and shore reading.
The original action is the quotient by a commuting involution
on the lift. Its choice costs at most $24n$ images of one site
by transitivity. Then the hub role colours recover $F,G,\gamma,\tau$
up to renaming. Marking the two copies $a,b$ recovers $P,Q,\sigma$,
since $G$ gives their registration. All costs together are exponential.

## A tree of parallel edges

Start with a bipartite tree of $r\ge1$ edges, with cyclic orders
at each vertex. Replace each edge $e$ by a nonempty packet
$i_1,\ldots,i_k$, with total size $m$. On the first shore use
the packets in their prescribed order, listing each forwards,
and on the second use the packets at that vertex, listing each
backwards. The resulting permutations are $P,Q$. Write $[i]$
for the packet containing $i$ and $J$ for the permutation cycling
each packet forwards. This gives a connected plane pair, by
successive insertion of parallel edges, and $c(P)+c(Q)=r+1$.

Build the directed multigraph on the $r$ packets with one arc
for each site,
$$
                        [i]\longrightarrow[\sigma^{-1}i].
$$
Loops and repeated arcs are allowed. Every indegree equals its
outdegree. The pinned group (2) is $C_2$ **if and only if** the
arcs partition into simple directed cycles of which just one is
odd and the following incidence graph is a tree. Take the packets
and the directed cycles as vertices, joining each cycle to the packets
it visits once each. A loop is a simple cycle of length one.

For example if $\sigma$ pairs all but one site and the pairs give
a tree on the packets, the directed cycles are one loop and a
two-cycle for each tree edge. Packets of size two except for one
singleton give the path case. Its path orders alone would allow
factorially many choices before (1).

### Reducing the nonabelian words

Inside a packet, for $j<k$, the equation at $i_j$ for $t_{i_{j+1}}$
and that at $i_{j+1}$ for $s_{i_j}$ imply
$h_{\sigma i_j}=h_{\sigma i_{j+1}}$. Write this common element as
$H_e$, including for a singleton. Thus $h_i=H_{[\sigma^{-1}i]}$.

For each edge keep the two values $s_{i_k}$ at its first end and
$t_{i_1}$ at its second. Denote them by $z_{p,e},z_{q,e}$, with
$p,q$ here denoting the two vertices of that edge. The remaining
external relations say
$$
      z_{p,\operatorname{prev}_p(e)}=H_e z_{q,e},\qquad
      z_{q,\operatorname{prev}_q(e)}=H_e^{-1} z_{p,e}.
$$
The walk crossing each edge and taking the predecessor at the new
vertex is a single cycle on the ends of a tree, by deleting leaves.
Thus one initial value determines all others. A solution is
obtained by choosing one value per vertex with $z_p=H_e z_q$ on
each edge, possible by the tree. It follows that all the retained
values at each vertex equal that vertex value.

Within packet $e$, start with $s_{i_k}=z_p$ and read backwards
using $t_{i_j}=h_{i_j}s_{i_j}$ and
$s_{i_{j-1}}=H_e t_{i_j}$. The last condition $H_e t_{i_1}=z_p$
closes the list. Thus after pinning $s_{i_k}$ on any chosen
edge the exact presentation on $H_e$ has one word per packet,
$$
                  \prod_{j=1}^k H_e H_{[\sigma^{-1}i_j]}=1.      \tag{3}
$$
Every step above reconstructs the eliminated names and relations.

When the incidence graph in the criterion is a tree, root it at
the odd cycle. In a terminal even cycle all packets except the one
toward the root have just one remaining outgoing arc. Their rows
in (3) set successive values to inverses. The factor at the parent
packet from this cycle is then one. Delete the cycle and these
packets. At the end the odd cycle alone gives successive inverses
and one generator of order two.

### Necessity from the determinant

The exponent determinant of (3) must have absolute value two.
Expanding by multilinearity of rows selects one outgoing arc
$e\to f(e)$ per packet, giving rows
$\mathbf e_e+\mathbf e_{f(e)}$. Peel the noncyclic vertices of this
functional graph by expanding their columns, each time using a
diagonal one. A cycle of length $k$ contributes $1-(-1)^k$,
also for a loop. Thus the determinant is a sum of nonnegative
integers. Precisely one selection contributes. It has a single
odd cycle $C_0$ and all other vertices flow to that cycle.

In particular the multigraph is connected and thus strongly
connected by its equal indegrees and outdegrees. Every odd simple
directed cycle extends to such a selection by using arcs decreasing
the distance to that cycle. Consequently $C_0$ is the unique odd
simple directed cycle, with a unique selection of the other outgoing
arcs leading to it.

Remove its arcs. Each remaining component is again strongly connected
and has only even directed cycles. It has a vertex colouring by
parity with each arc changing the colour, by parity of directed
paths from a root. Indeed appending the same directed return path
to any two such paths gives two closed walks, both even. If a
component met $C_0$ at two or more vertices, consider two successive
contacts along $C_0$. The intervening segment, closed by a simple
directed path in that component, gives a simple cycle distinct from
$C_0$ since the segment has no internal contact. Thus the segment
length has the parity of the colour difference. Summing these
parities around $C_0$ gives a contradiction. Hence each remaining
component meets $C_0$ in at most one packet.

Decompose the remaining arcs into simple directed cycles, possible
by the degree equalities. Add them starting from $C_0$, each meeting
at least one old packet, until the whole graph is obtained.
Give each new packet its outgoing arc along the cycle on which it
first appears. This produces the unique selection. If an added cycle
meets at least two old packets, choose a contact of maximum distance
along the selection to $C_0$. It is outside $C_0$ since the added
cycle meets $C_0$ at most once. Change this packet's outgoing arc
to follow the added cycle until the next old contact. This contact
cannot flow back to the first one, by the distance choice. The
result is a second selection, impossible. Thus each added cycle
meets exactly one old packet. This proves the tree criterion.

## The order bound

Take the cycle decomposition from the criterion and name its arcs
by their sites. Let $\sigma_0^{-1}$ carry each arc to the next one
in its directed cycle. Then $[\sigma_0^{-1}i]=[\sigma^{-1}i]$, so
$\sigma=\sigma_0\phi$ for a permutation $\phi$ within packets.

The pair $J,\sigma_0$ has tree incidence. It therefore has at most
exponential inventory up to simultaneous renaming, by recording a
rooted ordered tree with the cyclic orders at its vertices. Its
second permutation has $d=m-r+1$ cycles. Multiplying it by $\phi$
uses exactly $b=|\phi|$ joins, where bars denote transposition
length. Indeed choose a shortest word for $\phi$ consisting of
transpositions within packets. In a packet their edges form a
forest on its incidences. Replacing each packet star of the
incidence tree by this forest on its neighbours gives a forest,
as is seen by completing each local forest to a tree. Thus every
transposition joins distinct cycles. The initial single odd cycle
remains the only odd one. Consequently
$$
               c(\sigma)=d-b,\qquad c(\sigma^2)=2d-2b-1.
$$

The permutation $K_0=J\sigma_0J^{-1}\sigma_0$ is a full cycle.
Take two copies of the sites and use $J,J^{-1}$ on them respectively.
Use also the permutation applying $\sigma_0$ and changing copy.
These two permutations have connected incidence. In fact their
projection to the original tree is locally onto, and the unique odd
cycle on the second shore has just one vertex over it. Thus every
component contains that vertex. The doubled incidence graph has
$2r+2d-1=2m+1$ vertices and $2m$ edges, so it is a tree. The product
is full and its square on the first copy is $K_0$.

Write
$$
 P=R J,\quad Q=B J^{-1},\quad K=J\sigma J^{-1}\sigma,
 \qquad B'=(J\sigma)B(J\sigma)^{-1}.
$$
Here $R$ rotates first slots at the first vertices and $B$ rotates
last slots at the second vertices. Thus $|R|+|B'|=r-1$. By (1),
$$
       r+2b=c(P\sigma Q\sigma)=c(RB'K)
          \le c(K)+r-1\le (1+2b)+r-1.
$$
The last inequality uses
$$
                 K=(J\sigma_0)\phi(J\sigma_0)^{-1}K_0\phi .
$$
All steps attain equality. In particular right multiplication
$K_0\mapsto K_0\phi$ splits only, so $\phi$ has at most $4^m$
choices by noncrossing prefixes of the full cycle or its inverse.
Now $K$ is known. Left multiplication first by $B'$ and then by
$R$ splits only, giving at most $4^m$ choices at each stage by the
same bound on individual cycles. This recovers $\sigma,P,Q$ and
proves the exponential estimate. In particular the factorial path
orders in the group test are removed by the joint cycle condition.

[Checks](verify_parallel_packet_cacti.py) compare the determinant,
cycle criterion and product equalities, and verify the elimination
on noncommuting assignments in the symmetric group on three letters.
