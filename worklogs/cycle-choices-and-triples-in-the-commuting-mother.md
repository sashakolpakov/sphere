# Cycle choices and a threefold expansion in the commuting mother

Use rightmost-first permutations and path-order labels. Start with the
[three-block action](character-defects-in-three-block-actions-of-the-commuting-mother.md)
with $R=1$, allowing arbitrary $p$ with $[p^2,E]=1$. In particular
$p$ need not be an involution. We give a quotient for all choices
of lattice words and a full nonabelian test for a choice on each
cycle when $E=1$. A simultaneous expansion of the three orders
preserves the latter group, including the choices of pins.

On $d$ names put
$$
       S=pE,\quad K=p^{-2},\quad q=Jp^{-1},\quad
       H=pF,\quad X=JF=qH.
$$
The generators $a,A$ of one commuting pair exchange blocks 0 and 1
by $1,p$ respectively in both directions and act by $H,1$ on 2.
The generators $b,B$ of the other exchange blocks 1 and 2 by $1,q$
and act by $K,S$ on 0. Assume
$$
 \langle E,J,X\rangle\text{ transitive},\qquad
 c(JEX)+c(E)+c(J)+c(X)=2d+2,                                    \tag{1}
$$
where $c$ counts cycles. Then $P=b(Ba)b^{-1},Q=bA$ are plane
transitive. Indeed $Q$ visits blocks $2,1,0$ at $i,i,p^{-1}i$
respectively and returns to the same name. The restrictions of $PQ$
transport to $X,J,E$ in these coordinates and $c(P)=c(JEX)$.

Set all mixed return labels to one by the
[two-letter presentation](signed-permutations-of-three-consecutive-letters-in-the-mother.md#the-change-of-presentation-on-arbitrary-sites).
We use
$$
 h_j g_{Aj}=g_j h_{a^{-1}j},\qquad g_j h_{Bj}=h_j g_{b^{-1}j},
 \qquad
 (\ell_j(a),\ell_j(A),\ell_j(b),\ell_j(B))
       =(g_{aAj}^{-1},h_{Aj},h_j^{-1},g_{b^{-1}j}).              \tag{2}
$$

## A quotient for arbitrary slopes

Impose all closed paths in both commuting pairs. This gives a
quotient of the group for any individual choices of slopes. Use one
letter $f_i$ per name and $L_{[i]}$ per $p^2$ cycle, writing $[i]$
for that cycle. The exact test for this quotient is
$$
 \begin{gathered}
      L_{[Si]} f_{Ei}=L_{[i]}f_i,\\
      \prod_{i\ \text{along }H} f_i f_{Fi}^{-1}=1,\qquad
      \prod_{i\ \text{along }q^{-1}} f_i f_{J^{-1}i}^{-1}=1.       \tag{3}
 \end{gathered}
$$
The products are imposed on each cycle separately. Pin one $f_i$
per $p$ cycle and pin $L_{[i]}f_{pi}$ at one name per $(K,S)$ orbit.

To prove this, the pure $A$ on block 2, $b$ on the blocks it
exchanges, and $a$ on the blocks it exchanges reduce (2) to
$$
      g=(u,u^{-1},u^{-1}),\qquad h=(Y,1,1),\quad Y_i=u_i u_{pi}
$$
together with the commutation at block 0 for $b,B$. On blocks 0 and
1 all $a,A$ loops are trivial precisely when
$u_i=f_{p^{-1}i}^{-1}f_i$. Indeed the steps $a,A$ from block 1 at
$i$ read $u_{pi}$ and reach $pi$, determining $f$ by the pins.
Conversely $f_{pi},f_i$ on the two blocks give potentials for both
arrows, with labels equal to initial inverse times final. On the
blocks exchanged by $b,B$ the $b$ labels are trivial and the $B$
labels are $u_i^{-1}$ in both directions. This gives the products
of $u$ along $q^{-1}$. Block 2 gives those along $H$ since the
$a$ label is $u_{Hi}$. Cyclically shifting each product after
substitution gives (3), since $p^{-1}q^{-1}=J^{-1}$ and $p^{-1}H=F$.

On block 0 the $b$ and $B$ labels are
$f_{pi}^{-1}f_{p^{-1}i}$ and $f_{pi}^{-1}f_{p^2 i}$. Thus every
potential for $b$ is $L_{[i]}f_{pi}$. Agreement on $B$ is exactly
the first equation of (3) at $p^2 i$, using $[p^2,E]=1$. This
includes the remaining commutation. The pins normalize these
potentials uniquely.

When the order of $p$ is odd, its cycles are the $p^2$ cycles.
Replace $f_i$ by $L_{[i]}f_i$. The first equation just makes the
new letter constant on $E$ cycles. In the products the added
multipliers telescope since $[Hi]=[Fi]$ and $[q^{-1}i]=[J^{-1}i]$.
The second set of pins now pins one new letter per $(p,E)$ orbit,
since $K$ generates $p$ and $L_{[i]}f_{pi}$ is the new letter at
$pi$. The first set of pins uniquely recovers $L$ from the new
letters. In particular for $J=1$ only the $H$ products remain,
one letter per $E$ cycle with the stated pins. For arbitrary $p$
this smaller test is still a quotient. Indeed take $f$ constant
on $E$ cycles and $L=1$ before normalization. Change $f_i$ by a
common left multiplier per $p$ cycle to impose its pins, changing
$L_{[i]}$ on the right by the inverse multiplier. Normalize the
other pins by left multipliers on $(K,S)$ orbits. The resulting
$u_i$ generate the smaller group, since $E$ steps preserve the
letters and the $u_i$ give their differences along $p$.

## Full test with cycle choices

Now let $E=1$. Equivalently choose any $p,q,H$ for which
$J=qp,X=qH$ are plane transitive. Use the lattice word $bB^2$ on
block 0. On the other orbits choose independently one of the two
columns in the following table. Steps are written in traversal order.
A product repeats the steps once per element of the indicated cycle.

| Cycle family | Starting block | Pin steps | Product steps |
| --- | --- | --- | --- |
| $p$ | 1 | $a,a$ | $a,A$ |
| $q$ | 1 | $b,b$ | $B,b$ |
| $H$ | 2 | $A$ | $A^{-1},a^{-1}$ |

These are primitive in the orbit lattices, by shortest return along
the indicated directions. In particular block 0 has $K=p^{-2}$
and $S=p$. For this choice, use letters $u_i,w_i,z_i$ and put
$t_i=z_i w_i$. The full group is given by
$$
 \begin{aligned}
 w_{p^{-1}i}&=u_i w_i u_i^{-1},&
 t_{qi}&=u_i t_i u_i^{-1},\\
 z_{H^{-1}i}&=w_{qi} w_{p^{-1}i}^{-1} z_{qi}.                  \tag{4}
 \end{aligned}
$$
In particular the last relation can also be written
$z_{X^{-1}j}=w_jw_{J^{-1}j}^{-1}z_j$. Add the chosen relations

| Cycle | Pin on the cycle | Product set to one |
| --- | --- | --- |
| $p$ | $w_i=1$ | $\prod_p u_i$ |
| $q$ | $t_i=1$ | $\prod_q u_i^{-1}$ |
| $H$ | $z_i=1$ | $\prod_{H^{-1}}w_i u_i^{-1}w_{qi}^{-1}$ |

Indeed write $g=(u,v,m)$ and $h=(Y,w,z)$. The word $bB^2$ at $i$
reads $Y_i^{-1}u_i u_{pi}$, so the commutation on block 0 is
automatic. The two pairs of equations on the exchanged blocks then
give
$$
       v_i=w_i u_i^{-1},\qquad m_i=u_i^{-1}z_{qi}
$$
and the two conjugations in (4). On block 2 the last commutation
is $z_{H^{-1}i}=m_i^{-1} z_i m_i$. Substituting the two conjugations
gives exactly the last relation in (4). Thus every pin propagates
around its cycle. The product steps read $u_{pi}$, $u_i^{-1}$,
and $z_i^{-1}m_i=w_i u_i^{-1} w_{qi}^{-1}$ respectively. These
computations reverse, proving the test.

The cost $s$ in lattice steps is at most $9d$, consisting of at
most $3d$ on block 0 and $2d$ in each remaining region. The
[commuting-pair transfer](independent-lattice-words-on-the-two-commuting-pairs.md)
therefore bounds the number of triples $p,q,H$ up to simultaneous
renaming admitting some passing choices by
$$
                3\cdot48\cdot 8^{12d}
                       \sum_{s=1}^{9d} S_{192d+4s}.              \tag{5}
$$
Indeed transitivity leaves at most three choices of the block
projection. The identity swaps then identify the three copies and
recover $p,q,H$.

## A nonabelian implication and its threefold expansion

Here is a direct sufficient rule for (4). Mark all pinned cycles
in the three families. Whenever a name lies on two marked cycles,
mark its third cycle. If **exactly** $d$ cycles start unmarked and
this procedure marks them all, the group is trivial. For the proof,
the procedure kills $w,t,z$ by $t_i=z_iw_i$ and cycle propagation.
Each of the $d$ names was used once. In reverse order, each
newly marked cycle has one product row on $u$ and every name
in it except its witness was used later. Otherwise the earlier use
would already have marked this cycle. Hence its row kills its
witness in the reverse elimination. This argument works in any group.

There are also choices with no initial marking step. The following
substitution preserves the entire presentation for any input,
even if the old group was nontrivial.

Write $p=\sigma$, $q=\alpha^{-1}$ and $H=\beta$ on $d$ names,
and put $L=\sigma\alpha^{-1}$, $R=\beta\alpha^{-1}$. These are
simultaneously conjugate to $J,X$, so they form a plane transitive
pair. Choose any $\theta$ on a shortest transposition path from
$L^{-1}$ to $R$. On three times as many names use
$$
 \begin{aligned}
 p'&:\quad a_i\mapsto b_i\mapsto c_i\mapsto a_{\sigma i},\\
 q'&:\quad (a_i\ b_i),\quad c_i\mapsto c_{\alpha^{-1}i},\\
 H'&:\quad (b_i\ c_{\theta i}),\quad
          a_i\mapsto a_{\theta^{-1}\beta\theta i}.
 \end{aligned}                                                   \tag{6}
$$
Keep the old choices on the expanded $p$ cycles, the $q$ cycles
on $c$, and the $H$ cycles on $a$ identified by $\theta$. Use
products on all new two-cycles.

To check the plane condition let $J'=q'p'$, $X'=q'H'$.
The $a$ names are fixed by $J'$, which alternates $b,c$ and
returns to $b$ by $L$. The three-step return of $X'$ to $b$ is
$\theta^{-1}R\theta$. The product $J'X'$ restricts on $b$ to
$L\theta$ and its return from $a$ through $c$ has cycle count
$c(R\theta^{-1})$. Transitivity follows since on $b$ we obtain
$L,L\theta,\theta^{-1}R\theta$. The sum of the three cycle counts is
$$
             d+c(L)+c(R)+c(L\theta)+c(R\theta^{-1})=3d+2
$$
by the path equality and the original plane equality.

For the group calculation put $x_i=u_{c_i}$, $P_i=w_{c_i}$,
$Z_i=z_{c_i}$ and $A_i=u_{a_i}$. The $q'$ product on the new pair
gives $u_{b_i}=A_i^{-1}$. By the first two conjugations in (4),
$$
  w_{b_i}=P_{\sigma^{-1}i}=x_iP_i x_i^{-1},\quad
  w_{a_i}=A_i^{-1}w_{b_i}A_i,\quad
  z_{b_i}=A_i z_{a_i} A_i^{-1}.
$$
The $q'$ conjugation on $c$ is the old one on $Z_iP_i$. The last
equation of (4) at $b_i$ gives $z_{a_i}=Z_{\theta i}$. The product
on the $H'$ pair then reads
$A_i P_{\theta i}x_{\theta i}^{-1}P_{\alpha^{-1}\theta i}^{-1}=1$,
so
$$
                    A_i=P_{\alpha^{-1}\theta i}
                              x_{\theta i}P_{\theta i}^{-1}.       \tag{7}
$$
For $j=\theta i$ the remaining two instances of the last equation
of (4), at $a_i,c_j$, are
$$
    Z_{\beta^{-1}j}=z_{b_i}
       =P_{\alpha^{-1}j}P_{\sigma^{-1}j}^{-1}Z_{\alpha^{-1}j}.
$$
The second equality follows from (7) and the old conjugations
on $P,ZP$. The first thus imposes exactly the old last equation.

Finally the $p'$ products reduce to the $x$ products and those of
$q'$ on $c$ are unchanged. At $a_i$ the contribution to an $H'$
product is $A_i^{-1}$, the old contribution at $\theta i$ by (7).
The pin relations also agree. All auxiliary letters were uniquely
determined, proving the isomorphism.

For example take $\sigma$ full with $\alpha=\beta=1$, pin all
$H$ cycles and one $q$ cycle, and take products elsewhere. The
marking rule proves triviality. After (6), no name lies on two
initially pinned cycles. Every shortest-path choice nevertheless
passes the full group test. This expansion alone adds at most
exponentially many choices in $d$ since $L\theta$ is a prefix
of $LR$.

[Checks in the free group and by direct arrow equations](verify_cycle_choices_three_blocks.py)
