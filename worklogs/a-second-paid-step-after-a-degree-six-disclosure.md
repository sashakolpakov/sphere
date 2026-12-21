# A second paid step after a degree-six disclosure

For the full flag mother $\Gamma=A_4*_{C_3}S_3$ this gives
$$
                       S_N\le H_N\le C^N N^{31N/200}.
$$
Use the hypotheses and notation of
[counting the slots of independent flag packet relations](counting-the-slots-of-independent-flag-packet-relations.md)
and the [local quotient by turn sums](quotienting-by-the-turn-sum-in-each-flag-row.md).
Run the [two-walk code](identifying-signed-classes-by-two-walks-in-the-flag-mother.md) with a larger **fixed** bound on path lengths.
The conclusion below improves the exponent from $39/250$ to
$31/200$. Only the initial part of the pivot rule changes.

Let $K=n-d-j$ as before, and take $R=100000$. Use the fixed path
bound $12(4R+1)$ throughout. At a stopped state with maximum
degree at most six, write
$$
                    e=2d-T\ge0 .
$$
The degree of a class is its number of different supports. The same
is the degree at either of its poles in the compressed turn graph
$G'$, which is simple by linearity of the supports.

## Corner circuits at degree six

We have
$$
                     e\le K+90d/R.                            \tag{1}
$$
In each connected component of $G'$ with at least $R+1$ vertices,
take a maximal set of centers at mutual distances greater than $2R$.
Their radius-$R$ balls are disjoint and each has at least $R+1$
vertices. Thus at most $2d/R$ centers are chosen.

Set aside all packet types having a corner at a center. A type
is determined by its four supports, since the packet incidence
signs are forced up to a common sign by slot cancellations, and
its turns split into four vertex-disjoint triangles. At a pole
$x$ at most fifteen types occur. The two supports containing
the corresponding letter are chosen in at most $\binom62$
ways. The two turns at $x$ lead to poles of two other classes.
The third support on the corner contains these two classes, so
it is determined by linearity. The last support is determined
the same way at the opposite pole of $x$. Thus at most $30d/R$
types are set aside.

Take a basis of packet relations from the remaining packets only.
Apply the minimal corner circuit argument to one of their
discarded packets, before quotienting by turn sums. A minimal
circuit with $V$ vertices and $E$ edges is connected and
$2E\ge6V-12$. Thus at most twelve edges of $G'$ leave its
vertex set. If the containing component is small its diameter
is at most $R$. Otherwise, every vertex is within $2R$ of a
center, and every center is outside the circuit. Taking the
first exit on a shortest such path puts every vertex within
distance $2R$ of one of at most twelve inner endpoints of
exit edges. Consequently all circuit vertices are within
mutual distance $12(4R+1)$ in $G'$. Indeed the twelve balls
cover a connected subgraph, so their centers used in the cover
are joined by steps of length at most $4R+1$ there, including
at most $2R$ at each end to reach the requested vertices.
As in the degree-five proof no two corners of the discarded
packet can occur in this circuit. Thus all the corners of
packets not set aside are spanned by the basis corners.

In the quotient by each row's three-turn sum, each basis packet
and each type set aside contributes rank at most three. The raw
lower bound from the turn quotient is unchanged. We obtain
$$
              2T-A-h+d_0\le 3(T-d)+90d/R .
$$
Use $A+h-d_0\le N-j$ to get (1).

## Euler defect of the raw turn graph

Write $b=h-d$ and let $Z$ be the number of components of the raw
graph $G$ on the $2h$ circuit poles, with three turns per raw row.
As before, $c$ counts active components, including $p$ pure ones.
The nonpure part of $G$ carries a rotation with $4A$ face cycles,
namely the directed corners. To check this directly, take the
two darts of a raw turn to be its two traversals at the opposite
packet ends. The incidence signs at the ends are opposite by the
turn quotient proof. The four corner cycles per packet therefore
use each dart once. At a given circuit pole the next-turn rule
of these corners gives a single cyclic order of the incident
turns. In fact the two turns it connects are the turns on the
two successive raw rows of the corresponding modified circuit,
at the indicated pole of the common slot of the packet. Following
the modified circuit lists each incident turn exactly once. The
comparisons along that list give one incoming and one outgoing
dart at each step, so the rotation is one cycle at this pole.

The pure representatives each contribute three isolated edges.
The total Euler defect divided by two on the nonpure rotation is
$$
 g=\tfrac12\{2(Z-3p)-2(h-3p)+6A-4A\}=Z-h+A.
$$
In particular $g\ge0$. Recall $Z-c\le h-d_0$ from telescoping
potential differences on raw row circuits. Therefore
$$
 g\le A+c-d_0\le K,
 \qquad b+g\le K+c
$$
using $h\le d_0+N-A-j$ and $A+c\le n-j$.
Further, $2A+p\ge T$ gives $2c-p\le2K+e$. At most $p$
classes can be supported exclusively on pure components, by
column independence on those $p$ row representatives. At least
$d-p$ classes are thus represented among the $h-3p$ nonpure
circuits. Hence $b\ge2p$, giving
$$
                      \tfrac34 b+g\le 2K+e/2 .                 \tag{2}
$$

We use the following elementary rotation facts. The Euler defect
divided by two is additive on disjoint unions and cannot increase
upon taking a subgraph with the induced rotations. Indeed in the
reverse direction an added edge joins two components, joins two
face cycles in one component, or splits one face cycle. The
defect divided by two changes by $0,1,0$ respectively. Isolated
vertices have defect zero. Thus a family of vertex-disjoint
positive-defect subgraphs numbers at most $g$. Also, a
zero-defect rotation on a star and some additional edges between
its leaves forces these additional edges to be noncrossing in
the cyclic order at the center. Two interlaced disjoint edges
added to the star would first split its one face and then merge
the two faces, giving positive defect. In particular among $s$
leaves for $s\ge3$ there can be at most $2s-3$ different
edges, and at least two leaves have degree at most two within
the leaves. To see the latter assertion, complete the system
of chords to a triangulation of the cyclic order. Its dual
on triangles is a tree, so for $s\ge4$ it has two leaves.
For $s=3$ the assertion is immediate.

## A local choice of a pair

Take a degree-six class $x$. Its supports are
$\{x,y_i,z_i\}$ for $1\le i\le6$, with twelve different
neighbors. Name the poles locally so that the turns are
$$
            x^+ y_i^+,\qquad x^- z_i^+,\qquad y_i^- z_i^-.
$$
For $i\ne j$ no support contains both $y_i$ and $z_j$.
A turn on their two plus poles discloses $x$ by a path of
length three. A turn from $y_i^+$ to $z_j^-$ gives a path
from $y_j^+$ through $x^+,y_i^+,z_j^-$ to $y_j^-$,
and the other mixed case is symmetric. A turn on the minus
poles gives two short paths identifying $y_i,y_j$, via
$x^+$ on one side and $z_j^-$ on the other. These are all
forbidden by the stopping rule. Similarly any turn between
$y_i$ and $y_j$ uses their plus poles, since a mixed sign would
give a disclosure and two minus signs a merger. The same holds
among the $z_i$. In particular a support other than the six
through $x$ contains at most two of these twelve neighbors.
With three from the same bank each occurrence would have both
turns on its plus pole.

Disclose $x$ and join the six pairs $y_i,z_i$, giving six classes
$m_i$. In this immediate state count distinct projected supports,
before any additional reductions. Let $J_x$ be the graph on the
six indices with edge $ij$ when there is a common $w$ giving
both $\{y_i,y_j,w\}$ and $\{z_i,z_j,w\}$. The preceding
exclusions and linearity show that
$$
         \deg m_i=\deg y_i+\deg z_i-2-\deg_{J_x} i.           \tag{3}
$$
Indeed the common support through $x$ disappears, removing
one count at each of $y_i,z_i$. No other triple contains a
matched pair. Two projected supports through $m_i$ can coincide
only with one additional matched neighbor $m_j$ and one fixed
class $w$, since otherwise two original supports would have
shared the two fixed classes. Their two preimages are exactly
the displayed supports, and $w$ is unique for the pair $i,j$.

Call $x$ successful if some $m_i$ in (3) has degree at least
seven. For an unsuccessful $x$ let
$$
   \delta_i=(6-\deg y_i)+(6-\deg z_i),\qquad D_x=\sum_i\delta_i .
$$
Then $\deg_{J_x}i\ge4-\delta_i$. The sum of $D_x$ over
degree-six $x$ is at most $30e$. In fact the sum of degree
deficits over all classes is $3e$, and a class with positive
deficit has at most ten neighbors.

Say a class splits if it has more than one modified circuit.
At most $b$ classes split. Consider an unsuccessful degree-six
$x$ which does not split. At either of its poles $v$ let $s_v$
count neighbors in the compressed pole graph whose class splits.
Put
$$
             w_v=\max\{0,1-D_x/6-2s_v/3\}.
$$
When $w_v>0$ we get a positive-defect subgraph in the raw graph
$G$ using only $v$ and its neighbors that do not split. A
compressed pole of a class that does not split has a unique raw
preimage. Thus every needed edge between such vertices exists
in $G$, choosing just one copy if there are repetitions.

* If $s_v=0$, then $D_x\le5$ and $|J_x|\ge10$. At both poles
  the edges of $J_x$ occur between the six neighbors by their
  plus-pole signs. Ten edges on these six leaves exceed the
  noncrossing bound nine.
* If $s_v=1$, then $D_x\le1$. After removing the one split
  neighbor, the graph on the five remaining neighbors has
  degree at least $3-\delta_i$ at each. At most one can have
  degree below three, contradicting the two-leaf condition
  for zero defect. Here $w_v\le1/3$.

Consequently $\sum_v w_v\le17g$. Greedily select positive-weight
centers at mutual distances at least three in $G'$, processing
$s_v=0$ first and skipping centers within distance two of one
already selected. Their raw positive-defect subgraphs are
vertex-disjoint, so at most $g$ centers are selected. A center
of the first kind covers total weight at most seventeen. Its
radius-two ball has at most $1+6+6\cdot5-2\cdot10=17$
vertices because of the ten edges between the neighbors.
After that step all remaining centers have weight at most a
third and their radius-two balls have at most $37$ vertices.

If no degree-six class succeeds, count the $d$ classes.
At most $3e$ have degree below six and at most $b$ others split.
For each remaining class use
$1\le D_x/6+2s_v/3+w_v$ averaged over its two poles.
Since $\sum_v s_v\le12b$, this gives
$$
 \begin{aligned}
 d &\le 8e+5b+\tfrac{17}2g\\
   &\le \tfrac{91}6K+\tfrac{34}3e
    \le \tfrac{53}2K+\tfrac{1020}{R}d .
 \end{aligned}
$$
The second bound uses (2) and $g\le K$.
For our fixed $R$ this implies $d\le27K$.

## Initial rounds and cost

First work while $d>27K$, testing this condition at stopped
states. If maximum degree is at least seven pay one pivot there
and take its binary joins. Otherwise choose a successful $x$ as
above and take its six joins. If any free reduction is available
afterwards, take it and finish this round. This includes disclosing
a class above the weight threshold. No further genuine binary
joins are immediately possible. Before disclosure all previous
binary rows were internal to a class, and the only newly binary
rows are those on the six supports through $x$, whose pairs
were just joined. If no free reduction is available, the state
is stopped and (3) gives a second paid pivot of degree at least
seven. Take that pivot and its joins to finish the round.

Let $a$ count paid steps in these initial rounds and $b'$ the
number of rounds ending after a degree-six pivot with a free
reduction. Thus $b'\le f$, where $f$ counts all dimension
losses except paid pivots and genuine binary joins, including
weight disclosures. The initial rounds use at least
$7a+(a-b')/2$ dimensions excluding these free reductions.
Continue at thresholds six and five, counting $k$ steps from
the start of the whole procedure through threshold six
(**including** the $a$ initial steps), then $l$ steps at five,
then stop with dimension $d$. Put $M=7k+6l+d$.
At the end of the initial rounds the dimension is at least
$M-7a$ and at most $27(a+f)$. Thus
$$
              M\le34a+27f,\qquad
              n=M+f+(a-b')/2+u,\qquad u\ge0.
$$
In particular $n\le(69/2)(a-b')+62f+u$.
As in the turn quotient proof,
$6l+d\le3(k+f)$ and $2d\le3(k+l+f)$. Consequently
$$
 \begin{aligned}
 117n-750(k+l+d/5)
      &\ge48f+\tfrac{117}{2}(a-b')+117u\\
      &\ge \tfrac34 n+\tfrac32 f .
 \end{aligned}
$$
Equivalently $k+l+d/5+f/500\le31n/200$.
The linear remainder follows by taking the fixed constant
in the weight threshold sufficiently small in the two-walk
code. All walks have fixed length bounds independent of $N$.

[Rotation, local pivot and arithmetic checks](verify_degree_six_packet_round.py).
