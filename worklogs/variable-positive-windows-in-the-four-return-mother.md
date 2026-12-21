# Variable positive windows in the four-return mother

Compose permutations rightmost first. Give a full permutation $T$ and
any permutation $H$ on $m\ge 1$ names. Choose positive integers $b_i$
constant on each $H$ cycle. In a permutation power, $b$ denotes the
function $i\mapsto b_i$, so $H^{b-1}i=H^{b_i-1}i$. Require
$$
                   Q=H T^{-1}H^{b-1}\le T,
$$
using prefix order in transposition length. Take the group with one
generator $r_i$ per name and the relations
$$
                  r_{Ti}\ r_{H^{b_i-1}i}\cdots r_{Hi}=1.       \tag{1}
$$
A window of length one means just $r_{Ti}=1$. Arbitrarily many
turns around the same $H$ cycle are allowed.

Write $n=\sum_i b_i$. For each fixed $d\ge1$, the number of
simultaneous classes of such inputs of cost $n$ whose group has order
$d$ is at most
$$
                           C_d^n S_{24nd},
$$
where $S_N$ counts unmarked spheres. In particular any bounded-order
family with unbounded logarithmic rate per $n$ suffices for the lower
bound. The last section gives a restriction for involutive $Q$ and
windows reaching halfway around each $H$ cycle.

## From the two hubs

Use the [two-hub test](two-hub-rotations-in-the-four-return-mother.md).
On $n$ slots $(i,j)$ with $0\le j<b_i$ take $S$ to be the full cycle
in $T$ order of blocks, increasing $j$ within each block. Let $F_0$
rotate each block forwards and put
$$
\begin{aligned}
 G=\gamma&=S, & F&=S F_0 S^{-1}, & v&=F_0 S^{-1},\\
 P(i,j)&=(H^{-1}i,j), & u&=S^2 F_0^{-1}P, &
 \tau&=u S^{-1},\qquad L=S^{-1}u S^{-1}.
\end{aligned}
$$
Here $P$ commutes with $F_0$, so $L$ commutes with $F$. Also $v$
acts as $T^{-1}$ on the starts $(i,0)$ and fixes every other slot.
This proves both plane conditions because $S$ is full and
$c(F)+c(S)+c(v)=m+1+(n-m+1)=n+2$.

Write $h=T H^{-1}$. From $(i,0)$ the $u$ step goes one step of $S$
after the start of block $hi$. In a block $i$ of size at least two,
slots $1,\ldots,b_i-2$ go by $H^{-1}$ to the next higher slot and
the last goes to the start of $hi$. Thus every cycle meets a start.
The first return to starts is
$$
                U=h H^{2-b} h,\qquad U^{-1}T=Q .
$$
Indeed a step from the start of $i$ first encounters block $hi$.
If its size is one, the step already arrives at the start of $T hi$,
as given by $h H=T$. Otherwise the route takes $b_{hi}-2$ steps
advancing within blocks and one last step to a start.
In the hub notation $p=1$ and $q=uv$. Thus $c(u)=c(U)$ and
$c(q)=c(U T^{-1})=c(Q)$. The last cycle equality in the hub test is
exactly $c(U)+c(Q)=m+1$, equivalent to $Q\le T$, also to $U\le T$.

## Group elimination

On all slots put $z_j=A_j A_{S^{-1}j}^{-1}$. With one $A$ pinned
these differences parametrize the $A$ precisely subject to the product
of $z$ being one in reverse $S$ order. In the hub equations
$D_j=A_j B_j^{-1}$, the first family $D_{\gamma j}=A_{Gj} A_j^{-1}$
forces $D_j=z_j$ and $B_j=A_{S^{-1}j}$. The second family
$D_{\tau j}=B_j B_{F^{-1}j}^{-1}$ at $Sj$ therefore reads
$$
                       z_{u j}=A_j A_{F_0^{-1}j}^{-1}.
$$
Thus $z_{u j}=z_j$ except at starts. Define $y_i=r_{hi}=z_{u(i,0)}$.
The remaining equalities along each path from one start to the next
give exactly
$$
         z_{(i,j)}=r_{H^{j-1}i}\quad(j>0),\qquad
         z_{(i,0)}=y_{U^{-1}i}.
$$
At a start the remaining equation is
$$
                   y_i z_{(i,b_i-1)}\cdots z_{(i,1)}=1,
$$
including the empty suffix when $b_i=1$. This is (1) at $H^{-1}i$.

Conversely these substitutions recover all the $z$ from (1). To see
that the reverse $S$ product is one, the reverse product on block $i$
is $y_i^{-1} y_{U^{-1}i}$. Multiply these in reverse $T$ order.
Since $U\le T$, its cycles are noncrossing and follow $T$ on their
supports. Delete an interval cycle of this partition. Its factors
cancel by telescoping. Continue after skipping the deleted positions.
This verifies the global equation, and integrating $A$ then recovers
$B$ uniquely. Hence (1) presents exactly the pinned group.

## Cost and recovery

Use the two-hub transfer directly when $d=1$. For arbitrary fixed $d$
use the same [finite-quotient step as for order two](parallel-packets-and-directed-cacti-in-the-two-hub-action.md#the-transfer-for-an-order-two-group).
Only the vanishing of rational characters of the pinned group is
needed for all four transitivity arguments there. It holds for every
finite group. The square integration therefore gives the group (1)
as the stabilizer modulo the based returns. The original index is
$24n$. Within that stabilizer the based returns generate a normal
subgroup of index $d$. On its cosets the lengths of returns are
unchanged and their conjugations using all $d$ access sheets generate
the subgroup itself. This gives the sphere count at $24nd$. From a
representative of the lifted action the old action is recovered by
marking one block of size $d$ and taking all its translates, at most
$(24nd)^d$ choices. The bounded colour readings and the hub role
markings cost at most exponential in $n$ as in the two-hub transfer.
Finally mark the starts by a bitmap. This recovers $T,b$ along $S$
and then $H$ via $P=F_0 S^{-2}u$. This proves the count, also when
$m$ varies.

## An obstruction for paired half turns

Suppose every $H$ cycle has even length $2(b_i-1)$ and $Q$ is
involutive. Write $J=H^{b-1}$, $W=QJQ$, $r=c(H)$, and let $o$ be
the joint orbit count of $W,H$. For $m=2k$ put
$$
                   2g=k-r+2o-c(WH)\ge0
$$
by the cycle inequality. Since $T=JQH$ and $U=JQHQ$,
$$
                c(WH)=c(U)=|Q|+1,\qquad |Q|=k-s,\qquad
                s=r+1-2o+2g.
$$

Both $J,W$ are fixed-point-free involutions. On their alternating
circuits $Q$ exchanges the two colours, pairing up some $a$ pairs
of circuits. On a circuit sent to itself it acts by a reflection
fixing two slots or by a half turn fixing none. Indeed number the
slots cyclically so $J$ joins even indices to their successors and
$W$ joins odd ones to their successors. Colour exchange requires a
translation by an odd number of steps or a reflection $t\mapsto\alpha-t$
with $\alpha$ even. This description includes the two slots of a pair
of parallel edges. Exactly $s$ circuits are reflected since $Q$ has
$2s$ fixed slots.

**The rational nullity of (1) is at least $a-o+1$.** In particular,
finite abelianization forces the $a$ paired circuits to join the $o$
components in a tree.

Take values $d_i$ alternating on each $J,W$ circuit and invariant
under $Q$. The dimension is $a+s$. The sum on each $H$ cycle is zero by
$J$ antisymmetry. One can integrate
$$
                  f_i-f_{H i}=d_i=f_i-f_{W i}
$$
at a cost of at most $2g$ linear conditions, gaining $o$ free constants.
Indeed the space of $W$-antisymmetric lists with zero sums on $H$
cycles has dimension $k-r+o$ by the incidence rank on $H$ vertices with
$W$ edges. Every $f$ constant on $HW$ cycles produces such a list as
$f_i-f_{W i}=f_i-f_{H i}$. The kernel consists of joint constants, so
the image has dimension $c(WH)-o$. The codimension is $2g$.

Put $x_i=r_{Ji}$ in additive notation. With $j=H i$, (1) becomes
$$
                   x_{Qj}+\sum_{t=1}^{b_j-1}x_{H^{-t}j}=0 .
$$
Take $x_i=f_{Q i}$. Comparing at $j$ and $H j$, the difference of
the left sides is
$$
             f_{H j}-f_j+x_j-x_{J j}
               =-d_j+f_{Q j}-f_{W Q j}=0 .
$$
Thus only $r$ scalar conditions remain. The map from $f$ to $x$ is
injective, leaving at least $a+s-2g+o-r=a-o+1$ dimensions.
Finally $Q,H$ generate transitively since $T=J Q H$ is full. Self
circuits do not connect different components, and each pair joins
at most two. Thus $a\ge o-1$, proving the tree assertion.

[Checks of the two-hub construction, word orders and half turns](verify_positive_periodic_hubs.py)
