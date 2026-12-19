# Two full orders and three involutions in the modular mother

Use rightmost-first permutation products. On $4g$ positions let $P$ be
the numerical cycle. Choose a perfect matching $X$ such that
$$
                            Q=PX\quad\text{is full}.
$$
Think of the gap just before position $i$ as gap $i$.
Put $g$ red pairs of marks and $g$ blue pairs of marks into the gaps.
Require each colour separately to be noncrossing **in both orders**
$P,Q$ of the gaps. The order of marks inside a gap stays unchanged.
In particular, allowing arbitrary rearrangements at a common endpoint
would give a different test.

Use symbols $h_i$ on the gaps. Pin one to 1 and equate the two symbols
at each red or blue pair. For every $X$ pair $\{i,j\}$ require
$$
                    h_i^{-1} h_{Pj}= h_{Pi}^{-1}h_j .             \tag{1}
$$
Test whether these relations force all symbols to 1 in every group.
Let $T_g$ count just the different $X$ admitting such marks and passing
the test, up to rotation of $P$. The following bounds hold for an
absolute $C$.
$$
  S_N\le C^N \sum_{5N-1\le g\le6N} T_g,\qquad
  T_g\le A_{8g}\le 96\cdot24(768g) S_{768g}.                     \tag{2}
$$
Here $A_d$ is the passing degree-$d$ count in the index-48 subgroup
of $C_2*C_3$ from the [free-rank theorem](the-rank-of-a-fibre-in-the-modular-mother.md).
Thus unbounded $\log(1+T_g)/g$ suffices and is necessary. Even on the
unrestricted side, every input can be made to have both orders full
at linear cost.

## The actual coset action

Use the [nine generators](the-rank-of-a-fibre-in-the-modular-mother.md#free-basis-and-remaining-words).
Put the entire expanded circle, in $P$ order with the marks inserted,
on generator 4. Generators 3, 1 and 7 are the red, middle ($X$)
and blue involutions, fixing everything outside their respective
sets. All other permutations are trivial. These are $8g$ names.
The full cycle guarantees transitivity and recovers the entire
circle up to rotation. In particular, erasing the red and blue marks
recovers $X$.

After filling the pure returns the graph has one hub of colour 4.
The loops at it have chain lists $(4,3,4),(4,1,4),(4,7,4)$.
By the table of 15 words the nonempty restrictions are exactly
$$
\begin{array}{c|l}
 R& AC23,\ BC23\\
 R+X&BC12\\
 X+B&BD12\\
 B&BD02
\end{array}
$$
Reversing the order at the sole hub reverses the circuits up to
orientation of traversal and has no effect on normal generation.
In any restriction, start at one end of a chord, cross to the other
end, and advance to the next active end. Read one letter per traversal,
with opposite signs for the two ends.

The red-only and blue-only circuits eliminate all their letters by
successive removal of adjacent pairs, since they are noncrossing in
$P$. Read the remaining $X$ letters as $a_i$ with
$a_j=a_i^{-1}$ for $j=Xi$. Without the marks the successor is $Q$.
For either auxiliary colour, its chords switch the continuation at
the paired cuts of this cycle. For a noncrossing matching of cuts
the circuit relations are equivalent to the full cyclic product and
equality of prefix potentials at each pair of cuts. Remove an adjacent
pair of cuts. One new circuit requires the intervening product to
be 1. Reinserting or erasing that product in the other circuit now
changes nothing. Induct, retaining the full cycle when no cuts remain.
This argument also covers empty intervals.

Hence both families use the same potentials $a_i=h_i^{-1}h_{Qi}$,
based at one gap. The inverse-letter equations give exactly (1).
This proves the second part of (2). The same calculation gives two
properties of a pass.

* The graph of all red and blue pairs on the gaps is a forest.
  Indeed, in the abelianization the sum of the $2g$ pair equations
  (1) is zero. There are $4g-1$ unpinned letters, so all $2g$
  auxiliary equalities must be independent even modulo two.
* Interchanging $P$ with $Q$ preserves the test. Invert all the
  $h_i$ and rearrange (1), using $Qj=Pi$ and $Qi=Pj$.

## How to start with any input

Use the [free-involution transfer](one-free-involution-in-the-flag-mother.md)
at $12N$ positions. For each vertex count fix its maximizing compatible
pair $A,D$ of rotations in a common cyclic order $P$. Both are
noncrossing prefixes. Up to an exponential factor it suffices to retain
the passing perfect matchings $X$ of this transfer. At this stage
$PX$ may have any number of cycles.

For a noncrossing prefix $A$ insert noncrossing red chords in the
gaps of $P$ so that switching them gives precisely the $A$ cycles
on the original positions. Delete an interval block of $A$, recursively
split the remaining positions, then isolate the deleted block by one
more chord with its ends immediately outside the block. Keep the last
block without a cut. This uses $c(A)-1$ chords. Use blue independently
for $D$. Orders of red relative to blue inside gaps do not matter.

Consider the graph $G_R$ with one vertex per cycle after switching red
alone, including cycles with no original positions. Rotate its incident
$X$ ends by the resulting order and pair them by $X$. Define $G_B$
likewise. At this initial stage the graphs are connected and plane by
compatibility of $(A,X)$ and $(D,X)$. Here a connected graph with
specified cyclic orders is plane if the number of next-incidence
circuits is $2-v+e$, counting one empty circuit for an isolated vertex.

After eliminating the red letters, the mixed words are exactly the
circuit words of $G_R$ on oriented $X$ edges. Travel across a middle
edge and follow switched red continuations to the next middle end.
The blue calculation is identical. On a connected plane graph the
circuit words force edge labels to be differences of vertex potentials.
For instance normalize the edges of a spanning tree to 1 and eliminate
the remaining edges along the dual tree by stripping leaves.
Conversely differences telescope. Thus the two graphs impose
$$
             a_i=u_i^{-1}u_{Xi}=v_i^{-1}v_{Xi},
$$
where $u$ is constant on $A$ cycles and $v$ on $D$ cycles, each
normalized once. This is the free-involution test on putting
$u_i v_i^{-1}=u_{Xi}v_{Xi}^{-1}$. It follows that the four restrictions
pass before any further operations.

## A redundant equation across two orbits

Here and below the number of middle positions is $2m$. Maintain
connected plane graphs $G_R,G_B$ with rotations $A,D$ induced from
the two separate cuts of $P$, no isolated vertices, and the passing
potential test. Put $F=AX$, $H=DX$. We claim that whenever $i,Xi$
lie in different $\langle F,H\rangle$ orbits the equation
$$
                  u_i^{-1}u_{Xi}=v_i^{-1}v_{Xi}                  \tag{3}
$$
is a consequence of all other pair equations in **every group**.

First $A,D$ are jointly transitive. Otherwise choose equal $u_i=v_i$
constant per joint orbit but different between orbits. This solves all
equations after taking the root orbit value to be 1, a contradiction.
Since $A,D$ are noncrossing prefixes of $P$,
$$
                    c(A)+c(D)+c(AD^{-1})=2m+2 .
$$
Indeed transitivity gives the upper bound and the triangle inequality
through $P$ gives the lower bound. Put $t=m+2-c(A)-c(D)$. The binary
cycle spaces of $G_R,G_B$ span the $m$-dimensional space on the matching
edges. An assignment perpendicular to both is a difference of potentials
on each graph and would give an additive solution to (3). Thus the
intersection has dimension $t$.

Let $o$ count the orbits of $F,H$. A binary function $f$ constant on
these orbits gives a vector $f(i)+f(Xi)$ in the intersection, since
$f(Xi)=f(Ai)=f(Di)$ and each vertex sum telescopes. Its kernel consists
of constants by transitivity. Thus $o-1\le t$. On the other hand
$$
  c(F)+c(H)+c(FH^{-1})
      =(m+2-c(A))+(m+2-c(D))+c(AD^{-1})=2m+2(t+1).
$$
The permutation cycle inequality gives $o\ge t+1$, so equality holds
and the pair $F,H$ is plane on each orbit, using opposite rotations.

On the orbit of $i$ put labels $u_j^{-1}u_{Fj}$ on the $F$ steps and
$v_j^{-1}v_{Hj}$ on the $H$ steps. The two labels at $j$ agree except
possibly at $i$, since $Xi$ is outside the orbit. The products around
all $F$ and $H$ cycles are trivial. In the plane bipartite incidence
graph of these cycles the rotations are $F,H^{-1}$, with inverse
labels on the latter shore. If we use the $F$ labels at both ends
with these signs, all vertex products are trivial except possibly
one. The last must also be trivial. Indeed a vertex product is a
face word in the dual graph, and all but one face word suffice by
the same tree elimination with that face as root. Comparison with
the original $H$ product now gives (3).

## Joining cycles of $Q$ while retaining the old matching

If $Q$ has multiple cycles, use one of the following two operations.
New endpoints in a gap just before $i$ are inserted *after* all
existing marks in that gap. Likewise insertions immediately after
$i$ precede any old marks.

**Two positions on one mixed circuit.** Suppose $i,j$ belong to
different $Q$ cycles and to the same $H$ cycle. Insert a new middle
pair $x,x'$ immediately before $i,j$ respectively. In red add a cut
isolating just $x$, with marks directly on either side. Add no blue
cut. The red graph gains a leaf at the vertex of $j$. In blue the
new edge splits a single circuit since its ends were inserted at
two corners on that circuit. The blue graph stays plane, as is seen
also by the circuit count. The new equation sets the red leaf
potential uniquely from the old ones. Every old equation is unchanged.
If the shared cycle is in $F$ instead, exchange red and blue.

**Different orbits.** If the first move is unavailable, both $F,H$
preserve every $Q$ cycle. Choose $i$ with $i,Xi$ in different $Q$
cycles. Such a pair exists since $Q,X$ generate a group containing
$P$. Replace $i$ by $x,i,x'$ in that order with a new middle pair
$x,x'$. Add a red cut isolating just $x$ and a blue cut isolating
$x,i$ together. The red graph gains a leaf and the blue edge formerly
starting at $i$ is subdivided, including when it was a loop. Both
graphs are still connected and plane.

Write $u_*,v_*$ for the new potentials. At the two affected pairs
the new equations are
$$
             u_i^{-1}u_{Xi}=v_*^{-1}v_{Xi},\qquad
             u_*^{-1}u_i=v_*^{-1}v_i .
$$
The other equations imply (3) since $i,Xi$ belong to different
$\langle F,H\rangle$ orbits. Consequently $v_*=v_i$, $u_*=u_i$.
Conversely these values always extend an old solution.

In both moves the extra middle pair switches continuations at two
gaps belonging to different $Q$ cycles. In the second move the gap
after $i$ follows the step from $Xi$. Thus exactly two cycles join.
The new cuts are still noncrossing in $P$ and all the asserted changes
of rotations are obtained simply by isolating the indicated intervals.
Neither move leaves an empty vertex. In the second move the old
blue vertex retains $x'$ in place of $i$.

Starting with $6N$ middle pairs takes at most $6N$ such moves,
since multiplying a cycle by $6N$ transpositions gives at most
$6N+1$ cycles. At the end write $2g$ for the number of middle pairs,
necessarily even since $P$ and $PX$ are full. Thus $3N\le g\le6N$.

## Why both lists have exactly $g$ cuts

Let red have $r$ cuts. Its plane graph has $r+1$ vertices and $2g$
edges, hence $1+2g-r$ circuits. But switching these cuts in the
single $Q$ cycle yields at most $1+r$ circuits, so $r\ge g$. Blue
similarly has at least $g$ cuts. The potential test needs at least
one equation per unpinned potential even over the binary field, so
the two counts sum to at most $2g$. Therefore each is $g$.

In fact an input with $V$ vertices starts with $c(A)=N+2$,
$c(D)=5N+1-V$ and $t=V-1$. The first move preserves $t$, the
second decreases it by one, and the final $t$ is zero. The second
move increased both vertex counts each time, so $g+1\ge5N$.

Every cut increases the circuit count by one when inserted in
$Q$. This forces noncrossing within each colour. Two crossing
chords inserted first would give one split and one join, and the
final count is independent of insertion order.

Finally record the $12N$ original positions among the $4g$, and
one origin. Restricting the matching recovers the original named
$X$ because no old pair has changed. This costs at most $4g\,2^{4g}$
readings for a given unrooted matching. The initial fixed rotations,
the exponential loss in the free-involution transfer and the choices
of input vertex count are absorbed in $C^N$. This proves (2).

[Permutation, insertion and signed-word checks](verify_modular_two_orders.py)
