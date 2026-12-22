# A bound from the determinant of the fixed Schreier permutations

In the [imprimitive mother $C_3*C_3$](two-cubic-generators-with-one-fixed-site-each.md#the-imprimitive-version-at-one-fixed-pair)
the second generator acts on three blocks by $Q,QA,QB$.
Only $Q$ is unknown. Here is an estimate using the **fixed** pair alone.
It applies to arbitrary cycle lengths as well.

Use rightmost-first products, $|P|=n-c(P)$ and
$$
  D=A^{-1}B,\quad (a,b,d)=(c(A),c(B),c(D)),\quad a+b+d=n+2,
  \qquad \langle A,B\rangle\ \text{transitive}.
$$
Let $t$ be the absolute determinant of the $n$ columns consisting of
$\mathbf1$ and the cycle indicators of $A,B,D$, omitting one cycle
in each list. Thus $t=|\det U|$ in the
[alternating matrix test](third-permutation-alternating.md).
It is a positive integer. Define the integer
$$
   e(A,B)=\min_L\left(|L|+|A^{-1}L|+|B^{-1}L|-(n-1)\right),
                           \qquad L\in S_n.
$$
This is nonnegative by the triangle inequalities. Then
$$
                       \boxed{2^{e(A,B)}\le t.}                   \tag{1}
$$
In fact the proof constructs a reference $L$ achieving excess
at most $\lfloor\log_2 t\rfloor$ without a search over $S_n$.

Count permutations $C=Q^{-1}$ for which the indicators of all
cycles of $C,A^{-1}C,B^{-1}C$ together span the site space over
a field. The number is at most
$$
                  K^n e(A,B)!\ \le\ K^n\lfloor\log_2 t\rfloor!    \tag{2}
$$
for an absolute $K$. A trivial positive word quotient implies this
rank test by abelianization. The bound also applies to the positive
weight at the three maxima, allowing a change of $K$ for the weights.

In particular $\log t=O(n/\log(2n))$ suffices for an exponential
bound. A sequence in the three-block comparison with unbounded
normalized logarithm must, on a subsequence, have both
$e(A,B)\log(2n)/n$ and $(\log t)\log(2n)/n$ tending to infinity.
At $t=1$ the [common full cycle](a-common-full-cycle-for-unit-fixed-pairs.md)
gives a sharper explicit estimate.

## The determinant counts directed trees

The first two cycle lattices modulo constants span a primitive
summand by a spanning tree minor of their incidence graph. A basis
of its integral annihilator is given by $(1-A)\chi$ on the
retained $D$ indicators $\chi$, by
[the incidence identity](third-permutation-alternating.md#passage-in-both-directions).
Pairing this basis with the $D$ indicators computes $t$.
The resulting matrix is a reduced directed Laplacian up to transpose,
on the $D$ cycles, with one arc per site
$$
                          [i]_D\longrightarrow[Ai]_D.
$$
The graph is balanced and connected by transitivity, hence strongly
connected. For any omitted root the determinant counts the choices
of one outgoing arc at every other vertex leading eventually to the
root. Indeed expand each nonroot row as the sum of source minus
target rows for outgoing arcs. A directed cycle makes the chosen
rows dependent. Otherwise ordering by distance to the root gives
a triangular determinant one. Loops cancel.

All three lists of cycles come from pairwise differences of
$1,A,B$. Permuting those three permutations and multiplying all
three on the left by the inverse of the new first one preserves
the lists up to reordering and inversion, and preserves $t$ and
$e$. Translate $L$ by the same left multiplier.

## Reducing the degree

Induct from $n=1$, where $t=1$ and $e=0$. At larger degree some
cycle in the three lists has size at most two since there are
$n+2$ cycles of total size $3n$. Prefer a singleton whenever
one exists. By the preceding symmetry take the chosen cycle in $D$.

If it is a singleton $x$, then $Ax=Bx=z\ne x$ by transitivity.
Take first returns $A',B'$ off $x$. On restoring $x$ as an extra
fixed site in the smaller permutations, denoted by a hat, we have
$$
                A=(x\,z)\widehat A',\qquad B=(x\,z)\widehat B'.
$$
The arc graph simply bypasses a vertex with one incoming and one
outgoing arc. It remains connected, its number of directed trees
does not change (choose a different root), and the cycle sum drops
by one. For any smaller reference take $L=(x\,z)\widehat L'$.
Only its distance to the identity increases, by one. Excess is unchanged.

Now suppose no cycle is a singleton and $D$ has the cycle $(x\,y)$.
Set $z=Ax,\ w=Ay$. Both are outside $\{x,y\}$ since otherwise
$A$ or $B$ has a fixed point. Put
$$
        H_0=(x\,z)(y\,w),\qquad H_1=(x\,w)(y\,z),\qquad s=(x\,y).
$$
For $i=0,1$ define the reduced pair by
$$
        A s^i=H_i\widehat A_i,\qquad B s^{1-i}=H_i\widehat B_i.
$$
Indeed the two left sides agree on $x,y$, with the images given
by $H_i$. On deleting those two sites the difference is $D$
restricted to the others. In the arc graph these are precisely
the two ways to bypass the vertex $v=\{x,y\}$, matching its two
incoming arcs to its two outgoing arcs. The connected components
are the joint orbits of $A_i,B_i$, as one sees by contracting
the difference cycles.

Each bypass has either one or two orbits, say $h_i$. Its pairs
satisfy the cycle equality on every orbit. To see this, deletion
preserves the cycle counts on both modified permutations since
the removed sites go directly outside. The transposition changes
one cycle count by $\pm1$, and the difference loses one cycle.
If the modified permutation merged two cycles, the resulting
pair before deletion is still transitive, since the orbit
partition only coarsens. Deletion keeps transitivity because
the two arrows from each removed site have a common successor.
The new cycle total is then $n$, as required on $n-2$ sites.
If it split a cycle, the total stays $n+2$, requiring at least
two components by the permutation Euler inequality. Splitting
one cycle can create at most two components. Equality in the
sum of the orbit inequalities implies equality on each orbit.

Write $t_i$ for the product of the determinants over these orbits.
The two possibilities are as follows.

* If both bypasses are connected then $t=t_0+t_1$.
* If a bypass is disconnected then $t=t_i$ for that disconnected
  bypass.

For the first assertion delete a root other than $v$ from the
outgoing Laplacian. Eliminate the diagonal pivot 2 at $v$.
The resulting matrix is the mean of the two reduced bypass
Laplacians. In fact each incoming arc is routed with weight
$1/2$ along each exit. The two matrices differ by an outer product
of the difference of the incoming unit vectors and the difference
of the outgoing ones, up to sign, with the root coordinate dropped.
Thus the determinant of the mean is the mean of the determinants
by multilinearity. Restoring the pivot gives the sum formula.

For the second assertion deleting $v$ before reconnecting must
leave the two parts separate. Each part has one incoming and
one outgoing connection to $v$ by balance and connectivity.
Count trees rooted at $v$. On each part the unique arc exiting
to $v$ is forced. Its source is a root for the rest of that
part. This counts precisely the trees on the bypassed part
rooted there, since the new arc starts at the root. Multiply
the two independent counts.

## Lifting the reference

Take the disconnected bypass if available, otherwise the smaller
determinant. On the reduced orbits use induction and let $L'$ be
the disjoint union of their references. Set
$$
                             L=H_i\widehat L'.
$$
Its length grows by two from $|L'|$. Its distances to
$A s^i,B s^{1-i}$ are exactly the two old distances. Undoing
the one transposition adds at most one in total. Thus the
three distances sum to at most
$$
            (n-2)-h_i+\log_2 t_i+3
               = (n-1)+(2-h_i)+\log_2 t_i .
$$
For two orbits $t_i=t$. For one orbit $2t_i\le t$. This proves
(1), including the cost of restoring the names.

## The factorial in the count

For clarity we specify the factorial in the
[three-reference argument](three-reference-permutations-and-the-cycle-rank-of-their-common-recoding.md).
Use a minimizing $L$ and put
$$
        (S_0,S_1,S_2)=(L,A^{-1}L,B^{-1}L),\qquad q=L^{-1}C .
$$
These three references generate transitively as their pairwise
quotients include $A,B$ or their inverses. The words on $S_i q$
are exactly the three required lists. With $v=c(q)$, denote by $o_i$
the number of joint orbits of $S_i,q$ and put
$$
  2g_i=n+2o_i-v-c(S_i)-c(S_i q),\qquad
  \delta=2v+1-\sum_i o_i .
$$
Here $\delta$ is the cycle rank of the connected bipartite graph
joining each $q$ cycle to the three containing orbits, one per list.
All $g_i$ are nonnegative integers by the orbit cycle inequalities.
The $q$ indicators together with the $S_i q$ indicators have rank
at most $v+\sum_i(c(S_i q)-o_i)$ by the orbit sums. Full rank gives
$$
                      \delta+2\sum_i g_i\le e(A,B).
$$

On each orbit the two rotations $q,S_i$ determine an unlabelled
bipartite permutation pair. For an orbit of size $l$ contributing
$g$ to $g_i$, the
[two-tree recording argument](two-factorial-tails-for-the-third-permutation.md#upper-bound)
gives at most $K_0^l(2g)!$ choices. It uses the two rotations
directly, with $c(S_i q)$ return cycles. The first tree joins
the rotation cycles, the second tree joins the return cycles,
and only $2g$ matched pairs remain to specify before restoring
the second tree by noncrossing splits.

As in the three-reference argument, record a rooted spanning tree
of the graph of orbits and $q$ cycles, entering each orbit through
one specified $q$ cycle. The ordered tree, orbit sizes, roots,
colours and subsets of slots for the omitted incidences cost
$O(n)$ bits. At an orbit, use a fixed traversal from its root
to order the other $q$ cycles. At a $q$ cycle use the colour order.
The $\delta$ omitted incidences cost at most $\delta!$ choices
between the marked slots. Each copy of a $q$ cycle is identified
by one cyclic offset, costing at most $2^{3n}$ choices altogether.
This reconstructs all four permutations up to simultaneous naming.
Fixing the named references costs at most $n$ since a conjugator
is determined by one image. The product of the factorials is at
most $(\delta+2\sum_i g_i)!$, proving (2).

At the three maxima, positive weight implies the required rank
over the rationals by the
[two determinant identity](three-colour-balances.md#the-two-determinants-agree).
Every weight is at most $6^{(n-1)/2}$ by the column norm bound.
Thus (2) also bounds the weighted sum up to the stated exponential
factor.

[Checks of the two reductions, determinant recursions, lifted
references and rank bound](verify_fixed_pair_determinant_bound.py)

## Equality at every excess in a universal family

In the [fixed quartet reduction](two-fixed-prefixes-for-the-unrestricted-sphere-count.md)
on $4m$ sites use within each block $0,1,2,3$ the pairs
$R=(0\,1)(2\,3)$. Let $T$ have all pairs $(1\,2)$ and a
single cycle through $0,3$ in consecutive block order.
Then $D=R^{-1}T$ has all pairs $(0\,2)$ and the single cycle
through $1,3$. In the arc graph each small vertex has exactly
two arcs to the large vertex. Root there. Hence $t=2^m$.

For completeness take any $L$ and write $\alpha,\beta,\gamma$
for half the triangle excesses through $L$ between $1,R$,
between $1,T$ and between $R,T$. Then
$|L|=m+\alpha+\beta-\gamma$ and the total excess is
$\alpha+\beta+\gamma$. In each orbit of $R,L$ with $p$ pairs
and $h$ cycles of $L$, the length contribution is $2p-h$.
The sum of $p-1$ over these orbits is at most $\alpha$ by
the permutation Euler inequality. Thus $|L|$ is at most
$2\alpha$ plus the number of orbits with $h=1$. Each such orbit
joins at least one of the private sites $1,2$ to the large
$T$ cycle under $L$. At most $\beta$ private pairs can be
joined to that cycle by the same inequality for $T,L$. So
$|L|\le2\alpha+2\beta$ and $m\le\alpha+\beta+\gamma$.
The identity gives equality. This is the
[quartet excess calculation](three-reference-permutations-and-the-cycle-rank-of-their-common-recoding.md#changing-the-reference-and-the-unrestricted-quartet).

Thus (1) is sharp for every $m$, even on a family representing
the unrestricted problem. This proves sharpness for the reference
length only. It leaves the number of successful multipliers at
these same fixed data to be bounded.
