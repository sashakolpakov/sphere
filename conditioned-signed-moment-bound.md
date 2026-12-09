# Signed homomorphism-count bounds on integral homology spheres

Let \(\mathcal I_n\) be the unlabelled connected orientable \(n\)-tetrahedron triangulations of closed integral homology 3-spheres, allowing affine face identifications, and let \(I_n=|\mathcal I_n|\). Consider sphere-counting weights
\[
 W_N(M)=\sum_{j=1}^{K_N} c_{N,j}\,
                   |\operatorname{Hom}(\pi_1M,H_{N,j})|,
 \qquad U_N=\sum_{M\in\mathcal I_N} W_N(M).
\]
Here \(M\) in the sum denotes a triangulation. The coefficients are real, the finite targets may depend on \(N\) and their orders are unrestricted. Require \(W_N(S^3)\ge1\) and \(W_N(M)\ge0\) on the entire size-\(N\) integral-homology-sphere class. Products of homomorphism counts are single terms with direct-product targets. A fixed linear combination of counts of actual subgroups can be included by expanding the transitive-action formula and counting the resulting target terms. [Ordinary subgroup normalization](finite-group-strip-transfer.md#actual-subgroups-and-normal-quotient-sieves)

* If \(\liminf K_N/N=0\), an upper bound \(U_N\le e^{CN}\) for all sufficiently large \(N\) implies \(I_n\le e^{C'n}\) for all \(n\).
* Write \(\delta_I=\limsup\log I_n/(n\log n)\) and \(\delta_U=\limsup\log U_N/(N\log N)\). If \(\alpha=\limsup\log K_N/\log N<1\), then \(\delta_U\ge(1-\alpha)\delta_I\). For \(K_N=N^{o(1)}\), the smallest possible exponent of these upper bounds equals \(\delta_I\), attained by \(W_N=1\).

### Connected sums at one common output size

There are absolute integers \(s,D\) with the following property. Any ordered \(k\)-tuple from \(\mathcal I_n\), \(k\ge1\), gives a triangulation of its connected sum with exactly \(N\) tetrahedra whenever \(k(n+s)\le N-D\). For fixed \(n,k,N\), at most \(e^{C_0N}\) tuples give one unlabelled output.

Inside one parameter tetrahedron of each input, insert a fixed relative triangulation having two embedded, disjoint interior tetrahedra with disjoint vertices. It can be built by subdividing a tetrahedron in its interior and then making private tetrahedra strictly inside two of the children. Its outer four parameter faces stay unaltered; hence it also works for a tetrahedron with self-identifications on its boundary. Gluing copies in a chain by removing one private tetrahedron from each side of each join gives \(k(n+s)+2\) tetrahedra, for fixed \(s\). The last unused port is an embedded tetrahedron. Subdivide it once to provide a private triangular face inside this port for padding. Insertions of a two-tetrahedron triangular pillow on that face and stellar subdivisions of a tetrahedron interior supply increments two and three. They keep the port boundary and the topology. Every sufficiently large difference is attainable, so one constant \(D\) suffices.

Mark the disjoint four-face spheres at the joins and the first end of the chain. Cutting at these spheres recovers the order of the pieces, including when some pieces are isomorphic. Mark the padding region and its four parameter faces so it can be replaced by the original last port. Cap the exposed port spheres and collapse each fixed local replacement back to its old parameter tetrahedron by its stored four-face correspondence. The tetrahedra inside replacements, seam triangles, padding flags and finite template roles all use a fixed alphabet per tetrahedron or face flag. This recovers the ordered input tuple with the claimed multiplicity. A definite forward choice for each input can be made by selecting one allowed parameter flag and orientation on a representative of its isomorphism class.

### Interpolating the connected-sum weights

Fix \(n,N\), put \(K=K_N\), and let \(t_j\) be the mean of \(|\operatorname{Hom}(\pi_1M,H_{N,j})|\) over \(M\in\mathcal I_n\). Each \(t_j\ge1\). By van Kampen, the mean of \(W_N\) on sums of \(k\) independent uniform inputs is
\[
 f(k)=\sum_{j=1}^K c_{N,j}t_j^k.
\]
In particular \(f(0)=W_N(S^3)\ge1\). Whenever \(k(n+s)\le N-D\), padding realizes every sum at this same size \(N\), so \(f(k)\ge0\). Variation of the coefficients with the final size causes no change within this calculation.

Put \(m=\lfloor(N-D)/(n+s)\rfloor\), assume \(m\ge K\), and use the window \(m-K+1\le k\le m\). Interpolate \(X^m\) at the distinct points in \(\{1/t_j\}\subset(0,1]\) by a real polynomial \(R(X)=\sum_{i=0}^{K-1} b_iX^i\) of degree less than the number of distinct points. The coefficient of each degree-\(i\) Newton basis polynomial is bounded by \(\binom mi\), by the divided-difference mean value theorem. That basis polynomial is a product of \(i\) linear factors \(X-u\) with \(0<u\le1\), so the sum of the absolute values of its coefficients is at most \(2^i\). Hence \(\sum |b_i|\le\sum_{i=0}^{K-1}\binom mi2^i\le3^m\). Dividing \(R(1/t_j)=t_j^{-m}\) by \(t_j^{-m}\), multiplying by \(c_{N,j}\) and summing gives
\[
 f(0)=\sum_i b_i f(m-i).
\]
Some \(k\) in the window therefore satisfies \(f(k)\ge3^{-m}\). For that \(k\) the total weight of the ordered tuples is \(I_n^k f(k)\). The multiplicity bound and pointwise nonnegativity give
\[
 U_N\ \ge\ e^{-C_0N}\,3^{-m} I_n^k,\qquad m-K+1\le k\le m. \tag{1}
\]
This uses independence across the input triangulations. Taking \(k\) copies of one triangulation would only give \(I_n\) possible inputs.

For the exponential implication, fix \(n\) and take arbitrarily large \(N\) with \(K_N/N\le1/[4(n+s)]\). Then \(k\ge N/[2(n+s)]\) for sufficiently large \(N\). Substitution into (1) bounds \(\log I_n\) by \(O(n+s)\) uniformly in \(n\).

For the exponent comparison, fix \(\alpha<a<1\) and take \(N=\lceil n^{1/(1-a)}\rceil\) as \(n\to\infty\). Then \(K_N=o(N/n)\), \(kn/N\to1\) throughout the chosen window and \(\log n/\log N\to1-a\). Divide (1) in logarithms by \(N\log N\), take a subsequence realizing \(\delta_I\), and let \(a\downarrow\alpha\). The finite alphabet and interpolation costs disappear on this scale.

This comparison allows exact integral homology conditioning, unbounded targets, signed coefficients and the full homomorphism counts of the completed fundamental groups. Its domain includes connected sums with arbitrary numbers of summands. An estimate on irreducible inputs alone does not supply its positivity and aggregate hypotheses. The result does not determine the growth of \(I_n\) or the number of sphere triangulations.
