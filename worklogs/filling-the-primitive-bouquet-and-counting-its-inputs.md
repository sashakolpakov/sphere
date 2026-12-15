# Filling the primitive bouquet and counting its inputs

Take the [two-bank construction](a-bouquet-of-primitive-page-comparisons-on-the-original-boundary.md) on \(2q\) pages. Root and orient the two numerical orders. Write \(D\) for the pairing of the \(2q\) numbered donor positions induced by the consecutive host pairs. For every \(D\), exactly \(2^q q!\) input permutations give this pairing. Assign the host pairs bijectively to its chords and orient each chord. Both decisions can be read from the two registers.

## A handlebody of smaller genus for every pairing

Let \(F\) be the regular neighbourhood of the boundary bouquet and let \(h\) be its genus. It has \(b=q+1-2h\) boundary circles. Cap them by disks to form \(P\). Choose an orientable genus-\(h\) handlebody \(B\) with parametrized boundary \(P\). Glue \(B\) to the input handlebody \(H\) along \(F\), with compatible orientations. This gives a handlebody
\[
                       K=H\cup_F B,\qquad g(K)=q-1+h .
\]
Thus even a maximally interleaved set of petals permits a genus drop of at least \(\lceil q/2\rceil\) from the starting genus \(2q-1\). The two numerical registers stay inside \(H\) behind a collar. A triangulated filling extending the specified boundary mesh with \(v\) tetrahedra gives \(K\) with \(O(q+v)\) tetrahedra. The topological construction allows \(v\) to depend on the pairing.

Inclusion maps \(\pi_1(F)\) isomorphically onto a free factor of \(\pi_1(H)\), with complementary rank \(q-1\). In particular \(H_1(F;\mathbf F_2)\) injects into \(H_1(H;\mathbf F_2)\). If the complement of the interior of \(F\) in \(\partial H\) were disconnected, the nonempty proper subset of boundary circles bounding one component would sum to zero in \(H_1(H;\mathbf F_2)\). The only relation on all the boundary circle classes in \(F\) is their total sum. Thus the complement is connected. Capping its \(b\) boundary circles gives \(\partial K\), of genus \(q-1+h\) by Euler characteristic. Van Kampen replaces the free factor \(\pi_1(F)\) by \(\pi_1(B)\), so \(\pi_1(K)\) is free of that same rank. A compact orientable 3-manifold with connected genus-\(g\) boundary and free group of rank \(g\) is a handlebody. One proof realizes a free-group isomorphism by a map to a rose, selects \(g\) independent boundary fibre curves, and uses the disk theorem to span them by disjoint disks. Cutting gives a simply connected manifold with sphere boundary, hence a ball. [Boundary disk argument](filling-the-torus-from-four-transit-paths.md#size-exterior-marks-and-meridians)

## Counting the filled inputs

Fix \(q,h\). Suppose \(m\) distinct rooted donor pairings of genus \(h\) have fillings such that for every assignment and orientation of the host pairs the resulting \(K\) and a complete boundary-meridian chart have size at most \(t\). A linear collar with the original triangulation flagged suffices to read the input. Keeping one filling for each input therefore supplies at least \(2^q q!m\) finitely marked handlebodies. The [boundary amplification theorem](amplifying-handlebody-inventories-with-short-boundary-meridians.md) gives a superexponential sphere lower bound if, along a sequence,
\[
 \frac{\log(2^q q! m)-\log((2(q-1+h)-1)!!)}{t}\longrightarrow+\infty .
\]
For \(t=O(q)\) it is enough that \((\log m-h\log q)/q\to+\infty\). The expansion of the exact threshold follows from Stirling's bounds uniformly for \(0\le h\le q/2\). If only some host assignments are available, use their actual total count in the numerator.

The location of the meridian certificate matters. Suppose the *capped donor surface* \(P\) itself has a size-\(O(q)\) refinement carrying both its rooted chord bouquet and a complete meridian system of some filling. Then the number of such \(D\) is at most
\[
                             e^{O(q)}(2h-1)!! .
\]
Cut \(P\) along the marked meridians, cone the \(2h\) boundary circles, and retain the subdivided bouquet as finite incidence flags. The resulting marked planar map has exponentially many possibilities. Matching the cap disks has \((2h-1)!!\) possibilities. An initial oriented edge image fixes the identification on each matched boundary cycle, and the product of those choices is exponential in the total boundary length. Undoing the cut reconstructs the rooted bouquet, including its cyclic order and chord pairing. Use the convention \((-1)!!=1\) for \(h=0\).

The sphere-counting criterion asks for a meridian chart only on the **outer boundary of the joined \(K\)**. The planar-map estimate explains why certifying all the meridians on the capped donor surface itself would spend the numerical gain if only one filling is counted per donor pairing.
