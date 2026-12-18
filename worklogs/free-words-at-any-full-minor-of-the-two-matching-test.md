# Free words at any full minor of the two-matching test

In the [three-block action of the flag mother](eliminating-both-fibre-permutations-by-two-schreier-forests.md), let $m=2s+1$, $A(i)=-i$, $B(i)=1-i$, and let $X,Y$ be involutions with one fixed site each. Put $R=BYXA$ in rightmost-first notation and $2g=m-c(R)$. Write $\mathcal C$ for the alternating circuits of $B,X$ and $\mathcal D$ for those of $A,Y$, omitting each bank's one path. The [signed overlap matrix](signed-intersections-of-alternating-coset-cycles.md) is $H_{CD}=\sum_i z_C(i)z_D(i)$, where $z_C,z_D$ take alternate signs around their circuits and vanish off them.

Suppose $H[I,J]$ is any nonsingular $g$ by $g$ minor over the rationals. There is an exact presentation of the **full filled point stabilizer** with $g$ generators indexed by $I$ and $g$ words indexed by $J$. In particular every nonzero minor of that size has the same absolute determinant, equal to the order of the abelianized stabilizer.

## The two-letter substitution

Use the numerical representatives $-s,\ldots,s$, and introduce one free generator $z_C$ for each $C\in I$. Orient each such circuit. For $1\le i\le s$, let $B_i$ denote the edge between $i$ and $1-i$. If $B_i$ is on a chosen circuit $C$, put $b_i=z_C$ when its orientation goes from $i$ to $1-i$, and $b_i=z_C^{-1}$ in the other direction. On every remaining $B_i$ put $b_i=1$. Set $b_{s+1}=1$.

Orient a circuit $D\in J$ and walk around it. Omit the $Y$ steps. At its $A$ edges, append
$$
  j\longrightarrow -j:\quad b_j b_{j+1},\qquad
  -j\longrightarrow j:\quad (b_j b_{j+1})^{-1}
  \qquad(1\le j\le s).
$$
Impose the resulting cyclic word. This prescription uses at most $2s-1$ letter occurrences in total, as each $A$ edge can occur in at most one selected circuit and the final edge contributes at most one letter.

## A basis in one bank

Use the [rotation with $R$ as face permutation and the two dart cuts](two-planar-cuts-of-the-relative-schreier-matchings.md). Its face group is the based edge-path group modulo its facial returns. Order the $X$ and $Y$ sites on its numerical rim as in that construction. Draw the $B_i$ turns on the $X$ sites in its interior. Alternating $B,X$ circuits are disjoint simple edge cycles. Any dependence of their classes modulo faces over $\mathbb Q$ gives the same dependence of the corresponding rows of $H$, by signed intersection with all the $A,Y$ cycles. Thus the $g$ classes of $I$ are independent. Cutting these $g$ circuits gives a single component by the cut rank formula, and the equality of dart Euler counts gives a planar rotation.

Regard the two new cap faces of each circuit temporarily as boundary cycles. Fill these boundary cycles as well as the old faces. The resulting edge-path group is trivial: contract a spanning tree in the connected planar map and delete the remaining edges in dual-tree leaf order. Equivalently, in the cut graph any two paths with the same endpoints agree after imposing the old face words and the individual boundary words.

Sew the respective boundaries together, retaining the added relations that their words are trivial. Choose one transverse crossing of each seam, oriented to give $z_C$. Any original loop now reduces to the word of its successive signed seam crossings, since each intervening path lies in the cut piece. Conversely, any crossing word is realized by joining its successive ends in the connected cut piece. A path homotopy across a seam introduces or deletes inverse crossings, and a path remaining in the cut piece has empty crossing word. Equivalently in a graph presentation one can join the two boundary copies by a separate transverse edge at every port, with a square relation between consecutive edges. After trivializing paths in the cut piece those relations identify all the transverse edges of a circuit up to orientation, leaving one free edge per circuit. The wraparound square has the same boundary identification because each seam has two consistently oriented sides. This proves that the $R$ rows and the rows of $I$ leave exactly $F_g$. Every other circuit in $\mathcal C$ misses those seams and already reads the identity.

Draw the $A$ turns on the $Y$ rim sites in that same interior. In increasing numerical order a $Y$ site precedes its $X$ site. The intervals cut off by $B_1,B_2,\ldots,B_s$ are successively nested. A turn $j\to -j$ starts inside interval $j$, ends outside interval $j+1$, and crosses exactly the arcs $B_j,B_{j+1}$ in that order when $j<s$. At $j=s$ it crosses just $B_s$. This can also be read in the expanded rotation by splitting at the shared-index crossings. The outer $Y$ steps have no crossings. Choose the sign of each free edge so leaving the inside of an arc directed from its positive to its other endpoint contributes the positive generator. This proves the displayed substitution, including the order of its two letters.

For the other bank the same cut argument applies to $J$, since its $g$ circuit classes are independent. Already modulo just the $R$ rows and $J$, every omitted $\mathcal D$ circuit is trivial. Thus $I$ and $J$ suffice for the entire native group. For the determinant assertion, orient each alternating sign row to be negative at the start of its fixed-matching steps. The exponent of $z_C$ in a displayed word of $D$ is precisely $H_{CD}$: an oriented $A_j$ step contributes one sign product at each of its ends lying on a selected $B$ edge. Changing initial signs only changes rows or columns by an overall sign. The abelianization of the balanced nonsingular presentation has order $|\det H[I,J]|$, proving the assertion for every choice.

There is also a one-sided version. If $I$ has size $g$ and its cut is connected, the same free presentation holds using **all** the $\mathcal D$ rows, regardless of the rank on the second bank. To use this as a sufficient condition one may instead exhibit $g$ selected $B,X$ circuits whose substituted opposite words normally generate $F_g$, and check $c(R)=m-2g$. The exponents of those words then have rank $g$, so independence and connectedness of the first cut follow. This separates the numerical return-cycle condition from a group test on words that only use consecutive pairs of entries in the list $b_1,\ldots,b_s,1$.

## Unique recovery in the four-site circuit family

Use the coordinates of the [paired-step presentation](a-free-group-on-a-matching-of-the-steps-of-one-path.md). Here $m=4g+1$, $A,U$ give a prescribed path, $B$ commutes with $U$ and fixes $4g$, $A,B$ give a path, $V$ is noncrossing in $UA$, and $Y=BVB$. Let $u$ be the number of alternating $U,V$ circuits, and $v$ the number of alternating $A,Y$ circuits, excluding each path. On every passing input, $B$ is determined by the two matchings $V,Y$ alone. The number of passing inputs at fixed $u$ is at most
$$
                      C^m m^{2(g-u)},\qquad u\le g.
$$
In particular the range $g-u=O(m/\log m)$ is exponential even with every registration and every eligible noncrossing $V$ allowed.

To see the recovery, the pairs of $U$ edges carry the free letters $c_i$ of that presentation, with $c_{Ui}=c_i$, $c_{Bi}=c_i^{-1}$ and $c_{4g}=1$. If $\langle U,V,B\rangle$ has any orbit off $4g$, set all its letters equal to the nonidentity element of $C_2$ and the others to the identity. These assignments meet the signed pairing requirements. Since $Y=BVB$ preserves the orbit, every $c_i^{-1}c_{Yi}$ vanishes, contrary to passing. Thus this group is transitive. Its subgroup $\langle U,V,Y\rangle$ is normalized by $B$ and has index at most two. Its orbits consequently have the same size, and $m$ is odd. It is itself transitive. Start at $4g$ with known image $4g$ and propagate $B$ along each of the three named arrows by commuting with $U$ and interchanging $V$ and $Y$. This determines every image.

The $v$ opposite words must normally generate $F_g$, so $v\ge g$. Since $B$ commutes with $U$, the permutation $UY$ has the same $2u+1$ cycles as $UV$, and $YA$ has $2v+1$ cycles. Form the usual bipartite rotation for the factorization $(UY)(YA)=UA$. Its numerical product is full, so one distinguished edge recovers all site names. It has exactly $m-(2u+1)-(2v+1)+1=2(2g-u-v)$ edges outside a spanning tree. In particular $u+v\le2g$. Encode a rooted plane spanning tree, all extra-slot positions in its corners, and the pairing of the slots across the two sides. Only the latter requires more than an exponential number of possibilities, at most $m^{2(2g-u-v)}$. This recovers $UY$ and hence $Y$. There are only $m\,\mathrm{Cat}_{2g}$ possible noncrossing $V$, since its fixed point and the noncrossing perfect matching on the remaining sites specify it. The unique recovery of $B$ proves the bound.

[Checks against the native free words, signed overlaps and finite-group assignments](verify_free_words_at_full_matching_minor.py)
