# Splitting a complementary comparison with two independently anchored return systems

Use the [four-positive coset table](four-complementary-positive-cycle-systems-in-the-repaired-mother.md) on \(h\) sites. Its comparison rotations \(S,R\) give a bipartite tree, \(T=RS\), \(F=SP\), and the four row permutations are \(P,RF,F,RP\) on one alphabet. Products act rightmost first. The [common-parent branch operation](paired-planar-rotation-codes-for-all-complementary-branch-extensions.md) admits the following independent-anchor extension.

Choose distinct \(s,t,u\), with \(t,u\) in one \(F\)-cycle. Add \(e,f\). Extend \(R\) by the transposition \((e\,f)\). Insert \(f,e\) after \(s\) in \(P\). Separately cut \(F\) at \(t,u\), giving the replacements
\[
     t\ \longmapsto\ f\ \longmapsto F u,\qquad
     u\ \longmapsto\ e\ \longmapsto F t.
\]
Call the results \(R',P',F'\), and set \(S'=F'(P')^{-1}\). Put \(a=Ps,b=Pt,c=Pu\). The old rotation at the three affected sites now reads
\[
  S'a=S b,\qquad b\longmapsto f\longmapsto S a,\qquad
                 c\longmapsto e\longmapsto S c .
\]
Thus \(a,b\) must be distinct corners at the same old black vertex to preserve its required cycle count. Splitting that vertex by \(S(a\,b)\) disconnects the old tree into two components. The new white pair links the component containing \(b,f\) to the component containing \(c,e\). The exact comparison-tree test is that these components are different.

### A return-word certificate

The \(R'P'\)-cycles insert \(e\) after \(s\) and add a literal singleton \(f\). The \(R'F'\)-cycles insert \(e\) after \(t\) and \(f\) after \(u\). Let \(B\) be the positive segment starting at \(F t\) and ending at \(u\), inclusive. Assume its word is trivial by old rows that remain literally available after killing the singleton \(f\). For example, it suffices to use \(P\)- and \(RP\)-rows avoiding \(s\). One new \(F'\) row reads \(x_e B\) up to cyclic rotation. It therefore kills \(e\). All changed rows except the split \(F\)-row then restore their old words. That split adds \(B=1\), already a consequence of the retained rows, and the complementary segment. Together those relations are equivalent to the old \(F\) row. The new group is isomorphic to the old one whenever the comparison-tree test holds.

**Local case.** Choose \(u=Ft\) fixed by \(P\). Then \(x_u=1\) comes from its unchanged \(P'\)-singleton. The row \((u\, e)\) of \(F'\) kills \(e\). If \(a,b,u\) are distinct sites in one \(S\)-cycle, then \(u=Sb\) lies in the component of \(a\) after the black split, so the tree test always passes. The anchor \(s\) can range over the preimages of all corners of that vertex other than \(b,u\).

**Remote case.** Start with \(P=R^{-1}\) on any comparison tree. The group is trivial by \(RP=1\) (the identity permutation gives one singleton per site). The return \(F=SR^{-1}\) is a full cycle, since reversing white rotations on a tree preserves its single contour. Choose distinct \(a,b\) on one black vertex, \(s=Ra,t=Rb\), and take any \(u\) strictly between \(t\) and \(s\) forward in \(F\). Every site of \(B\) has an unchanged \(RP\)-singleton. The contours of the split tree are
\[
                         S(a\,b)R^{-1}=F(s\,t).
\]
The component containing \(s\) contains \(F t,\ldots,s\), and the component containing \(t\) contains \(F s,\ldots,t\). Since \(u\) and \(c=R^{-1}u\) share a white vertex, while \(b,t\) share another, \(c\) and \(b\) belong to opposite components. This proves the tree and word conditions for the whole interval. For instance, lengthening the branch at the \(Sb\) corner before the next \(a\)-corner makes \(u\) available arbitrarily far from the split vertex. The cost of the extension stays at two new sites.

With marked \(e,f\) the inverse reads \(s=(P')^{-1}f,\ t=(F')^{-1}f,\ u=(F')^{-1}e\) and restores the old words by undoing the two displayed substitutions. In particular a fixed marked initial table distinguishes the different ordered triples in one step.

### Counting batches which use distinct old sites

Suppose all triples \((s_i,t_i,u_i)\) in a sequence are pairwise disjoint and use only old sites of a fixed starting chart \(P_0,S_0,R_0\). This conclusion allows any starting \(P_0\). From this stock at most \(\exp(O(h))\) different final unmarked charts arise, regardless of the segment certificate used. Indeed \(a_i=P_0s_i,b_i=P_0t_i,c_i=P_0u_i\) hold throughout: each prior \(P\)-edit changed only its own source and its new sites. On deleting all new sites from the \(S\)-cycles, every new edit cuts the two old disjoint arcs at \(a_i,b_i\) in their common current cycle. Thus the unordered chords \(\{a_i,b_i\}\) are noncrossing in the initial \(S_0\)-cycles. The same argument for \(F_0=S_0P_0\) gives disjoint noncrossing chords \(\{t_i,u_i\}\). This uses only old endpoints, so shortcutting commutes with cutting their successors, including where a previous edit had inserted intermediate new sites.

Encode an orientation on each chord and its unused sites. Each of these two systems has at most exponentially many descriptions. The known \(P_0t_i=b_i\) synchronizes the two chord systems and recovers every triple. The \(P\)-edits at distinct \(s_i\) commute. Likewise the \(F\)-edits at distinct pairs \(t_i,u_i\) commute, using \((e_i,f_i)\) named by \(t_i\). Those two systems determine \(S\), and the disjoint new transpositions determine \(R\). Thus many choices of a remote \(u\) in one step do not give multiplicative independent choices throughout a distinct-site run. Families with reused or newly produced sites have different registration constraints.

The [raw permutation checks](verify_independent_comparison_branch.py) verify the two tree conditions and the specialized cyclic words on 2,526 local and 422 remote moves through old degree five.
