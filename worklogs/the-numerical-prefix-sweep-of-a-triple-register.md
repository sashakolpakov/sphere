# A prefix of closed gates gives all the triple comparisons

Let the first bank contain \(h=3k\) positions and let \(p\) cycle its prescribed triples. On the numerical circle of \(m=2h\) sites put \(I(i)=i+h\pmod m\) and pair \(i\) with \(\phi i=I(p^{-1}i)\) for each first-bank site. Start with the six actual heavy stages of the [hexagon construction](hexagon-height-comparisons-and-shared-root-fillings.md). A continuation of its gate schedule enforces **every** relation
\[
                     S_i=U_{p^{-1}i}\qquad(0\le i<h).
\]
The lower numerical phase-two and upper numerical phase-one slots therefore give the entire permutation of triples in the Cayley complex. The following cost bound is quadratic.

Write \(E_i=x_{0_i}, U_i=x_{1_i}E_i^{-1}, W_i=x_{1_i}x_{2_i}^{-1}, S_i=U_i^{-1}W_i\). The early native rows give \(x_{3_i}=x_{1_i}\), \(E_i=E_{i+1}\), \(U_{Ii}=U_i^{-1}\), and \(W_{\phi i}=W_i^{-1}\). Complete all phase-one stations to \(T\). In the last of the six stages phases zero, two and three are at \(H_3\).

For station \(a\) let \(L_a=(c_{-a},c_{+C a})\) be the actual pair of consecutive C letters on its outgoing C-arc, with \(C\) the numerical successor of the *station*, and the special seam label used for the guard after station \(4m\). The four arc values in each packet are \(U_i^{-1},W_i,W_i^{-1},U_i\). In a proof with the individual \(E_i\), replacing the last arc by \(U_i\) uses just the neighbouring comparison \(E_i E_{i+1}^{-1}=1\).

For an active pair \(i,v=\phi i\) leave both its ends at \(H_3\) on phases two and three. At a retired pair set these four stations to \(T\). The serialized updates of one pair need no retained intermediate word. On starting along the outgoing C route of packet \(i\), the true word and the endpoint packet are
\[
\begin{array}{c|c|c}
 &\text{word}&\text{next arrival}\cr
\text{active}&G_i=L_{0_i}L_{1_i}L_{3_v}&v+1\cr
\text{retired}&Q_i=L_{0_i}L_{1_i}L_{2_i}L_{3_i}&i+1 .
\end{array}
\]
In the active case the phase-two station transfers to the A side of phase one at \(v\), which exits via phase three at \(v\). In the retired case the C path traverses the four phases in order. In both cases the unused A return moves backwards on the numerical circle of packets, carrying no C letter. In particular \(G_i\) reads \(t_i=U_i^{-1}W_iU_v\), \(G_v\) reads \(t_i^{-1}\), and \(Q_i\) reads the identity. These are actual positive rows before evaluating their C letters against the light bigons.

Keep the exceptional phase-zero gate at site zero at \(H_3\). Move the other zero gates to \(T\) successively at numerical sites \(1,2,\ldots,m-1\). After switching the gate at \(b\), arriving at a site in the prefix \([0,b]\) continues along that prefix in cyclic numerical order. At an unprocessed suffix site the two rails instead turn back to that same site's outgoing packet. More explicitly, after a packet ending at \(v\), the next starting site is \(v+1\) for \(v<b\), zero for \(v=b\), and \(v\) for \(v>b\). This follows by running the backward A rail until the preceding gate still at \(H_3\).

At each second-bank site \(b\), put \(i=\phi b\). Retire this edge immediately *after* taking its comparison. At this instant \(i,b\) are the only active matched endpoints both in the prefix. Every other active edge reached from the prefix goes to one isolated suffix station and immediately back. The return starting at \(i\) therefore contains \(G_i\) exactly once, no \(G_b\), and otherwise complete excursions \(G_jG_{\phi j}\) or individual retired packets \(Q_j\). The opposite return has \(G_b\) exactly once. Equivalently the cyclic prefix is cut at the two endpoints of its sole active loop. Taking the shorter actual daughter gives \(t_i=1\), since all other factors cancel by the previously established relations. At the end complete the remaining heavy moves and take the original special, light and numerical rows.

For a separating quotient take one independent vector \(e_i\) per first-bank site in \(\mathbf F_2^h\). Put \(E=0\), \(U_i=U_{Ii}=e_i\), \(S_i=e_{p^{-1}i}\), and \(W_{\phi i}=W_i=U_i+S_i\). Then \(S_{I(p^{-1}i)}=e_i\). The uniform twelve-arc stage-four rows give twice a sum on the triple and vanish. One can check the sign directly by substituting \(U_{Ii}=U_i^{-1},W_{\phi i}=W_i^{-1}\): if \(p=(a\ b\ c)\), their cyclic words reduce to the identity or to \((S_a S_c S_b)^2\), up to inversion and rotation. Every other initial, final and prefix row also vanishes. Thus the true equalities between the two marked rosters are precisely those specified by \(p\). Indeed the upper phase-one tip at \(I j\) has height \(x_{1_{Ij}}^{-1}=E_{Ij}^{-1}U_j\), and the lower phase-two tip at \(i\) has height \(E_i^{-1}S_i\). This supplies \(h!/(3^k k!)\) possible labelled oriented-triple registers. A cyclic origin and fixed face-role marks suffice to read the positions. [Numerical face inverse](decoding-one-numerical-polygon-after-register-folding.md)

There are \(k\cdot3\) additional rows, each with at most \(8m\) actual C letters. The existing positive table has \(100m-1\) columns. The based conversion charges the neighbouring \(E\)-equalities locally at their translates and uses one shared chain at the numerical root. This gives the Cayley register at the stated quadratic budget. The small raw comparisons needed for a superexponential sphere lower bound have not been obtained here.

One tempting erasure uses the actual all-active row \(G_jG_{\phi j}\) for each pendant encountered before its retirement. After retirement, phases one, two and three in \(Q_j\) become adjacent numerical return pairs, and the light chain through \(x,d\) supplies their opposite-end templates. At phase zero the letter \(c_{+0_i}\) belongs to the packet *ending* at \(i-1\), whereas \(c_{-0_i}\) belongs to the packet *starting* at \(i\). Those packets can retire at different times. Erasing another pendant can also create a new adjacency between nonconsecutive packets. An estimate for the final physical length must account for these actual reallocations of occurrences.

The [checker](verify_hexagon_prefix_returns.py) traces both daughters in the original five-site permutations. It compares their literal C rows with the formulas, checks both signed reductions, checks the Euler equality for the full shortened positive array, and verifies the independent-vector quotient on every retained occurrence.
