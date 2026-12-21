# When the square determinant forces a second cycle equality

Use the [twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
$K^2=YKZ$ with $Y,Z$ transitive together on $n$ names and
$c(Y)+c(Z)+c(Y^{-1}Z)=n+2$. Permutations compose rightmost first.
Require only that the relations $x_i x_{Ki}=x_{Zi}$ have trivial
integral abelianization.

**Order three.** If $K^3=1$, including arbitrary fixed sites, then
$$
                    c(Z)+c(K)+c(ZK^{-1})=n+2.                         \tag{1}
$$
There are at most $C^n$ such simultaneous conjugacy classes and
at most $n C^n$ roots for fixed $Y,Z$. These assertions also hold
on the blocks of any common system of imprimitivity on which $K$
induces a permutation of order dividing three.

## A square root with independent integer powers

Here is the general estimate giving this result. For permutations
$D,S$ put $U=DS$, $W=S^{-1}D$, $V=S^{-2}$. Assume
$$
               \langle U,W\rangle\text{ transitive},\qquad
               c(U)+c(W)+c(D^2)=n+2 .
$$
Take nonzero integer $t_C$ for every $S$ cycle, with
$1/t_C\le |C|/2$. Use the equations
$$
 w_i w_{Di}=(w_i w_{S^{-1}i}\cdots w_{S i})^{t_C}
                  \quad(i\in C)
$$
where the parenthesis reads the $S^{-1}$ cycle exactly once.
Suppose the abelian relation matrix is unimodular. The pair $U,V$
satisfies the rotation equality on each joint orbit, and the
number of simultaneous classes of $D,S$ is at most $C_0^n$.
With strict inequality on every power the even $S$ cycles link
the joint orbits of $U,V$ as a tree and
$$
            \big||C|t_C-2\big|=
            \begin{cases}
                 1 & |C|\text{ odd},\\
                 2 & |C|\text{ even}.
            \end{cases}                                         \tag{2}
$$
Thus lengths are at most four even if arbitrarily large powers
are offered.

For the order-three application take $D=ZK$, $S=K^{-1}$,
so $U=Z$, $W=Y^{-1}$ and $V=K^2=K^{-1}$. On a triple take power one
and on a singleton take power three. Cancelling the leading letter
gives exactly $x_{ZKi}=x_{Ki}x_{K^2 i}$ including at a fixed site.
The second equality for $U,V$ is (1), and $Y$ is recovered.
Naming a fixed transitive coefficient pair costs at most $n$
choices since one site image determines an automorphism.

For a system of $b$ blocks of size $f$, the induced pair is
transitive. Its first cycle sum must be $b+2$, since otherwise
it is at most $b$, and each cycle lifts to at most $f$ cycles.
The integer matrix of the twisted square preserves the primitive
sublattice of block-constant functions. In an adapted basis its
diagonal blocks have integer determinants with product $\pm1$.
The restriction is the relation matrix on the blocks. This proves
the block assertion. In particular with $K^3$ preserving every
block individually the count upstairs is at most
$$
                         C^b(f!)^{2b}
$$
by choosing the two permutations $Z,K$ over a representative block
action. This already gives an exponential bound at every bounded
block size. An improved lift count is given below.

There is also a restriction directly on the block coefficients.
Write $y,z,k$ for the three induced permutations. By (1),
$c(y)=c(zk^{-1})$ and $c(k)\ge b/3$ imply
$$
                       c(y)+c(z)\le 2b/3+2.
$$
If $y^2=1$ and $z$ has cycles of length at most three,
$c(y)+c(z)\ge 5b/6$, so $b\le12$. In particular this rules out
large order-three block actions for the
[universal involution and short cycles](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
The cycle length bound on $z$ descends from the corresponding
bound on $Z$.

## Binary rank on even D cycles

Use k=n in the calculations below. Let m=cS and h be the number of even S cycles. Write e,o for the
numbers of even and odd D cycles. Let r=o(U,V), d=r-1 and g the
nonnegative integer given by the orbit inequality

    cU + c(UV) + cV = k+2r-2g.

Since UV is conjugate to W, one has

    2e+o = m+h-2d+2g.                                    (3)

On the r orbits of U,V each even S cycle links the two orbits
containing its two V cycles. This graph is connected, since U,S
generate a group containing both U,W. Hence h>=d. Use pullbacks
on vectors and let Delta be the matrix of S cycle sums. The integer
relation matrix is

    M = I+D-Delta^t diag(t_C) Delta.

Let A be the e by m matrix of alternating incidences, one row
per even D cycle, recording the signed number of visits to each
S cycle with alternating signs. It has full binary row rank when
M is unimodular, since a dependency would give a binary vector
v constant on D with Delta v=0. The even S columns of A have binary
rank at most h-d. Indeed along any D cycle every step i -> U S^-1 i
uses the link belonging to its S cycle if even, or stays at the same
vertex if odd. Hence the restriction of every row to even columns
is a binary cycle of the connected graph of links.

Use an integer unimodular row change to put A in block form

       odd S   even S
        B        0          a rows
        C        H          b rows

with b the rational rank of the even S columns and H of rank b.
Then each maximal minor of H is divisible by 2^max(0,b-h+d).

We claim that B B^t has binary rank at most 2g. Consider vectors v
in the span of the first a changed even D-cycle indicators over F2.
Thus v is D-constant and its even S sums vanish. Write
f(v)=(I+S)v=(I+U)v. Its sums vanish on U and on V. For an even
S cycle, each of the two V sums of f is the full S sum of v.
The space of all vectors with zero U,V sums has dimension
k-cU-cV+r=c(UV)-r+2g by incidence rank. It contains

    Y={(I+V)y : y constant on VU},

of dimension c(UV)-r, since Vy=U^-1 y and the kernel on such y is
the joint constants. If f(v) belongs to Y, write

    v=(S^-1+S^-2)y+l,

where l is S-constant, using (I+S)(S^-1+S^-2)=I+V. For every v'
in the same span,

    ((S^-1+S^-2)y) dot v' = y dot (S+S²)v' = 0,

because Sv'=Uv' and Vy=U^-1 y. Thus v dot v'=l dot v'.
But v dot v'=0 since even D-cycle indicators are mutually
orthogonal including self-pairings. On the odd S cycles Delta v
is exactly the constant l there, and on the even ones Delta v'
vanishes. Hence Delta v dot Delta v'=0. This proves that the Gram
form factors through the 2g-dimensional quotient by Y in its first
argument. Consequently

    det(B B^t) >= 2^(a-2g).                                 (4)

## Integral determinant

For nonzero t_C with 1/t_C < |C|/2 put l_C=|C|.
The determinant estimate is

    |det M| >= 2^(o-m+e) sum_{|I|=e} det(A_I)^2
                    product_{i in I}|t_i|
                    product_{i outside I}|l_i t_i-2|.       (5)

Indeed augment I+D with off-diagonal blocks Delta^t, Delta and
lower block diag(1/t_i), multiplying back by product |t_i| at the
end. The kernel of I+D has one normalized alternating vector on
each even cycle of length l. Its complement contributes 2^o times
the product of these lengths, by evaluating the cycle polynomials
at -1 and discarding simple zeros. The alternating coordinates
couple to the bottom variables by the rows of A divided by sqrt(l).
In an orthonormal splitting along the row space of A and its
orthogonal complement, expansion in the alternating rows and
columns thus contributes det(A A^t) divided by the same product
of lengths. The resulting factor is 2^o det(A A^t) times the absolute determinant
of the compression to ker A of
diag(1/t_i)-Delta (I+D)^+ Delta^t, before multiplying back.
For B=I+D, the identity B+B^t=B B^t shows that the sum of
its pseudoinverse and its transpose is the projection onto the
kernel complement. The omitted alternating components annihilate
the image of ker A under Delta^t. The symmetric part there is the compression of
diag(1/t_i-l_i/2), negative definite. The absolute determinant is at
least that of the symmetric part by congruence with the inverse
positive square root of its negative and the skew spectral theorem.
The complementary minor identity, or orthonormal bases of row A
and ker A followed by Cauchy-Binet, gives (5).

Retain all terms using b even S columns. Their minors factor as B
minors times H minors. The odd weights are at least one and the
unselected even weights at least two. Therefore

    1 >= 2^(o-m+e+h-b) det(B B^t) det(H H^t)
      >= 2^(o-m+e+h-b+a-2g+2 max(0,b-h+d))
       = 2^(2 max(0,h-d-b)),

by (3), (4), and the divisibility of H minors. All inequalities are
equalities. In particular b>=h-d, and H has exactly one nonzero
maximal minor. Also all A minors with fewer than b even columns
vanish. Thus the odd columns of A have rank exactly a, so every
row of C is a rational combination of rows of B. Since the entire
row sums of A vanish, H has zero row sums too. If b>0 its unique
nonzero maximal minor would force the row space to be a coordinate
space, impossible for rows of sum zero. Hence b=0 and h=d.

Now B has all e rows, B B^t has determinant 2^(e-2g), and its
binary rank bound implies all Smith factors are 1 or 2. The integral
orthogonal reflection I-2 B^t (B B^t)^-1 B fixes the all-ones
vector, so it is a permutation involution. Its minus eigenspace is
spanned by e disjoint coordinate differences. Thus det(B B^t)>=2^e
and g=0. Since all row sums of A vanish, any one column can be
omitted without lowering rank. Equality in (5) therefore forces
|l_i t_i-2|=1 on each odd cycle and 2 on each even cycle. This
gives the claimed length restrictions, and the r-1 links form
a tree by connectivity.

## Recovery

The orbits of U,V are plane pairs. Record these anonymously, one
rooted pair per vertex of the tree of links. At each vertex mark the
V cycles that are half of an even S cycle and, at nonroots, the one
used to reach its parent. Cost is exponential in the total number
of letters. Order children by any canonical local order of their
marked cycles, so the recursive tree record determines every pairing
of the halves. On a single odd cycle S is determined by V, on two
paired V cycles restoring S takes at most their common length choices.
These phases have exponential product bound. Finally D=U S^-1.

## Equality lengths can be suppressed

This extends the exponential bound to every choice with t_C nonzero
and 1/t_C <= |C|/2. The extra cases are t_C=1 on length two and
t_C=2 on length one. On each such discarded cycle, the relations
are exactly w_{U i}=w_i on its sites, since D=U S^-1.

First observe that the preceding determinant argument applies without
the numerical condition or transitivity. Use d=r-o(U,S) in place of
r-1, since the component graph has that rank. Define

    eta = 2e+o - (m+h-2d+2g).

At the last determinant estimate the rightmost power of two becomes
2^(eta+2 max(0,h-d-b)). Thus under the strict length hypothesis
and integral triviality we have eta<=0. If eta=0 all equality
conclusions hold separately in the U,S components.

Discard the equality-length cycles, say p pairs and q singletons.
Every cycle of U must retain a site. Otherwise assigning a free
value on a fully discarded cycle and one elsewhere would solve
the original equations. After reindexing by S the only occurrence
of an outside output is w_{U i} at the site i. Use first return
U' on retained positions and restriction S'. The group is unchanged
because every discarded letter is the next retained value along U.
The cycle counts of U, UV and the joint orbit count r of U,V
are unchanged. Indeed discarded sites are fixed by V and suppress
along their U strings in both lists. Thus g is unchanged too.
Write a'=o(U',S').

Restore the sites one whole S cycle at a time in their recorded
U positions, with V trivial on each new site. In D=U S^-1,
a singleton simply lengthens a cycle by one. A pair first inserts
the two sites along D, then exchanges their two successors, since
both new sites would have been fixed by S before its transposition.
This raises c(D²) by at most two. If it joins different D cycles
the gain is at most zero. The resulting length is the sum of the
old lengths plus two, so its even indicator contributes no more
than needed for this estimate. At least a'-1 pairs join different
U,S components and thus different D cycles. Therefore

    c(D'²) >= c(D²)-q-2p+2(a'-1)
             = m'+h'-2(r-a')+2g.

Here D'=U'S'^-1. Thus eta' >=0. Equality is forced throughout by
the strict case, giving g=0 and the tree description on every
retained U',S' component. All pairs joining components form a tree
and every remaining pair splits a D cycle.

To recover, supply the anonymous retained components and the extra
slots along each U' in unary, with singleton or paired type marked.
Select the connecting pairs as a spanning tree on the retained
components and perform these transpositions first, after inserting
every extra slot with S temporarily fixing it. The tree pairs
necessarily join. All other transpositions split: their total
number of joins is invariant under reordering since the product
is fixed and all transpositions commute. The same join count holds
when all slots are inserted first, because insertion of unprocessed
slots does not change the orbit relation between old sites.
Encode the tree by marking the slots involved and rooting it as
above, with one parent slot at each nonroot component. The other
slots pair noncrossingly on the now known D cycles. This keeps
the bound exponential even when a' grows.

## Counting lifts

Let $a$ be the number of genuine triples of the induced $K$ on
$b$ blocks of size $f$. In fact the number upstairs is bounded by
$$
                    C_2^{bf} (f!)^{\min(2a+1,\lfloor b/2\rfloor+1)}
$$
for a fixed block profile. Send
the transitive pair $Y,Z$ upstairs by the
[rotation count](higher-permutation-roots-in-the-commuting-mother.md#a-count-for-the-higher-roots).
For a transitive pair, marking the block of a single site gives
the entire block system by translation. Send the induced root on
the resulting named blocks as proved above.

Write $k,z$ for the maps on blocks, $X_i$ for the transport of
$K$ out of block $i$, and $Y_i,Z_i$ for the coefficient transports.
All are bijections between the indicated fibres. The equations are
$$
                 X_{ki}X_i=Y_{kzi} X_{zi} Z_i .
$$
On the $k$ cycles draw arrows from $[i]$ to $[zi]$. This graph
is connected and balanced, hence strongly connected. Supply one
transport at a root. Whenever a $k$ cycle is reached, supply
its remaining transports, at most two for each genuine triple and
none for a fixed site. The equations give all its outgoing
transports. This proves the first estimate.

For the second estimate assume $b>1$, the other case being immediate.
Every position triple $(i,ki,zi)$ with a repetition has a double
position and a single position. A triple repetition would be a
common fixed site. Direct an arrow from the double position to the
single one. Every site occurs three times in total, so outdegree
is at most one. Indegree is at most one as well, since two rows
with the same single position would coincide modulo two. Each
nonisolated component is a directed path or cycle. Supply one
transport to start each such path or cycle, then determine the rest
by solving the equations at the single positions in order. This
costs at most half as many transports as sites recovered. If
there were no repetitions supply one initial transport. The triples of positions
$(i,ki,zi)$ connect the sites by transitivity. Repeatedly process
a triple meeting both the known and unknown sites. If it has two
distinct unknown sites, supply one and determine the other by the
equation. If just one unknown occurs once, solve directly. Every repeated
triple is already complete. This proves the second estimate even
without the order-three condition once the induced root is supplied.

[Determinant, deletion and transport checks](verify_second_square_equality.py).
