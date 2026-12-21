# A linear obstruction to removing full nodes from binary 3-bases

Use the [binary basis parameter](a-binary-basis-on-the-original-flag-schreier-graph.md)
on the graph $Q$ of $A_4$ packets. There are passing transitive
flag actions with
$$
                    N=16(6+2L),\qquad L=1,2,\ldots,
$$
for which **every** independent list of $r$ binary circulations
using each edge at most three times satisfies
$$
                  N\le 42(N+1-r)+z+O(1),                         \tag{1}
$$
where $z$ is the number of full nodes. In particular
$d(Q)\ge N/42-O(1)$ even though a basis of load three exists
and the first returns normally generate the whole stabilizer.
This rules out a uniform $O(N/\log N)$ estimate on that parameter
for sphere actions. The construction gives one action per length.
[Ordering the factor orbits](ordering-the-factor-orbits-in-the-flag-mother.md)
gives a bounded matching cost on both strips for every length.

## Packet conventions

Use the [flag mother and return test](mother-group-permutation-coordinates.md).
A packet is an ordered four-tuple of distinct tokens with a sign.
Its four triples are obtained by deleting one entry. At triple $j$
take the induced order with sign multiplied by $(-1)^j$, indexing
from zero. Each triple has three slots, the unordered pairs in
the triple. Cycle these in the signed cyclic order by $a$. Within
the packet $u$ exchanges the two occurrences of the same pair.
Match triples in opposite orders, letting $v$ carry corresponding
pair slots across. The packet and the triple matching always refer
to occurrences, even when the tokens repeat elsewhere.

These are the regular $A_4$ and $S_3$ restrictions. Indeed on one
packet $a^3=u^2=(a^{-1}u)^3=1$ and the two permutations are
transitive on its twelve slots, as one can check on $(0,1,2,3)$.
On two matched triples $v$ exchanges the triples and reverses $a$.
Put $b=a^{-1}u$, $t=a^{-1}v$. Thus $ab=u$, $at=v$,
$b^{-1}t=uv$. The packet graph $Q$ has one edge per triple
matching, and its connectivity gives transitivity.

We test normal generation with arbitrary group labels on directed
edges of $Q$, inverse on reversal. Read products in traversal
order. Require product one on every alternating $u,v$ circuit,
reading just the $v$ steps. These are the first-return words
up to basing and inversion. The free group of $Q$ is the point
stabilizer by the free factor restrictions in the amalgam.
Equivalently one can erase transports inside a packet and use
one crossing for each matched triple, since the three choices
of slot differ by the common subgroup $\langle a\rangle$.
It suffices that all solutions are trivial after changes of frames
at the packets. These changes replace a label $g_{xy}$ by
$s_x^{-1}g_{xy}s_y$. They normalize any spanning tree to one,
and one can use the quotient group itself for the remaining labels.

## A starting table

Take $W=(\mathbb Z/4)^2$ with tokens $w_{ij}$, writing indices
modulo four. Use four further tokens $C_j$. For each $i,j$ put
$x=w_{ij},y=w_{i+1,j},z=w_{i,j+1},w=w_{i+1,j+1}$.
On the left use the following packets.
$$
\begin{array}{c|c|c}
 U_{ij} & (C_j,C_{j+1},z,w)&+\\
 V_{ij} & (C_j,x,z,w)&-\\
 X_{ij} & (C_j,x,y,w)&+
\end{array}
$$
On the right interchange the two coordinate directions, using
four new private tokens in place of the $C_j$. Index right
packets by the **original** square $(i,j)$, so that the first
direction in their table advances $j$. Pair identical triples.
The two triples of grid tokens in each square match $V$ to
the opposite $X$ and $X$ to the opposite $V$. The signs reverse
the order at each matching.

For clarity we check the group. On the left, normalize
$U_{ij},V_{ij},X_{ij}$ along this path in each square. The
remaining internal arrows, with their labels, are
$$
 \begin{array}{c|l}
 a_{ij}& U_{ij}\longrightarrow U_{i+1,j}\\
 b_{ij}& X_{ij}\longrightarrow V_{i+1,j}\\
 c_{ij}& U_{ij}\longrightarrow X_{i,j+1}.
 \end{array}
$$
This list and its transposed copy account for all nongrid
matchings. They also show connectivity. The return for
$C_j C_{j+1}$ says the product of $a_{ij}$ along $i$ is one.
The returns for $C_j w_{i+1,j+1}$ and $C_j w_{i+1,j}$ say,
respectively,
$$
      a_{ij}=b_{ij},\qquad
      c_{i,j-1} b_{ij}=a_{i,j-1} c_{i+1,j-1}.
$$
For example the latter compares two paths from $U_{i,j-1}$ to
$V_{i+1,j}$ through the indicated arrows and the normalized
links. Normalize all $a,b$ to one, leaving $c_{ij}=c_j$.
The right table leaves just the labels $r_i$ on its advances in
the $i$ direction.

The return for $xw$ equates the two left-to-right labels in a
square, say $z_{ij}$. The returns for $xz$ and $xy$ respectively
now give
$$
          z_{ij}=z_{i-1,j}r_{i-1},\qquad
          z_{ij}=c_{j-1}^{-1}z_{i,j-1}.
$$
For $xz$ the left path between the squares uses the horizontal
$b$ link, the right path the $r$ link. For $xy$ their roles
exchange. Hence the cyclic products of the $r_i$ and of the
$c_j$ are one. Normalize both lists to one, leaving just one
constant crossing, which a common frame change on the right
removes. This proves the required group test.

## Inserting two packets

At any stage keep a list of matched triples called the interface,
oriented from the left table to the right. For each pair of tokens
occurring in this list, its alternating circuit passes through
the two corresponding interface slots once each and in opposite
directions, with a path on each side between them. This holds in
the starting table for the two grid triples per square by the
three grid returns just used.

Take two interface triples $ABC,BCD$ with distinct $A,B,C,D$.
Add a packet $(A,B,C,D)$ on each side. Attach its two indicated
triples to the old triple ends on that side. Match $ABD,ACD$
between the new packets and use these in the interface instead.
On each side the interface orders traverse every shared pair
in opposite directions in its two triples. This follows in the
starting table from the signs on $V,X$. It gives a consistent
sign for the new packet on that side. The two new packets have
opposite signs, and the rule persists since the four exterior
pairs retain their directed orders and the two orders on $AD$
are opposite.

Here is the exact effect. Write $f,g$ for the two former
left-to-right crossings. The new pair $AD$ gives a digon, so
the two new central labels are equal, say $t$. Normalize the
two outside links on the $f$ route to one. Call the two outside
labels on the $g$ route $d,e$, directed along that route.
All four exterior pair slots $AB,AC,BD,CD$ follow their former
circuits with the substitutions
$$
                        f=t,\qquad g=dte .
$$
The old $BC$ word $P g R f^{-1}$, with $P,R$ the left and
right paths, is replaced by $P d$ and $e R$. Given the old
solution there is exactly one extension after this normalization,
$d=P^{-1},e=R^{-1},t=f$. Conversely the new equations give the
old ones. The interface property persists on the four exterior
pairs, and the new digon supplies it at $AD$.
In applying this rule we always use a fresh $AD$ on the interface,
even if the same tokens occur in earlier internal circuits.

## The two strips

Write grid tokens additively. At stage $t$ let the grid directions
be $u_t,v_t$ starting at $(1,0),(0,1)$. The interface triples are
$$
     (x,x+u_t,x+u_t+v_t),\qquad
     (x,x+v_t,x+u_t+v_t),\qquad x\in W .
$$
For every $x$ insert the two packets above with tuple
$$
             (x,\ x+v_t,\ x+u_t+v_t,\ x+u_t+2v_t).
$$
The old triples used are the second at $x$ and the first at
$x+v_t$, so these steps use disjoint pairs and exhaust the list.
The new triples give the next list with
$(u_{t+1},v_{t+1})=(v_t,u_t+v_t)$. Each direction pair is a
basis modulo four. In these coordinates the new diagonal has
direction $(1,2)$, distinct up to sign from all old directions.
It has order four, so its translated unoriented pairs are also
distinct. This justifies the freshness condition even within a
stage. Induction proves normal generation for every $L$.

On each side the new packets are indexed $(t,x)$,
$0\le t<L$. Between consecutive levels the two neighbours
above $(t,x)$ are
$$
                 (t+1,x),\quad (t+1,x+h_t),
                 \qquad h_t=-v_{t+1}.
$$
Indeed the two new triples at $x$ are used by the next insertions
at $x$ and $x-v_{t+1}$. In particular $h_{t+2}=h_t+h_{t+1}$
and consecutive $h$'s are a basis of $W$. The only connections
outside these two strips are at their ends.

## Short cycles force full nodes

Inside a strip every simple cycle of length at most six is a
hexagon between levels $t$ and $t+3$. To see this, the range of
levels is at most three. Range one requires length eight since
$h_t$ has order four. At range two follow the visits to the
middle level. Each excursion to the adjacent level and back
moves by $\pm h_t$ or $\pm h_{t+1}$ according to the side.
At most three excursions cannot close using both independent
directions. At range three the cycle goes monotonically up and
then down. The two upward readings of its halves give equal sums
of subsets of $h_t,h_{t+1},h_{t+2}$. By independence modulo
four the only distinct possibilities are
$$
                       h_t+h_{t+1}=h_{t+2}.
$$
Thus there is exactly one such hexagon per starting position.

There are at most $N$ of these hexagons in the two strips.
At each node at least three levels from either end the six
turns are on six different such hexagons. One starts there and
one ends there. Those starting one level lower give the two
through turns using equal choices of shift on the incoming
and outgoing steps, and those starting two levels lower give
the two unequal choices. Translation gives each once.

Of the $r$ chosen nonzero circulations let $k$ be the number
that are not individual strip hexagons. At most $O(1)$ of
these meet an end level or the starting table, since the
number of these nodes is bounded independently of $L$ and at
most six circulations visit any node. Every other one has
weight at least seven, by decomposition into simple cycles
and the short-cycle result. The sum of weights is at most
$6N$ since there are $2N$ edges. Therefore
$$
              6r+k\le6N+O(1),\qquad
              k\le6(N+1-r)+O(1).
$$
The selected individual hexagons are distinct by independence.
At most $N-(r-k)$ are missing. Every interior node with all six
of its hexagons present already uses the full load on all four
ends, in exactly the forbidden six-coordinate pattern. A missing
hexagon can exempt at most six nodes. Thus
$$
          z\ge N-O(1)-6(N-r+k),
$$
which proves (1). This argument allows arbitrary binary
circulations, even disconnected ones. It does not obstruct a
decoder which can process long chains of full nodes together.

[Checks of the factor actions, nonabelian return elimination,
short cycles and turns](verify_hexagon_strips.py)
