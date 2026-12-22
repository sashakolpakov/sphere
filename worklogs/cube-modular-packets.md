# Two order-three returns in a three-block twisted cube

Work in the [three-letter twisted cube](three-letter-square-root.md)
of the flag mother $\Gamma=A_4*_{C_3}S_3$. Use rightmost-first
products, write $c$ for the cycle count and $o$ for the number
of joint orbits. A prefix $T$ of a full cycle $B$ on $f\ge1$
sites has $c(T)+c(BT^{-1})=f+1$. Its cycles form a noncrossing
partition in $B$ order and inherit that order.

Fix $B$.
Take $R,T$ with $RT=B$ and $c(R)+c(T)=f+1$. Choose an involution
$w$ and require
$$
 d=w B^{-1},\qquad p=w T^{-1},\qquad d^3=p^3=1 .
$$
Thus $p=dR$ and $w=pT=dB$. Form three layers, numbered 0, 1, 2.
Use the permutations with these block actions and transports in
source-block order.
$$
 \begin{array}{c|c|c}
 &\text{on blocks}&\text{transports}\\\hline
 Z&(0\ 1)&1,R,T\\
 Y&(0\ 2)&1,T,1\\
 h&(1\ 2)&d,1,p
 \end{array}
$$
These tables are [imprimitive cube actions](a-tree-of-coefficient-returns-for-imprimitive-twisted-cubes.md)
when $f>1$. The coefficients are transitive since $Z^2,YZY$ induce
$R,T$ on block 0.
The first return of $ZY^{-1}$ to block 0 is $R$. Consequently
$c(Y)+c(Z)+c(Y^{-1}Z)=f+c(T)+c(R)+c(T)+c(R)=3f+2$.
For $h^3=YhZ$ compare $d^3=1$, $p=dR$ and $p^2=T p T$,
the last by $(pT)^2=1=p^3$.

**Claim.** Suppose the binary system $x_i+x_{hi}+x_{h^2i}=x_{Zi}$
has corank one. This condition is necessary when the full cube group
is $C_2$, since that group has just two homomorphisms to $C_2$.
Then $w$ is noncrossing in $B$ and
$c(T)=c(w)$. Each orbit of $p,w$ then has at most six sites.
There are at most $12^f$ passing pairs $(T,w)$ for fixed $B$.
Indeed $T$ is a prefix, with at most $4^f$ choices by the Catalan
count. One of three symbols per site records $w$, specifying a
fixed point or the opening or closing end of a noncrossing pair.
Here $h^6=1$ and $h^4$ need not be the identity.

## The binary subspace

Work over the binary field. Let $H$ be the space of functions constant
on each $d,p$ orbit, and $K$ the functions summing to zero on every
$d$ cycle and every $p$ cycle. Their intersection is zero since the
cycles have odd length. Put $q=o(d,p)$. Orthogonality to the two cycle
indicator spaces gives
$$
 \dim H=q,\qquad \dim K=f-c(d)-c(p)+q.
$$

For $a\in H$ and $b\in K$ give the three blocks the values
$$
 x_{0,i}=a_i+b_{di},\quad x_{1,i}=a_i,\quad x_{2,i}=a_i+b_{pi}.
$$
The first block equation is automatic by $d^3=1$, and a fixed
point contributes $b_i=0$. The second reads $a_i+b_{pi}=a_{Ri}+b_{dRi}$
and holds since $R=d^{-1}p$. The third reads
$a_i+b_i=a_{Ti}+b_{pTi}=a_{wi}+b_{wi}$ using $p^3=1$.
The assignment is injective. Thus the edge difference map
$$
 H\oplus K\longrightarrow \mathbf F_2^{\,|w|},\qquad
 (a,b)\longmapsto ((a+b)_i+(a+b)_{wi})_{\{i,wi\}\text{ transposed}}
$$
has nullity at most one, hence exactly one since $(a,b)=(1,0)$
belongs to its kernel. Here $|w|=f-c(w)$.

## The two plane inequalities

Use the Euler inequality $c(d)+c(p)+c(R)\le f+2q$ for $R=d^{-1}p$.
The dimension estimate gives
$$
 f-c(T)=c(R)-1
 \le f-c(d)-c(p)+2q-1\le f-c(w).
$$
Thus $c(T)\ge c(w)$. On any $p,w$ orbit with $r$ fixed points of $w$,
Euler for $T=p^{-1}w$ gives
$$
 c(T)-c(w)\le 2-c(p)-r
$$
using counts restricted to this orbit. The number $c(p)+r$ is
positive even since all $p$ cycles have odd length. Therefore
$c(T)=c(w)$ globally. All inequalities are equalities. In particular
$c(p)+r=2$ on every orbit, implying the size bound, and the
difference map is onto.

## Noncrossing of the involution

Let $\ell$ count $p,w$ orbits without fixed points of $w$. On each
such orbit take the sum of all the output edge bits. This map from
the edge space is onto $\mathbf F_2^\ell$ by disjointness. The $K$
part contributes zero since this sum uses all sites of the orbit
once and $b$ sums to zero on each $p$ cycle. Thus $H$ alone
surjects, with constants in the kernel, and $q-1\ge \ell$.

If $r_0$ is the total fixed point count of $w$, then
$c(p)=2\ell+r_0=2\ell+2c(w)-f$. Equality in the first Euler inequality
gives
$$
 2q=c(d)+c(p)+1-c(w)=2\ell+c(d)+c(w)+1-f.
$$
This forces $c(d)+c(w)\ge f+1$. Since $d=wB^{-1}$ with $B$ full,
we have equality, as required.

The [direct check](verify_cube_modular_packets.py) constructs the
three-layer permutations and tests the subspace and noncrossing
conclusions through nine sites per block.
