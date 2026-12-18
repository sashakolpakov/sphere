# Seventeen independent named returns in the quaternion kernel

In the [rank-17 induction](inducing-column-subgroups-from-the-quaternion-kernel.md), choose the following access paths for the 24 quaternion returns. **Seventeen of the based returns form a free basis.** Seven different quaternion packets each contribute one dependent return. Thus one can choose two arbitrary permutations in each of those packets and all three in the eighth packet. The seven remaining permutations are fixed words in the chosen seventeen. The planar and normal-generation conditions of the induction still apply.

## Coordinates and certificate

Order the quaternion elements as $1,i,j,k,-1,-i,-j,-k$, numbered from 0 to 7. Use $s_0=i,s_1=j,s_2=-k$. In the right Cayley graph, label the edge from $g$ to $g s_i$ by $1+3g+i$, treating $g$ as its numerical index in this expression. Collapse the spanning tree with edge numbers

    2  3  14  15  16  20  21

For each $g$, let $t(g)$ be the oriented tree path from the identity to $g$, read in order from left to right. Set $U_{3g+i}=t(g)q_i t(g)^{-1}$, where $q_i=s_i^{-1}s_{i+2}s_{i+1}^{-1}s_i^2$ with subscripts modulo three. The representatives of the induction statement are $t_h=t(h^{-1})^{-1}$, so $U_{3g+i}=u_{i,g^{-1}}$. The order of multiplication in the extra face is $U_{3g}U_{3g+2}U_{3g+1}$.

The basis consists of all $U_j$ except the seven with indices

    2  4  8  10  16  20  21

To verify the basis, start in the free group on the 17 cotree edges. Compute every $U_j$ by tracing the five-letter word at its named vertex, erasing tree edges and freely reducing. Read each pair $(j,e)$ below from left to right, row by row.

    (1,19)   (5,18)   (11,22)  (7,1)    (0,13)   (23,12)
    (13,7)   (12,6)   (3,17)   (6,10)   (14,23)  (19,9)
    (18,24)  (15,5)   (22,11)  (17,4)   (9,8)

At that step the current word for $U_j$ has exactly one occurrence of $e^{\pm1}$. Write it $a e^\epsilon b$, introduce the new letter $Y_j=U_j$ and replace $e$ by $(a^{-1}Y_jb^{-1})^\epsilon$ everywhere. This is an invertible change of free basis at each step. All 17 cotree letters are replaced, proving the claim in the free group with its original basing. On the seven exceptional indices the resulting freely reduced lengths are respectively $13,15,55,23,41,15,39$. Cyclically reducing before forming face products could change the products, so the full words in this chart preserve their access paths.

The [verifier](verify_balanced_quaternion_free_basis.py) reconstructs the seven words deterministically and substitutes every named letter back into the original cotree basis to verify all 24 equalities. Its function `reconstruct$$` returns the exact signed rows. Tokens of absolute value $25+j$ denote $U_j^{\pm1}$.

## The triangles behind the seven dependencies

The undirected right Cayley graph is $K_{2,2,2,2}$, whose four parts are the antipodal pairs. In each $q_i$ the first and last letters are inverse access edges enclosing a triangle. The 24 underlying triangles are distinct. Exactly eight of the 32 triangles on the graph are missing. For each quaternion $g$, one such triangle has vertex set

$$
E_g=\{g s_0^{-1},g s_1^{-1},g s_2^{-1}\}.
$$

The two tetrahedra on that triangle have opposite apices $g,-g$. Every tetrahedron obtained by taking one vertex from each antipodal pair contains one and only one of the eight missing triangles. Pairing tetrahedra along them therefore gives eight triangular bipyramids. Each named triangle is shared by two bipyramids. These finite incidence statements follow by tracing at $g=1$ and multiplying every vertex by $g$ on the left, and are also checked independently by the verifier.

There is a based identity at each bipyramid. In cyclic order let $v_i=g s_i^{-1}$, let $l_i$ be the edge from $g$ to $v_i$, let $d_i$ be the edge from $-g$ to $v_i$, and let $a_i$ be the edge from $v_i$ to $v_{i+1}$. The upper triangle at $v_i$ reads $a_i d_{i+1}^{-1}d_i$. Put $B_i=l_i a_i l_{i+1}^{-1}$ and $D_i=l_i d_i^{-1}$. Suppress the common access path to $g$. Direct concatenation gives

$$
U_{3g+i}=B_iD_{i+1}D_i^{-1},\qquad
(U_{3g}^{-1}B_0)(U_{3g+1}^{-1}B_1)(U_{3g+2}^{-1}B_2)=1.
$$

The $B_i$ trace the three lower faces with the indicated basepoint and orientation. For instance, if all three lower loops have trivial transport, the extra face $U_{3g}U_{3g+2}U_{3g+1}$ also has trivial transport. The displayed basis certificate retains the conjugating paths that matter when the sheet permutations do not commute.
