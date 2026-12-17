# Two short families of curves in a signed wheel

In the shifted free-word construction one can choose the sign separately on each generator. In the examples below this puts two perfect matchings on **different individual disks**. When the matchings coincide algebraically the two complete geometric families can coexist. The second family changes the boundary even though its words have already become trivial.

Use the [split ternary square table](splitting-a-ternary-return-cycle-exposes-two-permutation-orders.md) with \(2g\) sites, denoted \(E_i=2i\) and \(O_i=2i+1\). Write \(C(i)=i+1\pmod g\). Choose permutations \(p,q\) and use
\[
           \sigma(E_i)=E_{pi},\qquad \sigma(O_i)=O_{qi}.
\]
Send even free generators to \(a\), odd free generators to \(a^{-1}\), and gauge the outgoing pole by \(a\). Every edge word is now empty, \(a^{-1}\), or \(a^{-2}\). The even positive native edges remain uncut; their two original numerical pole registers show the even permutation even when the large root edge itself is cut. In more detail, the occurrences of the positive edge indexed by \(A_{a_{E_i}}^0\) under the generator change remain at their original ends. The outgoing and incoming square corners each meet their own large-root segment at the same old pole, so the old cyclic root-port order can be read at either endpoint. Rooting and the finite set of native field and corner roles recover the two addresses up to a common cyclic origin.

Pair inverse occurrences in every square according to its role and the parity of its address. The [reproducible checker](verify_signed_wheel_meridians.py) specifies the two finite tables and constructs the ribbon graphs of the [actual cut and its ball caps](cutting-a-free-square-table-by-injective-rose-words.md). The intended two comparison families on separate large disks have the following pairs of surviving signed edge values:
\[
       E_i, O_{pi},\qquad E_i, O_{q^{-1}C^{-1}i}.
\]
Here equality in a based free group is imposed by a loop with the two inverse signed values in order, or their inverse in the reverse orientation. These formulas describe the tested certificates. The code computes the group of the capped square fragments, obtains its generator images through the actual Tietze isomorphism, and checks the comparisons against those images.

Take \(q=C^{-1}p^{-1}\). The displayed pairs agree for every \(i\). For each of the three permutations below the cut fibre is one planar surface with \(28g+1\) cuffs. After attaching both ball caps, the square fragments give a free group of rank \(2g-1\). The following are counts in the material boundary ribbon, before any caps on the sphere boundary components.

| \(p\) in image order | Rank after first batch | Positive-genus boundary after first batch | Boundary after both batches |
|---|---:|---:|---:|
| 2,0,3,1 | 3 | one genus-3 component | 114 spheres |
| 2,5,4,0,1,3 | 5 | one genus-5 component | 170 spheres |
| 2,5,4,0,1,6,3 | 6 | one genus-6 component | 198 spheres |

Every comparison uses four bands, with endpoints separated by four angular slots on its one large disk. Its three intermediate disks are private. The program sews all \(2g\) curves in the actual corner rotation, carrying the old dart numbers through the previous cuts. Each of the first \(g\) words eliminates a distinct free generator. Every second-batch word is then freely trivial. Capping the second batch closes the positive-genus boundary, leaving the rank-\(g-1\) free group. Thus a second short equation can be the boundary of a nonseparating meridian even when its location is independent of the first one. The census verifies these particular patterns and gives physical input for a search for dual curves. It does not give an asymptotic length bound for the dual curves.

For comparison, in the other alignment \(q=p^{-1}\) the two matchings together impose equality along the full cyclic successor on the even indices. If both sets of curves can be realized for such an input, the free group vanishes. The two displayed algebraic permutations alone do not establish that the second set simultaneously embeds.
