I did not obtain the required superexponential family. The graph-map construction does, however, lead to a more concrete missing lemma: **a low-complexity common ribbon tree on the two bundled endpoint spheres**. This supplies an explicit way to mesh the strand complement if the lemma can be proved. It is a planar overlay problem with a precise cost, rather than an unspecified cheap routing assumption.

I read both requested worklogs and the referenced stable-partition description. No files were edited. All logarithms below are natural.

**1. The counting target survives a useful degree restriction.**

Choose the \(q\) left neighbourhoods independently and uniformly from the \(k\)-subsets of the right class. For any fixed right vertex,
\[
D\sim\operatorname{Bin}(q,k/q).
\]
Exponential Markov with parameter \(\log 4\) gives
\[
\Pr(D\ge4k)
 \le \exp\bigl(-(4\log4-3)k\bigr).
\]
Consequently, for \(k=\lceil\log q\rceil\),
\[
\Pr(\max D\ge4k)
 \le q\,e^{-(4\log4-3)k}=o(1).
\]
Thus restricting to right degrees at most \(4k\) retains \((1-o(1))\binom qk^q\) labelled graphs. Dividing by \((q!)^2\) still gives
\[
\log \#\{\text{unlabelled graphs}\}
=q(\log q)^2-q\log q\log\log q+O(q\log q).
\]
Isolated right vertices can remain; they cause no difficulty in the mapping cylinder.

For fixed \(p\in(0,1/2)\), \(k=\lfloor pq\rfloor\), the analogous restriction
\[
k/2\le D\le2k
\]
holds simultaneously with probability \(1-o(1)\). For example, the usual exponential-Markov estimates give lower and upper tail bounds \(e^{-k/8}\) and \((e/4)^k\). The retained entropy is therefore
\[
q^2H(p)-O(q\log q).
\]

Neither regime requires ordering the incidences within a bundle.

**2. What the handle cancellation does—and does not—settle.**

Write the base interval as \(ab\). For each graph vertex \(v\), introduce a top vertex and a vertical edge to its corresponding endpoint. Each graph edge \(uv\) supplies a top edge and a quadrilateral
\[
u\longrightarrow v\longrightarrow b\longrightarrow a\longrightarrow u.
\]

In an honest thickening, each quadrilateral’s \(2\)-handle runs geometrically once through its private top-edge \(1\)-handle. No other quadrilateral uses that handle. These pairs cancel. Afterwards each top vertex is attached only by its vertical edge; those \(0/1\)-pairs cancel. The remaining base interval thickens to a \(4\)-ball.

This argument applies after disjoint attaching circuits, their neighbourhoods, and framings have actually been supplied. It gives the sphere conclusion for the completed construction; it supplies no mesh estimate.

The corner graphs themselves present no evident superlinear obstruction:

- At a top vertex, the corner graph is a star.
- At a bottom vertex, it consists of one base-edge hub and one spot per vertical edge, with parallel arcs representing incidences.
- These multigraphs are planar and have \(O(E+q)\) total size.

Subdividing parallel arcs makes ordinary planar simplicial charts possible. Their planar embeddings can be extended to triangulated \(2\)-spheres with linear complexity and suspended to give \(3\)-sphere charts. Regular neighbourhoods and their exteriors then have linear complexity after bounded local subdivisions.

The unresolved interface is the lateral part of the base-edge handle.

**3. A concrete certificate for meshing that interface.**

Let \(P_-\) and \(P_+\) be spheres with \(E\) open disks removed. Each boundary circle is one strand port. On each side, the ports are grouped into the prescribed vertex bundles.

Choose triangulated endpoint charts of total size \(O(E+q)\), including the bundle separators and port rims. The pairing of their \(E\) holes is specified by the graph edges. Temporary names for these holes are only construction notation.

Here is the certificate.

Take an abstract tree \(T\) with one vertex for each paired hole. Embed its edges as disjoint proper arcs in each \(P_\pm\), with vertices expanded to their corresponding boundary circles. Require the two embeddings to induce the same cyclic orders at each expanded vertex, using consistent surface orientations. Equivalently, they are embeddings of the same ribbon tree.

Let \(X\) be the total number of transverse crossings between these tree arcs and the two endpoint meshes. Arcs running along mesh edges may first be pushed slightly into general position.

Then the whole strand cylinder, including its complement and interfaces, has a mesh of size
\[
O(E+q+X).
\tag{1}
\]

Here is the construction behind (1).

1. Overlay the tree arcs on the endpoint meshes. There are \(E-1\) arcs on each side and \(X\) crossings altogether, so the resulting meshes have \(O(E+q+X)\) cells and flags.

2. Join corresponding port rims by annuli. Matching cyclic orders let the tree-arc endpoints be joined by pairwise disjoint longitudinal segments in these annuli. The total number of such endpoints is \(4(E-1)\), so all annular meshes together have \(O(E)\) additional complexity.

3. Each tree edge gives a closed curve consisting of its two endpoint arcs and two annular longitudinal segments. Fill these curves by the standard meridian disks of a product
   \[
   P\times I.
   \]
   To justify this product description, cut each \(P_\pm\) along its tree arcs. Both cut surfaces are disks. The ribbon-tree correspondence identifies their boundary patterns and extends over the disks, hence gives a homeomorphism between the punctured spheres carrying one tree to the other.

4. Cutting \(P\times I\) along those \(E-1\) meridian disks produces a ball. Triangulate each disk by coning its subdivided boundary, use identical meshes on its two copies, and cone the resulting boundary sphere of the cut-open ball. Reglue the disk pairs. The total tetrahedron count is linear in the total boundary complexity, namely \(O(E+q+X)\).

5. Fill the \(E\) annular interfaces with \(D^2\times I\) strand tubes. Their total boundary complexity is already included in the preceding count. Product triangulations fill them at the same linear cost.

The filled manifold is explicitly \(S^2\times I\): it is obtained by filling every boundary-circle product in \(P\times I\). Thus this certificate includes the complement, not merely the strands.

The intermediate disk identifications can be treated as a regular cell construction and subdivided a bounded number of times to obtain a genuine simplicial mesh. Counting the boundary flags before coning keeps this conversion within the same asymptotic bound.

**4. The resulting missing lemma is entirely two-dimensional.**

The useful statement would be:

> **Bundled common-ribbon-tree lemma.**  
> Given the two planar bundle charts of a bipartite incidence graph, choose a tree on the incidence holes and compatible ribbon-tree embeddings in the two punctured spheres so that their total overlay complexity satisfies
> \[
> X=O(E\log(k+1)+q\log(q+1))
> \]
> when left degrees equal \(k\) and right degrees are at most \(4k\).

The endpoint charts may be chosen as part of the construction, but must still extend to the linear-size bottom vertex charts. In particular, one cannot silently absorb an expensive rearrangement of the bundles into their choice.

For \(k=\lceil\log q\rceil\), this lemma would give
\[
N=O(q\log q\log\log q),
\]
with every interface and complement charged.

The dense alternative asks for a potentially weaker, parameter-dependent statement:
\[
X\le a(p)E+B(p)q+O(q\log q),
\qquad
a(p)=o(\log(1/p)).
\tag{2}
\]
The coefficient \(B(p)\) may be arbitrarily large but finite.

This is a concrete geometric question: **can one ribbon tree be drawn cheaply relative to both systems of bundle separators?** It permits optimizing the tree, both drawings, the cyclic orders, and all within-bundle orders. It does not prescribe an arbitrary permutation of individually ordered slots.

I have not proved either bound.

**5. Why independent cheap trees are insufficient.**

On either endpoint separately, a cheap tree is immediate: connect ports within each bundle, then connect the bundles. The problem is compatibility.

Two independently chosen trees need not have the same abstract edges on the paired holes. Even if they do, their cyclic orders can disagree. In that situation, the proposed meridian-disk boundaries cannot simply be joined by disjoint longitudinal segments in the port annuli.

Resolving that disagreement requires a geometric operation whose complexity must be counted. Calling the bundles unordered does not itself perform that operation.

This isolates a specific failure in the tempting linear-cost argument:

\[
\text{cheap tree at each end}
\;\not\Rightarrow\;
\text{cheap compatible disk system}.
\]

Conversely, the certificate above shows that compatible trees really would suffice; there is no additional unpriced three-dimensional complement after that step.

**6. Completion and inverse, conditional on the tree estimate.**

Given the certificate, the remaining handle mesh has cost \(O(E+q+X)\):

- The vertex charts have the linear cost described above.
- The vertical-edge handles carry the corresponding bundle products.
- Every top-edge handle has one polygon passage.
- Polygon attaching tubes inherit their meshes from these pieces and the central cylinder.
- Choose product framings through the blocks. Triangulate the exposed portion of each polygon handle as a disk times a normal boundary circle. Its cost is linear in its attaching mesh.

The sum of all these attaching-mesh sizes is already \(O(E+q+X)\). The cancellation argument then proves that the boundary is \(S^3\).

A fixed finite set of handle-dimension and role marks gives an inverse. Recover the connected boundary pieces belonging to individual handles and their facet interfaces. In particular:

- top vertex-handle pieces recover the graph vertices;
- top-edge handle pieces recover the graph edges and their two endpoints;
- vertical-edge interfaces distinguish the two vertex classes through the two bottom endpoint roles.

The central exterior is connected because it is \(P\times I\). The other relevant exteriors are connected as well, so their components do not introduce an ambiguity in this reconstruction. Temporary port names and the chosen spanning tree need not be recovered.

For some absolute constant \(C\), an uncoloured \(N\)-tetrahedron triangulation has at most \(C^N\) permitted markings. Therefore a mesh bound \(M\) gives
\[
\log\!\left(\sum_{n\le M}S_n\right)
\ge \log(\text{graph count})-M\log C.
\]
Passing from cumulative counts to some exact size loses only \(\log(M+1)\).

Under (2), taking \(q\to\infty\) first gives a rate bounded below by
\[
\frac{H(p)}{A\,p(1+a(p))}-\log C
\]
for an absolute template constant \(A\). Since \(H(p)/p\sim\log(1/p)\), the stipulated bound on \(a(p)\) would make these rates unbounded.

**7. Prefix coding is affordable but does not resolve this lemma.**

Degrees and bundle boundaries are already recoverable from the marked handle incidences, so headers are unnecessary here. If vertex identifiers are desired, a reserved interior tetrahedron in each vertex piece supplies an actual attachment port for a tagged connected-sum chain. Using prefix codes costs \(O(q\log q)\) altogether and preserves the sphere.

Such tags identify the bundles; they do not make the two ribbon-tree embeddings compatible.

The concrete remaining task is therefore to establish a sublogarithmic overlay cost per incidence for a common ribbon tree relative to the two bundle charts. The disk-cut construction above would convert that planar result into a fully priced sphere mesh and inverse. At present, that estimate—and hence the requested superexponential family—remains unproved.