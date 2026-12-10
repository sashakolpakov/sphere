# Factorial growth from bounded transfers on a fixed ribbon surface

For every sufficiently large $d$, there is one oriented surface with an ordered output circle, built from $O(Hd)$ disks and bands, where $H=2^{d+1}$. On this same surface, disjoint arcs realize **at least $2^{Hd/96-O(H)}$ anonymous perfect matchings of $2H$ cyclically ordered sites**. An optional unit of circulation around each of a fixed set of squares gives a distinct permutation of $H$ tokens. The record survives forgetting all wire names. A second choice of parameters realizes at least

$$
                         2^{(1/4-\log_2(129)/64)Hd-O(H)}
$$

different anonymous cyclic partitions with at most $69H$ sites. **Every colour occurs at most 69 times.** The count allows the run lengths, all wire names, the root and the orientation to be forgotten. Each record comes from integer transfers of just one, two or three tokens. The transfer pattern is recoverable even though the net change of stock at each wire at the end of every block of 64 stages is prescribed in advance.

Thus the logarithm of the count is of order $H\log H$ at linear terminal count and bounded multiplicity. The original surface and its ordinary sphere host have size $O(Hd)$ before the data are drawn. Obtaining actual sphere triangulations of size $o(Hd)$ on $2^{\Omega(Hd)}$ of these records is the remaining geometric question.

## The ordered transfer graph

Take one wire for every binary string $x=(x_0,\ldots,x_d)$. At stage $j=0,\ldots,d-1$, join wires that agree outside $(j,j+1)$ and have the bit pairs $10$ and $01$ in that order of coordinates. Direct the edge from $10$ to $01$. The $H/4$ edges at any stage are disjoint. Write $K=Hd/4$ for the total number of gates. This is the positive adjacent-bit network underlying the [two-half-packet construction](threading-slit-ports-for-sparse-interval-exchanges.md). Here we use a single ordered stack on each wire. Its size may vary during a stage block.

A stack starts with $m$ tokens of its own wire colour. At gate $e:u\to v$, move the first $\delta_e$ tokens of $u$ to the front of $v$, preserving their order. Across successive incident gates at one wire its role alternates between receiving and giving. This follows because the changes of bit along a binary string alternate between rises and falls. In particular, for constant gate amount $a$, the cumulative change after stages $0$ through $j$ is exactly $a(x_{j+1}-x_0)$.

## Two tokens per colour and independent commuting squares

Start each wire with two tokens and put one unit on every gate. Use the complete three-stage blocks starting at $j=1,4,7,\ldots$ with $j+2<d$. In each block the swaps at stages $j$ and $j+2$ use disjoint pairs of bit positions and commute. Fix the bits outside these four positions with $x_0=0$. The four strings for which both pairs are mixed form a square. There are $H/32$ such squares per block.

Read each mixed bit pair as state 0 for $10$ and state 1 for $01$. The four gate orientations on a square are those of $\{0,1\}^2$ in the increasing directions. Independently on every square choose either the baseline or the following correction. Add one along the path $(0,0),(1,0),(1,1)$ and subtract one along $(0,0),(0,1),(1,1)$. The corrected transfers have sizes 0, 1 or 2. The signed divergence vanishes at all four vertices. After the first involved stage its partial value is $-1$ or $+1$ at each vertex, the intervening stage leaves it unchanged, and the last stage cancels it. Distinct squares in one block have disjoint vertices. Consecutive blocks return to their baseline stocks before the next block begins.

On the wires with $x_0=0$ the baseline stock is at least 2 and the perturbation costs at most one. On wires with $x_0=1$ there is no correction and the baseline stock is at least one. Thus the original bottom token on every wire survives. The final stock is $2+x_d-x_0$. Remove its bottom token and concatenate the rows. There is exactly one remaining token of each original colour, so the result is a permutation $\pi$ on the $H$ wire names.

From $\pi$ alone, split its list at the known row lengths $1+x_d-x_0$, including the empty rows, and append the named anchor $x$ to row $x$. Reverse the gates. At stage $j$, every token on a pre-gate wire has its original bit $j+1$ equal to that of its wire, since no earlier swap can change that bit. In the post-gate receiver the maximal prefix with bit $j+1=0$ therefore came from the donor, and the remaining stack has bit $j+1=1$. Return that exact prefix. The rule also recognizes a zero transfer. Reversal reads every square choice without a cancellation or a guessed chronology. There are exactly

$$
            2^{\,H\lfloor(d-1)/3\rfloor/32}
$$

numbered permutations in this construction, for $d\ge4$. In the full $2H$-site output word, after erasing all names the two occurrences of each colour give a perfect matching. Given the root and orientation of the circle, the row lengths are known and the mate of the last token in each row gets its name from that row. Hence any dihedral matching has at most $4H$ numbered readings.

Equivalently let $a$ be the full cycle and $b$ the matching involution on $n=2H$ points. This gives at least $2^{(n\log_2 n)/192-O(n)}$ conjugacy classes of index-$n$ subgroups of $\mathbb Z*C_2$ from this particular flow, with $b$ fixed-point-free. The argument is at the level of the actual generator-labelled Schreier graphs: an action isomorphism must respect the cyclic order of $a$ and the pairs of $b$. Conversely a rooted transitive graph specifies its stabilizer and changing the root conjugates it.

Even the unperturbed permutation is cheap at the terminals. Regard the non-anchor tokens on wires with $x_0=0$ as stationary. On wires with $x_0=1$ regard them as travelling. Just before stage $j$ each wire with $x_j=1$ has one travelling token at the front, and a stationary token is present exactly on wires with $x_0=0$. A $10\to01$ gate moves the traveller, while equal bits require no move. Thus the initial leading 1 of a travelling address moves across the other bits by a cyclic bit rotation. The stationary tokens keep their addresses. Separating the two classes, doing one rectangular transpose for the travelling addresses, and interleaving the two ordered output classes gives a linear-size prepared port for the baseline. Paying for every optional square separately still has order $Hd$.

Each square choice also has a small exact permutation description. Number the four local bits as an integer $i$ with the first stage bit least significant. At the start of the block on its $x_0=0$ wires, write $P_i$ for the last movable slot in row $i$ and $T_i$ for the additional front slot when $i$ is odd. These denote the current slot occupants, including after earlier perturbations. Follow the three transfers on the six local rows of Hamming weight two. Relative to the baseline, the only changes are the following four entries.

| Output movable slot | Baseline occupant | Corrected occupant |
|---|---|---|
| Front of row 5 | $P_5$ | $T_3$ |
| Front of row 9 | $T_3$ | $T_9$ |
| Last movable slot of row 10 | $P_{10}$ | $P_5$ |
| Front of row 12 | $T_9$ | $P_{10}$ |

This is a single 4-cycle. For example the first stage sends both front movable slots of row 5 to row 6 instead of just one, and sends no token from row 9 to row 10. The ordinary middle stage and the corrected transfers at the final stage give the table. Different square options within one block use disjoint six-row sets. The permutations above are therefore products of explicit optional disjoint 4-cycles in each block, interspersed with the fixed baseline maps.

## Larger alphabets of integer gate values

Partition the stages into consecutive blocks of at most $b$. In each block with $E$ edges, independently give every edge an auxiliary value $z_e\in\{0,\ldots,D\}$. At each vertex take the sum of its incoming values minus its outgoing values. The resulting vector has at most $(2bD+1)^H$ possibilities because every wire has at most $b$ incidences. Choose a largest fibre of this map and fix one member $z^0$ of that fibre. For any member $z$ set

$$
                \eta_e=z_e-z^0_e,\qquad \delta_e=2D+\eta_e.
$$

The difference has zero net change at every wire in the block. It can be a signed circulation even though the original gate orientation has no directed cycles. Different $z$ give different integer transfers, all in $[D,3D]$. Independent block choices give at least

$$
                   \frac{(D+1)^K}{(2bD+1)^{H\lceil d/b\rceil}}
$$

arrays. This is just the fibre count for the integer incidence matrix. It introduces no division by orders of processing witnesses.

At all stage boundaries the actual stock lies within $(b+2)D$ of its initial value. The constant part contributes $2D(x_{j+1}-x_0)$, the completed circulation blocks contribute zero, and an unfinished block contributes at most $bD$ in absolute value. Take $m>(b+2)D$. Every prescribed transfer is possible: the computed post-transfer stock of each donor is positive, and the gates within one stage are disjoint. Since withdrawals always remove a prefix, **the last original token of each wire never leaves it**. The final stock of wire $x$ is the known number $m+2D(x_d-x_0)$.

### Inverting the output and erasing the labels

Read the final stacks in numerical wire order. With the original colour names, reverse the gates in decreasing stage order. Immediately before stage $j$, a token on wire $x$ has original colour bit $j+1$ equal to $x_{j+1}$: earlier swaps never touch that bit. The post-gate receiver therefore consists of one front segment whose colours have bit $j+1=0$, followed by its old stack whose colours have bit $j+1=1$. This recovers the cut and the two old stacks with their internal orders. Induction recovers the entire array.

Concatenate all rows and contract each maximal monochromatic cyclic run to one site. Inside stacks the total run count starts at $H$ and increases by at most one per gate, because only the donor's cut can split an old run. Concatenation and cyclic contraction can only reduce this number. To bound the fibre of an anonymous contracted partition, choose its root and orientation and expand its $r$ runs to positive lengths totalling $n=mH$. Split at the **known** row lengths. In every valid expansion the final colour in row $x$ must be the colour originally named $x$. These bottom tokens fix the complete naming. At most $2n\binom{n-1}{r-1}$ named arrays expand from a single partition, including the choice of cyclic origin within the expanded word. There is no factorial loss from renaming the $H$ wires.

For $b=64$, $D=1$ and $m=69$, the loss just displayed has logarithm $O(H)$. Substitution in the fibre count proves the bound at the top. Its coefficient is positive since $\log_2(129)<8<16$. Each original colour has exactly 69 tokens before contraction. By pigeonholing the number of sites, the same logarithmic order occurs at one common size between $H$ and $69H$.

### The associated subgroups

There is also a fixed two-generator group for all $d$. On the $n=69H$ sites *before* contraction, let $a$ advance around the oriented final circle and let $b$ advance to the next occurrence of the same colour around that circle. Thus $a$ is a full cycle and all cycles of $b$ have length exactly 69. These permutations define a transitive action of $\mathbb Z*C_{69}=\langle a,b\mid b^{69}=1\rangle$. Isomorphism of the generator-labelled Schreier graphs is simultaneous conjugacy of the two permutations. It determines the cyclic partition by the $a$ order and the $b$ orbits. Cyclic rotation and forgetting orientation were already allowed in the counting bound. Conversely, choosing a base site gives its stabilizer of index $n$, and moving the base site conjugates the stabilizer. Thus this specific bounded-transfer construction supplies at least

$$
             2^{((1/4-\log_2(129)/64)/69)\,n\log_2 n-O(n)}
$$

subgroup conjugacy classes on this subsequence of indices. This inverse is also valid without knowing which array produced an action. A Schreier graph here records the partition. Its appearance as a finite marking of a small sphere still requires the geometric realization.

One can instead take $b=\lceil\log d\rceil$, $D=\lfloor d/(8b)\rfloor$ and $m=d$ for large $d$. The stock bound still holds. The log count is now $(1-o(1))K\log d$ even after contraction, since the total number $dH$ of original sites is $4K$. The two parameter regimes keep different features cheap. The fixed-capacity regime permits only three gate amounts and has a factorial-order population in the number of sites.

## One surface for the entire family

Start with a rectangle for each wire. Its input and output rows lie on its bottom and top edges. Put every incident gate mouth on its left side in increasing chronological order. For each gate, attach an orientable rectangular band between its two mouths. These rotations, band attachments and the order of the rows are fixed for $d$.

Here is a direct drawing of the trajectories in the vertex disks. Measure a token's depth from the **back** of its stack. Between operations and through any operation in which it stays, its depth is constant. Draw time vertically and draw the opposite side of a wire disk as the graph of its current stack height, with a horizontal step at each change. Take the tokens at half-integer depths. At an outward or inward step precisely the transferred tokens meet its horizontal boundary interval. The stepped polygon is a disk and sends the steps to the chronological mouths by a boundary-order-preserving parametrization. Old and new stacks have positive length throughout. At a donor the sites on its step occur in the reverse induced boundary order from the corresponding sites on the receiver's step. Joining equal positions across an orientable band therefore gives disjoint arcs. Each token lies on an interval from an initial row to a final row, since time increases through every step. No compatibility of numerical heights between two different wires is required.

Reserve two short free intervals bracketing every output row. Attach one extra band from the interval after row $i$ to the interval before row $i+1$ cyclically, using the coherent boundary orientations. One long side of each band continues the oriented traversal of the output rows. Those sides together with the row intervals now form one boundary component reading the prescribed cyclic word. The remaining old boundary pieces lie on its other side in the boundary tracing. The union is connected, including the wire components of different Hamming weights. Its disk and band inventory is $O(H+K)$.

Retain one trajectory for each contracted output run. Join the retained input endpoints of each colour in order along its own input row, using disjoint chains slightly inside the disk if needed. This gives a forest with the required anonymous partition on the output circle. Other boundary components may be capped by disks in the *abstract surface*. After forgetting the gate spine, the abstract marked surface has a triangulation of size $O(H+K+r)$. Cut along a regular neighbourhood of the forest and the output circle. Their neighbourhoods take $O(H+r)$ cells. Triangulate each complementary orientable surface with its prescribed boundary subdivisions using $O(1+\text{genus}+\text{boundary length})$ triangles, for example by a polygon presentation and a boundary collar. The sum of the genera and of the number of components is $O(H+K+r)$ by the original band inventory and the size of the cut graph.

For an ordinary ambient realization, the fixed wire scaffold gives a ball with actual side sockets and ordered ends. One can run the stack trajectories in it, filling every gate by its ordered product bundle, and joining the readout along the output boundary outside the wire balls. Charging each actual transfer gives $O(Hd+mH+\sum_e\delta_e)$ tetrahedra: every time a token stays on its wire it remains at the same back depth in the stepped disk, and every transferred site creates just one additional in-wire segment. The chronological socket collar and ball filling are as in the [slit port construction](threading-slit-ports-for-sparse-interval-exchanges.md#keeping-the-actual-exterior). In the bounded-capacity regime all the resulting spheres have $O(Hd)$ tetrahedra. Alternatively, with capacity bounded by an absolute constant one can cable each wire segment directly and install a constant-size prepared transfer port at every gate. The input colour stars and boundary readout survive capping the ball.

The entire fixed chronological ribbon, including its actual output circle, can also be realized as a page of a positive open book of $S^3$ with $O(Hd)$ tetrahedra. The even output edges flip bit zero, giving a spanning tree and three-edge commuting-square insertion paths in the graph of strict partitions. The odd output edges then have total insertion length $3H/2-2$. This construction pays for the surrounding manifold and keeps the other boundary components as binding. [Page construction and registration costs](chronological-stack-ribbon-as-a-sphere-page.md)

The cheap adaptive *surface* triangulation alone does not rechart both sides of an embedded positive-genus surface in $S^3$. Deleting the gate spine saves the cost of maintaining a separate chart for every passage only if the surrounding three-dimensional pieces can accept the resulting boundary triangulation. In particular, the preceding $O(Hd)$ sphere constructions retain a whole gate scaffold, already of the same order as the logarithm of the factorial family. A sublinear charge in the **number of gates** is required in the bounded-capacity regime.

For the larger-alphabet divergence fibre, a punctured-disk routing now moves whole prefixes. Its spheres have $O(K\log d)$ tetrahedra for $\exp((1-o(1))K\log d)$ contracted records. On the two-token source, normalization isolates a single middle weight with factorial-order multiplicity and the stable weight-grading port costs $O(H)$. [Whole-prefix routing](routing-clock-prefixes-by-their-next-cut.md) · [Exact weight-layer counts and grading](weight-layer-ports-for-bounded-clock-four-cycles.md)

Each independent square also admits all thresholds from zero through $D$ with stock $D+1$. Taking $D=d$ gives an explicit product family, with a bounded loss from anonymous contraction at the logarithmic scale in the count. In the binary source, grouping by the unaffected outer three-bit blocks gives a second linear-size port decomposition. [Integer square thresholds](scaled-square-circulations-and-four-packet-thresholds.md) · [Fixed outer blocks](fixed-outer-blocks-in-the-normalized-clock.md)

The [integer-flow verifier](verify_clock_flow_ribbon.py) independently traces the stacks in both directions, checks small exact divergence fibres, and tests loss of the names and run lengths. Finite tests concern the permutations and the multiplicities. The geometric statements use the disk, band and ball constructions above.
