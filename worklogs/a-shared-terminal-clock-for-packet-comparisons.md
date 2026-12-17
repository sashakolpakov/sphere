# A shared terminal clock for packet comparisons

Let \(I\) be a set of size \(n\), let \(C\) be a full numerical cycle on \(I\), and let \(\rho,f\) be arbitrary permutations of \(I\). The following polygon table has linear size. Its group and the graph of turns at its numerical vertex have separate closed formulas. In particular several comparison systems can be applied to the same letters.

Use seven addresses \(a_i,b_i,c_i,d_i,L_i,l_i,X_i\) at each site. On these addresses take the permutation \(q\) with numerical cycles and private moves
\[
 a_i\longmapsto L_i\longmapsto X_i\longmapsto a_{Ci},
 \qquad (b_i\ c_i),\qquad d_i\longmapsto d_{fi},\qquad l_i\longmapsto l_i.
\]
Take the packet permutation \(r\) with pairs \((a_i,b_i),(c_i,d_i),(L_i,l_i)\) and the cycles of \(\rho\) on the \(X\)'s. There is a vertex \(A_U\) for each \(r\)-orbit \(U\). First use one vertex \(B\) on the other shore. Direct edges \(x_j:A_{[j]}\to B\) and \(h_U:A_U\to B\), where \([j]\) is the \(r\)-orbit of \(j\). For every address \(j\) attach one quadrilateral with boundary
\[
       x_{qj}\,x_j^{-1}\,x_{rj}\,h_{[qj]}^{-1}.
\]
For \(j=d_i\) exchange the two addresses in the middle, obtaining the literal word \(x_{d_{fi}}x_{c_i}^{-1}x_{d_i}h_{[d_{fi}]}^{-1}\). Finally split \(B\) according to the connected components of its vertex link. No other relators are imposed.

Write \(s=C\rho C^{-1}\). The split polygon table has group
\[
 \left\langle z_i\ (i\in I)\ \middle|\ z_{fi}=z_i^{-1},\quad
           \prod_{j\ \mathrm{around}\ U\ \mathrm{in}\ s\text{-order}} z_j=1
           \quad(U\text{ an orbit of }s)\right\rangle.                 \tag{1}
\]
The numerical link, with a fixed number of role marks, recovers a circular list of its sites and the two maps \(g=fs^{-1}\) and \(\widetilde g=f^{-1}s^{-1}\). In particular it recovers \(D=g\widetilde g^{-1}=f^2\). This leaves room for pairing equal cycles of \(D\) to take a square root. Recovering just the root and these two maps is a different operation from realizing the required plane rotations or making (1) cyclic.

## The two sets of turns

At \(A_U\) the link is a wheel. The rim is \(x_j\) in the order \(r\), and the center \(h_U\) joins once to each rim entry. This includes degree-two rims and loop rims. The flip at \(d_i\) keeps the same rim edges. The rotations in this wheel must agree at the shared directions with the choices made on the other shore.

At \(B\) one component has a cycle with positions
\[
                 x_{a_i},\quad x_{L_i},\quad x_{X_i},\quad x_{a_{Ci}}.
\]
Its consecutive turns occur in the three squares headed by \(a_i,L_i,X_i\), respectively. Here a square headed by \(j\) means the square in the rule for address \(j\). There is a separate component for each \(\rho\)-packet, consisting of a star from \(h_{[X_i]}\) to its \(x_{l_j}\)'s with a loop at each leaf. Its turns are contributed by the squares headed by \(L_j,l_j\).

The parts outside the numerical cycle in its component have the following adjacencies. In the list, the name of an ordinary address stands for its edge direction \(x\). The two \(b,c\) directions have two parallel edges.
\[
\begin{split}
 X_{\rho(i)} &\; -\; h_{[a_{Ci}]}\; -\; d_{Ci},\\
 d_i &\; -\; h_{[c_{fi}]}\; -\; a_{fi},\\
 d_i &\; -\; c_{f^{-1}i}\; -\; b_{f^{-1}i}\; -\; h_{[L_{f^{-1}i}]}\; -\; L_{f^{-1}i}.
\end{split}
\]
These paths are read directly at the corners between terms one and two and between terms three and four of the displayed quadrilaterals. If a station \(i\) contains \(X_{C^{-1}i},a_i,L_i\), the three legs at \(d_i\) therefore land at stations \(s(i), f(i), f^{-1}(i)\). Mark which leg is which and root the numerical circle. Starting at the first port and following the other two reads \(g,\widetilde g\) as asserted. This description also proves there are exactly \(1+c(\rho)\) components before splitting \(B\). The entire marked polygon table recovers \(q,r\) and its station addresses. Mark the roles of the corners in each quad, including the exchanged corners. They specify the maps \(j\mapsto qj\) and \(j\mapsto rj\); for a repeatedly incident edge one marks its occurrence. These finite decorations cost \(O(n)\) bits.

## Elimination in the split group

Take all the \(h\)'s and one \(X\)-edge per \(\rho\)-packet as a tree. Every ordinary \(A\)-vertex attaches directly to the numerical \(B\), while each core \(A\)-vertex attaches to the numerical \(B\) by its selected \(X\)-edge and to its private \(B\)-vertex by \(h\). Set the tree edges equal to one. For this calculation abbreviate \(x_j\) to \(j\). The short leaf gives \(L_i=1\), then \(l_i=X_i^{-1}\). The flipped long terminal and its three preceding squares give
\[
 c_i=d_i d_{fi},\qquad b_i=d_{fi},\qquad
 a_i=d_i^{-1},\qquad L_i=d_{fi}^{-1}d_i^{-1}.
\]
Thus \(d_{fi}=d_i^{-1}\). The core square says \(a_{Ci}=X_{\rho i}^{-1}X_i\), equivalently \(X_{\rho i}=X_i d_{Ci}\). Starting at the tree value \(X=1\) on each packet and eliminating all its other \(X\)'s leaves the single ordered product around that packet. Set \(z_i=d_i\) to obtain (1) by Tietze elimination. Identifying all split \(B\)-vertices first would instead retain one extra free \(X\) per packet.

For example with \(f=1\) and \(\rho\) a perfect matching the group is the free product of \(n/2\) copies of \(C_2\). The two rooted arms \(a_{Ci}^{-1}h_{[a_{Ci}]}\) at paired sites read the same involution. In this specialization the connected numerical link contains a path joining the respective circular positions for every pair, from the first and second legs above. The paths, after the marked numerical station intervals are contracted, have disjoint interiors for distinct pairs. In any plane table these chords form a planar graph together with its marked numerical cycle. There are at most exponentially many such rooted matchings, by encoding that plane graph with its marked cycle. Thus the involution equality in this direct specialization does not imply a lower bound for spheres.

## Independent comparisons on the same height letters

Take \(I\) in two banks with addresses \((i,p)\), \(1\le i\le k\), \(p\in\mathbb Z/t\). For a hidden permutation \(\sigma\) let \(f\) send \((L,i,p)\) to \((R,\sigma i,p)\) and \((R,\sigma i,p)\) to \((L,i,p+1)\). Take a visible \(g^{-1}\) which sends \((R,j,p)\) to \((R,Q_pj,p)\) and \((L,i,p+1)\) to \((L,P_pi,p)\). Define \(s=g^{-1}f\) and \(\rho=C^{-1}sC\). The height on a left address is one common letter \(u_i\) across every phase. The corresponding right height is \(u_i^{-1}\). Starting at a left address in phase \(p\), two \(s\)-steps give the permutation \(T_p=P_p\sigma^{-1}Q_p\sigma\) on its left indices. Formula (1) now reads
\[
 \left\langle u_1,\ldots,u_k\ \middle|\
   \prod_{i\ \mathrm{around}\ O\ \mathrm{in}\ T_p\text{-order}}
          u_i u_{\sigma^{-1}Q_p\sigma i}^{-1}=1
   \quad(p\in\mathbb Z/t,\ O\text{ a }T_p\text{-orbit})\right\rangle .
\]
All these relations hold in the same group at \(O(kt)\) polygon incidence cost. The rooted numerical star data \((g,D^{-1}g)\), with \(D=f^2\), are independent of \(\sigma\). Individual \(A\)-wheel rotations, including the rotations at the centers, still have to match the two-shore plane tests. A surface presentation for one phase alone is insufficient to infer the resulting group with several phases.

For any candidate that does admit compatible planar rotations, the [two-involution polygon construction](compiling-polygon-relators-to-two-red-involutions.md) supplies the native action and its inverse at linear cost. The numerical algebra above by itself asserts neither compatible rotations for arbitrary inputs nor a superexponential sphere inventory.

## A synchronized family on every opposite-parity matching

Let \(I=\mathbb Z/(2k)\) with numerical successor \(C\), where \(k\ge2\). Fix \(g=C\) and take for \(f\) any perfect matching of the even and odd sites. Put \(s=C^{-1}f\) and \(\rho=C^{-1}sC\). There are \(k!\) choices of the rooted matching, and the marked table recovers it from the terminal permutation \(q\) on its \(d\)-sites and the site registrations above.

All links have compatible plane rotations. Orient the numerical circle counterclockwise and draw the star based at station \(y\) inside on even \(y\) and outside on odd \(y\). Its ends are \(X\) at \(y\) and \(a,L\) at the next station. The intervals used by two stars on the same side are disjoint. Restore the parallel \(b,c\) edges on the third leg as a bigon.

Here is the rotation check at the two shores. At each ordinary direction \(x_j\) designate its three incident square positions as the first slot of the square headed by \(q^{-1}j\), the comparison occurrence in its own square, and the comparison occurrence in the square headed by \(r^{-1}j\), in that order. These are separate positions even if two squares agree. Use this cyclic order at odd sites and its reverse at even sites. In the numerical drawing this is the prescribed order at each circular direction. The successive \(b,c\) directions agree in bit and see the two parallel square labels in opposite order, as required for their bigon. At \(d_i\) the prescribed order reads the \(L,a,X\) legs, opposite the boundary order of a star drawn inside. Its first leg lands at \(s(i)\), of the same parity as \(i\), so it has the required bit. At the \(A\)-shore every rim has constant bit: this holds for the private pairs at a single index and for the core packets since \(\rho\) preserves parity. The wheel is planar by putting the spokes in reverse rim order at its center with the corresponding orientation. On the \(B\)-shore a center of degree greater than two is in a private star with a loop at each leaf. Any prescribed spoke order and either loop placement at each leaf are planar there.

The group (1) is the ordinary closed orientable surface group for the one-vertex map with rotation \(C^{-1}\) and edge involution \(f\). Its face cycles are \(s=C^{-1}f\); the letter at an opposite dart is the inverse. Its genus satisfies \(2G=k+1-c(C^{-1}f)\). The noncrossing matchings therefore give spheres. Positive genus gives a surface product after capping spherical boundaries, by the [surface-group argument for the packet product](a-surface-product-from-an-uncompared-packet-clock.md). In this case the sphere predicate within the whole matching stock is exactly noncrossing. The [checker](verify_shared_terminal_packet_clock.py) compares the actual link components and binary group with the formulas on every \((\rho,f)\) through five sites. It also checks the prescribed rotations for every opposite-parity matching through twelve sites.

## Pure positive comparison systems

There is also a choice of the same visible clock which produces positive words on both shores. Keep \(f\) and the phase addresses in the several-comparison construction. Send \((R,j,p)\) by \(g^{-1}\) to \((L,A_pj,p)\) and \((L,i,p+1)\) to \((R,B_pi,p)\). The permutation \(s=g^{-1}f\) preserves the bank and phase. If \(W(V)\) denotes one positive product of the \(u_i\) in each cycle of \(V\), the complete presentation (1) now has all the rows
\[
           W(A_p\sigma),\qquad W(B_p^{-1}\sigma),
                 \qquad p\in\mathbb Z/t.
\]
On the left bank the return is \(A_p\sigma\) with positive heights. On the right bank it is \(B_p\sigma^{-1}\) in the right index. Renaming by \(i=\sigma^{-1}j\) gives \(\sigma^{-1}B_p\) on the corresponding letters \(u_i^{-1}\). Inverting the word reverses the cycle and gives the stated second positive system. The two permutations per phase are freely prescribed at the level of this presentation. The common numerical chart constrains which prescriptions are physical.

One way to enforce the numerical chart is to mark each of its three-ended stars by a side of the numerical circle, with no crossing between stars on the same side. The star named \(y\) has ends at the \(X\)-port of \(y\), the \(a\)-port of \(gy\), and the \(L\)-port of \(D^{-1}gy\), in the station convention above. Let \(\epsilon(y)=+1\) for the inside and \(-1\) for the outside, and let \(w(y)=+1\) if those three distinct ports occur around the oriented numerical circle in the indicated order, otherwise \(-1\). The interleaving test and the following two sign tests are sufficient and necessary for compatible rotations of this wheel construction:
\[
     \epsilon(si)=\epsilon(i),\qquad
     \epsilon(g^{-1}i)=-w(si)\epsilon(si)\quad (i\in I).
\]
Indeed the core wheel requires the page signs on its \(X\)-directions to be equal. On the numerical circle the sign of the ordinary rotation at \(a_i\) is the page sign of the star landing there, \(\epsilon(g^{-1}i)\). The wheel on \(a_i,b_i\) transfers this rotation bit to \(b_i\). The parallel \(b_i,c_i\) bigon transfers the same bit to \(c_i\), where the two common labels have reversed order. The other wheel transfers it to \(d_i\). Its prescribed slot ordering is \(L,a,X\), whereas its three legs reach the ports of star \(si\) in oriented numerical order with sign \(w(si)\). This gives the second sign equation. The remaining \(L_i,l_i\) wheel transfers the sign at \(L_i\) to its private loop, where either sign can be realized. The center rotations of the core wheels are accepted by the private stars. These account for every occurrence. Conversely in any plane numerical link each connected star, with its bigon reduced, lies on one side of its simple numerical cycle, so its three-port orientation and these wheel signs are forced.
