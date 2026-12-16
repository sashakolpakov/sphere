# Four pivot sites reduce a factorial sphere family to one permutation-prefix problem

Let $g\ge5$ be odd, and split $0,\ldots,g-1$ into four residue classes modulo four. Order the four bins cyclically $0,1,2,3$, put label zero first, and choose the order within each bin. All these orders have registered sphere realizations in which the main comparison rows each contain **four genuine residual seam sites**. If only bin two varies, write its order as a permutation $\pi$ of its $k$ labels. After a linear number of other columns, the only remaining words are the following single-bin queries, each needed at most four times:
\[
             U_h=(w_j:\ j>h,\ j\text{ precedes }h\text{ in }\pi),
             \qquad\text{read in }\pi\text{ order}.
\]
Here $w_j$ denotes the clock letter paired to label $j$ in the registered triple. The construction yields $k!$ recoverable orders for $k=g/4+O(1)$. A uniform physical cost $o(k\log k)$ for the full compilation of these queries, including their fixed ports and occurrence rotations, would give superexponential sphere growth. The order within a query is part of the physical word.

## A different return for the same registered endpoint

Use the [two initial circles, packet pairs, unary clock pins, excursion and terminal triples](registering-packet-orders-and-pricing-the-inactive-clock.md). In particular $P^{-1}Q$ has two cycle supports and length $3g-2$. Keep the same first path. On the second path aim first for the full circle $Q'$ of triples in the new order $\beta$, using the same disjoint clock swaps to activate indices. Again the instantaneous first return on the $p$ indices is $BA$, where $A$ is the remaining cyclic register order and $B$ is the cyclic $\beta$ order of active indices. Activate 0 and 1. Keep the daughter giving $x_0=x_1$ in the packet/clock quotient. Activate 2. At this point the common active part consists of $0,1,2$.

For each $i=3,\ldots,g-1$ activate $i$, choose a daughter as below, then remove $i-3$ from $A$. The four overlap indices $J=(i-3,i-2,i-1,i)$ occur in that cyclic order in both $A$ and $B$: they occupy distinct successive residue bins. The first return of $BA$ to $J$ moves ahead two places. Take the daughter containing the two **even** labels in $J$. For each such outgoing pivot $j$, let $h$ be its successor in $J$ and $k'$ the successor of $h$. After reduction by the first-arm pairs and unary pins, its sector reads $x_j x_h^{-1}$, and the two sectors give a quadrilateral relation. All four indices are distinct. The choice of fixed even parity keeps the read direction in every bin constant across the transfers.

After the main transfers remove $g-3$ from $A$, giving two overlap sites. Take the binary daughter $x_{g-2}=x_{g-1}$, then remove $g-2$ to finish. There were $g$ activations and $g-1$ removals in all. The last $g-1$ clock transpositions from $Q'$ to $Q$ give the same shortest length $3g-2$ as the other leg. The closed switch budget, transitivity, and the inverse from the two initial circles and the registered triples follow as before.

To check the full group, write $a=x_0=x_1$ and $b=x_2$. Each main relation involves the newest variable exactly once. If the oldest index is $s=i-3$, the two possible cyclic comparison words are
\[
    x_s x_{s+1}^{-1}x_{s+2}x_i^{-1},
    \qquad x_{s+1}x_{s+2}^{-1}x_i x_s^{-1}.
\]
Both force the same continuation of the repeating sequence $a,a,b,b$. For even $s$, the first two entries are equal. For odd $s$, the middle two entries are equal. Cancelling that pair proves the induction without commuting letters. Since $g$ is odd, the final binary daughter equates $a$ and $b$. The root excursion kills their common value. This proves triviality. The two-residual-site comparison from the one-pivot construction has been replaced by an actual four-site comparison at each interior transfer.

## Pricing the extra sites

In a main sector starting at $p_j$, the next overlap label is $h$. When $j=i$, following $A$ to $h=i-3$ first passes through all future register indices in natural order, giving the fixed suffix
\[
                           r_{i+1}p_{i+1}\cdots r_{g-1}p_{g-1}.
\]
When $j<i$ there is no such suffix. Then the word continues with $r_h w_h$ and follows the clockwise clock gap from $h$ to $k'$. Retired indices $\ell<i-3$ contribute entire copies of the registered triples; future indices $\ell>i$ contribute just $w_\ell$. Erase all whole retired copies from $Q$ in reverse transfer order. Their later-indexed uses are complete until a transfer involving the corresponding pivot, exactly as in the registered-clock proof. The bootstrap adds at most $g+3$ sites and the last binary row has constant size after erasure.

All the static register suffixes have **linear total physical cost**, including their reference sites. Descend from $g-1$ to 1. For $m$ replace $r_m p_m$ followed by the representative of the suffix starting at $m+1$, if nonempty, by a new representative. Select exactly the wrapping daughters with $i<m$. In reverse transfer order the selected uses of $r_m,p_m$ are consecutive and aligned: when $i<m$ these sites occur in a daughter only within the wrap. Previous partial pivot uses come before this portion of the rotations. At the older suffix representative the chosen set is an end interval of its chronological copies, because the single threshold $i<m$ is nested inside $i<m+1$. Thus the aligned-word macro applies at every nonempty step. Each defining word has at most three letters before its auxiliary last letter. There are at most $g$ steps and one final reference per wrap. [Physical macro](retaining-aligned-range-products-in-the-permutation-dispatch.md#replacing-an-aligned-block-by-a-variable)

Every gap from $h$ to $k'$ starts in an odd bin and ends in the next even bin. In that gap the remaining future symbols are the suffix after $h$ in its odd bin followed by the prefix before $k'$ in its even bin, in both cases filtered to labels larger than $i$. Each bin's current pivot differs from $i$ by at most three, so another label of that bin is larger than $i$ exactly when it is larger than its current pivot. Consequently each odd bin reads its filtered suffix, and each even bin its filtered prefix. These are literal ordered subwords in the final occurrence array.

To keep only bin two variable, put the odd bins in decreasing numerical order and bin zero in increasing numerical order. Their filtered words are empty. The two bootstrap gaps may be paid literally at $O(g)$. Therefore the surviving cost above $O(g)$ is at most $4\sum_h |U_h|$. The sum is the inversion count of the variable-bin permutation when smaller labels are taken as earlier in the natural order. The native array with its actual rotations and fixed four seam sites is the object whose improved compilation is required.

The [four-pivot checker](verify_four_pivot_packet_clock.py) independently follows the permutation cycles, checks the signs and noncommuting recurrence, constructs the suffix macros on true occurrence rotations, verifies the dominance subwords and recovers the entire order from the final mask. It exhausts all 165 binned orders with root zero at $g=5,7,9,11$ and checks the single-variable-bin construction at $g=17,33,65$.
