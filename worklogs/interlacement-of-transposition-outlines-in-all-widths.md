# Interlacement of the transposition outlines in all widths

Let \(\sigma\) be a fixed-point-free involution on \(0,\ldots,m-1\). In the standard rear filling of the alternating ear stock below, each two-cycle of \(\sigma\) gives a disjoint twelve-edge circle. For different two-cycles \(I,J\),
\[
 \operatorname{lk}_2(\Gamma_I,\Gamma_J)
 =\sum_{k\in I,\ j\in J}[k<j]\,[\sigma(k)>\sigma(j)] \pmod2 .
\]
The value is one precisely when their four endpoints alternate. The result concerns the original standard sphere, before any surgery on the twelve-edge circles.

## The stock and its attachments

Set the width to \(p=2m+1\). Use the [alternating A–C and B–D stock](crossing-ear-matchings-with-a-geometric-cost.md) with the chronological sources and B–D targets in the orders used in the [native outline verifier](verify_four_transposition_outline_fillings.py). The A–C heights are
\[
 m+1,\ m-\sigma(0),\ m+2,\ m-\sigma(1),\
 \ldots,\ 2m,\ m-\sigma(m-1),\ 2m+1 .
\]
The high and low A–C writes of block \(j\) occur at times \(4j\) and \(4j+2\). The high C targets come before all low C targets around that bank; their numerical positions decrease with time. Low C targets increase in order of \(\sigma(j)\). The two A sources in one block are neighbouring ears.

Complete the guard polygon to a disk \(D\) with all ear-bypass chords on its boundary. Inside it, connect the right guards of the high C targets in chronological order to the left guards of the low C targets in numerical order. These diagonals are nested. The lower fronts use the two numerical arms through the previous matched tip, bypassing every unspent ear by its guard chord. For an interior arc past an already spent slot use its original numerical faces, namely the faces adjacent to the exterior \(v\) fan. Use a direct cone on each lower polygon and the standard rear bigon through \(h_i,P_i\) on every write. Here \(h_i\) is its new axis midpoint and \(P_i\) its matched tip. Rear bigons at the sixteen indicated ears in the four-outline example can be postponed. More generally the bigons at all the high and low A–C writes have distinct link vertices and can be postponed together. Their supports avoid all the other numerical and front operations.

If \(I=\{a,b\}\) is a two-cycle, trace low \(a\) from source to target, high \(b\) back to its source, low \(b\) from source to target, and high \(a\) back to its source. Traverse a tube by its two guard-to-\(P_i\) edges. The source connectors are the inter-ear rim edges in the two blocks. The target connectors are the two prescribed diagonals. Distinct circles use disjoint materials. Their individual passages and connectors are also visible on the rear vertex link before the postponed fillings, along the true \(t\)-faces. In particular a target connector uses its original guard-to-guard diagonal, whose incident cone at \(t\) is unaffected by a switch across an ear.

## Three local chain relations

Work over \(\mathbf F_2\) in the exterior \(X\) before the postponed rear caps. A projected rear belt \(\alpha_i\) is the sum of the two actual \(h_iP_i\) edges. The two \(t h_iP_i\) faces project the true two-edge link meridian to that cycle. For a write whose rear has already been capped its belt bounds there.

1. At either slot of write \(i\), let \(l,r\) be the two guards. The pre-write and post-write routes around the ear differ by the edge cycle \(lP_i r l\). The three switch triangles \(h_i l r,\ h_iP_i l,\ h_iP_i r\) have total boundary \(lP_i r l+\alpha_i\). The \(h_i l,h_i r\) edges cancel. The two remaining \(h_iP_i\) sides are on opposite switch faces: bisecting the switched axis gives one on each true \(t h_iP_i\) face. These three triangles contain neither pole and survive subsequent cuts. Thus a passage through an already spent numerical tip may be replaced by the guard chord at the price of exactly one \(\alpha_i\).
2. Modulo \(\alpha_i\), changing guards or choosing \(h_i\) in place of \(P_i\) gives the same homology class for a passage through write \(i\) between its two slots, after joining the endpoints by paths in \(D\). The guard change through \(h_i\) uses \(h_i l r\). To replace \(h_i\) by \(P_i\), use one \(h_iP_i g\) triangle at each end. Their \(h_iP_i\) sides are either equal or differ by the belt. This comparison is supported at the named write and in \(D\).
3. The projected front word of every write bounds in \(X\). For each edge of the word take the triangle from that edge to the front centre, opposite the lower pole in the inserted tetrahedra. The triangles form the fan on the word with its actual edge identifications. Later pole cuts preserve these triangles. All arcs consisting solely of guard chords, inter-ear edges and the fixed target diagonals lie in the original disk \(D\), whose vertices are all guards and whose faces survive the construction.

## Counting a foreign belt

For a given block \(j\), add the projected fronts at times \(4j+1,4j+2\). These two words pass through the high at \(4j\), twice through the intervening B–D write, and through the low at \(4j+2\). The intermediate passages cancel modulo its belt and paths in \(D\), by the second relation.

Apply the first relation to every other previously spent slot encountered in these two words. Bypasses at unspent slots are already in \(D\). For a foreign block \(k\ne j\), both its high and low are spent at both relevant times if \(k<j\); neither is spent if \(k>j\). On the A side, the two numerical arms overlap except for the interval between the adjacent high and low sources in block \(j\), together with their common B endpoint. This gives no foreign A slot of either kind. On the C side their symmetric difference is the interval between the high and low targets of \(j\), up to their common D endpoint. It contains each earlier high target. It contains the low target of \(k\) precisely when \(\sigma(k)<\sigma(j)\). Thus the contributions from foreign block \(k\) are
\[
  [k<j]\alpha_{\mathrm{high}(k)}
  +[k<j][\sigma(k)<\sigma(j)]\alpha_{\mathrm{low}(k)}.
\]
The endpoints of these intervals belong to the active writes. Terms from the B–D bank contribute only B–D belts.

Now sum the preceding calculation over the two labels \(j\in J\). The four active high/low passages coincide with those of \(\Gamma_J\), modulo belts at those four writes. Their different connectors are all in \(D\). Consequently the displayed sum gives the foreign belt contributions to \([\Gamma_J]\) in \(X\), up to belts at its own writes and at B–D writes.

To compute linking with a different \(\Gamma_I\), push that circle along its \(t\)-faces onto the rear boundary and slightly into the standard filling. The push avoids \(\Gamma_J\) since the two outlines have disjoint materials. A standard meridian disk meets the pushed circle modulo two exactly when it passes through the corresponding tube. In the link sector at \(tP_i\), the two \(t h_iP_i\) belt faces separate the two slot sectors: the two guards of one slot join on their external \(k\) side and the other slot lies between the other two ends of the switch. A source-to-target passage therefore crosses once, and a disjoint tube gives zero. Equivalently, close the exterior chain relation by the meridian disks and intersect it with the pushed circle. Each \(k\in I\) uses both its high and low tube, giving precisely the stated cross-inversion formula. For \(a<c\) and \(I=\{a,b\},J=\{c,d\}\) with each pair increasing, the number of directed cross-inversions is respectively zero, one or two in the disjoint, alternating or nested arrangements.

For a bipartite matching between two ordered halves this gives all partner comparisons from marked outlines. Even without individual labels the graph retains factorially many possibilities on simple permutations, as explained in the [four-component certificate](four-transposition-outlines-with-a-joint-sphere-filling.md). The proof gives parity. Signed linking and alternative sphere surgeries are verified only for the documented finite examples. A uniform small sphere realization of the outlines remains open.
