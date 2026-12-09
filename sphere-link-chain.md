# Exponentially many one-vertex 3-spheres with one oriented modular link

For every $k\ge2$ there is an explicit oriented planar link $L_k$ and a family of one-vertex triangulations of $S^3$ with $4k$ tetrahedra realizing that link. Its isomorphism classes correspond exactly to binary words modulo cyclic rotation, even after forgetting orientation. Thus the number of realizations of $L_k$ is at least
\[
              \frac{1}{k}\sum_{j=0}^{k-1}2^{\gcd(k,j)}\ \ge\ \frac{2^k}{k}.
\]

In fact the maximum sphere fibre has lower exponential rate at least $2^{1/4}$ per tetrahedron over all sizes, by the bounded modifications below. For an explicit $L_k$, take the all-zero chain below and form its full oriented link. A general exponential upper bound remains open.

## Two marked balls

For the unpadded links \(L_k\), the [cusp classification](sphere-chain-rigidity.md) shows that these binary chains are all realizations of the link.

The blocks $B_0,B_1$ each have four positively oriented tetrahedra, numbered 0 through 3. They arise by opening one face of the two spheres with signatures `eLAkbcbdddecic` and `eLAkbcbdddecmc` from the [four-tetrahedron sphere census](sphere-fibres.md). Each row below gives a source tetrahedron, a source face named by its opposite corner, a target tetrahedron, and the images of all four source corners. For instance $0,1,2,0132$ glues face 1 of tetrahedron 0 to face 1 of tetrahedron 2.

| Row | $B_0$ | $B_1$ |
|---|---|---|
| 1 | 0,0,1,0132 | 0,0,1,0132 |
| 2 | 0,1,2,0132 | 0,1,2,0132 |
| 3 | 0,2,2,0321 | 0,2,1,0321 |
| 4 | 0,3,1,0213 | 0,3,2,0213 |
| 5 | 1,1,1,0213 | 1,1,1,0321 |
| 6 | 2,0,3,0132 | 2,0,3,0132 |
| 7 | 3,1,3,0321 | 3,1,3,0213 |

Each block has two exposed **face occurrences**. Call the one on tetrahedron 2 the source and the one on tetrahedron 3 the target. Their common reference coordinates have source corners $(0,1,2)$ and target corners $(0,1,3)$. The maps from the reference tetrahedron chart to the actual chart of a block are
\[
 S_0=D_0=0123,\qquad S_1=0312,\qquad D_1=0231.
\]
Both blocks are 3-balls with exactly three vertices, all on the boundary. In the two face coordinates the complete boundary identifications are as follows. An edge triple lists the three directed edges between positions $(0,1),(0,2),(1,2)$ of the corresponding corner triple. A repeated signed label means the occurrences are identified with the indicated directions.

| Face occurrence | Global corner labels | Global directed edge labels |
|---|---|---|
| Source | $(0,1,1)$ | $(+1,+1,+2)$ |
| Target | $(2,1,1)$ | $(+3,+3,+2)$ |

These incidence tables specify the same parameterized boundary sphere for both balls. There is exactly one combinatorial isomorphism between the two open triangulations and its local tetrahedral permutations have negative sign. Thus their oriented triangulations are distinguishable even after the boundary markings are forgotten. The claims about the two finite blocks can be verified directly from the face tables. The supplied verifier uses Regina's exact ball recognition and enumerates the isomorphisms. [Finite certificate verifier](sphere_link_chain.py) · [Regina recognition algorithms](https://regina-normal.github.io/docs/tri-analysis.html)

## Sphere topology and vertex count

For a word $w=(w_0,\ldots,w_{k-1})$ take the corresponding disjoint balls. Glue the source occurrence of block $i$ to the target occurrence of block $i+1$ by the raw affine face map $D_{w_{i+1}}pS_{w_i}^{-1}$, where the fixed reference permutation is $p=1302$. Taking indices cyclically closes the chain.

The two exposed triangles of a block have folded sides. To justify this particular gluing, the finite verifier builds the four chains of length two with their end faces left open. Each is a 3-ball with two boundary triangles. In the *exposed* source and target charts each has exactly the marked boundary identifications in the table, including all directed edge signs. For example the all-zero open double has signature `iHLMLPibdcdfhghmmogttvv`. Each length-two ball is therefore homeomorphic to the reference ball by a PL homeomorphism inducing the identity on the parameterized boundary triangles. Indeed, the marked affine maps on boundary faces descend to a boundary sphere homeomorphism, which extends over a ball.

Inductively, suppose an open chain is a ball with this parameterized boundary. Replace it by the reference ball using the boundary-prescribed homeomorphism. Taking the quotient that attaches the next block by the raw face map commutes with that homeomorphism, since both maps agree at every point of the parameterizing triangle, including its folded sides. The resulting space, with its two new exposed charts, is therefore homeomorphic to one of the verified marked open doubles. This proves the claim for all open lengths. Closing an open chain by $p$ is likewise homeomorphic to closing $B_0$ by $p$, which yields the verified sphere `eLAkbcbdddecic`.

For the combinatorial vertex count, write $s_i,m_i,d_i$ for the source pole, shared equator vertex and target pole of block $i$. The identification of consecutive boundary faces merges $s_i,m_i,m_{i+1},d_{i+1}$ to one vertex. Thus the open chain has three vertices, consisting of the common merged class and the two free poles. The final face identification unites all three. Neither the boundary-homeomorphism argument nor this corner count treats the affine identification of boundary triangle occurrences as an embedding of a closed triangle.

## Equality of the entire oriented links

A dart is $(j,v,f)$, where $j$ is a tetrahedron, $v$ a corner and $f\ne v$ the opposite face number specifying a side of the corner triangle. Number darts in lexicographic order from 0. The two singly closed blocks have an isomorphism of their oriented link rotation and side-pairing permutations. Numbering the two blocks in the marked charts above, it sends $0$ to $2$. It carries the three source darts $(26,29,32)$ to $(25,35,28)$ and the three target darts $(37,40,47)$ to $(38,44,41)$. On each boundary triangle these are exactly the maps induced by its chart $S_1$ or $D_1$. The [verifier](sphere_link_chain.py) gives all 48 images and checks both permutations and each marked dart.

Opening a block deletes the three side pairings across its closing face and leaves all triangle rotations intact. In a cyclic word each of the deleted source darts is instead paired to the corresponding target dart in the following block using the same reference map $p$. Taking the indicated link isomorphism on every block of type one and the identity on every block of type zero, in the direction from the all-zero word to the given word, respects both the unchanged pairs and these new pairs. Consequently every word of length $k$ has the same full oriented modular link.

## Counting different triangulations

The face tables also determine the dual multigraph. In block $i$ the vertices $0_i,1_i$ are joined by two edges, as are $0_i,2_i$. There is one loop each at $1_i$ and $3_i$. The remaining internal edge joins $2_i$ to $3_i$, and the dual edges corresponding to face pairings between blocks join $2_i$ to $3_{i+1}$. For $k\ge2$, delete loops and collapse parallel edges to single edges. The resulting graph has a unique cycle of length $2k$ alternating $2$ and $3$ vertices. The $2$ vertices are distinguished on this cycle by the pendant paths $2_i,0_i,1_i$.

The cycle attachment and its pendant path identify the three-tetrahedron core $\{2_i,0_i,1_i\}$ of every block. Cut the two cycle face pairings at $2_i$. A finite check distinguishes their roles. For each ordered pair of the two core types, there is precisely one combinatorial isomorphism. Its sign is positive for equal types and negative for unequal types. In all four cases face 0 of tetrahedron 2 maps to face 0 of tetrahedron 2. By row 6 this is precisely the face toward $3_i$. Thus an arbitrary isomorphism identifies which adjacent $3$ vertex completes each block and preserves the cyclic order of blocks. An orientation-preserving isomorphism preserves each bit. Every cyclic shift gives an isomorphism by construction.

An orientation-reversing isomorphism would exchange the two types throughout. In the common coordinates, the unique reversing isomorphism between the open balls induces $s=(1\;2)$ on the source chart and $t=(1\;3)$ on the target. These maps also follow from the negative sign and the requirement to preserve the unique pole corner 0 on each boundary face. Compatibility with the boundary face pairing would require $tp=ps$ on the source triangle. At 0 the two sides have values 3 and 1 respectively. Hence no orientation-reversing isomorphism exists between any two members, including a member and itself. The exact number within the family is the binary necklace count, since rotation by $j$ fixes precisely $2^{\gcd(k,j)}$ bit words.

## Recognizing a chain link

For input given by the two permutations of an oriented link, membership in the family of links \(L_k\) can be checked in linear time. Use its size to determine \(k\) and choose any dart on a cusp of width \(7k\). The reference link has two such cusps, each with seven dart types per block. Translation by one block is an automorphism, so any isomorphism can be adjusted to map the chosen input dart to a dart of one of these 14 types in the reference block. Test those 14 rooted isomorphisms by simultaneously traversing the two permutation tables. Each comparison takes linear time. The same procedure returns an isomorphism when one exists.

## All sufficiently large sizes

Write $N=4k+r$ with $0\le r\le3$ and $k\ge\max(2,r)$. Use words whose first $r$ blocks all have type zero. There are at least $2^{k-r}/k$ isomorphism classes among these words. In each fixed block make a $2$–$3$ move on face 0 of tetrahedron 0, which meets tetrahedron 1. Before restoring any secondary face identifications, the supporting pair is the standard two-tetrahedron bipyramid. Its three-tetrahedron replacement has the identical marked boundary. A homeomorphism relative to this boundary descends after all external identifications, even the other face gluing between these same two tetrahedra. The moves have distinct tetrahedral supports, preserve the global vertices and add exactly $r$ tetrahedra in total.

All original link isomorphisms from the all-zero word act as the identity in each fixed block. In particular they agree on each corner, side and attaching germ of the modified local triangulations. Replacing these link patches in every word by the same patches from the bipyramid move gives an isomorphism of the new full oriented links. A resulting explicit link is obtained by padding the all-zero word in this way. Recovering a source requires choosing at most $r$ inverse $3$–$2$ edges in order. Each choice determines the inverse move up to isomorphism, and there are at most $6N$ edge occurrences at each stage. Thus, for the maximum oriented sphere fibre $M_N$,
\[
             M_N\ge \frac{2^{k-r}}{k(6N)^r},
             \qquad \liminf_{N\to\infty} M_N^{1/N}\ge 2^{1/4}.
\]

The verifier checks all finite facts used by the proof. Additionally, all words through length six have been compared directly. For lengths 1 through 6, the numbers of orientation-forgotten sphere triangulations in this construction are $2,3,4,6,8,14$, with one oriented modular link at each length. With the Regina Python package installed, run the following in this directory.

```sh
python3 -B sphere_link_chain.py --check-words 6
```
