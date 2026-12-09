# Permutation coordinates for conjugacy classes in the mother group

Fix the presentation

\[
\Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle
=A_4*_{C_3}S_3.
\]

We consider transitive actions on 12N flags whose restrictions to both finite factors are free. They correspond to the oriented triangulations in the project dictionary. All subgroup classes here are conjugacy classes, with no normality assumption.

## Recognizing the same class

An unrooted isomorphism of the directed Schreier graphs preserving the three generator names is exactly an equivariant bijection of the flag sets. If one root has stabilizer H, its possible images have the point stabilizers conjugate to the target stabilizer K. Thus such a bijection exists precisely when H and K are conjugate in Γ. For an explicit test, fix one flag in the first action, try each target flag as its image and propagate along a,b,t. Reject as soon as any prescribed image conflicts. Transitivity and equality of degrees make a consistent propagation a bijection. This takes O((12N)²) generator steps for the fixed three generators. Retaining a root tests equality of the two stabilizers in the common generator coordinates. The global mirror can be tested separately for unoriented tables.

This equivalence counts classes in any specified set of admissible actions. For the sphere sector each member must also satisfy the edge-return normal-generation condition below. In a fixed four-colour anchor with two permutations generating the full symmetric group on at least three sites, every relabelling preserving the pair is the identity, since it centralizes the entire symmetric group. Varying the fourth matching then yields distinct named actions directly. The marker construction removes residual identifications on passing to uncoloured, unoriented triangulations. [Anchor and exact uncoloured inverse](native-symmetric-anchor.md)

## A double-coset parameter space

Normalize a,b to N specified copies of the regular A4 action. The permutation a has 4N cycles of length three. An admissible t pairs these cycles, reverses their a-orientations, and chooses one of three shifts on each pair. It never pairs one a-cycle with itself, since the S3 action is free. Choose one such t0. Then all admissible t are w t0 w^{-1}, where

\[
W=C_{S_{12N}}(a)=C_3\wr S_{4N}.
\]

The stabilizer of t0 in W is the centralizer of its regular S3 action:

\[
K=C_{S_{12N}}(a,t_0)\cong S_3\wr S_{2N}.
\]

The remaining simultaneous relabellings that keep a,b normalized form

\[
L=C_{S_{12N}}(a,b)\cong A_4\wr S_N.
\]

Thus the unrestricted action classes are the double cosets L\W/K. Select their transitive part for connected triangulations. In particular,

\[
|W/K|=3^{2N}(4N-1)!!,\qquad |L|=12^N N!.
\]

If Omega is an L-invariant collection of connected normalized actions, its number of conjugacy classes lies between |Omega|/|L| and 12N|Omega|/|L|. Indeed, the stabilizer of a point of W/K under L is the automorphism group of the transitive Gamma-set. Such an automorphism fixing one flag fixes every flag, so that group acts freely on the 12N flags and has order at most 12N. Forgetting orientation changes the final count by at most a factor two.

Root derived these coordinates and group independently checked them. The [rooted dual-tree coordinates](permutation-expander-sphere-sector.md) are better for the constructive lower bound: they absorb the tetrahedron labelling into an exponential marking cost and leave one symmetric-group permutation as the variable.

## The exact sphere subset

For p=b^{-1}t, an actual cycle of length ell at Hg gives the return g p^ell g^{-1} in the flag stabilizer H. Let D be their normal closure in H; one representative of each physical edge suffices, since its two ends give conjugate inverse returns after compatible basing. The sphere predicate is exactly

\[
D=H.
\]

No separate planar-link assumption is needed in this statement. The valid free-factor action first gives an orientable compact vertex-truncated three-manifold X with pi1(X)=H/D. If this group is trivial, Poincare–Lefschetz duality and the exact sequence of (X,boundary X) give H1(boundary X)=0. Its boundary surfaces are spheres; capping them gives S3 by the Poincare theorem. See the [existing proof](../sphere-coxeter-quotient.md). This is full normal generation, not ordinary generation of an edge-return Stallings core and not a finite-image or homology test.

## Where expanders act

Fixing the cycle coordinates of a, the zero-shift matchings form S_{4N}/(C2 wr S_{2N}). Kassabov's bounded generating sets of S_{4N} give uniformly expanding Schreier graphs on this space: its permutation representation is a subrepresentation of the regular representation. Allowing coordinate shifts gives at most 3^{4N} conjugate copies of this sector, which cover W/K. This number is exponential, so phase-sector pigeonholing loses only an exponential factor. [Kassabov, Theorems 2–3](https://arxiv.org/pdf/math/0505624)

The action w↦s w with s in W changes t alone, retaining a,b. It preserves the finite-factor relations. It is not simultaneous conjugation of the whole action, which would just relabel the same subgroup class. For a general s the peripheral permutation changes by the exact identity

\[
p'=(b^{-1}s b)\,p\,s^{-1}.
\]

This records what must be tracked in the edge-return words. The expander theorem does not state that D=H is preserved by these moves.

An action on W/K also does not automatically descend to a well-defined move on double cosets: left multiplication by s need not respect left L-orbits. One may retain marked actions and apply the proven fibre bound afterwards, or explicitly average over the L-markings. The rooted-tree model avoids confusing this quotient issue with a new factorial loss.

The constructive question is now to find many terminal permutations satisfying D=H, using sphere-preserving switches, a useful lower estimate on returns to this subset under an expanding walk, or another algebraic certificate for full normal generation. No superexponential sphere count is established here.
