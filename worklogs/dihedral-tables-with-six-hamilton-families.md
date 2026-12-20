# Dihedral tables with six Hamilton families

There are infinitely many odd $n$ for which at least
$\exp(\Omega(n^2\log n))$ inequivalent systems below satisfy **all**
the local rotation tests in the
[single walk group transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
They use $36n^2$ letter occurrences before adding further relations.
Their remaining group has a presentation on a bipartite graph with
$2n^2$ vertices and $4n^2$ edges. The construction also gives four
independent places for adding relations with controlled local orders.
The counting result here is for these inputs. Passing the remaining
group test is essential to obtain a sphere bound.

## Two partitions of the dihedral table

Use a finite abelian group $H$ of odd order $n>1$, written additively.
Use the generalized dihedral group with multiplication
$$
 (a,i)(b,j)=(a+(-1)^i b,i+j)
$$
where the second coordinate belongs to $\mathbb F_2$. Make the complete
tripartite graph on three copies of this group. Name the vertices
$A(x,\alpha)=(x,\alpha)$, $B(y,\beta)=((-1)^\beta y,\beta)$ and
$C(z,\gamma)=(z,\gamma)$ in their own classes.

The $L$ triangles have $C=AB$. In particular their bits sum to zero.
Each of the following blocks has two vertices per class. List their
indices in bit order $0,1$. At $t=(x,y)\in H^2$ choose a nonzero
$h=h(x,y)\in H$ and put $p=x+h$, $q=y-h$.

| Block | $A$ | $B$ | $C$ |
|---|---|---|---|
| $K_t$ | $x,x$ | $y,y$ | $x+y,x-y$ |
| $M_t$ | $x,p$ | $y,q$ | $x+y,x-y+h$ |

In each block the four even triangles are $L$ triangles. Add its four
odd triangles as $K$ or $M$ relations. Write
$$
 r(t)=(x,q),\qquad c(t)=(p,y),\qquad d(t)=(p,q).
$$
Each $L$ triangle occurs in one $K$ block, whose index is its **address**.
For the $L$ triangles of $M_t$ the four addresses are
$$
 \begin{array}{c|cccc}
  (\alpha,\beta)&00&01&10&11\\ \hline
  \text{address}&t&r(t)&c(t)&d(t).
 \end{array}                                                     \tag{1}
$$
Thus the $M$ blocks also partition the $L$ triangles exactly when
$r,c,d$ are permutations. Each edge belongs to exactly one $L$ triangle.
Consequently the blocks within each partition are edge disjoint, and
each edge occurs once in each of $L,K,M$. The condition $h\ne0$ keeps
$K,M$ distinct.

## Rotations and the six families

Use order $(L,K,M)$ at an edge end pointing to the next class in
$A,B,C,A$, and the reverse order at the opposite end. At one vertex
the three families give three matchings between its two neighbour
classes. Identify each matched pair of $L$ ends. The $K$ and $M$
matchings now give two doubled matchings on the $L$ entries. At $A$
the first matches the two entries with the same $K$ address, the
second matches those with the same $M$ index. The same rule works at
$B,C$. Alternating between the two matchings, with the direction chosen
in the table, gives the six permutations below. Products act rightmost
first.

| Vertex | Movement between addresses in one $M$ block | Permutation | Preserved index |
|---|---|---|---|
| $A(x,0)$ | $t\to r t$ | $r$ | first |
| $A(x,1)$ | $c t\to d t$ | $r'=d c^{-1}$ | first |
| $B(y,0)$ | $t\to c t$ | $c$ | second |
| $B(y,1)$ | $r t\to d t$ | $c'=d r^{-1}$ | second |
| $C(z,0)$ | $t\to d t$ | $d$ | sum |
| $C(z,1)$ | $r t\to c t$ | $d'=c r^{-1}$ | difference |

Require each permutation to give a single $n$-cycle on each of its
$n$ lines. This is exactly local connectivity. At each vertex the
local graph has $4n$ vertices and $6n$ edges. There are $n$ quadrangles
of each of the two types $L,K$ and $L,M$, and two length-$2n$ circuits
of type $K,M$. Indeed the opposite orders at the two neighbour classes
trace each two-colour circuit as a face. The long circuits correspond
to the two choices of bits on the other classes summing with the vertex
bit to one. In each circuit the pairs joined by $K$ are ordered by
the relevant line permutation or its inverse. This gives $2n+2$
faces and verifies the plane test.

## A symmetry reducing six requirements to two

For constructing $h$, put $u=x,\ v=-y$ and write $f(u,v)=h(x,y)$.
Impose the symmetry
$$
 f(u,v)=f(-u-f(u,v),v)=f(u,-v-f(u,v))=f(v,u).                    \tag{2}
$$
The two replacements are commuting involutions, since they keep the
value of $f$. Thus $r,c,d$ are bijective, by negating the changed
coordinates after one or both replacements. The row permutation in
the new coordinates is $v\mapsto v+f(u,v)$ and the diagonal one is
$(u,v)\mapsto(u+f,v+f)$ on $u-v$ constant. Swapping coordinates gives
the column test. At first coordinate $p=u+f$, the second row test
uses $f(-p,v)=f(u,v)$, so it is the first at $-p$. The analogous
identity applies at columns. The last test $d'$ starts at
$(u,v+f)$ and ends at $(u+f,v)$. In coordinates $(u,-v-f)$ on
the input it is the ordinary diagonal test, by (2). Hence only the
row and diagonal tests need be constructed.

## Sparse initial choices

Fix $\ell=4099$ and let $Q=\mathbb Z/\ell$. We will use
$H=Q\times E$, $E=\mathbb F_3^j$, of order $n=\ell k$ with $k=3^j$.
Start on $Q$ with $f=1$. Its row and diagonal cycles are full.
Keep the auxiliary condition that
$$
                    m(u)=-u-f(u,u)
$$
is an involution with $u\mapsto u-m(u)$ bijective. It holds initially.

For one step extend the current group by $\mathbb F_3$ and put
$$
       f_{\rm new}((u,a),(v,b))=(f(u,v),\lambda(u,v)).
$$
Use $\lambda=0$ except when $v=u$ or $v=m(u)$. On this support
choose $\lambda=\pm1$ constant on each square of one $m$-orbit.
These squares are precisely the orbits of diagonal points $(u,u)$
under the operations (2). Choose the signs so that
$\sum_u \lambda(u,u)\ne0$ in $\mathbb F_3$. All plus signs work
unless the sum vanishes, in which case reverse the sign on the
unique fixed point, which exists by bijectivity of $u-m(u)$.
The new function satisfies (2).

A row return adds the sum of one or two equal signs to its new
coordinate. A diagonal return adds the sum of the signs on the
old diagonal, since the new coordinate difference is fixed. For
each nonzero old difference there is exactly one sign, by
bijectivity of $u-m(u)$. At zero the sum is nonzero by choice.
Every old cycle therefore lifts to one full cycle on each new
line. Finally
$$
 m_{\rm new}(u,a)=(m(u),-a-\lambda(u,u))
$$
is involutive and its difference map is bijective, since
$2a+\lambda(u,u)$ permutes $\mathbb F_3$.

Iterating gives $f$ with first coordinate 1. Use centred quotient
coordinates
$$
                 a=u_Q+1/2,\qquad b=v_Q+1/2.
$$
The operations (2) project to signed coordinate permutations.
Outside $a=\pm b$ every added coordinate of $f$ is zero, since the
support at each step projects into the previous diagonal squares.

## Independent choices without changing the full returns

Choose a function $g:E^2\to E$ as follows. Use disjoint sets
$$
              (X+\langle e\rangle)\times(Y+\langle e\rangle),
              \qquad 0\ne e\in E,                                \tag{3}
$$
giving $g$ the constant value $e$ on each such set and zero off
their union. For each line choose once which of its two generators
to use as $e$. For a given input, adding any multiples of $g$ to
the two coordinates preserves the value of $g$, including the zero
case. In particular row and diagonal shifts by $g$ have inverses
given by $-g$.

Use the sixteen quotient positions
$$
 (1000,500)+\sum_{i\in I}v_i,\qquad I\subseteq\{1,2,3,4\},
 \quad (v_1,v_2,v_3,v_4)=((0,1),(5,0),(25,25),(125,-125)).
                                                                    \tag{4}
$$
At these positions replace $f=(1,0)$ by $(1,(-1)^{|I|}g)$
on the fibre coordinates of $u,v$. Copy the change by every signed
coordinate permutation $S$ of the quotient plane, replacing $g$
in that copy by $g\circ S^{-1}$ on $E^2$. Here the arguments of
$g$ change and its value is retained. These eight sets are disjoint
and avoid $a=\pm b$: their centres have distinct coordinates in
absolute value and lie at pairwise maximum-coordinate distance at
least 500 modulo $\ell$, while each position is within 155 of its
centre. The separation from either diagonal also follows from
$500>2\cdot155$. The replacements preserve (2). For example, the
change $u\mapsto-u-f$ negates $a$ and negates the first fibre
coordinate with an additional translation by a multiple of $g$.
This last translation does not change the chosen value by (3).

For each of the four directions in (4), the sixteen positions
pair off by toggling the corresponding bit of $I$. There are no
other positions from that set on a line of this direction through
a pair. In fact, project transversely by $a,b,a-b$ or $a+b$.
The three nonzero absolute projected steps are superincreasing in
their given order, and all their sums have absolute value below
$\ell/2$. This argument persists after signed permutations.
On the short segment between a pair, of at most 125 steps, no other
copy can intervene by the same separation estimate. The entire
segment stays away from the two diagonals.

Along a row or a diagonal the quotient motion advances by one.
The two modified steps in a pair give inverse permutations on
the same fibre, since they use opposite signs of the same function,
and the intervening steps act trivially there. These short segments
are disjoint on the cyclic line. Deleting their contributions
preserves the full return when started outside the segments (and
hence its cycle type at every start). Thus all six Hamilton tests
still hold.

There are $k^2(k-1)/18$ possible sets (3), since there are
$(k-1)/2$ directions and $k^2/9$ sets per direction. Each choice
forbids at most $9(k-1)/2$ sets meeting it. Until
$t=\lfloor k^2/162\rfloor$ choices, at least half remain. The
number of functions is therefore at least
$$
                \frac{(k^2(k-1)/36)^t}{t!}
                      =\exp(\Omega(k^2\log k)).
$$
A function recovers the disjoint sets since a nonzero value specifies
their direction. The construction recovers $g$ at $I=\varnothing$
in (4). The $M$ triangle at the two bit-zero vertices recovers
$x-y+h$, hence $h$. Even after forgetting the names of all $6n$
vertices and marking the three triangle families at cost at most
$3^{12n^2}$, the same order of logarithmic growth remains since
$\ell$ is fixed. The same reasoning applies after adding $O(n^2)$
occurrences, by also marking which walks were added.

## Exact remaining presentation

Use any group, with products in traversal order. Each block
contains all eight triangles on its six vertices. Their edge
labels are differences $F_i^{-1}F_j$ of six potentials. Indeed fix
one $A$ potential, use the incident edges to determine the $B,C$
potentials, and then their mutual edges are correct by the triangles.
A second $A$ potential exists because the $B,C$ graph is connected
and the remaining triangles hold. This leaves an arbitrary common
left factor on the block.

Write $k_{t,i},m_{s,i}$ for the potentials in the two types of
blocks. Make one vertex per block and one edge per common $L$
triangle. From $K_{f s}$ to $M_s$ take the edge for
$f\in\{1,r,c,d\}$ according to (1). The discrepancy
$m_{s,i} k_{f s,i}^{-1}$ has one common value for the three vertices
$i$ of this triangle. Give the edge the inverse of that value as
its label in the indicated direction. Products around the six
families of alternating two-colour circuits must be one, since
each circuit uses just one original vertex for comparison. These
are all such circuits by the six Hamilton hypotheses.

Conversely, reverse the calculation. At each original vertex
choose one initial potential and propagate it around its cycle,
using left multiplication by inverse edge labels in the given
direction, and by the labels going backwards. The circuit product
makes the propagation consistent. The two block systems define
identical edge labels since each edge belongs to one common
triangle. The initial potentials differ by right multiplication
at each original vertex, which is exactly a change of coordinates
on the original graph. Left factors at blocks are the changes of
coordinates in the graph of blocks. That graph is connected: all
blocks meeting any one original vertex communicate along its
alternating cycle, and the original graph is connected. This
proves the asserted presentation with one spanning tree pinned.

For further walks one can use the $K$ potentials directly. At a
turn from an incoming edge of address $t$ to an outgoing edge of
address $t'$ at vertex $i$, multiply by
$$
                         k_{t,i}k_{t',i}^{-1}.                     \tag{5}
$$
The cyclic product is precisely the additional relation. The
initial rank before any relations on the graph of blocks is
$2n^2+1$. The six families supply $6n$ circuit relations.

## Extra turns in the four odd layers

Use the $K,M$ face at both ends of an edge for an extra occurrence.
Each such turn stays in one odd bit triple. The four layers are
edge disjoint, so their choices are independent. For one extra
occurrence of every edge in a layer, choose a permutation $\rho$
of addresses at each vertex, going from incoming to outgoing in
the class direction $C\to A\to B\to C$. The incoming and outgoing
ends alternate on the long face, with each pair at a single
address joined by $K$. Test the new matching for noncrossing in
this order. Equivalently, if the two old matchings act from incoming
to outgoing as $1,\sigma$, the test is
$$
                     c(\rho)+c(\rho^{-1}\sigma)=n+1.
$$
Indeed inserting the matching in the face gives precisely these
two counts of new faces (alternating with $K$ and $M$), and the
required increase is $n$. The direction of $\sigma$ may invert
the displayed line permutation. Once every test passes, the
extra walks are the cycles of the three successive turns, evaluated
by (5). At an edge the insertion is between $K,M$ at both ends,
so opposite orders are preserved.

One explicit choice of legal turns in $K$ addresses is
$$
 \begin{array}{c|c}
 A(x,\alpha)&(x,y)\mapsto(x,-y)\\
 B(y,\beta)&(x,y)\mapsto(-x,y)\\
 C(z,0)&(x,y)\mapsto(y,x)\\
 C(z,1)&(x,y)\mapsto(-y,-x).
 \end{array}
$$
Each reverses the corresponding line permutation by (2).
For example $d$ takes $(x,y)$ to $(x+h,y-h)$, whose swap
$(y-h,x+h)$ has the same offset, and $d'$ takes $(x,y-h)$ to
$(x+h,y)$, where the negative swap gives $(-y,-x-h)$. The
offset at $(-y,-x)$ is again $h$. For the rows, negating the
second coordinate of the output uses the offset at $(x,-y+h)$,
which is $h$, for both $r$ and $r'$. The column calculation uses
$(-x-h,y)$. A reflection of an odd full cycle and its product
with that cycle each have $(n+1)/2$ cycles, as required.

This particular choice gives $(n^2+n)/2$ relations per layer but
does not have sufficient rank. On each orbit of eight distinct
addresses under signed coordinate permutations there are four
extra hexagons per layer. Their binary rows in (5) sum to zero
within the layer, since each line reflection permutes the addresses
there. Thus at most twelve of the sixteen rows are independent,
and only $O(n)$ addresses have smaller orbits. Even together with
the $6n$ old rows this leaves linear rank in $n^2$. For this rank
comparison the $K$ potentials after the old equations and coordinate
changes give the same binary solution space as the block presentation,
by the two-way calculation above. Other choices of admissible turns
or additional relations would have to address the residual group.

The [checker](verify_dihedral_hamilton_tables.py) checks the recursive
cycles, the signed copies and cancellation on all quotient directions,
the plane tests, the block graph, and the orders and binary rank of the
displayed extra turns.
