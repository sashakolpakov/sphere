# Exact registration maps for the complementary cuts

In the [synchronized packet family](complementary-packet-cuts.md), take one old paired run of width r. Match its ascending left stations L_i to right stations R_(r+1−i) and stamp both by i. A pivot k deletes the two stations of stamp k. The ordered surviving stamps on the first output are the following word, and the second output read backwards gives exactly the same word.

    W_k = (1,2,…,k−1, r,r−1,…,k+1).

Indeed the prefix output takes the two original prefixes, while the other takes their two suffixes. In formulas, W_k(t)=t for t<k and W_k(t)=r+k−t for t≥k, on 1≤t≤r−1. Either part can be empty.

At the next height, two spatial siblings A,B provide these pairs of output words. Write k_A,k_B for their pivots. With ρ(t)=r−t, the next registration on surviving old stamps is

    u = W_kA(t),       v = W_kB(ρ(t)),        1≤t≤r−1.

This is the map W_kB ◦ ρ ◦ W_kA⁻¹. The second time sibling uses W_kA ◦ ρ and W_kB ◦ ρ in place of W_kA and W_kB, hence has the very same map. The old left coordinate is t or r+k_A−t according as t<k_A or t≥k_A. The old right coordinate is k_B+t or r−t according as t≤r−k_B or t>r−k_B. There are at most three simultaneous intervals in t, and on each the right old coordinate is ± the left plus a constant. Thus a time-sibling pair has at most two internal chart breakpoints specified by this re-pairing. These are local fresh specifications. Storing all the old partial charts repeatedly on descendants could cost more.

## A single cyclic translation with factorial-scale entropy

At every nonfinal height give the two spatial siblings complementary pivots k_A=k and k_B=r+1−k for each corresponding chronological gate. The two break thresholds in t then coincide. For t<k, (u,v)=(t,r+1−k+t). For t≥k, (u,v)=(r+k−t,r−t). In particular

    v = u−k mod (r+1).

Complete the old stamp circle to the cyclic interval group of order r+1 by adjoining 0. The translation sends the two omitted points k,0 to 0,k_B respectively. The same translation works on both chronological siblings and has no internal order break on the circle. This conclusion is stronger than equality of the two sorted child gap counts. Equal spatial pivots instead give the conjugate W_k ◦ ρ ◦ W_k⁻¹, an involution which generally moves old station names.

There are B/4 independent pivot choices with r options at every nonfinal height; the final pivot necessarily has r=1. The [data-only decoder](complementary-packet-cuts.md) still reads every one. Thus for h≥2 the number of words is exactly (h!)^(B/4), their size is 5Bh, and their ordinary traffic remains linear. The chart at each paired box has a translation parameter, not two independent time-sibling translations.

For this restricted family too, each paired decision has exact potential drop 2 log((r+1)/r). Summing over *both* constrained siblings preserves the [same total B log(h+1)](complementary-cut-potential.md). The rotation calculation concerns the marked subsequences of eligible middle gaps. Between them the actual output words contain protected data positions, earlier cut sides and caps; their occurrence maps are not supplied by the cyclic registration. The width of the slot circle changes between heights. In particular the translations in this lemma do not form a sequence of rotations in one fixed cyclic group on the entire rim. Installing a relative cone or register must also transport those intervening cells and their exterior mates. A single old backing cone can be transported at a cost measured by the fresh rim, but adjoining backed donors requires actual compatible backside sectors. [Physical seven-cycle and single-donor replacement](transporting-a-single-mirror-cone.md)
