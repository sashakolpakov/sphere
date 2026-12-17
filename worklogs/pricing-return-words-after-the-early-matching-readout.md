# Actual word cost after the early matching readout

Use the [five-site paths](an-anchored-five-site-schedule-and-its-insertion-cost.md) on \(n\) positive stations with two full orders \(C,A\). Use the [early matching readout](reading-a-matching-on-one-odd-phase-of-two-full-clocks.md). Mark the numerical \(y\)-positions on the first endpoint and their paired occurrences on an early heavy layer. All marked stations are active on that layer. Allow a bounded number of complete heavy layers before and including it. Afterwards use any single-interval activation schedule and select any whole cycles \(D\) of \(A_SC_S\) on the active support \(S\), with both subscripts denoting first return. End with the designated root station and the original special-guard comparison.

There is a native occurrence table of size
\[
                   B\le O(n)+\sum_{D\text{ after the marks}}(2|D|+2).
\]
The implied constant can depend on the number of early layers. This prices the cycles on the active sheets, even when their intervals in either full order are long. The table preserves the matching and the full nonabelian group given by the selected returns. The six-word realization costs \(10B\) tetrahedra. This applies to the ordinary five-name chart.

Keep each singleton used to pin an \(a_j\) or \(y_j\). Erase all other \(a_j\) for \(j\ne0\) and all unmarked \(y\)-names outside their pins. From the \(L_1\) singleton of a marked name erase every heavy occurrence after the mark, back to the paired layer, as well as its unprotected occurrences on the other side up to the first endpoint. Copies between its two marks cost at most the early layer budget. Use the actual \((x_j,d_j)\) template at \(H_1\) to erase its complete copies in both directions up to the separated light occurrences, as in the five-site proof. No readout uses these names. The first endpoint's \(a\)-cycle now consists solely of \(a_0\), so this is a physical singleton. Erase its other copies. [Adjacent-copy operations](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-an-aligned-copy-of-an-arbitrary-relator)

For \(1\le j<n\) the only remaining occurrences of \(x_j,d_j\) belong to the three actual bigons
\[
                 (c_j,x_j),\quad (x_j,d_j),\quad (d_j,c_{-j}).
\]
[Suppress this odd chain](suppressing-odd-chains-of-two-letter-returns.md). The resulting bigon \((c_j,c_{-j})\) uses precisely the two old light slots of its endpoints. The other light rows have no occurrence of either endpoint. Keep the exceptional names at the numerical wrap.

On a heavy stage where positive station \(j\) is inactive, an interval in the \(C\)-bank that meets \(c_j\) also meets the immediately following ordinary guard \(c_{-j}\), or meets neither. Ordinary guards stay inactive on the heavy path. After the preceding erasures these names are consecutive outside the early \(y\)-marks. The \(T\) endpoint has the same adjacency. At the first endpoint it holds for every unmarked station. For an unmarked station walk its light bigon backwards towards the close of its heavy interval and forwards through the first endpoint up to its opening. This erases the complete copies outside that interval. If a station is marked, the backwards walk erases all complete copies after it closes, and its opening occurred no later than the marked layer. Its remaining pre-mark copies cost at most the linear prefix budget. A pair missing from an omitted return is missing from both rotations, so each deletion uses the adjacent occurrence in both endpoint circles.

After the marks, a selected cycle \(D\) traverses exactly \(|D|\) numerical \(C\)-intervals. Each leaves an active \(j\) just before its ordinary guard and ends at \(c_{C_Sj}\), contributing at most two active letters. The exceptional names \(c_n,c_0\) occur at most once each per physical row. All intervening inactive ordinary pairs have been erased. The \(A\)-intervals carry no remaining letter. The end comparisons, singleton and bigon templates, and early layers have total size \(O(n)\). Both protected marks remain on their original variables. The decoder needs only a fixed alphabet of occurrence marks and a circular origin. [Verification on the actual column rotations](verify_cost_after_the_early_pair_readout.py)

## Normal generation for every bipartite matching

On \(2h\) positions let the matching \(M\) carry the first half to the second by an arbitrary bijection \(\sigma\). Use two phases. Write \(E_i,X_i\) for the even and odd slots at position \(i\), starting with \(i=0\). The numerical roster \(C\) alternates \(E_i,X_i\); the opposite roster \(Q=A^{-1}\) alternates \(E_i,X_{Mi}\) in the same order of \(i\). The even-only layer equates all even heights. The full layer gives mate inversions relative to this common height and records the matching on its odd slots. Use \(*=E_0\) for the final root, rotating the station numbering as needed.

Describe the remaining masks backwards, so masks grow in the proof and decrease in the actual path after the full layer. Begin with \(*\). In **any** order insert, for each \(0\le j<h\), first the data slot \(d_j=X_j\) and then its own anchor \(e_j=E_{j+1}\). All other slots can be dropped upon leaving the full layer. Once both slots for each index of a subset are present, write its indices in increasing order \(i_1,\ldots,i_t\) and in increasing order of \(\sigma\)-image as \(w_1,\ldots,w_t\). The restricted rosters are
\[
   (*,d_{i_1},e_{i_1},\ldots,d_{i_t},e_{i_t}),\qquad
   (*,e_{i_1},\ldots,e_{i_t},d_{w_1},\ldots,d_{w_t}).
\]
Their return product \(H=Q_S^{-1}C_S\) is one cycle. In fact \(d_{i_j}\) goes to the preceding anchor (\(*\) for \(j=1\)), which goes to the predecessor of \(d_{i_j}\) in the second roster. The last anchor lies between the first and last data items of that roster on the resulting circuit. The initial one-site product is also a single cycle.

Insert the next data slot. Let \(i,q\) be its predecessors in the respective rosters. The two new return cycles have lengths
\[
       1+\delta_H(q,i),\qquad 2t+1-\delta_H(q,i),
\]
where \(\delta_H\) counts forward steps. Indeed the new product is \((q\,d)H(i\,d)\) with \(d\) the inserted slot and the old \(H\) extended by fixing it. One daughter runs from \(i\) to \(q\) and around to \(i\), with the other containing \(d\). For \(q=Hi\) the latter is a singleton. Select just the shorter daughter, of length \(\ell_j\). In its height word the new data letter occurs **once**, as a source at \(d\) or as an inverse at the preceding site \(i\). All its other letters are earlier data or anchors. The next anchor insertion restores the single cycle and requires no selected word.

Normalize by the even height and apply the final root pin. Induction gives \(x_{d_j}=1\) for every data slot. The full-layer inversions kill their mates. This proves normal generation in the full nonabelian flag-stabilizer presentation. The size, including the matching readout, is \(O(h+\sum_j\ell_j)\). The insertion order is free for each input. A superexponential lower bound would follow from a stock whose logarithmic count grows faster than this budget after optimizing the order. The worst-case upper estimate from the displayed lengths is quadratic. [Direct check of both daughter lengths and the single occurrence](verify_successive_data_and_anchor_insertions.py)
