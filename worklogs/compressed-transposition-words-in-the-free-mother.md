# Compressed transposition words in the free mother

Use the free mother $F(t,p,q)$ with the six returns
$t,p,q,pt,qt,qp^{-1}$. There is a test with a new free letter
per transposition, and a cost given by a weighted spanning tree.
In particular a site that keeps its partner costs nothing for the
intervening time steps.

## Input and group test

Let $S$ be the successor cycle on $n$ names. Start with a permutation
$P_0$ and do $b$ switches
$$
                 P_s=P_{s-1}(i_s\, j_s),\qquad i_s<j_s.
$$
Require $c(P)+c(SP)=n+1$ at the two endpoints. These are precisely
the prefixes of $S^{-1}$. At every time use the two lists of cycles
of $P_s,SP_s$. Start with $x_i(0)=1$. At a switch introduce a fresh
free generator $z_s$ and make the only two changes
$$
             x_i'=x_i z_s,\qquad x_j'=x_j z_s^{-1}.           \tag{1}
$$
Impose the ordered product of the current $x$'s on each cycle
in either list, at every time, equal to one. Call the resulting
group $H$. All calculations use ordinary free group words.

For counting retain $P_0$ and the ordered list of partners in
switches at each name. This is the transposition word up to
commutation of disjoint switches. Indeed the $k$th exchange
between a given pair is identified from either name. The local
orders specify a partial order, and linear extensions differ by
commuting adjacent incomparable events. We require one successful
representative per class. There is no assumption that intermediate
products survive commuting switches.

## A weighted graph on the switches

Make two vertices per switch, one for each list, and two more
vertices $0,*$ shared by the lists. A cycle is a single edge from
its creation to its destruction, of weight its length. Use $0$
for initial cycles and $*$ for terminal ones. A cycle is destroyed
if the switch touches a name in it. Hence its word stays unchanged
along its edge. The graph is connected by following edges
backwards. It has $2b+2$ vertices and $3b+n+1$ edges.

Take the path from $0$ to $*$ of the cycles containing name 1
in the **second** list. Choose a maximum weight spanning tree
containing this path. Let $w$ be the sum of weights **outside**
the tree.

Retain just these $b+n$ non-tree products, allowing $x_i(0)$
temporarily as $n$ additional free generators. The quotient is
unchanged. In fact at an endpoint any one of its products follows
from the others and they force every current $x_i=1$. The
incidence graph with a vertex for each cycle, an edge $i$ between
its two cycles, is connected by $S$ and has $n+1$ vertices. Eliminate
leaves toward the omitted product. At a switch vertex any two
incident products imply the third. For example on splitting
$(i\,A\,j\,B)$ the three words are
$$
                   x_i A x_j B,\qquad x_i z_s B,\qquad
                   x_j z_s^{-1} A
$$
where strings denote products. Reverse (1) for a merge. Now peel
the omitted tree from its leaves. This recovers every product,
including all initial units.

The graph also gives the least possible total weight among subsets
of these cycle occurrences avoiding the indicated path and giving
the trivial group, when $H=1$ and the initial letters are free.
Indeed over $\mathbb F_2$ each vertex gives a dependency among
its incident rows by (1), including at the endpoints. These
dependencies have dimension $2b+1$ by connectivity. Full rank
$b+n$ makes them all dependencies. If the omitted edges contain
a circuit, the incident dependencies restricted to those edges
have rank less than the number of those edges. Hence the retained
rows cannot have full rank. A forest containing the path extends
to a spanning tree containing it.

## Transfer with no charge for elapsed time

Write $U=(O_1,E_1,\ldots,O_n,E_n)$ and take the matching
$D_s O_i=E_{P_s i}$ at each time, with the reverse matches understood.
For each site compress a maximal interval of constant partner to one
position. The partner has the identical interval. Pair these positions
by $\lambda$. There are exactly
$$
                            r=2n+4b
$$
positions. List them site by site from $E_n$ down to $O_1$ in
reverse $U$ order, chronologically within each site. Give an odd
position the letter $x_i(s)$ and its partner the inverse, with
one free generator per pair for now.

Use the [single vertex signed walks](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
as in the [two matching systems](one-fixed-noncrossing-involution-and-one-free-matching-in-the-mother.md).
At an end of a pair use the slot rotation
$$
              (L,\ \text{top slots},\ R,\ \text{bottom slots}).
$$
Match $L$ to $L$ and $R$ to $R$ across each pair. Join consecutive
positions by turns from $R$ to the next $L$. Close the two remaining
ends via two one-slot ends of one additional loop. Each change of
partner gives four internal gaps in the order, one on each affected
site. These form one alternating circuit at that switch. Starting
at the old odd position $i$ gives the word
$$
                x_i (x'_j)^{-1} x_j (x'_i)^{-1}.
$$
Writing $z_s=(x'_j)^{-1}x_j$ gives exactly (1), a reversible
elimination. The other gaps use only initial and terminal
positions. Their closed products are redundant since the cycle
relations force the endpoint units. The loop through the two
one-slot ends eliminates its fresh letter.

For the remaining slots take one time in the lifetime of
each retained cycle. The cycles of $UD_s$ give the second list
on the odd sites and the inverse first list on the even sites
with inverse letters. On every selected $UD_s$ cycle give each
of its sites $a$ a top slot at the position current at time $s$.
Match it across the loop to a bottom slot at $D_s a$, and turn
from there to the top slot at $UD_s a$. This gives exactly
the retained word or its inverse up to cyclic start. Order the
tops at each position by increasing time, and the bottoms by
decreasing time. The matching across each loop reverses the
rotation, even with empty lists.

The path of turns between the one-slot ends has one contour.
The unused tops are in position order, the unused bottoms in
reverse position order. Every remaining turn joins a top to
a bottom in the next site group. A turn from $O_1$ to $E_n$
would use the excluded path of cycles through name 1. Within
each group these turns preserve chronological order between
the two lists read forwards, hence they nest in the contour.
This proves the required plane equality for the rotation.
The number of occurrences is
$$
                         M=r+1+w .
$$
The signed walk reduction now gives size $4M$ for every $H=1$.

## Counting

For fixed $M$ let $A_M$ count the distinct records above admitting
such a representative. There is an absolute constant $C$ with
$$
                           A_M\le C^M S_{4M}.                 \tag{2}
$$
Indeed the mother action recovers the signed walks up to at most
48 readings. Mark slot types, the start and site breaks with a
fixed palette. This reads the positions and their paired intervals
in order, hence $P_0$. To recover switches, each internal gap at
an odd site has an alternating circuit with exactly one other
odd-site gap. Its name is the switch partner. Reading in order
gives each list of partners, proving (2). Thus a sufficient
lower-bound target is unbounded log count of these records per
$n+b+w$. The coefficient of $b$ in the number of positions is
four regardless of $n$.

[Verification of compression, rotation, words and tree deletion](verify_compressed_transposition_words.py)
