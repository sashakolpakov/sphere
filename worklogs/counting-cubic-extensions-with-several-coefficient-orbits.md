# Several coefficient orbits in the cubic mother

Use the [index-six free subgroup](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md) of $\Lambda=S_3*_{C_2}S_3$ with generators $k,z$ and prescribed subgroup $L=\langle z,k^{-1}z^{-1}k^2\rangle$. Write $K,Z,Y$ for the permutations of $k,z,k^{-1}z^{-1}k^2$ on $n$ names, using path order for group words and function notation on permutations. Thus $K^2=YKZ$. Require $\langle K,Z\rangle$ transitive. Let $b$ count the orbits of $\langle Y,Z\rangle$. Assume each coefficient orbit $U$ satisfies
$$
         c(Y|_U)+c(Z|_U)+c((Y^{-1}Z)|_U)=|U|+2
$$
with $c$ counting all cycles.

## The group test

Let $H$ be a point stabilizer in the free subgroup and $R_H$ its [peripheral normal subgroup](../cubic-peripheral-amalgam.md) in the mother. Write $[i]$ for the coefficient orbit at $i$. Give the $b$ orbits one arrow $i$ from $[i]$ to $[Ki]$ per name. This graph is connected. Choose any spanning tree $T$ ignoring orientations. Then
$$
 \begin{aligned}
 H/R_H&\cong\langle x_i\mid x_i x_{Ki}=x_{Zi},\quad x_j=1\ (j\in T)\rangle,\\
 G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle&\cong (H/R_H)* F_{b-1}.
 \end{aligned}                                                      \tag{1}
$$

Apply the tree elimination in the linked index-six calculation separately in each orbit. The three peripheral systems are the cycles of the inverses of the two coefficient generators $Y,Z^{-1}$ and of their product, up to orientation and basing. Every coefficient arrow occurs twice in opposite directions. In each orbit the adjacency graph of the three systems is connected, since a product step joins the two generator cycles through its intermediate site. After deleting the arrows of a spanning tree on the names, the adjacency graph stays connected. A cut supported on the deleted edges would give an even subgraph of a tree by summing the corresponding cycle words modulo two. Hence the remaining $|U|+1$ arrows form a tree on the $|U|+2$ words. This eliminates every coefficient arrow after making the tree arrows trivial. The remaining $k$ arrows satisfy the triangular paths in (1), with matching endpoints since $[K^2i]=[KZi]$. Completing the spanning forest by $T$ proves the first isomorphism.

For the second fix one orbit as root. Write $h_U$ for the tree path product to $U$, with $h_{\rm root}=1$. Substitute $x_i=h_{[i]}^{-1}y_i h_{[Ki]}$ with $y_j=1$ on the tree. This is invertible by recovering each $h_U$ along its tree path. The $h_U$ cancel from the relations, leaving $b-1$ free generators. In particular the binary nullity required before imposing the tree relations is $b-1$.

## The cost of forgetting labels

Suppose $Y^2=1$. Let $m$ count its moved names, $z_0$ the fixed names of $Z$, and $w$ those of $(YZ)^2$. Put $r=\min(m,n-z_0,n-2z_0+w)$.

**Theorem.** At these parameters, allowing the coefficients to vary, the number of triples up to simultaneous conjugacy is at most
$$
             C^n\frac{r^{r/4}z_0^{z_0/2}}{b!}
        \ \le\ D^n n^{r/4+z_0/2-b}.                              \tag{2}
$$
Here $0^0=1$, and we need only consider nonempty families, so $r\ge0$. This holds even before testing (1). For example with $Z$ fixed-point-free, $b\ge m/4-O(n/\log(2n))$ suffices for an exponential bound.

There are at most $C_0^s$ connected coefficient types on $s$ names. Use the bipartite rotation on cycles of $Y,Z^{-1}$ with one edge per name. The face count is $c(Y^{-1}Z)$, so the permutation equality gives genus zero. A rooted spanning tree with its rotations, the positions of the remaining ends on its contour, and a noncrossing pairing of those ends determine the type. Indeed contracting the tree preserves genus. Two interlaced chords would already give positive genus. Tree contours, choices of positions and noncrossing pairings all have exponential counts. Hence ordered lists of $b$ types of total size $n$ have at most $C_1^n$ possibilities including the compositions of $n$.

For a multiset of types of multiplicities $m_j$, take one coefficient representative. Its automorphism group contains the component permutations of order $\prod_j m_j!$. The stabilizer of any extension in this group has order at most $n$, since a simultaneous automorphism of $K,Z$ is determined by one point image. The [entropy estimate for numerical roots](one-sided-entropy-of-relative-cubic-trades.md#a-cumulative-bound) gives at most $C_2^n r^{r/4}z_0^{z_0/2}$ named extensions per representative. Divide by $\prod_j m_j!/n$ before summing. Since $b!/\prod_j m_j!$ is exactly the number of orders of this multiset, the ordered list bound proves (2), using $n^b/b!\le e^n$.

Marking a root costs at most another factor $n$. Thus one must account for the factor $b!$ alongside the $b-1$ additional free generators in (1) in constructions using repeated coefficient components. The universal transitive symmetric coefficient family has $b=1$ and receives no such saving.
