# Binary gradients for an involutive conjugator with arbitrary local words

All permutations act rightmost first. Labels multiply in traversal order.
Write $c$ for cycle count and $o$ for joint orbit count. Involutions
may have fixed points. The basic estimate uses two copies of an
incidence system, with the two orders reversed.

## A four-coefficient test for the unrestricted flag mother

Use $m$ names. Fix $P,S,V$ acting transitively together, with
$$
             cV+c(P^{-1}V)+c(PS^{-1})+cS=2m+2.              \tag{1}
$$
Take any $W$, put $U=S^{-1}W^2$, and require
$$
       P U V=W U,\qquad
       z_i z_{Wi} z_{Ui}=z_{Vi}z_{WVi}.                     \tag{2}
$$
The second test means that the indicated presentation on the $z_i$
is trivial. Equivalently, for $P,S,V$ bare and $W$ carrying group
labels, the first equality holds only for identity labels in every
group. Write $\beta$ for the binary nullity of the rows, allowing
$\beta>0$ for the estimates below.

Let $L_m$ count successful quadruples up to simultaneous naming,
and $l_m$ the largest named count at fixed $P,S,V$. Then
$$
 l_m\le m L_m,\qquad L_m\le48 S_{240m},\qquad
 S_N\le K^N\max_{360N\le m<420N} l_m .                       \tag{3}
$$
Indeed for $P=S$ the equation on labelled permutations cancels
to $W^2=P W V$, with (1) exactly the connected plane pair test.
Use the unrestricted comparison in
[the pure twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
A fixed transitive coefficient triple permits at most $m$
identifications of a simultaneous class, by the image of one site.
In fact the coefficient triples of (1) themselves have exponential
inventory up to naming. One proof is the ordered rotation calculation
below after contracting the indicated trees.

For the middle inequality, take eight positions per index $i$ with
row cycles
$$
 (z_i^0\ x_i^1\ y_i^1),\qquad
 (y_i^0\ x_i^2\ y_i^2),\qquad (z_i^3\ x_i^3).
$$
Call the row permutation $R$ and give the letter permutation $A$
the cycles
$$
 (x_i^3\ x_i^2\ x_{V^{-1}i}^1),\qquad
 (y_i^0\ y_{W^{-1}i}^2\ y_{U^{-1}i}^1),\qquad (z_i^0\ z_i^3).
$$
The letters $X_i,Y_i,Z_i$ give
$$
 Z_i X_{Vi} Y_{Ui}=1,\qquad Y_i X_i Y_{Wi}=1,\qquad Z_i X_i=1.
$$
Use $Y_i=z_i^{-1}$ and eliminate $X_i=z_i z_{Wi}, Z_i=X_i^{-1}$.
This gives (2) in arbitrary groups.

For the cycle check use the directed turn from each letter to the
next, as an edge between its outgoing pole and the next letter's
incoming pole. Rotate outgoing incidences by $A$ and incoming
incidences by the reverse letter order. Alternating a turn edge
and a rotation gives $c(R^{-1} A R A^{-1})$ circuits, by reading
every other end and conjugating or inverting the permutation.
Suppress both bivalent poles of $Z_i$ by joining their incident
ends. Call the incoming pole of $X_i$ the vertex $A_i$, and
its outgoing pole $C_{Ui}$. Call the outgoing pole of $Y_i$
the vertex $L_i$, and its incoming pole $D_{Wi}$. The remaining edges are
$$
 A_i A_{Vi},\quad L_i A_i,\quad L_i C_i,\quad L_i D_i,\quad
 C_i D_{Pi},\quad C_i D_{Si}.
$$
For the last two types use $P U V=W U$ and $S U=W^2$ respectively.
In local order the four vertices have lists
$$
 \begin{array}{c|c}
 A_i & V^+, V^-, L\\
 L_i & A,D,C\\
 C_i & L,S^+,P^+\\
 D_i & L,P^-,S^-.
 \end{array}
$$
Splicing along the three local tree edges leaves
$(V^+,V^-,P^-,S^-,S^+,P^+)$ at each index. The $V^-$ and $S^+$
circuits count $cV,cS$. The alternating $V^+,P^-$ and $S^-,P^+$
circuits count $c(P^{-1} V),c(P S^{-1})$. Suppression and splicing
only shorten the circuits. This graph is connected since
$V,P,S$ act transitively. It determines the coefficient triple up
to naming once the six roles are given. Its rotation has $m$ vertices,
$3m$ edges and $2m+2$ circuits, so its exponential inventory also
follows from the elementary rotation code below.

In particular $A,R$ are transitive together and
$c(R^{-1} A R A^{-1})=8m+2-2(3m)$. Apply
[the positive commutator comparison](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md).
No additional marks are needed. In every two-site row $x_i^3$ is
its unique member in a three-site letter. This names $i$,
$x_i^2=A x_i^3$ gives the second row, and
$z_i^0=A R x_i^3$ gives the first. The letter orders now give
$V,U,W$ and hence $P,S$.

## A counting lemma

Here is a general form to separate the rank calculation from (2).
On $m$ sites take a permutation $S$ and a list of bare coefficients
$\mathcal C$ with $\langle S,\mathcal C\rangle$ transitive.
Write $p=o(\mathcal C)$ and
$$
                    e=m+1-cS-p\ge0.
$$
The last inequality is connected incidence, with one edge per site.
An unknown permutation $B$ together with $\mathcal C$ partitions the
sites into $a=o(B,\mathcal C)$ pieces. On each piece take involutions
$M,N$ given by words in the local $B,\mathcal C$ such that
$$
                         S M S^{-1}=N.                        \tag{4}
$$
Only the following gradient test will be used. If $f$ is constant on
$\mathcal C$ orbits and $f(Si)-f(i)$ is constant on $M$ cycles,
then the labels $f(Bi)-f(i)$ belong to a binary space of dimension
at most $\beta$. For example this holds for the kernel of (4) on
labelled $B$ with $S,\mathcal C$ bare. Indeed all words in
$B,\mathcal C$ then have labels given by the same endpoint
differences, and (4) holds exactly when the stated $S$ differences are
constant on $M$ cycles. All dimension arguments use $\mathbb F_2$.

Suppose the pieces with their internal $B,\mathcal C,M,N$ data have
exponential inventory up to naming. Then the total number of systems
up to simultaneous naming is at most
$$
                    C_0^m m^{2(e+\beta)}.                      \tag{5}
$$
One can use a bound $C_0^m m^j$ on the ordered list of internal
pieces instead, adding $j$ to the exponent in (5). In particular
when $B$ and the sole coefficient $C$ are involutions, the pieces
are alternating paths and even cycles with possible singleton
components. Each local dihedral group has size at most twice the
number of sites in its orbit, so even allowing **arbitrary**
local word choices for $M,N$ as permutations costs only exponentially
many choices. The count is of the permutations, excluding redundant
descriptions of words giving the same permutations.

### The two losses share one rank budget

Let $b=o(S,M)$ and $t=o(M,N)$. The partition into $t$ orbits refines
both preceding partitions into $a$ and $b$ pieces. Make a bipartite
incidence graph on the pieces with an edge per $t$-orbit. It is
connected by transitivity of $S,\mathcal C$. Hence
$$
                        h=t-a-b+1\ge0.
$$
Let $K$ be the space of arrays constant on $M$ cycles and having sum
zero on each $S$ cycle. Write $k=\dim K$. The $S$ differences of
functions constant on $M,N$ orbits lie in $K$ by (4), with kernel
the $S,M$-constant functions. This gives $t-b\le k$.
The $S$ differences of functions constant on $\mathcal C$ have
dimension $p-1$, of codimension $e$ in the whole space of $S$-sum-zero
arrays. Their intersection with $K$ has dimension at most
$a-1+\beta$ by the gradient test, since zero $B$ differences leave
only the $a$-constant functions. Thus
$$
            t-b\le k\le a-1+\beta+e.                          \tag{6}
$$

For each $S,M$ piece make two copies of its names. Take rotation
$R=(S,S^{-1})$ and pair each $+i$ to $-Mi$ by $E$.
Write $d=o(R,E)$ on the whole set of copies and define the
nonnegative integer $g$ by
$$
              2d-2g=cR+cE+c(RE)-2m.
$$
Nonnegativity and integrality also follow from the rotation code
below. If $f_0$ is the number of fixed points of $M$, then
$$
              c(RE)=c(NM)=2t-f_0.
$$
Indeed $(RE)^2$ on plus names is $S M S^{-1} M$, and each alternating
path of $M,N$ contributes one product cycle, each alternating circuit
two. There are $f_0$ paths counting isolated sites since $M,N$ are
conjugate. Let $b_0$ count the $S,M$ components without fixed points
of $M$. Each component gives at most two copy orbits, and a fixed
point joins the two copies, so $d\le b+b_0$. On the other hand
$$
       k=cM-cS+b_0
$$
by the binary incidence matrix of $S$ cycles and $M$ cycles.
Its left kernel consists of one constant per component, zero at
every component with a singleton column. Using $2cM=m+f_0$ gives
$$
       g=d-cS+cM-t\le k+b-t,\qquad
                   h+g\le e+\beta.                            \tag{7}
$$
For $e=\beta=0$ the incidence graph is a tree and every doubled
rotation attains cycle equality. No restriction on the number of
fixed points was used.

### The code

On any connected rotation and pairing, write $v,l,f$ for the numbers
of rotation cycles, pairs and product cycles. Choose a rooted ordered
spanning tree. Splicing rotations at its $v-1$ pairs gives one
rotation on the remaining ends with the same number $f$ of product
cycles, counting an empty list as one circuit. Indeed each splice
deletes the two paired ends from the product circuits by bypassing
them. The resulting single cycle multiplied by $l-v+1$ disjoint
transpositions has $1+(l-v+1)-2g_0$ cycles for a nonnegative
integer $g_0$, since each step splits or joins.
The old tree and the positions of remaining ends among its corners
cost $O(l+1)$ bits.

On the contracted system replace its rotation $r$ by $rE$, keeping
the pairing. This gives a connected system with $f$ vertices,
$l-v+1$ edges and one circuit. A rooted spanning tree with
the $4g_0$ remaining ends placed among its corners costs $O(l+1)$
bits, and pairing these ends costs at most $(4g_0-1)!!$ choices.
For a one-vertex tree take one corner. Invert the rotation change,
choose a starting end for the single contracted rotation, and
restore the first tree by its corner counts. The empty case has
no second pairing to record. This proves the bound
$C^m m^{2g}$ for all the doubled pieces together, including ordered
size compositions. To recover $S,M$, mark the two signs and the
exchange of the copies. The exchange conjugates $R$ to $R^{-1}$
and preserves $E$, so one image per component determines it.
Group the one or two components of each doubled piece together
before encoding. The product of the component-size costs is
exponential by summability of their sizes.

Finally choose a spanning tree on the $a,b$ pieces and mark its
unused ports on both sides. Order the pieces by a rooted tree
traversal, specifying the parent port at each nonroot and using
the remaining tree ports in the intrinsic order of the local record.
This costs exponentially many choices, including the tree and all
parent-port marks. There are $h!$ pairings of unused ports. On
each port the systems on the two sides carry $M,N$ and are
transitive under these permutations. The image of one local site
determines every identification there. The product of these costs
is at most exponential since port sizes sum to $m$. This proves (5)
by (7).

## Application and scope

In (2) put
$$
 C=S^{-1}P,\qquad B=P^{-1}W,\qquad
 M=C B V B^{-1} C^{-1},\qquad N=B^{-1} C^{-1} B C B.
$$
Then $U=C B P B$, and $B=U V U^{-1}$ is exactly (4), also on
arbitrary labelled lifts with $P,S,V$ bare. This follows by
conjugating $B$ by $(CB)^{-1}$ on the left and $CB$ on the right.
In particular $B$ is conjugate to $V$ and the binary lift
dimension is precisely the nullity $\beta$ in (2).

**Mixed involution case.** Suppose $C,V$ are submatchings of a
single involution $J$ with union $J$. Each edge can independently
belong to $C$ alone, $V$ alone, or both. Then $B$ is involutive
and the internal pieces for $\mathcal C=(C,V)$ are the dihedral
pieces of $B,J$ with these extra edge colours. Hence (5) applies with
$$
                  e=m+1-cS-cJ.
$$
In particular if $S,J$ have a tree for cycle incidence, the number
of passes is exponential even with varying coefficients and every
choice of the edge colours. In this situation (1) is automatic.
Indeed $|S|+|J|=m-1$ for $|p|=m-cp$. Every subset of the $J$
edges merges $S$ cycles successively. Apply this to $VC^{-1}$ to
get $|P^{-1}V|=|S|+|VC^{-1}|$ and use
$|V|+|C|+|VC^{-1}|=2|J|$.

For the all-shared choice $V=C=J$, (1) itself forces $e=0$.
Write $D=B C$. Here $M=D^{-2}C$, $N=D^3 C$, so $NM=D^5$.
The possible joining of five cycles by this fifth root is paid
for by the incidence tree. For the other extreme $C=1$, (2)
reduces to the ordinary square. Its near-tree count already follows
by recording the pair $(W V W^{-1},W V^{-1})$ with the same
incidence excess. The estimate above additionally allows independent
local choices interpolating between those cases. Compare also the
[full-cycle barbell bound](an-exponential-bound-for-involutive-full-cycle-barbell-readings.md)
for third powers and [its defect estimate](an-exponential-bound-near-involutive-full-cycle-barbell-readings.md).
The gradient proof uses general involutive words on each internal
piece, with no prescribed power, and includes positive binary nullity.

For explicit checks in the fifth-power sector let $m$ be odd,
$C(i)=-i$, $B(i)=1-i$, $S(i)=1/2-i$ modulo $m$. Then $D$ adds one
and $S$ conjugates $M$ to $N$. Both $S,C$ and $B,C$ form paths.
If $5\nmid m$, the pair $S,M$ is also a path since $SM$ translates
by $5/2$. The full group passes. Indeed the lifted $B$ is conjugate
to bare $C$, so its paired labels are inverse and its fixed label is
one. Along the $B,C$ path these labels are differences
$f_i^{-1}f_{Bi}$ with $f$ constant on $C$. The equation (4) now says
$f_{Si} f_i^{-1}$ is constant on $M$ pairs. Its two values on
each $S$ pair are inverse, and it is one at the $S$-fixed point.
The $S,M$ path forces all these values to one. Then $f$ is constant
by the $S,C$ path. If $5\mid m$, the $S,M$ graph has one path and
two even circuits, so the same calculation gives binary nullity two.
For this last assertion any such binary assignment integrates along
the $S,C$ path, and only constant $f$ give zero $B$ labels.

**A quantitative neighbourhood.** Even without involutions, set
$$
 e=m+1-cS-o(C,V),\quad
 \ell=|C^{-1}V|,\quad
 r=\sum_{O\text{ cycle of }V}\lfloor(|O|-1)/2\rfloor .
$$
The count at these parameters is at most
$$
               C_1^m m^{2e+\ell+4r+2\beta}.                 \tag{8}
$$
First, $e\le\ell$ under (1). Twice $e$ is
$cC+cV-2o(C,V)+c(P^{-1}V)-cS$. The first three terms
sum to at most $\ell$ by the permutation cycle inequality, and
the difference is at most $\ell$ by transposition distance.
On each $M$ cycle take disjoint consecutive pairs and leave at
most one singleton, giving $M_0$. Use $N_0=S M_0 S^{-1}$.
Thus $M_0,N_0$ refine $M,N$ and the latter can be recovered on
the internal pieces as before. In the proof of (6), requiring
$M$-constancy instead of $M_0$-constancy imposes only $r$
additional equations, so (7) holds with $\beta+r$ using these
refined involutions. More explicitly $M_0,N_0$ are supplied
as local data. The gradient test for their cycles holds with
dimension allowance $\beta+r$ by extending the map of $B$
differences from the subspace of codimension at most $r$ on
which $M$-constancy holds.

It remains to record the internal pieces. Refine $B,V$ to
matchings by the same consecutive-pair rule. Each costs $r$
transpositions to restore since each original cycle is merged
from its new parts with that many transpositions summed over
all cycles. Encode the alternating components as ordered lists
within each internal piece, and apply two permutations of length
$r$ to restore $B,V$. One permutation of length $\ell$ then
recovers $C$ from $V$. There are at most $2^m m^j$ permutations
of length $j$ on a named list of $m$ sites, by inserting successive
sites either as singletons or after an earlier site. The matching
refinements of $M,N$ cost at most exponentially many choices
because the pairs are adjacent. This gives the extra exponent
$2r+\ell$ and proves (8).

For the unrestricted problem (8) can still have linear exponent.
Even the ordinary matching branch $P=S$, $V$ involutive permits
linear $e=c(P^{-1}V)-1$. For general $C,V$ the internal pieces
need no longer be dihedral. The present argument does not bound
their cost exponentially at linear distance from such pieces.

[Targeted verifier](verify_dihedral_conjugator.py). From the
repository root run
`PYTHONPATH=worklogs python3 -B worklogs/verify_dihedral_conjugator.py`.
