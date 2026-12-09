# What cover-and-fill can repair in the graph-basis construction

The short integral graph basis supplies a linear-size integral homology
sphere, but changing its strand crossings, passing to finite covers, and
choosing new filling slopes cannot in general turn that construction into
a sphere. The following obstruction concerns this particular construction;
it does not restrict other sphere realizations of the same bare graph.

Let G be a connected graph of rank r, and let w_1,...,w_r be the based
words represented by a chosen integral circuit basis, with arbitrary
access paths. Put

    Q = pi_1(G) / <<w_1,...,w_r>>.

Use the punctured-sphere vertex blocks and sphere-product edge blocks of
[the existing graph-basis surgery](../three-occurrence-integral-bases.md)
to form M_0 = #^r(S^1 x S^2). Route the circuits as disjoint knots K_i
and let X = M_0 minus int(nu K). The allowed routing may have arbitrary
knotting and linking, provided each K_i retains the specified free
homotopy class in M_0.

**Theorem.** For every connected finite cover X' -> X of degree d and
every simultaneous Dehn filling Y of all boundary tori of X', there is
a surjection

    pi_1(Y) -> J <= Q,           [Q:J] divides d.

Consequently, if Y is S^3, then Q is finite and |Q| divides d. If Q is
infinite, no such cover has any sphere filling. This holds for every
choice of slopes, not just lifted longitudes.

**Proof.** Filling the meridians of X recovers M_0. Thus inclusion
induces a surjection pi_1(X) -> pi_1(M_0) = pi_1(G). Compose it with the
quotient onto Q, and call the composite rho. A peripheral meridian maps
to 1 already in pi_1(M_0); a peripheral longitude maps to a conjugate
of w_i there. Hence rho kills the entire peripheral subgroup of every
boundary torus, regardless of the longitude framing.

Let H <= pi_1(X) be the index-d subgroup for X' and set J = rho(H).
Each peripheral subgroup upstairs lies in H intersected with a conjugate
of a downstairs peripheral subgroup. It therefore lies in ker(rho).
The surjection H -> J descends through every filling relation and gives
the asserted surjection pi_1(Y) -> J. The index identity is

    d = [Q:J] [ker(rho): H intersect ker(rho)].

For a sphere Y, J=1, so Q is finite and its order divides d. All these
arguments depend only on the free homotopy classes w_i, which crossing
changes of the routed link do not alter. QED.

For the native basis of an integral homology sphere M, omit the
primal-tree edge meridians. Attaching the other dual 2-cells to the dual
graph gives a spine of M minus a ball, so Q is exactly pi_1(M), not just
a quotient with the same abelianization. In particular an infinite-group
integral homology sphere cannot be repaired by the route above at any
budget. The statement is stronger than the observation that a direct
finite cover of an aspherical manifold cannot be S^3: the cover here is
of the drilled exterior, can have arbitrary peripheral degrees, and may
be filled along entirely new slopes.

There is a small positive exception, already priced in
[the Floer-filter note](../floer-subgroup-sphere-filter.md): a spherical
integral homology sphere is S^3 or the Poincare sphere. The latter's
universal cover uses exactly 120N tetrahedra for an N-tetrahedron input;
at most (2880N)^2 deck markings recover a given quotient from the lifted
unlabelled sphere. This is an existing constant-cost transfer, not a new
large source. The theorem above explains why extending it by covering
the graph-basis surgery exterior cannot reach the infinite-group sector.

Thus a positive repair of a rich integral-homology support family must
change its actual nonabelian attaching words, discard the common
quotient, or construct a different geometric disk system. Rechoosing
crossings or filling slopes alone does none of these. No restriction on
the number of S^3 face tables supported by G is inferred.

The finite N<=8 equality of integral-homology-sphere and sphere
*supports* is consistent with this obstruction: another face table on
the same quartic graph can have different attaching words. It is that
replacement, together with its geometric cost and recoverable Euler
registration, which remains to be constructed.
