# Two simultaneous factorial tails for the third permutation

Fix $A,B$ on $n$ sites as in the
[positive determinant polynomial](positive-third-permutation-sum.md).
Write $D=A^{-1}B$ and $a=c(A), b=c(B), d=c(D)$, so $a+b+d=n+2$.
Sample a permutation $C$ with probability proportional to the
nonnegative integer weight $w(C)=|\det W(C)|$ there. Put
$$
       X=c(C),\quad Y=c(A^{-1}C),\quad Z=c(B^{-1}C).
$$
Their maxima are $d,b,a$. There is an absolute constant $K$
such that for any two different coordinates, say $X,Y$,
$$
       \Pr(X\ge p,\ Y\ge q)\le \frac{K^n}{p!\,q!}.                 \tag{1}
$$
At the two maxima this has the right factorial order for
**every** fixed pair:
$$
    (a-1)! \ \le\ \sum_{X=d,\ Y=b} w(C)
                   \ \le\ K^n (a-1)! .                          \tag{2}
$$
In particular the joint probability of any two maxima differs
from the product of the two individual probabilities by at
most an exponential factor in either direction. The result
allows arbitrary cycle lengths. The cyclic variants use the
same changes of origin as the leading marginals in the linked
calculation.

## Upper bound

Only permutations giving transitivity of $A,C$ have positive
weight. For $X=i,Y=j$, write $2g=n+2-a-i-j$, a nonnegative
even integer by the cycle inequality and parity. The number of
such transitive $C$ at the fixed $A$ is bounded by
$$
                         K_0^n a!(2g)! .                         \tag{3}
$$
Here are the details in permutation coordinates. First take
the simultaneous class of $C,E=A^{-1}C$. Use two copies of
each site as ends of a matched pair. On the two sides use
rotations $C,E^{-1}$, with product on disjoint supports $R$,
and let $T$ exchange the two ends of each site. Then $RT$
has $a$ cycles by first return to the first side.

Choose a spanning tree on the rotation cycles, with matching
$T_0$ on its sites, fixing all other ends. Then $R T_0$ is full
by successive joins. The rooted tree with cyclically ordered
branches, the bipartition and the remaining loose ends in their
respective gaps cost at most exponential choices. Indeed use
a parenthesis traversal of the tree starting at a directed
edge and a weak composition into its corner gaps. This names
all ends and determines $R,T_0$.

Among the $n-i-j+1=a-1+2g$ remaining transpositions choose $a-1$
joining the $RT$ cycles into a tree. This is possible since
together with $RT$ they generate a transitive action, containing
$RT_0$. On removing these $a-1$ transpositions from $T$ the
resulting product with $R$ is full. Thus we can first record
the set of $4g$ ends of the other $2g$ transpositions and their
pairing, in at most
$$
             2^{2n}(4g-1)!!\le 2^{2n+2g}(2g)!
$$
ways, using one empty pairing at $g=0$. The missing $a-1$
transpositions split the now known full cycle at every step.
They must be noncrossing in this order, since any interlacing
two can be applied first and would give a split and a join.
Their matching therefore costs at most $4^{a-1}$ choices.
This proves the simultaneous class estimate.

Naming the pair at our fixed $CE^{-1}=A$ costs at most the
order of the centralizer of $A$, at most $a!2^n$ by permuting
cycles and choosing cyclic shifts. This proves (3). Each column
of $W(C)$ has squared norm at most six by its three differences,
giving $w(C)\le6^{(n-1)/2}$. The total weight is at least
$(n-1)!$ by the total mass formula. Since
$$
                        a!\,(2g)!\,i!\,j!\ \le\ (n+2)! ,
$$
(1) follows by summing over the at most $n^2$ values. At the
maxima $g=0$, which proves the upper half of (2).

## A factorial family of weight one

Choose one spanning tree $T$ in the incidence graph of $A,B$.
There are $a+b-1$ tree sites and $d-1$ outside. On the tree
sites take the cycles of the first return of $A$. Start each
at its least site, then concatenate the $a$ lists in **any**
cyclic order to form a single cycle. Use it as $C$ on these
sites and fix all other sites. The $(a-1)!$ different orders
give distinct permutations with $X=d$.

The first return of $A$ to the tree sites is noncrossing in
the new cycle, because each list is consecutive. Thus on these
sites the difference has $(a+b-1)+1-a=b$ cycles. Inserting the
other sites back, fixed by $C$, leaves this count unchanged.
In fact $A^{-1}C$ takes first returns by bypassing these sites,
and no cycle lies entirely outside since each $A$ cycle meets
$T$. This gives $Y=b$.

The pinned determinant for $A,B,C$ is a unit. In $\mathbb Z^n$
take the columns of the $A$ cycles, all but one of the $B$
cycles and the $d-1$ singleton indicators from outside $T$.
Expanding on those indicators leaves the tree incidence matrix
with one vertex omitted, up to signs. Thus the square formula
on $X=d$ gives $w(C)=1$. Even the triangle presentation of
$A,B,C$ is trivial after pinning the large $C$ cycle and one
$B$ cycle. The equations on the tree eliminate the remaining
$A,B$ letters outward from that pin, and the other equations
kill the extra letters individually.

The exact mass $(n-1)!|\det U|$ lies between $(n-1)!$ and
$K_1^n(n-1)!$ by the determinant bound of the
[alternating matrix test](third-permutation-alternating.md#a-sum-of-squares-with-an-exponential-budget).
The same exponential comparison holds between each leading
marginal probability and the reciprocal factorial of the
corresponding maximum, since a connected graph with $n$ edges
has between one and $2^n$ spanning trees. Using
$a+b+d=n+2$ and the multinomial bound $3^{n+2}$ gives the
claimed two-sided comparison for joint probabilities.

## The third event with the actual group test

In the [imprimitive action of the mother $C_3*C_3$](two-cubic-generators-with-one-fixed-site-each.md#the-imprimitive-version-at-one-fixed-pair)
take $n=3k+1$, $a=b=d=k+1$. Define the event $H$ by requiring
$C,E=A^{-1}C,F=B^{-1}C$ all of type $3^k1$, with the positive
words of their cycles on site letters presenting the trivial
group. This is precisely the passing test there with $Q=C^{-1}$.
Simultaneously reversing the three lists just inverts each
generator after inverting each relation.

Every such $C$ has weight one. In fact the cycle indicators of
$C,E,F$ span the entire integer site lattice by abelianization.
In $\Lambda$ modulo the constants their three cycle lattices
therefore sum directly to the whole lattice by the dimension
count. In particular each pair is jointly transitive, so
$A,C$ and $B,C$ are also transitive pairs. On $\Lambda/T_C$
use the perfect pairing $u^t(1-C)v$ from the square formula.
The image of $T_A$ is the full left annihilator of $T_E$.
It annihilates $T_E$ because $Cv=Av$ there, has complementary
rank, and is primitive by the spanning tree minor for $A,C$.
Likewise $T_B$ gives the left annihilator of $T_F$. As the
images of $T_E,T_F$ are complementary integral summands,
so are the two annihilators. Hence $t(C)=1$ and (4) of the
positive sum gives the claim.

Let $H_k$ be the largest $\Pr(H\mid X=d,Y=b)$ over the fixed
pairs. By (2) the maximum number $M_k$ of passing multipliers
at one pair satisfies
$$
                k!\, H_k\le M_k\le K^n k!\,H_k.                 \tag{4}
$$
Thus a uniform exponential sphere bound is equivalent to
$H_k\le K_2^k/k!$ for some absolute $K_2$. Unbounded
$\log(1+k!H_k)/k$ suffices for the opposite bound. Replacing
$H$ by the event $Z=a$ in the upper estimate would suffice too.
The two-event estimates leave exactly this conditional loss
to control.

For the explicit tree family the condition $Z=a$ alone leaves
at most $|T|16^{|T|}$ permutations. Indeed it requires both first
returns $A_T,B_T$ to be noncrossing in the same full order on
$T$, by the same bypass calculation. Name that order numerically.
The two noncrossing permutations have at most $16^{|T|}$ choices,
and identifying them with $A_T,B_T$ costs at most $|T|$ since
the tree is connected. This remains an exponential bound even
after summing over the choices of tree.

Exact negative correlation would be too strong even for two
events. With zero-based image lists
$$
        A=(1,2,0,4,5,3,6),\qquad B=(5,2,3,1,4,6,0)
$$
the total weight is 1440, each single maximum has weight 840,
each pair of maxima has weight 504, and the triple has weight
302. Here $504/1440>(840/1440)^2$ and
$302/1440>(840/1440)^3$.

[Checks of the two cuts, lower family, cubic weights and correlation](verify_two_factorial_tails.py)
