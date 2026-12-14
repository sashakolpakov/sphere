# Independent earlier-time pointers on the numerical axis

Let $p$ packets occupy fixed labelled slots. An arbitrary permutation gives their firing order at times $0,\ldots,p-1$. Independently, for every $j\ge1$ choose a pointer value $0\le b_j<j$, and put $b_0=0$. A marked blue exterior of size $O(p)$ records **both** the order and every pointer. The input count is $p!(p-1)!$. A complete disk system has $3p$ blue meridians, and $2p$ disjoint red disks give geometric unit pivots. Their total number of blue edge-tube passages is
$$
                  10p+2\sum_{j=0}^{p-1}(j-b_j).
$$
The construction with $p$ remaining scar pairs therefore produces sphere charts of size $O(p+\sum_j(j-b_j))$.

## Two boundary pulls and a numerical midpoint

Use the [permuted paired-packet construction](simultaneous-red-disks-for-permuted-adjacent-packets.md). Denote the four ordered guards of the packet fired at $j$ by $a,b,c,d$, its persistent intersite edge by $e=bc$, its two old site diagonals by $ab^-,cd^-$ and their spent replacements by $ab^+,cd^+$. Let $P^-$ and $P^+$ be the corresponding three-edge paths through all four guards. The original seed hub $H$ is red. The archived poles $T_0,\ldots,T_{p-1}$ and the final pole $T_p$ are blue.

For $j\ge1$, pull the actual virgin ball
$$
                   P^-*(H,T_0,\ldots,T_{b_j})
$$
from its **existing boundary vertex** $H$. Here the second factor is a path. In the seed, $H$ and $T_0$ are consecutive directions in the link of each of the three old spatial edges of this unused packet. The two interior guard directions glue the corresponding tetrahedra into the first layer. Further resets of other sites give the successive product layers up to $T_{b_j}$. Taking $b_j<j$ keeps the incoming write at this packet outside the specified layers. For $j=0$ omit this pull. In a pull from a boundary vertex, retain the boundary faces and cone that vertex over the complement of its open star in the boundary sphere. In these path joins that complement is a disk. The replacement therefore preserves the boundary and creates no vertex. On the spatial path it retains the original $H$-fan, and the last cap is still $T_{b_j}*P^-$. In the circular link of $e$, the shortened prefix ends with $H,T_{b_j}$.

As in the packet construction, recone the spent suffix $P^+*(T_j,\ldots,T_p)$ from a fresh red vertex $C_j$. In the resulting sphere the following is another actual path join:
$$
                     e*(T_{b_j},\ldots,T_j,C_j).
$$
Here the same true edge $bc$ persists across the firing. The last tetrahedron $e*T_j*C_j$ is part of the new suffix cone. Pull this ball from the existing red boundary vertex $C_j$. This time the spatial path has just one edge. The circular temporal sector at $e$ consequently becomes $T_{b_j},C_j,T_p$, including the case $j=b_j=0$. The other sectors are the seed and numerical sectors. Up to reversal and cyclic rotation the full directions are
$$
                     H,T_{b_j},C_j,T_p,k,u,v,m.
$$
The two numerical-axis directions $u,v$ are consecutive. Operations for different packets have disjoint interiors and are relative to their common boundary data.

Bisect $e$ with a blue midpoint $M_j$. In the link of the numerical edge $uv$ it is now an actual additional direction between the inner guards of this packet. In the blue temporal path its only neighbours among the clock vertices are $T_{b_j}$ and $T_p$. The marked terminal pole distinguishes them. The two original receipt paths still take $T_j$ to the source and target tip of the packet. The directed clock, the rooted numerical axis with its cyclic order, and fixed local types for pointers and tips therefore recover the slot fired at $j$ and then $b_j$. These data require a fixed palette and linear total marking.

All three ball replacements have a red cone vertex. Their new interior flags each contain that vertex, including when it was on the old boundary. The unchanged exterior and boundary retain the numerical axis, actual receipt paths, and temporal edges. The degree-eight bisection adds a bounded number of blue flags per packet. Thus the blue regular neighbourhood with these marks has a linear mesh even when the individual pulls encompass many layers. [Blue block mesh](a-cut-ball-from-one-numerical-ear-bank.md#simultaneous-mesh-size)

## Three blue disks and two independent red pivots per packet

Before the bisections the red complex is the original $H$-fan, the additional spent diagonals, and the red suffix fans $C_j*P^+$. The first pull retains the seed fan. In the second pull the only red corners other than its apex are $b,c$; the red triangle $C_jbc$ already lies in the original cone. Both spatial disks over the old and spent edges of each selected site persist. Their rims are $ab^-\cup ab^+$ and $cd^-\cup cd^+$. The two link circles at their common apex $T_j$ use disjoint spoke pairs. They have simultaneous disjoint caps in its small vertex ball. As in the original packet proof the augmented red neighbourhood with all $2p$ spatial disks is a ball.

The red link of $bc$ consists of the two isolated directions $H,C_j$. Following the blue bisection adjoin the four-face disk with apex $M_j$ and cyclic red rim $b,H,c,C_j$. It is exactly the subdivision of the old two red faces $Hbc,C_jbc$ along $bc$. This restores the original augmented neighbourhood relative to its attachment. Distinct notches have disjoint interiors, and their blue apices differ from every spatial disk apex. The two spatial meridians at each time together with these new disks therefore give a complete $3p$-disk system for the blue exterior. [Relative edge-star argument](red-normal-disks-and-their-cost-on-the-blue-interface.md#a-complete-set-of-blue-cuts-with-an-ordered-clock)

For the source take the red normal section on the two edges $ab^+,C_jb$, and for the target take the section on $cd^+,C_jc$. Each pair occurs together in precisely one red triangle, with no other red face on either selected edge. The bisection removed $C_jbc$. Each normal spine is one segment, so its section thickens to a properly embedded disk. Supports of all $2p$ sections are edge-disjoint, and no red face contains edges from different supports. The sections are simultaneously disjoint. The source section crosses its own spatial rim once and its own four-face clock rim once on $C_jb$. The target crosses its own spatial rim once and that same clock rim once on $C_jc$. Every other intersection is geometrically zero.

Each spent diagonal contributes three passages as in the packet suffix proof. At $C_jb$, the pull from $C_j$ adds the tetrahedron $C_j b T_iT_{i+1}$ for each $b_j\le i<j$. At the notch the two further sectors with blue opposite corners use $M_jT_{b_j}$ and $M_jT_p$. These are all the two-blue sectors. The same calculation holds for $C_jc$. Thus each of the two red sections at this write has exactly $5+j-b_j$ passages. [Normal sections and trace weights](red-normal-disks-and-their-cost-on-the-blue-interface.md#measuring-a-red-section-on-the-interface)

Use the two spatial disks as geometric pivots. After cutting the pivots, each red attaching curve yields an arc joining its two pivot scars. Its handle cancels the corresponding restored blue handle in a ball chart. The sole nonpivot in this packet is the four-face clock disk. It crosses each of the two red attaching curves exactly once and extends through their disjoint cancellation balls by one transverse slice each. Its original disk area and both pivot areas are bounded. All other nonpivots avoid these two charts. The $O(p)$ blue mesh, the displayed red passage count, and these bounded extensions give the stated sphere-size estimate, with $p$ remaining disk pairs to reconstruct.

When the pointers range over their full sets, their lag sum can be quadratic. Conversely, constraining the lag sum to at most $L$ allows at most $\binom{L+p}{p}$ lag vectors by weak composition. Its logarithm is at most $(L+p)\log 2$. Thus the independent-pointer entropy alone gives at most an exponential gain per unit of this particular cost estimate. A smaller simultaneous boundary charge would change this accounting.

[Native verifier](verify_earlier_time_packet_pointers.py)

~~~sh
python worklogs/verify_earlier_time_packet_pointers.py --width 4 --seed 5 --choices 0,0,1,0
python worklogs/verify_earlier_time_packet_pointers.py --width 5 --seed 17
~~~

### Two uses per address preserve the factorial entropy

Put $p=2^h$. Set $b_0=b_1=0$. On each firing block $2^r\le j<2^{r+1}$, for $1\le r<h$, use exactly two copies of every address in $[2^{r-1},2^r)$. Every choice obeys $b_j<j$, and no address occurs more than twice anywhere. The number of pointer words on this stock is

$$
 \prod_{r=1}^{h-1}\frac{(2^r)!}{2^{2^{r-1}}}
 \;=\;\exp\big(p\log p-O(p)\big).
$$

Indeed $\sum_{r=1}^{h-1}2^r=p-2$ and $\sum_{r=1}^{h-1}2^r\log(p/2^r)=O(p)$. The bound $\log(n!)\ge n\log n-n$ gives the estimate. Every spatial firing order remains independent of the address choices.

This matters even for a scheme with **two cut disks per packet**. Suppose the uncut marked object in such a scheme records the firing order and this pointer word. Suppose its cut-and-capped sphere of size at most $T$ identifies the two shores, each with $2p$ spots. At $r$ distinct packets the two spatial spots must be recognizable as companions. For both of their true mates suppose the temporal shore identifies the common address $b_j$ (equality of tags suffices), with at most four temporal spots carrying each such tag. A fixed-palette indication of which spots pass the test costs $O(T)$ bits. On a fully tagged temporal shore the bound of four follows because only two packets use a given address and each contributes two spots.

For each recognizable spatial pair, order its two spots arbitrarily and choose a temporal mate for the first in at most $2p$ ways. There are at most three remaining spots of that tag available for the second. Complete all other matches arbitrarily. This gives at most $(2p)^r3^r(2p-2r)!$ bipartite pairings even if one forgets the packet names of the temporal spots. With the usual exponential cost of marks and disk parametrizations, the sphere count would satisfy

$$
 \log\sum_{n\le T} S_n\ \ge\ r\log p-O(p+T).
$$

In particular linear size and $r=\omega(p/\log p)$ recognizable companion pairs suffice. This criterion applies to a proposed split of the two sides of a clock fan at the chosen time. The two new diagonals in the replacement have the same spatial ends and the chosen time occurs in both circular links. The criterion requires these incidences to be readable **on the cut shores**. Their presence before cutting alone gives no bound on the number of sphere outputs. [Clock fan and its spatial diagonal](a-packet-ball-with-all-order-data-and-a-collapsible-clock.md#trading-one-entire-fan-for-one-spare-red-edge)
