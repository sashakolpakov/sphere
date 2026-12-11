# A symmetric green linking block saves a fixed power of the factorial

The comparison bound also applies within cosets of a Lagrangian over the field of three elements, or on random groups avoiding exceptional pairs. This permits increasing surface genus and a vanishing fraction of unreliable comparisons. [Genus and sparse-exception estimates](surface-genus-and-sparse-failures-in-green-linking-comparisons.md)

Suppose a marked reading supplies two independently indexed families of probe halves and two independently indexed families of measuring limbs, all closed by specified auxiliary returns. Let \(A_{ik},B_{jk},C_{i\ell},D_{j\ell}\) be their linking numbers in red–red, green–red, red–green and green–green order. Require, for every distinct pair of true donors \((i,j),(k,\ell)\), the primitive [weighted-prefix identity](chronologically-weighted-prefixes-with-unpaired-probes.md)
\[
         {\boldsymbol 1}_{\ell<j}=A_{ik}+B_{jk}+C_{i\ell}+D_{j\ell}.
\]
It suffices to know this identity after subtracting known corrections from the four blocks. These arrays can be computed from the registered geometry; they need not be supplied as separate marked integers on the mesh.

If \(D\) is symmetric off its diagonal, any one reading is compatible with at most
\[
            \exp\!\left((1-1/32+o(1))\,m\log m\right)
\]
permutations. The same holds if \(D_{j\ell}-D_{\ell j}=b_j-b_\ell\) for known or fixed values \(b_j\). No symmetry or rank hypothesis on the other three blocks is required. Consequently a factorial source of such readings at \(N=o(m\log m)\) tetrahedra and at most \(\exp(O(N+m))\) marked readings per unlabelled sphere would suffice for superexponential growth. Symmetry and material registration in the actual switched sphere are hypotheses.

## The order comparison from two primitive readings

Subtract the equation with the donors interchanged. Writing \(a_{ik}=A_{ik}-A_{ki}\) and \(f_{i\ell}=C_{i\ell}-B_{\ell i}\), symmetry gives
\[
        \operatorname{sgn}(j-\ell)=a_{ik}+f_{i\ell}-f_{kj}.
        \tag{1}
\]
In the difference-of-potentials case subtract \(b_\ell\) from every \(f_{i\ell}\); its two occurrences then add \(b_j-b_\ell\) on the right as required. We prove the bound for arbitrary arrays \(a,f\) satisfying (1) on every matched pair.

Let \(m=2n\). The odd case follows by first guessing the red partner of the largest green rank, deleting that rank and partner, and applying the even case on the remaining ordered ranks. For any proposed assignment of red partners \(k_\ell\) to all even green ranks \(\ell\), each odd green rank \(j\) has profile
\[
             \left(\operatorname{sgn}(j-\ell)+f_{k_\ell,j}\right)_{\ell\ {\rm even}} .
\]
A remaining red station \(i\) has profile \((a_{i,k_\ell}+f_{i\ell})_{\ell\ {\rm even}}\). By (1) only equal profiles can match. Thus within each class of equal odd profiles the number of remaining red stations must equal the class size for a completion to exist.

Call a class large if it contains more than \(n^{7/8}\) odd ranks. Otherwise call it small. The types refer to the even assignment in the permutation being counted.

**At least \(n/2\) odd ranks have small classes.** First guess all even partners, with at most \((2n)^n\) possibilities. The number of compatible odd assignments is at most the product of the class factorials. Each of at least \(n/2\) small-class slots has at most \(n^{7/8}\) choices, and each other slot at most \(n\). The count is at most \((2n)^n n^{n-n/16}\).

**More than \(n/2\) odd ranks have large classes.** In this case encode the partition into large classes *before* giving any even partner. Put code zero at small-class ranks and assign consecutive class codes by first green occurrence to the large classes. There are fewer than \(n^{1/8}\) large classes, so this takes at most \((1+n^{1/8})^n\) possible codes.

From a proposed partition compute a set \(I(k)\) of possible even ranks for each red station \(k\). For consecutive odd members \(j<j'\) of each encoded class, equality of their two profiles requires, at a true even assignment \(k\leftrightarrow \ell\),
\[
            f_{kj}-f_{kj'}
           =\operatorname{sgn}(j'-\ell)-\operatorname{sgn}(j-\ell)
           =2{\boldsymbol 1}_{j<\ell<j'}.
\]
Intersect these tests over all such pairs to get \(I(k)\); the original even assignment is unnecessary for this computation. Each class's consecutive intervals contain in total at most \(n\) even ranks. Across all large classes at most \(n^{7/8}\) intervals contain more than \(n^{1/4}\) even ranks. Also there are at most \(n^{1/8}\) last members without a successor. It follows that at least \(n/2-o(n)\) odd ranks \(j\) start a class interval containing at most \(n^{1/4}\) even ranks. The immediately following even ranks \(j+1\) are all distinct. For the actual partner \(k\) of any such \(j+1\), the displayed difference is two. Every possible member of \(I(k)\) must therefore lie in that same short interval.

Guess the set of red stations used on the even ranks, at cost at most \(2^{2n}\). If it does not contain at least \(n/2-o(n)\) stations with small sets as above, it cannot occur in this case. Otherwise its even assignments number at most \(n^{\,n-(3/4)(n/2-o(n))}\), by multiplying the individual upper bounds on \(|I(k)|\). The odd assignment costs at most \(n!\) further choices. Including the partition gives at most \(n^{7n/4+o(n)}\) choices in this case. The first case has the larger asymptotic exponent, \(2n-n/16+o(n)\); rewriting this in \(m=2n\) proves the claim.

The [profile checker](verify_symmetric_green_block_profiles.py) tests the sign identity, the equality of the two types of profiles and the reverse construction of \(I(k)\) with every size cutoff. Its fixtures include one forced common odd profile and order-comparison arrays with at least \(2^{n}\) compatible assignments. Across sizes four, six and eight it checks 369,576 candidate permutations and all 1,168 compatible assignments. The large-source count above follows from the two encodings.
