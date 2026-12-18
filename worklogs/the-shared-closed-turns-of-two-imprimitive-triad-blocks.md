# Shared closed turns in two imprimitive triad blocks

In the [two-block involution action](two-block-involutions-already-carry-the-unrestricted-sphere-count.md), allow the moving involution $P$ to match *any* left site to *any* right site. There are $m$ ordered $S_3$ triples on each side. Form the connected cubic bipartite graph $J$ with one vertex per triple and three individually labelled incident halfedges $u,v,w$. Each $P$-transposition is one edge. Use the same three-cycle $C=(u\ w\ v)$ as the vertex rotation on both sides. This oriented rotation map has $2m$ vertices and $3m$ edges. Its face walks are precisely the $C_1 C_0$ first returns, up to starting point. Call its closed rotation surface $V$.

Trace the $u,v$ turns from both sides and keep their closed circuits, forming edge set $A$. If a turn meets a $w$ port it reverses the incoming edge and retraces the path, yielding a freely trivial return. Define $B$ by the closed $u,w$ circuits in the same way. Each family separately consists of disjoint simple graph cycles, allowing a digon. After the local $R,S,P^2$ returns the exact group is $\pi_1(J)$, by contraction of the local three-site paths. The remaining returns give
$$
                \pi_1(V)/\langle\!\langle A\text{ circuits},B\text{ circuits}\rangle\!\rangle .
$$
Thus finite abelianization requires the classes of these circuits to span $H_1(V;\mathbb Q)$.

Let $c$ count the edges belonging to both $A$ and $B$. They must be $u$-$u$ edges. At any vertex on one cycle of each family the $u$ edge is shared, so its other end also belongs to both families. Contract each such shared edge in $A\cup B$. The result has a four-valent crossing there, since the $v,w$ ports alternate under contraction of two equally rotated $u$-ports. The other vertices in the union have degree two.

**Counting theorem.** The number of simultaneous-conjugacy classes of transitive finite-abelianization actions with given $m,c$ is at most $K^m c!$ for an absolute $K$. In particular any stock with $c=O(m/\log m)$ grows at most exponentially. This parameter counts actual common closed turns; an arbitrary $u$-$u$ match need not belong to either closed circuit.

## What the relative cycle space forces

Take a small regular neighbourhood of the turn graph $A\cup B$ in the oriented map. Let $G_i$ be its connected components and $D_j$ the components left after removing their interiors. Join $G_i$ to $D_j$ in an incidence graph, once per common boundary circle. It is connected. Write $f$ for its cycle rank and $g_i,h_j$ for the respective genera. Euler characteristic gives
$$
                     g(V)=\sum_i g_i+\sum_j h_j+f.
$$
The span in $H_1(V;\mathbb Q)$ of the images from the $G_i$ has dimension at most $2\sum_i g_i+f$. To see this, take the $2g_i$ handle classes of each piece together with its boundary classes. Orient each common boundary as seen from its $G$ side. Their sums with incidence signs vanish at each $G$-vertex and each $D$-vertex. The incidence relations have rank one less than the vertex count, leaving at most $f$ boundary classes. The required spanning by $A,B$ therefore implies $2\sum_j h_j+f=0$. All complementary portions are planar, and their incidence graph with the turn components is a tree. If the turn graph is empty this argument reduces to $g(V)=0$ directly.

## Encoding the two rotations

Suppress the degree-two positions on the turn graph, retaining an isolated circle for any component without crossings. For a connected component with $n>0$ crossings, orient both families of circuits. Their successor maps on those crossings are two permutations generating a transitive action. At each crossing record the sign of their cyclic order. Simultaneous conjugacy on named sites has free rooted action, so the number of ordered permutation pairs up to relabelling on such a component is at most $n\cdot n!$. This follows from at most $(n!)^2$ named pairs and a centralizer of order at most $n$. The signs and root cost at most an exponential. For all components combined, even ordering the component sizes in a list costs at most $2^{O(m)}$, and the product of their factorials is bounded by $c!$.

Expand each crossing to its $u$-$u$ edge, recording the local roles on its two sides in bounded space. Restore the degree-two positions by listing the subdivision counts on the oriented arcs, the cyclic port labels at restored vertices, and the left or right grade. The sizes and role sequences of isolated circles also have a linear-bit record. This reconstructs every $G_i$ as a rotation map, hence its ordered boundary slots, in $O(m)$ extra bits.

In each planar complementary portion collapse each boundary circle to a marked vertex, retaining the cyclic slots there. The remaining vertices, edges and marked vertices form a plane map: inserting the boundary circles back gives the restriction of the original cellular cubic map, with the old disk faces truncated along boundary sectors. A disk portion with empty edge set is recorded by one marked vertex. These plane maps and their port roles have $O(m)$ total size and exponential inventory. Indeed a rooted plane map can be encoded by a plane spanning tree and the noncrossing pairing of the remaining ends in its contour. The total number of boundary circles, counting empty-slot ones, is also $O(m)$ by the size of the turn graph.

Root the incidence tree. At each reached piece use its rooted rotation data to list its attachment boundaries or marked vertices in a deterministic order. Store the child pieces in that order. Each attachment needs only a choice of cyclic offset in its boundary slots and at most an orientation bit. The product of the offset counts is at most exponential in the total boundary length, and the ordered tree itself has exponentially many shapes. Roots or first slots on pieces cost an exponential in total size. If a boundary has no slots, its offset has no effect. This record reconstructs the cubic role-labelled graph, hence $P$ up to simultaneous conjugacy. Combining the costs proves the theorem.
