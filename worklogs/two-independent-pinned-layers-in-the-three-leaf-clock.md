# Two independent pinned layers in the three-leaf full clock

Write \(R i=i+1\) on \(N\) packet positions and \(J_a i=a-i\). A matching can have fixed points. The following native presentation accepts a matching \(P\) commuting with \(J_0\) and an arbitrary integer phase \(c\). The three families \(W(P), W(PJ_0), W(PJ_c)\) are positive. There is one further relation
\[
           \prod_{i\in C}x_i^{-1}x_{Ai}^{-1},\qquad
           C\text{ a cycle of }R^c A^2,\quad A=R^{-1}P.
\]
All products follow the indicated cycle order. The first two positive families equivalently give \(x_{Pi}=x_i^{-1},\ x_{J_0 i}=x_i\), with \(x_i=1\) at the fixed points of \(P\) or \(PJ_0\). Retaining these singleton equations matters in the layer reductions below. The table costs \(80N\) tetrahedra and the numbered clock recovers \(P\).

## Derivation from the native returns

Use five indices \((i,t)\) per packet in the [three-leaf construction](three-leaf-comparisons-in-the-full-partner-clock.md). The forward page \(g\) advances \(t\) cyclically within each packet. The other forward page \(f\) interchanges \((i,0)\leftrightarrow(i-1,3)\) and \((i,1)\leftrightarrow(i-1,2)\) and fixes role 4. These are nested at each packet boundary, hence noncrossing. In roles 0,1,2 use the key \(i\); in roles 3,4 use the key \(i+1\). Then \(d=gf^{-1}\) exchanges 1 and 3 at the same key, advances the key on role 2, takes 0 to 4 at the same key, and takes 4 to 0 one key earlier. The registration \(p\) preserves the five roles. In key coordinates put
\[
          (p_0,p_1,p_2,p_3,p_4)=(J_{c-1},P,J_{-1},P,J_c).
\]
It is involutive and reverses \(d\). The initial \(W(p),W(pd)\) kill the two reflected long cycles. The remaining letters in roles 1 and 3 coincide at each key and satisfy \(W(P)\).

Put \(u=p f^{-1}(pd)f\). On the one-role orbit 1 it gives \(PJ_0\), with positive single-letter factors. The two-role orbit 3,4 has key transfers identity then \(PJ_c\), with a positive letter only on role 3. On the two-role orbit 0,2 the transfers are \(J_0P\) then \(J_{c-1}PR\). Its two factors starting at key \(i\) are \(x_i^{-1},x_{J_1 P i}^{-1}\). On imposing \(W(PJ_0)\), commutation of \(P\) with \(J_0\) gives \(x_{J_1 P i}=x_{Ai}\). The composite is \(R^cA^2\), proving the presentation. In the four-page table the numbered full partner recovers \(p\) and hence its restriction \(P\) by the previous construction.

## Four numerical layers

Take \(N=4n,\ c=4k+1\) and use sites \(4i+t\). On the \(n\) layer indices write \(S i=i+1,\ H i=-1-i,\ K=S^k\); the local notation \(J_a i=a-i\) now refers to these indices. Let \(\pi\) be any involution. Pick a submatching \(\kappa_0\) of \(J_0\) and a submatching \(\kappa_2\) of \(H\) by fixing either both sites of an omitted pair or neither. Choose the four restrictions of \(P\), in layer order, to be
\[
                   \kappa_0,\quad\pi,\quad\kappa_2,\quad H\pi H.
\]
This \(P\) commutes with the packet reversal. The two initial positive systems kill every letter on layers 0 and 2. A site of either is fixed by the matching or its product with the reversal. The letter on layer 3 at \(i\) is the letter \(z_{Hi}\) from layer 1. On layer 1 the remaining condition is exactly \(W(\pi)\).

The return \(PJ_c\) exchanges layers 0 and 1, and exchanges 2 and 3. Its active-site returns give two independent positive families
\[
             W(\pi\eta),\qquad W(\pi\zeta),\qquad
             \eta=J_k\kappa_0 J_k,\quad \zeta=K^{-1}\kappa_2K .
\]
Here \(\eta\) may be any submatching of \(J_{2k}\), and \(\zeta\) any submatching of \(J_{-1-2k}\).

For the last native family put
\[
 T_1=J_0\kappa_0 K\kappa_0\pi,\quad T_2=K^{-1}\pi,\quad
 T_3=\kappa_2 K\kappa_2H\pi,\quad T_4=K\pi,\quad F=T_4T_3T_2T_1.
\]
Its exact relators are the products, around the cycles of \(F\), of the four-letter blocks
\[
 z_i^{-1} z_{T_1 i}^{-1} z_{T_2 T_1 i}^{-1} z_{T_3 T_2 T_1 i}^{-1}.
\]
Indeed \(R^cA^2\) goes from layer \(1\) successively to \(0,3,2,1\). Its four respective key maps before eliminating the pinned layers are \(K\kappa_0\pi, K(H\pi H)S^{-1}\kappa_0,K\kappa_2(H\pi H),K\pi\kappa_2\). At a live layer the current site contributes its letter. At a pinned layer its \(A\)-successor contributes the letter. Substituting these four maps gives exactly the displayed block and return. Thus a single \(\pi\)-stock receives two separately selectable cap families at \(320n\) tetrahedra.

## Two layers and a single defective transposition

For \(N=2n,\ c=2k+1\), select on the even layer a submatching \(\kappa\) of \(J_0\) and on the odd layer a matching \(\pi\) commuting with \(H=J_{-1}\). As before let \(K=S^k\). Only the odd-layer letters survive, with \(W(\pi),W(\pi H)\) and the cap \(W(\pi J_k\kappa J_k)\). The mixed return gives two-letter negative blocks \(z_i^{-1}z_{K\pi i}^{-1}\) on the cycles of
\[
                           F=S^{-1}\kappa K\kappa\pi K\pi .
\]
For verification the first return on the odd layer before changing origin is \(K\pi G\) with \(G=S^{-1}\kappa K\kappa\pi\). Each block starts at \(i\) and has its other letter at \(Gi\). Move this second letter to the next block's beginning and relabel keys by \((K\pi)^{-1}\); the return becomes \(GK\pi=F\).

There is a factorial stock in which all but two sites of \(F\) are fixed. Take \(n=2q\), \(q\equiv1\pmod4\), \(k=q\), and choose \(\kappa\) to act by \(J_0\) on the symmetric semicircle \([-(q-1)/2,(q-1)/2]\) and to fix its complement. Its switch indicator is \(J_0\)-symmetric and complementary at \(i,Ki\), giving \(\kappa K\kappa=KJ_0\). The group \(\langle K,H\rangle\) has one two-site orbit \(E=\operatorname{Fix}(KH)\) and \((q-1)/2\) regular four-site orbits. Match these regular orbits in arbitrary pairs. On each pair of regular orbits use an affine Klein-group isomorphism interchanging \(K,KH\) and preserving \(H\), and its inverse in the opposite direction. Set \(\pi=1\) on \(E\). Then \(\pi K\pi=KH\) on every regular orbit and \(\pi K\pi=K\) on \(E\). Since \(F=(KH)^{-1}\pi K\pi\), its only nontrivial cycle is the transposition of \(E\). Its bigons identify \(z_{Ki}=z_i\) on all regular sites, and the exceptional sites are already pinned. Each matched pair of four-site orbits leaves one free letter before the last positive cap. There are at least \(((q-1)/2-1)!!\) distinct named inputs. This count precedes \(W(\pi J_k\kappa J_k)\); it is not a count of spheres.

The [word checker](verify_pinned_three_leaf_layers.py) assembles the native five-role permutations, verifies the reversal, and compares the signed cyclic relators with both explicit layer formulas on 252 tables.

### Completing the last cap to a polygon

The final cap in that two-layer factorial stock permits only exponentially many full-rank inputs. The proof allows any switch mask for \(\kappa\) invariant under \(J_0\) and complementary under \(K\), provided the choice of the switch bit is retained also at the fixed sites of \(J_0\), where either bit gives the same map. As a permutation \(\kappa'=J_q\kappa J_q\) uses the complementary mask of the same reflection \(J_0\). Call the selected sites active. There is one active site per residue modulo \(q\), and \(\kappa'\) acts there as \(a\mapsto-a\). The regular four-site packets each contain two active ports, at residues \(a,-1-a\). Link them by an auxiliary involution \(h\), fixing the one exceptional active port. On the \(q\) active residues the two maps \(h,\kappa'\) are precisely the two reflections \(a\mapsto-1-a\) and \(a\mapsto-a\). Their union is one alternating path since their product is a full rotation and each has one fixed site.

In a chosen pair of regular packets retain those edges of \(\pi\) having both ends active. They form a partial bijection on the two ports. Complete it arbitrarily to a two-port bijection between those same packets, and use its inverse in the reverse direction. Write \(\widehat\pi\) for the combined port matching, fixing the exceptional port. The completed cap gives a quotient of the group after the original cap. In fact an alternating path under \(\pi,\kappa'\) gives no original relation after imposing \(W(\pi)\): the path's permutation cycle is reversed by \(\pi\), inverse partners cancel from the middle out, and any fixed \(\pi\)-letters are pinned. A closed alternating component uses only selected ports, since \(\kappa'\) fixes the other sites. It is unchanged by the completion. The retained labels on the two ports of any regular packet are the same, with inverse labels on its matched packet.

Remove the exceptional port from the alternating path and close the remaining ends into a polygon. Each regular packet gives one boundary side, with the two ports as its ends. The pairing of these sides and the endpoint identifications are exactly the completed two-port bijections. If there are \(m=(q-1)/4\) matched pairs, there are \(m\) edge variables. An old closed alternating component of the completed graph gives the binary incidence row at a vertex of this polygon gluing, counted with multiplicity at a loop. Indeed the alternating orbit follows the two gluing operations at a port: switch to the identified end of its partner side, then to the other port at its boundary corner. Following the orbit encounters one copy of the edge variable each time it crosses an endpoint identification. Both orientations give the same binary row. Closing the path adds the missing corner and preserves each old closed component. Hence all cap rows are in the binary incidence span of the resulting connected graph with \(v\) vertices, of rank \(v-1\). Full rank forces \(v\ge m+1\). Because the graph has only \(m\) edges, it is a tree. Traversing the original polygon is consequently a contour of this tree: removing any edge separates the two contour intervals between its occurrences. Thus pairs of sides do not cross, yielding at most \(\operatorname{Cat}_m\) side matchings and at most \(2^m\) choices of endpoint identifications. The mask and the affine registrations within the paired four-site packets cost only \(\exp(O(q))\). The factorial stock remaining after the bigons therefore becomes exponential upon imposing its one final cap. This argument uses that single cap and does not cover the two independently selectable caps of the four-layer model.

### Catalan many actual sphere registrations

For the centered mask every noncrossing pairing of these \(2m\) polygon sides passes the true group test. The active sites are a centered semicircle translated by \(K\). Its two sites in any regular packet are exchanged by \(H\): on the centered interval \([-(q-1)/2,(q-1)/2]\) the map \(i\mapsto-1-i\) stays in the interval except at the exceptional endpoint, and translation by \(K\) commutes with \(H\). Choose in every pair of sides the endpoint identification reversing their contour directions. The affine isomorphism of regular packets swapping \(K,KH\) and preserving \(H\) can send any prescribed active port to any prescribed active port of its partner. On the second active port it must commute with \(H\), giving exactly the other prescribed identification. Its inverse gives the registration in the reverse direction. Thus \(\pi\) already preserves all active ports; no extra edges in the comparison completion are required.

The polygon obtained by these noncrossing, oppositely directed side pairings has a tree as its side graph. This follows by removing an innermost adjacent pair, which removes one leaf edge, and continuing. All vertex rows except possibly the one containing the former path ends occur in the native cap. Root the tree at that vertex. Each other vertex row records each incident tree edge once with coefficient \(+1\) or \(-1\); after its child edges have died this row kills its parent edge in the actual group. Induction leaves no generator. The \(\operatorname{Cat}_m\) choices give different numbered partners at \(320(4m+1)\) tetrahedra and hence different unmarked spheres up to the polynomial reading multiplicity in the native transfer. This proves that the successful two-layer Klein inventory has exponential order. The checker also constructs all 196 such registrations through six pairs of sides and eliminates the literal residual words at every size.
