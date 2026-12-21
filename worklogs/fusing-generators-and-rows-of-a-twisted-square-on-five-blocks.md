# Fusing generators and rows of a twisted square on five blocks

Use left permutations on $m$ sites. Fix the full cycle $V=(0,\dots,m-1)$.
Use transposition length and its prefix order. Take
$$
             Y,Z\le V,\qquad D^2=YDZ .
$$
Take **any common prefix**
$$
                J\le Z^{-1},\qquad J\le ZD^{-1}.                 \tag{1}
$$
Use one generator $y_i$ per cycle of $J$, with all sites on it
denoting the same letter. Take one cyclic relator per $J$ cycle,
multiplying in its forward order the words
$$
                  y_{DZ^{-1}i}^{-1} y_{Z^{-1}i}^{-1} y_i.        \tag{2}
$$
This simultaneously identifies generators and fuses the relators
having those generators as outputs.

**The number of named quadruples $(Y,Z,D,J)$ whose group is trivial
is at most $8S_{10m+1}$.** The comparison permits arbitrary
singularity of the original [twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
The case $J=1$ retains the full growth problem by that result. The
same fixed five-point block action works in all cases. In particular,
neither the orders of the induced generators nor the number of blocks
must grow for this action to carry the unrestricted question.

## Permutations on the fibres

Put $A=DJD^{-1}$, $M=YA$, $U=D^{-1}Y^{-1}$. Thus
$D^{-1}Y^{-1}D=ZD^{-1}$, so (1) is equivalent to
$$
          |M|+|A|=|Y|,\qquad |ZJ|+|J|=|Z|.
$$
Use the [one-registration test](one-registration-between-two-planes-in-the-mother.md)
on five blocks of $m$ sites. On blocks take
$$
 p=(0\,4\,3\,2\,1),\quad q=(0\,1\,2)(3\,4),\quad
 t=(0\,1\,4)(2\,3),\quad r=t^{-1}qt=(0\,3\,4)(1\,2).
$$
The last formula is the second comparison in left notation. Lift
these to $P,Q,T,R$ by the following list of outgoing fibre maps.
$$
\begin{array}{c|ccccc}
 &0&1&2&3&4\\\hline
 P&V&1&1&1&1\\
 Q&1&M&Y^{-1}&1&1\\
 T&D&U&U&MD&DZ^{-1}\\
 R&1&1&1&ZJ&Z^{-1}
\end{array}
$$
Here $R=T^{-1}QT$ holds on each fibre by $UD^2=Z$
and $D^{-1}AD=J$.

The permutation $P$ is full, so both comparisons are transitive.
Over $q$ the two first returns at $0,3$ are $A,1$, and over $r$
the returns at $0,1$ are $J,1$. Over $qp$ the returns at
$0,1,2,4$ are $Y^{-1}V,1,M,1$, and over $rp$ those at
$0,1,2,4$ are $Z^{-1}V,1,1,ZJ$. Thus
$$
    c(P)+c(Q)+c(QP)=c(P)+c(R)+c(RP)=5m+2.
$$
In fact the combined lengths for the six first returns for each
pair are $m-1$ by the prefix equalities. The returns of $T$ at
$0,2$ are $DZ^{-1}UD=1$ and $MDU=U^{-1}JU$. This gives
$c(T)=m+c(J)=c(P)+c(Q)-1$ as required.

## The words

Pin the unique $P$ letter. On block 0 denote the $Q$ letter by
$x_i$ at sheet $i$, constant on $A$ cycles. On block 3 use $u_i$.
Write $y_i=x_{Di}$, constant on $J$ cycles. The $T$ cycles meeting
block 0 give
$$
                x_k x_{Dk} u_{UDk}=1 .
$$
Substitute $k=D Z^{-1}i$ to get $u_i=y_{DZ^{-1}i}^{-1} y_{Z^{-1}i}^{-1}$.
In the other cycles start at $U^{-1}i$ in block 2 and read the next
two sites up to and including the next visit to block 2. Their
letters are $u_i,x_{Di}$. Indeed that visit has sheet $MDi$,
and the $Q$ letter at sheet $s$ in block 2 is $x_{M^{-1}s}$.
Successive visits advance $i$ by $J$. Eliminating all $u_i$
gives precisely (2), with no abelianization.

The map $P$ is a fixed full cycle. Take $(0,0)$ as the distinguished
name. A simultaneous relabelling preserving these data is the
identity, so no factor of $m!$ is lost. Read $D,U,Y,M,Z$
from the table for $Q,T$ to recover all four inputs. The named
bound in the one-registration test proves the claim.

## A modular root whose free abelian quotient disappears

Take $m=10$, $Y=Z=V$, with
$$
 D=(1\,9\,5)(2\,4\,7)(3\,6\,8),\qquad
 J=(0\,1)(5\,6)(7\,9\,8).
$$
Here $a=VD=(0\,1)(2\,5)(3\,7)(4\,8)(6\,9)$ and $D^3=a^2=1$,
which gives the numerical square. The second prefix test says
$aJa\le V^{-1}$ since $VD^{-1}=aV^{-1}a$. Both it and the first
test follow by reading the two partitions in the reverse full order.

With no fusion the additive equations at input $Di$ are
$y_{Di}+y_{D^2i}=y_{ai}$. Set $y_{ai}=-y_i$ and the sum on each
$D$ cycle equal to zero. These suffice, including at the single
fixed site, and leave at least one dimension over $\mathbb Q$
since there are five pairs and four cycles.

For this $J$, number its cycles by increasing least site from 1 to
6. Write a negative index for the inverse letter. Cyclic reduction
of (2) gives the six lists
$$
 \begin{array}{lll}
 (-5,-6),&(-6,-1,2),&(-4,-2,3),\\
 (-5,-3,4),&(-6,-4,5,-1),&(-6,-5,6,-3,-2).
 \end{array}
$$
Eliminate letters $5,6,4,2$ in that order by the words
$(-6),(-1,2),(-2,3),(1,-3)$ respectively. The remaining rows
cyclically reduce to $(-1),(-3,-1)$. Thus the original root now
passes over every group.

[Checks of all lifts and of the ordered word substitution](verify_ramified_square.py).
