# Two switch choices on a tree of the one-involution mother

Take a transitive action of $\Lambda=\langle b,v\mid b^2=1\rangle$
on $2q$ names with $B$ fixed-point-free. On collapsing the $B$ pairs
write $V,W,D$ for the three systems of turns given by the
[returns of $v,bv,bv^{-1}bv$](commutator-returns-after-deleting-the-half-turn-forest.md).
There are $q$ four-ended vertices. Each family uses every edge once,
and the three matchings at each vertex are distinct. Write $a,w,d$
for the three circuit counts and put
$$
                  \delta=a+w+d-q-3.
$$
Use all circuits for these counts even when some of the relations
are omitted. The comparison with all returns has $\delta=1$.
The half-turn comparison with two omissions has $\delta=0$.

For a family $F$ form a graph $G_F$ whose vertices are its circuits.
Each $B$ pair gives an edge between the circuits using its two turns,
possibly a loop. All three graphs are connected. Write $\rho_F(X)$
for the graphic rank of the edges $X$ of this graph, that is, the
number of vertices minus the number of components including isolates.

Choose a spanning tree $S$ of $G_V$ and **partition it freely**
as $S_W\sqcup S_D$. For actions with this choice possible and
$$
           \rho_D(S_W)+\rho_W(S_D)-\delta\le k,                     \tag{1}
$$
the number of simultaneous conjugacy classes is at most $C^q k!$.
The roles of the families may also be permuted. This includes an
exponential estimate when the minimum left side is $O(q/\log(2q))$.
There is no need to specify the abstract graphs or the tree in
advance. In particular a large tree may be cheap on two different
subsets for two different reasons.

There is an exact parameter no greater than (1). It permits further
switches and uses the rank of a single matrix $L^2+L$. We give
the formula, including the extra restriction from normal generation,
below.

## Joining the circuits

At every vertex of $S_W$ use the $W$ turn, and on $S_D$ use the
$D$ turn. Elsewhere use $V$. This gives one closed tour, since
each tree switch joins two different $V$ circuits at that stage.
In the resulting double occurrence order, the pairs of visits at
the vertices of $S$ are noncrossing. Removing any edge from the
tree separates the original circuits into two classes. The two
passes through this switch are exactly where the tour crosses
between the classes.

Erase both occurrences of every tree vertex, joining the adjacent
arcs as in the tour. Write $T$ for the remaining vertices,
$t=|T|=q-a+1$. When $t>0$ we have a single tour on $t$ pairs of
visits with two complementary alternative turns at each pair.
Let $w',d'$ count the circuits of those alternatives, initially
using $W,D$ respectively at $T$. Then
$$
          w'\ge w-\rho_W(S_D),\qquad d'\ge d-\rho_D(S_W).
$$
Indeed the old $W$ circuits are switched only on $S_D$. Every
component of this subgraph of $G_W$ gives at least one circuit.
Afterwards all tree vertices just follow the tour, so no circuit
can disappear on erasing them. The other inequality is identical.
Consequently
$$
               e=t+2-w'-d'\le \rho_D(S_W)+\rho_W(S_D)-\delta.       \tag{2}
$$
When $t=0$, take both remaining circuit counts to be one on the
empty tour and $e=0$. The same proof applies.

One may now exchange the roles of the two alternative turns
independently on **any subset of $T$**, recompute $w',d'$ and
minimize $e$. Only the original choice is needed for (2).

## Counting at a given defect

The double occurrence orders with two such complementary alternatives
and $e\le k$ number at most $C_0^t k!$ up to choices of origin and
direction absorbed in the constant. Here are the details for turns
which can reverse direction.

Read the $w'$ circuits as cyclic vertex lists. Pair the two visits
to each of the $t$ names to make an edge between lists. Its four
ends of arcs are in two pairs at the two visits. The $d'$ turns
specify a bijection between the two pairs, one bit per edge. This
is a connected signed rotation with $w'$ vertices, $t$ edges and
$d'$ boundary circuits, using just the cyclic lists and bits.
The unused third matching recovers the original tour.

Contract a spanning tree of the lists. To contract an edge between
distinct lists reverse one list if necessary and splice them using
the specified correspondence of arcs, removing the two visits.
This preserves all boundary circuits, with an empty list contributing
one circuit. To undo this, store the ordered tree with the gaps for
all surviving ends in its traversal, and local reversal bits. Its
count is exponential by the parenthesis code and a composition of
the gap sizes. The resulting single list has $t-w'+1$ pairs.

The graph on boundary circuits joined by the two sides of each
remaining edge is connected, since the adjacent gaps on the list
are joined across that end. Delete a spanning tree of this graph,
splicing the two different circuits at every deletion. This leaves
one circuit and $e\ge0$ pairs on the list. Record their pairing
and bits at cost at most $4^e e!$. To reverse the deletions,
record the missing ends as points in the gaps along the single
circuit and their noncrossing pairing there. Indeed each insertion
splits a current circuit into two intervals closed separately.
Later insertions lie within one of them, giving the noncrossing
property recursively. The split determines the correspondence
of the inserted ends. The empty list uses a single circular gap.
These records are exponential apart from the displayed factorial.

To restore the original tour put the erased occurrences in its gaps,
give their noncrossing pairing and the local choices of turns.
At each vertex bounded data identify incoming and outgoing ends
and which names they represent. Thus the tour and these bits give
$B,V$ up to simultaneous renaming. This proves the stated bound,
including the option of minimizing $e$ over the extra switches.
The case $t=0$ needs just the noncrossing pairing and local choices.

## A rank formula using one order for every choice

Use binary matrices. For a fixed $S$ first join the circuits by
$W$ at **every** tree vertex, keeping the natural direction. The
interlacement matrix, with a one for two alternating pairs of
occurrences, has block form
$$
              J=\begin{pmatrix}0&C\\C^\top&Q\end{pmatrix}
                      \qquad(S,T).
$$
In the following formula keep this same order regardless of the
partition. Write $P$ for the diagonal selector of $S_D$ on $S$,
$Z$ for the diagonal selector of the extra switches on $T$, and
$$
            H=I+C^\top C,\qquad L=Q+C^\top P C+Z .
$$
Then
$$
         w'=1+\operatorname{null} L,\qquad
         d'=1+\operatorname{null}(I+L),\qquad
         e=\operatorname{rank}(L^2+L).                              \tag{3}
$$
So optimizing (3) requires no search over new orders once the tree
is fixed.

To prove this, colour the arcs of the original tour by bits. An
even subgraph has the same change $x_i$ in colour at both visits
to $i$. Conversely the changes determine such a colouring up to
one constant. At $i$ the difference between the colours just after
the first visit and just before the second is $(Jx)_i$, by counting
the intervening changes. For the colouring to be constant on each
circuit, the condition at $i$ is
$$
 \begin{array}{c|c}
 \text{choice of turn}&\text{equation}\\\hline
 \text{follow the tour}&x_i=0\\
 \text{other directed turn}&(Jx)_i=0\\
 \text{join the incoming ends}&(Jx)_i+x_i=0 .
 \end{array}
$$
For either system after joining the tree this gives
$x_S=P C x_T$. Substitution on $T$ gives $L$ for the first and
$I+L$ for the second. Dimensions give the first two identities.
The kernel of $L^2+L$ is the direct sum of the two kernels,
by decomposing $x$ there as $(I+L)x+Lx$. This proves (3).
For a permutation of family roles one may instead work directly
with the resulting shortened tour. Use its interlacement matrix
plus a diagonal indicating where the first alternative joins
incoming ends. Formula (3) with that $L$ still applies.

## The constraint from the point stabilizer

Return to the original order of family names. In coordinates
$(x_S,x_T)$ the three circuit spans modulo the constant are
$$
 \mathbb F_2^S\oplus 0,\qquad
 0\oplus\ker Q,\qquad
 \{(Cy,y):y\in\ker(Q+H)\}.
$$
These follow from the same three equations before erasing anything.
When the returns normally generate the stabilizer, even with some
omissions, their binary vectors span the entire cycle space.
Indeed a nonzero linear functional on cycles vanishing on all
returns would give a nontrivial homomorphism of the stabilizer to
$C_2$ killing every imposed word. Thus
$$
       \ker Q+\ker(Q+H)=\mathbb F_2^T,\qquad
       \ker Q\cap\ker(Q+H)=\ker H,\qquad
       \operatorname{null}H=\delta.                                \tag{4}
$$
For the middle equality, if $Hx=0$ then $Qx=(Q+H)x$ is orthogonal
to both kernels by symmetry, hence zero. The last equality follows
by counting dimensions. In fact with all returns, spanning is
equivalent to $\operatorname{null}H=\delta$ since the common kernel
is always contained in $\ker H$ and has dimension at least $\delta$.

In the two-omission comparison $H$ is invertible and
$$
             QH^{-1}Q=Q,\qquad
             Q^2+Q=Q C^\top (I+CC^\top)^{-1} C Q .
$$
The first identity holds on each summand in (4), and the second
follows by multiplying out the inverse formula for $H$.
For the all-returns comparison (4) gives the same projection on
the quotient by the one-dimensional common kernel, using the
induced nonsingular form in place of $H$.

This distinguishes the rank controlled by normal generation in (4)
from the rank that costs a factorial in (3). For a general action
we have no sublinear estimate on the minimized rank in (3).

[Direct checks on the three sets of returns and the two switch choices](verify_one_involution_tree_switches.py)
