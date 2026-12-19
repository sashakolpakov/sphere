# Two partial folds and the signed circuits of a packet pairing

Use the [two independent prefixes in the four-system flag transfer](an-odd-number-of-lists-and-one-noncrossing-permutation.md#two-independent-prefixes-and-arbitrary-repetition-counts). Let $C=(0,1,\ldots,l-1)$ and fix a permutation $f$ on these bank indices. Designate one cut site $d$ on each $f$-cycle. Require $i\mapsto fi$ to be increasing in the linear order after deleting the cut sites from its domain. Thus the remaining arrows of the cycles form chains whose predecessor and successor lists have the same relative order. The chains need not be consecutive intervals.

Pair distinct chains of the same length, optionally also allowing any even-length chain to pair with itself. For cut sites $d,d'$ of paired chains put
$$
                      h(f^j d)=f^{1-j}d'.
$$
This gives a fixed-point-free involution $h$ with $hfh=f^{-1}$. One free generator remains per distinct pair of chains. Write $v_i$ for that generator on one chain, and its inverse on its partner, and put $v_i=1$ on a self-paired chain.

Here is the entire remaining nonabelian test on these generators. On the numerical indices form the two matchings
$$
                         h,\qquad u=C h C^{-1}.
$$
A directed $h$-edge out of $i$ reads $v_i$ and a directed $u$-edge out of $i$ reads $v_{C^{-1}i}$. Both reverse directions read inverse words, including on a double edge with two colours. Set equal to one the ordered word of each alternating circuit **except the circuit containing 0**. The resulting group is exactly the filled stabilizer in this transfer.

The number of distinct pairings with trivial group gives a lower bound for unmarked spheres on $16l$ tetrahedra after division by $96(4l)\binom{4l}{2l}$, by the linked transfer. The number of choices of the two sorting operations is independent of the unknown equal-length pairing. With no self-pairs the group maps onto $C_2$ (for a nonempty list of generators), since all the remaining circuits have even length. The test still asks whether the entire group can be finite of small order.

## The two sorted lists

Take two banks $I_i,J_i$ with the full numerical order $s$ on the $2l$ sites listing $I_0,\ldots,I_{l-1},J_{l-1},\ldots,J_0$. Set $\pi(I_i)=J_{h i}$ and $\pi(J_i)=I_{h i}$. The base $W(\pi)$ words put $v_i$ on $I_i$ and $v_{hi}^{-1}$ on $J_i$. At this stage the $v_i$ are independent letters. Use one repeat at every $I_i$ and none at $J_i$, for a total of $4l$ sites. The extra slots are $a_i$ in the $I$ blocks and $b_i$ in the $J$ blocks. Their moving permutation exchanges $a_i,b_{h i}$; their outgoing labels are inverse.

The first prefix folds $a_i$ to $b_i$ for every $i$. The second pairs $a_i$ to $b_{fi}$ except at the designated cut sites, leaving the unused slots fixed. Both matchings are noncrossing by the reversed order on the second bank and the monotonicity hypothesis. The $E$ sites are fixed by each prefix and repeat the $W(s\pi)$ rows.

For the first fold the extra cycles give exactly $W(h;v)$ and their inverses, so $v_{hi}=v_i^{-1}$ and the letters at $J_i,I_i$ now agree. For the second complete fold the action on the $a$ slots would be $D=f^{-1}h$, also an involution. Removing a fold edge breaks the alternating circuit through that $a$ site into paths. Along any resulting path the product returns through the same moving edges in reverse, so the new word cancels. All uncut alternating circuits still read their original word and its inverse. Thus this fold gives $W(D;v)$ except on the $D$-cycles meeting the cut set.

On two paired chains the matchings $h,D$ form one alternating circuit since $hD=f$, and $h$ exchanges the chains. The two cuts are mates under $D$ and omit just one of its pair relations. The remaining relations along the resulting path determine all signs from one generator. For a self-pair, $h$ has no fixed points because the chain length is even. The two fixed points of $D$ are the designated site and its opposite on the chain. The surviving singleton kills the generator, and the path of pair relations then kills the whole chain. These are exactly the stated substitutions.

## Omitting the circuit at the numerical cut

First replace $s$ by the disjoint cycles acting by $C$ on $I$ and $C^{-1}$ on $J$. A step out of $I_i$ in the product with $\pi$ enters $J_{C^{-1}hi}$ and the following step reaches $I_{C h C^{-1} h i}$. Identify an $I_i$ state with the start of the $h$ edge at $i$, and a $J_j$ state with the start of the $u$ edge at $Cj$. The product follows the alternating circuits exactly. Its two directed walks per circuit give inverse words by the substitutions just proved.

To restore the one numerical cycle, swap the two destinations $I_0$ and $J_{C^{-1}0}$. These start opposite walks around the same circuit at the same index 0. They belong to distinct cycles since the matchings have no fixed points. The swap concatenates their based words to the identity. All other circuits remain unchanged. This proves the exact presentation.

[Ordered checks of both folds and the based splice](verify_partial_packet_folds.py)
