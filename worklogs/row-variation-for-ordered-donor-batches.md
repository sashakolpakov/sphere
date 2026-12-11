# Pricing row changes in an ordered batch schedule

In the [one-sided register](encoding-balanced-cuts-from-preferred-cap-fragments.md#an-asymmetric-family-with-zero-successor-loss) each sample uses the most recent value of every lower row. A direct sphere construction for the same schedules can charge the distance moved inside each row, even when the row takes long values far from the identity. No cap or reservoir padding is needed beyond the standard single-use donor construction.

Read a word of row indices \(h_1,\dots,h_n\). Initially each row holds the identity. At event \(i\) write a new independent variable \(X_i\) to row \(h_i\), replacing \(X_{\pi(i)}\), where \(\pi(i)\) is the previous event in that row and \(X_0=1\). Just before the write let \(K_i\) be the product of the active values of all strictly lower rows, in increasing row order. Put \(D_i=X_i X_{\pi(i)}^{-1}\). Word lengths below can be measured after any simultaneous free-basis change on the \(X_i\).

Rank the events by increasing \(h_i\), breaking ties by **decreasing** event time. In the resulting permutation an earlier event has smaller rank than \(i\) precisely when its row is strictly smaller. Given the row multiplicities the permutation recovers the word. For instance, \(d\) rows with \(k\) writes each give exactly \(n!/(k!)^d\) permutations, \(n=dk\).

Use the new free basis

\[
                  Y_i=K_iD_iK_i^{-1}.
\]

Indeed all quantities in this assignment except \(X_i\) belong to earlier events, and \(X_i=K_i^{-1}Y_iK_i X_{\pi(i)}\). For any threshold row \(j>h_i\), the entire product of rows strictly below \(j\) is multiplied on the left by \(Y_i\). The factors after row \(h_i\) cancel when the new product is multiplied by the inverse of its old value. At thresholds \(j\le h_i\) the product stays unchanged. Starting at the identity gives \(K_i\) as the **reverse chronological** product of all earlier \(Y_s\) with \(h_s<h_i\).

After the chosen basis change, let \(\operatorname{rev}\) reverse a reduced word without inverting its individual letters. Assign the native donor letter at event \(i\) to \(\operatorname{rev}(Y_i)\). These images form a basis: reversal is inversion of the entire word followed by simultaneous inversion of each alphabet generator. The native chronological words \(G_i\) and \(H_i\) are consequently \(\operatorname{rev}(K_i)\) and \(\operatorname{rev}(Y_i K_i)=\operatorname{rev}(K_iD_i)\). In particular the [exact native inventory](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor) is

\[
       W=9n+\sum_i \left(4|K_iD_iK_i^{-1}|+|K_i|+|K_iD_i|\right).
\]

Write \(K=\sum_i|K_i|\) and \(D=\sum_i|D_i|\). This gives a sphere with at most \(264n+80K+40D+8\) tetrahedra for every schedule and every common basis. Conversely \(|D_i|\le |K_i|+|K_iD_i|\), so \(K+D\le2(W-9n)\). Every native free basis on the donors occurs by the invertible change above and reversal. Therefore minimizing the sum of the sampled prefix lengths and row variations is equivalent within absolute factors to minimizing the original donor inventory, uniformly in the number of writes per row. An expensive intermediate row value costs only its successive changes and the prefixes actually queried. A stock whose log cardinality dominates \(n+K+D\) would give a superexponential sphere bound.

The [checker](verify_batch_row_variation.py) compares the exact cost to the native two-bank assembly on all 363 words over three rows of lengths one through five, in two bases, with ten native disk compilations.
