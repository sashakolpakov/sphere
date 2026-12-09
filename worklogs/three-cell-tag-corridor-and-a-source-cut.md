# The two tag pieces meet across the working source corridor

The reordered D14 and Q switches restore the working global AC rail,
but split the original AQ tag. Root independently replayed
[the reordered checker](verify_reordered_private_rail_joins.py).
Its two ACQr cells carry the b-side edge E_b, and its two ACQw cells
carry the data-side edge E_w. These edges are distinct. The proposed
pairing by the same opposite Cr edge is false: both Cr-opposite
occurrences belong to E_b.

[Root's corridor probe](probe_reordered_tag_corridors.py) gives a more
precise local structure. The shortest facet path from an E_b cell to
an E_w cell is

    AC Q_b r,   AC r w,   AC Q_w w.

In the checked table these are cells 752, 754, 753. Their only common
physical edge across the two full tag stars is the global AC edge 418,
of degree 101. A shared high-valence edge by itself does not specify
which other sector is the partner. Omitting all rw cells raises the
shortest facet path in this fixture to length 26, through unrelated
working rows; this numerical distance is not an all-size lower bound.

## The parameter ball and a constant-cost chord

On distinct parameter vertices the displayed three-cell corridor is
the join of the edge AC with the path Q_b,r,w,Q_w. It is a ball. Its
eight boundary triangles are the A and C cones on the three path
edges, together with ACQ_b and ACQ_w.

There is a five-cell triangulation of precisely the same boundary:

    Q_b A r w,   Q_b A w Q_w,   Q_b C r w,
    Q_b C w Q_w,   Q_b A C Q_w.

To prove this, delete the open boundary star of Q_b. The five remaining
boundary triangles form a disk; cone that disk from Q_b. The result
is a ball with the same boundary and contains a Q_b--Q_w chord.
Thus a local chord can be added at surplus two. It removes the
working AC r w tetrahedron, replacing its rw-link segment A--C by
A--Q_b--C. It therefore does not supply the required ordinary source
stock on rw. Restoring that stock is not a consequence of the chord.

This is a parameter-ball statement. Boundary identifications inherited
from the ambient generalized triangulation can be restored only with
their actual occurrence maps; printed vertex names do not specify them.
In the current bound tag, Q_w and A have the same true image, which
does not identify their parameter corners.

## A separator that a protected local tether must address

Subdivide the boundary path edge rw at a prospective guard z and
consider the ordinary source disk ACz in this ball. Its boundary lies
on the ball boundary. The disk cuts the ball into the two joins

    AC * (Q_b,r,z),       AC * (z,w,Q_w).

The interiors of the two tagged AQ edges lie on opposite boundary
sides. A path connecting them inside this parameter ball, avoiding
the disk and its boundary, cannot exist. Any relative replacement
which retains this proper disk and its boundary-side assignment has
the same separation property. In particular, calling a path through
the shared binding vertex A a private local pairing does not avoid
the separator.

This is not an obstruction to the full lower construction. It says
what a repair in this three-cell support must change: use a larger
support, alter the source disk or the side assignment, or give an
explicitly recoverable rule for a tether that is cut there. It does
not forbid a pairing outside the corridor or a simultaneous inverse
for ordered families of records.

## Independent review

The geometry agent independently checked the eight boundary triangles,
the five-triangle antistar disk and its coning, the surplus-two chord,
and the change in the rw-link sector. It also checked the two subjoins
cut out by the proper ACz disk and the distinction between parameter
corners when Q_w and A have the same true image. The native corridor
and failed Cr pairing have root replay. No source-stock or recurrence
theorem is asserted here.
