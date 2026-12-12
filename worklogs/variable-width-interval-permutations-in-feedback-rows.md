# Sharing a coarse permutation across rows with different interval widths

Let each of U rows permute B ordered sites, and put n=UB. In a row permutation σ put a cut after i exactly when σ(i+1) differs from σ(i)+1. The resulting R intervals, numbered in source order, go forward on consecutive target intervals. Write ρ for the list of their source numbers in target order. The cuts, their positive widths and ρ are uniquely determined by σ.

## Exact inventory

The distinct permutations with exactly R such intervals number

    A(B,R) = binom(B−1,R−1) D_R,
    D_R = Σ_(j=0)^(R−1) (−1)^j binom(R−1,j) (R−j)!.

Indeed ρ must avoid every consecutive pair (i,i+1) in that order. Otherwise those two source intervals would merge. Conversely any such ρ and any composition of B into R positive widths produce precisely the specified maximal intervals. For a set of j forbidden successions made mandatory, contract their chains, leaving (R−j)! orders. This proves the formula by inclusion–exclusion, including D_1=1. Dividing its j-th unsigned term by R! gives (1−j/R)/j!, so D_R/R! tends to 1/e.

For independent rows with fixed R_u the exact inventory is ∏_u A(B,R_u). A generic port on R_u labels costs O(R_u log(2+R_u)) tetrahedra. Cable its strands by the actual interval widths in their original internal order. The extra cost is O(B), even when the widths vary. All rows together then take

    O(n + Σ_u R_u log(2+R_u)).

The [generic permutation port](../sphere-normal-generation-constructions.md#a-positive-permutation-braid-in-a-pl-ball) builds common ordered end disks by binary stable splits. The [prepared port and variable-width cable](prepared-strands-for-composition-and-cabling.md#relative-normalization-after-composition) retain the old exterior and pay linearly for the sum of the widths.

## Pay for a common interval order once

Suppose v consecutive rows have the same R and ρ. Their cut points are independent. In the v-by-R rectangle of source packets, give cell (u,i) width ℓ_(u,i), the actual width of its interval. Apply the [rectangular transpose](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) on vR coarse sites, cabled by these widths. This changes (row,source interval,offset) to (source interval,row,offset) in O(vR+vB)=O(vB) tetrahedra. Route the R interval names by ρ, cabling name i by its total column width Σ_u ℓ_(u,i). This retains the internal row and offset order of that column. Transpose back from (target interval,row,offset) to (row,target interval,offset), now using at target position t of row u the width ℓ_(u,ρ(t)). The second cable therefore has the correct fine endpoints even if no two rows use the same cuts. The composed fine permutation is exactly σ_u in each row. The two transposes, three linear mating costs and the column cable add O(vB) to a single prepared coarse port cost.

For any prescribed consecutive groups g of sizes U_g>0 and strip counts R_g≤B, each group may independently choose its interval order. The exact stock and a total tetrahedron upper bound are

    ∏_g D_(R_g) binom(B−1,R_g−1)^(U_g),
    O(n + Σ_g R_g log(2+R_g)).

A smaller prepared cost for a chosen coarse order replaces its generic term. For nonconsecutive groups, first stable-sort the U row labels by group, then use the inverse on the far end. Cable the completed row sort by the full width B and prepare its inverse using the reversed port. Thus sorting the rows adds O(n+U log(2+G)) for G groups, independent of B in the logarithmic charge. More precisely an upper bound is O(n+U+Σ_g U_g log(U/U_g)). Give each group a binary prefix of length at most ceil(log₂(U/U_g)), separate rows stably at each branching node, and terminate a packet at its leaf. The grouping order can follow the code since the inverse restores the prescribed external row order. The coarse cost is the total number of visited row positions in the split tree plus O(U). This is the [prefix-weighted stable split construction](../edge-partition-forest-routing.md#the-cost-for-prescribed-class-sizes) on the coarse row bank. One can substitute the actual cost of a cheaper prescribed grouping port.

If the row assignment itself varies and all groups have the same R, exactly G distinct coarse orders give

    (D_R)_G  {U brace G}  binom(B−1,R−1)^U

different arrays, for G≤min(D_R,U). Here the first factor is a falling factorial and the second a Stirling number of the second kind. Partition the U rows into G nonempty unnamed classes, assign different canonical orders to the classes, and then select their cuts. Each array recovers both the partition and its order types. Thus the group names need no external flags even when the coarse grouping was paid for physically.

The [previous repeated-transport estimate](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order) shares literally equal row permutations. Here the *fine permutations may all be different*. It is their uniquely recovered order on maximal consecutive intervals that is shared by the two weighted transposes. The count includes every independent choice of the fine widths. The [feedback readout](reading-local-feedback-permutations-at-one-sphere-edge.md) transfers these stocks to sphere edge records with O(n) additional tetrahedra when U=B^(d−1). For independent rows choosing R around B log*B/log B still prices the coarse port at order R log R, of the same order as the log count per row. For grouped rows, log binom(B−1,R−1)≤B log 2, so variable cut points alone contribute at most O(n) to the log count.

The [finite verifier](verify_variable_width_feedback_rows.py) counts all permutations through B=8, checks both weighted transposes at every fine lane on rows with different cut points, and compares the number of arrays for a variable two-group assignment with the Stirling-number formula.
