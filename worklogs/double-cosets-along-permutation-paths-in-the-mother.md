# Double cosets along permutation paths in the mother

Use the free mother $F(t,p,q)$, with first returns of $t,p,q,pt,qt,qp^{-1}$.
The following path test gives both a counting inequality and a way to
compose group calculations. It permits arbitrary jumps. Some long
subsequences of switches cost just one jump.

Fix the numerical long cycle $H$ on $n$ names. Products act rightmost
first. Write $W(K;x)=1$ for the positive cycle words in forward $K$
order with letter $x_i$ at $i$. Use the difference convention
$$
\begin{split}
 2g(A)&=n+1-c(A)-c(HA),\\
 2p(A,B)&=n+2o(A,B)-c(A)-c(B)-c(B^{-1}A),
\end{split}
$$
where $c$ counts cycles and $o$ counts joint orbits. Both quantities
are nonnegative by the permutation Euler inequality. Call a pair
plane when $p=0$.

## A path of arbitrary permutations

Choose $k\ge1$ and a numbered path $A_0,\ldots,A_k$ with only
$g(A_0)=g(A_k)=0$ prescribed. At each state $A$ use a fresh list of
letters $x$ and impose
$$
                      W(A;x)=W(HA;x)=1.                       \tag{1}
$$
For each jump $A\to B$ with consecutive lists $x,y$ impose
$$
               W(B^{-1}A; y_i^{-1}x_i)=1.                     \tag{2}
$$
Define $Q$ by (1) and (2) over ordinary groups. The endpoint letters
are automatically one. The number of paths with $Q=1$ satisfies
$$
       \#\{\text{passing paths}\}\le48M S_{2M},
                  \qquad M=(4k+6)n.                           \tag{3}
$$
There is no factorial loss for naming the path. For instance, at
$k=2$ the test at the sole internal state $A$ gives precisely the
[four positive lists](four-positive-lists-and-their-transpose-in-the-mother.md)
on $A,HA,A_0^{-1}A,A_2^{-1}A$. The two inverse endpoints range
independently over the prefixes of $H$.

For a jump with two plane pairs $(A,B),(HA,HB)$, **insert or omit
any path of minimum transposition length between these endpoints**.
The presentation group is unchanged, with all original state letters
preserved. The length charged in (3) can use the shorter path if one
counts the retained states. The omitted transposition orders are
not counted as additional inputs.

## An additive bound without any local assumptions

Over each field, (1) alone has dimension $2g(A)$ at $A$. Indeed
the bipartite incidence graph on the cycles of $A,HA$ with edges
the names is connected since $(HA)A^{-1}=H$. Up to signs (1) gives
the vertex incidence rows. At $g=0$ this graph is a tree, so leaf
elimination works over arbitrary groups as claimed at the endpoints.

For a jump put
$$
     T=B^{-1}A,\qquad u=o(A,B),\qquad v=o(HA,HB).
$$
Every joint orbit on either side is a union of $T$ cycles. The sum
of (2) on such an orbit already vanishes by (1). These dependencies
have dimension $u+v-1$ since the two orbit partitions together are
connected. Thus the number of additional independent rows is at most
$$
       c(T)-u-v+1=g(A)+g(B)-p(A,B)-p(HA,HB).                   \tag{4}
$$
Sum over the path. The dimensions from (1) cancel the $g$ terms
because the endpoints have $g=0$. This proves
$$
     \dim\operatorname{Hom}(Q,\mathbb F^+)
            \ \ge\ \sum_{A\to B}\big(p(A,B)+p(HA,HB)\big).      \tag{5}
$$
In particular both pairs at **every** jump must be plane on a pass.

## The group and the action

For plane $(A,B)$, the three conditions $W(A;x)=W(B;y)=1$ and
(2) are equivalent to a single potential
$$
              x_i=f_i^{-1}f_{Ai},\qquad y_i=f_i^{-1}f_{Bi}.
                                                                  \tag{6}
$$
Indeed the mixed return follows $A$ then $B^{-1}$ with step label
$x_i y_{Ti}^{-1}$. Its product is (2) up to cyclic shift. Apply
[plane integration](dual-equations-for-the-commuting-registers.md#fixing-the-two-permutations)
on each orbit, taking the inverse of the second move when using
the product convention. One initial value per orbit makes $f$
unique. Equally, the pair $HA,HB$ uses the very same (2).

For (3) use the [chain construction](simultaneous-chain-returns-in-the-mother.md)
with $d=k+2$ and $R_t=A_{t-1}$ for $1\le t<d$. Put
$$
 P_{2j}=H^j R_{2j} H^{-j},\qquad
 P_{2j+1}=H^j R_{2j+1}^{-1} H^{-j-1},\qquad P_d=1,
$$
where the first two formulas apply only below $d$. Write
$k_{t,i}=h_{t,i}^{-1} h_{t,P_ti}$ in the chain.
Use as the state letters at $R_t$ the lists
$$
       x_i=k_{2j,H^j i}\quad(t=2j),\qquad
       x_i=k_{2j+1,H^{j+1}R_{2j+1} i}^{-1}\quad(t=2j+1).
$$
At even layer $t=2j$ between two states the earlier and later lists
are precisely the differences of $h_{t,H^j i}$ along $R_{t-1},R_t$.
At odd layer $t=2j+1$ they are its differences along
$HR_{t-1},HR_t$. This follows by using the chain equation for
$k_{t-1}$ and reversing the arrow in the odd state. The chain plane
tests at these layers are the respective pair equalities in (5)
after conjugation. The first layer uses $g(R_1)=0$ and sets its
list to one. At the last layer one permutation is the identity
and the other gives the remaining cycle products of the last list.

Consequently by (6) each internal layer between two states imposes
just (2) and one cycle family on each incident state. Every state
receives both families of (1), counting the endpoint conditions.
The chain bases fix the initial values in (6) uniquely. These
substitutions in both directions give the same group. The fixed
numbered right turn graph of the chain recovers $P_t$ from one
marked slot, and the formulas recover $R_t$. This proves (3) by
the chain bound. The same reasoning applies when $|Q|=e<\infty$,
since rational rank zero suffices in (5). The bound is then
$48M\binom{Me-1}{e-1}S_{2Me}$.

## A test on partitions with a composition rule

Assume both plane equalities per jump. For an arbitrary target
group $K$ let $V(A)$ be the subgroup of $K^n$ constant on cycles
of $A$, and $V(A,B)$ its joint-orbit version. Use the following
pointed sets of double cosets, with the identity as basepoint.
$$
\begin{split}
  D_A &= V(A)\backslash K^n / V(HA),\\
  D_{AB} &= V(A,B)\backslash V(B^{-1}A) / V(HA,HB).
\end{split}                                                     \tag{7}
$$
Each jump has natural maps from $D_{AB}$ to both $D_A,D_B$ by
sending a representative to itself. The two endpoint state sets
are singletons. The sets $D_A,D_{AB}$ have free coordinates in
$K^{2g(A)},K^{g(A)+g(B)}$ respectively **up to simultaneous
conjugacy**. To see this, take the bipartite incidence graphs in the
proof of (4) with edges given by names or by $T$ cycles, respectively.
Normalize the labels to one on a spanning tree. The only remaining
change is common conjugation.

Choose one element of $D_{AB}$ for every jump. Require the two images
at every internal state to agree. Then
$$
 Q=1 \quad\Longleftrightarrow\quad
 \text{only the identity choices work for every group }K.        \tag{8}
$$
In particular a whole subpath with any endpoints can be tested by
retaining the attainable pairs of boundary elements, with a separate
flag for whether a nonidentity jump occurred. Composition uses
ordinary relational composition and the logical OR of the flags.
After the plane checks the partitions alone suffice.

Indeed, a solution of (1),(2) gives potentials $f,g$ for each jump
by (6) on both pairs. Then
$$
  s_i=f_i g_i^{-1}=f_{Ai} g_{HAi}^{-1}=f_{Bi}g_{HBi}^{-1}.       \tag{9}
$$
Thus $s\in V(T)$ since $BT=A$. Changing the initial values acts by
the two subgroups in (7). At an internal state the shared list
forces the two $f$ potentials to differ by a left factor in $V(A)$,
and the two $g$ potentials by one in $V(HA)$, giving the agreement.

Conversely at the initial state, factor the first $s$ as $fg^{-1}$
with $f\in V(A)$ and $g\in V(HA)$ by its incidence tree. This gives
the first equality in (9). Constancy under $T$ gives the other
equality, so the $B$ differences of $f$ and the $HB$ differences
of $g$ agree. At $B$, the next representative has form $l s r^{-1}$
with $l\in V(B), r\in V(HB)$. Use $lf,rg$ as the new potentials.
The differences at $B$ are unchanged, and (9) propagates again.
This constructs all required state lists.

If a jump class is the identity we can normalize to $f=g$. Equality
of the two expressions for $x_i$ then gives $f_{Ai}=f_{HAi}$, so
$f$ is constant and both lists are trivial. Conversely two trivial
lists give the identity class directly by (6). This proves (8)
by taking the universal target $Q$ as needed.

## Minimum transposition paths

Suppose both endpoint pairs of a jump are plane. Insert $C$ with
$$
 |C^{-1}A|+|B^{-1}C|=|B^{-1}A|,\qquad |P|=n-c(P).
$$
All subpairs are plane as well. For instance expand a shortest
path into single transpositions from $A$ to $B$. For the prefix
ending at $C$, the quantity
$$
       n+2o(A,C)-c(A)-c(C)-c(C^{-1}A)
$$
never decreases. The last cycle count drops by one each step, and
a drop in orbit count requires a join of two $C$ cycles. The
quantity starts and ends at zero. Use the reversed path for $B,C$,
and left multiplication by $H$ for the second pair.

Take $a=C^{-1}A$, $b=B^{-1}C$. The incidence graph of their cycles
is a forest with one tree per $ba$ cycle. Indeed
$c(a)+c(b)=n+c(ba)$ and the number of joint orbits is at most
$c(ba)$, forcing equality by the elementary vertex-edge bound.
For each proposed intermediate list $z$ put
$$
                u_i=z_i^{-1}x_i,\quad v_i=y_i^{-1}z_i,
                        \quad d_i=y_i^{-1}x_i=v_i u_i .
$$
The two new mixed systems are $W(a;u)=W(b;v)=1$. They have a unique
solution exactly when $W(ba;d)=1$. Remove a leaf edge $i$ of a
nonsingleton tree as follows.

* If $b$ fixes $i$, then $v_i=1$, $u_i=d_i$. Multiply
  $d_{a^{-1}i}$ on the right by $d_i$ and delete $i$.
* If $a$ fixes $i$, then $u_i=1$, $v_i=d_i$. Multiply
  $d_{bi}$ on the left by $d_i$ and delete $i$.

These are reversible, absorbing $u_i$ into its predecessor or $v_i$
into its successor. In the first case $a^{-1}i$ precedes $i$ in
$ba$, and in the second $bi$ follows it. Both updates therefore
preserve the stated word in first-return order. At the last edge
one needs $d_i=1$.

It remains to verify both new state word families. Given an endpoint
solution choose $f,g$ by (6). With $s$ as in (9), the function
$j\mapsto f_jg_{Hj}^{-1}=s_{B^{-1}j}$ has value $s_i$ at $j=Ci$
because $b$ preserves every $ba$ cycle. Therefore
$$
             z_i=f_i^{-1}f_{Ci}=g_i^{-1}g_{HCi}
$$
satisfies (1) and both mixed systems. By uniqueness it is the list
just obtained by leaf elimination. This proves a reversible change
of presentation, with no commutations, and iteration proves the
assertion for the whole shortest path.

The [checker](verify_double_coset_paths.py) compares the jump words
to the chain, checks the rank identity and compares the double coset
test with actual assignments in the symmetric group on three letters.
It also checks existence and uniqueness at interpolated states.
