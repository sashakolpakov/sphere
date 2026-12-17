# Six return words on one block of a cubic sphere action

In the [four-involution restriction](a-fourth-involution-that-repairs-sparse-homology-ranks.md), require all four named involutions to exchange the two blocks of a common bipartition. A transitive registration on two blocks of size \(m\) then reduces exactly to arbitrary transitive permutations \(X,Y,Z\) on **one** block. In the rank-three free group with these images the full sphere test is that the first returns of
\[
            x,\quad y,\quad [x,z],\quad [y,z],\quad
            xy^{-1}z,\quad x^{-1}yz^{-1}
\]
normally generate the point stabilizer. Here \([p,q]=pqp^{-1}q^{-1}\). This retains the original cubic construction with \(48m\) sheets over the mother group. Both three-letter returns may move sheets independently of whether the commutators move them.

## Passing to the index-two subgroup

Fill the single-letter returns in the original four-generator action. Every generator is fixed-point-free, so this gives the point stabilizer in \(L=C_2*C_2*C_2*C_2\). The parity kernel \(K\) of \(L\) is free on \(x=ab,y=cb,z=db\). Indeed \(L\) is the semidirect product of the free group on these letters by \(b\), acting by simultaneous inversion of the generators. Use the \(b\)-edges to identify the minus block with the plus block. Conversely, given a triple on the plus block, let \(a,c,d\) act from plus to minus by \(X,Y,Z\), respectively, and in reverse by their inverses. Let \(b\) swap the blocks by the identity. The action is transitive precisely when the triple is transitive, and the point stabilizer lies in \(K\).

The two even words \(ab,bc\) are \(x,y^{-1}\). Their opposite-block conjugates impose the same return classes. The even mixed word \(acdb\) is \(xy^{-1}z\), and its opposite-block conjugate is \(x^{-1}yz^{-1}\). Every orbit of the odd word \(abd=xzb\) meets the plus block, and its successive plus-block visits follow its square \([x,z]\). The same argument for \(bcd=y^{-1}zb\) gives \([y^{-1},z]\), conjugate to \([y,z]^{-1}\). Changing a word by conjugacy or inversion leaves its family of transported return relators unchanged. This proves the displayed test.

The bipartition of a transitive four-involution action is unique up to exchange because every named edge joins opposite parts of its connected graph. The effect of swapping the parts on the triple is simultaneous generator inversion. For example, requiring \(X\) to be a full cycle while allowing arbitrary \(Y,Z\) leaves at least \((m!)^2/(2m)\) inequivalent four-involution registrations before the six-word test. The full cycle makes every triple transitive and its centralizer has size \(m\).

## The two punctures and the single-puncture specialization

The parity kernel describes a torus punctured twice. For an elementary presentation check set \(u=xy^{-1}z\), so that \(z=yx^{-1}u\). The triple \(x,y,u\) is a free basis. The second puncture word \(x^{-1}yz^{-1}\) is cyclically conjugate to \(u^{-1}[x,y^{-1}]\). Their product, in these choices of basing, is a commutator. Filling just these two return families therefore produces the fundamental group of the closed oriented surface obtained by branching over the two punctures. If the two permutations on the \(m\)-site block have transposition lengths \(s,t\), Euler characteristic gives genus \(1+(s+t)/2\). The other four families supply the subsequent normal relations. This makes it possible to measure how much genus is introduced at either puncture directly from the permutations.

If \(XY^{-1}Z=1\), every conjugate of \(u\) is a first return. Eliminate \(z=yx^{-1}\). The second puncture and both commutators with \(z\) become conjugates of \([x,y]\) or its inverse, leaving precisely the [origami presentation](pure-triple-origamis-encode-sphere-triangulations.md) with returns \(x,y,[x,y]\). The mixed case in the displayed test retains the additional commutator relations. The [triangular-cylinder decoder](triangular-cylinder-origamis-give-linear-sphere-records.md) bounds the particular triangular certificates in the single-puncture specialization.

The [checker](verify_two_block_cubic_six_words.py) compares abelianization and successful trivial simplification against the native degree-24 construction on transitive triples. It also checks the single-puncture elimination against the two-generator presentation. The factorial inventory is prior to normal generation; these computations do not establish that a superexponential portion of the inventory passes.

## A normal cyclic subgroup bounds the four-involution specialization

If \(X,Y\) and **both** puncture permutations are involutions (fixed points allowed), at most \(\exp(O(m))\) simultaneous conjugacy classes at degree \(m\) have finite residual group. All four lifted pants pieces can have genus zero throughout this specialization. The bound instead uses an invariant block system forced by the four exponent relations.

In fact put \(p=xy\) and \(t=pz\). After imposing squares, the group acting has presentation
\[
 J=\langle x,y,z\mid x^2=y^2=(pz)^2=(pz^{-1})^2=1\rangle.
\]
The normal closure of these squares is contained in the transported first-return relations for the corresponding permutations, including at shorter orbits. Also \(xp^2x=p^{-2}\), and
\[
 z p^2 z^{-1}=(zpz)(z^{-1}pz^{-1})=p^{-2}.
\]
Thus \(\langle p^2\rangle\) is normal in \(J\). Its cycles in a transitive action have a common length \(L\), defining \(k=m/L\) blocks. On them the resulting action factors through
\[
 J/\langle p^2\rangle
   =\langle x,y,t\mid x^2=y^2=t^2=(xy)^2=1\rangle .
\]
Indeed \(p\) is now an involution commuting with \(x,y\), and \(z=pt\). The two puncture words become \(t,ptp\). Direct substitution gives \([x,z]=p(xt)^2p\) and \([y,z]=p(yt)^2p\).

Make a triangle per block and pair each edge of each of the three types by the respective involutions \(x,y,t\), leaving fixed edges on the boundary. This is a connected compact surface. A vertex link is an alternating cycle or path on two colours. Its fundamental group is the point-stabilizer quotient with singleton and all pair first returns filled in these three matchings: the singleton returns identify each matching with undirected edges, the pair circuits fill dual two-cells around interior vertices, and at a boundary vertex the path return walks back along the path. The extra relation \((xy)^2\) in the block group already holds after these fillings.

The original residual group surjects onto this surface group. The point stabilizer upstairs maps onto the block stabilizer downstairs, because a lift fixing the chosen block can be adjusted by a power of \(p^2\) to fix the chosen site. All the upstairs relators descend to powers of transported returns of \(x,y,t,xt,yt\) or their conjugates, by the displayed word identities. If the upstairs residual is finite, the surface is a disk, sphere, or projective plane by the classification of compact surfaces. There are \(C^k\) possibilities for the three named matchings on the blocks up to relabelling, for an absolute \(C\). For disks and spheres use the exponential rooted plane-map bound, adding a marked coned boundary in the disk case. A projective plane lifts to a sphere on twice as many triangles, with a deck involution specified by the image of one flag. The finite edge-colour choices cost another exponential factor.

Choose an origin on each clock cycle. The lifts of each of \(x,y,t\) reverse \(p^2\), so each is determined on a block by its value on the chosen origin. There are at most \(L^{3k}\) choices after fixing the three block permutations. Summing \(C^k L^{3k}\) over \(kL=m\) proves the bound. This theorem applies even when the clock is trivial. It leaves open the case where any one of the four named permutations has higher order.
