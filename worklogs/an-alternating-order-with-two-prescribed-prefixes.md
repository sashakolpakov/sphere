# An alternating order with two prescribed prefixes

Use the [square positive cycle test](a-square-positive-cycle-test-in-the-flag-mother.md).
On $k$ labels fix a full cycle $S$, and fix any two prefixes
$A,C\le S$ in transposition length. Seek $H$ full and $K$ with
$$
                K=A H A^{-1}H^{-1},\qquad
                H=C S^{-1} K C^{-1} K^{-1}.                 \tag{1}
$$
On two copies of these labels, denoted 0 and 1, write
$$
          \alpha(0,i)=(1,H i),\qquad
          \alpha(1,i)=(0,K i).
$$
This is a full cycle since $KH=A H A^{-1}$. Write $x_i,y_i$
for letters around the 0,1 copies respectively. Require their product
around $\alpha$ to be one with last letter on the left, and impose
$$
       y_{H i}=x_{A^{-1}i}x_i^{-1},\qquad
       x_{K i}=y_{C^{-1}i}y_i^{-1},                          \tag{2}
$$
omitting the first equation at a single prescribed index $i_0$.
Require these $2k$ equations on $2k$ letters to force the trivial
group. The number of passing $H$ is at most $4k\, B_{4k}$
using the square test notation.

## The permutations

Set $\beta=\alpha^{-2}$ and $B=(A,C)$ on the two copies.
Take two sites $u_i,v_i$ per doubled index, so the total is $4k$.
Define
$$
 p(u_i)=u_{\alpha i},\quad p(v_i)=v_{\beta i},\qquad
 R=(u_i,v_{\beta^{-1} B i})_{i},\qquad L=pR.
$$
Here $R$ is a matching. With $P,Q$ the matchings $(u_i,v_i)$
on the 0 and 1 copies respectively, each fixing all other sites,
put
$$
                    X=P L,\qquad Y=Q L.
$$
Thus $a=Pp,b=Q$ in the square test. Both $Pp,Qp$ have
$k+1$ cycles. In fact $p$ acts by the two $\beta$ cycles on $v$
and by one cycle on $u$. Multiplying by $P$ leaves the $v$ cycle
of the 1 copy unchanged. For the others, suppress the $u$ sites
of the 1 copy. The two remaining rotations act by $KH$
and its inverse, followed by their matching, giving $k$ cycles.
For $Q$ exchange copies. Hence
$$
       c(a)+c(b)=c(ap^{-1})+c(bp)=k+1+3k.
$$

Now $L u_i=v_{B i}$, and the first return on $u$ is
$W=\alpha B^{-1}\beta B$. On the 0 copy its step is
$H A^{-1}H^{-1}K^{-1}A=1$, and on the 1 copy the step is
$K C^{-1}K^{-1}H^{-1}C=S$. These are (1). Thus $L$ is full.
Retaining just the 0 copy, its order alternates
$u_i,v_{Ai},u_{Si},\dots$. Multiplication on the left by $P$
therefore gives $c(X)=c(A)+c(S A^{-1})=k+1$.
The 1 copy calculation gives $c(Y)=k+1$ as well. The total
cycle count is $2k+1+2(k+1)=4k+3$.

## The product equations

Choose $j=u_{(0,A^{-1}i_0)}$. In the full $L$ order write the
original letters as
$$
                    t_s=h_s^{-1}h_{Ls}\quad(s\ne j),\qquad h_j=1.
$$
This change of generators is invertible since $L$ is full.
By the compatible pair argument applied to $L,X$ and $L,Y$,
the two lists of products $W_j(X),W_j(Y)$ are equivalent to
$h$ constant on $P$ and $Q$. So use just $h_i$ on $u_i,v_i$.

The $R$ products, except the pair containing $j$, now say
$$
              h_{\alpha i}h_i^{-1}
                   =h_{\alpha^2 B i} h_{B i}^{-1}.
$$
Indeed $L v_{\beta^{-1}B i}=u_{\alpha i}$.
Set $d_i=h_{\alpha i}h_i^{-1}$, denoted by $x,y$ according to copy.
The change is invertible subject to the single ordered product around
$\alpha$. The remaining equations are $d_i=d_{\alpha B i}d_{B i}$,
exactly (2) after reindexing by $B$. This proves the group test.

For counting, name the full $\alpha$ cycle from the omitted index.
Then $p,P,Q,j$ are fixed. Conversely from $L$ one reads $B$ and $W$,
and the doubled naming used in (1) is recovered from the prescribed
0 copy origin $A^{-1}i_0$ by following $W$. This recovers $H$ itself,
so in fact the upper bound $B_{4k}$ suffices.

## Two specializations of (1)

If $A=C=S$, then $H=K S^{-1}K^{-1}$ and $K$ obeys
$$
           K^2=K_1 K^{-1}K_{-1},\qquad K_i=S^i K S^{-i}.
$$
Conversely this equation with that formula for $H$ gives (1).
Equivalently set $V=K K_{-1}^{-1}$. Conjugation by $S$ sends
$(K,V)$ to $(K V K,K V)$. This is the action of a fixed
automorphism on two generators.

If $k$ is odd, $T=S^{-1}$, and $A,C$ are involutions with
$AC=T$, then $A T A=T^{-1}$ and both are prefixes of $S$.
In this case solve just
$$
        A Z A=Z^{-1},\qquad Z=T^2 Z^2 T^3 Z^2 T^2,\qquad
        Z T^2\ \text{full}.
$$
Indeed let $D=C A C=A T^2$ and $U=K C K^{-1}$.
Equation (1) gives $H=D U$, $K=A D U A U D$.
Consequently $U=T^2(U A U)(A T^3)(U A U)T^{-2}$ since
$D C D=A T^3$. Putting $Z=U A$ gives the displayed equation
and $H^{-1}=Z T^2$. All steps reverse. The positive test (2)
must still hold.

[Checks](verify_two_step_clock.py) compare the two equations,
the four permutations and the ordered products.
