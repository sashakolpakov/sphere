# Full symmetric monodromy and an intrinsic origin for one-face chord diagrams

Let \(M\) be an arbitrary matching of \(2m\) positions in a rooted directed circle. At degree \(d=4m+204\) it gives an action of the fixed group \(\langle x,y\mid y^2=1\rangle\) with the following properties.

* The images \(\gamma=x\) and \(c=xy\) are full cycles. The image \(\pi=y\) is a fixed-point-free involution, so the chord diagram for \((\gamma,\pi)\) has one boundary component.
* The image group is \(\operatorname{Sym}(d)\). The labelled Schreier action after arbitrary sheet renaming recovers the original **rooted** matching \(M\). Thus all \((2m-1)!!\) choices give different conjugacy classes of point stabilizers. They also have different permutation kernels, since automorphisms of \(\operatorname{Sym}(d)\), for this \(d>6\), are inner.
* If the original circle and matching chords form a marked subcomplex of a \(T\)-tetrahedron \(S^3\), the [two-strip construction](two-bridge-ports-and-doubled-cyclic-graph-hosts.md) realizes the new record in an \(O(T+m+1)\)-tetrahedron \(S^3\). Knotting of the original circle and chords is allowed. Conversely the spatial graph used for that construction recovers a spatial host of the original matching at linear cost.

The unrestricted population is factorial. The lower-bound question in this population is how many actions have suitably small **geometric** realizations.

## A word with support on three consecutive sites

Number the \(d\) sites cyclically starting at zero and take \(\gamma\) to advance by one. Set \(\pi\) on the first twelve sites to
\[
 (0\,2)(1\,5)(3\,9)(4\,7)(6\,11)(8\,10).
\]
After these sites put 96 guard sites, then \(4m\) data sites, then 96 guard sites. On each block of four guard sites starting at \(i\) use \((i\,i+2)(i+1\,i+3)\). Replace each original site \(j\) by two adjacent sites \((j,0),(j,1)\). On the data set \(\pi(j,b)=(Mj,b)\).

The product of the twelve-cycle successor and the displayed twelve-site matching is a full cycle by direct calculation. The analogous data product is a full cycle because its square sends \((j,0)\) to \((j+1,0)\) in cyclic data order, and it exchanges the two phases. Each four-site guard also has a full product. Concatenation preserves this property: splicing the successor cycles of two disjoint blocks at their last sites cuts and joins their product cycles once. This proves that \(c=\gamma\pi\) is full.

Let \(w=\pi\gamma\pi\gamma^{-1}\), \(v=\gamma w\gamma^{-1}\), \(h=wvw^{-1}v^{-1}\), composing right to left. On a circle formed entirely of adjacent doubled sites, \(w\) fixes phase one pointwise: on \((j,1)\) the two \(\pi\) moves apply \(M\) twice with the intervening phase change. Hence \(v\) fixes phase zero and \(h=1\). This works with any matching of the doubled slots, including all the guard blocks.

Compare the actual action with this baseline by replacing just the twelve-site marker with three guard blocks. A word of length 20 in \(\gamma^{\pm1},\pi\), such as the expanded \(h\), agrees in both actions whenever its path misses these twelve sites. Outside the marker each generator step in a guard changes its position by at most two. The only exits from a guard are at its ends. Consequently the potentially affected sites lie within 40 guard positions of a marker end, and evaluating the word there uses at most another 40 guard positions. No such evaluation reaches the data. It therefore suffices to compute on the circle with no data and both guards. Omitting fixed points, direct composition gives
\[
h=(0\,3\,5\,10\,2\,d-3\,15)(1\,14\,9\,4\,12)(6\,8\,7).
\]
The locality argument transports that calculation to all \(m,M\). In particular \(h^{35}\) is a three-cycle on \(6,7,8\). Its translates under \(\gamma\) are all consecutive three-cycles. These generate \(\operatorname{Alt}(d)\), and the even-length cycle \(\gamma\) is odd. This proves the assertion about the image. The support point whose \(\gamma\)-predecessor is outside the three-point support is 6. Applying \(\gamma^{-6}\) recovers zero. Counting forward from zero then reads \(M\) with its original root and direction. The [verifier](verify_symmetric_one_face_marker.py) computes the local word and independently decodes all matchings through ten original sites after arbitrary test relabellings.

## Spatial cost and scope of the reduction

Along each old chord install two parallel strands in its tube. Split each old site into its two consecutive sites along the old rim, with the two registered strand feet. In a bounded ball on the root gap insert the marker and the fixed guards. Every vertex port has bounded degree, every chord carries two strands and the inserted ball is a fixed template. Thus a subdivision of the new rim-and-chord graph is a marked subcomplex of a sphere of size \(O(T+m+1)\).

In the cubic graph \(G(\gamma,c)\) write the three matchings as \(A_iB_i,A_{\gamma i}B_i,A_{ci}B_i\). Contract the middle matching, indexing the contracted vertex by \(i\) at its \(B\) end. The first matching becomes the rim, and the third joins \(i\) to \(\gamma^{-1}ci=\pi i\). Each \(\pi\)-pair thus has two parallel chords. Conversely double the spatial chords and split each vertex inside its own ball to install the middle matching, giving a sphere host for the cubic graph at the same asymptotic cost. The inverse contracts a matching using disjoint edge tubes and endpoint balls. It discards one copy of each chord, then removes the fixed insertion and suppresses unused twin sites on the rim. All these operations are on marked embedded graphs, with total chart size linear in the supplied triangulated pair. Applying the doubled two-strip theorem to \(G(\gamma,c)\) retains its permutation record in the resulting sphere. It does not assert the branched cover associated to an arbitrary symmetric-group representation has source \(S^3\).

Every input \(N\)-tetrahedron sphere already supplies an injective pair of full cycles \(Q,R\) on \(k=24N+9\) slots with a linear material host of \(G(Q,R)\). The identity and \(Q\)-edge matchings in that graph give a Hamilton circle ordered \(A_0,B_0,A_{Q0},B_{Q0},\ldots\); the third matching gives its chords. Root the circle using the intrinsic \(Q,R\) origin of the existing encoding. In \(Q\)-coordinates, the mate of the site \(B_i\) is exactly \(A_{R i}\). The resulting matching thus recovers the complete original face table. Applying the present construction with \(m=k\) proves that a single symmetric, one-face sector at \(d=96N+240\) has at least \(S_N\) distinct linearly hosted actions. [Two-cycle Euler inverse and the physical cubic host](exact-sectors-of-the-doubled-two-strip-roots.md#a-linear-genus-sector-already-carries-the-full-sphere-problem)

The [four-site recording of each Euler visit](four-site-euler-records-in-one-boundary-matchings.md) improves the same exact injection to \(m=4N+1\), hence \(d=16N+208\), with a linear ball host for the original matching. The choice of two external sites among four encodes all six affine face maps; the partners of the two external sites identify the other visit. This smaller injection also works with old dual loops.

## A fraction of the factorial population, after forgetting the marks

Write \(p_m(t)\) for the fraction of the \((2m-1)!!\) inputs whose displayed cubic graph has a triangulated spatial host with at most \(t\) tetrahedra. For absolute constants \(A,B,C\), the construction gives
\[
             \sum_{j\le C(m+t+1)} S_j
           \ \ge\ \frac{(2m-1)!!\,p_m(t)}
                        {A(m+t+1)\,B^{m+1}}.                       \tag{1}
\]
The exponential loss in (1) charges the original matching size even when the host is much larger.

To see this, retain the original connected two-wall handlebody \(W\) with its \(O(m+1)\) tetrahedra. Its finite roles, including the splice flags of the doubled construction, decode \(c\) in the \(\gamma\) frame and hence \(M\). They can all be placed in this one copy. In the product substitution keep the charts of this \(W\) and its mirror: their complementary faces are already identical. On the interface with the exterior use a collar between the two registered ribbon charts. On each corresponding band or disk these are the two ends of a prism. Triangulate its lateral panels with the prescribed subdivisions at their two ends, then cone the complete prism boundary. This leaves the triangulations on both ends intact; their sizes add. Cuff panels agree by the same side maps. The exterior can thus use the finer host chart while \(W\) keeps its original size. Any fixed derived subdivision needed for the cell conventions multiplies all sizes by an absolute constant.

In a fixed final \(j\)-tetrahedron sphere the tetrahedra of \(W\) form a connected subset of the degree-four face adjacency graph. Fix arbitrary local face numberings for the purpose of counting. After choosing one tetrahedron in \(j\) ways, a depth-first walk of a spanning tree of \(s\) tetrahedra specifies their subset in at most \(4^{2s}\) ways. Boundary faces and all cell roles on that subset have at most a constant to the power \(s\) choices. This bound includes generalized face identifications. Thus at most \(jB^{m+1}\), up to an absolute factor, of the original matching inputs can give the same unmarked output. Apply this to one chosen output for each hosted input to get (1).

All inputs have \(t=O(m\log(2+m))\): for example the [weighted bank merge](entropy-priced-recursive-merging-of-registered-tangle-banks.md) installs an arbitrary \(m\)-chord matching with this budget, and the graph conversion above is linear. Thus at that budget the logarithm of the number of **distinct unmarked sphere triangulations** is at least \(m\log m-O(m)\). This retains the full leading factorial term, but its ratio to the proved tetrahedron budget is only bounded below by a constant.

There is an unconditional fraction estimate at every intermediate scale. For \(1\le b\le m\), write \(m=hb+r\), \(0\le r<b\). Split the rooted rim into consecutive intervals with \(2b\) sites in each full interval and \(2r\) in the last. Independently match inside each interval. The exact number of retained inputs is
\[
              ((2b-1)!!)^{h}(2r-1)!! .
\]
Each interval has a matching ball of size \(O(b\log(2+b))\), or \(O(r\log(2+r))\) for the last. To concatenate, join neighbouring balls along small boundary disks in endpoint-free rim gaps. The new boundary rim follows the two old circles with the common gap deleted; orient the joining maps to give the prescribed consecutive order. Prepare a bounded attachment chart at each gap, use separate gaps at the two ends of an intermediate ball, and keep all chord ports. A path of such disk joins is a ball. This costs the sum of the old sizes plus \(O(m)\). Thus for an absolute \(C_1\),
\[
       p_m(C_1m\log(2+b))\ \ge\
       \frac{((2b-1)!!)^{h}(2r-1)!!}{(2m-1)!!}
       \ \ge\ \exp(-O(m))(b/m)^m.                              \tag{2}
\]
The last bound uses \(\log((2s-1)!!)=s\log s+O(s)\) and \(r\log(b/r)\le b/e\) for \(r>0\). By (1) the logarithm of the distinct unmarked sphere count at this budget is at least \(m\log b-O(m)\). This is an actual preserved fraction for every \(b\), including growing \(b\). At \(b\) of order \(\sqrt m\) it retains a fraction \(m^{-m/2}\exp(-O(m))\) at \(O(m\log m)\) cost. At \(b=\lfloor\exp(\log m/\log\log m)\rfloor\) it pays the smaller \(O(m\log m/\log\log m)\) cost but retains only the correspondingly smaller guaranteed fraction.

For a concrete fractional target, it would suffice that \(p_m(t)\ge m^{-(1-\delta)m}\) for any fixed \(\delta>0\) along a sequence at \(t=o(m\log m)\). The right side of (1) then has logarithm at least \(\delta m\log m-O(m)-O(\log(m+t))\). For instance a fraction \(m^{-m/2}\) at \(t=O(m\log m/\log\log m)\) would give logarithmic count per tetrahedron \(\Omega(\log\log m)\) along exact sizes, by pigeonholing. For \(t=Km\) with \(K\) fixed it suffices that \(m\,p_m(Km)^{1/m}\) be unbounded. Conversely the arbitrary-sphere encoding supplies an absolute \(K_0\) for which superexponential sphere growth forces the latter expression to be unbounded. The unresolved estimate is on \(p_m(t)\); the one-face and symmetric-group conditions hold throughout its sampling population.

The same threshold can be tested on a uniform pairing of three half-edges at each of $2m$ vertices. Spanning-tree contours pass from any connected cubic multigraph to $m+1$ rooted chords, with at most exponential loss. At genus $g>0$ a partial matching reduces to a cubic graph with exactly $4g-2$ vertices. [Cubic configuration fractions and the fixed-genus reduction](cubic-configuration-fractions-for-unmarked-sphere-hosts.md)
