# A universal involutive comparison in the three-involution mother group

Let \(S_N\) count unmarked \(N\)-tetrahedron triangulations of \(S^3\) in the generalized face-pairing convention. Set \(h=24N-1,\ T=(0\,1\,\ldots\,h-1)\). Only these comparisons are needed:

* \(A\) is an involution fixing exactly \(0\), noncrossing on the \(T\)-circle.
* \(D=TA\) has all cycle lengths at most four.
* \(P\) is arbitrary on the same sites. Count it in \(L_h(A)\) if the positive cycle words of \(P,TP,AP,DP\), all on the same sheet generators, normally generate the free group.

For an absolute \(K\),
\[
       S_N\le K^N\max_A L_{24N-1}(A),\qquad
       \sum_A L_h(A)\le 48 S_{2h}.
\]
The second inequality holds at every odd \(h\) with this definition. A uniform exponential bound for this restricted coset problem implies the unrestricted exponential sphere bound. Unbounded \(\log L_h(A)/h\) along any sequence gives the superexponential lower bound. The uniquely fixed sheet removes the numerical rotation ambiguity. All four return families still enter the test.

## A directed tree of alternating components

Start with the rank-flag table of an \(N\)-tetrahedron sphere, with \(m=12N\) black and \(m\) white sites. The four matchings \(f_i\) go from black to white. Put \(A=f_2^{-1}f_0,\ D=f_3^{-1}f_1\). Initially both are fixed-point-free involutions: nonconsecutive rank changes commute and their orbit has four distinct flags. The cycle incidence graph, one edge per black site, consists of alternating polygons, including pairs of parallel edges. Let it have \(k\) components, so \(k\le m/2\). [Flag convention and shared splice](a-rigid-pair-and-one-free-permutation-for-the-sphere-count.md#splicing-the-two-returns-through-the-same-sheet)

Each white site \(w\) gives a directed arc from the component of \(f_0^{-1}w\) to that of \(f_1^{-1}w\). The underlying graph is connected by connectedness of the original table: at \(w\), the other two black neighbors lie in those same respective components. A component with \(d\) sites has indegree and outdegree \(d\). Balance and connectivity imply strong connectivity, by considering a source in the condensation. Choose a spanning directed tree toward a root. Each nonroot supplies exactly one outgoing arc.

At each selected white make the shared splice. The black arrows \(a\to b\) in \(A\) and \(c\to d\) in \(D\) through that white are both subdivided by the new black site \(x\). In the incidence graph this adds a bridge from the old \(A\)-vertex of the source to the old \(D\)-vertex of its parent. The selected whites and their patches are disjoint. Every nonroot polygon now has exactly one enlarged \(A\)-cycle, namely \((a\,x\,b)\), because the original was \((a\,b)\). Incoming bridges change only \(D\)-cycles of that polygon.

## Restoring the involution and opening every polygon

In the four-matching table choose a colour-0 edge at black site \(i\) and a colour-2 edge at black site \(j\) on the same \(02\)-circuit. Add a black site \(y\) and white site \(z\). Send \(i\) by colour 0 and \(j\) by colour 2 to \(z\); send \(y\) by those colours to the former targets. Set \(f_1(y)=f_3(y)=z\), fixing \(y\) in \(D\). On the three-cycle above take \(i=x,\ j=a\). The new \(A\)-cycles are exactly
\[
                          (a\,x),\qquad (b\,y).
\]
The two old polygon edges \(a,b\) now have different \(A\)-vertices, opening that polygon into a path. The bridge \(x\) is still joined to edge \(a\) at the new \(A\)-vertex; \(y\) contributes a pendant \(D\)-vertex at the other end. Perform this on each nonroot polygon. In the root choose any old \(A\)-cycle \((a\,b)\) and use \(i=j=b\). This gives \((a\,y),(b)\), opens the root polygon, and contributes another pendant \(D\)-vertex. These descriptions include an old polygon consisting of just two parallel edges.

The result is connected: every old polygon has become a connected path with its attachments, and the bridges still connect these pieces according to the chosen tree. There are no remaining cycles in the incidence graph. The only fixed point of \(A\) is the root site \(b\). In \(D\) an original transposition receives at most two new sites, as it had two arrows through distinct original whites. Every other \(D\)-cycle is a singleton. The size is \(m+(k-1)+k=m+2k-1\).

## Effect on the filled stabilizer

Use the groupoid on the named coloured graph, with both directions of every edge and one relator around every two-colour circuit. Its group at a site is the filled stabilizer in the [native return test](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words). For a shared splice, the two new parallel pairs of colours \(01\) and \(23\) give two bigon relators equating their transporters. Contract the two resulting edges through the new black site. This restores the old white vertex and gives exactly its former cyclic return words.

In a cut above, the new \(13\)-bigon equates the two edges \(y\to z\). Contract the resulting edge. The cut colour-0 and colour-2 edges now run through a common intermediate site. Equivalently subdivide the two old edges separately and join their midpoints by a new transporter \(q\) which is subsequently contracted. The old \(02\)-circuit splits at those midpoints: if it read \(uv\), its replacements read \(u q^{-1},qv\) up to origins. Eliminating \(q\) restores \(uv\). Every circuit involving just one of the cut colours follows the old subdivided route after the bigon contraction. Thus the loop group is preserved. This is the permutation-table version of a proper \(13\)-dipole insertion.

## A common size and the inverse count

Pad by pairs until the black size is \(2m-1=24N-1\). At the unique \(A\)-fixed site insert a new site into the colour-0 matching edge by a three-colour melon. In permutations this turns that fixed point into a transposition and contributes a fresh \(D\)-fixed site. At the latter site do the same operation on colour 1. Its \(D\)-fixed point becomes a transposition and the new site is \(A\)-fixed. This lengthens the comparison tree by a two-edge path and changes no old bound on cycle lengths. A melon subdivides the chosen edge after equating the three parallel edges by their bigon relations, so it preserves the filled group.

Inverting the padding costs just its number of pairs. The current unique \(A\)-fixed site is the newest colour-1 melon centre. Removing it recovers the previous centre as the black predecessor of its former white partner in colour 1. Undo the colour-0 melon there and repeat. In the unpadded table mark the black centres \(y\) of the cuts by one bitmap; the white partner of each is \(f_1(y)=f_3(y)\). The repairs were made in disjoint \(02\)-circuits and can be undone in any order. In the spliced table a second bitmap marks the \(x\)'s. Their disjoint two-white patches recover the original flag table. Rank flags recover the original face pairing. Thus at most \(\exp(O(N))\) inputs can give a named output.

Normalize the white labels by \(f_2\). The four matchings are now \((A,PD,1,P)\) for \(P=f_2^{-1}f_3\). The incidence tree gives a full cycle \(T=DA^{-1}=DA\); equivalently the rotations of a bipartite tree have one contour, as is also seen by pruning a leaf. They satisfy \(c(A)+c(TA)=h+1\), the noncrossing involution condition. Label the sites in order of \(T\) starting at the unique fixed point of \(A\). This determines every sheet without residual relabelling. The tree-shore return families, conjugated together by \(P^{-1}\), are exactly those in the statement. Thus the same presentation applies to the [complementary three-involution mother action](four-complementary-positive-cycle-systems-in-the-repaired-mother.md).

Conversely every admissible pair \(A,P\) reconstructs its native two-shore table on \(2h\) tetrahedra and is recovered from the named table by this normalization. The [native sphere criterion and colouring multiplicity](exact-clock-orbits-of-the-three-involution-mother.md#an-inverse-from-the-named-schreier-table) give at most 48 choices of colours and shore per unmarked sphere. Finally there are at most \(\mathrm{Cat}_{(h-1)/2}\) choices of the noncrossing matching \(A\) on the other sites; this exponential factor is absorbed in \(K^N\). [Permutation construction and inverse checks](verify_universal_involutive_comparison.py)

A separate [fixed-path reduction](the-universal-two-rail-involution-path-in-the-mother-group.md) uses two alternating involutions on a single prescribed path, with an involutive partner exchanging its two rails. That result trades the varying bounded-degree comparison tree here for a longer table and a seam in the return words. In both formulations the problem is counting the permutations that normally generate the stabilizer after filling.
