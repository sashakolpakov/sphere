# Binary incidence rank of the four square returns

Let $A,B$ be transitive together on $n=4m$ sites, with every generator cycle of length four. Take the point stabilizer in the [order-four mother](two-rotations-on-a-cubic-graph-of-squares.md) and fill its based first returns of $ab$ and $ab^{-1}$. Denote this group by $R$. Form the $m$ by $m$ incidence matrix
$$
 M_{ij}=|A_i\cap B_j|\pmod 2,\qquad h=\operatorname{rank}_2 M,
$$
where $A_i,B_j$ denote generator cycles. Write $f_+=c(AB)$ and $f_-=c(AB^{-1})$ for the two return counts. Then
$$
 b\ \le\ n+2-2h-f_+-f_-\ \le\ 2b,
 \qquad b=\dim H_1(R;\mathbb F_2).                                      \tag{1}
$$
In particular the binary homology vanishes precisely when $f_++f_-=n+2-2h$. For each $h$, at most $K^n(h+1)!$ unrooted simultaneous conjugacy classes have vanishing binary homology, with $K$ absolute. This gives an exponential bound whenever $h=O(n/\log n)$.

## Computing both face spans on one graph

Make a bipartite multigraph with one vertex for every $A$- or $B$-cycle and one edge for each site. Its cycle space $Z$ over $\mathbb F_2$ has dimension $r=n-2m+1$. In the free product, each generator star is a four-cycle with its four-step return filled. A path through that star can therefore be replaced by an access to its centre followed by the reverse access to the departure site. This identifies the unfilled stabilizer with the graph group. For each sign, give the left vertices their $A$ orders and the right vertices their $B^{\pm1}$ orders. A return advancing from $i$ to $AB^{\pm1}i$ uses edges $i$ and $B^{\pm1}i$; its homology vector is the binary sum of these pairs around its orbit. Denote the span of the $f_\pm$ vectors by $D_\pm$. Thus the homology in (1) is $Z/(D_++D_-)$.

For either choice of orders choose a cut at every vertex to read its incident edges linearly. On $Z$ define
$$
 I(x,y)=\sum_e x_e y_e+\sum_v\sum_{i<_v j}x_i y_j.
$$
Moving the cut across one edge does not change the sum because $x,y$ both have even vertex sums. The form is symmetric: at each vertex its sum with the transposed local term equals the diagonal dot product at that vertex, and each edge has two ends. It is alternating: if $x$ uses $d_v$ edges at $v$, then $\binom{d_v}{2}\equiv d_v/2$ modulo two; summed over $v$ this equals the number of used edges.

Its radical is the corresponding face span. To see this, at the end of $e$ at $v$ let $g_{v,e}$ be the sum of the $x$ entries strictly before $e$. The coefficient of $y_e$ equals $x_e+g_{v,e}+g_{w,e}$, where $v,w$ are its ends. It vanishes on all cycles $y$ exactly when this coefficient vector is a vertex gradient $t_v+t_w$. Add $t_v$ to all the corner values at $v$. The corner value immediately after an edge now equals that immediately before it at its other end. These corner values are therefore constant along each face walk. Their differences across each edge give $x_e$, expressing $x$ as the sum of the faces with corner value one. Conversely any assignment of a constant per face gives such corner values and a vector in the radical. The only assignments giving zero are the constant ones, since the graph is connected and the corner constants on both sides of every edge then agree. In particular $D_\pm=\ker I_\pm$, and $\operatorname{rank} I_\pm=r+1-f_\pm=2g_\pm$ defines the two rotation genera.

Reversing all right orders replaces each right local term by its transpose. On cycles their sum at a right vertex equals the dot product over its incident edges, so $I_++I_-$ is precisely the ordinary edge dot product on $Z$. Write $\partial$ for the vertex-edge incidence matrix. The radical of the restricted dot product is
$$
 \ker\partial\ \cap\ \operatorname{im}\partial^t
  =\partial^t(\ker(\partial\partial^t)).
$$
Every vertex has degree four, so the diagonal blocks of $\partial\partial^t$ vanish, and its off-diagonal blocks are $M,M^t$. The gradient kernel consists of constants, giving radical dimension $2m-2h-1$ and restricted dot-product rank $2+2h$.

For any two symmetric forms $I,J$ on a finite-dimensional vector space, the common image $\operatorname{im} I\cap\operatorname{im} J$ in its dual is the annihilator of $\ker I+\ker J$. In our application its dimension is $b$. Since $\operatorname{im}(I+J)\subseteq\operatorname{im} I+\operatorname{im} J$, the difference $\operatorname{rank} I+\operatorname{rank}J-\operatorname{rank}(I+J)$ is at least $b$. Also $x\mapsto I x$ takes $\ker(I+J)$ to the common image with kernel $\ker I\cap\ker J$. Rank-nullity gives the upper bound $2b$ for the same difference. Substituting the three ranks yields (1).

## A count by rotation genus

When $b=0$ we have $g_++g_-=h+1$, hence $2\min(g_+,g_-)\le h+1$. For clarity, a connected rooted rotation with $n$ edges and genus $g$ has at most $K_0^n(2g)!$ encodings. Choose a spanning tree and then a spanning tree of the dual avoiding its edges; the latter exists since the edges complementary to a primal tree connect all faces. Deleting the dual tree merges all faces into one. The remaining graph consists of the primal tree and $2g$ extra edges by the rotation Euler identity. Record the rooted plane tree, the placements of the extra edge ends in its corners, and their pairing. The first two records cost $K_1^n$, and the pairing costs $(4g-1)!!\le 2^{2g}(2g)!$. To restore the deleted edges record their end positions on the unique face and a noncrossing matching of those ends. Indeed deletion of the dual tree can be reversed by successive splits of a single current face. The end positions and noncrossing matching again have exponential cost. Root and bipartition choices fit in the exponential factor. From the encoded lower-genus rotation and a sign bit one reads both $A$ and $B$. This proves the stated bound.

## The index-two Schreier register

When both permutations toggle a common parity, name the negative sites by the $A$ arrows from positive sites. On the $2m$ positive names put $U=A^2$, $V=B^2$, $C=AB$. The first two are perfect matchings. With rightmost-first products the full actions are
$$
 A(+,i)=(-,i),\quad A(-,i)=(+,Ui),\qquad
 B(+,i)=(-,UCi),\quad B(-,i)=(+,VC^{-1}Ui).
$$
Reading the mixed returns separately on the two shores gives
$$
 f_++f_-=c(C)+c(UC)+c(CV)+c(UCV).
$$
For example on the negative shore $AB$ acts by $VC^{-1}U$, whose inverse is $UCV$. The two $AB^{-1}$ restrictions are conjugate or inverse to $CV$ and $UC$. For each $V$-pair $q$ and $U$-pair $p$ the matrix entry is
$$
 M_{pq}=\#\{i:[i]_V=q,\ [i]_U=p\}
       +\#\{i:[i]_V=q,\ [Ci]_U=p\}\pmod 2.
$$
The two counts read the positive sites and their $B$-images, since $UCi$ and $Ci$ are in the same $U$-pair. Thus (1) uses only these two matchings, one permutation and their cycle counts.

[The independent binary checker](verify_binary_four_return_rank.py) computes the literal return-boundary rank, the square-incidence rank and the cycle counts. It exhausts the half-registers of sizes two and four and also checks transitive actions with and without a specified parity through 96 sites.
