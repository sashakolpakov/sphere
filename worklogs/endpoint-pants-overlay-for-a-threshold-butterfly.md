# Endpoint pants cuffs on a short permutation port

A rich subfamily of the [threshold butterfly](threshold-switches-on-fixed-butterflies.md) has an \(O(n\log r)\)-tetrahedron port but requires \(\Omega(nr)\) intersections between its initial and final *complete balanced wire pants systems* when they are drawn on a common punctured disk. Here \(n=r2^r\) and the logarithm of the subfamily size is \(\Omega(n\log r)\). The obstruction concerns using these two specific systems as opposite-colour curves. Different curve systems or a three-dimensional construction can have different costs.

## One protected lane certifies all the crossings

Take even \(r\ge4\), \(M=2^r\) wires and \(H=r\) lanes, numbered from zero. Write a wire as two bit strings \((A,B)\) of length \(r/2\), high bits first. On the top lane \(t=H-1\) prescribe the map

\[
               (A,B)\longmapsto (A\mathbin{\mathrm{XOR}}\operatorname{reverse}(B),B).
\]

The low-bit stages pass this lane straight through. At each high-bit stage, the gate's partner bit is the bit being changed, so the mirrored low bit is fixed across that pair. Prescribe a crossing if and only if this low bit is one. This realizes the formula, since the low bits were left in place. At each prescribed crossing set the threshold to \(H\). At each prescribed pass-through choose any of \(0,\dots,H-1\) independently. All low-bit gates are free, giving at least \(H^{G/2}\) different terminal permutations for \(G=rM/2\) gates, by the butterfly route inverse.

Fix source and target prefix lengths \(a,b\) from \(r/2\) through \(\lfloor 3r/4\rfloor\). Each source wire belongs to a unique source prefix of length \(a\) and its protected output belongs to a unique target prefix of length \(b\). These two prefixes determine the source wire, since they give both \(A\) and \(A\mathbin{\mathrm{XOR}}\operatorname{reverse}(B)\). Hence there are \(M\) different nonempty pairs of prefix sets, each sharing exactly one protected-lane terminal. Each individual prefix contains at least two protected terminals, and there are protected terminals outside the union. The two prefixes therefore have a common terminal, a terminal exclusive to each, and a common exterior witness, independently of how the other lanes are routed.

Each prefix under consideration is an actual wire cuff of its balanced endpoint pants decomposition. On the punctured disk two disjoint cuff circles enclose nested or disjoint sets of terminal holes. The witnesses exclude both alternatives. In transverse position the two cuffs must intersect at least twice, since a circle separates the disk. Changing representatives or adding twists cannot evade this lower bound. Different prefix lengths give different cuffs; within each pair of lengths every protected wire supplies a different pair. The total number of necessary intersections is at least

\[
                 2M\bigl(\lfloor3r/4\rfloor-r/2+1\bigr)^2
                 =\Omega(Mr^2)=\Omega(nr).
\]

At \(a=b=r/2\) these witnesses occupy *every* cell of the \(2^{r/2}\)-by-\(2^{r/2}\) grid of source and destination wire-prefix bands. The [upper-set packing lemma](upper-set-trees-for-recursive-cap-merges.md#a-packing-test) gives donor Hamming MST weight \(\Omega(M^{3/2})\) throughout this same subfamily. Its numerical value does not meet the sufficient annular cost criterion, even though the original port is short.

The [checker](verify_butterfly_endpoint_cuffs.py) performs the gate transport for six independent threshold assignments at each of \(r=4,6,8,10\). It verifies the protected permutation, the four witnesses for every counted pair, and the fact that all terminal maps are bijections.

## What the three-dimensional edit count permits

Each local pants edit acts on a bounded patch at its own time in the product layer. The script prices the sum of the sizes of those patches. Putting all initial and final cuffs on one page counts intersections between the two entire endpoint systems. The example gives an explicit separation even if only the extreme thresholds \(0,H\) are used on every gate, when the threshold dictionary port costs \(O(n)\). Realizing the iterative script by recording a separate repair for every edit would introduce up to the script length in repairs, which also gives no \(O(n)\) core bound for the rich subfamily. The [annular estimate](annular-sector-compression-for-donor-cut-trees.md) needs the actual monochromatic cores, charged sectors and repetition bounds in a common signed table. A triangulated port and two separately drawn pants decompositions do not supply those data.

There is a second issue with the literal handlebody reading. In the product handlebody \(F\times[0,1]\), where \(F\) is the disk with all terminal holes open, a proper wire cuff on the top page surrounds a nonempty proper set of holes. It gives the nonzero sum of those hole classes in \(H_1(F\times[0,1];\mathbb Z)\cong H_1(F;\mathbb Z)\). It cannot bound a compressing disk in that handlebody. Putting the bottom cuffs on a different page avoids their overlay but does not turn either page's cuffs into that product's meridians. Doubles of suitable proper arcs are possible meridians; they are different curves, with their own crossing and recovery questions.

## A family with the sparse binary-merge budget

The crossing separation can also be inserted into a family with \(O(N)\) total binary-merge runs and \(O(N\log h)\) endpoint port cost, where \(h=\log_2N\). Let \(q\) be a power of two in \([r,2r)\) and set \(N=2Mq\). Use a direct sum of two equal halves. The first is the [sparse binary-merge family](hierarchical-permutation-ports.md) on \(Mq\) sites. In the second, permute the \(M\) coarse groups by the displayed wire permutation, keeping the \(q\) consecutive sites of every group intact. Use canonical balanced source and target binary trees on the second half. Any required final parenthesization of the same fringe order can be converted to this balanced tree by going through the right comb in \(O(N)\) rotations.

At a coarse node of \(s\) sites in the second half, each run consists of whole \(q\)-site groups, so its run count is at most \(s/q\). The port estimate for exposing \(k\) runs is \(O(k[1+\log(s/k)])\), an increasing function for \(1\le k\le s\), hence at most \(O((s/q)(1+\log q))\) there. Summing over the \(r\) coarse heights costs \(O(N\log r)\) and uses \(O(N)\) runs. Inside the intact groups the merge is plain concatenation, with linear total cost. The first half still contributes \(\exp(\Omega(N\log h))\) distinct orders. The canonical cuffs of the second half alone require \(\Omega(Mr^2)=\Omega(Nh)\) intersections. This variant satisfies the sparse total-run and port-size bounds; only the first half is required to follow the original formula for the run count at every large node.
