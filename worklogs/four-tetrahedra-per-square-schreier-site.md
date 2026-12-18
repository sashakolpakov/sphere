# Four tetrahedra per square Schreier site

Every passing [square registration](two-planar-schreier-pairs-with-one-square-relation.md) on $d$ sites gives an unmarked sphere at $4d$ tetrahedra, with at most 96 readings per output. In particular
$$
                     D_d\le 96S_{4d},\qquad S_N\le D_{36N}.
$$
The first inequality directly uses the four-matching coordinates of the flag mother. It replaces induction to the quaternion kernel when applying the [common rooted forest test](common-rooted-forests-in-the-unrestricted-square-action.md) or counting an explicit family.

## Native permutations and stabilizer

Use two copies of each site. Let $a$ exchange the signs with the same index. Define
$$
 \alpha(+i)=-Xi,\quad\alpha(-i)=+Ri,\qquad
 \beta(+i)=-Si,\quad\beta(-i)=+Yi.
$$
Here $-Xi$ means the site of index $Xi$ and negative sign. Use the four matchings $(1,a,\beta,c)$ with $c=a\alpha$. The two named shores have $2d$ tetrahedra each. The word $b=\beta^{-1}c$ exchanges grades, by $Y^{-1}X$ on the plus grade and by $S^{-1}R$ on minus. These maps are inverses by the square identity. Thus both opposite differences $a,b$ are fixed-point-free involutions.

In the free mother on three named matching differences change generators to $a,b,c$, so $\beta=cb$ after imposing $b^2=1$. The first returns of $a,b$ impose both squares and their full conjugacy classes in every site stabilizer. The remaining ambient group is $C_2*C_2*\mathbb Z$. Give $a,b$ odd degree and $c$ even degree. Its index-two degree kernel is free on $c,aca,ab$ (use the outward $a$-edge as Schreier tree). On the plus sites these act as $X,R,Y^{-1}X$ respectively. They are a free basis in the square presentation, which is free on $X,R,Y$ after eliminating $S$. The native action is transitive exactly when the original square action is.

The four remaining differences are $c,a\beta,\alpha,\beta$ up to inversion and conjugacy. The grade-preserving words $c,a\beta$ give $X,R$ and $S,Y$. The grade-exchanging words $\alpha,\beta$ have squares restricting to $XR$ on minus, and $YS$ on plus, with $YS$ conjugate to $SY$. Thus the native filled group is exactly the square filled group. Apply the [native four-matching sphere criterion and unmarked decoder](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost). A colouring and a shore have at most 48 readings. From the named matchings recover $a,b,c$. Choosing the positive grade on a single site fixes it on every site by transitivity. The original permutations can then be read using $a$ to identify grades. This costs at most two more readings. The second inequality follows from the pure-triple specialization.

## Which common forests are already exponentially bounded

Among the four triples of matching colours omit respectively colours $3,2,1,0$. Their component sets identify with the orbits of $(S,Y),(X,R),(R,Y^{-1}XY),(XSX^{-1},Y)$ in that order. For the first two use $a$ to identify grades. For the third use $b$, transporting the minus copy of $c$ back by $Y^{-1}X$. For the last use $\alpha$, transporting the minus copy of $a\beta$ back by $X$. These are the four pairs of the two-splitting theorem. If both named charts are connected in a passing action, all four triples are connected, so the coloured table is contracted.

On the transpositions of $a$ take the planar graph with vertex rotations $\beta$. It is the graph $G_S$ of the common-forest test, with darts $+i,-Si$ in succession. The graph with vertex rotations $\alpha$ is $G_R$, up to cyclic starts and dart orientations. Its planar dual has vertex rotations $a\alpha=c$ in these coordinates: crossing the transposition and rotating traces the adjacent face, and changing which dart names a face conjugates the face step by $a$. Hence, for the contracted table, a unique common spanning tree in $G_R,G_S$ is exactly the [previously bounded acyclic common-tree case](acyclic-common-tree-sphere-charts-are-two-lc.md), expressed as complementary trees in the first planar dual and the second graph. There are only exponentially many such unmarked square registrations by the direct decoder. Multiple rooted components and multiple common forests with cancelling determinant signs are allowed in the general test.

The [direct verifier](verify_four_tetrahedra_per_square_site.py) compares native presentations, residue component counts and the unmarked sphere recognition result on the actual $4d$-tetrahedron tables.
