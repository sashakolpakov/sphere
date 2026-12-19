# Empty three-cycles can carry variation at full binary rank

In the [independent three-cycle problem](three-cycles-in-the-independent-common-return.md),
two solutions can have the same outside pairs and distinct inside
pairs even after all internal orbits of length prime to three have
been specified. Here is an example on 165 names. The two solutions
are nonconjugate, both coefficient pairs are transitive with the
cycle equality, and the signed determinants are both $9$. Thus the
example passes the binary rank test. Every instance of the general
construction below has a quotient of order three, so none passes
the full group test.

## A family from a cube root and an automorphism

Use rightmost-first compositions. On $m>0$ indices let $w$ consist
of three-cycles and take a permutation $\tau$ such that
$$
  q=\tau^3,\qquad \ell=qw,\qquad \ell^2=1.
$$
Write $r=wq=w\ell w^{-1}$ and $s=\tau q\ell\tau^{-1}$.
Choose $\lambda$ commuting with $q,w$ such that
$$
                     \sigma=\tau\lambda,\qquad \sigma^3=q.       \tag{1}
$$
The identity always qualifies.

Use eleven names per index, tagged $t,y,z,h,b,e,d,a,u,v,c$.
Make the involutions $A,J$ by the following pairs for every $i$.
An entry paired to itself is fixed.

| $A$ | $J$ |
|---|---|
| $t_i,b_i$ | $t_i,d_{\lambda i}$ |
| $y_i,e_i$ | $y_i,u_{\lambda i}$ |
| $z_{\tau i},d_i$ | $z_i,v_{\lambda i}$ |
| $h_i,a_i$ | $h_i,c_{\lambda^{-1}i}$ |
| $u_i,v_{qi}$ | $b_i,e_{qi}$ |
| $c_i,c_{ri}$ | $a_i,a_{\ell i}$ |

Give $Z$ these disjoint cycles for every $i$,
$$
 (d_i\ t_{\tau i}\ v_{qi}),\qquad (e_i\ z_i),\qquad
 (y_i\ c_i\ b_i),\qquad (h_i\ u_{qi}\ a_{w^{-1}i}).
$$
Set $W=ZA,\ Y=ZAZ^{-1},\ K=ZJ$. Then $Y^2=1$, $W=Y^{-1}Z$
and $K^2=YKZ$. For the last identity it suffices to check that
$JZ$ takes $J$ pairs to $A$ pairs. In table order the images are
$$
\begin{array}{cc}
 z_{\lambda^{-1}\tau^2 i}& d_{\lambda\tau\lambda i}\\
 h_{\lambda i}&a_{\lambda i}\\
 b_{q^{-1}i}&t_{q^{-1}i}\\
 y_{\lambda^{-1}q i}&e_{\lambda^{-1}q i}\\
 u_{\lambda i}&v_{\lambda q i}\\
 c_{\lambda^{-1}w i}&c_{\lambda^{-1}w\ell i}.
\end{array}
$$
In the first line $\tau\lambda\tau\lambda=\lambda^{-1}\tau^2$
by (1). Thus $JZJ=AJZ$.

Take $U$ to be the names tagged $t,y,z,h$. Both $AU$ and $JU$
are disjoint from $U$, with all pairs wholly outside $U$ fixed
as $\lambda$ varies. On $U$, the $W$ cycles are $(t_i\ y_i\ z_i)$
and the $w$ cycles on the $h$ names. Also $Kt_i=t_{\sigma i}$,
and $K$ takes all other names of $U$ outside it. Thus there are
$m/3$ empty cycles when all of $U$ varies and $\sigma$ has only
cycles of lengths divisible by three. In the terminology of the
three-cycle argument $y_i$ has type II with partner
$JZy_i=h_{\lambda i}$. Indeed $JZ h_{\lambda i}=y_{qi}$, so
the two successive type II steps implement the prescribed cube
through an empty cycle.

## Testing the coefficients

On the other seven tags, $W$ runs through the list
$b,v,a,u,d,e,c$ cyclically. Its seventh power on $b$ is $rs$.
Hence
$$
 c(A)=5m+c(r),\qquad c(Z)=4m,\qquad c(W)=m+c(w)+c(rs).
$$
Since $q\ell=\ell w^{-1}\ell$ we have $c(s)=c(w)$.
The cycle equality for $Y,Z,W$ is equivalent to
$c(r)+c(s)+c(rs)=m+2$.

Transitivity of $Y,Z$ is equivalent to transitivity of $r,s$.
To see this use $A,W$ as generators and label the names as follows.
$$
 \begin{array}{c|c}
 \text{tags at }i&\text{label}\\ \hline
 t,y,z,b,e,c&i\\
 d,u&\tau i\\
 v&\tau^{-2}i\\
 a,h&\tau\ell i
 \end{array}
$$
Within a label, $b$ reaches $t,y,z$ and hence $e,d$. It reaches
$v,a$ by the first two $W$ steps, $h$ via $a$, and $c,u$ via
$e,d$ respectively. The only changes of label by the generators
are by $r,s,s^{-1}$, and all $r,s$ steps occur, on $c,a$
respectively.

There is also a direct counting limitation of the construction.
The permutations $\lambda$ are among the automorphisms of the
action of $q,w$. For $b$ joint orbits the number of choices is
at most $b!\,2^m$, since an orbit permutation and one image per
orbit suffice. In particular at most $m$ choices occur when
$q,w$ are transitive.

## Signed obstruction and determinant reduction

The native relations are $x_i x_{Ki}=x_{Zi}$. In additive
notation modulo three, set the values on each tag by
$$
 \begin{array}{c|ccc}
 \text{tags}&t,y,z,c&h,d,u,v&b,e,a\\ \hline
 x&1&-1&0
 \end{array}
$$
They are opposite on $J$ pairs. At representatives $t,y,z,h,b,a$
of these pairs the differences $x_i+x_{Ki}-x_{Zi}$ are respectively
$3,0,0,0,0,0$. The other ends give their negatives. Thus the
native group maps onto the cyclic group of order three for every
choice in (1).

In fact the signed determinant is always divisible by **nine**.
For $P_\alpha f(i)=f(\alpha i)$ its absolute value is
$$
 \left|\det\left[
 (I+P_q-P_r)(I+P_\sigma+P_{\sigma^2}+P_q)-P_q
 \right]\right| .                                               \tag{2}
$$
Here the determinant has order $m$ in place of $11m$.

Work with the integral abelian presentation. Adding the two
relations at a $J$ pair gives $x_i+x_{Ji}=0$, and at a fixed
point the single relation gives $x_i=0$. Keep one original
relation per transposition after those eliminations. Denote the
values on $t,y,z,h,b,a$ by $T_i,L_i,N_i,H_i,B_i,E_i$ respectively.
The $t,z,b$ rows give
$$
 N_{\sigma^2 i}=-T_i-T_{\sigma i},\qquad
 N_{qi}=T_i-B_i,\qquad L_i=B_i+N_{qi}=T_i.
$$
Consequently $B_i=T_i+T_{\sigma i}+T_{\sigma^2 i}$.
The $h$ row at $\lambda i$ gives
$$
 \widehat H_i:=H_{\lambda i}=-B_i-T_{qi}.
$$
The $a$ rows give $E_i=H_{wi}-H_{q^{-1}i}$. This formula is
automatically skew under $\ell$, also giving zero at a fixed
point. Finally the $y$ row at $qi$ says
$$
                 T_{qi}+\widehat H_{qi}+\widehat H_i
                         -\widehat H_{ri}=0 .
$$
Indeed $K y_j=a_{\ell\lambda j}$ and $Zy_j=c_j$.
These are unit eliminations leaving exactly (2) up to sign.

Every row and column of the reduced matrix sums to three.
The primitive vector of ones generates a stable direct summand
of the underlying abelian group, with multiplier three. On the
free quotient by that summand the induced matrix is singular
modulo three. Indeed the coordinate sum modulo three descends
to a nonzero functional since $3\mid m$, and it annihilates the
image. This supplies the second factor of three.

## Two explicit choices

Number the indices from zero and take $w=(0\ 1\ 2)(3\ 4\ 5)\cdots$.
For $m=15$ use these image lists and compare the indicated
$\lambda$ with the identity.
$$
 \begin{array}{c|rrrrrrrrrrrrrrr}
  \tau&1&2&3&6&0&8&14&12&13&11&7&10&4&9&5\\
  \lambda&1&2&0&6&7&8&14&12&13&11&9&10&4&5&3
 \end{array}
$$
Both choices satisfy (1), and $\lambda$ in the table has no fixed
points. The entire $U$ varies between them. In both cases the
only internal $K$ cycle has length 15. It meets the fifteen
$(t_i\ y_i\ z_i)$ cycles and misses the five $h$ cycles.
The remaining $W$ lengths are $7,28,70$. The $A$ and $Z$ cycle
counts are $84,60$, giving the cycle sum $167$. Both $A,W$
and $J,W$ are transitive in each case. The common centralizer
of $A,Z$ is trivial, so the two solutions are nonconjugate.
Each signed matrix $I+P_K-P_Z$ has determinant $9$.

A smaller comparison uses $m=6$ and image lists
$\tau=(3,2,0,5,1,4)$ and $\lambda=(1,2,0,5,3,4)$, again
compared with the identity. The internal length is six and
both signed determinants are $-9$. The numerical solutions
differ but are conjugate by one of the two automorphisms of
the common coefficients.

[Exact checks of the two pairs, centralizers and integral elimination](verify_empty_three_cycle_variation.py)
test every possible root image for an automorphism of the
transitive coefficient action and use fraction-free elimination
on the original and reduced matrices separately.
