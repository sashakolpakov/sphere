# Four positive comparisons on paired doublets

On \(2m\) slots let \(K\) be the numerical full cycle and \(A\) interchange slots \(2i,2i+1\) for each \(0\le i<m\). Choose any permutation \(B\) noncrossing and forward in \(K\), equivalently \(|B|+|KB^{-1}|=2m-1\) in transposition distance. The visible comparison tour is
\[
                               1,\ A,\ K,\ B.
\]
Its differences generate a transitive group since their products give \(K\). Since \(A\) also lies on a transposition geodesic from one to \(K\), the tour length in that metric is \(4m-2\). The [positive clock](minimal-transposition-tours-on-a-shared-positive-packet-clock.md) therefore realizes these four comparisons simultaneously with \(O(m)\) tetrahedra.

Take \(m\) even and let \(\pi\) be any perfect matching on the \(m\) doublets. Choose a bit \(f_i=f_{\pi i}\) for each pair. Its hidden slot involution is
\[
                  h(2i+v)=2\pi i+(v\mathbin{\mathrm{xor}} f_i).
\]
The comparisons \(W(h),W(Ah)\) identify both heights on doublet \(i\) with a single letter \(x_i\), with \(x_{\pi i}=x_i^{-1}\). Indeed both return permutations are involutions pairing slots across two distinct doublets. Their two alternate sets of inverse equations identify the two heights in each doublet and give exactly one free generator per pair. The remaining rows are the cycles of \(Kh,Bh\), reading \(x_i\) at either slot of \(i\).

A trivial group gives an unmarked sphere. Even when \(B\) varies with \(\pi\), the marked reconstruction uses a fixed number of bits per material occurrence. Keep the bank, phase and named direction roles of the positive clock. Its squared hidden transport identifies phases on each sheet. The identity comparison aligns the two banks, so the four comparisons and hidden permutation are recovered up to simultaneous renaming. A root of the full \(K\) fixes the numerical names. Thus a superexponential inventory of successful matchings in this model would transfer to unmarked spheres. The current results give an exact reduced test and a finite certificate.

## The two tracks and their binary intersection forms

Call a matched pair *visible* when \(f_i=1\), and *straight* otherwise. On a straight even slot the \(Kh\)-return first goes to the odd slot of the mate, then to the next numerical even slot. The two letters cancel. On a visible even slot it advances to the even successor of its mate. Visible odd slots form inverse doublets among themselves. Thus the nontrivial \(Kh\)-words are precisely the face words of the visible chord matching on its restricted numerical circle.

Zero binary first Betti number forces these visible chords to be noncrossing. We include the intersection argument because its consequence for the other comparisons is stronger. Start with a disk in numerical order and attach one orientable band per matched pair of individual slots under \(h\). Call these bands the *tracks*. Capping the faces gives a closed orientable surface \(S\). On the binary track space the intersection form \(J\) records alternation of numerical endpoints. This follows by closing the core of each band by its straight chord in the disk. The tracks generate \(H_1(S;\mathbf F_2)\), and the kernel of this presentation is both the span of the \(Kh\)-face vectors and the radical of \(J\), by nondegeneracy on the closed surface.

Let \(E\) add the two track coordinates at each matched pair of names. The base interlacement matrix \(I\) uses those name pairs on the \(m\)-circle. Distinct pairs give either every crossing of their tracks or none. Inside one pair the two tracks cross precisely at a straight pair. Hence
\[
             J=E^{\mathsf T} I E+D,
\]
where \(D\) swaps the two coordinates at each straight pair and vanishes at visible pairs. Write \(U\) for the span of the \(Bh\)-face vectors on the tracks. Split the original vertex disk into smaller, mutually disjoint vertex disks with vertex rotations the cycles of \(B\). Noncrossing of \(B\) permits this with every track end left in its original position. The ribbon of \((B,h)\) then embeds in \(S\). Its oriented boundary curves represent all these face vectors, so \(U\) is \(J\)-isotropic.

Vanishing binary first Betti number means \(E(\ker J)+E(U)\) is the whole space of matched-pair coordinates. Every \(z\in\ker J\) has two equal entries at each straight pair, by subtracting the two corresponding equations. Thus \(E_s z=0\), where the subscript selects the straight coordinates, and \(E_v z\) belongs to the radical of the visible interlacement matrix \(I_{vv}\). For \(u,u'\in U\) with \(E_su=E_su'=0\), the straight swap terms in \(u^{\mathsf T}Du'\) vanish in characteristic two. Hence \(E_v u,E_v u'\) pair trivially for \(I_{vv}\). Every visible-only vector is the sum of such a projected \(u\) and a projected radical vector. It follows that \(I_{vv}=0\).

Write \(r\) for the number of straight pairs. With \(I_{vv}=0\), projection to the visible track entries gives an isomorphism from \(\ker J\) onto the whole visible track space. Indeed the two straight entries at each straight pair \(j\) must equal \((I_{sv}E_v z)_j\), and setting them to this value solves all equations. Thus \(S\) has genus \(r\). The map \(E_s\) descends to its homology and sends the boundary classes of the ribbon of \((B,h)\) onto \(\mathbf F_2^r\). Their span is therefore a Lagrangian in \(H_1(S;\mathbf F_2)\). A positive-genus component of that ribbon would contain two mutually intersecting classes orthogonal to all its boundary classes. In a symplectic space the orthogonal of a Lagrangian is itself, so this is impossible. **The entire map \((B,h)\) must be componentwise planar**, even when both track types occur.

For noncrossing visible chords the \(Kh\)-words kill all visible generators over the free group. A matched pair consecutive on the restricted circle supplies a one-letter face. Kill it and delete its endpoints. The remaining words give exactly the reduced circle. Induction kills them all.

## A plane graph on the surviving slots

Extend the visible track pairing by the identity on the straight slots, giving \(h_v\). On the straight slots retain
\[
   R=\operatorname{firstreturn}_{\rm straight}(Bh_v),\qquad
   a=A|_{\rm straight},\qquad h_s=h|_{\rm straight}.
\]
After the visible generators vanish, the cycles of \(Rh_s\) give the exact remaining \(Bh\)-words, dropping empty words. Indeed \(Bh=(Bh_v)h_s\) when \(h_s\) is extended by the identity. The successive straight slots around a full cycle are exactly its first returns.

Let \(H\) have vertex rotation \(R\) and edge reversal \(a\). There is one edge per straight numerical name, joining its two consecutive original slots. **This is a componentwise plane map for every noncrossing visible stock**, independently of the unknown pairing of straight names. Inside the original numerical circle draw a disjoint disk for each \(B\)-cycle, with its marked ports in order. Outside draw the visible paired bands. Noncrossing of visible name chords allows this because the two visible tracks connect their endpoint pairs in opposite order. The free edge at each straight name can be drawn just outside the short boundary segment between its adjacent slots. It misses all the other bands and free edges. The boundary walks of the surface of vertex disks and visible bands induce rotation \(R\) on its free ports. Each complementary component lies in the sphere. Cap its boundary circles with disks, retaining the free edges and their attachment slots on those disks, to obtain the required plane maps. Choose the orientation consistently with \(R\). Boundary components with no straight ports can be dropped.

The second map \(M=(R,h_s)\) is planar whenever the full binary test passes. Perform the same cutting and capping in the sphere components of the full planar map \((B,h)\), keeping the straight *track* bands this time.

No matched pair of straight names can run between distinct components of \(H\) in a successful input. Give a component \(C\) a free potential \(z_C\) and evaluate \(x_i=z_{C(i)}^{-1}z_{C(\pi i)}\). Every word of \(Rh_s\) telescopes since \(R\) preserves each component of \(H\), and the mate inverse law holds literally. A pair between two components gives a nonzero integer character. The test can therefore be performed independently in each connected component of \(H\), with the groups combined by free product.

## Normal generation on a graph quotient

Suppose that the straight pairs respect components of \(H\), and that \(M\) is planar. Work in one connected component of \(H\). The graph \(Q\) has one vertex for each component of \(M\) and one edge for each pair \(i,j=\pi i\) of edges of \(H\). Orient those two edges with corresponding initial darts under \(h_s\). If their endpoints are \((u_i,v_i),(u_j,v_j)\), the track edges run from \(u_i\) to \(u_j\) and from \(v_i\) to \(v_j\). Thus both initial vertices project to the same \(Q\)-vertex and so do both terminal vertices. This defines a cellular edge map \(q:H\to Q\). The exact residual group is
\[
                       \pi_1(Q) / \langle\!\langle q_*\pi_1(H)\rangle\!\rangle .
\]

To verify this over nonabelian groups, give one potential \(p_v\) to each vertex of \(M\), setting it to one at one root per component. Planarity makes the \(Rh_s\)-face equations equivalent to the existence of these potentials with \(x_i=p_{u_i}^{-1}p_{u_j}=p_{v_i}^{-1}p_{v_j}\). Path integration from roots constructs them uniquely, because every closed path is normally generated by the facial walks. Eliminating \(x_i\) leaves exactly \(p_{u_i}p_{v_i}^{-1}=p_{u_j}p_{v_j}^{-1}\). Denote this difference by \(t_{q(i)}\). These are the relations for a cone on \(H\) attached to \(Q\) by \(q\). Its spoke to the occurrence \(v\) has label \(p_v^{-1}\), and collapsing one spoke per vertex of \(Q\) gives the stated root gauges. Taking fundamental groups yields the formula.

Together these give an exact test. A successful table has noncrossing visible chords, planar \(M\), and pairings confined to components of \(H\). Conversely those three conditions, together with normal generation of \(\pi_1(Q)\) in every component, give a trivial table group and a sphere. The graph \(H\) retains the two named darts of each straight numerical site. The permitted identification of those darts at its mate comes from the specified straight orientation before deleting the visible names.

The [verifier](verify_four_comparisons_for_paired_doublets.py) exhausts all matchings, orientations and noncrossing \(B\) on two and four doublets. It checks literal first-return words, planarity of both maps in every binary pass, component preservation, and the binary potential relations. Among 28 two-doublet inputs 20 pass, and among 17,160 four-doublet inputs 6,492 pass. Every binary pass in those two sizes also simplifies to the empty group by explicit generator elimination. The verifier includes an additional mixed 12-doublet certificate. These finite checks do not estimate the asymptotic count.
