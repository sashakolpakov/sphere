# Pairing the closed cycles in the one-mask mother

Use the [positive equations](two-rotations-on-the-active-letters-of-the-positive-square.md)
of $\Gamma=A_4*_{C_3}S_3$. Write $T=PQ$ with permutations composing
rightmost first, and mark $E=\{P i:l_i=0\}$. Take $r_i=1$ everywhere.
After shifting the row index by $Q$ and cyclically rotating the word,
the equations are
$$
                 x_{Tj}^{[Tj\notin E]} x_{Q^2j}x_{Qj}=1.          \tag{1}
$$
The numerical conditions are transitivity of $T,Q$ and
$$
                    c(T)+c(L_P L_Q)=n+2.                         \tag{2}
$$
Write $c$ for cycle count, $o$ for joint orbit count. The unrestricted
problem [allows all $Q$ cycles to be six-cycles](one-mask-and-six-cycles-in-the-universal-positive-square.md).
Here take $Q$ to consist of $p$ triples, $n=3p$.

Discard the arrows of $T$ arriving in $E$. There are $e=|E|$ paths,
including any isolated sites, and $a$ intact cycles. Call them open
and closed, respectively, after closing each path separately.
The following bounds only require the binary exponent matrix of (1)
to be nonsingular.

* At most $C^n n^{\lfloor a/2\rfloor}$ simultaneous conjugacy classes
  pass (2), with $a\le p$.
* There are at most $C^n$ records before pairing the closed cycles.
  The remaining choice is an order-three conjugator between two
  known rotations with its action on the open cycles prescribed.
  If $d$ closed cycles suffice to start the propagation below, replace
  $\lfloor a/2\rfloor$ by $d$.
* Under integral unimodularity there are exactly $a$ distinct
  multisets of cycle names read by the triples, each occurring at
  most twice. Restrict their occurrence matrix to the closed cycles
  and take one copy of each multiset. The resulting square matrix
  is unimodular.

In particular any family here with unbounded logarithmic rate needs
more than $O(n/\log n)$ initial pairings even after taking account
of all the deleted arrows. All estimates concern simultaneous
conjugacy, with no factorial allowance for naming orbits.

## Closing paths costs exponentially many choices

This step works for **arbitrary** $Q$. Call the closure $T_0$,
put $P_0=T_0 Q^{-1}$ and $b=o(T_0,Q)$. Write
$T=\tau T_0$, with $\tau$ supported on $E$. The left rotation
on the doubled names is
$$
 L_P=J_P E_P J_P,\qquad
 E_P(i,0)=(i,1),\quad E_P(i,1)=(Pi,0),\quad
 J_P=\prod_{Pi\notin E}((i,1)\ (Pi,0)).
$$
For $L_Q$ keep all swaps. Thus $J_P=J_{P_0}$ and
$L_P L_Q=\tau^{(0)}L_{P_0}L_Q$, where the superscript acts on
copy zero. Every shortest transposition word for $\tau$ joins
cycles at every step on $T_0$, since the marks are in distinct
cycles. On the doubled sites at least $b-1$ steps join, since
the transpositions must connect the original $b$ orbits.
Consequently
$$
                  c(T_0)+c(L_{P_0}L_Q)\ge n+2b .
$$
This is equality. Indeed (1) is unchanged. On each component the
binary kernel contains the differences $h_{Di}-h_i$ from functions
constant on the coefficient orbits in the
[two-rotation construction](two-rotations-on-the-active-letters-of-the-positive-square.md#the-two-first-returns).
The label substitutions are reversible also over $\mathbf F_2$.
Thus the coefficients are transitive there. The ordinary permutation
cycle inequality on those coefficients gives the opposite bound
on each component.

It costs $O(n)$ bits to restore $\tau$ from anonymous components.
Express each nontrivial cycle of $\tau$ by the transpositions along
a directed path through its sites in cycle order, so that their
product in list order is that cycle. Mark a subset of factors forming
a spanning tree on components. Record the rooted tree and at each
component the incoming and outgoing places of its tree edges,
choosing a deterministic local order on each anonymous component.
At a vertex mark the parent place, and read children in order of
the other places. Ordered trees cost parentheses, and all marks
cost boundedly many bits per site. This gives the selected
transpositions and their product $\eta$ in inherited order,
since their directed paths commute when disjoint. Move them to
the right of the word without changing them, conjugating the other
factors. We get $\tau=\xi\eta$ with the same total length. All
tree factors join on the doubled sites. Exactly $b-1$ joins are
permitted, so all remaining factors split. For
$H=\eta^{(0)} L_{P_0}L_Q$, the permutation $(\xi^{(0)})^{-1}$ is
therefore a shortest prefix of $H$. Such a prefix is a noncrossing
partition in each cycle order, costing at most $4^{2n}$ choices.

## The rotation pair on one copy

Work now with the closure and write $T,P$ for $T_0,P_0$.
Set $T'=Q^{-1}TQ$, $o=o(T,T')$. For $Q^3=1$ we have
$$
     c(T)+c(T')+c(TT')=n+2o-2g
$$
with $g\ge0$. This follows by factoring the three permutations
$T,T',(TT')^{-1}$ into shortest transposition words. The
product is one and connectivity on each orbit requires at least
its size minus one joins and equally many splits.

Before deleting any middle letters, rename $(i,1)$ by $(Pi,1)$.
Then $L_P L_Q$ on the two copies is
$$
         P^2Q^{-1}=TT',\qquad Q^2P^{-1}=T^{-1}.
$$
Omitting the swaps at the marked arrivals multiplies this product
on the left by
$$
             \prod_{j\in E}(j_1\ j_0)
             \ \prod_{j\in E}(j_1\ (Pj)_0).                     \tag{3}
$$
Indeed conjugate the second copy of the omitted swaps by the
full $L_P$, which sends the old $(P i,0)$ to $(i,1)$ and
$(i,1)$ to $(P^2 i,0)$.

The right product in (3) inserts the inverse $T$ cycle starting
at $j_1$ immediately before $(Pj)_0$. Each insertion joins, as
the marked cycles are distinct. Let $\nu$ count joins in the
left product. The new doubled count is
$c(T)+c(TT')-2\nu$. Thus (2) on the closure gives
$$
                              g+\nu=o-b .                       \tag{4}
$$

Write $[i]$ for the joint orbit under $T,T'$. Each $T$ cycle
gives an edge from $[i]$ to $[Q^{-1} i]$, well defined since
$Q^{-1}T=T'Q^{-1}$. These edges have $b$ components. **Just the
open edges have the same components.** Otherwise choose a bit
$f$ constant across the open edges but varying across some closed
edge. Then
$$
                    x_i=f([i])+f([Q^{-1}i])
$$
is nonzero, constant along $T$, zero on $E$ and sums to zero
on every triple. This contradicts binary nonsingularity in (1).

The left transpositions in (3) join these very orbits along the
open edges, since $[Pj]=[Q^{-1}j]$. At least $o-b$ must join
distinct circuits. Hence
$$
                       g=0,\qquad \nu=o-b.                     \tag{5}
$$
Conversely (5) suffices for the numerical equality on the closure.
In particular when the open edges form a spanning tree in each
component and $g=0$, the numerical equality is automatic.

## Recovering the open edges and the conjugator

Record the anonymous connected rotation pairs $T,T'$.
The equality $g=0$ gives an exponential count. Give a spanning tree
in the bipartite graph of cycles by its ordered tree, the two
vertex types and the places of unused ends in each cyclic order.
After contracting the tree, the remaining pairs have to split at
each step and hence pair noncrossingly in one order.

To pair the open edges, take each cycle of $TT'$ and mark the
positions $j$ used in the left product of (3). Also put a new
place immediately before each position $Pj$ used in the right
product. This requires only a subset of positions on each side.
The new place represents the first site $j_1$ of an inserted
list. Its remaining sites are irrelevant for joining and splitting,
since no more transpositions touch them. Pair the new places to the
marked $j$ positions by first recording a spanning tree on the
rotation orbits within each component, using the ordered tree rule
above. Apply these joins first. Every remaining pair splits by
(5), since the transpositions are disjoint and their join count
does not depend on order. These pairs are noncrossing on the
resulting circuits, costing only parentheses. This recovers
$Pj$ for every mark and hence $Q^{-1}j=T^{-1}Pj$. The relation
$Q^{-1}T=T'Q^{-1}$ now recovers $Q^{-1}$ on all open cycles,
including the alignment of their cyclic orders.

Think of site $i$ as an edge between its left $T$ cycle and
right $T'$ cycle. Matching a left cycle to its right copy
specifies $Q^{-1}$ there. Once two occurrences of a triple have
been matched, the third is forced. More precisely, for any edge $i$
whose endpoints have both been matched, we know $Q^{-1}i$ from
its left endpoint and $Qi$ from its right endpoint. Hence
$$
                     Q^{-1}(Q^{-1}i)=Qi
$$
matches the remaining cycle with its full alignment. Repeat this
rule deterministically. A chosen extra match needs a left cycle
mark and one image site. All extra left cycles can be marked
simultaneously and their images sent in fixed order.

There is also a cheap rule for a triple in which the two unknown
occurrences lie in the same left cycle. Mark its known occurrence
$i$ in advance. Once the left cycle at $i$ is matched, the left
cycle containing $Q^{-1}i$ is known by name. Its partner has
to be the right cycle containing $i$, since $Qi$ is on the same
left cycle as $Q^{-1}i$. Specify the offset of this match, at
cost at most $\lceil\log_2 |W|\rceil$ bits for a cycle $W$.
Charge one such offset to each cycle requiring this rule.
The total cost is linear.

If $E$ is nonempty, every component contains an open cycle,
since $\tau$ acts only on marks. Otherwise there is just one
component and one initial match costs at most $n$ choices,
absorbed by the exponential. Whenever the two rules stall,
connectivity gives a triple with one known and two distinct
unknown cycles. Supplying one match forces at least one more.
All chosen matches may be supplied together before running
the rules, since every decoding step stays valid as the known
set grows. This proves the count. Finally the incidence rows
of the closed cycles on the $p$ triples are independent
modulo two. A dependence gives a kernel vector constant on
closed cycles and zero on open cycles. Hence $a\le p$.

## Multiplicity of a triple

The [integer isometry with deleted arrows](integer-isometries-with-deletions-in-the-flag-mother.md)
proves the statements on the occurrence matrix, including equality
of the open incidences when closed incidences agree. We prove that
three triples cannot read the same multiset of $T$ cycles, without
assuming that they read it in the same orientation.

Label each triple by the left cycles of its three sites in $Q$
order. Site $i$ joins the left copy of its label to the right copy
of the next label, since $Q T'=T Q$. If all three triples have
the same cyclic order, align them and compare at each of the
three positions the cyclic order of the three sites in their
common left cycle. In the rotation pair $T,T'$ three parallel
edges have opposite orders at the two ends. Indeed restricting
a plane rotation pair to selected edges preserves the rotation
equality in each component, and two identical rotations on
three edges would violate it. Thus at each next position
the order must reverse. Three reversals are impossible. This
also handles repeated labels, for which there is only one cyclic
order.

For three different labels $A,B,C$, the remaining possibility
is two triples in order $ABC$ and one in order $ACB$. Restrict
the rotation to just these nine edges. Its underlying graph
is a six-cycle with alternate edges doubled. For example the
two edges from left $A$ to right $B$ have a third route via
right $C$, left $B$, right $A$, left $C$. Keeping that route
and suppressing its internal vertices of degree two again
gives three parallel edges, with the third place at each end
belonging to the reversed triple. This forces the opposite
orders of the three occurrences at $A$ and $B$. Repeating
at the other two doubled edges gives the same contradiction.

For clarity, edge deletion has the property used here by the
circuit rule. A nonseparating deletion changes the number of
circuits by one in either direction. Only a decrease is possible
at the rotation equality by the cycle inequality. A bridge
deletion separates two components, splitting its circuit,
with an isolated vertex counted as having one empty circuit.
Suppressing a degree-two vertex just shortens the circuit walks.
This proves the claim entirely by rotations.

[Direct checks of the two rotation counts and integral equations](verify_positive_isometry.py).
