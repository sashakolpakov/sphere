# One product test at the original index for all vertex counts

Work at $g=N+1$ in the flag mother $\Gamma=A_4*_{C_3}S_3$. Take the [directed coefficients](a-mixed-direction-at-the-original-index.md) $(W,J',a)$ obtained from the four-vertex rotation by $N-1$ triangle expansions and a choice of one $a$ per $J'$ pair with both marks at every triple. No vertex count is prescribed.

Choose any bijection $\pi$ between the $g$ two-$a$ triples and the $g$ one-$a$ triples. This determines $J$ by matching minority to minority and reversing cyclic orders. Put $Q=JJ'$ on the $a$ darts and $c=c(Q)$. As in the [product test](one-product-equation-for-each-paired-triple.md) let
$$
 G=\left\langle s_A\ (A\text{ a }Q\text{-cycle})\ \middle|\
           s_{[i]}s_{[j]}=s_{[kJ]}
             \quad ((i,j,k)\text{ in }a,a,b\text{ order})\right\rangle.
$$

**Theorem.** Exactly the following bijections pass the native normal-generation test.
$$
                         c\ge g,\qquad G\cong F_{c-g}.                  \tag{1}
$$
Equivalently, take the binary exponent matrix of these $g$ rows. Reject if its rank is less than $g$. Choose **any** $g$ independent columns, set every other variable to one, and require that the remaining $g$ words normally generate the free group on those $g$ letters. The result is independent of the chosen minor. On a pass every nonzero maximal integral minor has absolute value one.

Write $B_g$ here for the maximum number of accepted bijections over these coefficients. For the unrestricted unmarked sphere count with exactly $N$ tetrahedra,
$$
          \frac{B_g}{12g\binom{2N}{N-1}}\le S_N\le C^g B_g .           \tag{2}
$$

## The criterion and the minors

Let $H$ be the signed first group on the $g$ paired triples, with one word per alternating circle. Use the [component calculation](surplus-cycles-in-the-paired-triple-test.md) for
$$
               T=JW,\qquad R=W^{-1}J',\qquad
               k=\#\operatorname{Orb}(T,R).
$$
The component graph has these $k$ vertices and one edge per $Q$ cycle, joining the components at $i,iJ'$. It is connected. The free quotient of $G$ on the component differences has rank $k-1$. The permutation Euler inequality gives $k-1\ge c-g$.

If the product matrix has full binary rank, $G$ has binary character dimension $c-g$. Hence $k-1=c-g$ and every component attains Euler equality. The two exponent matrices are transposes with consistent sign choices, so $H$ has no nonzero binary character. Integration now gives
$$
                              G\cong H*F_{k-1}.
$$
In particular if $H=1$, full rank holds and (1) follows. Conversely (1) implies full binary rank and $H$ embeds in a free group. Every nontrivial subgroup of a free group has a nonzero binary character, by taking a non-tree edge in its Schreier graph. Therefore $H=1$.

Over either the rationals or the binary field, under full binary rank the kernel of the product matrix is precisely the space of component differences. These always lie in the kernel, and their dimension is already $c-g$. A set of $g$ columns is independent exactly when the other $k-1$ columns correspond to a spanning tree on the components. Indeed a component difference vanishing on all those edges must vanish everywhere exactly for a connected set. The [pinning formula](surplus-cycles-in-the-paired-triple-test.md#component-potentials) gives the group $H$ after setting precisely those variables to one. On a pass the same argument over the rationals applies to every nonzero maximal minor. Its square presentation has trivial group and hence unimodular exponent matrix.

## Directions and counting

Use the [native word correspondence at arbitrary vertex count](../sphere-surface-map-encoding.md). A marked dual tree gives the rotations $W,J'$ with an order-reversing pairing of triples. The first group $H$ is the native filled stabilizer. Conversely a reversing registration on this rotation recovers the same table with its marked tree. The corner before dart $i$ advances about its old vertex by $R$, and the registration sends it to the corner just after $iJ$, namely $iT$. Thus the $k$ joint orbits count the vertices, and the Euler tests above are the corresponding link tests. The [flag criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset) identifies a trivial filled stabilizer with a sphere.

It remains to justify that the markings cost no lost inputs. Before directing the alternating circuits, choose arbitrary temporary directions. The signed rectangular matrix with rows the $g$ paired triples and columns the $c$ circuits maps $\mathbb Z^c$ onto $\mathbb Z^g$ for a pass, by abelianization of $H$. Each row has three occurrences. Choose a pivot matching saturating the rows, possible by a nonzero maximal minor. Use the [signed directed graph](a-mixed-direction-at-the-original-index.md#a-direction-lemma-for-unimodular-signed-occurrences) of the square proof, now with each unused column an extra terminal vertex. Any sink component disjoint from the terminals has no occurrence in any outside column. Projecting surjectivity onto its rows shows that its own square block is unimodular. So every such sink has a positive directed cycle as before. Choose signs on the terminals arbitrarily. Propagate the signs backwards from these terminals and one positive cycle per remaining sink. This makes every row mixed. The column signs are exactly the reversals of whole circuits. Marking their starts and ends gives the required $a,b$ types.

There are only $C^g$ coefficients up to renaming, by the ordered tree description of the expansions and a bit per edge. For fixed coefficients the marked inverse allows at most $12g$ readings per dual tree. Counting possible spanning trees gives (2).

[Checks on the component trees and all minors of the test inputs](verify_all_vertex_product_minors.py)
