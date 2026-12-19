# Two permutation actions on the residual flags

Take the rank-four flag action of a connected closed orientable triangulation
with $N$ tetrahedra and $v$ vertices, allowing repeated incidences. Put
$g=N+1$. On $6g$ darts there are two plane actions $(T,E)$ and
$(R,C)$ with $R=TE$. The first is transitive and the second has $v$
orbits. After giving the two actions separately, the remaining datum is
an identification of their $R$-cycles satisfying a four-crossing equation.
The group test gives an integral isomorphism onto the circulation lattice
of a bipartite graph with $3g$ edges. This also gives a conditional count
when only some cycles are identified.

We use rightmost-first permutations. Products of group labels along a
walk are written in traversal order. For a permutation $P$ let $c(P)$
count its cycles and $[i]_P$ denote the cycle containing $i$. A rotation
$P$ and a fixed-point-free involution $I$ on $s$ darts are called plane
on their $o$ components if
$$
             c(P)+s/2+c(PI)=s+2o .
$$
The graph has vertices the $P$-cycles and edges the $I$-pairs. Its dual
has vertices the $PI$-cycles. Loops and multiple incidences are retained.

## Return words in the rank-four action

Write a flag as a tetrahedron with its four vertices in an order
$(v_0,v_1,v_2,v_3)$. The involutions $b,d,c$ swap consecutive entries
in positions $01,12,23$ respectively. The involution $a$ crosses the
face opposite $v_3$ by the prescribed face map, transporting the order.
Thus $(a,b,c,d)$ change ranks $(3,0,2,1)$ as in the
[thirty-role substitution](three-matched-returns-determine-the-universal-cubic-extension.md).
All four exchange the black and white shores given by the oriented
flag signs. The mother group used here is
$$
 \langle a,b,c,d\mid a^2=b^2=c^2=d^2=(ab)^2=(ad)^2=(bc)^2
                 =(bd)^3=(dc)^3=1\rangle .
$$
The remaining two-colour words to kill in the flag stabilizer are all
first returns of $ac$, based by paths to the starting flags. Equivalently
use the graph of the four involutions, one unoriented edge per pair for
each colour, and kill all alternating two-colour circuits. Indeed the
five displayed pair relations run once around their respective circuits,
and the first returns supply the last pair. Schreier rewriting collapses
a spanning tree of the flag graph and uses precisely these circuit words.
We call that quotient the native group. A sphere input has trivial
native group, equivalently the usual dual edge-word group computed below.

Choose a spanning tree of tetrahedra using paired faces. The $N-1$
selected pairs leave $2g$ individual face occurrences, called residual
triangles. A residual flag has one of these as its first three entries.
Write $\Omega$ for the black residual flags. Each triangle contributes
three, so $|\Omega|=6g$.

On residual flags of **both** shores start with $c$. While the current
face is a tree face, traverse $a$ and then $c$. Call the endpoint $q$.
Indeed the graph of $c$ and the tree $a$-arrows has residual flags as
degree-one ends. Its other vertices have degree two. Every component
is a path, since between successive tree crossings the $c$ step requires
a different face of the current tetrahedron, precluding a closed
nonbacktracking walk in a tree. The word has odd length, is reversed by
starting at the other end, and commutes with $b$ because both operations
and the tree-face test commute with $b$.

On $\Omega$ put
$$
 \begin{aligned}
 T&=db, & E&=bq, & R&=TE=dq,\\
 C&=da, & D&=CT=ab, & F&=RC=dqad .
 \end{aligned}                                                     \tag{1}
$$
Here occurrences of $a$ outside $q$ are residual crossings. In particular
$$
 T^3=E^2=C^2=D^2=1,\qquad CTC=T^{-1},\qquad
                T^{-1}FT=ED=qa .
$$
The $T$-cycles are the three black corners of a triangle in cyclic
order. The $E$-pairs cross a residual side and reverse the ordered
first two vertices. To see directly what this gives, begin with one
tetrahedron. Its four triangles have the complete graph on four
vertices as adjacency graph. Attaching one tree tetrahedron replaces
one triangle by three, meeting in a fresh vertex. Each old side of
that triangle is inherited exactly once and the three new internal
adjacencies form a triangle. This follows from the extra $a,c$ steps
in $q$ through the selected face. Thus $E$ has no fixed dart, the
$(T,E)$ graph remains connected, and $R=dq$ runs around the corners
of each boundary vertex. The old vertex circuits extend at the affected
corners and one new circuit appears. Consequently
$$
          c(T)=2g,\qquad c(E)=3g,\qquad c(R)=g+2 .
$$
These are precisely the plane counts.

The map $C$ pairs the corresponding corners of two distinct residual
triangles, reversing cyclic order. The equation $CTCT=1$ follows
also from $a$ commuting with $b,d$. Conversely an involution carrying
every $T$-cycle to a distinct one by reversed cyclic order specifies
all residual face maps. The three correspondences are their vertex
maps, with the fourth position given by the omitted vertices. Equivalently
$a=dC$ on the black residual flags and the inverse bijection gives its
white action. Thus, given the original tetrahedron tree with its face
data, recovering $C$ recovers the entire coloured flag action.

The $\langle R,C\rangle$-orbits are the old vertices. The $R$-cycles
list the vertices after only tree identifications and $C$ gives exactly
the missing identifications. The orbits of $\langle E,D\rangle$ are
the old edges. Indeed each black dart stands for one triangle side
with its order determined by the shore. The two moves traverse that
side through tree identifications and through its residual pairing
respectively. No old edge was lost since every $c$, tree-$a$ component
ends on residual flags. Each alternating orbit of the fixed-point-free
involutions $E,D$ has two cycles of $ED$, exchanged by $D$, even for
a coincident pair of transpositions. Hence $c(F)=2e$ for $e$ old edges.

For completeness one can read $e=N+v$ directly from the plane flag
residues at old vertices. In the three-colour graph of $a,c,d$, there
are $24N$ flags and $36N$ edges. Its two-colour circuit counts are
$2e,6N,4N$ for $ac,ad,cd$ respectively. For $ac$ the two orders of
the initial edge give separate circuits, equivalently the two returns
of $ED$ above. The other two circuits have lengths four and six.
The plane condition on the $v$ residues gives
$24N-36N+2e+6N+4N=2v$. It follows that
$$
          c(R)+c(C)+c(F)=(g+2)+3g+2(g+v-1)=6g+2v .
$$
This proves the second plane assertion.

## The group left on the two actions

Use one group label $x_i$ per black residual dart, with
$$
      x_{Ti}=x_i,\qquad x_{Ci}=x_i^{-1},\qquad
                  \prod_{i\ {\rm along}\ f}x_i=1
                        \quad(f\text{ an }F\text{-cycle}).          \tag{2}
$$
These are a presentation of the native group. Inside one tetrahedron
the $b,d,c$ graph is the Cayley graph of the adjacent transpositions
of $S_4$. The commuting and braid relations are the adjacent-transposition
presentation, so every internal walk between given flags is equivalent
to every other after imposing those circuits. Collapse these internal
paths. The $ab,ad$ circuits equate the six directed $a$-crossings
from a given triangle since $b,d$ generate all its orders. Reversal
inverts a crossing. Collapsing the selected tree sets its crossing
letters to one, leaving one letter per directed residual triangle.
This gives the first two equations of (2). For the last, start with
the white flag $di$, cross $a$, and take $q$ to the next white flag
$dFi$. The only non-tree crossing is from the triangle of $i$ and
has label $x_i$. This reads the $ac$ return after omitting tree letters.
Starting on the other order or reversing the circuit only shifts or
inverts a relator. Every circuit meets the residual flags by the path
argument for $q$. This proves (2) and the agreement with the
[dual edge words](../sphere-whitehead-presentations.md).

Use one potential $h$ per $R$-cycle and fix one such potential to one
in each orbit of $(R,C)$. There is an equivalent presentation
$$
 x_i=h_i^{-1}h_{Ci},\qquad
               h_i^{-1}h_{Ci}=h_{Ti}^{-1}h_{CTi} .                 \tag{3}
$$
Indeed the first equation automatically gives inversion across $C$
and telescopes around $F=RC$. Conversely, given inversion and the
$F$-words of (2), integrate along a spanning tree on the $R$-cycles
of each component from the prescribed root. The complementary edges
form a tree on its $F$-cycles. To see connectivity, any nonempty
proper set of dual vertices has nonempty edge boundary since $F,C$
generate the same orbits as $R,C$. This boundary is even at every
primal vertex, by following the cyclic order there. It cannot consist
of edges of the primal tree alone. The edge count for the dual tree
now follows from the plane equality. Peel its leaves. The word at a
leaf has exactly one as yet unchecked edge occurrence, forcing that
edge label to be the prescribed potential difference. This proves
existence and uniqueness over arbitrary groups, with no commutativity
assumption. The conversions are word substitutions inverse modulo
the respective relations.

For one vertex the same paired-triple data underlie the
[original-index mixed-direction test](a-mixed-direction-at-the-original-index.md).
Here signs need no normalization and we retain all vertex orbits.

## A common integral circulation lattice

Form the bipartite multigraph $X$ with one class the
$\langle T,C\rangle$-orbits (paired triangles), the other the
$\langle E,D\rangle$-orbits (old edges), and one edge $[i]_D$
between the two containing orbits. Orient every edge from the first
class to the second. The graph is connected by transitivity of
$\langle T,E\rangle$. The first class has $g$ vertices of degree three.
The second has $g+v-1$ vertices. Write $\mathcal Z(X;\mathbb Z)$ for
the integer edge values with signed sum zero at every vertex.

**Theorem.** If the native group has trivial abelianization, the
following map is an isomorphism of lattices,
$$
\begin{aligned}
 \mathbb Z^{\{R\text{-cycles}\}}/
       \{\text{constants on each }(R,C)\text{-orbit}\}
         &\longrightarrow \mathcal Z(X;\mathbb Z),\\
 h&\longmapsto y,\qquad
 y_{[i]_D}=(h_{Ci}-h_i)-(h_{CTi}-h_{Ti}) .
\end{aligned}                                                     \tag{4}
$$
In particular, after deleting one potential per orbit and keeping
just the rows outside **any** spanning tree of $X$, the matrix is
unimodular. For the analogous isomorphism over $\mathbb F_2$ it
suffices that the native group have no nonzero binary character.

Write $x_i=h_{Ci}-h_i$ and $z_i=h_i-h_{Ti}$. The expression
$x_i-x_{Ti}$ has the same value at $Di$ since $TDi=Ci$ and
$x_{Ci}=-x_i$. It sums to zero on each $T$-cycle, which meets
each incident $D$-pair of its paired triangle exactly once. On the
other class use
$$
             y_{[i]_D}=-z_i-z_{Di},\qquad z_{Ei}=-z_i .
$$
The second identity uses $RE=T$ and $TE=R$. Summing on an
$\langle E,D\rangle$-orbit gives zero, proving the flow condition.

The domain is free of rank $g+2-v$. The target has the same rank
$3g-(2g+v-1)+1$. Values on the edges outside a spanning tree give
integral coordinates, since eliminating the leaves determines each
remaining value and the final vertex equation follows by summing.
This works over every field too. In particular all the discarded
rows are integral combinations of the retained ones. With one
root potential per orbit, the retained square matrix $M$ therefore
has precisely the row span of the abelianized relations (3). The
native abelianization is $\operatorname{coker}M^{\mathsf T}$.
The cokernel of (4) is $\operatorname{coker}M$, with the same Smith
invariants. This proves the integral assertion. Over the binary
field the kernel consists of the binary characters by (3).

**The same spanning-tree deletion works before abelianization.**
Use the group-valued $x_i$ of (3). The equations at $i,Di$ are
equivalent since the second reads $x_{Ti}^{-1}=x_i^{-1}$.
At a paired triangle any two of the three equations imply the
third by transitivity of equality around a $T$-cycle. For an old
edge define $w_i=h_{Ti}h_i^{-1}$ in that order. Then
$$
             w_{Ei}=w_i^{-1},\qquad
     x_i=x_{Ti}\quad\Longleftrightarrow\quad w_{Di}=w_i^{-1}.
$$
Indeed the first formula uses $h_{Ei}=h_{Ti}$ and $h_{TEi}=h_i$.
The second rewrites $h_{Ti}h_i^{-1}=h_{CTi}h_{Ci}^{-1}$
using $TDi=Ci$. Around the even alternating $E,D$ circuit, all
but one inversion imply the last, including a circuit with two
parallel steps. Thus at every vertex of $X$ any one incident
equation follows from the rest. Start with just the equations
off any spanning tree and peel leaves of the tree of missing
equations. This recovers all of (3). In particular each such
complement gives a balanced presentation on $g+2-v$ generators
of the original group, whether or not it is trivial.

### Two projections onto the same graph

Both plane actions give graph maps with exactly two preimages per
edge of $X$. Orient their incidence edges consistently with $X$.

* In the subdivided $(T,E)$ graph, an edge joins $[i]_T$ to
  $[i]_E$ and maps to $[i]_D$. There are two source vertices above
  every paired triangle. The values $-z_i$ form a flow mapping to
  (4), by adding the two preimages on each edge.
* In the subdivided **dual** of $(R,C)$, the edge named $Ti$ joins
  $[Ti]_C$ to $[Ti]_F$ and maps to $[i]_D$. The first endpoint has
  a well-defined paired triangle since $T^{-1}CT$ acts within a
  paired triangle. The second has a well-defined old edge since
  $T^{-1}FT=ED$. There are two source vertices above every old edge.
  The values $-x_{Ti}$ form a flow by inversion and telescoping around
  $F$. The two preimages add to $-x_{Ti}-x_{TDi}=y_{[i]_D}$.

Every source flow arises from the indicated potentials. In the first
case the values on $i,Ei$ are negatives and sum to zero around each
$T$-cycle. Apply the tree integration of (3) additively on the plane
pair $(R,E)$, since $RE=T$ and $h_{Ei}=h_{Ti}$. In the second case
use $(R,C)$ as in (3), with the signs reversed. Thus both projected
flow lattices equal the image of (4) for any native group.

Under the theorem's hypothesis both maps on integer circulations
are surjective. The source ranks are respectively
$6g-2g-3g+1=g+1$ and $6g-3g-2(g+v-1)+v=g+2-v$.
Thus the second map is always an isomorphism under this hypothesis.
The first has kernel rank $v-1$ and is an isomorphism for one vertex.

## Local recovery from partial identifications

Provide $(T,E)$ on $\Omega$ and $(R_0,C_0)$ on a second set of names.
The unknown bijection $p$ satisfies
$$
     pR=R_0p,\qquad C=p^{-1}C_0p,\qquad TCTC=1 .
$$
We require that $C$ pair distinct $T$-cycles. An alignment specifies
all residual data by (1). Fix $p$ on any prescribed collection of
$R$-cycles. We count completions satisfying the binary hypothesis
of the theorem.

Call a matched pair of names across the two sets a crossing.
Whenever one crossing is known, $pR=R_0p$ gives the entire cycle
and its inverse correspondences. Read the following steps from
left to right, starting at $Ti$ in the first action,
$$
             p,\ C_0,\ p^{-1},\ T,\ p,\ C_0,\ p^{-1},\ T .
$$
The walk closes by $TCTC=1$. The first-action ends of the four
crossings in order are
$$
                     Ti,\ CTi,\ Ci,\ i .                          \tag{5}
$$
Here $TCTi=Ci$. The row for $Di$ uses the same four occurrences.
Coincident cycle names and repeated occurrences always retain their
multiplicity.

If just one occurrence in (5) is unknown, start immediately after
that crossing and follow the other seven steps. The two ends of
the traversed path give the missing crossing by closure. This is a
decoder on the given actions alone. For every cyclic choice of the
omitted crossing scan **all** names on its outgoing side and try
the other seven steps, skipping a trial if an unavailable crossing
is needed. Every successful trial is sound since each cyclic shift
of the full word acts identically on its starting set, by bijectivity
of each prefix. No row list or advance knowledge of $C$ is required.
Iterate until there is no change. Let $L$ be the union of the
remaining unidentified $R$-cycles.

For each true completion form a graph $B$ on the cycles in $L$
by joining the two cycle names in every row with exactly two
occurrences in $L$. Include isolated vertices and loops. Supplying
one crossing per connected component of $B$ finishes recovery. Across
each edge joining different cycles, identifying one cycle leaves a
single missing crossing and hence determines the next cycle. The
same scans perform this propagation without the decoder knowing $B$.

Write $b$ for the component count of $B$ and $u$ for the number of
$(R,C)$-orbits wholly in $L$. Let $X_*$ keep the edges $[i]_D$ of
$X$ with at least three occurrences of (5) in $L$. For any graph $G$
write $\beta(G)=|E(G)|-|V(G)|+\#\mathrm{components}(G)$. Then
$$
                    b\le u+\beta(X_*) .                          \tag{6}
$$
Indeed let $h$ range over binary functions zero off $L$ and constant
on each component of $B$. These form a space of dimension $b$. The
kernel of (4) on this space has dimension at most $u$ since
whole-orbit constants are exactly the kernel before basing, and
every orbit meeting the outside has its constant forced to zero.
Rows with no remaining entries vanish and those with one cannot
occur after closure. The two-entry rows
cancel by definition of $B$. Hence the image is supported on $X_*$
and has dimension at most its binary flow rank. This proves (6).

One can strengthen the graph bound by splitting the old-edge
vertices. In an alternating $E,D$ circuit contract each $E$-pair
to a point. Its $D$-steps are the incident edges of $X$. Cut the
circular list at any point $[i]_E$ where $i,Ti$ both lie outside
$L$. This is well defined since $[Ei]_R=[Ti]_R$ and
$[TEi]_R=[i]_R$. The binary value $z_i$ is zero at every cut.
In the formula $y_{[i]_D}=z_i+z_{Di}$ the sum over each interval
between successive cuts therefore vanishes separately. Use one
vertex for each such interval, keeping an uncut circle as a single
vertex. Delete the omitted edges as in $X_*$. Its resulting flow
rank can replace $\beta(X_*)$ in (6).

Two simpler bounds use only internal incidences. Write $m_C$ for
the number of $C$-pairs in $L$ and $m_T$ for the number of unordered
pairs of corners in a common $T$-triangle both in $L$. Then
$$
             \beta(X_*)\le \min\{m_C,m_T\}.                        \tag{7}
$$
At a paired triangle the three incident rows compare pairs among
the three $C$-pairs. With no internal $C$-pair their retained degree
is zero. With just one, only rows involving that pair can be retained,
giving degree at most two. With two or three such pairs the degree
is at most three. The flow dimension on a star of retained degree
$d$ is at most $\max(d-1,0)$, so summing over paired triangles gives
the first bound. For the second, if the two triangles have $k,k'$
hidden corners, then at least two retained rows require $k+k'\ge4$.
Indeed with at most three hidden corners the union of two distinct
rows covers all six positions and their intersection has size two,
so both cannot have three hidden corners. For $k+k'\ge4$ the count
$\binom{k}{2}+\binom{k'}{2}$ is at least two, enough for the entire
star dimension. This proves (7). In particular if each second-action
orbit has an identified dart and $L$ is independent under either
$C$ or triangle adjacency, closure identifies everything.

## Cost of the records

For fixed actions and prescribed partial identification, if $s$
bounds $u+\beta(X_*)$ over the allowed completions, their number
is at most
$$
                            2^{O(g)}s! .
$$
Mark the two sets of seed ends by bitmaps and give their bijection.
There are $b!$ choices for that permutation. Neither the order of
propagation nor the completion-dependent graphs are transmitted.
One may use the smaller bounds above for $s$.

For an unconditional application the rooted tetrahedron tree with
its incident face slots and maps costs $O(g)$ bits by ordered tree
traversal and bounded local choices. It already specifies $(T,E)$
on named darts. A separate unlabelled plane action $(R_0,C_0)$
also costs $O(g)$ bits. In each component record a rooted plane
spanning tree with the unused half-edge slots interspersed in its
contour. The remaining pairing is noncrossing in that contour
order and is recorded by parentheses. Component lengths and an
ordering of the unlabelled components can be given by concatenating
these descriptions with separators. Fix the resulting decoder names.

For each true alignment one may choose the initially identified
cycles separately. Mark both lists, and let $r_\ell$ count their
cycles of length $\ell$ on one side. Their bijections cost
$\prod_\ell r_\ell!$ choices and their offsets at most
$\prod_\ell \ell^{r_\ell}\le 2^{6g}$. With $L$ computed by closure
the resulting bound on the unmarked sphere count is
$$
       S_N\le 2^{O(g)}\max_{\rm inputs}\min_{\rm initial\ cycles}
            \left( (u+\beta(X_*))!\prod_\ell r_\ell! \right).
$$
The maximum may be taken over marked input trees and alignments.
Every record reconstructs its residual pairing and hence one
triangulation. This argument needs only the binary hypothesis and
the two plane assertions. The bound is exponential for any family
on which the logarithm of the displayed factorial product can be
made $O(g)$ uniformly. The two plane assertions alone do not give
that estimate here.

[Flag words, Smith indices, tree complements and local recovery checks](verify_residual_flag_actions.py)
