# A signed group presentation for two jointly chosen block transports

Fix a tree rotation pair \(R,V\) on \(p\) sites. An edge of its incidence tree joins an \(R\)-cycle to a \(V\)-cycle, so \(c(R)+c(V)=p+1\). In the [two-block model](two-return-stars-in-one-imprimitive-parent-suffice.md) let \(A,B\) be the arbitrary transports on the old and new blocks. Use the first alternating return as a coordinate
\[
                 Q=AVB,\qquad B=V^{-1}A^{-1}Q .
\]
Thus \(A,Q\) vary independently. The output uses \(4p\) tetrahedra. Its black shore is always a tree. If the white shore must also be a tree, impose the usual one-face condition on \(R,AVA^{-1}\).

For \(P=A,Q\) let \(o_P\) be the number of orbits of \(\langle P,R\rangle\). For a sphere it is necessary that
\[
            c(P)+c(R)+c(PR^{-1})=p+2o_P .                         \tag{1}
\]
For \(A\) this is the Euler test for the old 023 links. For \(Q\) it is the test for the 012 links. Those links have the rows \(R',T'V',1\), where \(R'=(R,1)\) and \(T'V'\) alternates the two layers, returning by \(Q\) to the old layer. Each new site is a red leaf. Removing the leaves preserves the surfaces and gives rotations \(R,Q^{-1}\). This identifies (1) even when the links have several components.

Write \(r(i)\) for the \(R\)-cycle at \(i\). Assume (1) for both \(P\). Introduce one potential \(x_r\) for each \(R\)-cycle and set one equal to 1 in each \(\langle A,R\rangle\) orbit. Independently introduce \(t_r\), setting one equal to 1 in each \(\langle Q,R\rangle\) orbit. There are \(2c(R)-o_A-o_Q\) remaining generators. For each cycle of \(B\), read in its order the following signed word segments and use their product as one relator:
\[
       t_{r(i)}^{-1} t_{r(Qi)}
       \ x_{r(Qi)}^{-1} x_{r(A^{-1}Qi)} .                           \tag{2}
\]
The resulting group is the actual fundamental group of the truncated triangulation. In particular (1) and triviality of (2) are necessary and sufficient for a sphere. On a given site, (2) only records the two steps \(i\to Qi\to A^{-1}Qi\) between \(R\)-cycles, in the two different sets of potentials.

## Changing to walk order

The [independent red-star elimination](one-cycle-family-in-two-sets-of-red-star-potentials.md) gives normalized red potentials \(x_r,z_r\) and the site letter \(J_i I_i\), where
\[
            I_i=x_{r(i)}^{-1}z_{r(i)}^{-1},\qquad
            J_i=z_{r(AVi)}x_{r(Vi)}.
\]
In a cyclic \(B\)-word this can equally be read as \(I_i J_{Bi}\), up to a cyclic change of the full relator. In a \(Q,R\) orbit with reference \(r_0\) set \(t_r=x_{r_0}^{-1}z_rx_r\). This reversible substitution gives \(t_{r_0}=1\), and \(I_i J_{Bi}\) becomes (2) since \(Q=AVB\).

## An exact cost for co-varying the two transports

For \(P=A,Q\), the incidence graph with vertices its \(P\)-cycles and the \(R\)-cycles has \(p\) edges and cycle rank
\[
                       h_P=p-c(P)-c(R)+o_P .
\]
Put \(H=h_A+h_Q\). Start with independent letters for the first and second step in (2), subject only to one polygon relator around each \(Q\)-cycle and each \(A^{-1}\)-cycle, respectively. To obtain the actual potentials it suffices to add exactly \(H\) specified relators (some may become redundant in the final presentation). For each orbit of \(P,R\), draw the graph on \(R\)-vertices with one step for each site and fill the polygon for each \(P\)-cycle. The stars of these polygons deformation retract to stars in the incidence graph, retaining their marked \(R\)-vertices. Equivalently replace the polygon boundary by its paths to a centre before identifying equal marked vertices. Its fundamental group has rank \(h_P\). Add one loop for each edge outside a spanning forest of this incidence graph. All paths between the same two \(R\)-vertices then agree, giving exactly the corresponding step potentials in (2).

Before these additional loops are killed the two pure polygon families and the mixed \(B\)-polygons, oriented oppositely, glue to disjoint closed oriented surfaces. They have \(2p\) edges, \(c(A)+c(Q)+c(B)\) faces and \(c(V)\) vertices. In detail write the two independent letters as \(u_i,v_{Qi}\) in a \(B\)-word. The \(Q\)-polygons identify the head of \(u_i\) with the tail of \(u_{Qi}\). The \(A^{-1}\)-polygons then identify the tail of \(u_{Bi}\) with that of \(u_{A^{-1}Qi}\). Since \(A^{-1}Q=VB\), the vertex labels are exactly the \(V\)-cycles. Component count \(o\) equals the number of joint \(A,Q,B\)-orbits. Identifying all vertices in the presentation gives the free product of these surface groups and a free group of rank \(c(V)-o\).

Write \(|P|=p-c(P)\) and let \(g\) be the sum of the surface genera. Euler characteristic gives
\[
        |A|+|Q|+|B|-|V|=2g+2(c(V)-o).
\]
The intermediate group has first Betti number \(2g+c(V)-o\). Each extra loop reduces it by at most one. Thus a sphere requires
\[
           2g+c(V)-o\le H,\qquad |A|+|Q|+|B|-|V|\le2H.              \tag{3}
\]
Both transports may vary in this assertion. If both incidence graphs are forests, spherehood is **exactly** transposition-length additivity for \(A^{-1}QB^{-1}=V\). Then \(H=0\), and conversely equality of the lengths forces \(g=0\) and \(c(V)=o\), giving triviality before any extra relations.

Uniformly for each fixed tree, the number of sphere pairs with \(H\le s\) is at most \(\exp(O(p))(4s)!\). Choose once a permutation \(L\) of transposition length \(c(V)-1\) joining the cycles of \(V\) so \(F=VL\) is a full cycle. The three factors \(A^{-1},Q,B^{-1}L\) multiply to \(F\), with transposition-length excess at most \(2s\) by (3). The corresponding connected three-coloured constellation has one face and genus at most \(s\). One may use \(p\) extra vertices with three cyclically ordered half-edges, linking the three factors at each site. Then the three rotation systems have those factors as vertex rotations in order (or all inverted with reverse order), and following the face through the three colours reads their product. A plane spanning tree uses \(O(p)\) bits. Restore the \(4g\) omitted edge ends in its corners by unary counts and their pairing, then the bounded vertex and edge colours. The full face fixes the site labels once a root site is chosen. The resulting code uses \(\exp(O(p))(4s)!\) possibilities and recovers both \(A,Q\). Consequently a rate \(\exp(p f(p))\) with \(f(p)\to\infty\) requires examples with \(H=\Omega(p f(p)/\log p)\), allowing simultaneous variation of all cycle orders on the first and second blocks.

## Two exact diagonal families

When \(Q=1\), \(B=(AV)^{-1}\). The first alternating positive family has return one and identifies each new letter at \(Bi\) with the inverse old letter at \(i\). In the other alternating family the return is \(R^{-1}\), giving consecutive terms \(a_i a_{R^{-1}i}^{-1}\) which telescope. The remaining families are \(A,AR^{-1},AV\) in the old letters, since inverting the \(B\)-words reverses both letters and cycle order. The 013 link is connected: on the old sheets it can use \(A^{-1}R,V,B\) and these generate \(A,R,V\). Its Euler characteristic is \(c(AR^{-1})+c(AV)+1-p\). Hence spherehood requires \(c(AR^{-1})+c(AV)=p+1\). At equality the last two positive families alone give a one-vertex genus-zero surface presentation because their relative product is \(RV\), a full cycle. Exactly \(\operatorname{Cat}_p\) choices of \(A\) work; this is the two-factor minimal-factorization count for the full cycle \(RV\). This diagonal count allows the white shore to vary freely.

When \(Q=A\), killing all new letters in the original presentation leaves the two positive families \(W(A),W(AR^{-1})\). Their surface presentation with vertices identified is trivial exactly when \(A\) is geodesic from the identity to \(R\), equivalently its restriction to each \(R\)-cycle is independently noncrossing in that cycle order. Conversely when \(A,Q\) are **any two** such geodesic permutations, (1) holds and the presentations (2) have zero generators. Thus every one of the
\[
                     \left(\prod_{D\text{ cycle of }R}
                                  \operatorname{Cat}_{|D|}\right)^2
\]
ordered pairs in this rectangular family gives a sphere, including the full diagonal count \(\prod_D\operatorname{Cat}_{|D|}\) with \(Q=A\). The black and white shores are trees throughout the rectangle: \(A\) preserves each \(R\)-star, so the old white incidence graph is obtained by matching its slots to the same blue stars as in the black tree. Both independent permutations remain visible on a rigid black template via \(A,B\).

The [verifier](verify_two_adaptive_block_transports.py) compares the signed group’s abelianization with native triangulation homology whenever (1) holds, and tests all sphere verdicts at four fixed templates with 3, 4, 4 and 5 sites. Their raw pair counts are 36, 576, 576 and 14,400; their sphere counts are 18, 152, 155 and 880. With option `--crossing-pairs` it tests every one of the 352,800 pairs consisting of an arbitrary seven-site first-layer permutation and one of the 70 products of two disjoint crossing triples on the [earlier fixed template](crossing-triples-above-a-seven-site-sphere.md). Of these, 200,982 passed both tests (1) and none gave spheres. This includes arbitrary first-layer topology and all white shores. The [overlap theorem](where-the-two-planar-transports-must-overlap.md) gives further necessary and sometimes sufficient conditions on these same data.
