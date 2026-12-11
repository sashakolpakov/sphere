# Spatial variation and repeated preparations in the donor construction

For the [factorial donor family](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor), insert \(n\) preparatory donors before a permutation of \(n\) genuine selections. Choose their spatial order decreasing in time, with one preparatory site just below each genuine site. This gives an explicit sphere whose price depends on the variation of the genuine earlier-smaller products along the spatial order. The genuine selections are recovered by deleting the preparatory donors. A succession of such preparations has its own exact price and prefix update.

## One preparation

Index the genuine sites by spatial rank \(j=1,\ldots,n\). Let \(E_j\) be the chronological product of genuine letters occurring earlier than the genuine selection at \(j\) and at smaller ranks. In the formulas below the genuine letters \(y_t\) and their subproducts may be read in any chosen basis of their free group. Define
\[
 K=\sum_t|y_t|+\sum_{j=2}^n |E_j^{-1}E_{j-1}|.
\]
The padded register uses \(2n\) reservoir pairs and \(2n\) donors. Its exact weighted inventory in the following basis is
\[
 W=30n-5+5K.
\]
Indeed write \(D_j\) for the product of preparatory letters through site \(j\), in chronological order, and \(D_0=1\). The preparatory letter at that site is \(D_jD_{j-1}^{-1}\). Assign \(D_j=v_j E_j^{-1}\) using distinct new generators \(v_j\). This is invertible since the genuine letters form a basis of their factor and each \(v_j=D_jE_j\). The two genuine endpoints at \(j\) are now \(v_j,v_jy_t\). The preparatory endpoints are \(1,D_jD_{j-1}^{-1}\). The first preparatory letter has length one and the others have exact lengths \(2+|E_j^{-1}E_{j-1}|\). Substitution into the donor inventory gives the result.

There is also a lower comparison for an arbitrary preparatory list, regardless of its length, temporal order, spatial positions or mixing with genuine letters under a common automorphism. Write \(D(s)\) for the full chronological product of its \(s\) spatially first letters. If prep site \(s\) has donor endpoints \(G,H\), then \(D(s)D(s-1)^{-1}=HG^{-1}\). This follows by writing \(D(s-1)=GB\) and \(D(s)=HB\). For genuine site \(j\) the actual earlier product is \(U_j=D(s_j)E_j\), with \(s_j\) the number of preparatory sites below it. Therefore
\[
 E_j^{-1}E_{j-1}=U_j^{-1}D(s_j)D(s_{j-1})^{-1}U_{j-1}.
\]
The dummy rank intervals in these differences are disjoint. In any common basis, the spatial variation costs at most \(2\sum_j |U_j|\) plus the total length of the two preparatory endpoints at every prep site. Genuine letters are also charged in the donor inventory. Thus the optimum of \(K\) is at most twice the variable part of every such padded inventory. To pass from lengths in a mixed ambient basis to a basis of the genuine subgroup, use its rooted Schreier graph in the ambient basis. Contract a spanning tree. The non-tree edges give a basis of the subgroup, and each based loop reads a word of length at most its former length. Pull that basis back to the original genuine factor. This proves the comparison even when the ambient basis mixes the two alphabets.

## Several preparations through time

Partition the genuine selections into \(L\) consecutive nonempty epochs. Immediately before each epoch insert its own preparatory donors in decreasing spatial order, with each preparatory site immediately below its genuine site on the final bank. The padded selection list recovers the genuine one by keeping the higher site from every such adjacent pair.

At the start of an epoch let \(A(\xi)\) be the full chronological product of all previous epochs' letters through spatial cut \(\xi\), in the chosen chart. The initial state is one everywhere. Within the current epoch, number its sites \(x_1<\cdots<x_s\) and put \(Z_j=A(x_j)\). Let \(E_j,F_j\) be the chronological products of genuine letters in this epoch with smaller spatial position, respectively before and after the selection at \(x_j\). Let \(y(j)\) be the genuine letter there. Assign the cumulative preparatory product
\[
 D_j=Z_j^{-1}v_j E_j^{-1}
\]
with a distinct new generator for every epoch and site. The assignments are invertible in epoch order after fixing the genuine free factor. The actual preparatory endpoints are \(Z_j,Z_jD_jD_{j-1}^{-1}\), and the actual genuine endpoints are \(v_j,v_j y(j)\). At \(j=1\) use \(D_0=1\) and \(E_1=1\). For \(j>1\) the prep letter reads
\[
 Z_j^{-1}v_j(E_j^{-1}E_{j-1})v_{j-1}^{-1}Z_{j-1}.
\]
The two separate new letters prevent any cancellation across them. Consequently, summing over epochs and with \(s\) denoting the size of each individual epoch, the exact price is
\[
 W=30n-5L+5\left(\sum_t |y_t|
 +\sum_{\rm epochs}\left[
 \sum_{j=2}^{s}|E_j^{-1}E_{j-1}|+
 2\sum_{j=1}^{s}|Z_j|-|Z_s|\right]\right).
\]
To advance the state, take the largest \(j\) with \(x_j\le\xi\), for cuts through complete spatial pairs. If there is none, the state is unchanged. Otherwise the two new temporal pieces through the cut are \(D_j\) and \(E_j y(j)F_j\), so
\[
 A_{\rm new}(\xi)=A(\xi)A(x_j)^{-1}v_j y(j)F_j .
\]
In particular an increasing epoch sets the current value at each of its own sites to \(v_jy(j)\), of length two in the unit genuine basis. In a gap between its sites, the residual \(A(\xi)A(x_j)^{-1}\) explicitly accounts for prior selections. Controlling these sampled lengths for a sufficiently large family is still required for a superexponential lower bound.

The [checker](verify_preparatory_donor_endpoints.py) tests every permutation through four sites and every decomposition into epochs against the native two-bank assembly in two bases. It checks the complete updated prefix function, compiles fourteen disk systems, and tests the single-preparation lower comparison in 4,320 instances with bases mixing the two alphabets.
