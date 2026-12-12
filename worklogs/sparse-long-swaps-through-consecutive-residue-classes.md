# Routing sparse long switches through their residue classes

Let \(j=2^h\). The homogeneous contact construction provides one switch at every circular starting address \(s\) and scale \(i<h\). It exchanges the two consecutive intervals of length \(2^i\) starting at \(s\). There is a fixed order in which to apply all the selected switches, following the single shift \(x\mapsto x-1\). Pinning two switches at each internal node to the identity makes this description recoverable from the numerical matching. [Switches, pins and the inverse](homogeneous-binary-switches-as-dyadic-interval-exchanges.md)

Suppose all \(k\) selected switches exchange intervals of length **at least** \(q=2^a\). Put \(n=j/q\). The actual matched strands, in the original numerical order on both banks, have a prepared ball of size
\[
              O\big(j+(n+k)\log(2+n)\big).
\]
This estimate is independent of the total length of the selected intervals and of how many overlap. For switches at the largest \(d\) scales it becomes \(O(j+(2^d+k)(d+1))\). In particular whenever \(2^d d=O(j)\) and \(k=O(j/d)\), **every** choice at those scales has an \(O(j)\)-tetrahedron longitudinal repair keeping the original sheet graph in a closed sphere on linear-size banks. Individual switches may exchange two quarter-circles of sites. [Longitudinal surgery with the original graph](longitudinal-surgery-with-a-different-return-matching.md)

## How many strands really change between consecutive residues?

First set aside the initial cyclic shift; its ordered port has linear size. Write each numerical address as \(qx+r\), with \(0\le x<n\) and \(0\le r<q\). A switch of length \(qH\) starting at \(qu+v\) preserves \(r\). On the \(n\)-circle of coarse addresses it acts as a swap of two neighbouring intervals of length \(H\), starting at \(u+1\) for \(r<v\) and at \(u\) for \(r\ge v\).

Let \(P_r\) be the final permutation of the coarse addresses at residue \(r\). A switch whose start has residue \(v\) can change its coarse permutation just once in the linear list of residues. The swaps starting at \(u\) and \(u+1\) agree on every coarse input except possibly \(u,u+H,u+2H\), read cyclically. In fact the common swaps cancel, leaving a three-cycle as their quotient if \(2H<n\), and the identity if \(2H=n\). The number of disagreements between permutations is unchanged by a common composition on either side. Changing one factor at a time therefore gives
\[
            \sum_{r=1}^{q-1}\#\{x:P_r(x)\ne P_{r-1}(x)\}\le 3k.
\]
No closure of the residue sequence at its numerical seam is needed.

There is an exact count that permits cancellations within a whole subword. At depth \(a\) the signed expansion has \(q\) descendant subwords. In each of them all high-scale starts have the same residue \(v\) modulo \(q\): all translations inside it are multiples of \(q\). The binary descent rule in the homogeneous construction gives the \(q\) distinct residues at this depth. These subwords stay contiguous in the product, after omitting inactive shallower masks and gathering the fixed translations. Let \(Q_v\) denote the coarse product for this subword using starts \(u\). For \(r<v\) it is instead the conjugate \(T_1 Q_v T_{-1}\), with \(T_1(x)=x+1\) on the coarse circle. When comparing \(r=v-1\) to \(r=v\), all other subwords agree. Thus the number of changed coarse partners is exactly \(b(Q_v)=\#\{x:Q_v(x+1)\ne Q_v(x)+1\}\). With \(R\) defined below, this gives \(R=n+\sum_{v=1}^{q-1}b(Q_v)\). A subword that simplifies to a translation costs no extra run regardless of how many masks were used to produce it.

For each fixed \(x\), cut its residue interval into maximal nonempty consecutive runs on which \(P_r(x)=y\) is constant. The run count \(R\) over all inputs is at most \(n+3k\). The runs targeting each fixed \(y\) also partition its full residue interval, since every \(P_r\) is a permutation. A pair \((x,y)\) can recur many times. Its intervals occur in exactly the same increasing residue order at both ends. These are physical cable packets: every site of an interval travels to the same coarse output in its original within-interval order.

## Two stable sorts of the representatives

Put one representative on each run. At the source list them by \(x\), then by first residue. Stably sort that whole list on the coarse output \(y\). At the target they are already grouped by \(y\), then by first residue. Within each \(y\), stably sort them on their coarse input \(x\). The two resulting lists agree in all three keys: \(y\), then \(x\), then the first residue. In particular there is no remaining permutation to route on the repeated occurrences of a coarse pair.

Both sorts are physical stable binary splits on an alphabet of \(n\) labels. At each bit split only the affected packet and use the standard disjoint disk charts. Each complete sort costs \(O(R(1+\log n))\). Mate the first to the reverse of the second; then cable each representative to its interval length. The widths sum to \(j\) and the source and target end charts are exactly the original numerical lists. A prepared port charges this cabling only once. The initial shift can now be restored. [Binary partitions and ordered ports](rectangular-permutation-products-in-sphere-tangles.md) · [Cabling with additive cost](prepared-strands-for-composition-and-cabling.md)

A distribution-sensitive version uses \(r_{xy}\) for the number of runs from \(x\) to \(y\), with row and column sums \(r_x,c_y\). One can first sort within each \(x\) by \(y\), and within each \(y\) by \(x\). Use an alphabetic binary prefix code on the nonempty keys at each station, in their required numerical order. The lengths can be bounded by \(2+\log_2(r_x/r_{xy})\) on the source and the corresponding column ratios on the target. One proof chooses disjoint dyadic intervals in the successive probability intervals of lengths \(r_{xy}/r_x\). The remaining transpose of the occupied \((x,y)\) packets fits in a complete rectangular transpose of \(n^2\) sites, with dummies in the empty cells. Cable its representatives first to the number of runs, and cable the resulting run permutation to the full lengths. This gives the alternative bound
\[
 O\!\left(j+n^2+R+
              \sum_{r_{xy}>0} r_{xy}\log\frac{r_x c_y}{r_{xy}^2}\right).
\]
In particular when \(n^2\le j\) the transpose itself is within the original linear allowance. [Rectangular transposition](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)

## Independent scale choices at the very longest lengths

Restrict the full-depth program to its \(d\) largest scales with their prescribed pins. There are exactly \(2j-2q\) pinned slots there, by summing \(2^{i+1}\) over \(a=h-d\le i<h\). The very last scale has both signs pinned at each node of width two. Let \(f_s\) count the pinned slots among the \(d\) choices at \(s\). Choose either no change or a single unpinned scale, independently at each starting address. The inverse gives exactly \(\prod_s(1+d-f_s)\) distinct numerical matchings. Since \(\log(1+d-f)\ge(1-f/d)\log(1+d)\) on \([0,d]\), their logarithmic count is at least
\[
                   \left(j-\frac{2j-2q}{d}\right)\log(1+d).
\]
Thus even the switches exchanging the longest intervals already carry \((1-o(1))j\log d\) nats as \(d\to\infty\). With fully independent binary choices, the larger stock on those scales has exactly \(2^{jd-2j+2q}\) matchings. After undoing the one shift, every matching in that stock belongs to \((S_n)^q\); its logarithm differs from \(\log[(n!)^q]\) by only \(O(j)\). For the one-choice stock the proven physical bounds include \(O(j(1+d))\) by transposing the two indices, routing each residue separately, and transposing back. The number of nats alone does not put that stock at linear tetrahedron cost.

## One orbit with a fixed return on a small section

The original permutation \(\pi\), including its initial shift, sends each residue to the preceding residue. Every orbit therefore meets the same section \(U=\{qx:0\le x<n\}\). Its first-return permutation is \(\mu=\pi^q|_U\). Fix a numerical \(n\)-cycle \(C\) on \(U\), and postcompose \(\pi\) by the permutation \(B=C\mu^{-1}\) on \(U\), extended by the identity elsewhere. Exactly one step in a return now applies \(B\). The new return on \(U\) is \(C\), so the corrected permutation is a single cycle on all \(j\) stations, visiting the section in its prescribed order.

A prepared port for this correction costs \(O(j+n\log(2+n))\): use one stable split to extract the \(n\) stations of residue zero, route \(B\) there, and restore the list. For any input stock of size \(K\), at least \(K/n!\) inputs share the same \(\mu\). On that subfamily the correcting port is fixed and the corrected permutations are all distinct. To record every input instead, retain the one additional \(n\)-site permutation on a separate port. When \(n\log(2+n)=O(j)\), orbit closure costs only linear extra volume and at most \(O(j)\) nats if that additional record is forgotten. This lets the long-switch counting problem be pursued using one actual cycle with a fixed section, at the same asymptotic cost as routing the original permutations.

The [strand verifier](verify_long_switch_residue_ports.py) compares the coarse products and both stable run orders with the independently constructed numerical contact matching.
