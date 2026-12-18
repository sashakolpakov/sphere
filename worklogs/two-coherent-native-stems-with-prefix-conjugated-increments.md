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

## Exact two-clock test in a specialization of the five-generator class

Use \(d_1,d_2,d_3\) as the free increments, with the notation above. Take \(d_1,d_3\) to act identically. Their singleton returns eliminate their edges on every sheet. Set \(d=d_2\), \(k=h j h^{-2}\). The remaining free group is \(F(h,k,d)\) and its return classes are
\[
               h,\ k,\ kh,\ d,\ kd,\ [d,h^{-1}]k .
\]
In fact the first increment leaves \(j h^{-1}\), conjugate to \(k\), while \(j\) is conjugate to \(kh\). The second gives \(d,kd\) and the last leaves \(d^{-1}h k d h^{-1}\), cyclically the sixth word. The commutator convention here is \([u,v]=uvu^{-1}v^{-1}\).

Let \(k\) interchange the two copies of \(m\) sites. On the first copy let \(d,h^{-1}\) act by full cycles \(X,Y\); on the second let them act by \(X^{-1},Y^{-1}\). In this sector **no choice with \(m\ge2\) has trivial filled stabilizer**. If the filled abelianization is finite it has order \(m\,2^{c(XY)-1}\), where \(c\) counts all cycles.

The \(h,k,kh\) chart is connected and has trivial filled local group. In its bipartite \(h,k\) rotation system there are two \(h\)-vertices with \(m\) parallel \(k\)-edges, the two rotations are mutually inverse, and the \(kh\)-cycles cap all digons. The \(d,k,kd\) chart has the same property. Gluing the two filled charts along the \(m\) filled \(k\)-orbits leaves \(m\) edges between two nodes. Take \(z_i\) for the edge name of \(k\)-orbit \(i\), with \(z_1=1\). A path within the first chart has weight one and a \(d\)-step or \(d^{-1}\)-step carrying site \(i\) to \(j\) has weight \(z_i^{-1}z_j\) by entering and leaving the second chart. Thus the final returns must span rank \(m-1\).

Read words as right actions. Put \(Z=XY\) and \(V=X^{-1}ZX\). The commutator's effect on the first copy is \(ZV^{-1}\), and on the second it is \(V^{-1}Z\). The \(k\)-step switches copies. The number of final return rows is the number of cycles of \(ZV^{-2}Z\). This permutation is even, so at least \(m-1\) rows implies that it is the identity. Equivalently \(V^2=Z^2\), or \(Z^2X=XZ^2\). Now every final return consists of two commutator traversals and two \(k\)-steps.

For an integer-valued test function on the sites, use the same letters \(X,Y,Z,V\) for the operators \(Pf(i)=f(iP)\). Reading the first commutator at \(i\) gives row operator \(-I+X-Z+ZX^{-1}\). The second, starting at \(iZV^{-1}\), gives
\[
           -ZV^{-1}+Z X^{-1}Z^{-1}-Z^{-1}+Z^{-1}X .
\]
Here \(ZV^{-2}=Z^{-1}\). The total row operator is therefore
\[
                       (I-ZX^{-1})(I+Z^{-1})(X-I).
\]
Since \(X\) is full, \(X-I\) maps the rational sum-zero space onto itself. Every even \(Z\)-cycle supplies an independent alternating kernel vector of \(I+Z^{-1}\) in that space. If all \(Z\)-cycles are odd, the determinant of the middle factor on the sum-zero space is \(2^{c(Z)-1}\), from the product \(2\) on each cycle and the eigenvalue 2 on constants. The absolute determinants of the other two factors on that space are both \(m\), since \(ZX^{-1}=XYX^{-1}\) is full too. The matrix has zero row and column sums, hence every signed principal cofactor is its sum-zero determinant divided by \(m\), and all maximal minors obtained by deleting one row and one column agree in absolute value. Setting \(z_1=1\) drops one column, so their greatest common divisor gives the asserted order of the finite abelianization.

## Arbitrary cycle types when each mixed return has length two

Keep the same opposite actions on the two copies but permit \(X,Y\) of arbitrary cycle types, with \(\langle X,Y\rangle\) transitive. Among the actions with \(Z^2X=XZ^2\), the number of simultaneous-conjugacy classes with finite filled group is at most \(\exp(O(m))\).

First suppose \(Z^2=1\). Each of the \(h,k,kh\) charts is the planar digon diagram on one \(Y\)-cycle, and likewise each \(d,k,kd\) chart corresponds to one \(X\)-cycle. After filling these charts the graph has a vertex per \(X\)- or \(Y\)-cycle and one edge per site. Its rank is
\[
               r=m-c(X)-c(Y)+1=c(Z)-1+2g ,
\]
where \(2-2g=c(X)+c(Y)+c(XY)-m\) is the Euler characteristic of the bipartite rotation system with rotations \(X,Y\). Use one generator per graph edge and set the letters on a spanning tree equal to one. The previous mixed-return calculation applies with these names and then deletes the tree columns. Its rank is at most \(\operatorname{rank}(I+Z)=c(Z)\). Finite abelianization consequently forces \(g=0\). The rooted rotation system is a bipartite plane map on \(m\) edges. Its rooted incidence and rotations have \(\exp(O(m))\) possibilities, for instance by encoding a spanning plane tree and the complementary noncrossing chords. They recover \(X,Y\) on the edges up to renaming.

In general \(L=Z^2\) centralizes \(Z\) and \(X\), hence centralizes \(\langle X,Y\rangle\). Every orbit of \(L\) has the same length \(\ell\), since any point fixed by \(L^j\) forces \(L^j\) to fix all sites. Project the two-copy diagram to the \(\bar m=m/\ell\) orbits in either copy. The projected generators have \(\bar Z^2=1\). If \(H\le\bar H\) are the upper and lower point stabilizers, each upper first return maps to a conjugate of a power of a lower first return. The image of \(H\) in the lower filled group is a quotient of the upper filled group, with index at most \([\bar H:H]=\ell\). Finiteness therefore passes down and the projected rotation system is planar. To inventory its lifts, choose numerical coordinates in each \(L\)-orbit increasing by one under \(L\). Each lifted \(X\)- or \(Y\)-arrow acts by a translation between the specified fibres. At most \(\ell^{2\bar m}\) choices suffice, with a distinguished root sheet costing \(2m\). Since \(\bar m\log\ell=O(m)\), summing over the divisors of \(m\) preserves the exponential estimate. The assumption \(Z^2X=XZ^2\) is exactly the identity of the mixed twice-return.
