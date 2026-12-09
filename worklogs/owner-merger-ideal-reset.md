# The owner-merger reset and its peripheral normal generator

The indexed six-cell seed bank supports an arbitrary pair write, reduction to a single degree-one edge between its actual indexed owners, and a constant-size reset which merges those owners and reunites the unused seed access edges. That last reset produces a **torus ideal vertex**. A primitive peripheral fan restores the sphere. The [all-depth lookup induction](owner-lookup-rims-and-red-spine.md) now establishes that every matching of distinct one-use owners can be completed, retaining its passive records and the common access rail. The remaining lower-bound issue is the total filling length, or a cheaper relative replacement of its accumulated archive. No superexponential lower bound is asserted here. The detailed first- and second-write audits below supply the local charts used in that induction.

This is a lower-bound construction audit. It supplies neither an obstruction to other sphere constructions nor an asymptotic conclusion from the census.

## Actual owner records

Start with the [linear indexed initializer](indexed-closed-seed-bank.md). The direct pair write and nine-sector cleanup consume the two selected private tips and leave a folded path joining their owners. The [three-to-one owner compression](pair-compression-to-owners.md) replaces the three path cells by a single folded cell `ghE`. Its edge `gh` has degree one and joins the original owners. The seven-sector loop link reads

`b, p, a_p, g, h, a_q, q, b`.

The two occurrences of `a` are different directions at the loop. The whole operation has five fewer tetrahedra than the initialized sphere. Its passive owner reference path is unchanged. The permanent checker was independently replayed on all 119 pairs in seed banks of sizes 3 through 9, including adjacent owners whose reference edge is parallel to the new rank edge.

## The reset with `ghE` omitted

Take the other six loop-star cells and the eight native cells in the selected disposable target's star. This is a 14-cell parameter ball. Slit one of the two old `bVw` interfaces. Its boundary has 20 triangles and three parameter `bV` edges. Apply the coherent cyclic reconnection to these three boundary-edge pairs.

One reconnection has a connected spherical parameter boundary. The other has two spherical boundary components, with 2 and 18 triangles. Cone the components. On the main component, pair the two new `gE,hE` faces by `g→h`, preserving the directed endpoints of `E`, rather than replacing the omitted folded rank cell. Reattach every surviving exterior face with its original map, including the slit-face pairing.

The desired reconnection identifies `g,h` and puts every unused `bVX_i` on one actual `bV` edge. The native reference segments survive, and no other owner classes merge. The resulting table has two components: a disposable two-cell sphere and a main ideal solid-torus triangulation. The main component has exactly one torus vertex link, at the original global `V`; all other links are spheres. Thus the local ball calculation cannot be promoted to a sphere statement merely by reattaching the exterior.

The opposite reconnection gives a genuine sphere with the selected owners identified, but in general retains the two separate working rails. This isolates the tradeoff in this precise substitution.

[Whole-table checker](verify_owner_merger_reset.py) verifies both slit choices and both reconnections for every pair in a five-seed bank (40 variants), plus the separated pair `(0,13)` in a 20-seed bank. It checks actual owner classes, unused degree-one owner spokes and both unused seed access faces. It uses sphere and solid-torus recognition on the resulting components. [Boundary helpers](slit_boundary_tools.py) contain the explicit extraction, orientation and face reattachment operations.

## Which peripheral curve kills the new group?

The main truncated manifold has group `Z`. A peripheral curve whose image is a generator normally generates this group. Filling along that simple slope therefore gives a closed simply connected manifold, hence a sphere. An essential curve in the torus link need not have this property: its image can be zero.

The [independent peripheral checker](verify_owner_reset_peripheral.py) computes an integral cocycle on the dual face graph, imposes every edge-cycle relation, and fixes its spanning-tree gauge. The resulting primitive one-dimensional cocycle computes the image in `H_1=Z`. Integrating it around each link-vertex star transfers it to the actual primal graph of the `V` link. All consistency equations around the stars are checked.

Every cycle in the induced **dual graph** of the 16 new main-cone `V` corners has zero image. Adding all old selected-owner corners still gives zero in that dual graph. This concerns normal paths confined to those triangle interiors. The closed primal union is different: cycles passing through the shared `bV` link vertex can have primitive image even when all their edges belong to new triangles. The independent audit checked this distinction. In particular the short belt through the merged-owner direction and the new cone tip has zero image, but the entire closed new region cannot be declared peripheral-trivial.

There is instead a two-edge cycle carried by the surviving native triangles `bVg,bVh`. The reset has identified the directions `Vg,Vh`, so the two link edges have the same endpoints: the `bV` direction and the merged-owner direction. Their cocycle values differ by one. This is an actual primitive peripheral curve. The computation agrees with an independent agent's direct identification of the two native face occurrences.

For the nested initializer, the shortest primitive link-edge cycle avoiding all `bV` directions has length 3 for the five-seed pair `(0,3)`, but length 13 for the 20-seed pair `(0,13)`. The latter follows the owner reference interval. These are scoped exact computations on the displayed link graphs, not a general lower bound on filling cost. The code searches all walks no longer than the current best and verifies that its minimizing projected cycle is simple. Allowing `bV` gives length 2 in both cases.

The [relative normal-annulus filling lemma](bounded-normal-cusp-filling.md) gives bounded cost for bounded normal length and explicitly states which seed charts persist. A link-edge cycle and a bounded-length normal curve are different cost assertions near high-degree directions. Cutting on the two-edge fan may split `bV`. It remains necessary to trace which physical rail then contains each unused seed. In particular, the native owner faces lie in an owner-only interval in the initial bank; splitting that interval does not by itself prove that unused target access is lost. Nor does preservation after the first filling prove that future selected owners retain equally short filling slopes. These are the current iterative questions.

## A physical first filling and an arbitrary second write

The [native owner-fan checker](verify_owner_page_fan.py) cuts along the two actual `bVg,bVh` faces, which share `bV` and the merged-owner direction but have distinct `bg,bh` edges. It inserts two tetrahedra, the join of a new two-ended `V` edge with the fan rim. The main component becomes a closed sphere, and the disposable sphere remains separate. All original reference-owner halfedge germs survive.

Every unused `bVX_i` remains on a single working rail. The unused native owner pages strictly between the selected owners move onto the other rail; the remaining unused owner pages stay on the working rail. Each selected, now merged owner has occurrences on both rails. This distinguishes the access for the next write from the access for its next filling.

On this actual output, the checker performs each possible second pair write, followed by direct owner-edge compression. It preserves the first pair as owner equality and the second as a degree-one edge, and recognizes the resulting spheres. The independently replayed tests cover all 20 first-pair/slit variants in a five-seed bank, all three remaining second pairs for each variant, and the crossing second pair `(2,16)` after `(0,13)` in a 20-seed bank. These checks establish a first reset and an arbitrary second write; they do not establish an arbitrary second reset.

There is also a two-edge primitive cycle using only the new cone's primal edges, through the `bV` direction and the cone direction. Its physical filling restores the sphere but separates the two unused target runs again. Thus merely finding a short primitive slope does not certify the needed repeated access condition.

A concrete next question is how filling a crossing second pair changes the old owner-access structure. The old filled pair may supply a short bypass between its two daughter rails. If such fillings also simplify that structure, an amortized cost below `log m` could suffice; summing distances in a fixed tree would not capture those changes. Neither simplification nor the necessary total-cost bound is established.

## Crossing second resets and output compression

A crossing second reset now has a six-face filling through the first pair's old cone. The [cyclic fan construction](edge-cycle-cusp-filling.md) permits repeated true outer vertices while requiring a simple cycle of actual radial directions. The checks cover alternating quadruples among five seeds and all 16 supported returns for `(0,13),(2,16)` in a 20-seed bank. Both records survive and every unused tip remains on one working edge.

Subdividing the new filling core gives two material shortcut directions. The independent checker verifies 64 original/subdivided fillings, including the shortcut stars and reference germs. These shortcuts shorten a visited path, but later cuts can split them; no sublogarithmic amortization is established.

A separate size criterion is to [re-cone the accumulated filling region](filling-archive-reconing.md) after suitable internal cuts. Its boundary has size O(m) when only O(m) cells remain outside. One cut repairs the two-pair archive and preserves both records. A uniform sub-m-log-m cut bound remains unproved. Reconing without that cut preserves sphere topology but erases the earlier pair.

The [repeated-owner initializer](repeated-owner-seed-banks.md) also supplies linear balanced class stocks with a guarded chronology decoder. Its repeated access and filling requirements remain open.

## Connection with the subgroup count

The [matching reduction](paired-seed-lower-bound.md) already permits recording a pair by identifying its two owners, provided the four reference halfedges survive. A fixed finite collection of flag roles records these reference occurrences. Without retaining the transitions at each merged owner, there are at most three possible pairings of its four halfedge germs, so forgetting them costs at most `3^(m/2)` times a polynomial root/orientation factor. This is only exponential and does not destroy the factorial matching entropy.

For even `m`, arbitrary repeated pairing would give `(m−1)!!` records. If all outputs had at most `M_m=o(m log m)` tetrahedra, finite-role erasure and size pigeonholing would still give a superexponential sphere family. The present work establishes the owner record and identifies the exact peripheral normal generator for the first reset; it does not establish that uniform repeated size bound.

Algebraically, the torus defect is precisely a failure of the edge returns to normally generate the native free subgroup: the truncated quotient is `Z`. The longitude described above kills this quotient. This makes the remaining geometric filling problem part of the original subgroup-normal-generation programme, rather than merely a test of vertex-link Euler characteristics.

## Reproduction

Run from the repository with Regina and SymPy available:

```sh
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_owner_merger_reset.py
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_owner_page_fan.py
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_owner_reset_peripheral.py
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_owner_reset_peripheral.py 20 0 13
```

The census is complete and remains separate: [reviewed census and growth fit](sphere-census-growth-fit.md).

## The group of the truncated exterior

Compare the old full ball with the new 18-tetrahedron owner-fold ball on the sixteen real boundary faces, omitting the artificial slit bubble. In the new ball the two parameter owners merge, and the label b occurs at two distinct parameter vertices. The directed boundary edge partitions change in exactly two places. The two bV edges exchange mates so that the two unused exterior runs join. At the source, the pairs (V_1g,V_2g) and (V_1h,V_2h) are replaced by (V_1g,V_1h) and (V_2g,V_2h). The other directed boundary edge partitions agree. Each parameter ball has exactly one boundary vertex V, with disk link.

Suppose the exterior identifies the two new parameter b occurrences, and its own intervals join the two original Vg faces and the two original Vh faces, respectively. Require two distinct actual input bV edges that become one in the output, two actual input Vg,Vh edges with g,h distinct from each other and from b,V that become one, and agreement of all other true edge and vertex partitions apart from the resulting g=h. The initial indexed bank has these exterior intervals. A later carrier must establish these hypotheses again.

Truncate V on both sides. A small truncation of a parameter ball removes one boundary-vertex corner. The old boundary with that open corner removed is a closed disk. The truncated ball retracts onto this disk relative to the disk. The deformation descends through the ambient attaching map, including when boundary cells have additional external identifications. Thus the ambient truncated space has the homotopy type of the exterior with the identifications on this side disk imposed. On each exterior face incident to V, the short truncation segment is determined by its original corner. Its endpoints are identified precisely when the corresponding directed V-edge germs are identified. The side-disk face cells and all other attaching maps of the exterior agree in the two descriptions.

In the old truncated space the two bV intervals share b and have different endpoints on the truncation. Identifying these intervals, oriented from b, preserves the fundamental group. Collapse their embedded tree before the identification or collapse its interval image afterwards to obtain the same space. Next identify the two old truncated Vg and Vh intervals. They are disjoint, including all four endpoints, even after the first identification. Each can be collapsed without changing homotopy type. The additional quotient then identifies two distinct points of a path-connected CW complex, giving a free factor of rank one. Equivalently, attach a new edge between those points and contract the edge. These changes include the owner merger and give the full output exterior quotient under the stated hypotheses.

Consequently the compact truncated group changes from G to G * Z. Before truncating V the analogous Vg,Vh pair shares one endpoint, so that identification instead preserves the fundamental group. Identifying two bV arcs with the same endpoints in the untruncated description imposes their path-difference relation, which is redundant if the input is simply connected. A sequence satisfying the exterior hypotheses at every step consequently has free truncated group of rank equal to the number of ideal writes when started at a ball. Such a sequence still requires the native supports and physical outside intervals at each step.

## The two-tetrahedron owner filling and the next write

In the first ideal result from the nested bank, use the two native triangles bVg,bVh, where g and h have become the same true owner G. The physical bV edges agree, the physical VG edges agree, and the two bG edges are distinct. In the torus link of V the corresponding two edges form an embedded circle from the bV direction to the VG direction and back. Its image in the compact truncated group is primitive. After the tree identification above, before identifying the two disjoint owner intervals, the circle lifts to a path from the old Vg interval to the old Vh interval via the common bV cutpoint. Closing this path by the identification crosses the new free generator once. For the first write the old truncated space is simply connected.

Cut the two material faces on this oriented fan and insert the join of its two-edge rim with [V_-,V_+]. Exactly two tetrahedra are added. The rim consists of the two different bG edges with the same endpoints. Each new tetrahedron corresponds to one rim edge. Glue their two faces through V_-V_+ by matching the rim endpoints, and attach the other four faces to the cut banks using the coherent sides of the fan. Away from V this is a disk-cut collar replacement. At V it cuts the torus link along the given nonseparating circle and caps both rims by disks. The two V corners remain the same true vertex since the cut annulus is connected. In the compact truncated manifold this attaches a two-handle on the circle and caps the resulting sphere. The primitive curve kills the cyclic fundamental group, so the filled main component is a closed simply connected three-manifold and hence a sphere.

The two cuts visit the owner-only run on the original physical bV circle. Its strict interval between g and h contains just the owners strictly between these indices. All unused target apertures belong to the complementary interval. The new tetrahedra join each interval to itself to form the two daughter edge links. Every unused target therefore still lies on one physical bV, and all its six seed tetrahedra and its degree-one owner-to-tip edge survive. The four original reference-path germs at the identified owner remain in their native exterior charts. Every second pair of unused targets supports the direct write and its compression to an edge between those additional owners. The first merged owner remains readable. The two native owner faces needed for a second filling can be on different daughter rails.

The [physical fan checker](verify_owner_page_fan.py) inserts the actual two tetrahedra, checks daughter-edge germs and native owner readouts, and performs a second direct write and owner-edge compression. Its default run includes both slit sides of every first pair and every second pair in a five-seed bank, followed by a separated twenty-seed case. Run it with Regina in the same environment as the reset checker.

## A crossing second pair

After the first native filling the two daughter bV edges are distinct directions B_0,B_1 in the link of V. The old merged owner has two VG directions G_+,G_-. Let M be the direction along the surviving edge from V to the first reset's main cone tip. In the six-cell carrier, there is a path
\[
 B_1,G_+,M,G_-,B_0 .
\]
The two end edges come from the old owner faces and their filling banks. The middle two come from first-reset cone triangles at the owner. They remain in the exterior of a second fourteen-cell target support with a different ordinary target and different owners.

Choose a second pair that straddles the first owner interval. After its ideal owner merger the new VG direction connects to B_0 and B_1 by its two native owner triangles. Closing this two-edge path by the old four-edge path gives a simple six-edge cycle of directions at V. Its six underlying faces each have just one V corner. The rim visits the true b and the old true owner twice, through different radial edges. The old four-edge path uses no new owner identification. Before the new truncated Vg,Vh intervals are identified, the new cycle lifts to a path joining these two different intervals. Thus it crosses the corresponding free generator once. The first closed main component was a sphere, so killing this generator gives a trivial group.

On the displayed native charts the fan insertion uses six tetrahedra, one for each rim edge. It retains the two independent owner identifications and splits both former owner rails. The strict intervals of the four used owner positions occupy separate daughter rails. All unused targets lie on one of them, because their entire target interval is outside the four owner cuts. There is no merging of the owner rails by this operation; a later crossing needs a new access path.

The [crossing checker](verify_crossing_owner_resets.py) transports the actual unused six-cell tables and all source readings through both resets. It constructs the second fourteen-cell support anew, verifies the six different radial edges and six physical faces for each lifted bypass, performs the six prescribed face cuts and attachments, and checks the resulting spheres, owner readings and surviving target rail. The default run covers every alternating four-owner choice in the five-seed bank, in either order of the two pairs, and all sixteen marked bypasses for the separated pairs (0,13),(2,16) in the twenty-seed bank. In that last carrier the four nonempty unused-owner runs are 1; 3 through 12; 14 and 15; and 17 through 19. Their sixteen target pages remain together.
