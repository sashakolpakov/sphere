# Series and parallel substitutions in the four ternary return lists

Use the free mother and the [two ternary orders](two-ternary-orders-for-the-four-returns-of-the-free-mother.md).
Permutations act rightmost first. Keep the two full orders $A,B$ on
$2r$ ends, with $A$ numerical, and put $T(i)=i+1$ on $r$ names.
The returns after taking a tree use the four positive lists
$$
 P_0=\pi,\qquad P_1=T\pi,\qquad P_2=U\pi,\qquad P_3=V\pi,
$$
where $B(2i)=2U^{-1}(i)+1$, $B(2i+1)=2V(i)$.
The group has letters $x_i$ and the relations $W(P_j;x)$ reading
one product around every cycle of each $P_j$ in forward order.
Write $c(L)$ for cycle count and $|L|=r-c(L)$.

**Test.** First require each cross pair $P_i,P_j$ with
$i\in\{0,1\}, j\in\{2,3\}$ to be plane on every orbit, in the
difference convention
$$
        c(P_i)+c(P_j)+c(P_jP_i^{-1})=r+2o_{ij},                \tag{1}
$$
where $o_{ij}$ counts joint orbits. Failure already leaves a
nontrivial binary quotient.

Build a two-terminal network on the leaves $1,\ldots,2r-1$.
A leaf is a single edge. Bit zero joins the three child networks
in series, bit one in parallel with the middle child reversed.
Add the root edge $0$ to close the two terminals. Call the result
$H$. Give the consecutive leaf edges, including 0, their forward
directions around the original closed walk. This walk alternates
the vertex types. Pair edge $2i$ to edge $2\pi(i)+1$ and identify
endpoints of the same vertex type, then identify these two edges
as one. Call the resulting connected bipartite multigraph $Q$.
It has $r$ edges and $o_{02}+o_{13}$ vertices.

Use a letter $z_i$ on each paired edge, setting the letters of
any spanning tree of $Q$ to 1. Read $2i$ as $z_i^{-1}$ and
$2\pi(i)+1$ as $z_i$. Calculate a word at each node.
In series take the product of the three words in order.
In parallel impose
$$
                         w_1=w_2^{-1}=w_3                         \tag{2}
$$
and return $w_1$. Finally impose that the root-edge letter times
the returned word is 1. Under (1) this presentation gives exactly
the original group. It has
$$
                    b=\beta(Q)=r+1-o_{02}-o_{13}
$$
remaining generators. Every assertion also applies before a
triviality check, provided (1) holds.

## The four plane tests are forced

Let $s$ count the bit-one nodes. A single flip in the tree
replaces $123$ by $321$ on three blocks of odd length. The
successors of the position preceding this interval and the last
position of the middle block are exchanged. So are the successors
of the last positions of the first and third blocks. The two
exchanges are on opposite parities. Thus $U,V$ each change by
one transposition. At all zeros we have $U=1,V=T$, and at all
ones $U=T,V=1$. The triangle inequality between these extremes
forces
$$
        |U|=|VT^{-1}|=s,\qquad |V|=|UT^{-1}|=r-1-s.                \tag{3}
$$

For an arbitrary pair the left side of (1) is at most the right
side. For example take the bipartite rotation with the cycles of
the first permutation and the reversed cycles of the second,
one edge per site. Its face count is the cycle count of the
difference. Work component by component. Summing the four
inequalities and using (3) gives
$$
              \sum_{i=0}^3 c(P_i)\le r-1+\sum_{ij}o_{ij}.           \tag{4}
$$
Each cross orbit supplies a binary dependency among the positive
rows, by adding all the rows in its two lists on that orbit.
These dependencies have rank $\sum o_{ij}-1$. Indeed, at every
site the coefficient of any row in a linear combination of the
dependencies is the sum of the two cross-orbit coefficients meeting
that list there. For zero all four coefficients at that site must
agree, because the comparisons form a four-cycle. The common value
is constant on all the $P_i$ cycles. Already $P_1P_0^{-1}=T$ is
full, so it is constant everywhere. Conversely that constant choice
gives the dependency. Binary rank $r$ now forces equality in (4)
and in every component of (1).

## The network has the required endpoints

At the gap immediately after $2i$ put $u_i$ and at the gap
immediately before it put $v_i$. Before performing the parallel
identifications the gaps are distinct. Edge $2i$ runs from $v_i$
to $u_i$, and $2i+1$ from $u_i$ to $v_{Ti}$. At one parallel
composition the four successive terminals $a,b,c,d$ of the
three original child paths are identified by $a=c,b=d$.
This imposes two new identifications compared with series.
Indeed the child networks are disjoint before joining and have
two distinct terminals of opposite type. Thus $H$ has $2r-2s$
vertices with no mixing of types.

By induction the $B$ reading of every subtree still joins its
two original terminals: in parallel both $123$ and $321$ do so.
Consequently among the vertices of $H$ we have
$$
                     u_i=u_{U^{-1}i},\qquad v_{Ti}=v_{Vi}.
$$
Put $L=VT^{-1}$. These two cycle partitions already account for
all identifications by (3), since $c(U)+c(L)=2r-2s$.
The remaining edge pairing therefore gives the $u$ vertices of
$Q$ as the orbits of $U,\pi$ and the $v$ vertices as the orbits
of $L,T\pi$, proving the stated count.

## Integrating both pairs of lists

For a plane pair $P,R$ give the arrows $i\to Pi$ and $i\to Ri$
the same label $x_i$. Its two sets of cycle products are trivial
if and only if there are potentials $f_i$, constant on the cycles
of $RP^{-1}$, such that
$$
                         x_i=f_i^{-1}f_{Pi}.                     \tag{5}
$$
There is one free common left factor per joint orbit.
For a proof form the graph on the $RP^{-1}$ cycles, with edge $i$
from the class of $i$ to that of $Pi$ (also the class of $Ri$).
It is connected on each joint orbit. Choose a tree there and
propagate $f$ along it so that $f_i x_i f_{Pi}^{-1}=1$ on its
edges. Cycle products remain trivial. In the graph on the $P$
and $R$ cycles, with edge $i$ joining the two cycles containing
it, the complementary edges form a tree. Their count is correct
by (1). Disconnection would give a nonempty cut supported in
the original tree. Summing the selected closed walks modulo two
makes this cut a cycle there, impossible. A leaf of the complementary
tree has only one remaining edge occurrence, so its product
forces the transformed label to be 1. Induction gives (5) on
all edges. The converse telescopes, and connectedness proves
the assertion on left factors.

Apply (5) to $P_0,P_2$ and to $P_1,P_3$. Write the potentials
as $h_i$ on $u_i$ and $g_i$ on $v_i$. We obtain precisely
$$
  h_i^{-1}h_{\pi i}=g_i^{-1}g_{T\pi i}=x_i
  \quad\Longleftrightarrow\quad
  h_i g_i^{-1}=h_{\pi i}g_{T\pi i}^{-1}=z_i,                     \tag{6}
$$
where each direction defines the letters on its right. Thus all
edge labels on $H$ are start potential times inverse end potential
and agree on paired edges when read from $u$ to $v$. Conversely
such labels integrate to $h,g$ whenever every closed walk on $H$
has product 1. This last assertion also follows directly from
the two-terminal recursion. With a prescribed starting potential,
a child word specifies the ending potential uniquely. In series
there is no compatibility condition and in parallel the three
terminal predictions agree exactly by (2). The root equation
closes the remaining edge.

## Gauges and the actual group

A $u$ vertex of $Q$ is one $(P_0,P_2)$ orbit, and a $v$ vertex
is one $(P_1,P_3)$ orbit. At each such vertex independently one
may left multiply its potentials by a factor $a_u$ or $a_v$.
This preserves all $x_i$ and changes $z_i$ to
$a_u z_i a_v^{-1}$ at its edge in $Q$. Fix $h_0=1$ and require
$z=1$ along the chosen tree in $Q$. These conditions determine
all factors uniquely: first choose the factor at the vertex of
$u_0$, then propagate the factors along the tree.

Starting with $x$, integrate the two pairs and make this
normalization. Starting with the normalized $z$, integrate on
$H$ with $h_0=1$ and read $x$ by (6). The constructions are
mutually inverse by the two uniqueness statements. Every step
uses group multiplication and inversion only, including the
normalization at the tree. Applying the constructions inside
the two presented groups gives inverse homomorphisms.
In particular the calculation is valid for arbitrary nonabelian
targets. Only the two plane pairs used in (5) are needed for
this isomorphism.

## Counting by the excess of the quotient

For a fixed bit-labelled tree the number of passes with
$\beta(Q)\le b$ is at most
$$
                         C^r (2r)^{\lfloor b/2\rfloor}.          \tag{7}
$$
In particular this is exponential for $b=O(r/\log(2r))$.

Indeed every binary cut of $Q$ belongs to the kernels of both
interlacement matrices $K_A,K_B$ of the ternary order test.
Take bits on the vertices and use their difference as the bit
on a paired edge. In either contour the edge differences telescope.
The interval strictly between the two appearances of a paired
edge is a closed walk, since the two appearances run in opposite
directions between the same vertices. Thus those intervening
bits sum to zero, exactly the kernel condition. The cut space
has dimension $r-\beta(Q)$. On a binary pass the two matrix
images are disjoint. Both images lie in the orthogonal complement
of the cut space, so their ranks sum to at most $\beta(Q)$.
Use the smaller-rank recording of the ternary order test, with
rank at most $\lfloor b/2\rfloor$, to obtain (7). Complementing
all bits reverses $B$ and gives the same rank bound using the
other quotient as well.

If $Q$ is a tree, every such registration passes, and the matching
is noncrossing in each of $A,B$. Indeed the cut argument gives
$K_A=K_B=0$ without a pass assumption. In the $A$ order the
positive lists of $\pi,T\pi$ have $r+1$ cycles in total, hence
form a connected plane pair with full relative permutation $T$.
Formula (5) alone kills all letters. There are at most the Catalan
number of order $r$ such registrations in a fixed order.

[Checks of the network, orbit dependencies, cut spaces and both
maps on nonabelian assignments](verify_ternary_series.py). The
noncommuting example uses the two-pair form of the isomorphism,
which does not require a pass.
