# Negative tetrahedron costs for facet joins and complete vertex links

A facet connected sum of two simplicial three-spheres saves two tetrahedra. A connected sum after excision of a vertex star from each side saves two tetrahedra for every triangle of the matching vertex links. The first operation gives an exact positive series with arbitrary piece sizes. The second gives an asymmetric counting inequality for two stocks of spheres with the same interface. Throughout, a full flag orders the four vertices of a tetrahedron. Isomorphisms may reverse orientation.

## Facet joins with arbitrary arity and size

Let \(s_n\) count fully flagged simplicial three-spheres of size \(n\). Let \(p_n\) count those with no missing tetrahedron, including the boundary of a four-simplex. A missing tetrahedron is a set of four vertices supporting all four boundary triangles and no tetrahedron. This is the usual prime connected-sum decomposition of a simplicial sphere, with the simplex boundary included among pieces. Nevo and Novinsky also state the unique prime decomposition for homology spheres. [Prime decomposition, p. 2](https://pi.math.cornell.edu/~eranevo/homepage/Novinsky.pdf#page=2)

For two simplicial spheres delete the interiors of one tetrahedron from each and sew their boundary spheres by any simplicial bijection. The sum remains simplicial. The sides share precisely the identified tetrahedron boundary, and neither side contains its four-vertex simplex. No edge joins vertices strictly on opposite sides. Hence any missing tetrahedron of the sum belongs to one side or is exactly the sewn boundary. Old missing tetrahedra remain missing, because the entire proper boundary of each excised tetrahedron survives.

In a tree of prime pieces the missing tetrahedra are therefore precisely the seams, including when selected facets of a piece are adjacent. An embedded missing boundary separates the sphere into two balls by PL Schoenflies. Cut and cap on that boundary, obtaining two smaller simplicial spheres. On a tree this undoes the designated edge and recovers the two subtrees, with their filled attachment tetrahedra recorded. This statement also follows by doing that edge last in the tree's construction: different joins delete distinct original tetrahedra and impose the same vertex identifications in either order. It remains valid when a piece uses all its facets. Conversely, successively cut on missing boundaries of an arbitrary sphere until the resulting pieces are prime. Each cut decreases the number of missing boundaries by one and leaves exactly the other boundaries on the two capped sides. This gives a tree presentation, and reversing the cuts at the identified seams gives unique registered pieces from any such presentation.

Keep the root flag on a surviving tetrahedron. Every piece reserves one facet, the root facet in the top piece and the incoming filled facet in each other piece. A flagged parent canonically names its other facets and orders their corners, for instance by propagation and lexicographic traversal of the rooted finite table. Each occupied facet takes a child whose own full flag designates its incoming tetrahedron. The gluing matches the two orders. Specifying the child flag already accounts for the boundary bijection, since the decoder transports the parent's canonical order through the seam. A tetrahedron flag is free under automorphisms. Thus, for \(S(z)=\sum s_n z^n\),
\[
   S(z)=\sum_{n\ge5}p_nz^n(1+z^{-2}S(z))^{n-1}.
\]
This equality counts actual unlabelled flagged spheres. It allows mixed sizes, all arities, and adjacent selected facets without extra tags. Set \(U=S/z^2\), \(P(t)=\sum_{n\ge5}p_nt^{n-2}\), and \(t=z(1+U)\). The inverse relation is \(z=t(1-P(t))\). Lagrange inversion gives
\[
  s_{M+2}={1\over M+1}[t^M](1-P(t))^{-M-1}.
\]
In particular, for any finite nonempty prime stock the corresponding exact reciprocal growth radius is \(1/\max_{0\le t\le t_0}t(1-P(t))\), where \(t_0\) is the unique positive root of \(P(t_0)=1\). The maximum is at the unique zero of \(1-P(t)-tP'(t)\) in this interval. Indeed the inverse branch is increasing up to this maximum and has a square-root singularity there, while the positive formal recursion is bounded by the real branch everywhere before the maximum.

## A finite-cutoff transfer for slow divergences

Put \(T_N=\max_{5\le n\le N}s_n^{1/(n-2)}\) and \(Q_N=\max_{5\le n\le N}p_n^{1/(n-2)}\). There is a universal \(C\) with \(s_n^{1/(n-2)}\le Cn\). In fact labelled face pairings have at most \((4n-1)!!6^{2n}\) tables. The \(24^n n!\) changes of chamber names and corner names act freely on fully flagged tables, with only \(24n\) choices of flag on a labelled table. Taking the quotient gives \(s_n\le(C_0 n)^n\), which implies the stated estimate after changing the constant.

Then, as \(Q=Q_N\) tends to infinity,
\[
         Q_N\le T_N\le Q_N+O(\log Q_N).
\]
For this estimate truncate the prime stock at \(N\). For every \(n\le N\) it retains every prime factor occurring in a sphere of size \(n\), by additivity of the positive shifted sizes \(n-2\). Its marked series \(U\) hence agrees through shifted degree \(N-2\). Choose a constant \(K\) sufficiently large compared to \(C\), put \(z=(1-K\log Q/Q)/Q\) and \(u=Q^{-2}\). The positive fixed-point expression for \(U\) at \(u\) is
\[
 (1+u)\sum_{5\le n\le N}p_n\{z(1+u)\}^{n-2}.
\]
For \(n\le Q/(2C)\), the sum is \(O(Q^{-3})\). To see this, \(z(1+u)\le1/Q\) for large \(Q\). The finitely many terms through size ten are \(O(Q^{-3})\); the terms from 11 through \(\sqrt Q\) are bounded by the geometric tail with ratio \(C/\sqrt Q\) starting in exponent nine. Beyond \(\sqrt Q\) use the ratio \(1/2\). For \(n>Q/(2C)\) use \(p_n\le Q^{n-2}\). The resulting geometric tail has ratio at most \(1-K\log Q/(2Q)\), so is \(O(Q^{-3})\) for large enough fixed \(K\). The full expression is less than \(u\). Iterating from zero bounds \(U(z)\le u<1\), hence \(s_n^{1/(n-2)}\le1/z=Q+O(\log Q)\) through \(N\). Also, if \(Q_N\) stays bounded, choosing \(z\) uniformly small makes the same recursion a uniform supersolution at \(u=1\). Thus unbounded native rates are equivalent, and even an arbitrarily slow divergence survives the prime restriction at the same cutoff. Removing a flag changes a count by at most \(24n\).

## One weld registers a complete vertex link

Take two possibly different stocks of simplicial three-spheres, with \(n_i\) tetrahedra in stock \(i\). Use the first corner of the full tetrahedron flag as a marked vertex. Restrict to degree \(d\) there, and let \(f_i(L)\) count inputs having the given fully flagged triangulated two-sphere \(L\) as vertex link. The remaining corners of the source flag give the three ordered corners of its link triangle. An isomorphism on a connected fully flagged triangulated surface is unique.

In each sphere remove the open star of its marked vertex. The remaining triangulated ball has boundary \(L\) and contains \(n_i-d\) tetrahedra. Glue any two with the same \(L\) by the unique marked boundary isomorphism. This joins balls along their whole boundary and gives a generalized three-sphere with \(N=n_1+n_2-2d\) tetrahedra. The generality permits distinct faces on identical vertex sets after gluing. The construction registers all \(d\) boundary triangles and both interiors' data in one join.

Let \(G_N\) be the unlabelled, unflagged generalized sphere count. There is an asymmetric two-stock estimate
\[
 24N G_N\min\{2^N,{2N\choose d}\}\ \ge\ \sum_L f_1(L)f_2(L).
\]
Use as output flag the three marked seam corners and the fourth corner of the tetrahedron on the first side. One bit per chamber for its side specifies every cross-pairing. Alternatively, mark the \(d\) physical seam triangles among the \(2N\) physical triangles. Cutting them recovers the two connected balls in the order given by the flag. Coning each boundary to one new vertex restores both original spheres and their full flags. Each marked output thus has a unique input pair. For identical stocks Cauchy–Schwarz gives the additional lower bound \((\sum_L f_1(L))^2/\#\{L:f_1(L)>0\}\) on the right side.

There is a smaller marking cost whenever each tetrahedron outside the removed star has at least one vertex outside the link. If the glued outputs have at most \(V\) vertices, mark vertices according as they come strictly from the first side, strictly from the second or from the common seam. The hypothesis recovers the side of every tetrahedron. Thus \(3^V\) can be included in the minimum, giving a subexponential inverse cost for \(V=o(N)\) even when \(d\) is linear in \(N\). The factor \(f_1(L)f_2(L)\) counts compatible intrinsic data from the two sides. A fully flagged link supplies a unique registration, so multiplying once more by independently chosen permutations of its boundary triangles would overcount. A superexponential lower bound from this weld still needs sufficiently many compatible fillings of common links.

The [native check](verify_negative_cost_simplicial_joins.py) recovers six prime pieces when all five facets of the central piece have been consumed, compares four stacked-sphere generations with their predicted full-flag counts, and sews two different complementary balls along all twelve triangles of one registered link.
