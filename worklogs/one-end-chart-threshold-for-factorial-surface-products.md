# A one-end chart threshold for factorial surface products

A factorial collection of marked surface products can give superexponentially many triangulated three-spheres even if each product still has genus close to half the number of permuted sites. The quantity to count is the triangulation type of one boundary. Reflection cancels the relative mapping class.

Let a stock consist of $H$ distinguishable finite-coloured triangulated products of closed connected orientable surfaces with an interval. Allow the genus and the two end charts to vary. Suppose each has at most $m$ tetrahedra, genus at most $h$, and a distinguished first end. Require that the marked product, including whatever data distinguish its input, can be recovered when the product is cut out as a marked subcomplex. Let $K$ be the number of oriented, unlabelled triangulation types of its first end. Then for absolute constants $a,b>0$, depending only on the fixed palette and the meshing conventions,
$$
 \log \lim_{N\to\infty} S_N^{1/N}
 \ \ge\ a\,\frac{\log H-\log K}{m}-b .
$$
The assertion is useful when the right side is large. Here $S_N$ counts unmarked generalized triangulations of the three-sphere up to combinatorial isomorphism. [All-size growth limit](../sphere-growth-alternatives.md)

## Proof by reflecting each chosen product

There is a first-end chart $A$ with at least $H/K$ inputs. For each such product glue a copy to its reflection by the identity on its other end. The resulting block is a product from $A$ to $A$ whose induced identification of its outside levels is the identity up to isotopy. Indeed choose any product parametrization for the chosen piece and use its reflected parametrization on the copy. The two restrictions on the intermediate level cancel. Use one chart identification with $A$ on *both* outside levels of that block.

Take $k$ independent blocks from this fibre and concatenate them. Place the resulting product in a collar of a standard Heegaard surface in a triangulated sphere, with the prescribed triangulated chart at both ends of the collar. Such a sphere exists for this particular $A$ and its finite cost $D_A$ is paid just once. The total tetrahedron count is at most $Ckm+D_A$. Subdividing a fixed number of times to make the distinguished compact surfaces embedded subcomplexes only changes $C$ and $D_A$ by absolute factors. [Heegaard chart realization](../surface-map-heegaard-embedding-cost.md)

Use fixed colours for the two sorts of interfaces, the original data, and the first end of the whole chain. Cutting at the interfaces recovers successive original products. This distinguishes at least $(H/K)^k$ lists. There are at most $\exp(O(N))$ finite decorations of a table of size $N$. Summing over the possible sizes has only a polynomial cost. If the all-size base is finite, taking $k$ to infinity in this inequality proves the claim. The infinite-base case already gives the desired conclusion. The reflection argument also applies when the material marking is disjoint from the end surfaces or when markings on those surfaces are stored on their own side in a collar. [Earlier common-end construction on a particular family](one-sphere-cap-for-independent-reflected-handlebody-archives.md)

## Counting one chart

An oriented closed chart with $q$ edges and genus $i$ admits a description of length
$$
                  \log (4i-1)!!+O(q+1)
$$
in natural logarithmic units, with $(-1)!!=1$. Choose a primal spanning tree and a disjoint dual spanning tree. The $2i$ edges outside both trees, together with the primal tree, form a one-face map. Draw the primal tree as a rooted plane tree. Specify the distribution of the $4i$ remaining ends among its corners and their pairing in contour order. The distribution uses a weak composition of total size $O(q)$, and the pairing has at most $(4i-1)!!$ choices. The complementary disk can be filled by recovering the dual-tree edges as noncrossing chords of its boundary. Choose their endpoint placements and the noncrossing pairing at cost $O(q)$ in the logarithm. Orientations, a root, exceptional one-vertex trees and fixed colours likewise fit this bound. A triangulation is a special case of a map with its facial attachment orders. Summing over $q=O(m)$ and $i\le h$ gives
$$
                   \log K \le 2h\log(2+h)+O(m).
$$
This count uses only the unmarked outside triangulation and any fixed interface roles. Orientation choices cost at most a constant per connected chart. [Tree and cotree encoding](../borromean-braid-page-count.md)

## The margin for the disjoint-torus-pocket family

At odd width $n$, the existing construction gives at least $2(n-1)!/[n(n+1)]$ distinguishable oriented orders in marked products of size $O(n)$ and genus $(n-1)/2$. Write $L_n$ for any logarithmic loss of input orders in a further construction, measured from $n\log n-O(n)$. Suppose that after this further construction the inputs still have marked product representatives of size at most $m_n$ and genus at most $(n-1)/2-t_n$. For $m_n\ge n$ the preceding estimates give
$$
 \log H-\log K\ \ge\ 2t_n\log n-L_n-O(m_n).
$$
Thus $(2t_n\log n-L_n)/m_n\to\infty$ suffices along any subsequence. In particular, at linear total cost and $L_n=O(n)$, removing $t_n\gg n/\log n$ additional handles suffices. Taking $t_n$ of order $n\log^*n/\log n$ would give a lower bound of order $\log^*n$ on the logarithm of the attainable bases. A single additional stage with this estimate suffices. Even an incomplete matching can be used by charging its actual logarithmic ambiguity to $L_n$. [Product, count and original residual genus](a-factorial-matching-in-disjoint-torus-pockets.md)

The original pocket calculation has $t_n=0$. Its residual chart reads the original parameter up to a polynomial number of choices. The geometric target in this criterion is an additional genus drop whose cost and loss satisfy the displayed inequality, while the marked interior survives in a product.
