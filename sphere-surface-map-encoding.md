# All sphere triangulations from surface maps

This is a direct reduction at the original tetrahedron count, for uncoloured orientable generalized triangulations with any number of vertices. It extends the [stacked-ball reconstruction](sphere-whitehead-presentations.md) without the one-vertex restriction. No published universal map construction is assumed.

Let S_N count unlabelled generalized triangulations of S³ with N tetrahedra, forgetting orientation. Let P_g count the rooted paired planar maps with the mod-two rank condition defined below. Then

\[
                         S_N\le P_{N+1}.
\]

There is no subdivision or multiplicity factor in this upper-bound reduction. An exponential bound for P_g is not proved.

## Paired planar maps

Start with a connected rooted oriented plane cubic map P with 2g vertices and 3g edges. Loops and parallel edges may be allowed. Pair its vertices by a fixed-point-free involution. At each pair choose a cyclic-order-reversing bijection of its three incident halfedges; there are three choices.

Remove a small disk about each vertex and sew paired boundary circles by these bijections. The closed oriented surface Σ has genus g. Its g seam curves α form a complete cut system: cutting them all gives a sphere with 2g holes. They are meridians of the handlebody H obtained from a ball by adding g one-handles at the paired disks.

The original map edges concatenate across the seams into disjoint simple closed curves β. Each is an alternating circuit of map edges and paired-halfedge identifications. Every α curve crosses β three times, with multiplicities retained. Attach two-handles along all β curves, with surface framing, to obtain a compact connected orientable manifold W. Reading crossings with α gives words w_β and

\[
 \pi_1(W)=F_g/\langle\!\langle w_\beta\rangle\!\rangle,
 \qquad H_1(W;\mathbb F_2)=\mathbb F_2^g/\operatorname{im}A,
 \qquad A_{i\beta}=|\alpha_i\cap\beta|\pmod2.
\]

The defining condition for P_g is **rank A=g**. Equivalently, only the zero binary labelling of the g pairs sums to zero around every alternating circuit. These circuits and the matrix have linear combinatorial size; no linear-time matrix-rank algorithm is asserted.

The rank condition forces every boundary component of W to be spherical: the sum of boundary genera is at most b₁(W;F₂), by half-lives/half-dies. Capping produces a closed mod-two homology sphere. The stronger condition that the actual words w_β normally generate F_g is equivalent to obtaining S³ after capping, by Poincaré. The normal closure is inside F_g itself, not just in a finite permutation image.

## Coverage at g=N+1

Let T be any connected closed orientable triangulated three-manifold with N tetrahedra. Choose a spanning tree of its dual graph and keep only its N−1 face identifications. This gives a stacked ball B: inductively each new tetrahedron attaches along a boundary triangle and has a fresh fourth vertex. Its boundary is a simplicial sphere with 4N−2(N−1)=2N+2=2g triangles. Let P be the planar cubic map dual to this boundary. The remaining g face pairs supply the vertex pairing of P; their affine gluing maps supply the three-halfedge bijections. This uses the original tetrahedra, including for generalized triangulations with self-identifications.

The alternating circuits are the actual primal edge cycles: follow a boundary edge of B, cross a paired face, and continue around the same primal edge. Every edge of a stacked ball meets its boundary, so every edge cycle is present. In the dual handle decomposition the tetrahedral zero-handles and the tree one-handles combine into one ball. Non-tree faces give the g remaining one-handles, primal edges give the β two-handles, and primal vertices give the three-handles. Thus W is T with disjoint open vertex balls removed. For V vertices there are N+V β curves and V boundary spheres.

Every sphere input therefore has rank A=g and full normal generation. There is no one-vertex assumption. For a face-paired pseudomanifold one must instead use the manifold obtained by truncating its vertices: coning a positive-genus link can change the fundamental group.

## Reconstruction and multiplicity

On native inputs P determines B uniquely. Recover its boundary by planar duality; the four-cliques of the boundary one-skeleton are precisely its tetrahedra. This follows inductively because stacking adds one new vertex with three old neighbours and precisely one new four-clique. The paired map then specifies every remaining triangle identification. Thus it recovers T and the chosen dual tree. Distinct unlabelled inputs cannot give the same rooted record, proving S_N≤P_{N+1}.

The general tree-and-boundary-pairing description is classical: [Benedetti–Ziegler, p. 207](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6738-11511_2011_Article_62.pdf#page=3). Uniqueness of the stacked ball is [Budd–Lionni, Lemma 2](https://arxiv.org/pdf/2203.16105#page=15). Neither the locally constructible restriction nor the triple-tree restriction is imposed here.

Let A_N count native rooted records whose actual β words normally generate F_{N+1}. Then

\[
 S_N\le A_N\le12(N+1)\binom{2N}{N-1}S_N
              \le24N\binom{2N}{N-1}S_N.
\]

There are at most binom(2N,N−1) dual spanning trees, 6(N+1) root darts, and two orientations. Automorphisms only reduce the number of records. The same-size sandwich uses generalized triangulations on both sides. If S_N is restricted to simplicial inputs, impose that restriction on the reconstructed records as well.

There are exponentially many rooted stacked boundary maps, for example by their plane tetrahedron-tree encoding. Hence exponential growth of S_N is equivalent to a uniform bound C^g on the successful pairings over **each fixed rooted stacked planar map P**. This is an equivalent target, not a proof of that bound.

Let f(P) count successful pairings on a fixed rooted chart, and F_g be its maximum over stacked charts with 2g vertices. The bounds above and the exponential number of charts give constants c,C>1 such that

\[
                   c^{-N}S_N\le F_{N+1}\le C^N S_N.
\]

Thus a superexponential successful family on even one chart at each size in a sequence would prove superexponential sphere growth. Conversely, superexponential sphere growth forces some sequence of fixed supports to attain it up to exponential factors. This also retains intermediate superexponential scales.

## Ordinary four-valent surface maps

The pairings can be incorporated into the surface itself. On Σ retain α∪β as a connected cellular four-valent map D. It has

\[
 \operatorname{genus}(\Sigma)=g,\qquad
 |V(D)|=3g,\quad |E(D)|=6g,\quad |F(D)|=g+2.
\]

Distinguish the two curve families by red and blue edges, alternating at each crossing. These are auxiliary markings, not vertex colours of tetrahedra. Each red circuit has three crossings; the red curves form a complete cut system. Cutting and capping along red recovers the stacked boundary sphere on native inputs. Cutting and capping along blue gives the possibly disconnected collection of vertex-link spheres. The larger rank-g class also has spherical blue compression, by the boundary-genus argument above.

Conversely, cut such a two-family map along red and cap the holes, contracting each cap to a cubic vertex. This recovers the planar P, its vertex pairing, and every local bijection. Root D at an oriented blue edge to match a dart of P. Thus this is exactly the same data expressed as ordinary surface maps. Their genus is N+1; the identifications are retained in their topology.

There is also a disconnected starting-map description: take N disjoint planar K₄ maps, dual to the tetrahedral boundaries, and sew all 2N face pairs. The connected sewn surface has genus N+1 and 6N crossings. Red compression gives N tetrahedral boundary spheres; blue compression gives the vertex links. A dual spanning tree merges these N planar charts into the single chart above and removes 3(N−1) crossings. Disconnected surface maps are therefore permissible, but unnecessary for coverage.

## The remaining count

For a fixed rooted plane map P the untested pairing count is exactly

\[
                         3^g(2g-1)!!
                   =\exp(g\log g+O(g)).
\]

The underlying planar maps number exponentially; this pairing factor must still be controlled. Counting only P, or only the vertex-link spheres, omits data needed to reconstruct T. An exponential bound for P_g would suffice, but P_g includes nonspherical homology spheres. A superexponential lower bound for this enlargement would not establish superexponential growth for S³.

A small example separates the conditions. Take the planar theta graph (g=1), with physical edges numbered 1,2,3. Its opposite vertex rotations make the allowed mate permutations id, (123), and (132). Orienting its strands consistently gives one word x^ℓ for each mate-permutation cycle of length ℓ. The identity gives x,x,x and the other two give x³. All have full mod-two rank and spherical compressed boundary; their capped groups are respectively trivial and C₃. This example lies in the enlarged class, not the stacked class, which starts at g=2. More generally spherical compression on both sides permits all closed orientable three-manifolds; normal generation is the additional sphere condition.

The existing [three-entry matrix theorem](three-entry-tree-pivots.md) and [mod-two pairing decoder](cubic-spot-pairing-count.md) give

\[
                      P_g\le C^g(g+1)^{12g/25}.
\]

There is one planar chart, g unknown pairs, and a rank-g matrix with at most three nonzero entries per row. The β lengths are unrestricted. A bounded-block minor forces at least 13g/25 pairs; specifying the remainder costs (g+1)^{12g/25}, and decoding the forced pairs costs exponentially many choices. This is weaker, after g=N+1, than the project's original-size bound C^N N^{6N/19}. It is an evaluated bound for this particular enlarged map class, not an improvement of the sphere bound.

The next task is to count successful pairings uniformly over the stacked planar supports using full normal generation, or to establish a useful stronger overcount. A superexponential construction of successful pairings remains another possible outcome. Any restricted map class proposed for the upper bound must cover every sphere or come with a proved encoding and controlled inverse multiplicity.

A first [nonabelian exclusion](native-return-normal-rank.md) is now proved. Delete one actual return and keep all the others. If the resulting partial group surjects onto a free product of three nontrivial finite cyclic groups, or two nontrivial left-orderable groups, no choice of one last word can normally generate it. The note gives actual integral-homology-sphere diagrams rejected by these tests. Their frequency among paired maps is not yet bounded, so this is a further necessary condition rather than a new enumeration estimate.

## Growth of the rank-conditioned map class

Let \(H_n\) count unlabelled generalized triangulations of all closed mod-two homology 3-spheres with \(n\) tetrahedra. Let \(Q_g\) count the rooted paired planar maps whose actual return words normally generate \(F_g\), allowing every connected planar cubic map as the initial chart. For \(g\ge2\),
\[
        H_{g-1}\le P_g\le48g\,H_{2g},\qquad
        S_{g-1}\le Q_g\le48g\,S_{2g}.
\]
The lower bounds use the native stacked maps. Every closed mod-two homology 3-sphere is orientable since its orientation character lies in \(H^1(M;\mathbb F_2)=0\).

For the upper bounds, take the planar dual of the input map on its sphere. This is a generalized triangulation \(L\) of the sphere by \(2g\) abstract triangles. Loops and parallel edges of the map give ordinary side occurrences of these triangles. Cone \(L\) from one new vertex \(v\), producing a triangulated ball with \(2g\) tetrahedra. Identify the base triangles using the input mates and their orientation-reversing side bijections. The apex link is still \(L\), since all gluings added in this step are on the base. Truncating the images of the base vertices gives the manifold \(W\) described above. Indeed, in the dual handle decomposition of this single ball with boundary triangles paired, the interior supplies one zero-handle, each pair of identified triangle interiors supplies a one-handle, and each circuit of boundary edge sectors supplies the two-handle attached along its actual blue curve. This description uses the boundary incidences of the ball and allows repeated edge occurrences. The components of the remaining boundary are exactly the links of the images of the base vertices. The rank condition makes all these links spheres, so the face table itself triangulates the capped mod-two homology sphere. Under full normal generation it triangulates \(S^3\).

Every tetrahedron has precisely one corner at \(v\). Thus an unmarked output has at most four candidate apex vertices, by counting the four corners in any one tetrahedron. On specifying \(v\), its link recovers \(L\) and its planar dual. Each link triangle corresponds canonically to the face opposite \(v\) in the same tetrahedron, corner for corner. The face gluings on these opposite faces recover every mate and every side bijection. Two surface orientations and \(6g\) root darts give the factor \(4\cdot2\cdot6g=48g\). In particular, the exponential upper-bound problem for \(P_g\) is equivalent to the triangulation problem for mod-two homology 3-spheres. The corresponding problem for \(Q_g\) is equivalent to the one for \(S^3\). Adiprasito, Lackenby, Souto and Yashfe compare the fixed-field manifold count with a short-cycle graph count. [Problem 3 and Theorem 4](https://arxiv.org/abs/2509.06275)

The unrestricted lengths of the blue circuits affect neither construction nor the \(12g/25\) exponent above. For the latter, choose \(g\) independent blue columns and apply the row-three theorem. At each open spot temporarily pair ends of the same blue circuit until only its parity remains. A port then has at most three exposed ends. On the witness columns of a last surviving diagonal block of order \(j\le1024\), all exposed ends lie among its \(2j\) spots. In any component of their endpoint partnership graph the two membership indicators of each true pair coincide, since their differences annihilate the invertible block over \(\mathbb F_2\). Each such pair has distance at most \(2j-1\). Installing one mate alters a bounded number of endpoint partnerships regardless of the lengths of the intervening paths. This gives the bounded-distance queue its linear bit cost without recording the names, lengths or ordering of the blue circuits. [Parity port reconstruction](cubic-spot-pairing-count.md#recording-and-recovering-the-pairs) · [Radius 2047 and arbitrary circuit lengths](tangle-meridian-port-count.md)


## Subsequent results on the successful pairings

The [short-return count](short-blue-return-rank.md) replaces the number of omitted long columns by their cycle rank in the blue graph, giving C^g(g+1)^{min(u,(3g+4v)/7,12g/25)} when λ₂≤u and λ₃≤v. Actual short words also give a Heegaard genus bound, and the [short-forest algorithm](short-return-recognition.md) provides linear recognition for raw λ₂≤1 and polynomial recognition at each fixed raw λ₂. An explicit recoverable layered construction shows that linear parity λ₃ for every dual tree still carries the full sphere-counting problem.

Deleting arbitrary actual returns gives [spatial-graph-exterior restrictions on every free factor](native-multiple-return-exteriors.md). They refine the one-return exclusion beyond homology. There are also [sharp counts over specified physical records and estimates without specifying those records](omitted-returns-on-a-fixed-map.md). The open step is still the number of successful complete pairings on each fixed support, particularly in the linear-cycle-rank range; none of these results discards the matching data.


The [Hamiltonian subdivision construction](dual-hamiltonian-subdivision.md) further restricts the sufficient native supports to paths of tetrahedra: the boundary dual has cutwidth at most four, before mates are added. This still covers every sphere with a linear size change and explicit inverse. For these pairings the success condition remains full normal generation. The [all-proper-exterior counterexample](poincare-600-cell-proper-returns.md), [fixed-knot counting transfer](fixed-knot-sphere-count.md), [exact nilpotent laws](marked-return-nilpotent-laws.md) and [selection-cost obstruction](limits-of-return-family-selection.md) state what the currently available relaxations and decoders do and do not control. A nonsphere passing a relaxation does not invalidate it as an upper-count enlargement.
