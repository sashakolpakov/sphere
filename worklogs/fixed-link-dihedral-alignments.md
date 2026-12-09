# Factorially many compatible identifications of three planar links

Let \(d\) be the number of indices, and put \(q=3d+1\). On the gaps \(z,U_i,V_i,W_i\) use the three permutations
\[
 A(z)=z,\quad A=\prod_i(W_{g^{-1}i}\;U_i\;V_i),\qquad
 B=(z\;V_1\;\cdots\;V_d)\prod_i(U_i\;W_i),\qquad
 D=(z\;U_{\tau^{-1}1}\;\cdots\;U_{\tau^{-1}d})\prod_i(V_i\;W_{\tau^{-1}i}).
\]
In the formula for \(A\) the product specifies its action off \(z\). Write \(k=\tau^2g^{-1}\tau^{-1}\). Suppose first that \(g,k\) consist of fixed points and disjoint adjacent transpositions in the indicated linear order. Every pair of the three permutations gives its required connected plane dessin, with the positive rotations at the first part and inverse rotations at the second. The \(BD\) map consists of two hubs joined by the edge \(z\) and by \(d\) length-three paths. The path starting in \(V_j\) ends in \(U_{\tau^{-1}j}\). The two positive lists agree in this path order.

In \(AB\) each \(a_i\) receives a spoke \(V_i\) from the \(B\)-hub. The remaining circuits run from \(a_i\) via \(U_i,W_i\) to \(a_{g i}\). At each \(a_i\) the positive order is incoming circuit edge, outgoing circuit edge, spoke. In \(AD\) the spokes are \(U_i\) from the \(D\)-hub. Its remaining circuits run from \(a_j\) via \(W_{g^{-1}j},V_{\tau g^{-1}j}\) to \(a_{\tau g^{-1}j}\). Here incoming, outgoing, spoke is \((V_j,W_{g^{-1}j},U_j)\), the same cyclic order at \(a_j\). The hub sees the second permutation of circuits in the transported \(V\)-order as \(k\). In each map a circuit uses one or two consecutive hub spokes. Each can be embedded in a separate sector, with the specified circuit orientation; at two spokes the positive cyclic order of the spoke ends has only one possibility. The remaining \(z\)-spoke ends at a leaf in both these maps. This gives the actual three plane rotations. In particular, for fixed \(g,k\) all three rooted pair maps have fixed isomorphism types, taking the \(z\)-edge and the parts as roots. [Native six-layer realization](pole-ring-permutation-actions.md)

The triangle rows in the three-vertex presentation are
\[
 (a_0,b_0,d_0),\quad(a_i,b_i,d_0),\quad(a_i,b_0,d_i),\quad(a_{g i},b_i,d_{\tau i}).
\]
Killing the tree edges \(a_0,b_0\) makes \(d_0=1\); the middle two rows solve \(b_i=d_i=a_i^{-1}\). The remaining full group is
\[
                  \langle a_i\mid a_{g i}=a_{\tau i}a_i\;(i=1,\ldots,d)\rangle .
\]
This calculation applies to general \(g,\tau\) whenever the stated pair rotations are planar. The three links already verified do not by themselves certify spherical links at every remaining true vertex, or a sphere table. [Full dihedral orbit calculation](dihedral-alignment-groups.md)

For an explicit example take \(d=6\), \(g=(1\,2)(3\,4)(5\,6)\), \(\tau=(1\,3\,5)(2\,6\,4)\). The order of the \(U\)'s at their hub is \(5,4,1,6,3,2\), and \(k=g\).

For \(d=6l\) fix the adjacent transpositions \(g\) and choose \(\tau\) so that all orbits of \(\langle g,\tau\rangle\) are regular six-point orbits of the group \(\mathfrak S_3\), with the order-three element acting as \(\tau\). Then \(\tau^3=1\), \(g\tau g=\tau^{-1}\) and \(k=g\). All such \(\tau\) form one orbit of the centralizer of \(g\). The pointwise action centralizer for one regular orbit is the six-element opposite regular group; identical orbits may also be permuted. The count is therefore
\[
 \frac{2^{3l}(3l)!}{6^l l!}=\exp(2l\log d+O(d)).
\]
With \(d=3l\), choose \(l\) fixed points and \(l\) adjacent transpositions of \(g\). Pair each fixed point with a transposition to form the natural three-point \(\mathfrak S_3\)-orbits, parametrized by \(2^l l!\) choices of \(\tau\). The full groups in these two constructions are respectively \(F_{2l}\) and \(F_l\).

These choices survive simultaneous gap renaming. The distinctive \(A\)-singleton is \(z\); its distinguished location at the \(B\)-hub orders all \(V_i\). The cycle of \(A\) at \(V_i\) identifies its preceding \(U_i\) and the \(B\)-cycle there identifies \(W_i\). The \(D\)-cycle at \(W_i\) then reads \(V_{\tau i}\). Conversely, forgetting the finite pole-layer markings from the resulting \(6q\)-tetrahedron table costs at most \(C^q\) in this count. The logarithmic entropy above matches, up to \(O(d)\), one \(\log d\) per free generator. A sphere lower bound would require a recovery argument after eliminating this free group, or a different family with much smaller full group.

## A free quotient and a permutation extension

Let \([i]\) denote the orbit under the fixed pair \(g,k\). The graph with one edge \([\tau i]\to[i]\) per slot has components the orbits of \(g,\tau\), since \(k\) is a word in them. Give each vertex a generator \(x_{[i]}\), killing one root per component. Send \(a_i\) to \(x_{[\tau i]}^{-1}x_{[i]}\). The relations hold because \([gi]=[i]\) and \([\tau gi]=[k\tau gi]=[\tau^2i]\). Products of these edge differences along root paths generate every remaining vertex generator. Thus \(Q\) maps onto \(F_{c(g,k)-c(g,\tau)}\), where \(c\) counts joint orbits. A finite endpoint must preserve each fixed component.

For longer cycles let \(C=(1\cdots d)\). In \(A^{-1}B\) the \(W\)'s have the cycles of \(g^{-1}\); the remaining entries alternate \(U,V\) with first-return cycle sizes given by \(Cg\), apart from \(z\) subdividing one interval. In \(A^{-1}D\) the \(V\)'s have the cycles of \(g\tau^{-1}\) and the remaining entries have the cycles of \(Ck\), by transporting along \(\tau\). Both pair maps are connected. Their exact Euler plane tests are
\[
               c(g)+c(Cg)=d+1,\qquad c(k)+c(Ck)=d+1 .
\]
The \(BD\) drawing holds for all choices. Thus \(g,k\) must be noncrossing permutations with cycle orientations induced by \(C^{-1}\). For fixed \(g,k\), the choices of \(\tau\) extend their prescribed permutation action of \(L=\langle g,t^2g^{-1}t^{-1}\rangle<F(g,t)\) to the full free group. The folded based core of \(L\) has a \(g\)-loop at the base \(o\), a \(t\)-edge from \(o\) to \(v\), and parallel \(g,t\)-edges from \(v\) to \(w\).

## Branched trefoil covers when the two fixed permutations agree

When \(k=g\), the action satisfies \(t^2=gtg\), with \(t\) acting as \(\tau\). This is the trefoil group, with braid generators \(t g^{-1},g\) satisfying the braid relation and with \(g\) a meridian. The presentation complex lifted on the sheets of an action orbit has vertices \(i\), arrows \(G_i:i\to gi, T_i:i\to\tau i\) and disks along the paths
\[
                  T_iT_{\tau i}=G_iT_{gi}G_{\tau gi}.
\]
Filling the lifted meridian slope gives the irregular branched trefoil cover corresponding to this orbit. Its fundamental group is obtained by capping every lifted \(G\)-cycle: one meridian lift per boundary torus suffices and the others on that torus are conjugate. The filled \(G\)-cycles form disjoint disks, each contractible to its own point. The resulting groupoid has vertices the \(g\)-cycles, arrows \(T_i:[i]\to[\tau i]\), and relations \(T_iT_{\tau i}=T_{gi}\). Identifying the remaining vertices within each action orbit adds one free generator per vertex beyond the first. With \(a_i=T_i^{-1}\) the relators are exactly \(a_{gi}=a_{\tau i}a_i\). Consequently \(Q\) is the free product of the fundamental groups of these branched covers with \(F_{c(g)-c(g,\tau)}\). In the single cyclic case \(\tau=g^2\), with \(g\) a full cycle, this recovers the cyclic Sieradski presentations of branched trefoil covers. [Cyclic Sieradski manifolds, Theorem 1.4 and introduction](https://msp.org/pjm/2016/284-1/pjm-v284-n1-p01-p.pdf)

## A graph map with three-edge paths

Put \(h=\tau g^{-1}\), so that \(\tau=hg\) and \(k=\tau h\tau^{-1}\). Let \(K\) be the bipartite incidence graph of the cycles of \(g,k\), and \(G\) the analogous graph of \(g,h\). In each graph direct each edge from its \(g\)-vertex to its other vertex and give it the slot name \(i\). Write \(E_i\) for the edges in \(G\). The map \(f:K\to G\) fixes the \(g\)-vertices, sends the \(k\)-vertex of \(i\) to the \(h\)-vertex of \(\tau^{-1}i\), and sends edge \(i\) to
\[
                 E_i E_{h^{-1}i}^{-1}E_{\tau^{-1}i}.
\]
The first turn is at a single \(h\)-vertex, and the next at a single \(g\)-vertex because \(\tau^{-1}=g^{-1}h^{-1}\). The vertex map is a bijection. Cone off \(K\) along \(f\), using one cone tip per component of \(G\). The spoke edges form a spanning forest since the vertex map is bijective. Collapsing them gives one generator \(x_i\) per edge and the relations \(x_i x_{h^{-1}i}^{-1}x_{\tau^{-1}i}=1\). At \(i=\tau j\) this says \(x_{gj}=x_jx_{\tau j}\), exactly the displayed group under \(x_i=a_i^{-1}\).

In particular if \(g,k\) are jointly transitive, both graphs are connected, with the same rank \(d-c(g)-c(k)+1\). The exact quotient is \(\pi_1G/\langle\!\langle f_*\pi_1K\rangle\!\rangle\). The source graph \(K\) has an actual plane drawing by using the two noncrossing partitions on opposite sides of the order circle. A transitive specified action of the subgroup \(L\) above, based at a slot with stabilizer \(P\), extends precisely via index-\(d\) subgroups \(H\le F(g,t)\) with \(H\cap L=P\). Indeed the cosets reached by \(L\) already number \([L:P]=d\), so fill the whole action and determine its based identification.

If the rank is zero the group condition is automatic. The rooted tree \(G\) with its cyclic orders \(g,h\) has at most \(C^d\) possibilities as an oriented map. Its rotations recover \(\tau=hg\) and \(k=\tau h\tau^{-1}\). One dart of the specified connected pair \(g,k\) fixes the alignment back to the original slots. Thus the tree sector has only exponentially many completions even before testing an additional sphere condition. The same counting argument applies if the ribbon map on \(G\) is planar and connected at higher rank.

## Injective cycle maps and normal generation

In the connected case write \(r=\operatorname{rank}\pi_1K=\operatorname{rank}\pi_1G\). If \(Q=1\), the image of \(f_*\) normally generates the target free group. In particular its image in the target abelianization has rank \(r\). The subgroup \(J=f_*\pi_1K\) is free of rank at least \(r\) by this abelianization, and at most \(r\) because it is generated by the images of a basis. A surjection between finitely generated free groups of equal rank is an isomorphism by Hopficity. Thus \(f_*\) is injective. A surjection onto the entire target also suffices for the sphere condition; the normal-generation test allows a proper image.

For example, on a free basis \(x_1,\ldots,x_r\), choose \(i\ne j\) and send
\[
                x_i\longmapsto x_i^2x_j^{-1}x_i^{-1},
                \qquad x_k\longmapsto x_k\quad(k\ne i).
\]
The image normally generates: killing the fixed generators reduces the displayed word to \(x_i\). The map is injective by the preceding equal-rank argument. Its image is proper: in the folded core described above, with \(t=x_i\) and \(g=x_j\), the \(t\)-edge from the base is not a loop. Attach the other fixed-generator loops at the base without any further folds. Compositions of these endomorphisms still have normally generating images; the normal closure of \(\varphi\psi(F_r)\) in \(\varphi(F_r)\) is \(\varphi(F_r)\), whose own image normally generates the ambient group. Realizing such maps with actual permutations and a counted inverse would be a separate construction.
