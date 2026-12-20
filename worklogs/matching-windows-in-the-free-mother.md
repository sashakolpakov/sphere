# Matching windows of arbitrary length in the free mother

Permutations act rightmost first. Fix a transitive pair $Q,\sigma$ on
$n\ge 1$ names with
$$
 Q^2=1,\qquad c(Q)+c(\sigma)+c(\sigma Q)=n+2.
$$
Here $c$ counts cycles, including fixed points. Choose an involution
$V$ and, on each joint orbit $D$ of $Q,V$, an integer $\ell_D\ge2$.
Use $\ell_i$ for the length chosen on the orbit containing $i$. Set $A=QV$
and require
$$
 K i=Q A^{\ell_i}i=\sigma^{-1}V\sigma i.                          \tag{1}
$$
Use one letter for each two-cycle of $V$, with $x_{Vi}=x_i^{-1}$,
and set $x_i=1$ at its fixed points. Impose
$$
 x_{\sigma i}=W_i,\qquad
 W_i=x_i x_{Ai}\cdots x_{A^{\ell_i-1}i}.                            \tag{2}
$$
A pass means this group is trivial. Let $H(n,h)$ be the maximum
number of passing choices of $V$ and lengths on one fixed pair, for
$$
                       h=\sum_D\ell_D .
$$
For an absolute constant $C$,
$$
 H(n,h)\le C^{n+h}\sum_{j=1}^{6(n+h)} S_{4j},\qquad
 S_N\le C^N \max_{360N\le n<420N,\ h\le2n} H(n,h).                 \tag{3}
$$
In particular one can use arbitrarily long windows while paying for
the length just once per joint orbit. The first estimate also holds
for all $Q,\sigma$ together up to joint relabelling.

For the second estimate take $Q=Y$, $\sigma=Z^{-1}$ and $V=B$ in the
[universal matching equation](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
At length two, (1) is $V Q V=Z V Z^{-1}$. At $i=Zj$ the right
side of (2) is $x_{Zj} x_{VZVj}=x_{Zj} x_{ZVj}^{-1}$, exactly the
signed pair relation there. The fixed pair is plane by the transitive
common-prefix calculation. The number of possible $h$ at these
lengths is at most $2n$, absorbed into the exponential factor.
Length four also gives the
[fourth-power clock](five-occurrences-and-the-fourth-power-clock.md#one-plane-pair-and-a-fourth-power).

## One walk per orbit of K

We use the [arbitrary walk transfer in the free mother](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles).
For clarity, a signed occurrence traverses an edge from its starting
end to its finishing end. At each vertex the edge ends form the
vertices of a local graph. A turn between successive traversals joins
the finishing end of the first to the starting end of the next.
Occurrence orders at opposite ends of an edge must be opposite.
Connected plane local graphs and triviality after a spanning tree is
pinned suffice. At total length $j$, there are at most $48$ readings
per output counted by $S_{4j}$ before extra marks.

Use a central vertex. Its edge ends are the names $i$. A pair $i,Vi$
specifies one loop and $x_i$ starts at end $i$. At each $V$ fixed
name take a separate edge from the central vertex to a new leaf.
Its token is an out-and-back traversal, of length two, even in the
output. These edges form the spanning tree.

Write $L=\ell_i$ within a joint orbit. Since $VAV=A^{-1}$ and
$K=VA^{L-1}$ there,
$$
                  A^j K i= V A^{L-1-j}i .
$$
Thus starting the window at $Ki$ reads the inverse word, including
the reversal of the leaf detours, and the output also inverts by
(1). Keep one walk per $K$ orbit, reading $W_i$ then the inverse
output. For a fixed point the output is a leaf detour, and the
window cancels in reflected pairs with a leaf detour at its middle
if its length is odd. Keep this whole walk.

Here are the precise orders, including repeated occurrences in these
freely trivial walks. At central end $i$ use the cyclic list
$$
                         -1,0,1,\ldots,L-1 .
$$
The output index $-1$ is independent of the length at this end.
Before duplicating ports, the two involutions $E$ (edge step)
and $B$ (turn) are specified by
$$
\begin{array}{ll}
 E(i,-1)=(Vi,-1), & E(i,j)=(Vi,L-1-j)\quad(0\le j<L),\\
 B(i,0)=(\sigma i,-1), & B(i,j)=(Qi,L-j)\quad(1\le j<L).
\end{array}                                                        \tag{4}
$$
The first rule for $B$ also prescribes the reverse of that turn.
From $(i,0)$ alternating $E,B$ visits $(A^j i,j)$ before window
step $j$. At the last step $E$ reaches $(Ki,0)$, so $B$ takes
us to $(\sigma Ki,-1)$. The output edge step goes to
$(\sigma i,-1)$, and the next turn returns to $(i,0)$.

At $(i,j)$ with $j\ge0$ use two adjacent copies when $A^{-j}i$ is
$K$ fixed, one otherwise. At $(i,-1)$ use two when $Vi=i$, one
otherwise. Both steps preserve multiplicity. Map copies in reversed
order under **both** steps, including at fixed ports, where the two
copies are exchanged. Every fixed port indeed has multiplicity two.
For $E$ this follows from reflection at the middle token or from a
fixed output. For $B$ it follows from a reflected gap at $j=L/2$
with $Qi=i$. Both occurrences of a doubled window position reach
the next position in their original copy order.

To see coverage directly, for a nonfixed $K$ pair the two reflected
readings use disjoint starting ports, and the finishing ports of one
are the starting ports of the other. They give a single walk. For a
fixed $K$ name start at copy zero. Every $BE$ step, first edge
then turn, restores the copy index. Thus all starting ports are
copy zero and all finishing ports are copy one. Reflection accounts
for every port in both copies. In both cases $E$ pairs the starting
and finishing ports. For a leaf token interpret this pairing as a
turn at the leaf, through the two occurrences of its edge.

## The two rotation checks

At opposite ends of a loop, $E$ takes the output to the output
and reverses the other positions, reversing the copies as well.
At a leaf use the reverse of the order at the central end. Its
turns pair the two adjacent output ports, then pair the other ports
by reflection of their linear list. This is a noncrossing matching
at one vertex and has plane equality.

For the central turns, at each $Q$ fixed site the indices $1$ through
$L-1$ pair by reflection within a linear interval. Delete those nested
loops successively, starting at the middle. At a $Q$ pair the same
indices form a parallel bundle in opposite orders. Keep one link.
Also reduce each doubled $0$ to $-1$ link to one. These reductions
preserve plane equality. An adjacent loop or a duplicate with
opposite orders removes one edge and one face, including for links
whose ends are at the same site.

The remaining rotation at $i$ consists of the incoming and outgoing
$\sigma$ ports followed by a $Q$ port only if $Qi\ne i$. It is
connected by transitivity. Following a turn and then rotation returns
on outgoing ports by $\sigma$, and on incoming ports by
$Q\sigma^{-1}$, through the $Q$ port when present. The face count
is $c(\sigma)+c(\sigma Q)$. There are $n$ vertices and
$n+(n-c(Q))$ links. The assumed equality proves planarity.

## Compression with both readings present

On each joint orbit of size $m$, $A$ has either one cycle preserved
by $V$, or two cycles exchanged by $V$. Indeed $A,V$ generate the
action there, and $V$ reverses $A$. In the two-cycle case pick one
period as the forward list and split it into blocks of length $L$
and a possible shorter last block. Give the other period the
reflected cuts, with inverse letters in reverse order.

On a single cycle $V$ acts by $j\mapsto b-j$ on positions modulo
$m$. Use every fixed site as a singleton and cut at every fixed gap
($Vi=Ai$ at the preceding position). There are two reflection
centres, counted as sites or gaps, including when $m=1,2$.
The remaining two arcs are exchanged by reflection and can be
empty. Partition one arc into blocks of length $L$ with a possible
shorter last block and mirror the partition on the other arc.
In either case there is one forward representative per nonfixed
$V$ pair. Orient each such edge by this representative.

A window meets each successive block visit in a prefix, a proper
suffix or a whole block. Take repeated visits separately. Use the
[two ordered sweeps](charging-the-two-signed-runs-once-per-cycle.md#two-sweeps-on-each-cycle)
on every forward block of length at least two, including the
inverse readings of its mirror blocks in the same substitutions.
A whole block counts as a prefix in the forward reading.
In particular a partial prefix on the mirror is treated as an
inverse proper suffix. No substitution involves a leaf or crosses
a block boundary.

For details, number positions inside a forward block from $1$ to
$b$. Index uses at a forward letter by its window position from $1$
to $L$ using (4) shifted by one. Each index is a group of one or two
consecutive occurrences. This includes occurrences in the inverse
direction by using the opposite end of their edge. Along a forward
block, consecutive letters used at successive indices have the same
multiplicity and their copies match in order, by the two reversals
in (4). A reflected middle turn never joins a block to itself since
the two types of reflection centres have been cut out.

At letter $k=2,\ldots,b$ compress the prefix through $k$.
The selected groups there are $k,\ldots,L$. At the preceding
prefix the groups at its last letter are $k-1,\ldots,L-1$,
omitting its last group. Now the unused groups at letter $k$
are $1,\ldots,k-1$. For $k=b-1,\ldots,2$ compress the suffix
starting at $k$. These groups match $2,\ldots,k$ on the following
suffix, indexed at its first letter. All lists are consecutive
and matched in order at the two forward sources. In each operation
the letters are distinct and no two selected occurrences overlap.

Thus the [ordered substitution](charging-the-two-signed-runs-once-per-cycle.md#a-substitution-on-the-ordered-occurrences)
applies. Replace $xy$ and the selected inverse readings by $z$ and
its inverse, adding $xy z^{-1}$. The turns at the target of $x$ and
source of $y$ are consecutive in opposite orders, because the source
orders agree. The new source order uses the selected list followed
by the defining occurrence. This proves inductively the order
assertions, also for the doubled groups. Each operation preserves
the group and the connected plane condition.

## Cost and inverse

On the orbit let $f$ count the $V$ fixed sites. We have $f\le2$.
The number of periodic cuts across all its $A$ cycles is at most
$m/L+2+f$. Across **all** $m$ directed windows the number of block
pieces is $m$ plus $L-1$ per cut, counting repeated crossings.
Each retained walk uses just one directed window. An additional
edge use for each leaf detour costs at most $fL$ across these
windows. Thus the total window cost is at most $2m+6L$.
Across all orbits with $F$ fixed sites of $V$, outputs cost
$(n+3F)/2$ since $K$ and $V$ are conjugate. There are at most two
definitions per forward site, of total length at most $3(n-F)$.
The complete length is at most $6(n+h)$.

Mark the central vertex, original edges, directed definitions with
their new edges, and main walks with starts and directions. All
cost at most exponentially many choices in the printed length.
Definitions are acyclic and expand without recording a substitution
schedule. In an expanded main walk read each leaf detour as one
token. The last token is the inverse output and the rest form the
window. A loop has two directed names exchanged by $V$, and each
leaf supplies one fixed name. Use both readings, reversing and
inverting the window and output together. The starts then run over
all names, twice at a fixed $K$ name. At start $i$ the second token
gives $Ai$, the output gives $\sigma i$, and the length gives
$\ell_i$. Thus $Q=AV$ is recovered too. Identifying the recovered
pair with a given named pair costs at most $n$ choices by transitivity.
The walk transfer and the exponential mark bound prove (3).

[Checks of unfolded ports, plane rotations, compression and recovery](verify_matching_windows.py)
