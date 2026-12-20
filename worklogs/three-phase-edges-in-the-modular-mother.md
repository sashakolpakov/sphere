# Three phases on reduced edges of the modular Schreier graph

Write $M=C_2*C_3=\langle b,z\rangle$ and $w=bzbzbz^{-1}$ with
rightmost action first. As in the [one-word test](one-return-in-the-modular-mother.md),
$U_r$ counts conjugacy classes of torsion-free $H\le M$ of index
$6r$ with
$$
 W(H)=H/\langle\!\langle H\cap g\langle w\rangle g^{-1}
                              :g\in M\rangle\!\rangle_H=1.
$$
We give a list of edge permutations that can be used independently
in constructing subgroups and bounds in terms of two cycle ranks.
The circuit rank arguments only need $W(H)_{\rm ab}\otimes\mathbb F_2=0$.

## Permutations on six terminals

Contract the $z$ triples of the Schreier action. Each vertex has
three ports in cyclic order, one per coset. The $b$ pairs are edges,
including possible loops. At an arrival of phase $t$ modulo three
turn to the preceding port for $t=0$ and the next port otherwise,
retaining $t$. A bare edge takes an outgoing phase $t$ at either end
to the incoming phase $t+1$ at the other. Thus three turns and steps
from phase zero apply $w$. Every circuit meets phase zero and gives
one first return. Choose a spanning tree and give each remaining
edge one letter, inverted in the other direction. The circuit words
present $W(H)$ by contracting the $z$ cycles and tree in the
Schreier presentation.

Allow an edge to carry a bijection from the six departures at its
two ends to the six arrivals. Only passages to the opposite end
read the edge letter. There are equally many such passages in each
direction, say $k$. Put the terminals at either end in cyclic order
$$
       {\rm in}_1,{\rm out}_0,{\rm in}_2,{\rm out}_2,
                          {\rm in}_0,{\rm out}_1 .
$$
Use exactly the following tables.

* Returns at the same end can be deleted in adjacent pairs in
  this cyclic order until only through terminals remain.
* The through pairs reverse the two remaining cyclic orders.

On one end there are $5,15,6,1$ choices of local pairs for
$k=0,1,2,3$. These are respectively noncrossing matchings on six
positions, such matchings with one of three pairs opened, one
adjacent pair, and no pairs. The survivors alternate. There are
$k$ reversing correspondences respecting directions for $k>0$.
Consequently the four counts of edge tables are
$$
                    25,\quad 225,\quad 72,\quad 3 .
$$
Let $A_r$ count connected cyclically ordered trivalent multigraphs
on $2r$ vertices with these tables and trivial circuit presentation,
up to isomorphism preserving port orders and tables. Write $h_i$
for the cycle rank of the subgraph on edges with $k\ge i$. For $r\ge1$,
$$
 \begin{aligned}
 S_N&\le U_{96N}\le A_{96N},\\
 A_r&\le C^r\sum_{r\le s\le82r}U_s
                 \le C_1^r\max_{r\le s\le82r} S_{720s},\\
 A_r(h_2,h_3)&\le C_2^r
                   \left\lfloor 44(h_2+h_3)/113\right\rfloor! .
 \end{aligned}                                                     \tag{1}
$$
Thus a search for unbounded log count per unit rank can use the
whole list. It needs $h_2\log(r+1)/r$ unbounded. In the bare
model both ranks already equal $r+1$.

## Realization and recovery

Use the auxiliary action in the [substitution proof](one-return-in-the-modular-mother.md)
that allows $z$ transpositions and $b$ fixed points, imposing first
returns of both letters as well as $w$ in the free mother. A
transposition is a vertex of degree two with forced turn, and a
fixed point is a return with increment one. Charge one for either.
Ignore fixed points in forming the ordinary graph. Prune branches,
then suppress bivalent vertices. Conversely expand each edge to a
path with branches. In a spanning tree include every branch and
every path segment except one per original edge outside the tree.
An excursion exiting the same end has zero net passage across
that segment, and a through excursion has one signed passage.
Internal circuits give empty words after free reduction. Hence
the six-terminal rule preserves the group, even on loop edges.

Here is a finite closure calculation for the realizable tables.
Let $s(t)=t+1$. A branch returning to its input starts with $s$
at cost one. For an existing branch $a$ include $sas$ at cost
one more. For two branches $a,b$ put them at the other two ports
of a triple, take the induced map $V(a,b)$ at the remaining port,
and include $sV(a,b)s$ at the sum of their costs. Induction on
a rooted tree proves completeness. The closure consists of
$s,1,s^2,(0\,1),(0\,2)$ at costs $1,2,3,4,4$.

Start paths with one bare edge at cost zero. Extend by a bivalent
vertex and bare edge, or by a triple with one of the above branches
on either side and then a bare edge. Compose by tracing to the next
external terminal. Iterating these updates, keeping the least cost
at each table, gives the following certificate.

| $k$ | distinct tables | maximum least cost |
|---|---:|---:|
| 0 | 25 | 9 |
| 1 | 225 | 8 |
| 2 | 72 | 6 |
| 3 | 3 | 2 |

The [finite verification](verify_modular_edge_phases.py) checks closure,
adjacent deletion and reversal for every output. The independent
counts above give equality of the two lists. These operations exhaust
all paths by induction on the number of interior vertices.

In such an expansion let $l$ count fixed points and $t$ count
transpositions. The degree sum gives $2r+l$ triples, so there are
$6r+3l+2t$ names. Replacing fixed points and transpositions adds
$15l+16t$ names by the cited substitutions. The new torsion-free
index is $6s$ where
$$
        s=r+3(l+t)\le r+3\cdot9\cdot3r=82r .
$$
A finite colour on each name records its role in a substitution.
The internal pairs and triples of each copy are connected and the
boundary ports specified by the roles, so these marks undo both
rounds. Pruning and suppression then recover the original tables by
tracing. This costs at most $C^r$ possibilities on an unmarked
action. The [48-block bound](forty-eight-regular-blocks-in-the-modular-mother.md)
and $U_s\le2880 S_{720s}$ from the one-word test give the first
two lines of (1).

## Counting the remaining matching

If a $k=0$ edge is on a cycle, omit it from the spanning tree.
Its letter never appears, contradicting binary full rank. Choose a
maximal forest of $k=3$ edges, extend it in $k\ge2$, then complete
it to a spanning tree $T$. Among the $m=r+1$ pairs outside $T$
there are $h_3$ triples, $h_2-h_3$ doubles and $m-h_2$ singles.

Record $T$ with its port positions, its tables and the unpaired tips
outside $T$. At each tip record $k$, the local returns and the
order for identifying the through terminals with those of its
eventual partner. This takes $O(r)$ bits using a rooted ordered
tree, since there are only finitely many local choices. Suppress
all fixed routes between through terminals, ignoring closed circuits
without letters. We now have one site per tip with $2k$ positions.
Fixed links pair the positions. The missing data pair the sites
and thereby join corresponding positions. The matrix with one
row per site pair and one column per alternating circuit records
crossing parities and has full row rank by hypothesis.

First, suppose all double and triple pairs are supplied. On the
$2a$ single tips, follow from each arrival to the next departure
to get a known permutation $F$. For the missing involution $P$
the circuits with single letters are the cycles of $FP$.
Retaining just those rows preserves full row rank. In each joint
orbit the column sum vanishes, since each pair occurs twice.
Writing $o$ for the number of orbits and $c$ for cycle count gives
$$
   c(FP)\ge a+o,\qquad
   c(F)+a+c(FP)\le 2a+2o .
$$
Thus $c(F)=o$ with equality in the permutation Euler bound.
This is the noncrossing pairing criterion on each cycle of $F$.
The singles cost at most $4^a$ choices.

For the sharper bound split each site of degree $d=4,6$ into a
path of $d-2$ trivalent sites with the same external positions,
using the recorded order to make the same split at its partner.
Adjacent path sites are linked on both sides. In the expanded
matching each path position is matched to the corresponding
one at the other end. There is an extra two-crossing circuit per
adjacency. Any binary dependence on the rows is therefore constant
along each path, so would give a dependence before splitting.
The expanded matching determines the old one.

Take an invertible square minor using all rows. Reverse steps on
the single pairs are free, since they have degree at most two.
Adding two columns and dropping the originals never increases
any remaining row degree. The remaining square has at most
$2(h_2-h_3)+4h_3$ rows of degree at most three. Apply the
[$22/113$ seed bound](choosing-the-row-before-the-distant-deletion.md)
and the [linear decoder](linear-decoder-for-cubic-parity-pruning.md)
to the entire history, including the initial discards and reverse
steps. This proves the last line of (1).

## Two rotation equalities for the same matching

There is more structure than the row bound uses. Call a pair
of permutations $a,b$ on $d$ names plane if
$c(a)+c(b)+c(ab)=d+2o(a,b)$, where $o$ counts joint orbits.

Use the known links on the tips above, before the missing site pairs
are supplied. Keep $d=\sum_{\rm tips} k$ outgoing positions and
identify every incoming position with the next outgoing one in
the cyclic order at its tip. Let $\delta$ cycle the outgoing positions
at each tip. Let $\pi$ take the name of an arrival to the departure
at the other end of its fixed link, and put $\psi=\pi\delta$.

Then $(\pi,\delta)$ is plane. To see this, put the six terminals of
each port in their specified order. At a single triple the first
three positions of each port link in reverse order to the last
three at the next port. This gives a plane rotation on three
vertices with three links on each side. To join two pieces across
a tree edge, first connect and erase adjacent returns on each
specified port, then remove the two port rotations and splice
the remaining ends in opposite cyclic orders. These operations
preserve plane rotations, as the two pieces are separate before
the splice. Delete any closed strings. The same adjacent erasures
remove local returns at the remaining tips. In the resulting
rotation every link joins an arrival to a departure. Following
a link and then one turn has cycles counted by $c(\pi)$ in
one direction and $c(\delta^{-1}\pi^{-1})=c(\psi)$ in the other.
Thus, for $o=o(\pi,\delta)$,
$$
                     c(\pi)+c(\psi)+2m=d+2o.                    \tag{2}
$$
Also, the tree with the tips as leaves partitions the tip set
across each cut with at most six links crossing the partition.
Each such link uses a distinct terminal passage at the cut.

Write $\alpha$ for the missing through bijection from departures
to arrival names. Reversal and alternation imply
$\alpha^2=1$ and $\alpha\delta\alpha=\delta^{-1}$. Both $\alpha$
and $\beta=\delta^{-1}\alpha$ are fixed-point-free involutions.
The permutation of returns to departures across the missing edges is
$$
                         \phi=\pi\alpha=\psi\beta .
$$
Its cycles supply the words, with one signed letter for each
departure, constant on a tip and inverted at its partner.

Under binary full rank, $\alpha$ preserves every $(\pi,\delta)$
orbit. Indeed give each orbit any binary value $v$. The assignment
$v(i)+v(\alpha i)$ is constant on each pair of tips and telescopes
along $\phi$ since $v(\alpha i)=v(\phi i)$. Thus it vanishes for
every choice of $v$.

Put $p=o(\pi,\alpha)$ and $q=o(\psi,\beta)$. Each of the $p$
orbits gives a column dependence by summing all its circuits,
since crossings come in pairs inside the orbit. This also holds
for the $q$ orbits. The intersection of the two spaces of
dependences consists of functions constant on the joint orbits
of all four permutations, of dimension $o$. Hence
$$
    c(\phi)\ge m+p+q-o .
$$
The inequalities
$$
 c(\pi)+c(\phi)\le d/2+2p,\qquad c(\psi)+c(\phi)\le d/2+2q
$$
sum, by (2), to the opposite bound. All three are equalities.
In particular both $(\pi,\alpha)$ and $(\psi,\beta)$ are plane,
and all binary dependencies on the circuit columns have been found.

## The original torsion-free action

When all tables are bare, $d=6m$, $o=1$ and
$$
       c(\pi)=c(\psi)=2m+1,\qquad p=q,\qquad c(\phi)=m-1+2p .
$$
These formulas for the known permutations hold even before the
rank test. At a single triple, use names $3i+j$ with $i=0,1,2$
the port and $j=0,1,2$ in departure order $0,2,1$. The two lists
of cycles are
$$
 (0\,5)(1\,4\,7)(2\,6)(3\,8),\qquad
 (0\,4)(1\,6)(2\,5\,8)(3\,7).
$$
In either list each port meets three distinct cycles and no cycle
has length one. When two trees are joined, for each list separately
the corresponding three cycles on each side splice in pairs.
Indeed the local passages are bijective in both directions and the
two choices of how to associate adjacent positions give respectively
$\alpha$ and $\beta$ on the joined ports. The splices delete one
position on each side. All lengths stay at least two, and distinct
cycles on one side stay distinct. Thus the invariants persist.
With $2r$ triples there are $4(2r)-3(2r-1)=2m+1$ cycles per list.
Equation (2) gives $o=1$, and the other assertions follow under
full rank from the preceding equalities.

The [verifier](verify_modular_edge_phases.py) also compares the
signed circuit words with the original word on cosets and tests
the identities on deterministic samples. Only the finite table
closure uses computation in the proof.
