# Two cubic banks and a common prefix of opposite orders

Use the [braid word in the free mother](matching-cycles-of-the-braid-word-in-the-free-mother.md).
Consider three permutations $G,H,P$
of $q$ names. Both $G^3=1$ and $H^3=1$, with fixed points allowed.
Use rightmost-first permutations and count all cycles in $c$.
Require
$$
 c(PHG)+c(PH^{-1}G^{-1})+2c(P)=2q+2.                           \tag{1}
$$
Test the presentation
$$
 \mathcal D=\langle x_i\mid
 x_{P i}=x_{GH i} x_{G^2H i} x_{GH^2 i} x_{G^2H^2 i}
                           \quad (1\le i\le q)\rangle .          \tag{2}
$$
It maps onto $C_3$ by taking all letters equal. The desired test
is equality of all the letters in $\mathcal D$, equivalently
$\mathcal D\cong C_3$.

Let $D_q$ count triples satisfying both tests up to simultaneous
renaming. Then
$$
                         D_q\le 864q\, S_{36q}\qquad(q\ge2).
                                                                    \tag{3}
$$
The common-prefix construction below makes (1) automatic while
permitting arbitrary orders on the unique matching of a tree.
The [order-three theorem](order-three-in-the-product-of-the-braid-generators.md)
now gives $D_q\le C^q$ for an absolute $C$, and in fact excludes
the common-prefix case for $q>1$. The stronger numerical
restrictions and the full group calculation are given here.

## The imprimitive action and its matching

On two banks of size $q$ put
$$
 K=(G,H),\qquad T(+i)=-i,\qquad T(-i)=+(Pi),\qquad
 U=T K^{-1},\qquad V=K^2 T^{-1}.
$$
Here $K$ preserves the banks. In the free coordinates $K=VU$
and $T=UK$ one has
$$
 W=UVU(VUV)^{-1}=T^2 K^{-3}.
$$
Consequently $W=T^2=(P,P)$ on these names,
$Y=W^{-1}U=T^{-1}K^{-1}$, and $V=T Y T^{-1}$.
Thus the second table may be taken to be $(Y,W)$ with matching
$T$. In particular the two copies of every $P$ cycle
are matched to each other. The cycles of $U$ are read from
the first return $PH^{-1}G^{-1}$ on the plus bank. The cycles of
$Y$ can equally be counted on $TK$, whose first return is $PHG$.
This gives the numerical equality (1).

Write $Z=U$. The numerical square $K^2=Y K Z$ follows directly.
In its presentation $v_i v_{K i}=v_{Z i}$, substitute $Kj$ for
$i$ to obtain
$$
                     v_{T j}=v_{K j}v_{K^2 j}.
$$
The rows starting on the plus bank eliminate all minus letters,
in that order of multiplication. The other rows give exactly (2).

Finiteness forces the actions just used to be transitive. First
$G,H,P$ act transitively since distinct joint orbits of sites
would give a surjection onto $C_3*C_3$. Hence $K,T$ act
transitively. For a function $h$ constant under $Y,Z$, the values
$v_i=h_i^{-1}h_{K i}$ solve the square rows, since
$K^2=Y K Z$. Taking real additive values forces $h$ constant
also under $K$, hence constant. This gives transitivity of the
first table, and of the second since $Y=W^{-1}U$.

## Reading the order-three lift

By the [prefix extension](realizing-selected-permutation-cycles-in-the-six-word-action.md),
$Y,Z$ are prefixes of some full order. Number this order cyclically
and use the [three-block construction](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three)
for the square. The resulting named action of the free subgroup
of the flag mother has $6q$ sites, and its point stabilizer modulo
the normal closure of the prescribed first returns is (2).
Pass to the kernel of that quotient inside the stabilizer.
The new stabilizer has index three in the old one and is generated
by the same transported returns. Indeed each old cyclic intersection
already lies in the kernel, so none of the first return lengths
increase. This gives a passing action on $18q$ sites and the
flag count at $36q$ tetrahedra.

There are at most 48 colour and shore readings. The order-three
deck subgroup belongs to the simultaneous centralizer on $18q$
sites. That group has size at most $18q$ by transitivity. Hence
there are at most $9q$ candidate order-three subgroups since
each uses two distinct nonidentity elements. The orbit quotient
recovers the named three-block action. For $2q\ge3$ the first two
transports in that construction determine the three blocks up
to common rotation, and the last recovers $K,Y,Z$ up to the
same rotation. This recovers $T=ZK$. There are at most two choices
of the plus bank since $T$ exchanges banks and $K$ preserves
them in a transitive action. The identification of the minus
bank is then given by $T$, and $K,T^2$ recover $G,H,P$ up to
simultaneous renaming. This proves (3).

## Restriction from the integral permutation

For the $2q$-site matrix $M$ of the
[order-three theorem](order-three-in-the-product-of-the-braid-generators.md),
$|\det M|=3$ by the elimination above. Its image over the
integers consists exactly of vectors whose entries on the two
banks have equal sums modulo three. Indeed $M$ has two positive
terms on the input bank and one negative on the other in each
column, and this condition has index three. Hence every column
of $EL$ in that theorem lies in the image. Its integral
hypotheses hold.

In fact the permutation $\alpha$ there exchanges the two banks
of cycle indicators. For input of one cycle on the plus bank,
$Mx=E L a$ gives $2s_+-s_-=3$, $2s_- -s_+=0$ for the two sums
of coordinates of $x$. Thus $s_+=2,s_-=1$, and subtracting $2a$
from the cycle sums puts the response on the minus bank. The
other direction is the same. By that theorem $\alpha$ is an
involution, and the determinant identity $3=d^2 3^b$ gives one
pair of singleton cycles. Consequently
$$
           c(G)=c(H)=c(P)=(q+2)/3,
$$
where $2c(P)=c(K)$ follows from $W=T^2=(P,P)$. Each of $G,H$
has exactly one fixed site. The exponential bound follows since
$K,T$ recover the two banks up to exchange. The common-prefix
case below would require $c(P)=(q+1)/2$, hence $q=1$.

## Opposite orders on one subset

Take $q=2m-1$ and put
$$
           B=H^{-1}GH,\qquad A=HB=GH,\qquad J=BH .
$$
Suppose $A$ is full, so $J$ is full too. With $\preceq$ denoting
a prefix in transposition length, take
$$
       R\preceq J,\qquad R^{-1}\preceq A,\qquad
       c(R)=m,\qquad P=A R.                                      \tag{4}
$$
In particular $R$ can be one $m$-cycle with the other sites
fixed, provided its support has opposite induced orders in
$A$ and $J$, taking the $J$ order. A matching of $m-1$ pairs
noncrossing in both orders is another possibility.

Indeed $A^{-1}G^{-1}H^{-1}=J$ since $G^3=H^3=1$.
Thus $PHG$ is conjugate to $R J^{-1}$ and
$PH^{-1}G^{-1}$ to $R$. By (4), all three cycle counts
$c(P),c(PHG),c(PH^{-1}G^{-1})$ equal $m$, proving (1).
In letters $z_i=x_{A i}$ the entire test now reads
$$
                    z_{R i}=z_i z_{B i} z_{H i} z_{J i}.         \tag{5}
$$
If one numbers $A$ in advance there are at most $q$ readings
per simultaneous class. The recovered $G,H,P$ give $B,J,R$
uniquely.


### Permuting one perfect matching in a fixed tree

There is an equivalent input for the single $m$-cycle case of
(4), $m\ge2$. Set
$$
           L=R^{-1}J,\qquad O=P L=A J=(H G)^{-1}.
$$
Then $O$ is full and $c(P)=c(L)=m$, so the incidence graph of
$P,L$ is a tree with $q$ edges. The support $S$ of $R$ has to
meet every $P$ cycle and every $L$ cycle, since $P R^{-1}$ and
$R L$ are full. Thus $S$ is the unique perfect matching in this
tree. Uniqueness follows since two different perfect matchings
would differ on a union of cycles.

Conversely start with any such pair $P,L$ and its perfect
matching $S$. For **every** cyclic order $R$ of $S$ extended by
the identity, $A=P R^{-1}$ and $J=R L$ are full. Indeed the
first visits to $S$ follow $R^{-1}$ and $R$ respectively, using
all the intervening sites once. The cycle counts give (4).
It remains to obtain a permutation $H$ satisfying
$$
         H^3=1,\qquad H A H^{-1}=O^{-1},\qquad H J H^{-1}=A.
                                                                    \tag{6}
$$
In that event $G=A H^{-1}$ satisfies $H G=O^{-1}$ and $G^3=1$.
Indeed $J=H^{-1}A H=H^{-1}G H^2$, so $A J=G^2 H^2=O=G^{-1}H^{-1}$,
as required. Conversely the original permutations satisfy (6).
For fixed $R$ the first conjugation in (6) leaves at most $q$
choices.

One can test (6) by matching repeated blocks of the same pair of
lengths. Write $s_t=R^t s_0$ with $t$ cyclic modulo $m$, and let
$a_t,b_t$ be the lengths at $s_t$ of $P,L$. In the $A$ order,
the list $P s_t,\ldots,P^{a_t}s_t=s_t$ is followed by the list
at $t-1$. In the $J$ order the list $s_t,\ldots,L^{b_t-1}s_t$
is followed by the list at $t+1$. By (6), $H$ takes the first
order to $O^{-1}$ and $H^{-1}$ takes the second to $O^{-1}$.
Thus fixing the length sequence and two cyclic origins cuts the
$O^{-1}$ order into two prescribed families of lists $I_t,D_t$,
with lengths $a_t,b_t$ and the respective orders of their indices.
For a proposed bijection $s_t\leftrightarrow t$, send the $P$
list to $I_t$ and send $D_t$ to the $L$ list, in order.
Require those prescriptions to agree, and require $H^3=1$.
These conditions are sufficient for (6), since the first order
gives $H A H^{-1}=O^{-1}$ and the second gives
$H^{-1} J H=O^{-1}$. Furthermore the last member of $I_t$ always
maps to the first of $D_t$, independently of $s_t$, by $H^3=1$.
Only the registration of equal-length pairs can have more than
exponential cost here, since each length sequence sums to $q$.

## An exact integral check before testing the group

Here $P$ is arbitrary again. For $L=G,H,P$, let $E_L$ have
the cycle indicators of $L$ as columns. Write $D_G,D_H$ for
the diagonal matrices with entries cycle length divided by
three. Let $f$ be the total number of singleton columns of
$E_G,E_H$. On column vectors write $P^*x$ for $(x_{Pi})_i$.
Put
$$
         M=[E_G\ -E_H],\qquad C=E_P^\top M,\qquad
         \mathcal L=\ker_{\mathbb Z} C.
$$
A necessary condition for (2) to give $C_3$ is that $C$ map
onto $\mathbb Z^{c(P)}$. In particular at least one of $G,H$
must have a fixed point, since otherwise every column sum
of $C$ is divisible by three.

Here is the formula. Without full row rank of $C$ the
abelianization is infinite. Otherwise let $j$ be its image
index. For $v=(s,t)\in\mathcal L$, solve
$$
                   (1-P^*)y_v=Mv
$$
over the integers by starting with zero at one site per cycle.
In any integral basis of $\mathcal L$ form the matrix of
$$
 B(w,v)=w^\top
 \begin{pmatrix}
   E_G^\top y_v-D_G s \\
   2D_H t-E_H^\top P^* y_v
 \end{pmatrix}.
$$
Changing the starts changes the column by an element of
$\operatorname{im} C^\top$ and hence has no effect.
The absolute determinant of the abelian presentation is
$$
         3^f j^2 |\det B|,\qquad
         B(v,v)=\tfrac12(s^\top D_G s+t^\top D_H t).            \tag{7}
$$

To prove this, write $N_G=E_G D_G^{-1}E_G^\top-1$
for $x\mapsto (x_{Gi}+x_{G^2 i})_i$, and likewise for $H$.
Then $N_H^{-1}=\tfrac12 E_H D_H^{-1} E_H^\top-1$ and
$|\det N_H|=2^{c(H)}$. The abelian matrix is
$N_H N_G-P^*$. Consider instead the square system
$$
 (1-P^*)x=Mv,\quad E_G^\top x-D_G s=0,\quad
                  2D_H t-E_H^\top P^* x=0.
$$
Eliminating $s,t$ shows that the absolute determinant of this
system is $3^{-f}$ times the original one. Eliminate the
differences of $x$ on each $P$ cycle over the integers, keeping
one common variable per cycle. The remaining top rows are $Cv=0$.
The columns of the common variables in the remaining bottom
rows are $C^\top$, and on $v\in\mathcal L$ those rows restricted
against $w\in\mathcal L$ give exactly $B(w,v)$. Extend a lattice
basis of $\mathcal L$ to an integral basis of the ambient lattice,
possible since the image of $C$ is free. Using this basis on
both sides of the bottom block, expansion along the top rows
and common columns contributes $j$ each time. If the row rank
is deficient, the top rows are dependent. This proves the
determinant formula.

Finally
$\langle Mv,y_v\rangle=\|Mv\|^2/2$ by permutation invariance of
the norm. Substitution in $B(v,v)$ gives the second formula
in (7), since $E_G^\top E_G=3D_G$ and similarly for $H$.
The only denominators in $B$ come from the $f$ diagonal
singleton entries, each a rank-one contribution divided by
three. Multilinearity gives $3^f\det B\in\mathbb Z$ since no
term uses any one rank-one contribution twice. Therefore $j^2$
divides the absolute determinant and order three requires $j=1$.

[Checks of the bank transports, order of letters, prefix identities,
and lattice determinant](verify_two_cubic_banks.py)
