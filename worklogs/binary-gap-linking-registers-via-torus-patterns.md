# Binary-gap linking registers through torus interfaces

Every nondecreasing list of nonnegative integers

    0 <= s_1 <= ... <= s_n

has a realization by one distinguished unknot K and an n-component
unlink C_1,...,C_n in a triangulated S^3, with

    lk(K,C_j)=s_j,
    N = O(n + sum_i log(1+d_i)),  d_i=s_i-s_(i-1), s_0=0.       (1)

All the link curves are material. The constants are absolute. Thus

    N = O(n log(2+s_n/n)).                                  (2)

This uses neither a matching tangle nor a separately prescribed order
on the output components. It uses fixed torus interfaces; a superficially
similar assembly through spherical interfaces would not work.

## A short unknotted pattern with arbitrary winding

The [dyadic construction](ordinary-linking-numbers-recover-the-whole-euler-matching.md)
gives an unknot J, disjoint meridian disks with positive J-intersections
1,2,...,2^(L-1), and one ordered access ball, all in O(L) tetrahedra.
The interiors of these disks are witnesses and are not meshed.

For d>0 take L=1+floor(log_2 d). Join the disks for the nonzero binary
digits of d by an oriented tree of bands in that ball. With only one
output this is a planar chain through selected sites in their existing
order, so the whole band chart has O(L) cells. Their union is an embedded
disk with boundary M, and lk(J,M)=d. In particular M is an unknot.
A zero value uses a fixed split two-unknot chart.

Now delete a small tubular neighbourhood of J. The remaining manifold V
is an unknotted solid torus, and M is an unknotted pattern in V with
longitudinal winding d. Its mesh has O(1+log(1+d)) cells. This is a
pattern statement: M need not be a (d,1) curve on the boundary of V.

The actual peripheral chart is short. In the dyadic construction J is
the deepest core, whose tube and preferred-zero framing are a fixed
end template. The band replacement is disjoint from that tube. On the
boundary of its complement V, the meridian is the preferred longitude
of J and the preferred longitude is the meridian of J, with the signs
chosen consistently. Both curves are already in the fixed end chart.
No abstract choice of a long zero framing is needed after drilling.

We also supply one marked attaching arc of M at a fixed outside band
port. Reserve a little ball P in an inward collar of a free boundary
triangle, disjoint from the meridian/longitude graph. It has a fixed
short arc eta and two named intervals in the interior of eta. Two
short rectangular stems run from those intervals to two windows of
the boundary triangle. These are the band feet. A fixed refinement
meshes P, eta, both stems and the windows; a one-band end uses only
one interval. No meridian/longitude face identification changes.

Choose a small interior segment of an actual M edge, and a box A
meeting M in just that segment. A simple dual path from A to P has
O(size(V)) tetrahedral passages. Its interior misses M, since dual
edges cross face interiors and M is a primal edge link. It also avoids
the reserved boundary curves. A bounded derived refinement and the
edge-segment box produce an embedded path tube, disjoint from M
outside A. The degree of the initial M edge is charged to size(V).
Thus the tube, A and P have a ball neighbourhood Q with O(size(V))
boundary incidences, and Q meets the old M in one trivial proper arc.

Replace that short arc by a hairpin: two parallel tracks run along
the path tube to P, join through eta, and return to the same two old
endpoints in A. Use a fixed two-track product template in each path
box, with the same transverse order at its two ends. The end boxes
have fixed cups. Fill the unused side pieces relative to their old
boundary charts by disk prisms and cones. This costs O(size(V)) in
total and keeps the entire outer torus chart fixed. The hairpin and
the old arc cobound the evident strip-and-cup disk in Q, so this is
an isotopy of the closed pattern; its knot type and winding do not
change. The rest of M misses P. Both band feet now attach to the
same literal short arc eta, with their fixed end orientations.

The stock core of a receiving tube is prepared in the identical port
template, by a constant-size finger move. Its old band ends follow
that move. Consequently substitution requires only the fixed port
map; it does not require finding or straightening an entire core of
the pattern solid torus. This prices the attachment rather than
inferring it from the pattern's winding number.

## The fixed Ferrers stock and its band tree

Start with n zero-framed parallel longitude circles L_1,...,L_n of an
unknotted solid torus. At interleaved radial levels put meridian circles
C_1,...,C_n, so that

    lk(L_i,C_j) = 1 if i<=j, and 0 otherwise.                 (3)

All orientations are consistent. The C_j form an unlink. The
[nested-torus chart](nested-tori-realize-ferrers-linking-with-ordered-ports.md)
meshes this entire dense incidence pattern in O(n) cells. Small disjoint
solid-torus neighbourhoods V_i of the L_i have constant-size actual
meridian/zero-longitude charts; all C_j lie outside them.

Reserve another angular interval, away from every C_j. In it join
successive L_i by the standard half-twisted Seifert bands for the braid

    sigma_1 sigma_2 ... sigma_(n-1).

The smoothed braid is the n longitude circles, and its banded boundary
is the (n,1) torus unknot. Each band crosses only the two neighbouring
radial layers and has a fixed chart. The bands, their attachments and
their supports therefore cost O(n), and they miss every C_j.

We need a relative statement about this particular band tree. Its
standard Seifert surface consists of n disjoint spanning disks for the
smoothed circles and the n-1 bands, with disk incidence a path. Small
disjoint regular-neighbourhood balls of those disks contain the entire
small longitude tubes V_i. Except for their short attaching collars,
the bands are outside the balls. Thus these are ordinary connected-sum
bands relative to the V_i: replace each core L_i by ANY unknot inside
V_i agreeing with its marked attaching arc, and the banded result is
the connected sum of those n unknots. One can see this directly by
using a spanning disk in each of the disjoint balls and adjoining the
same tree of bands. The result is again a disk.

The separating balls are only topology witnesses. They need not be
meshed, and they are not required to miss the C_j. Requiring such
disjointness would be false for this dense linking stock.

## Substitute patterns and read the sums

In V_i replace the core by the unknotted winding-d_i pattern above,
identifying the actual meridian, preferred longitude, and band port.
The underlying pieces are solid tori with the same peripheral maps,
so the ambient manifold remains S^3. The old C_j and the entire outside
chart stay literal. Each substitution costs O(1+log(1+d_i)); a fixed
collar matches its constant torus port to that in the stock.

Call the substituted component K_i. Since C_j is outside V_i, linking
factors through H_1(V_i), giving

    lk(K_i,C_j)=d_i lk(L_i,C_j).

Apply the retained band tree to the K_i. The relative disk argument
proves that the resulting component K is an unknot. Since the bands
miss the C_j, oriented band sum adds their linking numbers. Equation
(3) now gives

    lk(K,C_j)=sum_(i<=j) d_i=s_j.

The C_j are unchanged, hence remain an unlink. The tetrahedron count
is the O(n) outside stock and bands plus the sum of the pattern sizes,
proving (1). Concavity of log and sum_i d_i=s_n prove (2).

## Why the interface matters

This argument does not straighten arbitrary data cuffs onto the
boundaries of disjoint gadget balls. If a circle M lies on a sphere
and a closed oriented curve J meets that sphere transversely in 2r
points, then |lk(J,M)|<=r: cap M by one of the two disks on the sphere
and count its signed intersections. Consequently a full linking-d
cuff exposed on a two-port sphere cannot retain d>1.

Here the material interfaces are the V_i TORI. The high winding is
carried inside those tori; the full Ferrers chart outside them is
supplied once. No repeated traversal of earlier scalar gadgets or
unpriced full annular exposure is used.

## Entropy scope

Two finite edge roles distinguish K and the union of the C_j. The
unlabelled, unoriented absolute linking multiset recovers the sorted
list exactly. There is no component-permutation loss.

The theorem is a direct positive baseline, not a superexponential
count. The gaps have a prefix code of O(n+sum log(1+d_i)) bits, so
bounded displayed cost permits only exponentially many such lists.
For the factorial scalar family s_j=(n+1)j+i_j with i_j a permutation,
this cost is necessarily Omega(n log n). Indeed d_1>n, and d_j<=t<=n
for j>1 requires i_(j-1)>=n+2-t. There are at most t-1 such gaps.
The increasing rearrangement of the n gaps is therefore at least
1,2,...,n, so sum log d_i>=log(n!).

The improvement is that a very large common scale or repeated scalar
value need not be reconstructed independently for each output. The
actual cost depends on the binary gaps through one shared toroidal
Ferrers stock. No cheaper bound for independently registered arbitrary
subsets is asserted.

Independent audit (words): the dyadic source already includes the deepest
core's fixed preferred-zero framing, so the drilling step swaps two short
material peripheral curves. The prescribed dual-path hairpin is a relative
isotopy in an actual ball and prices the pattern's band port while leaving
those curves fixed. The standard Seifert disk neighbourhoods in the stock
give the required connected-sum position of the outside bands relative to
the longitude tubes; their intersections with the C_j are irrelevant to
that topology argument and are not meshed. Thus the torus-interface
substitution and its displayed cost pass this audit. This does not validate
the earlier sphere-interface prefix assembly or assert subentropy cost.
