# Meridian cycles meeting in a tetrahedron or a face

The shared-cycle argument below leads to the \(8/25\) coefficient after contracting repeated corner parts. Joint packing and bounded pivot blocks sharpen the original-size rational-homology-sphere and \(S^3\) upper bound to \(C^N N^{181N/570}\). The proof below retains its original constants. [Intermediate three-strand estimate](three-strand-link-clusters.md) · [Current combined bound](joint-four-slot-meridian-packing.md#combination-with-larger-bounded-pivot-blocks)

Let \(N\) be the number of original tetrahedra and \(t=b_1(M;\mathbb Q)\). For \(0\le\theta<1/3\), the number of connected uncoloured generalized triangulations of closed 3-manifolds satisfying \(t\le\theta N\) is at most
\[
            C_\theta^N N^{(1/3-\delta_\theta)N},
       \qquad \delta_\theta=(1/3-\theta)^2/14 .
\]
In particular rational homology spheres, including \(S^3\), number at most \(C^N N^{(1/3-1/126)N}\). The signed low-rank port count is unchanged. The high-rank construction allows selected cycles to share one dual edge as well as one dual vertex. A separate encoding handles gluings whose incident tetrahedra carry the same set of four slot labels. [Low-rank port count](signed-port-count.md) · [Previous cactus estimate and notation](cactus-meridian-packing.md)

Use the partition of all vertex links into clusters of at most \(D\) triangles, with \(b=O(N/\sqrt D)\) exceptional paired faces. Every tetrahedron carries four distinct true global slot labels: the cluster name and its position at that tetrahedron. Nonexceptional paired faces have the same set of three slot labels. Let \(B\) count **nonloop, nonexceptional dual edges** whose endpoint tetrahedra have the same full set of four true labels. If a nonloop nonexceptional edge is not counted in \(B\), the union of the slot sets on its two tetrahedra has exactly five different labels.

## Merging the two ends of a shared dual edge

Let \(h\) be the first Betti number of the partition incidence graph. The exterior-product argument gives \(m\ge h-t-3b\) independent nonzero projected simple cycles whenever the right side is positive. There is one selected cycle per distinct original primal-edge meridian in this family. Its dual edges come from that meridian's walk and are all nonexceptional. When cutting a nonsimple walk at repeated tetrahedra, one of the resulting cycle's turns can join half-edges from different original visits. We account for this explicitly. [Selection of simple cycles](cactus-meridian-packing.md#choosing-independent-simple-cycles)

Initially put one intersection mark on each common tetrahedron for each pair of distinct selected cycles. For a fixed pair, look at the dual edges the cycles share, retaining only nonloop edges outside the set counted by \(B\). This is a disjoint union of paths, possibly with isolated vertices: as subgraphs of simple cycles degrees are at most two, and a shared component that is itself a cycle would make the two cycles identical. This includes length-two cycles of parallel dual edges. A loop cannot be shared by distinct simple cycles. Within each of the paths choose disjoint edges (in the graph matching sense), at least the number of edges minus the number of its internal vertices. For each chosen edge replace its two endpoint marks by one mark for that edge. All remaining single-tetrahedron marks stay in place. Make a loopless intersection multigraph on the original \(m\) selected cycles with one edge for each resulting mark. Matching choices are separate for different pairs.

For a tetrahedron \(T\), let \(q_T\) count the selected cycles visiting it. For a dual edge \(e\), let \(q_e\) count selected cycles traversing it. Each tetrahedron has six original visits, one per local primal edge, and each face has three original strands. Thus \(q_T\le6\), \(q_e\le3\), and \(\sum_{f\text{ at }T}q_{e(f)}=2q_T\), counting both half-edges of a loop separately. Define \(a_T\) as the number of pairs of selected cycles that take exactly the same two local face half-edges at \(T\). An internal vertex of a pair's shared-edge path necessarily uses such a common turn. The number of edges in the intersection multigraph is at most
\[
 \sum_T\left[\binom{q_T}{2}
      -\tfrac12\sum_{f\text{ at }T}\binom{q_{e(f)}}2 +a_T\right]+3B .
\]
Indeed the number of shared eligible edges, counted over cycle pairs, is at least \(\sum_e\binom{q_e}{2}-3B\). Loops have \(q_e\le1\), and no selected cycle uses an exceptional edge. Subtract the matched edges from the original mark count: the loss from adjacent eligible edges is at most \(\sum_T a_T\).

Each bracket is at most nine. If \(q_T=6\), each selected meridian had exactly one original visit to \(T\), and the six turns are the six distinct pairs of local face half-edges. Thus \(a_T=0\), and all four incident \(q_e\) equal three, giving \(15-6=9\). If \(q_T=5\), at most one of these meridians could have used two different original visits there. The other turns correspond to distinct actual local edges, so \(a_T\le1\). The four face counts total ten. Convexity of \(\binom{x}{2}\) on nonnegative integers makes their binomial sum at least eight, attained at \((3,3,2,2)\). The bracket is then at most \(10-4+1=7\). If \(q_T\le4\), at most three selected cycles can share one turn since a face carries at most three strands. At most three equal-turn pairs are possible (multiplicities \(3+1\) give the maximum for four cycles). Dropping the nonpositive middle term gives at most \(6+3=9\).

Hence the intersection multigraph has at most \(9N+3B\) edges. The random-order induced-forest inequality, which counts parallel edges separately, supplies at least
\[
                      p\ge \frac{m^2}{9N+3B+m}
\]
cycles whose induced intersection multigraph is a forest. Between any two of them the original intersection is empty, one tetrahedron, or the two endpoints and shared edge represented by a single merged mark. No three meet at a tetrahedron, since that would give a triangle among their three cycle-pair adjacencies. [Induced-forest estimate](cactus-meridian-packing.md#a-forest-in-the-intersection-multigraph)

## Encoding the union and its slot equalities

In each component of this forest realize every selected cycle as the boundary of a polygonal disk, allowing a two-sided polygon for a two-edge cycle. The identifications with neighbouring polygons are along one boundary point or one boundary edge. The attachment sets for distinct neighbours on the same polygon are disjoint because no three cycles meet. Glue along the forest in rooted order. A disk can be attached in the available exterior sector at a boundary point or on the free side of a boundary edge, so the resulting one-skeleton is planar. Equivalently each tree of edge-glued disks is a planar disk, and attaching trees of such pieces at points preserves planarity. A single selected loop, if present, admits the same drawing; it has no common loop edge with another cycle. The graph is the actual union of the selected cycles, without duplicate copies of shared dual edges.

Add isolated unused tetrahedra and use a spanning tree of the resulting components to connect the graph by edges of the original dual graph. These added edges are bridges and preserve planarity. The resulting spanning graph is a subgraph of the four-valent dual graph and has at most \(2N\) edges. A rooted plane map of this size costs \(C^N\) possibilities and numbers all the tetrahedra. Assign half-edges to tetrahedral faces and record the local corner partitions, affine face maps, exception flags and bijections of the three formal slots at every nonexceptional gluing. These cost \(C^N\). If desired the selected cycles can be marked by their local face-to-face turns at each tetrahedron, again with bounded choices. The planar embedding is auxiliary and imposes no embedding requirement on the full dual graph.

For a selected cycle of length \(a\), its four-slot equality graph has at most \(a+2\) components, since at a change of corner part at most two slot tracks continue around the whole cycle. Build a component of the selected union in forest order. Attaching at one tetrahedron identifies four separate formal components in each piece, since the four global slot labels there are different. Attaching along an edge identifies **five** separate components in each piece: three pairs of face slots are already identified across this edge and the two omitted labels are distinct from each other and the other three. The five true labels cannot have coalesced in either piece, since all recorded equalities preserve the true labels. Thus attaching along a point adds at most \(a-2\) components and \(a-1\) new tetrahedra. Attaching along an edge adds at most \(a-3\) components and \(a-2\) new tetrahedra. Each case saves one component relative to the new tetrahedron count. The initial cycle also saves one, since its count is at most \(a+2\), in the normalization of three extra components for a connected piece.

Adding a nonexceptional bridge between separate pieces merges three distinct slot components. After omitting the \(b'\le b\) exceptional bridges, the full spanning graph therefore has at most \(N+3+3b'-p\) colour variables. The palette of \(\lceil N^{1/3}\rceil\) colours, the linear list of compatible nonexceptional face pairs and the arbitrary remaining exceptional pairings yield
\[
              C_D^N N^{(N-p)/3+b}.
\]
This uses the original good-colouring estimate for fixed true cluster data; only the abstract planar skeleton and its bounded local decorations precede the colours in the code. [Face-pair and colour decoding](homology-palette-saving.md#colour-equalities-around-the-packed-cycles)

## When the full four-slot sets agree

Independently, take a spanning forest of the graph of the \(B\) nonloop nonexceptional edges whose tetrahedra have equal four-slot sets. In a nontrivial component on \(v\ge2\) vertices there are at most \(2v\le4(v-1)\) edges by degree four, including multiplicities. Hence this forest has \(z\ge B/4\) edges. Extend it to a spanning tree of the full connected dual graph. Record which tree edges are in the forest and, on each of them, the bijection of **all four** slot positions preserving their true labels. This costs at most 24 choices per edge and is legitimate even though the two omitted corners need not be identified in the affine gluing.

On a forest edge four distinct colours are inherited as formal variables, on any other nonexceptional tree edge three are inherited, and on an exceptional tree edge none are needed for the matching constraints. More precisely the inherited true slot labels are pairwise distinct; the palette colours assigned to them may coincide. With \(b'\) exceptional tree edges the variable bound is \(N+3-z+3b'\). Using the same palette decoder gives \(C_D^N N^{(N-B/4)/3+b}\). The decoder needs just the marked forest inside a rooted tree, not the original membership list of all \(B\) pairs.

## The global bound

Put \(s=1/3-\theta\), \(\delta=s^2/14\), and choose fixed \(D\) with \(b/N\le\delta/100\). The four-slot forest alone gives the desired exponent if \(B/(12N)\ge\delta+b/N\). Otherwise \(B/N<12.12\delta\). Apply the signed low-rank bound if \((2h+t)/3\le(1/3-\delta)N\). In the other case,
\[
             m\ge h-t-3b\ge(1.5s-1.53\delta)N=cN.
\]
Since \(s\le1/3\), one has \(1.46s\le c\le1/2\), and \(9+36.36\delta+c<9.8\). The function \(x^2/(9N+3B+x)\) is increasing for \(x\ge0\). Therefore the shared-edge packing gives
\[
       \frac p3-b\ \ge\ \left(\frac{1.46^2}{29.4}-\frac1{1400}\right)s^2 N
                              >\frac{s^2}{14}N .
\]
Use the planar union code in this case and sum the polynomially many choices of \(h,t,B\). This proves the stated count and, at \(\theta=0\), the saving \(1/126\). Passing to actual subgroups and multiplying by the positive determinant weights costs only exponential factors in \(N\). The bound also applies to the original sphere question, whose exponential upper bound remains open. [Subgroup and positive-determinant comparison](positive-homology-count.md)
