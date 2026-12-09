# Linear pivot cancellation charts and compatible sphere caps

The three-edge packet family has a quantitative geometric completion. Its original truncated coloured table can be retained, after an absolute bounded refinement, as a marked submanifold of an O(n log(n+1))-tetrahedron sphere. The pivot cancellations themselves cost O(n); the logarithm is paid only when filling the remaining surface with its actual disjoint attaching curves.

The more general compatible-cap bound below separates that remaining charge. It does not give a superexponential sphere count at the proved size.

## Simultaneous pivot cancellations have linear charts

Use [the relative compression-body construction](pivot-triangles-give-relative-compression-bodies.md). In the truncated-prism family every path or cycle packet contains exactly three original G-edges. A path packet has one C-edge to its packet ball. A cycle packet has two; cancel one with its packet ball and retain the other as a relative 1-handle. This is a star of bounded-size blocks attached directly to the K collar, not a succession through a long tree of packet balls.

The selected C-edge of a cycle packet has six native chambers in its edge star. Every original G-edge in the packet contributes two facial occurrences, and each crosses the selected co-core once. Thus the selected 1-handle has six total facial-strand passages. The triangular pivot has six native chambers in its AU circuit. It crosses its own selected co-core once and every other selected co-core zero times. Its other two edge passages belong to path packets.

Give the K-cellulation small vertex and edge collars before coning its faces. Its A-vertices have degree three and its C-vertices have degree three or six. A pivot passage uses boundedly many such collar sectors, regardless of the perimeter of the large face outside them. The packet-ball charts also have bounded size. Triangular pivot faces are edge-disjoint in G, their attaching circles are disjoint on the jacket, and at each erased packet there are only boundedly many passages. Their narrow strips can consequently be separated by an absolute bounded refinement of these actual charts.

Now use one disjoint cancellation neighbourhood for each selected 1-handle together with its pivot 2-handle and the intervening pivot strip. Each is the standard geometric cancelling 1/2-handle pair, with an absolute bounded number of remaining strand ports. There are finitely many relative chart types: all local valences, strip lengths, framing sectors, and port counts are bounded. Choose a fixed meshed cancellation chart for each type. It is relative to the outside boundary and to every remaining strand end. Taking these replacements simultaneously costs O(n) cells.

There is no recursive substitution into another pivot: a pivot misses every other selected handle. A remaining facial strand passing through a cancelled handle is replaced by a bounded detour along that handle's pivot strip. There were six passages per handle, so the total number of resulting strand sectors is O(n). Shared erased packets have bounded overlap and require only the bounded refinements already charged. Thus the residual AU curves on the resulting copy of K have an actual common chart with O(n) cells and O(n) total curve segments.

The cancellation charts also specify the boundary identification with the original negative K. They can be retained as a relative collar instead of erasing the original packet blocks. Hence this is a linear marked correspondence, not just an unpriced homeomorphism between two compression bodies. Words independently checked the bounded native stars, the absence of a long packet-ball chain, and the simultaneous disjoint-strip condition.

## A compatible cap for a surface with a supplied multicurve

Let K be a connected closed orientable surface with a cellulation of size N, carrying a disjoint multicurve gamma in a common O(N)-cell chart. Repeated parallel and inessential curves are allowed. Cut along gamma and cap all the resulting boundary circles with disks. Write Sigma_i for the resulting closed connected surfaces, of genera g_i. Let Gamma have one vertex per Sigma_i and one edge per original curve, connecting its two cap disks. This graph is connected. Put

\[
 p=\beta_1(\Gamma),\qquad h(K)=p+\sum_i g_i.
\]

There is a triangulated S^3 containing the original marked pair (K,gamma), with K a Heegaard surface and every gamma curve bounding a disk of one handlebody, at cost

\[
 O\!\left(N+\sum_i g_i\log(g_i+1)+p\log(p+1)\right).             \tag{1}
\]

The disks are simultaneous actual meridian disks. Thus (1) can fill the given reverse compression body; it is stronger than embedding K while forgetting gamma.

First use [the surface-map Heegaard construction](../surface-map-heegaard-embedding-cost.md) separately on each capped Sigma_i. Retain the actual cap disks and the input chart as bounded-palette surface data. Their total input size is O(N), and their host cost is the first two terms of (1). These are standard Heegaard splittings of separate spheres.

Choose a spanning tree of Gamma. At each of its paired cap disks, take a small ball whose intersection with the Heegaard surface is that disk, and perform the connected sum of the two ambient spheres. Both handlebodies undergo boundary connected sum. The lateral annulus joins the two cut boundary circles with their prescribed orientation and subdivision. Variable cap meshes are reconciled by empty disk collars at cost equal to their total boundary size. Performing the tree edges uses O(N) cells and leaves one sphere with a standard genus sum(g_i) splitting. There are now p pairs of unused cap disks on its surface.

Choose a disk P on that surface containing all these remaining disks. It can be given an O(N)-cell chart: join their sites by a tree in the actual surface chart, and take a small disk neighbourhood of that embedded tree. The tree has O(N) edges and contains no surface cycle. Subdivide locally so its frontier is a Jordan rim with a private short access strip to each foot. This is the same linear endpoint-exposure construction used in [the general ball routing bound](../sphere-normal-generation-constructions.md#the-same-link-type-lower-bound-in-two-fixed-parameter-tetrahedra).

Inside a ball collar of P on the opposite handlebody side, join the paired feet by a trivial p-strand tangle. The prescribed matching has such a tangle with O(N+p log(p+1)) cells: expose its endpoints in rim order, use the existing positive permutation-braid construction on 2p sites to put paired ends consecutively, and cap them by fixed disjoint cups. The result is simultaneously boundary-parallel to P. Indeed it is the image of the fixed cups under the ball homeomorphism supplied by the braid isotopy, taken to be the identity at the cup end and on the lateral rim, and taking the input disk P to itself. The standard disjoint bridge disks therefore have their other boundary arcs still on P. This property uses a braid-and-cups realization; an arbitrary tangle with the same endpoint matching would not suffice.

Transfer a tubular neighbourhood of each arc from the opposite handlebody to the first one. Since all bridge disks are disjoint, these transfers are p ordinary stabilizations. The ambient manifold remains the same sphere. Each new tube has its actual co-core disk, whose boundary is the reconstructed gamma curve. This completes the pair (K,gamma) with the prescribed cut-surface identifications.

The original boundary subdivisions and annular charts are retained, not multiplied by the number of braid stages. Use framed product tubes, with the original annulus chart on the tube boundary. A fresh product collar reconciles the meshed tube frontier and that annular chart at the sum of their sizes; the meridian and longitudinal seam are supplied explicitly. This is the same additive framed-tube chart transfer as in [the cabling lemma](linear-cables-for-brunnian-biclique-patterns.md). There is no permutation of sites inside a tube. The sum of original annular sizes is O(N), and the total braid-tube frontier size is O(p log(p+1)), proving (1).

## Retaining the original packet submanifold

Apply (1) to the actual residual-curve chart produced by the simultaneous pivot cancellations. The surface K and its curve chart have size O(n). The sum of the genera and p is h(K)=O(n), so (1) is O(n log(n+1)).

The neighbourhood of K together with the chosen meridian disks is the reverse compression body described by the residual curves, with its actual surface-framing charts. Reinsert the original packet/pivot collar using the linear relative cancellation charts above. Original remaining 2-handles are matched to their corresponding disk neighbourhoods, with the transported attaching curves and framing retained. This inserts the original truncated coloured table as a marked submanifold at O(n) additional cost. The spherical vertex boundaries are filled by their original bounded packet charts or by linear cones. A fixed derived refinement makes all the specified pieces and the retained native table into subcomplexes.

In particular all exp(4n log n+O(n)) named packet partitions in the prism construction have actual sphere hosts at this cost. The local palette and root data retain their sources by the original face-table decoder. Obtaining a cap cost o(n log n) on a comparably rich subfamily remains open. Formula (1) provides a concrete smaller sufficient charge when the residual multicurve separates K into many low-genus components and its component graph has small cycle rank; no assertion that a rich packet subfamily has that property is made here.

## Independent review

Words independently checked the compatible-cap construction. The braid followed by cups is simultaneously boundary-parallel because its boundary point-pushing isotopy extends to the ball and transports the fixed disjoint cup bridge disks. This is not an assertion of isotopy relative to the entire boundary. The feet are interior disk sites; exposing them on a marked interior rim does not require the transported boundary bridge arcs to remain inside that rim. Their other boundary arcs remain in P. Thus an arbitrary matching causes no planar-boundary-pairing assumption.

The disk neighbourhood of a spanning tree in the actual surface mesh exposes all feet with O(N) cells. The remaining tube transfers are standard stabilizations. Preserving the given gamma collar parameterizations and choosing the tube framings to match them retains the original marked pair, rather than only its abstract compression type. These checks establish (1), following the linear pivot chart above.

## Computing the remaining charge directly from the native table

For the prism family let q be the number of components of the three-colour residue (A,U,C), and let j be the sum of their genera. After all residual AU compressions, the capped components are these q vertex links together with the single (I,A,U) sphere G. The latter sphere must be retained when computing the curve-dual graph, even if it is subsequently filled and discarded. There are n+1 residual curves, hence

\[
 p=(n+1)-(q+1)+1=n+1-q,
 \qquad j=h(K)-n-1+q,
 \qquad h(K)=j+p.
\]

This is also visible from the native cycle counts. Put f=c(A^{-1}C). The second surface has

\[
 \chi(K)=f-5n+1.
\]

The other residue has

\[
 \chi(A,U,C)
 =c(A^{-1}U)+c(U^{-1}C)+c(A^{-1}C)-12n
 =(2n+2)+(7n-1)+f-12n
 =f-3n+1.
\]

Thus j=q+(3n-1-f)/2, in agreement with the compression formula. Each individual component genus is computed by restricting the same three pair-return counts to that component. Words independently identified the capped components in the native jacket, including the extra G sphere. The refined charge is therefore an intrinsic, directly computable statistic of the proposed packet table; no choice of a simplifying disk system is needed to define it.
