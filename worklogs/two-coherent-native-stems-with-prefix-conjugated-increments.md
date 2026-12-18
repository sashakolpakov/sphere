# Two coherent stems in the native 24-sheet coset diagram

Consider \(F(t,a)\) with physical returns \(a,w=tat^{-1}at\). In the known 24-sheet action all \(w\)-returns are singletons. Split two distinguished length-five \(a\)-orbits coherently, allowing their entering \(t\)-edges to use arbitrary sheet permutations \(h,j\) in a further lift. There is a five-generator free group governing this subclass. A free basis is \(h,j,g_1,g_2,g_3\). Write \(g_0=1\). Its eight physical return classes, with repetitions discarded, are
\[
 h,\quad j,\quad h g_{i-1}^{-1}g_i,\quad jg_i g_{i-1}^{-1}
 \qquad(1\le i\le3).
\]
Here \(h,j\) each occur only once in the set. Both orders of each increment use the same sheet permutations \(g_i\).

Every transitive degree-\(d\) action of this free group gives a transitive native action on \(24d\) sheets. The native filled point stabilizer is the degree-\(d\) point stabilizer modulo all based first returns of the eight words. Distinct isomorphism classes of degree-\(d\) actions have at most 24-fold multiplicity after forgetting the projection to the 24-sheet diagram. Thus any superexponential stock passing this five-generator test would give the unmarked sphere bound by the [native inverse multiplicity](a-universal-two-word-return-test-in-the-one-tetrahedron-sphere.md#the-reduction-and-its-inverse).

## Splitting the incoming edges of an \(a\)-orbit

Use diagrams with identity \(a\)-monodromy around each of the eight \(a\)-cycles in the 24-sheet action, so these eight native lifts may be filled at the outset. Collapsing the resulting disks to vertices gives a directed graph with one vertex per \(a\)-cycle \(Y\), one edge \(e_i\) for each \(t\)-step \(i\to T i\), and one remaining relator per sheet. In rightmost-first permutation notation let \(D=T^{-1}AT\), \(P=AD\). The relator at \(i\) is
\[
                         e_i e_{D i}^{-1} e_{P i}.
\]
The first two edges have targets in the same \(a\)-orbit since \(TDi=ATi\). The last edge has target \(i\) since \(W=TP=1\) on the base.

At a selected orbit \(Y\), introduce a vertex \(Y'\) and an edge \(h_Y:Y'\to Y\). Redirect every \(t\)-edge entering \(Y\) to \(Y'\), followed by \(h_Y\). Contracting the \(h_Y\) edges restores the original graph. The excursion through the first two edges loses its adjacent \(h_Y h_Y^{-1}\) whenever it uses the new vertex. Each marked row now uses exactly one final stem \(h_Y\); the initial path ends at \(Y'\). All unmarked rows avoid the stems. Sending \(h_Y\) to any independent permutation performs a coherent change on all entering edges over the orbit. The remaining edges in the lift retain their own freely prescribed core monodromy.

## The relative core and its pointers

Number the nonzero vectors of \(\mathbb F_5^2\) lexicographically starting at zero. The base has \(T(u,v)=(v,v-u)\), \(X(u,v)=(-v,u)\), \(A=XT\). Select the two \(A\)-orbits
\[
               (0,20,15,10,5),\qquad (3,8,13,18,23).
\]
Delete the two stems, keeping the new vertices, and fill the fourteen unmarked \(w\)-rows. The remaining graph is connected. Collapse its spanning tree by inspecting \(e_i\) in numerical order and adding an edge exactly when it joins two components. Label the surviving directed edges by consecutive positive integers in order of appearance. Eliminate a generator whenever it occurs once in a relator, substituting its solved word in the remaining relators and all ten marked paths. Relators allow cyclic reduction; marked paths use only ordinary free reduction. The [finite certificate](verify_coherent_native_stems.py) ends with free generators numbered 3, 7, 15 and no relators. Let \(a_1=3,\ a_2=3^{-1}7,\ a_3=7^{-1}15\), with the numbers denoting free generators. The five pointer words in orbit order are
\[
\begin{array}{c|ccccc}
Y_0&1&a_3&a_2&a_1&1\\
Y_3&1&a_1&a_1a_2a_1^{-1}&(a_1a_2)a_3(a_1a_2)^{-1}&1 .
\end{array}
\]
Putting \(g_i=a_1\cdots a_i\) gives the stated free basis. Restoring two edges to the connected core freely adds their generators \(h,j\). Joining each pointer to its stem and rotating its cyclic reading gives exactly the eight words. For comparison, cutting *any single* length-five orbit and filling all nineteen other rows leaves connected trivial core with all five pointers trivial. A single such stem permits only a transitive cyclic action on the further fibre.

The construction first imposes identity monodromy for the base \(a\)-cycles and unmarked \(w\)-cycles. In any further cover these filled cells lift individually, so their normal closure has already been divided out. The remaining cells lift by first return of the corresponding pointer and stem; this proves the asserted stabilizer identity. Covers of the based 24-sheet complex up to isomorphism over that complex are exactly the conjugacy classes of the further free-group actions. An equivariant map from a transitive native action to the 24-sheet base is determined by the image of any single sheet. Its 24 possible images give the multiplicity bound.

## The residual return passed to the next increment

Before the \(i\)-th increment put \(s=g_{i-1}\), \(u=s^{-1}g_i\), \(d_i=h u\) and \(k_s=s^{-1}js h^{-1}\). The two returns for that increment are cyclically \(d_i,k_s d_i\). The next prefix carries
\[
                     k_{s u}=d_i^{-1}h\,k_s\,d_i h^{-1}.
\]
Thus a choice of the new permutation \(d_i\) affects both the present two filled returns and the permutation entering the next pair. The calculation gives no size estimate for the successful stock with both \(h\) and \(j\) moving.
