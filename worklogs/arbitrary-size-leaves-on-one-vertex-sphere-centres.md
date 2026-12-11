# Recovering arbitrary one-vertex sphere leaves from a marked centre

A single marked one-vertex sphere of size \(n\) can register arbitrary one-vertex spheres at independently chosen faces. The children can be larger than the parent and can themselves contain any number of earlier joins. The sufficient condition is on the centre alone. Call a one-vertex sphere eligible as a centre when deleting any two distinct folded tetrahedra from its dual graph leaves it connected or empty. A folded tetrahedron has two faces paired together.

Use the [two-pillow join and two-arch return](one-vertex-return-for-independent-face-trees.md) at each occupied face. An occupied face costs ten tetrahedra, counting both sides and the two arches. It carries six parent face orders, six rim permutations and six arch assignments. The result is again a one-vertex sphere. Keep one flag on an original centre tetrahedron. No leaf sizes, flags or seam names are supplied to the inverse.

## Maximal components recover the children

First allow every centre face except those whose banks are two distinct folded tetrahedra. Call the number of allowed faces \(s(P)\). Each folded tetrahedron supplies at most two nonloop bank occurrences, so \(s(P)\ge n\). The leaf's incoming face and flag are unrestricted.

In the output consider pairs of distinct folded tetrahedra avoiding the marked centre tetrahedron. When deleting such a pair leaves precisely two components, take the tetrahedron set of the component away from the mark. Keep the inclusion-maximal sets. These are precisely the child sides of the true joins, and their bounding pairs are the true arches.

Indeed, the two arches of any one join bound its entire leaf and four leaf-side pillow chambers. The two inner-pillow tetrahedra on each side remain joined by two parallel edges. As in the arch-return proof, removing only one arch of a join and one unrelated folded tetrahedron cannot separate the two sides. Two surviving old folds in different bodies cannot separate the output either. To see this last fact, cut first at an intervening true join and restore its slit pairing on each side. Each capped dual is connected of even degree. A folded vertex has at most two nonloop incidences, so deleting one leaves its capped side connected or empty. Reopening the slit costs no connectivity because of the two unaffected inner-pillow edges. Both capped sides contain those pillow tetrahedra.

If the two deleted old folds lie in a leaf, the centre and all other leaf branches remain connected, including the two true arches leading to that leaf and its inner pillow pair. Every detached component then lies strictly inside its true leaf side. If both deleted folds lie in the centre, the surviving original centre chambers remain connected. Every path between them in the surviving centre lifts through the connected branch network substituted for each occupied face. Each branch touches a surviving bank, by the face restriction. The marked centre chamber survives by construction. This rules out such a detached set in the centre. Finally the two arches are precisely the two outside neighbours of a true child-side component. Removing all recovered arches and applying the local pillow inverse recovers the parent flag, every child flag, its face slot and all 216 choices.

Write \(A(z)=\sum_n a_nz^n\) for the series of fully flagged one-vertex spheres. Sum over flagged eligible centres \(P\), of size \(|P|\). There is a coefficientwise inequality
\[
 A(z)\ \ge\ \sum_P z^{|P|}\big(1+216z^{10}A(z)\big)^{s(P)}.
\]
The full series \(A\) in each of the slots is essential here. The sizes and internal separating pairs of the leaf stocks can vary independently at every occupied face. The same inverse applies again inside children known to have been assembled in this way, at arbitrarily many prescribed levels. Identical leaves at different slots are distinguished by the original centre flag.

## All twice-as-many face slots, with a two-way inverse per leaf

Now allow every one of the \(2n\) faces of the eligible centre, retaining the same 216 forward choices per join. Consider a maximal detached set as above. The one extra case occurs when both deleted old folds are in the centre and the occupied face joining them has lost both banks. Exactly one branch can be separated this way. In fact two faces between the same two folded chambers exhaust their nonloop incidences and make them the entire connected centre, whereas the mark must survive. The component is the complete branch substituted for that single face. It consists of its true child side, the two true arches and four centre-side pillow tetrahedra. All other branches stay attached to the surviving centre. Thus the maximal sets are still in bijection with the occupied faces.

Each maximal set gives at most two candidates for its true pair. Its two external neighbours give the first. For the second candidate start inside the set at those two boundary edges. In the enlarged case they enter the two first-pillow chambers. Each has two direct edges to its mate and one remaining edge into the second pillow. Each second-pillow chamber in turn has two direct edges to its mate. Its remaining edge goes to a folded tetrahedron, and those two folds are the true arch pair. This fixed walk gives at most one additional candidate, including on a valid child side on which the same pattern happens to occur. A mark on either old folded bank prevents the larger set from qualifying and leaves the true set. The enlarged sets belonging to different faces are disjoint. After the choices of true pairs, the flagged inverse is unique. Therefore at size \(N\) each output with \(k\) maximal sets has at most \(2^k\) histories; the output itself determines \(k\).

If \(C(z)=\sum_P z^{|P|}\) counts flagged eligible centres, distributing weight \(2^{-k}\) over histories gives
\[
                   A(z)\ \ge\ C\!\left(z(1+108 z^{10}A(z))^2\right)
\]
coefficientwise. In particular, at any finite positive one-vertex radius \(R_1\),
\[
  \operatorname{rad} C\ \ge\ R_1(1+108 R_1^{10} A(R_1))^2 .
\]
Indeed the substitution converges for \(0<z<R_1\). The one-tetrahedron centre alone bounds \(A(z)\) by the resulting quadratic inequality on approach to a positive \(R_1\), and monotone convergence gives the stated endpoint. A fixed eligible stock can support an arbitrarily deep family with large unequal terminal pieces. The missing growth estimate concerns the supply of large eligible centres, or a weld allowing centres with old separators to use comparably many faces and preserve their old registrations.

[Native mixed-size decoder check](verify_mixed_size_arch_stars.py)
