# Equal edge differences for one matching in the commuting mother

Here is an equivalent counting problem with one matching and
one equation per pair. The entire factorial contribution of fixed
sites in the [two-involution test](two-involutions-and-short-positive-words-for-the-unrestricted-count.md)
can be removed. We can also require both of the following graphs
to be connected.

On $4t$ darts fix a vertex rotation $R$ and a fixed-point-free
involution $C$ pairing the darts into edges. Write $v(i)$ for
the $R$ cycle of $i$. Require $(R,C)$ connected and plane, meaning
$$
        o(R,C)=1,\qquad c(R)+c(RC)=2t+2,
$$
with $o$ counting joint orbits and $c$ counting cycles. Loops
and repeated edges are allowed. Colour $t$ edges red and $t$ blue.

Choose a bijection from blue to red edges with one of the two
dart alignments in each pair. The resulting involution $D$
exchanges the aligned darts, commutes with $C$ and reverses the
colour. There are $2^t t!$ choices. Require $(R,D)$ also connected
and plane. Give each vertex a group element $f_v$ and write
$f_i=f_{v(i)}$. Require that over every group
$$
             f_{Ci} f_i^{-1}= f_{CDi} f_{Di}^{-1}
             \quad\Longrightarrow\quad f\text{ constant}.       \tag{1}
$$
The left side is one equation per matched pair, read with any
one dart $i$ of that pair. Changing darts only inverts or
exchanges its sides.

Let $E_t$ be the maximum number of passing $D$ for one fixed
coloured $(R,C)$. Then
$$
 \begin{aligned}
 E_t &\le 48(4t) S_{8t},\\
 S_N &\le C_0^N\max\bigl(\{1\}\cup\{E_t:1\le t\le 288N\}\bigr)
 \end{aligned}                                                 \tag{2}
$$
for an absolute $C_0$. We first allow $(R,D)$ to have $o$ components,
replacing $2t+2$ by $2t+2o$ in its cycle equality and requiring
constancy only on each component in (1).

## Starting with the matching

On the darts use $h$ equal to $C$ on red and identity on blue.
Use $p$ equal to $C$ on blue and identity on red. Put
$$
                K=R,\qquad A=D,\qquad B=D R^{-1}.
$$
Then $A p=h A$, $p h=C$, and the first cycle equality gives
$|h|+|p|+|K|+|p h K|=8t-2$. We have transitivity.
The [conjugator test](one-conjugator-and-two-positive-words-in-the-commuting-mother.md)
works with arbitrary cycle lengths of $A,B$.

In general take $K=B^{-1}A$. Assume
$$
                c(A)+c(B)+c(K)=d+2o(A,K)                        \tag{3}
$$
on $d$ sites, as holds here by the second cycle equality.
Let $f_i$ be constant on $K$ cycles.
The positive words on $A,B$ cycles in site letters $y$ are
equivalent to
$$
                       y_{Ai}=f_i^{-1}f_{Ai}.                   \tag{4}
$$
Indeed $Ai=BK i$ so both products telescope. For the converse
use edges $i\to Ai$ on $K$ cycles. The $A,B$ words are closed
walks because $K i$ and $i$ represent the same vertex.
Take a spanning forest. The unused edges connect the words
in each component since a cut supported on the forest would
be even there, and the full incidence graph of words is connected
on each joint orbit. By (3) these remaining edges form a tree
per component. Solve (4) on the forest and then at successive
leaf words of these trees. This proves the equivalence over
arbitrary groups.

For $A p=h A$, imposing $y_{h j}=y_j$ is therefore precisely
$$
                      f_{p i}f_i^{-1}=f_{h A i} f_{A i}^{-1}.    \tag{5}
$$
For the dart construction the only equations come from blue
darts and are exactly (1). Trivial $y$ is equivalent to
componentwise constant $f$. The conjugator count by itself gives
$E_t\le1152(4t)54^{48t} S_{10368t}$.

## Return to the Klein mother

For connected $(R,D)$ this recovers the existing
[Klein square test](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#from-the-permutation-to-squares)
in the mother $V_4*\mathbb Z$. Its generators act as $C,D,R$.
Indeed (1) is the square relation on the orbit
$i,Ci,CDi,Di$ after cyclically permuting the word or inverting
it. One can pin any one vertex by common right multiplication.
The forward transfer from that test needs only the two connected
cycle equalities and the group condition. Its size is $8t$.
At most $4t$ namings identify two choices on fixed $(R,C)$,
since one dart image forces all others. This proves the sharper
first bound of (2). The comparison here thus gives a direct way
from the inverse commuting actions to Klein actions, retaining
the edge matching and eliminating every fixed site.

## Splitting each site into two darts

Conversely start with a passing $A,B,h$ in the two-involution
test. Set $p=A^{-1}h A$, $K=B^{-1}A$, $L=p h K$. By the
[equality in the rank estimate](one-conjugator-and-two-positive-words-in-the-commuting-mother.md#why-the-length-bound-is-necessary)
we have (3). In fact both cycle deficits used there vanish
since $|K|+|L|=2(c(h)-1)$.

At each site $i$ put successive darts $H_i,P_i$ in the following
rotation, with two involutions
$$
 \begin{array}{ll}
  R:H_i\mapsto P_i\mapsto H_{K i},\\
  C:H_i\mapsto H_{h i},&P_i\mapsto P_{p i},\\
  D:P_i\longleftrightarrow H_{A i}.
 \end{array}
$$
Then $C,D$ commute. Temporarily $C$ can have fixed darts.
The return of $CR$ on $P$ is $p h K=L$ and $(R,C)$ is connected.
Also $RD$ on $P,H$ is respectively $A,K A^{-1}=B^{-1}$.
Thus the two rotation pairs attain the cycle equalities
$$
 \begin{aligned}
  c(R)+c(C)+c(RC)&=2d+2,\\
  c(R)+c(D)+c(RD)&=2d+2o(A,K).
 \end{aligned}
$$
In the first use $c(C)=c(h)+c(p)$ and total transposition
length $2d-2$. Equation (5) is exactly (1) on the nonfixed
darts, and automatic on fixed darts.

## Why the fixed darts cost only linear bits

Write $t=|h|$. For $t>0$ erase every fixed dart of $C$ from the
rotation. Every vertex survives by connectedness of $(R,C)$.
The first cycle equality persists since erasing such a dart
shortens its $RC$ cycle by first return, losing only a singleton
of $C$. The remaining edges of $C$ are now $t$ red on $H$ and
$t$ blue on $P$.

The erased darts were paired among themselves by $D$. Removing
all these edges of $D$ leaves its vertex components unchanged.
Indeed take independent rational values on the remaining
components. Both sides of (5) agree since $i,Ai$ are still joined
when $p i\ne i$, as are $p i,h A i$. In additive notation (4)
makes the values equal even across the erased edges by the
positive test. Thus the assertion follows. The second cycle
equality also persists. Deleting a single edge that preserves connectivity
preserves the component count and changes the circuit count by
at most one. Equality forces the count to drop by one. Here
all vertices keep incident edges throughout. Hence the restricted
matching passes with the componentwise version of (1).

To invert at fixed $h,p,K$, each erased dart has a prescribed
slot in a rotation, hence in a boundary circuit of the retained
$R,D$ system. Their pairing must be noncrossing in these circuit
orders. One can see this without a drawing. Restore all darts
as fixed points of the partial $D$ and insert the missing
transpositions in any order. The initial circuits are just the
retained ones with the slots inserted. Each transposition must
split a circuit to reach the required final count. Hence its
ends begin on the same circuit, and no two pairs alternate since
the first would separate the ends of the second. These choices
cost at most $4^d$ by the noncrossing count. This restores $A$.
If $t=0$, then $K$ is full and the same argument starts with
all darts fixed in one rotation and no pairs installed.

## Connecting the second graph

We can connect $(R,D)$ at linear cost while preserving both
tests. If it has more than one component, choose an edge of
$C$ between two of them, with endpoints $x,y$. Insert a new
red edge parallel to it, with darts $a$ at $x$, $b$ at $y$.
Insert these immediately on opposite sides of the old darts
to make a new two-step circuit. Insert also a blue loop at $x$
with consecutive darts $u,v$ just after $a$. This adds a second
circuit and preserves the cycle equality for $C$.
Pair $a$ with $u$ and $b$ with $v$ in $D$. The first gives a
consecutive loop and the second a bridge between components.
The loop adds one circuit, the bridge joins two, as required
by the second cycle equality. The new gradient equation says
exactly $f_x=f_y$. All old equations are unchanged. Thus the
componentwise constancy test is preserved.

At most $2t$ insertions suffice since a connected graph with
$2t$ edges has at most $2t+1$ vertices. A bitmap of the inserted
darts restores the old permutations by deletion. At fixed
original data, identifying the surviving connected $R,C$ back
to the original dart names costs at most $4t$ choices.
The final $R,C$ up to names costs linear bits by the
[rotation pair count](counting-the-commuting-mother-by-cycles-missing-fixed-cosets.md#recording-the-permutations),
including its edge colours. Starting at $d\le192N$, the final
number of matched pairs is at most $3t\le 288N$. Combining
these estimates with the two-involution reduction proves (2).

[Checks](verify_equal_edge_differences.py) compare both
rotations, component partitions and the group equations,
including the inverse passage from matched edges to conjugators.
