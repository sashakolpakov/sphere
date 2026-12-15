# Scheduling two-edge caps by a binary intersection matrix

An invertible binary minor gives a schedule for a whole family of handle cancellations. The data needed are the circular orders of true face germs around six edges and the incidence conditions below. The handle intersections on the kernel of the matrix determine whether the unused handles can all be capped after the last repair. This removes the need to guess a chronological order of fillings.

## The hypotheses in the six-pole construction

Start with the compact genus-$k$ source, cone its boundary to $Q$, and use a single true edge $QV$. A handle curve $B_i$ is a digon in the link of $Q$. Its two sides use triangles $QVs_i$ and the same true $Qs_i$ direction. Its two different spatial spokes $Vs_i$ give the corresponding loop in the compact source. Require the $s_i$ to be distinct, and these $k$ loops to normally generate the fundamental group. [Source and free generators](a-permanent-numerical-edge-after-two-different-torus-fillings.md)

For a possible repair choose two private spatial vertices $a,b$. Each has a fan of six triangles with successive temporal vertices $K,T,U,Q,V,W$ and this spatial vertex as tip. The fans have the same six true temporal edges. At each tip consecutive triangles share the required true radial edges. Require the six temporal materials to be distinct, the tips to be distinct from them, and the boundary hexagon and both fans to be embedded individually. Use different tips for different repairs, disjoint from the $s_i$. In each temporal edge link, a tip specifies the actual face germ of its fan. Thus a repair specifies a chord on each of six oriented circles. Different repairs can use different true temporal edges along the five rows other than $QV$.

On every one of those other five circles require the repair chords to be pairwise noncrossing. Also require the repair chords to be pairwise noncrossing on the initial $QV$ circle. Across different chords endpoints are distinct. For a marked $VW$ bank require that no repair chord separates two of its chosen angular sectors and that its material and edge labels survive away from the repair tips. Several separately ordered banks are allowed. This condition covers a cut in any gap between banks.

On the initial $QV$ circle let $I(B_i,F_j)$ be 1 if the two face germs of $B_i$ alternate with those of repair $F_j$, and 0 otherwise. Require all the indicated positions to be distinct. Form the matrix $C=(I(B_i,F_j))$ over the field with two elements.

Let $A=(I(B_i,B_j))$ be the symmetric alternating matrix of the handle chords. Select $f$ repair columns that are linearly independent and use just these columns for $C$.

**Scheduling claim.** If $A$ vanishes as a bilinear form on $\ker C^\top$, one can cap all $k$ handles using exactly $f$ repairs. Each cap uses 12 tetrahedra and each repair uses 28. The result is a closed three-sphere and the designated banks retain their respective orders. In particular $k-1$ independent columns always suffice since an alternating form vanishes on a line. The condition also permits fewer repairs when the handles left over after elimination can be capped on disjoint angular intervals or nested intervals. On this criterion the minimum possible $f$ is at least $\operatorname{rank}(A)/2$ by the dimension bound for a totally isotropic subspace.


## One pivot

Pick a nonzero entry $I(B,F)$. Capping the simple digon splits the rotation of $QV$ at the two $B$ germs. The two ends of $F$ now lie on different true $QV$ edges. Its other five temporal edges still coincide at its two tips. The two six-triangle fans form an embedded bigon disk: abstractly they are joined along the five-edge path complementary to $QV$ in the common hexagon. The two remaining $QV$ edges bound the disk. Fold this disk using the two cones on the standardized bigon. The old $QV$ directions become the same true edge. In a link of each of the five interior temporal edges the fold cuts the old circle at the two selected germs. Noncrossing ensures that the two tips of every still-unused repair on that edge stay together on one daughter. Whole marked banks likewise stay together in their original cyclic order. The old tetrahedra on the unused fan faces are attached along the same true spokes, since their tips were disjoint from the cuts. [Native fold](verify_folding_an_embedded_bigon.py)

To compute the change in all remaining intersections, orient $QV$ from $Q$ to $V$ and orient its link by the three-manifold orientation. Joining the two daughters respects these orientations. Up to intervening new sectors, which contain no old endpoints, the combined move changes the circular word
\[
 b_1\ A\ f_1\ B'\ b_2\ C'\ f_2\ D
 \quad\longmapsto\quad A\ D\ C'\ B'.
\]
Here $b_1,b_2$ belong to the cap and $f_1,f_2$ to the repair. Indeed, split the word at $b_1,b_2$, open the resulting circles at $f_1,f_2$, and concatenate them. For any two remaining chords $e,h$ this gives
\[
 I'(e,h)=I(e,h)+I(e,B)I(F,h)+I(e,F)I(B,h)\pmod 2.
\]
One can verify the identity by putting the four remaining endpoints in the four open intervals of the displayed word. Orders within each interval are unchanged. Equivalently, its correction term counts the pairs of endpoints of $e,h$ in intervals whose relative order changes; pairs internal to either chord contribute equally to the two readings.

For two remaining repairs the correction vanishes. For a remaining handle and repair the matrix changes by adding the outer product of the pivot column and row, then deleting that row and column. This is binary Gaussian elimination at a nonzero pivot. Its rank drops by exactly one. If the pivot is at handle $p$ and column $h$, replace each unused handle basis vector $e_i$ by $e_i+C_{ih}e_p$. These vectors form a basis of the kernel of the pivot column. Pairing them with the unspent repair columns gives exactly the new rectangular matrix. Pairing them with one another under $A$ gives
\[
 A'_{ij}=A_{ij}+C_{ih}A_{pj}+A_{ip}C_{jh},
\]
again exactly the interlacement after the geometric pivot. Thus after $f$ pivots the remaining handle chords have intersection matrix the restriction of $A$ to $\ker C^\top$ in the resulting basis. Under the stated hypothesis these chords are pairwise noncrossing. A cap now splits a circle without separating the two ends of any other handle on that circle. Induction caps all the remaining handles without a further repair. The argument allows $f=0$.


At a cap, the handlebody group is quotiented by the normal closure of the spatial two-spoke loop, by pushing the boundary digon down the cone. A disk fold preserves the compact manifold. The disk is disjoint from the other spatial spokes except at their common endpoint $V$, so the unconsumed loops represent their original classes under this identification, up to change of basepoint. A regular neighbourhood of the disk gives the identification outside the repair and contracts the local change at $V$. Independence of the $k$ generating classes in the first homology of the genus-$k$ handlebody implies that successive boundary compressions are nonseparating. The final boundary sphere is capped, and the Poincaré theorem gives the claimed topology.

## What repeated exterior buffer cuts contribute

In a paired source write $X_i,Z_i$ for two handles whose left mouths share a middle vertex. A left repair enclosing exactly their two lookup sites has intersection column $e_{X_i}+e_{Z_i}$. A buffer repair enclosing the entire right bank of the $X_i$ and no other lookup has column $\sum_i e_{X_i}$. Duplicating that buffer interval any number of times gives the same column. Thus these choices alone on $r$ pairs give rank at most $r+1$ for the $2r$ handles. Reaching $2r-1$ independent repair columns needs additional choices that distinguish individual pairs. With fewer columns the restriction of $A$ to their common kernel must be checked. A repair in a right-hand gap that separates one lookup while preserving the recorded common middle would give such a column.

## Paired mouths and an ordered right bank

Here is an application where an explicit family of columns suffices. Take $2r$ handle chords. The two left ends $X_i,Z_i$ of pair $i$ are consecutive in the reduced left word. Each has its other end on the right. On the right, let the pairs be nested. Reading their first occurrences gives an arbitrary order $\pi$ and reading their second occurrences gives its reverse. Either member of the pair may occupy its first right position.

Write $D_i=e_{X_i}+e_{Z_i}$. For $i\ne j$, $A(D_i,D_j)=0$. Indeed, the two short intervals between adjacent left ends are disjoint. Count intersections of the two sums by joining the ends of each pair within the left and right intervals. The parity of the intersections is the alternation of their two right pairs, which vanishes for nested right pairs. Equivalently, in the sum of the four elementary interlacements all left-order terms cancel and the four right-order comparisons contribute even parity.

If admissible left-only repairs give columns spanning the $r$ pair indicators $D_i$, then $\ker C^\top=\operatorname{span}(D_i)$, so the theorem finishes the sphere with $r$ repairs. Nested left prefix columns $D_1, D_1+D_2,\ldots,\sum_i D_i$ suffice as well. All right-hand marked sectors may remain on one untouched true $VW$ edge. That edge alone reads an ordered list of anonymous material vertices. The factorial count requires information from which their original left order can also be reconstructed in the final table.

There is additional freedom in the placement of the two right ends. Index pairs by increasing nesting depth. In the mixed pairing matrix $A(D_i,e_{X_j})$, every entry strictly above the diagonal is one and every entry strictly below is zero: the right $X_j$ germ is inside the right interval of pair $i$ precisely for $j>i$. The relative order of the adjacent left ends and of the two right ends sets the diagonal. Choose the first and second right mates in each pair so that the diagonal starts $0,1,0,1,\ldots$. Rows $2h-1$ and $2h$ then agree. Since all the $D_i$ pair trivially with each other, every $D_{2h-1}+D_{2h}$ belongs to the radical of the full handle form. These are $\lfloor r/2\rfloor$ independent vectors. Hence for every relative permutation $\pi$ these $2r$ handle chords have
\[
 \tfrac12\operatorname{rank}(A)\;\le\;r-\tfrac12\lfloor r/2\rfloor.
\]
This estimate preserves the entire input stock. To turn it into a saving in actual repairs requires admissible repair columns with a sufficiently large totally isotropic kernel. Rank alone supplies no such columns.
