# Partial height fillings retain a partial permutation

Use the two literal rooted slots of the [private-triple register](two-registered-arms-on-the-private-triple-sheets.md).
For odd \(k\) its input is an arbitrary \(\sigma\in S_k\). Suppose the private product and singleton rows have been attached. The exact group is
\[
 F(x_1,\ldots,x_k)*\bigast_{i=1}^{2k+1} C_2.
\]
Write \(y_j\) for the private involution on the first internal phase of triple \(j\).
If only the unit caps for a set \(J\subseteq[k]\) are attached, each with its specified conjugate of \(x_j^{\pm1}\), the new group is the same free product with free basis restricted to \([k]\setminus J\). In particular all \(y_j\) remain distinct.

The endpoint over first-slot position \(j\) is \(y_j\). The endpoint over second-slot position \(s\) is \(x_{\sigma^{-1}(s)}^{-1} y_{\sigma^{-1}(s)}\). This follows directly from \(z_R=y_j\), \(z_Q=x_j^{-1}y_j\), and the two based address changes. The free-product normal form gives equality **exactly** for \(j\in J\) and \(s=\sigma(j)\). Thus the paired arms recover the restriction \(\sigma|_J\), even when the other height generators survive freely. Filling its comparison loops requires only the \(|J|\) height proofs on the central sheet, since the based native row is \(z_{iD}z_i=h_{iD}^{-1}\).

Let \(D_{k,r}(L)\) be the number of permutations for which some \(r\)-element \(J\) has compatible unit caps and an actual diagram system as in the [folding theorem](folding-register-fillings-in-an-oriented-spine.md), of total size at most \(L\) including the rooted charts. Choose one witness per input. Each resulting partial bijection extends to exactly \((k-r)!\) permutations, regardless of which witness was chosen. The finite markings, choice of roots, and reading of all the cells cost \(e^{O(L)}\). Consequently, for an absolute constant \(C\),
\[
 \sum_{N\le C L} S_N
 \ \ge\ e^{-C L}\frac{D_{k,r}(L)}{(k-r)!}.
\]
The sum avoids any supposition that the material sizes of the outputs coincide.

For example, suppose \(D_{k,r}(L)\ge k!e^{-O(k)}\) along a sequence. Then \(\log(k!/(k-r)!)\ge r\log k-O(k)\), by applying the elementary factorial estimates to the numerator and denominator. With linear cost it suffices that \(r\log k/k\to\infty\). More generally \(k=o(r\log k)\) and \(L=o(r\log k)\) suffice. This allows a vanishing fraction of the unit caps. The density estimate concerns *distinct restrictions* through the displayed fibre bound; counting different choices of caps on the same partial permutation cannot supply it.

One sufficient incidence test chooses an individually valid curve at each of at least \(ak\) distinct indices, \(a>0\). Join two choices if their drawn curves intersect or use incompatible material data. Assume every independent subset has the common size bound \(O(k)\), including the necessary native diagrams. If this graph has \(o(k\log k)\) edges, it has an independent set of size \(\omega(k/\log k)\). Put its vertices in random order, select those appearing before all their neighbours, and apply Cauchy–Schwarz to the sum of \(1/(1+\deg v)\). The preceding conclusion applies if this test holds on at least \(k!e^{-O(k)}\) inputs.
