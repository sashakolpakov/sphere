# A meridional source word with radial bin spokes

Given a cyclic word of length m on g ordered bins, there is an
embedded source curve in a solid torus with a marked occurrence
for each letter and a disjoint system of radial spokes from
occurrences to their assigned true bin vertices. This applies to
arbitrary words, including unordered matching pairs after choosing
some order for their bins. The straightforward relative mesh costs
O(m+g+V), where V is the cyclic sum of absolute differences of
successive bin ranks. This is separate from the [periodic unbroken
stock](periodic-true-seeds-on-an-open-binding-rail.md).

Write the solid torus as a disk times a longitude coordinate s
modulo one. In the interval (1/4,3/4) place distinct levels s_j
in bin order, and let M_j be the centre of the corresponding
meridional disk. Around the disk choose distinct circular angles
theta_i in the prescribed source order. The occurrence x_i lies
at angle theta_i on the outer boundary of the disk s=s_(a_i).
Connect it radially to M_(a_i). Distinct stars are disjoint and
within one star the spokes have disjoint interiors.

On the boundary torus draw the graph s=u(theta), where u is the
periodic piecewise linear interpolation of u(theta_i)=s_(a_i)
inside the stated interval. The graph is a simple meridian;
projection to theta is one-to-one even when many sites have the
same level. It also spans an embedded disk meeting the radial
trees only at their tips. Take the graph over the whole disk
whose value at the centre is c<1/4 and which interpolates
linearly out each radius to u(theta). Along a marked radius its
height remains strictly below the marked level until the tip.
This disk proves the incidence statement without requiring it as
a triangulated surface in the cost estimate.

Cut the solid torus at the g meridional levels. Add a vertex where
the source graph crosses a level between prescribed sites. A
segment constant on a level is retained as part of its circle.
The total number of subdivisions is O(m+g+V). Mark one extra
longitude of constant angle through an open gap between sites;
its g level intersections add O(g). Triangulate each meridional
disk as a cone on its rim, keeping the required radial spokes.
In each annular boundary band the meridian graph restricts to
disjoint properly embedded arcs or rim intervals. Cut also along
the marked longitude, splitting it at the single intersection
with the graph. Every band can now be triangulated by cutting
its polygonal regions into triangles. The total number of cells
is linear in the combined number of arc segments and endpoints.
Cone each intervening solid cylinder from an interior vertex over
its triangulated boundary sphere. Even a band with no marked tip
has constant initial padding on its end disks. The resulting
relative mesh costs O(m+g+V).

Delete a small open arc containing the longitude crossing but no
marked site. The remaining interval carries all m tips. The
thin strip, binding fan and parameter [A,B] join from the
periodic-stock construction place this interval on an actual
binding edge; its extra level crossings are unmarked stations.
The strip has linear total size even with high vertex degrees:
each visited boundary vertex is met once and a bounded number
of copies of its own incident corners suffice. Fill along the
marked longitude and cap the sphere boundary to obtain S³,
preserving the spokes. A finite role distinguishes the m source
tips and their spokes from the extra level crossings. The tips
can stay distinct; their true bin endpoints already supply the
desired readout.

Thus there is no embedding obstruction for the unconstrained
label word in this solid torus. The displayed mesh explicitly
pays for crossing the chosen meridional disks. The suggested
sparse-stock alternative would retain only the radial trees and
would need a different bound for the complementary relative
mesh. No such bound follows from the disjoint-spoke construction.
