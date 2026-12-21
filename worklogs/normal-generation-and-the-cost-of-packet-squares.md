# Normal generation and the cost of packet squares

The [two matching rules](two-closure-rules-for-a-flag-mother-matching.md)
can require linear cost even on passing flag actions. This includes
the optimum over all ordered lists of
[triangles and squares](ordering-vertex-residues-and-splitting-their-links.md#processing-each-adjacency-once).
The obstruction uses ordinary generators of several quotients of
the same packet group. It allows a local calculation to use an
arbitrary product of returns around a vertex.

## The group inequality

Use the flag mother with $N$ packets and $v$ vertex residues. Work in
the simplicial case. Let $Q$ have one node per packet and one edge per
face, and put $F=\pi_1(Q)$, a free group of rank $N+1$. Write $e=N+v$
for the number of original edges. For an original edge $a$, the
packets and faces containing $a$ form a cyclic subgraph of $Q$.
Denote its return by $w_a$, based anywhere using a path to that
subgraph. For a vertex $x$ let $Q_x$ be the analogous subgraph on
the packets and faces containing $x$. Its plane rotation has one
face circuit $w_a$ for each $a$ incident to $x$.

Given a set $L$ of original edges define
$$
              G_L=F/\langle\!\langle w_a:a\notin L\rangle\!\rangle .
$$
The normal generation test is $G_{\varnothing}=1$. Write $d(G)$
for the least number of ordinary generators of a group. Write
$X(L)$ for the vertices incident to $L$ and $n_x$ for the number
of packets meeting $x$. Let $\delta$ denote the minimum cost of
the two matching rules. Then
$$
                d(G_L)\le\delta+|L|+\sum_{x\in X(L)}(n_x-1).       \tag{1}
$$
For sets $L_1,\ldots,L_q$ with pairwise disjoint $X(L_j)$ this gives
$$
                  \sum_{j=1}^q d(G_{L_j})\le q\delta+5N.           \tag{2}
$$
Indeed $\sum_x(n_x-1)=4N-v$ and $e=N+v$. The inequalities apply
without assuming the full normal generation test. Even $L$ empty
is allowed in (1).

## Reading the free group from the angle order

An angle joins two original edges at a vertex of their common
face. The graph $A$ has the $2e$ edge ends as nodes and the known
angles as links. The graph $D$ identifies the two ends of each
edge. Take optimal initial marks $S$. Since the rules preserve
the components of $D$ and the full graph is connected, a spanning
tree $T_D$ of $D$ is available among the marks. Its links form
a forest in $A$ too. Extend them to a maximal forest $T_A$ in
$A(S)$. Then $|T_A\setminus T_D|=\delta$. Start with $T_A$.
Recover the other marks by paths at their vertices, and then
continue with the witnessing order.

We will generate $F$ itself by a list of the following form.

* At most $\delta$ unrestricted elements.
* One conjugate of a return or its inverse per original edge.
* At most $n_x-1$ loops from $Q_x$ per vertex $x$, individually
  based by arbitrary paths.

Here are details in the free groupoid of walks on $Q$. Write
products in traversal order and use a superscript $-1$ to reverse
a walk. For each $a$ choose a packet $T_a$ on its return cycle.
Remove one face crossing of this cycle to get a tree. For every
incident packet $T$ let $p_{aT}$ run along that tree from $T_a$
to $T$. We will use paths
$$
                           h_{aT}=s_a p_{aT}
$$
from a common base packet, choosing one initial path $s_a$ to
each $T_a$. For a face crossing $f:T\to U$ and an edge $a$ of
that face set
$$
                       z_{af}=h_{aT} f h_{aU}^{-1}.
$$
This is trivial on the tree of the return. At the omitted crossing
it is a conjugate of the return, up to orientation. Supply this
one element for each $a$.

For edges $a,b$ of a packet set
$$
                    u_{ab,T}=h_{aT} h_{bT}^{-1}.
$$
For an angle of the face $f$ its two readings satisfy
$$
                   u_{ab,T}=z_{af}\,u_{ab,U}\,z_{bf}^{-1}.          \tag{3}
$$
Now root $T_D$ at an edge $a_0$, take $T_{a_0}$ as base packet
and put $s_{a_0}=1$. When a tree angle leads from $a$ to $b$,
choose one side $T$ and set $s_b=s_a p_{aT}p_{bT}^{-1}$. This
makes $u_{ab,T}=1$ there. Supply one reading at each of the
$\delta$ remaining forest angles. By (3) both readings are
now generated at all angles of $T_A$.

For a packet step the known path in $T$ gives the new reading
by multiplication, since consecutive $h$ terms cancel. For a
vertex step take a path at $x$ through known angles from $a$ to
$b$. Take one packet reading at each angle and multiply them in
order. Multiply by the inverse of the desired reading. This is
a loop based by $s_a$ from $Q_x$. In fact the inner $s$ terms
cancel, and each $p_{cT}$ that remains stays in the return at
some edge $c$ incident to $x$. Supply that one loop, so the
desired reading is generated. In either case use (3) as well.

Every vertex step uses a link redundant for forest rank at $x$.
The total number of these steps, including the recovery of marks
outside $T_A$, is at most the cycle rank of the full angle graph
at $x$. That graph is the plane dual of $Q_x$, hence has cycle
rank $n_x-1$.

Finally all $u_{ab,T}$ are generated, including those for opposite
edges by a two-step path. In each packet choose any one edge $a(T)$,
using $a_0$ at the base. For every crossing $f:T\to U$ take an
edge $a$ on its face. The list generates
$$
 h_{a(T)T}\,f\,h_{a(U)U}^{-1} =
       u_{a(T)a,T}\, z_{af}\, u_{a a(U),U}.
$$
These words telescope around any based walk, with the base path
equal to the identity. This proves ordinary generation.

In $G_L$ all the supplied edge returns outside $L$ vanish. For
$x\notin X(L)$ every face circuit of $Q_x$ vanishes. The face
circuits normally generate the group of a connected plane graph.
For instance pin its tree, then successively solve the remaining
edges by taking leaves in the complementary dual tree. Hence every
supplied loop from such a $Q_x$ vanishes regardless of its base
path. This proves (1). This use of normal generation is local.
There is no assumption that the original returns generate $F$
as an ordinary subgroup.

## Applying the simultaneous quotients

Use the [existing simultaneous return quotients](recovering-dual-graphs-from-short-ordered-cycle-bases.md)
from the [disjoint-support construction](../many-nonlocal-face-pairings.md#a-sphere-with-many-high-rank-disjoint-knots).
The input facts needed here are the following. For every $t$ there
is a simplicial passing action of size $N=\Theta(t)$ with $t$
vertex-disjoint sets $L_j$. Each $G_{L_j}$ admits the quotient
$$
 \langle a,b_1,\ldots,b_t\mid
               a b_i a=b_i a b_i\ \ (1\le i\le t)\rangle .
$$
The common letter $a$ is killed on restoring the missing returns,
which then kills every $b_i$. The cited family has trivial full
return quotient, as required.

For the ordinary rank calculation map $a$ to the reflection with
zero translation and $b_i$ to that with translation the $i$th
unit vector in $\mathbb F_3^t\rtimes C_2$, using negation. The
two braid words have translations $-e_i$ and $2e_i$, so the map
is well defined and is onto. After choosing one reflection from
a generating list, multiply each other reflection by it. The
remaining translations must span all $t$ dimensions because the
chosen reflection only negates them by conjugation. Thus each
$d(G_{L_j})\ge t+1$, and (2) forces
$$
                   \delta\ge t+1-5N/t=\Omega(N).
$$

By the exact ordered-cycle test, even allowing squares one cannot
always obtain $N+1-o(N)$ positive steps. This also rules out
a uniform sublinear deficit by that test after subdivisions of
linear size retaining these disjoint supports and quotients.
The [linear-size transfer](../many-nonlocal-face-pairings.md#transfer-from-arbitrary-sphere-inputs)
keeps all these quotients when adjoining a size-$t$ sphere input,
with polynomial inverse multiplicity. Thus this linear-cost
sector can carry every such input.

The obstruction concerns the two rules. It supplies no lower
bound on the number of actions.

[Free-word and quotient checks](verify_packet_square_obstruction.py)
