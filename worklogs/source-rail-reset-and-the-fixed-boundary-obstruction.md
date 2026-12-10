# Source-rail reset and its fixed-boundary obstruction

Start with a genuinely free polygon G, backed by z. Expose its triangle
auv, and suppose the rim edge uv has an exterior wedge zPuv. The 2-to-3
move on zuv replaces zauv,zPuv by

    zPua, zPav, Puva.

The new physical Pa edge has degree three. A 0-to-2 pillow on the actual
zP rail between zPa and zPb adds a material ab edge of degree two, splits
the rail into two physical directions, and increases the degree of this
Pa edge to five. All named source vertices below are distinct. Separate
parameter occurrences of P must be retained even when their ambient true
names agree.

## The five-tetrahedron support

Its only boundary faces containing a are azu,azv,auv. The link of a in
this support is a disk bounded by the triangle zuv. Initially this is the
triangle stellarly subdivided at P. The pillow cuts its interior radial
edge zP and inserts a two-triangle bigon with interior vertex b. Thus the
material ab edge corresponds to an interior vertex of this link disk.

Restoring tetrahedron azuv using all three old boundary faces fills the
entire disk link of a with a single triangle. Since all its sides are
prescribed boundary edges, no other triangle can be attached to it inside
that disk. The interior link vertex b, hence the material edge ab, cannot
remain. This prohibits any relative retriangulation of precisely this
support that restores the old backing and retains ab, regardless of the
number of additional internal tetrahedra.

The native check is
[verify_new_source_rail_restore_obstruction.py](verify_new_source_rail_restore_obstruction.py).
It confirms that the five-cell support is a ball with six vertices and
eight boundary triangles. A native Pa collapse is legal in the checked
chart, but identifies a with P, so it is not the required reset with
distinct source and rail-tip names.

## Adding the adjacent triangle and a second outlet

Now let a be a real boundary corner of G and c its boundary neighbour.
Choose the free triangulation so auc is adjacent to auv across au. Add
zauc and the other outlet wedge zP2ac to the post-pillow support. Call
the first rail-tip occurrence P1. The resulting seven-cell **parameter**
support B is a ball with eight vertices: a,z,u,v,c,b,P1,P2. P1 and P2
remain distinct in this parameter ball, even if their true ambient names
are both P.

This enlargement removes the immediate three-face-ear argument. It still
does not allow the proposed fixed-boundary reset.

The physical edges az,zu,ua form a simple cycle on the boundary sphere of
B. Its two complementary boundary disks have vertex sets

    {a,z,u,v,P1,b}       and       {a,z,u,c,P2}.

In the first disk the only faces containing a are azv and auv. These are
literal facet occurrences, not an inference from their true endpoint
names.

To restore a coherent backed G patch, zauv and zauc must share the same
actual face zau, while zauc retains the old exterior face zuc. Consequently
the zu edge of zau is the **old boundary edge** zu, not a newly created
parallel edge. The face zau would therefore be a properly embedded disk
in B with the prescribed boundary cycle a-z-u-a. Such a disk splits a
ball into two balls, with their boundary sides determined by the two
disks just listed.

The vertices v and b lie on the same side. In that side the link of a is
a disk whose boundary has exactly the three edges zv,vu,uz: the first
two come from azv,auv on the old boundary, and the third comes from the
new separating face azu. The restored tetrahedron azuv fills this whole
link disk. An ab edge cannot enter this side at a, although it must do so
to reach b without crossing the face azu. This is a contradiction.

Thus **the seven-cell enlargement also cannot restore coherent free G
and preserve the material ab edge by a relative retriangulation fixing
its old frontier**. Arbitrarily many internal moves do not change this
boundary-side obstruction. A new z-u edge would avoid the separating-disk
step, but would fail the stated coherent-cone interface at the fixed
zuc face.

This does not rule out a larger operation that changes a further boundary
port, moves the b attachment across the separating cycle, or retains a
different access region. It specifically rules out the indicated fixed
five-cell and seven-cell supports. A bridge between P1 and P2 inside
that same support does not change the conclusion.

## Exact native two-outlet check

[verify_two_outlet_rail_boundary_obstruction.py](verify_two_outlet_rail_boundary_obstruction.py)
builds a free six-gon with boundary order a,c,b,u,v,d. Its triangulation
has auv and auc, with c a genuine boundary neighbour of a. There is no
ab edge before the moves. Cone its two sides from U,z and cap the
boundary bipyramid from P; this is an actual 20-tetrahedron sphere.

The script selects the intake zPa face by the **new physical Pa edge**:
there are two zPa faces on the original rail, so selection by true names
would be ambiguous. After the native moves it extracts the seven-cell
parameter ball, verifies its two P vertices, and cuts its boundary dual
along the three actual edges az,zu,ua. The resulting boundary components
give precisely the two sides above. Spherehood, the new DATA edge, and
the boundary facets are checked directly.

```sh
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
  worklogs/verify_two_outlet_rail_boundary_obstruction.py
```
