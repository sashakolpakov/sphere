# The graph map as a branched cover of a fixed spatial theta graph

Let \(F=F(g,h)\), \(\tau=hg\), \(k=\tau h\tau^{-1}\). Use the same letters for the permutations in any transitive action of \(F\) on \(d\) sheets, and let \(H\) be a sheet stabilizer. For a cyclic word \(u\), its elevations in \(H\) are the based conjugates of the minimal positive powers around its cycles on these sheets, one per cycle. The group of the associated cover of the trefoil with its bridge tunnel, truncated at the graph vertices, is
\[
 P_\Theta=H/\langle\!\langle\operatorname{elev}_H(g),\
             \operatorname{elev}_H(h),\ \operatorname{elev}_H(g^{-1}k)\rangle\!\rangle_H.
\]
For every transitive action, \(P_\Theta=1\) is equivalent to the completed cover being a three-sphere. In particular it implies that each component of the dessin \(K\) with rotations \(g,k^{-1}\) is planar. Whenever all \(c\) components of \(K\) are planar the full [three-edge graph-map quotient](fixed-link-dihedral-alignments.md#a-graph-map-with-three-edge-paths), with its single cone point, is \(P_\Theta*F_{c-1}\).

## The three meridians and the link at one vertex

Take the closure of the three-crossing two-strand braid and join the midpoints of its two closure arcs by the short tunnel in the outside ball. The braid closure is one knot, so the resulting spatial graph \(\Theta\) has two trivalent vertices and three edges. The upper braid ball contains a trivial two-string tangle, with endpoint markings changed by the braid. The lower ball contains an unknotted tree with four feet on the splitting sphere. Its exterior is a collar of the sphere with four open disks removed: take the regular neighbourhood of a boundary-parallel tree joining the four feet, or isotope the tree to a radial four-arm star after contracting its middle edge inside its neighbourhood. Attaching this collar to the upper tangle exterior leaves the genus-two handlebody, with free meridian basis \(a,b\).

Use the action of one half twist \(\Phi(a)=aba^{-1},\ \Phi(b)=a\), and identify the two basepoints along the side of the braid cylinder. At the vertex on the \(b\)-closure arc, the two knot segments have peripheral elements \(b,\Phi^3(b)^{-1}\) up to the one common change of basepath and a common choice of orientation. The opposite exponents come from the two ends of the oriented arc. The access paths can be taken in the lower collar: on the four-punctured sphere the small disk about that closure arc encloses its top and bottom \(b\)-feet, so its boundary reads \(b\Phi^3(b)^{-1}\), up to cyclic order. The disk is dual to the tunnel. The other two edge meridians are \(a,b\) up to inversion and conjugacy. This is the standard two-bridge graph with three twists. [Mulazzani, Figure 6 and Propositions 3.2–3.4](https://revistas.ucm.es/index.php/REMA/es/article/download/REMA9696130165A/16764#page=15)

Set \(a=g^{-1}, b=h^{-1}, \delta=(ab)^{-1}=hg\). Since \(\Phi^3(b)=(ab)a(ab)^{-1}\), conjugation by \(\delta\) sends the indicated pair, in order, to \(k^{-1},g\). The vertex subgroup is conjugate to \(\langle g,k\rangle\). The tunnel meridian becomes \(k^{-1}g\), a cyclic shift of \(gk^{-1}\). Its inverse is \(g^{-1}k\), explicitly \(a b^{-1}a^{-1}b^{-1}ab\), a cyclic shift of \(aba b^{-1}a^{-1}b^{-1}\). This orientation matters for unrestricted cycle lengths.

## Completion and the group calculation

Take the ordinary cover of the graph exterior associated to \(H\). Over the interior of each edge, close its lifted annuli by branched tubes, using the local disk map of degree equal to the meridian cycle length. The resulting compact connected orientable three-manifold \(Y\) has boundary the links of the still-open lifts of the graph vertices. Attaching each tube kills exactly the corresponding minimal meridian elevation, as is seen by cutting the tube at its two ends and attaching a disk times an interval along its lateral annulus. Completing at a vertex cones each link. At the indicated vertex the link is the surface cover of the three-punctured sphere compactified at its three peripheral cycle families. Its plane dessin has rotations \(g,k^{-1}\) up to exchanging the parts. It is connected precisely when \(\langle g,k\rangle\) is transitive and is a sphere precisely when this connected dessin is planar.

Thus \(\pi_1Y=P_\Theta\). If \(P_\Theta=1\), Poincaré–Lefschetz duality gives \(H_2(Y,\partial Y;\mathbb Q)=0\) and exactness gives \(H_1(\partial Y;\mathbb Q)=0\). Every boundary component is then a sphere, and the completed orientable simply connected closed three-manifold is \(S^3\). Conversely, a completed three-sphere has spherical links and removing vertex balls preserves its fundamental group.

For the independent graph-map calculation, the covering graph of the two-loop rose retracts, after filling the \(g\)- and \(h\)-cycles, to the incidence graph \(G\) of those cycle families. Replace each filled monochromatic polygon by the radial tree from its centre to its slots. In the copy with basis \(g,k\) the same construction gives \(K\). Its map \(f\) to \(G\) follows the substitution \(k=(hg)h(hg)^{-1}\). In the oriented thickening of each plane component \(K_i\), the boundary circuits normally generate \(\pi_1 K_i\), since capping all of them gives a sphere. These circuits are all the elevations of \(gk^{-1}\), equivalently of \(g^{-1}k\) up to inversion and cyclic shift. Giving each \(K_i\) its own cone point along \(f\) therefore gives \(P_\Theta\) by van Kampen. Identifying the \(c\) cone points in this connected complex adds \(c-1\) free generators. For instance, first join them by a tree of \(c-1\) new edges and then contract that tree. This proves the single-cone comparison.

## Repeated components in a fixed finite permutation group

Prescribe one plane component on \(s\) slots. Write its faithful transitive monodromy as \(D=\langle g_0,k_0\rangle\) acting on \(D/D_0\), where \(D_0\) is a point stabilizer. For \(b\) copies let
\[
 \Lambda_D=\langle D,t\mid t^2=k_0 t g_0\rangle .
\]
Transitive degree-\(bs\) actions of \(F\) whose restricted \(g,k\) action consists of the specified copies correspond exactly, up to simultaneous renaming, to conjugacy classes of index-\(bs\) subgroups \(J\le\Lambda_D\) whose coset action restricts to \(b\) copies of \(D/D_0\). In any such action the prescribed \(D\) embeds: its restriction on even one copy is faithful. In fact \(L=\langle g,k\rangle\) in \(F\) is free on that pair (subgroups of free groups are free and the two generators do not commute). The quotient by the normal closure in \(F\) of the kernel of \(L\to D\) has exactly the displayed presentation, by putting \(t=hg\), hence \(h=tg^{-1}\) and \(k=t^2g^{-1}t^{-1}\). The prescribed local relations hold on every sheet, which proves the action correspondence.

For each such \(J\), the exact group to kill is
\[
 P_\Theta\cong J/\langle\!\langle J\cap uDu^{-1}:\ u\in\Lambda_D\rangle\!\rangle_J .
\]
Indeed in \(H\) first kill the intersections with the conjugates of \(L\). Each such intersection is the group of a connected covered vertex pair of pants. After the three peripheral families are filled, its surface is a sphere by the prescribed local dessin, so those peripherals normally generate the intersection. Conversely every minimal lift of each of the three edge meridians lies in one of these intersections, since all three are conjugate into \(L\). The kernel of \(F\to\Lambda_D\) is contained in \(H\), and is killed in this procedure: it is generated by the \(F\)-conjugates of local kernel elements, each lying in the corresponding \(H\cap vLv^{-1}\). The images of these intersections are all \(J\cap uDu^{-1}\), since \(H\) is the full preimage of \(J\). This gives the formula with the correct based normal closures.

With the \(b\) copies initially named, divide solutions \(t\) of the displayed equation by the action of \(\operatorname{Aut}_D(D/D_0)\wr S_b\). This is the full simultaneous centralizer of \(g_0,k_0\) on those copies. Its stabilizer of a transitive completion has order at most \(bs\): an automorphism commuting with a transitive permutation group is determined by the image of one sheet. Thus the labelled count and its quotient differ by the order of this wreath product up to a factor \(bs\). No order of the identical components is intrinsic. Superexponential growth for finite or trivial actual groups has to survive this division, as well as control the degree cost of any further universal cover used to obtain \(S^3\).

## Finite endpoints from a fixed infinite relative group

Vinberg, Mennicke and Helling identify the labelled trefoil orbifold in their Figure 1. For the mixed dihedral case, their section 2 already derives the index-two trefoil group and its central triangle-group quotient. We include the calculation to track the vertex stabilizer and the residual fundamental group under passage to a particular subgroup. [Vinberg, Mennicke and Helling, pp. 5–9](https://www.mathnet.ru/eng/mmo514)

Take the dihedral group \(D=\langle g,k\mid g^2=k^n=(gk)^2=1\rangle\) of order \(2n\), with \(n\ge7\). In this choice \(k\) is the rotation of order \(n\). Let \(W_n\) be the full group generated by reflections in the sides of a hyperbolic triangle of angles \(\pi/2,\pi/3,\pi/n\). There is an exact sequence
\[
 1\longrightarrow\mathbb Z\longrightarrow\Lambda_D
   \xrightarrow{\pi} W_n\longrightarrow1.
\]
The orientation-preserving subgroup centralizes the kernel and every reflection inverts it. The restriction of \(\pi\) takes \(D\) isomorphically onto a dihedral stabilizer \(D_n^*\) of a vertex of angle \(\pi/n\).

To see this, substitute \(k=(hg)h(hg)^{-1}\). The sign sending \(g\) to the nontrivial element of \(C_2\) and killing \(h\) has kernel generated by \(X=h, Z=gh^{-1}g\). On rewriting, \((gk)^2=1\) becomes \(Z^{-1}XZ\,XZ^{-1}X^{-1}=1\), or \(XZX=ZXZ\). Its other translate is equivalent by inversion and exchange. Thus the kernel is the braid group on three strands modulo \(X^n=Z^n=1\), with \(g\) exchanging \(X,Z\) and inverting both. In the variables \(P=XZ, Q=XZX\) the relations become \(P^3=Q^2, (P^{-1}Q)^n=1\). The second order-\(n\) relation follows since \(QXQ^{-1}=Z\). The element \(z=P^3=Q^2\) is central here and \(gzg=z^{-1}\). Quotienting by \(z\) gives the orientation-preserving triangle group, extended by \(gPg=P^{-1}, gQg=Q\). The three reflections \(g,Pg,Qg\) have pair products of orders \(3,2,n\) in the Coxeter presentation. The image of \(k=XZ^{-1}X^{-1}\) is a primitive rotation of order \(n\). The reflection \(g\) inverts it, so the pair gives the full stabilizer of its fixed vertex.

The kernel generator has infinite order. Lift the orientation-preserving triangle action to the preimage in the universal covering group of \(\mathrm{PSL}_2(\mathbb R)\), with central unit \(u\). Choose lifts \(P_0,Q_0\), and write \(P_0^3=u^a, Q_0^2=u^b, (P_0^{-1}Q_0)^n=u^c\). The rotation of order \(n\) is primitive, so \(\gcd(c,n)=1\). Push out the central group \(\langle u\rangle\) to \(\mathbb R\) by identifying \(u\) with \(1\). The lifts may now be shifted by real numbers \(\alpha,\beta\) satisfying \(a+3\alpha=b+2\beta=T\) and \(c+n(\beta-\alpha)=0\). They give a representation of the displayed presentation for the sign kernel, in which \(z\) maps to \(T=3b-2a-6c/n\ne0\). This proves the claimed kernel.

For any finite-index \(V\le W_n\), take \(J=\pi^{-1}V\). All components of the local \(D\)-action are planar, even when their stabilizers differ. Indeed the spherical triangle cover with signature \((2,n,2)\) has rotation group \(D\), and an orbit \(D/D_0\) gives the intermediate sphere modulo the finite rotation group \(D_0\). The earlier lifted-peripheral proof applies component by component. Consequently \(P_\Theta\) maps onto
\[
 V/\langle\!\langle V\cap wD_n^*w^{-1}:w\in W_n\rangle\!\rangle_V
\]
with kernel the image of \(\langle z\rangle\). Each intersection downstairs lifts onto from \(J\) intersected with the corresponding conjugate of \(D\), since \(J\) is the full preimage and \(\pi|_D\) is an isomorphism. If even one such intersection contains a reflection, killing its lift imposes \(z=z^{-1}\). If the intersections normally generate \(V\) and one contains a reflection, the resulting \(P_\Theta\) therefore has order one or two. Its rational first homology vanishes, so all vertex links are spheres by the same boundary argument. The universal cover of the completed three-manifold is \(S^3\) at degree at most two. This criterion asks for normal generation inside the particular subgroup \(V\).

For explicit arbitrarily large degrees, take \(n=8\). Six chambers about a vertex of angle \(\pi/3\) form a reflection triangle of angles \(\pi/4\), with all three corners at old type-eight vertices and the intervening type-two vertices straight. Eight of these triangles about one of their corners form a right-angled octagon of 48 original chambers. Join any number \(L\) of these octagons successively across opposite sides. The union is a convex reflection polygon: at each attachment the two right angles on each end of the common side become straight, and the new octagon lies across the supporting line of the old union. Its side reflections generate an index-\(48L\) subgroup of \(W_8\). Every reflecting side lies on an octagon side line through an old type-eight vertex, so these generators belong to the prescribed intersections. This supplies finite-group endpoints at unbounded sheet degree. The construction by reflection polygons gives no superexponential count.

## The compact hyperbolic lattice with icosahedral vertex stabilizer

Take \(D=A_5=\langle g,k\mid g^2=k^3=(g^{-1}k)^5=1\rangle\), the rotation group of the spherical triangle of angles \(\pi/2,\pi/3,\pi/5\). In the two original meridians \(g,h\), the relative group becomes
\[
 \Lambda_D=\langle g,h\mid g^2=h^3=(g h g^{-1}h g h^{-1})^5=1\rangle .
\]
Here \(g^{-1}=g\), so the displayed word is precisely the tunnel meridian \(g^{-1}k\). This is the group \(\Gamma(2,3;5)\) of Vinberg, Mennicke and Helling. Their Theorem 2 identifies it with a cocompact lattice in \(\mathrm{PSL}_2(\mathbb C)\) whose quotient is the labelled trefoil theta orbifold on \(S^3\). The labels on the three edges are \(2,3,5\); the two vertex groups are icosahedral. [Vinberg, Mennicke and Helling, Figure 1 and Theorem 2](https://www.mathnet.ru/eng/mmo514)

For **every** finite-index \(J\le\Gamma(2,3;5)\), the native endpoint group here has the intrinsic description
\[
 P_\Theta=J/\langle\operatorname{Tor}(J)\rangle,
\]
where \(\operatorname{Tor}(J)\) denotes the set of all finite-order elements. In fact every \(D\)-orbit on the sheets gives a sphere dessin, since it is a quotient of the spherical triangle cover by a finite rotation subgroup. Each element of every \(J\cap uDu^{-1}\) is torsion. Conversely the axis of any nonidentity elliptic in the lattice contains an interior point over a singular edge. The edge runs to the chosen graph vertex, and the stabilizer of the lifted edge fixes that lifted endpoint. Thus the element lies in a conjugate of the chosen \(D\), regardless of which endpoint originally located it. The earlier intersection formula applies; the subgroup generated by the full torsion set is already normal. The same argument gives spherical links at the other vertex directly.

This quotient is also Armstrong's orbit-space theorem applied to the discontinuous action on the simply connected space \(\mathbb H^3\): exactly the torsion elements have fixed points. Consequently sphere-domain actions for this fixed lattice are precisely the conjugacy classes of finite-index subgroups generated by their torsion. A bounded finite index of the torsion-generated subgroup likewise gives a bounded-degree sphere transfer. The usual construction of many finite-index subgroups by pulling them back along an epimorphism to a nonabelian free group does not yield this condition: the torsion maps to the identity, and the actual endpoint group still surjects onto the chosen finite-index free subgroup. A lower count for the torsion-generated subgroups remains open here. [Armstrong, The fundamental group of the orbit space of a discontinuous group](https://doi.org/10.1017/S0305004100042845)

### The degree-fifteen local action and its cubic singular graph

For a triangular presentation of the exact torsion quotient, use one vertex \([i]\) for each \(D\)-orbit, an edge \(e_i:[i]\to[ti]\) per slot, and one triangle \(e_i e_{ti}e_{gi}^{-1}\) per slot. Indeed this is the coset groupoid presentation for \(\langle D,t\mid t^2=ktg\rangle\) after killing the local \(D\)-arrows and identifying each orbit. The \(D\)-arrows in a spanning tree of each orbit identify its vertices and all remaining local arrows kill its stabilizer, precisely as in the intersection formula. Labeling the outgoing and incoming germs at \([i]\) by \(O_i,I_i\), using the arrival index for an incoming germ, the link has edges \(O_i O_{gi}, I_i O_i, I_i I_{k^{-1}i}\). With face weights \(w_i\), these three corner weights are respectively \(w_i,w_{t^{-1}i},w_{t^{-2}i}\). For uniform weights the normalized link gap is at most \(1/3\) on every nontrivial \(A_5\)-orbit. In fact a nonzero function constant on each outgoing \(g\)-cycle, zero on incoming germs, can be chosen to have mean zero because there are at least two outgoing cycles. In its normalized Laplacian quotient only the matching edges contribute to energy while every vertex has degree three. Thus the uniform local gap test alone does not certify finite endpoints. [Weighted cover criterion](pole-ring-spectral-endpoints.md)

In this lattice, require the action of the chosen vertex group on the sheets to consist of \(b\) copies of \(A_5/V_4\), where \(V_4\) is a Klein four subgroup. Equivalently, take a transitive pair of permutations \(x=g,y=h\) of degree \(15b\) with
\[
 x:1^{3b}2^{6b},\qquad y:3^{5b},\qquad
 w=xyxyxy^{-1}:5^{3b}.
\]
These conditions also force \(b\) copies of \(A_5/V_4\) at the **other** graph vertex.

Indeed the permutation orders impose all three defining relations of \(\Gamma(2,3;5)\). At either vertex the three peripheral generators have the displayed types up to conjugation and inversion. In particular a sheet stabilizer in its \(A_5\) contains no element of order three or five: every such element is conjugate inside \(A_5\) to a power of the corresponding peripheral element. The only possible stabilizers have type \(V_4,C_2,1\), giving orbit sizes \(15,30,60\). In the three orbits an involution fixes respectively \(3,2,0\) sheets. This follows by counting fixed cosets with \(|C_{A_5}(x)|=4\) and the single conjugacy class of involutions. Each orbit therefore has at most one fifth of its sheets fixed, and equality holds only for \(A_5/V_4\). The prescribed global equality forces this orbit at every lifted vertex. Conversely this orbit has exactly the three required peripheral types. The connected incidence graph obtained after filling the \(g,h\)-cycles has \(15b\) edges, \(9b+5b\) vertices and free rank \(b+1\), before imposing the tunnel elevations.

Only the \(3b\) fixed sheets over the order-two edge retain nontrivial edge isotropy. At each of the \(2b\) lifted graph vertices the local \(V_4\) rotations give three incident singular germs of order two. The entire singular set is thus a cubic bipartite multigraph, with \(b\) vertices of each kind and \(3b\) edges. Locally \(N_{A_5}(V_4)/V_4\cong C_3\) acts freely and transitively on the three fixed sheets, since an equivariant self-map fixing one point of a transitive orbit fixes every point. The centralizer of the chosen local frame on \(b\) copies has order \(3^b b!\). Recovering many distinct cubic graphs would give distinct covering actions. Realizing the corresponding edge pairings and verifying that their stabilizers are generated by torsion remain necessary.

The graph map in this sector has a fixed rank-two source for every local block. Model the fifteen slots by conjugation on the fifteen involutions of \(A_5\), in five triples according to their fixed symbol. The centralizer of an involution is its Klein four. Choose \(g=(12)(34),k=(135)\), so that \(gk\) is a 5-cycle. The action of \(k\) on the triples at 2 and 4 makes one orbit in each. Its other three orbits each meet the triples at 1, 3 and 5 once. Conjugation by \(g\) interchanges the triples at 2 and 1, interchanges those at 4 and 3, and fixes all three slots at 5. Therefore in the incidence graph \(K_i\) the two \(k\)-vertices at 2 and 4 are joined by three internally disjoint paths of length four. Along each path the successive internal vertices have types \(g,k,g\), and one additional \(g\)-leaf is attached at its middle \(k\)-vertex. In particular each \(k\)-triple contains at most one \(g\)-fixed slot. This description applies to the peripheral generating pair at either vertex: conjugation in \(S_5\) can normalize the fixed symbol of the involution, and the order-five product then forces the 3-cycle to move that symbol and one from each transposed pair.

Each of the three core paths in \(K_i\) maps to a walk in \(G\) by the same three-edge substitution on every dart given above. Thus, with any common basing, the exact quotient is the free group of rank \(b+1\) modulo the normal images of \(b\) rank-two groups. One may use as the two words in each group the first core path followed by the reverse of the second, and the first followed by the reverse of the third. For an explicit edge convention, after suppressing a bivalent \(g\)-vertex on the source and the bivalent \(g\)-vertices on the target, the source edge from the \(k\)-orbit of \(j\) to the \(k\)-orbit of \(gj\) traverses the three \(g\)-pairs on the target labelled by \(h^{-1}j,j,h^{-1}gj\), in this order. A fixed pair in this list contributes only a terminal-leaf excursion, which contracts. This follows by concatenating \(f(E_j)^{-1}f(E_{gj})\).

The target graph has a smaller cubic description as well. At the opposite endpoint the pair is \(g,vhv^{-1}\) for \(v=(gt)^{-1}\): on the other closure arc the second meridian is \(\Phi^3(a)^{-1}\) and \(\Phi^3(a)=(ab)(aba^{-1})(ab)^{-1}\), in the earlier braid notation. In the \(h\)-frame the fixed slots of \(v^{-1}g v\) form exactly \(h(\operatorname{Fix} g)\), since \(v^{-1}a=tga=ha\) on each \(g\)-fixed slot \(a\). The same local graph at this endpoint therefore implies that every actual \(h\)-triple contains at most one \(g\)-fixed slot. Removing the \(3b\) leaves of \(G\) and suppressing the bivalent \(g\)-vertices leaves \(3b\) bivalent and \(2b\) trivalent \(h\)-vertices. Suppressing the former gives a connected cubic multigraph, possibly with loops, of rank \(b+1\). Its identification with the singular graph does not follow from the degree counts.

### A fifteen-sheet sphere certificate

On the slots \(0,\ldots,14\), take the following permutations in cycle notation, with fixed points of \(x\) omitted:
\[
\begin{split}
x&=(0\ 9)(1\ 6)(2\ 12)(3\ 5)(8\ 14)(11\ 13),\\
y&=(0\ 1\ 10)(2\ 6\ 4)(3\ 7\ 12)(5\ 9\ 11)(8\ 13\ 14).
\end{split}
\]
The action is transitive. Indeed the five \(y\)-cycles are joined by the four \(x\)-pairs \(0\! -\!9,1\!-\!6,2\!-\!12,11\!-\!13\) in a tree. Direct composition gives
\[
w=(0\ 13\ 14\ 7\ 6)(1\ 8\ 3\ 10\ 12)(2\ 5\ 11\ 4\ 9).
\]
After the \(g,h\)-cycles are filled, suppress the bivalent \(x\)-vertices, remove the leaves at \(4,7,10\), and contract that tree. The two surviving oriented edges \(3\to5\) and \(8\to14\) give a free basis \(a,b\). For each displayed \(w\)-cycle follow \(y^{-1},x,y,x,y,x\) five times, recording a letter only on these two oriented edges or their reverses. Cyclic free reduction gives, in the displayed cycle order,
\[
 b^3a,\qquad b^{-2}a^{-1},\qquad b^{-1}.
\]
Thus the true endpoint group is trivial and the completed domain is \(S^3\), with a theta-shaped order-two singular graph.

This seed also identifies a necessary change in any growth construction. If \(J\) is its stabilizer and \(J'\le J\) still has local stabilizer type \(V_4\) everywhere, then \(J'\cap uDu^{-1}=J\cap uDu^{-1}\) for every \(u\), by inclusion and equality of orders. Since those intersections generate \(J\), necessarily \(J'=J\). A growing family of sphere endpoints of this pure local type cannot be obtained by further covers of this seed that preserve the type.

For this seed the full permutation image is \(A_{15}\). The word \((xy)^4(xy^{-1})(xy)(xy^{-1})\) is \((0\ 10\ 8\ 5\ 2\ 9\ 12\ 6\ 7\ 11\ 4)(1\ 14\ 13)\), so its cube is a single 11-cycle. A nontrivial block system would have 3 or 5 blocks of sizes 5 or 3. An element of order 11 could move neither the blocks nor any point inside a stabilized block. Thus the transitive action is primitive. Jordan's prime-cycle theorem gives the alternating group, and both generators are even. [Jones, Theorem 1.1](https://arxiv.org/abs/1209.5169)

### A free product governing the fixed sheets of the order-two meridian

In \(\Gamma(2,3;5)\) denote the endpoint groups incident to the shared \(g\)-edge by \(D_+=\langle g,k_+\rangle, D_-=\langle g,k_-\rangle\), with \(k_+=t h t^{-1}\), \(k_-=v h v^{-1}\), \(t=hg\) and \(v=(gt)^{-1}\). The shared sheet registrations at the two endpoints use the same edge: in the free exterior group the conjugator identifying its braid feet is determined up to a power of the primitive meridian, which fixes that lifted edge. Put \(C_\pm=C_{D_\pm}(g)\cong V_4\), \(N_\pm=N_{D_\pm}(C_\pm)\cong A_4\). Then
\[
 E=\langle N_+,N_-\rangle\cong A_4*_{\langle g\rangle}A_4,
 \qquad
 E/\langle\!\langle C_+,C_-\rangle\!\rangle_E\cong C_3*C_3 .
\]

The faithful hyperbolic representation of Vinberg, Mennicke and Helling has traces \(\operatorname{tr}(g)=0,\operatorname{tr}(h)=1,\operatorname{tr}(gh)=u\), where \(u\) is the nonreal root of \(u^3-2u+(1+\sqrt5)/2=0\), up to complex conjugation. Take determinant-one representatives
\[
 g=\operatorname{diag}(i,-i),\quad h=
 \begin{pmatrix}a&1\\ad-1&d\end{pmatrix},
 \qquad a=(1-iu)/2,\quad d=1-a .
\]
They have the three specified traces, determining the irreducible pair up to conjugacy. [Vinberg, Mennicke and Helling, sections 3–6 and 10](https://www.mathnet.ru/eng/mmo514)

In upper half-space both finite groups fix points on the vertical \(g\)-axis. If the group contains a matrix \(U\) having nonzero off-diagonal entries, the fixed height \(r\) satisfies \(r^2=|U_{12}/U_{21}|\): scaling down by \(r\) conjugates the group into \(\mathrm{PSU}(2)\). Set \(A=u^2+iu-1, B=u^2-iu-1\). Multiplication gives the off-diagonal entries of \(k_+\) as \((A,(u^2-3)B/4)\), and those of \(k_-\) as \((-B,-(u^2-3)A/4)\). Their fixed-height ratio is therefore \(|A/B|\).

The real root of the cubic is \(-s\) with \(1.715<s<1.716\), by substitution. For \(u=X+iY\) with \(Y>0\), Vieta's formulas give \(X=s/2\) and \(Y^2=3s^2/4-2\), so \(0.85<X<0.86\), \(0.45<Y<0.46\). Now \(\operatorname{Im}A=X(2Y+1)>1.6\), while \(|\operatorname{Re}B|=|X^2-Y^2+Y-1|<0.05\) and \(|\operatorname{Im}B|=|X(2Y-1)|<0.10\). The distance \(\ell\) between the fixed points satisfies \(e^\ell=|A/B|>13>3+2\sqrt2\).

The plane perpendicular to the common axis at its midpoint divides the ideal sphere into two open disks. From either endpoint, the opposite closed disk has angular radius \(\arcsin(1/\cosh(\ell/2))<\pi/4\), by the hyperbolic angle of parallelism. The tetrahedral rotations \(N_\pm\) permute the six directed half-axes of their three half turns transitively. Their least angular separation is \(\pi/2\); the stabilizer of the direction to the other endpoint is \(\langle g\rangle\). Every element of \(N_\pm\setminus\langle g\rangle\) therefore takes the entire opposite closed disk into the open disk on its own side. An alternating reduced word sends the common boundary circle into the open disk of its leftmost factor; elements of \(\langle g\rangle\) preserve that circle. This proves the amalgam normal form. Killing the two Klein groups kills their common subgroup and leaves the stated free product.

In a pure degree-fifteen local action the \(g\)-fixed sheets are exactly those fixed by \(C_+\) and by \(C_-\), by uniqueness of the Klein group containing the involution. Thus \(E\) acts on them through \(C_3*C_3\). Its cyclic factors rotate the triples at the two ends and give the two rotations of the singular cubic bipartite graph, component by component. Conversely any cubic bipartite graph with specified cyclic orders supplies such an action of the quotient of \(E\). The subsequent extension to the whole lattice with a torsion-generated stabilizer remains a separate condition.

### Extending one cubic component in a mixed cover

Let \(H\le C_3*C_3\) be torsion-free of index \(3b\); equivalently its coset edges form a connected cubic bipartite ribbon graph with \(b\) vertices in each part. Let \(K\) be its full preimage in \(E\). A finite-index subgroup \(J\le\Gamma(2,3;5)\) with \(J\cap E=K\) realizes this graph as a full singular component of its orbifold, without a type restriction elsewhere. On the \(E\)-orbit of the base coset the two normal Klein groups act trivially and the two quotient cyclic groups act freely. The stabilizer in each incident \(A_5\) thus contains its \(V_4\) and has intersection with its \(A_4\) normalizer equal to that \(V_4\). It must be \(V_4\): the only larger subgroups of \(A_5\) containing it are its \(A_4\) normalizer and \(A_5\). All three singular germs at such a vertex already occur among the three cyclically permuted edges on this orbit; this proves the component assertion. A conjugacy class of \(J\) contributes at most \([\Gamma:J]\) different conjugacy classes of \(K\) inside \(E\), by rooting the orbit at a sheet.

For example take the union of three perfect matchings on two sets of \(b\) vertices. Fix the first two so that they form one Hamiltonian cycle and let the third be any bijection. This gives at least \(b!/(2b\,3^{2b})\) unlabelled bipartite multigraphs: in any output, at most \(3^{2b}\) choices designate the local omitted edge of a proposed Hamiltonian cycle, and at most \(2b\) alternating cyclic registrations with the fixed lists remain. Each graph has a choice of cyclic orders. Thus a construction of torsion-generated \(J\) for this family with \([\Gamma:J]\le F(b)=o(b\log b)\) would give superexponential sphere growth, even after choosing a sheet, forgetting cover markings at exponential cost in \(F(b)\), and selecting a single degree at most \(F(b)\). Mere existence of a finite action extending the component does not ensure this. For instance, pulling back \(H\) along a retraction followed by \(E\to C_3*C_3\) leaves a surjection of the residual group onto the torsion-free group \(H\) of rank \(b+1\).

### The three double covers of the seed and a seven-component sphere cover

Write \(J_0\) for the stabilizer of the degree-fifteen seed. Before killing its torsion, the same spanning-tree calculation gives
\[
 J_0=\langle a,b,c,d,e\mid c^2,d^2,e^2,\;
 e b^3a^{-1} d a^2,\; b^{-2}a^{-1} e c d,\; c a b^{-1}c e a^{-1}d\rangle .
\]
Here \(c,d,e\) record the three \(x\)-fixed loops at \(4,7,10\). A character \(\chi:J_0\to C_2\) has \(\chi(a)=0,\;\chi(b)=\chi(c)=\chi(d)+\chi(e)\). The three choices of the nonzero pair \((\chi(d),\chi(e))\) therefore exhaust the connected double covers.

Number the thirty slots by \(i+15\epsilon\). The permutation \(y\) preserves the sheet \(\epsilon\). On an \(x\)-step toggle the sheet at the old pair \(8,14\) by \(\chi(b)\) in both directions, and at \(4,7,10\) by the corresponding values of \(c,d,e\). All other \(x\)-steps preserve the sheet. To calculate the manifold group, identify the vertices of each \(y\)-cycle, discard \(x\)-fixed leaves, and scan the remaining \(x\)-pairs in increasing order of their lesser slot. Retain an edge in the spanning tree exactly when it joins two previously different components. Call the five edges outside the tree \(p,q,r,s,t\) in scan order, directed from lesser to greater slot. Following \(y^{-1},x,y,x,y,x\) around each cycle of \(w\) gives the following six cyclically reduced returns, in order of the least slot of the cycle. Uppercase letters here denote inverses.

| \((\chi(d),\chi(e))\) | Edges \(p,q,r,s,t\) | Returns | Integral first homology |
|---|---|---|---|
| \((1,1)\) | \((3,5),(8,14),(17,27),(18,20),(23,29)\) | \(\mathtt{tttSpp,\ QQPr,\ pQS,\ PsT,\ RTTSR,\ qqqPsrs}\) | \(C_7\) |
| \((1,0)\) | \((3,5),(14,23),(17,27),(18,20),(26,28)\) | \(\mathtt{QTSpp,\ qPr,\ rstS,\ PRpqT,\ qTSRRt,\ PsrstQQ}\) | \(C_5\) |
| \((0,1)\) | \((3,5),(14,23),(16,21),(18,20),(26,28)\) | \(\mathtt{tQQp,\ qPr,\ stRP,\ SpqTr,\ qTSRRt,\ QTrs}\) | \(C_5\) |

In the first row, the third and fourth words give \(s=pq^{-1}\) and \(t=q^{-1}\). The second gives \(r=pq^2\). The first now gives \(p=q^2\), so \(r=q^4,\ s=q\). The last two words become \(q^{-7},q^7\). Thus the **full** manifold group is \(C_7\). The other two rows give nontrivial abelianizations by taking exponent sums. All three underlying manifolds differ from the sphere. [Independent presentation calculation](seed_double_covers_presentations.g)

For the \((1,1)\) cover the singular set is a single order-two circle. At each old trivalent vertex the nonzero character on its \(V_4\) leaves a \(C_2\) stabilizer. The two lifts of the \(c\)-edge join there. To compute this circle's image in \(C_7\), take \(t\) above as \(1\) in the additive group \(C_7\). The five oriented non-tree edges then have respective values \((-2,-1,-4,-1,1)\). The reverse edges have opposite values and tree edges and \(y\)-steps have value zero.

Use the two incident \(A_5\) groups registered at the chosen \(g\)-edge in the amalgam proof. In either such group, writing \(K=k_+\) or \(k_-\), the element
\[
 s(K)=K g K^2 g K g K^2 g K
\]
is a half-turn different from \(g\) in its Klein centralizer. This can be checked in the faithful degree-fifteen action of the local \(A_5\) by testing \(s(K)^2=1,\;s(K)g=gs(K),\;s(K)\notin\{1,g\}\). At slot \(4\), each of \(s(k_+),s(k_-)\) ends at \(19\) with weight \(2\bmod7\). Substitute \(t_0=hg,\ v=(gt_0)^{-1},\ k_+=t_0 h t_0^{-1},\ k_-=v h v^{-1}\), and read the five oriented edge values above, applying words from right to left. Since these are involutions, their steps \(19\to4\) have weight \(-2\). At either endpoint the chosen half-turn reverses the \(g\)-axis. Their product follows the two consecutive lifts of the original edge, so it represents one circuit of the singular circle, up to a local meridian, which has zero manifold image. Its total weight is zero. Consequently the universal cover of the underlying three-manifold has seven lifts of that circle, each of degree one. This gives an actual degree-\(210\) cover of the original lattice orbifold with underlying \(S^3\) and a seven-component order-two singular link. Its cyclic group of order seven acts freely on the sphere and transitively on the link components.

The [210-sheet verifier](verify_210_sphere_seed.py) reconstructs the permutations and checks transitivity, the lattice relations, the two \(A_5\) orbit partitions, the local half-turns, and the zero longitude.

### Cyclic presentation and the individual components of the seven-component link

For the \((1,1)\) row retain the two \(x\)-fixed loops at \(4,19\), calling them \(u,v\). Give the seven generators \(p,q,r,s,t,u,v\) voltages \(2,1,4,1,-1,0,0\) modulo seven. This uses \(q\) as positive generator, the opposite of the preceding \(t\) convention. A presentation of the 30-sheet orbifold is given by \(u^2,v^2\) together with the six words
\[
\begin{array}{c|rrrrrr}
 \text{name}& A&B&C&D&E&F\\
 \text{word}&\mathtt{tttSpp}&\mathtt{QQPvr}&\mathtt{upQuS}&
 \mathtt{PRvrsTv}&\mathtt{uRTTSR}&\mathtt{qqqPsrs}.
\end{array}
\]
These follow by the same \(w\)-traversals, now reading each of the two fixed loops. Every word has voltage zero. To get the full 210-sheet orbifold group, take seven vertices \(i\in\mathbb Z/7\); a positive \(z\)-step at \(i\) reads \(z_i\) and advances by the displayed voltage of \(z\). A negative step first subtracts that voltage and then reads the inverse. Impose each of the eight words from every initial vertex; set \(q_0,\ldots,q_5=1\) to contract a tree. Before this contraction translation of all subscripts is the order-seven deck symmetry. Component \(i\) carries meridians \(u_i\) and \(v_{i-2}\), by the two endpoint paths in the longitude calculation. [Independent orbifold presentation in another tree](mixed_seed_orbifold_presentations.g)

Every individual link component is an unknot. By symmetry take component \(0\), put all \(u_i,v_i\) equal to \(1\) except \(u_0,v_5\), and use the following sequence of elementary Tietze eliminations. A pair \(z_i:X_j\) means that, in the currently freely and cyclically reduced word \(X\) starting at \(j\), \(z_i\) occurs just once (with either sign). Solve for that generator, substitute in every other word and discard the used relator. The row names are those of the table above.

\[
\begin{array}{rrrrrr}
 p_6:B_3&p_0:B_4&p_1:B_5&p_2:B_6&r_1:C_1&t_3:D_3\\
 r_2:F_0&s_2:C_2&r_3:F_1&p_3:C_3&t_5:D_5&r_4:F_2\\
 p_4:C_4&t_6:D_6&r_5:F_3&t_4:D_4&s_5:E_1&s_6:E_2\\
 s_1:E_5&s_3:B_0&s_4:B_1&u_0:C_0&p_5:D_0&q_6:C_5\\
 t_1:D_1&r_6:F_4&t_0:E_6&s_0:A_5&t_2:A_6&r_0:D_2
\end{array}
\]

Only \(v_5\) survives. The surviving nonempty words \(E_0,(uu)_0,B_2,(vv)_5\) are respectively \(v_5^{-2},v_5^{-2},v_5^2,v_5^2\). The orbifold with just this one order-two knot therefore has group \(C_2\). Its connected double cover branched over the knot is a simply connected closed orientable manifold, hence \(S^3\); the Smith conjecture theorem applied to the covering involution makes its fixed circle unknotted. The standard order-two rotation model then gives the unknot as its image in the quotient sphere. [Morgan–Bass, *The Smith Conjecture*](https://www.sciencedirect.com/bookseries/pure-and-applied-mathematics/vol/112/suppl/C)

#### The adjacent two-component filling

Retain the meridians \(u_0,v_5,u_1,v_6\) and set all other \(u_i,v_i\) to one. With the same elimination convention the following sequence leaves only \(x=v_5\) and \(y=v_6\).

\[
\begin{array}{rrrrrr}
 p_0:B_4&p_1:B_5&p_2:B_6&r_2:C_2&r_3:F_1&p_3:C_3\\
 r_4:F_2&p_4:C_4&t_6:D_6&r_5:F_3&t_4:D_4&s_4:B_1\\
 s_2:B_2&u_1:C_1&u_0:C_6&s_5:D_0&q_6:C_5&r_6:F_4\\
 s_3:B_0&s_0:E_3&t_2:D_2&t_3:D_3&t_5:D_5&r_0:E_5\\
 p_5:F_6&s_6:F_0&t_0:E_2&p_6:D_1&r_1:C_0&s_1:A_6\\
 t_1:A_5
\end{array}
\]

After imposing the original \(x^2=y^2=1\), the only nonempty rows are \(A_0=(yx)^6\) and \(E_1=(xy)^6\). This gives the dihedral group of order twelve. The kernel of this quotient of the 210-sheet group is generated by the conjugates of the meridians of the five filled components. These conjugates all belong to the kernel and have order two. Armstrong's formula therefore gives a sphere endpoint of degree \(210\cdot12=2520\) over the original lattice. The same calculation applies at every translate of the adjacent pair.

For the specific proposal of an infinite dihedral quotient on two components, the twofold branched first homology gives a uniform check on this link. Retain indices \(0,j\) and impose zero meridians at the other five. Lift each remaining relator to both sheets of the character taking both meridians to \(1\in C_2\). The nonunit Smith entries of the resulting exponent matrix are \((6)\) for \(j=1,2\) and \((3,6)\) for \(j=3\). These are all separations up to cyclic translation and exchanging the two indices. The matrix can be reconstructed directly from the displayed cyclic presentation: after contracting the six \(q\)-tree letters and deleting the filled letters, solve the exponent equations modulo two with the values of \(u_0,u_j\) both fixed at one. Contract the edge \(u_0\) from sheet zero to sheet one in the double cover. For an occurrence \(z\) with character value \(\epsilon_z\), its column at current sheet \(s\) receives \(+1\) on reading \(z\), or its column at \(s-\epsilon_z\) receives \(-1\) on reading \(z^{-1}\); then change sheets by \(\epsilon_z\). An infinite dihedral quotient taking the two meridians to reflections would induce an infinite cyclic quotient of this index-two kernel. The finite Smith groups exclude that particular extension.

## Size and scope

A fixed triangulation of \((S^3,\Theta)\) with the graph a subcomplex lifts with exactly \(d\) upper-dimensional tetrahedra per base tetrahedron. On an uncoloured connected output one can record the base simplex and its vertex assignment on each abstract tetrahedron at a cost \(C^d\), and then read the monodromy on a regular fibre up to simultaneous relabelling. Thus a superexponential number of nonisomorphic degree-\(d\) covers with three-sphere source would give a superexponential number of sphere triangulations at linear size. Either graph endpoint may have several lifts. This transfer supplies no such lower count on its own.

Mulazzani gives a permutation construction for coverings of two-bridge graphs \(g(l,t)\); in the three-twist case the constituent knot obtained by deleting the tunnel is \(b(3,1)\). The published universality statement in section 4 is for the different graph \(g(2,1)\), a handcuff graph based on a two-component link. [Mulazzani, Theorems 3.5 and Proposition 4.1](https://revistas.ucm.es/index.php/REMA/es/article/download/REMA9696130165A/16764#page=18)

If \(g\) consists entirely of transpositions and \(h\) entirely of 3-cycles, the upper group after filling the first two families is a torsion-free stabilizer in \(C_2*C_3=\mathrm{PSL}_2(\mathbb Z)\): its action avoids all conjugates of the nonidentity factor elements. In that group \(g^{-1}k=ghghgh^{-1}\). With \(R=gh,L=gh^{-1}\) it is \(R^2L\); the standard matrices \(g=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), \(h=\left(\begin{smallmatrix}0&-1\\1&1\end{smallmatrix}\right)\) give absolute trace four. Although killing this word in the ambient modular group identifies two elements of coprime orders and kills the whole group, the native condition kills its elevations inside the actual stabilizer. A construction must control that latter quotient.
