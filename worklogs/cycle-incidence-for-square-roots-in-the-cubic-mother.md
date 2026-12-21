# Three choices of slope when the root consists of triples

Use rightmost-first permutations and read products in traversal order.
In the notation of [independent return replacements](independent-return-replacements-in-the-cubic-mother.md)
let $m=3q$ and let $K$ consist of $q$ genuine triples. Put
$$
 T=ZK,\quad Y=T^{-1}K^{-1},\quad H=Z,\quad P=HK=T.
$$
Then $K^2=YKZ$. Conversely, at fixed $Y,Z$ the numerical roots of
this type correspond exactly to square roots $T^2=ZY^{-1}$ for
which $Z^{-1}T$ consists of triples. Retain transitivity of $Y,Z$
and $c(Y)+c(Z)+c(Y^{-1}Z)=m+2$ for the counting application.
The group calculation itself does not need those hypotheses.

The group has letters $d_i,x_i$ and relations
$$
 d_{Zj}x_jx_{Kj}=x_{Zj},\qquad d_{Ti}=x_i^{-1}d_i x_i,\qquad
 d_i^{a_C}(x_i x_{Ti}\cdots x_{T^{\ell-1}i})^{b_C}=1,              \tag{1}
$$
where the last relation is taken at one site of each $T$-cycle
$C$ of length $\ell$. On that cycle choose a line of the following
table with $g=\gcd(2,\ell)$.

| Choice | $(a_C,b_C)$ | Columns supplied |
| --- | --- | --- |
| Marked, either parity | $(-\ell/g,2/g)$ | One positive column per cycle of $T^2$ in $C$ |
| Unmarked, even | $(1,0)$ | One column with alternating signs on $C$ |
| Unmarked, odd | $((1-\ell)/2,1)$ | None |

All pairs are primitive and $w=\sum_C(|a_C|+\ell|b_C|)\le3m$.
In particular the cited transfer bounds the simultaneous classes
passing this test by
$$
                 C_0^m\sum_{12m\le j\le17m} S_{4j}
$$
for an absolute $C_0$. At fixed numerical $Y,Z$ the cost for named
roots is at most another factor $m$, by transitivity.

Make an integer matrix $L$ with the $K$-triples as rows. Each slot
of a column adds its sign to the row containing it, including repeated
visits. Choose either initial sign in an alternating column.

**Determinant.** If there are $q$ columns, the absolute determinant
of the abelian relation matrix of (1), omitting one redundant transport
row per cycle, is $\det(L)^2$. If there are more than $q$ columns,
there is a nonzero rational character.

**Sufficient group test.** With $q$ columns, start with no known
triples. Use each column once to declare a fresh triple known. Ignore
all slots of known triples in that column. If exactly one slot remains,
declare its triple known. In an alternating column one may also erase
two consecutive remaining slots in cyclic order whenever they belong
to the same triple and have opposite original signs, repeating as
desired before the single-slot test. A complete order proves (1)
trivial over every group.

## The cycle products

Write $u_i=x_i x_{Ki} x_{K^2i}$. These elements are conjugate around
each triple. Taking $j=Ki$ in (1) gives
$$
       d_{Ti}=x_{Ti}u_i^{-1}x_i,\qquad
       u_i=d_i^{-1}x_i x_{Ti}.
$$
On a $T$-cycle starting at $i$ set $h_0=1$,
$h_{r+1}=h_r x_{T^r i}$ for $r\ge0$, $B=h_\ell$ and $d=d_i$.
The transports give $d_{T^r i}=h_r^{-1}d h_r$ and $dB=Bd$. Hence
$$
                        h_{r+2}=d h_r u_{T^r i}.                     \tag{2}
$$
On a marked cycle the slope says $B^{2/g}=d^{\ell/g}$.
Iterating (2) at the even indices up to $h_{2\ell/g}$ gives
$$
                   \prod_{j=0}^{\ell/g-1}u_{T^{2j}i}=1 .
$$
Starting at any site gives the corresponding relation, since moving
the origin conjugates both $d$ and $B$ by the same element.
Thus a positive column with just one unknown slot kills its $u$.

On an unmarked even cycle $d_i=1$ everywhere, so
$x_r x_{Tr}=u_r$ at each site $r$. An ignored known slot changes
the running value to its inverse. More generally a removed consecutive
interval of length $k$ starting at $r$ gives
$x_{T^k r}=x_r^{(-1)^k}$. Here is the induction for a two-slot
erasure. For the consecutive remaining slots $r,s$ in the rule,
the removed gap has even size, giving $x_{Tr}=x_s$. Hence
$u_r=x_r x_s$. In either order of the shared triple its third
letter must be one. Consequently $u_s=x_s x_r$ and $x_{Ts}=x_r$.
The whole removed interval has even size and the claimed rule
persists. With one slot left its complementary interval has odd
length, killing that slot's $u$. This proves that a complete order
kills all $u_i$.

Once the $u$ are one, $d_i=x_i x_{Ti}$ and the transport gives
$x_{T^2i}=x_i$. Marked slopes now hold identically. An unmarked even
cycle has $x_{Ti}=x_i^{-1}$. On an unmarked odd cycle all $x$ equal
one letter $z$, and the slope gives $z^{1-\ell}z^\ell=1$. Thus
there is one letter per column, read with its prescribed signs.
Each triple product is one. Eliminate letters in reverse order.
Any earlier column occurring in the current triple had its visits
there erased in opposite pairs. Since the row is a triple such a
pair cancels in cyclic order. The pivot occurrence is alone after
these cancellations and the already solved letters. This kills
every $x$ and then every $d$.

## Integral calculation

Abelianize additively. The transports identify $d$ on each cycle
by integer unit pivots, leaving one zero row there. Introduce one
variable $u_V$ per triple $V$ by its defining sum. At a cycle write
$x_r=x_{T^ri}$ and $u_r=u_{T^ri}$ locally. The remaining rows are
$$
       x_r+x_{r+1}=u_r+d,\qquad a_C d+b_C\sum_r x_r=0.
$$
For an even cycle keep $x_0$ and solve the first $\ell-1$ recurrence
rows forward. The final row gives the alternating sum of the $u_r$
equal to zero. In the unmarked case $d=0$. In the marked case
$\sum x_r-\ell d/2$ is the sum of the even-index $u_r$, by the
already used rows. Thus one obtains the two parity sums by unit
row operations. Replace the two remaining coordinates $x_0,d$ by
$x_0,x_1$ using the first row, again unimodularly.

For an odd cycle, solving forward makes the last row determine $d$
with unit coefficient, with $d=2x_0$ plus a linear form in the $u$.
This also holds for a singleton. In the marked case the slope
$2\sum x_r-\ell d$ equals the sum of all $u_r$. In the unmarked
case the coefficient of $x_0$ in the slope is $1-\ell+\ell=1$,
so the cycle leaves no coordinate and no constraint.

In all cases the constraints are $L^\top u=0$ and the free
coordinates, say $z$, give exactly the signed slot values in the
table modulo terms linear in $u$. The defining triple rows therefore
have the form $Lz+Ru=0$ for some integral $R$. This proves both
rank assertions. No commutator relation was discarded in the
nonabelian test above.

In particular, for a square $L$ a pass needs the greatest common
divisor of the positive column lengths to be one. Indeed summing
the rows annihilates the alternating columns and gives exactly
those lengths on the others. With no positive columns the determinant
vanishes. With only one marked $T$-cycle the only candidates are
a singleton or a transposition. This still allows unboundedly many
unmarked even cycles, whose registration is the choice of equal-size
cycle pairs of $ZY^{-1}$ and a shift for each pair.

## All square roots, without a numerical triple constraint

For this part take **any** transitive plane pair $Y,Z$ on $m$ names,
and **any** $T$ with $T^2=ZY^{-1}$. Set $K=Z^{-1}T$ and
$q=c(K)$. We have $Z=TK^{-1}$ and $Y=T^{-1}K^{-1}$. Do not
require the numerical cubic equation on these names. Instead put
$$
 U_i=x_i x_{Ki}\cdots x_{K^{l_i-1}i},\qquad l_i=|[i]_K|,
 \qquad U_i=d_i^{-1}x_i x_{Ti}.                                  \tag{3}
$$
Keep the transports and slopes of (1). This counts at most
$$
                 C_1^m\sum_{j\le51m} S_{4j}
$$
simultaneous classes with trivial group, using the three stated
choices of slope. Again fixing $Y,Z$ costs at most $m$ per class.
The determinant result applies with $K$ cycles for rows. The
sufficient group test also applies provided the two-slot erasures
use slots consecutive in the cyclic order of their **original**
$K$-cycle as well as consecutive among the remaining column slots.
This extra condition was automatic on triples. Indeed with $x_{Tr}=x_s$
the product of the rest of that row is one in either cyclic adjacency,
so $U_s=x_s x_r$. In reverse elimination each erased pair again
cancels by cyclic adjacency.

To prove the transfer, first pad each cycle of length below three
to length three by inserting new slots fixed by $T$, unmarked.
Each added slot has $x=1$ by its slope and its equation just
defines $d$. Its insertion between $i$ and $Ki$ subdivides the
arrows from $Ki$ for both $Y,Z$ and adds a fixed site of $T^2$.
This preserves the connected pair and its cycle equality.

Split any longer $K$-cycle $(B,C)$ into $(B,p),(C,r)$ on two
nonempty consecutive lists and two new sites. Pair $p,r$ by a
fresh unmarked transposition of $T$. Choose both lists of size at
least two, so this terminates with triples. On both $Y,Z$ the arrow
from the first slot of $B$ is subdivided by $r$, and the one from
the first slot of $C$ by $p$. The two new fixed points of $T^2$
again preserve the equality.

On the new pair the $d$ letters vanish. The two equations at
$p,r$ are exactly $x_r=\prod_B x$ and $x_p=\prod_C x$ after
left cancellation. These definitions restore the old cyclic products
at every old site, with their original starting points. Thus the
whole group is preserved over arbitrary groups, without imposing
$U_i=1$. On the resulting triples (3) is (1), and the numerical
cubic equation now holds. There are at most $3m$ sites, since a
cycle of length $l\ge3$ uses $3(l-2)$ sites. The weight is at
most three times the expanded size. This gives the stated bound
from the replacement theorem.

Mark old slots, pads and transposition slots using three colours.
The marked transpositions form trees on the expanded $K$ cycles,
one tree per old cycle. Splicing the rotations along these edges
recovers their old orders. Equivalently follow the $K$ successor,
and on reaching a transposition slot cross the pair and take the
successor again. Each split reverses by these rules, independently
of the order of splitting. Erase pads and retain the old part of
$T$ and its slopes. This recovers $Y,Z$ too and costs only
exponentially many choices in $m$.

[Checks of the cycle calculations, determinant and erasures](verify_slope_cubic.py)
