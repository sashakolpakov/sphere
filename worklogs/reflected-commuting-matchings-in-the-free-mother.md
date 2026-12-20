# Reflected commuting matchings in the free mother

The [matching windows](matching-windows-in-the-free-mother.md) admit
two commuting permutations on each orbit. The exchanged orbits allow
arbitrary primitive vectors. The orbits preserved by reflection need
no extra relation, even on noncyclic grids.

Fix a transitive plane pair $Q,\sigma$ on $n$ names, so $Q^2=1$ and
$c(Q)+c(\sigma)+c(\sigma Q)=n+2$, where $c$ counts cycles. Compose
permutations rightmost first. Choose an involution $V$ with $f$ fixed
points and set
$$
 K=\sigma^{-1}V\sigma,\qquad A=QV,\qquad B=QK.
$$
Require $AB=BA$. Then $Q$ inverts both $A,B$, and
$$
               D=QAB=VB=KA
$$
is an involution. Write $x_{Vi}=x_i^{-1}$ with $x_i=1$ at fixed
points of $V$, using one free letter per two-cycle. Put
$y_i=x_{\sigma i}$, so the same rules hold for $y,K$. Impose
$$
\begin{array}{ll}
 x_i y_{Ai} x_{Bi}^{-1} y_i^{-1}=1 & (Di\ne i),\\
 x_i y_{Ai}=1 & (Di=i).
\end{array}                                                       \tag{1}
$$
There is one row per orbit of $D$. Indeed the first row reads
$x_i y_{Ai} x_{Di} y_{Ki}$ and changing $i$ to $Di$ rotates the
row by two, since $AD=K$. At a fixed point the four-term equation
would be the square of the second row. We require the half itself.

Use $x_i,y_i$ as outgoing labels for the $A,B$ arrows, multiplying
in traversal order. In particular (1) gives commutation of the
labelled permutations everywhere. Partition the joint $A,B$ orbits
under the involution induced by $Q$. For each exchanged pair take
one of the two orbits $O$ and a primitive vector $(u,v)$ in
$$
        \Lambda_O=\{(a,b)\in\mathbb Z^2:A^a B^b i=i\},\qquad i\in O.
$$
The lattice does not depend on $i$. Primitive means nonzero and
indivisible in this lattice. Impose the label of $A^u B^v$ at one
site of $O$ equal to one. Changing the site conjugates this label.
Let $s$ be the sum of $|u|+|v|$ for these choices.

Count simultaneous conjugacy classes with trivial group, including
the chosen orbits and slopes. At fixed $n,f,s$ their number is at most
$$
                        C^{n+s} S_{8n+8f+4s}                     \tag{2}
$$
for an absolute constant $C$. The same bound after adjusting $C$
counts named choices at one prescribed pair $Q,\sigma$. This criterion
includes the universal length-two matching test below.

## Reflected orbits give exact differences

On any joint orbit preserved by $Q$, there are values $p_i$ with
$$
        p_{Qi}=p_i,\qquad
        x_i=p_i^{-1}p_{Ai},\qquad y_i=p_i^{-1}p_{Bi}.             \tag{3}
$$
This holds in the group defined by (1) alone. It also holds if
$x,y$ are initially independent with just their respective inverse
and fixed-point rules and (1).

Identify the orbit with $\mathbb Z^2/\Lambda$ so $A,B$ add the two
unit vectors. Then $Q$ acts by $z\mapsto c-z$ for some integral $c$.
On $\mathbb Z^2$ integrate the periodic arrow labels from the origin,
getting $p(z)$. Exchanging adjacent coordinate steps preserves
products by commutation, so this only depends on $z$.
For $\lambda\in\Lambda$ put $Rz=c+\lambda-z$. Reflection preserves
traversal labels. For instance the reflected horizontal step reads
$x_{Vz}^{-1}=x_z$, interpreting subscripts modulo the lattice.
Thus $p(Rz)=t_R p(z)$ with $t_R$ independent of $z$.

Write $c+\lambda=2z+\epsilon$, each coordinate of $\epsilon$ zero
or one. If both are zero, $z$ is fixed. For $\epsilon=(1,0)$
the site is fixed by $V$ and the step to $Rz$ has label one.
For $(0,1)$ use the $K$ fixed-point rule. For $(1,1)$ the site
is fixed by $D$ and the two-step path to $Rz$ has label one by
the half row. In all cases $t_R=1$. Composing two reflections gives
any lattice translation, so $p$ descends and satisfies (3).
Conversely (3) gives every local rule, including the half row.

Consequently if every orbit is preserved by $Q$, one can use
just one value $p$ per $Q$ cycle and pin one of them per joint
orbit. The entire remaining test is
$$
          p_i p_{\sigma i}^{-1}=p_{Ki}p_{\sigma Ki}^{-1}.            \tag{4}
$$
Indeed $p_{Ai}=p_{Vi}$ and $p_{Bi}=p_{Ki}$. Equating $y_i$ to
$x_{\sigma i}$ gives (4). Integration with the indicated pins and
taking differences are inverse, over arbitrary groups.

## The central rotation

Use the [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
at one central vertex with one loop per $V$ pair. A directed name
$i$ starts at end $i$ of its loop. For each $V$ fixed site use a
separate edge to a new leaf and represent its token by going out
and back. These leaf edges are precisely the tree we pin.

Write the rows (1) as positive directed tokens
$$
             x_i y_{Ai} x_{Di} y_{ADi},\qquad x_i y_{Ai}.
$$
There is one $x_i$ and one $y_i$ token at every name, since the
successive pairs of positions are indexed by the sites $i$.
Give the central end $i$ the cyclic list
$$
    X\text{ start},\quad X\text{ finish},\quad
    Y\text{ start},\quad Y\text{ finish}.                         \tag{5}
$$
Here $X$ start means the start of $x_i$ and $X$ finish the finish
of $x_{Vi}$. For $Y$ start use $y_{\sigma^{-1}i}$, and for $Y$
finish use $y_{\sigma^{-1}Vi}$. These orders are opposite across
each loop. At a leaf take the reverse order, with turns pairing
the two $X$ ports and the two $Y$ ports. These pairs are noncrossing.

To check the central turn graph, expand the rotation at $\sigma i$
into ends $X_{\sigma i},Y_i$ linked by one extra edge. Their rotations
are respectively
$$
    (X\text{ start},X\text{ finish},\text{link}),\qquad
    (Y\text{ start},Y\text{ finish},\text{link}).
$$
Contracting this link restores (5). The ordinary turns are the
following two sets, once each for every $j$,
$$
       X_j\text{ start to }Y_j\text{ finish},\qquad
       X_j\text{ finish to }Y_{Qj}\text{ start}.
$$
Indeed $x_i$ finishes at $X_{Vi}$ and $y_{Ai}$ starts at
$Y_{QVi}$, then finishes at $Y_{KAi}=Y_{Di}$. This also verifies
the formula on a half row.

These turns form the polygons on $X_i,Y_i,X_{Qi},Y_{Qi}$ for each
$Q$ pair, and digons at its fixed points. All extra links lie on
the outside in the displayed rotations. Contract each polygon
along all but one edge, deleting the remaining adjacent loop.
The extra links now go from the $Q$ cycle of $i$ to that of
$\sigma i$. The rotation is the incoming and outgoing link at $i$,
then the incoming and outgoing link at $Qi$ when distinct.
Reversing all orders would give the same plane test. The graph is
connected by transitivity. Following links and rotating gives
$c(\sigma)+c(\sigma Q)$ circuits, by the outgoing and incoming
return permutations $\sigma$ and $Q\sigma^{-1}$. There are
$c(Q)$ vertices and $n$ links. Plane equality follows, and the
contractions and adjacent loop deletions preserve it.

## The primitive insertions and inverse

In (5) reserve the gap from start to finish separately at $X,Y$.
These are the inside gaps of the polygons and they correspond
in reverse order at opposite ends. On an exchanged pair of orbits
each polygon has exactly one site $i$ in the chosen orbit. Following
the inside circuit gives the four gaps in order
$X_i,Y_{Qi},X_{Qi},Y_i$. With $+$ denoting outgoing and $-$
incoming for the arrows $A,B$ on this orbit, the order up to a
cyclic shift is $X^-,Y^+,X^+,Y^-$. In fact the arrow arriving by
$A$ at $i$ finishes at $X_{VA^{-1}i}=X_{Qi}$, and similarly for $B$.
None of these tokens is a leaf detour, since both $V$ and $K$
exchange the two orbits.

Apply the [primitive level ordering](independent-lattice-words-on-the-two-commuting-pairs.md#a-word-for-any-primitive-vector)
in these gaps. After inverting or exchanging axes as needed, the
chosen vector has nonnegative coordinates $a,b$ and the indicated
four-gap order. Starting at level zero, take a horizontal step and
add $b$ if the level is below $a$, otherwise take a vertical step
and subtract $a$. In $a+b$ steps this reads the chosen product by
commutation. A repeated visit at one site has different level,
since otherwise the intervening steps would be a shorter parallel
lattice vector. Increasing levels on arrivals and decreasing levels
on departures give reversed orders along each arrow. The cited
ordering pairs the inserted ports without crossing inside each
polygon. This argument concerns the cyclic order of its gaps, so
it applies also if some of their vertices agree after contraction.
Equivalently insert the turns before contracting the extra links.
This keeps the local graph connected and plane.

Before insertion there are $2n$ tokens. Each fixed site requires
one additional traversal for each type, so the total length with
the slopes is $2n+2f+s$. For recovery mark the base walks and
their starts and directions. Read leaf detours as single tokens.
At each pair of positions in a base row, let the first token have
directed name $i$. The second names $\sigma Ai$ and the immediately
preceding token names $V\sigma i$, including on a half row. This
recovers $\sigma$ and $A$ at every name, hence $Q=AV$ as well.
For a slope row mark the axis and sign of every step. Its directed
name now identifies the starting site using the recovered data,
and the signed counts give its vector. The marks cost exponentially
many choices in the length. The walk transfer has at most 48
readings before marks, proving (2). Aligning with one fixed named
coefficient pair costs at most $n$ choices by transitivity.

## Matching windows are included

Take $B=A^L$ on a joint $Q,V$ orbit, $L\ge2$. On exchanged orbits
choose the primitive vector $(L,-1)$. It imposes
$$
                   y_i=x_i x_{Ai}\cdots x_{A^{L-1}i}.
$$
Commutation propagates this to the entire chosen orbit. Reflection
gives the other half, since $K=VA^{L-1}$. On a preserved orbit the
same formula follows directly by telescoping (3). Conversely the
window equations give commutation and every half row. At a fixed
point of $D=VA^L$ the length $L+1$ product in the half row cancels
by reflection, with a fixed token in the middle if necessary.
This proves equivalence of the groups. In particular $L=2$ includes
the [universal matching test](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
with $s\le3n/2$.

[Checks of the rotations, half rows, reflected gradients, primitive words and recovery](verify_reflected_commuting_matchings.py)

## A free choice of the matching and a second plane test

Allow **arbitrary cycle lengths of** $Q$ and any involution $V$.
Use any pair $Q,\sigma$ generating a transitive group with
$c(Q)+c(\sigma)+c(\sigma Q)=n+2$. Keep the definitions
$K=\sigma^{-1}V\sigma$, $A=QV$, $B=QK$ without imposing commutation.
Put $D=KA$, which need not be an involution. Impose just
$$
              \prod_{i\text{ around }C} x_i y_{Ai}=1
                         \quad(C\text{ a cycle of }D).              \tag{6}
$$
With no slope walks the bound is $C^n S_{8n+8f}$ on successful
classes, or on named choices for one fixed pair.

Indeed $y_{Ai}$ finishes at $Y_{KAi}=Y_{Di}$ and the next token
starts at $X_{Di}$. Thus the same central rotations work with
exactly the same turns. More explicitly, expand the extra links as
above. The ordinary polygons alternate $X_i,Y_i,X_{Q^{-1}i},
Y_{Q^{-1}i},\ldots$ around each $Q$ cycle. Contract the
$X_i,Y_i$ link first at every site. At this merged end the
order is the link to $Y_{Qi}$, the incoming and outgoing extra
links at $i$, then the link from $X_{Q^{-1}i}$. Contracting the
remaining polygon and removing its adjacent loop puts the
incoming-outgoing pairs in **reverse** $Q$ order. The outgoing
return is $\sigma$, the incoming return is $Q^{-1}\sigma^{-1}$,
so the assumed equality is exactly the required plane test.
In the inverse the preceding token at $x_i$ still has directed
name $V\sigma i$. Every count except the slope cost is unchanged.

There is a convenient sufficient numerical condition for replacing
(6) by the gradient test (4). Let $e$ count the joint $Q,V,K$
orbits. Require
$$
                     c(Q)+f+c(D)=n+2e.                            \tag{7}
$$
Under (7) the group in (6) is exactly the group in (4), where one
$p$ is pinned per joint $Q,V,K$ orbit. In particular the directed
differences on paired arcs in (4) are equal with the **same** sign.

For a direct proof first separate $x$ and $y$, keeping their own
inverse and fixed-point rules. Use an auxiliary graph on $Q$ cycles.
A $V$ pair gives one $X$ edge between the classes of its sites,
and a $K$ pair gives one $Y$ edge in the same way. A fixed point
of either matching gives its own additional leaf edge. The order
at a class is $X_i,Y_{Qi},X_{Qi},Y_{Q^2i},\ldots$ through one full
turn in the $Q$ order. The edge of type $X$ at $i$ leads
to the class of $Vi$, then rotation gives $Y_{QVi}=Y_{Ai}$.
Crossing that edge and rotating gives $X_{KAi}=X_{Di}$. A leaf
uses two steps of its edge before continuing. Thus the circuits
of the rotation are exactly (6) with the leaf detours. The vertex,
edge and circuit counts are $c(Q)+2f,n+f,c(D)$, on $e$ components.
Their plane equality is (7).

On each plane component leave the labels on a spanning tree
arbitrary and integrate them from the chosen pin, treating leaves
as identity edges. In the resulting vertex coordinates tree edges
carry the identity. The remaining edges form a tree on the circuits.
Indeed they connect the circuits, since a cut of circuits supported
on the original tree would give a nonempty even subgraph of that
tree. Their number is one less than the circuit count by (7).
Peeling the circuit tree in (6) makes each remaining edge label
trivial in these coordinates. This proves exactly (3) in the
auxiliary graph. Reinstating $y_i=x_{\sigma i}$ now gives (4),
with the inverse obtained by integrating from the pins.
