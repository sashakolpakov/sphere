# Planar pieces over the three-phase full contour

Use right path products in the [three-phase two-word mother](three-phases-give-a-full-contour-in-the-two-word-mother.md). Keep \(UBR=1\) as permutations, \(V\) consisting of triples, and allow arbitrary \(B\). The contour \(t\) is full exactly when \(R\) is full. A pass means normal generation in the point stabilizer.

Every transitive passing action in this stock decomposes into connected four-colour sphere actions and planar permutation maps attached in a tree. This holds whether or not the contour is full. If the stock has \(9m\) sheets in the original mother and its count up to simultaneous conjugacy is \(H_{9m}\), then, with or without the full-contour restriction,
\[
                           H_{9m}\ \le\ C^m S_{2m}
\]
for an absolute \(C\). No other degrees occur for passing actions in the stock. Here \(S_{2m}\) counts unmarked sphere tables. The comparison at \(2m\) tetrahedra comes from joining all the four-colour components at the same total size. This bound controls the additional \(B\) choices. A general exponential estimate for \(S_N\) would still require controlling the connected cores.

## A ternary character and nine returns

In the outer three-phase stabilizer every conjugate of \(UBR\) appears among the based first returns because its permutation is the identity. Eliminate \(U\) in the free coarse group. The remaining peripheries, up to conjugacy, are
\[
                      V,\quad B^{-1}V,\quad VR^{-1}B^{-1}R,\quad B^2R .
\]
Map each of \(V,B,R\) to one in \(\mathbb Z/3\). The last three loops have exponent zero modulo three and every \(V\)-cycle has length three. Thus the character vanishes on the based returns. On a pass it vanishes on the fibre stabilizer. Integration from a basepoint gives three intrinsic classes of equal size, determined up to adding a constant. Each of \(V,B,R\) advances one class. There are \(3m\) fibre sites and \(9m\) original sheets. Every conjugate of \(V^3\) is imposed upstairs. Use \(V\) to identify the inner classes, making its three transports identity.

Write \(b_i,r_i\) for the transports of \(B,R\) out of class \(i\) on the common \(m\) names, with subscripts modulo three. After imposing \(V^3\) the inner phase stabilizer is free on six transports. The remaining fine first returns are those of
\[
                   b_i,\qquad b_i r_{i+1}r_i^{-1},\qquad
                   s_i=b_i b_{i+1} r_{i+2} \qquad (i\bmod 3).
\]
Indeed the first lifts read the inverse \(b\)'s. The middle periphery starting in class \(i\) reads \(r_i^{-1} b_{i-1}^{-1}r_{i-1}\). Invert and cyclically shift. Replacing the three \(r\)'s by \(s\)'s is a free-basis change, giving
\[
 b_i r_{i+1}r_i^{-1}
      =b_{i-1}^{-1}s_{i-1}s_{i-2}^{-1}b_{i-2}b_{i-1}.
\]
Hence the exact test is based first returns of the nine **fixed** words
\[
                      s_i,\quad b_i,\quad l_i b_i ,
                      \qquad l_i=s_{i+1}s_i^{-1}.
\]
These operations preserve the full nonabelian group for every action admitting the grading. Conversely arbitrary transports on the \(m\) names build the inner and outer actions. They give a transitive full action if the combined transport action is connected. The full-contour condition is exactly
\[
 c(r_0r_1r_2)=1,\qquad
 r_i=b_{i-1}^{-1}b_{i-2}^{-1}s_{i-2}.
\]
For \(B=V\), all \(b_i=1\) and this is the full product of the core permutations up to a cyclic shift. Every connected passing four-colour core lifts with \(b_i=1\); imposing a full contour retains exactly those cores with the full product. Up to three core readings suffice per image. Indeed the old \(xy\)-triples single out outer phase one, the two other outer phases are its \(y\)-translates, and the recovered grading on the fibre is unique up to cyclic shift. After choosing the inner starting class, \(V\) identifies all three copies and recovers the named core generators up to simultaneous conjugacy.

## The exact tree criterion

Take one core vertex for each orbit of \(\langle s_0,s_1,s_2\rangle\). Take one peripheral vertex per orbit of \(\langle l_i,b_i\rangle\), separately for each \(i\). For every cycle of \(l_i\) add an edge between its core and peripheral vertex. The incidence graph is connected exactly when the full transport action is transitive. For such actions a pass is equivalent to the following three conditions.

* On each core, the six first-return families of \(s_i,l_i\) fill its point stabilizer. These are the six two-colour comparisons among \(1,s_0,s_1,s_2\), giving an ordinary connected four-colour sphere action.
* Each peripheral permutation map \((l_i,b_i)\) is planar. On an orbit of size \(h\) this means \(c(l_i)+c(b_i)+c(l_i b_i)=h+2\), counting cycles on that orbit.
* The incidence graph is a tree, counting parallel edges separately.

Present the free six-generator group by a central vertex group \(F(s_0,s_1,s_2)\) and three leaf groups \(F(l_i,b_i)\). Amalgamate each \(\langle l_i\rangle\) by its displayed word at the centre and its literal generator at its leaf. Eliminating the three new \(l_i\) symbols gives back the free group. In the finite action the vertex pieces are the component orbits above. Their overlap circles are the \(l_i\) cycles. One can equally lift the mapping cylinder of each identifying word. A change of access path to a circle conjugates its boundary word.

Fill the original nine return families within their own pieces and provisionally fill every overlap circle in both incident pieces. Joining the resulting pieces gives a free product of the filled component groups and a free group of rank the incidence cycle rank. This is a quotient of the original filled group. The peripheral group after these fills is that of the orientable map with rotations \(l_i,b_i\), whose three families of caps follow \(l_i,b_i,l_i b_i\). Triviality therefore forces all three conditions.

For the converse return to the group **before** filling the overlap circles. A planar peripheral piece after capping \(b_i,l_i b_i\) has one boundary per \(l_i\) cycle and genus zero. Killing every boundary word except possibly one kills its whole group. The same redundancy holds at a passing core. Every single overlap return disk belongs to a planar three-colour residue of the four-colour sphere. In a connected plane rotation graph the boundary of a distinguished face follows from the boundaries of the others. Consequently imposing the other overlap words, together with the \(s_i\) returns already present, kills the entire core group even with that one disk omitted. Root the tree at a core and strip it from the leaves. Each stripped piece has had all child boundaries killed. It kills its entire group and its one remaining boundary to the parent. The root is then fully filled. This argument keeps the words based by the tree paths.

If the extracted core is connected, a peripheral component cannot contain two \(l_i\) cycles, since that gives parallel incidence edges. Thus \(b_i\) preserves every \(l_i\)-cycle. There it is precisely a noncrossing prefix of \(l_i^{-1}\), by the planar equality for a single cycle. Conversely all such choices pass when the core does. There are at most \(4^{3m}\) ways to insert them on named core sites before the full-contour test.

## Naming disconnected pieces without a factorial registration

Choosing an inner starting class has at most three possibilities. The \(V\)-identifications leave only a common site relabelling. A system of six unmarked transports fixes the lifted action up to isomorphism by the two reconstruction steps.

Root the incidence tree at a core. Give each core a based chamber and name its sites deterministically by the three ordered permutations from that chamber. Its incident slots are the named individual \(l_i\)-cycles. Order its children by those slots and mark the parent slot at each nonroot core. All basepoint and parent marks cost \(\exp(O(m))\), since a core of size \(h\) has at most \(3h\) slots and core sizes sum to \(m\). A peripheral component of size \(h\) is a plane permutation map with \(h\) edges. Mark a dart on the parent slot to root it. The number of rooted shapes is at most \(C^h\). For instance encode a plane spanning tree and place the remaining half-edges in its contour sectors, then encode their noncrossing pairing in the complementary disk. This gives a linear bit budget including the two vertex types and orientation. The rooted map gives a deterministic order to its remaining slots. Peripheral sizes sum to \(3m\), and the rooted plane tree has at most \(3m\) edges.

List the core types in tree traversal order. With these types and the preceding data, attaching a core cycle to its specified peripheral slot requires at most its length choices of cyclic phase. Even allowing two senses per slot this costs \(\exp(O(m))\), since the sum of cycle lengths over all slots is \(3m\). Placing the peripheral \(b_i\) edges onto these named core sites recovers all transports. In particular the ordering of differently named cores at one peripheral component is already specified by the traversal.

Finally an **ordered list** of core sphere types of total size \(m\) can itself be encoded at that size in one connected core. In each four-colour table cut a single face pair of the reference colour. The cut graph stays connected since a reference edge belongs to a two-colour circuit. The three old open return paths through the cut agree after imposing the returns that avoid it. For every two of these paths, their incident disks lie in one planar three-colour residue. Deleting their common reference edge merges those two distinct faces and the other faces imply the merged boundary. Restoring the reference edge thus merely eliminates one generator against their common path. Each cut core already has trivial loop group. Join the cut sites round one ring in the specified order by reference-colour arrows, always black to white. After contraction of the cut cores the ring has one generator, and each extended return traverses it once since the colour names agree throughout. The connected result still passes.

To read the list, mark the switched reference-colour pairs in the connected table and specify the first component and direction. Deleting those pairs restores the connected cut cores, each having just one missing reference arrow with known endpoints. The old pairs and the order are recovered. This costs at most \(2^m\cdot 2m\) readings per connected four-colour table, including singleton lists. There are at most \(48 S_{2m}\) such connected tables up to site relabelling, since the ranks propagate from one tetrahedron and there are two shores. The imprimitive estimate follows.

The [Schreier verifier](verify_three_phase_planar_interpolations.py) checks the basis change in free words and the ternary transports. Its connected and disconnected passing examples include a full contour over five separate singleton cores. It detects nonzero homology when the incidence graph has a cycle or a peripheral map has positive genus.
