# Reading both numerical endpoints of a zero-span radial print

One edge per completed job records two original numbered receipt sectors in a sphere. The five-job construction recovers every pair after the last operation, including assignments that cross in numerical order. Its size grows from 271 tetrahedra to 1152. A second construction retains eight pairs at 1771 tetrahedra. The working construction uses one face twice for a zero-to-two move, so the two cuts start in the very same angular sector. This avoids requiring the two different numerical sites to have a common spare \(ab\) edge.

## The single-face insertion

Use the [private radial stock](private-radial-pages-and-the-two-edge-reading.md). Make the first, ordinary write at a source \(x\), using the host flip. In the next write at a target \(y\), replace \(mva\) by the three other faces of the tetrahedron incident to the most recent tail. Choose the bank identification that joins the two large tail stars. Remove the other tail, a two-tetrahedron pillow, and use the two link flips and relative cone repair of the [two-tail construction](a-printed-numerical-pair-survives-a-crossing-radial-slit.md). The resulting material \(R\) carries the two \(ktaR\) wings of the original receipts for \(x,y\).

Consider a return site \(z\) admitting the three-triangle cap \(mvR,mRa,Rva\). Apply a zero-to-two move along \(va\) with the *same* true \(vRa\) face as both inputs. A new transverse loop has its two ends at \(R\). In the return disk use the copy of \(vRa\) satisfying both of the following incidence conditions.

- The equality pattern of every true edge in the disk is the same as before the move. The labelled disk is consequently still embedded.
- In the link of \(R\), the loop-end directions are on opposite sides of the disk curve. The two numerical \(kR\) directions are also on opposite sides.

The second test requires the appropriate new face copy; keeping a transported copy of the original generally puts both loop ends on one side. Cut along this disk and cross-sew to the corresponding disk in a fresh constant-size donor. The two numerical wing materials separate, and the transverse loop becomes an actual edge joining them. The donor for this return has the ordinary three-triangle tail cap. This construction uses the original numerical corner \(k\) and its genuine \(kt\) boundary edge.

## A local receiver lemma

Suppose the sewn link at \(v\) has two directions towards \(a\), and let one have degree \(d\). In the link of the actual material \(a\), split along the link circle of this \(va\) direction. Provided this is an embedded circle avoiding the other \(va\) direction, the split produces two actual vertices \(a_0,a_1\), at a cost of \(d\) tetrahedra. Its connector has precisely the triangles of that circle as its surrounding sectors. In the fixtures the circle contains the edge between the two archived tip directions, and the split provides an exterior tetrahedron on their true edge.

After privately subdividing repeated non-guard neighbour directions, flip one \(uva_i\) face. Suppose the two closed vertex stars of the \(a_i\) directions in \(\operatorname{lk}(v)\) now meet in one full edge, with exactly its two endpoints in common. Assume their union has distinct material vertices on its rim, the two split directions of \(m\) occur on that rim, and the base of this patch embeds in the surrounding triangulation. The union \(L\) is a disk, since each star is a disk and the intersection is a boundary interval. Its two centres are nonadjacent interior vertices. The [relative cone replacement](a-relative-reset-of-two-radial-receivers.md) on \(v*L\) therefore pools \(a_0,a_1\). It puts a single true \(va\) through every rim sector without changing the triangulation on the rest of the \(v\)-link. The net change in this local cone step is
\[
 |\partial L|-\deg_L(a_0)-\deg_L(a_1).
\]
The original split connector in the exterior and the edge flattened inside this cone are different true edges. A tetrahedron exterior to the cone witnessing the numerical tip-to-tip edge survives the operation. The subsequent full \(m\) repair removes only tetrahedra incident to \(v\), so the witness outside \(v\) survives that repair too.

This is a local criterion. The availability of the next radial disk also depends on agreement at the true \(ma\) and \(mb\) sectors. In the native construction the entire suspended \(v\)-star is checked again and the actual disk is found separately at **every still-needed site**. The first job uses the full disk with \(abh\); later jobs may drop that last triangle. The \(kt\) numerical edge is common to the two versions.

One additional receiver chart allows the two stars to meet at an isolated direction as well as along their common edge. If the complement of the union has a one-triangle component, adjoin that triangle and test the resulting material patch. The same relative replacement applies whenever it is an embedded disk, both centres are interior and nonadjacent, and the distinguished exterior tetrahedron on the printed edge survives. Neither split \(m\) direction has to lie on the rim of this auxiliary patch. The full \(m\)-receiver test still follows.

**Cyclic order of the working classes.** Fix one true \(mv\) direction and one true \(ma\) direction. For a set of virgin sites having ordinary gates on those same directions, choose one gate per site and group its sites by their true \(mb\) direction. Each nonempty group is an interval in the cyclic \(mv\) order restricted to the chosen sites.

Indeed, in the vertex link of \(m\), the gate for site \(s\) contains the edge path \(V,S_s,W_s,B,A\), where the letters denote the directions to \(v,s,w_s,b,a\). The vertices \(S_s,W_s\) are private and have distinct materials across the sites. For every distinct \(B\), choose one of its edges to \(A\); the individual pages already give such an edge. Remove a small open disk about \(V\), truncating the paths. Their union using the chosen \(BA\) edges is now an embedded tree in a disk, with all its leaves on the boundary in the cyclic \(mv\) order (disregard the root if it has degree one). Cutting the tree at an interior point of \(BA\) separates the leaves of that one group from all the others. If the two sets of leaves alternated, disjoint paths in the two components would join alternating boundary endpoints, contradicting the Jordan curve theorem. This proves the interval assertion without assuming that different \(mb\) groups have different material endpoints.

The original stock can realize any interval partition separated by unused guard sites, at two tetrahedra per separator. In the link of the initial true \(mb\), the private \(mw_i b\) faces occur in the order of the fan. At a separator \(i\), make a zero-to-two move on \(mb\) between its \(mab\) and \(mw_i b\) faces. Its two daughter edges carry the respective arcs of the old circle. Each gets a copy of the \(mab\) face on the same true \(ma\), since the move splits only \(mb\). Continue on the daughter carrying the next separator, using its inherited copy of \(mab\). The operation misses \(v,k,t\) and leaves each original data page on its assigned daughter. In particular an entire target bank and any number of singleton source groups can coexist on the same true \(ma\) at linear cost. A later split of \(ma\) can still remove access to several of those groups at once.

## Inverse and census transfer

An initial position and orientation on \(kt\) order the receipt tetrahedra. Each slit meets its edge link at the selected numerical site, so sewing the donor inserts its single receipt at that site without permuting the earlier sites. In the numerical layout below, targets and return sites alternate on the left and source sites are consecutive on the right. At the end the numerical order and a fixed finite collection of role flags identify the positions in each bank. If reflecting the circle is allowed, this adds at most a factor of two.

From each genuine source or target receipt, cross its \(kta\) face. The opposite corner in the adjacent tetrahedron is its material endpoint. Read the two ends of each marked transverse edge and pair their numerical positions. This reading uses no chronological order of jobs. Before decoding, the verifier erases every birth number, retaining just five receipt roles, the marked corner pairs and the three distinguished vertices \(k,t,a\). The origin starts the circle, and the warm-up receipt at its last position fixes the direction. In target order the decoder returns the ranks of their partners among all source receipts. It rejects repeated material endpoints and unmatched sources or targets. Only the caller compares this output with the input permutation. Return receipts need no endpoint assignment. Old wing faces and old transverse edges are disjoint from the interiors of the subsequent receiver patches in the verified histories.

Thus if \(F_d\) different permutations can be realized with at most \(C d\) tetrahedra, these marked spheres give at least \(F_d/\exp(O(d))\) unmarked spheres cumulatively through that size. The marking cost follows by choosing finite roles on tetrahedron corners, edges and incidences, of which there are \(O(d)\). In particular it is enough to prove \(\log F_d/d\to\infty\). The missing uniform step is to keep enough source choices available after each local repair with a size bound independent of the number of earlier jobs.

## Verified histories

The [standalone Regina replay](verify_zero_span_radial_pairs.py) carries one marked corner pair in an exterior tetrahedron per job. It reads all recorded numerical positions after each job, checks all future gates and the embedded suspended star, and recognises the repaired triangulations as spheres.

The default sources are 14, 15, 16, 12, 13. They meet targets 1, 3, 5, 7, 9 respectively. Each target is followed by its adjacent return. The successive sizes are 448, 624, 800, 976 and 1152 tetrahedra. In the eight-pair example use

```sh
python3 worklogs/verify_zero_span_radial_pairs.py --permutation 5 4 3 2 1 0 7 6
```

This pairs sources 23, 22, 21, 20, 19, 18, 25, 24 with the first eight odd target positions. The final sphere has 1771 tetrahedra. A prescription can fail the local chart tests, and these histories alone do not establish a growing asymptotic rate.

## Allowing unused sites to be lost

There is a weaker sufficient condition than extending all permutations. Start with two numbered banks of size \(d\). At each state let the construction choose its next unused target by a deterministic rule on the prefix. The target can depend on the whole current triangulation. At that target allow at least \(B\) choices of unused source, with one specified repair for each choice. Assume this works for \(r\) jobs on every branch and each final marked sphere recovers the unordered set of its \(r\) genuine pairs. Knowing the two sets of occupied numerical positions costs at most \(2^{2d}\) even when the geometric reader returns only ranks in the two occupied banks.

The marked output and these two subsets determine the branch. Reconstruct the seed, compute its first prescribed target, read its partner, and apply the prescribed repair. Repeating from the resulting state recovers every successive choice. In particular there is no factor of \(r!\) for forgetting the chronological order, even if the target rule visits the positions out of numerical order. More generally, if the same output and subsets give a list of at most \(g\) possible partners for each target containing its actual partner, there are at most \(g^r\) compatible branches by the same sequential reconstruction.

Suppose the terminal size is at most \(N\). There are at least \(B^r\) branches and at most \(\exp(O(N))\) finite incidence markings per unmarked triangulation. Hence for some \(n\le N\),
\[
  \log S_n\ \ge\ r\log(B/g)-O(N+d+\log(N+1)).
\]
For example, suppose the stock and the discarded sites allow \(r\ge c d/L(d)\) jobs, each offering \(B\ge d^\epsilon\) sources for a fixed \(\epsilon>0\), with exact recovery. If the stock costs \(O(d)\) and the average tetrahedron increase per job is at most \(P(d)\), the ratio \(\log S_n/n\) is unbounded as soon as \(L(d)+P(d)=o(\log d)\) along an unbounded sequence of widths. Indeed \(d/r=O(L(d))\), and one can use \(N=O(d+rP(d))\) in the preceding inequality. Thus either site losses or construction costs may increase slowly with width. The geometric estimate still needed is a bound on simultaneous branching, attrition and cost over those histories.
