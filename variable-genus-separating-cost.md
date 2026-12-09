# A superlinear cost for separating native sphere diagrams

Consider a complete genus-$g$ Heegaard diagram with $I$ raw crossings, and put $p=g+I$. Let $K$ be its embedded intersection graph, retaining one vertex on any isolated curve. For a system of disjoint, nonparallel, essential separating curves transverse to the diagram, let $W$ be their total number of crossings. If the cut pieces have genera $h_i$, put $P=\sum_i h_i\log(h_i+1)$.

**Theorem.** For fixed $c>0$, if $\operatorname{tw}(K)+1\ge cp$, every such system satisfies
$$ W+P\ \ge\ c' p\log^*p $$
for all sufficiently large $p$, where $c'>0$ depends only on $c$. Here $\log^*$ counts iterations of the natural logarithm to reach a value at most one. The result applies to every native diagram in the recoverable linear-treewidth family of one-vertex sphere triangulations, for every choice of the dual spanning tree. The full sphere counting problem persists among inputs for which a linear combined budget of separating-curve crossings and piece genera is impossible. The statement concerns the [specific map count with cost $O(p+W)+2P$](separating-curves-in-sphere-diagrams.md#allowing-some-pieces-of-large-genus); it supplies no superexponential lower bound for sphere triangulations.

There is a sharper tradeoff at linear crossing cost. For any fixed $C_0$, if $W\le C_0p$ then $P\ge c_1p\log^{(s)}p$ for large $p$, with $c_1>0$ and a finite number of logarithms $s$ depending only on $c,C_0$.

## Cutting at two port thresholds

The adjacency graph of the cut components is a tree, and the number of cutting circles is $O(g)$. For integers $1\le d<D$ let $w(d,D)$ be the sum of port counts on circles with more than $d$ and at most $D$ ports. For any real $H\ge1$,
$$
 \operatorname{tw}(K)+1\le w(d,D)+
 C\sqrt{\left(1+P/\log(H+1)+H(1+W/D)\right)
                \left(p+(1+d)W\right)}. \tag{1}
$$
All constants in this estimate are absolute.

Subdivide $K$ at the ports of circles having at most $D$ ports. Delete the subdivision vertices on the circles in $(d,D]$, at cost exactly $w(d,D)$ vertices. Cut the surface along these circles and those with at most $d$ ports, leaving intact the gluings across circles with more than $D$ ports. Each resulting cluster of original pieces comes from a subtree with at most $W/D$ connecting edges. Its genus is the sum of its constituent genera, since every gluing is separating. Its pieces of genus at most $H$ contribute at most $H(1+W/D)$. The total genus contributed by all pieces of genus exceeding $H$ is at most $P/\log(H+1)$. This bounds every cluster genus even when most of that genus lies in a single cluster.

Cap the cluster boundaries. The circles whose port vertices were deleted need no graph connectors. On a circle with $t\le d$ surviving ports use the [crossing-chord construction](separating-curves-in-sphere-diagrams.md#a-crossing-lower-bound-from-treewidth): inside its cap, draw a chord from each port to a new point in one empty boundary interval, in an order making all pairs of chords cross. Planarizing uses $O(1+t+t^2)$ vertices on each boundary, so the combined cluster graphs use $O(p+W+dW)$ vertices, including empty boundaries. The genus separator bound gives tree decompositions of maximum bag size $O(\sqrt{(\text{genus}+1)(\text{vertex count})})$ for each capped graph. Replacing chord vertices in bags by their ports (both at a crossing) increases bag size by at most a constant factor. The connected subtrees for the ports on any one circle intersect pairwise, so some bag contains all of them. Glue decompositions across these bags in the cut tree; boundaries with no surviving ports require only an arbitrary tree connection. This constructs a decomposition after the intermediate deletions. Add the deleted subdivision vertices to every bag, then use that $K$ is a minor of its subdivision. This proves (1). [Gilbert–Hutchinson–Tarjan](https://doi.org/10.1016/0196-6774(84)90019-1)

## A gap in the distribution of port counts

Write $w=W/p$, $s_0=P/p$. Choose an integer $A\ge16$ of size $O_c((1+w)(1+w+s_0))$, sufficiently large that
$$ C\sqrt{(1+w)(1+w+s_0)/A}<c/2 $$
with the constant from (1). Set $k=\lceil4w/c\rceil+1$ and $d_0=A$. For $j=0,\ldots,k-1$ set
$$ H_j=\left\lceil\exp(A(d_j+1))\right\rceil,\qquad
   d_{j+1}=\left\lceil A(d_j+1)(H_j+1)\right\rceil. $$
The $k$ intervals $(d_j,d_{j+1}]$ are disjoint. At least one therefore has $w(d_j,d_{j+1})\le W/k\le cp/4$. Suppose $p\ge d_k$ and use this interval in (1) with $H=H_j$, $d=d_j$ and $D=d_{j+1}$. Then
$$
  1+H\le\frac p{A(d+1)},\qquad
  \frac{HW}{D}\le\frac {wp}{A(d+1)},\qquad
  \frac{P}{\log(H+1)}\le\frac {s_0p}{A(d+1)} .
$$
The second factor under the square root in (1) is at most $p(d+1)(1+w)$. The square-root term is therefore less than $cp/2$, contradicting $\operatorname{tw}(K)+1\ge cp$. It follows that $p<d_k$.

For $d_j\ge A\ge16$, rounding gives $d_{j+1}\le\exp(3A(d_j+1))\le\exp(\exp d_j)$. Consequently
$$ p<\exp^{(2k)}(A),\qquad
 \log^*p\le 2k+\log^*A. $$
Here $k=O_c(1+w)$ and $\log^*A=O_c(1+w+s_0)$. Thus $1+(W+P)/p\ge c'\log^*p$, which proves the theorem at large $p$. If $w\le C_0$, take $k_0=\lceil4C_0/c\rceil+1$. Then $\log^{(2k_0)}p<A\le C_{c,C_0}(1+P/p)$ at sufficiently large $p$. This proves the second assertion with $s=2k_0$.

## Scope on actual sphere triangulations

The [native treewidth transfer](separating-curves-in-sphere-diagrams.md#actual-native-three-sphere-diagrams-with-this-width) attaches an expanding sphere seed of comparable size to an arbitrary sphere triangulation, then produces a one-vertex sphere at linear size with an exponential marked inverse. In every native diagram of the resulting table, $g=N+1$, $I=3g$, and $\operatorname{tw}(K)\ge c(g+I)$ uniformly in the dual spanning tree. Applying the theorem gives $W+P=\Omega(g\log^*g)$ for every separating system of every such diagram, with no bound on individual complementary genera. This includes the empty cut system and separating circles bounding disks on both handlebody sides. Changing the raw diagram or encoding the pieces more economically would require a separate analysis.

## Consequence for treewidth and limit of an expansion argument

For any family admitting systems with $W+P=O(p)$ one has $\operatorname{tw}(K)=o(p)$ as $p\longrightarrow\infty$. Otherwise a subsequence would have $\operatorname{tw}(K)+1\ge cp$ for some fixed $c>0$, contradicting the theorem. This conclusion uses the total genus budget without a bound on any individual genus.

For general bounded-degree graphs embedded in surfaces, even uniform expansion does not force $W+P=\Omega(p\log p)$. Here use $p=|V|+|E|+\text{genus}$. Choose fixed-degree regular spectral expanders $Q_k,F_s$ on $k,s$ vertices, with $s\asymp\log k$ and $k$ tending to infinity. Such graphs exist for every sufficiently large admissible order. The Cartesian product $Q_k\square F_s$ has bounded degree, $n=ks$ vertices and uniform expansion: its Laplacian is the sum of the two factor Laplacians acting on the two coordinates, so its nonzero spectral gap is the smaller of the factor gaps. [Friedman, random regular graph theorem](https://arxiv.org/abs/cs/0405020)

Give $Q_k$ an oriented ribbon neighbourhood, cap its complementary face boundaries, and remove a small disk about each of its $k$ vertices. The resulting central surface has genus $O(k)$. In each old edge ribbon put $s$ disjoint parallel strands carrying the labels of $V(F_s)$. They end in two ordered blocks on the corresponding holes. At the hole for a vertex $u$ we need to attach one copy of $F_s$, with one port for every pair consisting of an incident edge of $Q_k$ and a vertex of $F_s$. Take $F_s$ together with a new vertex $z$ joined to each of its vertices by $\deg_{Q_k}(u)$ edges. At $z$ give these labelled ends the rotation prescribed by the hole, choosing the orientation for gluing. Any rotations at the other vertices extend it to an orientable ribbon map. Capping its faces and deleting a small disk at $z$ gives the required genus-$O(s)$ one-boundary piece, with every prescribed port in place. Gluing the pieces traces exactly the Cartesian product. An extra unused handle on each piece, if needed, ensures all the separating seams are essential and pairwise nonparallel.

The total genus is $O(n)$, so $p=\Theta(n)$. The $k$ seams have $W=2s|E(Q_k)|=O(n)$ crossings and
$$ P=O(k\log(k+1)+ks\log(s+1))=O(n\log\log n). $$
This construction concerns embedded expander graphs. A stronger lower bound for native sphere diagrams can still use their additional Heegaard structure.
