# Routing sparse switches across constant stretches

For the complementary [bounded-run source](splicing-sparse-run-partitions-in-triangulated-balls.md#a-population-with-uniformly-long-runs-and-few-breaks), whole stretches of constant switches have a single linear-size realization. Their number of depths does not enter the bound.

Let the alphabet tree have depth $d$ and $h=2^d$ leaves. Each leaf starts with $3s$ copies of its letter, where $s$ is even. A switch uses complementary offsets $u,s-u$, with $0\le u\le s$. Call a node active when at least one of its switches has $u\ne s/2$, and let $V$ be the set of these nodes. Write $a$ for the number of depths meeting $V$, $k$ for the number of noncentral switches, and $r$ for the number of final monochromatic runs. For $v\in V$, let $r_v$ count the final runs whose letter belongs to the alphabet below $v$.

There is a triangulated ball containing a marked forest and a boundary circle that recover the contracted final cyclic partition, with

\[
                O\!\left(r+\sum_{v\in V}r_v\right)
                \ \le\ O((a+1)r)
                \ =\ O((a+1)(h+k)).                        \tag{1}
\]

tetrahedra. Its capped sphere has the same order of size. All constants are absolute. The sum prices irregular clusters by their own retained alphabets. A family with superexponential count at the budget in (1) has not been established.

## A relative interface for words

Use a ball with one specified boundary disk. The disk has an ordered diameter of terminal sites, with bounded incidence at the terminals. Its two sides are triangulated by fans with their poles away from the terminals. The marked forest meets this disk exactly in its leaves. Reading the diameter and returning along the disk boundary gives the word circle. The forest components supply the anonymous letter classes.

Suppose several such balls have disjoint interiors, and a supplied prepared permutation port has one source packet for each of their ordered terminal lists. Make those source packets into disjoint subdisks of the source end disk, with a linear collar. Attach each old ball along its whole specified disk to its corresponding subdisk. These are disk attachments to one port ball, so their union is a ball. Its output disk is the new specified disk. Every old forest tip extends along exactly one proper port strand. Thus the marked components remain disjoint trees, including when the proper strands are knotted.

The old balls are retained literally. Only the port and the end collars are added. The cost is the sum of the old sizes, the supplied prepared port size, and a linear term in the terminal and packet counts. In particular repeated uses have coefficient one on the old sizes. The bounded terminal stars and the local mating collars are the ones in [prepared composition and cabling](prepared-strands-for-composition-and-cabling.md). No global subdivision of the old balls is repeated.

An arbitrary stable shuffle of two ordered lists has a linear-size port. A rectangular transpose on $AB$ ordered packets also has a linear-size port. Replacing each coarse strand by its ordered packet costs its coarse prepared size plus the total packet width. Empty packets may be omitted with the additional linear charge for their coarse slots. These relative operations, including their prescribed end disks, are recorded in [sparse support routing](adaptive-routing-of-sparse-catalogue-supports.md#relative-port-operations).

## Initialize only the final run ends

Temporarily distinguish every original occurrence. Retain just the last occurrence in each final monochromatic run. There are $r$ retained occurrences. Initialize each leaf ball with only its retained occurrences, in their inherited order, joined to one private interior root.

Every historical binary run contains a retained occurrence. Its last site is followed, in the local parent word, by a letter in the other child alphabet. Later interleavings preserve that distinction and may insert letters from other alphabets between the two sites. They cannot make the last site an interior point of a final monochromatic run. Thus no historical binary run becomes empty. At every intermediate node use precisely the subsequence of retained occurrences in its original word.

This is an offline construction of smaller leaf balls. It does not contract forest edges or change a completed sphere. The total initial size is $O(r+h)$, and $h\le r$. The source's [run bound](two-bank-lids-and-kreweras-complement-splices.md#perturbations-with-a-controlled-number-of-inherited-cuts) gives

\[
                              r\le 2h+4k.                  \tag{2}
\]

All original half-packet boundaries used below can remain as additional unmarked subdivisions in the end disks. At a full cut across the hierarchy there are $2h$ such half-packets, including empty retained packets. Their boundary charge is therefore also $O(r)$.

## One transpose for any constant stretch

Put $t=3s/2$. A central switch takes two packets $L_0L_1$ and $R_0R_1$, each split into two length-$t$ halves, and produces

\[
                            L_0,R_0,L_1,R_1.
\]

Consequently a central merge simply interleaves the entire two lists of half-packets.

Consider a block of \(\ell\) consecutive constant depths. At its lower frontier the $2^\ell$ node words all have the same number $M$ of original half-packets. Index the lower words in their original alphabet order by $j$, and the half-packets within one word by $i$. At the upper frontier the exact half-packet order is

\[
 (\operatorname{rev}_\ell(0),i),
 (\operatorname{rev}_\ell(1),i),\ldots,
 (\operatorname{rev}_\ell(2^\ell-1),i)
 \quad\text{for }i=0,\ldots,M-1,                            \tag{3}
\]

where \(\operatorname{rev}_\ell\) reverses the \(\ell\) binary digits. Induction follows by interleaving the two already interleaved child lists.

The lower-node balls are separate objects with no material clock between them. Place them in the order \(\operatorname{rev}_\ell(j)\) at the source of a single rectangular transpose. Cable its strand $(j,i)$ by the number of retained sites in that original half-packet. This gives exactly (3), with all retained sites in their old internal order. The packet order is supplied by an actual port. Reordering the separate input balls does not identify or move any of their internal terminal lists.

The sum of coarse half-packet counts over the lower frontier of this stretch is $2h$, and the sum of retained widths is $r$. The added size is $O(r+h)=O(r)$, independent of \(\ell\). Formula (3) continues to apply when some retained half-packets are empty.

## Irregular constant regions

Bit reversal on \(2^j\) ordered slots has a prepared port of size \(O(2^j)\). Split the bit string into groups of lengths \(\lfloor j/2\rfloor\) and \(\lceil j/2\rceil\). Apply the smaller reversals within rows and columns, and transpose the two groups. Each smaller reversal is used identically in its parallel packets, so completed-port cabling pays for its supplied mesh once. Thus the prepared sizes satisfy

\[
 T_j\le T_{\lfloor j/2\rfloor}+T_{\lceil j/2\rceil}+C2^j.
\]

The sum of these costs is \(O(2^j)\). All end orders are prescribed. Variable-width cabling of the completed reversal subsequently adds only the sum of actual widths.

Let a connected region of constant nodes have upper alphabet size \(h_0\), with an arbitrary frontier of lower subtree roots \(w\). The lower alphabet sizes \(h_w\) can differ. Their sum is \(h_0\). Order these frontier balls by their original alphabet intervals, and retain their internal half-packet orders.

The exact transport through the constant region factors as

\[
 \beta_{2h_0}\circ\left(\bigoplus_w\beta_{2h_w}\right),       \tag{4}
\]

where \(\beta_{2^j}\) is bit reversal on that many slots. Indeed the full central-switch baseline on a node is its bit reversal on the leaf/half indices. The baseline below the frontier is the displayed direct sum. Removing it from the full baseline gives (4), since every bit reversal is its own inverse. This is an identity of permutations of half-packets, regardless of their contents.

Use separate reversal ports on the lower balls, followed by one global reversal. Their combined coarse size is \(O(h_0)\), and cabling by the retained half-packet widths costs \(O(r_0)\), where \(r_0\) is the number of retained sites in the upper alphabet. Both stages attach each old ball along only its one specified disk. Thus the whole irregular constant region costs \(O(h_0+r_0)=O(r_0)\), since every leaf alphabet retains a site.

## Compile the active nodes

At an active node \(v\), the prescribed parent subsequence is a stable shuffle of its two child subsequences. Use one linear-size shuffle port, with the two old balls attached to its source packet disks. Its terminal and half-packet-boundary counts are \(O(r_v)\).

Partition the tree into active nodes and the maximal intervening constant regions. The upper root of a constant region is either the global root or a child of an active node. The two child alphabets of \(v\) have retained counts summing to \(r_v\). Summing the constant-region bounds therefore costs at most \(O(r+\sum_{v\in V}r_v)\). The active nodes and initial stock satisfy the same bound. At each depth the active alphabets are disjoint, so \(\sum_{v\in V}r_v\le ar\). This proves (1).

Cone the final boundary sphere from a new vertex to obtain $S^3$, at another linear charge. Finite roles distinguish the final circle, its member sites, and the forest. Erasing those roles loses at most an exponential factor in the resulting mesh size.

## What a single active depth can record

The positive linear bound is especially simple when $a=1$. The contracted source in that case has only a bounded number of choices per changed switch.

Before the active depth every half-packet is monochromatic. Write the two input packets as $A^tB^t$ and $C^tD^t$. Put \(\delta=u-s/2\). For \(\delta>0\), the four output half-packets are

\[
 A^t\ \big|\ B^\delta C^{t-\delta}\ \big|\
 B^{t-\delta}C^\delta\ \big|\ D^t.                          \tag{5}
\]

For \(\delta=-e<0\), they are

\[
 A^{t-e}C^e\ \big|\ C^{t-e}D^e\ \big|\
 A^eB^{t-e}\ \big|\ B^eD^{t-e}.                            \tag{6}
\]

At \(\delta=0\) they are $A^t|C^t|B^t|D^t$. Some of $A,B,C,D$ can be equal at the lowest depth. The same formulas still apply. Since $0<e,\delta\le s/2<t$, every displayed positive-length subrun stays nonempty.

All later constant depths permute these half-packets whole. After contracting monochromatic runs, (5) and (6) depend only on the sign of the offset. For a fixed set of $k$ changed switches at one depth there are therefore at most $2^k$ contracted outputs. Allowing a chosen switch also to remain central gives at most $3^k$. The many numerical offsets at one depth are encoded in lengths that this record discards. Interactions between active depths are necessary for the previously counted large contracted source.

## A fixed wire scaffold with chronological gate sockets

The positive two-lane interpretation uses the following actual spatial network. Put \(b=d+1\) and \(M=2^b=2h\). Number bit positions from the least significant bit. Let \(R\) rotate the bits right by one, and let \(S\) exchange positions zero and one. Then

\[
                      S_j=R^{-j}SR^j
\]

exchanges positions \(j,j+1\), for \(0\le j<d\). There is a fixed relative three-ball chart of size \(O(hd)\) with the following data:

* \(M\) pairwise disjoint directed wire paths, with their ends in two prescribed ordered banks.
* At level \(j\), a bridge between the two wires \(z,S_jz\) for each nontrivial pair. A wire meets at most one bridge at that level.
* An actual ball neighbourhood of each wire, with two end disks and one side aperture per incident bridge, in chronological order.
* Two framed passage points on every bridge aperture, compatible through the bridge tube.
* On each wire's lateral punctured annulus, a disjoint chain of arcs from its bottom end through the two frame points of each successive aperture to its top end. Cutting along the chain gives a disk.

The end orders may be the required initial order and the bit-reversed final order. They do not depend on the later switch parameters.

To build the network, first host the bounded-degree graph of \(R,S\) on \(M\) states in \(O(M)\) sphere cells. The rotation \(R\) is a rectangular transpose of two binary digit groups. The permutation \(S\) is a direct sum of fixed four-slot permutations. Their two actual ports can be joined to the common vertex stars using a constant-role rectangular transpose and bounded local charts. This is the joint-port construction in [the three-matching transfer](three-hamilton-returns-and-a-common-monodromy.md#the-price-and-the-three-matching-counting-threshold). Loops and directed duplicate edges can be retained initially and discarded after the construction.

Take the cyclic \(b\)-sheet lift with voltage \(+1\) on each \(R\) edge and voltage zero on each \(S\) edge. The [additive cyclic-lift construction](additive-cyclic-lifts-of-hamiltonian-triangle-systems.md#the-relative-geometry) gives a sphere host of size \(O(Mb)\). At lift level \(j\), use the frame \(z=R^{-j}x\). The \(R\) edges become the vertical identity transport in this frame and the \(S\) edges become \(S_j\). Delete the closing \(R\) layer from \(b-1\) to zero, all fixed \(S\) loops, the redundant directed mate of each nontrivial \(S\) edge, and the \(S\) edges at level \(b-1\). There remain exactly \(M\) vertex-disjoint paths and \(dM/4\) gate bridges.

Take the wire neighbourhoods before adding the interiors of the bridge tubes. At a vertex with a bridge, the local wire piece has incoming and outgoing disks and one side aperture. Its remaining boundary is a three-holed sphere. Choose two disjoint arcs there, from the incoming boundary to the first bridge frame point and from the second bridge frame point to the outgoing boundary. A fixed pair-of-pants template supplies these arcs. In a vertex without a bridge use an ordinary cylinder seam. Across each \(R\)-edge tube, continue along its actual product seam.

The resulting chronological chains are material subcomplexes after a bounded local refinement. Their total old frontier and seam size is \(O(Mb)\). The two points at an \(S\)-aperture may be chosen first using the actual framing of that bridge tube. The local three-holed-sphere chart permits either prescribed assignment of these two points. A bounded half-turn corrects the two-lane orientation when needed. Each wire is an open path, so there is no remaining cyclic framing condition at its ends. The construction specifies the chain in the actual neighbourhood and pays for its chart.

For the relative ball and its endpoint registration, first give each endpoint a private terminal stub. Join small balls at the stub ends by one tree in the tetrahedral dual mesh, avoiding the rest of the material graph. A fixed local refinement lets this tree approach all endpoints with disjoint leaf twigs. Its neighbourhood is a ball with \(O(Mb)\) frontier. Drill it out of the sphere. PL Schoenflies gives a ball containing the network with proper terminal ends.

Its boundary supplies some contour order on those ends. One coarse permutation port puts the \(2M\) terminals in the prescribed input and output banks, with the requested bit-reversal convention. The generic registered-port bound is \(O(M\log M)=O(hd)\). Attach it along its ordered source disk and extend the terminal stubs through its strands. All gate mouths and chronological chains stay in the retained exterior. Thus both the ambient ball and its complete fixed outer chart have the claimed cost.

This endpoint correction is prepared only once. If the coarse terminals are later replaced by ordered packets, whole-port cabling adds their total width, independently of the number of levels in the network. The scaffold is therefore an \(O(hd)\) fixed shell for subsequent relative track and gate fillings. Its proof does not price the transport of arbitrarily many fine lanes through all those gates. Such a price requires the actual relative filling of the punctured wire balls, with the framed socket maps just supplied.

Once those fillings give disjoint proper input-to-output trajectories, the desired forest and rim require only a linear endpoint addition. Order the input packets so that the two original half-packets of each leaf letter are consecutive. At their source subdisk attach a private ball with one star to all that letter's input terminals. The attached balls are disjoint, and every attachment is on one disk. Each star extends through its proper trajectories to a tree on exactly its output occurrences. The output diameter and a boundary return arc form the final reading circle. Cone the remaining boundary to get \(S^3\). This costs linearly in the fine endpoint count and retains the complete anonymous partition. It imposes no further common chart on the gate interiors.

## Checks and remaining price

Words independently checked the relative compiler and irregular-frontier extension, including the prepared end disks, empty packets, variable-width cabling, and the literal preservation of the old child balls. The [combinatorial verifier](verify_sparse_switch_product_routing.py) checks 2,189 one-depth sources, 28 constant stretches, 711 irregular frontiers, 8,190 bit-reversal factor identities and 7,172 lifted gate-frame identities. It also verifies the disjoint wire partition and the exact bridge count through nine-bit scaffolds. The geometric ingredients are the relative port constructions cited above. Replay with:

    python3 -B worklogs/verify_sparse_switch_product_routing.py

The bound charges every retained terminal below each active node. A [relative wire filling](threading-slit-ports-for-sparse-interval-exchanges.md) discounts unchanged passages for positive perturbations. Its remaining charge is the number of actual transfers made by the chosen run representatives.
