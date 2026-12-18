# The based commutator at the exposed quartic seam

Let $G$ be the group of the ordinary [quartic action](a-quartic-permutation-equation-from-the-two-rails.md) with its entire seam row left out. If $G_{\rm ab}$ has rank one, the seam word $y$ starting with the last occurrence $x_0$ commutes with $x_0$ in $G$ itself. Consequently every passing [repeated-coefficient action](one-normal-generator-for-a-repeated-quartic-block.md) has cyclic permutation image. At fixed base and index $k$ there are at most $k$ passing subgroups. The proof uses the four permutations between the positive and negative poles of the relators. The exposed pair determines the basepoint of the two commuting words.

## The four permutations between poles

Use $R=(0,\ldots,d-1)$, $K=a^{-1}p^2$, $L=pK$, and $b=pRL$. The four-letter row at $i$ reads
$$
       w_i=x_i x_{pi} x_{Ki} x_{RL i}.
$$
Set $s=L^{-1}(d-1)$, so $RLs=0$, and $G=\langle x_0,\ldots,x_{d-1}\mid w_i,\ i\ne s\rangle$. The based seam word is $y=x_0x_s x_{ps}x_{Ks}$.

Give each $x_j$ an outgoing black pole and an incoming white pole. For each cyclic transition $x_j x_k$ in a row draw an edge from the black pole of $j$ to the white pole of $k$. Colour the edge by the position of $x_j$ in the row, numbered $0,1,2,3$. The four successor permutations, in order, are
$$
                     p,\quad a^{-1}p,\quad Rp,\quad b^{-1}p .
$$
The last identity uses $RL=p^{-1}b$. Number the white pole of $j$ by $2j$ and the black pole of $j$ by $2p(j)+1$. Between black indices $z$ and white indices $z'$ the four permutations are now
$$
                       I,\quad a^{-1},\quad R,\quad b^{-1}.              \tag{1}
$$
Thus colours 0 and 2 give the numerical equator. Colour 1 is exactly the inside doubled matching $M(a)$ and colour 3 the outside matching $M(b)$. The noncrossing conditions give a planar rotation map. In one orientation the cyclic orders are $0,1,2,3$ at black poles and $0,3,2,1$ at white poles. Parallel edges of different colours have separate ports, including the case $d=1$.

Remove a small disk at each pole, exposing four ports of the indicated colours. For each $j$ attach a four-sided annular strip from the white pole of $j$ to its black pole, matching port $c$ to port $c+1\bmod 4$. The boundary orders reverse under this pairing, giving an orientable rotation map. Label each positive passage through strip $j$ by $x_j$, its reverse by $x_j^{-1}$ and all walks in the original punctured sphere by the empty word. The four parallel arcs in each strip carry the same label. The strip sectors therefore have trivial boundary word, as do all original faces. Pair a strip arc with its incident edges of (1). Every resulting circuit has a unique colour-0 transition, and its word from just before that occurrence of the strip is exactly one $w_i$. All these circuits are disjoint. The map has Euler characteristic $2-2d$ since there were $2d$ pole disks deleted and each annular strip has Euler characteristic zero.

## Eliminating all rows except the seam

Cut the rotation map along the $d-1$ circuits other than $w_s$, and cap each resulting boundary walk by its own polygon. Each new polygon reads a cyclic conjugate of $w_i$ or $w_i^{-1}$ with $i\ne s$. Thus reading based walks in the capped map gives a homomorphism to $G$.

The capped map is connected when $G_{\rm ab}$ has rank one. Indeed, the $d-1$ exponent vectors of the nonseam rows are linearly independent over $\mathbb Q$. In any one cut component sum its original oriented face boundaries, subdividing along the circuits first. On abelianizing strip labels, the interior edges cancel in pairs and every face boundary has exponent zero. What remains is the signed sum of its incident copies of the cut rows. If a cut row joined two distinct components, its coefficient in either component would be $+1$ or $-1$. That would give a dependence among those $d-1$ vectors. The graph joining all the cut components by the cut rows is connected because restoring the strips recovers the original connected map. Hence there is just one component.

The connected capped map has Euler characteristic $(2-2d)+2(d-1)=0$. Its based edge-word group is abelian. One can see this directly by contracting a vertex spanning tree and eliminating a disjoint dual spanning tree with the face equations. There is then one vertex, one face and two edges. Each edge occurs in the polygon in both directions. An adjacent inverse pair would isolate the intervening polygon corner as a separate vertex under the identifications. The pairs must therefore alternate and the remaining face word is a commutator, up to changing the base corner and the orientations of the two edges. Thus every two closed walks based at the same point have commuting images in $G$.

## The basepoint given by exposure

Take the incoming colour-2 port at white pole $0$. The seam starts here and follows the strip for $x_0$ to the colour-3 port at black pole $2p(0)+1$. Continuing along the seam reads $y$ at this basepoint.

The exterior region incident to the wrap gap from $2d-1$ to $0$ meets the starting port on its colour-3 side. It also meets the colour-3 port at $2p(0)+1$. Indeed the colour-3 chord ending there starts on its left and has no enclosing chord, so its outer side belongs to that same region. Equivalently, in (1) the corner between colours 3 and 2 at white $0$ and the corner between colours 2 and 3 at black $2p(0)+1$ belong to one face. Join these two ports by an arc inside that face. It avoids every cut circuit and has empty word. Taking just the first seam strip and returning along this arc therefore gives the based word $x_0$. Both $x_0$ and $y$ start at the very same port in the capped map. The preceding elimination proves $[x_0,y]=1$ in $G$.

## Consequence for the imprimitive permutation image

For a passing subgroup use right cosets $H\backslash G$ with walking-order words. The repeated-block test gives $\operatorname{rank}(G_{\rm ab})=1$. In the coset action $y$ is a full $k$-cycle, so its centralizer consists of its powers. If $1\le t\le k$ is defined by $Hx_0=Hy^t$, the commutator identity forces $x_0$ to act everywhere as $y^t$. In particular $m=y^t x_0^{-1}$ acts trivially on every right coset. Since $H=\langle\!\langle m\rangle\!\rangle_H$, the entire point stabilizer acts trivially. Thus $H$ is the kernel of the action and is normal, the image is regular cyclic generated by $y$, and $H=\langle\!\langle m\rangle\!\rangle_G$. Each $t$ determines at most one subgroup; when $[y]$ has nonzero free coordinate, the [index formula](one-normal-generator-for-a-repeated-quartic-block.md) permits at most two values of $t$ at this $k$.

The verifier follows the corner permutations, checks the word from the incoming colour-2 port, and tests connectivity by joining face orbits across the uncut sectors. [Rotation and free-word checks](verify_quartic_seam_rotation.py)
