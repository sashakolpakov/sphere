# Factorial simultaneous alternating images with two fixed returns

The return-normal-generation test in a finite image can hold for factorially many actions even when the visible tuple is fixed and achieves the single-vertex defect budget. This section tests point stabilizers **inside the finite image**. The second section calculates a quotient of the full free-role stabilizer and shows why the same conclusion does not lift.

For odd $k\ge7$, on $\{0,\ldots,k-1\}$ take
$$
                      Z=(0\,1\,2),\qquad U=(2\,3\,\cdots\,k-1).
$$
Both $ZU$ and $UZ^{-1}$ are full cycles. With left composition $ZU=(0\,1\,2\,\cdots\,k-1)$, so its translates of $Z$ are consecutive triples. They generate $A_k$: the consecutive triples generate $A_4$ on four consecutive letters, and adjoining the next triple extends $A_j$ to $A_{j+1}$ by conjugating on the first $j$ letters. Thus $\langle Z,U\rangle=A_k$. Their transposition lengths are $2$ and $k-3$, totaling $k-1$.

Choose any set $\mathcal Y\subseteq A_k$. The simultaneous images of the three generators $z,u,y$ under $(Z,U,Y)$ for $Y\in\mathcal Y$ generate the whole $G=\prod_{\mathcal Y} A_k$. Each coordinate is onto; distinct coordinates have distinct kernels since an automorphism fixing both $Z,U$ is the identity. The simple-factor product assertion follows by induction: a subdirect subgroup of $A_k^{d-1}\times A_k$ with full first projection is either the product or the graph of an epimorphism from the first product, which factors through one coordinate by simplicity.

In each natural coordinate action take a sheet outside $\{0,1,2\}$. Its stabilizer in $G$ is a product of one $A_{k-1}$ and the other full $A_k$ factors. The diagonal element $z$ belongs to it and normally generates it: its nonidentity projections into each nonabelian simple direct factor have a nontrivial commutator with an element supported on that factor alone. Thus a single first-power return of $z$ already suffices in this finite group. Distinct $Y$ give inequivalent actions of the same marked group, since the centralizer of $Z,U$ is trivial. Taking $\mathcal Y=A_k$ gives $k!/2$ actions.

## Keeping two short repeated-letter relations

For $k=12g+1$ there are also $\exp(\Omega(k\log k))$ choices of $Y$ satisfying
$$
                         A=ZY,\quad B=UY,\qquad A^2=B^3=1.             \tag{1}
$$
We require one fixed sheet for $A$ and one for $B$, with all their other cycles of lengths two and three respectively. Equivalently factor the specified full cycle $UZ^{-1}=BA^{-1}$. Start with the [trivalent one-face charts on $12g-6$ darts](trivalent-one-face-universality-and-modular-subgroup-classes.md), with a fixed-point-free dart involution $A$ and triple rotation $B$. Their unrooted inventory is $\exp(2g\log g+O(g))$. Subdivide an edge, add an ordinary leaf edge at the subdivision site and give its other end a fixed $B$ dart, adding four darts. Subdivide another edge and add a single unmatched dart at the subdivision site, fixed by $A$, adding three darts. Each new subdivision site has a triple rotation. These insertions preserve the full boundary walk: the added branch is traversed out and back at the corresponding visit. Marking the inserted bounded configurations recovers the old chart with at most polynomial ambiguity. Label the unique boundary in the prescribed order for $UZ^{-1}$, recovering $Y=Z^{-1}A$ and $B=UY$. Since $(k-1)/2=6g$ is even, $A$ and $Y$ are even. The first section applies unchanged to this restricted family.

Now consider the **abstract free role** $J=F(z,u,y)$ with proposed return words
$$
                          z,\quad u,\quad r=(zy)^2(uy)^{-3}.
$$
These normally generate $J$ at degree one. On the displayed fibre assignments $r$ acts as the identity. No realization of this three-word tuple as a flag block is assumed. Even its abstract full return quotient on these fibres fails: it maps onto the group of a closed orientable surface of genus $g$.

Indeed use $A=zy,B=uy$ also as words, so $J$ is the group on $A,B,z,u$ with the relation $BA^{-1}zu^{-1}=1$. This is the four-boundary permutation presentation. In the sheet stabilizer additionally kill all first returns of $A,B$ separately. These kill the lifts of $r$ by (1). With the existing $z,u$ returns the resulting group has the rotation description obtained from $k$ copies of the four-boundary polygon by capping all boundary walks. Equivalently take the degree-$k$ cover of a sphere punctured four times with boundary generators $B,A^{-1},z,u^{-1}$ and fill its boundary. The count of vertices, edges and faces gives Euler characteristic
$$
 c(A)+c(B)+c(Z)+c(U)-2k
   =(k+1)/2+(k+2)/3+k+1-2k=2-2g.
$$
The rotation is connected since $Z,U$ are transitive. In particular the original full return quotient has first Betti number at least $2g$. This obstruction also holds for any replacement for $r$ whose based lifts already die when the $A,B$ returns are filled. A further constraint must survive that four-permutation quotient to repair this family. In contrast, the point stabilizer in the simultaneous finite image already passes before any such constraint.
