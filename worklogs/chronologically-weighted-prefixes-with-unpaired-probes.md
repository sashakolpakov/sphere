# A weighted spatial prefix determines information without paired probe halves

Assign weights \(a_1,\ldots,a_m\) by **red chronological index**, using a fixed rule independent of the unknown green permutation. Let \(h=\max_x\#\{i:a_i=x\}\). Suppose one reading of a marked sphere produces separately ordered numbers \(R_1,\ldots,R_m\) and \(G_1,\ldots,G_m\) such that for the true assignment of rank \(\pi(i)\) to red station \(i\),
\[
              R_i+G_{\pi(i)}
                =P_{\pi(i)},\qquad
              P_j=\sum_{\pi(k)<j} a_k .
\]
Known corrections depending only on the red index or only on the green rank can first be subtracted from the corresponding list. A choice among a bounded number of corrections per station contributes only \(\exp(O(m))\) readings if it can be specified without knowing its partner.

For any two fixed lists the number of compatible permutations is at most
\[
                  (mh)^{\lfloor m/2\rfloor}.
\]
Read green ranks from smallest to largest in consecutive pairs. When a new pair \(j,j+1\) starts, its prefix \(P_j\) is known from the choices for smaller ranks; \(P_1=0\). Guess the red partner \(i'\) of rank \(j+1\), with at most \(m\) possibilities. Its equation gives \(P_{j+1}=R_{i'}+G_{j+1}\). Therefore the red partner of rank \(j\) has known weight \(P_{j+1}-P_j\), leaving at most \(h\) choices. Check the equation for rank \(j\), update the prefix by both weights, and continue. If \(m\) is odd the final unused red station is forced. This proves the bound without a typicality restriction and without requiring nonnegative or distinct prefix sums.

For example \(a_i=1+((i-1)\bmod B)\) has \(h=\lceil m/B\rceil\). For \(2\le B\le m\), division of \(m!\) by the fibre bound gives log count at least \((m/2)\log B-O(m)\). A uniform size \(N=O(m)\) with at most \(\exp(O(N+m))\) marked readings would therefore suffice for unbounded \(B\). With distinct weights the saving is at least \((1/2)m\log m-O(m)\), so \(N=o(m\log m)\) would suffice in that case. The weights need not be stored as repeated strands if one independently registered collection of integral cycles is indexed by red time: multiply their linking values by the prescribed weights when decoding. If an unknown partner is required to assign the weights to a physical half, the hypothesis of this result remains to be proved.

## How the weighted prefix arises

For the [later-shortcut calculation](exterior-red-meridian-closures-and-the-green-surrogate.md#orientation-of-a-later-shortcut-through-a-restored-front-pole), weight the positive through-segment of donor \(k\) by \(a_k\). The original southeast rectangle reading is the sum of \(a_k\) over earlier smaller donors. The shortcut with its cancelling sign adds the sum over later smaller donors. Their sum is \(P_{\pi(i)}\). For all unit weights it is just \(\pi(i)-1\); separate lists could then satisfy the equation for all permutations. Distinguishable red-indexed weights make consecutive prefix differences informative. The geometric requirements include separated probe halves and a valid interpretation of the weighted measuring cycle on the final chart.

More explicitly, let \(T_i\) and \(S_j\) be the two lists of measuring limbs separately closed using opposite returns along the same specified auxiliary connection. Then the through-measure for an unknown match would be \(T_i+S_{\pi(i)}\). The chronologically weighted lower sum \(\sum_i a_i T_i\) is already determined. The upper sum \(\sum_i a_i S_{\pi(i)}\) can depend on the whole permutation. Removing it for free is justified only with further control of its linking with the probe halves; the counting lemma itself supplies no such control.
