# Forced subnormal blocks and two free returns at every doubling

In the [universal square](universality-of-the-pure-twisted-square-in-the-flag-mother.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$, take left permutations and put
$$
  F=F(d,z),\quad y=d^2z^{-1}d^{-1},\quad J=\langle y,z\rangle .
$$
The permutations are $D,Z,Y$, respectively, for $d,z,y$. Assume $J$ transitive on $n$ names and put $W=Y^{-1}Z$. The two pass tests are
$$
    c(Y)+c(Z)+c(W)=n+2,\qquad
    \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1.                \tag{1}
$$
Count simultaneous conjugacy classes, without choosing a full cycle above the coefficients. Let $S<F$ be a point stabilizer and $L=S\cap J$.

**Automatic preservation.** On a pass the subnormal overgroups of $S$ in $F$ correspond exactly, by intersection, to the subnormal overgroups of $L$ in $J$. Every chain of normal steps down from $J$ containing $L$ is forced on the full action, including the actual permutation $D$ on its blocks. In particular $S$ is subnormal in $F$ if and only if $L$ is subnormal in $J$. In this case the **named** coefficient pair determines $D$ uniquely among all passes. The normal factors may be nonabelian.

**Sharp count.** Let $u(n)$ count passes with $L$ subnormal, and $v(n)$ those with $\langle D,Z\rangle$ a 2-group. With natural logs,
$$
  \log(1+u(n))\le \frac{(\log n)^2}{\log 2}+O(\log(2n)).
$$
At $n=2^r$,
$$
  \log v(n)=\frac{(\log n)^2}{\log 2}+O(\log n)
           =\log u(n)+O(\log n).
$$
The leading term is twice that for the [tower with a prescribed full generator](sharp-growth-of-the-subnormal-full-cycle-barbell-towers.md). Both active returns of a double extension can be chosen independently up to a constant proportion of all pairs. The lower bound survives in unmarked $S_{6n}$ by the [three-block transfer](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names). Choose one common full cycle per class and use $K=Y$ there. The loss is at most $48n$.

## Why the unknown generator respects the tower

Both $F$ and $J$ are free of rank two, since $y,z$ already span rank two in abelianization and generate $J$. The second test in (1) says exactly
$$
                        S=\langle\!\langle L\rangle\!\rangle_S.
$$
Indeed attach group labels to the $d,z$ arrows in the Schreier table with label products in traversal order. Killing the loops of $J$ at the root allows a unique change of labels with root value one making all $y,z$ arrows bare. Use a $J$ path from the root to each name, independent of path since its ambiguity is a loop of $J$. Conversely this gauge kills all the loops. The remaining $d$ labels must satisfy the equality of lifts of $d^2=ydz$, exactly the displayed rows in (1). This is the Schreier presentation after choosing the root paths.

For $S\le U\le F$ put $A=J\cap U$. Transitivity gives $F=JS$ and $U=AS$. Thus $A$ normally generates $U$. They are free of equal rank $1+[F:U]$, by the Schreier formula and $[F:U]=[J:A]$. The inclusion induces an integral isomorphism on abelianizations.

Take **any** $L\le M\triangleleft A$. Write $N=\langle\!\langle M\rangle\!\rangle_U$. Then
$$
             S\le N,\qquad A\cap N=M,\qquad U/N=A/M.          \tag{2}
$$
The first assertion follows from normal generation inside $S$. For the second, represent $A/M$ faithfully by permutation matrices in a unitary group. The resulting homomorphism of $A$ extends to $U$ by the [Gerstenhaber–Rothaus degree formula, Proposition 2.1](https://arxiv.org/pdf/1304.0936#page=4). Indeed express a free basis of $A$ in one of $U$. The square word map on a power of the unitary group has degree $1$ or $-1$ by the integral isomorphism, so it takes the prescribed values. Its solution kills $N$ and has kernel on $A$ exactly $M$. Finally $U=AS=AN$ gives the last assertion.

Starting with $U=F$ we may iterate (2) for every chain in the coefficients. Conversely for any $S\le N_0\triangleleft U$ the intersection $M=N_0\cap A$ is normal in $A$, and $N_0=MS$ gives $N_0=N$. Order is reflected since every intermediate subgroup is the product of its intersection with $J$ and $S$. The corresponding blocks on the original names are exactly the orbits of the root under those intersections and their translates by $J$. The $F$-action on each quotient is forced, since the subgroup $N$ is determined without $S$ and $J$ acts transitively. This proves automatic preservation, strengthening [uniqueness conditional on a full-action tower](regular-block-towers-in-a-relative-schreier-filling.md).

In particular, from the coefficient table alone the successive normal closures of $L$ in $J$, then in the first closure, and so forth, give the same indices as the corresponding closures of $S$ in $F$. This computation can use the finite coefficient image since the kernel lies in $L$.

## Counting a normal extension of the coefficient action

At any quotient of degree $b$ the cycle sum in (1) is again $b+2$. Indeed each cycle lifts to at most $n/b$ cycles, so the sum exceeds $b$ and the transitive permutation Euler inequality and parity force equality. Call each cycle of $Y,Z,W$ a return, keeping its type.

We use the following elementary fact. On $b$ names the based returns normally generate the coefficient stabilizer $A$. To see this, take the two-generator Schreier graph with $2b$ arrows. Use the forward $Y$ circuits, backward $Z$ circuits and alternating $Z,Y^{-1}$ circuits. Each arrow occurs twice with opposite signs. Make a graph of the $b+2$ circuits with one edge per arrow between its two uses. This graph is connected since at each name the four arrow ends are joined cyclically by the word turns and the original graph is connected. Delete the edges of a spanning tree of the original graph from the circuit graph. It stays connected. A cut supported on deleted edges would be the nonempty binary sum of the boundary arrows of a set of circuits, hence an even subgraph of a tree. Now $b+1$ edges remain, so they form a tree. Set the original spanning tree arrows to one in the Schreier basis. Leaf elimination on the second tree kills every remaining generator.

For a normal step of degree $q>1$ the action of $A$ on the children of its root block is regular. Let $e_i$ be the order of its $i$th based return on the children, so the cycle lifts to $q/e_i$ cycles. By the two cycle sums,
$$
                     \sum_{i=1}^{b+2}(q-q/e_i)=2q-2.           \tag{3}
$$
Thus at most three returns are active, at most two for $q=2$. Their positions and orders determine the child subgroup of $A$ exactly. It is the normal closure in $A$ of the indicated powers of all returns. Indeed these powers lie in the normal subgroup, and all upstairs returns are conjugates of them in $A$. Apply the preceding tree argument upstairs.

Put $a(2)=2$ and $a(q)=3$ otherwise. There are at most $C b^{a(q)}q^3$ possibilities, and $a(q)\le 2\log q/\log 2$. Along any chain the logarithm of their product is bounded by
$$
 O(\log n)+\frac1{\log 2}\sum_{b\to bq}
        \left((\log(bq))^2-(\log b)^2\right).
$$
The ordered factorizations of $n$ number at most $n^2$ by induction using $\sum_{q\ge2}q^{-2}<1$. Together with automatic preservation this proves the upper bound, even for rooted pairs.

## Retaining both independent choices in degree two

Start on four names with $Z=(0\,1\,2\,3)$ and $Y=(0\,2)$. Maintain the following properties at $b=2^j$.

* The coefficients act transitively with the cycle equality. The support $E$ of $Y$ has size $b/2$ and $E\cap ZE$ is empty.
* The simultaneous centralizer of $Y,Z$ has order two. Its nonidentity element fixes exactly two returns setwise.
* The coefficient image is a 2-group.

At four names these follow immediately, with centralizer generated by $Z^2$. In particular the two $W$ cycles are interchanged.

For any such pair set $B=Z^{-1}YZ$ and $D=BZ$. Since $B$ and $Y$ are disjoint, $D B D^{-1}=Y$ and $D^2=YDZ$. Put $a_i=x_{Z^{-1}i}$ in (1). The rows become
$$
                        a_i a_{ZBi}=a_{Zi}.
$$
They kill $a_i$ when $Bi=i$, then also every other $a_i$ since $Z$ sends the support of $B$ into $E$. Thus the full group is trivial, and the image stays a 2-group.

Choose any unordered pair of distinct returns among all except the fixed points of $Y$, subject only to the pair **not** being invariant under the old centralizer. There are $b/2+2$ eligible returns. If $a$ of these are fixed setwise, then $a\le2$ and just $\binom a2+(b/2+2-a)/2$ pairs are excluded. There remain $\Omega(b^2)$ choices, including at the first step.

Lift each name to two, using binary values on the $Y,Z$ arrows that sum to one on the two chosen returns and zero elsewhere. Such values exist by assigning ones along any path between the chosen returns in the connected circuit graph above. The lift is transitive by an odd return and satisfies the cycle equality by (3). Every old $Y$ fixed point lifts to two fixed points. Thus $E$ pulls back exactly, preserving disjointness. The new coefficient image is contained in the wreath product of the two-element group by the old image.

The sheet exchange $\delta$ fixes exactly the two lifted active returns setwise. Its normalizer in the new simultaneous centralizer acts downstairs, since it permutes the pairs of $\delta$. It preserves the two chosen returns as a set, so its image is trivial. Its kernel has order two since a permutation commuting with a transitive action is determined by one point image, here with only two options. The entire centralizer acts freely and has order dividing $2b$, hence is a 2-group. A proper subgroup of a finite 2-group is strictly contained in its normalizer (apply the subgroup to its cosets and count fixed cosets modulo two). Therefore the centralizer is exactly $\langle\delta\rangle$.

An unmarked child now recovers the parent by its unique commuting involution and recovers the chosen pair as the returns with a single lift. Only the two parent automorphisms can identify choices. Multiplying $\Omega(b^2)$ over $b=4,8,\dots,2^{r-1}$ gives the asserted lower estimate. A point stabilizer in any finite 2-group is subnormal by the same normalizer argument, so $v(n)\le u(n)$.

[Verification of the two selected returns, square equations, centralizer and inverse on explicit lifts](verify_subnormal_square_doubling.py)
