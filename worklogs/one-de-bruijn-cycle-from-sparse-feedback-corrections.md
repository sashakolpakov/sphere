# Joining the cycles of a local feedback rule at sparse cost

Let \(q\ge2\), \(k\ge2\), \(n=q^k\), and \(U=q^{k-1}\). At each length-\((k-1)\) context \(u\) take any permutation \(\sigma_u\) of the alphabet. On length-\(k\) states set

\[
                         F(au)=u\sigma_u(a).
\]

Every such table has a one-cycle feedback table within \((2+O(1/k))n/k\) state entries. For any prescribed family of \(K\) distinct input tables there are at least

\[
              K\exp[-O((n/k)\log(qk))]                                \tag{1}
\]

distinct corrected one-cycle tables. The constants are absolute and there is no independence assumption on the input family. Adding the correction to a prepared physical successor port costs \(O(n+(n/k)\log q)\) tetrahedra. This makes the one-cycle condition inexpensive when the desired information is spread over many contexts. It still charges the geometric production of the original local tables.

## Uniformly few cycles and admissible switches

Write \(c_l\) for the number of \(l\)-cycles of one feedback table. Reading a cycle gives a circular alphabet word of length \(l\). Its states are exactly the consecutive length-\(k\) windows of the periodic extension. A shorter word period would repeat a state before the orbit closed. Consequently two different cycles cannot give the same necklace, and this necklace is primitive. In particular \(c_l\le q^l/l\): the different cyclic shifts of a primitive word are all distinct. Since \(\sum l c_l=n\), the total \(C\) satisfies

\[
 C\le \frac{n}{k}+\sum_{l<k}\frac{(k-l)q^l}{kl}
   =\frac{n}{k}\left(1+\sum_{d=1}^{k-1}\frac{d}{(k-d)q^d}\right)
   =\frac{n}{k}(1+O(1/k)).                                            \tag{2}
\]

For \(d\le k/2\), the sum is at most \((2/k)\sum_{d\ge1}d/2^d\). Its remaining terms total at most \(k\sum_{d>k/2}2^{-d}=O(1/k)\). The order and leading coefficient are sharp, since the pure coordinate rotation has no orbit longer than \(k\).

View each state \(x\) as a directed edge from its length-\((k-1)\) prefix to its length-\((k-1)\) suffix. The resulting de Bruijn graph is strongly connected: successively append the letters of any desired destination context. The orbits of \(F\) partition its edges into closed walks. Make two orbits adjacent when they share a context. This adjacency graph is connected: disjoint unions of entire orbits with no shared context would separate the underlying de Bruijn graph. At a shared context select an incoming edge on each of two different orbits. Interchanging their successor edges keeps the local table a permutation. In the successor permutation this exchange merges the two orbits, without affecting any others. Repeat until just one remains. This requires exactly \(C-1\) switches and changes at most \(2(C-1)\) state entries and at most \(C-1\) distinct contexts. A fixed lexicographic tie rule works throughout. [Background on shift-register successor rules](https://debruijnsequence.org/db/lfsr)

For any fixed final table and an integer \(s\le n\), the number of original tables at Hamming distance at most \(s\) is at most \(\sum_{i\le s}\binom ni(q-1)^i\): choose the input states on which the output letters differ and their old letters. For \(s>0\) this is at most \((en(q-1)/s)^s\), by evaluating \((1+(q-1)x)^n\) at \(x=s/(n(q-1))\). Use the minimum of \(n\) and the integer bound for \(2(C-1)\) from (2) to obtain (1). The regularity of a feedback table would only remove some of these candidate preimages.

On the output bank, all changes are described by one corrective permutation inside each packet \(u*\). If its support has size \(s_u\), stably separate its active sites, use an arbitrary permutation port on those \(s_u\) sites and the identity on the others, and undo the stable separation. Fixed end collars and binary splits cost \(O(q)\) in this packet. The active port costs \(O(s_u\log(2+s_u))\). These packets occupy disjoint consecutive intervals in lexicographic coordinates and \(\sum s_u\le2(C-1)\). Thus the total added size is at most \(O(n+(n/k)\log q)\). The resulting port follows the corrected successor, with no external listing of the changes. [Stable binary partition](../sphere-normal-generation-constructions.md#a-positive-permutation-braid-in-a-pl-ball) · [Relative port assembly](prepared-strands-for-composition-and-cabling.md)

## Translations at almost every context

For the alphabet \(\mathbb Z/q\), start from all \(q^U\) choices \(\sigma_u(a)=a+c_u\). Formula (1) gives at least \(\exp[U\log q-O((n/k)\log(qk))]\) single-cycle tables, with a translation still in force at all but \(O(n/k)\) contexts in each. The exception fraction is \(O(q/k)\). For growing parameters with \(q\log(qk)/(k\log q)\to0\), the logarithm of the corrected inventory is at least \((1-o(1))U\log q\). For instance \(k\ge q^2\) suffices as \(n\to\infty\). For \(q\gtrsim k\), the context exception estimate alone need not be small. The literal translations are inexpensive cyclic packet rotations; this particular input family has only \((\log q)/q\) nats per state before the correction.

Some parameters require an exception to pure translations. At odd \(q\) every translation on \(\mathbb Z/q\) is even. The table's sign is then the sign of coordinate rotation, \((-1)^{(k-1)q^{k-2}\binom q2}\), since interchanging two coordinates has that exponent without the \(k-1\) factor. For \(q\equiv3\pmod4\) and even \(k\) this sign is negative, whereas an \(n\)-cycle with \(n\) odd has positive sign. No all-translation table is a single cycle in that parameter range.

## All local actions can stay inside a proper imprimitive group

Let \(q=md\), with the alphabet partitioned into \(m\) equal packets of \(d\) letters. Suppose each initial action belongs to \(G=S_d\wr S_m\), the group preserving the packet partition. The repair can keep every local action in \(G\), at Hamming distance at most \(2(d+1)(C_*-1)\), where \(C_*\) is the uniform cycle bound (2). For \(m,d\ge2\) this is a proper transitive subgroup of \(S_q\).

Give each context \(u\) a clone for each incoming packet \(B\). The incoming edge \(au\) ends at the clone for \(a\)'s packet. The outgoing edge \(ub\) begins at the clone whose incoming packet is sent by \(\sigma_u\) to the packet of \(b\). The clone graph has indegree and outdegree \(d\) everywhere, so each weak component is strongly connected. Indeed a nontrivial condensation would have a source with positive net outflow. The initial successor cycles lie within these components and cover all edges; hence there are at most \(C_*\) components.

If there are multiple components, some two clones of the same context belong to different ones, since identifying all clones at each context gives the connected de Bruijn graph. Exchange the entire outgoing packets of two such clones by exchanging the images of their two input packets with any fixed one-to-one matching of their \(d\) source letters. At most \(2d\) table entries change. Each old component retains its spanning in-arborescence to the chosen clone: no edge in that tree starts at its root. Every reattached outgoing edge of a chosen clone now ends in the other old component. Thus the two weak components merge and the balanced graph is again strongly connected within each component. This argument also covers loop edges, since an edge's head clone is determined by its own first letter and is unchanged by the exchange.

After at most \(C_*-1\) packet exchanges the clone graph is connected. The current successor permutation still satisfies (2). At a shared **clone** of two successor cycles, interchange the successors of two incoming states as before. The two source letters now lie in the same packet and their images also lie in one packet, so the switch stays in \(G\) and leaves the clone graph fixed. At most \(C_*-1\) switches complete the repair. Applying the same Hamming-ball bound gives a one-cycle inventory within \(G^U\) of size at least

\[
   |G|^U \bigg/ \sum_{i=0}^{s}\binom ni(q-1)^i,\qquad
   s=\min(n,\lfloor2(d+1)(C_*-1)\rfloor),\qquad |G|=(d!)^m m!.
\]

In particular, at \(k\ge q^2\) and \(m,d\ge2\) its log size is \((1-o(1))U\log |G|\). For this regime the log loss is \(O((d+1)(n/k)\log(qk))\), while \(U\log|G|\ge (n/2)\log2\) from \(d!\ge2^{d-1}\). The geometric correction still costs \(O(n)\). If the allowed local library realizes arbitrary permutations within each packet and an arbitrary permutation of the packets, its own construction cost must also be included. The group-theoretic fraction here is a bound on the **logarithm** of the number of single-cycle tables, not a positive fraction of all tables.

The [finite verifier](verify_sparse_de_bruijn_feedback.py) ran both stages on 4,479 input tables, including every \(S_2\wr S_2\) table at \(q=4,k=2\). It checks the component count after each whole-packet exchange, the orbit count after each individual switch, and consistency of all final actions with their chosen group. It recorded 2,049 packet exchanges and 8,537 individual cycle joins.
