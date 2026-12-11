# Joining two balls at many sites while guaranteeing the output topology

Let \(B_1,B_2\) be PL three-balls. In each choose \(k\ge1\) disjoint embedded PL disks. Each disk meets the boundary in a single boundary arc \(P_i\), and the complementary arc of its own boundary is a push-off into the ball, with the same endpoints. All disks, including their endpoints, are disjoint. Cut open along them. On each slit the two banks together give a disk on the new boundary. Glue the two slit balls by an orientation-compatible matching of corresponding bank disks. There are \(k\) disk interfaces.

Choose a tree on these \(k\) interfaces. For each edge \(ij\) take a boundary curve made of an arc on either ball from interface \(i\) to interface \(j\), meeting the two interface rims at their ends and otherwise missing the interfaces. Use the same endpoints on the two sides. Require these curves to be simple and pairwise disjoint. Attach a 2-handle along each. The result is a three-ball for **every** such choice, including when the input balls carry unrelated triangulations. At the level of topology the curves always exist: a tree on the bank disks can be drawn by arcs on a punctured sphere, transported to the second punctured sphere by a homeomorphism matching the labelled boundary circles and their prescribed boundary parametrizations. Prescribed short arcs in triangulations are a stronger requirement.

To see the assertion about the slit, remove a small regular neighbourhood of the slit disk relative to its boundary arc. The neighbourhood is a ball meeting the old boundary in a disk. The new boundary after the replacement is a PL sphere, so the complementary ball follows by PL Schoenflies. This model gives the same two banks. Perform the disjoint cuts successively. The two balls glued at \(k\) disks give a handlebody with spine the graph of two vertices and \(k\) parallel edges \(e_1,\ldots,e_k\), all directed from the first ball to the second. A connector curve for \(ij\) represents the conjugacy class of \(e_i e_j^{-1}\) up to orientation. Attaching 2-handles on the tree kills the entire fundamental group: after contracting one base edge, the tree relations identify all other edges with it. The Euler characteristic increases from \(2-k\) to \(1\). For a compact simply connected orientable three-manifold, duality and the exact sequence of the pair give \(H_1(\partial)=0\). Since \(\chi(\partial)=2\), there is exactly one sphere boundary. Capping and applying three-dimensional Poincaré and PL Schoenflies proves the result.

## The quantitative lower-bound target

Suppose an initial ball has \(k_0\) sites with \(q\) choices each, and \(O(qk_0)\) tetrahedra. Keep \(k_0\) fixed and let \(q\) grow. Use two inputs at each join. At depth \(j\) require \(k_j=2^j k_0\) sites. A possible design uses a separate disk for each choice, records the chosen slot on its two lifts, and keeps the other slots available. The essential numerical conditions for this design are:

* For a pair of depth-\(j\) inputs the join supports at least \(q/2\) choices at each of at least \(k_j/2\) sites, with a legal join at the other sites. The choices may be combined independently.
* The largest size satisfies \(N_{j+1}\le2N_j+Ck_j\), including the full connectors, or the same terminal bound follows from counting all cells and their incidences before a final triangulation.
* From a decorated output its ordered input pair and selected choices have at most \(\exp(Ck_j)\) readings. Forgetting the remaining decoration on the final ball has multiplicity at most \(\exp(CN_j)\). The constants are independent of \(j,q\).

It suffices to maintain these estimates only for \(j<\lfloor q/8\rfloor\). For example suppose the total number of retired slots in the two new copies increases by at most two per old site, in addition to the slots already retired in the two inputs. At depth \(j\) the mean number retired per site is at most \(j\). Across two matched inputs the mean size of the union of the two retired sets is at most \(2j\). Hence a fraction at least \(1-4j/q\) of the sites have at least \(q/2\) common choices. This only controls the mean. A construction also needs a usable choice or a bypass at the remaining sites.

If \(A_j\) denotes the number of decorated outputs across all allowed sizes, these requirements imply
\[
 \log A_{j+1}\ge2\log A_j+
 k_j\bigl(\tfrac12\log(q/2)-C\bigr),\qquad
 N_j\le 2^jk_0\bigl(C_0q+Cj/2\bigr).
\]
Putting \(j=\lfloor q/8\rfloor\) gives \(\Omega(2^jk_0q\log q)\) logarithmic count for \(O(2^jk_0q)\) tetrahedra. For simplicial ball outputs, coning the boundary costs at most four more tetrahedra per input tetrahedron and the cone vertex recovers the ball. After forgetting all marks and choosing one size, this would give \(\log S_N=\Omega(N\log\log N)\) along an unbounded sequence. For a polyhedral description the terminal bound must include an honest compatible triangulation, with the indicated bound on the number of readings.

The topological join above is unconditional. We do not yet have connectors meeting the size and recovery estimates. In the polygonal proposal a chord can join two selected slots on one connector face. After the join the next such face can consist of parts of old faces backed by different three-cells. Erasing the subdivision of the exposed face requires a compatible replacement of the underlying three-cells and a way to recover the old choices. Charging for the new chord alone would omit this part of the tetrahedron count.

## Keeping two marked gaps per site without losing the entropy

Here is sufficient rank bookkeeping for a version with a distinguished entrance and exit at each site. It addresses a particular difficulty with a gate passing through a tube cap: the next cut may have to lie between the two marked gaps. This is a conditional counting lemma. There is no proved relative ball replacement here realizing all its hypotheses.

Suppose a site consists of a circle of \(Q\) live slots, divided into two intervals by the gaps. Write \(h\) for the smaller interval size. Suppose one may:

1. Measure ranks from the entrance along the longer interval, interchanging the roles of the two children at any paired site.
2. Choose rank \(x\) from child A and rank \(Q+1-x\) from child B, provided both choices belong to the respective longer intervals. Consume those slots. Produce two sites of \(Q-1\) live slots apiece, with the two gaps dividing **each** new site into parts of sizes \(x-1\) and \(Q-x\). The order and distribution of the surviving old slots are determined by the input and the choice, up to a constant number of template choices per site.
3. Pair two ordered lists of sites in reverse order. In the output the two sites from each pair are consecutive, and the order of these pairs is prescribed. These operations, including preparing the next gate, cost at most \(Ck\) *net* tetrahedra per join of two \(k\)-site balls.

Begin with two sites and \(q\) slots per site, using \(O(q)\) tetrahedra. In every list designate the first half as control sites with \(h=1\); the remaining sites have arbitrary \(h\). Reversal pairs every control with an ordinary site. Designate the control as B. Then all ranks in

\[
                  2\le x\le Q-h_A
\]

are allowable, since the long interval of B has \(Q-1\) slots. For the first half of station pairs take \(x=2\). Both outputs again have minority size one. For the second half, independently choose any integer in \([\lceil Q/8\rceil,\lfloor Q/4\rfloor]\). For large \(Q\) this gives at least \(Q/10\) choices, since \(Q-h_A\ge Q/2\). The output list again has control sites in its first half, regardless of every free choice. This handles complementary ranks across every level using only a single reversal of the entire list.

Use \(d=2^J\) leaves and \(J=\lfloor q/2\rfloor\) levels. There are exactly \(d\) paired sites across each level, half freely selectable, and \(Q\ge q/2\) throughout. This gives at least \((q/20)^{dJ/2}\) histories at a final cost \(O(dq)\). A sufficient inverse would preserve two marked paths per leaf ordering its original slots, and for each choice a recognizable connection between its two consumed original slots. A constant colour alphabet on simplices costs \(\exp(O(dq))\). Even allowing arbitrary names and orientations for all \(2d\) paths costs at most \((2d)!2^{2d}=\exp(O(dq))\). The leaf names of a joined pair determine their least common ancestor in the prescribed binary tree. Working upwards, the earlier allocations determine its current pair of sites, and the positions on their known input paths recover its rank. Thus this inverse needs no level label per connection. With the stated geometric and inverse hypotheses it would give \(\log S_{N_j}=\Omega(N_j\log\log N_j)\) along a sequence after coning the final balls and choosing one size at each cutoff.

The outstanding geometric condition is simultaneously maintaining the two gap positions, the paths recording old slots, and the next gate at the stated **additive** cost. For instance, in a proper tube \(D^2\times I\), take a surviving gallery disk on each of its two long sectors. Here a gallery joins a vertical line on the tube to the external boundary, with its other three sides on that boundary. The two galleries joined by a chord times \(I\) form a properly embedded disk in the ambient ball. A connected boundary gate disjoint from the two tube caps and the gallery footprints cannot reach opposite sides of that disk. A gate allowed to cross a cap must account for the resulting identification of its neighbouring rectangle spots when two balls are glued. The numerical lemma does not assume that this identification has been realized.
