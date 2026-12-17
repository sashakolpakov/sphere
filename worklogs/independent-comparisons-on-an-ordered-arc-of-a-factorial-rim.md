# A second family of independent corner returns on factorially many orders

Let \(k=2n\) in the [shifted rim construction](a-bounded-face-potential-quotient-on-factorially-many-shifted-rims.md). A subfamily with at least \((n-1)!/(4n)\) partner orders up to simultaneous conjugacy admits another \(n-2\) genuine, simultaneously noncrossing return equations in addition to the \(2n-4\) centre comparisons. The extra equations have binary rank \(n-2\) even after all the earlier ones.

### Prescribing one arc

On the \(k\) opening labels write \(E_t=2t\), \(L_t=2t+1\), and let \(C\) advance the opening address by one cyclically. Choose an arbitrary \(n\)-cycle \(\eta\) and prescribe
\[
 P(E_t)=E_{t+1},\qquad P(L_t)=L_{\eta t}.
\]
Then \(W=C^{-1}P\) takes \(E_t\) to \(L_t\) and \(L_t\) to \(E_{\eta t}\), so \(W\) is a full \(k\)-cycle. Put the partner of \(W^s(0)\) at the \(s\)-th closing address, starting with \(s=0\). If \(D\) is the closing \(k\)-cycle and \(\pi\) is this partner bijection, \(W=\pi^{-1}D\pi\). Recovering the marked starting address recovers \(\eta\) from the registration. There are at most \(2k=4n\) choices of a rotation of the active rim.

Write \(\mu\) for the bipartite matching of openings and closings. As in the rim count, suppressing dummies gives \(\rho\mu=(0\ k)CD\mu\) on the active addresses. The square of \(CD\mu\) on openings is \(P\). It has one cycle visiting the even openings successively in their ordinary order, and another visiting the odd openings in the \(\eta\)-order. The starting closing port \(k\) and opening 0 belong to different cycles since \(D\pi(L)\) consists of the even closing ports. The transposition joins the two cycles. Consequently the actual main perimeter contains a single consecutive arc of even openings in decreasing \(t\), up to its seam. The reversal comes from \(R^3|_A=(\rho\tau)^{-1}\).

### The additional chords

Keep all the existing centre comparisons, including their variant using the \(B_{j_u}\) diagonal at the closing partner \(j_u=\tau u\). Add the opposite diagonals in \(D_u,C_u\) for every opening \(u\). Their open strand runs from upper \(D_{l_u}\) to lower \(D_u\) with word \(d_{l_u}a_u d_{l_u}\).

For \(1\le u<k\), join lower \(D_u\) to lower \(A_u\) inside its reserved lower pocket. Add the opposite diagonal in \(B_{u-1}\). The continued strand reaches upper \(C_{u-1}\) with word
\[
             H_u=d_{l_u}a_ud_{l_u}b_u^{-1}c_{u-1}^{-1}.
\]
For odd \(u\), join this upper \(C_{u-1}\) to the adjacent upper \(D_{l_{u-1}}\). This concatenates the strands at \(u\) and \(u-1\). For each \(1\le t\le n-2\), the upper \(D_{l_{2t+1}}\) near \(A_{2t+2}\) can now be joined to upper \(C_{2t-1}\) near \(A_{2t}\). These chords impose
\[
                            H_{2t+1}H_{2t}=1 .
\]
To check their mutual order, around each even opening \(v\) the forward perimeter runs \(A_v,C_{v-1},D_{l_{v-1}}\). The even openings occur in decreasing order. Thus each added chord starts just after one even-site slot and ends just before the next. These intervals are disjoint. The earlier upper caps \(C_{j_u}\) to \(A_u\) lie either entirely inside or entirely outside each such interval. The omitted end intervals avoid the seam between the two arcs.

### Binary independence

Take arbitrary binary values \(b_0=0,b_1,\ldots,b_k\) and put \(h_i=b_i+b_{i+1}\) for each opening \(i\). Assign \(d_i=d_{l_i}=h_i,\ d_{j_i}=0\), and \(a_i=a_{j_i}=h_i\). Along the closing rim propagate \(b_{\rho j_i}=b_{j_i}+h_i\) in the closing order. This is consistent on returning to \(b_0\) since \(\sum h_i=b_0+b_k\). Set \(c_s=b_{\rho s}\) at each active address and \(a_{l_i}=b_{l_i}=c_{l_i}=0\). These values obey the four unshifted three-letter rows individually. The phase shift at \(i\) joins the three rows containing \(a_i\), so its merged word also vanishes. They obey all the earlier centre comparisons by substitution, and \(H_u\) has value \(h_u\). The displayed new relations therefore have values \(b_{2t}+b_{2t+2}\). These form the incidence rows of a path with \(n-2\) edges on free binary coordinates, giving the asserted independent rank.

This construction still has unrestricted odd-address data in the native quotient. The [verifier](verify_ordered_even_rim_paths.py) reads every new signed word, checks all cap incidences on the actual rim cycles, and computes the full binary rank before and after the additions. It verifies 24 charts up to \(n=16\).

