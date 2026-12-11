# A smaller factorial exponent at the original tetrahedron count

Let \(H_N\) count unlabelled generalized triangulations of rational homology three-spheres with \(N\) tetrahedra, without a choice of orientation. For every fixed \(\epsilon>0\) there is a constant \(C_\epsilon\) such that
\[
                 S_N\le H_N\le C_\epsilon^N N^{(97/336+\epsilon)N}.
\]
The previous coefficient was \(13/45\). The difference is \(1/5040\). The proof changes the ordering used to count the initial matches in the meridian diagram. The exponential upper bound would require removing the remaining factorial cost.

## Which local estimate suffices

Use the native complete meridian diagram and the deterministic partition of its planar cut chart. Its external bundles are the occupied pairs of different patches. There are \(e\) bundles, \(b\) bad blue curves, and \(W\le2b\) split patch vertices. At each split vertex the neighbours are the local bundle classes. The adjacency graph of these classes is the image of simple plane graphs on the individual spots, bijectively on edges. Over all patches these plane graphs have \(U\le2g\) vertices, \(K\ge W\) components and \(L\ge3(e-b)\) edges, where \(g\) is the diagram genus. The sum of the numbers of classes is \(2e\). For a local class with \(r\) earlier neighbours in a chosen local order, its contribution to the expected number of seed registrations is at most \(p(r)=1/((r+1)(r+2))\). The random order in that expectation is a uniform global patch order. The local orders used in the estimate need no transmission. [Patch count and decoder](patch-potentials-and-external-bundles.md) · [First-occurrence lemma and Schnyder orders](stellar-schnyder-first-occurrence-seed-bound.md)

Order the raw components of each local graph starting later components at a duplicate of an earlier class, as in the first-occurrence lemma. Within each component keep one root. Working backwards in the order, remove a nonroot noncut vertex whenever its current degree is at most three. When none is available, remove the interior of a two-connected leaf block \(B\) avoiding the root. Include the case where the whole current graph is a block and the retained attachment \(c\) is the root. A bridge leaf would have supplied a degree-one noncut vertex. Every vertex of \(I=V(B)\setminus\{c\}\) therefore has degree at least four in \(B\). For this step put \(k=|I|\), \(m=|E(B)|\) and \(D=3k-m\). Planarity gives \(D\ge3\).

Call a class new if its first occurrence will be in \(I\). Write \(u\) and \(v\) for the numbers of new classes with one and with multiple occurrences there, respectively. All other classes in the block have appeared before its interior in the forward order. Put \(f=u+v\), so \(k\ge u+2v\). The simple quotient graph of the block is connected. Its new vertices have degrees at least four for single occurrences and at least eight for multiple occurrences, since distinct raw edges have distinct images.

## Ordering the quotient classes

Start maximum-adjacency growth on the quotient of \(B\) with all its old classes placed. This set includes the class of \(c\). At each step place a vertex with the most earlier neighbours. If \(R\) is that number, then
\[
                \sum_{\rm new}p(R)\le \frac7{60}u+\frac1{12}v.              \tag{1}
\]
Here are the details for unequal degrees. Write \(n_r\) for the number placed with \(R=r\). For each \(1\le s\le7\), the greedy choice gives
\[
 \sum_{1\le R(x)\le s}(8+s+1-2R(x))
 \le (s+1)f+4\,\#\{x\text{ single}:R(x)\le s\}.
\]
Indeed a vertex placed with \(R=r\le s\) has at least \(\deg(x)-r\) later neighbours. At most \(\sum_{r\le s}r n_r\) edges so counted end at later vertices with \(R\le s\), and every other later vertex can receive at most \(s+1\) such edges before its placement. Using the actual lower degree bound of four for all vertices in the same argument with \(s=1\) gives \(4n_1\le2f\).

Multiply the seven inequalities by \(\lambda_s=2/[10(s+1)(s+2)(s+3)]\) for \(1\le s\le6\), and \(\lambda_7=1/720\). Their sum is \(1/60\), with \(\lambda_1=1/120\). For \(1\le r\le7\), \(\sum_{s=r}^7(9+s-2r)\lambda_s=p(r)-p(8)\), and \(p(8)+\sum_{s=1}^7(s+1)\lambda_s=1/15\). For \(r\ge8\) use \(p(r)\le p(8)\). At least \((u-f/2)_+\) single classes miss the \(s=1\) correction. Hence
\[
 \sum p(R)\le f/15+u/15-(u-f/2)_+/30\le f/12+u/30,
\]
which is (1). Place all old occurrences first and then the new ones in blocks in this quotient order. It realizes at least the counted earlier neighbours in the full local graph.

## Ordering the planar spots

The three Schnyder orders for the stellar triangulation of \(B\) give the following two upper bounds for the same average sum of first-occurrence costs:
\[
  \frac{13}{180}u+\frac1{12}v+\frac{D}{18},
  \qquad
  \frac{13}{180}u+\frac4{45}v+\frac{D}{20}.                              \tag{2}
\]
For clarity, insert a dummy vertex in every nontriangular face and use the rooted outer triangle of the previous construction, with \(a_1=c\), \(a_2\) real and \(a_3\) real if the chosen outer face was triangular. At a real interior spot \(s\) let \(j(s)\) count its dummy parents. Each of its three earlier-neighbour counts is at least one, by separation of dummy neighbours around \(s\). All three counts are at least two when \(j(s)=0\). Their sum is at least \(\deg_B(s)+3-j(s)\), since a real parent contributes in at least two orders and a real child in one. These are the rooted order properties of the [Schnyder lemma and its application](stellar-schnyder-first-occurrence-seed-bound.md#3-multiplicity-aware-planar-peeling-and-the-1345-bundle-seed-theorem).

A single interior spot with zero dummy parents has average cost at most \((2p(2)+p(3))/3=13/180\). With one dummy parent it has average at most \((2p(1)+p(4))/3=11/90\). These follow from convexity and the degree lower bound four. With two or more use \(p(1)=1/6\). Both envelopes in (2) pay for each case. For a multiple class sum \(j(s)\) over its occurrences. At zero its first occurrence in every order has cost at most \(1/12\). At one, one order has two earlier neighbours at every possible first occurrence, giving mean at most \(5/36\). At two or more use \(1/6\). Both envelopes again apply.

Here is the boundary accounting. Write \(T=1/18\) or \(1/20\) for the corresponding dummy charge. For a triangular outer face the total dummy count on interior real spots is at most \(D-3\), since each dummy has three outgoing parent edges. For a nontriangular outer face the outer dummy has at most its face length minus two interior real children, giving total at most \(D-2\). At \(a_2\) the three raw counts are at least \((1,4,1)\). Its class, if single, has excess at most \(1/20\) over its intercept. For a multiple class at \(a_2\) use the trivial \(1/6\), an excess at most \(1/12\) or \(7/90\) in the two envelopes. When real, \(a_3\) has counts at least \((2,1,4)\), so its single-class excess is at most \(1/45\). For a different multiple class containing \(a_3\), its first occurrence in order three is interior since \(a_3\) is last. If that class has no interior dummy parent its average is at most \(5/36\). If it has at least one, its \(1/6\) bound already receives at least one dummy charge. The additional boundary excess at \(a_3\) is consequently at most \(T\) in either envelope. A class containing both outer vertices was already paid at \(a_2\). These excesses fit the reserves \(3T\) and \(2T\), respectively, proving (2).

## Summing over the diagram

Set \(A=97/672\), \(C=5/112\) and \(B_0=3C/2\). Mix (1) and the two estimates in (2) with weights \(13/112,9/112,90/112\), respectively. Their average has coefficients \(A-3C+B_0\) on \(u\), \(2(A-3C)+B_0\) on \(v\), and \(C\) on \(D\). Since \(A-3C>0\), one order has total cost at most
\[
                   A k+B_0 f-C m .
\]
For a single peeled raw vertex of degree \(r=1,2,3\), its first-occurrence cost is at most \(p(r)\le A+B_0-Cr\). A duplicate has zero cost and \(A-Cr\ge0\).

The nonroot steps use \(U-K\) raw vertices, account for \(2e-W\) new classes, and remove \(L\) raw edges. The original \(W\) class roots cost at most \(W/2\). Thus the expected number of initial registrations is at most
\[
 W/2+A(U-K)+B_0(2e-W)-CL
 \le (97/336)g+(239/336)b.
\]
Here \(2B_0=3C\) cancels the bundle term. The coefficient of \(b\) uses \(K\ge W\) and \(W\le2b\). Some actual patch order attains this estimate. The native normalization has \(g=N+o(N)\), \(b=o(N)\), with all auxiliary chart data costing \(o(N\log N)\) bits. Matching the seed endpoints and applying triangle closure gives the claimed bound for all original uncoloured tables, including those with several vertices. [Normalization and reconstruction](patch-potentials-and-external-bundles.md#consequence-on-the-original-tetrahedron-scale) [Exact verification of the rational inequalities](verify_four_neighbour_peeling.py)
