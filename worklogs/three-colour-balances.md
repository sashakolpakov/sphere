# Three pair balances for the colours of a third permutation

Fix a connected plane pair $A,B$ on $n$ sites and let
$$
   D=A^{-1}B,\qquad (a,b,d)=(c(A),c(B),c(D)),\qquad a+b+d=n+2.
$$
Write $\Lambda=\mathbb Z^n/\mathbb Z\mathbf1$. For a permutation
or a colouring $P$, write $T_P$ for the cycle-constant or
colour-constant lattice in $\Lambda$, using as a basis the
indicators of all but one class. Brackets $[X,Y,Z]$ below denote
the absolute determinant in $\Lambda$ of the concatenated bases
of $T_X,T_Y,T_Z$, always with a square list.

We use the [positive permutation sum](positive-third-permutation-sum.md)
and its notation for plane triples. The integral test on $C$
means being a plane triple with $[A,B,C]=1$. In the
[three-generator mother](a-three-cycle-on-the-generators-of-the-free-mother.md)
one must in addition check the group and the extra conjugator.

## Only compare pairs of colours

Choose three onto colourings $\alpha,\beta,\gamma$ with $d,b,a$
colours respectively. Their names within each bank are immaterial.
Compare the two lists on the sites
$$
 p_i=(\alpha_i,\beta_i,\gamma_i),\qquad
 q_i=(\alpha_i,\beta_{A^{-1}i},\gamma_{B^{-1}i}).
$$
Use the following tests.

1. $[\alpha,\beta,\gamma]=1$.
2. The two lists have equal multisets on each of the three
   projections to a pair of coordinates.
3. $[A,B,\alpha]\ne0$, and the incidence graph of $A$ cycles
   and $\beta$ colours is connected.

These triples of **unlabelled colourings** are in bijection with
the named $C$ passing the integral test. The recovered permutation
is the unique one with $p_i=q_{Ci}$ for every $i$. In particular
all triples in the first list are distinct.

Equivalently, using the ordinary dot product on site vectors, test
2 consists of three zero pairings
$$
 T_\alpha^t(1-A)T_\beta=0,\quad
 T_\alpha^t(1-B)T_\gamma=0,\quad
 T_\beta^t(1-D)T_\gamma=0.                                       \tag{1}
$$
These matrices count differences of the two projections.
The omitted indicators can be restored since all the differences
have zero totals in each individual coordinate.

### Why the comparisons recover a bijection

Form $P$ by taking the all-ones column followed by the chosen
indicator columns of the three coordinates of $p$, and similarly
$Q$ from $q$, omitting the same colours. Both are $n$-square.
Test 2 gives $P^tP=Q^tQ$ since individual colour totals already
agree. By test 1 the matrix $QP^{-1}$ is integral. It is orthogonal
and fixes the all-ones vector, hence is a permutation matrix $C$.
This gives the required row registration, unique by independence.
In particular, for
$$
                          E=A^{-1}C,\qquad F=B^{-1}C
$$
we have $T_\alpha\subset T_C,T_\beta\subset T_E,T_\gamma\subset T_F$
and $c(C)\ge d,c(E)\ge b,c(F)\ge a$.

### Why no extra cycles survive

The first condition in test 3 implies that $D,E$ are transitive
together. Indeed if $u$ is fixed by both, then $Au=Bu=Cu$.
Thus $u$ lies in $T_D$ modulo constants, and $(1-A)u$ annihilates
$T_\alpha$ since $Cu=Au$ and $C$ fixes $T_\alpha$. It also
annihilates $T_A,T_B$ since $Au=Bu$. These three lattices span
over the rationals by test 3. Hence $Au=u=Bu$, forcing constancy.

Since $D^{-1}E=F$, Euler gives $d+c(E)+c(F)\le n+2$. It follows
that $c(E)=b,c(F)=a$, making $\beta,\gamma$ exactly the cycle
partitions of $E,F$. The second condition in test 3 now says
$A,E$ are transitive together, equivalently $A,C$ are. Euler gives
$a+c(C)+b\le n+2$, hence $c(C)=d$ and $\alpha$ is exactly the cycle
partition of $C$. The nonzero determinant in test 3 therefore also
forces $B,C$ transitive. The cycle counts give both plane equalities.

### The two determinants agree

For any plane triple put $t=[A,B,C]$ and $t'=[C,E,F]$. Then
$$
                               t t'=t^2.                         \tag{2}
$$
To see this, use $u^t(1-C)v$ on $\Lambda/T_C$. This form is
unimodular by cyclic differences. Use rows from $T_A,T_B$ and
columns from $T_E,T_F$. The resulting absolute determinant is
$t t'$ by change of basis. The diagonal blocks vanish since
$(1-C)T_E=(1-A)T_E$ and $(1-C)T_F=(1-B)T_F$. Each other block
has absolute determinant $t$. In fact $(1-A)T_E$ is the full
annihilator of $T_A+T_C$ by
[incidence duality](third-permutation-alternating.md#passage-in-both-directions),
and their bases span a primitive summand by the spanning tree
minor of the $A,C$ incidence graph. Thus its pairing with $T_B$
gives absolute determinant $t$. Use $B,C$ for the other block.

For our recovered $C$, $t\ne0$ by test 3 and $t'=1$ by test 1.
Hence (2) gives $t=1$. Conversely any integral pass gives all
three tests on taking the classes of $C,E,F$. Test 1 follows
from (2), the actual registration gives test 2, and connectivity
in test 3 follows from $\langle A,E\rangle=\langle A,C\rangle$.
This proves the bijection.

## The cut space fixed by one colouring

For any successful triple, the first comparison in (1) gives
over the rationals
$$
        T_A+T_\beta=(1-A)^{-1}\operatorname{Ann}(T_A+T_\alpha),  \tag{3}
$$
where the inverse denotes preimage. Indeed $T_A$ is the kernel
of $1-A$ and the image of $T_\beta$ has dimension $b-1$ by
connectivity. The annihilator has the same dimension since
$T_A,T_\alpha$ are independent modulo constants. Thus one
colouring fixes the cut space of the incidence graph of $A$
cycles and $\beta$ colours, modulo constants, before choosing
the second colouring. The same argument describes $T_B+T_\gamma$
from $\alpha$ and $T_D+T_\gamma$ from $\beta$.

Two comparisons alone can fail even when both $P,Q$ are
unimodular. In zero-based image notation take
$$
 A=(0,2,3,1),\quad B=(1,2,0,3),\qquad
 \alpha=0011,\quad\beta=0010,\quad\gamma=0110.
$$
Here the first two comparisons in (1) hold and the third fails.
All three separate determinants below equal one.


## An exact sum with independent weights on the colourings

Now use **labelled** onto colourings with the same respective
numbers of colours, and compare the *whole* lists. Let $I$ be
one if the multisets of triples agree and zero otherwise. Put
$$
 h_0=[A,B,\alpha],\qquad
 h_1=[A,D,\beta],\qquad h_2=[B,D,\gamma].
$$
For every real $s>0$,
$$
       \frac{1}{d!\,b!\,a!}\sum_{\alpha,\beta,\gamma}
                 h_0^s h_1^s h_2^s I
          =\sum_{C\ {\rm plane\ triple}}[A,B,C]^{3s}.            \tag{4}
$$
In particular $s=2/3$ gives the leading coefficient of the
positive sum. The factors in front of $I$ each depend on only
one colouring.

Indeed when $I=1$ choose any matching $p_i=q_{Ci}$. If $h_0,h_1$
are positive, the preceding argument forces all the cycle counts.
Here $h_1>0$ guarantees the connectivity of $A,\beta$. Hence $C$
is a plane triple with $t=h_0>0$, and (2) gives $t'=t>0$.
In particular the $p_i$ are distinct and the matching is unique.
The square-weight formula (4) of the
[positive sum](positive-third-permutation-sum.md#the-square-weight-holds-on-an-entire-face)
applied to the three common left translates of $1,A,B,C$ making
$1,A,B$ respectively the identity gives $h_0^2=h_1^2=h_2^2$.
Conversely a plane triple with $t>0$ gives exactly $d!\,b!\,a!$
labelled colourings, since each colour bank independently labels
its cycles. This proves (4).


[Checks of the three comparisons, the recovered permutation, and
the independent weights](verify_three_colour_balances.py)

On 80 fixed pairs through four sites the verifier tests 8,192
triples of unlabelled colourings against direct permutation tests,
including two positive weights above the unimodular case.
