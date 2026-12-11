# The minimum-defect cap of a two-path collar

Fix four colour classes \(A,B,C,D\) and a distinguished tetrahedron with one vertex in each class. Fix the pairing \(AB\mid CD\). Use the [two-path collar](disjoint-signed-trades-and-random-sphere-collars.md) with closed root ball
\[
 B=(U_0*V)\cup(U*V_0),\qquad U=U_0\cup I,\quad V=V_0\cup J .
\]
Here \(U_0,V_0\) are the three-edge paths through the prescribed root edges, and \(I,J\) are paths of the same odd length \(h\ge3\) between their respective endpoints. The four vertices of the root are interior to \(B\). Its boundary is \(\partial(I*J)\), with \(4h\) triangular faces. All complexes in the structural statement are simplicial.

**Every balanced 3-sphere containing \(B\) has at least \(8h+10\) tetrahedra and balanced defect at least \(2h+2\). There is a unique cap attaining the tetrahedron minimum relative to \(B\).** It has \(2h+1\) tetrahedra. For \(h=9\), this gives a 19-tetrahedron filling of the 36-triangle interface and an 82-tetrahedron sphere of defect 20.

Write \(x\) for the edge joining the endpoints of \(I\) and \(y\) for the corresponding edge of \(J\). Take the cap
\[
 K=(x*J)\ \cup\ (I*y)\ \cup\ (x*y).
\]
Indeed \(K\) is the complementary ball to \(I*J\) inside the join of cycles \((I\cup x)*(J\cup y)\). Its boundary agrees simplex by simplex with \(\partial B\). This boundary is induced in \(B\): on the boundary vertices, the first factor of \(U_0*V\) restricts to the two isolated endpoints of \(I\), and the second factor of \(U*V_0\) restricts to the two isolated endpoints of \(J\). Thus the glued sphere is simplicial. Its vertex and tetrahedron counts are \(2h+6\) and \(8h+10\), giving \(g=2t+24-7v=2h+2\). All \(2h+1\) required cap samples are fresh in the collar experiment. The search there reveals \(I\)-edges only against \(V_0\), \(J\)-edges only against \(U_0\), and the initial endpoint tests use at least one root edge or root endpoint. They do not inspect \(I*y\), \(x*J\), or \(x*y\); in particular \(x,y\) each have two nonroot endpoints. [Face table and overlap certificate](verify_minimum_defect_path_cap.py)

## Optimality

Let \(S=B\cup_{\partial B}Q\) be any balanced simplicial sphere with this patch. If \(Q\) omits \(x\), shorten \(U_0\) to the edge \(x\) in \(B\). The resulting patch has the same parameter boundary and is a 3-ball, by the same complementary-ball construction. Every additional simplex of the shortened patch on boundary vertices contains \(x\), so gluing to \(Q\) still gives a simplicial balanced sphere. The operation removes two vertices and \(2(h+3)\) tetrahedra, hence reduces \(g\) by \(4h-2\). The balanced lower bound shows \(g(S)\ge4h-2>2h+2\). The same proof applies if \(Q\) omits \(y\). [Balanced lower bound](https://arxiv.org/abs/1409.5094)

Suppose now both chords belong to \(Q\). For each colour \(i\), the graph of the global sphere induced on the other three colours is generically rigid in three dimensions, and the sum of the four stress dimensions is \(g(S)\). This follows by counting each edge twice and each vertex three times in the individual rigidity rank formulas. [Klee–Novik, Lemma 3.5 and equation (3.2)](https://arxiv.org/pdf/1409.5094#page=9)

For example, omit \(A\) from \(B\). The two vertices of colour \(B\) in \(U_0\) together with \(V\) span the graph of a suspension of a cycle, a triangulated 2-sphere. It is generically rigid. Each of the \((h-1)/2\) further vertices of colour \(B\) has four neighbours in \(V_0\). Adding any vertex with at least three generic neighbours preserves three-dimensional rigidity, and four incident edges add one stress. The chord \(y\) adds another stress on the same vertex set. This yields at least \((h+1)/2\) stresses, extendible by zero to the global graph. The other three omitted colours give the same lower bound, proving \(g(S)\ge2h+2\). Every additional edge on the original patch vertex set, beyond the patch and the two chords, adds one stress in each of its two containing rank-selected graphs.

Since \(v(S)\ge2h+6\), the defect bound gives \(t(S)\ge8h+10\). Equality implies \(v=2h+6\), \(g=2h+2\), both chords present, and no further edges. The cap tetrahedra are rainbow four-cliques on the boundary vertices. Within each factor their available edges are precisely \(I\cup x\) and \(J\cup y\). No interior vertex of \(I\) is adjacent to an interior vertex of \(J\). Each four-clique must use one of the two chords. This leaves exactly \(2h+1\) candidates, namely those of \(K\), and equality requires all of them.

## The next possible tetrahedron count

For odd \(h\ge7\) the next filling has **six more tetrahedra** than the minimum. Here the size gap includes fillings with fresh interior vertices.

Indeed, write \(z\) for the number of additional vertices and \(d=t-(8h+10)\). Balanced spheres have even tetrahedron counts. If \(d\le4\), omission of a chord is impossible since it would give \(2d-7z\ge(4h-2)-(2h+2)=2h-4\ge10\). With both chords, \(2d-7z\ge0\), so \(z\le1\). If \(z=1\) then \(d=4\) and the additional defect is one. Every additional old-vertex edge would supply two new stresses, so all old adjacencies agree with the minimum cap. Suppose the fresh vertex has colour \(A\), relabelling if needed. Its tricoloured 2-sphere link needs at least two distinct neighbours of colour \(B\); at most one such neighbour is a boundary endpoint of \(I\). An interior neighbour \(b\) of \(I\) has only the two endpoints of \(J\) as old neighbours in colours \(C,D\) among the cap vertices. The edge to \(b\) must have a simplicial circular link alternating \(C,D\), which needs at least four. This excludes the fresh vertex.

For \(z=0\), \(d\) is exactly the number of further edges, by \(f_1=v+t\). Call edges inside one of the two colour pairs axial. The full \(AB\) and \(CD\) graphs have equal cycle rank. To see this directly, give the first colour pair height zero and the second height one, and extend linearly over each tetrahedron. A regular separating level is the boundary of a regular neighbourhood of either graph, as seen in each tetrahedron by slicing opposite edges. Each graph is connected (the intermediate level describes the boundary of the two complementary graph neighbourhoods in a connected sphere, or equivalently connectedness propagates through face-adjacent tetrahedra). The common genus equals each cycle rank. Thus further axial edges occur in equal numbers \(k\) on both sides.

If \(k=0\), each \(I\)-edge link contains \(V_0\) and must close in the theta graph \(V_0\cup J\cup y\) by \(y\) or by all of \(J\). Each \(J\)-edge link analogously closes by \(x\) or all of \(I\). One occurrence from \(I*J\) forces the entire product, closing the subcomplex \(U*V\) with all its faces paired; the connected sphere would then have no chords \(x,y\). Otherwise \(I*y\) and \(x*J\) are forced. Completing the link of \(x\) along \(J\) must use \(y\), since simplices in the cap cannot meet the two interior vertices of \(V_0\). This is the minimum sphere.

If \(k>0\), any new \(AB\) chord has an interior endpoint \(u\) of \(I\). Its link inside the cap must contain at least two distinct interior vertices of \(J\), since only two \(J\)-vertices are endpoints. This requires two further mixed edges at \(u\). A new \(CD\) chord likewise requires two mixed edges at an interior vertex of \(J\). The two demands share at most one edge, so \(d\ge2k+3>4\).

To attain \(d=6\), start with the minimum sphere. Select the two endpoints and the first two interior vertices of each long path, starting at its first endpoint. Within each such four-vertex set the long path contributes a two-edge segment and an isolated terminal vertex. The axial chord extends the segment to a three-edge path with the chord at one end. Write \(u,v\) for the two local three-edge paths. The subcomplex induced on the eight chosen vertices in the filled sphere is
\[
 (x*v)\ \cup\ (u*y),
\]
a five-tetrahedron ball inside the cap. It shells starting at \(x*y\) and proceeding twice in each of the path directions, each time along a boundary triangle. Its eight vertices are all on its boundary. The join of the two four-cycles obtained by closing \(u,v\) is a cross-polytopal sphere. Replace the five-tetrahedron ball by its eleven-tetrahedron complement in this sphere. Inducedness prevents extraneous intersections, its full boundary is fixed, and the original collar survives. This gives the claimed next filling.

## Sharp probability for an extendible collar

Keep \(p=n^{-2/7}/L\), \(L\to\infty\), \(L=n^{o(1)}\). Let \(E_h\) require a rooted sphere witness as in the [random-filling test](rooted-random-fillings-and-the-balanced-sphere-count.md) whose domain contains \(B\) with the specified colour pairing and whose restriction to \(B\) is vertex-injective. Other vertices of the sphere may have coincident labels, with distinct images required of all tetrahedra. For fixed odd \(h\ge3\), or uniformly with \(h\log(h+1)=o(\log L)\), write
\[
 \mu_h=\big[(n-1)_{(h+1)/2}\big]^4 p^{8h+9}
       \sim n^{-(2h+4)/7}L^{-(8h+9)}.
\]
Then \(\Pr(E_h)\ge(1-o(1))\mu_h\). If ordinary spheres have a finite exponential growth rate then \(\Pr(E_h)=(1+o(1))\mu_h\). Thus a fixed excess in this smaller event, along a subsequence, would prove unbounded rate. The estimates establish the contribution of the displayed minimum cap. A lower bound above this contribution remains open.

For the count, orient the \(AB\) cycle paths by the ordered root colours and likewise the \(CD\) paths. Each colour supplies \((h+1)/2\) free labels. A filled support with the root restored recovers the four short-path endpoints. In each factor graph the two root vertices have degree two, identifying their exterior neighbours. Deleting the short path and the chord then recovers the complementary long path. This gives exactly the falling-factorial count above before multiplying by \(p^{8h+9}\).

For the overlap estimate, assign nonnegative weights from required sampled tetrahedra to their nonroot vertices. In the four tetrahedra over each edge of \(I\) paired with \(V_0\cup y\), assign \(7/16\) to each of the two endpoints of the \(I\)-edge. Do the same over \(J\) with \(U_0\cup x\). This gives \(7/2\) to each interior path vertex and \(7/4\) to each long-path endpoint. Within \((U_0*V_0)\setminus\{\sigma\}\) there are four tetrahedra with one nonroot vertex and four with two. Give the full unit to the nonroot vertex in the first four and split it equally in the other four. Each long-path endpoint gets another two units. No tetrahedron distributes more than one unit. Every set of \(j\) new free vertices therefore meets at least \(7j/2\) required new tetrahedra.

Conditional on one support, the number of assignments using \(j\) vertices outside it is at most \(\exp(O(h\log(h+1)))\, n^j\), allowing all the placements of the old labels. For \(j>0\) the probability per additional assignment is at most \(p^{7j/2}\), so the conditional contribution tends to zero after summation. For \(j=0\), a different support requires at least one new tetrahedron and \(\exp(O(h\log(h+1)))p=o(1)\). The two inclusion-exclusion bounds give probability \((1+o(1))\mu_h\) for occurrence of a minimum cap. If \(S_t\le C^t\), sum the rooted first-moment bound \(24tC^t n^{-(2+g)/7}L^{-(t-1)}\) for \(g\ge2h+2,\ t\ge8h+11\). Compared with \(\mu_h\), this contributes at most \(\exp(O_C(h+\log(h+1)))/L=o(1)\). At the minimum size the cap was classified and every domain vertex already occurs in the embedded patch.
