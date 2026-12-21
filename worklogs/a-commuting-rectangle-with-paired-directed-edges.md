# A commuting rectangle with paired directed edges

Use the [four-permutation calculation](four-permutations-and-a-commutator-equation-in-the-flag-mother.md)
with rightmost-first products. Take names $(u,v)$ for $u\bmod r,v\bmod t$,
with $\pi$ advancing $u$ and $Y$ advancing $v$. Let $s,X$ be commuting
involutions on the names. For now prescribe that every orbit of
$s,X$ is a singleton or a square of four names. More generally we allow
two-name orbits with one of $s,X$ fixed pointwise. Assume $s,\pi$
and $X,Y^{-1}$ are connected plane pairs. All plane and commutator
conditions then hold. In these parameters the normalized pinned
group test can be reduced further at the critical number of squares.

## A square matrix of size $r+t-2$

Let $b$ count the squares. Define
$$
 z_{uv}=a_u+d_v,\qquad a_0=d_0=0.
$$
Take one representative $i$ of each square. Form $C$ with one row
per square by the linear forms
$$
                    z_i-z_{si}-z_{Xi}+z_{sXi}.                 \tag{1}
$$
Full rational rank of the test implies $b\ge r+t-2$. At equality,
the absolute value of each principal cofactor of the test matrix
$M$ is $\det(C)^2$. In particular trivial abelianization is
equivalent to $\det C=\pm1$.

Indeed the commuting test matrix on $n=rt$ names is
$$
               M=BB^T+(I-\pi)(I-Y)
$$
where the columns of $B$ are the four signed point masses in (1).
The other summand $L$ has rank $(r-1)(t-1)$ as a product of two
independent cyclic differences. This gives the lower bound on $b$.
Suppose $b=r+t-2$. Delete the row and column of the origin. Use as
a basis the nonzero-index row and column indicators and the point
masses at all sites with both indices nonzero. They form a
unimodular basis by reading the axes first. The indicators annihilate
$L$ from both sides. On the remaining coordinates the compression
of $L$ is the tensor product of two reduced first-difference matrices
of determinant one. In this basis with the same congruence on both
sides the reduced matrix reads
$$
       \begin{pmatrix} C^T \\ D \end{pmatrix}
       \begin{pmatrix} C&D^T\end{pmatrix}
                   +\begin{pmatrix}0&0\\0&L_0\end{pmatrix},
$$
where $L_0$ is that tensor product and $D$ records the remaining
coordinates of the transformed columns. Factoring it as a block
lower triangular matrix with diagonal blocks $C^T,I$, then a
block diagonal matrix with blocks $I,L_0$, then the transpose of
the first matrix proves the assertion, even if $C$ is singular.
The full matrix has zero row and column sums, so all the
principal cofactors agree.

The coefficient of $a_u$ records incidence with the $Y$ row,
that of $d_v$ incidence with the $\pi$ column. Equivalently take
the two $s$ pairs in a square as directed edges $i\to si$ and
$Xi\to sXi$. The row says that their differences are equal. The
matching $X$ pairs their starts and pairs their ends. This is a
constraint on a matching of directed edges, with the two plane
conditions imposed separately.

## A nonabelian test by deleting squares

There is a sufficient test at $b=r+t-2$ using only the row and
column orders. Keep one pinned row and column, those of the origin,
and ignore all sites outside squares. On a row in its forward $Y$
order, erase consecutive slots of the form $i,Xi$. On a column
in reverse $\pi$ order, erase consecutive slots of the form $i,si$.
These erasures concern only the list being used and may be iterated
cyclically. Whenever an unpinned row or column has just one site
left after erasures, remove that row or column from the list of
possible pivots and delete the whole square of that site everywhere.
The erasures may equivalently be recomputed on the live squares at
each stage. If all squares are removed, the full pinned group is trivial.

To prove this, write the commuting equations as
$$
  A_i=u_i^{-1}u_{si},\qquad B_i'=u_i^{-1}u_{\pi i},\qquad
  g_i=A_{Xi}A_i^{-1}=B_i'(B_{Yi}')^{-1}.
$$
Also put $h_i=u_i g_i u_i^{-1}$ and $D_i'=u_i u_{Yi}^{-1}$.
The second expression for $g_i$ gives
$$
               h_i=D'_{\pi i}(D'_i)^{-1}.
$$
The products of $g_i$ along forward rows and of $h_i$ along
reverse columns are therefore the identity. On a square
$g_{Xi}=g_i^{-1}$ and $h_{si}=h_i^{-1}$ by the first expression
for $g_i$. Triviality at one site propagates to all four. Outside
squares the values are automatically trivial. Thus the erasures
are valid cancellations in the ordered products, and each pivot
proves triviality of the deleted square. At the end $g_i=1$
everywhere.

Consequently $B_i'$ is constant along rows. Pin $u_{00}=1$.
Following the $\pi$ steps from each $(0,v)$ gives
$$
                   u_{uv}=p_v q_u,\qquad p_0=q_0=1.
$$
Conversely any such assignment gives $B_i'$ constant along rows.
The only remaining equations are
$$
             u_i^{-1}u_{si}=u_{Xi}^{-1}u_{sXi}                 \tag{2}
$$
once per square. This separated system is also a necessary test
without the deletion hypothesis, since all of its solutions give
solutions of the original equations.

At a row pivot the letter $q_u$ occurs just once among the
remaining equations after cancellations. Indeed a removed
pair $i,Xi$ in that row cancels a common initial or terminal
factor in (2). At a column pivot the corresponding $p_v$
occurs just once, since a removed pair $i,si$ cancels internally
in (2). Thus each pivot solves its one letter as a word in the
others, and the same cancellations ensure that this letter is
absent from all later equations. There are exactly as many pivots
as unpinned letters, so the group is trivial. All eliminations
use ordered group products.

[Checks](verify_one_rectangle.py) verify the matrix identity and
the scalar and group equations on small rectangular actions.


## A family at equality

Here are full passes with $r=t=d$ for every $d\ge10$. List a
square in the order $(i,si,Xi,sXi)$. For $j=0,\ldots,d-2$ take
$$
 Q_j=((j,j),(j+2,j),(j+1,j+3),(j+2,j+3)).
$$
Also use $D_j$, obtained by applying $(u,v)\mapsto(v+5,u)$ to
every entry of $Q_j$ and exchanging the second and third
entries. All coordinates are reduced modulo $d$. Leave other
sites fixed by both involutions. The offsets $u-v$ in $Q_j$ are
$0,2,-2,-1$ and those of $D_j$ are their reflections in $5/2$.
Thus all slots used are distinct. There are $2d-2$ squares.

The $X$ graph on rows has the path $j$ to $j+1$ from the $Q_j$,
one loop at $j+2$ from each $Q_j$, and two loops from each
$D_j$. At any row the loop of $Q$ type is unique and occupies
two positions in the cyclic interval of offsets $[-2,2]$.
The two possible loops of $D$ type occupy offsets $(5,3)$ and
$(7,6)$ in the disjoint interval $[3,7]$. They do not interlace.
Thus this is a connected plane pair. Indeed first apply the path
transpositions to form a single cycle. On each row the old cyclic
order is retained, and slots of a different row are inserted
in one gap of it since the joining edges form a tree. The loop
pairs are therefore noncrossing. For the $s$ graph on columns
the path from $D_j$ joins $j$ to $j+1$. The lone possible loop
of $D$ type per column is in $[3,7]$ and the two of $Q$ type
occupy $(0,2)$ and $(-2,-1)$. The same argument gives plane
equality.

Delete $Q_j$ in descending order using row $j+1$. Only its
single path site remains in that row after erasing the loops.
Then delete $D_j$ in descending order using column $j+1$.
This proves the full group test. For this example (1) reads
the consecutive differences of the $a$ and $d$ lists separately.
