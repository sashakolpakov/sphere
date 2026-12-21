# Registering all parallel classes simultaneously

Use a fixed [ordered Schreier pair](the-joint-cycle-event-for-a-fixed-schreier-pair.md)
$A,B$ with $D=A^{-1}B$, $\langle A,B\rangle$ transitive, and
$c(A)+c(B)+c(D)=n+2$. Count contracted partners $C$ of full
rational return rank. Let $G$ be the **simple** bipartite
incidence graph of the $A,B$ cycles, with a single edge for
each nonempty intersection. Write $\beta(G)=|E(G)|-|V(G)|+1$.
For an absolute constant $K$ the number of partners is at most
$$
                     K^n(1+\beta(G))!.                          \tag{1}
$$
Thus even linearly many parallel classes of arbitrary sizes
are allowed when the simple incidence graph has
$O(n/\log(2n))$ independent cycles.

## Orders visible from either side

Use the difference convention for plane permutation pairs.
Restriction to any edge subset preserves planarity componentwise.
For an elementary check, deleting a nonisolated edge with
neither end a leaf changes the number of faces by one.
If it disconnects the graph, its two sides were on the same
face and that face splits. Otherwise the Euler bound forces
a decrease by one. Deleting a leaf retains the face count
and removes one vertex. Deleting an isolated edge removes
two vertices, one face and one component.

At an $A$-cycle restrict to its incident edges. The restriction
of $B$ there is a prefix of that $A$-cycle in transposition
length. The restricted first permutation is full and the
Euler equality gives the prefix condition. Thus the partition
into parallel classes is noncrossing in the given $A$ order,
with the induced order of each class the same from either
end. Write $P$ for the permutation with one cycle on every
parallel class in this common order.

Record the connected plane pairs $(A,C)$ and $(B,C)$ independently
up to relabelling, at exponential cost. For instance, record a
rooted plane spanning tree, the gap positions of the remaining
edge ends and their noncrossing pairing in the contracted order.
Now record $P$ on each of the two maps. In the first map give
one noncrossing partition on every $A$-cycle, in the second
one on every $B$-cycle, at most $4^{2n}$ choices altogether.

## The forest of common orders

The single maximum formula at the identity offset gives full
rank to the array of cycle columns of $A,B,C$, omitting
one $A$ and one $B$ column. The graph with $P$-cycles and
$C$-cycles as vertices and one edge per site is a forest.
Indeed any alternating circuit, including a double edge,
would give a nonzero signed dependence of the site rows.
Use alternating coefficients $+1,-1$ on its edges. These sum
to zero at every $C$-cycle and every parallel class, hence
also at each $A$-cycle and $B$-cycle.

The number of components of this forest is therefore
$$
 o=c(P)+c(C)-n
   =|E(G)|+2-c(A)-c(B)=1+\beta(G),
$$
using $c(C)=c(D)$. The desired correspondence of the two maps
conjugates both $P$ and $C$. Match their components in at most
$o!$ ways. One image in the matched component propagates the
whole correspondence by the two permutations. The product of
the component sizes is at most $2^n$. Once the maps are aligned,
the transitive pair $A,B$ admits at most $n$ identifications
with the original named pair. This proves (1).

If $r_j$ of the ordered components have a given isomorphism
type $j$ as pairs $(P,C)$, one may replace the factorial in
(1) for that inventory by $\prod_j r_j!$. The product prices
all the remaining choices of component partners. For counting
a subfamily use the maximum of this product over its members.


## The two parallel partitions at once

Within the first map we also know $X=A^{-1}C$ and within the
second we know $Y=B^{-1}C$. Since $X,Y$ is a connected plane
pair, its common parallel order $P'$ is again recordable on
each map at exponential cost. The array of $X,Y,C$ cycles has
full rank by the return-rank hypothesis. Thus $P',C$ also
form a forest. Applying the very same decoding to
$C,P,P'$ simultaneously bounds the count by $K_1^n r!$
whenever
$$
    o(C,P,P')\le r,
$$
where $o$ counts joint orbits. In particular one can take
the smaller of $1+\beta(G)$ and its analogue for the simple
$X,Y$ incidence graph, or use the component type refinement
directly on the three recorded permutations.


## Every intermediate prefix of genus zero

Let $\tau$ be any prefix of $C^{-1}$ in transposition length.
Write $a=c(A)$, $b=c(B)$, $s=|\tau|$ and
$$
 r_A=a-o(A,\tau),\qquad r_B=b-o(B,\tau).
$$
Then the pair $A\tau,B\tau$ is connected and its permutation
genus equals
$$
                  g_\tau=r_A+r_B-s.                             \tag{2}
$$
Call the prefix tight if this difference vanishes. For every
tight prefix, the array of cycle columns of $A\tau,B\tau,C$
has full rank. Thus its common parallel order $P_\tau$ also
supplies a forest with $C$.

To see connectivity, a function $f$ invariant under both products
satisfies
$$
 f_{Ai}=f_{Bi}=f_{\tau^{-1}i}.
$$
Hence the vector $f_i-f_{Ai}$ sums to zero on all $A,B,C$
cycles, as $\tau$ acts inside the $C$-cycles. Full rank
gives zero and transitivity of $A,B$ makes $f$ constant.

The pair $A,\tau^{-1}$ is plane on each of its orbits.
Indeed pass from $C$ to its prefix by splitting one cycle
at a time. At a step the sum of the three cycle counts
in the Euler equality changes by zero or two. If the number
of components is unchanged, the Euler bound forces the
change to be zero. If a component splits then the old
cycle was split between two new components, so the joining
transposition merges cycles in both the changed permutation
and the difference in reverse. Hence the change is two.
This proves plane equality throughout. Consequently
$$
 c(A\tau)=a+s-2r_A,\qquad c(B\tau)=b+s-2r_B .
$$
Here the cycle count of $A^{-1}\tau^{-1}$ equals that of
$A\tau$ by inversion and conjugacy. As the difference of
the two products is conjugate to $D$, the two counts and
connectivity prove (2).

We prove the rank assertion over the rationals. The same
argument works over any field where both endpoint arrays
have full rank. For a permutation $R$ let $\partial_R$ take
sums on its cycles. On $V_\tau=\ker\partial_\tau$ the map
$(\partial_A,\partial_B)$ is injective by full rank at the
initial endpoint, since $V_\tau\subseteq\ker\partial_C$.
Its image is in the space of lists summing to zero on
every $\langle A,\tau\rangle$-orbit on the first side and
every $\langle B,\tau\rangle$-orbit on the second. This
space has dimension $r_A+r_B$, whereas $\dim V_\tau=s$.
For a tight prefix the map is therefore onto that space.

If $\partial_{A\tau}x=\partial_{B\tau}x=\partial_C x=0$,
the lists $\partial_A x,\partial_B x$ have precisely the
required zero sums. They are attained by some $v\in V_\tau$.
Then $x-v$ vanishes by the starting rank, so $x\in V_\tau$.

Put $\rho=\tau^{-1}C^{-1}$. At the other endpoint the pair
$AC^{-1},BC^{-1}$ is the conjugate of $X^{-1},Y^{-1}$ by $C$,
so its cycle array
with $C^{-1}$ has full rank. Both pairs of an endpoint
permutation with $C^{-1}$ are connected plane, by substituting
the cycle counts, and the transitivity of the corresponding
pair $A,C$ or $B,C$. Right multiplication by the prefix
$\rho^{-1}$ of $C$ reaches the same intermediate pair.
The genus there is still zero, so the argument from that
endpoint gives $x\in V_{\rho^{-1}}=V_\rho$. But
$V_\tau+V_\rho=V_C$ because the orbits of $\tau,\rho$
are exactly the $C$-cycles and each kernel is spanned by
differences along the corresponding permutation. The sum
of dimensions is $|\tau|+|\rho|=|C|$, proving directness
and hence $x=0$.

For a fixed number of chosen tight prefixes the decoder
can record each prefix in both copies of the $C$-cycles at
exponential cost. The first map now knows $A\tau$ and
the second $B\tau$. Record $P_\tau$ separately in the
two orders exactly as before. Thus (1) holds with the
component count of $C$ and **all** these $P_\tau$ together
in place of $1+\beta(G)$, adjusting the constant according
to the number of chosen prefixes. The choices may depend
on the completion. The two original parallel partitions
are recovered at $\tau=1,C^{-1}$, with $P_{C^{-1}}=C(P')^{-1}C^{-1}$
and hence the same joint orbits with $C$.

For a single transposition $(i\,j)$ inside a $C$-cycle,
tightness means that the two sites share exactly one of
their $A,B$-cycles. More generally, a transposition preserving the prefix
condition can be appended to a tight prefix without losing
tightness if and only if its two sites share precisely one
current cycle. In this case one current cycle splits while
the other merges.


[Exact checks](verify_all_parallel_classes.py) take all triples
through four names and 100 recursively generated triples on
fifteen names. The script checks both endpoint orders and all
prefixes on the small triples, and samples one maximal chain on
each large triple. Of 9143 prefixes checked on 1514 passing
triples, 6967 are tight. In 11 checks an intermediate tight
prefix reduces the joint orbit count strictly below the count
from using both endpoints together.
