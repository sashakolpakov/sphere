# Reading the inverse block permutation between the two chronological disks

Take the [interval-root chart and chronological curve](a-chronological-cap-for-imprimitive-interval-roots.md). Let \(k\ge3\) be the number of blocks, \(L\ge2\) their width, \(n=kL\) and \(\sigma\) their cyclic successor in the specified full-clock order. Number the phase sites from zero. Write \(p_{b,t}=h^t t_b\), with \(t_0=1\), and use \(h^L=1\) for the following voltage calculation.

The two sides of the chronological cap have a disjoint family of **five-band paths**. For every \(b\notin \{0,\sigma(0)\}\), the path starts at numerical block \(b\) on the front and ends at numerical block \(y=\sigma^{-1}b\) on the back. In a common choice of gauges its label is
\[
                   t_b^{-1} h^{-\epsilon_y}t_y,
\]
where \(\epsilon_y=1\) only when \(y\) is last in the chosen listing of the blocks. In particular at least \(k-3\) of the paths read precisely the difference across an edge of the inverse permutation. The specified listing determines at which edge the full-clock phase advances.

## The turns

Use the cap of the old numerical contour of length \(4n+8\). Its signed product is empty. One can attach a redundant 2-handle along the contour and use one side with a fan of spokes. Its size is linear in \(n\). Each fan spoke is labelled by its running contour prefix.

For \(1\le y<k\), the chronological turn of the seam starting at the first phase of \(y\) is \(s=7(k-1-y)\). There is a two-spoke route from the numerical fan to turn \(s\) on the front. For the back use the first moving site following \((y,0)\) along the full clock. This is \(x=bL+\epsilon_y\) with \(b=\sigma(y)\). The path goes out from the numerical fan, across the old negative lower letter of address \(6x+4\), then into turn \(s\) of the back cap. Use the construction for \(b>0\) to avoid the end of the original numerical interval.

The two-spoke path has constant voltage up to its base gauge. At the dummy letter of successive numerical seams, the change of chronological prefix is a conjugate of \(h^L\); the dummy letter itself is fixed. The negative moving letter of the three-band path reads \(p_x^{-1}p_{y,0}\). Its outside spokes have the same endpoint gauges as on the two-spoke path. This gives the displayed word, including the inverse gate for the single phase advance.

To see the turns on the numerical fan, read its long interval in the direction of decreasing site addresses. At a block with first site \(u=bL\), the spoke reaching the negative lower moving letter at phase zero precedes the front seam spoke by one position. Advancing the moving site one phase moves that spoke two more positions backward, one for each step in the repeated two-dart part of the numerical contour. Equivalently, if the signed path leaves at position \(i\), the zero path for the same \(b\) leaves at \(i+1+2\epsilon_y\). Consecutive block starts on this interval are \(2L\) positions apart. These intervals of one or three positions are disjoint for \(L\ge2\). Take the reverse of the zero path for \(b\) and then the signed path to \(y\). The moving letters belong to different sites, their front and back cap spokes are distinct and their internal disk turns close in the indicated numerical intervals.

The gate-power pin uses turns 1 and 7 on the back of the chronological cap. It cuts off one short interval. The checker cuts along it and tests which original five-band paths still lift to the larger back sector. In 63 tables at least \(k-4\) survive there. This last count is a finite check. These are open paths. Forming closed curves that eliminate their independent height differences requires a further registration between the two ends. [Five-band paths, both cap locations, all turns and the signed gate correction](verify_chronological_inverse_block_transfers.py)
