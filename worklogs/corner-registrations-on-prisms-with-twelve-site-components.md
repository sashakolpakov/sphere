# Corner registrations on fixed prisms with twelve-site components

Take oriented \(a\)-triangles, an edge matching \(b\), and a triangle-pairing reversal \(p\). Number a corner by the side immediately preceding it in the forward \(a\)-order. Its matched corner is \(q=a^{-1}p\), and the corner order around a complementary region is \(F=ba\). On the six interleaved slots per vertex, the old and corner returns \(bp,b_2q\) read the **same signed face variables**. Here \(b_2\) joins corners by arcs in the complementary regions. Partial arcs ending in stubs contribute no relation on the resulting open alternating path, since the reversed traversal cancels its word. The cubic part may have several components; their outer regions can share one sphere with holes in the combined planar graph.

There is a short exact test before adding any corner arcs confined to individual \(F\)-cycles. View \(q\) as the edge involution and \(F\) as the vertex permutation of a map on the corners. Its face words are the old relations because \(Fq=bp\). Reverse darts have inverse labels. If this map is planar componentwise, there are group potentials \(h\) on its vertices with
\[
                   x(i)=h([i])^{-1}h([qi]).
\]
Indeed integrate the edge labels along paths, using the vanishing of all face words on a sphere. Any \(b_2\) preserving the \(F\)-cycles then gives only telescoping words in the old group. This applies to the [uniform one-face trivalent manifold prism](a-factorial-prism-registration-with-explicit-cyclic-and-trivial-quotients.md). The map there has \(n+2\) vertex cycles, \(3n\) edge cycles and \(2n\) face cycles in one component on \(6n\) sites. New corner arcs can supply independent laws on other prism sources.

## The two end circles and the square switches

Use any permutation \(R\) for the oriented order of the prisms, one prism per cycle, and any permutation \(\sigma\) of its indices as the registration of top triangle \(i\) with bottom triangle \(\sigma i\). Use phase zero, numbering sides so that the prism square at \(j\) has ordered corners
\[
                  T_{j,1},\ T_{Rj,0},\ B_{Rj,1},\ B_{j,0}.
\]
The other corners \(T_{i,2}, B_{i,2}\) are on the two end faces. Write \(U=\sigma R\) and assume \(\sigma^3=1\). Set \(d=U^{-2}\). The old original return from a top rung at \(\sigma t\) meets the next one at \(\sigma d t\), reading \(x_{\sigma t}x_{Rd t}^{-1}x_{dt}\). Upon cyclically moving the final letters, the exact complete old presentation has the relations
\[
              \prod_{t\text{ along a }d\text{-cycle}} L_t,
       \qquad L_t=x_t x_{\sigma t}x_{Rd t}^{-1}.
\]
The opposite traversals give inverse cyclic relations. Write also \(J_t=x_t x_{\sigma t}x_{Rt}^{-1}\).

Use the vertical pairing in a square for (first,fourth) and (second,third), the horizontal pairing for (first,second) and (third,fourth). At all vertical squares, end-site \(T_{i,2}\) reaches \(B_{i,2}\) with word \(W_i=x_i x_{\sigma i} x_{\sigma^2 i}\). Indeed it first goes to \(B_{\sigma i,0}\), then to \(T_{\sigma i,1}\), \(B_{\sigma^2i,1}\), \(T_{\sigma^2i,0}\), and \(B_{i,2}\). Even imposing every \(W_i=1\) leaves a surface-group quotient whenever the oriented map \((\sigma,U^{-1})\) has positive genus. In fact with \(y_t=x_{\sigma^2t}\), there is then one triangular boundary per \(\sigma\)-cycle; each \(L_t\) becomes \(y_t^{-1}y_{U^{-1}t}^{-1}\). Their old product traces one whole \(U\)-cycle for even length, twice for odd length. Impose each positive \(U\)-perimeter once. The \(\sigma,U\) positive boundaries make the opposite banks of an oriented two-dimensional polygon complex, with its vertices subsequently identified. Its vertex cycles are \(U^{-1}\sigma=R^{-1}\). One face of \(R\) therefore gives just the ordinary closed surface group.

A top-to-top path from \(T_{t,2}\) to \(T_{Rd t,2}\) occurs if square \(\sigma t\) is vertical and square \(U^{-1}t\) horizontal. Its exact word is \(L_t\). A bottom-to-bottom path from \(B_{\sigma^2t,2}\) to \(B_{\sigma Rt,2}\) occurs if square \(R^{-1}\sigma t\) is vertical and square \(t\) horizontal. Its word in that direction is the inverse of \(J_t\) up to cyclic rotation; for an open path the literal word is \(x_{\sigma t}^{-1} x_t^{-1}x_{Rt}\). A chord closing either path imposes the indicated word.

## A fixed template and an arbitrary hidden permutation

Take \(m\) divisible by three. Fix \(\tau\) with all cycles of length three and let \(\pi\) be an arbitrary permutation of the \(m\) indices. Use four physical indices \(A_i,B_i,C_i,D_i\) per \(i\); \(B_i\) here is an index role, distinct from the bottom-port notation. The two banks use identical indices. Set
\[
\begin{array}{ll}
   R(A_i)=C_i,& R(C_i)=D_{\tau^{-1}i},\\
   R(D_i)=B_i,& R(B_i)=A_i,\\
   \sigma(A_i)=C_i,&\sigma(C_i)=B_{\pi^{-1}i},\\
   \sigma(B_i)=A_{\pi i},&\sigma(D_i)=D_{\tau i}.
\end{array}
\]
Thus the prism template is fixed and consists of \(m/3\) disjoint prisms on twelve indices per bank. The cycles of \(U\) are \((A_{\pi i}, B_i,C_i,D_i)\). The cycles of \(\sigma\) include \((B_i,A_{\pi i},C_{\pi i})\) and the \(D\)-triples.

Every square \(A_j\) has the opposite middle corners \(T_{A_j,1},B_{C_j,1}\) paired by \(q\) itself. Draw this single diagonal and leave the two other corners as stubs. This gives a real unit \(a_j=1\), where \(a,b,c,d\) are now lower-case generator names indexed by the four roles. The original two \(d=U^{-2}\) cycles per \(U\)-square give, before imposing these units,
\[
 a_{\pi i}c_{\pi i}d_{\tau^{-1}i}^{-1}c_i b_{\pi^{-1}i}c_{\pi i}^{-1}=1,
 \qquad b_i a_{\pi i}b_i^{-1}d_i d_{\tau i} a_i^{-1}=1 .
\]
It follows by literal elimination that \(d_i=d_{\tau i}\), \(d_i^2=1\), and \(b_i=c_{\pi i}^{-1}d_{\pi i}\). The residual group at these units alone is \(F_m *(*_{1}^{m/3} C_2)\). In particular each still-unknown \(c_i\) is genuine.

Set squares \(D_i,B_i\) horizontal and squares \(C_i\) vertical. Take \(\pi\) a fixed-point-free involution (so \(6\mid m\)). To see the remaining transport on \(c_i\), further project the presentation by setting the \(d\)'s equal to one; this projection only supplies a necessary test unless those orders are also killed in the true group. The non-stub end paths are as follows.

* Both physical end banks have, for every \(j\), a path from \(A_j\) to \(D_{\tau^{-1}\pi j}\) reading \(c_j\) in that direction. The top path is \(L_{A_j}\), and the bottom one is the oppositely oriented path of the \(D_{\pi j}\) switch.
* The path from top \(C_j\) to bottom \(C_j\) reads \(c_j c_{\pi j}\). Prior to the \(d\)-projection its word is \(c_j d_{\pi j}c_{\pi j}\). It goes through two horizontal \(B\)-squares.
* The \(B\)-site end paths hit the stubs. The \(A\)-square units have already been used.

If the final corner circuits give \(c_j c_{\pi j}=1\) on the edges of \(\pi\), the remaining projected letters are the two directions of an edge of the cubic graph \(G\) whose nodes are \(\tau\)-cycles and whose edges are paired by \(\pi\). A further identification of all three outgoing edge letters at every node would give precisely \(C_2\) on a connected nonbipartite \(G\), by following signs between the nodes. The graph can have arbitrary edges before the final corner circuits are imposed.

There is a cost to obtaining these last identifications literally. Suppose the directly read circuits for the node equalities, after ignoring zero-labelled paths, use just the two distinct edges \(e,f\) involved, once each, in opposite directions out of the same node. The intervening zero transport must then go from the remote endpoint of \(e\) to that of \(f\). If it is carried by a bounded-degree planar graph \(S\) on the physical holes and fixed auxiliary ports, and all these walks have total length \(O(m)\), all such graphs \(G\) have exponential inventory. Record \(S\) as a rooted marked plane map, one initial directed edge of \(G\) by its two endpoints, and the local step numbers and lengths of the walks. Once one neighbour at a given node of \(G\) is known, walking in \(S\) recovers the other neighbours via the connected set of equalities there. Propagate over the connected \(G\). The at most three ports per hole and the association of walks to their local roles cost boundedly many bits per port. This bound holds if \(S\) was chosen from \(\pi\), and also with \(O(m)\) auxiliary edge splits. It does require that the zero transports live on the supplied planar graph; it does not cover additional hidden zero transports.

With constant role and bank markings, the original pairing already recovers the permutation \(\pi\) up to relabelling the \(\tau\)-cycles and their ports: the \(A,C\) roles recapture the fixed site names within a component, and \(\sigma(B_i)=A_{\pi i}\) reads the edge. Therefore for \(Z\) successful named instances a safe lower count is \(Z/(C^m(m/3)!)\). This allows an exterior chart depending on \(\pi\): mark the original ports at bounded cost per tetrahedron to erase the chart on decoding. At present the circuits giving those successes remain to be constructed.

The [checker](verify_twelve_site_corner_prisms.py) verifies the unprojected cyclic words and unit ports, and the projected signed open paths in both directions, on 250 full registrations through sixty square indices.

## The pinned squares leave one independent involution per prism

In the exact unit-and-stub pattern above the full group still surjects onto
\[
                             *_{H\in\mathrm{Cyc}(\tau)} C_2 .
\]
This applies even if the squares of types \(B_i,C_i,D_i\) use arbitrary local corner matchings, and regardless of the rotation or matching of the common exterior of selected end faces. Consequently the proposed \(c\)-only test cannot decide finiteness at these pinned squares once there are at least two components. The following calculation supplies the full-group obstruction.

Give each \(\tau\)-hole \(H\) its own free-product involution \(e_H\), abbreviating \(e_{[i]}=e_i\). Assign the original generators
\[
            a_i=1,\quad b_i=e_i e_{\pi i},\quad c_i=e_{\pi i},
            \quad d_i=e_i .
\]
They satisfy the two old words and the \(A\) units. For every corner on the top end of hole \(H\) assign potential 1, and on the bottom end assign \(e_H\). On the whole square \(B_i,C_i,D_i\) assign the constant potentials \(e_i,1,e_i\), respectively. The two middle corners of each \(A_i\) square, joined by the pin and by \(q\), both receive 1. Its two remaining corners terminate in stubs; give them the unique potentials extending the adjacent \(q\) arrow from the appropriate end face. In particular the corner \(B_{A_i,0}\) beside the top-end arrow has value \(e_{\pi i}e_i\) and the corner \(T_{C_i,0}\) beside the bottom-end arrow has value 1.

Every directed \(q\)-edge from a top triangle \(s\) to its bottom mate \(\sigma s\) now reads the assigned \(x_s=h_{\rm start}^{-1}h_{\rm end}\) on each of its three ports. For the middle ports this compares the square at \(s\) with the square at \(R^{-1}\sigma s\), or is the unit pin when \(s=A_i\). The other two ports compare a square and an end face, giving the same four listed values. Every internal cap stays on equal potentials, whatever its noncrossing pairing. If every exterior port is on top, their potentials likewise all equal 1. One can expose different end faces in different prisms: within a prism \(H\), right-multiply all its corner potentials by \(k_H\), the inverse of its chosen end-face potential. Replace each letter for a pair from component \(H\) to \(H'\) by \(k_H^{-1}x_s k_{H'}\). This conjugating modification still respects all old \(bp\)-returns because successive prism-edge steps remain in one component. The changed \(q\)-labels are again endpoint differences, and all exterior ports now have potential 1. The \(D_i\) letter still has value \(e_i\), as its two physical triangles lie in the same prism and \(k_{[i]}\) is 1 or \(e_i\). Thus all the corner returns telescope and the map remains onto the whole stated free product.

For the all-horizontal \(B,D\), vertical \(C\) pattern, this is also visible in the unprojected open words. Write \(v_j=c_jd_{\pi j}\). The top and bottom paths \(A_j\to D_{\tau^{-1}\pi j}\) have values \(v_j\) and \(d_jv_jd_{\pi j}\); the \(C_j\) through path has value \(v_jv_{\pi j}d_j\). Setting \(v_j=1\) gives exactly the boundary potentials above. Using fewer \(A\) units, or a different physical completion at their two unused corners, changes this calculation.
