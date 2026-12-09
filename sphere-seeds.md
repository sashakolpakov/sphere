# Recovering a one-vertex gluing from a set of its edges

Fix an oriented planar vertex link $L$ of a one-vertex generalized tetrahedral triangulation. For $N$ tetrahedra the link has $12N$ darts, $4N$ triangular faces and $2N+2$ vertices. Write $b$ for rotation of each corner triangle, $t$ for the side-pairing involution, and $p=b^{-1}t$ for cusp rotation. A cusp is a cycle of $p$. A triangulation realizing this link pairs the two endpoint cusps of each three-dimensional edge. Its involution $k$ exchanges their darts, with $kpk=p^{-1}$. The oriented triangle relation is $(kb^{-1})^3=1$. Permutations below act on the left. We count one-vertex triangulations of closed oriented manifolds. Its $N+1$ edges are all loops at that vertex, with distinct endpoint cusps.

Choose some edges of a completed triangulation $T$ as seeds. One may add any edge when a triangular face contains it once and both other side occurrences belong to already known edges. Those two occurrences may be the same known edge. Let $s(T)$ be the least number of seeds from which these steps reach every edge. This definition refers only to the incidence of edges and triangles and makes sense before choosing a group presentation or a dual spanning tree.

**Counting theorem.** Uniformly in the given link, the number of completions on its fixed dart set admitting $s(T)\le r$, for $0\le r\le N+1$, is at most
$$
6^{N+1}\sum_{i=0}^r {2N+2\choose 2i}(2i-1)!! .
$$
The term $(-1)!!$ is one. Summing over all oriented link types gives $e^{O(N)}(2r-1)!!$ as an upper bound for the corresponding unrooted triangulations. The same estimate absorbs the polynomial cost of rooting. In particular, for every fixed $C$ the subclass with $s(T)\le CN/\log(N+1)$ has at most exponentially many members. This applies to the $S^3$ members of the subclass.

## Why the given data force the whole gluing

Set $a=kb^{-1}$. The three darts in each $a$-orbit, considered as edge occurrences, run around a face of an abstract tetrahedron. Each of the paired three-dimensional faces is seen on its two tetrahedral sides. The other dart of a given oriented tetrahedral edge occurrence is obtained by $k$. If $k(x)=y$ is specified, then $k(p^ix)=p^{-i}y$ fixes the entire matching between the two corresponding cusp cycles, including its offset.

The order-three relation gives the pointwise identity
$$
                 k=bkbkb .
$$
Indeed, $kb^{-1}=a=(a^{-1})^2=bkbk$. Start from the full matching on the seed cusps alone. Scan the darts. Whenever the two intermediate calls to $k$ on the right hand side are known, install the resulting value of $k(x)$ and extend it to the whole cusp pair by reversal. Inconsistent lengths, non-distinct cusp partners, conflicting prescriptions and failed final relations can simply be rejected. This procedure is deterministic given a traversal order. Each added value is necessary in every possible completion of the seed data.

For precision, consider a genuine completion with a triangular face in which the unknown edge occurs once. On either tetrahedral side choose the $a$-orbit dart $y$ at that edge, and put $x=k(y)$. The other two edge occurrences in that orbit are represented by $a^{-1}y=bx$ and $a^{-2}y=bkbx$. Both are known by hypothesis. Thus both intermediate calls for $bkbkb(x)$ are defined and recover $y$. The scan tries every $x$, so it does not require advance knowledge of $y$ or of its partner. If the two other edge occurrences coincide in the quotient, the same known cusp-pair rule supplies both intermediate calls. If instead the as-yet unknown edge occurs twice, the face does not qualify as a propagation step. Induction on any sequence witnessing $s(T)$ recovers $k$ on every dart. Consequently a prescribed link and seed matching encode at most one completion with that generating set. A fixed link and an arbitrary partial matching can have other completions when this closure stops early.

## Counting seed data and links

Let $k_j$ count the cusps of width $j$. When the numbers of seeds of each width are $r_j$, their data have at most
$$
\prod_j {k_j\choose 2r_j}(2r_j-1)!!\,j^{r_j}
$$
possibilities. Each endpoint pair has $j$ reversing offsets. More coarsely, for $i$ seeds one can choose their endpoints in $\binom{2N+2}{2i}$ ways and match them in at most $(2i-1)!!$ ways. For any such matching the product of its width factors is bounded by
$$
\prod_{\text{cusps }c}\sqrt{|c|}
 \ \le\ \left(\frac{12N}{2N+2}\right)^{N+1}
 \ \le\ 6^{N+1}
$$
by the arithmetic-geometric mean inequality. This proves the fixed-link bound. The sum of the endpoint-selection binomial factors is at most $2^{2N+2}$. Thus the possible pairings of *seed* endpoints contribute the only remaining factorial factor in this encoding.

For completeness, oriented planar links themselves have at most exponentially many types. Their embedded dual cubic graphs have $4N$ triangle vertices and $6N$ edges. Choose a spanning tree and a root at a corner. The ordered tree has at most exponentially many possibilities. The cyclic positions of the remaining half-edges on the tree consume only boundedly many choices per vertex of degree at most three. A regular neighborhood of the plane tree is a disk. The other $2N+1$ edges are disjoint arcs in its complementary disk and give a noncrossing matching of $4N+2$ half-edges on its boundary. There are at most $4^{2N+1}$ such matchings. The tree, stub positions and matching determine the embedded graph, including loops and multiple edges. One fixed dart labelling per resulting link type suffices for the upper bound.

## Propagation under a Pachner move

This gives nonempty subfamilies of unbounded size even when the manifold is fixed. Start with any one-vertex triangulation of that manifold with $N\ge2$ tetrahedra. Fix a generating set of $h\ge2$ seeds, allowing all $N+1$ edges as initial seeds if needed. Record one witness triangle for each of the $N+1-h$ added edges. Each witness is used at most once because all its edge occurrences are known after that step.

The connected four-valent dual multigraph has at most $N$ loops, since two loops at one tetrahedron exhaust its degree and isolate it. Among the $2N$ triangular faces at least $h-1$ therefore have two distinct incident tetrahedra and are outside the witness list. Perform a $2$–$3$ move across one such face. All old edges and witness triangles survive. The one new edge belongs to a new triangle whose two remaining sides are old edges. The original seeds generate the enlarged triangulation. This constructs a sequence with the same seed bound in every sufficiently large size, in particular from any one-vertex triangulation of $S^3$ on at least two tetrahedra. More generally, removing a chosen witness triangle in a $2$–$3$ move costs at most one seed: add its former pivot edge as a seed and retain all the other witnesses. The combinatorial hypothesis allowing a $2$–$3$ move is precisely that the face meet two distinct tetrahedra. [Burton–He, *Finding Large Counterexamples by Selectively Exploring the Pachner Graph*, §2](https://doi.org/10.4230/LIPIcs.SoCG.2023.21)

## An obstruction from partial edge identifications

To every *known* cusp pair $e$ assign a variable $z_e\in\mathbb F_2$. At any dart $x$ set $z(x)=z_e$ if its cusp is in this pair, and $z(x)=0$ on all unpaired cusps. For each dart on a known pair impose
$$
                 z(x)+z(b^{-1}x)+z(bkx)=0 .
$$
Every term is computable even if the pairing is partial. To see what the equations test, take any genuine one-vertex completion. The three edge classes in the face occurrence at $x$ are those of $x$, $a x=k b^{-1}x$ and $a^{-1}x=b kx$. Since each completed pair has equal values at its two endpoints, including previously unassigned pairs with value zero, the equation is precisely the mod-two face equation. Every triangle touching a known edge is tested at that occurrence. On every remaining triangle all three coefficients vanish. Edge repetitions contribute with their actual multiplicities.

Thus every vector in this linear nullspace extends by zero to a cellular $1$-cocycle of *each* completion, injectively. A one-vertex triangulation has zero differential from $0$-cochains to $1$-cochains, so these give independent classes in $H^1(M;\mathbb F_2)$. A positive nullity excludes $S^3$ regardless of the future pairings. The injection persists after further cusp matches by setting the new variables to zero. At a complete matching the nullity is exactly the mod-two first Betti number.

There is also a nonabelian test. Fix a finite group $Q$. Assign $h_c\in Q$ to each known cusp, with inverse values on the two cusps belonging to a single known edge, and assign the identity to all unpaired cusps. Regard a dart as directed from its endpoint corner towards the other endpoint of its tetrahedral edge. The three directed edges of its triangular face, in boundary order, are $x$, $a^{-1}x=bkx$, and $ax=kb^{-1}x$. Starting from a directed edge $P\to Q'$ of the tetrahedron, these latter two are $Q'\to R$ and $R\to P$, respectively, for the same third corner $R$. Thus impose
$$
               h(x)\,h(bkx)\,h(b^{-1}x)^{-1}=1
$$
for darts $x$ of the known pairs. A nonidentity solution defines a nontrivial homomorphism from the fundamental group of every completed triangulation into $Q$, by extending all new edge images by the identity. Every face with some nonidentity side has been tested in a cyclic reading of its boundary, and the remaining relators map to the identity automatically. At a complete matching the solutions give exactly the homomorphisms to $Q$ with the sole vertex as base point. The mod-two linear test is the case $Q=C_2$.

## Linear seed requirements in one-vertex triangulations of the sphere

**Proposition.** There are a constant $c>0$ and one-vertex triangulations $T$ of $S^3$ of arbitrarily large size $N$ with $s(T)\ge cN$.

Call a nonempty subset $U$ of edges a stopping set when no face has exactly one side occurrence in $U$. A seed set generating all edges must meet every stopping set. Otherwise there could be no first recovered edge in $U$.

Fix the nontrivial simplicial nucleus $B$ on eleven vertices with 35 tetrahedra described by Durhuus and Pavelka. This is a $3$-ball with all vertices on its boundary and with at most one boundary edge in every interior triangle. Its interior edges form a nonempty stopping set in any ambient gluing that identifies only boundary faces of this ball. Indeed, its boundary triangles use zero such edges, its interior triangles use two or three, and no outside triangle can acquire an interior edge. This remains true if boundary vertices or faces acquire identifications in the ambient triangulation. [Durhuus–Pavelka, Definitions 2–3 and the vertex-minimal nucleus](https://arxiv.org/html/2611.16518v1)

For every tree of eight tetrahedra glued along faces, with all its other faces left free, the resulting stacked ball $P$ has a simplicial boundary sphere on eleven vertices. Each tetrahedron added after the first subdivides one current boundary triangle with a new boundary vertex. Wagner's theorem gives diagonal flips from the boundary of $B$ to a triangulation isomorphic to $\partial P$, up to relabelling. Realize each flip by attaching one new tetrahedron along the two boundary triangles that form its quadrilateral. Its intersection with the existing ball is a disk, the union is again a ball, and all eleven vertices stay on its boundary. The original interior edges are untouched. A new boundary diagonal can have the same two endpoints as an interior edge; it is a different edge occurrence in this generalized triangulation. The new boundary alone remains simplicial at every step. There are finitely many types of $P$, so one constant $J$ bounds the number of tetrahedra needed for a ball $B_P$ obtained in this way for every such $P$. [Wagner's spherical flip theorem, with proof](https://ynu.repo.nii.ac.jp/record/1492/files/KJ00004759821.pdf#page=3)

Take one-vertex triangulations of $S^3$ on arbitrarily many tetrahedra $n$, for instance by the $2$–$3$ construction above. In a rooted spanning tree of the connected dual graph choose a deepest vertex whose subtree has at least eight vertices. Its children each have subtrees of size at most seven, so its subtree has at most $1+4\cdot 7=29$ vertices. Mark a connected eight-vertex subset within that subtree and discard the entire subtree from the packing procedure. Iterate until fewer than eight vertices remain. This supplies $m\ge(n-7)/29$ mutually disjoint groups of eight tetrahedra connected by selected tree edges.

For each group keep only seven face identifications forming a tree on its eight tetrahedra. Before restoring any further face identifications, its abstract model is just a ball $P$ as above. Replace it by $B_P$ using an isomorphism of their boundary triangulations. Restore all other face pairings, including those pairing two free boundary faces from within the same group. The prescribed boundary isomorphism extends to a homeomorphism of balls, so these relative replacements preserve the homeomorphism type after all boundary identifications. They also preserve the vertex set of the quotient: neither the old nor the replacement ball has an interior vertex, and the identical boundary vertex identifications are restored. The result is therefore a one-vertex triangulation of $S^3$.

Each replacement now contains its own stopping set of original nucleus interior edges, disjoint from those in every other replacement. Thus $s(T)\ge m$. The new size is $N\le n+mJ\le 7+(29+J)m$, while $N$ tends to infinity with $m$. This proves the proposition. The argument proves a lower bound on the number of seeds in this particular propagation method. It gives no lower bound on the number of distinct realizations of a prescribed link.

The triangle boundary words also show that the seed edges generate $\pi_1(M)$, because each newly recovered edge is a word in its two predecessors. This gives another lower bound on $s(T)$. The proposition shows concretely why a trivial fundamental group or a unimodular homology presentation does not yield the small seed count required by the elementary encoding. Integer row reduction can combine many face relations, whereas one propagation step uses an actual triangle having exactly one unknown side occurrence. An exponential bound for all one-vertex $S^3$ triangulations needs a different estimate on the remaining realizations or a stronger method of recovering them. Durhuus and Pavelka establish the equivalence between the general exponential-counting question and its one-vertex version. [Durhuus–Pavelka, *Counting Triangulated 3-Spheres, Nuclei, and Polyhedra*](https://arxiv.org/abs/2611.16518)
