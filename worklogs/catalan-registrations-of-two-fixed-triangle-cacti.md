# Catalan registrations of two fixed triangle cacti

In the [vertex-permutation model](two-triangle-cacti-and-a-vertex-permutation-for-all-spheres.md) one fixed pair of rooted triangle cacti has at least \(\operatorname{Cat}_m=\binom{2m}{m}/(m+1)\) successful registrations on \(2m+4\) vertices. In the following explicitly specified \(m!\) assignments, with the local interleavings prescribed, precisely \(\operatorname{Cat}_m\) give \(S^3\). This proves \(M_r\ge\operatorname{Cat}_{r-1}\) for every \(r\ge1\).

Start with red and blue copies of the same square, with corresponding vertices identified. Use the planar order with a digon between each pair of corresponding edges. These four digon words identify the four vertex letters; pin one vertex \(o\), killing all four. At one corner of the pure red square face at \(o\) put \(2m\) slots, alternately red and blue. Each slot consists of the two ends of a triangle of that colour attached only at \(o\). Restricting the full rotation to either bank gives a fixed rooted plane cactus with \(m\) triangle branches at the same vertex. In the cyclic orders below the slot is traversed from first end to second.

Match the red slots bijectively to the blue ones. In each matched pair identify the two added leaf vertices of the red triangle with the corresponding two of the blue triangle; call them \(p,q\). In the red slot put the end toward \(q\) first and that toward \(p\) second; the blue slot has the order \(p,q\). These orders and the rooting are fixed before selecting the bijection. At \(p\) put the cyclic order
\[
  (\text{red to }o,\ \text{red to }q,\ \text{blue to }q,\ \text{blue to }o).
\]
At \(q\) put the reverse cyclic order of these four paths, namely red to \(o\), blue to \(o\), blue to \(p\), red to \(p\).

At each matched pair the full face walks include its two pure triangle faces and the red/blue digon on \(p,q\). The latter sets \(x_p=x_q=y\). The only two remaining passages through this pair go from the entrance of the red slot through \(q\) to the exit of the blue slot, or from the blue entrance through \(p\) to the red exit. Their labels are \(y\) and \(y^{-1}\), since \(x_o=1\). All the original square digons still kill the old square letters. Thus the entire remaining presentation is obtained from the cyclic slot order by traversing paired slots, writing \(y\) in one direction and \(y^{-1}\) in the other, and continuing just past the paired slot. There is one relator per resulting circuit.

If the pairing is noncrossing, remove an adjacent matched pair. The short circuit kills its letter, and the other circuits become exactly those for the remaining pairs. This proves triviality by induction. If two pairs cross, switch those two pairs first in the cyclic slot order. The first cuts one circuit into two and the second joins them again. Each of the remaining \(m-2\) swaps increases the number of circuits by at most one, so there are at most \(m-1\) rows for \(m\) generators. Their signed exponent rows sum to zero, and their quotient has nontrivial abelianization. This proves the asserted exact test.

Finally any noncrossing perfect matching of \(2m\) positions connects opposite parities, since the positions strictly inside an arc must pair among themselves. Red and blue alternate here. All Catalan matchings are therefore legal vertex registrations. The other possible bijections of the full vertex sets or choices of interleaving are outside this calculation.

[Direct boundary-word checks on all \(5{,}914\) registrations through seven added triangles](verify_catalan_triangle_cactus_registrations.py)
