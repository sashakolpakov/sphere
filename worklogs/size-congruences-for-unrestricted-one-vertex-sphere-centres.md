# Unequal sphere pieces register their own joins by size

Fix \(L\ge7\). Take **any** flagged one-vertex sphere centre of size \(n\le L-5\). At any subset of its \(2n\) physical faces attach arbitrary flagged one-vertex spheres whose sizes \(m\) satisfy \(m+10\equiv0\pmod L\). Use both pillows on each side and the two arches of the [one-vertex face join](one-vertex-return-for-independent-face-trees.md). Each occupied face contributes exactly ten tetrahedra and preserves all 216 choices of parent corner order, rim transport and arch assignment. The output is a one-vertex sphere. One original centre flag and the fixed modulus recover every input and every choice. A centre may have any number of old separating pairs of folded tetrahedra. A leaf may itself be a previously assembled tree.

For the inverse, delete each pair of folded tetrahedra avoiding the root chamber in turn. When there are two components, retain the component away from the root if its number of tetrahedra is \(-6\pmod L\). Keep the inclusion-maximal retained components. At a true join the detached child side has \(m+4\) tetrahedra, so it passes. The two arches are exactly its two exterior neighbours.

The [maximal-component argument](arbitrary-size-leaves-on-one-vertex-sphere-centres.md) excludes pairs with one arch and a different fold, and old folds in different bodies. A false detached component cut out by two folds in the same child lies strictly inside that true child side. When both old folds lie in the centre, each mounted branch stays internally connected: it attaches to the original centre solely at the two banks of the chosen face. A component after the deletion therefore contains some whole mounted branches and \(r\) surviving original centre chambers, with \(0\le r\le n-2\). Each branch contributes \(m+10\equiv0\pmod L\), including all centre-side pillows and arches of that join. This also covers a branch whose two banks were the deleted chambers. The residue of the component is consequently between zero and \(n-2\), while \(L-6>n-2\). No such component passes. At \(n=1\) there is no pair of old centre folds. These tests prove the inverse even when the chosen centre faces touch or support self-pairings. Undo the arches, cut and recap the recovered port pairs, and transport the original flag through the pillows as in the face-join proof.

Let \(A(z)=\sum_{n\ge1}a_nz^n\) count flagged one-vertex spheres and let \(A_L(z)=\sum_{m+10\equiv0\ (L)}a_mz^m\), where the sum runs over positive sizes. The result gives the coefficientwise estimate
\[
  A(z)\ \ge\ \sum_{1\le n\le L-5} a_n z^n
          \big(1+216z^{10}A_L(z)\big)^{2n}.
\]
The output has the same residue as its centre. In particular fix any \(n\ge1\) and set \(L=n+10\). Centres of size \(n\) take independent children of sizes \(n,2n+10,3n+20,\ldots\), and the output belongs to that same size progression. The full progression, with its unrestricted sphere inventory at every size, satisfies
\[
 A_L(z)\ \ge\ a_nz^n\big(1+216z^{10}A_L(z)\big)^{2n}.
\]
Thus different large children and their previous registrations survive inside the one-vertex class after assembly. The geometry provides the size test without spending a face choice or supplying a size sequence.

More generally, prescribe a set \(D\) of allowable shifted child sizes \(m+10\). The same proof works for centres of size \(n\) whenever
\[
    (D-6)\ \cap\ \left(\bigcup_{j=0}^{2n} jD + \{0,\dots,n-2\}\right)=\varnothing ,
\]
where \(0D=\{0\}\) and \(jD\) denotes an iterated sumset with repetition. For \(n=1\) take the second set to be empty. Test membership in \(D-6\) in the inverse. For example, put \(D\) in the six residue classes \(0,1,\dots,5\pmod L\), with \(L\ge11n+5\) and \(L\ge7\). True sides use the top six residues, while a false side at the centre has residue at most \(10n+n-2<L-6\). All six classes at arbitrarily many scales can be used together. This is a sufficient condition that can be checked on a proposed geometric stock.

The inequalities supply unrestricted native inputs across infinitely many unequal sizes. They leave open whether the child stocks in these progressions yield unbounded logarithmic growth per tetrahedron as the centre size grows. Forgetting the output flag costs at most \(24N\) at size \(N\).

[Native check with old separating pairs inside both the centre and the unequal children](verify_congruence_arch_stars.py)
