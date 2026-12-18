# Removing every idle sheet in the two-word coset test

In the [quartic coset actions of \(C_4*S_3\)](one-quartic-permutation-on-a-fixed-dihedral-schreier-cycle.md), every \(\langle B,C\rangle\)-orbit is a digon or a hexagon. All digons can be discarded. The first permutation of the reduced action may have arbitrary cycle lengths. Each connected component of the reduction of a successful action already gives a sphere.

Start with any connected \((I,A,B,C)\) where \(B,C\) are fixed-point-free involutions, \((BC)^3=1\), and \((I,A,C)\) is planar on each component. Use right-to-left permutation composition. Let \(D\) contain the \(6t\) sheets in hexagons and suppose \(t>0\). Elsewhere \(B=C\). Record the following active data up to simultaneous renaming:

* the matchings \(B,C\) on \(D\);
* the first-return permutation \(P\) of \(A^{-1}C\) on \(D\);
* the partition of \(D\) by the original \(\langle A,C\rangle\)-components.

If \(M_t\) counts pairwise nonisomorphic successful active data then \(M_t\le48\sum_{j\le16t-4}S_j\). Thus unbounded \(\log M_t/t\) proves the superexponential lower bound regardless of the number of idle sheets in the original construction.

## One word on \(3t\) edges

Work in \(C_\infty*S_3\) on \(a\) and \(b,c\). Individual \(a\)-returns kill the vertex stabilizers in the cyclic factor. In the \(S_3\)-factor the \(bc\)-returns kill the digon stabilizers and the hexagon stabilizers are trivial. The quotient of the point stabilizer is the fundamental group of the graph \(X\) with vertices the \(A\)- and \(\langle B,C\rangle\)-orbits and an edge per sheet. This follows by collapsing a spanning tree in the subgroup graph of groups. Only the \(a^{-1}c\) and \(a^{-1}b\) returns remain.

Split each hexagon vertex of \(X\) into its three \(C\)-edge vertices. Capping the \(a^{-1}c\) walks fills the faces of the corresponding permutation maps, giving one simply connected complex per old \(\langle A,C\rangle\)-component by planarity. Model the three vertex identifications at a hexagon by three intervals to a common new vertex, whose contraction performs the identification. Van Kampen leaves a graph \(\Lambda\) with one vertex per old component, one per hexagon and one arm per active \(C\)-edge. Each old component meets \(D\) by connectedness. With \(u\) old components the free rank is \(2t-u+1\).

Set \(K=(CB)|_D\). The first return of \(A^{-1}B=(A^{-1}C)(CB)\) to \(D\) is \(PK\). Orient the arms from the old components to the hexagons. For each cycle of \(PK\), read at \(i\) the positive arm of the \(C\)-edge of \(i\) followed by the inverse arm of the \(C\)-edge of \(Bi\). The \(B\)-move passes between these edges. The path from \(Ki\) to \(PKi\) stays within the old component reached. All intervening idle steps and all circuits missing \(D\) read the identity. Thus the filled stabilizer is precisely \(\pi_1(\Lambda)\) modulo these words, with a total of \(12t\) arm occurrences. In particular the active data determine the nonabelian quotient.

## The free product after discarding the digons

The dual map on each old component has vertex rotation \(Z=A^{-1}C\) and edge pairing \(C\). Its face permutation \(ZC=A^{-1}\) gives the same Euler characteristic as the original marginal. Deleting all idle edges gives the planar permutation map \((P,C|_D)\), since a vertex rotation after deletion is its first return to the retained darts. Let \(r\) be its total number of components and \(z\) the number of orbits of \(\langle P,B|_D,C|_D\rangle\). Each orbit in the latter partition contains at least one entire hexagon, so \(z\le t\).

Split each old component vertex in \(\Lambda\) into those of its \(r\) planar fragments. The resulting incidence graph has \(z\) components. Every \(PK\)-word still lifts to a closed walk: within a step, \(Bi\) and \(PKi=P(CBi)\) lie in the same fragment. On each of the \(z\) components form the compact table
\[
             (I,\widehat A,B|_D,C|_D),\qquad \widehat A=(C|_D)P^{-1}
\]
restricted to that orbit. Its marginal is planar by the dual deletion just proved. Applying the arm formula to it gives its filled stabilizer \(G_j\). To restore the old vertex identifications, adjoin one vertex for each old component together with one interval for each of its fragments, then contract these stars. Its graph of spaces has \(z+u\) vertices, \(r\) edges, trivial edge groups and connected total graph. Hence the original filled stabilizer has the exact decomposition
\[
                         (*_{j=1}^{z}G_j)*F_{r-u-z+1}.
\]
It is trivial precisely when all compact components succeed and \(r-u=z-1\). This condition is effective without constructing any idle part. In particular all \(z\) compact components of a success are spheres, on a total of **\(12t\) tetrahedra**, with a regular \(S_3\) action on every block of six sheets.

## Keeping the entire active registration in one output

The partition into old components can be recovered in a single connected output as follows. In each old component, consider the embedded dual map with the active edges marked. Take a spanning forest rooted at all vertices incident to active edges, with one such root per tree. A simultaneous search finds this forest using only idle edges. Contract the trees. At their roots the cyclic order of the active darts is unchanged, as every contracted nonroot vertex has only idle darts. Every vertex of the resulting map now meets an active edge. Keep a forest of idle edges connecting its active fragments, and delete all other idle edges. This is a planar minor with the same \(P\) on the active darts and precisely the original component partition. The number of retained edges is \(3t+r-u\), including \(r-u\) idle edges.

With \(C'\) its dart pairing, \(Z'\) its vertex rotation, set \(A'=C'(Z')^{-1}\). On the active darts keep \(B\), and on the remaining darts set \(B'=C'\). The table is connected by the connected incidence graph \(\Lambda\), and the arm formula gives the original filled stabilizer. From it one recovers \(D\) as the support of \(B'C'\), the first return of \((A')^{-1}C'\) and its old-component partition. For a success \(r-u=z-1\le t-1\). Thus this one output has \(4(3t+r-u)\le16t-4\) tetrahedra, with at most 48 colour and shore readings in an unmarked sphere. This proves the stated bound on \(M_t\). [Native group criterion](sphere-tables-from-peripheral-quotients-of-four-corner-covers.md)

For the named quartic count one also obtains \(U_{k,t}\le e^{O(k)}\sum_{n\le16t-4}S_n\) for \(t>0\). Fix a colouring of the compressed output and order its marginal components by any one traversal of the connected table. Describe each original connected dual plane map in that order, marking for each edge whether it is active, contracted, retained or deleted. Lists of such rooted maps on a total of \(2k\) edges have exponential inventory, by encoding a plane spanning tree and the noncrossingly paired remaining darts and summing over size compositions. Each described map determines its connected planar minor. Identifying that minor with its counterpart in the supplied output costs at most one dart image per component, hence \(e^{O(k)}\) overall. This step retains the registration even when several disconnected active submaps are identical. Now \(B\) is prescribed on active darts and equals \(C\) elsewhere. At most \(4k\) origins restore the numerical names. For \(t=0\), all choices come from a single planar \((A,C)\)-map and already have exponential inventory.

## Counting the pure actions of one fixed mother

On \(6t\) named sheets fix \(t\) copies of the regular action of \(S_3=\langle b,c\rangle\), with images \(B,C\). Let \(V_t\) count the permutations \(A\) giving a transitive \(C_\infty*S_3\)-action with trivial six-return stabilizer quotient. Let \(\overline V_t\) count these up to simultaneous conjugacy. The centralizer of the prescribed \(S_3\)-action is \(S_3\wr S_t\) of order \(6^t t!\). The automorphisms of a transitive action act freely on sheets. Hence
\[
       \frac{V_t}{6^t t!}\le\overline V_t\le6t\frac{V_t}{6^t t!}.
\]
One also has
\[
                   S_N\le\overline V_{2N},\qquad
                   \overline V_t\le48S_{12t}.
\]
For the first inequality take rank 3 as reference on \(12N\) positive flags, rank 2 as \(A\), and ranks 0,1 as \(B,C\). The latter two rank involutions commute with rank 3 before reference contraction, and their comparisons with rank 3 are fixed-point-free involutions. Their product compares ranks 0 and 1 and consists entirely of triples. Thus there are \(2N\) regular \(S_3\)-blocks. The ordered flag table determines the input. Conversely each connected success gives a sphere with \(12t\) tetrahedra and at most 48 colour and shore readings. [Rank-flag permutations and inverse](verify_flag_origami_realization.py)

Unbounded \(\log(V_t/(6^t t!))/t\) is equivalent to the sphere lower bound. The deletion and free-product formula explain how to reach these actions from a construction with arbitrarily many idle sheets, and which distinctions survive that operation.

## A single successful pure action on exactly \(6t\) sheets

Start with the \(z\) successful pure components. Their incidence graph with the \(u\) old marginal components has one edge per fragment and is a tree since \(r=z+u-1\). For each old marginal component choose one \(P\)-cycle per fragment and a starting dart on it. Concatenate these cycles, read from their starts, into one \(P'\)-cycle in a chosen fragment order. Every binary concatenation joins distinct current pure components, since the incidence graph was a tree. The marginal operation is a vertex sum of disjoint planar maps, preserving planarity.

Write one such concatenation as \(P'=P(x\,y)\) for darts in the two cycles. The two incidence graphs \(\Lambda\) now meet at the merged marginal node. The last-return permutation \(P'K=PK(K^{-1}x\,K^{-1}y)\) merges one return from either component, leaving all other returns unchanged. In each successful input the removed \(a^{-1}b\) return was redundant: its \((I,A,B)\)-marginal is planar and omitting the interior of one face leaves that component simply connected. Equivalently, fill the individual \(A,B\) cycles, take a spanning tree in their incidence graph, and use the dual spanning tree rooted at the omitted face to eliminate one remaining edge letter per leaf. Consequently the unchanged returns already kill the free product at the merged node. Adding the new return preserves triviality. Induction gives a connected success \((I,(C|_D)(P')^{-1},B|_D,C|_D)\).

Mark the start of every concatenated segment. Splitting each marked cycle at those starts and closing its segments recovers \(P\); the joined marginal components give the old grouping. With at most \(2^{6t}\) choices of marks this yields \(M_t\le48\,2^{6t}S_{12t}\).

For the full quartic inventory choose the fragment order within each old component by first appearance in a rooted traversal of its original dual plane map. The joined cycle records that order up to the initial segment. Describe the original rooted planar maps with active darts marked in the order of their corresponding joined marginal components. In each component choose an initial segment and identify each fragment with its recorded counterpart using one dart image. The product of these choices is \(e^{O(k)}\) since the fragment sizes sum to \(6t\le4k\). This recovers even isomorphic fragments without a permutation of their names. Hence \(U_{k,t}\le e^{O(k)}S_{12t}\) for \(t>0\).

[Signed group checks on tree identifications, cycle identifications and pure joins](verify_active_hexagon_compression.py)
