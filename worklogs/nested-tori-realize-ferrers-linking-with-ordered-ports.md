# Nested tori give a linear Ferrers link, with its actual port order

There is a constant C such that every binary word of length n is
realized by an n-component link in a Cn-tetrahedron S^3 with the following
linking graph: a longitude component is adjacent to exactly the meridian
components lying outside it in the binary radial order. Same-type
components have zero linking. Thus a dense Ferrers graph can have linear
ambient cost. This construction by itself supplies only exponential
many unmarked patterns.

## The material chart

Use an unknotted solid torus D^2 x S^1 with its preferred zero framing.
Choose n distinct concentric radii r_1 < ... < r_n. At radial level i
select either

    M_i = boundary(r_i D^2) x {theta_0},
    L_i = {r_i exp(i phi_0)} x S^1.

Both curves lie in a fixed meridian/longitude grid on their torus. Only
one is selected at each level, so all selected components are disjoint.
The meridian disk r_i D^2 x {theta_0} intersects L_j once precisely when
r_j < r_i. Hence lk(M_i,L_j) is +1 in that case and zero otherwise,
after consistent choices of orientations. Distinct meridians have
linking zero. The preferred zero framing gives zero linking between
the longitude parallels.

Triangulate a torus carrying its meridian and longitude with a fixed
number of triangles. Use the same chart at every radial level and one
fixed product triangulation between consecutive levels. Fill the inner
and outer solid tori with fixed relative charts giving the standard
genus-one S^3 splitting. This supplies the entire sphere in O(n)
tetrahedra, including both solid-torus fillings. If simplicial rather
than generalized tables are required, one fixed subdivision suffices.

For example, p inner longitude levels followed by q outer meridian
levels produce K_(p,q) as the linking graph at O(p+q) cost. This is
consistent with the separate cable-box construction in
[the Brunnian biclique note](linear-cables-for-brunnian-biclique-patterns.md).

## Which ports are actually exposed

The fixed radial interval

    R = {(r exp(i phi_0), theta_0): r_min <= r <= r_max}

meets each selected component once and misses all others between levels.
Choose its endpoints beyond the selected radii. A thin regular
neighbourhood is a ball and its exterior is a ball. Removing this
neighbourhood shortens every component to a proper arc in the exterior.
The local torus-product charts give a linear relative mesh for this
operation.

On the tube frontier the two ends of M_i lie in the two opposite
meridional tangent directions; the ends of L_i lie in the other two
opposite longitudinal directions. Thus there are four actual angular
rails, each ordered by increasing radius, with one pair occupied at
each level. Their registration and the intervening cells cost O(n).
The construction exposes this radial order. It does not prescribe an
independent chronological order for the same components.

Forgetting names, every link graph produced here is determined by one
binary word, so there are at most 2^n such graphs on n components.
Assigning arbitrary numerical labels to the radial levels is not new
unmarked information. A stable interleaving of two prescribed lists has
only a binomial number of choices and can be paid for by the existing
linear binary-partition chart; repeating such a construction over a
hierarchy charges its successive list lengths. No simultaneous chart
which beats that charge is proved here.

The positive fact is the O(n) realization of a potentially quadratic
number of pairwise linking tests. The remaining lower-bound question is
whether independently recoverable orders can be attached to these four
physical rails at subentropy cost. Neither the torus product nor the
fact that its components are unknotted supplies such registration.
