# One primitive slope per pair in the cubic mother

Permutations compose rightmost first. Word products follow the order of traversal.
Let $T$ have only even cycles on $m>0$ sites, and write
$$
 D=T^2,\qquad S=KT^{-1},\qquad Y=(SD)^{-1},\qquad Z=S^{-1}.
$$
Require $\langle S,D\rangle$ transitive with $c(S)+c(D)+c(SD)=m+2$.
Equivalently start with a transitive plane $Y,Z$, take an even-cycle
square root $T$ of $ZY^{-1}$ and put $K=Z^{-1}T$. There is no restriction on
the cycle lengths of $K$.

On each $T$ cycle choose a parity independently. Pair each even $i$ with
$Ti$ by an involution $A$. For each such pair choose any integer $b_i$,
and put $b_j=0$ on odd sites. Write
$$
 t_C=1+\sum_{j\in C} b_j
$$
for each $K$ cycle $C$. In particular $t_C$ is independently adjustable
on each row containing at least one even site.

**Pair test.** Take one letter $\xi_i$ per site and abbreviate
$U_i=\xi_i\xi_{Ti}$. The group has exactly the relations
$$
 U_{Ki}=\xi_{Ti}\xi_i\quad(\text{all sites}),\qquad
 \prod_{i\in C}\xi_i=U_j^{t_C}\quad(\text{one start }j\text{ of each }K
 \text{ cycle }C).                                                     \tag{1}
$$
The number of simultaneous classes, including these parity and slope
choices, of trivial-group inputs with $\sum_i|b_i|\le w$ is bounded by
$$
                 C_0^{m+w}\sum_{j\le45m+3w}S_{4j}.
$$
For fixed $Y,Z$ the extra price of named inputs is at most $m$ by transitivity.

The **alternating quotient** of (1) has one letter per $T$ cycle, used
positively at its even sites and inversely at its odd sites. Its only
relations are the $K$ cycle products. It is the quotient by all $U_i$.
When **either $S$ or $SD$ is full**, triviality of this simpler group is
necessary and sufficient for some choice of slopes to pass. It suffices to put
$$
                 \sum_i b_i=1+m/2-c(K)                                \tag{2}
$$
by concentrating this sum at a single even site and leaving all others zero. More generally we derive an
exact presentation on the cycles of $S,D,DS$ and a determinant formula.

## From return replacements to (1)

Write $U_i$ temporarily for the cyclic $K$ product of the $x$ letters
starting at $i$. Use auxiliary letters $d_i$ and impose
$$
 d_{Ti}=x_{Ti} U_i^{-1} x_i,\qquad d_{Ai}=x_i^{-1}d_i x_i,\qquad
 d_i^{1-b_i}(x_i x_{Ti})^{b_i}=1\quad(i\text{ even in the last row}).
                                                                         \tag{3}
$$
The slope $(1-b_i,b_i)$ is primitive, including when $b_i$ is negative.

For triples this is exactly the [independent return replacement](independent-return-replacements-in-the-cubic-mother.md)
with $P=A$ and $H=AK^{-1}$. Indeed $ZK=T$, $YK=T^{-1}$,
$K^2=YKZ$, and substituting $j=Ki$ in $d_{Zj}x_j x_{Kj}=x_{Zj}$
gives the first row of (3). The permutation $T^{-1}A$ is the identity
on even slots and $T^{-2}$ on odd slots, hence lies on a shortest
transposition path from $1$ to $T^{-2}$. This is the required geodesic.

For arbitrary $K$ use the padding and splitting from the
[cycle-incidence transfer](cycle-incidence-for-square-roots-in-the-cubic-mother.md).
Keep all old pairs, slopes and $T$ arrows. On added sites use $P=T$.
An inserted singleton fixed by $T$ has slope $(0,1)$, forcing its $x$ to
be one and leaving the first row to define its $d$. In a split
$(B,C)\mapsto(B,p),(C,r)$ put $T(p)=r,T(r)=p$ and take slope $(1,0)$.
Then $d_p=d_r=1$ and the first rows at $p,r$ give
$x_r=\prod_B x,\ x_p=\prod_C x$. Substitution restores every old
cyclic product at its old start. The second and third rows on old
sites are unchanged. Each added site subdivides an arrow in each of
$S,SD$ and adds a fixed point of $D$, preserving the coefficient
hypotheses. The geodesic condition holds on the added orbits as well.

There are at most $3m$ sites after expansion, with vector cost in the
replacement theorem at most $m/2+3w+2m$. Thus $14\cdot 3m+m/2+3w+2m$
is below $45m+3w$. Mark old sites, pads and split sites. Crossing a
split pair before resuming the $K$ successor reconstructs the old
cycles after deleting pads. Keep the parity marks too, at exponential
cost. This recovers everything required for the stated bound.

For even $i$ the two transports between $i,Ti$ say that $d_i$ commutes
with $x_i x_{Ti}$. The first row and transport give
$d_i=x_i x_{Ti} U_i^{-1}$. Thus $d_i$ commutes with $U_i$ and the
slope gives $d_i=U_i^{-b_i}$. Define
$$
                 \xi_j=U_j^{b_j}x_j .
$$
Then $\xi_i\xi_{Ti}=U_i$ on even sites. The first row at $Ti$ reads
$d_{Di}=x_{Di}U_{Ti}^{-1}x_{Ti}$, giving
$\xi_{Ti}\xi_{Di}=U_{Ti}$ too. Cyclic products give
$U_{Kj}=x_j^{-1}U_j x_j=\xi_j^{-1}U_j\xi_j$. Moving the powers of
$U$ to the front of each product of $x$ gives the second row of (1).

Conversely start with (1), put $x_j=U_j^{-b_j}\xi_j$, and define $d_i$
on even sites as above and $d_{Ti}=x_i^{-1}d_i x_i$. The transport of
$U$ and the row at one start imply precisely the cyclic $x$ products
at all starts. Since $x_i x_{Ti}=U_i^{1-b_i}$, the reversed
$d$ transport and the slope hold. Both first rows follow from the two
pair products just derived. These constructions are inverse in every group.

## Integrating the extra relations

There is a second exact presentation of (1). Use $c_i$ constant on
$D$ cycles, $e_i$ constant on $S$ cycles and $\ell_i$ constant on $DS$
cycles. Fix one $\ell$ to one. Impose
$$
 e_i=c_{Ti}\ell_{Ti}c_i,\qquad
 \xi_i=e_i c_i^{-1},\qquad U_i=\xi_i\xi_{Ti},                           \tag{4}
$$
and the $K$ products in (1). The last two expressions in (4) are
definitions. In particular the first constraints in (4) must be
included when testing the $K$ products.

To prove this, put $h_i=\xi_{T^{-1}i}$. Then the first relations in
(1) give
$$
          U_{Si}=h_{Ti}h_i,\qquad U_i=h_{Ti}h_{Di},\qquad
          h_i^{-1}h_{Di}=U_{Si}^{-1}U_i.                               \tag{5}
$$
The common differences in (5) telescope on cycles of $D$ and $S^{-1}$.
They are exactly $\ell_i^{-1}\ell_{Di}$ for a unique normalized
$\ell$ constant on $DS$ cycles.

Here is a direct group proof of this integration step. Make a graph with vertices the $DS$
cycles and directed edge $i$ from $[i]$ to $[Di]=[S^{-1}i]$.
The endpoint equality uses $DS(S^{-1}i)=Di$.
It is connected since $DS,D$ are transitive together. It has two
families of closed walks given by $D$ and $S^{-1}$, both traversing
every edge once in aggregate. Choose a spanning tree, integrate the
differences along it and divide out the resulting vertex potentials.
Explicitly replace the common difference $a_i=h_i^{-1}h_{Di}$ by $\ell_i a_i\ell_{Di}^{-1}$.
All tree edges now have identity labels and every walk product is
still one.

The graph on the walks, with each surviving edge $i$ joining its $D$
and $S^{-1}$ walks, is a tree. Indeed the full graph on walks is
connected. A cut supported only on the discarded edges would be a
nonempty binary cycle in the chosen spanning tree, by summing the
closed walks on one shore modulo two. This proves connectivity after
discarding. The remaining number of edges is
$m-c(SD)+1=c(S)+c(D)-1$. Successively removing leaves proves every
remaining label is one, as required. Uniqueness follows from the first
tree.

Now $h_i=c_i\ell_i$ with $c_i$ constant on $D$, and
$U_{Si}=e_i\ell_i$ with $e_i$ constant on $S$, by (5).
Consequently $e_i=h_{Ti}c_i=c_{Ti}\ell_{Ti}c_i$, giving (4).
Conversely (4) gives $h_i=c_i\ell_i$ and
$U_i=e_i\ell_{Di}$, since $c_{Di}=c_i$.
Thus $U_{Si}=e_i\ell_i=h_{Ti}h_i$, recovering the first relations
in (1). This also checks the order of every factor.

If $S$ is full then $\xi_i=e_i c_i^{-1}$ is $D$-constant.
If $SD$ is full then so is its conjugate $DS$, so $\ell_i=1$ and $h_i$ is $D$-constant, again
making $\xi$ $D$-constant. In either case (5) gives $U_{Si}=U_i$
and also $U_{Di}=U_i$. Transitivity now gives a single element $U$
and the transports make it central. Conversely a common central $U$
and $\xi_{Ti}=\xi_i^{-1}U$ suffice for the transport part of (1).

If the alternating quotient is trivial, the group therefore equals
its central cyclic subgroup generated by $U$. In this abelian group
multiply all $K$ products. Each pair of consecutive even and odd
slots contributes $U$, so
$$
                  U^{m/2}=U^{c(K)+\sum b_i}.
$$
Choice (2) kills $U$. Necessity holds without fullness by setting
every $U_i=1$ in (1).

## Exact integral determinant

Let $q=c(K)$ and $k=c(T)$. Make the $q$ by $k$ signed incidence
matrix $L$ by adding $+1$ at every even slot and $-1$ at every odd
slot, with row its $K$ cycle and column its $T$ cycle. In the
abelianization of (3) omit one redundant $d$ transport per pair,
obtaining a square relation matrix $M$. If $L$ lacks full column
rank then $\det M=0$. Otherwise let $I$ be the index of the columns
of $L$ in their saturated lattice and let $H$ have columns an
integral lattice basis of $\ker L^\top$. Then
$$
 |\det M|=I^2\left|\det\!\left(
   H^\top\operatorname{diag}_C(t_C-|C|/2)H\right)\right| .             \tag{6}
$$
The matrix inside the determinant is integral including when $K$
has odd cycles.

Use additive notation and introduce one variable $u_C$ for each
cyclic $x$ sum, writing $u_i$ for its value at a site. These definitions
use unit pivots. The even transport, first row and slope eliminate
both $d$ values in a pair by integer unit pivots, leaving exactly
$$
 \xi_i+\xi_{Ti}=u_i\quad(\text{all }i),\qquad
 \sum_{i\in C}\xi_i=t_Cu_C,\qquad \xi_i=x_i+b_i u_i .
$$
Indeed after equating the two $d$ values the even first row gives
$d_i=x_i+x_{Ti}-u_i$ and substitution into the slope has coefficient
one on $x_i+x_{Ti}$. The odd first row gives the other recurrence.

Choose a free starting $\xi$ on each $T$ cycle at an even site.
Solving forward gives one closing condition per cycle, namely
$L^\top u=0$. The free starts enter the $K$ sums via $L$.
Thus the residual square matrix is
$$
                     \begin{pmatrix}0&L^\top\\L&R\end{pmatrix}.
$$
For full column rank choose an integral unimodular matrix $G$
with $GL$ equal to an invertible $k$ by $k$ block followed by zero
rows and the final rows of $G$ equal to $H^\top$. This is possible
since the kernel is saturated. The upper block has absolute
determinant $I$. Applying $G$ on the row side and $G^\top$ on
the column side of the last $q$ coordinates, then expanding along
the first $k$ rows and columns, leaves $I^2|\det(H^\top R H)|$.

For $u,v$ in the kernel take solutions of the recurrence, with
free starts zero for definiteness. The pairing
$\sum_i\xi_i(u)v_i$ is independent of the starts. On the diagonal it is
$\frac12\sum_i u_i^2$, by squaring $\xi_i+\xi_{Ti}=u_i$ and summing.
It is symmetric, as follows. Package both solutions as two-vectors,
using $\wedge$ for their two by two determinant. The additive
integration above applies to the recurrence alone, since $u$ is
$K$-constant. Thus $h_i=c_i+\ell_i$, $u_{Si}=e_i+\ell_i$, giving
$$
 \sum_i (h_i\wedge h_{Di}+u_i\wedge u_{Si})
 =\sum_i(\ell_i\wedge\ell_{S^{-1}i}+\ell_i\wedge\ell_{Si})=0 .
$$
Here the mixed terms vanish by cycle constancy of $c,e$ and
$\ell_{Di}=\ell_{S^{-1}i}$. On substituting $h_i=\xi_{T^{-1}i}$,
$u_i=\xi_i+\xi_{Ti}$ and $u_{Si}=\xi_i+\xi_{T^{-1}i}$, the left
side is $-2\sum_i \xi_i\wedge u_i$. This proves symmetry.
Polarizing therefore gives
$$
             \sum_i\xi_i(u)v_i=\frac12\sum_C |C|u_Cv_C .
$$
Subtracting the $t_C u_C$ terms proves (6), including integrality.

In particular a pass needs primitive independent columns.
Also
$$
 1\le\dim_{\mathbb Q}\ker L^\top\le\min(c(S),c(SD)).
$$
The constant vector is in the kernel. For the upper bound, integrate
the zero-start solutions linearly and record $e$ modulo constants.
If $e$ is constant then $\xi$ is $D$-constant, hence $u$ is constant
by the same transitivity argument as above. This costs at most
$c(S)-1$ coordinates plus one. Recording $\ell$ modulo constants
gives the other bound. In particular when either permutation is
full and $L$ has full column rank, one has $q=k+1$, and (6)
becomes $I^2|q+\sum_i b_i-m/2|$.

[Independent checks of the group substitutions, expansion, integration and determinant](verify_local_pair_slopes.py)
