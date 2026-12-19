# Two plane charts for unrestricted dihedral returns

Use function composition with the rightmost factor first. Call $(A,J)$
plane if it is transitive and $c(A)+c(J)+c(AJ)=m+2$ on $m$ names,
where $c$ counts cycles. We use this terminology with $J$ an involution.
The two cyclic orders of a circuit give the same plane test since
$c(A^{-1}J)=c(AJ)$.

Let $P,L$ be any involutions, including involutions with fixed sites,
and let $F$ be a permutation. Write
$$
 R=PLP,\qquad C=RLR,\qquad A=FL,\qquad F'=AC,\qquad \sigma=RAR.
$$
Assume $(F,P)$ and $(A,C)$ are plane. In the three-bank square with
one new name on each bank, a **necessary condition** to pass is that
$(A,L)$ is plane. This is equivalent to $(F,L)$ being plane.
Subject to that condition the exact native group has $c(F)-1$
generators and $c(F')-1=c(F)-1$ relators. There is no restriction on
the order of $PL$.

Write $[i]$ for the $F$-cycle of $i$. Take a letter $u_f$ for each
$F$-cycle, setting one of them to one. Form
$$
 H_i=u_{[i]}^{-1}u_{[Pi]}u_{[LPi]}^{-1}u_{[Ri]},\qquad
 E_i=H_{Ci}H_i^{-1}.
$$
For each $F'$-cycle $(i_0,\ldots,i_{t-1})$ **except one** take the
single relator $E_{i_{t-1}}\cdots E_{i_0}$. The sewn cubic mother
action passes exactly when this presentation is trivial. All products
have the indicated order in an arbitrary group. In the [eight-site
specialization](dihedral-packets-with-one-open-return-in-the-cubic-mother.md)
$C=L$ and $F'=F$.

## Recovery of potentials on a rotation system

For use below let $(A,J)$ be plane, with $J$ an involution.
Make one vertex per $A$-cycle and one edge per $J$-pair, directed
either way. A dart $i$ points from the vertex of $i$ to the vertex
of $Ji$. Give the two darts inverse group labels, and give each fixed
dart label one. The walks read along $AJ$ are the facial walks. Labels
are differences of vertex potentials if the products along all but
one facial walk are one. The statement holds with right increments
$s_v^{-1}s_w$ and forward products, or with left increments
$s_w s_v^{-1}$ and reversed products.

Here is the combinatorial argument. Normalize an assignment along a
spanning tree of the vertices by changing the vertex potentials.
On the dual graph of $AJ$-cycles, the edges complementary to this tree
are connected. Otherwise a proper union of faces has its entire edge
boundary in the tree. The boundary is nonempty since $AJ,J$ are
transitive. Each of its vertex degrees is even by cancellation in the
facial walks, which is impossible in a forest. Cycle equality says
the number of complementary edges is precisely $c(AJ)-1$, so these
edges form a dual tree. Root it at the omitted facial walk. Each leaf
word forces its remaining edge to have label one, since that edge occurs
once in the leaf. This proves existence of the potentials. Traversing
the connected vertex graph proves uniqueness up to the common left
factor for right increments or right factor for left increments.

## The square and its necessary dual chart

The pure cubic square has permutations and native relators
$$
 K^2=yKz,\qquad x_j x_{Kj}=x_{zj}.
$$
Use the following images on the original three banks.
$$
\begin{array}{c|ccc}
 &U_i&V_i&W_i\\\hline
 K&V_i&W_{Ri}&U_{Li}\\
 z&W_{Pi}&V_{\sigma i}&U_i\\
 y&W_{Pi}&V_{Li}&U_{F^{-1}i}.
\end{array}
$$
These satisfy the square by multiplication, using $R=PLP$ and
$R^2=L^2=P^2=1$. On $U,W$ the permutation $y^{-1}z$ acts as
the identity and $F$, respectively. The orbit on these two banks
is connected by $(F,P)$, with the cycle counts $c(PF),c(P),m+c(F)$
for $y,z,y^{-1}z$. On $V$, conjugation by $R$ makes the coefficients
$C,A$, which are transitive at equality. Thus the two coefficient
orbits have total cycle sum $3m+4$.

Choose a site $h$, insert $*$ after $h$ in $F$ and fix it in $P,L$.
Construct the table on the enlarged names, and interchange the two
$z$ images of $U_*,W_*$, holding $K$ fixed and recomputing $y$.
Insertion keeps both plane equalities, inserting the new dart after
$Lh$ in $A$ and fixing it in $C$. The interchange splits one $z$-cycle
into two fixed points. In $y$ it inserts $V_*$ between $U_*$ and $W_*$,
joining the two banks. In $y^{-1}z$ it merges three previously distinct
cycles, as the two right transpositions are
$(U_*\,V_{\sigma^{-1}*})(U_*\,W_*)$. Hence the resulting coefficient
pair is connected and its cycle sum is $3(m+1)+2$.

Use letters $g_i,b_i,a_i$ for $U_i,V_i,W_i$. On the old names the
three row families are
$$
 a_i=g_i g_{Li}^{-1},\qquad b_i=g_i^{-1}a_{Pi},\qquad
 b_{\sigma i}=b_i a_{Ri}.                                      \tag{1}
$$
The new $U_*,W_*$ rows kill $b_*,g_*$, and the $V_*$ row eliminates
$a_*$. On the original names this removes the third row at $i=RLh$
and adds $b_i a_{Ri}=1$. Indeed the insertion splits that $\sigma$
arrow through the new site. This calculation uses no commutation of
$L$ with $R$.

Before adding the pin, call the group with one missing row the open
group. A common right factor $g_j=g'_j t$ leaves all $a$ unchanged
and gives $b_j=t^{-1} b'_j$. Normalizing at any one $g$ exhibits
the open group as the normalized open group freely joined to one
infinite cyclic group. The pin eliminates $t$. Thus a pass implies
the open group is infinite cyclic, generated by this common factor.
All $g_j=t,b_j=t^{-1},a_j=1$ solve all three families including the
missing row. The closed group on the original three banks must
therefore also be infinite cyclic.

For completeness put $D=K^{-2}zK$. Its orbits with $z$ give
left dependencies of the abelian exponent matrix of (1) in the native
three-bank form. For $b$ constant on $D,z$ orbits the coefficient
$e_j=b_j-b_{K^{-1}j}$ at row $j$ gives a dependency since the sum at column $j$ is
$$
 e_j+e_{K^{-1}j}-e_{z^{-1}j}=-b_{K^{-2}j}+b_{K^{-1}z^{-1}j}=0.
$$
The second subscript is taken to the first by $D$. The kernel consists
of constants on $K,z$ orbits. There is only one such orbit, since $K$
joins the two coefficient orbits. The native matrix is square. At a
pass its left kernel has dimension one over the rationals by the
closed cyclic group proved above. Hence $(z,D)$ has at most two
orbits. Both $V$ and $U\cup W$ are invariant under $z,D$ since
$D V_i=V_{Ci}$, $D U_i=W_{L\sigma i}$ and $D W_i=U_{Pi}$.
The two orbits thus both have to be connected. Moreover $zD$ is
conjugate to $y^{-1}z$ and $c(D)=c(y)$, so their total cycle sum
for $z,D,zD$ is also $3m+4$. By the permutation Euler inequality
each orbit is plane. On $V$, conjugating by $R$ gives $(A,L)$,
proving necessity. From the two plane tests on $(A,C),(A,L)$ and
$c(C)=c(L)$ we also get $c(F')=c(F)$.

## Native word elimination

Assume now the necessary chart is plane. Define $v_j=a_{Pj}g_{Rj}$.
Using $PR=LP$, equation (1) gives $b_{Rj}=v_j^{-1}$ and the third
row at $RLj$ becomes $v_{Fj}=a_j v_{Lj}$. Define
$q_j=v_j^{-1}a_j v_{Lj}$ even when the equation at $h$ is omitted.
Then $q_{Lj}=q_j^{-1}$ and at every $L$-fixed dart $q_j=1$.
Every nonroot $F$-cycle has trivial forward product because
$v_{Fj}=v_j q_j$ there.

Apply the rotation-system lemma on vertices given by the $A$-cycles
with edges $L$. The facial walks are those of $AL=F$ and therefore
there are potentials $s$ with
$q_j=s_{[j]_A}^{-1}s_{[Lj]_A}$. All facial products are trivial,
including the omitted one. This restores the open edge equation by
the other transports along its cycle. Since $[Lj]_A=[Fj]_A$, we have
$$
 v_j=u_{[j]}s_{[j]_A},\qquad
 a_j=u_{[j]}u_{[Lj]}^{-1},\qquad
 g_j=u_{[j]}w_{[j]_L}.
$$
The first equality follows by transporting around $F$. For the second
use $a_j=v_{Fj}v_{Lj}^{-1}$, and for the third use
$a_j=g_j g_{Lj}^{-1}$. The initial choice of $s$ up to a common
left factor fixes the common right ambiguity of the $u$'s, so one $u$
can be set to one.

The sole remaining equation $v_j=a_{Pj}g_{Rj}$ now reads
$$
                  s_{[j]_A}=H_j w_{[Rj]_L}.                     \tag{2}
$$
Two subscripts $[Rj]_L$ agree precisely when their darts are equal
or paired by $C=RLR$. Thus (2) is exactly the transport
$s_{[Cj]_A}=E_j s_{[j]_A}$, including identity at fixed darts.
Apply the rotation-system lemma to $(A,C)$. Its walks are the
$F'=AC$ cycles, and its left multipliers give the reversed products
in the statement. Conversely those products determine all $s$ by
multiplication along a vertex tree, up to a free common right factor.
Equation (2) then determines all $w$. The displayed substitutions
recover $g,a,b$, hence all original words, in both directions.
These are word substitutions over arbitrary groups. This last right
factor multiplies every $g$ on the right and is eliminated by the
seam pin $b_i a_{Ri}=1$. This proves the normalized presentation.

For example let $F$ be a full cycle on an even number of sites and
let $L$ pair successive sites $(0,1),(2,3),\ldots$ in its order.
Any noncrossing perfect matching $P$ in that order works. Each $P$
edge flips parity since it encloses an even number of sites, as do
$R$ and $C$. The permutation $A=FL$ has one cycle on the even sites
and fixes the odd sites. Every $C$-edge joins an odd fixed site to
the even cycle, making the incidence graph a tree. Thus all required
plane tests hold and the normalized presentation has no generators.
Taking $P$ to be the adjacent matching shifted by one gives $PL$ cycles of half the total size. The [weighted Gram form](a-weighted-gram-form-for-mixed-dihedral-orbits.md) restricts the orbits available in the general case.

[Exact square, abelianization and noncommuting solution checks](verify_unrestricted_dihedral_returns.py)
