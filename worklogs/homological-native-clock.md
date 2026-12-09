# What the abelianized native clock remembers

This is an obstruction to a particular proposed statistic, not to an
exponential upper bound. It concerns the actual primal-edge meridian
filtration, independently of any interval-pairing algorithm.

Let T triangulate S^3, let G be its embedded primal multigraph, and retain
all its vertices. After imposing the edge meridians outside an edge set
F, the native partial group is the fundamental group of the exterior of
the spatial graph (V(G),F). This is the dual-handle identification used
in [the reverse clock](reversing-the-sphere-clock.md#the-native-normal-generation-clock-can-be-evaluated-on-spheres).
Abelianization gives, naturally under deletion of edges,

    H_1(exterior(F); Z) = H^1((V(G),F); Z).

One can obtain the isomorphism directly by pairing a meridian cycle in
the complement with graph cycles by linking number, or by Alexander
duality. In particular this group is free abelian of rank

    beta_1(F) = |F| - |V(G)| + c(F).

Keeping isolated vertices only removes additional balls from the
exterior; it does not change H_1. The maps obtained by filling more edge
meridians correspond to restriction of graph cohomology. Consequently
the entire integral H_1 persistence module of this clock, including its
maps rather than just its ranks, depends only on the abstract primal
graph, its named edges and their ringing times. It does not remember
the spatial embedding or the tetrahedral face pairings.

The same argument applies to any closed orientable integral homology
three-sphere: linking and duality give the same natural cohomology
description. Abelianizing therefore loses even the distinction between
a sphere and a nonsimply connected integral homology sphere with the
same primal multigraph. This assertion is conditional on the stated
graph; it does not assert that every prescribed graph has triangulations
of both kinds at any particular size.

## One vertex makes the loss exact

For a one-vertex N-tetrahedron sphere, the primal graph has e=N+1 loop
edges. Give them independent unit-rate exponential clocks X_e. At time
t, let F_t consist of the edges whose clocks exceed t. The meridians of
those loops are a basis, so

    H_1(exterior(F_t); Z) = Z^{F_t},
    beta_1(F_t) = sum_e 1_{X_e > t}.

Every ringing event removes one independent coordinate. Thus the
unweighted integrated rank is exactly

    integral_0^infinity beta_1(F_t) dt = sum_e X_e.

It has the Gamma(N+1,1) law and expectation N+1, on every such sphere.
More generally, for any fixed nonnegative measurable time weight a(t),
Tonelli gives the pathwise identity

    integral_0^infinity a(t) beta_1(F_t) dt
        = sum_e integral_0^{X_e} a(t) dt.

No choice of the common time weight distinguishes the gluings. For
example a(t)=1/(1+t) gives sum_e log(1+X_e), again the same law for all
one-vertex spheres of this size. Any measurable statistic of the whole
abelianized filtration, invariant under relabelling its loop edges,
has this same input-independence.

On spheres the actual group becomes trivial exactly when F_t is a
forest. In the one-vertex case this is exactly F_t empty, so its hitting
time is max_e X_e, as already recorded in the reverse-clock note. This
last equality is a statement about actual groups on completed spheres;
the rank calculation alone would give the same homological hitting law
on an integral homology sphere without proving its fundamental group
trivial.

An aggregate over all subgroup inputs can still be useful, and the
nonabelian partial groups retain information absent from their
abelianizations. The statements above show precisely why a linear
integrated Betti drop evaluated separately on spheres supplies no
bound on how many sphere inputs there are. A counting argument must
add a controlled reconstruction or a sphere-sensitive aggregate
estimate.
