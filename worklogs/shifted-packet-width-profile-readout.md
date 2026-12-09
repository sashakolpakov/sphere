# Historical packet widths retain almost all shifted-pivot entropy

This is a second combinatorial readout for the [shifted-prefix family](shifted-prefix-pivot-banks.md). It does not supply a sphere representation of the readout. Its input is the entire history of cyclic packet-width lists, not just the terminal widths.

At a temporal node let its even number of cyclic packets be m. Their widths are r_0,...,r_(m-1), and the selected one-based pivot positions are k_i. Child zero pairs even i with i+1; child one pairs odd i with i+1, with indices modulo m. Write l_i for the width of the child packet formed across that particular adjacent pair. Its suffix-prefix rule says

    l_i = (r_i-k_i) + (k_(i+1)-1).

Consequently

    k_(i+1)-k_i = l_i-r_i+1.

The two child lists together give all these consecutive differences. Given the parent list, they determine the whole pivot vector up to one common additive constant. The sum of the differences is zero for an actual transition. In the near-middle family, k_i=floor((r_i+1)/2)+xi_i with -s<=xi_i<=s. At most 2s+1 common shifts meet these constraints. This also covers m=2, where the two difference equations are redundant.

Put B=2^h and s=floor(h^(1/3)). There are Bh pivot decisions and B-1 internal temporal nodes. The concentration argument in the family note supplies at least (1-o(1))(2s+1)^(Bh) valid arrays. A complete profile comprises the known initial width list and every cyclic width list at every descendant node through depth h. Recursively applying the preceding fibre bound gives at most (2s+1)^(B-1) valid arrays over any one named profile. Hence the number of complete named profiles is at least

    (1-o(1))(2s+1)^(Bh-B+1),

whose logarithm is Omega(Bh log h).

## Forgetting origins and the binary frame

It is enough to retain the temporal tree, with its two children distinguishable, and the cyclic order of the widths at each of its nodes. A node at depth d has B/2^d entries. Supplying an arbitrary origin and orientation for each list costs at most

    product_(d=0)^h (2B/2^d)^(2^d).

Its base-two logarithm is 4B-h-3. Even allowing an independent exchange of the two children at every internal node adds only B-1 bits. Thus forgetting all these frames loses exp(O(B)), leaving the same Omega(Bh log h) logarithmic count. No persistent names for the B original bases are used in this argument.

The profile has B(h+1) width entries. Their individual numerical values are not free marks on a triangulation. A geometric decoder must obtain each width from actual retained incidences or another structure whose total cost is controlled. Writing each width in binary independently costs Theta(Bh log h) in the present range and would absorb the proposed gain.

Nor can the complete profile be replaced by its terminal level: that level has only B numbers of size O(h), hence at most exp(O(B log h)) possibilities. A closed-register reset which keeps only the final widths, unlabelled pivot records and a binary tree has therefore not implemented this readout. The unresolved requirement is retaining the intermediate cyclic width profiles at subentropy geometric cost. The lemma makes this requirement precise without asserting that the newly enclosed doubled charts meet it.
