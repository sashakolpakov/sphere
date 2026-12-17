# Twelve partial-clock contacts for one permutation symbol

For each permutation \(\pi\in S_m\) there is an explicit partial-injection template on \(160m\) sites. At each input symbol \(i\), any one of twelve specified retained rows determines the pair \((i,\pi i)\) from the numerical chart. The other rows remain free when applying the canonical planarity and native group tests. Every permutation has a passing choice recording at least \(\sqrt m\) symbols. This estimate falls below the entropy threshold; it gives an all-size check on attempts at denser recovery. [Exact partial-injection transfer](completing-partial-injections-on-the-barbell-clock.md)

## The two numerical lists

Plant a path with vertices ordered \(A_0,B_0,D_0,\ldots,A_{m-1},B_{m-1},D_{m-1},F_0,\ldots,F_{m-1}\). Give each vertex five darts \(T.0,\ldots,T.4\), and rotate their second index forward by two under \(p\), so \(p^3\) advances by one. Define an involution \(b\) by pairing each path vertex's dart 4 with the next vertex's dart 0, and additionally pairing \(A_i.2\) with \(D_i.2\), and \(B_i.2\) with \(F_{\pi i}.2\). Other darts are fixed. Put \(s=bp^3\), \(v=bp^2=bs^{-1}b\), and \(k=A_0.0=bk\). Starting at \(k\), the \(s\)-order runs through

* \(A_i.0,A_i.1,D_i.2,D_i.3\) for numerical \(i\);
* \(F_j.0,F_j.1,B_i.2,B_i.3,D_i.0,D_i.1,A_i.2,A_i.3,B_i.0,B_i.1,F_j.2,F_j.3\) for numerical \(j\), with \(i=\pi^{-1}j\);
* dart 4 of every path vertex in reverse path order.

This follows by applying the rotation and then the pairing to each type. In particular \(s,v\) are full. Use the eight-role permutations \(X,Y\) and the physical cut at \(k\) from the [order-three construction](factorial-order-three-readings-over-one-planar-barbell-restriction.md). The permutation to restrict is \(f=Y^{-1}X\), and the numerical clock is \(t=fY=Y^{-1}XY\). Write \(r_e\) for role \(r\) at dart \(e\). Starting at \(3_k\), its old order consists of triples \((3_e,6_{pe},2_e)\) for red stations \(e\) in \(s\)-order, then \((0_e,5_{p^{-1}e},1_e)\) for blue stations in \(v\)-order, followed by a red list \(4_e\) and a blue list \(7_e\) in their respective orders.

Away from the physical seam, \(f(0_e)=6_{pe}\) and \(f(4_e)=5_{p^{-1}e}\). These two identities also hold at the seam because the corresponding \(X\) arrows stay inside the red or blue triples. Thus retaining row \(0_e\) or \(4_e\) matches the red and blue coordinates of \(e\). Write the two coordinates with the common start \(k\); then blue coordinate \(h\) means \(e=v^h k=bs^{-h}k\). The matched red coordinate and the negative blue coordinate therefore give the two red positions of \(e,b(e)\).

At each \(i\), take any endpoint \(e\) of one of the three pairs
\[
  A_i.2\leftrightarrow D_i.2,\qquad
  A_i.4\leftrightarrow B_i.0,\qquad
  B_i.4\leftrightarrow D_i.0.
\]
For each pair one red position lies in the initial or terminal numerical list and reads \(i\). The other lies in the middle list and reads \(j=\pi i\). This proves the assertion about twelve contacts. Root and type marks cost \(\exp(O(m))\); assigning a bounded tag to each marked row specifies which pair and which endpoint to read. A decoder does not need the unknown order to locate any of the three lists.

If a stock of \(L\) permutations admits passing charts each with a choice of \(r\) such contacts at different symbols, it gives at least
\[
                     \frac{L}{(m-r)!}\exp(-O(m))
\]
unmarked spheres in the relevant linear tetrahedron range, up to a polynomial factor for selecting an exact size. Indeed, choose one marked chart per input. A partial list of \(r\) known pairs has at most \((m-r)!\) completions, and the partial-injection transfer bounds the remaining losses. In particular for \(L=m!\), a bound \(r\gg m/\log m\) would suffice.

## Actual sphere charts on monotone subsequences

Take as the only active rows \(4_e\) on a chosen set \(E\). In the two cases below \(E\cap s(E)\) is empty, and the physical seam leaves all successors \(t(4_e)=4_{se}\) in the old red list. The two endpoints \(5_{p^{-1}e}\) and \(4_{se}\) stay inactive, so the native row kills its own generator. Canonical completion pairs these endpoints. The first is in the blue station \(e\); the second is in the red station \(se\). Their pairs are noncrossing when the red cyclic orders on \(e\) and \(be\) agree on \(E\), since \(v=bs^{-1}b\) and taking the successor preserves the circular order.

For an increasing subsequence take \(e=D_i.2\). For a decreasing subsequence take \(e=A_i.4\). In the latter case the terminal red list reverses the input order, whereas \(b(e)=B_i.0\) lies in the middle list in image order. If the latter subsequence includes \(i=0\), then \(4_{A_0.4}\) is the final red site. Its physical successor is \(7_k\), the first blue site of the last list, still inactive and still at the end of the relevant red endpoint order. The noncrossing and unit tests therefore hold also at this endpoint. One of the two monotone subsequences has length at least \(\sqrt m\), by the increasing/decreasing subsequence inequality.

These choices have acyclic native dependencies. Their passing charts have exponential inventory by the feedback-set inverse, including when the subsequence is long. Improving the counting result requires a different passing choice capable of large repeated dependencies. [Clock dependency bound](removing-fixed-sheets-from-a-full-cycle-barbell.md#counting-by-the-repeated-variables-inside-cycles) · [Checker](verify_partial_clock_symbol_contacts.py)
