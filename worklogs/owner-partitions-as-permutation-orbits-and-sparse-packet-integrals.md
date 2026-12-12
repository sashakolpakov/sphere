# A packet assignment is the orbit partition of one freely chosen permutation

Let \(P\) be a partition of \(m\) ordered boundary sites. Let \(b(P)\) be the minimum size of a triangulated ball in the fixed disk chart with disjoint connected owner branches realizing this partition. Each site has its own short contact with its branch. Write \(t_m(\sigma)\) for the usual relative permutation-port size. With absolute constants,
\[
             b(P)+m\ \asymp\ m+
               \min_{\operatorname{Orb}(\sigma)=P}t_m(\sigma).
\]
The minimum allows a completely independent cyclic order on each owner class. It does not prescribe a successor packet, the order of the owners, or a common cycle direction. The estimate applies to partial injective packets and to unequal owner multiplicities.

## From a partition to a permutation and back

Given the owner ball, take a tree inside each branch spanning its sites, with a short private tooth to each boundary contact. Inside its regular neighbourhood take a ribbon disk of that tree, ending next to each tooth. At a high-valence vertex choose a disk patch in its link sphere with an attaching interval for every incident foot. For example thicken a tree spanning the feet in the punctured link, extending separately to each terminal disk. Its frontier visits all the feet in some cyclic order. Their order is free here. Connect the patches by bands along the tree edges. This is a disk since the underlying graph is a tree, and orientations of bands can be chosen without a cycle constraint. Different owners occupy disjoint neighbourhoods. These constructions have total size linear in the starting triangulation: vertex link meshes and edge tube charts sum to a constant times the number of tetrahedral flags, and each tree edge uses one band.

Orient each resulting frontier circle. At every terminal remove its short turn around the tooth and extend its incoming and outgoing ends to a pair of adjacent boundary sites. The local pair may be exchanged in its own small disk to make all input/output conventions agree. The remaining proper arcs send the outgoing end at a site to the incoming end at its successor on its owner's circle. A singleton produces an identity strand. Separate the input and output banks of the interleaved pairs by one stable binary partition, with a reversal of the output diameter if needed. The actual relative collars cost \(O(m+b(P))\). This yields one permutation port whose cycles are precisely the prescribed classes.

Conversely, close a supplied permutation port in \(S^3\) by the identity return ball. Put a numerical rail in the identity ball parallel to a transverse diameter, with a short rung to each return strand in order. The permutation strands and the returns form a disjoint circle for each orbit. Break each circle once away from all rungs. The resulting disjoint paths are the owner branches. Remove a small regular neighbourhood of the numerical rail and the beginnings of its rungs, stopping before the owner paths. This neighbourhood is a ball, and its exterior is a ball by PL Schoenflies. An ordered boundary arc of the neighbourhood visits the truncated tips in rail order. Use its disk collar to put them on the standard diameter. Fixed derived-neighbourhood charts and the linear collar cost \(O(t_m(\sigma)+m)\). This uses the [orbit-port construction](reading-the-orbit-of-a-prepared-permutation-port.md) while retaining the orbit *components* rather than a specified concatenation of their listings.

## Integrate owner runs along a sparse set of return sites

Take a template permutation \(\rho\) of the \(m\) sites. Select a set \(S\) of \(q\) starts meeting every template orbit, ordered by its original numerical names. Cut each orbit into consecutive runs that start at these sites. Any desired partition \(A\) of the \(q\) runs induces a partition \(P\) of all \(m\) sites by giving each run its owner's identity. Then
\[
                b(P)=O\!\left(m+t_m(\rho)+b(A)\right).
\]
In particular the price of linking the runs by owner is measured at their number \(q\), independently of their lengths and the number of intermediate packet boundaries they cross.

To construct it let \(\nu\) be the first return of \(\rho\) on \(S\). It has a relative port of size \(O(t_m(\rho)+m)\). Indeed use a supplied [orbit-list port](reading-the-orbit-of-a-prepared-permutation-port.md) to put the sites in concatenated template-cycle order. Restrict its strands to the \(q\) selected positions, retaining their relative order on each bank. A linear collar compresses the two sparse bank lists. In concatenated order rotate each nonempty cycle block of selected sites by one, then return through the inverse of the restricted listing. This is the required first-return map on the original \(q\)-site order.

Choose \(\zeta\) on \(S\) whose cycles encode \(A\), using the first equivalence. Form \(\tau=\zeta\nu^{-1}\) on the selected list, and extend it to \(\bar\tau\) fixing all other sites. A stable binary split, the \(q\)-site port in its selected bank, and the inverse split cost \(O(m+t_q(\tau))\). In \(\bar\tau\rho\), the last site in the run starting at \(s\) would previously have reached \(\nu(s)\). It now reaches \(\zeta(s)\). All internal successors of every run stay fixed. Hence its orbit partition is precisely \(P\), proving the claimed size. The estimate permits endpoints that are numerically scattered across all boundary packets. It pays once for the entire actual template and for the selected return port.

## A fixed-boundary integral with factorial row marginals

For a concrete family take \(s\) consecutive packets of \(h=2^k\) sites each. All packets use each of the \(h\) owners once. The first packet names the owners in its site order, so simultaneous renaming has no effect on the count. Between successive packets prescribe a bijection \(\delta_t\) from the current site of each owner to its next site, \(1\le t<s\). The observed assignment gives the initial-to-current bijections, which are the successive products of the \(\delta_t\). Conversely it recovers every \(\delta_t\) by comparing the two adjacent packets.

In fact only **one joint transition port** is required. On all \(sh\) sites take the direct sum of the transitions, with an identity block at the last packet, and follow it by the fixed cyclic shift of the packet index. The latter is a two-block exchange costing \(O(sh)\). Close the port with identity returns and attach the numerical comb as above. Delete the \(h\) closing permutation strands going from the last packet back to the first. One path survives for each owner, meeting each packet exactly once, regardless of what the total product around the packet sequence would have been. Exposing the comb therefore gives the whole fixed-boundary table at \(O(sh)\) plus the cost of the *joint* direct-sum port. An arbitrary joint realization can be used, even if it is cheaper than routing its blocks individually. This differs from evaluating only the last product of the sequence.

Designate \(b\) transitions as independent unrestricted changes of coordinates and take all other transitions independently from the full rooted binary-tree automorphism group on the \(h\) sites. This gives exactly
\[
        (h!)^b\,2^{(h-1)(s-1-b)}
\]
anonymous assignments on one fixed boundary. The binary-tree group has independent swaps at its \(h-1\) internal nodes, and [nested strand-tube substitution](linear-permutation-ports-for-solvable-schreier-actions.md) realizes each element in \(O(h)\) in the same order. The explicit general sorting bound costs \(O(h\log h)\) per unrestricted transition. Thus every assignment in this family has a ball costing
\[
                         O(sh+b h\log h).
\]
When the first transition is unrestricted, every later packet admits every one of the \(h!\) possible readings even after the first packet has fixed all names. Under independent uniform choices each of those later rows has the uniform distribution on \(S_h\). For \(s=h\) and \(b=\lceil h/\log h\rceil\) the whole table still takes only \(O(h^2)\) tetrahedra. Its *joint* logarithmic count is \(\Theta(h^2)\).

At \(b\asymp h\log^*h/\log h\) the same genuine joint count is \(\Theta(h^2\log^*h)\). Here a single ball for the \(b\) unrestricted transition blocks at total cost \(O(h^2)\) on a family of \(\exp(\Omega(bh\log h))\) choices would retain that entire gain. The other \(h-1-b\) blocks, all prefix readings, owner anchoring and actual closed sphere together cost \(O(h^2)\). The current separate filling for the \(b\) unrestricted blocks uses \(O(h^2\log^*h)\). For a fixed-knot source, designate one contact per (packet,site) and one target per (packet,owner). The observations give a bijection between these equal lists. The [compressed knot array](graph-cover-voltages-for-the-compressed-knot-markings.md) supplies the cut-and-capped sphere at the same \(O(sh)\) additional cost.

The [finite check](verify_owner_orbit_packet_integrals.py) verifies the sparse return correction on 1,050 templates and checks every three-packet mixed assignment at widths one, two and four, including the full set of final-packet readings.
