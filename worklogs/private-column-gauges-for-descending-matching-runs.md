# A column basis that kills all the matching chords

Every matching of \(r\) pairs has a sphere certificate whose variable word cost is the length of two explicit paths and two boundary words in a free group of rank \(r\). One path is fixed. The other reads only previously visited times between successive points in spatial order. An arbitrary change of basis may shorten the four terms simultaneously.

More generally, take \(k\) natural rows of prescribed positive sizes \(s_t\), summing to \(r\). Row \(t\) has one point in each column \(1,\ldots,s_t\). Insert its points in natural order, running through rows and then columns. Read the outer bank in *decreasing* slot order, taking the columns consecutively and choosing the order of their points independently. If column \(c\) contains \(k_c\) points, this gives exactly \(\prod_c k_c!\) matching orders within the shape. The row sizes identify each natural point, and the prescribed column lengths split the outer list. Taking all \(s_t=1\) gives all \(r!\) matchings.

## A partial chord basis and a full column basis

Use the [terminal matching formula](minimizing-final-word-length-for-permutation-matchings.md). In its outer basis \(z_j=V_jy_jV_j^{-1}\), the chord twist \(h_j\) is the product of all earlier \(z\)'s above \(j\) on the outer bank, in decreasing outer position. In any descending natural run, \(h_{j+1}=h_j z_j L_j\), where \(L_j\) consists only of earlier rows in the open outer interval from \(j\) to \(j+1\). These intervals are disjoint within the row. For arbitrary row sizes and outer positions, the \(r-k\) chord twists indexed by noninitial row points therefore extend to a free basis. Each replaces its predecessor \(z_j\) by a word containing that generator exactly once and using only earlier generators otherwise. Keep the final \(z\) in each row to complete the triangular change.

For the column construction use a different full basis. Number the times in each column in chronological order, and set \(X_0=1\) within that column. Let \(X_i\) be the full spatial product of its first \(i\) letters \(z\). If \(A_i\) is the spatial product of previous letters strictly preceding its point within its column, insertion gives
\[
  e_i:=X_i X_{i-1}^{-1}=A_i z_i A_i^{-1}.
\]
The \(X_i\)'s over all columns are a free basis. The new \(X_i\) contains exactly one occurrence of its new \(z_i\), with all other letters earlier in that column. In particular the column groups remain independent.

At the natural site of the point in row \(t\), column \(c\), put the gauge \(D_u\) equal to the product of the current full columns strictly before \(c\), including their row-\(t\) updates. Put \(D_v=A_i^{-1}\) at its outer site and use the identity on the unused sites. The raw chord is \(D_u A_i\), so every gauged chord is empty. The active loop reads \(e_i^{-1}\). The baseline is the product of the last \(X\) in every column. These assertions use the actual based voltages \(D_u^{-1}h_iD_v\) and \(D_v^{-1}z_i^{-1}D_v\).

## The surviving spatial transitions

Write \(q_1,\ldots,q_h\) for the local times in one column in spatial order, where \(h=k_c\). A spatial prefix evaluated at any earlier cutoff time is the product of the corresponding \(e_i\)'s in *decreasing time*. Indeed each insertion inside that spatial prefix changes its old product \(A_i B\) to \(A_i z_i B=e_i A_i B\). Thus \(A_{q_p}\) reads the times \(i<q_p\) occurring among \(q_1,\ldots,q_{p-1}\) in decreasing time.

For \(a=q_p\), \(b=q_{p+1}\) take those \(i\) in \([\min(a,b),\max(a,b))\) occurring to the spatial left of \(p\), also including \(a\) when \(a<b\). Let \(J_p\) be this set and \(P_p\) the product of its \(e_i\)'s in decreasing time. Then
\[
 W_p=A_a A_b^{-1}
 =\begin{cases}P_p^{-1}&a<b,\\ P_p&a>b.\end{cases}
\]
The common older suffix cancels exactly. For any maximal consecutive time interval \([\ell,h']\) in \(J_p\), its subproduct is \(X_{h'}X_{\ell-1}^{-1}\). Terms from distinct intervals cannot cancel, since successive intervals have at least one omitted time. Hence \(|W_p|=2\,\#\mathrm{runs}(J_p)-\mathbf1_{1\in J_p}\) in the displayed basis.

Let \(C=\max s_t\) and \(R\) be the sum of these run counts across all adjacent points within columns. In the terminal word inventory \(W=4H-1+8r+E\), with \(H=2r+2\), the construction gives
\[
 E\le 8r+3C+4R.
\]
Indeed the natural gauges trace and reset a prefix of length \(s_t-1\) in each row, with total unweighted cost at most \(2\sum_t(s_t-1)\), including the last reset. The first spatial point of every column has \(A=1\), and its last has \(A=X_{q_h-1}\). The ties between columns and the endpoint after the natural path therefore add at most \(C\) unweighted letters. All these path edges have weight two. The active loops add at most \(4r\) weighted letters, the baseline at most \(C\), and the within-column transitions at most \(4R\). The standard compiler gives a sphere of size at most \(336r+24C+32R+160\).

## Repricing the whole single-column family

For one column the natural gauges are all trivial. For every automorphism \(\alpha\) of the free group on its \(X_i\), the exact variable cost of the resulting physical certificate is
\[
 E_\alpha(q)=|\alpha(X_r)|+2|\alpha(X_{q_r-1})|
   +2\sum_{i=1}^r|\alpha(e_i)|
   +2\sum_{p=1}^{r-1}|\alpha(W_p)|.
\]
The first term is the baseline. The second joins the natural path to the spatially last point, which is encountered first in ascending physical slot order. The other end of the outer path is already at the identity. This formula applies even for \(q_r=1\) or \(r=1\). In particular the \(X_i\)'s themselves may become long at interior times. Only their successive differences and the two displayed boundary lengths enter the cost besides the \(W_p\)'s. The \(e_i\)'s also form a free basis, so a stock can be tested entirely using positive subproducts and two prefixes in that basis.

For multiple columns use any private \(\alpha_c\) separately. Tracing and resetting each natural row charges at most \(4|\alpha_c(X_i)|\) for each cell before the row's last column. The ties between columns charge at most \(2|\alpha_c(X_{q_h-1})|\) per column, the baseline charges \(|\alpha_c(X_h)|\), and the two internal sums have the same weights as in the single-column formula. This permits nonuniform row sizes and independent bases without introducing interactions among the spatial transition words of different columns.

A proof of superexponential growth still requires a stock with unbounded log cardinality per certified tetrahedron. The single-column formula locates that question even when the uncompressed run inventory is large. The [checker](verify_descending_run_column_gauges.py) inverts the full basis change, evaluates the original word tuple, checks the exact run formula and tests a further automorphism on all five-point single-column orders. It checks 588 certificates over four shapes and compiles eight disk systems through the native construction.
