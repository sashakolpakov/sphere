# Three independently chosen sites for a sphere-producing crossing

For every \(k\ge1\) there is a fixed two-block black template, a fixed white tree shape and a fixed first-block transport with at least \(k^3\) distinct named choices on the second block that give spheres and cross the original face order. All these choices have positive defect in **both** of the two face permutations after the first-block transport. The triangulations use \(4p\) tetrahedra with \(p=3k+4\). The loss in passing from these explicitly labelled choices to unmarked triangulations is at most 288.

Use the [two-block construction](two-return-stars-in-one-imprimitive-parent-suffice.md) with black red rotation \((R,1)\), blue rotation sending old \(i\) to new \(i\) and new \(i\) to old \(Vi\), and free transport \((A,B)\). Take \(R\) to be a matching (a product of disjoint transpositions with fixed points) and take \(A\) to be the product of any subset of those transpositions. The black shore is a tree whenever the incidence graph of \(R,V\) is a tree. On the white shore its old red and blue rotations after deleting the new leaves are \(R,AVA^{-1}\). Conjugation by \(A\) identifies that pair with \(R,V\) since \(A\) commutes with \(R\). A varying \(B\) only renames the new leaves, so its white tree shape stays fixed.

The four positive cycle families have within-level words from \(A,AR^{-1}\) on old letters and two copies of \(B\) on new letters. At every old site either \(A\) or \(AR^{-1}\) fixes the site, so all old letters die. The two cross-level words now give the following exact group on new letters, by taking their first returns from new to new:
\[
          \langle y_i\mid \mathcal W(B),\ \mathcal W(BD_1),\
                       \mathcal W(BD_2)\rangle,\qquad
          D_1=AV,\quad D_2=R^{-1}AV .
\]
Here \(\mathcal W(P)\) reads the positive word of every cycle of \(P\). For a permutation \(B\) supported on a triple \(X\), all other letters die by \(\mathcal W(B)\). Erasing those letters in each family gives the cycles of \(B|_X\widehat D_i\), where \(\widehat D_i\) is the first return of \(D_i\) to \(X\). In fact \(B\) changes a trajectory of \(D_i\) only when the latter lands on \(X\).

If the two first returns are **different transpositions** on the three sites of \(X\), either orientation of the 3-cycle \(B\) gives a sphere. The two \(B|_X\widehat D_i\) are different transpositions, whose distinct singleton relators kill two letters. The \(B\)-word kills the third. The resulting trivial truncated group gives spherehood by the [tree presentation theorem](positive-cycle-presentations-on-tree-shore-maps.md). Each shifted defect
\[
        \frac{p+c(D_i)-c(B)-c(BD_i)}{2}
\]
equals one. Indeed \(c(B)=p-2\), and \(B\) replaces two cycles meeting \(X\) with two cycles in \(BD_i\). For the full face cycle \(C=R^{-1}V\), exactly one of the two orientations has \(g_C(B)=(p+1-c(B)-c(BC))/2=1\), by the cyclic order of \(X\) along \(C\).

## Enlarging all three sets of choices at once

On seven sites take \(R=(1\,2)(3\,6)(4\,5)\), \(V=(0\,1\,3)(4\,6)\), \(A=(3\,6)\), with other sites fixed. Its red-blue incidence graph is a tree. The relevant cycle partitions are
\[
\begin{aligned}
D_1 &: (0\,1\,6\,4\,3),\ (2),\ (5),\\
D_2 &: (0\,2\,1\,3),\ (4\,6\,5).
\end{aligned}
\]
The banks \(\{0,1,3\}\), \(\{2,5\}\), \(\{4,6\}\) have the required property. \(D_1\) pairs the first and third selected sites in first return. \(D_2\) pairs the first and second. This gives all twelve supports of the [seven-site census](crossing-triples-above-a-seven-site-sphere.md).

At each of sites \(0,2,4\), insert \(k-1\) fresh sites immediately after that site in its \(V\)-cycle. Extend \(R,A\) by the identity on these sites. Each insertion is a new red leaf in the black shore. In \(D_1,D_2\) it simply lengthens the cycle through the old site at exactly that position. Each enlarged bank therefore has at least \(k\) available sites, and every selection, one from each bank, still gives different transpositions on first return. Taking the crossing orientation gives the claimed \(k^3\) choices.

The black pair on the \(2p\) sites is transitive. Any simultaneous relabelling preserving it is determined by the image of one site moved by its red rotation. There are exactly six such sites even after the insertions. Each connected unmarked output has at most 48 choices of colours and shore, which proves the loss bound.

This construction allows three independent choices of location for **one** crossing. Its first-block transport is still a single transposition. The [vertex-link bound](crossing-sphere-transport-on-the-second-block.md) limits this fixed first-block family to exponential growth even after the second-block transport is allowed arbitrary support. A gain from many crossings requires a first-block transport whose incidence cycle rank and both relevant orbit counts grow with the size.
