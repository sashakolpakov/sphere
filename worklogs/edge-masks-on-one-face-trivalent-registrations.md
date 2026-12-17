# Edge masks on one-face trivalent registrations

Take the [four-layer full-partner construction](two-independent-pinned-layers-in-the-three-leaf-clock.md#four-numerical-layers). For an odd number \(n\) of bulk sites choose \(k\) coprime to \(n\), put \(h=-k^{-1}\bmod n\), and renumber the bulk by multiplying original indices by \(k^{-1}\). Write \(S i=i+1\) and \(J_s i=s-i\) in these new coordinates. The four-layer operators \(K,H\) become \(S,J_h\). Take \(\kappa_0=J_0\), so the first cap is \(\eta=J_2\), and let \(m=\kappa_2\) be any submatching of \(H=J_h\).

Take an involution \(p\) commuting with \(\eta\) for which \(A=S^{-1}p\) has order dividing three. Equivalently \(U=Sp=pA^{-1}p\) has order dividing three. Put \(b=p\eta\); it commutes with \(p\) and reverses \(U\). The oriented graph has the \(U\)-cycles as vertices and the paired \(p\)-darts as edges. Fixed \(p\)-darts are legs. It has one face in order \(S=Up\), and \(b\) reverses its orientation.

On the generators impose \(W(p),W(p\eta)\), giving \(z_{pi}=z_i^{-1}\), \(z_{\eta i}=z_i\), and \(z_i=1\) at fixed sites of \(p\) or \(p\eta\). The remaining positive family is \(W(p S^{-1}m S)\). Define
\[
                         C=mSmHS\eta,\qquad F=UC.
\]
The remaining mixed family multiplies the following blocks in \(F\)-cycle order:
\[
                       z_i^{-1}z_{Ui}^{-1}z_{S^{-1}i}z_{Ci}^{-1}.
\]
Indeed the first two partial index products of the four-layer formula are \(A\eta,A^2\eta=pS\eta\); their letters are \(z_{Ui},z_{S^{-1}i}^{-1}\). The third product is \(C\), and the fourth is \(F\). The resulting numbered four-page table costs \(320n\) tetrahedra.

## Local vertex comparisons

For \(h=2\), attainable at every odd \(n\) by \(k=(n-1)/2\), we have \(H=\eta\) and \(C=m S m S^{-1}\). Let \(m'=pmp\) and \(D=m'm\). Both \(m,m'\) are submatchings of \(\eta\), hence commute. On a four-dart edge class \(D\) applies \(\eta\) if exactly one of the two \(\eta\)-pairs is selected, and otherwise fixes the class. There is an exact conjugacy
\[
                         F=(Um)(UD)(Um)^{-1}.
\]
This follows from \(S=Up\) and \(F=U m U m' U^{-1}\).

Suppose first that \(m\) commutes with \(p\), assigning the same switch to both pairs on every ordinary edge class. Then \(D=1\) and every mixed word is indexed by a single \(U\)-vertex. At its dart \(t\), set \(i=Um t\) in the mixed family. The block becomes
\[
                 z_{Um t}^{-1} z_{U^{-1}m t}^{-1} z_t^{-1} z_{Ut}^{-1}.
\]
Set \(L_t=z_t^{-1}z_{Ut}^{-1}z_{U^{-1}t}^{-1}\). An unselected dart contributes \(L_{Ut}z_{Ut}^{-1}\). A selected dart contributes \(L_{pt}^{-1}z_{Ut}^{-1}\), since \(b\) reverses \(U\) and its letters are inverse partners. In particular an unmarked trivalent vertex gives the fourth power of its based three-letter word. If precisely one incident edge is marked the neighbour's based three-letter word is conjugate to the cube of the given vertex word, by multiplying the three blocks around that vertex. A fixed \(U\)-dart instead contributes only one block; the word must not be tripled there.

Over \(\mathbf F_2\) set \(c_v\) to the sum of edge labels at a trivalent vertex. Its mixed row is \(\sum_{vw\text{ marked}}(c_v+c_w)\) if all its marked neighbours are trivalent. A fixed \(p\)-leg has label zero and can be viewed as a loop back to the same vertex for this formula. Each pair of other labels in the block contributes \(c_v+z_t\) or \(c_w+z_t\), and summing the three last pairs cancels them. For arbitrary masks there is still an exact formula on binary edge flows: assume each trivalent vertex sum is zero and each fixed \(U\)-dart has label zero. Then \(z_i+z_{Ui}+z_{S^{-1}i}=0\). The mixed cycle sums reduce to \(\sum_{t\in B} z_t\) for \(B\) a cycle of \(UD\), using the displayed conjugacy and \(z_{mt}=z_t\). This distinguishes an asymmetric edge, which changes the cycle being measured, from a uniform change of the vertex word.

## A factorial source for the test

Start from an oriented trivalent one-face map of genus \(g\) on \(12g-6\) darts. Subdivide one edge by a trivalent vertex with a third, fixed leg. This preserves the face and adds three darts. Take two copies with opposite vertex rotations. Attach the two fixed legs to two darts of one central trivalent vertex, leaving its third dart fixed. Both attachments pair previously fixed darts on different faces, joining their face cycles. The resulting \(S\) is full on \(n=24g-3\) sites. The reflection \(b\) exchanges copies, swaps the two attached central darts and fixes the third. It commutes with the edge involution \(p\) and inverts the vertex rotation. Consequently \(\eta=pb\) reverses \(S\) and has exactly one fixed site, the third central dart. Number that site 1 along the directed \(S\)-cycle. This gives precisely \(\eta=J_2\). Removing the central vertex separates the two copies, and the subdivision vertex is recognized by its restored fixed leg. Thus at most two original unrooted oriented maps give any one reading. The [enumeration of one-face trivalent maps](synchronized-three-partition-rotations-from-one-face-trivalent-maps.md) gives a pre-test inventory of logarithm \(2g\log g+O(g)\). Every phase or mask still has to pass the actual presentation above.

## Finite checks

At \(n=17\) there are exactly ten eligible involutions \(p\), including ones whose associated map has positive genus. For each there is a unit \(h\) and a submatching of \(J_h\) for which the native presentation above eliminates to the trivial group. At \(n=21\) the doubled genus-one trivalent donor instead has a mask giving exactly \(C_3\). This genus-two reflected table has an actual degree-three sphere cover. The [verifier](verify_trivalent_registration_masks.py) enumerates the 17-site partners, checks all eleven examples against the native signed rows, and identifies each group by Tietze elimination followed by a one-generator gcd. The count of passing masks on the factorial family as \(g\) increases is undetermined.
