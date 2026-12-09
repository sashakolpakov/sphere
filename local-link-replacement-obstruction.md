# A sphere cover whose branch vertices resist replacement by tangles

There is a degree-four branched cover \(S^3\to S^3\), with primitive monodromy \(A_4\) and nonnormal point stabilizer, in the eligible subgroup correspondence for \([3,3,180]^+\). At either of its two trivalent branch vertices, a small ball has a single ball as preimage. No tangle in a ball can reproduce these two ball topologies in degree four with monodromy in \(A_4\), even if one changes the number of endpoints or the tangle inside the ball.

## Parity on the boundary sphere

Suppose a connected oriented surface \(\Sigma_g\) is the entire boundary cover above the boundary sphere of a ball in a tame degree-\(m\) branched cover. Suppose the branch set in the ball is a properly embedded tangle, allowing interior closed components. For a permutation \(\sigma\) let its defect be \(\operatorname{ind}(\sigma)=m-\#\operatorname{cycles}(\sigma)\), including fixed points. The two endpoint meridians of each arc have conjugate permutations up to inversion, so they have the same defect \(d_j\). Interior closed components contribute no branch values on the sphere. Riemann–Hurwitz gives
\[
          m-1+g=\sum_{\text{tangle arcs }j}d_j .
\]
One can obtain this identity by lifting a triangulation of the boundary sphere containing the endpoints as vertices. All open edges and triangles lift \(m\) times, and each branch vertex loses its permutation defect from the expected vertex count.

Since the sign of a permutation is \((-1)^{\operatorname{ind}(\sigma)}\), monodromy in \(A_m\) implies \(g\equiv 1-m\pmod2\). In particular even \(m\) requires odd genus if the lifted boundary is connected. This conclusion covers arbitrary knotted tangles and any added closed branch components. It applies to a single ball preimage because that preimage has connected spherical boundary.

There is another restriction when the local action on the sheets is regular. If a nontrivial group \(F\) acts regularly, an arc of branch order \(e_j\ge2\) has defect \(|F|(1-1/e_j)\). Setting \(m=|F|\) and \(g=0\) gives
\[
               |F|^{-1}=1-\sum_j(1-1/e_j).
\]
Every nontrivial summand is at least \(1/2\). There must be exactly one active arc and its meridian has order \(|F|\). Thus \(F\) is cyclic. In particular a relative replacement by a tangle with one ball upstairs cannot retain a regular action of a noncyclic finite rotation group.

## A primitive four-sheet example with explicit tetrahedra

Let \(A_4\) act on \(S^2\) by rotations of a regular tetrahedron. The midpoints of tetrahedral edges, tetrahedral vertices, and face centres give three exceptional orbits of orders \(2,3,3\), respectively. The quotient surface is a sphere (equivalently use the spherical triangle tiling). Take \(C_3\) to be a vertex stabilizer. The quotient map
\[
                 S^2/C_3 \longrightarrow S^2/A_4
\]
has spherical domain and target, and monodromy the four-letter action on tetrahedral vertices. Its branch permutations are a double transposition and two 3-cycles. The action is primitive: \(C_3\) is maximal in \(A_4\), since a proper overgroup of order six would be a normal index-two subgroup containing all conjugates of \(C_3\), which generate \(A_4\). These vertex stabilizers are not normal.

Identify the target sphere with the boundary of a tetrahedron, placing the three branch values at three of its vertices. Suspend the map at both ends. The base triangulation \(\Sigma(\partial\Delta^3)\) has eight tetrahedra, four cones at each suspension vertex. The lifted triangulation has 32 tetrahedra, as every open tetrahedron has four ordinary lifts. Its underlying space is the suspension of \(S^2/C_3\), hence \(S^3\). Downstairs the branch set is a theta graph, with each of its three paths subdivided at its equatorial branch value. Around either suspension vertex the link map is precisely the connected four-sheeted sphere map above. The entire preimage of a small vertex ball is the cone on this connected covering surface, hence one ball.

Each base equatorial edge has degree four and each base suspension edge has degree three. On lifting, an equatorial edge remains of degree four. A suspension edge acquires degree three times the local degree at its equatorial endpoint, giving degrees \(3,6,9\). All the edge degrees upstairs and downstairs divide 180. The simplicial map on the generalized face pairings therefore gives the eligible subgroup inclusion \(L\le X\le[3,3,180]^+\) with \([G:X]=12\cdot8=96\) and \([X:L]=4\). Its action on sheets is the natural \(A_4\)-action above, since away from the suspended singular graph the cover restricts to the punctured-sphere cover times an interval and its monodromy descends through the edge-power relations. Both subgroups have sphere topology. [Edge degrees and the eligible subgroup correspondence](sphere-coxeter-quotient.md)

The parity obstruction applies at either end of this theta graph. It rules out a construction replacing these vertex balls independently with tangles while keeping the degree, alternating monodromy and ball preimages. A conversion acting on a larger region, introducing odd permutations, or changing the degree is outside this obstruction. Alexander's construction of a link-branched presentation of a given closed three-manifold permits changes of presentation. [Calegari, Chapter 0, Proposition 2.13](https://math.uchicago.edu/~dannyc/books/3manifolds/3_manifolds_chapter_0.pdf#page=23)

## Natural alternating monodromy in every even degree

For every even \(m\ge4\), the same obstruction occurs with the natural primitive \(A_m\)-action on \(m\) sheets. The eligible sphere parent has \(O(m)\) tetrahedra and its sphere cover has \(O(m^2)\) tetrahedra.

Begin with branch permutations of the four-sheet sphere map above, ordered using puncture loops of product one. Suppose we have such a product-one tuple on \(m\) letters generating \(A_m\). Extend each old permutation by two fixed letters \(b,c\). Choose an old letter \(x\) and append \(\gamma_x=(x\,b\,c)\) and \(\gamma_x^{-1}\). These new permutations leave the product equal to one. Conjugation by the old \(A_m\) gives \(\gamma_y=(y\,b\,c)\) for every old \(y\). For \(x\ne y\), the product \(\gamma_x\gamma_y^{-1}=(x\,b\,y)\) acts on the old letters and \(b\). Together with the old \(A_m\), these 3-cycles generate \(A_{m+1}\) on that set. Its action is doubly transitive, so conjugating \(\gamma_x\) produces every \((u\,v\,c)\) with \(u,v\) distinct in the enlarged set. The resulting group contains all 3-cycles on the \(m+2\) letters and is \(A_{m+2}\).

The tuple on \(m\) letters has \(m-1\) terms. One is a double transposition and every other term is a 3-cycle, each of defect two. It defines a connected cover of the punctured sphere by transitivity and the product-one relation. Completing every peripheral cycle by a disk gives an oriented closed surface with Euler characteristic \(2m-2(m-1)=2\). Hence both the source and target are spheres. The natural action of \(A_m\) is doubly transitive, so is primitive, and its point stabilizer is nonnormal.

Set \(q=\lceil\sqrt{(m-3)/2}\rceil\) and subdivide each face of the boundary of a tetrahedron into \(q^2\) triangles by the usual triangular grid. The resulting sphere has \(4q^2\) triangles and \(2+2q^2\ge m-1\) vertices. Place the branch values at any \(m-1\) distinct vertices. All four original vertices have degree three; every other vertex has degree six, including the new vertices on an original edge. Suspending this triangulated sphere map gives a base with \(8q^2\) tetrahedra and a source with \(8mq^2\). Equatorial edges have degree four on both sides. Suspension edges downstairs have degree three or six, multiplied upstairs by a local degree in \(\{1,2,3\}\). The possible upstairs degrees \(3,6,9,12,18\) all divide 180. The two flag stabilizers are therefore eligible, with base index \(96q^2\) and relative index \(m\). Around each suspension vertex the entire preimage of its ball is a single ball. The parity lemma excludes a local tangle replacement preserving the degree and alternating monodromy at either vertex for every even \(m\).
