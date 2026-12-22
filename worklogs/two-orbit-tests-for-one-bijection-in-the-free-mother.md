# Two orbit tests for one bijection in the free mother

Use the [connected matching comparison](connecting-both-projections-of-a-strict-matching.md)
in $F_3$. Write $P,R,Q$ for the three permutations of $2m$
names, with $Q$ a perfect matching. Write $c$ for cycle count
including singletons. Products act rightmost first. Assume
$$
             c(P)+c(R)=m+2,\qquad c(RP^{-1})=m
$$
and that the three pairs are connected plane, meaning transitive
with $c(U)+c(V)+c(VU^{-1})=2m+2$. Require also that $PQ,RQ$ are
connected plane. The last property follows from the other conditions
and full binary rank of the positive words, hence holds at every
group pass. Indeed an orbit function $u$ for $PQ,RQ$ satisfies
$u(Pi)=u(Ri)=u(Qi)$. The differences $u(i)+u(Qi)$ have zero sums
on every $P,R,Q$ cycle. Full rank forces them to vanish, so $u$
is constant. Also $c(PQ)+c(RQ)=m+2$ and the difference permutation
is unchanged.

Consider two bipartite graphs on cycles. Each has an edge named $i$
for each of the $2m$ sites.
$$
\begin{array}{c|cc}
 &\text{left end of }i&\text{right end of }i\\\hline
 S_0 &[i]_P &[i]_R\\
 S_1 &[i]_{PQ} &[i]_{RQ}
\end{array}
$$
The same $m$ pairs $\{i,Qi\}$ of edges occur in each.

**Generation rule.** Start with any $k$ pairs. Add a pair if
**one** of its two edges has ends in the same component of the
previous edges on **either** graph. Equivalently the two slots
are already in one orbit of that graph's vertex rotation and
the transpositions joining the previously identified slots.
Repeat to exhaustion. Let $g$ be the least number of initial
pairs that suffice to obtain all $m$.

**Bound.** The number of simultaneous conjugacy classes with
$g\le k$ is at most
$$
                              C^m k! .                           \tag{1}
$$
This also holds for named matchings at fixed $P,R$ by enlarging
$C$. In particular $k=O(m/\log(2m))$ gives exponential growth.
Both graphs can be used in the same generation, with no
prescribed order. No uniqueness of a tree or sign hypothesis
on its determinant expansion is needed.

## The only unknown is an equivariant bijection

Specify two transitive pairs on disjoint sets $L,H$ of $2m$
slots, one copy $(P,Q_L)$ of $(P,Q)$ and one copy $(R,Q_H)$ of
$(R,Q)$. Specify each up to renaming and use fixed representatives.
These choices cost $O(m)$ bits. For completeness a connected plane
rotation with a matching can be recorded by a rooted ordered
spanning tree, the numbers of remaining slots in its corners
and a noncrossing matching of those slots in the single cycle
after the tree joins. The tree, numbers in unary and parentheses
all have linear size. For a single vertex use one corner. The
noncrossing assertion follows also from the split calculation below.

The missing data are just a bijection
$$
                  b:L\longrightarrow H,\qquad bQ_L=Q_H b .
$$
Identifying $i$ with $b(i)$ puts all three permutations on $L$.
Each match of one left slot to one right slot therefore forces a
second match. Give the $k$ initially matched edges of $Q_L$ and
$Q_H$, their bijection and one bit per edge for the alignment.
This costs at most $\binom{m}{k}^2 k!2^k$ possibilities. A smaller
generating set may be enlarged to size $k$ when $k\le m$.

On $L\sqcup H$ use the two known permutations
$$
 \rho_0=P\sqcup R^{-1},\qquad
 \rho_1=PQ_L\sqcup (RQ_H)^{-1}.
$$
The two graphs above use precisely these rotations, with the
**same** transpositions $(i\,b(i))$ in each. On a partial
bijection, multiply each rotation on the right by the known
transpositions, leaving all other slots fixed by the multiplier.
Thus the decoder knows both current permutations at all times.

## Parallel recovery

In either graph any transposition joining components merges two
current cycles. After all $2m$ transpositions the cycle count is
$m$, since the square of the final permutation on the left slots
is conjugate to the difference permutation or its inverse.
The $m+1$ component joins from the initial $m+2$ vertices already
account for all merges. Thus in **any** order every internal
edge splits a cycle.

Take all eligible pairs at once, then iterate in layers.
Monotonicity gives the same closure as adding pairs one at a time.
In each eligible pair choose a single witnessing edge and graph.
All witnesses selected on a given graph form disjoint noncrossing
chords of its current cycles. Indeed processing two interlaced
ones first would force a merge on the second.

For the first layer mark all slots. For each later layer mark the
slots of the preceding layer, including all forced mates. Each
chosen chord has a mark on both closed arcs of its current cycle.
Before the preceding layer its ends were in distinct components,
hence distinct cycles, by the all-eligible rule. An unmarked arc
would give the same directed path before the preceding layer,
since only arrows leaving marked slots have changed.

On each graph separately, read the selected chords on the marked
cycles by the [marked chord code](tight-chains-of-prefixes-in-the-free-mother.md#coding-noncrossing-splits-using-the-marks).
Read both lists before changing the permutations. Each chord
supplies one value of $b$ and hence a whole pair. Take their
union, update both permutations and mark the layer. A flag per
layer suffices to stop. The decoder never needs to recognize
eligibility from the unnamed data, or to align two independent
lists of newly recovered pairs.

Here are details of the cost, including the transpositions
recovered for free. For a cycle of length $l$ with $a$ marks,
split by $j$ chosen chords into cycles of sizes $s_i$, the cited
code costs
$$
              O\left(a+1+j+\sum_i\log s_i-\log l\right)
$$
bits. Only cycles with marks are queried, and total marks on
the two graphs are $O(m)$. The logarithmic difference is the
change in the sum of logs of cycle sizes when the chosen chords
are processed first. Each other split, including a split during
initialization, has change at least $-1$ in base two. A merge of
cycles of sizes $p,q$ in components of sizes $u,v$ loses at most
$$
        \log p+\log q-\log(p+q)
             \le \log u+\log v-\log(u+v).
$$
These upper bounds telescope in the sum of logs of component
sizes. Thus the total of the charged differences is at most
the final cycle potential plus the initial component potential
plus $O(m)$, all linear. This proves (1). For fixed named $P,R$
each decoded object has at most $2m$ possible labelings since a
single image fixes a conjugacy of the transitive pair.

## Two equivalent obstructions

One can compute $g$ on the common cycles of $D=RP^{-1}$.
On those cycles use directed edges
$$
      G_0:\ [i]\to[Pi],\qquad G_1:\ [i]\to[PQi].
$$
Each pair keeps its two sources and exchanges its two targets.
The same complementary tree argument as in the
[free group substitution](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md#a-group-substitution-and-one-missing-equation)
identifies the cycle space of $S_j$ with the cut space of $G_j$
over the binary field. Indeed every vertex star of $G_j$ has even
incidence at every vertex of $S_j$ by telescoping on the two
cycle lists, and both dimensions equal $m-1$.

Consequently an edge is internal in $S_j$ to the known components
exactly when it is a bridge among the remaining edges of $G_j$.
A cycle using that edge and otherwise known edges is precisely
a cut meeting the remainder in that edge alone. Thus $g$ is the
minimum number of pairs meeting every nonempty set of pairs
whose edges are bridgeless in **both** $G_0,G_1$. For necessity,
take the first pair removed from such a set. For sufficiency,
as long as any pairs remain there is a bridge on one of the graphs.

There is also a test using a single tree. For fixed exceptional
pair and tree in the [tree bijection](one-bijection-between-a-tree-and-its-complement-in-the-free-mother.md),
delete $d$ vertices from the path dependency digraph to leave
an acyclic graph. Then $g\le 1+d$. Use the exceptional pair and
those $d$ pairs initially. In the complementary tree of $S_0$,
the path for each omitted edge requires just the tree edges of
its predecessors, besides the exceptional edges. Here the two
dependency digraphs are transposes, since exchanging the two
corresponding edges in either tree preserves a tree exactly
when the complementary exchange does. The remaining dependencies
can therefore be processed in order. This recovers the
[unique tree bound](acyclic-bijections-between-a-tree-and-its-complement.md)
and allows feedback sets of size $O(m/\log(2m))$.

[Reconstruction, bridge and dependency checks](verify_two_orbit_closure.py)

## An unbounded separation on trivial quotients

Here is a family with $m=6t$, $t\ge1$, and $g=1$ where each graph
used alone needs at least $t$ initial pairs. This example uses
the connected test, without the additional strict-subset condition.

On six names numbered from zero take
$$
\begin{split}
 Q&=(0\,2)(1\,4)(3\,5),\\
 U&=(0\,1\,3\,4)(2)(5),\\
 V&=(0\,4\,5)(1\,2\,3).
\end{split}
$$
Use $t$ disjoint blocks with $(P,R)=(U,V)$ and $t$ with
$(P,R)=(UQ,VQ)$. On the disjoint union multiply **both** $P,R$
on the right by the same cycle through all copies of $0$.
This joins the respective cycles through $0$. On $PQ,RQ$ the
same operation joins the cycles through $2$. All four pairs
are connected plane within each block by direct cycle counts.
They stay connected, $D$ is unchanged and each of the four
vertex counts falls by $2t-1$, giving the required equalities.

The positive quotient is trivial even discarding both newly
joined words. In a block call the letters at $0,1,3$ respectively
$x,y,z$ with inverse letters at $2,4,5$. In a first-type block
the remaining words include $x^{-1},z^{-1},yx^{-1}z$.
In the second type they include $zz^{-1}y^{-1},yz^{-1},x^{-1}y^{-1}$.
Both lists kill the three letters.

In the graph of $U,V$, edge $4$ is parallel to $0$ and edge $3$
to $1$. Thus starting with the pair through $0$ gives all three
pairs. The graph of $UQ,VQ$ is $K_{2,3}$. Its edges $0,2$ have
a common left end and distinct right ends, and its edges $1,4$
and $3,5$ each meet the third right vertex or the other left
vertex. Hence with only $0,2$ known there is no further move.

In $S_0$ the blocks share only the two ends of $0$, and in $S_1$
only the two ends of $2$. Start with one pair $\{0,2\}$ anywhere.
On $S_0$ this gives the edge $0$ of every block, so all their
pairs $\{0,2\}$. The first-type blocks finish on $S_0$, and
the second-type blocks on $S_1$. For either graph alone there
are $t$ blocks of type $K_{2,3}$. Without an initial pair in
such a block, even supplying the whole outside can connect at
most the two shared vertices within that block. After adding
$\{0,2\}$ one is stuck as just checked. This proves the separation.
