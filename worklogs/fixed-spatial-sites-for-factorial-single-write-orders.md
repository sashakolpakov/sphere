# Factorial-scale information with all spatial sites prescribed

There are \(\exp(\Theta(n\log n))\) different donor permutations on a sequence of increasing sizes \(n\) with all of the following features simultaneously. Each original site receives at most one write. The set of sites assigned to each scale is fixed in advance and evenly spaced, and each window receives only one new pair per epoch. The duration and rank band of every window are fixed. Only the order of the scheduled writes at its prescribed sites varies. This refines the [one-write window construction](one-write-windows-with-delayed-coarsening.md) for the lower-bound search.

Start with \(L=2^d\) original sites. Take \(K\) to be the least power of two at least \(2d\) and \(j_0=\log_2 K\), for sufficiently large \(d\). Identify sites by their indices \(0,\ldots,L-1\) in chronological order. The windows of scale \(j\) are the aligned intervals of \(2^j\) sites. When building a window put its two already constructed children in chronological order as a skew sum, so the first child's ranks are all above the second child's ranks. Scales below \(j_0\) have no writes. Assign each active scale \(j_0\le j\le d\) the residue \(j-j_0\bmod K\). In each scale-\(j\) window there are exactly \(r_j=2^j/K\) sites of that residue. Choose any permutation of these sites. In this order, at each epoch insert a pair of consecutive new largest ranks, in increasing order, immediately after the indicated original site in chronology. The chosen residues are distinct across all scales, and no later epoch inserts into this pair.

Within a final window the two largest ranks identify the last write. Delete them and read the site immediately before their chronological position. Repeat for all \(r_j\) epochs, then split the two children at their known sizes. Recording sites in the original base coordinate amounts to counting base letters after the children have been decoded. This inverse recursively identifies every original position. In fact the full first-order list of sites, written pairs, and the scale of each pair is identical for all these inputs; the choices change only rank order. There is no need to guess an assignment of sites to scales.

There are \(L/K\) writes at each active scale. Thus the total size and number \(A_d\) of ordinary permutations are exactly
\[
 n=L+2(d-j_0+1)L/K,\qquad
 A_d=\prod_{j=j_0}^{d}(r_j!)^{L/2^j}.
\]
In particular \(L\le n\le 2L\). For \(j\) in the upper half of the levels, \(\log r_j=\Theta(d)\). There are \(\Theta(d)\) such levels. At each of them, \((L/2^j)\log(r_j!)=\Theta((L/K)d)=\Theta(L)\), by the elementary factorial bounds. This proves \(\log A_d=\Theta(Ld)=\Theta(n\log n)\). One can freeze every ordering below level \(\lceil d/2\rceil\), or use only levels in any fixed interval \([\alpha d,\beta d]\) with \(0<\alpha<\beta\le1\), and keep this order of log cardinality.

The density can be tuned to a prescribed information rate. Given \(1\le \rho_d\le d\), take \(K\) to be the least power of two at least \(2d^2/\rho_d\). Then \(j_0=O(\log d)\), and the same proof gives
\[
       m=\Theta(n\rho_d/d),\qquad \log A_d=\Theta(n\rho_d),
\]
where \(m\) is the number of writes. Indeed the upper half of the scales contributes \(\Theta(d)\) bits per write, and there are \(\Theta(dL/K)\) writes there. In particular taking \(\rho_d=\log^*L\) gives an iterated-log input gain with only \(\Theta(n\log^*n/\log n)\) active base sites, all prescribed. Every other site is available as part of the fixed background.

All writes at one scale add a single pair of upper-set coordinates in each active window at each epoch. The earlier upper-set transfer and annular constructions apply to the resulting ordinary permutations. For any \(\rho_d\to\infty\), a subfamily of log cardinality \(\Omega(n\rho_d)\) with tree weight \(M=o(n\rho_d^2)\), or with total two-half perimeter and selected crossings \(o(n\rho_d)\), would give the required superexponential sphere count. Neither cost estimate follows merely from fixing the sites. [Tree cost](annular-sector-compression-for-donor-cut-trees.md) · [Separate meridian systems](separate-meridian-systems-in-midpoint-pieces.md) · [Fixed-site verifier](verify_fixed_spatial_donor_orders.py)
