# Realizing normal-generating walks with three strands per edge

There is a graph-only sufficient condition for the superexponential sphere lower bound. It allows two specified passages of an edge with **either** registration. The witnesses are partial lists of closed walks on abstract graphs. No input triangulation or choice of surface embedding is required.

Let \(H\) be a connected multigraph of degrees three and four, with the two ends of a loop distinguished locally. Give a list of cyclic walks satisfying these conditions.

1. At a vertex every visit uses two distinct incident halfedges. Across the entire list no unordered pair of halfedges at a vertex is used twice.
2. An edge is traversed at most three times. On edges traversed three times there must exist compatible face orders as follows. At each vertex assign its halfedges injectively to the four faces of a named oriented tetrahedron. A turn from face \(F\) to face \(D\) specifies the \(FD\) edge port on \(F\). On a three-use edge the three paired ports at its two ends must correspond in reverse cyclic order. These are finite local data. In particular compatibility is automatic if the subgraph of three-use edges is a forest: reversing the local orientation reverses all incident cyclic orders, so choose the two orientations successively from a root. No test is needed on the other edges.
3. The conjugacy classes of the walks normally generate \(\pi_1(H)\). Equivalently, assign a different letter to every edge outside a spanning tree, assign the identity to tree edges, and impose each signed cyclic walk word. The resulting group must be trivial. Any basing paths for the walks give the same test.

Every such graph of rank \(r\) produces a sphere with \(O(r)\) tetrahedra from which the unlabelled graph is recoverable with at most exponential ambiguity. Write \(h_r\) for the number of unlabelled graph types admitting at least one such list and choice of orders. Then
\[
 \limsup_N\frac{\log S_N}{N}=\infty\quad\Longleftrightarrow\quad
 \limsup_r\frac{\log(1+h_r)}{r}=\infty.                                      \tag{1}
\]
Walks need not be simple. This criterion counts *graph types*: multiple choices of walk systems or relabellings on one graph cannot supply an artificial factorial.

## The finite list of admissible connections

Use the [inverse-conjugate graph presentation](the-inverse-conjugate-slice-contains-every-sphere.md#the-remaining-test-on-a-graph-including-invariant-triples). Each tetrahedron has three cyclically ordered ports on each face and one strand for each unordered pair of distinct faces. A paired face joins the triples by one of three cyclic reversals. An invariant face connects two of its ports and terminates the third. A strand with a terminal end cannot supply a nontrivial return: the alternating path doubles back, reading inverse letters on the reverse traversal.

A tree attached to the rest at one face can be discarded after recording which of its three ports reconnect to each other. The abstract state is a partial matching. There are exactly four possibilities: any one pair (a single invariant face suffices), or all ports terminated (one tetrahedron with three invariant faces suffices). The tree transports may all be set to the identity.

For a path of two-terminal tetrahedra with arbitrarily many attached trees, record its partial matching on the six ports at its two external ends, including the registrations to the endpoint tetrahedra. A directly paired edge counts as a path with zero inserted tetrahedra. The following is the complete list. The cost is the minimum total number inserted, including attached trees.

| Through strands | Number at cost 0 | At cost 1 | At cost 2 | At cost 3 |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 15 | 1 |
| 1 | 0 | 18 | 18 | 0 |
| 2 | 0 | 18 | 0 | 0 |
| 3 | 3 | 0 | 0 | 0 |

Thus every partial matching with fewer than three through strands is available. Of the six bijections with three through strands, precisely the three cyclic reversals occur.

Here is the finite proof algorithm. Start the one-face table with the three reflections, each at cost zero. For each ordered triple of available states put them on the other three faces of a tetrahedron. Trace its six face-to-face strands to the designated incoming face under each of its three reversing registrations. Insert the resulting matching at cost one plus the three input costs, keeping the least cost. Iterate to stability. Removing the first tetrahedron from any rooted tree gives exactly this recursion, so stabilization is exhaustive, including the empty attachment.

For a path start with each directly paired edge. A step adds one tetrahedron at the far end, chooses an available one-face state on each of its two unused faces, and chooses a reversing gluing at the new far end. Trace the new six-port matching. The cost increment is one plus the costs of the two side states. All ordered choices of incoming and outgoing faces are equivalent: the regular tetrahedral symmetry \(A_4\) acts transitively on ordered pairs of distinct faces; the phases at the joins allow the cyclic coordinate choices. The possible six-port matchings form a finite set. Shortest paths from the three initial states in this finite transition graph give precisely the table. The [executable proof](verify_inverse_slice_core_states.py) uses only path connectivity and extracts the local tetrahedron switches from the literal flag permutations.

## Constructing a passing table

Place a tetrahedron at each vertex of \(H\). At degree three fold its unused face in any phase. Each prescribed turn has its private tetrahedral strand. At a graph edge reserve the prescribed through passages with their exact named ends and terminate all unused ports at both ends. With zero, one or two passages the state catalogue supplies this matching, including both registrations of two-element subsets. With three passages condition 2 gives the direct reversing pairing. The inserted paths and trees add no graph rank. On contracting them to \(H\), each reserved closed strand reads its prescribed walk up to start and direction. Condition 3 kills the group, so the inverse-conjugate construction gives a sphere.

If \(v,e\) count the vertices and edges of \(H\), then \(v\le2r-2\) and \(e=v+r-1\le3r-3\). The construction uses at most \(v+3e\le11(r-1)\) source tetrahedra and hence at most \(264(r-1)+2\) promoted tetrahedra. To recover \(H\), delete the marked sheet, read the graph of tetrahedral components and paired face triples, prune the pendant trees, and suppress degree-two vertices. This works with loops and multiple edges. Forgetting the colours and shore costs at most 48 choices in a connected table. Selecting one of the possible sizes costs at most a further linear factor. Hence a superexponential number of successful graph types suffices for (1).

Conversely an ordinary \(n\)-tetrahedron sphere has a four-regular dual multigraph of rank \(n+1\). Take one walk per unoriented alternating \(u_0,x\) circuit in its original flag chart. Each tetrahedral turn appears exactly once, all face registrations reverse, and the words normally generate by the graph presentation. On one representative of the unlabelled graph there are at most \((4!)^n\) halfedge-to-face assignments and at most \(6^{2n}\) affine face maps. Thus \(S_n\le (4!)^n6^{2n} h_{n+1}\), proving the other direction of (1).

These same states compress an arbitrary connected inverse-slice diagram of rank \(r\ge2\). After pruning and suppressing, a missing face at a degree-three vertex carries one of the four cap states. Each suppressed path carries one of the 73 wire states. On tracing a closed strand, write a signed kernel edge at each through passage and nothing at a same-end return. A circuit internal to an erased tree or path reads the identity. Strands ending at fixed flags give backtracking words. Contraction is an isomorphism of graph fundamental groups taking each relator to the word just read. Replacing each tree and path by a minimum witness gives the same group on at most \(2v+3e\le13(r-1)\) source tetrahedra. This general compression permits even the repeated turns supplied by a cap at a degree-three vertex.

## Allowing a doubled turn or an orientation defect

At a cubic vertex one turn may be used twice. Fold the fourth face so its flags leading to the two chosen faces are interchanged. The two active faces now have a second passage besides the direct tetrahedral strand. Identify the two occurrences with these passages in either order when checking three-use edges. On a cubic graph three-use edges form disjoint paths and circles: an edge with three uses must abut a doubled turn, and only the two halfedges of that turn can have three uses there.

On a three-use edge one can realize the other three port bijections at the price of a new generator with explicit exponents. Insert a tetrahedron with left and right faces open and pair its remaining two faces to each other. In the checker's cyclic flag coordinates the internal pair gives the following records.

| Internal phase | Right positions reached from left positions 0,1,2 | Exponents of the internal loop |
|---:|---|---|
| 0 | 2,0,1 | \(1,0,-2\) |
| 1 | 2,0,1 | \(2,0,-1\) |
| 2 | Only the middle left position passes through | A monogon kills the loop |

In the first two phases the three paths account for all six tetrahedral strands and leave no internal polygon relator. A reversing gluing at each end of the cyclically preserving bijection gives any desired cyclically preserving end-to-end registration. For a fixed registration the input phase still cyclically rotates the powers and the output phase is then determined. Inverting the chosen generator in the second row exchanges the two nonzero powers of the first. Thus **any assignment of the exponents \(0,1,-2\) to the three specified passages** is available, independently at each defective edge.

Put the original kernel-edge transport \(g_e\) on the segment after the inserted tetrahedron, giving the earlier segment identity transport. A forward crossing now reads \(t_e^{s}g_e\), and a reverse crossing reads its inverse, with \(s\) the chosen exponent and \(t_e\) the new loop. This works for tree edges and loops too. Killing the \(t_e\) recovers the original walk words. If those normally generated \(\pi_1(H)\), the actual group is normally generated by the orientation-defect loops. Their orders require a separate argument.

If the modified walk presentation on a family of graphs is finite of order at most \(d_r\), the full return group, a quotient of it, also has order at most \(d_r\). Its rational first homology vanishes, so the truncation has spherical boundary. The universal cover of the capped output is a sphere of size \(O(rd_r)\). Forgetting its deck action costs at most \((24N)^{1+\lfloor\log_2 d_r\rfloor}\) choices at \(N\) tetrahedra: an automorphism is determined by the image of an ordered tetrahedron and a subgroup of order at most \(d_r\) needs at most \(\lfloor\log_2 d_r\rfloor\) generators. Marking the inserted loop tetrahedra before removing their loops costs only exponentially many choices in \(r\). The graph then follows by pruning and suppression. For example \(\exp(\Omega(r\log r))\) graph types and \(d_r=o(\log r)\) would suffice. For a single defect the [normal-torsion test](normal-torsion-and-consecutive-power-tests-in-the-inverse-slice.md) needs only a proof that its normal generator is an involution to give a sphere cover of degree at most two.
