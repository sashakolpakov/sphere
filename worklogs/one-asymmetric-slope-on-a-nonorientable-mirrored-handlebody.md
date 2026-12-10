# Linear sphere fillings with one asymmetric slope on a nonorientable mirrored handlebody

Let $T$ be a connected table of $n$ tetrahedra in the sense of Costantino–Frigerio–Martelli–Petronio (CFMP). Its dual relative handlebody consists of a handlebody $H$ with seam curves on its boundary. Assume $H$ is nonorientable. Write $E$ for a compact core of its oriented mirrored exterior $D(T)$ and $\rho$ for the mirror involution. Each seam gives a cusp torus, preserved individually by $\rho$. Slopes below are primitive and unoriented. [CFMP, definition of the oriented double and Theorem 2.1](https://arxiv.org/pdf/math/0402339)

Suppose some complete Dehn filling of $E$ gives $S^3$ and exactly one of its slopes is moved by $\rho$. Keep the invariant slopes on the other cusps. Then:

1. The partial filling is a solid torus. Its remaining cusp comes from a **one-sided** seam of $\partial H$.
2. The two primitive eigen-slopes of the mirror on that cusp meet twice. There are exactly two slopes meeting **both** of them once. Either of these two slopes completes the fixed partial filling to $S^3$.
3. These replacements give a triangulation of $S^3$ with $O(n)$ tetrahedra that recovers $T$ from a fixed palette. The estimate is uniform in the length of the original asymmetric slope. In particular, a family of $f_n$ distinct unlabelled tables satisfying this hypothesis gives at least $f_n$ distinct uncoloured spheres of sizes at most $Cn$, for an absolute $C$.

This gives a lower-bound search among genuinely nonorientable table presentations. The [orientable-half correspondence](../mirrored-link-surgery-graph-count.md#which-doubles-are-link-exteriors-in-the-sphere) identifies sphere-fillable exteriors there with sphere triangulations of the original table. A nonorientable table here can have an inverted edge and supplies a sphere through its mirrored exterior.

## The symmetry and the last solid torus

Start with the orientation cover of $H$. Identify the boundary sheets by the deck involution only over the complement of the open seam neighbourhoods. This constructs $E$. The mirror exchanges the sheets, with regular fixed patches over the unremoved boundary. The complement of its fixed set in $E$ is connected: the interior of the orientation cover is connected and every nonfixed boundary point can be pushed into that interior.

If every filling slope were invariant, the involution would extend over all solid tori. For the extension, take affine cusp coordinates carrying the slope to the meridian of a filling torus. A boundary involution preserving that slope sends meridional circles to meridional circles. Cone each such circle to the centre of its own meridian disk. The resulting disk-bundle action is an involution and agrees with the original affine action on the boundary. The construction can be made PL. A component of its fixed set containing an old regular mirror patch is a closed embedded surface in the filled manifold. Locally in dimension three the fixed set of an orientation-reversing locally linear involution is a surface or an isolated point. On the affine filling model this also follows directly from the disk reflections and rotations over fixed base points. In $S^3$ a closed embedded surface separates. The two sides of the old mirror patch can be joined inside $E$ avoiding the fixed set, contradicting separation. Hence every $S^3$ filling breaks the mirror on at least one cusp.

Now extend over just the specified invariant slopes. Let $V$ be the remaining compact manifold, with one torus boundary. If $\sigma$ is its asymmetric $S^3$ slope, $\rho\sigma$ is a distinct $S^3$ slope there. Viewed as the exterior of the filling core in the first $S^3$, $V$ must be the exterior of the unknot, by the Gordon–Luecke surgery theorem. Thus $V$ is a solid torus. Its meridian disk slope is unique and hence $\rho$-invariant. Gluing a solid torus to $V$ gives $S^3$ whenever its slope meets that meridian once. [Gordon–Luecke, Theorem 2](https://doi.org/10.1090/S0894-0347-1989-0965210-7)

At a two-sided seam the quotient cusp section is an annulus. The direction along the annulus and the double of a transverse interval are primitive mirror eigen-slopes meeting once. Whichever one is the disk slope of $V$, the other would give a fully invariant sphere filling. This rules out a two-sided last seam.

For a one-sided seam the quotient cusp section is a Möbius band. Use coordinates $(t,\theta)$ along and around it. One full trip along the seam identifies the transverse circle by a half-turn. In the universal cover take $\mu=(0,1)$ and $\lambda=(1,1/2)$, measuring transverse turns in whole revolutions. Reflection sends $(t,\theta)$ to $(t,-\theta)$. Consequently

$$
 \rho\mu=-\mu,\qquad \rho\lambda=\lambda-\mu.
$$

The primitive eigen-slopes are $\mu$ and $2\lambda-\mu$. A common distance-one neighbour has the form $p\mu+\lambda$ up to sign, with $|2p+1|=1$. The two choices are $\lambda$ and $\lambda-\mu$. They are interchanged by reflection and either works for either possible disk slope. This proof needs no disk construction in $V$. [CFMP, cusp lattices and Figure 7](https://arxiv.org/pdf/math/0402339#page=14)

## Tetrahedra, inverse and a half-handlebody test

Use the fixed truncated-octahedron chart in each of the $n$ doubled blocks. A cusp of degree $h$ has $O(h+1)$ squares. Each mirror eigen-slope and each of the two replacements above has a representative meeting $O(h+1)$ square edges, by the rectangular or half-turn lattice. A transverse curve of intersection one with the chosen slope has the same bound: on an annular cusp use the other coordinate; on a Möbius cusp use $\lambda$ for either eigen-slope and $\mu$ for either replacement. Their simultaneous slopes can be put on a collar with linearly many cells since on the flat torus their geometric intersection is one. Attach a meridional disk times an interval along its annulus, cone the remaining spherical boundary, and retain a pushed-in copy of the transverse curve as the filling core. Total cost is $O(n)$ by $\sum_e\deg(e)=6n$. Drilling the marked disjoint core link recovers $D(T)$. Its unmarked homeomorphism type recovers the original table by CFMP Theorem 2.1. Fixed-palette subdivision then gives the uncoloured count. [Marked core construction](../mirrored-link-surgery-graph-count.md#which-doubles-are-link-exteriors-in-the-sphere) · [Finite-palette encoding, Theorem 33](https://arxiv.org/pdf/2509.06275)

A sufficient test can be applied on the half before the last filling. Choose two-sided seams for ordinary 3-dimensional 2-handle attachments. Fill their cusps along the longitudinal eigen-slopes. At all other cusps except the distinguished one-sided seam restore the old seam by filling along the transverse meridian. These operations give the oriented mirror of the resulting compact half $W$ with one remaining Möbius seam neighbourhood $A$. The local half of a two-sided longitudinal filling attaches the ordinary 2-handle along its annulus. At a transverse filling the drilled seam is restored, including at one-sided seams, using the disk bundle of its normal plane in the oriented mirror.

Suppose $\partial W$ is one Klein bottle, $F=\overline{\partial W\setminus A}$ is a Möbius band, and $\pi_1(F)\to\pi_1(W)$ is an isomorphism onto an infinite cyclic group. Its generator reverses the orientation of $W$, since its boundary normal is a collar and the core of $F$ is one-sided. In the orientation cover $\widetilde W$ the preimage of $F$ is an annulus whose fundamental group generates $\pi_1(\widetilde W)$. The partial mirror is obtained by adjoining the mapping cylinder of that annulus's two-fold cover of $F$ to $\widetilde W$, up to collars. Van Kampen gives

$$
              \pi_1(V)=\langle a,b\mid a=b^2\rangle\cong\mathbb Z.
$$

Here $V$ is orientable with one torus boundary. The loop theorem supplies a compressing disk since $\mathbb Z^2$ cannot inject into $\mathbb Z$. Its essential boundary is nonseparating on the torus, so cutting along the disk leaves one connected manifold with sphere boundary. Restoring the disk as a 1-handle expresses $\pi_1(V)$ as its group freely joined with $\mathbb Z$. The cut manifold is therefore simply connected and is a ball by capping, Poincaré, and PL Schoenflies. This proves that $V$ is a solid torus and either canonical slope works. In particular the test applies when $W$ is the twisted disk bundle over the circle, with $A,F$ its two longitudinal Möbius bands.

## A native family with the required asymmetric cusp

Take one tetrahedron. Pair face 0 to face 1 by the vertex permutation $(01)$ and face 2 to face 3 by $(01)(23)$. Write $a,b$ for the corresponding oriented dual loops. The first dual handle is untwisted and the second is twisted. The edge $23$ gives a single-germ two-sided seam running once through $a$. The edge $01$ gives a single-germ one-sided seam running once through $b$. The other four germs form one two-sided seam: successive passages connect $12,02,13,03,12$, using the two $a$ passages in the same direction and the two $b$ passages oppositely. Those are all six germs. Compress the $23$ seam, restore the mixed seam, and leave $01$ as the exceptional cusp. The singleton $23$ curve traverses the $a$ handle once, avoiding $b$, so its 2-handle cancels $a$. The residual half is the twisted disk bundle over the circle with the longitudinal $01$ seam. The test gives $S^3$.

For every odd $q$ there is the connected cyclic lift with sheets $s\in\mathbb Z/q$, $a(s)=s$ and $b(s)=s+1$. The $q$ singleton $a$ compressions lift the same cancellation. The residual half is the connected degree-$q$ cover of the twisted disk bundle and is still twisted. Its one exceptional seam winds through all $q$ sheets and remains one-sided. This gives examples at every odd block count, with canonical sphere fillings of linear cost.

The cyclic lifts verify that the nonorientable condition is attainable through an unbounded range of sizes. They give one table per odd size. Superexponential growth would follow from a sufficiently large family of distinct tables passing the partial solid-torus test. Such a count remains open.

## A positive fraction of simultaneous half-integer choices

There is a second sufficient test with many remaining cusps. Starting with the nonorientable mirrored exterior, make any partial set of invariant fillings. Assume their result is homeomorphic to $V=F\times S^1$, where $F$ is an orientable sphere with $k\ge3$ open disks removed. The involution preserves each remaining boundary torus. Write $f$ for the common oriented circle fibre. The centre of $\pi_1(V)=\pi_1(F)\times\mathbb Z$ is exactly $\langle f\rangle$, so $\rho_* f=\epsilon f$ for one sign $\epsilon$ on all tori. Boundary tori inject on fundamental groups. A product section gives oriented curves $s_i$ with $\sum_i [s_i]=0$ in $H_1(V)$. The mirror reverses orientation on each boundary torus, so

$$
              \rho_*s_i=-\epsilon s_i+t_i f,
              \qquad \sum_i t_i=0.
$$

The sum follows by applying $\rho_*$ to the section relation; $f$ has infinite order. On the slopes $s_i+x_i f$ the action is $x_i\mapsto-\epsilon t_i-x_i$. Its centre is $x_i^*=-\epsilon t_i/2$. The two primitive eigen-slopes have distance one if $t_i$ is even and distance two if $t_i$ is odd. Thus the one-sided cusps are exactly the odd terms, and there are an even number $2u$ of them.

At a two-sided cusp take $x_i=x_i^*$, the invariant slope transverse once to $f$. At each one-sided cusp take either $x_i=x_i^*+1/2$ or $x_i=x_i^*-1/2$. These are precisely the two intrinsic common neighbours of its eigen-slopes. Since $\sum_i x_i^*=0$, taking $u+1$ plus signs and $u-1$ minus signs yields $\sum_i x_i=1$. Reversing these counts yields $-1$. Each slope is transverse once to the circle fibre. Its filling extends the circle bundle across a base disk without an exceptional fibre. The obstruction to extending the product section over the completed $S^2$ is $\pm\sum_i x_i$ by the boundary degree formula. The oriented circle bundles of Euler number $\pm1$ over $S^2$ have total space $S^3$ (the Hopf bundle and its reverse).

In fact $u>0$. If every cusp were two-sided, use the invariant section slope on $k-1$ cusps, making a circle bundle over a disk, hence a solid torus. Its fibre generates its fundamental group and meets the meridian once. Filling the last cusp along that fibre, also invariant, would give a fully invariant sphere filling, excluded above.

Among the $2^{2u}$ independent, uniformly weighted choices of these two slopes on the one-sided cusps, **exactly** the fraction

$$
                  \frac{2\binom{2u}{u+1}}{4^u}
                  =\Theta(u^{-1/2})                         \tag{S}
$$

gives $S^3$. Indeed the other signed sums give Euler number zero or absolute value at least two, distinguished from $S^3$ by first homology. All the slopes used are the short eigen-slopes or their common neighbours on the *original* cusp grids. The marked sphere therefore costs $O(n)$ regardless of $k$ or the complexity of a product section. The section supplies a proof of (S); it need not be drawn. Choices in (S) are on the specified cusps, before dividing by symmetries. For counting distinct input tables satisfying this test, drilling the marked cores still gives the CFMP inverse.

A concrete half for this test is an interval bundle over $F$ whose interval is reversed along a prescribed nonzero class $\chi\in H^1(F;\mathbb F_2)$. Take the remaining seam neighbourhoods to be its vertical boundary over $\partial F$. They are Möbius bands exactly on the boundary curves where $\chi$ is odd. Mirroring along the horizontal boundary gives a circle bundle over $F$: in the two interval copies a reversing transition both flips the interval coordinate and exchanges the copies, preserving the orientation of the doubled circle. As $F$ retracts onto a graph, this oriented circle bundle is trivial. Thus producing these half pairs by seam compressions suffices. Equation (S) removes a potential exponential loss at the final simultaneous filling. The count of distinct original tables that reach these half pairs is the open part of this route.

### A transfer directly from subgroup conjugacy classes

Fix a finite triangulated nonorientable handlebody $H_0$ of free rank at least two. For any conjugacy class of index-$d$ subgroups take its connected covering handlebody $W$ with the lifted mesh. Suppose $W$ has a family of disjoint simple boundary curves such that their annular or Möbius neighbourhoods form the actual vertical boundary of a twisted interval bundle over a connected orientable planar surface with at least three boundary circles and nonzero twisting class. The bundle structure can depend on the subgroup. Let $s$ count all passages of these curves through triangles of the lifted boundary, with at least one charged passage per curve. Then there is an uncoloured $S^3$ triangulation of size $O_{H_0}(d+s)$ encoding the covering type up to at most $24\,\#\{\text{tetrahedra of }H_0\}$ choices.

Indeed, put the curves in general position and incorporate their regular strips in a boundary collar. The disjoint segments in each boundary triangle cut it into polygons of linear total size in their number; keep each strand's two banks in its strip. A collar using this refinement leaves the original covered tetrahedra intact. Build its oriented mirror, retaining the interior preimage of the original $W$ with a separate simplex role. This is the connected ordinary orientation double cover $\widetilde W$ with its original lifted triangulation; its boundary now lies inside the added collar. The strip of a curve of length $h$ consists of $O(1+h)$ rectangles, with the last gluing either straight or reversed. Its mirrored cusp has exactly the rectangular or half-turn chart used above. The fillings from (S) therefore give a sphere of the claimed size, including all new solid tori. A global section or a triangulated projection onto the planar base is unnecessary.

Mark one complete tetrahedral flag in $\widetilde W$ and its image under the deck involution with distinct finite roles. An automorphism of a connected triangulated manifold is determined by the image of one complete flag: propagate across facets from the rooted tetrahedron. The two flags therefore determine the deck involution on the retained region; quotienting recovers the unlabelled triangulated $W$. A simplicial covering map back to the fixed $H_0$ is again determined by the image of one ordered tetrahedron. This proves the bounded multiplicity. The roles and flags can be encoded in a fixed-factor subdivision. Consequently if $M_d(s)$ distinct subgroup conjugacy classes admit such seam systems within budget $s$, at least $M_d(s)/O_{H_0}(1)$ sphere types occur through size $O_{H_0}(d+s)$. A superlinear logarithm in this last size is sufficient. Counting the cheaply realizable seam systems, rather than counting all free subgroups, is essential here.

## Why arbitrary monodromy on the other generator does not enlarge this cyclic family

More generally take any transitive $d$-sheeted rose cover with permutations $A,B$ for $a,b$. There is an exact rank calculation before killing the lifted $b$ seams. Write $w=ab^{-1}ab$ up to conjugacy or inversion, and $c(w)$ for the number of cycles of its sheet permutation. Let $Q$ be the fundamental group of the covered rose modulo **all** lifted $a$ and $w$ seam loops. Then for some explicit nonnegative integer $G$,

$$
                 b_1(Q)=1+G+\frac{d-c(w)}2.                 \tag{R}
$$

For the proof, thicken the rose as a once-punctured Klein bottle: $a$ is its two-sided fibre and $b$ reverses the fibre. Its boundary has word $w$ up to these conventions. Take the induced surface cover and cap each boundary lift by a disk. Killing the lifted $w$ loops has exactly this effect on the group. The resulting closed surface has Euler characteristic $-d+c(w)$. Cut it along all $c(A)$ disjoint elevations of the fibre $a$. Each component is orientable: before the boundary caps are restored it covers the surface cut along $a$, an annulus with an open disk removed. The caps do not affect orientability of those pieces.

Let $h$ be the number of cut components and $G$ the sum of their genera. Capping the two banks of every cut increases the total Euler characteristic by $2c(A)$. Therefore $2h-2G=-d+c(w)+2c(A)$. Imposing the lifted $a$ seam relations kills each edge circle in this graph of surfaces. Van Kampen gives the free product of the groups of the capped orientable pieces and a free group of rank $c(A)-h+1$. Its first Betti number is $2G+c(A)-h+1$, giving (R). The evenness of $d-c(w)$ also follows because the monodromy word contains each generator an even number of times modulo permutation sign.

There is a quotient onto the seam presentation even when the half is nonorientable. Fold the oriented mirror to its half-handlebody and then kill all seam words. Every loop downstairs based at a regular mirror point lifts to a loop in the quotient of the orientation cover, since both lifts of its base point are identified there. Thus the map is onto on fundamental groups. The image of each cusp torus under folding lies in its annular or Möbius seam neighbourhood and dies on imposing the seam loop. The epimorphism survives every choice of filling slopes. Killing the $c(B)$ lifted $b$ seam words decreases the rank in (R) by at most $c(B)$.

If $B$ is one full cycle and $d$ is odd, a sphere filling would therefore force $c(w)=d$ and $G=0$. Now $w$ acts trivially, so conjugating $A$ by $B$ inverts $A$. Iterating an odd number $d$ of times implies $A=A^{-1}$, and then $A$ commutes with the full cycle $B$. Its centralizer is the odd cyclic group generated by $B$, whose only involution of order dividing two is the identity. Conversely the cyclic construction above works for $A=1$. This identifies **every** sphere-fillable table in this particular full-$B$ tower, even when arbitrary slopes are allowed. A larger source needs other $B$ orbit structures or other blocks.

## Independent checks

The [native mirrored-block verifier](verify_one_cusp_mobius_filling.py) builds the seed exterior from two octahedra, traces the mirror on its actual peripheral chains, and calibrates the other two slopes by their handle periods. In the resulting peripheral basis, the two asymmetric slopes are $(1,0)$ and $(1,-1)$. Regina 7.4 recognizes the residual compact manifold as a solid torus and both completed fillings as $S^3$. The two invariant controls have first homology $\mathbb Z$ and $\mathbb Z/2$ and fail sphere recognition. The same simplified sphere may occur for both fillings of this single input. The counting inverse above distinguishes different input tables by retaining their core links through the encoding.

The [Schreier verifier](verify_one_sided_shadow_cover.py) checks the seam words from the native face maps. It compares (R) with rational ranks computed directly on lifted edge chains in 781 transitive actions. The odd-full-cycle test covers 223 actions. It also checks (S) on 21,840 slope assignments in different section frames. These computations support the seed and the formulas; the infinite-family and linear-cost assertions use the proofs above.
