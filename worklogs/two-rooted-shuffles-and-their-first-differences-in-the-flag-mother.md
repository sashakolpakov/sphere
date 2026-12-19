# Two rooted shuffles and signed first differences in the flag mother

The [Hamilton three-matching construction](two-facial-word-systems-on-one-hamilton-cubic-graph.md) gives this sufficient sphere test on permutations. This note uses left composition. On the same set \(I\) of \(n\) letters choose full cycles \(\sigma,\sigma'\) and two fixed-point-free involutions \(\alpha,\alpha'\). Require \(F=\sigma\alpha,\ F'=\sigma'\alpha'\) full. For a full \(k\) write \([k;s]\) for its linear order beginning at \(s\). Choose \(a,d\in I\) and a common division of \(I\) into two colours. Require that on each separate colour the first two lists below agree, and the last two also agree:
\[
 [\sigma;a],\quad [\sigma';\sigma'd],
 \qquad [F;a],\quad [F';F'd].
\]

Use group generators \(p_i\), setting \(p_d=1\). For all indices take the indicated group words
\[
 g_i=\widetilde p_{\sigma i}^{-1}p_i,\qquad
 g'_i=p_{\sigma'i}^{-1}\widehat p_i,\qquad
 \widetilde p_a=1,\quad \widehat p_d=p_a .
\]
At every other index use the ordinary \(p\) for that version of the letter. The exact filled group has the relations
\[
                 g_i g_{\alpha i}=1,\qquad
                 g'_i g'_{\alpha'i}=1 .
\]
A trivial group produces a sphere with \(36n\) tetrahedra. Keeping the physical rooted word and colour roles costs only exponentially many readings per output. Indeed the marked Hamilton circle and the four chord classes have that cost as in the cited transfer. Its two anchors, bridge correspondence and both numerical orders recover all input permutations up to simultaneous relabelling: the second numerical order is read from its face and bridge correspondence. Thus this statement counts isomorphism classes of inputs, or numerical inputs after naming one full list from its origin.

## The two root corners

Use \(4n\) sites on the Hamilton circuit. Odd sites are bridge ends and even sites are anchor darts, with classes \(A,D\) for the latter. Put \(\delta=(F')^{-1}\). Write the actual Hamilton list as the concatenation
\[
 \big((L_i,A_i):i\in[\sigma;a]\big),\qquad
 \big((R_i,D_{\delta i}):i\in[\delta;d]\big).
\]
Pair the \(A\) darts by \(\alpha\), the \(D\) darts by \(\alpha'\), and \(L_i\) to \(R_i\) for each \(i\). Give the two bridge colours and the two anchor classes the four pairs of bits in the preceding construction: \(A=00,\ D=11\), the bridge colours \(01,10\). The elementary side presentations of the two rotations are precisely the four comparisons between one anchor and one bridge colour. In each side presentation read the circle forward on all numerical segments; one may reverse the orientation of a whole facial word when needed. Select the Hamilton edge after \(D_d\) and before \(L_a\) as the letter \(h\), setting all other Hamilton edges to one.

At \(A\), the gaps before its darts are traversed in order \([F;a]\) on its sole face, starting at \(L_a\). The other ends of spokes of the selected colour lie at the root corner, in their physical order \([\delta;d]\). Reversing the latter gives \([F';F'd]\). The shuffle hypothesis therefore gives mutually disjoint spokes in this face. At \(D\) regard \(R_i\) as the gap after dart \(i\); the gap \(R_d\) is placed at the beginning of the \(D\) block. The face from that gap has order \([(\sigma')^{-1};d]\), since \(\alpha'\delta=(\sigma')^{-1}\). The spoke roots occur in \([\sigma;a]\) order. The other half of the shuffle hypothesis gives the reverse order needed here. The two written blocks avoid using one Hamilton gap twice at their junction.

## Eliminating the anchor arrows

Orient each bridge from \(L_i\) to \(R_i\), with label \(p_i\). Temporarily give each directed anchor traversal its own letter, retaining one inverse equation per matched pair. A star of disjoint spokes in a face imposes its full old boundary word and equates each spoke to the route along that boundary from its end to its root. This is an equivalence of presentations: multiplying consecutive sector words eliminates their common spoke, and the old boundary with the stated spoke definitions gives back each sector. Within a root interval all Hamilton arrows are pure.

For \(A\), start immediately after \(h\) at \(L_a\). The prefix to \(L_i\) followed by \(p_i\) has label \(h^{-1}\), the return to the root interval across the initial seam. In particular \(p_a=h^{-1}\). Between successive gaps \(i,Fi\) the directed \(A\)-letter is \(p_i p_{Fi}^{-1}\) except when \(Fi=a\): the last prefix returns to the root interval before traversing \(h\), so then the letter is \(p_i\). Hence all \(A\)-letters are \(p_i\widetilde p_{Fi}^{-1}\). Conversely their product on the whole face is \(p_a=h^{-1}\), and the prefixes give all spoke definitions. Taking the two orientations of one physical \(A\) arrow to be inverses gives \(g_i g_{\alpha i}=1\) after a cyclic shift.

For \(D\) start at \(R_d\) after the \(A\) root interval. Its prefix to \(R_i\) followed by the reversed spoke \(p_i^{-1}\) is one; in particular \(p_d=1\). The directed \(D\)-step from gap \(i\) to gap \((\sigma')^{-1}i\) therefore reads \(p_i^{-1}p_{(\sigma')^{-1}i}\), except at the final step back to \(d\). That step crosses \(h\) before the \(A\) root interval and reads \(p_i^{-1}h^{-1}\) on the anchor arrow alone. Together these are \(p_i^{-1}\widehat p_{(\sigma')^{-1}i}\). The prefixes and full face word are recovered by telescoping. The two opposite \(D\)-arrows start from the gaps \(\sigma'i,\sigma'\alpha'i\), giving exactly the \(g'\) relations. Eliminating \(h=p_a^{-1}\) now proves the formula, including when \(a=d\).

For equal numerical successors and \(d=\sigma^{-1}a\), the two first differences agree everywhere, with \(g_d=g'_d=1\) at the lone exception. If the alternating \(\alpha,\alpha'\) polygon is connected, every difference is one and the remaining Hamilton path sets all \(p_i=p_d=1\). This particular stock has at most exponential inventory. Up to relabelling, the compatible lists of \(F,F'\) cost exponentially many choices: retain in each list the colour sequence, with fixed within-colour names. The product \(F^{-1}F'=\alpha\alpha'\) is then known. In a single alternating polygon one image determines the involutions, up to an exchange of its two cyclic readings, by propagating through that product. Recover \(\sigma=F\alpha\). Both numerical and face orders may vary independently in the general formula above.

[Signed-word verification](verify_two_rooted_shuffles.py) constructs the four physical side rotations on their Hamilton sites and substitutes the anchor-arrow expressions into every native face word. Each word reduces freely, keeping the seam and the prescribed root pins.
