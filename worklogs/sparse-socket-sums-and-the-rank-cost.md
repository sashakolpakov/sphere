# Sparse sphere gluings with a controlled free fundamental group

Let \(1\le r\le n/2\). At a common size \(Ln-2r\), for an absolute integer \(L\), there are at least
\[
    e^{-Cn}\frac{(n)_{2r}}{2^r r!}
\]
unmarked tetrahedron tables of \(\#^r(S^2\times S^1)\). Here \((n)_k=n(n-1)\cdots(n-k+1)\). In particular, taking \(r=\lfloor n\log\log n/\log n\rfloor\) gives \(\exp(\Omega(n\log\log n))\) tables with free fundamental group of sublinear rank. The construction specifies \(r\) simultaneous surgeries producing \(S^3\). Their geometric routing cost determines how much of this multiplicity can be retained in sphere tables.

## One connected sphere with distinguishable sockets

For \(n\ge4\) use the simplicial join of an \(n\)-cycle and a 3-cycle, a triangulated \(S^3\) with \(3n\) tetrahedra. Fix one edge of the 3-cycle. Its join with each of the \(n\) edges of the other cycle is a separate tetrahedron. Replace each of these \(n\) tetrahedra by the same triangulated relative model of a tetrahedron with a smaller, single tetrahedron in its open interior. For example triangulate the collar between the two tetrahedron boundaries by triangular prisms subdivided with compatible diagonals. All old boundary faces remain single triangles. The smaller tetrahedra give \(n\) pairwise disjoint closed balls, called sockets. The resulting triangulation has \(Ln\) tetrahedra for a fixed \(L\).

Choose \(2r\) sockets, pair them, remove their interiors and identify each paired pair of boundary spheres by one orientation-reversing simplicial map. Fix a choice for each named pair; the lower bound uses only the pairs. The result is an orientable generalized triangulation. Identifying one pair of new spherical boundary components of a connected manifold adds one \(S^2\times S^1\) summand after capping its other boundaries. This follows by inserting a cylinder between the two spheres and viewing it as the boundary operation of a 4-dimensional 1-handle. Repeating for the \(r\) pairs gives the stated homeomorphism type.

Mark all seam triangles with a single bit. Cutting open each marked 2-sphere and capping its two sides by tetrahedra recovers the original triangulation and the matched pairs of sockets. Its automorphism group has size at most \(24Ln\), since the image of one ordered tetrahedron propagates over all neighbouring tetrahedra. This also bounds the ambiguity if some automorphisms move an unselected socket to an ordinary tetrahedron. There are \((n)_{2r}/(2^r r!)\) matchings, and an unmarked output has at most \(2^{4Ln}\) seam markings. This proves the count. For \(r=o(n)\), the logarithm of the matching count is
\[
       r\log(n^2/r)+O(r+r^2/n).
\]
The marking loss is absorbed whenever \(r\log(n^2/r)/n\) diverges.

These examples also apply to the fixed Coxeter-group actions. The injective expander construction connects its orientable input \(M\) to a sphere seed along balls, giving \(M\#S^3=M\). The bounded refinements, recovery marks, stellar degree tuning and dipoles equally preserve this manifold. Thus the construction of full-order natural \(A_p\) and \(S_p\) quotients applies separately at every sufficiently large \(p\in[D(Ln-2r),2D(Ln-2r)]\), with the same lower bound up to \(e^{O(n)}\). For each point stabilizer \(H\) the native quotient \(H/T(H)\) is \(F_r\). The normal core is torsion-free and the natural Schreier graph expands uniformly. For the stated choice of \(r\) both monodromy groups therefore already admit a superexponential number of classes at sublinear residual rank. The positive residual rank separates this conclusion from a sphere lower bound. [Injective ball sum](expanding-sphere-enrichment.md) · [Degree tuning, full periods and subgroup decoder](alternating-sphere-quotients-at-every-degree.md)

## Transverse surgeries

Insert a constant-size product collar in each socket identification. In the punctured original sphere join a point on one member of each socket pair to its identified point on the other by a properly embedded arc. Choose the \(r\) arcs pairwise disjoint. Such arcs exist by general position in dimension three. Complete each arc to a circle by a longitudinal segment of its own collar. Every circle crosses the belt sphere of its own added 1-handle once and misses all others.

Regard the construction as the boundary of a 4-ball with \(r\) 1-handles. Attach a 4-dimensional 2-handle on each of the specified circles. The geometric 1-handle/2-handle cancellation criterion applies to each pair. The remaining attaching circles miss its belt sphere, so cancellation can continue through all \(r\) pairs. The resulting boundary is \(S^3\). This argument allows knots and mutual linking in the routed arcs. The circles need only have the stated disjointness and belt-sphere intersections. [Akbulut, handle cancellation](https://www-users.cse.umn.edu/~akhmedov/akbulut.lec.1.pdf#page=7)

In the other direction, \(r\) independent homology generators survive the initial socket identifications, and each added 2-handle kills at most one in first homology. Relations contained inside the original punctured sphere or an individual spherical seam project trivially to the free group of the gluing graph.

For a counting transfer let \(W\) be the logarithm of the number of selected matchings. Suppose their disjoint return arcs and both surgery-neighbourhood models can be meshed in at most \(T\) tetrahedra including the base, with a fixed finite palette recording the inverse filling and seam markings. Cutting at the marked solid tori and reinserting the original marked slope must recover the initial matched table. Then at least \(\exp(W-O(T)-O(\log n))\) unmarked spheres of size at most \(T\) result. This follows by forgetting the finite palette and the socket names. In the sparse regime above, a uniform bound \(T=o(r\log n)\) on a subfamily with \(W=\Omega(r\log n)\) would prove superexponential sphere growth. An \(O(n+r\log r)\) routing budget has the same order as \(W\) at the indicated \(r\), so that budget alone does not prove the conclusion. [Related relative permutation-routing cost](expanding-theta-port-reduction.md)
