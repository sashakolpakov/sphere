# Finite return image in natural symmetric actions of every degree at least six

Fix a triple generating the natural \(S_d\) with \(d\ge6\), with identity as the fourth colour. Let \(H\) be the stabilizer in the free mother, \(R\) its six-return normal closure, and \(N\) the image of \(R\) in \(S_{d-1}\). The six cycle types give the exact answer.

1. If an odd colour difference has an odd-length cycle, \(N=S_{d-1}\).
2. Otherwise, if one difference has cycles of unequal lengths, \(N=A_{d-1}\).
3. In the remaining case \(N=1\).

A based first return on an \(s\)-cycle is conjugate to the \(s\)-th power of that difference. All these powers are identity exactly when its cycles have one common length. With unequal lengths a shortest cycle gives a nonidentity power. A return is odd precisely in case 1. Its normal closure lies in \(S_{d-1}\), whose only nontrivial proper normal subgroup is \(A_{d-1}\). With natural \(A_d\) image, \(d\ge6\), the image in \(A_{d-1}\) is the whole group if some difference has unequal cycle lengths, and trivial otherwise, by simplicity. For odd \(d\) the symmetric-image test is automatic, since some generator is odd and every permutation has an odd cycle on an odd set.

For even \(d\) cases 1 and 2 both occur on full symmetric inputs of every such degree. Take \(x=(0\ 1\ \cdots\ d-1)\) and the other colours \(1,1,u\). Either orientation of \(u=(0\ 1\ 2)\) generates \(S_d\) together with \(x\), since conjugation gives the consecutive 3-cycles and \(x\) is odd. For \(u=(0\ 2\ 1)\), \(xu^{-1}\) traces the full cycle starting \(0,2,1,3,4,\ldots\). Every odd difference is a full cycle, and \(N=A_{d-1}\). For \(u=(0\ 1\ 2)\), \(xu^{-1}\) has a fixed point, and \(N=S_{d-1}\).

## How much of the fixed-pair sum the finite test can remove

Take any named retained pair \(u,v\), allow every named third permutation \(x\), and put \(d=2m\). The number of \(x\) generating full \(S_d\) with the pair while failing the finite-stabilizer test is at most
\[
       (2m)!\,\frac{2m}{2m-1}\,\frac{\binom{2m}{m}}{4^m}.
\]
The failing set has relative mass \(O(d^{-1/2})\) in the whole named completion pool, uniformly in the pair. The denominator includes nongenerating choices. Dividing by the simultaneous centralizer order gives the corresponding count of excluded unlabelled full symmetric triples, since their stabilizers are trivial. Conditioning on one particular conjugator coset can change the fraction. [Exact count by conjugated pair](a-two-colour-return-on-the-blocks-of-the-universal-mother.md)

For a failing full-image table every odd difference has only even cycles. If \(x\) is odd, apply this to \(x\). If \(x\) is even, at least one retained permutation is odd, so use \(xy^{-1}\) for one such fixed retained \(y\). Each event is bounded by the number of odd permutations with only even cycles. Recording cycle lengths and the parity of their number gives exponential generating function
\[
       \tfrac12\bigl((1-z^2)^{-1/2}-(1-z^2)^{1/2}\bigr).
\]
Its coefficient at \(z^{2m}\) is \(\frac{m}{2m-1}\binom{2m}{m}/4^m\), giving the bound. If both retained permutations are even, the second event is absent and the bound halves. Spherehood still tests the kernel of the sheet action.
