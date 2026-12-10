# Fixed outer blocks in the normalized clock

The normalized optional four-cycle source has an exact direct-sum decomposition beyond Hamming weight. Its repeated pieces are indexed by frozen outer strings of three-bit blocks. Grouping these pieces in the actual two-bank port costs linear size. The remaining primitive pieces still contain factorial-order populations.

This result concerns invariant subnetworks. A primitive piece can have several connected components. The construction gives a positive transfer to supplied ports for those pieces, and leaves their geometric cost to be supplied.

## The two registers

First take \(d=3r+1\), so the original number of addresses is \(H=4\cdot8^r\). In the coordinates of the [weight-layer normalization](weight-layer-ports-for-bounded-clock-four-cycles.md#fixed-coordinates-for-the-two-registers), the traveller register has a \(3r\)-bit word \(t\) and the parked register has a \((3r+1)\)-bit word \(p\). Their original numerical addresses are \(4t+1\) and \(2p\). The remaining addresses, congruent to three modulo four, are fixed.

Read three-bit digits from low to high. At phase \(k\in\{0,\ldots,r-1\}\), choose any lower string of \(3k\) bits and upper string of \(3(r-k-1)\) bits. The four slots have the following common outside strings:

\[
       P_5,\quad T_1,\quad T_4,\quad P_{10}.                 \tag{1}
\]

Here the traveller middle block has three bits and numerical value 1 or 4. The parked middle block has four bits and value 5 or 10. On the ordered list (1), the optional update replaces the four occupants \((g_0,g_1,g_2,g_3)\) by \((g_1,g_2,g_3,g_0)\). All other slots stay fixed. Increasing \(k\) gives the original temporal order. Supports within one phase are disjoint.

There are

\[
                         E_r=r8^{r-1}                       \tag{2}
\]

independent optional bits. The literal flow inverse proves that all \(2^{E_r}\) endpoint permutations are distinct.

## Frozen outer strings

Put

\[
             B=\{0,3,6,7\},\qquad A=\{1,2,4,5\}.
\]

For a traveller, remove its maximal low-end string of digits in \(B\), then its maximal high-end string of digits in \(B\). For a parked word use the same procedure from its two ends. Its length always has the form \(3\ell+1\) after removing whole three-bit blocks. Record the low string \(u\), the high string \(v\), the remaining block count \(\ell\), and the remaining binary word. Store \(u\) from low to high and \(v\) from high to low.

Every four-cycle (1) has exactly the same \((u,v,\ell)\) at all four slots. After removing those strings it is exactly a switch of the \(\ell\)-block network, at phase \(k-|u|\), with the same cyclic direction.

Here is the end check. A phase-zero traveller has first digit 1 or 4. A phase-zero parked word has first three bits 5 or 2. Thus none of its four slots begins with a digit in \(B\). A switch at a later phase leaves the first three bits literally unchanged at all four slots. Hence either all four slots share a first \(B\)-digit, which can be removed, or none does. At the upper end the corresponding parked three-bit values are 2 and 5. The same argument applies there. Iteration proves the claim and the complete agreement of the remaining outside strings. It also proves invariance along every sequence of optional switches.

Call the \(\ell\)-block subnetwork whose two end triples belong to \(A\) the primitive piece. There is one copy for every pair of outer strings \(u,v\in B^*\) with total length \(r-\ell\). Consequently its multiplicity is

\[
                         (r-\ell+1)4^{r-\ell}.               \tag{3}
\]

Slots with \(\ell=0\) are fixed. In each other copy, the old global phase is the primitive phase plus the constant \(|u|\). This preserves the complete order of its switches. Different copies have disjoint slot sets, so their endpoint permutations form an actual direct sum.

For a general depth, write \(d-1=3r+s\), with \(s\in\{0,1,2\}\). The unused high \(s\) bits give \(2^s\) independent copies of this construction. Those extra bits have the same value at every slot of a switch.

## Exact sizes and the surviving count

Keep all slots in a primitive piece, including its fixed slots. Its size is

\[
 M_1=9,\qquad
 M_\ell=\frac34\,8^\ell\quad(\ell\ge2).                       \tag{4}
\]

For \(\ell\ge2\), the traveller's first and last three-bit blocks are disjoint. Their four allowed values give \(8^\ell/4\) words. The parked word has length \(3\ell+1\), giving \(8^\ell/2\) words under the two end conditions. For \(\ell=1\), there are four traveller words and five parked words. The latter have values \(2,4,5,9,10\).

The number of optional bits in the primitive piece is

\[
 E^{\mathrm{prim}}_1=1,\qquad
 E^{\mathrm{prim}}_\ell
       =\frac{\ell+2}{4}\,8^{\ell-1}\quad(\ell\ge2).          \tag{5}
\]

At an interior phase, each end independently passes its four-out-of-eight test, giving one quarter of all contexts. At either end phase, the selected middle block already passes that end's test, and the other end contributes one half. Adding the \(\ell-2\) interior phases and the two end phases proves (5).

Equations (2), (3), and (5) satisfy the exact identity

\[
 r8^{r-1}
   =\sum_{\ell=1}^r
      (r-\ell+1)4^{r-\ell}E^{\mathrm{prim}}_\ell.             \tag{6}
\]

Fixing all switches outside a single primitive piece to zero preserves the source's injectivity. Thus it has exactly \(2^{E^{\mathrm{prim}}_\ell}\) distinct endpoint permutations. For \(\ell\ge2\),

\[
 E^{\mathrm{prim}}_\ell=\frac{\ell+2}{24}M_\ell
                      =\frac1{72}M_\ell\log_2 M_\ell+O(M_\ell).
                                                                    \tag{7}
\]

The single untrimmed \(r\)-block piece already contains a fraction \((r+2)/(4r)\) of all optional bits. More generally, the fraction carried by pieces with \(s=r-\ell\) removed blocks, for \(\ell\ge2\), is exactly

\[
             \frac{(s+1)(r-s+2)}{4r}\,2^{-s}.                \tag{8}
\]

Its first moment is bounded uniformly in \(r\), including the final \(\ell=1\) term. This particular trimming removes only a bounded average number of blocks when a switch is chosen uniformly. Equation (7) identifies the numerous residual source requiring a cheaper realization.

## Linear physical grouping

Let \(\widehat t_n\) denote size in the prepared two-bank normal form. Use the [relative transpose and direct-sum shells](rectangular-permutation-products-in-sphere-tangles.md) and [prepared variable-width cabling](prepared-strands-for-composition-and-cabling.md). All grouping operations below are fixed independently of the optional bits.

For a register with \(3r+\epsilon\) bits, where \(\epsilon=0\) or 1, expose its low three-bit digit by an eight-way rectangular transpose. Put the four \(B\)-digit packets into recursive calls, retaining their digit as part of the packet name. Combine the four stopping packets and restore numerical order on their unparsed words with a second fixed transpose. Repeat inside the continuing packets. For the size \(L_r\) of this prepared grouping port,

\[
                   L_r\le4L_{r-1}+C\,2^\epsilon8^r,
 \qquad L_r=O(2^\epsilon8^r).                               \tag{9}
\]

This accounts for the source and destination end charts. Each recursive packet keeps its entire supplied interior.

Apply the corresponding high-end grouping to every stopped packet. After removing \(a\) low digits there are at most \(4^a\) such packets, each with at most \(2^\epsilon8^{r-a}\) slots. Their total grouping cost is bounded by

\[
 C\,2^\epsilon\sum_{a=0}^r4^a8^{r-a}=O(2^\epsilon8^r).       \tag{10}
\]

The existing restriction on the low end is retained. It can be implemented by omitting zero-width strands of the corresponding full-register grouping port. Inside each final packet restore the numerical order of its remaining word. This is part of the fixed transpose construction.

First separate the original parked, traveller and fixed residue registers by a constant number of rectangular transposes. After the two groupings, pair the parked and traveller packets with the same \((u,v,\ell)\). There are \(O(r4^r)\) coarse packet positions. A generic permutation port on these positions costs \(O(r^2 4^r)\), which is \(O(8^r)\). Cable each coarse position by its actual packet width. The total fine width is \(H\). Thus this last registration also costs \(O(H)\). Within a primitive packet the fixed order is its numerical traveller list followed by its numerical parked list.

Install the supplied primitive ports and undo the fixed grouping. Prepared composition retains coefficient one on their sizes. For the aligned depth this gives

\[
 \widehat t_H(G)\le CH+
 \sum_{\ell=1}^r
 \ \sum_{\substack{u,v\in B^*\\|u|+|v|=r-\ell}}
       \widehat t_{M_\ell}(G_{u,v}).                        \tag{11}
\]

Fixed residual slots use identity strands. The original clock permutation differs from \(G\) by its [fixed linear-size baseline port](bounded-clock-flows-on-a-fixed-ribbon-surface.md#two-tokens-per-colour-and-independent-commuting-squares), so the same estimate applies after that composition. For the other depths, add the \(2^s\) independent high-bit copies.

## Reachability and checks

The support components here are the orbits of the group generated by the switches, allowing repetitions. The counted source continues to use its fixed chronological schedule.

The traveller transitions inside a fixed three-bit signature freely exchange 1 and 4. Replacing both by a symbol \(\star\) therefore collapses each such traveller cube. A parked word joins the signatures obtained from all its eligible four-bit windows at positions \(3k\). These two operations give an exact finite graph for the full connected components.

Adjacent eligible phases give the signature relations \(\star2\leftrightarrow2\star\) and \(\star5\leftrightarrow5\star\). Distant phases can change intermediate digits. For example

\[
             (\star,0,5)\longleftrightarrow(2,\star,\star)
\]

occurs in a three-block component. The primitive pieces in (11) can therefore have further internal structure that requires its own analysis.

The [verifier](verify_clock_outer_blocks.py) checks all 219,345 switches through six blocks. It compares the four complete reduced slot words and their shifted phases, checks (3)--(6) and the literal packet sizes, and executes the stable grouping through four blocks. Through four blocks it also compares the entire switch set to the independently normalized literal stack flow.

The exact active-component census is:

| Blocks \(r\) | Optional bits | Active components | Largest active component |
|---|---:|---:|---:|
| 1 | 1 | 1 | 4 |
| 2 | 16 | 11 | 12 |
| 3 | 192 | 90 | 54 |
| 4 | 2,048 | 650 | 330 |
| 5 | 20,480 | 4,365 | 2,190 |
| 6 | 196,608 | 27,970 | 15,458 |

These are combinatorial checks. The physical port estimate uses the cited relative shell and cabling lemmas.

Words independently audited the four end tests, the exact primitive counts, and the two stable grouping passes with their zero-width and coarse packet charges. No additional geometric hypothesis was needed beyond the cited prepared-port interfaces.

    python3 -B worklogs/verify_clock_outer_blocks.py
