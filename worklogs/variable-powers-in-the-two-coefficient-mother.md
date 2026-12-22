# A product of two coefficients with variable powers

Write $c$ for the cycle count including fixed points, $o$ for the joint orbit count,
and use rightmost-first permutations $P,K$ on $n$ sites. Choose a positive
integer $e_C$ per cycle $C$ of $P$, put $e_i=e_C$ on that cycle and
$w=\sum_C e_C$. Let $S$ act by $P^{e_i}$ at $i$. Use
$$
        L=KS,\qquad R=PKP^{-1}.
$$
The two tests are
$$
 \begin{aligned}
    &o(L,R)=1,\qquad cL+cR+c(LR)=n+2,\\
    &\langle a_i\mid
        a_{K i}=a_{P^{-e_i}i}\cdots a_{P^{-1}i}a_i
                        \quad(i=1,\ldots,n)\rangle=1 .            \tag{1}
 \end{aligned}
$$
Products on the right run along $P$ for $e_i+1$ successive sites.
Let $D(n,w)$ count passing data, including powers, modulo simultaneous
renaming. For absolute constants,
$$
    D(n,w)\le C^{n+w}\sum_{j\le16n+2w} S_{4j},\qquad
    S_N\le C_1^N\max_{360N\le n<420N}D(n,n).                    \tag{2}
$$
The second inequality uses only unit powers. The **cycle-length**
powers $e_i=|C|$ yield a different potential route to the lower
bound, with a necessary and sufficient abelian test on a square
incidence matrix given below.

## A labelled calculation

Use a directed $t$ arrow from $i$ to $Pi$ and a $b$ arrow from
$i$ to $Ki$. Use these three families of returns, writing each
step in traversal order and taking all cycles of its permutation,
$$
                 b,\qquad t^e b,\qquad t^{-1} b\, t^{e+1} b .    \tag{3}
$$
Every positive power is evaluated on its own $P$ cycle. This differs
from the [powers in the commutator test](powers-on-each-cycle-of-the-commutator-mother.md)
in both the signs and the last word. It uses no extra commuting
generator.

For labels in an arbitrary group, the second step is an arrow
of $L$ and the conjugate step $t^{-1} b t$ is an arrow of $R$.
Its cycle relations are the $b$ cycle relations up to cancellation
and conjugacy. The third step follows the $R$ arrow and then the
$L$ arrow. The plane pair test allows us to normalize both types
of composite arrow to the identity. Here are details to justify
this with arbitrary arrow labels. Pin a spanning tree of the
$L,R$ graph by a change of vertex coordinates, fixed at a base
site. On the remaining arrows the cycle products of $L,R,LR$
force identity. Indeed join the two cycle words using each arrow,
reading the mixed products backwards. This graph of words is
connected by transitivity and remains connected after removing
the links of the spanning tree. Any cut supported there would
be a nonempty binary circulation on the tree by summing the
corresponding closed words. The graph of words has $n+2$
vertices and now $n+1$ links, so leaf deletion proves the claim.
The normalization is unique with its base coordinate fixed.
It therefore gives the same group as pinning any spanning tree
of original arrows in the walk test.

If $a_i,b_i$ denote the two original arrow labels, now in these
coordinates, the two normalized equations are
$$
                  a_i\cdots a_{P^{e_i-1}i} b_{S i}=1,
                \qquad a_i^{-1} b_i a_{K i}=1 .
$$
Eliminating the $b_i$ gives (1) exactly.

## Rotations and length

At a site denote the positive $t$ positions of the second word by
$t_1,\ldots,t_e$ and those of the third by $u_1,\ldots,u_{e+1}$.
Write $N$ for its negative position. The $b$ positions are numbered
$0$ in the pure word, $1$ in the second, and $2,3$ in the last.
Use the following orders at outgoing arrow ends, reversed at the
incoming ends.
$$
    (N,u_1,t_1,u_2,t_2,\ldots,u_e,t_e,u_{e+1}),
                         \qquad (0,2,1,3).
$$
Each occurrence position is present exactly once on the corresponding
arrow. This uses the bijections of the intermediate positions in the
walks and the constancy of $e$ around each $P$ cycle. The negative
use of an arrow is listed at its original ends in the same way,
entering at its target. In particular the exponents at the two ends
of a $b$ arrow can differ.

Number the four ends $t$ outgoing, $t$ incoming, $b$ outgoing, $b$
incoming by $0,1,2,3$ locally. After collapsing parallel turns
the four rotations on neighbours are respectively
$(1,2,3),(0,3,2),(0,1,3),(0,2,1)$. They give the four triangles
of the complete graph on four vertices. The $t$ to $t$ turns are
one bundle of $2e-1$ links in opposite orders. There are two
bundles of two, between ends $1,2$ and $0,3$, likewise in opposite
orders. The other links are single. Restoring the bundles adds
$2e$ digons, proving connectedness and the plane count.

Apply the [two sweeps](charging-the-two-signed-runs-once-per-cycle.md#two-sweeps-on-each-cycle)
to the second word's windows of length $e$ and the **first**
$e$ positive $t$ steps of the last word. Leave $u_{e+1}$ outside.
The two families of windows are identical, starting once each
at every site. Apply each prefix or suffix replacement to the
two copies simultaneously. Each selected interval of positions
in the single-window argument is now the uninterrupted list of
pairs $(u_j,t_j)$, with reverse order at the other end. Hence
the same consecutive-turn substitution applies, using a single
definition for both families. The substitution introduces $z$ for
a consecutive path $xy$, retaining a defining triangle $xy z^{-1}$.
At the middle site it reduces a parallel bundle to one link. At
the outer sites it splits off consecutive blocks by a new link.
These operations preserve the local plane tests by digon removal
and link contraction. They also ensure the opposite orders for
the next substitution.

For a $P$ cycle of length $\ell$ the sweeps use fewer than $2\ell$
definitions and leave at most $2\ell+e$ letters per family of
windows. Together with the six other positions per site the total
length is at most $16n+2w$. The
[signed walk transfer](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
therefore applies. Mark arrow orientations, the original arrow
types and the defining triangles with their defined arrows, and
distinguish the three families of original walks. These marks
cost $O(n+w)$ bits. Expand the acyclic system of definitions to
read the original $t,b$ graph, hence $P,K$. The powers are the
lengths between consecutive $b$ occurrences in the second family.
This proves the first inequality in (2).

For the other direction start with the
[universal pure square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
$X^2=Y X Z$, with transitive $Y,Z$ both prefixes of the same full
cycle. Put $P=X^{-1}, K=Z$ and take unit powers. Then $X L X^{-1}
=Y^{-1}$ and $X R X^{-1}=Z$. This is a transitive plane product pair,
since the prefix inequalities give $|Y|+|Z|+|Y^{-1}Z|\le 2n-2$
and transitivity gives the reverse inequality. The group follows by
putting $a_i=x_i^{-1}$ in the pure square relations $x_i x_{X i}=x_{Z i}$.
At fixed $Y,Z$ the lost renamings centralize that transitive pair,
so there are at most $n$. This proves (2).

## Exact abelian test at cycle-length powers

Now $e_i$ is the length of the $P$ cycle at $i$. Thus $L=K$.
Let $E$ and $F$ be the zero-one matrices whose columns indicate
the $P$ and $K$ cycles on the sites, and $B=F^\top E$. The
abelianization in (1) vanishes exactly when
$$
                    cP=cK,\qquad |\det B|=1 .                   \tag{4}
$$
In particular these two conditions are necessary for a pass.

Write $T f(i)=f(Ki)$ and $A=I-T$. The abelian matrix is
$M=A+EE^\top$. If $B$ lacks full row rank, $M$ has a kernel on
the $K$ constants. Otherwise let $N$ have orthonormal columns
spanning $\ker B$ and put $E_0=EN$. Denote by $A^\dagger$ the
inverse on the orthogonal complement of the $K$ constants, zero
on the constants. Then
$$
           \det M=\det(BB^\top)\,
                         \det(I+E_0^\top A^\dagger E_0).         \tag{5}
$$
Indeed use the determinant lemma on $A+t\Pi$, where $\Pi$ is
orthogonal projection onto the constants of $K$. Its determinant
is $t^{cK}\det(F^\top F)$ by the product of the nonzero
$1-\zeta$ on each cycle. Its inverse is $A^\dagger+t^{-1}\Pi$.
In the correction determinant
$\det(I+E^\top A^\dagger E+t^{-1}E^\top\Pi E)$ the coefficient at
$t^{-cK}$ is the product of the nonzero eigenvalues of
$B^\top(F^\top F)^{-1}B$ times the determinant on its kernel.
The former product is $\det(BB^\top)/\det(F^\top F)$ and the
kernel is $\ker B$. Taking $t\to0$ gives (5).

On the nonconstant space $A^\dagger+(A^\dagger)^\top=I$
by $A+A^\top=A^\top A$. Thus the second determinant in (5) is at
least $(3/2)^{cP-cK}$. Indeed the symmetric part is
$I+E_0^\top E_0/2\ge(3/2)I$, since $E^\top E\ge I$, and
conjugating a real skew part by the inverse square root of the
symmetric part gives eigenvalues in imaginary opposite pairs.
The first determinant is a positive integer. This proves (4),
including sufficiency through the empty second determinant.

## A group test on the incidence graph

Use one vertex per $P$ or $K$ cycle and one edge per site between
its two cycles. The graph is connected by transitivity of $K,R$.
Write $b_i=a_i a_{Pi}\cdots a_{P^{-1}i}$ around the whole $P$
cycle, with $a_i$ used just once. Then
$$
        b_{P i}=a_i^{-1}b_i a_i,\qquad a_{K i}=b_i a_i .
$$
In particular the reverse product of the $b$'s around any $K$
cycle is one.

If the incidence graph has a unique perfect matching, then the
full group is trivial. Indeed remove leaf $K$ vertices and their
matched $P$ vertices in succession, using the reverse products to
kill the remaining $b$ at a leaf and conjugacy to kill it on the
whole matched cycle. A leaf on the prescribed side always exists
in a nonempty uniquely matched graph. Otherwise following unmatched
edges and returning along matched ones would give an alternating
cycle. This includes a two-edge cycle of parallel edges. At the
end the $a$'s are $K$-constant, with positive products one on
the $P$ cycles. Peel again from the $P$ side to kill them all.

If either $P$ or $K$ is an involution, (4) forces a tree. Indeed
writing $r=cP=cK$ gives $2r\ge n$. Equality would give a fixed-point-free
involution, making all sums on one side of $B$ even. Thus $2r\ge n+1$,
and connectivity gives equality. A tree with nonsingular incidence
has a unique perfect matching. Such pairs have at most exponential
count, since the cyclically ordered tree with its two vertex types
recovers both permutations up to naming.

## A further reduction when face values agree

For a plane pair $K,R$ as above put $F_*=KR$. The $b$ labels also
have positive product one on each $R$ cycle since $a_{K i}=a_i b_{P i}$.
Hence one can write
$$
                b_i=h_{K i}h_i^{-1},\qquad h_{F_*i}=h_i .        \tag{6}
$$
To check this over arbitrary groups, take vertices the $F_*$ cycles
and an arrow $i$ from $[i]$ to $[K i]$ carrying $b_i^{-1}$. The
$K$ cycles are walks and the reversed $R$ cycles are walks, since
$[K R i]=[i]$. Both have product one. Pin a tree of these vertices,
possible since $K,F_*$ are transitive. The complement is a tree on
the $K,R$ cycles by the same cut and edge count used above.
Leaf stripping gives (6), using the right differences of inverse
potentials. Pin one $h$ to the identity.

The labels $h_i^{-1}a_i=x_i$ and $a_i h_{K P i}=f_i$ are each
constant on $K$. The first assertion follows from (6), and the
second uses $[K P K i]=[P i]$. Therefore
$$
                   h_i x_i h_{P K^{-1}i}=f_i .                  \tag{7}
$$
Start with equality of $h$'s on $F_*$ cycles. For any $i,j$ in
one $K$ cycle, (7) permits the identification of $i,j$ whenever
$P K^{-1}i,P K^{-1}j$ have been identified, and conversely.
If these operations identify every site, the full test reduces
exactly to positive $P$ cycle products on $K$-constant letters.
Indeed all $b_i=1$ is then forced, and conversely any solution of
this reduced presentation solves (1). Without the identification
hypothesis the positive system is still a quotient of (1).

For example take $K=(0\,1)(2\,3\,4)$ and $P=(0\,2)(1\,3\,4)$.
Then $R=(0\,4\,1)(2\,3)$ and $F_*=(0\,2\,4)(1)(3)$.
The pair is transitive and plane. Writing $D=P K^{-1}$ gives
$D(2)=1,D(4)=4,D(3)=0$. First identify $1,4$ using $2,4$.
Also $D(3),D(4)$ are in one class so $3,4$ agree.
The resulting positive words are $xy$ and $xy^2$, which force
both letters trivial. This pass has two matched permutations
of the incidence rows and columns, with incidence matrix
$\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)$.

## Signed and vanishing powers in the same action

One may in fact prescribe **any integer** $e_C$ independently on
each $P$ cycle in (3), using the same permutations $L,R$. Charge
$w=\sum_C |e_C|$ in the first inequality of (2). Read $t^e$ as
a signed walk and freely combine the two consecutive runs at
the end of the third step into $t^{e+1}$. The coefficient
normalization is unchanged since only immediate cancellations
were made. At a site with $e_i=0$ the row is $a_{K i}=a_i$.
At $e_i=-k<0$ it is
$$
       a_{K i}=a_{P^{k-1}i}^{-1}\cdots a_{P i}^{-1}.
$$
Indeed the $t^{-k}$ label starting at $P^k i$ has a final
$a_i^{-1}$ which cancels against $a_i$. Thus $k=1$ pins
$a_{K i}$ and $k=2$ identifies it with the inverse of $a_{P i}$.

Keep the same order $(0,2,1,3)$ for $b$. At zero use $(N,u_1)$
for $t$, producing four triangles. At $e=-k<0$ let $t_j$ and
$u_j$ be the positions of the negative runs in traversal order.
Use
$$
            (N,t_1,u_1,\ldots,t_{k-1},u_{k-1},t_k)
$$
at the outgoing $t$ end and its reverse at the incoming end.
For $k=1$ this is $(N,t_1)$. The turn graph has two quadrangles
and $2k$ digons. For $k=1$ these follow directly from the two
negative $t$ occurrences and the two consecutive $b$'s. For
$k\ge2$ its simple graph is the four-cycle on the local ends
in order $0,1,3,2$. The four respective multiplicities are
$2k-3,3,1,3$ in opposite orders, giving the asserted circuits.
These local choices remain compatible since the $b$ order is
independent of $e$ and both ends of each $t$ arrow have the
same exponent.

For $k\ge2$ compress the $k-1$ initial negative positions of
the second word together with the entire final run of $k-1$
in the third word. They are again paired adjacent positions,
now with the inverse orientation on the underlying arrows.
The same sweeps leave a total no larger than before. For
$k=1$ or zero the uncompressed cost is six per site.
Record the family of each walk as before. The signed number
of $t$ steps preceding each $b$ step of the second family
recovers the exponent on the corresponding $P$ cycle,
including all zero exponents.

In the special case $e_i\in\{-2,-1,0\}$ throughout, let $Q$ be
$P$ on the $-2$ cycles and identity elsewhere, and put $B=KQ^{-1}$.
The group is trivial if and only if every $B$ cycle meets the set
$I$ of sites with exponent $-1$. In fact, on any such cycle the
pin at $B i$, $i\in I$, propagates around the cycle by equalities
or inverse equalities, and any cycle missing $I$ supports a
nonzero binary solution.

These systems have at most exponential count. Given the plane pair
$L,R$ and the three site types, start with $P(L i)=R i$ for every
$i\in I$. Whenever $P i$ is known, continue by
$$
\begin{array}{c|cc}
    e_i & B i & P B i \\
    \hline
    0   & L i    & R P i\\
   -1   & L P i  & R P i\\
   -2   & L P i  & R i
\end{array}
$$
from the definitions. This reaches every site since $L I=B I$.
Recover $K=P^{-1}RP$. A transitive plane pair has exponential
inventory up to naming by retaining a spanning tree of its two
cycle classes, the cyclic positions of the remaining ends and
their noncrossing pairing in tree order. Indeed contracting the
tree leaves a single rotation, with the maximal number of circuits
for the remaining pairing, so every chord can be removed as part
of a sequence of adjacent pairs.

[Checks](verify_positive_contact_powers.py)
