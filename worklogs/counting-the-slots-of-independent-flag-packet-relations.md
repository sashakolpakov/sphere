# Counting the slots of independent flag packet relations

For the unmarked counts at the original size,
$$
               S_N\le H_N\le C^N N^{116N/715}.                     \tag{1}
$$
Here $H_N$ counts generalized rational homology spheres. We use
all $2N$ rows of the Schreier graph of the flag mother.
The bound uses only rank over a field.

## Permutations at the original index

In $\Gamma=A_4*_{C_3}S_3$ use the
[generators](mother-group-permutation-coordinates.md)
$a,b,t$ and write $u=ab$, $v=at$. On $12N$ cosets assume
transitivity and free restrictions to both factors. The packet
graph $Q$ has $N$ vertices given by the $A_4$ orbits, with an
edge for each $S_3$ orbit. Its $2N$ edges are called rows.
Their ends are the $a$-cycles. Each row has three slots, the
$v$-pairs across its ends. Use one letter for each alternating
$u,v$ circuit. Its two poles are the two cycles of $uv$,
exchanged by $v$. Each slot carries the letter of its circuit.

In the signed row-by-letter matrix a slot contributes according
to which way the circuit passes through the row. A column is
a circulation on $Q$. We require rank $n=N+1$, the whole cycle
rank of $Q$. Indeed the quotient by the first returns has
abelianization over the field of dimension $N+1$ minus this
rank, by the [amalgam basis](a-quarter-bound-in-the-flag-mother.md#the-return-matrix).
Use the binary field for the sphere condition or the rationals
for $H_N$.

Apply [transposition](binary-components-of-ternary-returns-in-the-flag-mother.md#transposition-on-the-original-flag-count)
directly, **before** erasing any row of $Q$. The rotation is
$\sigma=uv$, the turns are $\kappa=av$ and the sought matching
is $\lambda=v$. Thus $\kappa\lambda=a$, and the words are the
$2N$ triples of slots with the same signed matrix. For $e$
letters and $b_0$ joint orbits of $\sigma,\kappa$ we have
$$
  12N+2b_0\ \ge\ 2e+6N+4N,\qquad b_0-1\le e-(N+1).
$$
The first inequality uses $\sigma\kappa=u a^{-1}$ conjugate
to $b$. The second uses the potential differences on the
orbit graph joined by the letters. They telescope on the
triples and have dimension $b_0-1$ by connectivity.
Both inequalities are equalities. Record the plane rotation
orbits and a spanning tree of $b_0-1$ letters at linear cost
as in the transposition proof. The remaining $n$ columns
are independent. The inverse is $a=\kappa v$, $u=\sigma v$,
$b=a^{-1}u$, $t=a^{-1}v$.

## States and packet types

Use the [two-walk code](identifying-signed-classes-by-two-walks-in-the-flag-mother.md).
At a state of interest it has exhausted all disclosures and
identifications by paths of length at most eleven. Include the
initial tree among the disclosed letters. Write

* $m$ for the number of individual letters still unknown,
  $d$ for their number of current classes,
* $j$ for the number of binary identifications made so far,
  counting one for each merger using an actual word with one
  disclosed and two remaining slots in different classes,
* $T$ for the number of distinct remaining three-letter supports.

In particular $n-d-j$ counts all other dimension losses. At
such a state no row has just one remaining slot. Rows with
two remaining slots are called binary. Their visits are in
the same class with opposite projected signs. A row with
three remaining slots is active. It uses three distinct classes.
Two different supports share at most one class. All active
rows on the same support agree up to reversal and cyclic order,
so we can choose one representative. The resulting $T$ by $d$
matrix has rank $d$, by restriction to class assignments.

Within a packet each two distinct $a$-cycles are joined by one
$u$-pair, by regularity of $A_4$. Give the packet four abstract
indices, with each end indexed by the triple omitting one index.
Each $u$-pair then corresponds to the two indices common to
its ends. Their letter is the same. Declare two indices equivalent
if equal or if their pair has a disclosed letter. This is transitive
by the exclusion of rows with just one unknown slot. We use the
[packet counts](incidence-rank-after-flag-disagreements.md#packet-counts-and-the-graph-of-binary-rows)
in the following table.

| Count | Block sizes | Active ends | Binary ends | Fully disclosed ends |
|---|---|---:|---:|---:|
| $A$ | $1,1,1,1$ | 4 | 0 | 0 |
| $B$ | $2,1,1$ | 2 | 2 | 0 |
| $C_{22}$ | $2,2$ | 0 | 4 | 0 |
| $C_{31}$ | $3,1$ | 0 | 3 | 1 |
| $D$ | $4$ | 0 | 0 | 4 |

In every $A$ packet **all six classes are different**.
At each index the three incident pairs have their pole ends
connected by the three turns of a triangle. To see this,
orient the four triples by $a$, so the common pair has
opposite orientations on adjacent triples. These are the
induced cyclic orders of the regular $A_4$ action. At a slot
$x$ the turn from $v x$ goes to $a x$. On the adjacent triple,
$u x=(uv)v x$ belongs to the same pole as $v x$.
This gives precisely the three turns at each index, with
opposite poles at the two ends of each index pair.
If two different pairs have the same class, some two distinct
indices therefore have a common class pole at their corners.
The class joining these indices then has a path of length
at most two between its two poles, using the two corner
triangles. This contradicts the stopping rule.

## Counting circuits from above

Let $c$ be the number of components of the active subgraph
of $Q$, ignoring isolated vertices. Each such component has
vertices of types $A,B$. Its total cycle rank over all
components is $A+c$.

Form the graph $L_0$ on the $m$ letters with one edge joining
the two remaining visits of each binary row. Let $d_0$ count
its components, including isolated letters. They refine the $d$
classes. Give them the signs inherited from their containing
classes. Their assignments give a subspace of dimension $d_0$
of the original columns, supported off the initial tree.
The rows outside the active subgraph vanish on it. Since those
columns are independent and their images are circulations,
$$
                       d_0\le A+c.                               \tag{2}
$$

Retain $u$ on the unknown letters. At each active row retain $v$.
At each binary row replace its two remaining $v$-pairs by
joining the two remaining flags locally at each end.
The modified alternating circuits stay in one class.
Let $h$ count those meeting an active row. At a $B$ packet
the two active ends are joined by three routes, one direct
and two through binary ends. The active supports there agree.
At either $C$ type the unknown flags give one circuit entirely
within the packet, around a square or a triangle. Thus there
are $h+C_{22}+C_{31}$ modified circuits in total.
Every active component sees at least three distinct circuits
since each active row has three different classes. In particular
$$
                            3c\le h.                             \tag{3}
$$

Project the modified circuits to binary circulations on $L_0$
by recording local joins, as in the
[incidence calculation](incidence-rank-after-flag-disagreements.md#alternating-walks-and-two-graphs).
A collection sums to zero precisely when it uses both local
joins at each binary row or neither. It then consists of whole
original letters, closed under the binary identifications, and
conversely. There are $d_0$ independent dependencies. This
count uses binary parity irrespective of the field of the rank
hypothesis. The table gives $B+2C_{22}+3C_{31}/2$ edges of $L_0$,
so
$$
  h+C_{22}+C_{31}\le d_0+\beta(L_0)
    =2d_0+B+2C_{22}+3C_{31}/2-m .                              \tag{4}
$$

The $j$ rows used for binary identifications are independent on
the original $n$ columns. Each was nonzero on the then-current
assignment subspace, on which all earlier such rows vanished.
Those still binary form a forest on the $m$ original remaining
letters. Each joined two previously distinct classes, and
earlier edges of this subset stay identified. Their number
is at most $m-d_0$. The others are fully disclosed. Project
$Q$ by identifying all packets of types other than $D$ to
one vertex and retaining only fully disclosed rows. For $d>0$
there is at least one such non-$D$ packet. The result is
connected, with $D+1$ vertices and $2D+C_{31}/2$ edges.
Every original column projects to a circulation there, since
every omitted row has both ends at the identified vertex.
Independence therefore gives
$$
             j\le m-d_0 + D+C_{31}/2 .
$$
Combining with (4), the packet count and (2) yields
$$
           h\le d_0+N-A-j\le N+c-j.                            \tag{5}
$$

## Counting circuits from below using independent packet relations

Give the $T$ distinct supports three abstract slots each, labelled
by their three classes. At every $A$ packet the four incident
supports are distinct. The packet supplies a linear dependency
of the four representative rows, with coefficients in $\{1,-1\}$,
by conservation at the packet. Each of its six classes occurs
twice with cancelling contributions. Take a basis of these
dependencies from the packets, say $z$ of them. Then
$z\le T-d$.

For each selected packet identify the two slots for each of
its six classes. This costs at most six identifications per
packet. **Every other packet of type $A$ already has each of
its six slot pairs identified.** To see this, put an independent
scalar on each resulting slot class. For each support form its
signed sum using the signs of the representative row. By the
six cancellations these $T$ sums satisfy the selected
dependencies. Hence they satisfy every packet dependency.
In any one of them, a slot class can enter only at the two
occurrences of the same letter. If the two were still separate,
setting just one slot class to one would violate the dependency.
This proves the assertion over every field.

Following a modified circuit from active row to active row now
keeps the same abstract slot class. Through $A$ this was just
proved. Through $B$ it follows from equal supports and conservation
of the letter class on each route. Each abstract slot occurs
somewhere on such a circuit. Thus
$$
                  h\ge 3T-6z\ge 6d-3T.                         \tag{6}
$$
In particular this counts repetitions even when equalities of
different row coordinates are dependent on the circulation
space. From (3), (5) and (6),
$$
               N-j\ge h-c\ge \tfrac23 h\ge 4d-2T.               \tag{7}
$$

## Maximum degree four

Write $K=n-d-j$. The degree is the number of distinct supports
using a class. We claim
$$
              \text{maximum degree at most four}\implies
                         4d\le9K .                              \tag{8}
$$
Separate the $c$ active components into $q$ containing an $A$
packet and $p$ containing only $B$ packets. A pure $B$ component
has a single support, with three distinct classes. Its routes
give exactly three modified circuits. Put $h_A=h-3p$.

Let $S$ count supports in the first $q$ components together and
put $Y=T-S$. Then $p\ge Y$ and $h_A\ge6q$ by the six classes of
one $A$ packet. The slot proof on these $S$ supports gives
$h_A\ge 3S-6(T-d)$. Also $h_A\ge 3S/4$ since at most four
distinct supports can be seen on a circuit. Taking the convex
combination with weights $11/15,4/15$ respectively gives
$$
\begin{aligned}
   N-j&\ge h-c\ge 2Y+\tfrac56 h_A\\
      &\ge 2T-\tfrac{11}3(T-d)
       =\tfrac{11d-5T}3\ge\tfrac{13}9d ,
\end{aligned}
$$
where $3T\le4d$. This proves (8).

## Maximum degree five

We prove
$$
                \text{maximum degree at most five}\implies
                              d\le 6K.                          \tag{9}
$$
The case $d=0$ is immediate. We use two graphs on signed poles.
In the first, keep separate the different modified circuits.
In the second, identify all copies of a given class with their
signs respected.

Suppress the paths through $B$ between $A$ packets in the
active graph. Its $q$ components containing $A$ now have
$2A$ edges in total. Keep one row as a representative of
each of the $p$ pure components. Along each suppressed path
the three modified circuits keep their classes, and the turns
agree by the two-walk rule. Thus each remaining edge or pure
representative gives three well-defined turns on the poles
of its three circuits.

Make the first graph $G$ with $2h$ vertices, two poles per
modified circuit meeting the active rows, signed according to
its class. Use a separate set of three turns per edge or pure
representative as above, for $6A+3p$ edges. Write $Z$ for the
number of components of $G$. Adding edges joining opposite
poles gives exactly $c$ components. Indeed the three turns
with their crossings connect all slots of each row. Any two
rows at a packet of type $A$ share a circuit and no circuit
leaves its active component.

Differences of potentials on the $Z$ components across the
$h$ pole pairs therefore give a space of dimension $Z-c$.
They telescope on the rows. The signed row matrix with the
$h$ circuits as letters has rank at least $d_0$. To see this,
use the assignments on the $d_0$ components of $L_0$ from
(2). Each modified circuit lies within one such component.
Through a $B$ packet the support agrees even on those
components, since each transmission is direct or uses a
genuine binary edge. The signs can be read from the $d$
classes throughout. Thus the assignments lift to circuit
variables, preserving all row evaluations up to orientation
and repetitions. This proves
$$
                           Z-c\le h-d_0.                        \tag{10}
$$

We also have $A+c\le n-j$. Indeed the $j$ independent
coordinates used for binary joins vanish on the whole
cycle space of the active graph, a subspace of dimension
$A+c$ inside the $n$-dimensional circulation space of $Q$.
Here we use the surjectivity of the original signed matrix
onto that space.

Each $A$ packet gives four directed corner triangles in $G$.
To check orientations, read the four cyclic words from the
four $a$-cycles in that packet. The two occurrences of a slot
class have opposite signs in those words. At either pole of
that slot one turn enters and one leaves, giving the directed
triangles. This is also the packet relation on row supports,
with each support replaced by the sum of its three oriented
turns. Choosing the inverse orientation of a row reverses the
sign of its letter vector and of all three turns together.

On the edge coordinates of $G$ the corner triangles have rank
at least $4A-Z+3p$. Each turn outside the pure components is
in two triangles, one at each packet end. In any dependency,
the coefficients of the two triangles are therefore determined
by each other. At a pole all incident triangles are linked by
these comparisons. Indeed the successive slots around its
modified circuit, after suppressing $B$, form a single cyclic
list, and each step between successive slots uses a corner at
that pole. It follows that one coefficient per connected
component suffices. The $3p$ components from the pure
representatives are isolated edges without triangles.

Now give the second graph $G'$ its $2d$ class poles and
one set of three turns per distinct support. It has $3T$
edges. It is the image of $G$ by identifying vertices and
then identifying turns. The latter projection on oriented
edge coordinates has kernel of dimension $6A+3p-3T$.
The rank $R$ of the projected corner triangles thus satisfies
$$
                         R\ge 3T-2A-Z .                          \tag{11}
$$

For the opposite inequality use the same $z\le T-d$ independent
packet relations as in the slot count. We show their $4z$
corner triangles span **all** projected corner triangles.
Every discarded relation is a linear combination of the
selected relations. Replacing each support by the sum of
its three oriented turns gives a dependency of the four
discarded corners with selected corners, all four discarded
coefficients nonzero.

Take any one of these discarded corners. There is a minimally
dependent subfamily containing it, by expressing it on a
minimal subset of the others. In the union of the triangles
of this subfamily let $V,E,F$ count vertices, edges and
triangles, allowing repeated triangles. The union is connected.
Each edge occurs at least twice and the rank of the triangles
is $F-1$. Since they are circulations, we obtain
$$
          2E\le3F,\qquad F-1\le E-V+1,\qquad E\ge 3V-6 .
$$
Maximum degree five in $G'$ gives $2E\le5V$. Hence $V\le12$.
No two corners of the discarded packet can occur in this
subfamily. They contain opposite poles of their common slot,
which would now be connected by a path of length at most
eleven. This proves the spanning claim over the original field,
so $R\le 4(T-d)$.

Combining with (11), (10), (5) and $A+c\le n-j$ gives
$$
\begin{aligned}
      2d-T &\le 2A-2d+Z\\
            &\le 2A-2d+c+h-d_0\\
            &\le (A+c-d)+(N-d-j)\le 2K .
\end{aligned}
$$
Since $3T\le5d$, this proves (9).

## The count

At a threshold $b$ exhaust the two-walk reduction, first
disclosing classes of weight above $L$ and using actual
binary joins whenever available. If some class then occurs
in at least $b$ distinct supports, pay one explicit mate for
it. Use $b$ newly binary rows to join the $2b$ other classes
in disjoint pairs, then repeat. These joins can be made before
testing weights again, since each uses just its binary turns.
Stop when there are no classes left or the maximum degree
is below $b$.

Run first with $b=6$ and then $b=5$. Let $k,l$ count the paid
steps in the two phases, $d$ the final dimension, and $f$ the
total number of remaining dimension losses besides the paid
steps and the $j$ binary joins. Then
$$
        n\ge7k+6l+f+d,\qquad
        6l+d\le6(k+f),\qquad 4d\le 9(k+l+f).
$$
The second inequality uses (9) at the intermediate stopping
time, when the dimension is still at least $6l+d$ and $K$
is at most $k+f$. The third uses (8). Multiplying the second
and third by $29/3,13/3$ respectively gives
$19l+27d\le97(k+f)$. Thus
$$
                 715(k+l+d/5)+19f\le116n .                      \tag{12}
$$

Use the [two-walk code and its stopping rule](identifying-signed-classes-by-two-walks-in-the-flag-mother.md#stopping-at-a-prescribed-state).
The logarithm in bits of the count is at most
$$
       (k+l+d/5)\log_2(2n)+O\big(n+(n/L)\log(2n)+L f\big).
$$
For $L=\varepsilon\log_2(2n)$ with sufficiently small fixed
$\varepsilon>0$, the slack in (12) absorbs the $L f$ term.
Taking $n=N+1$ gives (1).

[Flag and slot checks](verify_packet_slots.py) include coarsenings
with a nonzero space of potentials, using the actual projected
rank in (6). The [signed corner checks](verify_packet_corner_circuits.py)
test the minimal dependencies over five fields, including an
instance attaining twelve vertices.
