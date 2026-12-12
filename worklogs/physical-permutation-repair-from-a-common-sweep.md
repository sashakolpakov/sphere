# Physical permutation repair from a common sweep

Let \(\tau,\pi:S\to T\) be two bijections and let \(a:[j]\to S\) be a common sweep order. In the source order \(a\) and target order \(\tau a\), the correction is the permutation
\[
                              \delta=a^{-1}\tau^{-1}\pi a .
\]
Place the \(2j\) distinct endpoints on a line in the interleaved order \(S_1,T_1,S_2,T_2,\ldots,S_j,T_j\). Join \(S_i\) to \(T_{\delta(i)}\) abstractly. At an interval's right endpoint, let \(r_e,s_e\) be the ranks of its left endpoint, from oldest and newest respectively, among all the intervals still open just before this closure. Both ranks start at one. There is a prepared triangulated ball containing disjoint strands for \(\delta\), of size
\[
                           O\left(j+\sum_e\log\min(r_e,s_e)\right).       \tag{1}
\]
The construction can use the true matching when choosing the chart. Following the resulting strands recovers it in the stated two boundary orders.

If \(\tau\) and \(a\) are readable combinatorially on a repaired sphere, adjoining the capped correction ball by a flagged sphere join allows the decoder to compute \(\pi=(\tau a)\delta a^{-1}\). Its size includes the initial sphere as well as (1). A physical tangle in other prescribed bank orders additionally needs the actual end registrations or corresponding permutation ports. This distinction matters when the sweep was chosen after inspecting the matching. [Flagged sphere words](two-pillows-for-flagged-sphere-words.md) · [Prepared relative ports](prepared-strands-for-composition-and-cabling.md)

## Sorting the endpoints by noncrossing pages

A page is any set of chords with no two endpoints interleaving in the prescribed cyclic order. Chords nested within another are permitted. Suppose a partition into pages has nonzero sizes \(n_b\), with \(\sum_b n_b=j\). Then the physical port costs
\[
                         O\left(j+\sum_b n_b\log(j/n_b)\right).         \tag{2}
\]
Give page \(b\) a binary prefix word of length \(\lceil\log_2(j/n_b)\rceil\); Kraft's inequality supplies these words, with the empty word for a single page. Stably sort both endpoints of every chord by its page. At a code-tree node use a stable binary partition port on that packet and recur on its two consecutive subintervals. For the empty and unary branches the sites can continue in order. Each endpoint participates at most once per code bit. Prepared attachments and the splitting of separate intervals cost linear size per participating site, giving (2). The same construction can use any prefix code and charge the actual depths of the page endpoints. [Binary partition ports](matching-conjugator-cost.md) · [Additive composition](prepared-strands-for-composition-and-cabling.md)

At the sorted end of the port draw all page matchings in one disk. Each page now occupies its own interval, with its internal endpoint order unchanged. The disjoint chords divide the disk into polygons. Triangulate these relative to the chords, with private subdivisions near adjacent boundary tips if needed. A product collar and cones on the complementary half-ball boundaries extend the disk to a capping ball with \(O(j)\) tetrahedra. Glue this cap along the sorted bank disk. Following the original through-strands and the intervening cap arcs gives the desired \(j\) disjoint proper arcs, with both sets of ends on the unsorted bank. A stable split of the original rim into source and target endpoints and a linear end collar put these two sets on separate standard bank disks. All boundary transitions use their actual terminal orders. This directly gives a permutation port. A spatial open book retaining a shared binding and all page labels also admits an entropy bound of this order. [Opening a one-rim matching into a port](reversing-equal-cycles-in-prepared-permutation-ports.md#turning-both-lanes-of-a-matched-pair-back-to-the-same-numerical-bank) · [Sparse book pages](sparse-book-pages-on-a-shared-ordered-binding.md)

Let \(\omega\) be the largest number of pairwise interleaving chords on the original rim. Their intersection graph is a circle graph. Davies's bound colours it with \(O(\omega\log(2+\omega))\) colours, each a noncrossing page. The entropy term in (2) is at most \(j\log\) of the number of nonempty colours. This gives \(O(j\log(2+\omega))\) tetrahedra, including \(O(j)\) when \(\omega=1\). [Davies, *Improved bounds for colouring circle graphs*](https://arxiv.org/abs/2107.03585)

## Closing from either end of the waiting list

Assign interval \(e\) to a stack if \(s_e\le r_e\), to a queue otherwise. Colour the stack intervals in order of **decreasing** left endpoint, always taking the least positive colour avoiding crossings with same-coloured intervals. An earlier processed interval crossing \(e\) opened later than \(e\) and still remains open when \(e\) closes. There are at most \(s_e-1\) such intervals, so \(e\)'s colour is at most \(s_e\). Each resulting stack colour is a noncrossing page.

Colour the queue intervals in order of **increasing** left endpoint, this time forbidding containment within a colour. A previously processed interval containing \(e\) is older and remains open at \(e\)'s closure. Its colour is therefore among at most \(r_e-1\) forbidden colours. The chosen colour of \(e\) is at most \(r_e\). In a queue colour the opening order is exactly the closing order. After grouping by colour, stably separate its opening endpoints from its closing endpoints, then reverse the closing packet by a disk half-turn. The required pairs are now nested and can use the same disk cap. These extra partitions, reversals and collars together cost \(O(j)\).

Give the two disciplines one distinguishing bit and the positive integer colour a prefix code of length \(O(1+\log(\mathrm{colour}))\), for example by writing its binary length in unary followed by its binary suffix. Stably partition by this combined code and use the appropriate cap on each packet. Charging both endpoints to their interval proves (1). In particular whenever each closure takes either the oldest or the newest waiting endpoint, the entire physical correction is linear in \(j\).

Define \(h_i=\#\{s\le i:\delta(s)>i\}\), with \(h_0=h_j=0\). There are also \(h_i\) unfilled targets among the first \(i\) stations. Before station \(i\) the interleaved line therefore has \(2h_{i-1}\) intervals open. At a closure in that station there can be at most \(2h_{i-1}+1\) open intervals before removing the closing one, and a station contains at most two closures. Thus (1) implies
\[
                          O\left(j+\sum_{i=1}^j\log(1+h_{i-1})\right). \tag{3}
\]
For \(j=2m\), the shift \(\delta(i)=i+m\bmod 2m\) changes every partner and has \(h_m=m\). Write stations from zero for this formula. The first \(m\) stations open both endpoints. At each later station the two oldest openers close in the order second-oldest, oldest. Equation (1) gives an \(O(j)\) chart even at this height. More generally an arbitrary rotation of a single packet is a swap of two contiguous subpackets and has a linear port.

The corresponding numerical history also has a direct count. At height \(h\), opening two future incidences raises the height with one choice. Closing both chooses one old source and one old target in \(h^2\) ways. At unchanged height there is one fixed-point choice and \(2h\) choices that close one old incidence and open one new one. Once the type and the chosen ranks in the two waiting lists are given, all old-to-new assignments are determined. For a prescribed nonnegative height path ending at zero, multiplying these step weights counts exactly its permutations. This is the crossing and waiting-list description underlying classical weighted Motzkin paths for permutations. Equations (1)–(3) additionally supply relative triangulated ports. [Deb, *Continued fractions using a Laguerre digraph interpretation of the Foata–Zeilberger bijection and its variants*](https://arxiv.org/abs/2304.14487)

If the reference record gives the cycles of the residual in their cyclic order, putting each cycle in its own consecutive packet makes its forward or backward step a one-position rotation. The resulting correction in that sweep order costs \(O(j)\). Several equal-width packets carrying the same correction up to individual rotations or reversals can share a physical port. Transpose the packet-by-site array, cable each complete strand of one prepared correction to the number of packets, and transpose back. The individual dihedral chart changes have linear total cost. For \(r\) packets of width \(j\), the size is \(O(rj+T)\) when the single correction costs \(T\). The bank record must supply the shared corrections or the end registrations used in this construction. [Rectangular transpose](adaptive-routing-of-sparse-catalogue-supports.md#relative-port-operations) · [Cabling complete strands](prepared-strands-for-composition-and-cabling.md)

The [combinatorial verifier](verify_physical_permutation_sweep.py) reconstructs the permutation from page numbers, opening flags and the two cap rules alone. It checks both pointwise rank bounds and the exact height-path inventories for all 46,233 permutations through eight sites.

## Counting from a few predictable closures

For a lower bound one can use a readable frame \((\tau,a)\) even if only \(k\) of the \(j\) closures have \(\min(r_e,s_e)\le b\). The rest of the correction need never be inscribed or routed. For a **fixed** frame the number of such input permutations is at most
\[
       \binom{2j}{j}\binom jk (2b)^k j^{j-k}
         \ \le\ (8e)^j\,j!\left(\frac{2b}{j}\right)^k .            \tag{4}
\]
Choose the opening positions and \(k\) of the closing positions witnessing the property. Sweep left to right. Opening an interval adds its known endpoint to the list. Each unconstrained closure can choose among at most \(j\) current openers. At a witness closure the first \(b\) and last \(b\) entries of the actual current list give at most \(2b\) choices. Each choice updates the list before the next test. A completed matching of opposite-shore sites determines \(\delta\) and hence \(\pi\) uniquely. Allowing impossible intermediate choices only enlarges the count. Finally \(j^j\le e^j j!\). Thus (4) applies to adaptive tests using genuine previously assigned partners, without requiring the frame to predict those partners by itself.

For (4) one can replace the two ends by **any** list of at most \(2b\) waiting sites computed from the frame and the preceding transcript. Even the next unvisited endpoint can be chosen by a fixed rule from that information. The opening and closing signs and the successive closure choices still reconstruct the transcript inductively, provided the rule identifies each endpoint in the original banks. For instance a previously revealed pair may fix the phase of a cyclic component before its other sites are queried. This extra freedom concerns the counting estimate; the geometric page construction uses an actual common order on its endpoint rim.

Suppose a proportion \(f_j\) of the \(j!\) inputs each have a closed sphere of size at most \(Cj\) reading a frame with this property, in the original bank labels. Assume a fixed finite palette supplies the reading, or more generally that the descriptions giving a frame on any one uncoloured output number at most \(\exp(O(j))\). Comparing the input stock with (4) then gives
\[
             \log\sum_{n\le Cj} S_n
                   \ \ge\ k\log\!\left(\frac{j}{2b}\right)+\log f_j-O(j).
\]
In particular \(f_j\ge\exp[-O(j)]\) and \(k\log(j/(2b))/j\to\infty\) suffice for unbounded exponential bases. A bound \(k\log(j/(2b))\ge c j\log^*j\) at all large dyadic sizes supplies \(\log S_N=\Omega(N\log^*N)\) for every sufficiently large \(N\). Pigeonhole the displayed inventory over \(n\le Cj\) and use the flagged sphere-word padding argument. For instance at bounded \(b\) the iterated-log test uses only order \(j\log^*j/\log j\) successful closures. [Transfer to exact output sizes](marking-budget-for-iterated-log-sphere-growth.md)

There is also an aggregate score that allows different ranks at different closures. Put
\[
        A(\pi)=\sum_e\log\frac{j}{\min(r_e,s_e)} .
\]
For one fixed frame and \(0<\theta<1\), the uniform input satisfies
\[
       \mathbb E\exp(\theta A)\le
                         \left(\frac{8e}{1-\theta}\right)^j .
\]
Indeed for any waiting list of length at most \(j\), at most two positions have a given nearer-end rank \(d\). The sum of the weights of its possible continuations is at most
\(2j^\theta\sum_{d=1}^j d^{-\theta}\le 2j/(1-\theta)\).
Iterate over the \(j\) closures of a chosen opening pattern, sum over its at most \(4^j\) choices and divide by \(j!\). For \(B\ge2j\), apply the moment bound with \(\theta=1-j/B\). The fraction with \(A\ge B\) is at most
\[
                          \exp[-B+j\log(B/j)+O(j)].
\]
This gives the same sphere conclusions from frames with \(A/j\to\infty\), or \(A\ge c j\log^*j\) in the all-dyadic case. For a score distributed over several rank ranges the successful closures need not satisfy a single cutoff.

In the canonical full unwelding of the fixed knot with fixed bank slots, the two rooted trees survive and give both numerical leaf orders. Equal-rank matching and the increasing sweep are therefore a readable choice. The unwelded slot graph is the same for all \(j!\) former pairings. It supplies no matching-dependent choice of frame unless extra geometry or an inscription survives. Even allowing all \(28^{2j-2}\) binary-bank slot settings and \(O(j)\) ordinary auxiliary tree modules gives only \(\exp(O(j))\) frames, so (4) still bounds their combined coverage by that factor times a single-frame bound. The conditional estimate calls for frames on closed spheres that achieve the stated ranks on the stated population. [What the canonical bank surgery preserves](prefix-matchings-recovered-after-unwelding-fixed-knot-covers.md)

There is a matching-dependent native frame achieving part of the prediction threshold **on every permutation**, on the original number of tetrahedra. Fix the first \(k\) source sites and write their ordered distinct targets into the bank slots by lexicographic rank. This takes \((j)_k=j!/(j-k)!\) states. Read these targets after unwelding and let \(\tau\) extend their known assignments by sending the other sources to the unused targets in increasing order. In the increasing source sweep each of the first \(k\) pairs opens and immediately closes, so all \(k\) have nearer-end rank one. The original slots can do this for the largest \(k\) with \((j)_k\le28^{2j-2}\), namely \((2\log28+o(1))j/\log j\) using natural logarithms. Thus the missing factor in the number of bounded-rank successes for the linear-volume iterated-log criterion is \(\log^*j\). It suffices to obtain the further successes anywhere in the sweep on the stated fraction of inputs; their positions and partners need not be stored in advance. This baseline uses the bank slots to encode the frame. When using the same slots for the exact correction below, divide their capacity between the two messages or append a separate chain.

## A marking in the original fixed-knot cover with an exact tetrahedron price

For \(j=2^h\ge2\), the two-ended correction can be written **before any contact is cut**, directly into these two banks. In the canonical full unweld use the equal-rank reference and the increasing sweep. More generally the same mark corrects any agreed frame which the final output also reads. Write the \(2j\) opening/closing bits in order. For each closure write one bit for the nearer end (oldest on a tie) and the Elias gamma code for its one-based rank \(d_e=\min(r_e,s_e)\) from that end. The exact bit length is
\[
                        \ell=4j+2\sum_e\lfloor\log_2 d_e\rfloor.
\]
From the opening/closing pattern the decoder knows when to add an endpoint, and on closing it removes the indicated entry in the current list and pairs it with the current endpoint. The resulting permutation in this frame determines every original partner. At fixed \(j\) these words can be padded at the right with zeros since precisely \(j\) gamma codes and direction bits are read.

The internal bank slots have \(A=28^{2j-2}\) states. For \(t>0\) attach a chain of \(t\) additional modules at the reserved first source leaf, with its first edge in slot one. Each of the \(t-1\) remaining edges has eight choices. Let \(t\) be the least nonnegative **even** integer with
\[
                      2^\ell\le A\,8^{\max(0,t-1)} .
\]
Pad the word to the floor of the base-two logarithm of the right side and write the integer in the mixed radices of these bank and chain slots. The reader sees \(t\) from the chain, so it knows the width even with leading zeros. Consequently the added cost on the fixed \(q\)-tetrahedron knot pair is **exactly \(26qt\) tetrahedra**, and the completed sphere uses \(q[26(4j-2+t)+4]\) in total. At most \(24q\) projected records share any bare lifted triangulation. If the bank slots are already occupied by other data, keep those slots and use just the chain states for this marking. [Physical slots, native sphere and inverse](burst-marks-on-fixed-knot-contact-banks.md#how-many-records-the-two-original-banks-can-carry)

In particular at dyadic \(j\ge8\) with \(d_e\le7\) at every closure, all original partners fit in the old slots even if every one of them disagrees with the reference. More generally \(\sum_e\log_2 d_e=O(j\log j/\log^*j)\) puts the complete inscription and these banks within the iterated-log volume budget. With an input-dependent frame its own sphere and readout must be included too. With the fixed equal-rank frame this gives an unconditional construction on the permutations meeting the displayed budget.

The [native verifier](verify_native_two_ended_matching_marks.py) decodes every permutation through eight sites, then writes two 128-contact derangements into sheet actions. It renames the sheets, cuts every formerly matched joint, renames the sheets again, checks the plat and sphere-cover monodromy conditions, and decodes all 128 former partners from the remaining slots. The two cases used zero and 18 added modules, respectively.
