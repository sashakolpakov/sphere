# Radix register tickets and shared donor arms

Let a source word of length \(n\) take values at leaves of depth \(h\) of an ordered \(B\)-ary tree, \(B\ge3\), using only digits \(0,\ldots,B-2\). For each event \(i\) and each of its \(h\) parent-to-child steps let \(s_{i,j}\) be the number of earlier siblings of that child which have received at least one prior event. The [single-use donor register](one-use-pairs-in-sparse-portal-merges.md#exact-price-from-the-two-ends-of-one-prefix-per-donor) gives an actual sphere of size
\[
                O\!\left(nh+\sum_{i,j}s_{i,j}\right).
\]
A fixed histogram of source letters makes all the source words recoverable from their bank permutations, with the usual polynomial ambiguity on passing to triangulations. For a uniform histogram on \(d=(B-1)^h\) leaves, \(n=kd\), there are \(n!/(k!)^d\) different bank permutations. The displayed bound charges full spatial and chronological travel once per sibling group. Directly charging every conjugating arm can charge the same groups \(h\) times per source event.

## The rank keys and threshold words

Number all leaves from zero in lexicographic order. Use half-open leaf intervals. Give a node \(u\) on an active path the key \(b_u\) of its right endpoint. At one source event insert \(h\) physical donors, beginning at the leaf and proceeding towards the root, stopping at its child. Their keys strictly increase because none of the children visited is last. Order the full spatial bank by increasing key with chronological *increasing* tie-break. Two different active nodes cannot have the same key: intervals with a common right endpoint are nested along last-child steps. The fixed histogram gives the sorted multiset of keys. Reading the key of the first donor of every chronological block and subtracting one recovers its source leaf.

Each active node has a state \(X_u\), initially empty. In the first chart every helper replaces its node's state by its own distinct free generator. At any boundary \(b\) the canonical cover of the leaves strictly before \(b\) gives a product \(K(b)\) of current registers in spatial order. At a node boundary along an active path use its full node; any expansion through a rightmost child has no competing active key. Equivalently the canonical cover uses maximal full subtrees in the complete \(B\)-ary tree. For the current path let \(u_1,\ldots,u_h\) go from leaf outwards and abbreviate \(b_l=b_{u_l}\). Let \(A_l\) be the product of previous registers for the earlier siblings on the path down through \(u_l\); then \(K_{\rm old}(b_l)=A_l X_{u_l}^{\rm old}\). Put
\[
 D_l=X_{u_l}^{\rm new}(X_{u_l}^{\rm old})^{-1},\qquad
 Y_l=A_lD_lA_l^{-1},\qquad Y_0=1.
\]
The auxiliary change at level \(l\) is \(Z_l=Y_lY_{l-1}^{-1}\). For every relevant threshold, the physical helpers through it form an initial segment of the block. If its largest included index is \(l\), the only **canonical-cover factor** that changes is \(X_{u_l}\), and the new threshold product is \(Y_l K_{\rm old}\). A threshold below \(b_1\) sees no change. At the final sentinel take the ordered product of the root children's registers, including an empty final child. These facts follow either from ordered sibling lists or by comparing the first differing digit of the two source leaves.

Let \(R\) reverse a word without inverting its letters. Assign the donor \(y_l=R(Z_l)\). Each image has its fresh marker once and otherwise uses only previous ones, so this is an invertible change of basis. Chronological multiplication at any threshold now gives \(R(K)\) between source events. Within a block the strict and inclusive native words are exactly
\[
  G_l=R(Y_{l-1}A_l X_{u_l}^{\rm old}),\qquad
  H_l=R(Y_l A_l X_{u_l}^{\rm old})=X_{u_l}^{\rm new}R(A_l).
\]
This uses the tie convention: all earlier occurrences at the same key count. The first letter of \(H_l\) is fresh. Thus \(y_l=G_l^{-1}H_l\) has its literal middle gap in the reduced word.

## Concentrating all the marked long seams in one positive face

Number the \(M=nh\) helpers by time. Give the second, private donor at \(t\) the word
\[
                   b_t=H_t^{-1}v_tG_{t+1},\qquad G_{M+1}=1
\]
using a fresh \(v_t\). This is independently invertible after fixing the genuine donors. The \(G_1\) word is empty. The outer product of the pairs \(y_tb_t\) is the product of the \(v_t\), so the full baseline costs \(3M\).

In every copy of \(y_t\) mark its middle gap \(G_t^{-1}\mid H_t\), and in \(b_t\) mark just before \(v_t\). For the separate strict and inverse inclusive neutral bands use the beginning of \(G_t\) and the end of \(H_t^{-1}\). In the negative natural triangles \(G_t,y_t,H_t^{-1}\), each inverse seam cancels locally and all three marks reach the outside region. In the negative terminal sequence and the positive outer active sequence \(y_1,b_1,\ldots,y_M,b_M\), adjacent inverse arms cancel and the marks stay on their exterior sides. All other words there and on the baseline have total length \(O(M)\). This is the [two-face marked-gap construction](telescoping-donor-pairs-and-the-positive-tail.md) with unequal left and right arms. Its only remaining positive streams are the chronological \(y_t\) and the spatial packets \(G_tH_t^{-1}\). It suffices to join their prescribed marked regions and one initial corner with the crossing budget claimed above.

**Chronological stream.** A complete source block has ticket \(R(Y_h)\) of length at most \(2+2s_{i,\mathrm{root}}\). Measured from the start of that block, the positive region of its level \(l\) median is at the word
\[
              R(Y_{l-1})G_l^{-1}=R(A_lX_{u_l}^{\rm old})^{-1}.
\]
For a child \(u_{l-1}\) of \(u_l\), \(A_{l-1}=A_l L_l\), where \(L_l\) lists its live earlier siblings. Consequently the successive medians have distance at most \(2+|L_l|\). The first median has distance at most \(1+\sum_j s_{i,j}\) from the start. The last median and the final block ticket have distance at most \(1+s_{i,\mathrm{root}}\). To realize these distances by actual chords, reduce each boundary subword *between consecutive marked gaps* internally before matching the remaining disk. Each reduced subword's length is the Cayley distance just computed. Its cancelled pairs separate no marks. Join blocks using their tickets. This argument counts each surviving physical crossing, including repeated labels on different chords.

**Spatial stream.** For any spatial initial segment let \(P\) be the chronological product of the genuine native letters in it. Its last packet telescopes as \(P_{\rm before}P_{\rm after}^{-1}=G_tH_t^{-1}\). The final-state products on the left and right ends of a node interval are \(R(K)\) and \(R(KX_u)\). Therefore the complete subtree chunk reduces to the single ticket \(X_u^{-1}\). Every child chunk comes before the node's own packets, which occur in chronological order. These nested intervals give a simultaneous dissection of the rank face, as in the [spatial separator construction](spatial-window-separators-and-paid-later-rank-witnesses.md). There are at most \(M\) nonempty nodes. Nodes with no marked descendants require no cuts.

For an update at \(u_l\) with \(l>1\) put
\[
       J_l=L_l D_{l-1}L_l^{-1}.
\]
At a leaf put \(J_1=1\). Substituting \(A_{l-1}=A_lL_l\) in the actual neutral words gives, after cancelling the common outer arm,
\[
           G_l H_l^{-1}=X_{u_l}^{\rm old} R(J_l)(X_{u_l}^{\rm new})^{-1}.
\]
Thus each packet between successive outer marks at its node has reduced length at most \(4+2|L_l|\). At the leaf it has length at most two. The packet marks lie at its two outer ends, so every internal cancellation is available. In local node coordinates starting after the child tickets, the region reached after an update is \(R(C_u) X_u^{-1}\), where \(C_u\) is the current ordered product of its child registers. Indeed \(C_u\) changes by left multiplication by \(J_l\), and successive old/new \(X_u\)'s cancel in the packet product. The remaining child and parent tickets have linear total length. Glue opposite tickets in reverse slot order, then join the remaining two positive streams using their tickets and the short outer word. All disks have trivial boundary word by the threshold identities. The two-face marked-band spine and relative ball replacement give the claimed sphere estimate.

The stock with the displayed explicit price alone has a comparison in the opposite direction. At a given parent record whether the child is new and the index \(s_{i,j}\) among its currently seen siblings. A new child is inserted after exactly that many old ones. An old child is the next old one after those \(s_{i,j}\). These dynamic ordered lists reconstruct the chosen paths. At the end identify each list with the known ordered children of its node from the fixed histogram, starting at the root. Self-delimiting integer codes therefore use \(O(nh+\sum_{i,j}\log(2+s_{i,j}))\) bits. The full-support balanced stock has log count of order \(n\log d\\), whereas the uniform sphere estimate is \(O(nhB)\). A stronger geometric treatment of the between-mark pieces is needed to prove a superexponential lower bound.

## A second chart with unit changes inside both conjugating arms

One can instead set \(X_u=C_u P_u\), where \(P_u\) is the latest fresh unit at that node. Refreshing the \(P\)'s from leaf towards root still produces a free basis on all helpers. The child product changes by \(J_l C_u^{\rm old}=C_u^{\rm new}\). With \(g_l=R(A_l C_{u_l}^{\rm new})\) the exact native words are
\[
    G_l=P_{u_l}^{\rm old}g_l,\qquad H_l=P_{u_l}^{\rm new}g_l,\qquad
    y_l=g_l^{-1}(P_{u_l}^{\rm old})^{-1}P_{u_l}^{\rm new}g_l.
\]
Here a never-used old drift is empty. This expresses both terminal and natural copies with literal common arms and a core of length at most two. The recursed \(C_u\) includes live descendants. In this second chart the spatial tickets \(X_u\) can be long.

The [verification](verify_radix_register_tickets.py) checks all strict and inclusive words independently from their rank-time definition, every subtree ticket, free triangularity, histogram decoding, unit-state median differences and the local packet identities. It covers 1,231 schedules in both charts and 18 native disk compilations, including the private bridge.
