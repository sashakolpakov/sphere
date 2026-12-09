# Exponential inverse coordinates survive disjoint supplementary relators

There are complete S³ Heegaard diagrams of genus g with O(g) crossings and uniformly bounded original curve degrees for which the following holds. A positive proportion of their generator coordinates cannot have a unit certificate using a bounded number of distinct relators, even after adding arbitrarily chosen simple curves disjoint from the entire original blue system, if the enlarged stock has only polynomially many crossings. Relator multiplicities in the certificate are unrestricted.

More precisely, for constants c,eta>0, there is an integer functional phi on the generator lattice with

    |phi(e_i)| >= exp(cg)

for at least eta g of its coordinate vectors. Its absolute value on EVERY old or supplementary relator exponent vector is at most one. If a hard e_i is in the rational span of q linearly independent columns from a stock of total crossing count P, then

    exp(cg) <= q (P/q)^(q-1).                         (1)

Thus a total budget P=O(g) requires q=Omega(g). A budget P=O(g polylog(g)) requires q=Omega(g/log log g), and a fixed polynomial budget P=O(g^A) requires q=Omega(g/log g). In particular, no fixed-size support works at polynomial crossing cost, even with unbounded integer coefficients or unbounded repetitions of its relators.

This is a statement in the fixed complete diagram and its generator basis. It permits supplementary curves with unbounded length and permits them to intersect one another. Each must remain disjoint from all original blue curves. It does not cover moving the original disk systems, sliding them to a new basis, or adding curves that cross the original blue system.

## The geometric source already exists in the repo

Use the actual layered-torus sphere construction in
[Farey sphere presentations](../farey-sphere-presentations.md). It gives linear-size triangulated S³'s and their complete primal/dual Heegaard diagrams with these properties:

* g=Theta(n), total raw crossings O(n), each old blue word has length at most three, and old generator occurrence counts are uniformly bounded;
* the square exponent matrix E, with relators as rows, is unimodular;
* there is an integral vector psi with E psi=b, where b has at most a fixed number K of nonzero entries, all of absolute value at most six;
* at least eta_0 g coordinates of psi have magnitude at least exp(c_0 g).

For clarity, the geometric reason is a torus product with successive L/R basis-addition blocks, followed by their literal reverse blocks. Fixed meridian solid tori cap its two unchanged end charts to S³. Every two forward steps at least double both positive periods. The last half of the distinct outward levels supplies linearly many physical loop edges with exponentially large periods. A primal spanning tree cannot contain a loop, so all those coordinates survive. The period cochain has coboundary only in the two fixed caps, with bounded values and bounded support. Its values on the non-tree edges and its coboundaries on the retained triangle relators give E psi=b. The entire construction, including both complete disk systems and their linear crossing count, is geometric; no linear realization of an arbitrary short algebraic presentation is assumed.

For each of the hard coordinates i,

    psi_i = sum_(j in supp b) (E^(-1))_(ij) b_j

forces some |(E^(-1))_(ij)| >= exp(c_0 g)/(6K). Pigeonhole over these at most K columns. One column j has exponentially large entries on a positive proportion of the coordinates. Set

    phi = E^(-1) e_j.

It is integral. After adjusting the absolute constants, it has the properties at the beginning of the note. If B=E^T denotes the matrix whose columns are the old blue exponent vectors, then

    B^T phi = e_j.

In particular the functional phi evaluates to zero on every old blue column except the j-th, where it evaluates to one. This also directly proves exponentially large entries of B^(-1), by transposing the displayed inverse-column statement. The hard coordinates are not artifacts of a long diagram: the original geometric stock remains linear in g.

## Disjoint supplementary curves cannot increase this functional

Cut the Heegaard surface along the complete original blue system beta_1,...,beta_g. The result is a sphere with 2g boundary circles. Every additional simple closed curve delta disjoint from all beta_j lies in this planar cut surface, or is a parallel copy of one of its boundary circles.

Orient delta and one of the two sides that it bounds in the capped sphere. In surface homology its class is the sum of the oriented boundary circles on that side. Each old beta_j contributes two oppositely oriented boundary circles. Therefore

    [delta] = sum_j c_j [beta_j],     c_j in {-1,0,1}.

This includes the cases that both, one or neither boundary copy lies on the chosen side. Apply algebraic intersection with the fixed red disk boundaries. If v_delta is the new exponent vector, then

    v_delta = B c,       phi^T v_delta = c_j in {-1,0,1}.       (2)

No bound on the complexity of delta or its intersection with the red system was used. The supplementary curves need not be mutually disjoint for (2), so it also applies to every ordinary disjoint augmentation of the diagram. A zero exponent vector can be ignored in a unit certificate.

## Cofactors bound certificates by distinct support

Suppose a unit coordinate e_i has a certificate supported on k distinct old or supplementary relators. Abelianizing gives an integer combination of their exponent vectors equal to e_i. In particular e_i lies in their rational span. Choose q<=k linearly independent columns v_1,...,v_q spanning it, and write

    e_i = sum_(s=1)^q a_s v_s.

Let L_s be the raw crossing length of the corresponding curve; its exponent vector has l1 norm at most L_s. Choose a nonsingular q-by-q row minor A of these columns. Its determinant is a nonzero integer. Cramer's rule, expansion along the unit-coordinate column, and Hadamard's inequality give

    |a_s| <= product_(t != s) L_t.

This uses rational coefficients and therefore does not impose an extra primitivity assumption on the chosen minor. A suitable minor necessarily sees the nonzero coordinate of e_i; otherwise its invertibility would force all a_s to vanish.

By (2),

    |phi(e_i)| <= sum_s |a_s|
                <= sum_s product_(t != s) L_t
                <= q ((L_1+...+L_q)/q)^(q-1)
                <= q (P/q)^(q-1).

The penultimate inequality is the elementary symmetric-mean inequality. It also follows by successively averaging pairs of nonnegative L_s: at a fixed sum, the relevant elementary symmetric polynomial cannot decrease. For q=1 the bound is one. This proves (1).

For P<=Cg, putting q=o(g) makes the logarithm of its right side

    log q + (q-1) log(Cg/q) = o(g),

contradicting the exponential left side. If P<=Cg(log g)^A and q=o(g/log log g), the same expression is o(g). For P<=Cg^A and q=o(g/log g), it is again o(g). These prove the stated support bounds. Arbitrarily large coefficients cannot evade them: Cramer's rule produces a bounded rational representation whenever the claimed small support spans the unit coordinate at all.

Finally, a nonabelian van Kampen proof using only k distinct relator types gives such an integer certificate after abelianization, irrespective of conjugating words and repetition counts. The obstruction therefore applies to those local unit proofs as well. The older Farey theorem established exponentially large proof area; the additional conclusion here is robust failure of bounded DISTINCT support after disjoint geometric augmentation.

For comparison with [weighted unit certificates](weighted-unit-certificates-at-unbounded-valence.md), a linear total crossing budget forces initial raw support length Omega(g) for each of Omega(g) coordinates. Thus the sum of their initial certificate support lengths is Omega(g^2); weighting by log(1+d_i) cannot reduce that lower bound. This does not establish a quadratic cost for the adaptive theorem: after previously decoded coordinates are erased, the same large functional need not descend to the quotient. A cheap residual elimination order remains a separate question.

## Independent review

The words agent independently checked the planar-cut coefficient bound, the transpose convention, the nonsingular-minor argument, the cofactor and elementary-symmetric estimates, and all three asymptotic support regimes. The review confirms the stated initial-support scope and the exclusion of slides or changes to the original blue system.
