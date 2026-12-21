# A square positive cycle test in the flag mother

Use the flag mother $\Gamma=A_4*_{C_3} S_3$. Products act rightmost
first. Write $c$ for number of cycles. For a permutation $P$ on
$r$ sites with a distinguished site $j$, write $W_j(P)$ for the
positive products of letters $t_i$ in forward order round each cycle
**avoiding** $j$. The starting point on each cycle is immaterial.

Fix $j$ and three permutations $a,b,p$ with
$$
              c(a)+c(b)=c(ap^{-1})+c(bp)=r+1.                  \tag{1}
$$
Vary one permutation $R$ on the same names. Set
$$
              L=pR,\qquad X=aR,\qquad Y=bL .
$$
Require just the following two tests.
$$
 \begin{aligned}
       c(R)+c(L)+c(X)+c(Y)&=r+3,\\
 \langle t_i\ (i\ne j)\mid W_j(R),W_j(L),W_j(X),W_j(Y)\rangle
           &=1 .                                               \tag{2}
 \end{aligned}
$$
There are exactly $r-1$ letters and $r-1$ words. No letter has
more than four occurrences. Write $B_r$ for the maximum number of
such $R$ at one fixed choice in (1) and one fixed $j$.

For an absolute constant $C$ and $n=12k$,
$$
                  S_k\le C^n B_{n+1},\qquad
                  B_r\le 192(2r)^4\,2^{2r}\,S_{8r}.             \tag{3}
$$
The first inequality still holds if we require $X$ full and $L$ an
involution fixing only $j$. In this case $W_j(X)$ is empty and
$W_j(L)$ simply gives inverse letters in pairs.

## Automatic transitivity and cycle equalities

At a pass, the binary incidence matrix of the retained words is
invertible. In fact the integral matrix has determinant $\pm1$ by
abelianization. Every two of $R,L,X,Y$ act transitively. Otherwise
choose one joint orbit avoiding $j$. In either family the sum of
the rows supported on that orbit is its indicator, a dependency.

Call $(P,Q)$ compatible when transitive with
$c(P)+c(Q)+c(PQ^{-1})=r+2$. All four pairs between $\{R,L\}$
and $\{X,Y\}$ are compatible. Indeed the sum of the two cycle
expressions for $R,X$ and $L,Y$ is $2r+4$ by (1) and (2).
Each is at most $r+2$ by the
[transposition inequality](two-involutions-and-their-conjugator-in-the-flag-mother.md#the-two-involutions).
Repeat for $R,Y$ and $L,X$.

Also $a,b,p$ generate transitively. Give each of their joint orbits
an arbitrary binary value $u$, and take $t_i=u_i+u_{Ri}$ for $i\ne j$.
The same values result using $L,X,Y$ in place of $R$, so all products
vanish additively. Hence $u_i=u_{Ri}$ for $i\ne j$ and therefore
also at $j$ by summation. Transitivity of $R,X$ forces $u$ constant.

## Products with one site omitted

For a compatible pair $R,X$, the relations $W_j(R),W_j(X)$ on the
$r-1$ letters are equivalent to taking arbitrary $a$-constant
letters $x_i$, $a=XR^{-1}$, with $x_j=1$ and
$$
                    t_i=x_i^{-1}x_{Ri}\quad(i\ne j).           \tag{4}
$$
Indeed $x_{Ri}=x_{Xi}$, so the products telescope.

For the converse put an edge $i$ from the $a$ cycle of $i$ to that
of $Ri$ for every $i\ne j$. This graph is connected. With all edges
it is connected by transitivity, and the omitted edge can be bypassed
around its $R$ cycle. Take a spanning tree and solve (4) on the tree
from $x_j=1$. On the other side use the bipartite graph of the $R$
and $X$ cycles, one edge per site including $j$. Deleting the first
tree's edges from this graph leaves it connected. Otherwise a
nonempty cut in the original connected graph would be supported on
the tree. Its edges are an even subgraph there, being the binary sum
of the closed $R$ and $X$ walks on one side of the cut. This is
impossible in a tree. The number of remaining edges is
$r-c(a)+1=c(R)+c(X)-1$, so they form a tree containing edge $j$.
Process leaves toward that edge. Each leaf away from $j$ supplies a
retained product with just one unresolved edge, forcing (4) on it
in the given word order. This proves the converse over arbitrary
groups.

Apply this twice. The group in (2) has the equivalent presentation
$$
 \begin{gathered}
 x_i=x_{ai},\qquad y_i=y_{bi},\qquad x_j=y_j=1,\\
           x_i^{-1}x_{Ri}=y_i^{-1}y_{Li}\qquad(i\ne j).          \tag{5}
 \end{gathered}
$$

## One colour exchange

Use the [two involutions](two-involutions-and-their-conjugator-in-the-flag-mother.md)
on $2r$ sites. Put $N(+i)=-i$, $H=(+j,-j)$ and
$$
 \begin{aligned}
   D&=(R,L)H,& F&=(Y,X)H,\\
   N'&=DND^{-1},& N'(+i)&=-p i,\\
   K&=NFND^{-1}=(a,b),& G&=FD^{-1}=(bp,ap^{-1}).
 \end{aligned}
$$
The two pairs $F,D$ and $NFN,D$ are compatible. For the first,
before multiplying by $H$ the component pairs are $Y,R$ and $X,L$.
The transposition merges one cycle of each permutation, leaving
their difference unchanged. Transitivity holds since either joined
cycle visits both copies and includes all names of its two former
cycles. For the second pair use $X,R$ and $Y,L$ instead.

The joint orbit count for $K,N,N'$ is $o(a,b,p)=1$, so (1) allows
the [dual presentation](a-matching-between-two-plane-registrations-with-an-order-two-quotient.md#the-dual-test-for-arbitrary-g).
Use $x_i$ on the positive sites and $z y_i$ on negatives, pin
$x_j=1$ and normalize $y_j=1$ by the free letter $z$. The relations
away from $j$ are (5). The remaining relation reads
$$
                z y_{Lj}=z^{-1}x_{Rj},\qquad
                z^2=x_{Rj}y_{Lj}^{-1}.                         \tag{6}
$$
Thus the dual group is $C_2$ exactly when (5) is trivial. Indeed
adjoining a square root of $q$ to a group $U$ preserves a copy of
$U$, as seen by the diagonal embedding in $(U\times U)\rtimes C_2$
with factor exchange $s$, using $(q,1)s$ for that root. If (5) is
nontrivial its image in the extension lies in the proper kernel of
the sign map sending only $z$ to the nonidentity element of $C_2$.

By the [index-two transfer](a-matching-between-two-plane-registrations-with-an-order-two-quotient.md)
there are at most $192(2r)^3 S_{8r}$ simultaneous classes of $F,D,N$
passing. Mark $+j$ and the positive subset, and use $N$ to pair the
two copies. Undo $H$ to recover $R,L,X,Y$. At fixed $a,b,p,j$ there
is at most one naming, since a simultaneous centralizer fixing a
point in a transitive action is trivial. This proves the second
inequality in (3).

## Bringing every flag action into the square test

Start with a successful triple $A,B,C$ of the
[one matching test](one-free-involution-in-the-flag-mother.md)
on $n$ names and use its
[two-copy construction](one-conjugation-and-an-order-two-group-in-the-flag-mother.md#the-two-copies-and-the-two-extra-sites).
Call the old insertion site $i_0$, and identify the two extra
sites $e,h$ with $+j,-j$ respectively. In the notation above
$r=n+1$, and before the exchange $H$ the permutations are

* $R$ obtained by inserting $j$ after $i_0$ in $B$,
* $L$ equal to $C$ extended by the fixed site $j$,
* $Y$ obtained by inserting $j$ after $i_0$ in $A$,
* $X$ obtained by inserting $j$ after $i_0$ in the common full
  cycle above $B,C$.

Consequently all four cross pairs are compatible. For $X,L$ and
$Y,L$, inserting a point into just one permutation and fixing it
in the other preserves compatibility by insertion in the difference.
For $X,R$ and $Y,R$ the same insertion in both adds a fixed point
of the difference. The order-two test passes, so
$$
       c(a)+c(b)=c(ap^{-1})+c(bp)=r+o,\qquad o=o(a,b,p).
$$
When $o>1$ we reduce it without changing $R,L,X$ or adding any sites.

Pick two names $u,v$ from different joint orbits on the same cycle
of $Y$. Such a cycle exists, since otherwise $Y$ preserves each
orbit and so would $L=b^{-1}Y$, $R=p^{-1}L$ and $X=aR$, impossible
since $X$ is full. Replace $Y$ by $(u,v)Y$. It splits one $Y$
cycle and merges two cycles in each of $b=YL^{-1}$ and $bp=YR^{-1}$.
In particular the new $b$ partition coarsens the old one by that
one merge, so the number of joint orbits drops by one. Compatibility
with $R,L$ is preserved by the cycle counts and by transitivity,
since the new difference cycles contain the old ones.

In the dual presentation pin the two negative letters on the
$b$ cycles of $u,v$ in their respective orbits. This is legitimate
because right multiplication by a common element within a joint
orbit preserves all edge differences $z_{Ni}z_i^{-1}$ and
$z_{N'i}z_i^{-1}$ in the dual test. After the merge, pin the one
combined letter. The relations use $D,N$ and the partition into
$K$ cycles, and have only identified two letters already set to one.
Thus the group stays $C_2$ throughout. At $o=1$ we have (1), and
compatibility gives the cycle count in (2). By (4)–(6) the positive
presentation is trivial.

## Counting the inverse choices

At the end the fixed data $a,b,p$ up to names cost $O(r)$ bits by
the [orbit forest count](two-involutions-and-their-conjugator-in-the-flag-mother.md#the-two-involutions).
Record $j$ too. For these fixed names at most $B_r$ choices remain.
Given the final $Y$ and $R$, there are at most $4^r$ original
choices of $Y$ before the splits. Indeed the initial $YR^{-1}$
is a shortest prefix of the final $YR^{-1}$ since each multiplication
on the left merged two cycles. Equivalently the shortest word can
place the initial permutation first by conjugating the remaining
transpositions. Such prefixes are noncrossing on the final cycles.
Now delete $j$ by first return to obtain $A,B,C$. For prescribed
$A,B$ this costs at most $n$ renamings by transitivity. Together
with the $4^{4n}$ factor of the one matching test this proves (3).

[Checks](verify_positive_switch.py) verify the colour exchange,
the splits and their inverses, the cycle products, and the binary
rank identities.
