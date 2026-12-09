# Unique common-tree charts have an original-size exponential count

Let a contracted orientable four-colour manifold graph have $N$ native tetrahedra. Assume all 01 returns have two or four flags. No restriction is imposed on the 23 returns. If the [native pair of plane graphs](native-homology-as-a-signed-common-tree-count.md) has a common spanning tree with acyclic [tree-path dependencies](common-tree-polynomial-factors-over-dependency-blocks.md), the native face table admits a 2-LC construction. Consequently there are only $\exp(O(N))$ such unlabelled coloured inputs. The cost uses the native chart and does not involve the total expanded length of the fundamental tree paths.

## Removing bridges in the two fixed graphs

On black dart names set $g_0=1$, $g_1=\tau$, $g_2=\sigma$, $g_3=\gamma$. Here $\tau$ is an involution, possibly with fixed darts. Let $E$ be its transpositions. On the same edge set $E$, let $A$ join the $\sigma$-orbits of $x,y$ and $B$ join the $\gamma$-orbits of $x,y$ at each transposition $(x\,y)$. Fixed darts add no edges. Both graphs are connected by the 012 and 013 residue conditions. They are planar, with rotations $\sigma,\gamma$ and reversal $\tau$. Fixed darts may be regarded as spikes and discarded. A single isolated vertex is allowed.

$A$ is the native fan graph, and $B$ the planar dual of the native path graph. At a transposition the fan consists of the one edge; the path edge in the 013 sphere crosses the complementary $\gamma$-orbit edge. A fixed dart has no fan/path edge. Thus $T$ spans $A$ and $E\setminus T$ spans $B$, each as a tree. The two graph ranks sum to $|E|$, with rank equal to vertices minus components.

Read the acyclic dependencies in topological order. In the current plane minors a ready $T$ variable has empty path in $A^*$, so its edge is a bridge of $A$. A ready complementary variable similarly gives a bridge of $B$. In its own tree graph the minor operation is contraction of the bridge; in the other graph it is deletion. On the remaining edge set, contracting and deleting a bridge give identical sets of cycles: contraction joins its two former sides at just one vertex. Thus in this same order **literal deletion** always removes a bridge of at least one of the two fixed graphs, including when the graphs become disconnected.

Each deletion drops their sum of ranks by at least one. The sum starts at $|E|$ and ends at zero in exactly $|E|$ steps, so each drop is one. In the other graph the endpoints are already connected by the surviving edges after deletion, allowing a loop as a length-zero path.

## Finding the shared vertex in the native cone

Cone the 023 residue sphere with a new colour-1 vertex. Its boundary triangles correspond to the native flags. Only the colour-1 pairs remain to be glued. The boundary colour-3 vertices of the black and white triangles named $x$ both equal the $\sigma$-orbit of $x$. Their colour-2 vertices both equal the $\gamma$-orbit of $x$. These assertions use the true colour-0 matching and the boundary 02 and 03 cycles.

Each fixed dart of $\tau$ pairs two triangles already sharing their colour-0 edge. Perform all these pairs first. A transposition $(x\,y)$ pairs black $x$ with white $y$ and black $y$ with white $x$. After any set of completed transpositions, the identifications of original colour-3 vertices are the components of the subgraph of $A$ on these completed edges, and similarly for colour 2 and $B$. Both gluings identify exactly the displayed two names in each colour.

Perform the transpositions in the reverse of the bridge deletion order. The endpoints in one graph are already connected by earlier transpositions. Hence black $x$ and white $y$ already share an actual vertex of colour 2 or 3 which the face map fixes. The second pair shares that vertex also. These are genuine 2-LC gluings in dimension three.

The cone itself can be built from a tetrahedron tree. Assemble cone tetrahedra along the edges of a dual spanning tree of the connected base sphere. This identifies all copies of the apex. Each remaining side-face gluing fixes the common apex. The whole construction therefore starts from a tree on the original $N$ tetrahedra. All partial colour-preserving gluings keep simplex closures embedded, because vertices of a simplex have distinct colours, distinct subfaces have different colour supports, and a same-colour automorphism of a face fixes it pointwise.

Our [vertex-link seam code](vertex-link-seam-code-for-handlebody-completions.md) counts vertex-sharing manifold completions of each fixed tetrahedron tree exponentially; the initial trees and finite colour marks also have exponential count. It therefore gives $\exp(O(N))$ native face tables directly. This uses no certificate that names edges of the common tree or gives the bridge order for free: the native construction proves membership in the counted class. The [rank-flag lift](barycentric-lift-of-vertex-sharing-face-gluings.md) additionally gives an honest barycentric subdivision on $24N$ tetrahedra with an exponential finite-palette inverse. The conclusion is consistent with [Benedetti and Pavelka, *2-LC triangulated manifolds are exponentially many*](https://arxiv.org/abs/2106.12136), but no imported counting theorem is now needed for this sector.

## Acyclicity is the unique common-tree condition

If the dependency digraph is acyclic, the [weighted common-tree determinant](common-tree-polynomial-factors-over-dependency-blocks.md) factors into singleton pivots and has just one monomial. Conversely, a shortest directed dependency cycle alternates tree and complementary edges. It has no directed chord, since any extra dependency between its vertices not along the cycle makes a shorter directed cycle. In each of the two fundamental-path matrices, the submatrix on the two sets of cycle edges is therefore a signed permutation matrix. Replacing the cycle's tree edges by its complementary edges gives a tree in the first graph; the opposite exchange gives a tree in the other. This follows by the unit fundamental-path minor test for tree basis exchange, or by expanding the candidate incidence minor in tree coordinates. The resulting common spanning tree differs from the original one. Thus uniqueness is equivalent to acyclicity, independently of which common basis was chosen.

This proves an exponential upper bound for this sector. Native spheres with several common trees, including the verified twenty-tetrahedron example with cancellation, are outside this argument.

## Transfer to arbitrary original 01 polygons

The same exponential upper bound holds for all original contracted charts admitting *some* choice of first corners in the [general fan/path construction](native-homology-as-a-signed-common-tree-count.md) with a unique common spanning tree. The following occurrence-level normalization preserves both abstract graphs and their common edge registrations.

Write the native alternating circle at one polygon as

~~~
b0 −1− h1 −0− b1 −1− h2 −0− b2 ... −1− h0 −0− b0 ,
~~~

where $b_i$ and $h_i$ are the black and white flags named by the $i$th dart of the original $\tau$ cycle. At length greater than four, cut the two edges just outside the triple $b_0,h_1,b_1$. Insert a black flag $b$ and a white flag $h$ joined in both colours 2 and 3. Reconnect colour 0 by $b_0h$ and $b h_0$, and colour 1 by $b_1h$ and $b h_2$. This is the reverse proper 23 two-dipole that splits the 01 return.

The new four-flag polygon has black flags $b_0,b_1$. Its single fan edge joins the old 02 rows $v_0,v_1$ and its single path edge joins the old 13 rows $w_0,w_1$. The new black flag $b$ in the remaining polygon belongs to $v_0$, as seen along $b_0$--0--$h$--2--$b$. It belongs to $w_1$ along $b_1$--1--$h$--3--$b$. All old mixed row and column labels remain on their original flags: the only altered 02 or 13 crossing is replaced by this short detour on the same true circle. Starting the next split at $b$ therefore produces edges $(v_0,v_2)$ and $(w_1,w_2)$. Inductively the successive squares produce exactly the old fan edges $(v_0,v_i)$ and path edges $(w_{i-1},w_i)$ for all $i=1,\ldots,l-1$. At the last square no further insertion is needed. A two-flag polygon contributes no edge in either chart.

Apply these splits to every long 01 polygon, using its chosen first corner. The new square/digon chart has exactly the same two abstract graphs and common edge names. Uniqueness of the common spanning tree needs only these two graphic matroids. By the preceding result the new chart is 2-LC. The [two-dipole marked inverse](bounded-row-crystallization-normalization.md) recovers the original native graph using two added flags per split, at most double the original size, with $\exp(O(N))$ mark choices. A favourable corner choice need not be named separately to count original inputs. Thus all original charts admitting the stated condition have number $\exp(O(N))$ without any length bound on their original 01 or 23 cycles.

## Independent checks

Root checked that replacing a ready bridge contraction by literal deletion preserves the remaining cycle matroid, that the rank-sum argument gives exactly one shore merger per pair, and that the other shore is the actual common boundary vertex needed for the two triangle gluings. Root also verified the shortest directed-cycle exchange and the fan-preserving row identities at each inserted dipole. The upper agent independently reviewed root's rank-flag lift: each old tetrahedron cluster first joins along its own flag tree, a flag over each old tree gluing connects clusters, and thereafter a shared tetrahedron or facet barycentre suffices for every postponed pair. For any later original vertex-sharing gluing, use an incident flag triangle at that vertex first, then the newly unified face barycentre for the rest. The native colour marks recover the old regular cell table from its honest barycentric subdivision at exponential cost.
