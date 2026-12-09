# A zero-net-cost wall fusion, with its exact identity change

At a full visit in the [preconverted wall update](preconverted-wall-fusion-and-trivial-row-deletion.md), an old closed row and the fresh active row have distinct physical red lr axes. Their respective station faces F_old=lrR and F_new=lrR share the ACTUAL lR and rR directions. They are different faces because their lr directions differ.

In the sphere link of R, these two faces are an embedded two-edge cycle between the lR and rR vertices. Split the true R along it. This inserts two tetrahedra with parameter corners R_0,R_1,l,r, one on each old red axis. Their common new blue R_0R_1 edge has degree two, with opposite edges precisely the two distinct old red axes.

A 2-to-0 move at this new blue edge is legal. Its two opposite red edges are distinct, and its R_0-side and R_1-side bank faces cannot be confused because the daughters are different true vertices. The flattening fuses the two red axes physically. It deletes the new bridge, preserves the two daughters separately and adds no net tetrahedra: +2 for the split, -2 for the flatten.

The old red cycle and new red cycle are each cut at their R station by the split. Each acquires the blue bridge R_0R_1 as its closing sector. The flattening removes those two bridge sectors and joins the remaining two paths into one cycle. Its length is the sum of the old and new row lengths. Thus this is an exact arbitrary-length axis fusion, not only a small local coincidence.

The [native verifier](verify_wall_fusion_by_splitting_bin.py) uses an actual length-four closed wall and length-three live wall. It checks equality of the two actual lR/rR direction sets, performs the two-face split, checks the degree-two bridge and its legal flattening, and obtains one length-seven physical red row at zero net tetrahedra. The result remains a sphere and has exactly one additional true vertex.

## The data change cannot be omitted

The two R daughters remain distinct after the bridge has been flattened. The operation therefore does NOT preserve a decoder that reads bin equality as equality of source-spoke endpoints. A full connector edge can have selected sources on both sides, so the old R source corners can be divided between these daughters.

If all protected source spokes at R lie on one side, that daughter can remain the sole bin endpoint and the other can be treated as disposable. In general, an enrichment must retain an intrinsic identity witness joining the two daughters. The vertex split itself supplies exactly such a blue bridge, but the axis-fusing flattening removes it. Merely declaring the two daughter names equivalent would require additional input information.

A possible next invariant is a marked same-bin forest, with cost depending on its source leaves rather than its subdivisions. The current local factorization does not supply a surviving forest edge or prove that its witness survives shared-turn shortening. It identifies that missing material requirement exactly.

Root read the verifier and independently replayed it to exit zero.
It retains the actual common radial directions, checks legality of
the new degree-two bridge flattening, and obtains one seven-sector
axis with zero net tetrahedra and ONE additional true vertex. Thus
the replay confirms the identity change as well as the geometric
fusion. It does not certify an inverse through arbitrary bin splits.

## Scope of the helper-retained old shadow loop

Replacing the full-update collapse of XY by a whole-owner merger at
the fresh live tip X' retains old XY as a blue loop at bin R. That
particular loop does not bridge the daughters of the fusion split.
The merger identifies the actual X'X and X'Y directions, so the two
old loop germs are joined in lk(R) through the common X'R direction,
off the fusion circle whose vertices are lR and rR. Both loop germs
therefore go to the same daughter. The later bridge flattening
avoids the retained loop and its private helper cells.

[The native check](probe_retained_shadow_identity_after_wall_fusion.py)
performs this owner-retained full update, matches the actual guard
directions, splits R and flattens the new degree-two bridge. The red
axes fuse at zero net tetrahedron cost and spherehood is retained.
Old XY has degree five after the split and remains a loop after the
flattening. This settles this candidate only; the source-free paths
of the material cut-dual tree remain the relevant collective target.
