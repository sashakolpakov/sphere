# One fixed short return in full two-block wreath actions

Let \(K\) be the index-24 free subgroup of rank three in the oriented tetrahedral mother group. A native table with matchings \((1,a,u,v)\) is an action of \(K\) on the sheets, with the identity matching identifying its two shores. Equivalently use the free basis \((a,u^{-1}v,u)\). On two copies of a set of prime size \(p\), put
\[
 s_W(i,0)=(Wi,1),\qquad s_W(i,1)=(i,0).
\]
The full sphere counting problem admits the following family of epimorphisms of \(K\) onto \(S_p\wr C_2\):
\[
                      a=s_V,\qquad u^{-1}v=s_R,\qquad
                      u=(1,T^{-1}).
\]
Here \((1,T^{-1})\) acts only on block 1. The first two images are fixed on a template. Only \(T\in S_p\) varies, and the two fixed block exchanges agree pointwise on block 1. The fixed mixed return \(s_R\) has cycles of lengths **two, four and six**, with exactly one six-cycle. The subgroup on the two blocks is the *full* wreath product for every transitive old choice of \(T\).

The [previous two-block construction](two-return-stars-in-one-imprimitive-parent-suffice.md) already realized the full wreath image on rigid tree shores. Here the prime-block templates give the fixed short native mixed return, with subexponentially many choices of the two fixed permutations. The [separate perfect-matching construction](two-block-coset-actions-with-four-step-returns.md) makes *all* mixed returns length four and gives two connected planar marginals, with a possibly smaller image in its wreath overgroup.

## Doubling an arbitrary native table

Start with matchings \((1,A,U,B)\) on \(p\) sheets. Replace them on two blocks by
\[
             1,\quad a=s_A,\quad u=(1,U),\quad v=s_B .
\]
Each old orbit of \(\langle A,U\rangle\) gives one orbit of \(\langle a,u\rangle\) containing its two copies: \(a^2\) acts as \(A\) on both, \(u\) supplies \(U\) on block 1, and \(a\) joins the blocks. Likewise for the blue pair, since \(a^2,v^2\) restrict to \(A,B\). On an old orbit of size \(e\), the three cycle counts for the first lifted triple are \(c(A),e+c(U),c(A^{-1}U)\). For the second they are \(c(A),c(B),e+c(A^{-1}B)\). These follow from the flip squares and the fixed block; all counts are restricted to the appropriate orbit. Both triples preserve each component's Euler characteristic because its sheet count also increases by \(e\).

When these marginals are planar, their common disks correspond to the cycles of \(A\); the cycles of \(a\) index the exact same disks after doubling. Thus the bipartite incidence graph on the components of the two marginals, one edge per common disk, is identical. Its fundamental group is the free group remaining before the mixed words. A mixed step of the lifted return \(u^{-1}v\) sends \((i,0)\) to \((U^{-1}Bi,1)\) and \((i,1)\) to \((i,0)\). The first contributes the original pair of disk-edge crossings, the second crosses one disk and immediately crosses it back. Hence deleting the immediate backtracks gives exactly the old cyclic attaching words, also for disconnected marginals. The reduced groups agree. The [native six-return criterion](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) now gives sphericity in both directions: a sphere requires the two marginals planar in each component, after which the mixed words decide. The double uses \(4p\) tetrahedra.

## Choosing the fixed permutations and computing the image

Use the [one-permutation prime templates](one-free-permutation-in-prime-block-sphere-actions.md). Set \(m=12n\) and take the least prime \(p>m+6\), so \(4p<96n+48\). Their old rows are \((R,TV,1,T)\). Identify the white shore by the old matching \(T\) and order the colours so that
\[
                (1,A,U,B)=(1,V,T^{-1},T^{-1}R).
\]
Conjugating between the two named normalizations and permuting colour roles preserve the sphere. The doubled table in the headline follows. The old cycle type is \(R:3^1 2^{6n-1} 1^{p-m-1}\), so the fixed return \(s_R\) doubles each of those cycle lengths. The permutation \(R\) is odd. The initial \(V\) has \(6n\) transpositions, and the \(p-m-1\) insertions that lengthen its cycles are even in total, so \(V\) is even.

Write \(d=u^{-1}v\). Then \(a^{-1}d\) is the odd permutation \(V^{-1}R\) on block 0 alone. The block-preserving subgroup projects onto \(\langle R,V,T\rangle\) on block 0, since \(d^2,a^2,a u a^{-1}\) restrict there to \(R,V,T^{-1}\). Transitivity of this group implies it is \(S_p\) by the prime-degree argument using the 3-cycle \(R^2\) and the odd element \(R\). Conjugates of the single-block odd permutation under this projected group generate \(S_p\) supported entirely on block 0: for \(p\ge5\), any odd element normally generates \(S_p\), since \(A_p\) is simple with trivial centralizer in \(S_p\). Conjugating by a flip gives an independent \(S_p\) on block 1. Together with the flip these give the entire claimed wreath product. The statement is about the image of \(K\) on the sheets; inducing to the tetrahedral mother group gives the corresponding native action on flags.

## The remaining count on one permutation

The two prime blocks are intrinsic to the full wreath action. A block meeting both fibres must contain both entire fibres by the independent symmetric actions. Within a fibre the symmetric action is primitive. The block supporting the nonidentity \(a^{-1}d\) distinguishes block 0. Read there
\[
                    R=d^2|_0,\quad V=a^2|_0,\quad
                    T=((a u a^{-1})|_0)^{-1}.
\]
Thus equivalence of the doubled actions is exactly simultaneous conjugacy of the old triples. The simultaneous centralizer of a transitive triple is trivial since its image is \(S_p\). For fixed \(R,V\), let \(D=|C_{S_p}(R,V)|\), and let \(L\) count the successful transitive named choices \(T\). Then \(L/D\) counts the colour-and-shore classes and
\[
                         S_{4p}\ge \frac{L}{48D}.
\]
There are at most 24 propagated colour assignments and two shores on an unmarked result. Conversely the recoverable prime encoding gives \(S_n\le\sum_{(R,V)} L/D\), summed over the partition-and-distinguished-part templates, of which there are \(e^{O(\sqrt n)}\). Thus unbounded \(p^{-1}\log(L/D)\) on these templates suffices and is necessary for unbounded sphere entropy. Before the sphere test, the [prime-template count](one-free-permutation-in-prime-block-sphere-actions.md#the-pool-before-the-sphere-test) gives at least \((1-O(1/p))p!/D\) classes mapping onto the full wreath product. Surjectivity is settled at this stage.

For a quantitative thin-margin target, let \(\delta_p\) be the fraction of transitive candidate classes that pass. The number of candidates on each such template has logarithm at least \(\tfrac12 p\log p-O(p)\), using the uniform bound on \(D\) in the prime-template count. Thus
\[
          \log S_{4p}\ \ge\ \tfrac12 p\log p+\log\delta_p-O(p).
\]
For instance the survival estimate \(\delta_p\ge p^{-p/2}\exp(p\log^*p)\) on an unbounded sequence of templates would give \(\log S_{4p}\ge p\log^*p-O(p)\). The transfer proves the inequality; the stated survival estimate is a sufficient target.

The test can be written entirely on the original \(p\) sheet indices. First check the spherical Euler equality in each orbit of \(\langle V,T^{-1}\rangle\) and of \(\langle V,T^{-1}R\rangle\). Make the bipartite incidence graph with those components as vertices and an edge \(d_j\) for the \(V\)-cycle containing \(j\), with a common orientation. Contract any spanning tree of it. For each fixed cycle of \(R\) impose
\[
                          \prod_{j\text{ around the cycle}}
                                  d_{T^{-1}j}d_j^{-1}=1 .
\]
Indeed the old mixed return is \(R\) and its disk crossings at \(i\) are \(d_{Bi}d_{Ri}^{-1}\); shift the cycle index to \(j=Ri\). The resulting presentation has a single six-letter row, \(6n-1\) four-letter rows and \(p-m-1\) two-letter rows before free reductions. Its triviality is exactly the outstanding nonabelian condition after the two orbit checks.

The [independent checker](verify_full_wreath_native_doubling.py) compares component Euler characteristics and actual sphere recognition, and calculates the wreath image by permutation-group order on prime templates. It includes a degree-19 sphere and lens space, both with full wreath order \(2(19!)^2\), verifying that the same image and mixed cycle types occur on either side of the remaining test.
