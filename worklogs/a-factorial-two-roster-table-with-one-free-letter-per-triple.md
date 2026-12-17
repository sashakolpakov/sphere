# Two numerical lists with an arbitrary permutation of three-site packets

For every permutation \(\lambda\) of \(k\) objects there is a closed four-colour table on \(21k\) black sheets whose two lists recover \(\lambda\) using seven site roles and two list origins. The \(k!\) marked tables therefore give at least \(k!\exp(-O(k))\) unmarked triangulations on \(42k\) tetrahedra. Their native group is exactly \(F_k\). In particular this factorial count is for manifolds of growing first Betti number. The presentation identifies an individual generator and a nearby trivial edge at each paired packet.

## The three partitions and their rotations

Put \(m=3k\). The numerical successor \(S\) follows the stations
\[
           a_0,b_0,c_0,a_1,b_1,c_1,\ldots,a_{k-1},b_{k-1},c_{k-1}
\]
cyclically. Let \(p\) consist of the triples \((a_i,b_{\lambda i},c_{\lambda i})\), and let \(t\) exchange the first and last member of each such triple, fixing the middle. Put \(R=pSp^{-1}\) and \(\beta=t p^{-1}\). Then \(\beta\) exchanges each \(b_j,c_j\) and fixes every \(a_j\). Also \(p^{-1}t p=\beta\).

Use one site of each of seven roles at every station \(i\). In the following table each entry is the name of a *part* of the indicated row. The letters \(D_i,E_i\) here denote private parts of rows \(B,C\).

| Site | \(A\) | \(B\) | \(C\) |
| --- | --- | --- | --- |
| \(h_i^0\) | \(H_i\) | \(B_*\) | \(C_i\) |
| \(h_i^1\) | \(H_i\) | \(B_*\) | \(C_{S i}\) |
| \(k_i^0\) | \(K_i\) | \(B_i\) | \(C_*\) |
| \(k_i^1\) | \(K_i\) | \(B_{R i}\) | \(C_*\) |
| \(u_i\) | \(T_i\) | \(B_i\) | \(E_i\) |
| \(v_i\) | \(T_i\) | \(D_i\) | \(C_i\) |
| \(w_i\) | \(T_{t i}\) | \(D_i\) | \(E_{p i}\) |

There is a single fixed choice of the rotations relative to these indices. Each two-element part is a transposition. The three-element parts \(T_i,B_i,C_i\), respectively, read
\[
       (u_i,v_i,w_{t i}),\qquad (k^1_{R^{-1}i},k_i^0,u_i),
                  \qquad (h^1_{S^{-1}i},h_i^0,v_i).
\]
Around \(B_*\) concatenate \((h^1_{S^{-1}i},h_i^0)\) in increasing numerical order. Around \(C_*\) concatenate \((k^1_{p S^{-1}i},k^0_{p i})\) in the same increasing numerical order. The four colour matchings are \((1,A,B,C)\).

## The links

A pair map has the first and second row rotations in opposite senses. The \(BC\) graph has one component. Between its two hubs run parallel lanes
\[
                 B_* - C_i - D_i - E_{p i} - B_{p i} - C_* .
\]
The first and last lane edges each have two copies. The two hub orders put the lanes in corresponding blocks. At each doubled end the adjacent pair in the hub block has the same successor in its three-element row, giving a digon. Suppress the digons and subdividing vertices to get the plane dipole.

In \(AB\) one component consists of the \(B_*\) hub and the \(H_i\) bigons. Their two flags are adjacent at the hub. In the other component the \(B_i\) form the \(R\)-cycle, through the degree-two \(K_i\). All \(B_i\) have their \(T_i\) branch on the same side. The remaining paths connect \(T_i\) to \(T_{t i}\) via \(D_i\). A fixed point gives a loop, and each transposition gives two parallel paths whose stations are consecutive in the \(R\)-list since \(p^{-1}t p=\beta\). These disjoint loops and bigons fit on that side of the cycle. On the two ends of a bigon the normalized orders (branch, outgoing path, incoming path) agree, as required because the designated paths exchange ends. In \(AC\) the roles exchange. The rim is the numerical \(S\)-cycle on \(C_i\), and the paths via \(E_i\) join \(T_i,T_{\beta i}\). Again the bigons have adjacent stations. The normalized orders now have the reverse common sense, since the branch occupies \(v_i\) rather than \(u_i\).

For the fourth link use the orbits of \((A^{-1}B,A^{-1}C)\). The \(h^1\) sites form one orbit and the \(k^1\) sites form one orbit, directly from the hub orders. All remaining sites lie in a third orbit. In fact \(h_i^0\) joins \(u_i\), which joins \(v_{\beta i}\), while \(v_j\) joins \(h^0_{S^{-1}j}\). Thus the \(h^0\) orbit relation includes \(S^{-1}\beta\), which cycles together every \(a_i,c_i\) and fixes each \(b_i\). It also includes \(S^{-1}t S\), since \(v_j\) joins \(v_{t j}\). This connects each \(b_i=S^{-1}c_i\) to a site of type \(c\). Every \(k^0\) joins a \(u\) site and every \(w\) joins a \(k^0\) site. This exhausts the sheets.

The other links have \(2+2+1=5\) components. Their three planar Euler formulas, the \(7m+2\) pure row parts and the degree \(7m\) give \(7m+6\) mixed circle components in total. Thus the fourth link's three connected orientable surfaces have total Euler characteristic six. All are spheres.

## The actual words and the inverse

Use the [triangle complex of the three partitions](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md). Its six-return group is the group of the true triples in the table, with uniform cyclic triangle words \(ABC\) and a spanning tree gauged to one. There are five material vertices. The four edges \(B_*, C_*, B_0,C_0\) from the respective \(AB,CA\) components to the one \(BC\) vertex form such a tree; the subscript zero here means the first numerical station. The two \(h\) rows imply \(C_i=C_{S i}\), hence all \(C_i,H_i\) are one. The two \(k\) rows similarly kill all \(B_i,K_i\). Write \(X_i\) for the value of \(T_i\). The \(u,v\) rows give \(D_i=E_i=X_i^{-1}\). The remaining equations are precisely
\[
                       X_{t j}=X_{p j}X_j .
\]
For \((a,b,c)=(a_i,b_{\lambda i},c_{\lambda i})\) these read
\[
          X_c=X_bX_a,\qquad X_b=X_cX_b,\qquad X_a=X_aX_c .
\]
Thus \(X_c=1\) and \(X_b=X_a^{-1}\), and the disjoint triples each leave one freely independent \(X_a\).

With the seven site roles, the \(C_i,H_i\) part incidences give the directed \(S\)-list. The \(B_i,K_i\) give the directed \(R\)-list. Each \(T_i\) matches its station in the two lists via \(u_i,v_i\). Start the first at numerical zero and the second at \(p(0)\). The station at position \(i\) of the second has numerical name \(p(i)\). These data recover \(\lambda\) by reading \(p(a_i)\). The two origins have polynomial cost, the seven site roles have exponential cost, and naming colours and shores costs at most 48.

The [verifier](verify_split_station_two_roster_tables.py) constructs the literal permutation rows and computes Euler characteristic separately in every component of all four links. It also checks the simplified fundamental group directly in Regina on every order through four packets.
