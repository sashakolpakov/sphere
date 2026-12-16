# Reordering fixed-point gaps in spherical permutation actions

Let a rooted rim be a full cycle \(r\) on \(k\) indices. Keep two named permutations \(L,Q\) on these indices. In the [single alternating polygon](splicing-crossing-sphere-orders-into-a-single-alternating-polygon.md) coordinates the red rotations are \(a=rL^{-1}, b=Qr^{-1}\), and the blue rotations are \(Q,d=ar^{-1}\). On the two copies of the indices fix the within-pair swap \(V\), the swap \(R:O_i\leftrightarrow E_{ri}\), and put \(X=a\sqcup b\). The four native matchings are \(I,V,X,XR\). Write \(c(p)\) for the number of cycles, including fixed points.

**Reordering theorem.** Start with any such sphere, choose a nonempty set \(S\subseteq\operatorname{Fix}(Q)\), and let \(A,B,H\) be the first returns to \(S\) of \(a,b,r\). Choose any permutation \(t\) of \(S\), extended by the identity. The new rim \(r'=tr\) is full exactly when \(tH\) is full. Subject to this, the new input gives a sphere exactly when
\[
             c(tA)+c(Bt^{-1})=c(A)+c(B).
\]
Thus all the new normal-generation tests from a single successful seed are settled by cycle counts. Once the current \(L,Q\) act transitively on the marked sites in the sense that one joint orbit contains \(S\), at most \(4^{|S|}\) such reorderings on these named sites pass. Without this orbit assumption a factorial number of named reorderings can represent repeated copies of the same unmarked input.

## Identical relators and the rank calculation

Let \(o_R,o_B\) count the red and blue orbits. Make a bipartite graph with those orbits as vertices and an oriented edge \(D_i\) for each site joining the two containing orbits. Attach the cyclic squares
\[
                         D_{ai}D_i^{-1}D_{Qi}D_{ri}^{-1}.
\]
Their consecutive letters meet since \(a,b\) preserve red orbits, \(Q,d\) preserve blue orbits, \(dri=ai\) and \(bri=Qi\). With planar red and blue components the resulting fundamental groups are exactly the [native return quotients](two-planar-permutation-maps-and-the-remaining-sphere-relators.md). Both planarity and triviality follow for an input sphere. The square complex is defined even without these conditions.

Identifying all vertices gives the presentation on every edge symbol with no spanning tree erased. For a complex with \(v\) vertices and \(u\) components its group after this identification is the free product of the component fundamental groups and a free group of rank \(v-u\). This follows by joining every vertex to an auxiliary vertex by a new edge, then contracting the star. Alternatively first contract a spanning tree in each original component and keep one new edge into it. The other new edges freely generate the indicated factor.

The new rotations are \(a'=ta, b'=bt^{-1}, Q'=Q,d'=tdt^{-1}\). The blue map is conjugate to its original since \(Q\) commutes with \(t\). Replacing \(D'_j\) by \(D_{t^{-1}j}\) gives exactly the old freely reduced list of squares. At a site of \(S\) the middle two letters cancel, and outside \(S\) both middle indices are fixed by \(t\). Thus the identified-vertex group remains free of rank \(o_R+o_B-1\). If the full table now has \(u'\) components, denoting its new red orbit count by \(o'_R\), this gives
\[
 o'_R-o_R\le u'-1 .
\]
Indeed the new free factor on the vertex identifications alone has rank \(o'_R+o_B-u'\). The new component groups are free as subgroups of the fixed free group. When the two displayed free ranks agree, abelianization forces each component group to be trivial.

The red face permutation \(b'a'=ba\) stays fixed. The oriented map Euler formula and initial red planarity give
\[
 2(o'_R-o_R)-2g'_R
  = c(a')+c(b')-c(a)-c(b)
  = c(tA)+c(Bt^{-1})-c(A)-c(B)=:\Delta ,
\]
where \(g'_R\) is the sum of the new red genera. Only cycles meeting \(S\) change, giving the first-return identity. For a full \(r'\), the two fixed involutions already act transitively on the doubled set, so \(u'=1\). Hence \(\Delta\le0\). At equality the red map is planar, the free ranks agree and all groups vanish. Conversely a sphere has planar red orbits and trivial group, forcing equality. This proves the test.

More generally \(u'\) counts the orbits of \(\langle L,Q,r'\rangle\). Indeed the within-pair swap identifies the two layers, the two fixed swaps give \(r'\), and the restrictions of \(X'\) give \(a',b'\), whence \(L,Q\). Each \(r'\)-cycle meets \(S\) since the old rim was full and only incoming arcs to \(S\) change. If \(h\) old joint \(L,Q\)-orbits meet \(S\), this proves \(\Delta\le2(h-1)\) for *every* \(t\), including rim-splitting ones. In particular choose \(t=A^{-1}\). The transposition-length triangle inequality gives the other direction in
\[
 0\le |S|+c(BA)-c(A)-c(B)\le 2(h-1).
\]
At \(h=1\) any passing \(P=tA\) lies on a transposition geodesic between the identity and \(BA\): its complementary permutation is \(BA P^{-1}\). Such a geodesic acts separately on the cycles of \(BA\) and is a noncrossing permutation on each. The number is \(\prod_J\operatorname{Cat}_{|J|}\le4^{|S|}\). The invariant also explains why one cannot attach two parallel marked ports to a single joint orbit to distinguish factorial orders: on those two sites both first returns are the same transposition, giving defect two.

## The symmetry index and cutting all the marked sites at once

Put \(s=|S|, D=BA, K=A^{-1}H\), and write \(P=tA\). The criterion on one seed becomes the following exact number of named successes:
\[
 M=\#\{P\in S_s:c(PK)=1,\ c(P)+c(DP^{-1})=c(A)+c(B)\}.
\]
It has an intrinsic conjugacy denominator. Delete from the old rim just those arrows landing in \(S\), leaving directed paths, each starting at a marked site. Let \(G\) preserve \(L,Q\), the marked set and this partial successor. It acts faithfully on \(S\), since a permutation on the initial sites determines its action on the entire paths. Any two passing rims are equivalent with \(S\) marked precisely when they are conjugate by \(G\): the deleted arrows are intrinsically specified by their targets. Conversely every member of \(G\) takes the old rim to another shuffle. Recomputing the three first returns there gives \(tA,Bt^{-1},tH\), so \(D,K\) are unchanged. Consequently \(G|_S\le C(D,K)\). A full rim has stabilizer of size at most \(s\) in \(G\), determined by the image of one marked site. The number of marked equivalence classes is between \(M/|G|\) and \(sM/|G|\). Forgetting the marked subset costs at most \(\binom{k}{s}\).

In particular conjugating \(P=A\) by any member of \(C(D,K)\) keeps both tests. The stabilizer of \(A\) inside this centralizer commutes with the full cycle \(AK=H\), so has size at most \(s\). This gives at least \([C(D,K):G]/s\) marked equivalence classes. To obtain factorial growth by repeating a finite pattern, it would suffice for two separate \(\langle D,K\rangle\)-orbits to be tied together inside one connected component of the partial successor and \(L,Q\). The following equality settles that possibility for every successful seed, even when the selected red edges are disconnected.

Let \(o\) be the number of orbits of \(A,B\) on the marked sites, \(f=c(D)\), and let \(h\) be the number of orbits of \(D,K\). The partial successor together with \(L,Q\) has **exactly these same \(h=1+f-o\) components**, identified by their intersections with \(S\). Moreover they can all be closed up as spheres by an explicit shuffle using exactly their original sites.

To prove the component equality, first observe that \(K\) and \(DK\) preserve every partial-successor component. From \(i\in S\), walk down its rim path to the predecessor of \(Hi\), then apply \(L\). This is the first step of the backward \(a\)-walk from \(Hi\) since \(a^{-1}=Lr^{-1}\). Continue to the next mark: every subsequent backward rim step starts outside \(S\) and is present. This reaches \(A^{-1}Hi=Ki\). Using \(Q\) in place of \(L\) gives the forward \(b=Qr^{-1}\) walk to \(BHi=DKi\). Thus every orbit of \(D,K\) lies in one partial-successor component. On the other hand, the bipartite graph of the orbits of \(A,B\) and of \(D,K\), with one edge for each cycle of their common permutation \(D\), is connected: together the actions contain the full \(H=AK\). Counting edges gives \(h\le1+f-o\).

Use the specific shuffle \(t=A^{-1}\). Its first rim return becomes \(K\), so adding the missing arrows to the partial successor leaves each of its components invariant. In fact the number of components of this full table equals the number for the partial successor with \(L,Q\). The restriction of the old red map to the selected edges is planar, by deletion; Euler gives \(c(A)+c(B)+f=s+2o\). Consequently \(\Delta=2(f-o)\). The previous vertex-rank and red Euler bounds force at least \(1+f-o\) full components. All inequalities are equalities, and the bipartite graph just constructed is a tree.

For the spherical closing, on each \(D\)-cycle put its sites in cyclic order and retain the adjacent pairs on a linear traversal of that cycle. Such pairs, taken across all the cycles, connect the cycles of \(K\) in each orbit of \(D,K\). Select a spanning tree on those \(K\)-cycles per orbit from these pairs, dropping loops. Form \(P\) as the product of the chosen transpositions, ordered within each \(D\)-cycle so runs of consecutive selected pairs form forward cycles. The order between different \(D\)-cycles can be arbitrary. Thus \(P\) is noncrossing on each \(D\)-cycle and \(c(P)+c(DP^{-1})=s+f\). In forming \(PK\) each transposition joins cycles: after any earlier selected transpositions, the joined \(K\)-cycles correspond to the components of the edges already used in the forest. Hence \(PK\) has one cycle in each packet. Use \(t=PA^{-1}\) to obtain exactly one full rim in each packet. No original site is added or removed. The new table has \(h\) components and \(\Delta=2(f-o)=2(h-1)\). The vertex-rank and red Euler inequalities are again tight. Every new red map is planar and all of the component group quotients are trivial, as claimed.

This construction distinguishes two possible sources for a large symmetry index. Permuting copies of a fixed finite decorated packet multiplies the symmetries of both groups in the index in tandem. Making many *different* decorations of the same packet type can enlarge the index; every such packet can itself be closed as a positive sphere. Any repeated finite library has only exponential ordering entropy after the simultaneous-conjugacy quotient. The independent [sector calculation](sector-potentials-and-interval-splices-in-the-split-return-model.md) also recovers the packet boundaries from additive relations.

## A positive crossing decoration and its count

Disjoint spherical rims can be joined at any two \(Q\)-fixed sites, one in each, by left multiplying their disjoint rim by the transposition of those sites. Both the \(a\)-cycles and the \(b\)-cycles of the sites merge. Their two red components merge, with the rest of the red partition unchanged, since both new cycle partitions just join the respective designated cycles. The red face permutation is fixed, so the merged component is planar. Blue is conjugate. The new rim is full. The identified-vertex group had rank \(o_R+o_B-2\) for the two spherical inputs, and the new rank contribution from its graph vertices alone is the same. Thus the joined input is spherical. The same proof applies at every later join.

A three-site seed uses \(r=(012), L=(021), Q=(12)\); the anchor is 0. Its rotations are \(a=(021), b=(01), d=(012)\). Both maps are connected planar. Killing \(D_0\) on the two-node incidence graph, row 0 gives \(D_2=D_1\) and row 1 then kills \(D_1\).

Start on \(m\) sites with \(L,Q\) independently noncrossing in the forward cyclic order and \(Q(0)=0\). They give spheres by the [two-bank calculation](splicing-crossing-sphere-orders-into-a-single-alternating-polygon.md): both \(c(a)+c(d)\) and \(c(b)+c(Q)\) equal \(m+1\). Immediately before each nonroot \(Q\)-fixed site insert an arbitrary finite sequence of the three-site seed. The join at the two fixed sites in different rims puts the whole new interval starting at its anchor immediately before the old fixed site. The old root stays discernible in the named rim. Each backwards \(L\)-three-cycle in the result is a marker, since every original \(L\)-cycle goes forward on its own support. Its three consecutive sites and its successor identify each interval and the original fixed site, even for consecutive markers. Removing them recovers the original pair and the decorations.

Writing \(H_k\) for the named sphere-producing registrations on a standard full rim of size \(k\), this gives the coefficientwise lower bound
\[
 \sum_{k\ge1} H_k z^k\ \ge_{\rm coeff} \sum_{m\ge1}\operatorname{Cat}_m z^m
 \sum_{j=0}^{m-1}{m-1\choose j}\operatorname{Cat}_{m-1-j}
             \left(\frac{z^3}{1-z^3}\right)^j .
\]
A marked nonempty chain contributes \(z^3/(1-z^3)\). Given the \(j\) marked nonroot singletons and the root singleton, the remaining noncrossing \(Q\) has exactly \(\operatorname{Cat}_{m-1-j}\) choices. For fixed \(t\ge0\), the \(l\)-th root of \(\sum_j{l\choose j}t^j\operatorname{Cat}_{l-j}\) tends to \(4+t\). Bound the Catalan factors between \(4^{l-j}/((l+1)(2l+1))\) and \(4^{l-j}\). It follows that
\[
 \limsup_{n\longrightarrow\infty}H_{6n}^{1/(6n)}
 \ \ge\ B=1/z_*,
 \qquad 4z_*\left(4+\frac{z_*^3}{1-z_*^3}\right)=1 .
\]
Indeed the series diverges for \(z>z_*\) near \(z_*\), proving the unrestricted limsup. The rooted outputs always fix the root under \(Q\); pad to the next multiple of six with at most five spherical singleton rims immediately before the root. For fixed input size, deleting exactly that many last sites recovers the original pair. The restriction to multiples of six therefore has the same lower exponential rate.

At \(k=6n\), the [prime template and wreath doubling](a-fixed-short-return-in-full-two-block-wreath-actions.md) retains all named registrations. The original \(R,V\) give just one alternating polygon with a designated dart, so its simultaneous centralizer after decoration has order one. With \(p\) the least prime greater than \(2k+6\), the fixed template gives \(S_{4p}\ge H_k/48\). Its fraction of successful transitive registrations is at least \(H_k/p!\). The strict gain over 16 is per original rim slot in this construction. An unbounded rate still requires a further source of inequivalent successful permutations.

The [checker](verify_positive_rim_shuffles.py) tests the freely reduced square lists and the two cycle counts against native sphere recognition, and checks that positive decorations can be decoded on a fixed named rim.
