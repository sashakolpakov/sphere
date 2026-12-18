# Two intermediate stages per page in the alternating clock

On n sites fix K(i) = i−1 modulo n. Choose any two chains in the transposition interval from 1 to K,
```
1 ≼ A₁ ≼ C₁ ≼ K,          1 ≼ A₂ ≼ C₂ ≼ K.
```
For an arbitrary permutation σ impose the positive cycle words of all six permutations
```
σ⁻¹,   σ⁻¹K,   σ⁻¹A₁,   σ⁻¹C₁,   σ⁻¹A₂,   σ⁻¹C₂.
```
This whole nonabelian presentation is a [four-comparison mother action](a-full-clock-for-the-unrestricted-nine-comparison-count.md) on 2n sheets, with a moving involution exchanging the two parity classes. The construction works when either chain contains repeated stages. The choices on the two chains can depend on σ. Thus any family of distinct σ certified by two pairs of stages gives at least that many numbered successes on 2n sheets. The [square-table transfer](five-block-imprimitive-lifts-of-the-four-positive-cycle-systems.md#a-direct-four-side-table) gives at least the number of successful σ divided by 192n as an unmarked sphere count at 8n tetrahedra.

Write the full clock as s = (O₀,N₀,O₁,N₁,…,Oₙ₋₁,Nₙ₋₁), and use rightmost-first function composition. For one chain (A,C) let the forward permutation q of its page send Oᵢ to N indexed by A(i) and Nⱼ to O indexed by C⁻¹(j). The moving matching p exchanges Oᵢ with N indexed by σ(i). The corresponding page generator in the inverse-page convention of the four-family action is q⁻¹.

In fact all forward page permutations which exchange the two parity classes arise this way. The restriction of q² to the O sites is C⁻¹A, so c(q)=c(C⁻¹A). The two restrictions of q⁻¹s are A⁻¹ and CK⁻¹. Writing |f| for transposition length in its own degree, this gives
```
|q| + |q⁻¹s| = n + |A⁻¹C| + |A| + |C⁻¹K|.
```
Since |s|=2n−1 and |K|=n−1, the geodesic condition for q is exactly the displayed chain condition.

Use the moving matching relations to write the letter at N indexed by σ(i) as the inverse of the letter at Oᵢ. On O sites the return pq is σ⁻¹A, giving the first positive family of its pair. On N sites it is σC⁻¹. Transport these latter indices back by σ⁻¹. Their letters are now negative and their traversal order is C⁻¹σ. Inverting each cycle word reverses its traversal and gives precisely the positive family for σ⁻¹C. For the clock s the same computation uses A=1 and C=K. These are all return words, proving the stated group equality.

Recording the numbered moving matching recovers σ without recording either auxiliary chain. The lower transfer allows the full list of noncrossing page pairs. Hence it applies even when two different input permutations use different stages. The number of literal layers, six, is independent of the lengths of the four intermediate permutations in transpositions. The [adaptive geodesic construction](two-adaptive-geodesics-certify-every-permutation.md) allows more retained stages and charges their selected words individually. Its arbitrary schedules do not by themselves give certificates using just the two stages per chain here.

## Folding a longer chain

For two parity-exchanging pages q = q(A,C) and q′ = q(A′,C′), their relative permutation preserves parity and has length |A⁻¹A′|+|C⁻¹C′|. The condition q ≼ q′ is therefore precisely
```
       |A′⁻¹A|+|A⁻¹C|+|C⁻¹C′| = |A′⁻¹C′|.
```
Since both endpoint pairs already belong to geodesics from 1 to K, this is equivalent to 1 ≼ A′ ≼ A ≼ C ≼ C′ ≼ K.

Consequently any chain with 2r intermediate stages folds into a chain with r intermediate stages on twice as many sheets. Pair the first with the last, the second with the penultimate, and continue. Start the folded chain at the innermost pair and proceed outwards. Use the same fold independently on the other chain and the same matching for the moving permutation. The preceding signed-word calculation then recovers every original intermediate stage, together with the common endpoints. To iterate in the same orientation, simultaneously reflect the enlarged cyclic order if necessary, turning the forward full cycle into the standard predecessor K at that degree.

For two input chains with at most k ≥ 1 intermediate stages apiece, repeat stages or endpoints to bring both to k′ = 2 raised to the ceiling of log₂(k). Iteration gives a native four-family action on k′n sheets with the same full group. Each fold stores the previous moving permutation in the matching independently of any stages, so the numbered final matching recovers the original σ. Thus M distinct σ certified with at most k such stages per chain give S at 4k′n tetrahedra at least M/(96k′n). In particular, exp(Ω(n log n)) certified σ with o(log n) full stages would suffice for a superexponential sphere bound.
