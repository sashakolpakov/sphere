# A positive cube equation in the Klein mother

Use $\Gamma=\langle a,z,h\mid a^2=z^2=(az)^2=1\rangle$ with
four blocks of $2n$ names. The variable is one permutation $W$
on just $n$ names. For fixed $C,D$ require
$$
       \langle C,D\rangle\ \text{transitive},\qquad
       c(C)+c(D)+c(CD)=n+2,\qquad
                       W^2 C W=D.                              \tag{1}
$$
Products act rightmost first and $c$ counts cycles. The group to
test is
$$
 G=\left\langle z_i \ \middle|\,
      z_{C^{-1}i}z_{W i}z_{W^2i}=1\quad(1\le i\le n)\right\rangle .
                                                                    \tag{2}
$$
It always maps onto the cyclic group of order three. **Order three
suffices.** If $b_h(C,D)$ counts the solutions with $|G|=h$ finite,
then the unmarked sphere count satisfies
$$
 b_h(C,D)\le 48(8n)^2 (384nh)^{\lfloor\log_2 h\rfloor} S_{16nh}.
                                                                    \tag{3}
$$
There are at most exponentially many pairs in (1) up to
simultaneous conjugation by the plane permutation pair count.
Thus one can also count triples up to simultaneous conjugation at
an exponential loss. In particular the objective at $h=3$ is
unbounded $\log b_3(C,D)/n$.

## The two signs in each block

For a permutation $U$ let $J(U)$ interchange $+i$ and $-U i$.
Write
$$
    R=W C,\qquad T=W^2 C,\qquad \delta=D C=T R,\qquad
    P(+i)=-i,\quad P(-i)=+\delta i .
$$
In the [involution form of the Klein comparison](untwisting-six-slot-returns-in-the-klein-mother.md#the-precise-count)
use
$$
     V=J(R^{-1}),\qquad Y=J(C^{-1}),\qquad D_0=P^{-1}Y P .
$$
Indeed $V P V P^{-1}V=J(R^{-1}\delta R^{-2})=Y$.
The pair $P,Y$ is transitive since $P^2$ and $P Y$ induce
$\delta,D$ on the positive sign. Moreover
$$
 c(P)=c(CD),\qquad c(Y)=n,\qquad c(P Y)=c(C)+c(D).
$$
These counts are unchanged with $D_0$ in place of $Y$. Their sum
is $2n+2$, so $P,D_0$ have a common full cycle above them by the
[cycle joining construction](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions).
All of this coefficient data is independent of $W$.

Write $x_i=v_{+i}$ for labels on $V$, so $v_{-i}=x_{R i}^{-1}$.
The relations $v_i v_{P V i}=v_{P i}$ become
$x_i x_{T i}x_{R i}=1$. The other end of a pair gives the same
relation. Take $z_i=x_i^{-1}$, cyclically shift and change the
starting index by $C^{-1}$ to obtain (2). Equivalently, labelling
the moving $W$ arrows in (1) by $w_i=z_{W i}$ gives
$w_i w_{C W i} w_{W C W i}=1$.

The involution comparison recovers $V$ from its registration and
$W=R C^{-1}$ from $V$. Apply the
[finite label group estimate](finite-label-groups-in-the-klein-mother.md)
at $k=1,m=2n$ to obtain (3).

## A restriction from a nonabelian image

Let $f=c(CD)$, $b=c(W)$, $t$ the number of $W$ cycles of length
divisible by three, and $o$ the number of joint $C,W^3$ orbits.
Put
$$
               2g=n+2o-c(C)-c(C W^3)-c(W^3).
$$
This is nonnegative by the cycle inequality. For **every finite
group** in (2),
$$
       o\le t+1,\qquad
       f=b+2g+2(t+1-o)\ge b+2g.                                 \tag{4}
$$
For the first inequality use the affine maps
$z_i:x\mapsto\omega x+s_{[i]}$ over the complex numbers, where
$\omega$ is a primitive cube root of unity and brackets denote
the joint orbit. On a $W$ cycle of length prime to three the
relators hold automatically. On each other cycle they give just
one linear equation
$$
          s_{[i]}+\omega s_{[W i]}+\omega^2s_{[W^2 i]}=0 .
$$
A nonconstant solution gives a nonzero translation as a quotient
of two of the maps, so the image is infinite. Constants give a
one-dimensional space. This proves the inequality. The identity
uses $c(W^3)=b+2t$ and $c(C W^3)=c(D)$.

In particular at $f=b$ the pair $C,W^3$ is plane on each of its
$t+1$ joint orbits. Recording each such action up to naming costs
only exponentially many choices in total. The remaining choice
is how to take the cube root across its cycles. A $W$ cycle of
length divisible by three joins three equal cycles of $W^3$.

More generally the finite cases number at most
$e^{O(n)} n^{O(t+g)}$ up to simultaneous conjugation. Indeed the
[ordered pair estimate](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices)
on each joint orbit bounds the cost of $C,W^3$ by
$e^{O(n)} n^{O(g)}$ including the component sizes. Mark the $3t$ cycles of $W^3$ grouped into triples. Each
unmarked cycle of length $l$ has a unique root on that cycle,
the power with exponent inverse to three modulo $l$. The cube
root commutes with $W^3$, so one image per marked cycle completes
the description. In particular an unbounded rate requires
$(t+g)\log n/n$ unbounded.

## Exact group when the coefficient product is full

At $f=1$ the finite cases are exactly the cases where $W$ is
full and $3\nmid n$. Their group is cyclic of order three.

In fact set $E=W C W^2$ and
$u_i=z_i z_{W i} z_{W^2 i}$. Equations (2) give two expressions
$$
        u_i=z_i z_{C^{-1}i}^{-1}
          =z_{W^2 E^{-1}i}^{-1}z_{W^2 i}.                       \tag{5}
$$
The second uses the equation at $W^{-1}i$. Along any $C$ cycle
the $u$ product is one in reverse order. The same is true along
any $E$ cycle. Here $c(E)=c(D)$ and $CE=C W C W^2$ is conjugate
to $CD=C W^2 C W$ by cyclic shift. Thus the incidence graph with
vertices the cycles of $C$ and $E$ and one edge per site is a
tree. Deleting its leaves forces all $u_i=1$.

Consequently $z$ is constant on $C$ cycles, and comparing
successive $u$ products makes it constant on $W^3$ cycles.
Equation (4) forces $b=1$ for finiteness. If $3\mid n$ there
are at least two joint orbits by (4) with $b=f=t=1$. Each
orbit has one letter after the identifications, and all $u$
relations reduce to one word up to cyclic shift since $W$ is
full. These identifications and this word also suffice for
(2), so the abelianization has positive rank. Otherwise $W^3$
is full, leaving a single generator of order three.

## The square incidence matrix at order three

Suppose $W^3=1$, with $t$ triples and $s$ fixed names, and
$c(C)=t+s$. Then $f=b$ forces $s=1$, since here $o=c(C)$.
The following formula does not require $f=b$. Let $B$ be the
square incidence matrix of the $C$ cycles against the $W$ cycles,
with one contribution per site including all multiplicities.
For the integer exponent matrix $M$ of (2),
$$
                  |\det M|=3^s(\det B)^2 .                      \tag{6}
$$
To see this write $U^*x(i)=x(U i)$ and let $X,Y$ be the indicator
matrices for the $C,W$ cycles, respectively, one column per cycle.
Then $B=X^\top Y$ and
$$
        M=(C^{-1})^*-I+Y L Y^\top,
$$
with $L$ diagonal, one on triples and three on fixed names. Use
an orthonormal basis beginning with
$X(X^\top X)^{-1/2}$. The first summand $(C^{-1})^*-I$ vanishes
on those coordinates on both sides, with absolute determinant
$\det(X^\top X)$ on the complement by the product of the
nonzero differences of roots of unity from one on each cycle.
The update has rank at most $t+s$, exactly the dimension of the
zero block. In the column expansion only choosing it on that
block and nowhere else can contribute. The determinant of its
compression there is $3^s(\det B)^2/\det(X^\top X)$, as needed.

For example, on names $0,\ldots,9$ take
$$
\begin{aligned}
 W&=(0,1,2)(3,4,5)(6,7,8),\\
 C&=(0,4)(1,5,7)(2,6)(3,9,8).
\end{aligned}
$$
Here $t=3$, $s=1$, $b=f=4$, and the full group has order three.
The incidence matrix is
$$
 \begin{pmatrix}
  1&1&0&0\\
  1&1&1&0\\
  1&0&1&0\\
  0&1&1&1
 \end{pmatrix}.
$$
Even after deleting the fixed-name column and its incident row
the remaining matrix has no row or column of weight one. The
example checks that the group test permits a nonempty part after
all such deletions. The determinant alone tests the abelianization.

[Sign substitution, incidence, determinant and group checks](verify_positive_klein_cube.py)

## Two independent labels in nine sites

The example gives a substitution in *arbitrary* ambient words.
Use the first nine sites with their three $W$ triples. Use just
$(0,4)(1,5,7)(2,6)$ internally in $C$. The remaining sites
$3,8$ may occur anywhere in other $C$ cycles. The exact effect of
the nine rows of (2) on the outside is
$$
           z_{C^{-1}3}=z_3,\qquad z_{C^{-1}8}=z_8 .             \tag{7}
$$
There is no relation between $z_3,z_8$ from the seven internal
rows, and all seven internal labels are determined. In particular
a run of these exposed sites in a $C$ cycle propagates a label
without changing it, even when the two sites of a single copy
are far apart.

Indeed write $a,b,c,d,e,f,g,h,i$ for the nine labels in order.
Rows $0,1,2$ give $e=c^{-1}b^{-1}$, $h=a^{-1}c^{-1}$,
$g=b^{-1}a^{-1}$. Rows $4,5,6$ give $f=a^{-1}d^{-1}$,
$d=c$, $i=c a c^{-1}$. Row $7$ now gives
$a^{-1}c^{-1}=a b c a^{-1}c^{-1}$, so $b=a^{-1}c^{-1}$.
Thus
$$
 a=d^{-1} i d,\qquad
 (z_0,\ldots,z_8)=(a,b,d,d,a,b,d,b,i).
$$
Rows $3,8$ give (7). The ten-site example follows at once by
including $9$ in the same external cycle and using $W9=9$.
This substitution controls the group equations. The cycle sum in
(1) still has to be enforced separately when combining copies.
