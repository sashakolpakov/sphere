# An off-interval ear write survives an actual rail fusion

The opposite-star archive admits a genuine data-preserving negative step.
It can duplicate a different target before spending a sacrificial target
to fuse two working-rail directions. This is a local theorem, not a full
repeatable lookup reset.

Use the notation and the actual boundary occurrence maps of
[the ear-archive construction](opposite-star-ear-archives-and-data-consuming-rail-fusions.md).
There are r>=3 selected sites, one anchor a, and the opposite-star receipt
w. The Ua contour has alternating parameter vertices V_i,y_i; distinct
V_i are occurrences of the same true vertex V. There are r physical UV
directions. Replace the Ua edge star by U*D union a*D.

Choose a sacrificial site y_i and another target y_j. Triangulate D with
the two adjacent triangles

    V_i y_i V_(i+1),
    V_i V_(i+1) y_j.

Such a triangulation exists: remove the y_i ear and fan its complementary
polygon from y_j. Alternatively, remove every y-ear except y_j and fan
the remaining polygon from y_j. The latter retains all other targets as
ordinary ears and is useful for the three-site residual chart.

First perform the native 3-to-2 move at a-y_i. Its two output cells are

    a V_i V_(i+1) w,
    y_i V_i V_(i+1) w.

The second is the usual folded payload tetrahedron. Its edge w-y_i has
degree one and still faces the untouched U-ear. The first output shares
its actual a V_i V_(i+1) face with a V_i V_(i+1) y_j. Perform the 2-to-3
move at that face. The three new cells are

    w y_j a V_i,
    w y_j a V_(i+1),
    w y_j V_i V_(i+1).

They contain a **new physical edge** w-y_j. An older w-y_j edge already
exists, and remains distinct. Endpoint equality is not an identification
of these two cores. The move has no y_i or U corner, so it changes neither
the folded w-y_i payload nor the U-ear and their actual shared face.

Consequently the original 2-to-1 fold at the w end of w-y_i is still
legal. It absorbs that U-ear, joins the two distinct UV directions, and
deletes w-y_i. Both physical w-y_j edges survive. Other target incidences
are unchanged. The three moves have net tetrahedron change -1, and the
number of UV directions decreases from r to r-1.

The proof is relative to the displayed parameter-cell boundary maps.
Repeated true V names are inherited boundary identifications. The new
interior diagonal is an actual new core, not an assertion that all edges
with the same endpoint names coincide. The native checks below explicitly
verify legality after those boundary identifications.

## The three-site state

Let y_0=A be the sacrificial dummy and y_1=B,y_2=C the real targets. With
all other sites left as ears, the above sequence produces

* two UV directions;
* two w-B edges, of degrees two and three;
* one w-C edge of degree two, with a-C still an ordinary flippable ear.

The alternative full-complement fan also creates a physical B-C diagonal.
The all-other-ears version does not. These are different residual charts;
the extra B-C diagonal must not be silently imported into the ear version.

No second data-preserving UV fusion is asserted. In particular, a spare
edge with endpoints w,B is not automatically another foldable degree-one
payload. Its physical star must be checked after each move.
[The independently checked continuation](partial-ear-copies-and-the-next-rail-fusion.md)
shows that deleting the old degree-two w-B copy exposes a-B for a 3-to-2
move, but leaves the new w-B copy of degree two, rather than a foldable
degree-one U-ear payload.

Starting from the initial sphere, the anchor and reads cost 2r cells,
the opposite slit costs 2r, and the Ua replacement costs 2r-4. The three
displayed moves leave 6r-5 extra tetrahedra. All original seed tetrahedra
remain; their unused site pages and the opposite index chart are not
replaced by this sequence.

## Reproducible native check

[The verifier](verify_opposite_star_ear_archive.py) runs both triangulations
at r=3,4,6, and runs the r=3 versions with unused rim sites between every
selected pair. It checks the actual ear loop, the shared face's two
opposite vertices, native Pachner and 2-to-1 legality, both surviving
w-y_j cores, the UV direction count, validity, and sphere recognition.
[Results](opposite-star-ear-archive-verification.json).

For further relative searches use

    run_mixed(3, return_state=True, all_other_ears=True, stride=3)

which returns `(t, refs, base)`, where `refs=[U,a,V,w,A,B,C]` are actual
tetrahedron-corner references and `base` is the original tetrahedron count.
The references must be refreshed before deleting their tetrahedra.

## Constraint on a full reset with unused cone pages fixed

There is a separate topological constraint on this exact outside chart.
In the seed C4*C_m, write P_x=C4*x for the four-triangle disk at a rim
site x. Suppose all four helper-cycle edges have become single physical
edges again, and two unused pages P_p,P_q retain their complete actual
triangles and rays. Their union along the common helper cycle is an
embedded octahedral sphere: its six true vertices and its twelve physical
edges are distinct as prescribed by that sphere.

If the untouched opposite-helper-edge star retains its original cyclic
order, sites in the two open rim intervals from p to q lie on opposite
sides of this sphere. This follows locally at that edge, and the retained
site triangles connect those sectors to the sites without meeting the
sphere. Hence a connected archive disjoint from all helper vertices and
from p,q cannot meet selected sites on both sides. A B-C edge or a private
w-B,w-C path would violate separation.

The current mixed state avoids this constraint because UV is still split.
For the stride-three fixture, unused pages at rim positions 4 and 8 use
different physical UV edges. Their union is not the proposed sphere.
Merging those directions while preserving both complete pages would
activate the constraint.

More generally, if a helper-free connected archive meets a set S of
selected rim sites, wholly unchanged ordinary pages can occupy at most
one cyclic gap of S after full helper-cycle restoration. Two unchanged
pages in different gaps would separate two sites of S. Thus this custody
condition forces changes to every unused page outside some one gap.
This is a criterion for this literal chart, not a lower bound on all
possible sphere constructions. Changing pages jointly, changing the
opposite index chart, or providing a specified passage through a helper
is outside its hypotheses.
