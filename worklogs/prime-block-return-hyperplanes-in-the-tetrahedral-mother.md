# Prime block returns and their hyperplanes

Use Γ = A₄ ∗_{C₃} S₃, with edge word b⁻¹t. Let K be an admissible flag stabilizer on 12n flags. It is free of rank r=n+1. Write w₁,…,wₘ for its based physical edge returns, one per unoriented tetrahedral edge. Conjugacy and orientation choices are immaterial below. Write Q(K) for the quotient by their normal closure. Kernels H of nonzero characters χ:K→C_p give the rooted normal prime-index lifts for a fixed rooted base, with scalar multiples defining the same kernel. These lifts are admissible since K is. [Mother and return coordinates](mother-group-permutation-coordinates.md) · [Forced subgroup for finite sphere lifts](normal-generation-over-an-intermediate-flag-stabilizer.md)

## Exact cyclic test in characteristic p

Let vⱼ be the exponent vector of wⱼ in H₁(K;F_p). Call a return unbranched when χ(vⱼ)=0, and let U be the span of those rows. If at least one return branches, then

$$
 \dim_{\mathbf F_p}H_1(Q(H);\mathbf F_p)_{C_p}=r-1-\dim U.
$$

The subscript denotes coinvariants for conjugation by K/H. In particular H₁(Q(H);F_p) vanishes exactly when U=ker χ. If the residual return quotient is independently known to be free, or a finite p-group, this is also exactly the triviality test for Q(H). Every nontrivial finitely generated free group or finite p-group surjects onto C_p.

To prove the formula, use a rose basis x₀,…,x_{r−1} in which χ(x₀)=1 and χ(xᵢ)=0 for i>0. Rescale the target on a nonzero basis value and multiply the other basis elements by powers of x₀ to arrange this. Over A=F_p[T]/((T−1)^p), the lifted edge chain group is Aʳ and its boundary sends e₀ to T−1 and eᵢ to zero for i>0. With D=1+T+⋯+T^{p−1}=(T−1)^{p−1}, its cycle module is F_p D e₀ ⊕ A^{r−1}. The upstairs first returns over an unbranched w are its p lifted translates. In the coinvariants of the cycle module the last r−1 coordinates of their row are just the ordinary last r−1 exponents of w. A return w of nonzero voltage gives a full lift of wᵖ. Its chain equals D times the chain of the path w, since the p consecutive translates visit every sheet. Thus its last r−1 coordinates vanish in coinvariants and its first coordinate is χ(w)D e₀. Every branched return kills that same line. The remaining ordinary coordinates of the unbranched returns have rank dim U. Taking the quotient commutes with passing to coinvariants. Finally any A-module M with zero coinvariants obeys M=(T−1)M=(T−1)^pM=0. This proves the test on the full first homology module.

In particular if Q(K) has trivial first homology over F_p, every nonzero χ branches and the projective characters passing the test correspond exactly to hyperplane flats of the represented return matroid. In the flag chart suppose the capped base is a closed mod-p homology sphere. Then these kernels correspond exactly to the unoriented simple cycles in the primal edge multigraph, including loops and two-edge circuits. Indeed the dual cellular boundary from edge faces is the based exponent matrix after contracting a dual spanning tree. It is onto, and H₂=0 shows its kernel consists of the boundaries of the dual vertex three-cells, the cut space of the primal graph. Consequently character value vectors (χ(vⱼ)) identify with its circulation space. The hyperplane condition says exactly that this is a support-minimal nonzero circulation up to scalar. Each such support is a simple cycle: a nonzero circulation support has no degree-one vertex, so contains a cycle whose elementary circulation has support inside it, and the space on a simple cycle has dimension one. The criterion here is exact for the mod-p homology test; nonabelian normal generation can impose further restrictions.

## Towers in an actual sphere action

Fix an admissible rooted bottom chart K₀ of n₀ tetrahedra. Suppose its lift H is a sphere action on N tetrahedra with at most V true vertices. Suppose a chain to H has successive kernels of surjections to cyclic groups of prime order, possibly at different primes. Every transitive nilpotent relative fibre image permits such a chain: in a finite nilpotent group every proper subgroup is strictly smaller than its normalizer, and a subgroup of prime order in the normalizer quotient gives a one-step extension; iterate from the point stabilizer and take preimages. In a p-group the normalizer property follows by induction on the central quotient. The nilpotent case also follows by taking the direct product of Sylow factors and the corresponding point-stabilizer factors.

For an intermediate L with n tetrahedra, the [forced-subgroup lemma](normal-generation-over-an-intermediate-flag-stabilizer.md) gives H ≤ R(L) ≤ L and q=|Q(L)| finite. In the compact truncated complex of L the fundamental group is Q(L). Since it is finite, rational duality implies that its boundary surfaces are spheres. The R(L) refinement is the ordinary degree-q cover of this truncated complex: all lower attaching loops already act trivially on the q sheets. In particular each spherical boundary component lifts to q components. Each of these has at least one vertex link over it in the flag refinement H, by surjectivity on the corresponding link darts. If L has v vertices then qv≤V. Thus L is itself a closed manifold chart after capping, with m=n+v physical edge returns and r=n+1 free generators. This argument is also valid when an intermediate index-prime map branches.

For V=1 every intermediate has one vertex and Q(L)=1. Its primal graph has one vertex and n+1 loops. The exact cyclic test leaves only n+1 candidates for the next kernel, independently of the prime. Over any specified sequence of relative prime indices with partial products d₀=1,d₁,…,dₗ=k=N/n₀, the rooted sphere stabilizer count is at most

$$
                           \prod_{i=0}^{l-1}(n_0 d_i+1).
$$

For a nonabelian p-group fibre k=pˡ there is only one index sequence. In particular a fixed one-vertex bottom supplies at most exp(O((log(2+k))²)) one-vertex sphere lifts with p-group fibre, even allowing all such fibre images and all primes. Rooting only increases the bound on unmarked outputs.

More generally put a=V+⌊log₂ V⌋. At a branched prime step L→L' along a viable chain the coinvariant dimension t is at most log_p V, since |Q(L')|≤V. It follows that the number of branched returns is at most m−(r−1−t)=v+t≤a. For a specified branch support the possible projective characters annihilate U, whose codimension is t+1. Their number is at most (p^{t+1}−1)/(p−1)≤2V. This bound applies to a support admitting any viable extension, since its U depends only on that support. The possible unbranched kernels factor through Q(L), so there are at most V of them. Thus for any specified next prime the number of candidates is at most

$$
          V+2V\sum_{j=0}^{\min(a,n+v)}\binom{n+v}{j}.
$$


Across all sequences of relative prime steps with product k the resulting bound on logarithmic inventory over the fixed rooted base is

$$
 O\!\left(V\bigl(1+\log(1+N/V)\bigr)^2+
                  \log(2k)\log(2V)\right).
$$

For n≤V use n+v≤5n and the full binomial sum. These n sum to O(V) by doubling. For n>V the binomial sum costs O(V(1+log(n/V))) in the log, by the usual binomial tail bound, or by 2^{n+v} when a is at least half the number of returns. There are boundedly many levels per dyadic n/V range. The V-dependent prefactors cost O(log(2k)log(2V)). The number of index sequences with product k is at most O(k²), since the sum of the weights (product of indices)⁻² over all sequences of integers ≥2 is the convergent geometric series with ratio Σ_{j≥2} j⁻²<1. This proves the estimate before forgetting the base map or the chain. In particular V=o(N) gives subexponential inventory over a fixed bottom. If the bottom varies, its inventory must be included as well.

The [signed-chain verifier](verify_prime_block_return_hyperplanes.py) compares the formula with both the full lifted row rank and its cyclic coinvariants on actual face-pair tables at three primes. For mixed-prime nilpotent fibres over a one-vertex sphere, the [product index identity](mixed-prime-nilpotent-fibres-over-a-one-vertex-sphere.md) gives a stronger bound even without specifying V.

## Exact inventory of the modular proxy in p-power degree

Fix p and assume the rooted bottom is a one-vertex mod-p homology sphere. A one-vertex mod-p homology sphere can be used again as the bottom in the prime-step test: its r exponent rows are a basis in characteristic p. Each of its n+1 single-edge characters gives an actual index-p kernel with mod-p homology sphere output. The latter has spherical links by mod-p duality. Its n+1 downstairs return cycles lift to p(n+1)−(p−1) physical edges, so the new Euler vertex count is one. Consequently a tower with every stage passing this test has exactly n₀pⁱ+1 choices at stage i. The fibre image of the entire tower is a p-group; successive regular cyclic extensions embed it in an iterated wreath product of C_p by labelling each child set by the parent stabilizer's regular action.

Different such tower sequences have different rooted terminal stabilizers. The base return exponent vectors generate every elementary abelian p-quotient, so their images generate the fibre p-group by the maximal-subgroup criterion. The upper Euler vertex count of one gives Σ ind=k−1 for k=pᵃ. The [full-cycle lemma](mixed-prime-nilpotent-fibres-over-a-one-vertex-sphere.md#one-full-cycle-controls-the-block-systems) gives a k-cycle in the action. Its congruence blocks allow at most one intermediate action at each degree.

Conversely let the terminal kernel H have a p-group fibre and Q(H) of trivial mod-p first homology, without an assumption on the intermediate lifts. Mod-p duality implies all its links are spheres. The return images generate its transitive p-group, so their incidence graph is connected. The Euler identity therefore forces one vertex and total index k−1. The incidence graph with sheet nodes and separate cycle nodes for each return, including singleton cycles, is consequently a tree. For k>1 a central element of order p acts freely on the sheets. It acts on the tree and fixes a vertex, since a finite tree's centre is a vertex or an edge and the two node types cannot be interchanged. It fixes exactly one cycle node: the path between two fixed cycle nodes would contain a fixed sheet. All other cycle nodes lie in p-orbits and their sheets project to cycles of the same length on the central blocks. On the fixed cycle the central element is a rotation of order p, giving one projected cycle of length divided by p. Thus the quotient still has total index (k/p)−1 and transitive p-group image. Iterate to obtain a chain. Its reverse consists of normal prime-index steps: the subgroup of the point's block permutes the p points by maps commuting with that central p-cycle, so its action on them is regular cyclic. Exactly one downstairs physical return branches at each step, by the cycle-node computation. Starting with the original base, the test proved above gives one vertex and vanishing mod-p first homology at every stage. This converse uses no finite-group assumption on Q(H).

Hence the number of distinct rooted relative stabilizers of degree pᵃ with p-group image and trivial mod-p first homology is exactly
$$
                         \prod_{i=0}^{a-1}(n_0 p^i+1).
$$
Its logarithm is a log n₀ + a(a−1)log(p)/2 + O(1) uniformly for n₀≥1. This counts the actual modular condition; passing it does not certify the sphere subgroup identity H=R(H).
