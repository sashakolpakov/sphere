# Subgroup counts for the planar tetrahedron blocks

Use the finite set of distinct unmarked triangle-group actions in the [native block construction](positive-origami-sphere-transfer.md#the-triangle-group-block-at-one-tetrahedron). This gives at most 64 types. They have degrees 8, 9 or 10, planar capped surfaces, four boundary components of degree three, and two, three or four boundary components of degree two. The finite quotient and HNN extension constructed there put all these actions in one fixed virtually free group. No normality condition is imposed on the subgroups counted here.

For each type \(\tau\), let \(s_\tau\) be its degree and \(u_\tau\) the order of its permutation automorphism group. Fix an inventory \(\mathbf n=(n_\tau)\), and set
\[
 B=\sum n_\tau,\qquad m=\sum s_\tau n_\tau=6B+2k.
\]
An inventory is admissible when the total cycle profiles of the two triangle generators \(a,b\) agree. Each side then has \(2B\) three-cycles and \(k\) two-cycles, where \(B\le k\le2B\). The two opposite degree-nine profiles must occur equally often. Distinct block types can have the same profiles.

## Exact counts and their normalization

On a fixed numbered inventory, an intertwiner \(xax^{-1}=b\) pairs cycles of equal length and chooses an offset at each pair. Hence the exact number is
\[
 L(\mathbf n)=2^k k!\,3^{2B}(2B)!.
\]
The number of labelled actions divided by \(m!\) is
\[
 M(\mathbf n)=\frac{2^k k!\,3^{2B}(2B)!}
 {\prod_\tau u_\tau^{n_\tau}n_\tau!}. \tag{1}
\]
Indeed \(m!/\prod u_\tau^{n_\tau}n_\tau!\) counts the labelled disjoint unions of the prescribed base actions. The denominator removes permutations of identical blocks and their internal automorphisms. Their names are not additional enrichment choices.

This is the representation-type and edge-intertwiner method for graphs of finite groups. Schlage-Puchta's Theorem 3 optimizes compatible multiplicities to obtain unrestricted factorial growth coefficients. We retain our prescribed types and the exact automorphism orders, which need not equal orbit degrees. That unrestricted optimization does not impose sphere topology. [Schlage-Puchta, Theorem 3 and §2](https://arxiv.org/pdf/1105.1297#page=4)

As a formal multivariate series, let \(Z=1+\sum_{\mathbf n\ne0}M(\mathbf n)\mathbf z^{\mathbf n}\), summing admissible inventories. The coefficient of inventory \(\mathbf n\) in
\[
 \left(\sum_\tau s_\tau z_\tau\frac{\partial}{\partial z_\tau}\right)\log Z \tag{2}
\]
counts actual index-\(m\) subgroups. The logarithm extracts connected actions; an action with automorphism group of order \(v\) contributes \(m/v\), its number of rooted isomorphism classes.

## Uniform connectedness and growth

The degree-three attachments alone connect all blocks with probability \(1-O(B^{-1})\), uniformly over admissible inventories. Every block has four such boundary circles in total. An isolated set of \(s\) blocks must have equally many outgoing and incoming circles, hence \(2s\) of each. If this balance holds, its isolation probability under a uniform matching is \(\binom{2B}{2s}^{-1}\); otherwise it is zero. A disconnected graph has a component with at most \(B/2\) blocks. Its probability is therefore at most
\[
 \sum_{s=1}^{\lfloor B/2\rfloor}\frac{\binom Bs}{\binom{2B}{2s}}
 \le\sum_{s=1}^{\lfloor B/2\rfloor}\binom Bs^{-1}=O(B^{-1}).
\]
The middle inequality follows from \(\binom{2B}{2s}\ge\binom Bs^2\). Offsets do not affect connectivity, and degree-two attachments cannot disconnect the graph. Thus the rooted subgroup count for this inventory is
\[
 (1-O(B^{-1}))\,mM(\mathbf n). \tag{3}
\]
This probability is unconditioned. It does not justify discarding actions whose degree-three attachment graph is disconnected when imposing the much rarer sphere condition.

Stirling's formula gives, uniformly over the inventories,
\[
 \log M(\mathbf n)=(B+k)\log B+O(B). \tag{4}
\]
Here \(\sum n_\tau\log n_\tau=B\log B+O(B)\) for a fixed finite type set, and bounded local automorphism orders contribute only \(O(B)\).

## The sphere probability that remains to be estimated

Let \(p(\mathbf n)\) be the fraction of these intertwiners whose entire action is connected and whose compact manifold becomes \(S^3\) after capping its spherical boundary components. Equivalently require connectivity and normal generation by the actual horizontal returns of \(F_{B+k+1}\). Planarity ensures that the vertical and commutator returns kill every vertex and edge group; the graph has \(B\) vertices and \(2B+k\) edges. The horizontal words depend on the full attachment, not merely on cycle counts.

The exact number of actual sphere subgroups with this inventory is
\[
 d_{\rm sph}(\mathbf n)=mM(\mathbf n)p(\mathbf n). \tag{5}
\]
The linear forward and reverse transfers in the positive-diagram note make exponential boundedness of these counts equivalent to exponential boundedness of all uncoloured sphere triangulations. There are polynomially many inventories of each degree, and \(8B\le m\le10B\). The exponential conjecture is therefore equivalent to
\[
 p(\mathbf n)\le e^{CB}B^{-(B+k)} \tag{6}
\]
for one absolute constant \(C\), uniformly over admissible inventories. Conversely, for any fixed \(\eta>0\), a lower estimate
\[
 p(\mathbf n)\ge e^{-CB}B^{-(B+k)+\eta B} \tag{7}
\]
along inventories of unbounded size would yield a superexponential sphere family. A more slowly growing excess over the exponent in (6) could also suffice. Neither (6) nor (7) is proved here.

The [Catalan theorem for degree-two re-pairings](positive-origami-sphere-transfer.md#re-pairing-all-degree-two-cuffs-of-a-native-diagram) rules out counting their \(k!\) possibilities as independent sphere enrichments while keeping the original degree-three attachments fixed. The next construction must retain enough freedom in those degree-three attachments together with the full normal-generation condition. Formulas (1)–(4) do not estimate that condition.

## Eliminating the degree-two contribution exactly

The [simultaneous attachment calculation](positive-origami-sphere-transfer.md#allowing-new-partners-at-the-length-three-cuffs) gives more than a conditional bound. Every connected degree-three pairing \(h\) restores a definite oriented \(B\)-tetrahedron table \(L_h\) by capping each separate degree-two spot and joining its two strand ends. Its vertex-truncated space is a compact orientable manifold, possibly with nonspherical boundary. Let \(\ell_e(h)\) count the cap arcs on the dual attaching circle of edge \(e\). These counts are even and sum to \(2k\). The exact number of sphere-producing degree-two completions is
\[
 {\bf1}_{|L_h|\cong S^3}\prod_e\operatorname{Cat}_{\ell_e(h)/2}.
\]
The effective group is the fundamental group of the vertex-truncated space, rather than that of a singular space obtained by coning arbitrary vertex links. Triviality forces spherical vertex links by duality and then gives \(S^3\) by Poincaré.

Write \(q(\mathbf n)\) for the fraction of all \(3^{2B}(2B)!\) degree-three pairings whose graph is connected and whose raw table is a sphere. Let \(p_3(\mathbf n)\) count complete sphere attachments with that connected degree-three graph, as a fraction of all \(L(\mathbf n)\) intertwiners. Since every Catalan product lies between one and \(4^k\),
\[
 \frac{q(\mathbf n)}{2^k k!}\le p_3(\mathbf n)
 \le\frac{4^k q(\mathbf n)}{2^k k!}. \tag{8}
\]
The native encoding of every sphere already has a connected degree-three graph. The forward and reverse counting transfers therefore hold for this restricted sector, independently of the rarity argument in (3). Using \(\log(2^k k!)=k\log B+O(B)\), the exponential sphere conjecture is equivalent also to
\[
 q(\mathbf n)\le e^{CB}B^{-B} \tag{9}
\]
uniformly over the inventories. A lower estimate \(q\ge e^{-CB}B^{-(1-\eta)B}\), with fixed \(\eta>0\), would disprove it. The exact degree-two sum removes an entire \(k!\) factor from the proposed enrichment; it supplies no estimate for (9). Simultaneously changing those attachments cannot turn a nonsphere connected raw table into a sphere.

## The exact weight of each tetrahedron table in a fixed inventory

Let \(c_p\) count blocks with \(p\) outgoing length-three cuffs. The native profiles give \(1\le p\le3\), and admissibility gives \(c_1=c_3=s\), \(c_2=B-2s\). For a connected raw table \(L\) with \(B\) coherently orientable tetrahedra, let \(D_L\) be its four-regular dual multigraph and let \(O_{\mathbf c}(D_L)\) count orientations with \(c_p\) vertices of outdegree \(p\) for each \(p\). A loop has two distinguishable face ends, so contributes two possible orientations. Let \(\operatorname{Aut}L\) be the full combinatorial automorphism group of the unoriented table. If \(S_B\) counts uncoloured \(B\)-tetrahedron sphere tables, then
\[
 q(\mathbf n)=
 \frac{2\prod_{p=1}^3 c_p!\, r_p^{c_p}}{3^{2B}(2B)!}
 \sum_{[L]:\,|L|\cong S^3}
 \frac{O_{\mathbf c}(D_L)}{|\operatorname{Aut}L|},
 \qquad r_p=\frac{12}{\binom4p}. \tag{10}
\]
The same formula with a restricted sum gives the probability of any isomorphism-invariant event on connected, coherently orientable raw tables.

To see the local correspondence, fix one oriented parameter tetrahedron for each indexed block. The separate caps restore the three original sites on each of its four faces. An outgoing-to-incoming identification permits all three bijections reversing the induced face orientations, each once. The original six edge directions determined the local block, but impose no further condition on this identification. For a specified \(L\), choose one of its two global orientations and a dual-edge orientation with the required outdegrees. Assign the numbered blocks to the tetrahedra in \(\prod c_p!\) ways. At each tetrahedron the even permutations act transitively on the \(p\)-subsets of its faces, giving \(r_p\) orientation-preserving charts taking the block's outgoing subset to the prescribed subset. Every face map now specifies one cyclic shift and recovers an indexed pairing. Two descriptions give the same pairing precisely when an automorphism of \(L\) carries one to the other. The action is free because a fixed description fixes every tetrahedron and its parameter chart. This proves (10), including the factor of two for the global orientations.

Every connected four-regular multigraph admits each required profile. Orient an Euler tour, choose any \(2s\) distinct vertices, and mark one visit to each of them on the cyclic tour. Reverse the directions on alternate intervals between successive marks. An interior visit retains one incoming and one outgoing end. At alternate marked visits the outdegree changes from two to one or to three. This also works when an interval contains a loop or another visit to a marked vertex. For \(s=0\) use the original tour. Thus \(1\le O_{\mathbf c}(D_L)\le4^B\), and every admissible inventory realizes every \(B\)-tetrahedron sphere at the same size. Since \(B!/3^B\le\prod c_p!\le B!\) and a connected table has at most \(24B\) automorphisms, (10) gives the uniform two-sided estimate
\[
 e^{-CB}B^{-B}S_B\ \le\ q(\mathbf n)\ \le\ e^{CB}B^{-B}S_B. \tag{11}
\]
In particular \(q\ge e^{-CB}B^{-B}\) for every admissible inventory. A sphere table at every size \(B\ge1\) is the join of the \(B\)-edge and one-edge triangulated circles. Formula (10) makes \(q\) depend on the inventory only through \(B,s\). Formula (11) shows that changing the inventory can change the probability by at most an exponential factor. The \(B!\) in its proof counts assignments of indexed blocks to existing tetrahedra.

For even \(B\), take equal numbers of the two opposite degree-nine profiles, giving \(c_2=0\). Every vertex must now have odd outdegree, and the sum of outdegrees forces equally many of degrees one and three. Reversing an edge toggles its endpoints' parities over \(\mathbb F_2\). The incidence map of a connected graph has image the even-weight vectors and rank \(B-1\), including when it has loops. The desired parities are attainable since \(B\) is even and the graph has \(2B\) edges. Consequently every connected \(D_L\) has exactly \(2^{B+1}\) allowed orientations.

Let \(Q_B(\mathcal E)\) be the probability of a connected event \(\mathcal E\) under uniform pairing of all \(4B\) indexed faces of oriented tetrahedra, with one of the three orientation-reversing affine face maps chosen uniformly at each pair. There are \(3^{2B}(4B-1)!!\) equiprobable tables. Each connected type \(L\) occurs \(2\cdot B!\cdot12^B/|\operatorname{Aut}L|\) times, by the same chart count without prescribed outgoing subsets. Substitution in (10) with \(r_1=r_3=3\) gives
\[
 q_{\rm odd}(\mathcal E)=
 \frac{2^{1-3B}\binom{4B}{2B}}{\binom{B}{B/2}}\ Q_B(\mathcal E)
 =\bigl(1+O(B^{-1})\bigr)Q_B(\mathcal E). \tag{12}
\]
The prefactor is independent of the event. Conditioned on connectedness, this fixed inventory and uniform orientable face pairing have exactly the same distribution on uncoloured raw tables, including for the sphere event.
