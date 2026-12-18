# A mixed-prime nilpotent sphere fibre is cyclic on one edge

Let K be the stabilizer of an admissible one-vertex sphere action of the tetrahedral mother Γ=A₄ ∗_{C₃} S₃, of size n₀ tetrahedra. Let H≤K be a finite-index stabilizer giving a sphere upstairs. Suppose the image P of K on X=H∖K is nilpotent, and at least two distinct primes divide the relative degree d. Then P is cyclic of order d, acts regularly, and exactly one of the n₀+1 physical edge returns of K acts nontrivially. That return is a full d-cycle. For any fixed d of this kind the specified rooted bottom chart therefore has at most n₀+1 possible sphere kernels. This assertion includes arbitrarily nonabelian candidate Sylow fibres; the conclusion rules them out in the mixed-prime case.

## Transitive returns force one vertex

Choose the physical returns wᵢ of b⁻¹t, oriented and based in K. Their number is n₀+1, equal to the free rank of K. Since Q(K)=1 their exponent vectors form an integral basis. In every finite p-group image of K their images generate: a proper subgroup is contained in a maximal subgroup of index p, whereas the exponent vectors span every elementary abelian quotient. In a nilpotent image they generate on every Sylow factor, hence generate the full product. Indeed a subgroup surjecting onto factors of pairwise coprime orders has order divisible by the product of all their orders.

The following observation applies to any intermediate fibre Y over this same base. If Q(L) is finite for its stabilizer L, all its vertex links are spheres by rational duality in the truncated chart. Each physical return wᵢ has one lifted edge per permutation cycle on Y. Consequently the number of upstairs vertices is

$$
             v_L= |Y| - \sum_i \operatorname{ind}(w_i |Y),
             \qquad \operatorname{ind}(s)=|Y|-\#\mathrm{cycles}(s).
$$

Indeed the upstairs edge count is the sum of the cycle counts, and is also n₀|Y|+v_L by the manifold Euler identity. If the return images act transitively, the sum of their indices is at least |Y|−1: join the sheets in each cycle by a path of length one less than that cycle. Their union is connected. It follows that v_L=1 and the sum equals |Y|−1. Each intermediate between H and K has finite Q(L) by the [forced-intermediate result](normal-generation-over-an-intermediate-flag-stabilizer.md). No constraint on the number of upstairs vertices was imposed.

## One full cycle controls the block systems

Under the transitive-return hypothesis of the preceding observation, take the product of all based return images in any fixed order. The product is a full cycle on Y. In fact express each cycle of length l as l−1 transpositions on its own letters, choosing a factorization of the given cycle. The complete list of transpositions connects Y and has exactly |Y|−1 terms, so its edge multigraph is a tree. Adding the terms in multiplication order, the next edge always joins distinct existing forest components. Inductively the running product has one cycle on each component, since multiplication by a transposition with ends in different cycles merges those cycles. The final product has just one cycle.

In particular, the relative deck group, the centralizer of the transitive monodromy group in the symmetric group on Y, is cyclic since it centralizes this full cycle. Every regular relative action under the hypothesis has cyclic image. The centre of the image is cyclic as well. Every block system is determined by its block size: for a regular cycle a block containing the origin is the unique subgroup of the cyclic coordinate group of that size. Thus every admitted successive index-p tower in a p-power fibre has a unique intermediate action at each degree. In particular a transitive exponent-p action of degree greater than p cannot belong to this class.

## The deficit identity on a cartesian product

Write the finite nilpotent image P as a product of Sylow subgroups. Its point stabilizer splits as the product of its intersections with those factors, since the prime-power parts of each element are powers of that element. Consequently X is the cartesian product of its transitive prime-power fibres. All nontrivial Sylow factors have nontrivial fibres since the P-action is faithful.

Choose two of these factors with fibres Y and Z. The projections to Y, Z and Y×Z all have finite residual group and transitive return images, so the preceding index formula holds in all three. Write αᵢ and βᵢ for the respective indices on Y and Z. In the product, an a-cycle paired with a b-cycle gives gcd(a,b) cycles. Here their lengths are coprime, giving the product index |Z|αᵢ+|Y|βᵢ−αᵢβᵢ. Comparing the three index sums gives

$$
       \sum_i \alpha_i\beta_i=(|Y|-1)(|Z|-1)
                       =\Big(\sum_i\alpha_i\Big)\Big(\sum_i\beta_i\Big).
$$

Thus αᵢβⱼ=0 whenever i differs from j. Both index lists have positive total, so they are supported on the same single return. Its index is maximal in each factor, hence it acts there as a full cycle. Pairwise application gives the same distinguished return for all primes. It is a full cycle on X, since its Sylow cycle lengths are coprime. The other returns act trivially, and all the returns together generate P. This proves that P is regular cyclic. In the integral return basis of the abelianization, one full generator and zero on all other coordinates specify a unique kernel of index d for each choice of distinguished return. Whether that candidate has Q(H)=1 still requires the full return test.

For a general cartesian product of two transitive relative fibres in which these three index equalities hold, the exact identity including common prime divisors is

$$
  \sum_{i\ne j}\alpha_i\beta_j
   =\sum_i\sum_{U,V}(\gcd(|U|,|V|)-1).
$$

The inner sum is over ordered pairs consisting of one cycle U of wᵢ on Y and one cycle V on Z. In particular the left-hand side is at most Σᵢ αᵢβᵢ, by bounding each summand by (|U|−1)(|V|−1). This necessary condition concerns a product action on the entire cartesian product rather than an arbitrary invariant subset.

## Coprime cycle lengths without nilpotence

Suppose now the base and the source are both one-vertex spheres. Every intermediate action L between K and H has one vertex by surjectivity on vertex corners, as well as finite Q(L). The three index equalities for a cartesian decomposition Y×Z therefore hold without a return generation hypothesis. If at each return every cycle length on Y is coprime to every cycle length on Z, the same comparison forces one full cycle on the product and all other returns trivial. In particular the statement applies when the two restricted return orders are coprime at every slot. The map from the fibre to Y×Z must be a bijection.

For clarity, uniform cycle lengths force normality here independently of the structure of the fibre image. Suppose each wᵢ has constant cycle length lᵢ on the fibre, allowing this length to depend on i. Then every conjugate in K of wᵢ raised to lᵢ belongs to H. Up to conjugation in H these are exactly the based first returns in H, since all sheets use this same exponent. Hence R(H) equals the normal closure in K of the wᵢ raised to lᵢ. For a sphere H=R(H), so H is normal in K. With one full cycle and every remaining return trivial the action is regular and an element has order the full degree, which makes the image cyclic. This proves cyclic regularity for the preceding coprime-cycle product even if its image was not assumed solvable.

There is a numerical variant if the source has at most V vertices. Write v_Y,v_Z,v_X for the respective vertex counts. When the pairwise cycle lengths are coprime, the Euler computations give Σᵢ≠ⱼ αᵢβⱼ=v_Y v_Z−v_X≤V²−1. If both |Y|−v_Y and |Z|−v_Z exceed V²−1, the two nonzero index lists must again be supported at the same single return. For example if α has at least two positive entries, then Σᵢ≠ⱼ αᵢ is at least one for each j, and the double sum is at least |Z|−v_Z. A single remaining slot can have more than one cycle in the multiple-vertex case.
