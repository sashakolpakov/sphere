# Adjacent-time disk slides in the actual rear rectangle

The [horizontal disk system](horizontal-disk-basis-after-the-class-cuts.md)
has a concrete simultaneous change of basis using adjacent run
times. This does not require an empty patch connecting arbitrary
nonadjacent disk feet.

Choose, at every run midpoint, the horizontal component which
touches one fixed bank of the rear cut. Write these disks as
D_1,...,D_b in time order. On that actual rear boundary rectangle
R, their boundaries are parallel transverse crosscuts. The rear
root arc is fixed in all support disks and avoids the class disks,
so these crosscuts occur on the same rectangle with the same
coherent orientation.

## A disjoint geometric construction

Inside run t take two nearby parallel copies D_t^- and D_t^+,
at times just below and just above its selected midpoint. Choose
the small offsets so all these times remain inside their runs.
For t<b, the part of R between D_t^+ and D_(t+1)^- contains no
other chosen disk boundary. Put a narrow rectangular band there,
joining a short interval of each of those two crosscuts. Its
interior misses every disk in the parallel system. Bands for
different t have disjoint time supports.

Band together D_t^+ and D_(t+1)^- along this rectangle and push
the band a little into K, retaining its boundary on boundary(K).
The result F_t is a proper embedded disk: it is two disks joined
by a boundary band. Retain F_b=D_b^+. All the resulting disks are
disjoint. Indeed F_t is contained between its two chosen times,
up to arbitrarily small disjoint collars, whereas F_(t+1) starts
above the intervening midpoint. The two parallel copies of that
middle disk are distinct physical disks.

Orient the original horizontal disks coherently in the time
direction. Their rear crosscuts then have the same orientation.
The two ends of an oriented rectangular band have opposite
orientations, so the band sum can be oriented with

    [F_t] = [D_t]-[D_(t+1)]   for t<b,
    [F_b] = [D_b].

The resulting triangular change-of-basis matrix has determinant
one. The b disjoint disk classes are consequently independent.
The same connectedness and Euler-characteristic argument as for
the horizontal system shows that cutting along F_1,...,F_b
again leaves a ball. This is a simultaneous geometric disk
system, not just a formal subtraction of homology classes.

## Cost and exact scope

Every old horizontal disk is used at most twice. The band supports
are in consecutive empty rectangles of the ACTUAL rear chart.
In its fixed product coordinates, two longitudinal tracks and
the chosen run-time crosscuts mesh all these bands with O(m+b)
flags, including the old O(m) time subdivisions. The root-side
supports and the class disks are unchanged. This statement
prices the bands only; copying the rest of the disk boundaries
is not free.

In particular, the new disks may still have long arcs on the
class-ball frontiers and the outer boundary. Without an actual
isotopy cancelling such arcs, the direct bound remains twice
the old class-boundary inventory, plus the rear-band inventory.
The construction alone does not improve O(bg) to O(b log g).

For neighbouring requested leaves j and k, common boundary
portions on unchanging class strips are candidates for geometric
cancellation. But the components can enclose different sets of
class slits, and an unpaired portion between j and k need not
cancel. A drawing of two opposite directed words does not
establish a boundary isotopy, preserve bank maps, or bound the
remaining single-disk edge multiplicity. These are the next
requirements.

For nonadjacent times, the simple rear band used above is blocked
by intervening disk crosscuts. A Cartesian-tree transformation
still needs its own actual band placement in the cut-open ball.
The adjacent-time construction makes no claim about that step.

## Independent routing review

The routing agent checked the two-copy construction in the actual rear
product chart. Each band uses only the empty strip between consecutive
chosen times; at an intermediate time its two neighbours use different
parallel copies. Thus the disk interiors and band collars can be chosen
simultaneously disjoint. Coherent horizontal orientations give opposite
signs at the two ends of each oriented band, so the displayed integral
change-of-basis matrix is correct. Independence and the handlebody
disk-cut argument prove completeness. The linear band inventory is
relative to this fixed rear chart; it supplies no shortening of the
remaining class-bank portions.
