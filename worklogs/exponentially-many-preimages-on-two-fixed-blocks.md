# Exponentially many preimages on two fixed blocks

Use the [two-block endomorphism](two-block-actions-of-one-involution-and-one-shift.md)
of $M=\langle s,v\mid v^2=1\rangle$ and write $a=vs^{-1}$,
$\phi(s)=s$, $\phi(v)=a^2va^{-2}$. For every odd $m\ge1$ put
$q=8m+2$. One fixed $\lambda$ on $2q$ names admits at least
$2^m$ inequivalent passing $\pi$ with $\pi\phi=\lambda$.
In particular the [independent-factor maximum](independent-alternating-factors-in-the-four-return-mother.md)
satisfies
$$
                           J(2,8m+2)\ \ge\ 2^m .
$$
Here $Z$ has a cycle of length $3m+2$. We use the general $J$
since $P_q$ in the earlier note has additional restrictions on $Z$.
The estimate is exponential in the number of names.

## One coefficient action

Write $r=3m+2$. Use $r$ names numbered modulo $r$ with the
cycle $C=(0,1,\ldots,r-1)$. Put
$$
               u_i=3i,\quad w_i=3i+1,\quad h_i=3i+2
                     \qquad(0\le i<m).
$$
Give each $i$ five other names $p_i,b_i,x_i,y_i,z_i$.
The permutations on $q$ names are
$$
       D=\prod_i(p_i\,b_i)(x_i\,y_i\,z_i),\qquad Z=CD,\qquad
       Y=\prod_i(h_i\,b_i)(p_i\,y_i).
$$
As before, take $\lambda(v)=(1,Y^{-1})$ and the two transports
of $s$ to be $1,Z^{-1}$, interchanging the blocks.

The $Y$ transpositions form a tree on the cycles of $Z$. Thus
$\langle Y,Z\rangle$ is transitive, $Y^{-1}Z$ is a single cycle,
and $c(Y)+c(Z)+c(Y^{-1}Z)=q+2$. Indeed adding those transpositions
in any order always joins distinct current cycles. Also $Y$ is
even and $Z$ is odd.

In fact $\langle Y,Z\rangle=S_q$. Since $r$ is coprime to six,
both $C,D$ are powers of $Z$. The involution $E=Y D^3 Y$ is
$\prod_i(h_i\,y_i)$. Its conjugate by $C^5D$ pairs $h_i+5$
with $z_i$. The supports intersect at exactly one point. Indeed
the only difference five modulo $r$ between two $h$ positions
comes from the last position to the first, also for $m=1$.
Their commutator is a three-cycle on one numbered name and two
other names. Its conjugates by $C$ connect every numbered name.
The component containing these names in the family of all
conjugate triples is invariant under $Z$ and $Y$, since each
preserves at least one point of the component within it.
Transitivity gives one component. Connected triples generate
the alternating group, and $Z$ supplies odd sign.

## The independent choices

At each index choose the restriction of $B$ to be either
$$
             (w_i\,z_i)(b_i\,x_i)
       \quad\text{or}\quad
             (u_i\,x_i)(w_i\,p_i).
$$
All unnamed positions are fixed. Put $K=BZ$ and $\pi(v)=(1,B)$,
with $\pi(s)=\lambda(s)$. Under $K$, the two transpositions
in the first alternative have images $(h_i\,b_i),(p_i\,y_i)$.
In the second alternative their images are $(p_i\,y_i),(h_i\,b_i)$.
Thus $KBK^{-1}=Y$ for every independent choice. This is the exact
coefficient equation $\pi\phi=\lambda$.

Here is the full normal-generation check. In the
[twisted-square rows](two-block-actions-of-one-involution-and-one-shift.md#lifting-the-twisted-square-over-two-blocks)
write $g_j=X_{0,Z^{-1}j}$. They give
$$
                           g_j g_{ZBj}=g_{Zj}.
$$
Fixed names of $B$ have $g_j=1$. At a transposition the equations
at the two ends make the two letters inverse. For the first
alternative the equation at $b_i$ gives $g_{b_i}g_{y_i}=g_{p_i}$,
so $g_{b_i}=g_{x_i}=1$. Then $g_{w_i}g_{x_i}=g_{h_i}$
kills the other pair. For the second alternative
$g_{w_i}g_{b_i}=g_{h_i}$ kills the pair at $w_i$ and
$g_{u_i}g_{y_i}=g_{w_i}$ kills the pair at $u_i$.
Every letter vanishes.

Only the prescribed cycle restrictions for the earlier upper
transfer used the short lengths of $Z$. The two-block word
calculation and the joint image proof use transitivity, the
cycle equality, the two signs and symmetric generation, all
verified above. Hence the $2^m$ actions are inequivalent and
their joint image has order
$$
                         4(q!/2)^{2\cdot 2^m}.
$$
In particular the joint kernel of the signed block action
contains a separate $A_q$ for every choice and every block.

[Direct checks of the local substitutions, the commutator and
the group equations](verify_two_block_switches.py)
