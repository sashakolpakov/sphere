# Exact substitution at every embedded triangular face of a sphere core

A *rim* here is the set of three physical edges of a triangle whose three true vertices are distinct. A closed sphere triangulation is a *core* if every triangle of this kind is the only face on its rim. This permits loops elsewhere, self-gluings of different faces of a tetrahedron, and arbitrary true vertex counts. Write \(c_{n,r}\) for the count of unoriented generalized sphere cores with an ordered tetrahedron, \(n\) tetrahedra, and \(r\) faces with a rim. Every flag in this note orders all four parameter corners. Put \(B(z)=\sum b_nz^n\) for all flagged sphere triangulations and \(D(z)\) for those whose first three flagged corners are distinct as true vertices. Then

\[
\begin{aligned}
 B(z)&=\sum_{n,r} c_{n,r}z^n(1+D(z))^r,\\
 D(z)&=\sum_{n,r}\frac{r}{2n}c_{n,r}z^n(1+D(z))^r. \tag{1}
\end{aligned}
\]

Both equations are coefficientwise at native tetrahedron size. In particular a ball of \(m\) tetrahedra inserted into one face adds exactly \(m\). The input ball can have any number of interior vertices. The proof extends the [rim decomposition of three-vertex balls](simultaneous-rainbow-face-substitution-in-three-vertex-balls.md) to closed spheres and tracks the actual root flag.

## Decomposition and inverse

Fix a point in the interior of the flagged tetrahedron. All faces on a repeated rim \(E\) are embedded disks with this same boundary circle, and their open interiors are disjoint. Any two make a PL two-sphere. They split the ambient sphere into balls, and each further disk splits one ball into two. This follows by relative PL Schoenflies, or by using a small regular neighbourhood of the attaching circle to separate the disk banks. Thus with \(m\) such faces there are \(m\) sectors in cyclic order, with two sheets on the boundary of each. The closure of the union of all sectors away from the root sector, including the intervening sheets, is a ball \(I_E\) with two triangular boundary faces.

For two different rims, the boundaries of their chosen balls share at most two of the three edges of either rim. Their entire intersection is a forest, possibly including isolated common vertices, since distinct triangle interiors do not meet. The complement of a forest in a two-sphere is connected. Each boundary away from the intersection is therefore on a single side of the other. Choosing the sides away from the common root point makes the two ball interiors disjoint or nested. Distinct maximal balls can touch on edges or vertices. They have no common boundary face, and the tetrahedron at the outside of a bank survives the other maximal removals.

Remove all maximal interiors and pair the two exterior banks of each by matching the three old rim vertices. This replaces a triangular ball by a single paired face. Topologically it is inverse to opening a face disk and filling in that slit. The link at a rim edge contracts an interval of sectors to one pairing, and a rim-vertex link has a disk sector restored to a seam. No two different outside true vertices or physical edges are identified. These statements apply successively when rims share lower-dimensional faces: the other ball is touched only on its boundary and its two bank interiors remain distinct before its own removal. In particular a simultaneous removal can be done on the face table, leaving the flagged tetrahedron in place.

Every surviving triangular face uses the same outside vertex and edge data as before. On an erased maximal rim its two exterior banks now make just one face. If an original repeated rim was strictly inside a maximal ball, all its non-root sectors were removed. Every sheet on that repeated rim lies in the closure of its own non-root sectors; its face interiors cannot coincide with a boundary sheet of the larger ball because the rims differ. Thus no such repeated rim survives. No new repeated rim can occur: a restored face uses exactly an old rim and every old rival sheet of that rim has already been accounted for. The result is a core.

Conversely, open any subset of the \(r\) faces in a flagged core and insert independent balls with two triangular boundary faces, a designated bank, and three ordered rim vertices. A flag gives canonical names to banks and corners throughout a connected table, so choose the site conventions from the core. Each inserted nonempty ball creates a repeated rim. Any triangle inside an insertion with all three edges in the old complex uses the insertion rim itself. Every other repeated rim created by that ball has its ball away from the root inside this insertion: its sheets meet the outside only on the original triangular boundary and the outside region connects to the root. The interiors of different insertions are disjoint. Hence the maximal balls just described are exactly the inserted balls, including insertions next to the marked tetrahedron. The boundary framings and the parent flag recover all choices. Interior vertices may disappear in erasing an insertion, and that has no effect on the outside data.

Slitting the first face of a flag counted by \(D\) gives exactly such a framed ball. Conversely identify its two triangular disks by the order on the common rim, and flag the tetrahedron at the designated bank with the corresponding ordered corners first. Identifying the two disks gives a PL sphere, as in the one-letter slit construction, and the three rim vertices remain distinct. This establishes the first equation of (1). In a fixed unflagged core its automorphism group acts freely on the \(24n\) corner flags. Exactly \(12r\) flags have the required distinct first corners. The old corner identifications stay intact whatever the insertions, so this same ratio gives the second equation.

## A native-size test for both growth alternatives

Let \(R\) be the radius for the unrestricted sphere count. Forgetting one flag costs at most \(24n\), and \(D\) has that same radius: \(D\le B\) and \(6z^4 B\le D\) by the [two-pillow flagged preparation](two-pillows-for-flagged-sphere-words.md). Define \(\Psi(z,u)\) by the right side of the second equation of (1), with \(D\) replaced by \(u\). Then

\[
 R=\sup\{z>0:\ \exists u\ge0\text{ finite with }\Psi(z,u)\le u\},
 \qquad \sup\varnothing=0. \tag{2}
\]

For \(z<R\), \(D(z)\) supplies a fixed point. Conversely any finite supersolution bounds every iteration starting at zero, whose coefficients stabilize successively to \(D\) because every root costs at least one tetrahedron. Thus \(D(z)\) converges. In particular the superexponential lower target is exactly failure of all finite supersolutions at every positive \(z\). A sufficient lower witness at any fixed \(z\) is already a *finite* partial sum exceeding \(u\) for every \(u\ge0\). If no supersolution exists, this finite witness always exists: include any one core with \(r\ge2\), so its positive multiple of \((1+u)^r\) exceeds \(u\) for all sufficiently large \(u\); on the remaining compact interval finitely many strict partial-sum inequalities cover every point. There are such cores, for example the boundary of a 4-simplex. This provides a hierarchy of exact lower tests using core counts only.

If the core counts have an exponential bound, \(\Psi(z,1)\le1\) for all sufficiently small positive \(z\) since \(r\le2n\). Conversely cores are actual sphere triangulations. Thus an exponential upper bound on cores is equivalent to an exponential upper bound on all spheres, and a superexponential stock must already occur in the cores. In fact (2) uses only cores with \(r>0\). This reduction keeps all the input size information and differs from the constant-factor subdivision reduction.

For \(0<z<R\), positivity and (1) give \(\Psi_u(z,D(z))<1\). Termwise differentiation is justified inside the convergence interval by bounding each nonnegative derivative sum by the finite derivative \(D'(z)\), or first using finite subsums. The term \(\Psi_z\) is strictly positive. When \(R>0\), the word inequality bounds \(B(R)\) and therefore \(D(R)\) by taking limits from below. Consequently

\[
 \sum_{n,r\ge1}\frac{r^2}{2n}\,c_{n,r}R^n(1+D(R))^{r-1}\le1. \tag{3}
\]

For any fixed \(\delta>0\) the cores with \(r\ge\delta n\) thus have exponential rate at most \(R^{-1}(1+D(R))^{-\delta}\), strictly below the full rate when it is finite. For simplicial spheres \(r=2n\) and the first moment of their flagged series is finite already at \(R(1+D(R))^2\). Neither (2) nor (3) decides the unrestricted growth alternative without further information about the cores.

## Recovering even a slowly divergent rate at finite cutoff

Write \(c_n=\sum_r c_{n,r}\), \(Q=\max_{n\le L} c_n^{1/n}\) and \(T=\max_{n\le L} b_n^{1/n}\). Uniformly as \(Q\to\infty\), at the *same* cutoff \(L\) one has
\[
                 Q\le T\le Q+O(\log Q). \tag{4}
\]
The constants are absolute. In particular, if the all-sphere rate grows arbitrarily slowly along finite cutoffs, the cores already attain its leading value.

Indeed \(c_n\le b_n\le(Cn)^n\) by counting labelled tables and dividing by changes of chamber and corner names, with a factor of \(24n\) for the flag. Truncate (1) to core sizes at most \(L\). It still counts all objects of size at most \(L\) since the size is additive. For \(Q\) large take \(u=K/Q\) and \(z=(1-H\log Q/Q)/Q\) with fixed constants, first choosing \(K\) large and then \(H\) large. At \(w=z(1+u)^2\), both right sides of (1) are bounded by \(\sum_{n\le L} c_n w^n\) when the unknown is set to \(u\). For large \(Q\), \(Qw\le1-H\log Q/(2Q)\). The \(n=1\) term is at most \(c_1/Q\), the terms \(2\le n\le4\) contribute \(O(Q^{-2})\), and the terms from 5 to \(\sqrt Q\) are bounded by a geometric tail with ratio \(C/\sqrt Q\). From \(\sqrt Q\) to \(Q/(2C)\) use \(Cn w\le1/2\). Beyond \(Q/(2C)\) the geometric tail with ratio \(Qw\) contributes \(O(Q^{-2})\) for sufficiently large \(H\). The total is below \(u<1\). Iteration bounds the truncated \(D(z)\) by \(u\) and then the truncated \(B(z)\) by 1. Hence \(T\le1/z\), proving (4). The same argument with a fixed sufficiently small \(z\) gives a uniform bound on \(T\) if \(Q\) stays bounded. This adapts the [finite-cutoff prime extraction for simplicial spheres](negative-cost-simplicial-sphere-joins.md) to generalized spheres without subdivision or a size shift.

There is also a universal restriction from a fully simplicial subfamily. In a fixed tetrahedron of the boundary of the 4-simplex perform recursively ordered stellar subdivisions. Relative to an order on the original four corners there are four independent child slots. After a nonempty subdivision the first centre is the unique interior vertex adjacent to all four original vertices. Every later vertex belongs to a single child and has no edge to that child's missing original corner. This recovers the rooted tree recursively. Forgetting the seed and its order costs at most a polynomial in the size, by marking the original five vertices. A tree with \(k\) internal nodes gives a simplicial core of size \(5+3k\) with \(2(5+3k)\) eligible faces. The series for these trees satisfies \(F=1+tF^4\), with radius \(27/256\) (maximize \((F-1)/F^4\)). Applying (1) to this stock gives
\[
               z^3(1+D(z))^6\le 27/256\qquad(0<z<R). \tag{5}
\]
This is an explicit necessary condition for a finite supersolution at the least fixed point.

In fact the additive difference in (4) tends to zero:
\[
                         0\le T-Q=O(1/Q)\qquad (Q\to\infty). \tag{6}
\]
Two features improve the estimate. The [all-manifold count](../sharp-multiscale-planar-links.md) bounds \(b_n\le(Cn^{1/3})^n\), including the polynomial cost of a flag in \(C^n\). Also, no single-tetrahedron face qualifies for \(D\). In a single tetrahedron, the two paired faces have the same multiset of true vertices. Therefore the omitted corners in each pair represent the same vertex; there are at most two true vertices in all.

Take \(u=K/Q^2\), \(w=(1-H\log Q/Q^3)/Q\), and \(z=w/(1+u)^2\), with absolute constants chosen large enough. Bound the positive-rim right side in (1) by \(\sum_{2\le n\le L}c_nw^n\). Sizes two through six contribute \(O(Q^{-2})\). Up to \(Q\), the terms from seven on are bounded by the tail of a geometric series with ratio \(C Q^{-2/3}\). From \(Q\) up to \((Q/(2C))^3\) use ratio \(1/2\). Above this threshold use \(c_n\le Q^n\); the geometric tail has size at most \(O(Q^3)\exp(-H\log Q/(8C^3))\). Choose \(H\) large enough to make this \(O(Q^{-3})\), then \(K\) to bound the sum by \(u\). The other right side in (1) has the additional \(n=1\) term and is still below 1. Consequently \(T\le1/z=Q+O(1/Q)\). The finite-cutoff estimate for the [smaller class defined using signed edge words](splitting-matched-singular-triangles-in-sphere-tables.md) also applies to one-vertex spheres.

## Insertions on folded faces of highly connected dual graphs

There is a separate lower inequality even on faces where all three corners agree. Let \(H_4\) count flagged sphere triangulations whose dual graph has no two-edge cut. Then
\[
                      B(z)\ \ge\ H_4\bigl(z(1+D(z))^2\bigr)
\]
coefficientwise. No restriction on the true vertices or physical edges of a parent face is needed. Insert a framed slit ball on each chosen face of the parent. To see sphere preservation at a folded site, first attach the incoming ball along one triangular bank of the *parameter* tetrahedron. This again gives a ball with the same parametrized four-triangle boundary; reapply the original face maps. Iterate at the other sites. This also allows self-adjacent tetrahedra.

In the final dual graph find the class of the marked tetrahedron under inseparability by at most two edges. This is precisely the original set of tetrahedra. Between any two distinct original tetrahedra the parent supplies at least three edge-disjoint paths, since its dual is connected and every cut has even size. Each use of a replaced edge can follow a path through its own connected inserted ball from bank to bank. The lifted paths are still edge-disjoint. Conversely the two boundary face pairings separate each entire insertion from the marked tetrahedron. The components outside the recovered class are the individual balls. Read their two boundary charts in their own face tables, where the three boundary vertices and edges are distinct. Matching these charts restores every parent face and shows which framed ball it received. Canonical bank and corner orders from the recovered parent flag distinguish all choices, proving the inequality.

When the parent has one true vertex, restrict the children to the series \(D_3\) of eligible flagged spheres with exactly three true vertices. Their slit balls have no interior vertex. The output still has one true vertex. Thus the same zero-cost insertion gives \(A_1(z)\ge H_{4,1}(z(1+D_3(z))^2)\) for the corresponding one-vertex series. These inequalities describe actual sphere counts; controlling the highly connected inputs under further composition remains necessary to obtain unbounded growth from this construction.
