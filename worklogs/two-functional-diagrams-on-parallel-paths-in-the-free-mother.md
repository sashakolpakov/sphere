# Two functional diagrams on parallel paths in the free mother

In the [simple incidence test](edge-partitions-of-a-simple-schreier-incidence-graph.md)
take two distinguished vertices, a direct edge $o$ between them, and
$n\ge1$ internally disjoint paths of length three between them.
Write the edges of path $i$ as $a_i,c_i,b_i$ in order from the first
distinguished vertex to the second. Use the orders $o,1,\ldots,n$
at both vertices and the forced orders at all bivalent vertices.
Compose permutations rightmost first.

Give $o$ colour 0, and give $a_i,b_i,c_i$ respectively the colours
$i,t i,f i$, where $t$ is **any** permutation of $[n]$ and
$f:[n]\to\{0,\ldots,n\}$ is any function. These are $n+1$ parts as
required. The following test on $(t,f)$ is exact for this family,
including witnesses with arbitrary repetitions. In particular one can
use a zero target even though occurrences of the direct edge need
not be consecutive.

## The test

Pin $z_0=1$. Require that in every group the only solution of
$$
                     z_{f i}=z_i z_{t i}\qquad(i\in[n])             \tag{1}
$$
is trivial. For the second test put
$$
              D=f t^{-1},\qquad E=t^{-1} f t,
              \qquad D t^2=t E,                                    \tag{2}
$$
extending $t$ to fix 0. Draw two lists of blocks, both in cyclic
order $1,\ldots,n$. Each list contains one outgoing mark and one
incoming end per arrow of its function. The mark for source $i$
belongs to block $i$ and the end to the block of the target. A zero
target places the end in a gap between blocks instead. In each list
join every mark to its own end. Require the joins to be noncrossing
within each list, using these simultaneous rules.

* In the first list use $D$. At $j$ choose any linear order
  $U_j,*,V_j$ of its incoming ends and its outgoing mark $*$.
  Distribute all zero-target ends in any order among the $n$ gaps.
* In the second list use $E$. At $i$ take the block
  $t^{-2}V_{t i},*,t^{-2}U_{t i}$ where functions on end lists
  act on the source names entrywise. In each gap use exactly the
  first gap list there, with source names changed by $t^{-2}$.

Thus each nonzero block is cut at its mark and the two sides
interchanged **without reversal**. Equation (2) ensures that every
end goes to the right block.

Count only distinct $(t,f)$ which pass. Each can use a witness for
the $F_3$ six returns on at most $4n$ sites. Consequently unbounded
normalized logarithm of this count suffices for the superexponential
lower bound. The tests alone make no assertion that this growth occurs.

## The permutations and the group

For each nonempty gap make one copy of $o$, and also keep one in the
gap before 1 even when empty. Let there be $r$ copies. The $A$ hub
cycle lists the $a_i$ and these copies in the specified order. The
$B$ hub lists the $b_i$ and the same copies in the same order.
The remaining cycles of $A$ are $(c_i\,b_i)$, and of $B$ are
$(c_i\,a_i)$. Both have $n+1$ cycles. Even with arbitrary orders
$\alpha,\beta$ at the two hubs on path indices and direct copies,
the difference $A^{-1}B$ first returns to $b_i$ and the direct
copies as $\alpha^{-1}\beta$ and every difference cycle meets
that set. Indeed the route through an intermediate path $j$
from the $B$ successor goes through $c_j$ and then takes the $A$
predecessor of $a_j$, replacing any resulting $a_h$ by $b_h$.
Thus the pair test on $3n+r$ sites holds exactly for $\alpha=\beta$.
Transitivity follows from the paths.

Write $[U]$ for replacement of each incoming name $h$ by $c_{t^{-1}h}$.
Take the following cycles of $C^{-1}$, one per positive colour and
one per direct copy, where $G$ is the gap list at that copy.
$$
                (a_j,[U_j],b_{t^{-1}j},[V_j]),
                \qquad (o_{\rm copy},[G]).                        \tag{3}
$$
They partition all sites. The parts recovered by joining the copies
of $o$ are exactly the specified colours. The counts of $A,B,C$
sum to $3n+r+2$.

For the pair $A,C$, let $M$ exchange $b_i,c_i$ for each $i$.
Form a cyclic order $L$ by following the $A$ hub, replacing each
hub site by the rest of its $C^{-1}$ cycle read just after it.
The first return of $A^{-1}C$ off the hub is $M L^{-1}$. Indeed
one goes backwards through a list and then exchanges mates, passing
through hub predecessors when necessary and skipping empty lists.
Every cycle meets the off-hub sites, since some list is nonempty.
The pair is transitive since every $C$ cycle meets the hub.
Hence its test is $c(M L^{-1})=n+1$, precisely the noncrossing
condition on $M$ in $L$ by the permutation prefix criterion.
A mark $h$ is $b_{t^{-1}h}$, with mate $c_{t^{-1}h}$. This is
the first list above.

For $B,C$, start (3) instead at $b_i$. The mark at $i$ is
$a_{t i}$ with mate $c_{t i}$. Consequently an end $c_{t^{-1}h}$
gets new source $t^{-2}h$. The order after $b_i$ is $[V_{t i}]$,
$a_{t i}$, $[U_{t i}]$, giving exactly the second test. The same
return calculation applies with mates $a_i,c_i$. This proves both
directions when each direct copy has its own $C$ cycle and the
other edges occur once.

For clarity, the pinned triangle presentation on the simple
incidence graph has $x_0=y_0=1$ at the two hubs. The direct edge
forces $z_0=1$. The $a_i$ and $b_i$ rows force $y_i=z_i^{-1}$ and
$x_i=z_{t i}^{-1}$ at the internal vertices. The remaining row
$x_i y_i z_{f i}=1$ is (1), and these substitutions extend every
solution of (1) uniquely. This is the full nonabelian test.
The partition reads back $t,f$ since each positive colour is
named by its unique $a_i$. Thus the count follows from (2) of the
[simple incidence reduction](edge-partitions-of-a-simple-schreier-incidence-graph.md),
or directly by marking the representatives and one site image.
The witness (3) has $r\le n$.

## Why arbitrary repetitions do not enlarge the test

Suppose an arbitrary witness exists. Use the spanning forest
restriction of the [simple incidence reduction](edge-partitions-of-a-simple-schreier-incidence-graph.md#from-the-three-permutations-to-the-simple-graph).
Thus the incidence of the common packet rotation $J$ and $C$ is
a forest, keeping the specified first returns. A packet consists
of all copies of one edge. Its cyclic order is the same from both
ends, by the [parallel class argument](all-parallel-classes.md#orders-visible-from-either-side).

For any edge $e$ other than $o$, deleting its two endpoints from
the simple graph leaves a connected graph. In particular all edges
other than $e$ remain joined through vertices away from those two
endpoints, since each has at least one endpoint left. We claim all
copies of $e$ occur consecutively on each end and the last copy
is the same. To see this, let $J_e$ be the common cycle on its $s$
copies, fixing everything else. Replace $A,B$ by $J_e^{-1}A,J_e^{-1}B$.
Each gains $s-1$ cycles by cutting its order into $s$ lists, each
containing exactly one copy. The difference is unchanged, so the
permutation Euler inequality forces at least $s$ joint components.
All exterior sites still belong to a single component through
the unchanged vertices. That component contains at least one copy,
and there are at most $s$ components. Thus exactly one copy is in it.
All remaining copies are fixed by both new permutations.
This proves the claim.

Now do the separation on every non-direct packet, using the product
$J_*$ of those disjoint $J_e$. Left multiply **all three**
permutations by $J_*^{-1}$. The first two columns fix all copies
except the last in each such packet. First returns on the surviving
sites keep the original orders including every direct copy.
For the third column each non-direct packet merges its incident
$C$ cycles into one, since in a forest all the constituent joins
are across distinct components of the forest contracted so far.
Equivalently replace each merging star by a tree of transpositions.
The pairs with the third column stay transitive at equality, by
the [separation calculation](removing-every-parallel-class-in-the-free-mother.md#separating-the-sites).
The incidence of the new third cycles and the direct packet is
still a forest by contraction. In particular no new third cycle
contains two direct copies. Every third cycle has a surviving
site, since every merged non-direct packet has its last copy.
Discard all separated fixed sites by first returns. The pairs
with the third column remain transitive at equality by removing
leaves. The first two columns are connected at equality since
the discarded sites were isolated joint components and the
surviving paths and direct copies are connected.

We are now in the form of the preceding section with possibly
several direct copies per gap. The calculation with
$\alpha^{-1}\beta$ shows that the direct copies lie in the same
positions and order among paths on both sides. Since the only
remaining common packet of size possibly larger than one is the
direct packet, each positive colour has one third cycle and the
zero colour has one third cycle per direct copy. Thus reading these
cycles as (3) works. Within a gap simply concatenate their lists in
the common order. This changes neither list of matched ends and
gives the stated test.

## What remains unknown when the diagrams are given

Each list has only exponentially many possible descriptions before
registration. Give its cuts, marks and noncrossing matching. These
data already specify the entire function and the incoming orders.
A pass of (1) requires every $t$ cycle to meet $\operatorname{im} f$.
Otherwise assigning 1 on that cycle and 0 elsewhere gives a
nonzero additive binary solution.

With both lists given, it suffices to choose a bijection
$$
 \alpha:\operatorname{im} E\setminus\{0\}\longrightarrow
         \operatorname{im} D\setminus\{0\}
$$
matching the nonempty incoming lists and their cut lengths, with
the prescribed swap. In fact for an admissible registration
$\alpha=t$ on this domain. Matching the ends in order across these
blocks and using the identical gap positions gives $p=t^2$ on
**every** source, from the second list back to the first. Recover
$t$ on both $p$ orbits through $i$ and $\alpha i$ by
$$
             t(p^j i)=p^j\alpha i,\qquad
             t(p^j\alpha i)=p^{j+1}i.
$$
Every $t$ cycle meets the domain by the binary condition. Reject
any conflicts or uncovered points and check (1), (2) and the lists
with $f=Dt$. This is an exact registration rule for arbitrary
cycle lengths.

For $t^3=1$ and no zero targets there is another explicit description.
On two copies $X_i,Y_i$ of the index set put arrows
$$
              X_i\to Y_{E i},\qquad Y_i\to X_{D i}.
$$
At $X_i$ record the two incoming lists from the first diagram,
and at $Y_i$ those from the second. The involution exchanging
$X_{t i}$ and $Y_i$ commutes with the arrow map and carries the
two lists to the two lists in exchanged order, preserving order
inside each. Indeed $D=t E t$ and $t^{-2}=t$. Conversely such an
involution with its induced $t$ of cube one gives the required
registration. In particular its image on one vertex per weak
component propagates throughout the component. For the quotient
function $F=tE=f t$, the group equations are
$z_{F i}=z_{t i} z_{t^2 i}$. In the binary test one may take values
constant on each weak component of $F$ and require zero sum along
each triple, zero at each fixed site of $t$. This gives a solution,
so the number of these components is at most $c(t)$ on a pass.

[Checks](verify_functional_diagrams.py) compare first returns,
both noncrossing tests, the pinned rows, the separation and
registration formulas, including zero targets.
