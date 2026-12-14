# Independent earlier pointers in the gaps of a balanced insertion tree

Put $p=2^{h+1}-1$ packet slots in increasing spatial order. Fix the perfect binary search tree on these slots, with the median at the root and the same rule in each half. Choose any firing order that puts every vertex before its descendants. For an earlier slot $u$ let $s(u)$ be the closest strictly larger slot fired before $u$, using a permanent right endpoint if necessary. A later slot $v$ is an eligible right-hand pointer to $u$ when $u<v<s(u)$. This tests spatial position at the time $u$ was fired. It imposes no requirement that the open interval stay empty until $v$ is fired.

For a fixed later $v$, its eligible $u$ are exactly the ancestors where the path to $v$ takes the right child. Indeed the nearest smaller and larger previously present keys bound the vacant interval that receives $u$. The search comparisons made above that interval are precisely those of its ancestor path. All later insertions in its right half belong to the right subtree at $u$, and all members of that subtree were absent at its birth. Thus eligibility depends only on the spatial tree. The actual time index of the eligible $u$ can vary over many firing orders.

### The count

The firing orders number $p!/\prod_u n_u$, where $n_u$ is the size of the subtree rooted at $u$. This follows by interleaving the two child orders after the root at every vertex. At depth $d$ there are $2^d$ factors bounded by $2^{h-d+1}$. Their combined logarithm is $O(p)$ after summing over the depths. Fixing this tree therefore retains at least $p!\exp(-O(p))$ orders.

Take any $k$ distinct reference depths smaller than $\lfloor h/2\rfloor$. At every vertex $v$ below all reference depths, allow an independent pointer to any eligible ancestor at a reference depth. One may additionally forbid the first two firing times as pointer destinations and the time immediately preceding $v$. These restrictions delete at most three eligible destinations per vertex. When none remains, use a deterministic fallback or leave the pointer unspecified there. In the earlier-time construction, a fixed allowed numerical pointer serves as fallback. [Earlier-time pointer chart](independent-earlier-time-pointers-on-an-ordered-packet-bank.md)

At each depth $d\ge\lfloor h/2\rfloor$, the $2^d$ left/right paths realize every length-$k$ pattern equally often on the designated levels. The number $r$ of eligible ancestors before exclusions consequently has the binomial distribution with parameters $k,1/2$ on that level, for **every** allowed firing order. Even with exclusions, the mean of $\log\max(1,r-3)$ on the level is at least $\log(k+1)-O(1)$ with an absolute constant. For large $k$, Chebyshev's inequality gives $\Pr(r<k/4)\le4/k$; on the other paths use $r-3\ge k/8$. Bounded $k$ is covered by enlarging the constant. At most $2^{\lfloor h/2\rfloor}$ shallow vertices have been discarded. Their omitted $\log(k+1)$ terms total $O(p)$. Thus even a reading that gives only the chosen depth at each fixed spatial slot distinguishes at least

$$
                         (k+1)^p\exp(-O(p))
$$

depth vectors at each fixed firing order. When firing order is also read, the stock has size at least $p!(k+1)^p\exp(-O(p))$. Taking $k=\lfloor h/2\rfloor$ gives $p\log\log p-O(p)$ additional log choices. The same proof permits any arbitrarily slowly diverging $k\le\lfloor h/2\rfloor$. A slot need not support every depth to obtain the bound.

### What geometry would suffice

There are two distinct uses of the count.

* If a construction preserves the order and depth vector up to the marked handlebody stage, costs $O(p)$ through its final sphere cap, and leaves at most $p$ disk pairings to guess, the double factorial costs $\log(p!)+O(p)$. This leaves $p\log(k+1)-O(p)$ in the logarithm of the sphere count. An additional decoding ambiguity with logarithm at most $\eta p\log(k+1)+O(p)$ for a fixed $\eta<1$ is affordable. [Scar-pair transfer](partial-complementary-disk-fillings-and-the-scar-count.md)
* If the capped ball already gives the depth at each named spatial slot, one can use just one admissible firing order. Each unmarked sphere with $O(p)$ tetrahedra admits only $\exp(O(p))$ readings from a fixed finite flag palette. In that case neither the actual ancestor time nor the remaining disk pairings are needed in the counting inverse. A certificate for the original handlebody before cutting does not establish this second readout.

The eligibility condition is useful in a temporal vertex whose link is divided by meridians in spatial order. If all previously fired slots give such meridians and slot $u$ gives a new one immediately to the left of its own receipt, the open chamber on its right ends at the nearest previously fired larger slot. Every eligible future pointer port there can be joined to the receipt in that chamber by an embedded tree when the connecting region is free of other marked barriers. Applying this observation requires verifying the actual ports, the other marked arcs, and the persistence of the readout under cutting. The counting theorem alone supplies none of those geometric identifications.
