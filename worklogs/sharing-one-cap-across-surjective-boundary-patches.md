# Sharing one cap across surjective boundary patches

Let a donor be a connected orientable triangulated compact three-manifold with one connected boundary. Sphere punctures can first be filled by coning their links. Split the boundary into connected surfaces \(P,Q\) meeting in their common nonempty boundary. Both inclusions into the donor must be surjective on fundamental groups. Require an actual triangulated pair of size at most \(n\), including subsurface registration. Distinct donors mean distinct records recoverable with a fixed palette of marks.

Fix one oriented isomorphism type of the unlabelled triangulation of \(P\). If it occurs for \(T\) distinct donors, then for absolute constants \(A,B\) at a fixed palette,
\[
      \limsup_{N\to\infty}\frac{\log S_N}{N}
           \ \ge\ \frac{\log T}{A n}-B .
\]
The donors may have different groups and different kernels on \(P\).

## The group and the cap

Glue a donor \(W\) to its reflected copy along \(Q\) by the identity. The two remaining copies of \(P\) are its incoming and outgoing ends. The group is the pushout of two identical epimorphisms \(\pi_1(Q)\to\pi_1(W)\). Folding to \(W\) induces an isomorphism. The end representations of \(\pi_1(P)\) coincide and are surjective. For paths between distinct boundary circles the fold also sends corresponding paths to exactly the same path.

Separate the ends by a collar \(\partial P\times[0,1]\) using a fixed triangulated corner cross section. Equivalently truncate a small neighbourhood of the common boundary in the double and rescale the resulting shortened ends. This leaves the group and the path comparison unchanged, with vertical segments taking the place of the previously coincident endpoints. Choose an identification with the reference chart on the incoming copy of each \(P\) and use the identical identification on its reflected outgoing copy. Glue a chain of \(s\) such panels. Based at a boundary point and transported along the vertical segments, its group is exactly
\[
      \pi_1(P)\big/\langle\!\langle K_1,\ldots,K_s\rangle\!\rangle ,
      \qquad K_i=\ker(\pi_1(P)\longrightarrow\pi_1(W_i)).
\]
This follows by successive pushouts along connected ends.

Identify the outer boundary with that of \(P\times[0,s]\). Every boundary loop dying in the product dies in the chain. To see this for paths switching circles, choose one basepoint on each circle and paths in \(P\) to those points from the first. Within each panel a chosen path on the incoming end agrees with the outgoing path up to the vertical endpoint transports. Their difference folds to the identity and the panel fold induces an isomorphism. Compose these transport identities along the chain. The end loops have the common quotient map above. The vertical segments at these basepoints together with the end paths and end loops generate the boundary groupoid, because each lateral component is an annulus.

Embed the handlebody \(P\times[0,1]\) as a standard handlebody in \(S^3\). Glue its complementary handlebody to the chain using this boundary identification. The product group surjects onto the chain group compatibly with the whole boundary. Taking the pushout gives a surjection from \(\pi_1(S^3)=1\) onto the capped group. The closed connected orientable output is a sphere by Poincaré.

## Cost and multiplicity

Each panel with collars uses \(O(n)\) tetrahedra with absolute constant. The final lateral annuli have \(s\) layers. Convert them to a single layer at cost \(O(s|\partial P|)\). On each circle take its product with a polygonal rectangle having \(s\) edges on one long side, one on the other, and one at each end. Triangulate the rectangle with \(O(s)\) triangles, then triangulate edge times triangle by compatible prism triangulations. Include the two end strips in the fixed chart for the cap. The full size is at most \(Ans+F(P)\), where the cap cost \(F(P)\) is paid once.

With finite colours distinguish the cap, chain start, panel seams, donor/reflection face interface, and donor-side records. Cutting the material faces recovers the ordered inputs. A size-\(N\) sphere admits at most \(e^{B_0 N}\) such markings. Count the \(T^s\) sequences, sum over sizes through \(Ans+F(P)\), and let \(s\) tend to infinity. This proves the displayed estimate (trivial when its right hand side is nonpositive). No external labels of boundary components or free generators enter the count.

## A single free basis suffices

Suppose the connected boundary has genus \(b\), the donor has free group of rank \(b\), and an embedded connected boundary graph of rank \(b\) maps isomorphically onto this group. Take \(P\) to be a regular neighbourhood of the graph. A fixed derived subdivision suffices when the graph is a subcomplex. Both patch tests follow from this single basis test.

Indeed \(P\) retracts to a graph. An inverse on fundamental groups is realized by a map \(W\to P\), since \(P\) is aspherical. Its restriction to \(P\) is homotopic to the identity, and homotopy extension gives a retraction. For each component of \(Q\), the signed sum of its boundary circles must therefore vanish in \(H_1(P;\mathbb Z)\). Among the oriented boundary circles of a connected \(P\), the sole relation is their full sum. Every component of \(Q\) has boundary, so \(Q\) is connected. The retraction on \((Q,\partial Q)\to(P,\partial P)\) has relative degree \(-1\) with the induced orientations, as seen by applying the boundary map to the fundamental classes. Lift to the cover corresponding to the image of \(\pi_1(Q)\). An infinite-index cover has zero ordinary top homology relative to its whole boundary, since a relative cycle has constant oriented coefficients on all faces but finite support. For a finite-index cover its index divides the degree. Thus the index is one, proving the other surjection.

If \(M\) readable donors with budget \(n\) have such patches of genus at most \(u\), there are at most \(e^{C n}(2u)!\) patch charts. Cap the boundary circles by marked faces. Contract a primal spanning tree and delete a dual spanning tree. The core has \(2h\) edges at genus \(h\le u\), and \((4h-1)!!\le 2^{2h}(2h)!\) dart pairings. The rest is encoded with \(O(n)\) bits. [Tree and dual-tree code](multicurve-piece-registration-and-the-refined-genus-budget.md)

Some single cap therefore supports rate at least
\[
             \frac{\log M-\log((2u)!)}{A n}-O(1).
\]
One always has \(2u\le b\) when \(u\) is the maximum genus of these rank-\(b\) patches. The factorial is subtracted from the logarithm of the inventory. It need not be paid in tetrahedra for every donor.

## Application to the permutation wheel

Use the two vertices and edges of the [signed wheel boundary](the-signed-two-vertex-boundary-of-the-permutation-wheel.md). The edges \(X_0,Z_0,\ldots,Z_{g-1}\) form a connected rank-\(g\) graph, with basis \(Z_iX_0^{-1}\) reading \(L_i\). The complementary patch admits a direct check. On the hexagons its dual graph retains every \(y_i:i\to p(i+1)\) and every \(x_j:j\to p(j)\) for \(j\ne0\), where \(p=\tau^{-1}\). For \(0\le i<g-1\), the path \(y_i x_{i+1}^{-1}\) has weight one and joins \(i\) to \(i+1\). Closing every \(y_i\) with these paths gives all \(L_{p(i+1)}^{-1}\).

For this choice the two cyclic lists of the marked \(Z_i\) at the vertices determine their relative cyclic order. Choosing a numerical origin, orientation and cyclic offset recovers the permutation up to polynomial multiplicity. There are at most exponentially many ways to restore the graph and unit-edge marks on an unmarked patch of linear size. Thus the inventory above this particular patch has at most exponential multiplicity at fixed width. A gain requires additional choices above the same chart.
