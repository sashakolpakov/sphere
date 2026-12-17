# Three partitions determine all first-return Betti numbers in a sphere table

Use a transitive table \((1,A,B,C)\) on a sheet set \(W\) of size \(n\). Suppose its four three-colour residues are planar and the binary first Betti number of its six-return group vanishes. These hypotheses hold for every sphere table. In each row keep the **unordered partition into cycles**. All ranks and the order statistic below are determined by these three partitions.

Let \(D\) be the binary matrix with columns the sheets and rows the parts of all three partitions. A column contains a one at its part of each colour. Take any nonempty \(U\subseteq W\) with connected first-return table. Let \(e(U)\) count parts hit by \(U\). For each of the three pairs form the bipartite graph whose edges are the sheets in \(U\), each joining its two parts. Let \(v(U)\) be the sum of their component counts after removing isolated vertices. The **actual binary first Betti number** of the restricted six-return group is
\[
 b(U)=1+e(U)-v(U)-\operatorname{rank}_{2}D_U.                       \tag{1}
\]
This applies even when the fourth residue of the restriction has positive genus.

Here is an alternative using only connectivity. Take the orbits \(q(i)\) of \(\langle A^{-1}B,A^{-1}C\rangle\). Make a multigraph \(G\) on the orbits with edge \(i\) from \(q(i)\) to \(q(A^{-1}i)\). Keep all vertices when deleting edges. If \(\kappa\) counts components, then
\[
 \ker_2 D=\operatorname{cut}(G),\qquad
 b(U)=e(U)-v(U)-|U|+\kappa(G\setminus U).                          \tag{2}
\]
In particular \(D\) represents a cographic matroid. Compare the earlier [cotree test for a fixed system of meridians](cographic-balanced-cores-and-parking-choice-fibres.md).

## Row potentials

On \(U\) contract the reference matching, identifying shores. Binary 1-cochains assign a value to each directed row arrow. The six returns give the three pure and three mixed cycle conditions. For a pair the two pure and one mixed family bound the faces of a union of spheres after contracting the reference edges. Indeed, the pair maps on \(U\) are ribbon submaps of the three full plane maps, with the induced rotations at every surviving part. Thus a cochain satisfying those conditions on a pair is the difference of a sheet potential on that pair.

Use three potentials \(f_{AB},f_{BC},f_{CA}\), each defined on \(U\). On row \(A\) their two prescriptions agree precisely when \(f_{AB}+f_{CA}\) is constant on each \(A\)-part, and likewise on \(B,C\). Denote these part constants by \(w\). They satisfy \(D_U^T w=0\), omitting zero rows of \(D_U\). Conversely any such \(w\) gives three compatible sheet potentials. Choose one potential freely at each sheet and recover the other two there by the prescribed pairwise sums. Thus compatible triples have dimension \(|U|+e(U)-\operatorname{rank}D_U\). The kernel of passage to row-arrow values has dimension \(v(U)\), one constant on each pair component. The global exact cochains have dimension \(|U|-1\). Subtraction proves (1).

## The graph representing the relations between columns

The graph \(G\) is connected by transitivity of the four matchings. A function on its vertices gives a vector of edge differences. On a full cycle of any row \(P\), this difference sums to zero, since \(q(P^{-1}i)=q(A^{-1}i)\) for every sheet and each of the three rows. Thus every cut belongs to \(\ker D\).

Write \(k=|V(G)|\), \(e=e(W)\), \(v=v(W)\), and let \(f\) count cycles of the three mixed permutations. Euler's formula summed over the three reference-containing plane maps gives \(2v=2e+f-3n\). The omitted planar residue gives \(2k=f-n\), hence \(v=e-n+k\). At \(W\), (1) and \(b(W)=0\) give \(\dim\ker D=n-e+v-1=k-1\), the dimension of the cut space. A cut supported on \(U\) is a vertex function constant on every component of \(G\setminus U\), modulo the one global constant. Thus \(\dim\ker D_U=\kappa(G\setminus U)-1\), proving (2).

## The precise number of independent site choices

Start with one sheet and add one at a time, keeping every prefix connected. Such an order exists by growing through intersecting cycle parts. At an addition \(x\) let \(a\) count its already occupied row parts. Make a graph on these \(a\) rows. Join two when their two old part vertices are already connected in their pair graph. In the plane map the new edge then splits one old face, as both insertion slots must be on it. If the vertices were in distinct components the edge joins them. Write \(s\) for the number of splits and \(p\) for the number of components of the graph on active rows.

The graphic ranks of the three pair graphs increase a total of \(3-s\), and the number of hit parts increases by \(3-a\). The sum of the graphic ranks is \(2e-v\). Write \(\epsilon\in\{0,1\}\) for the increase in rank of \(D_U\). Equation (1) gives \(\Delta b=a-s-\epsilon\). If \(\epsilon=0\), some binary dependence uses \(x\) and older columns. In every pair projection this gives an even subgraph containing the new edge. Both endpoints were already present and connected by another path. Thus the graph of splits is the full triangle. For a forest, \(\epsilon=1\) and \(\Delta b=p-1\). On the full triangle \(\Delta b=-\epsilon\). In both cases
\[
             (\Delta b)_+=p-1,\qquad \Delta b\ge-1.                 \tag{3}
\]
Put \(J=\sum(\Delta b)_+\). One start and searches on split returns locate all sites in one tree. Each further tree requires a fresh independent start in this construction. Thus \(J\) counts the additional starts. Because the first and last ranks are zero, it also counts additions with three splits and \(\epsilon=1\). Equivalently choose the greedy column basis of \(D\) and the three greedy graph forests in the same sheet order. Then \(J\) counts the column basis members outside the union of the forests. The first sheet belongs to all three forests.

## Counting arbitrary excursions

The number of unlabelled \(n\)-sheet endpoints admitting such an order with \(J\le L\) is at most
\[
                    \exp\!\big(O(n+L\log(2+L))\big).                \tag{4}
\]
The implied constant is absolute. The order may pass through arbitrarily many prefixes of positive rank.

Use the cyclic lists and the two [component and return length potentials](the-group-change-under-single-sheet-insertions-at-one-reference.md#paying-for-the-return-searches). Every merge joins distinct components in the relevant pair map. The smaller component sizes pay for the smaller merged face lengths. The total expected local search and update work on the split returns is then \(O(n)\) for a fixed physical history. These estimates only use pair planarity. Choose a realization with linear total work and auxiliary size. Store an independent pointer acquisition as a bounded rule with two distinguished connected parts, the current working site and the previously unlocated site. Nearby choices can instead use a local rule. At most \(J\) exceptional two-part actions occur.

A sparse modification of the connected grammar encoding gives the stated dependence on \(J\). In the Sleator–Tarjan–Thurston construction each vertex lifetime has a role symbol for the rule that next consumes it, or a terminal symbol. All read vertices can be consumed and recreated. For a two-part action append its own serial number between 1 and \(J\) to the role of **each** consumed vertex. The rule has boundedly many roles. During canonical replay the usual role and edge-end labels identify a connected candidate from any one of its vertices. For an exceptional rule require its other component to have the same serial number, and check the full induced left side and its roles. A ready exceptional action cannot mix distinct actions: each input role occurs once with that serial number. Disjoint ready actions commute, so the original proof's canonical replay and vertex numbering apply. There are \(O(n)\) ordinary lifetime symbols and only \(O(J)\) serial numbers to append, proving (4). [Sleator, Tarjan and Thurston, Section 2](https://www.cs.cmu.edu/~sleator/papers/evolving-structures.pdf#page=4)

An \(O(n/\log(2+n))\) bound on the minimum \(J\) for each sphere table would therefore prove an exponential bound for all unmarked sphere triangulations via the linear flag encoding. A superexponential family must escape every such fixed cutoff in its minimum \(J\). Large \(J\) alone gives no multiplicity estimate. The same endpoint can have many costly histories.

The [verifier](verify_cut_ranks_of_sphere_restrictions.py) compares (2) and (3) with independent binary elimination on the actual six returns. It checks all 97,638 connected restrictions of all labelled transitive planar-residue, zero-rank tables through four sheets. On the eleven-sheet cube packet it checks all 1,752 connected restrictions and 8,927 one-sheet extensions, including 620 rank drops.

At a single fixed reference the proposed uniform cutoff in fact fails. The [prime symmetric construction](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md#a-linear-obstruction-to-ordering-at-a-prime-symmetric-retained-pair) has \(J=\Omega(n)\) for every order. Splitting along identified part edges before applying the bound counts such pieces separately.

## A sphere test for induced tables in a sphere host

If the original table is an actual \(S^3\), a connected first-return restriction on \(U\) is an actual \(S^3\) **if and only if \(b(U)=0\)**. Thus the connectivity counts in (2) suffice for this decision. The extra hypothesis here is on the original table. Binary rank by itself does not recognize an arbitrary closed sphere candidate.

Consider the old triangles opposite the reference vertex colour that correspond to sheets in \(U\). One edge survives per row-cycle hit. At an old corner the retained triangle germs form a graph in its link sphere; its connected components are exactly the pair-incidence components defining the vertices of the [triangle presentation](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md). Normalizing by these components gives precisely \(K(U)\). It embeds in the original sphere, as follows. In a small ball around each old vertex cut its boundary germ graphs apart. If there are at least two components, a boundary circle of a narrow regular neighbourhood of one connected component separates it from some other component on the sphere. Span that circle by a proper disk in the ball and cut along it. Repeat inside the resulting balls until each ball meets a single germ component. Cone that graph to its own interior point. The new cones are disjoint and agree with the selected triangles outside the old vertex balls. This is a PL embedding of the normalized abstract complex, including at repeated old edges.

A regular neighbourhood of this connected embedded complex retracts onto it. If \(b(U)=0\), the boundary of the neighbourhood consists of spheres by half-lives, half-dies. An embedded connected region in \(S^3\) with spherical boundary is a sphere with open balls removed, by PL Schoenflies. Hence \(\pi_1(K(U))=1\), and the group identity gives the assertion. The converse follows from the sphere group. The [rotation-fibre identity](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md) further allows all three cyclic orders of the resulting parts to change simultaneously, keeping all three pair maps planar. Every such rotation remains a sphere.

For a lower bound the ancestor's size is unrestricted: only \(2|U|\) tetrahedra are charged for the extracted table. Its three partitions with compatible cyclic orders are the data an unmarked output must distinguish up to the finite colour and shore choices. Counting distinct subsets of the ancestor without this identification can overcount.

The verifier also compares the zero test directly with Regina sphere recognition on all 97,638 connected restrictions through four sheets and on all 1,752 connected restrictions in the eleven-sheet example. The latter includes 945 nonspheres, all detected by the rank.
