# First returns on arbitrary subsets of the repaired cyclic channels

For the [cyclic-channel construction](three-site-repair-for-overlapping-cyclic-channel-returns.md), retain **any** $h$ sites on the two banks. Up to simultaneous renaming, all triples of first returns of $B',s',fs'$ obtained in this way, over all packet counts, channel depths, admissible packet orders, shifts, repair sites and masks, number at most $C^h$ for an absolute $C$ and $h\ge1$. This bound also holds before the three-site repair. No planarity assumption on the restricted triple enters the count.

Even if the restricted triple is planar and a compatible numerical clock is supplied, the resulting successful registered wheel rows have exponential inventory at size $h$. Thus the two long cycles of the construction do not retain a superexponential number of packet orders after simultaneous first returns on $O(k)$ sites, including masks that follow intermediate return cycles.

## Coordinates on the single permutation orbit

Use the original hypotheses that the packet successor with shifts $K$ is a full $kd$-cycle, that the sum of the shifts is one modulo $d$, and that its first return to the zero-phase sites is the prescribed reverse numerical packet cycle. Choose an origin and identify the common coordinate set of the two banks with $\mathbb Z/(kd)$ by following $K$. Write $R_x,P_x$ for the two bank sites over $x$. A step of $K$ adds one. A phase increment at a fixed packet adds $k$, because $K^k$ makes one whole packet lap. Let $Z$ be the set of coordinates at phase zero. Its forward cyclic order is the prescribed zero-site order.

Before the repair the three rows now have the following description.

* The transpositions of $s$ are $R_x\leftrightarrow P_{x+1}$.
* The transpositions of $fs$ away from $Z$ are $R_x\leftrightarrow P_{x+1-k}$ for $x\notin Z$. Its one remaining cycle visits $R_z,P_{z+1-k}$ in that order for each $z\in Z$, taking the $z$'s in **reverse** cyclic order. Indeed the next root after those two steps is the next numerical packet at phase zero.
* On the private bank $B$ runs backward in cyclic order. On the root bank it runs forward separately on each half-open interval $[z,\operatorname{succ}_Z(z))$, cyclically closing that interval. This is the first-return condition: the root action is $g^{-1}K$ and $g^{-1}$ sends each zero to the preceding zero in $K$-order.

In particular the only comparisons needed between the order used by the private packet word and the order used by the numerical root zeroes are translations of one cyclically ordered set, tests of membership in $Z$, and cuts into consecutive intervals.

## Encoding the restricted permutations

First add the three sites of the repair to the retained set, mark their three roles, and keep flags indicating which sites originally belonged to the mask. This gives a set $Y$ of at most $h+3$ sites. Let $D$ be its set of distinct coordinates, marking the retained banks at each coordinate. Use the four labelled copies

$$D,\qquad D+1,\qquad D+1-k,\qquad D+k-1.$$

Give the cyclically ordered union of the copies. At each coordinate record which copies occur there and whether the coordinate is in $Z$. A copy contains at most one entry per coordinate; multiple occurrences from different copies are recorded in the same symbol. For each of the last three copies give the rank of the translate of the first $D$-coordinate within the cyclic order of that copy. Translation preserves circular order, so these three offsets identify every translated point with its source. The union has at most $4(h+3)$ entries with a finite alphabet. The offsets have at most $(h+3)^3$ possibilities.

For the root bank also record one bit between consecutive marked root coordinates in cyclic order, indicating whether an old zero occurs strictly after the first and at or before the second. This identifies which root intervals belong to different cycles of $B$. No unmarked zero has to be located or counted. The private $B$-cycles on $Y$ are read in reverse order. In $s$, a transposition with both ends in $Y$ can be recognized by the $+1$ copy; a retained endpoint without its mate is fixed in the first return. For the ordinary $fs$ transpositions use the $1-k$ copy in the same way. For the exceptional cycle, a marked $R_x$ belongs precisely when $x\in Z$, and a marked $P_y$ belongs precisely when $y+k-1\in Z$. Read the marked members in reverse order of these zero keys, with root before private at the same key. This reconstructs all three permutations on $Y$, even if almost every zero or almost every packet was omitted.

The repaired rows are the three original rows right-multiplied by the same three-cycle $\tau$. Since its support is contained in $Y$, for each row $p$ one has $(p\tau)[Y]=p[Y]\tau$. Apply this switch, then take the first returns to the original mask inside $Y$. The decoder recovers the requested triple up to simultaneous renaming. The original names of $k,d$ and the arbitrarily large gaps between marked coordinates have no cost in this code.

## Accounting for a numerical clock

Suppose the three reduced permutations are $b,ab,cb$ and that they pass. Then $b$ preserves each orbit of $\langle a,c\rangle$, by the [free quotient on the orbit names](three-positive-cycle-systems-from-complementary-packet-transports.md#exact-factorization-over-the-common-orbits). On an orbit of size $t$, these three permutations are again the first returns of the original three rows to those $t$ sites. Hence they have at most $C^t$ simultaneous isomorphism types by the same code. For fixed, named $a,c$ on that orbit there are at most $t$ identifications of each compatible type: by transitivity, the image of one site determines the rest. Multiplying over the orbits costs at most $(2C)^h$. Finally for one prescribed numerical clock there are at most $\mathrm{Cat}(h)^2$ compatible named prefix pairs $a,c$. This proves the assertion for registered wheel outputs, including disconnected restricted anchors and clocks chosen after seeing the input. The same argument applies to a finite restricted group, since such a group has no nontrivial free quotient.

The [decoder regression](verify_cyclic_channel_first_return_code.py) compares the compressed code against the repaired and unrepaired permutations in their original packet coordinates, permitting different retained banks at the same coordinate.
