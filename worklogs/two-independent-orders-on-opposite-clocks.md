# Two independent orders on opposite clocks

Use [the integer square relations](letter-choices-in-the-square-relations.md)
with the notation from that calculation. Here is a family with
arbitrary interleavings of two orders. The entire group is a free
product of cyclic groups and can be made trivial. In particular
$(n-1)!^2$ different rooted actions pass with $2n^2$ sites. The
number of times carried by each symbol is the cost in this
construction.

## Permutations and cycle powers

Write the $n>1$ indices as $0$ and nonempty consecutive lists
$E_1,\ldots,E_b$ partitioning $1,\ldots,n-1$. Choose two full
orders $\pi,\rho$ beginning at 0. In each order the restriction
after 0 to any $E_s$ must have the given list order. The
interleavings are arbitrary and independent.

Use $2n(b+1)$ sites $(+i,s),(-i,s)$, with the signs denoting
two copies even at $i=0$ and $s$ taken modulo $b+1$. Permutations
compose rightmost first. The permutation $R$ increases $s$ by
one on the positive copy and decreases $s$ by one on the negative
copy. For $1\le s\le b$ use the cycles
$$
 \begin{aligned}
   A_s&=\pi\text{ restricted to }\{0\}\cup E_1\cup\cdots\cup E_s,\\
   C_s&=\rho\text{ restricted to }\{0\}\cup E_s\cup\cdots\cup E_b ,
 \end{aligned}
$$
fixing every omitted index. Restrictions here are first returns.
Define $P$ at time $s$ by
$$
                   +i\mapsto -A_s i,\qquad -C_s i\mapsto +i.
$$
At the reset $s=0$ exchange $+i,-i$ for $i>0$ and fix $+0,-0$.
Use power $k=1$ for each reset pair, and powers $1,0$ on the
fixed positive and negative sites respectively.

At positive time $s$ set $M_s=\{0\}\cup E_s$ and let $\sigma_s$
be the common first return of $A_s,C_s$ on $M_s$. There is
exactly one $P$-cycle $J_{s,i}$ through each $+i$ with $i\in M_s$,
and these are all the cycles there. Indeed the two steps on the
positive copy give $C_s^{-1}A_s$. Starting at $i$, this follows
the $A_s$ arc to $\sigma_s i$ up to the last step, then the
$C_s$ arc backwards from $\sigma_s i$ to $i$. The interiors
of the two arcs lie on disjoint sets of indices fixed by the
other permutation. These lists partition all the positive sites.

Choose arbitrary integers $\delta_{s,i}$, and set
$$
        k_{J_{s,i}}=|J_{s,i}|/2+\delta_{s,i},\qquad
        e_s=\sum_{i\in M_s}\delta_{s,i}.
$$
With $W_j=x_{Rj}x_j^{-1}$, the words on all the sites are
$$
    x_j x_{RPj}=x_{Rj}x_{Pj},\qquad
    W_j^{k_J}\prod_{a\in J}^{P} x_a=1 \quad(j\in J),              \tag{1}
$$
the product beginning at $j$. It suffices to take that product at
one start on each cycle.

**Claim.** The connected plane coefficient test holds and the group is
$$
                  \langle D_1,\ldots,D_b\mid
                           D_s^{e_s}=1\ (1\le s\le b)\rangle .   \tag{2}
$$
Thus exactly the choices $|e_s|=1$ for all $s$ pass.

## Coefficient count

First exchange both zero sites at the reset, using $A_0=C_0=1$.
Write $V=PRP^{-1}$. On the positive and negative copies respectively
$RV$ preserves time and acts at $s$ by
$$
                  C_{s-1}^{-1}C_s,\qquad A_{s+1}A_s^{-1}.
$$
Both sums of the transposition lengths over the clock are
$2n-2$. Along the increasing sequence of supports, inserting
one new site into an existing cycle costs one transposition,
and the cycle count difference requires at least that cost.
The full to identity step costs $n-1$. The decreasing sequence
has the reversed calculation. The pair $R,V$ has two orbits, one
per sign, since the differences include a full cycle on each
copy and $R$ moves around the clock.

Let $S$ interchange the two zero sites at the reset. The actual
$P$ is obtained by multiplying this preliminary $P$ by $S$ on
the left. The product $RV$ changes to
$(RSR^{-1})(RV)S$. The right transposition joins two cycles of
opposite signs at time zero. The left one joins two other cycles
of opposite signs at times $1,-1$, both different from zero.
Each original $RV$ orbit is therefore contained in a new one,
and one new orbit meets both signs. The actual $R,V$ are jointly
transitive.
With $d=2n(b+1)$ we obtain
$$
                2c(R)+c(RV)=4n+d-4(n-1)-2=d+2 .
$$

## The equations at one time

At a fixed time suppress the superscript $s$ and write
$$
 u_i=x_{(+i,s)},\quad v_i=x_{(-i,s-1)},\qquad
 a_i=x_{(+i,s+1)},\quad b_i=x_{(-i,s)} .
$$
Thus the output lists $a,b$ are the next input lists $u,v$.
At positive times the squares are precisely
$$
          u_i v_{A_s i}=a_i b_{A_s i},\qquad
          v_{C_s i}u_i=b_{C_s i}a_i.                             \tag{3}
$$
For the reset pairs the word and the squares impose
$u_i v_i=a_i b_i=1$ for $i>0$. The two fixed sites impose
$a_0=b_0=1$ there. The squares on these two sites are then
automatic.

At every positive time other than the time of the cohort of $i>0$,
at least one of $A_s,C_s$ fixes $i$. Thus (3) propagates the
condition $u_i v_i=1$ to $a_i b_i=1$ and conversely. Starting at
both ends at the reset gives this condition on every interface
for all $i>0$, including the input and output of its cohort.

We prove $u_0v_0=1$ by forward induction, starting just after
the reset. Assume it holds on entry. The first equation in (3)
at the predecessor of 0 under $A_s$ gives
$b_0=a_{A_s^{-1}0}^{-1}u_{A_s^{-1}0}v_0$.
Put $D_s=u_0^{-1}a_0$. On all steps $i\mapsto A_s i$ with
$A_s i\ne0$, the same equation gives
$u_i^{-1}a_i=u_{A_s i}^{-1}a_{A_s i}$.
Following the cycle from 0 gives
$$
             a_i=u_i D_s\quad(i\in\operatorname{supp} A_s),
             \qquad b_0=D_s^{-1}v_0=a_0^{-1}.
$$
This proves the induction. The second equation of (3) now gives
$$
           a_i=G_s u_i\quad(i\in\operatorname{supp} C_s),
           \qquad G_s=u_0D_su_0^{-1}.
$$
These two update rules, when consistent, imply both equations
of (3), with $v_i=u_i^{-1}, b_i=a_i^{-1}$ everywhere.

For the cycle word at $+i$, $i\in M_s$, choose all the negative
sites as shifted letters. The product without the extra power is
$$
            \prod_j u_j v_{A_s j}=u_i u_{\sigma_s i}^{-1},
$$
where the order on $j$ is the corresponding $C_s^{-1} A_s$
cycle starting at $i$. The forward $A_s$ arc telescopes, and
the remaining factors at its complement are individually one.
The extra power is that of $a_i u_i^{-1}=u_i D_s u_i^{-1}$.
Thus the exact equations are
$$
              u_{\sigma_s i}=u_i D_s^{\delta_{s,i}} .             \tag{4}
$$
They ensure consistency of the two update rules at every
$i\in M_s$. Their sole closure at this time is $D_s^{e_s}=1$.

## Reconstruction and count

Given the $D_s$ in (2), let $d_{s,i}$ be the sum of the
$\delta_{s,j}$ from 0 up to but excluding $i$ in $\sigma_s$
order. Start time 1 with $u_0=1$ and, for $i\in E_s$, with
$u_i=D_s^{d_{s,i}}$. Take all $v_i=u_i^{-1}$.
Before time $s$ such an $i$ advances only by the left multiplications
$G_r$. Their product $G_{s-1}\cdots G_1$ is the hub value
$u_0=D_1\cdots D_{s-1}$ on entry at $s$, by telescoping.
Thus the incoming values satisfy (4), including at closure.
Apply the two update rules and take $b_i=a_i^{-1}$ at every step.
The final outputs satisfy all conditions on the input side of the
reset. Every assignment is forced by these formulas, since (4)
and the reversible earlier left multiplications force the initial
values of all nonzero indices. This proves (2) over groups.

Root the action at the positive zero site at time zero. The sign
is forced since $R$ preserves it and $P$ changes it except at
fixed sites. The time is forced since $R$ changes it by the
specified signed step and $P$ preserves it. The action is transitive
since it contains the coefficient pair. Thus the reset pairs and
the powers of $R$ identify both copies of every index throughout
the clock. The positive zero and its negative counterpart are
specified by the fixed sites. Reading $A_s,C_s$ now identifies
each cohort by its first appearance in $A_s$, with its list order
read from $\sigma_s$ starting just after 0. This recovers both
full orders and all offsets.

In particular, take one offset $+1$ and all others zero per
positive time. For fixed cohort sizes the number of distinct
rooted passing actions is at least
$$
             \left(\frac{(n-1)!}{\prod_s |E_s|!}\right)^2 .
$$
The site cost $2n(b+1)$ also bounds the sum of the absolute
powers used in this choice. Single-index cohorts give the stated
factorial count. This counting argument by itself has bounded
log count per site, since each interleaving has at most
$b^{n-1}$ possibilities.

[Direct checks of the coefficient actions and group reconstruction](verify_opposite_clock_orders.py)
