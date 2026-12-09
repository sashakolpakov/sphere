# Common divisors of local degrees over a knotted strand

**Theorem.** Let a finite connected PL branched cover of a ball, branched over a tangle of disjoint properly embedded arcs, have a ball as its completed source. If a strand is knotted after the other arcs are forgotten, the greatest common divisor of the lengths of **all** cycles of its meridian on the sheets is one. These lengths are the local degrees over that strand. This includes imprimitive and nonregular covers. In particular, if all local degrees at that strand are powers of a single prime, at least one is one.

**Cyclic intermediate cover.** Write \(X\) for the tangle exterior and \(H\leq\pi_1X\) for the subgroup of one marked sheet. Suppose an integer \(q>1\) divides every local degree over a strand \(A\). The linking character to \(\mathbb Z/q\) sends its positively oriented meridian to one and every other strand meridian to zero. Every primitive meridian return in \(H\) is a conjugate of a meridian raised to the length of its sheet cycle. Each has character zero. Attaching the lifted meridian disks kills these returns and gives the fundamental group of the completed source. Since this is a ball, the returns normally generate \(H\). Thus \(H\) lies in the kernel of the character.

The exterior map therefore factors through the cyclic linking cover of degree \(q\). The factorization extends over the arcs. In each normal disk the intermediate local degree is \(q\) over \(A\) and one elsewhere, and divides the original local degree. The two local power maps compose to the original power map, including at the endpoint collars. The intermediate completed manifold \(M_q\) is the cyclic cover branched only over \(A\). Its boundary is the connected cyclic cover of a sphere branched fully at two points, hence a sphere.

**Why the intermediate manifold is a ball.** The branched map from the source ball to \(M_q\) lifts to its universal cover. The lift has compact image, and is open in the relative manifold topology, by the same disk and endpoint models. It is therefore surjective. The boundary of the source maps onto the whole boundary of the universal cover, since interior points map to the interior. That boundary is connected. The inverse image of the simply connected sphere \(\partial M_q\) in the universal cover consists of one sphere per element of \(\pi_1 M_q\), so \(M_q\) is simply connected. Capping its boundary gives a simply connected closed 3-manifold, hence a 3-sphere by Poincaré. PL Schoenflies now gives \(M_q\cong B^3\).

**The branch arc is unknotted.** Smooth the cyclic PL action on the ball equivariantly. An invariant collar allows its smooth double across the boundary sphere. The doubled action on the 3-sphere is conjugate to an isometric action by Dinkelbach–Leeb's Theorem E. Their Proposition 2.11 makes its restriction to the invariant ball conjugate to an orthogonal action there. Since the cyclic deck generator preserves orientation and fixes the lifted branch arc, its quotient is the ordinary rotation quotient of a ball, with an unknotted diameter as branch image. Thus a knotted \(A\) precludes every such common divisor. [Lange, *Equivariant smoothing of piecewise linear manifolds*, main theorem, p. 1](https://arxiv.org/pdf/1507.02395#page=1) · [Dinkelbach–Leeb, *Equivariant Ricci flow with surgery and applications to finite group actions on geometric 3-manifolds*, Theorem E and Proposition 2.11](https://arxiv.org/pdf/0801.0803#page=9)

**Hall tangle.** In the marked trefoil construction, restoring the handle with meridian \(R\) and leaving the \(t\)-strand drilled gives the trefoil exterior. The \(t\)-strand by itself is consequently knotted. Its permutation must satisfy the gcd condition in every ball cover, with arbitrary local degrees at \(R\). The earlier full-cycle case also follows by this argument. [Marked trefoil construction](nontrivial-free-tangle-ball-covers.md) · [Local knots in one-boundary covers](local-knots-one-boundary-covers.md)

## Several spherical boundary components

Let the connected completed source Y instead be S³ with the interiors of v disjoint balls removed. Its fundamental group is still trivial, so the same factorization works for every common divisor g>1 of the meridian cycle lengths at a selected strand. Let M_g be the degree-g cyclic cover branched only over that strand. Then
\[
 h_g=|\pi_1(M_g)|<\infty,\qquad h_g\le v,\qquad g h_g\mid d,
\]
where d is the original degree. These conditions apply to all connected actions, with no assumption about normality or the action of the other meridians.

Indeed the map Y→M_g lifts to the universal cover of M_g. The compact image of the lift is both open and closed, so the lift is onto and this universal cover is compact. Hence its degree h_g is finite. Its boundary has exactly h_g sphere components because ∂M_g is one simply connected sphere. Each is covered by at least one boundary component of Y, proving h_g≤v. The lift remains a finite branched cover. Multiplicativity of degree in the two factorizations gives d=g h_g e for its positive integer degree e. This argument uses all actual return relations to obtain the first factorization.

If closing the selected strand by a trivial exterior arc gives the torus knot T(p,q), with p,q≥2 coprime, capping M_g gives the Brieskorn manifold M(p,q,g). Put
\[
 \delta=\frac1p+\frac1q+\frac1g-1.
\]
Milnor proves that its fundamental group is finite exactly when δ>0, and in that case
\[
 h_g=\frac{4}{p q g\,\delta^2}.
\]
For δ<0 its universal cover is the universal covering group of SL₂(ℝ); for δ=0 it is a simply connected noncompact nilpotent Lie group. Compactness of M(p,q,g) therefore makes the fundamental group infinite in both remaining cases. [Milnor, Lemma 1.1, Corollary 3.2, Theorem 4.5 and §§6,8](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnbries.pdf)

Thus every such common divisor must satisfy δ>0, v≥h_g and g h_g dividing d. The lower bounds v=h_g and d=g h_g are attained together: take the ordinary universal cover of M_g, which is S³ with h_g balls removed, and compose with its cyclic branched map. Restore any other tangle strands with identity monodromy. All cycles at the selected strand then have length g. This is a sharp construction for these topological and degree restrictions, not a count growing with d.

For the trefoil strand of the current fixed tangle the complete table is:

| Common divisor g>1 | Fundamental group of M_g | Minimum v | Required divisor of d |
| --- | --- | ---: | ---: |
| 2 | C₃ | 3 | 6 |
| 3 | Q₈ | 8 | 24 |
| 4 | Binary tetrahedral group | 24 | 96 |
| 5 | Binary icosahedral group | 120 | 600 |
| g≥6 | Infinite | Impossible | Impossible |

The finite groups are respectively the commutator subgroups of the binary dihedral group of order 12, the binary tetrahedral group, the binary octahedral group, and the binary icosahedral group in Milnor's spherical description. In particular M(2,3,3) has quaternion fundamental group of order eight. Taking g to be the greatest common divisor gives the same restrictions on that gcd itself. For a ball v=1, the original gcd-one conclusion follows.

The source classification is classical. The deduction here concerns common local degrees in arbitrary sphere-producing tangle actions and their boundary and total-degree costs. The theorem and the cited linearization and cyclic-cover inputs have passed root and independent review.
