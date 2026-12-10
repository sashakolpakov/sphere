# Counting the fraction of cubic configurations with small sphere hosts

Use $S_N$ for the number of unlabelled generalized $S^3$ triangulations with $N$ tetrahedra. Put $2m$ named vertices on the table, give each vertex three named half-edges, and pair all $6m$ half-edges uniformly. Let $q_m(t)$ be the unconditional probability that the resulting multigraph is connected and has a subdivision embedded as a subcomplex of a triangulated $S^3$ with at most $t$ tetrahedra. Loops and parallel edges are allowed. A host can have any knotting. There are no prescribed generators, cyclic orders, surface complements or edge colours.

For absolute constants $A,B$ and all $m\ge 1$,
\[
 \sum_{j\le A(m+t+1)} S_j
 \ \ge\ \frac{(2m-1)!!\,q_m(t)}
               {(m+t+1) B^{m+1}}.                                      \tag{1}
\]
In particular, for any fixed $\delta>0$, a fraction $q_m(t)\ge m^{-(1-\delta)m}$ at $t=o(m\log m)$ along a sequence proves superexponential sphere growth. At linear size, the existence of a constant $K$ for which $m\,q_m(Km)^{1/m}$ is unbounded is equivalent to superexponential sphere growth. The probability concerns one sample of an ordinary cubic configuration. The remaining lower-bound estimate is geometric.

## Passing between circle matchings and cubic graphs

Let $D_m(t)$ count matchings of the $2m$ sites of a rooted directed circle for which the circle and chords together have a spatial sphere host of size at most $t$. Let $C_m(t)$ count unlabelled connected cubic multigraphs on $2m$ vertices admitting such a host. The two counts satisfy
\[
 \begin{split}
 D_m(t)&\le 4m\,2^{m+1} C_m(t),\\
 C_m(t)&\le B_0^m D_{m+1}\bigl(A_0(m+t)\bigr).                         \tag{2}
 \end{split}
\]
For the first inequality, forget the roles of the rim edges. In any fixed representative of the resulting connected cubic multigraph, the rim is an even edge subset. The mod-two cycle space has dimension $3m-2m+1=m+1$, giving at most $2^{m+1}$ choices. For a subset that forms a spanning circle, choosing its origin and direction recovers the original numbered matching. This argument also counts the distinct germs of parallel edges.

For the other inequality, choose a rooted plane spanning tree $T$ of a hosted connected graph. There are $2m-1$ tree edges and exactly $m+1$ cotree edges. Traverse the contour of $T$, using both sides of each tree edge. Assign each cotree half-edge at a vertex to a corner of that vertex in the traversal and order the assigned sites within the corner. Taking these $2m+2$ sites in contour order and pairing the ends of each cotree edge gives a rooted chord matching. A root corner specifies where the traversal starts. Read the first station after that corner as site zero.

Here is the spatial construction in the supplied sphere. In the tube for each tree edge run two parallel strands. In each vertex ball join the strands at successive corners of its plane order. On a corner strand place the stations assigned to it and join the appropriate cotree germs to those stations. Every vertex has at most three original germs, so there is a finite list of these local graph patches. In a ball, interior arcs implementing any of these bounded joins can be made pairwise disjoint away from their specified common vertices. Along cotree tubes run the original single strand. The abstract contour is connected because $T$ is a tree, so the joined strands give one embedded rim. A loop uses both of its physical germs. Subdivision vertices use straight or parallel continuations. Taking derived vertex balls and edge tubes charges each flag of the old host boundedly many times. The bounded patches can use a fresh product collar to match the old port charts. Thus total size is $O(t+m)$, including all stations. This construction only needs a spatial rim.

The inverse description consists of the rooted plane tree, the number of sites in each of its corners and the resulting rooted matching. The contour fixes the site order. Matching sites tell the decoder exactly which tree vertices to connect by cotree edges, recovering the unlabelled multigraph including multiplicities. Plane trees with $2m$ vertices have at most $4^{2m}$ shapes. There are $4m-2$ corners and each has at most two sites because every vertex touches the spanning tree. Their counts use a fixed alphabet. The auxiliary information therefore costs at most $B_0^m$, proving (2). No Hamiltonian-cycle hypothesis on the sampled configuration is needed.

The extra cotree chord can also be eliminated at the **same index $m$**. In any rooted $(m+1)$-chord matching, remove the chord at site zero, record its mate $k\in\{1,\ldots,2m+1\}$, and take the first surviving site in the original order as the new root. The old rim passes through the two forgotten sites as unmarked subdivision vertices, so the original host still works. To invert, insert sites at positions $0,k$ and join them. Thus $D_{m+1}(u)\le(2m+1)D_m(u)$ for every $u$. Also $2m\le4t$ for a hosted cubic graph, since its original vertices are distinct vertices in the host. In (2) the reverse bound therefore gives $C_m(t)\le e^{O(m)}D_m(A_1t)$ for an absolute $A_1$.

## Accounting for vertex names and the host size

Every connected unlabelled graph $G$ here has exactly
\[
 \frac{(2m)!\,6^{2m}}{|\operatorname{Aut}_{\rm flag}(G)|}
\]
named configurations. Flag automorphisms preserve the vertex blocks and the pairing of half-edges, including both flags of a loop. In a connected graph, specifying the image of a root vertex and the local permutations of three flags as the graph is explored determines the automorphism. Thus $1\le|\operatorname{Aut}_{\rm flag}(G)|\le 2m\,6^{2m}$. Since there are $(6m-1)!!$ possible configurations, Stirling's estimate gives, uniformly in $t$,
\[
 e^{-O(m)}(2m-1)!!\,q_m(t)
 \ \le C_m(t)\le\
 e^{O(m)}(2m-1)!!\,q_m(t).                                             \tag{3}
\]
This uses the unconditional denominator even when some pairings are disconnected. In particular, if $d_m(t)=D_m(t)/(2m-1)!!$ denotes the ordinary chord-matching fraction, the two sampling laws satisfy the same-index inequalities
\[
 d_m(t)\le e^{O(m)}q_m(t),\qquad q_m(t)\le e^{O(m)}d_m(A_1t).
\]
The root and the missing chord cost only a polynomial factor in the second direction.

Apply (2) to the graphs counted by (3). Every resulting hosted circle matching gives a one-face symmetric Schreier action and a sphere in which the original data is read from one connected marked subcomplex of $O(m)$ tetrahedra. In a sphere with $j$ tetrahedra, specifying that subcomplex, its root and its finite roles costs at most $j\exp(O(m))$ choices. The constants absorb the contour description and all fixed marker sites. This proves (1). [Schreier action, sphere construction and connected inverse](symmetric-monodromy-on-the-one-face-chord-sector.md#a-fraction-of-the-factorial-population-after-forgetting-the-marks)

For necessity at linear size, the sphere-to-matching injection puts $S_N$ distinct rooted matchings among $D_{4N+1}(O(N))$. Apply the first inequality of (2) and then (3). At $m=4N+1$, for an absolute $K$,
\[
 m\,q_m(Km)^{1/m} \ \ge\ e^{-O(1)} S_N^{1/m}.
\]
For sufficiency use (1) and $\log((2m-1)!!)=m\log m+O(m)$. Extracting an exact tetrahedron size from the sum costs another factor of at most $A(m+t+1)$. [Sphere-to-matching injection](four-site-euler-records-in-one-boundary-matchings.md) · [Transfer from unbounded rates on a subsequence to sphere growth at all sufficiently large sizes](../sphere-filling-growth.md#existence-of-the-limit)

## The cubic size of a genus-$g$ partial matching

A rooted partial matching on $n$ sites has ribbon genus $g$ given by $2g=(\text{number of chords})+1-(\text{number of boundary circuits})$. For $g>0$, the [cycle-deletion reduction](matching-hosts-from-spatial-cycle-deletion-kernels.md) gives a connected degree-three/four core $K$ of rank $2g$. If $K$ has $a$ trivalent and $b$ four-valent vertices, the degree sum gives $a+2b=4g-2$. Split each four-valent vertex into two trivalent vertices joined by one marked edge, assigning two old germs to each end. The resulting cubic graph has **exactly $4g-2$ vertices** for every degree distribution. The new edges are disjoint. Contraction recovers $K$, and specifying their subset costs $\exp(O(g))$. In either direction splitting or contracting uses disjoint regular neighbourhoods of vertices or edges with boundedly many graph ports. Subdivided edge tubes and their exterior incidence charts are charged to the supplied host.

There is a spatial transfer in both directions. From a host of the original circle and chords, contract the mutually disjoint chord edges in their neighbourhoods, delete one edge per prescribed boundary trail, prune the hanging trees and suppress the degree-two paths. These operations give a marked subdivision of $K$ in a sphere at linear cost. From a supplied host of the cubic graph, contract its marked edges and use the edge-disjoint returns of the cycle-deletion construction to restore the original matching. Charging the $n$ sites costs $O(n)$ in the return direction. For a fixed cubic graph, the marked-edge subset and the linear-size decorations of $K$ recover all the input choices with at most $\exp(O(n))$ multiplicity.

Consequently, if $L_{n,g}(t)$ counts the rooted genus-$g$ partial matchings with spatial host size at most $t$, then for absolute constants and $g\ge1$,
\[
 L_{n,g}(t)\ \le\ e^{O(n)} (4g-3)!!\ q_{2g-1}\bigl(O(t+n)\bigr).
\]
This identifies the exact cubic size at which a large family in one genus must survive. The estimate and (1) leave the actual cheap fraction open.

As a finite check, enumerating all configurations on two and four cubic vertices gave respectively 15 and 9,720 connected pairings, in two and five unlabelled classes. Reconstructing the graph via its tree contour and checking the flag-automorphism weights succeeded for every connected input at those sizes.

One may also sample cubic graphs for which all three pairs of named edge matchings form a Hamiltonian circle. At essentially the original sheet count, a construction using the existing circle strands gives the same small-host threshold and a uniformly expanding family. [Three full returns, monodromy and the expanding fraction](three-full-returns-at-nearly-the-original-schreier-degree.md)
