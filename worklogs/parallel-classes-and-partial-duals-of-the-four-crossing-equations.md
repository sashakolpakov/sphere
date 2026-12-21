# Parallel classes and partial duals of the four-crossing equations

Use rightmost composition on $4q$ slots, $q\ge1$. Let $P$ rotate
the slots at each of $v=c(P)$ vertices. Two fixed-point-free
involutions $R,B$ commute, with all joint orbits of size four.
Call them red and blue. A square at $s$ has corners
$s,Rs,RBs,Bs$. For $h$ constant on $P$ cycles impose
$$
                     h_s-h_{Rs}+h_{RBs}-h_{Bs}=0.               \tag{1}
$$
Use one row per square, with the signs interpreted over a field
$k$, including $\mathbb F_2$. **Full rank** means that only constants
solve these equations. In particular each graph on the vertices
of $P$ with one colour of edges is connected, since a potential
constant along either colour solves (1). Call a bank $(P,T)$
plane if
$$
                          c(P)+c(PT)=2q+2 .
$$
This is the usual cycle equality for the connected pair with
$T$ a matching.

These are the individual [Klein square rows](the-gram-determinant-of-the-klein-square-returns.md)
when both banks are connected. They also apply to four-crossing
registrations with a common cyclic order at each vertex and complete
alternating squares. The two bank matchings are on the occurrence
slots. Their union having only four-cycles is exactly the involution
condition above. Shortening longer equations to arity four alone
does not verify the required rotation and bank hypotheses.

## Recovering a hidden matching

Fix $P,B$ on named slots. Require $(P,R)$ plane and (1) of full
rank. The known bank $(P,B)$ can be arbitrary. Write $e$ for the
number of distinct unordered **nonloop** vertex pairs of $R$.
For any family with $e-v+1\le t$ the number of $R$ is at most
$$
                            \exp(O(q))\,t! .                    \tag{2}
$$
Thus a simple red graph of cycle rank $O(q/\log(2+q))$ suffices
for an exponential bound even with arbitrary parallel multiplicities.
There is a finer parameter below.

At each vertex split the slots belonging to nonloop red edges into
bundles according to their opposite red vertex. Make every loop
slot a singleton and mark its loop partner. These data have linear
cost **in the known names**, without specifying the opposite vertices.
Indeed the nonloop partition is noncrossing in the vertex order.
Two interlaced pairs of edges to distinct neighbours would on
restriction give a three-vertex four-edge rotation with just one
product cycle, whereas equality requires three. The loop pairing
itself is noncrossing by the same two-loop test. Deleting edges
retains equality on each component by the
[cycle deletion calculation](transporting-internal-arrows-after-the-first-six-crossing-joins.md#short-walks-in-one-bank).
The two separate noncrossing records and slot flags suffice.

For each pair of opposite nonloop bundles the matching reverses
cyclic order. Keep just the parallel edges between these two
vertices. With $d$ such edges the product permutation has $d$
cycles, each necessarily of length two, proving the reversal.
Give ranks $1,\ldots,d$ in cyclic order at one end and in reverse
cyclic order at the other, choosing origins so $R$ pairs equal
ranks. One direction and one origin per bundle cost $O(q)$
bits in total. Loop slots have rank one.

Form the **known** graph $L$ on the bundles using the blue
matching, with each slot's rank as its local port. The hidden
matching induces an involution of $L$ preserving port numbers,
by $RB=BR$. A map between connected components preserving these
ports is determined by the image of one vertex, by following
each specified port and its return port. The same holds on a
component mapped to itself. A component meeting a loop slot
already has such an image prescribed. Mark the remaining
components as fixed or exchanged, and distinguish the two sides
of every exchanged pair. If there are $a$ exchanged pairs still
to specify, there are at most $a!$ bijections. The images of
one root per component inside specified target components have
at most exponentially many possibilities in total, by multiplying
the component sizes. This determines $R$ on all slots. One can
also charge separate factorials for different port-labelled
component types.

To bound $a$, assign a scalar per such exchanged pair. Place it
on each bundle in one component and its negative on each bundle
in the other. Use zero elsewhere. This is an antisymmetric
assignment on the directed edges of the **simple** red graph,
since opposite bundles are paired, and its value on slots is
$B$-invariant. It has $a$ independent parameters. If its sums
around a cycle basis vanish it is a vertex difference, by
integration along a spanning tree. The resulting slot values
$h_s-h_{Rs}$ are $B$-invariant, so (1) forces all differences
zero. Thus $a\le e-v+1$, proving (2).

In characteristic two, in the balanced case $q=v-1$, one has
$a=e-v+1$ exactly. Make a graph with the $e$ simple edges as
vertices and one extra vertex for all loops. Each square joins
the types of its two red edges. Its incidence column maps to the
binary row (1) by taking the vertex boundary of each type, with
zero for a loop. Independence forces this graph to be a forest.
Every component away from the loop vertex lifts to two copies
in $L$, exchanged by $R$. Indeed each nonloop type has two
bundles and each square supplies a bijection of these two-element
sets. A component meeting the loop vertex has all lifts attached
to loop slots, except for the vacuous case of an isolated loop
vertex. The number of components away from that vertex is
$e-q=e-v+1$.

## Partial duality with full rank

Now suppose **both** banks are plane, (1) has full rank, and
$q=v-1$. For any subset $F$ of the squares let $R_F$ use the red
swaps there, fixing all other slots. Define
$$
              P'=P R_F,\qquad B'=R_F B,\qquad R'=R .
$$
The four-element orbits are unchanged. Let $r(F)$ be the graphic
rank of the $2|F|$ red edges of $F$ on the original vertices,
including isolated vertices in the component count. Set
$d(F)=r(F)-|F|$.

**The transformed rows have full rank over the same field.**
Moreover $d(F)\ge0$ and
$$
 \begin{aligned}
 c(P')&=v-2d(F),\\
 (2q+2-c(P')-c(P'B'))/2&=d(F),\\
 (2q+2-c(P')-c(P'R))/2&=d(F)+d(F^c).
 \end{aligned}                                                 \tag{3}
$$
Consequently the full switch $F$ of all squares gives two plane
banks. In fact any of $P,PR,PB$ can serve as the common rotation,
with the other two as its products with the matchings. Even a
partial switch with $d(F)=0$ keeps the blue bank plane.

For the rank proof orient the two red edges per square from
$s,Bs$ respectively toward $Rs,RBs$. Use the space $E=k^{2q}$
of antisymmetric red edge values in these orientations, with
the ordinary dot product. Let $X$ be the space of red vertex
differences $x_s=h_s-h_{Rs}$ in the original bank and
$Z=X^\perp$ its circulation space. Let $U$ impose equal
coordinates on each pair of red edges in a square. Equation (1)
says $X\cap U=0$. Both spaces have dimension $q$, so
$$
                     E=X\oplus U,\qquad Z\cap U^\perp=0.
$$
The orthogonal complement $U^\perp$ imposes opposite coordinates
on each pair. This statement works also in characteristic two.
The boundary map on $U^\perp$ is injective. Its $|F|$ basis
vectors supported in $F$ give independent boundaries on the
edges of $F$, proving $d(F)\ge0$.

Suppose $h$ is constant on $P'$ cycles and solves the transformed
rows. Its red difference $x$ now has **opposite** coordinates
on pairs in $F$, since $B'=RB$ there. Write $x_F$ for its
restriction extended by zero. This vector belongs to $Z$.
Indeed at every original vertex the sum of its outgoing values
is the sum over all slots $s$ there of $h_s-h_{Ps}$, which
vanishes. For slots in $F$ this follows from $P'Rs=Ps$,
and at all other slots $P's=Ps$. Thus $x_F\in Z\cap U^\perp$
and $x_F=0$. It follows that $h$ is constant on $P$ cycles as
well. On the remaining squares the old equations already hold,
so $h$ is constant. This proves full rank, including connectivity
of both transformed banks.

To count $P'$ cycles, restrict the red rotation to the selected
edges, keeping one cycle per isolated vertex. At nonisolated
vertices the omitted slots simply subdivide the product cycles.
The restricted plane equality gives
$c(P')=2(v-r(F))-v+2|F|$. Use $P'B'=PB$ and $P'R=P R_{F^c}$
for the rest of (3).

The sets allowing the blue plane test can be read directly
from the signed matrix. Express each red edge boundary in the
basis of the $q$ original square rows for the zero-sum vertex
space. From a square draw arrows to the basis indices appearing
with nonzero coefficient for either red edge. Then $d(F)=0$
exactly when no arrow leaves $F$. The boundaries in $F$ already
span its $|F|$ basis rows, so equality of dimensions is equivalent
to this support test.

## Counting after switching

For fixed plane red data, mark the edges of $F$ in $O(q)$ bits.
Then $P',R$ are known. If $d(F)=0$, apply (2) with colours
interchanged to the hidden $B'$ and then undo the switch. Thus
one may minimize $e'-v+1$ over these choices, with $e'$ counting
the simple edges of $B'$ on $P'$ cycles. This works even when
the other transformed bank fails the plane test. It also works
starting in the other colour. For unlabelled pairs, the initial
connected plane bank has only exponentially many types by the
[permutation-pair count](two-permutation-pairs-and-the-six-crossing-equations.md#the-second-transitive-pair).
For two separately named banks, a recovered matching on the
known side determines the registration up to a connected bank
automorphism, with at most $4q$ choices since the image of one
slot determines it.

If the original rows have full rank but $q>v-1$ and $v>1$, one
can first mark any basis of $v-1$ squares on both banks and
delete the other squares by skipping their slots in $P$. Every
vertex retains a slot by full rank, the remaining two matchings
still commute and both banks retain the plane test. The common
order on the surviving slots is still synchronized. For separately
given banks, a registration on those slots extends uniquely if
at all, by following the **original** cyclic orders. Thus this
option costs only exponential marks. When $v=1$ a registration
is determined by a single cyclic phase.

## A strict gain over the six whole-bank choices

Use slots $0,\ldots,11$, with squares the consecutive groups of
four. Let $D_j$ mean bitwise exclusive-or with $j$, and take
$$
            P_0=(3\ 2\ 9\ 1\ 5)(0\ 8\ 4\ 7)(11\ 6)(10).
$$
The six orderings of the three rotations $P_0,P_0D_1,P_0D_3$
give the following inputs $P=P_0D_c,R=D_a,B=D_b$. The entries
follow by multiplication. In each case both banks are plane
and the binary rank is three. The last column gives a set
$F$ with $d(F)=0$ and blue simple excess **zero** after switching.
A number there indexes a single square starting at zero.

| $c$ | $a$ | $b$ | Initial blue $e-v+1$ | $F$ |
|---|---|---|---|---|
|0|1|3|1|$\{0\}$|
|0|3|1|0|$\varnothing$|
|1|1|2|1|$\{2\}$|
|1|2|1|1|$\{1\}$|
|3|2|3|0|$\varnothing$|
|3|3|2|1|$\{2\}$|

Take $m$ copies of each line and, after the disjoint union,
multiply $P$ on the left by a cycle visiting slot zero of every
copy once. This joins one vertex per copy into one vertex,
also in $PR,PB$ and after the indicated partial switches.
Hence the cycle equalities and binary rank persist, by restricting
potentials to each copy. The simple excesses add because only
one vertex per copy is identified. Every global reordering of
the three rotations merely permutes the six lines, so the least
whole-bank excess is $4m$. With the independent partial switches
the excess is zero. This separates the counting parameters even
for unbounded $q$.

[Checks of the bundle decoder, both fields and the partial switches](verify_square_parallel_duals.py)
