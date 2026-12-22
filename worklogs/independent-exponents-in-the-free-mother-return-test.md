# Independent exponents in the free mother return test

Work in the free mother $F(t,b)$ with a transitive action on $n$
cosets. Write $P,K$ for the respective permutations and put
$R=PKP^{-1}$, composing rightmost first. Require
$$
             o(K,R)=1,\qquad 2c(K)+c(KR)=n+2.                       \tag{1}
$$
On **each** $P$ cycle $C$ of length $\ell_C$ choose independently
an integer $0\le r_C\le\ell_C$. Write $W_i$ for the product of
the $a$ letters along the full $P$ cycle starting at $i$.
Test triviality of
$$
 \left\langle a_i,c_i\ \middle|\
     c_i=a_{Ki}a_i^{-1},\quad c_{Pi}=a_i^{-1}c_i a_i,\quad
     W_i c_i^{r_C}=1\ (i\in C)\right\rangle .                       \tag{2}
$$
The last equation at one site of each cycle suffices by conjugation.
In particular for even length the middle exponent $\ell_C/2$
is available. There is no commutation condition on different $c$'s.

Let $D(n,w)$ count passing actions together with the exponents,
up to simultaneous relabelling, for $\sum_C r_C=w$. Then
$$
    D(n,w)\ \le\ 48 C_0^n S_{4(13n+w)},\qquad
    \sum_{w=0}^n D(n,w)\ \le\ C_1^n\lfloor n/8\rfloor! .             \tag{3}
$$
For the second inequality kill the $c$'s in (2). The positive
quotient has one generator per $K$ cycle and the products on
all $P$ cycles. Hence the [arbitrary-length bound](arbitrary-length-returns-in-the-free-mother.md)
at fixed $K,R$ applies. There are exponentially many coefficient
pairs up to relabelling by (1), and $\prod_C(1+\ell_C)\le 2^n$.

## A proof in the labelled permutation action

Use arrows $t:i\to Pi,\ b:i\to Ki$ and an auxiliary loop $c$ at
each site. Write walks in traversal order. The label on $t$ at $i$
is $a_i$. For each cycle choose bits $\epsilon_i$ on its sites
summing to $r_C$. Use five families, each time reading all cycles of
the indicated step.
$$
\begin{array}{c|l|c}
 &\text{step}&\text{numerical permutation}\\ \hline
 1& b&K\\
 2& c b&K\\
 3& t^{-1} b t\, c b&KR\\
 4& c^{-1}t c t^{-1}&1\\
 5& c^{\epsilon_i}t&P
\end{array}
$$
Each row in family 4 is just one step. For family 5 use the bit
at the current site. Total length is $13n+w$.

Call $c b$ and $t^{-1}b t$ the composite arrows. Family 1
imposes the products around the latter by conjugation. Thus (1)
and families 1 through 3 set **all** composite labels to identity
in unique based coordinates. Explicitly change coordinates along
a spanning tree of the composite arrows, fixing one site. Join
the pure and mixed circuits using each composite arrow. This
graph is connected, since successive arrows in each pure cycle
share a circuit and the mixed circuits run through both types.
Deleting the links of the tree leaves it connected. Any cut
supported there would yield a nonempty binary circulation on a
tree by adding the closed walks on one side. There remain $n+1$
links on $n+2$ circuits, hence a tree. Strip leaves to force
all remaining labels to identity. This normalization gives the same
based group as pinning an original spanning tree, since either
choice of coordinates is obtained from the other by explicit
products along tree paths.

Write $b_i$ for the original $b$ label. We have
$c_i b_i=1,\ a_i^{-1}b_i a_{Ki}=1$, which eliminate $b_i$ and
give the first equation of (2). Family 4 gives the second.
The identity $c_i a_i=a_i c_{Pi}$ carries all the $c$ powers
in family 5 to the end of its product, giving the last equation.
These operations are reversible in arbitrary groups.

## Local permutations and cost

Use the following occurrence names in the same five families.
$$
 b_p,\qquad c_l b_l,\qquad t_n^{-1} b_r t_u c_m b_m,\qquad
 c_o^{-1}t_f c_i t_g^{-1},\qquad c_w^{\epsilon}t_w .
$$
Here the subscript $i$ on the fourth word is a position name.
On the outgoing ends of $b,t,c$ use the orders
$$
              (p,r,l,m),\quad(n,u,f,w,g),\quad(l,m,i,w,o),
$$
omitting $w$ on $c$ when the bit is zero. Reverse each order
at the incoming end of its arrow. Every indicated position
occurs once there, since each intermediate position in the
walk is reached by a bijection and the extra $c$ is a loop.

Here is the local check. Write $B,A$ for the ends of $b$,
$X,Y$ for those of $t$, $C,D$ for those of $c$, outgoing first.
The turn involution pairs
$$
\begin{array}{llll}
 B_p A_p & B_l D_l & A_l C_l & X_n B_r\\
 A_r X_u & Y_u C_m & D_m B_m & A_m Y_n\\
 C_o X_f & D_o X_g & Y_f C_i & Y_g D_i .
\end{array}
$$
Add $Y_w X_w$ at bit zero and $Y_w C_w,\ D_w X_w$ at bit one.
The six end rotations and turns act transitively. Applying a turn
and then a rotation gives cycle lengths $2^2 3^6 4$ at zero and
$2^4 3^4 4^2$ at one, with superscripts denoting multiplicities.
Thus the cycle totals are $6+13+9=26+2$ and $6+14+10=28+2$.
The [signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
applies at the stated size. Marking the three arrow types, directions
and site bits recovers the full input up to simultaneous renaming.
These marks have at most $C_0^n$ choices. This proves (3).

## A smaller integral test and the role of half exponents

Let $E,F$ have as columns the indicator vectors of the cycles of
$P,K$ respectively. Put $B=F^\top E,\ D=\operatorname{diag}(r_C)$.
First require $B$ to be onto over the integers. This is necessary
from the abelianization of the positive quotient. On
$L=\ker_{\mathbb Z} B$, define a bilinear form
$$
      Q(y,x)=y^\top D x-(E y)^\top h_x,\qquad
             h_x(i)-h_x(Ki)=(E x)_i .                              \tag{4}
$$
Such $h_x$ exist integrally by summation on the $K$ cycles. Their
ambiguity by $K$ constants does not affect the form. Use any
integral basis of $L$.

**Exact test.** When $B$ is onto, (2) has trivial abelianization
if and only if $Q$ is unimodular. Moreover
$$
             Q(y,x)+Q(x,y)=\sum_C (2r_C-\ell_C)y_C x_C.             \tag{5}
$$
In particular at half exponents throughout, the remaining matrix
is alternating. Its size $c(P)-c(K)$ must be even, and a pass
requires its Pfaffian to be a unit.

To prove the test use additive labels in any abelian group.
The $c$ labels are $E x$ for one label per cycle. The first
relations give $B x=0$ and $a=-h_x+F z$ for a free choice $z$
on the $K$ cycles. Take $h_x$ by summation with zero initial values.
The last relations become
$$
                     B^\top z+D x-E^\top h_x=0 .
$$
Since $B$ is onto, it has an integral right inverse. The basis
of $L$ together with the corresponding section of the standard
basis is an integral basis of the cycle lattice. In these
coordinates $B x=0$ uses just the $L$ coordinates over any
abelian group. Evaluating the last equations against the section
determines $z$ uniquely and evaluating against $L$ gives $Q$.
A nonunit determinant, including zero, gives a nonzero solution
over some prime field. A unit determinant forces identity over
every abelian group. Finally with $A h(i)=h(i)-h(Ki)$ we have
$A^\top A=A+A^\top$. Substituting $E x=A h_x$ and $E y=A h_y$
gives (5).

[Verification of the occurrence orders, presentation and integral test](verify_independent_return_exponents.py)
