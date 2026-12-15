# One free permutation and two almost perfect matchings

Fix \(n\ge1,\ m=12n\) and the least prime \(p>m+6\). The prime-block sphere criterion can be restricted to four matchings on \(p\) sheets of the form

\[
                (f_0,f_1,f_2,f_3)=(R,TV,1,T).
\]

Only \(T\in S_p\) varies in any one template. The simultaneous class of the pair \(R,V\) comes from a partition of \(6n\) and one distinguished part size. There are \(\exp(O(\sqrt n))\) such templates. Every \(n\)-tetrahedron sphere has a recoverable encoding in this family at \(2p<48n+24\) tetrahedra. The encoding has the full imprimitive mother-group image specified in the [fixed-target theorem](a-single-imprimitive-target-for-sphere-triangulations.md).

## The two fixed returns

Write \(f_c\) for the black-to-white bijection of colour \(c\). Use ordinary right-to-left function composition. The permutations

\[
                  R=f_2^{-1}f_0,\qquad V=f_3^{-1}f_1
\]

live on the black shore. Before the insertions in the [prime-block transfer](prime-block-symmetric-monodromy-for-all-spheres.md), both are fixed-point-free involutions on \(m\) sheets. The pairs of ranks \(02\) and \(13\) commute in a barycentric flag subdivision. In the second pair the change of rank 3 crosses to the paired local face, while the change of rank 1 stays within the original local face. Thus each two-colour component for either pair is a four-edge circuit.

Two perfect matchings on \(m\) points decompose into alternating polygons with \(2l\) vertices, including doubled edges at \(l=1\). Their simultaneous class is the partition \(\lambda=(1^{a_1}2^{a_2}\ldots)\) of \(m/2\) specifying the half-lengths. Choose one original black chamber \(z\) as a root. The colour-preserving symmetries of an alternating polygon act transitively on its vertices, so one additional part size \(h\) with \(a_h>0\) specifies the rooted class.

Choose all three insertion chains on old edges at \(z\). At each successive insertion on colour \(c\), split the current colour-\(c\) edge at the same black chamber \(z\). One new sheet is introduced. On colour 0, splice it immediately after \(z\) in \(R\) and make it fixed in \(V\). On colour 1, splice it after \(z\) in \(V\) and make it fixed in \(R\). On colour 3, splice it **before** \(z\) in \(V\) and make it fixed in \(R\). Indeed splitting a black-to-white matching at \(z\) changes only its image of \(z\), and extends the three other matchings by the same new black-to-white pair. Composing two matchings gives exactly the indicated insertion at the outgoing or incoming position. Use one, two and \(p-m-3\) insertions of colours 0, 1 and 3 respectively. This determines the final pair \(R,V\) from \((\lambda,h)\). Identifying the white shore by \(f_2\) gives the four displayed matchings with \(T=f_2^{-1}f_3\).

Every two-colour return in an encoded output has at least one fixed point. At least one inserted colour lies outside the pair and contributes a disjoint two-edge circuit. Subsequent insertions on either participating colour can only lengthen the circuit through \(z\); insertions on other colours contribute separate circuits. Thus all six returns have multiple cycles. This excludes every palette choice for the full-cycle Catalan construction.

## Exact cost of forgetting the sheet names

The old sheets are precisely those moved by both \(R\) and \(V\). Taking their first returns on those sheets restores the old pair of matchings. The only 3-cycle of \(R\) contains a unique sheet fixed by \(V\), namely the colour-0 insertion. Its predecessor under \(R\) recovers \(z\), even when the two old matchings coincide on the marked component. Consequently the simultaneous class of the final pair recovers \((\lambda,h)\). Its centralizer is the exact automorphism group of the old rooted pair. Restriction is injective since both enlarged cycles are directed and their positions extend uniquely from the identified old root. Conversely each rooted symmetry extends over the chains.

A single alternating \(2l\)-polygon has exactly \(2l\) colour-preserving permutations. An image of one vertex determines all the others, and each image occurs. The centralizer size for the final pair is therefore

\[
 D_{\lambda,h}=|C_{S_p}(R,V)|
     =\prod_{l\ge1}(2l)^{a_l-\mathbf 1_{l=h}}\,
                         (a_l-\mathbf 1_{l=h})!.
\]

The marked component is fixed pointwise. The other components of each length can be interchanged freely.

For this pair count the \(T\) satisfying three conditions, and denote the count \(L_{\lambda,h}\).

1. The three permutations \(R,V,T\) act transitively on the \(p\) sheets.
2. All six returns \(f_j^{-1}f_i\) have more than one cycle.
3. The six first-return word families normally generate the point stabilizer in the free group on the three independent colour paths. The words use the particular paths in the four-edge graph prior to evaluating their permutations. The [six-word test](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words) identifies this condition exactly with obtaining \(S^3\).

Condition 1 already implies \(\langle R,V,T\rangle=S_p\). Indeed \(R\) is odd and \(R^2\) is a single 3-cycle; use primitivity at prime degree as in the [prime-block proof](prime-block-symmetric-monodromy-for-all-spheres.md#from-chambers-to-primes). For fixed \(R,V\) the remaining label changes are exactly their centralizer. Its stabilizer of an accepted \(T\) centralizes \(S_p\) and is trivial. Each orbit has exactly \(D_{\lambda,h}\) elements.

Let \(S_n\) count uncoloured unoriented sphere triangulations. The inverse to the encoding and the at most 48 choices of colours and shore give

\[
 S_n\ \le\sum_{\lambda\vdash6n}\ \sum_{h:\,a_h>0}
        \frac{L_{\lambda,h}}{D_{\lambda,h}}\ \le\ 48S_{2p}.
\]

For the upper bound, the recoverable template means different \((\lambda,h)\) never count the same coloured, shore-designated table. For the lower bound choose one common root per source and apply the original uncoloured inverse. The number of templates is at most \(6n\) times the partition number of \(6n\). For completeness, for any \(b\ge1\) the partition Euler product gives \(\log\operatorname{Part}(b)\le t b+\sum_{j\ge1}(j(e^{tj}-1))^{-1}\le tb+\pi^2/(6t)\); take \(t=b^{-1/2}\). Thus the logarithm of the template count is \(O(\sqrt n)\). In particular the desired superexponential sphere bound is equivalent to finding a sequence of individual templates with

\[
                 \frac1p\log\frac{L_{\lambda,h}}{D_{\lambda,h}}
                     \longrightarrow\infty .
\]

## The pool before the sphere test

Uniformly on every template, a proportion \(1-O(1/p)\) of all \(p!\) choices of \(T\) pass the first two conditions. The components of \(\langle R,V\rangle\) are even alternating polygons except for the one enlarged marked component, now of odd size. Refine this partition into \(t=(p-1)/2\) unordered pairs and one singleton. Failure of transitivity forces a proper nonempty invariant union of original components. Taking its complement if necessary gives a nonempty \(T\)-invariant union of the refined pairs which avoids the singleton. For uniform \(T\) this has probability at most

\[
       \sum_{j=1}^{t}\frac{\binom tj}{\binom{2t+1}{2j}}=O(1/t).
\]

Indeed the final term is \(1/(2t+1)\), and by Vandermonde each other term is at most \(1/\binom tj\). Sum the \(j=1,t-1\) terms separately and use \(\binom t2\) as the denominator for the interior terms. The returns \(R,V\) each have multiple cycles by construction. Each of the four cross returns composing one colour in \(02\) with one in \(13\) is uniform in \(S_p\), since it is \(T\) or \(T^{-1}\) multiplied on the left and right by fixed permutations. The chance that any is a full cycle is at most \(4/p\).

Thus \((1-O(1/p))p!/D_{\lambda,h}\) inequivalent completions remain before imposing condition 3, all outside the one-cycle sector. Since \(D_{\lambda,h}\le 2^{m/2}(m/2)!\), this pool has logarithm at least \(\tfrac12 p\log p-O(p)\). Determining how much survives the six normal closures is the remaining lower-bound question. The [verifier](verify_prime_block_symmetric_monodromy.py) compares the single-permutation coordinates with native insertions and tests the centralizer formula on all partitions of small orders.
