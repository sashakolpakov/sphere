# Growth rate of the largest fixed-link sphere count

For an oriented triangulated vertex link $L$, let $F_n(L)$ count orientation-preserving isomorphism classes of one-vertex triangulations of $S^3$ with $n$ tetrahedra and link $L$. Put $B_n=\max_L F_n(L)$. Then the extended limit
\[
\beta=\lim_{n\to\infty} B_n^{1/n}
\]
exists in $[2^{1/4},+\infty]$. Problem 6 is equivalent to $\beta<+\infty$. The proof takes connected sums at marked triangles whose markings can be recorded on the complete vertex links.

## A connected sum that controls both input links

Let $T$ and $U$ be oriented one-vertex triangulations of closed $3$-manifolds of sizes $n,m\ge2$. In each choose a triangular face with two distinct incident tetrahedra. Choose a first side and order its three corners by the induced boundary orientation of that tetrahedron.

In each input cut its chosen face pairing. Write $\Sigma$ for the $2$-sphere consisting of two triangles $abc$ identified along their whole perimeter. Attach $\Sigma\times[0,1]$ by its bottom two triangles to the cut in $T$ and its top two triangles to the cut in $U$. Use the corner orders at the cuts to fix the maps. Attach the first side of $T$ to the bottom triangle of the first copy of $abc\times[0,1]$. Attach the first side of $U$ to the top triangle of the other copy. These attachments respect the input orientations.

First regard the two tetrahedra at a cut as an abstract bipyramid, with their other face pairings still to be imposed. Insert a ball with boundary $\Sigma$ between the two sides of its middle triangle. Gluing each original tetrahedron to its corresponding disk in $\Sigma$ gives another ball, with the same six exterior triangles and their identifications along the perimeter. The two balls are homeomorphic relative to this boundary. Restore the exterior face pairings to get the original closed manifold. Removing a smaller ball from the inserted ball leaves a collar of $\Sigma$. Gluing the collars for the two inputs gives the indicated product, so the resulting manifold is their connected sum. This argument permits any identifications of the six exterior triangles. Regina's puncture routine also inserts a triangular pillow before removing a ball. [Regina's puncture documentation](https://regina-normal.github.io/engine-docs/classregina_1_1Triangulation_3_013_01_4.html)

Triangulate each of the two prisms of $\Sigma\times[0,1]$ with the following three tetrahedra. Lowercase vertices are at the bottom and uppercase ones at the top.
\[
  abcC,\qquad abBC,\qquad aABC.
\]
The triangulations agree on the three vertical rectangles, since both use the order $a<b<c$. The product contributes six tetrahedra with all its vertices at its boundary. After attaching it, the bottom vertices represent the sole vertex of $T$ and the top vertices represent the sole vertex of $U$. Apply [the arch move](sphere-reduction.md#the-reduction-with-size-control) at the shared prism triangle $abC$, merging $a$ and $C$. The connected sum now has one vertex and $M=n+m+7$ tetrahedra.

The entire resulting vertex link can be read from the two original links and their markings. At the chosen face in either input, record the three side occurrences in its three corner triangles on the first side of the face, in corner order. For each of these sides, record which endpoint points toward the next corner of the chosen ordered face. Their paired side occurrences, with the endpoint data, follow from the old link adjacencies. Cut those three side pairings in each input link. The six prism tetrahedra and the arch give fixed new corner triangles and side gluings, whose only attachments to old link triangles are the indicated cuts. All other side pairings on the two old links are inherited. The marking therefore suffices even when the original grouping of corners into tetrahedra varies among realizations.

Marking the added tetrahedra in their roles, with their local labelings, allows recovery of the two input triangulations up to oriented isomorphism. Remove them. For each end of the prism, match the equally labelled corners of the two opened triangles, using their original maps to the marked prism. This recovers the ordered two summands. The seven added tetrahedra have a connected internal dual graph. The image and local labeling of one reference tetrahedron determine the other six by following the face maps along a fixed internal spanning tree. Thus an unmarked output has at most $24M$ possible embeddings of this marked connecting subcomplex. The [face-pairing verification](verify_marked_sum.py) checks this inverse directly, including a case with $\mathbb{RP}^3$ as a summand.

## Counting the marked sums

For a fixed $L$ at size $n$, identify the link of each completion with this representative. A dual spanning tree gives at least $n-1$ faces with distinct incident tetrahedra. Each yields six different markings, from the two choices of first side and the three cyclic orders of its corners. On a link with $12n$ side occurrences, three ordered sides with chosen endpoints have at most $(24n)^3$ values. Double counting gives a marking induced by at least $6(n-1)B_n/(24n)^3$ sphere triangulations of the same oriented link.

Apply this to the two summands independently. Every connected sum is again $S^3$, and the prescribed marked links force the same entire oriented output link. Dividing by the bound on the number of embeddings of the connecting subcomplex yields, for $n,m\ge2$,
\[
B_{n+m+7}\ \ge\ \frac{36(n-1)(m-1)B_nB_m}{(24n)^3(24m)^3\bigl(24(n+m+7)\bigr)}.
\]
The argument for the total oriented one-vertex sphere count $g_n^+$ omits the two marking losses, since the outputs may have different links.

## Existence of the limit

Use $a_s=\log B_{s-7}$. The [padded sphere family](sphere-link-chain.md) gives $B_n\ge1$ at every sufficiently large size. Fix $s_0$ with $a_s\ge0$ for $s\ge s_0$. For $s,t\ge s_0$ the marked sum inequality gives
\[
a_{s+t}\ge a_s+a_t-K\log(s+t)
\]
for an absolute constant $K$. Fix $k\ge s_0$ and write a large integer $S=qk+r$, with $s_0\le r<s_0+k$. Start with $q$ terms of size $k$ and one term of size $r$. Pair them in rounds, carrying an unpaired term to the next round. At round $i\ge1$ at most $(q+1)2^{-i}+1$ sums occur and the size of any new term is at most $2^i(k+s_0)$. Thus the total loss is at most
\[
 K(q+1)\bigl(\log(k+s_0)+2\log 2\bigr)
 +O\bigl(K(\log^2(q+1)+\log(q+1)\log(k+s_0))\bigr).
\]
Divide the resulting bound on $a_S$ by $S$ and let $S\to\infty$ for fixed $k$. It gives
\[
\liminf_{S\to\infty}\frac{a_S}{S}
\ge\frac{a_k-K\bigl(\log(k+s_0)+2\log2\bigr)}k .
\]
Taking the limsup over $k$ proves existence, including infinite limits. Shifting sizes back by seven gives the stated limit for $B_n^{1/n}$. If $\beta$ is finite, applying the same inequality to each fixed $k=n+7$ also gives $B_n\le\beta^n n^{O(1)}$. The limit is also a case of the nearly subadditive lemma with a summable error. [Füredi–Ruzsa](https://arxiv.org/abs/1810.11723)

The same proof gives an extended limit for $(g_n^+)^{1/n}$. Forgetting orientation changes the counts by at most a factor of two, including the maximum count over link types. The exponential bound on the number of possible links and the [one-vertex reduction](sphere-reduction.md) imply that $\beta$ is finite exactly when Problem 6 has a positive answer. In the divergent case every sufficiently large size has some link with more than $C^n$ sphere triangulations for each fixed $C$. The lower bound on $\beta$ is the binary-cycle family's $2^{n/4}/n^{O(1)}$ count at all sufficiently large sizes.

## One link with both large multiplicities

At every sufficiently large $N$, there is a single complete link admitting at least $2^{N/8}/N^{O(1)}$ distinct $S^3$ triangulations and at least $\exp((N/852)\log N-O(N))$ distinct triangulations of a single nonspherical manifold.

For even $k$, the [common-corner construction](common-corner-inflation.md) gives an explicit marked complete link on $213k$ tetrahedra with a sphere triangulation and $\exp(\tfrac k2\log k-O(k))$ triangulations of $\#^{k/2}(S^2\times S^1)$. In the sphere and all the sheet involutions using a single transposition color, the three selected corner types per sheet give one corner per tetrahedron. Replacing each tetrahedron with the same 71-tetrahedron ball, framed at that corner, gives the common marking. In the original cyclic family the sphere and the large nonsphere family have no common marked triangular face. [Original obstruction](mixed-cyclic-links.md#a-common-marked-face-is-impossible-for-the-sphere-and-involution-sectors)

Set $k=2\lfloor N/852\rfloor$ and $m=N-213k-7=N/2+O(1)$. At size $m=4\ell+r$ take the [binary-cycle sphere family](sphere-link-chain.md) with the first $r+2$ blocks fixed to zero. Pad the first $r$ blocks and mark the joining triangle between the two unpadded fixed blocks $r$ and $r+1$, numbering the blocks from zero. The link isomorphisms agree on this marking, since the two blocks are fixed and the local padding sites are disjoint from them. Fixing two more blocks loses only a constant factor in the word count. The link and marking are read from the padded all-zero word.

Form the marked sums of the $213k$-tetrahedron families with this marked sphere family. They all have $N$ tetrahedra and the same complete link. Fixing the first summand to be the sphere gives at least $2^{m/4}/N^{O(1)}$ sphere outputs, by the bound on recovery of the marked connecting subcomplex. Fixing any second summand gives at least $\exp(\tfrac k2\log k-O(k))$ nonsphere outputs, since the loss from forgetting the marked connecting subcomplex is only polynomial. All these nonsphere outputs triangulate $\#^{k/2}(S^2\times S^1)$. Forgetting orientations changes either lower bound by at most a factor of two.

The end-to-end check uses $k=2$ and two binary-cycle spheres of size $12$. The four possible sums have distinct isomorphism signatures and identical rooted complete link tables at size $445$. Regina recognizes two as spheres. The other two have first homology $\mathbb Z$, as required here. The verifier also recovers both original face-pairing tables from each marked sum. [Run the verifier with `--mixed`](verify_marked_sum.py)
