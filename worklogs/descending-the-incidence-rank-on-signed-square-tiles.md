# A second incidence rank for signed square tiles

In the [order-four mother](the-binary-incidence-rank-of-the-four-square-returns.md), a square factorization can replace a large binary rank by a small one. The factorization below keeps two arbitrary permutations $P,Q$ acting transitively together on $m$ names and a sign $\epsilon_i$ on each name. Put
$$
 K_{DC}=|D\cap C|\pmod2,\qquad k=\operatorname{rank}_2 K
$$
for $P$-cycles $D$ and $Q$-cycles $C$. There are at most $C_0^m(2k)!$ simultaneously unlabelled binary-passing tile inputs at rank $k$. This remains exponential when one permutation is a full cycle. If both are full and $m$ is odd, the original rank on the $4m$ square sites is $m-1$. In that case the full normal-generation test is exactly
$$
                  f=m,\qquad \Big|\sum_i\epsilon_i\Big|=1,                \tag{1}
$$
where $f$ is the explicit cycle count below.

## The two generators and all their words

Tile $i$ has sites $(i,x,y)$ for $x,y=0,1$, one for each choice of left corner $L_x$ and right corner $R_y$. The sites have signs $\epsilon_i(-1)^{x+y}$. Identify the corner $L_1$ at $i$ with $L_0$ at $Qi$, and $R_1$ at $i$ with $R_0$ at $Pi$. The four sites at each resulting left contact form an $A$ cycle: from each negative site go to the positive site at the same corner, then to the negative site at the other corner. At right contacts use a $B$ cycle with the signs reversed. Even for a fixed point of $P$ or $Q$ its two corner roles are distinct. The resulting pair is transitive since $P,Q$ connect the tiles.

On the four contacts in a tile number $L_0,R_0,L_1,R_1$ by $0,1,2,3$. The edge involution $\alpha$ of a graph on the $m$ tiles joins opposite types of identified corners; thus, for example, $(i,3)$ goes to $(Pi,1)$. Set $\rho(i,j)=(i,j-\epsilon_i\bmod4)$ and $f=c(\rho\alpha)$. This graph has $2m$ edges, one directed edge of each of the two permutation colours out of each tile.

The $AB$ returns starting at positive sites lie inside the tiles, one square word per tile. Starting at negative sites they cross a right contact, then a left contact. After crossing a right contact their site has sign $+$, and after crossing a left contact sign $-$. The sign formula gives the next corner $j-\epsilon_i$ in either case. Consequently there are $f$ further returns, one for each face of the displayed rotation, read every two contacts. For $AB^{-1}$ the positive starts cross a right contact and stay at a left corner. At a fixed left corner the two incident sites use opposite right corners. Thus they trace the directed $P$ rails in both directions. Negative starts likewise give the $Q$ rails in both directions. In particular
$$
                  c(AB)=m+f,\qquad c(AB^{-1})=2c(P)+2c(Q).             \tag{2}
$$

These are also the literal group relators after a change of graph generators. In the bipartite incidence graph of the $A,B$ cycles, split each contact into its two corners joined by one new edge, attaching each original site edge to its own corner. Contraction of those disjoint new edges recovers the old graph group and all based returns. Before contracting, the $m$ internal square walks use disjoint sets of four corners and four edges. Filling each one equates the two paths around its square with the same endpoints, so the entire square can instead be contracted to one vertex. The new contact edges give exactly the graph on the tiles. By the two preceding tracing rules its relators are now the $\rho\alpha$ face walks and all $P$- and $Q$-cycle words. This identification uses free changes of graph basis and the square relators, and works in the nonabelian stabilizer.

## Two ranks on different registers

With the coordinates of left and right contacts set to those of their type-zero corners, the original binary incidence matrix factors as
$$
                         M=(I-Q)(I-P)^t
$$
using permutation matrices acting on column basis vectors. Each tile contributes the rectangle $(e_i-e_{Qi})(e_i-e_{Pi})^t$ modulo two. The image of $(I-P)^t$ is the subspace of vectors summing to zero on each $P$ cycle. The kernel of $I-Q$ is the space of vectors constant on each $Q$ cycle. On that kernel, the sums over $P$ cycles are precisely $K$. Hence
$$
                  h=\operatorname{rank}_2 M=m-c(P)-c(Q)+k.
$$
Substituting this and (2) into the [binary rank equality](the-binary-incidence-rank-of-the-four-square-returns.md) shows that binary homology vanishes exactly when
$$
                          f=m+2-2k.                                  \tag{3}
$$
In other words the rotation on the tiles has genus $k$ on a binary pass. Rooted rotations with $2m$ edges and genus $k$ have at most $C_1^m(2k)!$ tree and cotree encodings as in that proof. Colour the contacts of each vertex by their four roles, at a cost of at most $24^m$. The edge involution recovers $P,Q$ and the rotation recovers all the signs. This proves the count. The exponential range includes $k=O(m/\log(m+1))$.

## The full test in genus one

When the rotation has genus one, its face quotient is free abelian of rank two. Indeed, contract a spanning tree and remove a disjoint dual spanning tree by solving its edge letters from the corresponding face words. There remain two loops at one vertex with one oriented face. The two pairs of loop ends must alternate to have only one face, so its word is a commutator.

For use with signs, the exponent determinant of two closed walks in these coordinates equals their signed intersection computed from the corner orders, up to one global sign. Here is a direct invariance check. Write $x_h,y_h$ for the outgoing signed currents at each half-edge, so both sum to zero at every vertex. Sum
$$
 \tfrac12\sum_{h<h'}(x_h y_{h'}-y_h x_{h'})
$$
over the vertices in their cyclic orders, taking any cuts. The zero sums make the cuts immaterial. Contraction of a tree edge just splices its two corner lists: the cross term between the residual lists vanishes since their total current pairs are opposite. A face has zero pairing with every cycle. In each consecutive face turn the contributions outside its two half-edges cancel and the remaining term is, up to a constant sign, half the sum of the two $y$ currents. Each edge traversal of the face joins opposite such currents. Therefore solving a dual-tree edge by subtracting a face to clear its coefficient also preserves the pairing. In the reduced two-loop order the half-sum is the usual determinant up to sign.

Direct the $P$- and $Q$-cycle walks by their permutations. Cycles of the same colour have disjoint supports. At a shared tile of opposite colours the incoming and outgoing corners of each colour alternate with the other pair, giving local determinant $\epsilon_i$ up to a common sign. Hence the determinants between opposite-colour words are precisely the entries, up to sign, of
$$
                       K^{\mathbb Z}_{DC}=\sum_{i\in D\cap C}\epsilon_i.
$$
Since the face quotient is already abelian, the full group in genus one vanishes exactly when the gcd of all these entries is one: this is the index criterion for the exponent vectors to span $\mathbb Z^2$. With $P,Q$ full and $m$ odd, $k=1$. Equations (3) and the integral criterion give (1) in both directions.

[The checker](verify_reversing_square_tile_ranks.py) constructs both generators on all $4m$ sites independently of $\rho,\alpha$. It compares the two full lists of cycle counts, both incidence ranks and the literal binary relation rank with (2) and (3), including loops and repeated contacts.
