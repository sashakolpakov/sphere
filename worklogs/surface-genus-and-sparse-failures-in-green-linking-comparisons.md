# Genus and sparse exceptions in the green linking comparisons

Let the two ordered red and green registers and their four linking blocks be recoverable from one marked sphere. At a true assignment of spatial ranks \(j=\pi(i),\ell=\pi(k)\), the antisymmetrized primitive prefix equality over \(\mathbf F_3\) is
\[
 \operatorname{sgn}(j-\ell)=a_{ik}+f_{i\ell}-f_{kj}+H_{j\ell},\qquad
 H=D-D^{\mathsf T}.
\]
Here \(D\) is the green–green block. The sign is taken in rank order and then reduced modulo three. The two different signs must be distinguishable. The [symmetric-block counting argument](a-symmetric-green-linking-block-bounds-the-unknown-pairings.md) uses only sign comparisons, subtraction, and the distinction between zero and two, so its proof works in this field. In particular, for any fixed \(c<1/32\) and all sufficiently large \(s\), it bounds the number of permutations compatible with one reading on \(s\) ranks by \(s!\exp(-cs\log s)\) whenever \(H_{j\ell}=b_j-b_\ell\) there. The other blocks can be arbitrary.

### A quotient of a symplectic vector space

Suppose \(H\) has rank \(2d\) over \(\mathbf F_3\). Regard it as the alternating pairing on the coordinate vectors \(v_j\) in the quotient of \(\mathbf F_3^m\) by its radical. This quotient has dimension \(2d\). Choose a Lagrangian subspace \(L\), for instance the span of the first member from each pair in a symplectic basis. There are \(K=3^d\) cosets of \(L\).

In a coset with representative \(v\), write \(v_j=v+x_j\). For ranks in this coset,
\[
   H_{j\ell}=\langle x_j,v\rangle-\langle x_\ell,v\rangle .
\]
Thus the difference-of-potentials version of the comparison bound applies on each coset in its inherited spatial order. The cosets can be chosen from the observed matrix alone. If the nonempty cosets have sizes \(s_u\), guessing the red subsets assigned to them takes exactly \(m!/\prod_u s_u!\) choices, as a multinomial count. Multiply by the within-subset bounds. Small subsets below the threshold for \(c\) lose at most \(O_c(m)\) in the log saving. Convexity gives \(\sum_u s_u\log s_u\ge m\log(m/K)\). The number of compatible permutations is therefore at most
\[
    m!\exp\big(-c m\log(m/3^d)+O_c(m)\big).
\]
A known difference matrix \(b_j-b_\ell\) can first be subtracted from \(H\), by moving it to the mixed terms. If \(m/3^d\to\infty\), this saves a superlinear amount from the log of the factorial stock. In particular the genus threshold below allows \(d\) to grow almost as fast as \(\log_3 m\).

Two geometric sufficient conditions are worth distinguishing.

* If the green block is the Seifert pairing on a single list of closed curves on a connected oriented surface of genus \(g\) in the sphere, its alternating part is the intersection form on that list, of rank at most \(2g\). To see the identity, sweep one representative from the negative to the positive side of the surface. Crossings with the second curve give its oriented intersection number. The negative push-off linking equals the transposed positive push-off linking by simultaneous displacement and symmetry. The surface may have many boundary components since their classes are in the radical of its intersection form. [Seifert form and intersection form](https://www.math.ubc.ca/~rolfsen/papers/homotopy/homotopy.pdf#page=3)
* The two green lists can consist of entirely different cycles if a connected closed orientable surface of genus \(g\) separates all green probe cycles from all green measuring cycles. In that case the linking matrix itself has rank at most \(g\). Indeed the two complementary compact three-manifolds in \(S^3\) each have connected boundary and \(H_2=0\) over \(\mathbf F_3\) by Alexander duality. Each has Euler characteristic \(1-g\) by doubling. Thus each has first Betti number \(g\). Linking between cycles in the two interiors factors through their homology in the respective sides, since a bounding chain on either side misses every cycle on the other. Hence \(\operatorname{rank}(D-D^{\mathsf T})\le 2g\). This criterion applies to the complete cycles including the chosen returns.

### A vanishing fraction of exceptional comparisons

There is also a counting criterion requiring no global genus bound. For one reading suppose that each compatible input satisfies the comparison equation with \(H_{j\ell}=b_j-b_\ell\) except on at most \(E_m=o(m^2)\) unordered pairs. The exceptional pairs may depend on the input; the correction used by the decoder must be fixed by the reading. Choose an integer \(q\to\infty\) with \(q=o(m)\) and \(q^2 E_m/m^2\to0\). Uniformly permute the spatial ranks into full groups of size \(q\) and one final shorter group. For any fixed input the expected number of exceptional pairs lying in a common group is at most \(E_m(q-1)/(m-1)\). Each contaminated full group costs at most \(q\) ranks. Counting also the remainder, the expected number of ranks outside clean full groups is at most
\[
     q+qE_m(q-1)/(m-1)=o(m).
\]

For any fixed \(\delta>0\), each input consequently has probability \(1-o(1)\) of belonging to a grouping with at least \((1-\delta)m\) ranks in clean full groups. By averaging there is a single grouping with this property for at least half the compatible inputs of the reading. This grouping is fixed in bounding that fibre. It incurs no input-dependent description cost. Guess the red subsets once at multinomial cost and mark the clean groups in at most \(2^{\lceil m/q\rceil}\) ways. Apply the symmetric comparison bound on each clean group, with the trivial factorial bound on each other group. The multinomial cancels all the group factorials against \(m!\), giving a log saving of at least \(c(1-\delta)m\log q-O(m)\). The factor two for the discarded half has been included. Thus a positive fraction of \(m\log q\) survives even if no predetermined checkpoint is individually reliable. For \(E_m=O(m^{2-\varepsilon})\) one may take \(q=m^{\min(\varepsilon/4,1/2)+o(1)}\).

Both estimates concern the multiplicity of a *reading*. To turn them into a lower bound for sphere triangulations also requires a factorial input stock supplying the primitive identity, small enough meshes, and at most exponentially many marked readings per mesh at that size. The direct paired-pocket repair has an actual marked collision between its two orders and supplies no such identity simply from the six station vertices. [Exact cancellation test](paired-bank-join-and-the-loss-of-the-register.md)
