# The genus required to transport all old rail sectors

At an ordinary open temporal node take 2k alternating coarse arms in spatial order. Select one old regular interior sector of the actual AC link in each arm. The two output links retain the even and odd sectors respectively, each in its old subsequence order. These are the physical orders given by the [open four-arc calculation](clean-leaf-clock-from-a-terminal-suffix.md). Discard middle archive and exterior sectors.

Suppose a surface with the input and two output boundary circles carries disjoint arcs connecting every selected input sector to its actual output sector. Cap the three circles by disks, keeping the endpoints in cyclic order. The disks and arc bands give a connected ribbon graph with three vertices and 2k edges. Its genus lower-bounds the genus of the surface. Additional contours or unused ports do not affect this bound.

Orient the input order by increasing j in Z/(2k). Its successor is j+1. Each output successor is j+2 or j−2 on its parity class, allowing separately reflected output circles. A face walk alternates input and output. Two successive dart steps on input darts compose the output successor with j↦j+1, and the number of orbits equals the face count.

* With −2 at both outputs, each orbit step is −1. There is one face and Euler gives genus k−1.
* With +2 at both outputs, each step is +3 and there are gcd(3,2k) faces.
* With opposite signs, two steps advance by +2. The permutation exchanges parities and its square is transitive on each parity. There is one face.

Thus every such surface has genus at least k−2 even with independent reflections, and at least k−1 when 3 does not divide 2k. More generally project the input to the binary word of the selected sectors' output labels. Orient the output disks oppositely to the input (both subsequences reversed). Consecutive sectors of one type in one cyclic run bound a face bigon, so deleting one of them preserves genus. The exact genus for this orientation is u−1 for 2u alternating cyclic runs when both labels occur, and zero for a single label.

This rules out constant genus per ordinary node for full transport relative to arbitrary carried marks. It gives no lower bound for a matching on just the two OUTPUT Q parts of each source. For example, initially take adjacent pairs and send the first of each pair to child zero and the second to child one. Both output lists have the same pair order and admit a planar annular matching, although carrying their individual original sectors through this split has high genus. The [private birth joins](private-rail-joins-and-the-binding-arch.md) concern the other, local part of the proposed inverse.

Root independently checked all three face permutations, Euler's formula
with three vertices and 2k edges, and contraction of repeated labels
within a cyclic run. The obstruction is precisely for simultaneous
transport of all those specified old sectors. It does not give an
obstruction to pairing just the selected output records.
