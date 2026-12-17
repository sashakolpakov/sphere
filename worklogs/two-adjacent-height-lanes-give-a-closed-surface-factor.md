# Two local height lanes realize the closed-surface presentation of every matching

Use the matched private stock and the punctured disk of the [four-band construction](adjacent-private-height-pairs-give-four-band-caps.md). Keep the height \(h_i=x_{u_i}\) at the even address and put \(k_i=x_{v_i}\) at its following odd address. Let \(\alpha\) be the prescribed fixed-point-free involution of the \(p\) pair indices. Read subscripts modulo \(p\). The old unused address between the last and first pairs costs one extra packet.

Put two parallel lanes in each active height band. On the outer boundary use the straight matching \(u_i,v_i\) on the first lanes and the shifted matching \(v_i,u_{i+1}\) on the second. Assign the two lanes at each slot in the order of their two outer neighbours. The intervening boundary intervals have disjoint interiors. Place the joined arcs in small strips along these intervals, leaving the rest of the punctured disk connected. On the inner holes use the straight source matching for the first lanes and the shifted source matching for the second. In the remaining rim collar these are one connection to the left and one to the right of every hole. The two lane feet may arrive at a hole in either assignment. An annular neighbourhood of this hole joins them disjointly to the left and right corridors: either bijection between two points on its circles preserves cyclic order. These neighbourhoods are private and have bounded size. Thus both cap systems are genuine and simultaneous with \(O(p)\) total old and new incidences.

For \(i<j=\alpha(i)\) the new rows, cyclically based, are
\[
  k_i^{-1}h_i k_j^{-1}h_j,\qquad
  k_i^{-1}h_{i+1} k_j^{-1}h_{j+1}.
\]
The proof for the first row is the straight four-band trace. For the second start with \(e_{u_{i+1}}\). Its next band, traversed negatively, is \(e_{v_j}\), since its outer slot is \(B_{v_i}\). The next positive band is \(e_{u_{j+1}}\); the last is \(e_{v_i}^{-1}\). These choices use each lane of a given system once.

Write \(s_i=k_i^{-1}h_i\) and \(d_i=h_i^{-1}h_{i+1}\). The first family sets \(s_j=s_i^{-1}\). After keeping \(h_0\) as a free generator, replace the remaining even heights by the \(d_i\) with the single relation \(\prod_{i=0}^{p-1}d_i=1\). The second family becomes
\[
                s_i d_i s_i^{-1}=d_j^{-1},\qquad i<j=\alpha(i).
\]
The latter presentation, including the product row, is the group of a closed orientable surface of genus \(p/2\). Start with a sphere with \(p\) boundary circles. Based oriented boundary loops give the \(d_i\) and their product row. Gluing the paired circles by annuli with opposite boundary orientations introduces precisely the displayed stable letters. The resulting connected closed oriented surface has Euler characteristic \(2-p\). Thus the full native group after both families is
\[
             F_2 * \pi_1(\Sigma_{p/2}) * C_2^{*(2(2p+1)+1)} .
\]
The two free letters are \(h_0\) and the unused last height; all old private involutions survive. The construction above uses the two lane systems without adding even units.

In the one-vertex surface presentation, the large polygon has corners between \(d_{i-1}^{-}\) and \(d_i^{+}\). Each pairing quadrilateral inserts one germ of \(s_i\) between \(d_i^{+}\) and \(d_i^{-}\), and its opposite germ between \(d_j^{+}\) and \(d_j^{-}\). The cyclic order of the \(d\) labels in this link is numerical for every \(\alpha\). Reading the hidden pairing from this model would require a material identification of the two opposite stable germs. Their shared abstract edge label does not supply one in the developed surface.
