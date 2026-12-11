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

## A test on the entire progression, with no size cutoff on the centre

Let \(R_1\) be the radius of \(A\). If \(R_1>0\), then for **every** integer \(L\ge7\),
\[
        216 \min(2L-12,L) \sum_{jL>10} a_{jL-10} R_1^{jL}\ \le\ 1.             \tag{1}
\]
Consequently a finite partial sum greater than one with \(R_1\) replaced by \(1/q\) proves sphere growth strictly greater than \(q\). Different sizes in the same progression contribute to a single positive test. The previous coefficientwise construction used centres of size at most \(L-5\); (1) comes from allowing every size of centre at this fixed \(L\).

Use the same stars, keeping all \(2n\) slots and all children from \(A_L\). Apply the [local collar test](activating-old-folds-with-arbitrary-size-sphere-leaves.md) to the folded pairs in the output. In particular, the two folds of a candidate have on each shore two distinct loop-free neighbours joined by at least two direct dual edges. Require two detached components after deletion, with the component away from the surviving root of size \(-6\pmod L\). All true pairs pass.

A false surviving centre pair can pass only if it already had a collar in the original centre. Indeed if a face incident to one of its folds was used, that fold's new neighbour at the face is a first-pillow chamber. The only chamber joined to this neighbour by two direct dual edges is its first-pillow sister. For the sister to be the neighbour of the other fold on that same shore, the occupied face must have joined the two folds. Those old degree-two folds, adjacent before mounting the branch, cannot disconnect the remaining old centre when both are deleted: their external incidences form a path with two ends, and in a connected even-degree graph deleting this path cannot separate two nonempty components (a single boundary edge at each end would be a bridge). If both external incidences on each fold went to the other fold they were the entire centre and the root cannot avoid the pair. Thus the detached part in this extra case is precisely the mounted branch, of size zero modulo \(L\). Otherwise all exterior faces of the pair are untouched and their old neighbours have gained no direct adjacency. Deleting an original collared pair leaves the same two shores of old chambers, with whole branches attached. Its original away size must consequently have been \(-6\pmod L\).

The rooted away shores of collared pairs in the original centre are laminar. A folded member of one collared pair cannot belong to another separating pair: its two nonfolded neighbours on the two shores have a bypass via the two wings and the other fold of its pair, surviving the loss of any third fold. Deleting one fold alone preserves connectivity by even degree. For two disjoint pairs, both members of the first stay connected through a common intact wing if the second pair is deleted. Thus the second pair is on one side of the first cut and the entire opposite side together with its boundary folds survives connected after the second deletion. This proves nestedness or disjointness of the rooted away sets. Their two exterior neighbours determine their pair.

Restrict this laminar family to away sizes congruent to \(-6\). In its inclusion forest every leaf has at least \(L-6\) chambers. A node with just one child has at least \(L\) chambers outside that child, since the two sizes are distinct but congruent. These sets of charged chambers are mutually disjoint. The number of branching nodes is at most the number of leaves. This already bounds the number of qualifying old centre pairs by \(2n/(L-6)\).

A tighter packing bound is \(n/d_L\), where \(d_L=\min(L-6,L/2)\). At a parent with \(k\ge2\) inclusion-maximal proper child shores, the residual size \(\delta\) outside them is at least \(2k\). Indeed the two boundary folds of each child are inside the parent, since they have neighbours inside the child and differ from the parent's separating pair. They cannot be inside a sibling, since the wing neighbour inside their own child is loop-free and would give an edge directly across the sibling cut. These boundary pairs are disjoint. Also \(\delta\equiv6(k-1)\pmod L\). For \(k=2\) this forces \(\delta\ge6\), and for \(k\ge3\) the same follows from \(2k\). When \(L\le12\), every node can thus charge at least \(L-6\) disjoint chambers. When \(L\ge12\), write \(d=L/2\), \(c=d-6\). Inductively a shore over \(h\) nodes has size at least \(dh+c\). A leaf pays \(L-6=d+c\), a unary step pays at least \(L\), and a branching step needs \(\delta\ge d-(k-1)c\), which is at most six. Summing at the forest roots proves the claim. False pairs inside a child have their away component strictly inside its true shore.

Independently select each candidate of the flagged output with probability \(\theta\in(0,1)\). Decode the inclusion-maximal selected away shores. For a fixed history with \(k\) true joins this decoder succeeds whenever all its true pairs are selected and all its qualifying old centre pairs are omitted. False pairs in children may be selected freely. The success probability is at least \(\theta^k(1-\theta)^{n/d_L}\). Different histories on one flagged output have disjoint success events, because the decoded pairs recover the history completely. Summing those probabilities over all histories proves, for \(0<z<R_1\),
\[
 A(z)\ \ge\
 A\!\left(z(1+216\theta z^{10} A_L(z))^2(1-\theta)^{1/d_L}\right).
\]
Since \(A\) is strictly increasing, the multiplier of \(z\) is at most one. Its right derivative at \(\theta=0\) gives \(432 d_L z^{10} A_L(z)\le1\). Take \(z\uparrow R_1\) to obtain (1). The progression test does not establish that partial sums exceed arbitrarily large proposed bases.

There is an exact-size version. In the probability argument the formal power series agree at \(\theta=0\), when only the unchanged centre survives. At each fixed size the lower expression is a finite sum of differentiable weights, bounded above by the constant coefficient \(a_N\) for \(\theta>0\). Its right derivative at zero is thus nonpositive. Expanding that derivative gives
\[
 a_N\ \ge\ \frac{432d_L}{N}
  \sum_{\substack{n+m+10=N\\L\mid(m+10)}} n\,a_n a_m .
\]
In particular, for every \(m\ge2\) one may take \(L=m+10\). Joining a large centre with a smaller piece then gives, at the native tetrahedron cost,
\[
 a_{n+m+10}\ \ge\ \frac{216(m+10)n}{n+m+10}\,a_n a_m.
\]
The sum form retains simultaneous contributions from all admissible sizes when \(L\) is fixed. No asymptotic estimates on either input stock enter these inequalities.
