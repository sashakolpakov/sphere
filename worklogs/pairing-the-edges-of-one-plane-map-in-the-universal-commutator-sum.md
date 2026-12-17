# Pairing the edges of one plane map suffices for the unrestricted sphere count

Fix a connected oriented plane map with \(4m\) darts, rotation \(A\) and edge reversal \(c\). Loops and multiple edges are allowed. Put \(B=Ac\). Choose a perfect matching of its \(2m\) edges and one of the two identifications of the darts in each matched pair. This defines an involution \(h\) commuting with \(c\) and exchanging distinct edges. The pair \(c,h\) acts regularly on each four-dart orbit. Use \(X=AhA^{-1}h\) as fourth matching in the anchor \(I,A,B\). There are exactly \((2m)!/m!\) choices for \(h\) before the group test. Let \(H(A,c)\) count the successful choices. Then
\[
 \sup_{m,A,c}\frac{\log(1+H(A,c))}{m}=\infty
 \quad\Longleftrightarrow\quad
 \limsup_N\frac{\log S_N}{N}=\infty .
\]
Here \(S_N\) counts unmarked sphere triangulations on \(N\) tetrahedra. Equivalently a uniform exponential upper bound on these edge pairings gives the unrestricted exponential upper bound.

## Turning any contracted sphere into such a matching

Start with a contracted coloured sphere on \(j\) black and \(j\) white chambers, with rows \(I,U,V,W\). In particular the three-colour graphs obtained by omitting either 0 or 3 are connected spheres. First arrange that \(U^{-1}V\) consists entirely of two-cycles. On a two-colour circuit of length \(s\ge3\) in black sites, add a proper dipole with internal colours 0 and 3. Take colour-1 and colour-2 edges three steps apart in the alternating circuit. The two uncut edges between them close through two fresh edges, splitting the circuit into lengths \(2,s-1\). Repeat \(s-2\) times. On a singleton circuit insert a three-dipole on its colour-1 edge, increasing the circuit length to two. The [circuit split and proper dipole rules](../positive-dipole-descendants.md) preserve spherehood. Each omitted-0 or omitted-3 graph stays connected since the other internal colour joins the fresh pair, making every cut arrow traversable between its old endpoints. Leave two-cycles alone. The final black degree \(q\le2j\) is even. Colours 0 and 3 were internal to every new pair. A bitmap of the inserted black sites undoes the preparation: pair them with their white sites by colour 0, shortcut each colour through those pairs, and discard new-only circuits. This agrees with cancelling the moves in reverse order.

Write \(I,U,V,W\) for the prepared rows. Use two copies, exchanging colours 0 and 3 in the second. Let \(L\) transpose corresponding chosen white sites, one in each copy, and let \(h\) interchange the black copies. Before normalizing the new colour zero the four matchings are
\[
 G_0=L(I\oplus W),\qquad G_1=U\oplus U,\qquad
 G_2=V\oplus V,\qquad G_3=L(W\oplus I).
\]
These rows give a sphere. Use a central four-chamber sphere on two black sites with matchings \(((01),I,I,(01))\). Its connected three-colour anchor is planar and its fourth matching equals the first. At its two black chambers make vertex connected sums with the chosen white chambers of the two input copies. Identifying the surviving central white chambers with the removed white sites gives the displayed matchings by the [coloured connected-sum rule](near-unit-size-transfer-to-the-fixed-prime-monodromy-group.md). [Ferri and Gagliardi, §2](https://msp.org/pjm/1982/100-1/pjm-v100-n1-p06-s.pdf#page=4) In the new three-colour anchor the operation cross-splices one edge of each connected old triple. Each cut edge belongs to a two-colour circuit, so cutting it leaves its triple connected. The resulting connected anchor is a sphere link. The new degree is \(2q\).

Normalize by left multiplication by \(G_0^{-1}\). Now \(A=G_0^{-1}G_1\), \(B=G_0^{-1}G_2\), and \(c=(U^{-1}V)\oplus(U^{-1}V)\). The swap of copies on both original shores preserves colours 1 and 2 and exchanges 0 and 3. If the resulting white action after normalization is \(g\), then \(g=Xh,\ gA=Ah,\ gB=Bh\). Thus \(X=AhA^{-1}h\), and \(h\) pairs distinct \(c\)-edges. Directly \(X=W\oplus W^{-1}\). The map \((A,c)\) is connected and planar by the anchor calculation.

To undo the doubling, mark the four crossed edges of colours 0 and 3. Delete them and reconnect separately by colour on each side. There are exactly two sides: a connected graph with four perfect matchings stays connected on removal of one white chamber, since in each remaining component the number of missing black sockets is four times its excess of black over white vertices. Every component meets the deleted chamber and there are only four sockets. The chosen white site in either half remains attached by colours 1 and 2. Choosing one half and the bitmap for the preparation recovers the source up to coloured isomorphism (apply the known colour swap if needed). There are at most exponentially many readings in \(q\).

Connected rooted plane maps with \(2m\) edges have exponential inventory. At a fixed named anchor two \(h\)'s giving the same \(X\) differ by an element of the simultaneous centralizer of \(A,c\). Transitivity bounds the order of this centralizer by \(4m\). A successful \(X\) gives a sphere with \(8m\) tetrahedra. Choosing the propagated colouring, shore and an anchor root costs at most \(48(4m)\) readings per unmarked sphere. These bounds and the [contracted-sphere count comparison](../positive-dipole-descendants.md) prove both directions. One may [promote the retained pair](symmetric-generating-retained-pairs-with-sublinear-overhead.md) afterwards, taking distinct partners to distinct weight-one terms of the original symmetric conjugate sum. The edge-pair formula refers to the map before this optional promotion.

## The algebraic test on edge names

There is one generator \(z_e\) per map edge, with \(z_{e_*}=1\) at an arbitrary root edge. Denote by \(e(i)\) the edge of dart \(i\) and put
\[
    y_i=z_{e(i)}^{-1}z_{e(A^{-1}i)}, \qquad K=hAhA^{-1}.
\]
For every cycle of \(K\) read the cyclic product of its \(y_i\)'s. The chosen matching gives a sphere exactly when these words normally generate the free group on the \(2m-1\) nonroot edges.

Indeed rename the native positive presentation by \(h\): its three rows become \(K,A^{-1},B^{-1}\). For the last two rows use the cellulation with one vertex per \(c\)-edge, one oriented edge \(i:e(i)\to e(A^{-1}i)\) per dart, and the two families of face cycles read with opposite boundary orientations. The terminal vertex is also \(e(B^{-1}i)\). Each vertex link is a circle since alternating the two corner identifications advances by \(A^{-1}B=c\) or its inverse. The cellulation is connected and has Euler characteristic two, so these two sets of face relations give precisely arbitrary rooted vertex potentials \(z_e\): integrate along any path from the root, with path independence from simple connectivity. This argument works in arbitrary groups. The remaining row therefore gives the displayed test by the [native group criterion](one-colour-sphere-switch-action.md).

One necessary condition can be read before forming any words. Put \(u=AhA^{-1}\), and in the union of the two perfect matchings \(h,u\) let \(a_l\) count its alternating circuits of length \(2l\), including shared pairs as circuits of length two. Each contributes two \(K\)-cycles. Abelianization requires at least \(2m-1\) rows to kill the edge generators, hence \(2\sum_l a_l\ge2m\) by parity. Since \(\sum_l l a_l=2m\), this gives
\[
                     \sum_{l\ge3}(l-2)a_l\le a_1.
\]
With no shared pair every circuit must then be a square. In the doubled transfers shared pairs are allowed, and one still needs the full normal-generation count.

[Permutation and native checks](verify_plane_edge_pairing_commutator_transfer.py)

## A fixed bounded-degree map and a further commutation law

It suffices to count pairings satisfying both
\[
             [h,AhA^{-1}]=1,\qquad
             |\operatorname{Orb}_{\langle A,h\rangle}(i)|\le12
             \quad\text{at every dart}.
\]
The map may have maximum degree 12. The forward transfer from an original \(N\)-tetrahedron sphere uses exactly \(24N\) darts, so \(m=6N\). Every remaining normal generator is read on one or two darts.

Use the [two connected plane maps in the flag encoding](connected-plane-map-edge-registrations.md). Let their rotations be \(s,b\) on separate copies, with edge reversals \(J,J'\). A registration \(\gamma\) intertwines the edge reversals and takes a specified first dart \(t\) to a specified second dart \(v\). Put \(d=\gamma^{-1}b\gamma\). The old four rows are \(I,J,s,d\). Change reference and order to obtain \(I,s^{-1},s^{-1}J,s^{-1}d\). Both required three-colour maps are connected and planar. In the doubling formula use white site \(s^{-1}t\) and rename the second half by \(\gamma\). For \(T=(t\ v)\) the resulting single map and pairing are
\[
 A_0=s^{-1}\oplus b^{-1},\quad A=A_0T,\quad c=J\oplus J',
 \qquad h|_{\rm first}=\gamma,\quad h|_{\rm second}=\gamma^{-1}.
\]
Indeed before renaming the second half the normalized rotation is \((I\oplus (s^{-1}d)^{-1})L(s^{-1}\oplus s^{-1})=(s^{-1}\oplus d^{-1})T\), with \(T\) exchanging the two copies of \(t\). The map is the vertex sum of the two old maps with rotations reversed. It is fixed before varying the registration, and the restriction of \(h\) recovers \(\gamma\).

Within this rooted slice of half-exchanging pairings the success predicate is identical in both directions. The forward implication is the sphere doubling. Conversely \(Th=hT\), so \(K=hAhA^{-1}\) stays unchanged from the disjoint halves. The rows \(A^{-1},(Ac)^{-1}\) are obtained from their disjoint versions by one transposition between halves in each case. Each splices one cycle word from each half. Setting all second-half letters to one restores precisely the first-half rows \(d^{-1}s,s,Js\). These are the positive comparisons of moving row \(s\) with \(d,I,J\) in the old table. The latter three-colour anchor is a connected plane map. The epimorphism onto its group proves the converse by the native criterion.

For the universal flag inputs the two old rotations have maximum degree six, \(s^{-1}d\) is an involution, and all joint orbits of \(s,d\) have six darts, as proved in the two-map construction. The doubling formula makes \(X\) an involution; as a product of the involutions \(AhA^{-1},h\), this is exactly the additional commutation law. Each joint six-dart orbit and its matched copy are invariant together under \(A_0,h\). The transposition \(T\) is internal to one such pair. This proves the 12-dart orbit bound; the maximum vertex degree is also at most 12 by the vertex sum. The old rooted shapes cost only exponentially many possibilities and the distinguished dart images at most polynomially many. Old flag recoverability and the fixed-map injection prove the unrestricted equivalence under the two extra restrictions. The backwards estimate via \(S_{8m}\) still applies.

## A half-size presentation testing for the infinite dihedral group

The predicate can also be replaced by virtual cyclicity. Let \(p\) be the involution on map edges induced by \(h\). Choose one representative \(e\) of each pair \(e,p(e)\). Give it a free generator \(z_e\), introduce one involution \(t\), and substitute \(z_{p(e)}=t z_e^{-1}t\) at its mate. Choose **one** of the two \(K\)-cycles from each alternating circuit of \(h,AhA^{-1}\). Impose just its word in the \(y_i\)'s after substitution. Keep the root generator this time. The resulting group \(D_h\) always admits the epimorphism
\[
 D_h\longrightarrow D_\infty=\langle r,t\mid t^2=1,\ trt=r^{-1}\rangle,
 \qquad z_e\longmapsto r,\quad t\longmapsto t .
\]
The pairing succeeds exactly when this map is an isomorphism, equivalently when \(D_h\) is virtually cyclic.

Indeed keep all \(2m\) edge generators and every \(K\)-word, without killing the root, and call the group \(U\). Replacing each generator by \(z_{e_*}\) times a based potential cancels the common left factor in each \(y_i\). Thus \(U=\mathbb Z * Q\) for the actual filled group \(Q\). The substitution \(z_e\mapsto z_{p(e)}^{-1}\) induces an involution on \(U\). On one \(K\)-cycle let \(i_{j+1}=K i_j\), \(a_j=e(i_j), b_j=e(A^{-1}i_j)\). Its word is \(\prod_j z_{a_j}^{-1}z_{b_j}\). Its opposite visits \(h i_j\) in reverse order, with names \(p(a_j),p(b_{j-1})\) since \(h i_j=AhA^{-1}i_{j-1}\). The opposite word is the inverse of the substituted word up to cyclic rotation. The two cycles are distinct even for a shared pair, where both are singletons. In the semidirect product of \(U\) by this involution one can therefore eliminate the mate generator in each pair and discard the mate relation. This gives exactly \(D_h\).

If \(Q=1\), all original potentials equal the same infinite generator and \(t\) inverts it, giving the indicated isomorphism. If \(Q\ne1\), choose \(1\ne q\in Q\). A generator of the infinite cyclic factor of \(U\) and its conjugate by \(q\) freely generate a nonabelian free subgroup by free-product normal form. Hence \(D_h\) cannot be virtually cyclic. In the bounded universal sector each chosen word uses at most four potential letters before the mate substitutions, and the presentation uses only \(m\) such generators. An asymptotic count of the successful pairings is still required.

### The fixed target is just the group of order two

For each matched pair choose one edge generator \(x_e\) and write \(x_{p(e)}=x_e^{-1}\). On one \(K\)-cycle per alternating circuit impose the word
\[
                   \prod_{i\ \mathrm{in\ cycle\ order}}
                    x_{e(i)}^{-1}x_{e(A^{-1}i)}=1 .
\]
Call this \(m\)-generator group \(P_h\). Sending every generator to the nonidentity element of \(C_2\) defines an epimorphism. **The represented triangulation is a sphere if and only if \(P_h\cong C_2\).** In the restricted universal sector each relator has length two or four before free reduction, and each generator occurs exactly four times in total.

Put \(x_e=z_e t\) in \(D_h\). The mate substitution becomes \(x_{p(e)}=x_e^{-1}\). Each two-letter factor in an old relation becomes \(t(x_{e(i)}^{-1}x_{e(A^{-1}i)})t\), so the adjacent involutions cancel. Thus \(D_h=C_2*P_h\), infinite dihedral when \(P_h=C_2\). If \(P_h\) has at least three elements, the corresponding three distinct conjugates of the free involution generate \(C_2*C_2*C_2\) by reduced normal forms. This contains a nonabelian free group. The virtual-cyclicity criterion proves the assertion.

The selected cycles take one site from each \(h\)-pair and one from each \(AhA^{-1}\)-pair, since each matching interchanges the two alternating classes on its circuit. Thus their sites and their \(A^{-1}\)-preimages both take exactly one site per \(h\)-pair. Each pair of map edges comprises two \(h\)-pairs, so its generator occurs twice in the first position of a factor and twice in the second. Different choices of representative edge invert a generator. Choosing the other cycle on a circuit replaces its word by a cyclic conjugate of its inverse.

One can use a fixed mother group. List all transitive local pairs \((a,u)\) of degree at most 12 satisfying \(u^2=[u,aua^{-1}]=1\), and let \(D=\langle a,u\rangle\) be their finite diagonal permutation group. Its named \(u\) has order two. Every restricted dart action above factors through the fixed virtually free group \(D*_{\langle u\rangle}V_4\), with \(a=A,u=h\) and the other Klein generator \(c\). The plane-map equation, regular four-site orbits and \(P_h=C_2\) test select the desired actions.

## Which remaining free generators can cost a factorial

Record the subset of darts \(J_h=\{j:hAj=Ahj\}\). Keep all the edge-reversal arrows of \(c\), and only the labelled rotation arrows \(j\to Aj\) with \(j\in J_h\). The involution \(h\) is an automorphism of this known partial permutation graph: the condition at \(j\) is equivalent to the condition at \(hj\). Suppose it fixes \(f\) connected components setwise and exchanges \(p\) pairs of components.

After imposing just the singleton-cycle relations in \(P_h\), the group is precisely
\[
              F_p * \underbrace{C_2*\cdots*C_2}_{f\ \mathrm{factors}} .
\]
Indeed the singleton at \(i=Aj\) says to equate the signed edge names at the two ends of that marked rotation arrow. The full list duplicates these equalities under the mate substitution; retaining one singleton per shared pair imposes the same equivalences. The remaining edge names are constant within each component. Names of mate components are inverse. An exchanged pair leaves one free generator, while a fixed component leaves one generator subject to its square. No other relations have been used.

At a fixed plane map, all pairings with at most \(p_0\) exchanged pairs of components number at most \(e^{O(m)}p_0!\), even before imposing the other rows. Encode the subset \(J_h\) by a bitmap and select the components to be exchanged. On \(2p\) selected components there are at most \((2p-1)!!\le2^p p!\) pairings. After this choice the image of one dart per component determines the map there, by propagation of directed arrows, their inverses and \(c\). The product of target component sizes is exponential in the total number of darts. This proves the bound. Thus any stock providing a superexponential lower bound must reach \(p\log m/m\) unbounded. Arbitrarily many order-two factors from fixed components are already covered by this exponential count when \(p=O(m/\log m)\). In the bounded universal sector the remaining relations are quadrilateral words on these factors.

## Complete small-map census

Each row counts one representative per oriented plane-map isomorphism class. The edge pairings on that representative have named darts. The last column maximizes over maps of that size.

| Edges on the map | Map types | Pairings per map | Successful pairings in total | Maximum on one map |
|---:|---:|---:|---:|---:|
| 2 | 4 | 2 | 6 | 2 |
| 4 | 57 | 12 | 123 | 6 |
| 6 | 2,071 | 120 | 8,032 | 22 |

To enumerate the shapes, either attach a pendant edge or insert both darts of a new edge in existing corners and retain planar rotations. Deleting a nonbridge edge or a pendant tree edge gives the inverse step. Canonical dart traversal from every possible root removes duplicates. The independently known rooted counts are 9, 378 and 24,057 at these sizes. The [rooted map formula](connected-plane-map-edge-registrations.md) also agrees at the intervening odd sizes. For every one of the 248,520 six-edge tests, the checker compared the half-size group with direct native sphere recognition. At these sizes every positive group simplified to a one-generator presentation with exponent gcd two, and each negative had abelianization different from the group of order two. In addition it checked opposite-cycle words and four occurrences per generator, compared all 328 small two-map transfers (198 successes) in both directions, and checked the bounded-orbit transfer on four original flag triangulations, including the Poincaré homology sphere.

The fixed-map injection transfers the [rooted path and dual-path stock](fixed-tree-dual-tree-square-spheres.md) into the edge pairings at every size: in particular the maximum of \(H(A,c)\) over maps with \(2m\) edges has \(m\)-th root of lower limit exceeding 3.37. In the opposite direction put \(r\) equal to the largest size of a forest edge-disjoint from a spanning tree of the plane map. The [acyclic rewiring distance](distance-to-an-acyclic-incidence-rewiring.md) of a successful commutator is determined by the planar marginal \((c,hA^{-1}h)\), which is isomorphic to the given map with reversed rotations. The distance formula and transposition neighbourhood bound therefore give \(H(A,c)\le e^{O(m)}r!(3r)!\), absorbing the centralizer of the fixed anchor. A superexponential stock needs both this second forest and the surviving free factors from the singleton rows to exceed order \(m/\log m\) along the relevant subsequence.

For the entire sum at a fixed map one has \(H(A,c)\le C^m(r+1)!\), where \(r\) is the smaller simple-graph cycle rank of the map and its dual after deleting loops and merging parallel edges. The same factorial estimate holds on a subset defined by the analogous rank using the unknown pairing as the edge reversal. [Simple-rank bounds](the-simple-graph-rank-in-the-plane-edge-pairing-sphere-sum.md)

## What the finite-target test remembers on doubled manifolds

On the rooted two-map transfer of a closed manifold with fundamental group \(\Pi\), the half-size group is \(P_h\cong C_2*\Pi\). More generally the extra hypothesis needed here is planarity of the component of \((I,s,d)\) at the distinguished dart. Take the representative edges and representative \(K\)-cycles on the first half. The first-half permutation is \(K=d^{-1}s\). The endpoint label at dart \(i\) is the positive generator for \(e(si)\) except at \(i_0=s^{-1}t\), where the transposition \(T\) makes it the inverse of the generator for \(e(t)\). Thus exactly one occurrence in one old relator is inverted.

Before this change the unbased edge presentation is \(\mathbb Z*\Pi\), with free factor generated by \(x_{e(t)}\). The exceptional old word follows from the others. In the original dart letters the polygons for \(W(s),W(d^{-1}s)\) make the marginal of \(I,s,d\). A face boundary on a sphere lies in the normal closure of the other face words: remove a small disk from its interior and use the complementary disk. Under the edge-potential substitution the \(W(s)\) words telescope, leaving the required redundancy in unbased edge letters. Since the old word is already implied, changing its indicated occurrence to its inverse imposes precisely \(x_{e(t)}^2=1\) by cancellation. This proves the free product formula.

The five-tetrahedron Poincaré homology sphere, for example, gives a map on 120 darts. Its half-size group has abelianization \(C_2\) and is infinite by the free product calculation.

For every pairing, the parity kernel is the native group and finiteness of \(P_h\) already certifies the sphere. A central odd word together with two binary linear tests also suffices. At a fixed map, edge-type multiplicities evaluate the first moment of any specified finite-group obstruction in exponential time. [Finite-target theorem](the-even-subgroup-and-two-fixed-vertices-of-an-edge-pairing.md) · [Odd-power certificate and two-block tests](odd-central-elements-and-two-block-tests-in-the-pairing-sum.md) · [Fixed-map moment](a-finite-group-moment-on-one-fixed-plane-map.md)
