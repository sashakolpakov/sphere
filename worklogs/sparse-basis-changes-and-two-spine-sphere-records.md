# Sparse free-basis changes give factorial two-spine sphere records

This is a sphere-certified source and a quantitative reduction. It does
not supply a subentropy triangulation bound. Its retained data are two
graph spines in one handlebody, rather than a full pair of disjoint
Heegaard curve systems.

## Every sparse table has an actual sphere realization

Let H be a standard unknotted genus-2g handlebody in S^3, and choose a
rose spine R_0 with petal basis a_1,...,a_g,b_1,...,b_g. Petals can be
subdivided into simple cycles. Their two families are distinguished by
two finite edge roles, but the individual petals are not labelled.

Fix k>=3, independent of g, and select a k-subset S_i of {1,...,g} for
each i. In a temporarily labelled basis define

    phi(a_i) = a_i product_(j in S_i, increasing) b_j,
    phi(b_j) = b_j.

This is an automorphism: its inverse replaces the displayed product by
its inverse, since all b generators are fixed. It uses kg elementary
Nielsen multiplications when arbitrary handle addresses are allowed.
That is an algebraic operation count, not a mesh bound.

The natural map from the handlebody group to Out(F_(2g)) is surjective.
For the explicit elementary multiplications, one may use the annulus
twists in Hensel's proof of Theorem 6.3 of
[A Primer on Handlebody Groups](https://www.math.lmu.de/~hensel/papers/hno4.pdf#page=21).
Choose a PL handlebody homeomorphism realizing phi, up to an irrelevant
inner automorphism, and put R_1=phi(R_0). A small ambient isotopy inside
H makes the two finite graphs disjoint. R_1 is still a spine of H.
The ambient manifold has never changed: it is the original S^3.

Thus every table S has an actual PL realization of the marked tuple

    (S^3, H, R_0, R_1, their A/B petal roles).

This does not use a Nielsen operation on native permutation rows. Such
an operation can fail the six-return normal-generation condition, as
shown in the repository's
[native Nielsen audit](native-nielsen-headless-result.md).
Here the homeomorphism is of an already embedded handlebody.

## An inverse needing only mod-two homology

In H_1(H;F_2), the R_1 petals have coordinates

    [a'_i] = [a_i] + sum_(j in S_i) [b_j],
    [b'_j] = [b_j].

Both spines supply bases. No basing paths or petal orientations are
needed over F_2. The identity A-to-A block identifies the R_1 A petals
with those of R_0; the identity B-to-B block does the same for B. The
remaining block is exactly the zero-one incidence matrix M_(i,j) of S.

A homeomorphism of marked tuples can permute the A petals and the B
petals. The two identity blocks force the corresponding permutations
on the other spine. Thus its effect on M is only an independent row
and column permutation. In particular the number of marked homeomorphism
types is at least

    binom(g,k)^g / (g!)^2
      = exp((k-2)g log g - O_k(g)).

This is a lower bound: the topology or full words may distinguish still
more tuples with the same homology matrix. No converse classification
by M is asserted. For k=3 the displayed bound is already factorial in
scale after forgetting all individual handle names.

## The exact cost target and the unmarked sphere inverse

Let c(M) be the least tetrahedron count of a triangulated sphere carrying
such a tuple with matrix M. The boundary of H must be a subcomplex, and
both spines must be actual graph subcomplexes. Counting this entire
simultaneous chart is part of c(M); separate short descriptions of its
pieces do not suffice. Existence above proves c(M) finite, with no uniform
small estimate claimed.

In an N-tetrahedron chart, all these marks can be encoded with a fixed
palette on cells: which side is H, which edges belong to which spine,
and their A/B roles. Suppressing degree-two subdivisions identifies
the two rose graphs. Their homology bases and M are then intrinsic up
to the row/column permutations already counted. There are at most
exp(CN) such markings of a fixed unmarked triangulation, for an absolute
constant C. No g! factor for naming individual petals is added here.

Consequently, if a subfamily of exp(c g log g) distinct matrix orbits
has c(M)<=N(g), it gives at least

    exp(c g log g - C N(g))

unmarked sphere types with at most N(g) tetrahedra. Any estimate
N(g)=o(g log g) for such a subfamily would prove the desired
superexponential lower bound. A bound O(g log g) alone would not.

The cost target can be weakened further. The decoder uses only that the
two marked graphs give the displayed homology bases in H. It does not
need the full free words, a chosen sequence of slides, or a short
product structure between the boundary of H and a neighbourhood of
either spine. The automorphism construction guarantees the stronger
spine realization, but a cheaper sphere construction retaining only
the homology condition would still satisfy this inverse.

## What extension and short words do not price

The qualitative extension theorem supplies no simultaneous relative
triangulation estimate. In particular, kg algebraic Nielsen operations
cannot be charged kg tetrahedra without actual local interfaces for
their chosen source and target handles. Successive slide bands or
surface charts may require additional intersections or subdivisions.

Replacing the two spines by complete disjoint boundary curve systems is
a stronger marking requirement. The existing
[finite-stock registration theorem](global-generator-amalgamation-of-trivial-modules.md)
and [unit-certificate decoder](weighted-unit-certificates-at-unbounded-valence.md)
already explain why bounded reduced relator lengths do not make those
literal geometric diagrams cheap. A triangulated product region between
a spine and the handlebody boundary need not supply a short, already
registered product chart for pushing every petal to that boundary.
This reduction does not assume that step is free.

The two-spine formulation is an independent group-theoretic entry to
the geometric registration problem, not a proved improvement over the
repository's tangle or linking constructions. It separates two issues:
all inputs already have genuine S^3 hosts and factorial unlabelled
distinctions; the remaining task is the single measured quantity c(M).

One can keep the exterior completely fixed. Start with a standard
O(g)-cell genus-2g splitting of S^3 and its R_0 spine, and require a
construction of R_1 inside H relative to the entire original boundary
chart. The original O(g)-cell exterior then closes it without a new
filling problem. The unpaid quantity is the simultaneous interior chart.

Roses are also inessential to the inverse. One may retain arbitrary
graph spines, a marked spanning tree in each, and A/B roles on their
non-tree edges. Contracting the marked tree supplies the same homology
basis. All these are finite cell roles, so the exponential marking
budget is unchanged. This permits shared tree segments in a prospective
construction.

Formal Stallings folds of the short words do not by themselves provide
that construction. A simultaneous three-dimensional realization must
retain compatible vertex-link charts and the fixed boundary registry.
An algebraic bound on the number of folds prices neither requirement.

## An actual baseline for the weaker graph marking

Write c_hom(M) for the same cost after replacing the second-spine
requirement by a graph whose marked fundamental cycles give the stated
homology basis. For fixed k there is a construction

    c_hom(M) = O_k(g log(g+1)).

Use the standard 0-handle with 2g attached 1-handles. In each 1-handle
put one fixed R_0 core and as many disjoint parallel R_1 lanes as the
displayed words request. There are (k+2)g total R_1 letter occurrences,
so the total tube chart is O_k(g). A cross-section with many interior
lane points can be triangulated linearly while keeping its outer rim
fixed; its product supplies the actual transport at both feet.

In the 0-handle, the R_0 tree can be reserved in a thin collar of a
boundary disk containing all handle feet. Choose its endpoint at each
foot distinct from every new lane endpoint. All new endpoints pass
through that collar on private short fingers, avoiding the tree. A
planar chart containing the old tree and the new foot points has linear
size. Reserve a second, private root-star patch for R_1; its incident
ends also pass to the inner ball on separate fingers. These are actual
product charts, and their total size is O_k(g).

What remains inside the inner ball is just a pairing of O_k(g) distinct
ports: connect successive letter lanes in each word, and connect its
first and last lanes to the prescribed root-star ends. Apply the
[relative pairing-ball construction](euler-pattern-pruning-by-unmarked-ball-replacements.md)
to this actual boundary chart. It costs O_k(g log(g+1)), with every
outer face and port fixed. This constructs a rose graph R_1, or its
tree-expanded version, with the desired paths through the handles.
Those paths have precisely the asserted homology coordinates.

The ball's arcs need not be isotopic to the paths of a handlebody
homeomorphism, and the construction does not claim that this R_1 is a
spine. The homology inverse does not need either property. Its cycles
are a basis because the displayed block-triangular matrix has identity
diagonal. The entire original exterior of H remains unchanged, giving
an actual S^3 chart. Thus the baseline is geometric; the still-open
improvement is to save an unbounded factor in this simultaneous port
registration on a factorial subfamily.

## Independent audit

Routing independently checked the topology and homology inverse. A
generic small ambient motion separates the second graph from the first
inside H, and the identity blocks force the paired row and column
permutations. Routing also checked the weaker graph construction: the
fixed R_0 tree occupies one collar level, the distinct new foot fingers
avoid it, and the private root-star patch supplies the other ends.
The remaining operation is exactly the paid pairing in an inner ball;
no spine assertion about the constructed second graph is used.
