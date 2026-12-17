# One return over a fixed Klein chart and a fixed tetrahedral chart

Fix \(k\) and \(d=12k\). On \(d\) named sheets fix \(u,x\) as \(k\) regular copies of the tetrahedral group \(A_4\), with \(u\) a double transposition and \(x\) a 3-cycle. Vary an involution \(v\) commuting with \(u\), requiring every \(\langle u,v\rangle\)-orbit to be a regular Klein four-set. There are exactly \((6k)!/(3k)!\) named candidates. Use left actions. The mother is
\[
 \Gamma=\langle u,v,x\mid u^2=v^2=(uv)^2=x^3=(ux)^3=1\rangle
        =V_4*_{\langle u\rangle}A_4 .
\]
For a transitive candidate let \(H\) be a sheet stabilizer. Let \(P_k\) be the probability over **all** named candidates of transitivity and of the based first returns of **one word** \(vx\) normally generating \(H\) inside \(H\). An exponential bound for all unmarked sphere triangulations is equivalent to
\[
                        P_k\le k^{-2k}e^{O(k)} .
\]
An unbounded logarithmic rate for spheres is equivalent to unbounded \(\log(k^{2k}P_k)/k\) on a subsequence. Both local actions are prescribed. In the exact natural symmetric conjugator sum a single conjugated permutation of order three and a marked sheet determine the candidate up to \(12k\) choices.

## The actual relators and counting measure

For the four-colour table \(1,u,v,x\), five differences are \(u,v,uv,x,u^{-1}x\) up to inversion or a cyclic change of base. Their cycles all have lengths \(2,2,2,3,3\), respectively. Their based first returns are exactly the lifts of the five mother relators. Taking every sheet as base and transporting to the root gives all free-mother conjugates of the relators, up to conjugation inside its point stabilizer. Quotienting by them leaves \(H\) in the amalgam. Only the \(vx\) returns remain. For the tetrahedral factor, the three conjugates of \(u\) under \(x\) are involutions with product one by \((ux)^3=1\). They generate a group of order at most four. The ordinary double transposition and 3-cycle in \(A_4\) attain the resulting bound twelve. A transitive twelve-sheet action of this factor is consequently its named regular action.

The stabilizer acts freely on the amalgam tree because each finite vertex group acts regularly on its sheet orbits. The quotient graph has \(3k\) Klein vertices, \(k\) tetrahedral vertices and \(6k\) edges, one per \(u\)-pair. Suppressing its bivalent Klein vertices gives a six-regular multigraph on \(k\) vertices. In particular \(H=F_{2k+1}\). Pair the two \(u\)-ports of each Klein orbit into a graph edge. From sheet \(i\), move by \(x\) inside its tetrahedral vertex, then cross the edge departing at the port of \(xi\). Reading these edges along a \(vx\)-cycle and contracting a spanning tree gives its return relator. The [six-return criterion](fixed-closed-manifold-groups-in-the-six-return-count.md) identifies triviality of the filled group with spherehood, including candidates not initially known to have planar links.

Match the \(6k\) two-sheet ports and choose one of the two equivariant identifications per matched pair. This enumerates \(v\) once each. The simultaneous centralizer of \(u,x\) is \(J=A_4\wr S_k\) of order \(12^k k!\). Marking a source sheet has trivial stabilizer on a transitive table. The number of successful source-marked isomorphism classes is therefore exactly
\[
          L_k=12k\,\frac{(6k)!}{(3k)!\,12^k k!}\,P_k . \tag{1}
\]
Each successful unmarked coloured table gives between one and \(12k\) marked classes. The logarithm of the factorial quotient in (1) is \(2k\log k+O(k)\).

## Why the restricted sum contains every sphere

In each abstract input tetrahedron take the four corner cubes. The cube at \(i\) has vertices the faces containing \(i\), represented by bit sets on the other three corners. Grouping the barycentric flags by their first vertex gives these cubes compatibly on the original paired faces. Colour cube vertices by parity of face cardinality. Cone the square sides of each cube to its centre. Across each square combine the two square pyramids into an octahedron, then cone its eight triangles to a private centre. Its tips, the two cube centres, have a third colour. For boundary identifications one works on the separate abstract sides before forming the quotient. This subdivides the same face-glued space. An \(n\)-tetrahedron input gives \(k=4n\) cubes, \(3k\) octahedral cells and \(24k\) output tetrahedra.

A chamber flag is a cube, square side and square edge. Two moves \(a,b\) change the edge in the square while retaining respectively its odd and even endpoint. A move \(t\) changes cube across the square. A move \(s\) changes square at the given edge inside the cube. The oriented chambers are bipartite. Identify the white shore using \(a\), and set \(u=ab,v=at,x=as\) on the black shore. The three independent flips \(a,b,t\) act regularly on the eight flags of an abstract square, so their even subgroup gives the regular Klein action on four black flags. In a cube, \(a,b,s\) are transitive on 24 flags. The permutations \(as\) and \(bs\) rotate through the three edges at an odd and an even vertex respectively. Thus \(x,ux=bs\) have order three, and the transitive even action on twelve flags is regular tetrahedral.

The coloured table recovers each cube from an \(a,b,s\)-orbit and each square side inside it from an \(a,b\)-orbit. Cube edges come from \(s\)-pairs and vertices from \((a,s)\)- and \((b,s)\)-orbits. Record which square sides were inside old tetrahedra, costing at most \(6k\) bits. Joining cubes through those sides recovers disjoint four-cube complete graphs, one per old tetrahedron. Their four cubes are its four corners. At cube \(i\) the external side for the face omitting \(j\) is opposite the internal side to cube \(j\). Its \(t\)-partners determine the receiving tetrahedron and the image of \(i\). Doing this at the three corners of an old face recovers its entire gluing, including self-pairings. Hence
\[
                  S_n\le 2^{24n}L_{4n},\qquad
                  L_k\le 48(12k)\,S_{24k}.
\]
For the second inequality a connected unmarked output admits at most 48 choices of colours and shore followed by \(12k\) source choices. With (1) these give the two growth equivalences. The [earlier octahedral transfer](linear-octahedral-transfer-for-balanced-sphere-tables.md) prescribed the Klein chart. The corner-cube construction prescribes its transverse tetrahedral chart as well.

## The exact symmetric sum on one named conjugate

Adjoin a sheet \(e\) fixed by \(Y=(u,x)\). Mark an ordinary source \(i\) and insert \(e\) into the \(v\)-arrow leaving \(i\). With \(v\) extended to fix \(e\), the third permutation is \(z=v(i\,e)\). This elementary insertion on the \(v\)-matching preserves the manifold. Removing it recovers \(v\) and the mark \(i=z^{-1}e\). [Elementary insertion and inverse](one-marked-sheet-and-one-conjugated-matching.md)

Every connected promoted table has full symmetric image. The affected Klein component is now a connected five-sheet component of \((u,z)\). Its \(z^2\) is a single 3-cycle. The components of the supports of conjugates of this cycle are blocks. Inside a transitive prime-degree component the connected support is the entire five-set. In the full transitive action the normal closure therefore has an orbit containing this set. That orbit is preserved by \(u,z\), which preserve the set, and by \(x\), which fixes \(e\). Hence the normal closure is transitive. Connected supports of 3-cycles generate the alternating group on their union, by adjoining intersecting triples. The permutation \(z\) has a 3-cycle and \(6k-1\) transpositions, so it is odd. This proves the symmetric image also for composite \(12k+1\).

On ordinary sheets put \(y=vxv\) and extend it to fix \(e\). The simultaneous conjugate is
\[
       Y^z=\big((i\,e)u(i\,e),\ (i\,e)y(i\,e)\big).
\]
Its first entry singles out \(i\) as its unique fixed point. Thus the named data are precisely \(i,y\). A candidate \(v\) commutes with \(u\) and interchanges \(x,y\) by conjugation. The group \(K=\langle u,x,y\rangle\) is normalized by \(v\) and has index at most two in the transitive image. If \(K\) is transitive, specifying the image under \(v\) of one sheet determines \(v\) by propagation under the named generators. If \(K\) has two orbits, \(v\) must exchange them. The same propagation determines its map on the first orbit, and \(v^2=1\) forces its map on the second. In particular two distinct eligible involutions have different values at *every* sheet.

Write \(t(y)\) for the number of transitive eligible involutions and \(s(y)\) for the number among them passing the actual normal-generation test. The named fibre size in the original simultaneous-conjugator sum is \(|J|\), since \(e\) is the sole common fixed point of \(Y\). Its weight from the sector specified here is exactly \(s(y)/|J|\), with \(s(y)\le t(y)\le 12k\). Summing over all marks and conjugates gives (1). In particular any collection of at most \(k^k e^{O(k)}\) named pairs \((i,y)\) has at most exponential mass in this universal sector.

## The contribution from large fibres, regardless of conjugate descriptions

For \(1\le m\le12k\), the total contribution to \(L_k\) from \(y\) with \(t(y)\ge m\) is at most
\[
                         e^{O(k)} k^{2k/m}.                 \tag{2}
\]
The constants are absolute. Thus fibres with at least \(\log(k+1)\) transitive eligible involutions have at most exponential total mass even when **every** named conjugate is allowed. The bound includes the mark and does not require the other \(t(y)-1\) candidates to give spheres.

Fix an eligible \(v_0\) for \(y\), and let \(D\) be generated by all products \(v_0v\) over the eligible transitive choices in that fibre. Each product centralizes \(K\). Conjugation by \(v_0\) sends each of these generators to its inverse, so \(G=\langle u,x,v_0\rangle\) normalizes \(D\). Every \(D\)-orbit lies within a \(K\)-orbit: in the two-orbit case both involutions exchange them. On each transitive \(K\)-orbit a permutation centralizing \(K\) and fixing a point fixes the orbit pointwise. Consequently the group induced by \(D\) on each of its own orbits is regular. Transitivity of \(G\) makes these orbits equal-sized with isomorphic induced regular groups. Their common size \(b\) is at least \(t(y)\), since the \(v_0v\)'s have distinct values at every fixed source. In particular there are \(a=12k/b\) quotient sheets.

Here is an upper bound for **all** transitive \(\Gamma\)-actions of degree \(a\), including ones where the finite local actions have stabilizers. Glue the finite vertex-group orbits along their \(u\)-orbits. This yields a connected graph with one edge per \(u\)-orbit and one vertex per local orbit. Its vertex degrees and all local identification choices are absolutely bounded. Each Klein vertex meets at most two edges. If a tetrahedral-group orbit has \(s\) points and \(t\) orbits under \(u\), the possible pairs are
\[
                   (s,t)=(1,1),(3,3),(4,2),(6,4),(12,6).
\]
These come from the subgroups \(A_4,V_4,C_3,C_2,1\). In the six-point action, for example, \(u\) fixes exactly two cosets of \(C_2\). Each pair satisfies \(t/2-1\le s/6\). Hence the graph has cycle rank at most \(1+a/6\): with \(E\) edges there are at least \(E/2\) Klein vertices and \(\sum t=E\) at the tetrahedral vertices. Encode a rooted spanning tree with its finite local records and the remaining halfedge slots in \(e^{O(a)}\) ways. Pairing the \(2r\) remaining ends for graph rank \(r\) costs at most \((2r-1)!!\). Thus the unlabelled quotient action costs at most \(e^{O(a)} a^{a/6}\).

Fix a group \(B\) of order \(b\) isomorphic to the group induced by \(D\) on one block, and identify each block with its regular \(B\)-set. Every generator arrow of \(G\) between two blocks normalizes these regular actions in the chosen coordinates. The arrow thus has at most \(b|\operatorname{Aut}(B)|\le b^{1+\log_2 b}\) choices. There are three arrows per quotient sheet. Their total cost is \(e^{O(ab)}\), uniformly in \(b\). Choosing the abstract \(B\) once costs \(\exp(O(\log^3(2b)))=e^{O(b)}\) by the [finite-group enumeration bound](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n2-p04-p.pdf#page=42). This is an upper count of unlabelled lifts because every lift admits the coordinates just used. Summing over divisors \(b\ge m\) and choosing a marked sheet still costs at most \(e^{O(k)}(12k)^{2k/m}\), proving (2). The calculation also bounds the transitive marked classes in these fibres before imposing the sphere test.

## Exhaustive small counts

| Cubes \(k\) | Named candidates | Connected | Successful named | Unmarked coloured tables | Full symmetric marked classes \(L_k\) |
|---:|---:|---:|---:|---:|---:|
| 1 | 120 | 120 | 32 | 4 | 32 |
| 2 | 665,280 | 650,880 | 30,396 | 118 | 2,533 |

At \(k=1\) the 32 successful involutions give distinct named \(y\)'s. At \(k=2\), exactly 28,656 named \(y\)'s have one successful involution, 864 have two, and one has twelve. Here multiplicities count sphere successes \(s(y)\), whereas (2) uses all transitive candidates \(t(y)\). The [verifier](verify_klein_tetrahedral_amalgam.py) enumerates all port pairings and phases, testing one representative per exact centralizer orbit. It also checks the transfer on two sphere triangulations, a lens space, \(S^1\times S^2\), and the Poincaré sphere. The Poincaré example has zero abelianization and the one-word presentation retains generators after simplification. Its nontriviality follows independently from the transfer preserving the input manifold.

For the two-cube census, 28,080 of the successful named involutions belong to fibres with \(t(y)=1\), 2,304 to fibres with \(t(y)=2\), and 12 to the fibre with \(t(y)=12\). An additional [two-mark construction](unique-cubic-conjugates-for-the-unrestricted-sphere-count.md) puts every sphere, with linear overhead, in the subfamily with exactly one eligible involution and trivial joint centralizer. There the unrestricted question is equivalent to an unweighted count of distinct \(y\)'s.
