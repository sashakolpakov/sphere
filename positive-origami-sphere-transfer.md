# A linear, reversible transfer from tetrahedra to positive origamis

Let $K$ be an unlabelled generalized triangulation of a closed connected orientable PL 3-manifold, with $T$ tetrahedra. There is a transitive pair of permutations $(x,y)$, considered up to simultaneous relabelling, on
\[
 m=6T+2k\le 10T,\qquad 0\le k\le 2T .
\]
The permutation $y$ has exactly $2T$ cycles of length three and $k$ cycles of length two. The commutator has exactly $4T$ cycles. Compressing the associated square-tiled surface along its horizontal and vertical centre curves on opposite sides, then capping the spherical boundary components, recovers the manifold of $K$. For each output pair at most $2^k$ original unlabelled tetrahedron tables occur. There is no restriction on the number of cycles of $xy$.

Hempel attributes the two-permutation construction to Montesinos. In *Positive Heegaard diagrams*, pp. 203–204, he identifies the two successors with travel along the oriented curves and the commutator cycles with the complementary disks of a transitive diagram. His Theorems 2.3 and 2.6 give manifold-preserving permutation moves and connect efficient representations of the same closed manifold. The full primal and dual meridians used here give the tetrahedron bound, the cycle lengths and the inverse to individual face pairings. [Hempel, §1](https://smm.org.mx/boletin_anterior/v10/ne.pdf#page=198) · [Hempel, §2](https://smm.org.mx/boletin_anterior/v10/ne.pdf#page=207) · [Montesinos, *Representing 3-manifolds by a universal branching set*](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/representing-3manifolds-by-a-universal-branching-set/A192621DFB5C5D4310CDD33BBCDC27DA)

## A filling diagram with one triple per paired face

Use the common boundary of a regular neighbourhood of the full primal 1-skeleton and the complementary regular neighbourhood of the full dual 1-skeleton. On the primal side take the meridian $\alpha_e$ of every edge tube. On the dual side take the meridian $\beta_f$ of every face tube. Cutting both systems on their respective sides reduces the two handlebodies to balls, including when a system has redundant disks. The surface genus is $E-V+1=T+1$ by the Euler formula and the $2T$ paired faces.

Each $\beta_f$ runs once around its parameter triangle and meets the three edge meridians at its three side occurrences. Thus there are $6T$ crossings, counting multiplicities even when two sides have the same physical edge. After cutting the surface along the primal meridians each vertex sphere has a hole at each edge germ. The dual meridian arcs are the edges of the vertex link truncated at these holes. Their complementary disks are its parameter triangles, one per tetrahedron corner. This gives a filling diagram with exactly $4T$ complementary disks.

Conversely, cutting along the dual meridians separates the tetrahedra. Each piece is a sphere with four holes, one for each parameter face. The six primal arcs join the hole pairs in the tetrahedral pattern. Along each paired hole the three arc endpoints specify which of the three parameter sides correspond. Matching the sides determines the affine map of triangles. This recovers the entire unlabelled table, including identifications between different facets of the same tetrahedron.

## Removing signs without changing the four outside sectors

Orient the surface and all primal curves. Orient each dual curve to make the majority of its three crossings positive. At most one crossing on each dual curve is negative, hence the number $k$ of negatives is at most $2T$. Apply the standard stabilization and handle slides at those crossings in disjoint disks. Each old negative crossing is replaced by three positive crossings in a once-punctured torus with the same four exterior curve ends. The old primal and dual arcs miss each other in the new patch. Each meets the new curve of the other family once, and the two new curves meet each other once. Thus the valences of all old meridians stay the same and both new curves have valence two. These are stabilizations and changes of meridian disks in the actual two handlebodies. [Hempel, p. 1](https://arxiv.org/pdf/math/9912087#page=1) · [Mihalache, local picture](https://tohoku.repo.nii.ac.jp/record/2002598/files/240326-Mihalache-3503-1.pdf#page=36)

Cutting the punctured torus along its two new curves gives an annulus, with the old patch boundary on the outside. Cutting the two old arcs at their crossings with the new curves yields four disjoint arcs from the outside to the inside boundary. They divide the annulus into four disks, each containing exactly one old boundary interval. Each old complementary sector is therefore replaced relative to its interval. The diagram remains filling with $4T$ disks. Its genus is now $T+1+k$ and its crossing count is $m=6T+2k$.

## The square-tiled surface, returns and inverse

Index one square by each positive crossing. Its right and top neighbours are given by the successors $x,y$ along the oriented primal and dual curves. The positive cyclic order at every crossing and the disk complements identify the square surface with the stabilized surface, carrying horizontal and vertical centre curves to the two meridian families. In particular the successor group is transitive. Square vertices correspond to commutator cycles, so there are $4T$ such cycles. Equivalently $m+2-2(T+1+k)=4T$. The vertical cycles have the stated lengths because every old dual curve has valence three.

In the free group on the two directions, take the stabilizer of a square. Its returns are the full lifted cycles of a specified word, based on all sheets via paths. Capping the punctures of the covered once-punctured torus kills exactly the returns of the commutator. Attaching the two families of compression disks kills the returns of $x$ and $y$. Thus the quotient by these three return families is precisely the fundamental group of the original manifold. Replacing $[x,y]$ by $[x,y^{-1}]$ gives the same normal subgroup since the latter is conjugate to the former's inverse. The permutation action factors through $\mathbb Z*C_6$ because $y^6=1$ on sheets. Stabilizers in that free product can have torsion, as seen at a length-three vertical orbit.

For the inverse, the length-two vertical cycles identify precisely the $k$ new dual curves. Mark one of the two crossings on each, indicating where it intersects its own new primal curve. In a true output that primal cycle has length two and the other crossings on the two new curves specify positions on the two old curves. Delete the marked curve pairs and replace each such pair of positions by one negative crossing. Preserve the order on all surviving old curves and give the remaining crossings positive signs. This recovers the signed cyclic incidence diagram and its ribbon surface, since every complementary region is a disk. Cutting along the recovered dual meridians now gives the original tetrahedra and their face maps as above. The $2^k$ mark choices bound the fibre even in the presence of symmetries.

In particular, if $S_T$ counts unlabelled $T$-tetrahedron sphere tables and $O_{T,k}$ counts simultaneous-conjugacy classes of transitive pairs with the displayed cycle data and trivial quotient by the three families of lifted curves, then
\[
 S_T\ \le\ \sum_{k=0}^{2T}2^k O_{T,k}.
\]

## The native commutator cycles and their ambient group

In the positive diagram obtained immediately from the tetrahedra, every cycle of $\kappa=[x,y]$ has length two or three. Its cycle type is
\[
 2^{\,6T-2k}3^{\,2k-2T},\qquad T\le k\le 2T.
\]
Each original complementary disk is a triangle of a vertex link truncated at its three vertices. Its boundary is a hexagon alternating three primal and three dual sides. In one sign patch, the inner square described above has one endpoint of an old arc on each of its four sides. Consecutive endpoints enclose exactly one square corner. Each of the four replacement sectors therefore has three crossings along its inner boundary path, in place of the original single corner.

An original hexagon with $j$ negative corner occurrences becomes a polygon of length $6+2j$. Each of its three dual sides runs between two distinct positions of a degree-three dual curve. At most one endpoint of that side can be negative by the majority orientation. This gives $j\le3$ even when the same curve or physical side occurs more than once on the hexagon. In a positive square diagram a complementary polygon has $4\ell$ corners at a commutator cycle of length $\ell$, by tracing the four turns about a base torus vertex. Thus $j$ is one or three and $\ell$ is two or three, respectively. The $4T$ old disks account for $4k$ negative corner occurrences, since each negative crossing has four sectors. This gives the stated multiplicities and lower bound on $k$. The native counting inequalities also hold when the unrooted, rooted and fixed-permutation counts are all restricted to this exact commutator type.

Consequently every native action factors through
\[
 G=\langle x,y\mid y^6=[x,y]^6=1\rangle .
\]
Writing $a=y$, $b=xyx^{-1}$ identifies $G$ with the HNN extension of $\langle a,b\mid a^6=b^6=(ba^{-1})^6=1\rangle$ with stable letter $x$ and relation $xax^{-1}=b$. The base is the orientation-preserving triangle group $\Delta(6,6,6)$, in the generators $b,a^{-1}$. Both associated cyclic subgroups have order six, as also witnessed by sending $a,b$ to the same generator of $C_6$. For a native transitive action, every conjugate of $y^6$ and of $[x,y]^6$ in the free group is a power of a corresponding based return. Hence the full normal subgroup defining $G$ already lies in the return subgroup of the square stabilizer. Passing to its image in $G$ preserves the quotient by the three families of lifted curves. This factorization applies before the single-circuit stabilization below.

**A normal subgroup of index 24.** Write $V=C_3\times C_2\times C_2$ additively and let $Q=V\rtimes\langle\tau\rangle$, where $\tau$ is an involution acting by $(u,v,w)\mapsto(-u,w,v)$. Send $x$ to $\tau$ and $y$ to $a_0=(1,1,0)$. Then $xyx^{-1}$ maps to $b_0=(-1,0,1)$. The three elements $a_0,b_0,b_0-a_0$ all have order six, and $2a_0,3a_0,3b_0$ generate $V$. The map $G\to Q$ is therefore onto, and its kernel $K$ has index 24.

On the triangle group the image is $V$. To see its kernel geometrically, take the connected regular degree-12 cover of the three-holed sphere with cuff monodromies $b_0,-a_0,a_0-b_0$. Each cuff has two lifts of degree six. Capping those six circles kills exactly the lifted sixth powers defining the triangle group. The capped surface is closed and orientable with Euler characteristic $12(-1)+6=-6$, so the triangle kernel is $\pi_1(\Sigma_4)$, where $\Sigma_4$ is the closed orientable genus-four surface. On the Bass–Serre tree of the HNN extension, the quotient by $K$ has $[Q:V]=2$ vertices and $[Q:\langle a_0\rangle]=4$ unoriented edges. The vertex groups are conjugate copies of the triangle kernel. The edge groups are trivial because the order-six edge group injects into $Q$. The connected quotient graph has cycle rank three, giving the torsion-free decomposition
\[
 K\cong\pi_1(\Sigma_4)*\pi_1(\Sigma_4)*F_3 .
\]

**Unrestricted subgroup counts.** Put $Z_n=\sum_{\chi\in\operatorname{Irr}(S_n)}\chi(1)^{-6}$. The surface character formula and the free product give
\[
 h_n=|\operatorname{Hom}(K,S_n)|=(n!)^{17}Z_n^2,\qquad
 s_n(K)=n[z^n]\log\!\left(1+\sum_{j\ge1}\frac{h_j}{j!}z^j\right)
          \sim 4n(n!)^{16},
\]
where $s_n(K)$ counts index-$n$ subgroups. Each surface contributes $(n!)^7Z_n$, and $Z_n\to2$. The logarithm is taken as a formal power series and extracts connected labelled actions. Among uniform homomorphisms the three free generators are independent uniform permutations. The probability that they have a common invariant proper subset is at most $\sum_{1\le j\le n/2}\binom nj^{-2}=O(n^{-2})$. Thus asymptotically all homomorphisms are transitive, with $(n-1)!$ labellings per subgroup at a fixed root. For $L\le K$ of finite index, both $y$ and $\kappa$ have only six-cycles on $G/L$, since they have order six in $G/K$ and their sixth powers vanish in $G$. Native stabilizers in $G$ have the two- and three-cycle profiles above. [Mulase–Yu, Theorem 1.1](https://arxiv.org/pdf/math/0209008#page=1) · [Liebeck–Shalev, Theorem 1.1](https://www.ma.imperial.ac.uk/~mwl/fuchs.pdf#page=4)

The native local profiles can also be counted directly in $G$. Fix $y_0$ in an allowed conjugacy class $Y\subseteq S_m$ and prescribe the commutator class $D$. Then
\[
 \#\{x\in S_m:[x,y_0]\in D\}
 =|D|\sum_{\chi\in\operatorname{Irr}(S_m)}
        \frac{\chi(Y)^2\chi(D)}{\chi(1)}.
\]
Indeed $xy_0x^{-1}$ runs through $Y$ with constant multiplicity $m!/|Y|$. Apply the class multiplication formula to the two factors of $(xyx^{-1})y^{-1}$, then average over $y\in Y$. Symmetric-group classes are invariant under inversion. Multiplying by $|Y|$ counts all labelled pairs of the prescribed types. In the exponential generating function for these pairs, marking the cycle counts of $y$ and $\kappa$ and taking the formal logarithm extracts the transitive contribution. [Liebeck–Shalev, Lemma 3.1(i)](https://www.ma.imperial.ac.uk/~mwl/fuchs.pdf#page=27)

For a native stabilizer $H\le G$, the remaining group test can be read on its Bass–Serre graph. The graph has one vertex for each orbit of $\langle a,b\rangle$ and one edge for each $y$-cycle. Cutting the punctured square torus along the vertical curve gives a three-holed sphere with cuffs $a,b^{-1}$ and a conjugate of $\kappa^{\pm1}$. Its lifted components, capped at all cuffs, are precisely the surfaces obtained by cutting the native square surface along all vertical curves and capping the resulting boundaries. Each is a sphere because the vertical meridian disks cut their handlebody into balls. There are $T$ such spheres because the total Euler characteristic after cutting and capping is $2-2(T+1+k)+2(2T+k)=2T$. Killing the returns of $y,\kappa$ also kills the conjugate $b$-returns, so every vertex group becomes the group of its capped sphere and every cyclic edge group dies. The remaining group is free on the cycles of a connected graph with $T$ vertices and $2T+k$ edges. The sphere condition is exactly that the $x$-returns normally generate this free group of rank $T+k+1$.

### The triangle-group block at one tetrahedron

Each native orbit of $\Delta=\langle a,b\rangle$ comes from a single parameter tetrahedron. Give the tetrahedron an orientation-preserving labelling and direct each of its six edges by the chosen orientation of the corresponding primal meridian, using the right-hand rule. This gives a tournament on its four vertices. Write $d$ for the number of its transitively oriented triangles. The orbit has degree $s=6+d$, four original cuffs of width three and $d$ auxiliary cuffs of width two over the two vertical boundaries of the base pants. Its four remaining cuffs, over the commutator, have widths $2^{6-d}3^{d-2}$ in multiplicity notation. In particular every block has degree eight, nine or ten.

To see exactly where the patch goes, cut one sign patch along its new vertical circle. The punctured torus becomes a pair of pants. The old vertical arc has both ends on the original boundary. It separates the two new cuffs because the new horizontal seam joins the cuffs and crosses this arc once. Cutting along the arc gives two annuli, one on each original side, each with one new cuff. Thus cutting along *all* vertical curves adds a hole on each side of the corrected face and preserves the original four-holed tetrahedron pieces as separate components with these extra holes. This counts parameter-face occurrences even when both belong to one tetrahedron. Capping at the commutator punctures restores these pieces. Over either vertical base cuff the sum of widths is $s$, so $2s=4\cdot3+2d$. The lifted pants have Euler characteristic $-s$. After capping all cuffs the piece is a sphere, so there are $s+2-(4+d)=4$ commutator cuffs. Their widths sum to $s$ and each has width two or three by the native commutator calculation above. This gives the stated multiplicities.

In an oriented parameter face the three crossing signs compare its boundary traversal with the three edge directions, up to a simultaneous reversal. The majority choice therefore corrects exactly the long edge of a transitive triangle and no edge of a cyclic triangle. This proves the description of $d$ and shows that the local diagram, including the placement of every corrected site, is determined by the six edge directions using the fixed sign patch. All $2^6$ choices occur locally, for example by extending the six directions over the other edges of the boundary of a four-simplex. There are consequently at most $64$ marked oriented block types before forgetting the tetrahedron labels. Also $d=\sum_v\binom{\deg^+(v)}2$ counts transitive triangles by their source, and $2\le d\le4$ since the four outdegrees sum to six. On either vertical side the numbers $(p,q)$ of width-three and width-two cuffs satisfy $3p+2q=6+d$. The two sides have profiles $(2,1),(2,1)$ for $d=2$, $(1,3),(3,0)$ in either order for $d=3$, and $(2,2),(2,2)$ for $d=4$. In a native table each width-two cuff is attached to a specified corrected width-three face occurrence. Its partner is determined by the old face pairing, and the two-site identification matches the new horizontal intersection to its mate and the old one to its mate. Arbitrary changes of the width-two partners are counted separately below.

**A fixed virtually free group for the marked blocks.** Let $N$ be the intersection of the permutation kernels of $\Delta$ on these blocks and put $P=\Delta/N$. Thus $|P|\le(10!)^{64}$. The tournament directed by a total ordering has $d=4$, so the two vertical elements $\bar a,\bar b$ each have both two- and three-cycles on this block. Both have order six in $P$. The HNN extension

\[
 J=\langle P,x\mid x\bar a x^{-1}=\bar b\rangle
\]

is virtually free. Indeed the regular permutations of $P$ given by $\bar a,\bar b$ are conjugate as both consist of six-cycles. Choosing a conjugator gives an action of $J$ on $|P|$ letters whose kernel intersects each conjugate of $P$ trivially. It acts freely on the Bass–Serre tree and is free of finite index. [Finite graphs of finite groups and virtually free groups](https://link.springer.com/article/10.1007/s00209-025-03690-1)

Every connected assembly of these blocks using width-preserving, cyclically compatible cuff identifications factors through $J$ with its full return quotient preserved. Indeed $N$ fixes every sheet. At any sheet its elements lie in the local triangle stabilizer, whose quotient by the returns around the three cuffs is the fundamental group of the capped block sphere. Thus every conjugate of $N$ in $G$ is killed by the based $y,\kappa$ returns, including the returns of $b=xyx^{-1}$ through the $y$ family. These conjugates normally generate the kernel of $G\to J$. Passing to the square stabilizer in $J$ and then killing the horizontal returns gives exactly the same completed group when the vertical and commutator returns are included. For any such assembly triviality of this group gives a sphere by the compression and capping argument below.

## Joining all cycles of the product

Write permutations on the right, so $s^{xy}=(s^x)^y$. Suppose a connected positive filling diagram has $m>0$ crossings and $P=xy$ has more than one cycle. There is a crossing $s$ such that $u=s^{x^{-1}}$ and $s$ lie in different $P$-cycles. Otherwise $x$ preserves every $P$-cycle and $y=x^{-1}P$ does too, contrary to transitivity. Set $t=s^x$. Since $s$ is not fixed by $x$, the horizontal arc from $s$ to its next crossing $t$ has distinct endpoints.

Take a thin rectangle about this arc, extending slightly past both ends. A parallel arc $\gamma$ on its left crosses exactly the two outgoing vertical strands, once just after $s$ and once just after $t$, and misses every horizontal curve. Its endpoints lie in open sectors. Push the interior of $\gamma$ into the horizontal handlebody, disjoint from the old meridian disks, and transfer a neighbourhood of the resulting boundary-parallel arc to the vertical handlebody. This is a stabilization. The bridge disk on the horizontal side has boundary following $\gamma$ and returning longitudinally along the new tube. The new vertical meridian goes once around the tube. The new horizontal curve meets both old vertical strands positively in the direction of $\gamma$ and meets the new meridian once. Orient that meridian to make the last crossing positive as well. This realizes the two specified insertion positions geometrically in the setting of Hempel's easy handle insertion. [Hempel, Lemma 2.5 and its proof](https://smm.org.mx/boletin_anterior/v10/ne.pdf#page=206)

The diagram stays filling. Cut the tube along its new meridian, so its two halves collar the drilled foot circles. In the old complementary disks, the two end segments of the new horizontal curve now join separate foot circles to old boundaries. Cutting these disjoint arcs removes the two holes, also when the feet occupy the same old disk. The middle segment between the vertical crossings cuts one of the resulting disks into two. The number of complementary disks increases by exactly one.

Call the tube intersection $a$ and the two intersections on $\gamma$ in order $b,c$. The new $x$ is the old $x$ together with $(a\,b\,c)$. The new $y$ fixes $a$ and inserts $b,c$ after $s,t$ respectively. In the product the changed paths are
\[
 u\longrightarrow b\longrightarrow s^P,\qquad
 s\longrightarrow c\longrightarrow a\longrightarrow u^P.
\]
All other old successors remain. The two selected $P$-cycles therefore merge. Repeating $q=c(P)-1$ times gives a single cycle on $M=m+3q\le 4m-3$ symbols, representing the same manifold. Marking the old symbols suffices to reverse the whole sequence. Skip the other symbols in each cyclic successor list and discard cycles containing no marked symbol.

To preserve the original vertical cycle lengths, exchange the two curve families and reverse the surface orientation before applying the construction, then exchange them back. The products $xy$ and $yx$ are conjugate. Each move now retains all old vertical cycles and adds one vertical three-cycle. For the native diagram above, $c(x)=E+k=T+V+k$ and $c(y)=2T+k$, where $V$ is the number of original vertices. The connected orientable bipartite map with edge set the $m$ symbols and vertex rotations $x,y$ has $c(xy)$ faces. Its Euler characteristic is at most two, so
\[
 q=c(xy)-1\le m+1-c(x)-c(y)=3T+1-V\le3T,\qquad
 M=6T+2k+3q\le19T .
\]
The final $y$ has $k$ two-cycles and $2T+q$ three-cycles. The commutator has $4T+q$ cycles, so their count minus the number of vertical three-cycles gives $2T$. To recover a native pair it suffices to mark which $2T$ vertical three-cycles were old and retain those together with every two-cycle. Including the native inverse, at most $2^k\binom{2T+q}{2T}\le2^{7T}$ original unlabelled tables give one final pair. Numbering the sheets along the product sets $xy=(1\,2\,\dots\,M)$ and makes $x$ recoverable from $y$. The only remaining choice of origin acts by cyclic rotation. Thus a single permutation with cycles of lengths two and three carries the sphere test and the counting transfer.

## Rooting, a fixed vertical permutation and the reverse estimate

Fix a labelled permutation $y_0$ of type $2^k3^{2T}$ on $m$ letters. Let $L_{T,k}$ count the permutations $x$ for which $\langle x,y_0\rangle$ is transitive, the commutator has $4T$ cycles and the quotient by the three families of lifted curves is trivial. Let $p_{T,k}$ count the corresponding isomorphism classes with one distinguished square. Then
\[
p_{T,k}=\frac{mL_{T,k}}{2^k k!\,3^{2T}(2T)!},
\qquad O_{T,k}\le p_{T,k}\le mO_{T,k}.
\]
The denominator is the order of the centralizer of $y_0$. It acts freely on a valid $x$ together with a distinguished letter, since an automorphism commuting with a transitive pair is determined by the image of that letter. Forgetting the root gives the inequalities.

Any transitive pair gives a connected closed orientable square surface after its vertices are filled. Attach the horizontal and vertical compression handles on opposite sides of its product with an interval. This constructs a compact orientable manifold with the quotient by the three families of lifted curves as fundamental group. When this group is trivial, duality gives $H_1(\partial M;\mathbb Q)=0$, so every boundary surface is a sphere. After capping, the closed manifold is $S^3$ by Poincaré. Thus testing the return group requires no manifold promise.

For a bounded-cell reverse realization use black and white copies of the $m$ sheets. Four fixed-point-free involutions $A,B,C,D$ exchange the two copies. Let $A$ match equal labels and prescribe $AB=x,\ BD=y,\ CA=y^{-1}$ on black sheets in path order. These specify $B,D,C$ uniquely, including their inverses on the other colour. In the even subgroup put $z=DC$, $t=CA$, so $xyzt=1$. Besides the involution relations, the cubic returns give the cuffs $x,y,z,t$ and the two classes $yt,xz$ up to inversion and conjugacy. The word $yt$ fixes every black sheet, so all its lifts kill its full normal closure in the even group. Then $z=y^{-1}x^{-1}y$ and $xz=[x,y^{-1}]$, giving exactly the quotient by the three families of lifted curves above. The black action is transitive, hence the whole cubic cover is connected. This computation permits any number of cycles of $AD=xy$. [Cubic return words, primal cells and vertex links](even-cubic-sphere-subgroups.md)

With trivial return quotient this compactified cubic cover is a sphere. Subdivide its fixed primal cell types into tetrahedra by their flags. The result has at most $Cm$ tetrahedra. Mark each tetrahedron and its facets with its role in the fixed subdivision, retaining the base cell types and sheet bipartition. These are finitely many local labels. Joining flags inside old cells and reading their paired boundary facets recovers the arrow table. Spanning-tree normalization gives the four involutions up to common sheet relabelling, and restricting $AB,BD$ to black sheets recovers the original pair. Consequently
\[
 O_{T,k}\ \le\ C^m\sum_{1\le n\le Cm}S_n
\]
for an absolute $C$. Together with the forward inequality this makes a uniform exponential bound for these origami counts equivalent to an exponential bound for all sphere triangulations.

## Re-pairing all degree-two cuffs of a native diagram

Fix the positive diagram of a closed connected orientable triangulated manifold $M$ before the product-cycle stabilizations. Keep the individual pants covers and every length-three cuff identification, including its end bijection. Re-pair the $k$ outgoing length-two cuffs arbitrarily to the $k$ incoming length-two cuffs, allowing either cyclic shift on each pair. These are indexed choices on the fixed pieces. Algebraically replace $x$ by $xu$, where $u$ permutes the length-two cycles of $y$ with arbitrary shifts and fixes all other symbols. Both $y$ and $xyx^{-1}$ stay fixed, so the pants covers and their third cuffs stay fixed as well.

For each old primal edge $e$, let $k_e$ count the negative crossings on its oriented meridian before the sign patches. Among the $2^k k!$ possible re-pairings, the exact number giving $S^3$ is
\[
 {\bf1}_{M\cong S^3}\prod_e \operatorname{Cat}_{k_e},
 \qquad \operatorname{Cat}_j=\frac{1}{j+1}\binom{2j}{j}.
\]
In particular the product is at most $4^k$. The count retains the individual sites throughout.

Cut along the new length-two vertical curves first and cap their two spots. Inside each sign patch this restores a disk. The surviving old vertical arc is isotopic in that disk, relative to its ends, to the original arc. Cutting along the old vertical curves now recovers the tetrahedron spheres and the original length-three cuff adjacencies. Hence the graph of the fixed length-three pairs contains a spanning tree on those spheres. Glue along the tree to obtain one sphere with spots. Its remaining pairs present the free group of the vertical handlebody, with the tree letters omitted. The horizontal meridians give its relators, including any redundant ones.

In sign patch $i$ denote the crossings old-horizontal/new-vertical, new-horizontal/old-vertical and new-horizontal/new-vertical by $A_i,B_i,C_i$, respectively. Leave the two spots at each new vertical cuff unmatched and follow the horizontal arcs through all the fixed identifications. The path through $B_i$ on the new horizontal circle connects the two $C_i$ ends of that cuff. From the other site $A_i$ on its outgoing spot the old horizontal circle goes to the incoming spot at $A_j$, where $j$ is the next negative site on that same old meridian. Thus each old $e$ with $k_e>0$ supplies one cyclic polygon of $2k_e$ spots. Its sides alternate incoming and outgoing, with the two sides of each original cuff consecutive. Each old meridian with no negative sites gives an already closed relator.

The low-valence matching theorem applies to this spotted sphere. Sewing the polygon sides produces closed surfaces whose edges are the new generators and whose vertices are the horizontal relators using them. Their incidence matrix over $\mathbb F_2$ is the matrix of those generators against the relators. Triviality of the group requires these rows to be independent, so each surface has a tree as its one-skeleton. Euler characteristic then forces a sphere with one polygon. Its sides are matched noncrossingly, with reversed boundary directions. Conversely, eliminating adjacent paired sides in any such matching leaves the same one relator per polygon, the cyclic product of the intervening fixed words. This argument accommodates any number of horizontal relators. [Low-valence matching theorem and elimination proof](low-valence-heegaard-matchings.md)

Every noncrossing match on an alternating even polygon pairs opposite parities. It therefore respects the prescribed incoming and outgoing cuff types, and its forced end bijection is one of their two permissible shifts. The native mating itself is among these choices. Its consecutive sides identify the two $C_i$ ends and the two $A_i$ ends separately, reversing the polygon directions. The common effective group of all the noncrossing choices is consequently $\pi_1(M)$. With trivial group the compression manifold has spherical boundary and gives $S^3$ upon capping. All other matchings already fail full rank over $\mathbb F_2$.

More generally, fix planar pants-cover pieces and all their length-three pairs with end bijections, assuming this last incidence graph is connected and that all remaining cuffs have length two. The same spanning-tree reduction gives the spotted-sphere calculation. With $k$ unpaired cuffs on each side, all sphere completions are among the noncrossing pairings on the resulting polygons. Their total number is at most $4^k$, and the effective group of any admissible noncrossing completion depends only on the fixed data.

### Allowing new partners at the length-three cuffs

Fix indexed native tetrahedron blocks. Let $h$ be any pairing, including cyclic shifts, of outgoing length-three cuffs to incoming ones for which the graph on blocks is connected. Cap every separate length-two spot by a disk and join its two strand ends by an arc in that disk. In each sign-patch annulus the old horizontal strand ends at $A_i$. The cap arc continues it to $C_i$, and the segment of the new horizontal circle from $C_i$ to $B_i$ takes it to the site on the original triangular face. The annulus becomes a disk on capping. This restores the original four-holed sphere with its six tetrahedral arcs inside each block, before any partners are specified.

The three-site bijections in $h$ now give affine maps of parameter faces. Write $L_h$ for this raw table of oriented tetrahedra. The incoming and outgoing identifications reverse the induced boundary orientations. A direction around the circular link of an edge induces consistent longitudinal directions through its wedges using the tetrahedron orientations. Removing open vertex neighbourhoods therefore gives a compact orientable manifold $L_h^\circ$. The vertex links may have positive genus.

For an edge $e$ of $L_h$, let $\ell_e(h)$ count the cap arcs along its dual attaching circle. Each horizontal path between loose spots goes from an outgoing end to an incoming end. Turning across a cap joins two ends of the same polarity and reverses the direction of traversal along the horizontal strands. Thus the successive spots on each attaching circle alternate and $\ell_e(h)$ is even. The circle follows precisely the cyclic sequence of intervening words of its polygon, each read in the direction of that traversal. With no cap arcs it gives an already closed word. The effective presentation from noncrossing elimination is consequently the dual edge presentation of $L_h^\circ$, with a spanning tree of its dual graph contracted. If its group is trivial, Poincaré–Lefschetz duality gives $H_1(\partial L_h^\circ;\mathbb Q)=0$, so every vertex link is a sphere. Capping and applying Poincaré gives $S^3$.

The exact number of indexed length-two completions over $h$ giving $S^3$ is therefore
\[
 {\bf1}_{\,|L_h|\cong S^3}\prod_{e\,\text{edge of }L_h}\operatorname{Cat}_{\ell_e(h)/2}.
\]
Every noncrossing choice supplies a legal shift because of the alternating polarities. Summing over connected length-three pairings incorporates their variation. The Catalan weight is at most $4^k$ since each of the $2k$ spots occurs once. Determining how many of the length-three pairings give sphere tables is still required.

## A test on one permutation

The [pure-triple construction](worklogs/recoverable-mergers-and-the-pure-triple-sphere-fraction.md)
restricts the variable permutation to three-cycles, retains the original
triangulation, and realizes each successful input with \(m\) triples
on just \(2m\) tetrahedra. A choice of root and four vertex ranks bounds
the number of readings of each unmarked output by \(48m\).

Fix $c_n=(1\,2\,\ldots\,n)$. Let $A_n$ count the permutations $\rho\in S_n$ all of whose cycles have length two or three and for which
\[
 (x,y)=(c_n\rho^{-1},\rho)
\]
has trivial quotient by the three families of lifted curves. These pairs are transitive since $xy=c_n$. They correspond exactly to the rooted classes with the stated vertical cycles and a single $xy$ circuit. Numbering the sheets in circuit order starting at the root removes the cyclic relabelling ambiguity.

The single-circuit construction and its old-three-cycle inverse above give the forward inequality after choosing a root.
\[
 S_T\le 2^{7T}\sum_{n=1}^{19T} A_n,
 \qquad A_n\le C^n\sum_{1\le t\le Cn}S_t .
\]
For the second inequality use the marked cubic realization just proved and allow at most $n$ choices to restore the root, absorbed into $C^n$. Thus exponential boundedness of all sphere triangulations is equivalent to exponential boundedness of the counts $A_n$, with one permutation to choose and no subgroup or basepoint multiplicity left implicit.

**A bounded-commutator subclass.** Let $B_n$ count the same permutations as $A_n$ with every commutator cycle of length at most $75$. The native construction can also reach this subclass:
\[
 S_T\le 2^{7T}\sum_{n=1}^{19T}B_n,\qquad
 B_n\le A_n\le C^n\sum_{1\le t\le Cn}S_t.
\]
To choose the stabilizations, use the direct horizontal construction in the coordinate system obtained after exchanging the two colours. On the *original* cycles of $P=xy$, draw an edge for each original site $s$ between the cycles containing $s^{x^{-1}}$ and $s$. This graph is connected, since any union of its components is invariant under $x$ and $P$, hence under $y$. Choose a spanning tree. The old horizontal $x$-cycles stay unchanged throughout the direct construction. Each move merges the two current $P$-cycles of its tree edge, so every unused tree edge still joins distinct components. This uses one distinct original site per move. Exchanging the colours back preserves the vertical two- and three-cycle profile and the bounds already proved.

Each native complementary disk has at most $12$ corners. In one stabilization the only affected faces are the middle face on the chosen side of the old horizontal arc $s\to s^x$ and the faces in the sectors immediately across its endpoint vertical strands. Every old crossing and horizontal arc survives; the old corners keep their original incident sectors. The face modification cuts one face into two and does not join different faces. Thus every affected face descends from a native face incident at $s$ or $s^x$, even when some of the three current faces coincide. Each original crossing occurs at most once as a selected start and once as a selected end. At most $24$ moves therefore meet descendants of any one native disk. Each move adds twelve corner occurrences in total, and no old corners pass between different native ancestors. The sum of the final perimeters descending from the disk is at most $12+24\cdot12=300$. Every final commutator cycle consequently has length at most $300/4=75$. This restriction concerns the specified spanning-tree choice of moves.
