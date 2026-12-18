# Two permutation pairs and a square relation in the flag mother

Let four permutations on $d$ letters satisfy $XS^{-1}RY^{-1}=1$. Require simultaneous transitivity and require the two pairs $(X,R),(Y,S)$ to be planar on each orbit. Here a pair $(a,b)$ is planar if $c(a)+c(b)+c(ab)=d+2o(a,b)$, where $c$ counts cycles and $o$ counts joint orbits. Make the bipartite graph $J$ of the two orbit partitions, with one edge $e_i$ from its black orbit to its white orbit per letter $i$. Set a spanning tree to one and impose one row at every $i$:
$$
             e_i e_{Y^{-1}i}^{-1} e_{RY^{-1}i} e_{X^{-1}i}^{-1}=1. \tag{1}
$$
Let $D_d$ count simultaneous conjugacy classes with trivial resulting group. For the unmarked sphere counts,
$$
                     S_{1728d}\ge D_d/2304,\qquad D_{36N}\ge S_N.
$$

The [direct four-matching realization](four-tetrahedra-per-square-schreier-site.md) sharpens the first inequality to $S_{4d}\ge D_d/96$.

## Deriving the relative action

In the [four-letter quotient of the quaternion kernel](three-independent-offsets-with-eight-fixed-permutation-models.md) take two grades of $d$ letters each. Write $Z=XR$ and multiply permutations on the left. The letter $t$ interchanges grades identically. The other letters preserve grade, acting by
$$
       (u_0,u_1)=(X,X^{-1}Z),\quad(v_0,v_1)=(Z,1),\quad
       (w_0,w_1)=(Y,Y^{-1}Z).
$$
Since $S=X^{-1}ZY^{-1}X$, this allows every quadruple in the statement. In the index-two grade kernel choose the outward $t$ edge as tree. The seven free generators are $t^2$ and the two lifts of each grade-preserving letter. Set $t^2=1$ and $v_1=1$. The words $M=wtv^{-1}$ and $L=tv^{-1}u$ exchange grades. Their square relations eliminate $w_1=w_0^{-1}v_0$ and $u_1=u_0^{-1}v_0$ respectively. The other grade gives conjugate relations. The quotient of the grade kernel is free on $X,Y,Z$. Every conjugate of the eliminated relations dies inside the final stabilizer: $t^2,M^2,L^2$ lift as first returns everywhere, and $v$ fixes every site in grade one. The same applies to the thirteen singleton words producing the four-letter quotient.

In packet zero, pair the two grades by $t$. The two rotations under that identification are $X,R$ and the doubled product returns as $XR$. In packet two use $L$, which takes grade zero to grade one by $Z^{-1}X$. Transporting $w_1$ back gives $S=X^{-1}ZY^{-1}X$, while $w_0=Y$. The doubled product returns as $SY$. In packet one use $M$, giving the rotations $Z,1$. The five other packets each have at most one nonidentity upper word. For the two active packets the doubled Euler identity is precisely the planar identity for their two rotations. The exchange involution contributes $d$ cycles and the identity upper word $2d$ cycles.

The remaining return classes up to inversion and repetition are $X,R,XR,Y,S,SY$. Indeed the last five packets have words conjugate to $D=v^{-1}uwt$ or $F=t^{-1}wt^2$. Their squares on grade zero are conjugate to $SY$ and $Z$, respectively: $D^2|_0=Z^{-1}XYX^{-1}ZY^{-1}Z$, whose middle five factors are conjugate to $SY$, and $F^2|_0=Y^{-1}ZY$.

To obtain (1), take separate copies of each sheet for the black and white pair, joined by $e_i$. Each connected two-rotation coset graph filled at its three return families has trivial group when planar, by the tree and dual-tree elimination for a rotation map. Collapse these subgraphs in the presentation. In the lift of the defining identity the four changes of side are precisely $i,Y^{-1}i,RY^{-1}i,X^{-1}i$, since $S X^{-1}=RY^{-1}$. The two-grade action remembers the relative action up to at most two choices of grade zero by transitivity. The [induction bound](inducing-column-subgroups-from-the-quaternion-kernel.md) costs another factor 1152 for $2d$ relative sheets.

For the opposite direction set $S=Y^{-1}$ and $R=Y^{-1}X^{-1}Y$. The singleton returns of $SY=1$ eliminate $S$ even inside the point stabilizer. The defining square eliminates $R$. The remaining first returns are those of $X,Y,XY^{-1}X^{-1}Y$ up to conjugacy and inversion. The last represents the commutator up to conjugacy and inversion. For a passing pure-triple pair the [conjugate-cycle identity](reading-conjugate-cycle-matchings-in-the-pure-mother.md) gives planarity of $(X,Y^{-1}X^{-1}Y)$, using the direction $Y^{-1}$. The second pair $(Y,Y^{-1})$ is always planar. The [recoverable pure-triple construction](pure-triple-origamis-encode-sphere-triangulations.md) supplies all inputs at $d=36N$.

The [checker](verify_rectangle_return_group.py) compares the native packet presentation, the six-return quotient and (1), including cyclic groups of orders two, three and five. The assertions of triviality in the passing controls use group simplification.
