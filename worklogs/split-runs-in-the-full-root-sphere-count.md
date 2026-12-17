# Count registrations of runs in the unrestricted full-root reduction

Use the [five-side chart and two remaining relator families](growing-common-power-roots-for-all-sphere-triangulations.md). On the \(j\) sites let \(k=c(B)\) be the number of blocks (cycles of \(B\)). A full candidate order \(T\) induces a cyclic order inside each block. A run is a maximal consecutive string of one block in \(T\), counting one run in the one-block case. Write \(s\) for the number of runs. For a fixed chart:

* If every block is a single run, fixing its internal linear record makes the successful cyclic registrations exactly the full cycles in a translate of a transposition geodesic interval, provided the local corner tests pass. At most \(4^k\) registrations survive, even if the corner tests permit \((k-1)!\).
* Uniformly for \(s-k\le t\), the number of successful named orders is at most \(C^j(j+1)^{6t}\), for an absolute \(C\). It is exponential whenever \(t=O(j/\log(j+1))\). This includes all block types, local orders and choices of cuts.

## The induced permutations on run exits

Only consider orders passing the two corner tests. Choose the induced circular order in each block and mark its run exits. The resulting strings are known. The local circular orders cost \(C^j\): in each block of size \(b\), \(u=E^{-1}\) and \(v=E^{-1}B\) are simultaneously noncrossing and generate a transitive action. The two noncrossing records on numbered positions have at most \(16^b\) possibilities, and aligning to the prescribed pair costs at most \(b\) choices. The exit marks cost at most \(2^j\). In the one-block case make a single artificial cut at a fixed site.

Name the \(s\) runs by their exit sites. Let \(U\) cycle each run in its recorded order, closing the exit back to its own entry. For \(L=A,C\) define \(r_L\) on the exits as the first return of \(U^{-1}E^{-1}L\). These are fixed before registering the runs. A cyclic registration \(\sigma\) on the exits defines \(T\) by following each string to the entry of the next one. Thus \(T^{-1}E^{-1}L=\widehat{\sigma}^{-1}U^{-1}E^{-1}L\), where the hat extends \(\sigma\) by the identity off the exits. The first return on exits is \(\sigma^{-1}r_L\).

In the two residual families the letters at nonexits are the identity. At an exit \(i\) the letter is \(g_{[\sigma i]}^{-1}g_{[i]}\), where brackets give the block of that run. Erasing the other letters gives the cycles of \(f=\sigma^{-1}r_A\) and \(h=\sigma^{-1}r_C\). Cycles missing all exits impose the empty word. Temporarily give every run its own height. The resulting \(s\) exit letters \(y_i\) have just one cyclic relation \(W(\sigma^{-1})\), by the prefix substitution. Recovering the original heights imposes \(s-k\) further identifications, one per repeated occurrence beyond the first of a block. Equivalently these impose \(s-k\) extra words on the exit generators.

## Exact evaluation for one run per block

Make a bipartite graph whose vertices are cycles of \(f,h\), with one edge \(i\) joining its two cycle vertices. Its cycle rank is \(\beta=s-c(f)-c(h)+o\), with \(o\) the number of joint orbits. The exponent rows of \(W(f),W(h)\) form its incidence matrix up to changing signs on one shore. The extra full row has all entries 1 and is the sum of the rows for \(f\). Thus before the repeated-height identifications the abelianization has free rank exactly \(\beta\). If the graph is a forest the positive relators themselves kill every generator: a leaf has a singleton word, and deleting its edge shortens the opposite word. At \(s=k\) the exact remaining condition is therefore that the graph is a forest.

Put \(\rho=r_A^{-1}r_C=f^{-1}h\). The forest condition is equivalent to \(\eta=f^{-1}\) lying on a transposition geodesic from \(I\) to \(\rho\). In a forest the rotation system \(f^{-1},h\) has one face per tree. Hence \(c(\rho)=o\) and \(c(f)+c(h)=s+o\). These give \(|\eta|+|\eta^{-1}\rho|=|\rho|\), writing \(|p|=s-c(p)\). Conversely a permutation on this geodesic independently refines each cycle of \(\rho\) by a noncrossing permutation. The joint orbits are the cycles of \(\rho\) and the length equality gives \(\beta=0\). Consequently the exact registrations are
\[
                \sigma=r_A\eta,\qquad
                \eta\in[I,r_A^{-1}r_C],\qquad c(\sigma)=1 .
\]
For one run per block the two corner tests hold globally if they hold on each recorded block, since concatenation of blocks introduces no crossing. The geodesic contains \(\prod_{Z\in\mathrm{cyc}(\rho)}\operatorname{Cat}_{|Z|}\le4^k\) elements.

## Bound the excess for interleaved blocks

For a successful registration \(\beta\le s-k\), since each repeated-height identification lowers the free abelian rank by at most one. For fixed \(r_A,r_C\) the number of registrations of cycle rank at most \(t\) is at most \(C^s(s+1)^{6t}\). Choose the \(\beta\) edge labels off a spanning forest of the incidence graph, at cost at most \(2^s\) over all choices. Delete these sites in numerical order from both rotations, shortcutting the corresponding cycles of \(f,h\). Keep each deleted site as a fixed point during this computation. One deletion changes \(f\) and \(h\) by at most one transposition each, so the final product \(\rho'\) lies at distance at most \(2\beta\) from the prescribed \(\rho\). There are at most \((s+1)^{4\beta}\) such products. On the surviving sites the incidence graph is a forest. Given \(\rho'\), there are at most \(4^s\) choices of the two rotations by the geodesic description. Reinsert the deleted sites in reverse order, using at most \(s+1\) choices per rotation and insertion, including a new singleton. The restored \(f\) determines \(\sigma\). Combining with the inventory of local orders proves the bound.

Together with the component centralizer estimate, unbounded logarithmic count per site requires both an unbounded factorial cost per site of registering repeated component types and an unbounded value of \((s-k)\log(j+1)/j\) on the retained orders. The two remaining relator families must kill their run graph cycle space after repeated heights are identified.

[Permutation, group and native sphere verifier](verify_split_runs_in_full_roots.py)

## A factorial bound with coefficient one in the excess

For prescribed \(\rho\) the number of pairs \(f,h\) with \(f^{-1}h=\rho\) and incidence cycle rank at most \(t\) is at most \(C^s t!\). This improves the deletion estimate to \(C^j t!\) for successful full orders with at most \(t\) extra runs, uniformly over all cycle types of \(\rho\).

Use the bipartite orientable map with rotations \(f^{-1}\) and \(h\). Its face returns on the designated shore give the cycles of \(\rho\): traversing via the rotation at the white endpoint and then the black endpoint gives \(f^{-1}h\). If there are \(o\) components, \(F=c(\rho)\) faces and total genus \(g\), Euler's formula gives \(\beta=2g+F-o\).

First encode an ordered list of component maps with sites unnamed and one face distinguished per component. The cost is at most \(C^s(4g-1)!!\), taking the factor as 1 at \(g=0\). Choose a primal spanning tree in each component and a dual spanning tree on edges outside it. The latter exists since a regular neighbourhood of an embedded tree is a disk and its complement is connected. Erase the dual-tree edges. Each erasure merges two different faces, leaving a one-face map in each component. There remain \(2g\) edges outside the primal trees in total. Encode the rooted plane trees, their bipartite colours and the positions of \(4g\) stubs in the rotations at their vertices. This costs \(C^s\) by plane-tree and weak-composition counts. Pairing the stubs costs at most \((4g-1)!!\). This restores the one-face maps with their rotations. The erased dual-tree edges lie as disjoint arcs in the resulting face disks. Record their end slots in boundary order and their noncrossing pairings in each disk, at cost \(C^s\). Multiple ends at one corner are allowed. Component sizes, roots and a distinguished final face per component all cost \(C^s\). Every map has such a description.

For the registration of labels take the distinguished face in each component to contain its least site label. Mark its \(\rho\)-cycle in the list of named cycles using a bitmap, and order the components by their marked cycles. The marked faces are now assigned. The other \(F-o\) named cycles can be assigned in at most \((F-o)!\) ways. Assigning one starting site per face costs at most \(\prod_{Z\in\mathrm{cyc}(\rho)}|Z|\le2^s\). This labels every edge, since one oriented dart per edge is used in the face return. Finally \((4g-1)!!\le 2^{2g}(2g)!\), and \((2g)!(F-o)!\le\beta!\). Summing the possible genera and component numbers within the exponential factor proves the claim.

The separate inventory of the two locally noncrossing permutations gives the simultaneous bound
\[
   \#\{\text{successful orders with these }k,s\}
       \le C^j\min\left\{\prod_a m_a!,\, (s-k)!\right\},
\]
where \(m_a\) are the multiplicities of the connected component types of \((E^{-1},E^{-1}B)\). In particular \(s\le j\) and \(\sum_a m_a=k\), giving \(C^j\lfloor j/2\rfloor!\) for all orders on one chart. The inventory of base charts is \(C^j\), since the circle of the fixed \(C\) numbers the rooted planar chart. Every contracted sphere input on \(2j\) tetrahedra is recoverable at this same base size by discarding \(C,E\). Thus the factorial bound holds for contracted four-colour sphere classes. The transfer between arbitrary generalized triangulations and contracted coloured ones can change size by a constant factor; a leading \(j\log j\) coefficient requires its size convention.

For contracted graphs the least of the three two-colour cycle counts in a three-colour residue is at most \((j+2)/3\) by its sphere Euler equality. Choose that pair for \(I,B\) and the \(k!\) side recovers the usual one-third coefficient in \(j\)-units. Stronger unconditional estimates for the full coloured homology-sphere class are already available. The gain here is the separate factorial in the number of extra runs, including when the component multiplicities are large. [Coloured bounds at the original size](../coloured-return-pairing-count.md)

## A transposition-distance certificate independent of the runs

For a contracted four-colour sphere table \(I,A,B,P\), set
\[
 \Delta=\frac12\min_{D\ \mathrm{full}}\left(
 \operatorname{dist}(A,D)+\operatorname{dist}(B,D)+
 \operatorname{dist}(P,D)-(j-1)\right)
\]
in transposition distance. The inventory with \(\Delta\le t\) is at most \(C^j(2t)!\) over all three matchings up to simultaneous renaming. Thus a uniform \(\Delta=O(j/\log(j+1))\) would give the unrestricted exponential upper bound.

Each three-colour residue is a connected sphere, so its three bicoloured cycle counts sum to \(j+2\). The four equations imply equality of opposite pair counts and hence \(c(A)+c(B)+c(P)=j+2\). For fixed full \(D\), let \(2g_D(X)=j+1-c(X)-c(X^{-1}D)\). This is nonnegative and even. Since \(\operatorname{dist}(X,D)=j-1-|X|+2g_D(X)\) and \(|A|+|B|+|P|=2j-2\), the minimized half-excess is the minimum of \(g_D(A)+g_D(B)+g_D(P)\). Number the sites in a witnessing \(D\)-order. For each \(X\), the rotations \(X,X^{-1}D\) have the prescribed full product, one face and incidence cycle rank \(2g_D(X)\). The preceding factorial estimate bounds their named inventory by \(C^j(2g_D(X))!\). Multiply the three estimates, use the factorial of the sum, and absorb the choices of genus triples into \(C^j\). The interpolation in the companion proof always allows the first two deficits to vanish. Here the order may distribute the defect across all three permutations.
