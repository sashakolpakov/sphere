# Two incidence matrices for the unrestricted twisted square

Let $D^2=YDZ$ be any numerical solution of the [universal square in the flag mother](universality-of-the-pure-twisted-square-in-the-flag-mother.md). Use left permutations on $n$ names. Assume the coefficient pair $Y,Z$ is transitive and $c(Y)+c(Z)+c(Y^{-1}Z)=n+2$, with $c$ denoting cycle count. Put
$$
       T=DZ,\quad B=T^{-1}YT=Z^{-1}D,\quad W=Y^{-1}Z.
$$
Form the bipartite rotation graph $A$ of $(Z,B)$, with edge $i$ between the two cycles containing $i$. Its face rotation is $ZB=D$. It is connected since $Y,Z\in\langle D,Z\rangle$. Its genus $g$ satisfies $2g=c(W)-c(D)$ by the two Euler formulas. Form an undirected multigraph $K$ on the $W$-cycles, with edge $i$ between the cycles containing $i$ and $Ti$. Loops and parallel edges are allowed.

Write $M_A$ for the ordinary oriented incidence matrix of $A$ with all edges oriented from the $Z$ side to the $B$ side. Write $M_K$ for the **unsigned** incidence matrix of $K$, so a loop contributes two at its vertex. Write $Lx=(x_i+x_{Di}-x_{Zi})_i$ and $(P_D x)_F=\sum_{i\in F}x_i$ for each $D$-cycle $F$. Over every field there is an exact formula
$$
    \dim(\ker M_A\cap\ker M_K)
       =c(D)-1+\dim(\ker L\cap\ker P_D).                         \tag{1}
$$
In particular, if the native group $G=\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle$ has zero first homology over the field, the entire common kernel consists of face boundaries of $A$. Equivalently $M_K$ induces an injection on the $2g$-dimensional homology of its rotation map. This applies over $\mathbb Q$ for every finite $G$ and over $\mathbb F_2$ for every trivial or odd-order $G$.

## The full group behind the rank formula

Assign a letter $e_i$ as a left increment on the $Z$ arrow at $i$ and $e_i^{-1}$ on the $Y$ arrow at $Ti$. Impose the product around every $Z,Y,W$ cycle, including singleton cycles. Later increments multiply on the left. In particular the $W$ step at $i$ contributes $e_{T^{-1}W i}e_i$, since the step first follows $Z$ and then traverses a $Y$ arrow backwards. Call this group $\Pi$.

The based coefficient cycles normally generate all loops of the coefficient table: this is the [spanning tree argument for a transitive plane pair](forced-subnormal-blocks-and-two-free-returns-at-every-doubling.md#counting-a-normal-extension-of-the-coefficient-action). Hence these relators let the increments integrate to potentials $w_i$, uniquely with one root value $1$. Equivalently $e_i=w_{Zi}w_i^{-1}$, and at $Ti$ the $Y$-increment is $w_{D^2i}w_{Ti}^{-1}$. Requiring it to equal $e_i^{-1}$ says precisely that $x_i=w_i^{-1}w_{Di}$ satisfies $x_i x_{Di}=x_{Zi}$. The substitutions in both directions hold for arbitrary groups.

Along each $D$-cycle $F$ these $x$-letters have trivial ordered product $p_F$ in forward rotation order. Conversely any such $x$-tuple integrates along each $F$ with one independently chosen left root value there. The original potential normalization fixes one of these roots. Thus
$$
                  \Pi\simeq\big(G/\langle\!\langle p_F:F\in D\rangle\!\rangle\big)*F_{c(D)-1}.       \tag{2}
$$
Here $F_{k}$ denotes a free group of rank $k$. The $Z,Y$ equations abelianize to $M_Ae=0$. The $W$ equations abelianize to $M_Ke=0$, since the $W$-cycle at $i$ and the one at $Ti$ each count $e_i$ once. This proves (1) in every characteristic.

For a direct identification of the face boundaries, assign arbitrary scalars $w_i$ constant on $D$-cycles. Then $e_i=w_{Zi}-w_i$ is the potential difference on the dual edge between the $D$-cycles of $i$ and $Zi$. These are the face boundaries of $A$, and they have dimension $c(D)-1$ since the dual is connected. The same incidence also describes the nonabelian group before the $W$ equations: the $Z,Y$ polygon words pair each positive edge occurrence with one negative occurrence. The vertices of the resulting orientable rotation complex are the $D$-cycles. Indeed the positive edge $i$ runs from the face name of $Zi$ to that of $i$; consecutive occurrences have the right endpoints in both polygons since $Z i=D B^{-1}i$. Identifying all those vertices gives the presentation with all edges based at one point. Its group is a closed orientable surface group of genus $g$ freely joined to $F_{c(D)-1}$.

## A forest certificate on the shared edge names

Assume $H_1(G)$ vanishes over the chosen field. Select **any** spanning tree in the dual of $A$ and delete its $c(D)-1$ columns. No nonzero face boundary vanishes on that tree, so (1) says the remaining columns of the stacked pair $(M_A,M_K)$ are linearly independent. The primal graph stays connected after this deletion: a primal cut supported on dual-tree edges would be a nonempty binary cycle in a tree, since a closed face walk crosses a cut an even number of times.

Take a maximal independent set of primal incidence rows and complete it by rows of $M_K$ to a square nonsingular minor on the remaining columns. Laplace expansion in the primal rows selects a primal spanning tree, disjoint from the prescribed dual tree, for which the remaining $2g$ columns are independent in $M_K$. In characteristic two these $2g$ edges are a forest in $K$. In characteristic other than two each of their connected components is a tree or a graph with exactly one cycle of odd length. These descriptions follow by leaf elimination; an even cycle has alternating dependent columns, while an odd cycle has determinant of absolute value two. This gives a necessary test for the unrestricted count, not an enumeration of the choices of $D$.

[Checks of the word and rank identities and the complementary forests](verify_unrestricted_square_incidence.py).
