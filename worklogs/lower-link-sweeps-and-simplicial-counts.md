# Counting simplicial three-manifolds by a vertex sweep

Let $N,V,E$ be the numbers of tetrahedra, vertices, and edges of a finite connected closed simplicial three-manifold. The number of unlabelled triangulations at fixed $N,V$, allowing all manifold types, is at most

```
C^N · floor((N−3V+10)/10)! .
```

This also bounds the simplicial three-spheres. In particular the bound is exponential when $N−3V=O(N/\log(2+N))$. The numerator is the usual $g_2=E−4V+10$. The use of genuine simplicial complexes ensures that different vertices of a vertex link represent different global neighbours. A general face-pairing table can have a single true vertex and many edge loops, so the estimate does not apply to that larger class at the same tetrahedron count.

## Which edges determine the triangulation

Choose any order of the vertices. Let $c_v$ count the components of the subgraph of the link of $v$ induced by its earlier neighbours, giving the empty graph zero components. In each component select one neighbour and keep its edge to $v$. These edges form a spanning graph $Z$. To see connectivity, induct in the chosen order. For any earlier neighbour $y$ of $v$, join the component's selected neighbour $x$ to $y$ along its lower-link graph. Every edge on this path belongs to the earlier primal graph and already has its endpoints connected by previously retained edges. Thus every earlier adjacency of $v$ is realized by paths after the selected edges at $v$ are added. This argument covers local minima and mergers of earlier components. The cycle rank at the end is

```
k = 1−V+Σ_v c_v ≥ 0 .
```

Starting with $Z$, there is a purely triangular recovery. Once $vx$ is present, with $xy$ an edge of the lower-link path at $v$, the actual triangle $vxy$ gives $vy$ from the two known sides. The same vertex-order induction, now with the earlier edges themselves already installed, recovers the entire one-skeleton. The order proves that closure succeeds. No permutation specifying this order is part of the code.

Here are the information costs, using the [native link and triangle-propagation decoder](../collapsible-spine-cylinder-count.md#recording-the-links-and-propagating-true-triangles). Store every spherical vertex link as a planar map with a chosen flag and mark the halfedges of a spanning tree of $Z$, distinguishing parent from child. Order each vertex's children by their canonical port numbers in its vertex link. A rooted plane tree then identifies all the marked tree ports. Write the links in the resulting tree traversal order. Their triangles total $4N$, so the rooted links, sizes, plane tree and marked subsets have at most $C^N$ codes. At each port record an identification of its circular edge link with a standard numbered cycle of the same size. They can be chosen compatibly across all true edges. There are at most $2d$ choices for an edge of valence $d$ at each end and the valences sum to $6N$. These choices still cost $O(N)$ bits. Also mark both ports for each of the other $k$ edges of $Z$. Pairing these $2k$ now identifiable ports costs at most $(2k−1)!!\le 2^k k!$, with one empty pairing for $k=0$.

Across two installed sides of a triangle, the canonical edge-link maps identify both ends of its third side in the two other vertex charts. Install all such implications in any deterministic order. The supplied edge-link coordinates give the full transport across the newly paired edge. A valid input only produces true pairs, hence closure recovers all edges by the preceding induction. Link triangles then identify all tetrahedra on their actual four vertex names. A simplicial complex has at most one simplex on a given vertex set. Thus the total number admitting some sweep with $k\le b$ is at most $C^N b!$. This argument prices the registration of the seed graph, independently of the number of total orders that give it.

## Averaging the number of seeds

For a graph $G$ on $d$ vertices define its separation index by summing $(\#\pi_0(G[A])−1)/\binom{d}{|A|}$ over all vertex subsets $A$, including the empty set with contribution −1. For a uniform random vertex order, the rank of $v$ among itself and its $d_v$ neighbours is uniform. Given that rank, its earlier neighbours form a uniform subset of the corresponding size. Consequently

```
E(c_v−1) = s(lk(v))/(d_v+1) .
```

The separation-index theorem for triangulated two-spheres gives $s(\mathrm{lk}(v))\le(d_v−8)(d_v+1)/20$. No independence between links is needed. [Burton, Datta, Singh and Spreer, Theorem 1.1](https://arxiv.org/pdf/1403.5862#page=2)

Therefore some order has

```
k ≤ E k ≤ 1 + (Σ_v d_v−8V)/20
        = 1 + (2E−8V)/20 = (N−3V+10)/10 .
```

The last equality uses $F=2N$ and Euler characteristic zero. Taking the integer part and applying the preceding decoder proves the bound. The sharper link-dependent value $1+\sum_v s(\mathrm{lk}(v))/(d_v+1)$ can be used directly in place of this face-vector estimate. The estimate still allows linearly many seeds for a sphere with small vertex count relative to its tetrahedron count.

This limitation cannot universally be removed just by choosing a better order or a more flexible initial seed graph on the same triangulation. The [Morse equivalence and knotted-sphere obstruction](triangle-seeds-and-morse-obstruction.md) prove that some linear-size sphere families require a linear seed rank. A universal exponential count through this approach therefore needs a shorter description of large seed registrations or a separately priced geometric replacement.

## Independent reconstruction check

Root's [standalone decoder](verify_lower_link_sweep_decoder.py) assigns local names by rooted planar traversal of each spherical link. It stores only a cyclic offset and direction at each port, registers the marked plane tree and the extra seed pairs, and closes under triangle implications. The decoder receives neither the sweep order nor the original vertex names. Its recovered tetrahedron sets agree exactly with the originals after the tree traversal's vertex naming. The checks include the boundary of a four-simplex, a join of cycles, and a periodic Freudenthal triangulation of the three-torus. Their seed cycle counts were respectively 0, 1, and 10; closure recovered 6, 35, and 375 additional edges. The torus fixture has 384 tetrahedra, so the recovery is not specialized to simply connected inputs. These checks verify the native registration and propagation mechanism, rather than the separation-index theorem or a new asymptotic estimate.
