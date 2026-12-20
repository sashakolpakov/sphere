# Tilted reflections on the doubled Schreier graph

The skew letters left by the [first reflected
fold](arbitrary-primitive-slopes-in-a-reflected-layer.md#the-two-swaps)
admit a direct model in the free mother $F(t,p,q)$ with returns
$t,p,q,pt,qt,qp^{-1}$. No Latin extensions or third class of names
are required. In the complete example below a shift by two gives
triviality in **every group** for every odd size. The double of a
bipartite graph also gives two independently chosen systems of
comparisons on a single rectangular array.

## The direct model

Take a nonempty set $D$ of darts with an involution $S$, including
possible fixed darts. The cycles of another permutation $U$ give
the vertices and the cyclic orders at them. Write $i(e)$ for the
vertex of $e$ and $j(e)=i(Se)$. Assume $U,S$ act transitively.
Give $e$ a label $b_e$ in a group, with
$$
                b_{Se}=b_e^{-1},\qquad b_e=1\quad (Se=e).
$$
As usual pin a spanning tree on the vertices, using pairs of darts
as edges. Fixed darts are ignored in that tree.

Use two positions $X_i,Y_i$ per vertex and an arrow
$u_e:X_{i(e)}\to Y_{j(e)}$ per dart. At $X_i$ the slots are $u_e$
in the order of $e$ in $U$ at $i$. At $Y_i$ they are $u_{Se}$
in the **reverse** of that order. Choose extra alternating walks
on these arrows. Traversing $u_e$ forward reads $b_e$ and backward
reads $b_e^{-1}$. Replace each slot by the list of occurrences of
its arrow in the extra walks, in opposite linear orders at the two
ends. Zero occurrences are allowed. The turns must be noncrossing
at every position in the resulting cyclic orders. Require the walk
products to force all the pinned labels to be one in every group.

For $d=|D|$ and extra length $L$ this test costs
$$
                            2(2d+L)                               \tag{1}
$$
tetrahedra. Indeed add $d_i:X_i\to Y_i$ at every vertex. For each
pair $e,Se$ use the base walk
$$
                   u_e\,d_{j(e)}^{-1}\,u_{Se}\,d_{i(e)}^{-1}
$$
and for each fixed dart use $u_e d_{i(e)}^{-1}$. These have total
length $2d$. Pin the $d_i$ and then one $u_e$ for every tree edge.
This is a tree in the doubled graph and the base walks impose exactly
the stated label rules.

To check the local rotations, first work with opposite orders at the
ends of every edge. The base turns at $X_i$ and $Y_i$ are stars
centred at $d_i$, with the leaves listed above. Give their centres
opposite rotations, so that going around each star visits its leaves
in the specified order. At each leaf, put the base occurrence first,
then the occurrences of the extra walks in the listed order.
The extra pairs split the unique circuit around the star one pair
at a time by noncrossing. The local graph stays connected and has
the plane cycle count. Reverse all rotations at the $Y$ positions.
This preserves that count and gives the **same** occurrence order at
the ends of every edge, as required by the [bipartite walk
transfer](a-single-walk-group-in-the-three-layer-action.md). This
proves (1).

The order at $d_i$ also gives recovery. After the at most 48
readings in that transfer, mark the $d_i$ among the edges. The
base walks are exactly those using a marked edge. They determine
$S$ on the remaining arrows, including its fixed darts. The turns
of the marked edges at the $X$ positions give $U$. Thus for fixed
$d,L$ the number of passing $U,S$ up to simultaneous renaming is
at most
$$
                     48\cdot 2^{2d} S_{2(2d+L)}.                 \tag{2}
$$
Here there are at most $d$ vertices, and no choices of tree, walk
labels or roots are counted.

## Two phases of squares

Assume each vertex has odd valency. At each $X_i$ use two successive
reflections on its slots, meaning $j\mapsto c_i+p-j$ for $p=0,1$
in coordinates advancing by one in $U$. At each $Y_i$ do the same
with an independent centre but still using the coordinates of $U$
before reversal. Thus on $D$ the horizontal permutations are
$H_p=U^p H_0$ and the vertical ones are $V_p=S U^p S V_0$.
Here $H_0$ is a reflection on each $U$ cycle and $S V_0 S$ is a
reflection on each such cycle. Products of permutations act
rightmost first.

When $H_p,V_p$ commute, take one square per four-element orbit of
the pair, in the order
$$
                    e,\ V_p e,\ H_p V_p e,\ H_p e                 \tag{3}
$$
with signs $+,-,+,-$. Skip all smaller orbits. This costs at most
$d$ extra occurrences per phase. To see noncrossing, each reflection
separately gives nested pairs. The two together give the consecutive
edges of the zigzag
$$
                0,1,-1,2,-2,\ldots
$$
after translating the centre of the first reflection to zero. The
pairs of the two types are nested or share a slot, by reading the
displayed list alternately from the two ends of the remaining
interval. At a slot used by both types, the two opposite endpoints
for phases zero and one are consecutive in forward order. Thus put
the phase-one occurrence first at $X$ and last at $Y$. Erasing
unused pairs preserves all these properties. In particular the
orders at the two ends of each arrow are opposite before reversing
the $Y$ rotations.

More generally one can keep any four-element rectangle where the
indicated horizontal and vertical turns close, dropping all other
arrows in that phase. Extra arbitrary turns still require the
noncrossing check.

## The tilt by two on an odd complete array

Let $n=2m+1\ge3$. Use $D=(\mathbb Z/n)^2$, $S(i,j)=(j,i)$,
$U(i,j)=(i,j+1)$. Thus $b_{ij}=b_{ji}^{-1}$ and $b_{ii}=1$.
Use the two commuting pairs
$$
       H_p(i,j)=(i,p-j),\qquad V_p(i,j)=(p+2-i,j).
$$
Each phase gives $m^2$ squares. The cost in (1) is
$4n^2+16m^2=8n^2-8n+4$. Both phases are needed in the following
elimination.

Write $v=(0,1,-1,2,-2,\ldots,m,-m)$. Rename the labels by their
indices in $v$, writing $B_{ij}=b_{v_i,v_j}$. Pin the path of
consecutive $v$ edges. The first family of index pairs is now the
consecutive pairs on $0,1,\ldots,2m$ and the other is the consecutive
pairs in the list $w$ of indices of $v+1$ in $v$. The square
products give
$$
     B_{i,w_j} B_{i+1,w_j}^{-1}
       =B_{i,w_{j+1}} B_{i+1,w_{j+1}}^{-1}
       \quad(0\le i,j<2m,\ i\equiv j\bmod 2).                   \tag{4}
$$
In fact the first pair is horizontal in (3), so the product uses
the transpose of these entries. Inverting the entries under
transposition and moving terms gives (4).

For $m\ge2$ the list starts with 1, then has the pairs
$(2s+3,2s)$ for $0\le s\le m-2$, and ends with $(2m,2m-2)$.
Consequently the odd-indexed edges contain
$(r,r+3)$ for even $0\le r\le 2m-4$ and $(2m-2,2m)$, as
unordered pairs. The even-indexed edges contain $(1,3)$,
$(r,r+5)$ for even $0\le r\le 2m-6$, and $(2m-4,2m)$.

Suppose all entries with indices less than $a$ are one. Start at
$a=2$ and add $a,b=a+1$ for even $a\le 2m-2$. At $b$ both
coloured neighbours in $w$ have index less than $a$. For
$0\le i\le a-2$ use (4) with the appropriate neighbour, giving
$B_{i,b}=B_{i+1,b}$. For $a\ge4$ use the odd edge
$(a-4,a-1)$ with $i=a-1$. The old entries and the pinned path give
$B_{a,a-4}=1$. Now use the even edge $(a-4,b)$ with $i=a$,
giving $B_{b,a-4}=1$. For $a=2$ use $(1,3)$ with $i=2$ directly,
giving $B_{3,1}=1$. This settles the entire $b$ column through $b$.

Use (4) with $i=a-1$ on odd edges and $i=a$ on even edges
of $w$ restricted to indices at most $b$. The rows $a-1,b$ are
known, so row $a$ is constant on each component of that restriction.
All indices except $a$ occur in the initial segment through
$a-2$ in the displayed description of $w$. This component contains
$b$, and $B_{a,b}=1$. The remaining diagonal was already one.
This completes the induction.

For the last index $2m$ both neighbours in $w$ are smaller. Thus
(4) for $i=0,\ldots,2m-2$ propagates the pinned final entry to
the whole column. For $m=1$ the list $w=(1,2,0)$ gives the same
last step. All these arguments are valid in arbitrary groups.

## Two independent arrays on opposite arrows

Take disjoint sets of $h$ rows and $k$ columns, with $h,k$ odd.
Let $S$ reverse the darts of the complete bipartite graph on them.
The $U$ orders may be chosen separately at every row and every
column. Each of the two orientations of a row-column pair carries
a copy of the same matrix $B_{ij}$, the opposite copy reading
inverses. The tests (3) act independently on the two orientations,
since $X$ and $Y$ have separate centres. A rectangle with rows
$i,i'$ and columns $j,j'$ gives in **either** orientation
$$
                  B_{ij} B_{i'j}^{-1}
                    =B_{ij'} B_{i'j'}^{-1}.                      \tag{5}
$$
The group passes exactly when (5) forces $B_{ij}=a_i c_j$ in
every group. Indeed these are precisely the matrices made trivial
by vertex changes of coordinates. A direct sufficient test is
that for every edge $ii'$ of some spanning tree of the rows the
column pairs occurring for this edge in (5) form a connected
graph. Then $B_{ij} B_{i'j}^{-1}$ is independent of $j$ on the
tree, and multiplication along its paths gives the factorization.
The same argument works with rows and columns interchanged.

For example take common orders in the respective parts. Use row
reflections $i\mapsto p-i$ on both copies. Use column reflections
$j\mapsto p-j$ on the first and $j\mapsto p+s-j$ on the second
for any unit $s$ modulo $k$. For each row pair the two column
reflections together generate a unit translation, so (5) gives
the required factorization. This costs $d=2hk$,
$L=4(h-1)(k-1)$. For each fixed row edge the step $s$ can be
replaced by any two compatible column matchings whose union is
connected, provided the simultaneous turn conditions still hold.

These tests establish actual passing families at linear cost.
The uniform examples do not give unbounded logarithmic rate.
The [checker](verify_tilted_reflections.py) builds the bipartite
walk permutations with the base stars, checks the full local
cycle counts, and verifies the individual group eliminations.

## A mother with arbitrary powers at the same cost

Here is a group version of the rectangular test. Take odd $h,k\ge3$.
On the rows $\mathbb Z/h$ use a common cyclic order and let $V,W$
be the two paths made of the nonfixed pairs of
$$
         i\mapsto c+p-i,\qquad i\mapsto c'+p-i
            \quad(p=0,1)
$$
respectively, with edges coloured by $p$. A shift of the origin can
make $c=0$. Start with a free product of $h$ infinite dihedral groups
$$
          D_i=\langle a_i,b_i\mid a_i^2=b_i^2=1\rangle,\qquad
          C_i=b_i a_i,\qquad R_i(t)=C_i^t a_i .
$$
Fix any integers $s_i$. Form the mother $M$ by identifying
$$
 \begin{array}{ll}
      R_i(p)=R_{i'}(p) &\text{on edges }ii'\text{ of }V
                                   \text{ of colour }p,\\
      R_i(s_i+p)=R_{i'}(s_{i'}+p)&\text{on edges }ii'\text{ of }W
                                   \text{ of colour }p.
 \end{array}                                                     \tag{6}
$$
Use the same symbols for the images in $M$. Take any action on $k$
columns in which every $C_i$ is a full cycle. Let $H$ be a point
stabilizer and
$$
           J=\langle H\cap gD_i g^{-1}: g\in M,\ i\in\mathbb Z/h\rangle.
$$
Then $J$ is normal in $H$ and the quotient $H/J$ is precisely the
pinned rectangular group (5). In particular the test for these actions
is $H=J$, with no separate condition on a return of a power.

Indeed $a_i$ reverses $C_i$ and consequently acts as a reflection
in the order $C_i$. Take this as the order at row $i$. The two
orientations use $R_i(p)$ and $R_i(s_i+p)$ on the columns, paired
with the row reflections defining $V,W$ respectively. The shared
values in (6) ensure that the turns close to rectangles wherever
both reflections move the entry. The total length is still
$2d+L=4hk+4(h-1)(k-1)$, independently of all $s_i$.

For the group calculation use arrow labels on the $k$ columns,
multiplying in traversal order. Relations of $M$ have product one
at every starting column. Killing $J$ means imposing identity on
every closed walk of each $D_i$ at every starting column, since all
access paths are allowed. This is the usual based Schreier
presentation, or follows by choosing one access word to each column
and replacing an arrow by its based loop. As $D_i$ is transitive,
its labels are precisely
$$
                 B_{ij}^{-1} B_{i,g j}\qquad(g\in D_i).
$$
The ambiguity in these potentials is one common left factor per
row. The changes of coordinates on the columns give one common
right factor per column. The identities (6) reduce to (5), since
$B_{ij}^{-1}B_{ij'}=B_{i'j}^{-1}B_{i'j'}$ is equivalent to (5).
Fixed columns of a shared reflection need no relation. Conversely
such potentials give all the arrow labels and kill the stipulated
subgroups. Pinning a tree of the rectangle removes the row and
column freedoms up to common conjugation, exactly the freedom of
changing the base coordinate. These substitutions prove the
quotient statement.

For fixed parameters, the conjugacy classes of $H$ are counted with
at most an additional $2h k^h$ factor in (2). In fact recovering
$U,S$ gives the bipartition up to exchange and gives the row
circle at any column. Choose the row origin and then one of the
$k$ reflections $a_i$ on each row circle of columns. This determines
the action up to relabelling of the columns. Even counting the
$s_i$ modulo $k$ would cost only another $k^h$.

### Independent row powers when the paths agree

If $c=c'$ there is a complete description. Whenever there is an
action as above, (6) makes $C_i^{s_i}$ the same permutation $C$ on
every row. The test passes exactly when every $s_i$ is prime to $k$.
Sufficiency follows from the two reflections on each tree edge
having product $C$, now transitive, and the connectedness test
following (5). For necessity, if $C$ is not transitive then the
two reflections on each edge generate an intransitive group.
Indeed each reflection has $(k-1)/2$ pairs, and if their union
were connected it would be a path alternating between the two,
with product a full cycle. Cut $V$ at one edge and choose a
nonconstant function of the column constant on the resulting
reflection orbits for that edge. Give every row on one side the
same such function as labels in a nontrivial group and give every
row on the other side the constant one. All of (5) holds and the
matrix does not factor. This proves necessity.

Conversely for **arbitrary independent units** $s_i$ choose any
$k$-cycle $C$ and put $C_i=C^{s_i^{-1}}$, with inverse exponents
modulo $k$. Choose a reflection $a_i$ of $C$ at the root and
propagate across the path using
$$
                    a_{i'}=C_{i'}^{-p} C_i^p a_i .
$$
Each is again a reflection of $C$, hence also of $C_{i'}$. Set
$b_i=C_i a_i$. Both equations in (6) hold on that edge, because
the second shared value is $C$ times the first. This constructs the
required action. For $h\ne k$ varying the exponents gives at least
$\varphi(k)^{h-1}/h$ distinct unmarked pairs $U,S$. The part sizes
distinguish the rows, their common circle permits only $h$ choices
of origin, and conjugating the columns preserves the powers of
every $C_i$ relative to a single row cycle. This freedom is still
bounded in logarithm per occurrence.
