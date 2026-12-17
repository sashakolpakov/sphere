# How much of a permutation survives equality of its signed heights

Use the private triple construction with \(k\) triples on two ordered lists of slots. Write \(\sigma\) for the bijection from a Q position to its matching R position. Number the heights by the R list. Before extra fillings the Q slot at position \(i\) has height \(x_{\sigma(i)}\), and the R slot at position \(s\) has height \(x_s^{-1}\). The formulas also allow a nested layout when the two lists themselves are readable.

Both lists can be read with a common orientation **at one native pole**. On the second link start at the exceptional occurrence with base flag 0 (square 0, slot 0) at each reference address and follow the slot xor 3. This reaches flag 3 of the same square and address, ordinary generator 13. Row 0 gives \(13_i=h_i\). At flag 0 the based numerical identification is the identity on addresses since the main joint loops have the same named permutations on the reference and tested fibres, including the full numerical cycle. Thus flag 3 reads the tested height at the named numerical address. Use a fixed layer for both lists. The role and block-type marks have exponential inventory at linear size. [Ordinary rows and based loops](a-hidden-full-root-with-one-height-per-clock-cycle.md) · [Private signs and heights](two-registered-arms-on-the-private-triple-sheets.md)

Write \(u_s\) for the image of \(x_s\) after additional actual fillings. All endpoints lie at the opposite pole type, with coordinates
\[
                         P_i=u_{\sigma(i)},\qquad R_s=u_s^{-1}.
\]
The record consists of two ordered sets of slots and their joint equality partition. It carries no group names. The heights can have infinite order.

## Exact ambiguity when inverses have been forgotten

For an observed endpoint class \(v\) let \((a_v,b_v)\) be its multiplicities in \(P,R\). Write \(m_{a,b}\) for the number of classes of that profile and \(I_t\) for the number of involutions on \(t\) letters including fixed points, with \(I_0=1\). Necessarily \(m_{a,b}=m_{b,a}\). The **exact number of permutations consistent with the record and some inversion on its anonymous classes** is
\[
 B=\left(\prod_v a_v!\right)
   \left(\prod_{a<b}m_{a,b}!\right)
   \left(\prod_{a\ge1} I_{m_{a,a}}\right).                           \tag{1}
\]
It bounds the fibre for any actual group and any chosen filling rule.

Inversion acts on the union of the two lists. It interchanges the profiles \((a,b)\) and \((b,a)\). For unequal profiles choose a bijection between their classes and use its inverse on the other side. Equal profiles admit an involution. After these choices match the \(a_v\) named P slots of each class to the R slots of its inverse, independently. Conversely an admissible permutation determines the inverse of every P class by any one of its slots. Every other class occurs on the R side, and its inverse is then determined too. Every abstract inversion pattern can be realized on a set of group elements by using independent infinite cyclic factors for two-element orbits and independent order-two factors for fixed classes.

* If exactly \(r\) disjoint pairs of heights have been made equal, with otherwise independent infinite cyclic heights, then \(B=2^r r!(k-2r)!\). The pairs may vary with the input.
* If the two heights in each pair have been made mutual inverses instead, their \(2r\) classes occur once on each shore. Formula (1) gives \(I_{2r}(k-2r)!\). Knowing that these classes have infinite order improves this to \((2r-1)!!(k-2r)!\). Thus a complete set of inverse pairs retains a factorial gain even with an unknown pairing.
* If this inverse pairing is fixed on the R side, a coincidence gives a Q position's true partner by taking its known R mate. The ambiguity falls to \((k-2r)!\).

For \(D\) distinct input permutations suppose their equality records can be retained in spheres of at most \(L\) tetrahedra with at most \(e^{O(L)}\) readings per unmarked sphere. Then \(\sum_{N\le L} S_N\ge D\,e^{-O(L)}/\max B\). One successful filling per input suffices. At \(L=O(k)\), \(D\ge k! e^{-O(k)}\), and \(r\gg k/\log k\), either pair profile suffices for an unbounded logarithmic count per tetrahedron. Indeed \(\log(k!/(k-2r)!)\ge2r\log k-O(k)\), whereas \(\log(2^r r!),\log I_{2r}\le r\log k+O(k)\). These hypotheses still require actual compatible fillings and recoverable records.

## Material cost for signed pair identifications

Suppose an actual filling of the native spine identifies signed heights on \(r\) disjoint pairs, leaving one independent free height per pair and one per unused index. For each pair choose a based disk diagram proving \(x_i^\epsilon x_j^{-\eta}=1\) in that spine, where \(\epsilon,\eta\in\{1,-1\}\). Represent every height by its registered arm closed with the reference edge. Charge \(L\) for the total sizes of the diagrams, including base paths, boundary occurrences, and any conversions from these native paths to the stated signed letters in both readings. In particular a relation written after a spanning forest has been contracted does not by itself supply this cost.

Then a sphere on \(O(k+L)\) tetrahedra retains the full joint endpoint record. Indeed the register has one root, two arms to each of the two endpoint values belonging to a pair, and one arm to each other endpoint. A spanning tree takes one arm per endpoint. The two remaining loops per pair compare its chosen signs and their inverses. A disk with boundary \(uv^{-1}\) also supplies a disk with boundary \(u^{-1}v\) by reversing the boundary and moving the start to the break between the two words. These operations preserve size and apply at the appropriate lift by basing the second copy there. The common terminal reference edges in a comparison cancel. Use the charged native conversions and the two copies to fill all \(2r\) fundamental loops. The [register folding theorem](folding-register-fillings-in-an-oriented-spine.md) retains the root chart at additional cost \(O(k)\). Distinct values remain distinct because the folds factor through the actual universal cover. The local roles and the selected slots can be marked with \(e^{O(k+L)}\) possible readings.

There is a version for a smaller inventory. In a family permuting \(p\) ordered packets, suppose the intended mate of each signed index inside its R packet is fixed. If the record identifies \(r\) distinct Q packets with their R packets by this mate rule, it has at most \((p-r)!\) possible packet orders, regardless of how the successful packets were selected. For \(p!e^{-O(p)}\) successful orders, material \(O(p)\), and \(r\log p/p\to\infty\), the preceding counting argument again gives an unbounded rate. This applies to a stock with a single permuted packet order when its signed pair relations and diagrams have been supplied.

## A translated pole reads an entire equality class

There is a second reading which can recover individual matched positions even when every endpoint in that class has the same height. Use the private-state arms of the [two-pole register](two-registered-arms-on-the-private-triple-sheets.md). Assume the post-filling group is the free product of its exterior factor \(H\) with the independent private order-two factors generated by the \(y_s\) (and the unused second layer). This holds if the added relations are supported in the exterior factor, as follows by the free-product presentation. The first arm for Q position \(i\), from sheet 1, ends at \(y_{\sigma(i)}\). The second arm for R position \(s\), from sheet \(g\in H\), ends at \(g u_s^{-1} y_s\). Free-product normal form makes the endpoints equal precisely for \(s=\sigma(i)\) and \(u_s=g\).

Hence **one translated pole** reads the whole restriction with common height \(g\). It need not be the identity or have finite order. If \(r\) positions have that value, the restriction has at most \((k-r)!\) extensions. The root at \(g\) can be joined to the first pole through any one matched pair. To retain the graph of matches via the folding theorem it is enough to fill its \(r-1\) fundamental loops. The two-edge path from the first pole to the translated pole at a matched pair represents \(u_s\) relative to the reference edge by the native recurrence \(z_{iD}z_i=h_{iD}^{-1}\). Thus relative to one anchor pair the required exterior words are \(u_s u_{s_0}^{-1}\), at the common base sheet, up to the fixed reference paths and the bounded private recurrence cells. Bounded paths inside full link charts may be realized radially from their marked centres. A shared simply connected material diagram over the actual spine for these height comparisons suffices. The area includes the original turns and any restoration of contracted neutral bands. No proof of \(u_{s_0}=1\) is needed. [Native folding theorem](folding-register-fillings-in-an-oriented-spine.md)

For example, if the exterior subspine after the fillings has finite group of order \(q\), its full universal cover provides a simply connected diagram, embeds as an exterior component in the full universal cover, and costs \(O(qT)\) for material size \(T\). All distinct translates needed for all heights are already there. Add at most \(q+1\) full link charts of size \(O(k)\), and the private recurrence cells for matched arms. With \(T=O(k)\) and \(q=o(\log k)\), this would transfer \(k!e^{-O(k)}\) successful inputs to a superexponential unmarked sphere count. An infinite exterior group can instead be used with the relative diagrams just described.

[Permutation and raw-flag checker](verify_private_height_inversion_fibres.py)

The checker compared (1) with direct permutation enumeration on all 4,360 joint partitions for \(1\le k\le4\), including the 1,238 admissible partitions. It also compared the based addresses and signed words at every height port for all 127 ordinary private tables at \(k=1,3,5\).

### A state edge can retain a matching with no equality of signed heights

Write \(U_g,V_g\) for the two pole types on sheet \(g\), and orient the neutral reference edge \(b_g:U_g\to V_g\). Suppose one chart at \(U_1\) reads independent ordered lists of arms ending at \(V_{x_a^{-1}}\) and \(V_{x_b}\). Assume the displayed terminal sheets are pairwise distinct. For a collection of \(r\) disjoint matches on the **readable slot names**, suppose the actual filled spine has a designated native state edge of voltage \(x_a x_b\) for each matched \((a,b)\). An edge of voltage \(v\) begins at \(U_g\) and ends at \(V_{gv}\). Thus the required marked path is
\[
       V_{x_a^{-1}}\ \xrightarrow{\,b^{-1}\,}\
       U_{x_a^{-1}}\ \xrightarrow{\mathrm{state}}\
       V_{x_b}.
\]
The neutral companion changes pole type and has no effect on the sheet. Mark the two arms, the reference edges and the state edges by their different roles. The endpoints then read the pairs even if the state-edge type alone has many occurrences. Take the arms and neutral companions in a spanning tree. Adding the state edges gives precisely one fundamental loop per pair. The nonroot \(U\)-vertices must be different from the root and from one another, as they are for free distinct heights. The paths specified here use distinct edge occurrences; repeated underlying base edge types are allowed on different sheets.

For each match charge the size of a native disk diagram for this actual based loop. Its voltage equality is \(x_a^{-1}(x_a x_b)x_b^{-1}=1\). A calculation after contracting bands incurs the cost of restoring the native arms, references and state edges. Let \(L\) be the total charged size, and assume the marked root chart and arms have size \(O(k)\). Then the [folding theorem](folding-register-fillings-in-an-oriented-spine.md) gives a sphere of size \(O(k+r+L)\) retaining the matches. One marked root and a fixed palette suffice once the chart really recovers the two ordered lists. In particular, when varying auxiliary permutations one must count distinct matchings on these lists. Two internal matchings that give the same pair of visible slot names contribute just once.

For \(k=2p\) with a known bipartition into two \(p\)-slot lists, suppose \(D\) distinct bijections have such realizations and each retains at least \(r\) pairs. Any observed partial bijection has at most \((p-r)!\) extensions. At material \(O(p)\), if \(D\ge p!\exp(-O(p))\), the logarithm of the sphere count through that size is at least \(r\log p-O(p)\), since \(\log(p!/(p-r)!)\ge r\log p-O(p)\). Thus \(r\gg p/\log p\) suffices. Without a bipartition, replace \(p!\) and \((p-r)!\) by \((2p-1)!!\) and \((2p-2r-1)!!\), respectively. This is a conditional inventory bound.

There is an alternative for a height \(x\) of exact finite order \(q\ge3\). Starting at its positive arm endpoint \(V_x\), repeat the neutral inverse followed by the native \(x\)-arm \(q-2\) times. It ends at \(V_{x^{q-1}}=V_{x^{-1}}\) without visiting sheet 1. For distinct retained cyclic subgroups meeting only in the identity these interiors are disjoint, provided all the other marked endpoints also avoid them. A native diagram for the resulting fundamental loop uses the relation \(x^q=1\), with the actual signed-arm and reference conversions charged. The total number of extra path edges is at most \(2\sum q\). This allows the orders to grow when the path and filling costs still fit the entropy budget.

### One boundary slope suffices for an off-root path

Consider one of the [paired state cycles](two-independent-height-excursions-in-a-paired-state-cycle.md). Suppose actual fillings and port readings give a state \(y\) and a height \(x\) such that one numerical list exposes the endpoint \(y^{-1}\) and the opposite numerical list exposes \(x^{-1}\). Suppose these two group letters freely generate a factor, and distinct matched pairs use independent such factors. The single peripheral word needed here is
\[
                               q=y^{-1}x .
\]
Assume there is an embedded boundary annulus with this based slope and an actual short path to its basepoint. Attach \(T^2\times I\) along an annulus of primitive slope in one boundary torus, identifying that slope with \(q\). By van Kampen the new group is \(G*_{\langle q\rangle}\langle q,t\mid qt=tq\rangle\). The injections hold because \(q\) has infinite order. This requires only one annulus. Use independent such attachments when the annuli are disjoint. A based conjugate slope also works provided the conjugating path and the conversion diagrams are charged.

From the first exposed endpoint the successive voltages can follow
\[
           y^{-1},\quad q,\quad qt,\quad t,\quad q^{-1}t,\quad
           q^{-1},\quad x^{-1}.
\]
The steps multiply on the right by \(x,t,q^{-1},q^{-1},t^{-1},y^{-1}\). None of the displayed vertices is the identity. They are distinct by free-product normal form with amalgamation and the free independence of \(x,y\). With one attachment in each independent factor these displayed sets for different pairs are disjoint. The meridian square supplies the commuting relation; the two terminal equalities only use \(q=y^{-1}x\). The extra neutral companions for pole types must be included, as in the state-edge construction above.

To apply the folding theorem, charge the actual paths and disk diagrams implementing these steps, including restoration of contracted bands. Require the material paths to retain the indicated pairs, including their intermediate ports if a step is expanded into a longer path. Disjoint voltages at the displayed vertices alone do not certify those expansions. Under these conditions the preceding partial-matching bound applies to the opposite numerical lists. Having many individual boundary circuits of the cyclic slope does not yet supply disjoint embedded annuli with the stated based paths and cost.

One may test disjointness in a cover of the capped spine. For example, the covering subgroup generated by the based slopes \(q_i\) closes every one of their based loops on the root coset. For a two-band loop with first transport \(v_i\), its two turns occur on cosets \(H,Hv_i\), so projected crossings between the second turns can disappear. The actual lifted turns on the same disk must remain disjoint. The folding cost concerns the material selected in that cover and the retained charts; using a large cover alone gives no bound on this cost.
