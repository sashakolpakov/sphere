# Products of two prefix potentials at four intermediate stages

Use the [six positive cycle families](two-intermediate-stages-per-page-in-the-alternating-clock.md) on the original n sites. Write P for the moving multiplier, K for the fixed full cycle, and assume both P and PK are full. Take two chains from 1 to K with intermediate stages Aⱼ,Cⱼ in that order (j = 1,2). Put Dⱼ = K⁻¹Cⱼ. Suppose Aⱼ⁻¹ is a transposition prefix of P and Dⱼ⁻¹ is a transposition prefix of PK. In each case the intermediate stage, read from its adjacent full endpoint, then consists entirely of splits.

Write β(i) for the orbit of i under A₁,A₂ and δ(i) for its orbit under D₁,D₂. Take one letter U per β-class, one V per δ-class, and normalize one U and one V to the identity. Form two lists of ordered pairs of classes indexed by the sheets,
```
E(i) = (β(i), δ(i)),           F(j) = (β(j), δ(K⁻¹j)).
```
Use the word L(b,d) = U_b V_d⁻¹ for each distinct pair. The entire group of the six positive systems has the presentation
```
                     L(E(Pj)) = L(F(j))     for all j.
```
The order of the two factors in L matters.

Indeed, on the single P-cycle a positive cycle word is equivalent to expressing the letter at i as U(P⁻¹i)⁻¹U(i) with one normalized running prefix. For a split-only path from P to PA, the words at the last stage impose exactly U(i)=U(Ai). To see this, every earlier layer follows from the last by joining its split daughters. Right multiplication by a transposition (i j) adds one daughter from the first cut to the second. Its word is U(i)⁻¹U(j) after the previously imposed identifications: a letter reached at PE(l) then contributes U(l)⁻¹U(PE(l)) because U is constant on cycles of the previous transposition product E. A shortest factorization of A connects precisely its cycle classes. This proves the assertion inductively. [Split-run prefix calculation](two-adaptive-geodesics-certify-every-permutation.md#a-block-with-two-different-splitting-runs)

Consequently the P,PA₁,PA₂ layers give exactly the first potential system, with Xᵢ = U_{β(P⁻¹i)}⁻¹U_{β(i)}. Apply the same argument from the other end, using PKDⱼ = PCⱼ. This gives Xᵢ = V_{δ(K⁻¹P⁻¹i)}⁻¹V_{δ(i)}. Equating the two readings and eliminating X gives the claimed pair relations.

Here is one sufficient test using products. Make an undirected graph on the distinct pairs in E and F, joining E(Pj) to F(j) for each j. Make a second, bipartite graph on the β and δ classes, joining b to d whenever the pair (b,d) occurs. If both graphs are connected, the full quotient is trivial. Indeed every pair word L has one common value by the first graph. Two incident edges in the second graph now equate their two U letters or their two V letters by cancellation. Connectivity and the two normalizations kill all letters.

There is a stronger finite cancellation test when the first graph disconnects. Give each of its components one auxiliary letter W and write U_b = W V_d for each type (b,d) with its assigned W. Whenever two such equations agree in two of the three entries, identify the third entries. Repeat after each identification. If this process identifies all U letters and all V letters within their respective sets, the original group is trivial. The equations preserve this inference in a free nonabelian group, and introducing the W letters is a Tietze extension since each occurs on at least one type. Thus the finite test gives certificates even when individual edge letters are not forced at the two full endpoints separately.

## Inventory of sharp split-only batches

A limitation on one subclass of adaptive schedules can be proved by encoding in the unknown P-order. Suppose 1 to K is divided into k successive blocks with displacements Hⱼ of additive transposition length, so the product H₁⋯Hₖ is K. Write Pⱼ for the full circle just before block j. Suppose this block uses the two-midpoint certificate of the split-run calculation: Uⱼ and Wⱼ both lie on a shortest path from 1 to Hⱼ, both split only when applied to Pⱼ, their lengths sum to |Hⱼ|, and their combined orbits are the Hⱼ-cycles. The circle after the block is PⱼHⱼ and is full. The choices of every block and midpoint may depend on P. Even so, the number of P admitting such a schedule is at most
```
                         exp(O(n log(k+1))).
```
Number the sheets temporarily in their initial P-order. No description of P is needed in these temporary coordinates. For each j record the set Sⱼ moved by Hⱼ. Since |Sⱼ| ≤ 2|Hⱼ|, their total size is at most 2(n−1). The binary n-by-k incidence array has at most 2n marked positions, hence costs O(n log(k+1)) bits by the binomial bound (or O(n) for k ≤ 2). Both midpoints are supported on Sⱼ. They are oriented noncrossing partitions in its current Pⱼ-order by the split-only assumption. Their descriptions over all blocks cost O(n) further bits.

It remains to encode Hⱼ on these named temporary sites. On each nontrivial combined orbit of Uⱼ,Wⱼ of size h, their transposition forests connect the orbit. Their lengths therefore sum to at least h−1 there. Summing over orbits gives equality by the hypotheses, so their two forests together make a tree on each orbit. It follows that Uⱼ⁻¹Wⱼ is a full cycle there, since its ordered h−1 transpositions merge along that tree. On the same orbit the distances from Hⱼ to the two midpoints add to h−1 since both are prefixes of Hⱼ. Thus Hⱼ lies on a transposition geodesic between Uⱼ and Wⱼ. There are at most Catₕ possible intermediate permutations on this orbit by the noncrossing interval of the full difference Uⱼ⁻¹Wⱼ. Record the choice, at total further cost O(Σ|Sⱼ|). This decodes Hⱼ and updates the circle before reading the next block. At the end the reconstructed product is K in temporary coordinates. As K is a known named full cycle, one choice of origin recovers all original labels.

This inventory permits repeated pivots and arbitrarily large blocks. In particular the sharp split-only schedule itself admits exp(o(n log n)) full-circle permutations whenever k is subpolynomial in n. The product-of-potentials test above also handles chains whose two interior stages do not terminate together at a full circle.
