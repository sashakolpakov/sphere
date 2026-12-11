# Transverse band words for the increasing portal filling

The two disk rotations give closed formulas for the based transverse co-cores in the dynamic handlebody that processes the active bands in increasing natural order. The active co-cores themselves give a free basis. In that basis every neutral co-core is a subword of a single interval of the outer order, with the earlier natural labels removed. A second basis reduces quadratic total word length to linear on an all-size family.

## Reading the dual edges

Base all co-cores at the centre of the final face cap, using radial paths to the ends of the transverse arc. Identify this basepoint with the gap just before the first positive active port via one common path. Orient longitudinal bands from positive to negative. The 0 band is the edge of the spanning tree between the two disks. Put \(b_0=1\), \(K_i=b_i b_{i-1}^{-1}\), and let \(d_i\) denote the one-based outer position of \(i\). In products indexed by a natural comparison use decreasing natural index unless stated otherwise. The [increasing filling](live-packets-and-free-generators-in-portal-fillings.md) gives longitudinal words \(a_i=W_i^{-1}b_{i-1}\), where \(W_i=\prod_{j<i,\ d_j<d_i}K_j\). Set
\[
 U_i=\prod_{j>i,\ d_j<d_i}K_j,\qquad U_0=b_h,qquad U_{h+1}=1.
\]
The active and neutral co-core words, with orientations chosen below, are
\[
             Z_i=U_iK_iU_i^{-1},\qquad D_i=U_iU_{i+1}^{-1}\quad(0\le i\le h)
\]
where the active formula has \(1\le i\le h\). In particular \(D_h=1\). The \(Z_i\) form a free basis since each conjugator uses only larger indices.

For the proof, trace the unique face boundary from the chosen gap in the positive disk. The packet of each \(i\), in outer order, is \(a_i b_{i-1}^{-1}b_i a_i^{-1}\). Close by traversing the 0 band forward and \(b_h\) backwards. These steps follow from the two literal rotations, including when \(i=1\) and the intervening neutral band is 0. The prefix before packet \(i\) is \(R_i=U_iW_i\): it is the descending-natural product of all \(K_j\) with \(d_j<d_i\). Indeed the packet is \(W_i^{-1}K_iW_i\), so multiplying on the right inserts \(K_i\) in its proper descending position. After the first two steps the prefix is \(U_i\).

The co-core of any band follows the radial basing to one side, crosses transversely, and returns by the radial basing from the other side. Push both radial paths to boundary prefixes in the cap, and move both ends of the transverse arc to the **same positive end** of the band. Its word is the prefix just before the forward occurrence times the inverse of the prefix just after the backward occurrence. The formula is unchanged if the backward occurrence happens first, because the rim is trivial in the handlebody. For an active band, invert this common orientation: the end-of-packet prefix times the inverse of the beginning prefix gives \(Z_i\). For \(b_i\), the two prefixes are \(U_i\) and \(U_{i+1}\); the 0 and last bands use the sentinel and give the stated endpoint conventions. As an additional sign check, putting \(A_i=Z_i^{-1}\) gives both physical face equations
\[
  D_0D_1\cdots D_h A_{\pi(1)}\cdots A_{\pi(h)}=1,
  \qquad
  D_0 A_1D_1\cdots A_hD_h=1.
\]
The second telescopes to \(b_hK_1^{-1}\cdots K_h^{-1}\).

## Interval words in the active basis

For each \(i\), one can also read \(U_i\) as the product of the \(Z_j\) over \(j>i,d_j<d_i\) in **decreasing outer position**. To see this, scan that set in increasing outer position. For an encountered label \(j\), every larger label preceding it in the whole order also belongs to the set. In the accumulated descending-natural product of \(K\) letters those larger labels form exactly the leading factor \(U_j\). Left multiplication by \(Z_j\) inserts \(K_j\) immediately after that factor. Applied to the full label set the same proof gives \(U_0=Z_{\pi(h)}\cdots Z_{\pi(1)}\), proving the first face equation as well.

Let \(E_i\) list the \(Z_j\) for \(j>i+1\) strictly between the positions of \(i\) and \(i+1\), in decreasing outer position. Removing the shared suffix of \(U_i,U_{i+1}\) gives the literal reduced words
\[
 D_i=
 \begin{cases}
 E_i^{-1},&d_i<d_{i+1},\\
 E_i Z_{i+1},&d_i>d_{i+1}.
 \end{cases}
\]
The endpoints are \(D_h=1\) and \(D_0=Z_{\pi(h)}\cdots Z_{\pi(d_1)}\). Thus, if \(K\) counts all triples \((i,i+1,j)\) in the definition of the planar portal routing statistic, the total weighted based length in the \(Z\) basis is exactly
\[
             2h+K+\operatorname{des}(\pi^{-1})+h-d_1+1.
\]
These are words of the transverse arcs closed through the final face. The longitudinal words use a different basing and a different formula.

## Removing letters from the ends

Consider the \(2^{h-1}\) orders where \(i\) is an endpoint of the surviving outer list on \(\{i,\ldots,h\}\) for every \(i\). Choosing left or right for each placement of \(1,\ldots,h-1\) gives exactly these distinct orders. Let \(T_i\) be the product of all \(Z_j\) on that surviving list in reverse outer order, and \(T_{h+1}=1\). Then \(T_i\) equals either \(Z_iT_{i+1}\) or \(T_{i+1}Z_i\). The \(T_i\) form a free basis by descending triangular substitution, and each \(Z_i\) has length at most two in it.

If \(i\) and \(i+1\) are removed from the same end, no surviving later label lies between their positions. Thus \(D_i\) is empty or \(Z_{i+1}\). If they are removed from opposite ends, all later labels lie between their positions. In the increasing-position case \(D_i=T_{i+2}^{-1}\). In the decreasing-position case \(D_i=T_{i+1}\) since \(i+1\) is then the leftmost survivor. Also \(D_0\) is either \(T_1\) or \(Z_1\). Consequently the *whole based tuple* has weighted length at most \(6h\) in this basis. For alternating removals, every pair spans all later labels and the active-basis statistic \(K=(h-1)(h-2)/2\) is quadratic. No length estimate here uses separate conjugations of different co-cores. The number of input orders for this particular reduction is exponential in \(h\).

## Cartesian subtree products and the exact deletion cost

For an arbitrary order, take its minimum Cartesian tree: the smallest label is the root, and the lists to its left and right recursively define the two child trees. Its inorder traversal gives the original outer list. Let \(H_v\) be the reverse-inorder product of the \(Z\) letters in the full subtree of \(v\), with empty subtrees contributing 1. Writing \(l(v),r(v)\) for the children gives
\[
 H_v=H_{r(v)} Z_v H_{l(v)},\qquad
 Z_v=H_{r(v)}^{-1}H_vH_{l(v)}^{-1}.
\]
Since descendants have larger natural labels, triangular substitution gives a free basis. Each nonroot occurs as a child just once, so the total active word length before weighting is exactly \(2h-1\).

Delete the labels in natural order. The survivors form an ordered list of entire original subtrees, with each component represented by its root. In step \(i\), replace the root \(i\) in that list by its left and right children, when present. Mark the gap between them, including the corresponding end of the replacement when a child is absent. For \(i<h\), the next label \(j=i+1\) is one of the resulting roots. Let \(t_i\) be the number of intervening whole components strictly between the marked gap and the component rooted at \(j\). Let \(J\) be the product of the \(H\) letters of those components in decreasing outer position. The two endpoint cases have different terms.

* If \(j\) is to the right of the gap, then \(D_i^{-1}=H_{l(j)}J\). The open interval from \(i\) to \(j\) contains all intervening components and the left part of the target tree. Its right subtree lies beyond \(j\).
* If \(j\) is to its left, then \(D_i=JH_{r(j)}Z_j=JH_jH_{l(j)}^{-1}\). Here the open interval contains the right part of the target tree, and the descending-position formula also includes \(Z_j\).

No cancellation is possible in either final expression: the intervening components are distinct, disjoint from the target tree and its children. At the initial endpoint \(D_0=H_{r(1)}Z_1=H_1H_{l(1)}^{-1}\), and at the other endpoint \(D_h=1\). In particular each left child contributes exactly one occurrence to the sum of the neutral lengths. Writing \(L\) for the number of vertices with a left child, the exact total weighted tuple length in this basis is
\[
 4h-1+L+\operatorname{des}(\pi^{-1})+\sum_{i=1}^{h-1} t_i.
\]

This also bounds the branching that survives a price cutoff in this *particular basis*. Fix the unlabelled ordered binary shape, of which there are fewer than \(4^h\) for \(h\ge1\). Its root receives label 1. At each step the side of the gap and \(t_i\) specify the next root uniquely. The number of orders with \(\sum t_i\le T\) is consequently at most \(4^h 2^{h-1}\binom{T+h-1}{h-1}\). Its logarithm is \(O(h+T)\); observing only that each deletion creates at most two new neighbours overlooks the cost of identifying which surviving subtree will be selected next. The identity measures these displacements for the subtree-product basis. Other common free bases can have different costs.

The checker obtains the longitudinal words by successively tracing the old rims and then independently reads both sides of every band in the final one-face polygon. It compares the resulting literal words, the basis changes, the two partial-child subtree words and the interval formulas for all 873 orders through six handles. On alternating end removals it finds weighted lengths 2,176 and 317 in the two bases at 64 handles. Run `python3 -B worklogs/verify_dual_portal_cocore_words.py`. [Dual trace checker](verify_dual_portal_cocore_words.py)
