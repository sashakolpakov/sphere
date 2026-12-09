# Factorial unmarked links with any fixed first nontrivial sublink size

Fix \(k\ge3\). For every sufficiently large \(n\) there are \(\exp(n\log n-O(n))\) different unordered, unoriented link types in \(S^3\) on \(n+k-2\) components, all unknotted. Every sublink on fewer than \(k\) components is an unlink. The incidence of the nonsplit \(k\)-component sublinks alone distinguishes this many links. Each has a sphere mesh with \(O_k(n\log(n+1))\) tetrahedra.

## One moving strand

Take an unknotted solid torus \(D^2\times S^1\) with its product circle the **preferred zero-framed longitude**. Stationary circles over finitely many disk points form an unlink: move them to different points on the boundary through the disk and cap the parallel longitudes by disjoint meridian disks in the complementary solid torus.

Take \(n\) data punctures and \(k-3\) further punctures. Choose positive meridians \(x_1,\ldots,x_n\) based via a plane tree in a subdisk excluding the latter punctures. Their ordered product \(b=x_1\cdots x_n\) goes around that subdisk. Write \(p_1,\ldots,p_{k-3}\) for the remaining meridians. Given a permutation \(\pi\), put

\[
 W_0=x_{\pi(1)}\cdots x_{\pi(n)}b^{-1},\qquad
 W_j=[W_{j-1},p_j]\quad(1\le j\le k-3).
\]

Represent the final word by a disk loop \(\lambda\). Add the single section \(K(t)=(\lambda(t),\exp(2\pi i t))\). Contracting its projection in the unpunctured disk isotopes it to an unknot. If deleting stationary components makes the word trivial, a null homotopy in the remaining punctured disk isotopes \(K\) to an additional constant fibre and the entire sublink is an unlink. If the word is nontrivial, \(K\) is nontrivial in the exterior group of the remaining stationary components. Indeed before filling the outer torus the group is the punctured-disk free group times the central fibre; the complementary meridian kills exactly the fibre in the zero framing.

## What survives deletion

Omitting \(K\) leaves a stationary unlink. Omitting any \(p_j\) kills the whole word. Keeping at most one data puncture kills \(W_0\). Hence every sublink of size less than \(k\) is an unlink. At size \(k\), only \(K\), all auxiliary punctures and two data punctures \(i<j\) can give a nontrivial sublink.

Data in reference order make \(W_0\) trivial. Reversed data give \(x_jx_ix_j^{-1}x_i^{-1}\). Each subsequent bracket with a fresh generator remains nontrivial by the reduced-word rule for a free product. The link in this case is nontrivial, and all its proper sublinks are unlinks. A splitting would express it as a split union of unlinks, so it is nonsplit.

The nonsplit \(k\)-subsets are the unions of a fixed \((k-2)\)-set with the edges of the inversion graph of \(\pi\). When no graph vertex belongs to every edge, their common intersection identifies that fixed set. Deleting it recovers the unlabelled graph, including isolated vertices. The exceptional graphs are an edgeless graph and stars with isolated vertices, only \(O(n)\) types. Every permutation graph occurs. Consequently the number of link types is at least \(|\mathcal P_n|-O(n)\); here \(\log|\mathcal P_n|\ge n\log n-O(n)\) by [Succinct Permutation Graphs, Theorem 2.4](https://link.springer.com/article/10.1007/s00453-022-01039-2). The inverse also works modulo mirrors.

Use the bounded-valence balanced tree mesh of the [Hopf-fibre construction](permutation-graphs-from-four-component-hopf-sublinks.md). There are \(O_k(n)\) meridian occurrences and each takes \(O(\log(n+1))\) triangle passages. The product mesh cuts only active prisms. Filling the exterior with the zero framing gives the asserted sphere budget. The inverse boundary word can equally be drawn along the edge of the data subdisk.

For \(k=4\) these are exactly the local splitting tests of the [sphere-dual equivalence](sphere-dual-graphs-as-four-component-brunnian-splitting-patterns.md). That equivalence realizes existing duals at linear cost. The present construction realizes a factorial set of graphs independently of sphere duals. The present cost still has the order of the logarithmic graph count.

## Independent words audit and the access-chart limitation

The zero-framing calculation passes: filling the outer complementary
solid torus kills the preferred-longitude circle and leaves the free group
on stationary meridians. The degree-one graph section remains embedded
during every homotopy of its projection, so the trivial-word cases are
actual unlink isotopies, not merely homological tests. A fresh-generator
commutator cannot freely reduce to the identity when its first entry is
nontrivial. Together with the proper-sublink calculation this proves the
nonsplit tests for every fixed k. The common-intersection inverse loses
only the stated edgeless and star-with-isolates graph types, including
the one-edge case.

Freely choosing geometric puncture positions does not by itself improve
the existing word-routing budget. If the new access order differs from
the reference order, the word b need no longer be the short boundary
curve; both b and the permutation word must then be charged. More
generally a rooted planar access chart with S cells has exp(O(S)) types.
Its triangle-dual graph has bounded degree. Walks with total L triangle
passages, their local turning choices, and a fixed number (depending on k)
of word delimiters have at most exp(O_k(S+L)) records. The resulting
product-section link is determined by that finite record.

This remains true if the planar chart is chosen separately for every
input. Thus a method whose charged cost is S+L cannot produce the
factorial family at o(n log n) merely by sorting the geometric locations
more favourably. This is a restriction on that specific routing method,
not on arbitrary three-dimensional realizations of the same sublink
patterns. A genuine improvement must share or replace those passages
without retaining their full individual cost.
