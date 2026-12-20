# Two banks of signed squares in the free mother

Let $c$ be the numerical shift on $m\ge1$ sites. Write $\nu$ for the
number of cycles, and compose permutations rightmost first.
Choose **two arbitrary permutations** $p,q$. Use the test
$$
 \nu(p)+\nu(q)+\nu(cq^{-1}cp^{-1})
   +\nu(cp^{-1}q^{-1}cq^{-1}p^{-1})=2m+2.                       \tag{1}
$$
There is one group letter per site, with just the relations
$$
                    x_{p i}\, x_{c i}\, x_{q i}=x_i.              \tag{2}
$$
Write $B_{m,d}$ for the number of numbered pairs satisfying (1)
whose group (2) has order $d<\infty$. Then for $M=22m+2$ and
an absolute $L$,
$$
 B_{m,d}\le L^m {2Md-1\choose d-1} S_{4Md}.                      \tag{3}
$$
Every such group surjects onto $C_2$ by sending every letter to
the nonidentity element. In particular it suffices to get unbounded
$\log(1+B_{m,2})/m$. This transfer does not establish that growth.

The construction comes from the
[positive word chart](positive-word-charts-in-the-six-letter-mother.md).
Its first two lists of triples give disjoint hexagons with the same
cyclic order of roles. The third list supplies a plane comparison.
We add short signed words to reduce the group to (2).

## The two banks

On $n=2m$ sites let $A$ exchange two banks of $m$ sites in order and
let $C$ act by $c$ on both. Put
$$
 U=p\oplus q,\qquad \pi=A U^{-1},\qquad s=\pi^{-1},\qquad
 W=C A^{-1}\pi^2,\qquad V=U W.
$$
Since $A,C$ commute, $\pi V\pi^{-1}=C\pi$ and
$V s^2=s W s U$. Both $C\pi$ and $W$ exchange banks. Taking their
first returns to a bank gives the last two cycle counts in (1),
up to cyclic shift of the products. Thus (1) means
$$
                     \nu(U)+\nu(W)+\nu(V)=n+2.                   \tag{4}
$$
At one vertex take letters $X_i,Y_i,Z_i$ and the following cyclic
words, one of each of the first four roles per site. Use role 5
only once with $j$ the origin in the first bank.
$$
 \begin{array}{c|l}
 1 & X_i Y_i Z_i\\
 2 & X_i Z_{\pi i}Y_{s i}\\
 3 & X_i Z_{\pi U i}Y_{W s U i}\\
 4 & Z_i Y_{s i}^{-1}\\
 5 & Y_j Y_{A j}.
 \end{array}                                                     \tag{5}
$$

The words of roles 1 and 4 remove $X,Z$ and make role 2 redundant.
Role 3 now gives
$$
                Y_i Y_{s i}=Y_{s A i} Y_{C i},                    \tag{6}
$$
since $U=s A$ and $W s U=C$. If $Y_{Ai}=Y_i^{-1}$, combining
(6) at $i$ and $Ai$ gives $Y_{AC i}=Y_{Ci}^{-1}$. Thus role 5
makes $Y$ on the second bank the inverse of $Y$ on the first.
Conversely, with this substitution the two equations in each pair
are equivalent. Writing $x$ for the first bank gives
$x_i x_{qi}^{-1}=x_{pi}x_{ci}$, as claimed.

## The turns

At the positive end of each letter put the cyclic order of its
occurrences
$$
                         (1,5,3,2,4)
$$
omitting absent roles. Use its reverse at the negative end.
A positive traversal goes from negative to positive. A negative
traversal goes the other way. Join the arrival end of each traversal
to the departure end of the next in the same word. We verify the
plane test on these turns, including the cyclic sides of the
added slots.

First use only roles 1 and 2. Their turns are disjoint hexagons
in the following order, one for each site $i$.
$$
 \begin{array}{c|cccccc}
       & a_i&b_i&d_i&e_i&f_i&g_i\\ \hline
       &X_i^+&Y_i^-&Z_{\pi^2 i}^+&X_{\pi^2 i}^-&
                              Y_{\pi i}^+& Z_{\pi i}^-
 \end{array}
$$
Role 3 joins
$$
                a_i\!-\!g_{U i},\qquad
                d_i\!-\!b_{W i},\qquad
                e_i\!-\!f_{V i}.                                \tag{7}
$$
For the last type, at the word with $X_h$ the index of $e$ is
$s^2h$, and that of $f$ is $sWsUh=Vs^2 h$.

The joint action of $U,W$ is transitive if the group is finite.
Indeed take a rational function $h$ constant on their orbits.
In roles 1 through 3 one has an additive solution by assigning
each letter the difference of its two hexagon values, departure
minus arrival. All turns preserve the value by (7). Thus
$Y_i=h_i-h_{s i}$ and $Z_i=h_{s i}-h_{s^2 i}=Y_{s i}$.
As $s=UA$ this also gives $Y_{Ai}=-Y_i$. Hence this solves all
five roles. Finiteness forces the differences zero, so $h$ is
constant on $A$ and $s$, then on $C$ as well. The pair $A,C$
is transitive.

For roles 1 through 3, count rotation circuits by crossing a
turn and moving back one slot in the cyclic order. This has the
same count as moving forward, by reversing the circuits. There is one inside
circuit per hexagon, using the corner between 1 and 2 at
every vertex. On the outside, contracting each hexagon gives
the six slots in order $(a,b,d,e,f,g)$ with matching (7).
The contracted circuits using $a,d,f$ give respectively the
cycles of $U,W,V^{-1}$. All remaining circuits have length three
in the contraction, since $U^{-1}V W^{-1}=1$. Before contraction
the latter circuits use the six outside corners between 1 and 3
at
$$
       a_i,\ b_i,\ d_{W^{-1}i},\ e_{W^{-1}i},\
                           f_{U i},\ g_{U i}.                    \tag{8}
$$
Consequently the total circuit count is
$2n+\nu(U)+\nu(W)+\nu(V)=3n+2$. With $6n$ vertices and $9n$
turns this is exactly the plane equality.

The turns of role 4 form the two chords $g_i b_i,d_i f_i$
in every hexagon, each inserted between 1 and 2. They split
the inside circuit twice. In (8), the two ends of $Y_k$ are
in the circuits with indices $k$ for $b_k$ and
$U^{-1}s k=A k$ for $f_{s k}$. Thus role 5 joins points of the
same circuit twice, once on each of the distinct circuits $j,Aj$.
Its slots are precisely between 1 and 3. Each added turn has
increased the number of circuits by one. Connectivity persists
and the final rotation is plane.

## Recovering the input and passing to trivial returns

Apply the [signed word transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
to (5). Its total length is $M=11n+2$. After subdividing letters,
the six-word free mother acts on $2M$ slots and its point stabilizer
$H$ modulo the subgroup $N$ generated by all based first returns
has presentation (2).

As in the [finite quotient argument](commuting-permutations-and-a-tree-in-the-free-mother.md),
use the coset action of $N$ itself. Each conjugate of a return
cyclic group meets $H$ in a subgroup of $N$, so all these
intersections are unchanged. They generate $N$. Thus the new
return quotient is trivial, giving the four-colour transfer at
$4Md$ tetrahedra with at most 48 readings. Fixing one slot
in each such reading, the block of size $d$ containing it
determines all its translates and the old action up to renaming.
This gives the binomial in (3).

In the recovered signed system mark the letter types, orientations,
word roles and directions at exponential cost. Role 1 numbers all
triples by the same abstract sites. Roles 2 and 3 recover $\pi$,
then $U,W$. Recover $A=\pi U$ and $C=\pi U W\pi^{-2}$.
Choosing the first origin marked in role 5 determines both bank
orders by $C$ and the matching by $A$, so gives $p,q$ with their
numerical names. This proves (3).

## A second description on the original number of sites

There is a connected comparison on $m$ sites whose unknown is
a single permutation $K$. Put
$$
 K=cq^{-1},\qquad D=cp^{-1}c^{-1},\qquad
 T=K D c,\qquad E=K^2c^{-1}K^{-1},\qquad J=D E T .
$$
Then $T=cq^{-1}cp^{-1}$ and $J=cp^{-1}q^{-1}cq^{-1}p^{-1}$,
while $E$ is conjugate to $q^{-1}$. Thus (1) reads
$$
               \nu(D)+\nu(E)+\nu(T)+\nu(J)=2m+2.
$$
The consistency equation and recovery are
$$
 E K=K^2 T^{-1}K D,\qquad c=D^{-1}K^{-1}T,\qquad
                p=c^{-1} D^{-1}c,\qquad q=K^{-1}c.               \tag{9}
$$
Conversely require $c$ full in (9), and rename along it.
The consistency equation gives exactly the stated $E$.
In the new indices (2) is equivalently
$$
            x_{c^{-1}D^{-1} j}^{-1} x_{c^{-1}j}=x_j x_{K^{-1} j}.
                                                                    \tag{10}
$$

If the group is finite, $D,E,T$ are jointly transitive.
For any rational function $h$ constant on joint orbits set
$\ell_i=h_{K i}-h_i$. Then
$$
           \ell_{ci}-\ell_{Dci}=\ell_i+\ell_{K i},
$$
since $h_{K D c i}=h_i$ and $h_{K^2 i}=h_{K c i}$.
These are the conditions for $\ell$ to be a left kernel vector
of the square additive system (10). Finiteness forces $\ell=0$.
Now $h$ is invariant under $K$, hence under the full $c$.
So the four permutations $D,E,T,J^{-1}$ have identity product,
transitivity and the plane cycle equality. In particular the
coefficient tables up to renaming cost at most exponentially many
choices, by the [fixed-length identity-product count](a-partial-permutation-in-the-braid-word-mother.md#counting-and-recovering-the-action).
Only the choices of $K$ over a fixed table can supply an
unbounded rate. Moving an input to and from numerical names
costs at most $m$ origins, and any automorphism of a fixed table
is forced by one image.

When the group has order two there are two useful further tests.
The mod-two additive system has both right and left nullity one.
Rows summed over any orbit of $D,K$ vanish modulo two, so
$D,K$ are jointly transitive. The right kernel contains all
functions constant on the joint orbits of $c^{-1}Dc,K$, so
this pair is transitive too.

### Recovering all fixed sites and pairs of the unknown

Assume $D,K$ transitive, as just proved for the order-two target.
Write $B$ for the support of $K^2$. Given a table $D,E,T,J$,
record only the subset $B$ and the restriction of $K$ to $B$.
This determines $K$ uniquely if $B$ is nonempty. For $B$ empty
at most two additional images are needed.

In fact $K^2$ is now entirely known, so by (9) we also know
$$
           F=K D K^{-1}=T K^{-2} E,\qquad
           K F K^{-1}=K^2 D K^{-2}.
$$
Thus one value of $K$ on any orbit of $D,F$ propagates
around that orbit using both permutations. If $B$ is empty, $K$
interchanges $D,F$ by conjugation. Its permutation of their
orbits is an involution and transitive, giving at most two
orbits. Otherwise suppose an orbit $O$ misses $B$. Then $K O$
also misses $B$ and is invariant under both $F$ and $K^2 D K^{-2}$.
Since $K^2$ fixes $K O$ pointwise, $D$ preserves $K O$.
It follows that $O\cup K O$ is invariant under $D,K$ and disjoint
from $B$, a contradiction.

Consequently for any fixed $b>0$ the number on a given table
with $|B|=b$ is at most $\binom{m}{b} b!\le m^b$. At $b=0$
it is at most $m^2$. In particular an unbounded rate for
$B_{m,2}$ requires an unbounded ratio of the number of sites on
$K$ cycles of length at least three to $m/\log m$.

For a direct consistency example, take odd $m$, $p=1$ and
$q=c^2$. Then the four counts in (1) are $m,1,m,1$.
The equations reduce to $x_{ci}=x_{c^2 i}^{-1}$, giving
exactly $C_2$.

[Verification of the turns, recovery, coefficient identities and noncommuting labels](verify_two_banks_of_signed_squares.py)
