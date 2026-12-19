# Blue registrations of the three-cycle transfer

Start with \(q\) old squares and a port permutation \(\sigma\). Write \(R=(01)(23)\) and \(B=(03)(12)\) on every square. Assume the red and blue pairs \((\sigma,R),(\sigma,B)\) are connected and plane. Use their [twelve-site packets](three-cycle-transfer-of-square-words.md), with ports \((10,5,8,7)\) in square order. Write \(X=VU\), \(Y=XJ=VW\) and \(Z=XK=V\nu\) in the four-cycle action.

Over \(k\) sheets choose arbitrary registrations \(x_i,y_i,z_i\) on the successive arrows \(0\to1\to2\to0\) of the index cycle in square \(i\). Use the index coordinates in which \(U\) preserves the sheet. Lift \(X\) without changing sheets except on a single arrow **ending at an old port** \(p_*\), where it applies a full \(k\)-cycle \(H\). The distinguished cycle is the \(\sigma\)-cycle containing \(p_*\). Products of permutations apply the right factor first. [Registration coordinates and the single-wrap construction](registration-words-and-commuting-lifts-of-arbitrary-four-cycle-tables.md)

If the two lifted cycle equalities hold, then in every square
\[
                    z_i=y_i^{-1},\qquad x_i^2=1 .
\]
Every nonidentity \(x_i\) is at a square whose port 0 belongs to the distinguished cycle. In its cyclic order these involutions form part of a shortest transposition factorization of \(H^{\pm1}\). Their total number of choices over prescribed \(y_i\)'s is at most \(4^{kq}\).

**Deleting all \(x_i\)'s preserves the full filled group.** The resulting table is precisely the three-cycle transfer of the following \(kq\)-square input. Lift \(\sigma\) without shift except for \(H\) on arrival at \(p_*\), and keep the red edges within each sheet. On the blue edges \(0\to3\) and \(1\to2\) of square \(i\) use the same sheet permutation \(y_i\), with inverse on the reversed edges. The largest possible counting gain in this construction is thus reduced, up to an exponential factor, to these blue registrations.

## The two length budgets

Write \(|g|=k-c(g)\). Suppress the square subscript and put \(\delta=yz\). The following table gives the local sheet transports before inserting \(H\). A port entry is the permutation from that port to its next port on the cut packet. Transports compose on the left as a walk advances.

| Return | Next port | Transports at \(0,1,2,3\) | Sum of lengths on cycles missing the ports |
|---|---|---|---:|
| \(Y\) | \(B\) | \(z^{-1},y,z,y^{-1}\) | \(2|x^2|+2|\delta|\) |
| \(Z\) | identity | \(x,x^{-2},\delta,\delta^{-1}\) | \(|x|+2|\delta|\) |

For \(Y\) the internal cycles in twelve-site numbering are \((0\,1),(2\,3),(4\,9),(6\,11)\). For \(Z\) they are \((0),(2\,6),(9\,11)\). For instance, a \(Z\) segment from port 2 visits sites 8 and 4, applying \(z\) and then \(y\). From port 3 it visits sites 7 and 1, applying \(y^{-1}\) and then \(z^{-1}\). In both lists the segment whose gluing by \(\sigma\) ends at \(p_*\) applies \(H\) on arrival. Thus none of the internal terms contains the wrap.

Each lifted base cycle contributes \(k\) minus its sheet return length. Both \(\widehat X\) and \(\widehat V\) have one full sheet return and identity returns elsewhere. Since \(c(X)=c(Y)\) and \(c(V)=c(Z)\) on the base, each lifted equality says that the sum of the internal and exterior lengths in its list is exactly \(k-1=|H|\).

We use a length inequality for a connected plane rotation system. Assign inverse group elements to the two directions of every edge. Insert one factor \(H\) in a face word and permit further single-factor insertions \(b_1,\ldots,b_t\) in the face words. Then the sum of the resulting face lengths plus \(\sum |b_j|\) is at least \(|H|\). To see this, first undo the additional insertions, at cost at most \(\sum |b_j|\) by conjugacy invariance and the triangle inequality. Transport the resulting words to one root along a tree of adjacent faces. Successively merging neighbouring faces cancels the two letters at each common tree edge. The remaining paired boundary letters are the contour of a primal tree and cancel, leaving a conjugate of \(H\). This proves the inequality, including repeated sides of a face.

In the \(Z\) list, replace \(x^{-2}\) at port 1 by \(x^{-1}\). The port entries are now paired inverses across the red matching. The dual red plane map has vertex rotation \(\sigma R\) and dart reversal \(R\), so its faces are exactly the exterior \(\sigma\)-cycles with these port labels. The inequality gives
\[
 |H|\le \sum_{\text{exterior }Z}|\text{return}|+\sum_i|x_i|.
\]
The exact \(Z\) budget has the additional \(2\sum_i|\delta_i|\), so every \(\delta_i=1\). The \(Y\) port entries now pair as inverses on the blue matching. Its exterior cycles read the faces \(\sigma B\) of the blue map. The same inequality uses no corrections, leaving \(2\sum_i|x_i^2|=0\).

With these identities, only port 0 carries \(x_i\) in the \(Z\) list. The distinguished exterior return is conjugate to \(HP\), where \(P\) is the product of the \(x_i\)'s encountered there, starting just after the wrap. Hence
\[
 |H|\le |HP|+|P|\le |HP|+
 \sum_{\text{port 0 on distinguished cycle}} |x_i|.
\]
The exact budget includes every \(|x_i|\) and all other exterior return lengths. Equality throughout forces \(x_i=1\) elsewhere. It also makes \(P^{-1}\) a transposition-geodesic prefix of \(H\), since \(|HP|=|PH|\), and makes the indicated product length additive. Every individual involution is also a prefix of \(H\). Indeed, in any shortest factorization one can move a chosen factor to the front unchanged by conjugating the preceding factors. The involution is therefore noncrossing in the fixed \(H\)-order. The Catalan bound gives at most \(4^k\) choices per square.

## Removing the involutions from the native words

In the \(U\) coordinates rename sheets at the third index by \(y_i^{-1}\), keeping the first two frames unchanged. The index-arrow transports become \(x_i,1,1\). In old twelve-site numbering the sites of the third index in these coordinates are \(6,7,8,9\). Every \(V_0\) arrow either stays within this set or stays outside, so the local \(V_0\) arrows still preserve sheets. On the ports the frame change \(G\) is the identity at \(0,1\) and \(y_i^{-1}\) at \(2,3\).

Let \(\widetilde\sigma\) denote the port permutation lifted with \(H\) on the arrow arriving at \(p_*\). In the new frames the exterior gluing is \(S=G\widetilde\sigma G^{-1}\). This has a single full lift of the distinguished cycle. The two exterior port returns are \(S\) for \(V\) and \(ST\) for \(Z\), where \(T\) applies \(x_i\) at each port 0 and fixes the other ports. In particular every moved point of \(T\) belongs to that one full \(S\)-cycle.

For clarity, keep the exterior \(Z\)-cycle letters as \(a_j,b_j,c_j,d_j\) at the four ports on sheet \(j\) of a square, before any additional identifications from relators. Write \(u_{[j]},v_j,h_j\) for the internal letters, where \([j]\) is the \(x\)-orbit of \(j\). In the old base-site order \(0,\ldots,11\), with the sheet specified in the \(U\) coordinates, the actual letters are
\[
 u_{[j]},\ d_j,\ v_j,\ b_{xj},\ c_j,\ b_j,\ v_j,\ d_j,\ c_j,\ h_j,\ a_j,\ h_j .
\]
Reading a \(V_0\) segment in reverse gives the following three internal words.
\[
\begin{array}{c|l}
 (0\,4)& a_{xj}^{-1}d_j v_j^{-1}c_j v_j^{-1}b_j a_j^{-1}u_{[j]}\\
 (1\,3)& d_j^{-1}a_{xj}u_{[j]}^{-1}d_j\\
 (6)& h_j^{-1}v_j .
\end{array}
\]
For example, in the original \(b_0\) factor at base site 3 the incoming \(a_2\) letter is sampled on sheet \(xj\). In the \(A_0\) factor the \(b_0\) letter is sampled at base site 3 on sheet \(xj\), giving \(b_j\) since \(x^2=1\). The exterior factors in port order, before reduction, are
\[
 b_j^{-1}v_j d_j^{-1}a_j,\quad
 b_j^{-1}v_j c_j^{-1}b_j,\quad
 v_j^{-1}h_j v_j^{-1}c_j,\quad
 c_j^{-1}h_j h_j^{-1}v_j .
\]

The second internal word gives \(u_{[j]}=a_{xj}\) on every sheet. Eliminating \(u\) therefore identifies \(a_j=a_{xj}\). The exterior letters were constant on \(ST\)-cycles and are now identified also across \(T\). Since \(\langle ST,T\rangle=\langle S,T\rangle\) and \(T\) acts within an \(S\)-cycle, the resulting letters are exactly those on the \(S\)-cycles. The last internal word eliminates \(h_j=v_j\). Every remaining word is now the ordinary three-cycle-transfer word on sheet \(j\). Its exterior words are read around \(S\). These steps give inverse substitutions for the eliminated letters and respect pinning a reference port letter.

For \(x_i=1\) in these frames, the enlarged table consists of independent three-index packets with the single exterior permutation \(S\). Conjugating the old square input back by \(G^{-1}\) recovers \(\widetilde\sigma\), leaves the red matching unchanged, and changes the blue matching to \(G^{-1}BG\). Its positive arrows \(0\to3\) and \(1\to2\) both carry \(y_i\). If the original two lifted cycle equalities hold, the reduced table has the same \(Y\) budget and its \(Z\) budget is the one full wrap. The lifted old red and blue pairs are connected because \(\widetilde\sigma\) has a full return on the distinguished cycle and the corresponding base pairs are connected. Their Euler equalities follow from the unchanged first chart and the \(Y\) budget, or from the packet cycle counts. Thus a passing lifted action and its reduced transfer have the same sphere test.

The verifier checks the ordered transports with noncommuting sheet permutations and reads all seven local words directly using the lifted index permutation. With Regina available, its `--expanded` option compares both group tests in the full mother table. [Run the verifier](verify_three_cycle_blue_registrations.py)
