# Root-link fans in the paired height register

## The cost of separate based fillings

Let a one-vertex material spine have \(L\) corners, a planar vertex link, and at most \(\Delta\) occurrences of any one oriented pole. Suppose a numerical list of \(m\) designated outgoing germs can be read from a walk of length \(O(L)\) in its link, using \(O(L)\) further bits. Consider certificates pairing these numbered arms. Each certificate contains a path from one satellite to the other whose interior avoids the native root in the chosen lift. It also gives a based disk diagram for the loop formed by that path and the two marked arms. Count the sides and corners of the individual diagrams, including subdivisions where the path visits a face centre. Write \(D\) for the sum.

The number of matchings so certified across all such spines with fixed \(\Delta\) is at most \(\exp(O_\Delta(L+D))\). In particular a separate bounded proof for each pair forces exponential inventory. This test uses the link of a single vertex.

Indeed, the two initial germs of the based loop are joined in the native link by the corner fan at the basepoint of its diagram. If a planar disk diagram has cut vertices, discard decorations outside its boundary walk. The boundary makes just one visit to the actual root. A pinch at that vertex separating the two incident boundary edges would require a second boundary visit there. The fan between those edges therefore exists, and its length is at most the number of corners of the diagram. Passing through a face centre can be handled by coning its polygonal disk. Each resulting radial edge has bounded link degree, and this subdivision has linear total size.

A rooted planar graph with \(O(L)\) darts, possibly disconnected with its components listed, has exponential inventory. Record the walk and its marked positions. From the numbered starts of the certificates, give their fan lengths and the successive port numbers in the link. These data cost \(O_\Delta(L+D)\) bits and recover the opposite endpoints. This statement assumes that an endpoint identifies its numbered position, or that repetitions can be disambiguated at the same cost. In the chart below, each selected numerical germ has its own native oriented letter. Shared large diagrams can support many different long fans. This bound charges a fan for every certified match.

## Exact paired page

Use the four-phase material chart of [the hexagon check](verify_hexagon_height_partition.py), with both \(I\) and \(\phi\) equal to an arbitrary fixed-point-free involution \(M\) of the \(m\) numerical stations. An arc of the positive C-circle with source \((i,p)\) reads
\[
 h_{i,p} h_{(i,p)+1}^{-1}.
\]
Its interior vertex is retained, even if the product is the identity. The last source uses the exceptional guard \(c_0\). The light and \(xd\) bigons give \(c_{+j}=x_j^{-1}\), \(c_{-j}=x_j\) where both names exist. The special row gives \(c_0=1\), and the numerical row then gives \(x_{4m}=1\). The singleton rows dispose of the \(a,y\) letters. Here \(h_{i,p}=x_{4i+p}\), with zero indexed by \(4m\).

Here is the complete list of local C-source cycles at the six heavy snapshots. Write \(i_p=(i,p)\), \(j=M(i)\), and include also the exchange of \(i,j\). Duplicate cycles are counted once. The C-circle in snapshot 0 also has a numerical return through phases 3 and 0. For it the order is the ordinary growing station order.

| Snapshot | Local cycles of C-sources, up to rotation |
|---|---|
| 0 | \(i_1 i_2\) |
| 1 | \(i_0 i_3\), \(i_1 i_2\) |
| 2 | \(i_0 j_0\), \(i_3 j_3\), \(i_1 i_2\) |
| 3 | \(i_3 j_3\), \(i_0 i_1 i_2 j_0 j_1 j_2\) |
| 4 | \(i_0 i_1 j_3 j_2\) |
| 5 | \(i_2 j_2\), \(i_0 i_1 j_3 j_0 j_1 i_3\) |

These formulas follow by following the two active carrier orders. Numerical successor moves phase \(p\) to \(p+1\), with wrap to the next station. The A successor on phases \(1,2,3\) moves to the preceding phase at \(M(i)\); on \(i_0\) it moves to \(M(i-1)_3\). The two wraps cancel inside each local cycle. The baseline B snapshot has the same C-cycles as snapshot 0.

The snapshot-0 local row gives \(h_{i,3}=h_{i,1}\). Snapshot 1 now equates adjacent phase-0 letters, all trivial from \(x_{4m}=1\). Set \(U=h_{i,1}\) and \(s=h_{i,2}\). Snapshot 2 gives \(h_{j,1}=U^{-1}\), snapshot 4 gives \(h_{j,2}=UsU^{-1}\), and snapshot 5 gives \(s^2=1\). Substitution into all listed cycles, the two numerical returns, and the light rows gives the identity. Thus each pair contributes exactly \(\langle U,s\mid s^2\rangle\), independently as a free factor. In the numerical disk the satellites at \(i\) are \(U^{-1},s\); those at \(j\) are \(U,UsU^{-1}\).

## Location of the possible crossings

Remove the root. Split the remaining group elements by their initial free-product letter. Within each mate factor use two classes: a reduced word starting in \(+U\), and one starting in \(s\) or \(-U\). Every raw edge between nonroot vertices preserves the class. For the additional raw label \(t=UsU^{-1}\), the only nontrivial cancellations that can change the first symbol without reaching the root join \(U^{-1}\) and \(sU^{-1}\). These two are in the same class.

Each bounded native disk also stays inside one class off the root, in the sense that all its nonroot boundary vertices and the disk centre can be assigned that same class, whenever there are nonroot boundary vertices. To check translates, discard the neutral steps of a cyclic row. For every adjacent pair of nonneutral labels \(e,e'\), check that \(e^{-1}\) and \(e'\) have the same class. This is precisely the turn at a corner translated to the root. The displayed finite C-source table verifies it at every bounded heavy disk, using both pieces of each C-arc. The other bounded rows are units or bigons. Rows consisting entirely of neutral edges do not connect two classes. This argument applies to the original edges and their face-centre spokes. 

The three exceptional disks are the numerical returns at B and snapshot 0, and the final number disk. At the identity, the first two make one excursion \(h_{i,1}^{-1},h_{i,1}\) per station, in numerical order. In the number disk each station has three such excursions using phases 1, 2 and 3, in the same station order. Any translate centred at a nonidentity element \(g\) has all its vertices either equal to \(g\) or directly joined to \(g\) by one edge. Its nonroot vertices are again in a single class. Only the three disks over the common identity-centred numerical star have original boundary vertices in different classes.

A neutral loop based at the root still has a material midpoint after the root is removed. It allows passage between adjacent disk centres. These particular passages can be bounded without assuming their disappearance. Give the two chambers of a mate factor the actual station indices \(i,j\), in the order negative, positive. In every heavy C-arc, a neutral negative guard \(c_{-(i,0)}\) at the root immediately precedes \(h_{i,1}^{-1}\). Its midpoint therefore attaches to chamber \(i\). A neutral positive \(c_{+(i,0)}\) at the root immediately follows \(h_{i-1,3}\). Its midpoint attaches to chamber \(i-1\), using \(m-1\) for the positive phase-0 letter at the numerical seam. These assertions use both separate halves of each physical C-arc. The other \(c\)-letters are nonneutral.

Each of the light and \(xd\) bigons on an ordinary neutral phase-0 letter joins consecutive entries of
\[
 c_{+(i,0)},\quad x_{i,0},\quad d_{i,0},\quad c_{-(i,0)}.
\]
The left and right ends of this chain are at stations \(i-1,i\). The special guard \(c_0\) is pinned individually, so the chain has an open end at the seam. The remaining neutral \(a,y\) letters occur in singleton rows only. Away from the root, a midpoint on a neutral edge lies in the class of its endpoint. Thus after removing the three identity-centred numerical faces and the root, the original vertices, edge midpoints and disk centres admit a station coordinate changing by at most one across each barycentric incidence. A translated giant numerical disk centred away from the root reaches the root only at the tips of nonzero single-edge excursions. It has no root-neutral boundary edge there. Distinct mate stations separated by \(r\) in the numerical order require at least \(r\) such steps through the bounded faces. The possible auxiliary neutral midpoints do not supply a bounded shortcut for distant mates.

For the general fan bound above, the numerical root germs can in fact be read directly on the full native vertex link. Between successive excursions follow the literal corner of the number disk. Within one excursion from \(c_{+j}\) out to \(c_{-j}\) back, connect the initial outgoing germ to the terminal incoming germ through the three corners of the light, \(xd\), and light bigons. These give an \(O(m)\) marked walk. The exceptional origin has a fixed local convention. The bounded number of heavy visits per letter and the single final light row per signed \(c\)-letter give bounded pole degree in the compressed chart. The fan bound therefore applies to any proposed collection of uniformly short, separately based, off-root comparison fillings in this chart. Added rows are also subject to the fan bound whenever they retain this numerical walk, bounded degrees, and link planarity.
