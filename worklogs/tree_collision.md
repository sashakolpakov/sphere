# A linear comparison on ordered pairs of tree edges

Use [the tree test](one-bijection-in-the-cubic-involution-mother.md)
and products acting rightmost first. We identify a permutation with
its permutation matrix on columns. Orientations of the tree edges in
$X$ can be arbitrary. We use separate names $d_e,p_e$ for their ends
at the child and parent respectively, and identify the nonroot vertices
with their incoming edges.

Let $A$ be the $n$ by $n$ matrix whose column $e$ names the parent
of $e$ by that convention, zero if the parent is the root. Write
$F_f$ for the analogous matrix sending $e$ to $[f(e)]$.
The exponent matrix of (3), in column convention with the root
discarded, is $I+A+F_f$.

## Grouping by two cubic generators

At the given tree, cyclic lists and $I$, put
$$
 Y_f=K_f X K_f^{-1},\qquad K_f=L_fP.
$$
In the anonymous pair $(X,Y_f)$ mark the roles
$(s_e,d_e,p_e)$ on the $X$ triples and the images of these roles
under $K_f$ on the $Y_f$ triples. The marks are local roles only,
with no edge index. Use one fixed set of names for each marked
isomorphism class.

Among passing bijections the number of such classes is at most
$C^n$. Indeed the pair is transitive and the cycle equality of
the tree test makes it a connected plane permutation map. Record
an ordered spanning tree, the slots interspersed among its edge
ends, and a noncrossing matching of these slots on the contour.
The two shores and the local marks add only a bounded number of
choices per site. The argument below within one class needs no
cycle test or group test.

## The comparison

For two bijections $f,g$ in a class let $\widehat\alpha$ carry
the marked pair for $f$ to the pair for $g$. It centralizes $X$,
fixes $o$, and agrees on the three roles with a single permutation
$\alpha$ of the edges. Similarly
$\widehat\beta=K_g^{-1}\widehat\alpha K_f$ centralizes $X$ and
agrees on the three roles with a single permutation $\beta$.
Let
$$
                            E=\alpha-\beta.
$$
Then
$$
                  E+A E A^{\mathsf T}+F_g E F_f^{\mathsf T}=0.              \tag{1}
$$
If $f\ne g$ this matrix $E$ is nonzero. Every nonzero row and column
has exactly one $1$ and one $-1$. Over any field the rank of $E$
is $n-c(\beta^{-1}\alpha)$. For fixed $f$ the matrix $E$ determines
$g$.

To prove the identity let $\alpha_2,\beta_2$ be the actions on
list slots, applying the edge permutation separately to each of the
two end roles and fixing $o$. Write $P$ also for its restriction to
the list slots, and $S_f$ for the rectangular matrix with column
$e$ the unit vector of $f(e)$. In the order of the $s$ slots and
the list slots,
$$
 K_f=
 \begin{pmatrix}
  0 & S_f^{\mathsf T}P\\
  S_f & (I-S_fS_f^{\mathsf T})P
 \end{pmatrix}.
$$
Comparing the three blocks of
$K_g\widehat\beta=\widehat\alpha K_f$ gives
$$
 \begin{aligned}
 S_g\beta&=\alpha_2 S_f,\\
 S_g^{\mathsf T}P\beta_2&=\alpha S_f^{\mathsf T}P,\\
 (I-S_gS_g^{\mathsf T})P\beta_2&=\alpha_2(I-S_fS_f^{\mathsf T})P .
 \end{aligned}
$$
Thus
$$
                P\beta_2P^{-1}-\beta_2
                =\alpha_2-\beta_2+S_g E S_f^{\mathsf T}.                  \tag{2}
$$
Let $H$ send each end to the corresponding vertex, deleting the root
row, so $HP=H$. Multiplication by $H$ on the left and $H^{\mathsf T}$
on the right kills the left side. On child ends $H$ is the identity,
on parent ends it is $A$, and $H S_f=F_f$. This proves (1) over
the integers. The same argument works with the root row retained
and the child identity enlarged by a zero row.

## Recovery and an orbital constraint

Put $\delta=\beta^{-1}\alpha$. The rank assertion follows by
factoring $E=\beta(\delta-I)$. The matrix $E$ over the integers
gives $\delta$. A zero column means a fixed edge, and otherwise
the positive entry in column $e$ lies in the same row as the
negative entry of column $\delta e$. On list slots put
$$
            \delta_f=I+S_f(\delta-I)S_f^{\mathsf T}.
$$
By (2) and $S_g=\alpha_2 S_f\beta^{-1}$,
$$
                 \beta_2^{-1}P\beta_2=\delta_2\delta_f P .                 \tag{3}
$$
The map $\beta_2$ also commutes with the involution $J$ exchanging
the ends of each edge, and fixes $o$. There is at most one such
conjugator, since $\langle P,J\rangle$ is transitive by connectivity
of the tree. Thus $\delta$ gives $\beta$, then $\alpha$, then
$S_g$. For $\delta=1$ the conjugator is the identity, giving
$g=f$. Among other things this proves uniqueness within the marked
class when the linear operator in (1) is invertible over any field
for every distinct pair. Equivalently one may test for eigenvalue
$-1$ of the simultaneous parent and target operator
$A\otimes A+F_f\otimes F_g$.

Let $d=n-c(\delta)$. The factor $\delta_2\delta_f$ in (3) is a
product of $3d$ transpositions by applying a shortest word for
$\delta$ on each of its three copies. The number of cycles of $P$
is unchanged, so $d$ is even and exactly $3d/2$ steps are joins.
Starting with the vertex lists, identify all vertices joined by
these swaps. Each merger of distinct components requires a cycle
join. The child copy alone uses $d$ mergers. Consequently, after
identifying the children on every $\delta$ cycle, also identifying
the parents on that cycle and the vertices $[f(e)]$ on that cycle
can cost at most $d/2$ further mergers over the entire set of cycles.

[Checks](verify_tree_collision.py) construct the marked pair
isomorphism, verify the matrix identities and recover the other
bijection using only $f$ and $\delta$.
## A collision between two passes

Use six edges $0,\ldots,5$ with root $6$ and parent names
$(6,0,1,2,1,6)$. Use $d_i=i$, $p_i=6+i$, $o=12$ as list
slots, and let $X$ have triples $(s_i,d_i,p_i)$. Here are the
arrays in image notation.
$$
\begin{aligned}
 P&=(7,8,9,3,4,5,11,0,10,2,1,12,6),\\
 f&=(3,5,4,10,11,0),\\
 g&=(4,3,5,10,11,0),\\
 \alpha&=(0,2,1,3,5,4),\qquad
 \beta=(1,0,2,4,3,5).
\end{aligned}
$$
Both bijections use the same prescribed set. Direct multiplication
gives $K_g\widehat\beta=\widehat\alpha K_f$, so the two anonymous
cubic charts agree with both sets of roles marked. In both charts
the commutator has seven cycles.

Both group tests have the three common equations
$h_1 h_3 h_2=h_4 h_1=h_0 h_5=1$.
For $f$ the others are
$h_3 h_0=h_5 h_1 h_0=h_4 h_2 h_1=1$.
The last gives $h_2=1$, then $h_0=h_1$ and $h_5=h_0^{-1}$.
The middle equation now gives $h_1=1$.
For $g$ the others are
$h_4 h_0=h_3 h_1 h_0=h_5 h_2 h_1=1$.
Now $h_0=h_1$, then $h_2=1$ and $h_3=h_1^{-1}$.
The middle equation again gives $h_1=1$. All letters have
therefore been eliminated over arbitrary groups.
This example does separate if one marks which parents are the root.
