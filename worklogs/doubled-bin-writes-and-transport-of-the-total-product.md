# Two writes per bin access isolate the relative endpoint distances

Given a nonempty word \(b_1,\ldots,b_r\) on ordered bins \(1,\ldots,m\), double each occurrence consecutively. The stable sort of the doubled word retains the original stable permutation. Delete the even natural indices in the sorted list and renumber the odd ones. In particular the [sparse binary merge stock](sparse-switch-entropy-and-exact-portal-merge-prices.md) retains its full entropy. This construction places one marker after each data item, including the final one. An exact sphere certificate for the resulting order only needs words in the \(r-1\) interior marker letters for its variable geometry.

## The independent coordinates

In the [direct stable-bin certificate](repeated-sparse-enrichment-and-the-added-permutation.md#many-different-added-orders-from-ordered-bins), let \(X_i\) be the current pointer of bin \(i\), initially 1. At a write replacing \(X_i\) by a fresh pointer \(X'_i\), the active word is \(X_i^{-1}X'_i\) and the suffix is \(Q=\prod_{j>i}X_j\) in bin order. Consecutive suffixes contribute \(Q_t Q_{t+1}^{-1}\). The terminal suffix and the baseline are charged separately. The total natural conjugated product equals the full current bin product.

Use \(2r\) independent generators \(e_1,f_1,\ldots,e_r,f_r\), with \(e_t\) the data letter and \(f_t\) its marker. Keep potentials \(P_0,\ldots,P_m\), initially all one. After writing data at \(a=b_t\), arrange
\[
 X_i=P_{i-1}^{-1}P_i\quad(i\ne a),\qquad
 X_a=P_{a-1}^{-1}G P_a,\qquad G=P_a e_t P_a^{-1}.
\]
The first write uses \(e_1\). Between data events \(a=b_t\) and \(b=b_{t+1}\), put \(\delta_t=P_a^{-1}P_b\), measured before the marker write. For \(a\ne b\) take \(\epsilon=1\) on a rise and \(-1\) on a fall. Left multiply the potentials with indices in \([\min(a,b),\max(a,b))\) by \(U=P_a f_t^\epsilon P_a^{-1}\). Denote the updated potentials by \(P'_i\). The endpoints \(P_0,P_m\) stay at one. Put \(G'=P'_b e_{t+1}(P'_b)^{-1}\).

Only the two boundary pointers change. Write the marker at \(a\) first, so the old bin obtains its ordinary edge difference \((P'_{a-1})^{-1}P'_a\). Write the data at \(b\) second, giving it the new exceptional value \((P'_{b-1})^{-1}G'P'_b\). On a rise the changed pointers are \(P_{a-1}^{-1}UP_a\) and \(P_{b-1}^{-1}U^{-1}G'P_b\). On a fall they are \(P_{a-1}^{-1}U^{-1}P_a\) and \(P_{b-1}^{-1}G'UP_b\). All other old edge differences are preserved since their two endpoints received the same left translation. Substituting \(G,G',U\) shows that the two physical active words in either case are exactly
\[
                 e_t^{-1}f_t,\qquad
                 \delta_t^{-1} f_t^{-1}\delta_t e_{t+1}.
\]
For a plateau, keep all potentials fixed, put \(\delta_t=1\), and replace the exception successively by \(P_a f_tP_a^{-1}\) and \(P_a e_{t+1}P_a^{-1}\). This gives the same two active words. At the last bin only the final marker is written, with active \(e_r^{-1}f_r\).

Each newly written raw pointer is the previous pointer times its displayed active. Its image ends in its own new generator with the entire preceding word on older generators. These images give a triangular automorphism. Explicitly, for an image \(x_j\mapsto V_j g_j\), the inverse sends \(g_j\) to the already inverted image of \(V_j^{-1}\), followed by \(x_j\). Thus the independent marker used to move the exceptional product is charged both in rank and in its active word.

## The exact weighted inventory

Write \(F=\#\{t:b_t>b_{t+1}\}\). The neutral turn between a data item and its marker is empty, since updating the same bin does not affect its suffix. Put \(\theta_t\) for the turn from that marker to the next data item. Its endpoints have suffixes \(P_a^{-1}\) and \((P'_b)^{-1}\). The first identity follows by taking the product of the ordinary bins strictly to the right of \(a\). For the second, the suffix at \(b\) is unaffected by its own data write and equals the product of the ordinary final bins strictly to its right. Therefore
\[
 \theta_t=P_a^{-1}P'_b=
 \begin{cases}
 \delta_t&a<b,\\
 f_t^{-1}\delta_t&a>b,\\
 1&a=b.
 \end{cases}
\]
In particular the final accessed endpoint satisfies \(P_*=\theta_1\cdots\theta_{r-1}\). The terminal suffix is \(P_*^{-1}\). The baseline is \(P_* f_r^{-1}P_*^{-1}\), since the first suffix was empty. The distance words use only strictly earlier markers, so their conjugations around the fresh \(f_t\) are reduced at both ends. Charging active words twice and all other words once gives exactly
\[
 W=8r-1+5\sum_{t<r}|\delta_t|+F+3|P_*|.
\]
Since \(|P_*|\le F+\sum_t|\delta_t|\), the genus-\(2r\) register produces a sphere on at most \(160r+32F+64\sum_t|\delta_t|\) tetrahedra, hence on at most \(192r+64\sum_t|\delta_t|\). For \(r=1\) the path is empty and \(W=7\).

An arbitrary automorphism \(\beta\) of the group on \(f_1,\ldots,f_{r-1}\) can be applied while fixing all data letters and the final marker. Put \(g_t=\delta_t^{-1}f_t\delta_t\). The \(g_t\)'s form a second free basis by triangular conjugation. In the new chart the exact price becomes
\[
 W_\beta=4r+3+
 2\sum_{t<r}\bigl(|\beta(f_t)|+|\beta(g_t)|\bigr)
 +\sum_{t<r}|\beta(\theta_t)|+3|\beta(P_*)|.
\]
Here the separated data letters and final marker are in a disjoint free factor. This gives an optimization over two bases, an ordered list of neutral steps and its endpoint, with no hidden charge for moving the total product.

The untransformed distance has a simple check in first homology. For an earlier nonconstant step \(s<t\), the exponent of \(f_s\) in \(\delta_t\) is \(\epsilon_s(\mathbf 1_{b_{t+1}\in I_s}-\mathbf 1_{b_t\in I_s})\), where \(I_s=[\min(b_s,b_{s+1}),\max(b_s,b_{s+1}))\). A plateau contributes zero. Left translation adds the abelianized new letter to exactly those potentials. Whether a change of basis gives \(o(r\log d)\) weighted cost on enough of the depth-\(d\) stock remains open.

The [checker](verify_doubled_bin_marker_words.py) reconstructs and inverts the pointer automorphism, compares every physical word with the original direct certificate, and checks the exact price under a further automorphism. It covers all 363 nonempty words through length five on three bins and sends twelve disk systems through the geometric compiler.
