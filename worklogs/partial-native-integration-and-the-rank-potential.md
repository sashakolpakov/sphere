# Partial group integration measures the same rank potential

This gives an independently derived continuous interpretation of [the rank potential](common-tree-rank-potential-and-canonical-blocks.md). It uses the actual paired planar graphs and their integral incidence matrices, not an interval-pairing algorithm.

Write A=G for the native fan graph and B=P* for the dual of its native path graph P. Their full graphic ranks add to e=|E|. Let F be a set of exposed transpositions, U=E\F the remaining edges, and

    g(F)=r_A(F)+r_B(F)-|F|.

The graphs in the [native nonabelian integration model](nonabelian-common-gradients-in-paired-plane-graphs.md) are X=P=B* and Y=G*=A*. Their common edge directions are the native ones. Assume the chart is an integral homology sphere. In particular the full integer gradient-difference matrix

    M = [ incidence_X^T , -incidence_Y^T ]

with one root in each connected graph is square and unimodular, by the [native determinant calculation](group-gradient-energy-and-native-hessian.md).

## Restriction to the unexposed edges

For a plane connected graph C, the dual rank identity is

    r_(C*)(U)=|U|+r_C(E\U)-r_C(E).

One direct proof maximizes |U∩T*| over dual spanning trees T*=E\T. The minimum number of U edges in a primal tree is r_C(E)-r_C(E\U), obtained by extending a maximal forest in E\U. Applying the identity to both A and B gives

    r_X(U)+r_Y(U)-|U| = g(F).

For each of X[U] and Y[U], normalize one vertex potential to the identity in EACH connected component, including isolated vertices. There are r_X(U)+r_Y(U) potential variables. Let M_U be their integer gradient-difference matrix, with one equation per edge of U.

M_U is split-surjective over the integers. To see this, the rows of the original unimodular M indexed by U already give a split surjection onto Z^U. Replacing the old one-root potential coordinates by component-normalized potentials and independent component constants is an invertible integer coordinate change. The component-constant columns are zero in the edge equations and can be omitted. The remaining map is still onto. Its kernel is consequently a free direct summand of rank

    r_X(U)+r_Y(U)-|U| = g(F).

## Exact abelian count

For ANY abelian group K, the common gradient labellings on U are in bijection with the solutions of M_U=0 over K: component-normalized potentials integrate a gradient uniquely. An integer splitting and basis for the kernel therefore give a noncanonical isomorphism

    Grad_K(X[U]) ∩ Grad_K(Y[U])  ≅  K^g(F).

In particular, for a finite abelian K the number is EXACTLY |K|^g(F). The graph restrictions retain their actual labelled edges and orientations. The formula does not count how many possible registrations of those edges exist.

Thus every zero of the rank potential is a set of exposed edges for which the remaining partial system has only the identity abelian common gradient. This statement holds for all abelian target groups, including groups with torsion; real rank alone would not establish it without integral surjectivity.

## A local continuous statement for nonabelian groups

For a Lie group K of dimension d, use the same component-normalized potentials and form the smooth map

    Psi_U(z,t)_a = grad_X(z)_a grad_Y(t)_a^(-1),  a in U.

At the identity its differential is M_U tensored with the identity on the Lie algebra. It is surjective. The implicit function theorem implies that the solutions Psi_U=1 near the identity form a smooth manifold of dimension d g(F). Equivalently the local zero set of the corresponding nonnegative gradient-difference energy has precisely this dimension. No assertion about other components, nonidentity representations, or other critical points follows.

The normalization matters. If all original potential variables and only the two original roots are retained, removing |F| equations leaves a local solution manifold of dimension d|F|. The independent constants on newly disconnected components account for d(|F|-g(F)) of these dimensions. The displayed d g(F) is the freedom in the edge labellings AFTER these irrelevant component constants have been removed. It need not increase monotonically as edges are removed.

## A logarithmic volume with bounded total variation

Keep the original two roots and the fixed integer coordinates of the full M. Each edge equation has at most four nonzero entries, all equal to +1 or -1, so its row has squared Euclidean norm at most 4. For any subset R of rows define

    Phi(R)=log det(M_R M_R^T),    Phi(empty)=0.

Every row subset is independent. Cauchy–Binet expresses its Gram determinant as a positive sum of squares of integer minors, so Phi(R)≥0. Unimodularity gives Phi(E)=0.

When a new row a is added, the Schur complement formula gives

    Phi(R∪{a})-Phi(R)
        = log ||a - projection_span(M_R)(a)||^2
        ≤ log 4.

The residual is nonzero by independence. Along ANY order of the e rows, the total positive variation is therefore at most e log 4. Because the initial and final potentials are both zero, the total negative variation has the same magnitude. Hence

    sum of absolute successive changes of Phi ≤ 2e log 4.

This remains a bounded-variation statement for any nonsingular integer matrix with these row norms; when the determinant is not a unit, the nonnegative final value replaces zero. The equality of upward and downward totals is the unit-determinant case.

This is a quantitative logarithmic potential derived directly from linearized native integration. It uses fixed original coordinates, whereas g counts degrees of freedom after component normalization. No tetrahedron replacement has yet been charged to a drop of Phi. The potential also omits information: the [paired-bouquet example](group-gradient-energy-and-native-hessian.md) has factorially many rooted edge registrations with the same energy, and therefore the same linear volume data. Those registrations need not satisfy the remaining native manifold conditions. A bounded potential cannot substitute for checking those conditions or encoding the registration.

## Meaning for the two counting searches

The combinatorial excursion in a dependency block now has a precise interpretation: a double-rank rise increases the number of local common-gradient degrees of freedom by d, and a zero-rank step decreases it by d, after component normalization. Its integer analogue changes the finite-abelian count by a factor |K| or its inverse. The block endpoints have no such freedom.

This is an exact algebraic and local continuous analogy. It gives neither a geometric cancellation of a nonlocal gluing nor a tetrahedron-cost estimate. In particular a small value of g does not bound the number of edge registrations, and an isolated identity solution does not rule out other nonabelian solutions. A lower bound still needs a faithful geometric record; an upper bound still needs a decoder or another counting argument controlling those registrations.

The upper-bound agent independently checked dual rank complementation, the unimodular integer change from fixed roots to component roots plus independent constants, and the resulting split-surjection on retained edge coordinates. They give the claimed K-power even in the presence of torsion. The Lie statement is local at the identity by the submersion theorem. The projected-length identity and equal positive and negative variations in the Gram estimate hold with the fixed original coordinates and full unimodularity.
