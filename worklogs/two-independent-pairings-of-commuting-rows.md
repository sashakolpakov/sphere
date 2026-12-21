# Two independent pairings of the rows of a commuting action

In the [four-permutation test](four-permutations-and-a-commutator-equation-in-the-flag-mother.md)
use rightmost-first permutations. Write $n$ for its input size, to
distinguish that size from our number of rows. Suppose
$$
                         sX=Xs,\qquad \pi Y=Y\pi.
$$
In particular the common commutator is trivial. All three required
plane tests then follow from connected plane pairs $s,\pi$ and
$X,Y^{-1}$, since $O=X$ and $V=XY$.

For $k$ divisible by four, $m\ge2$ even and $n=mk+1$, there are at least
$$
                     \big((k/2-1)!!\big)^2
$$
simultaneous conjugacy classes satisfying these conditions and with
the pinned group in (3) of the test **exactly** $F_k$. In particular
one may take $m\to\infty$ with $m=o(\log k)$, so the normalized
logarithm of the number is unbounded even though the rank divided by
$n$ tends to zero. This is a count of actions before the trivial group
test. An exact description of the remaining letters identifies what
any change at one of the two ends has to eliminate.

## The word group on an alternating path

In fact suppose $X,\pi$ are involutions, each with a single fixed
site, and their transpositions form one alternating path on all
sites. Neither planarity assumption is needed for this word
calculation. In an arbitrary group put
$$
      A_i=u_i^{-1}u_{s^{-1}i},\qquad B_i=u_i^{-1}u_{\pi i}.
$$
The commuting version of equation (3) of the test is exactly
$$
                A_{Xi}A_i^{-1}=B_i B_{Yi}^{-1}.
$$
Write $g_i$ for the common value. It is trivial at an $X$-fixed
point. The conditions $g_i=1$ and $g_{Xi}=1$ are equivalent since
$X$ is an involution. Likewise $g_i=1$ and $g_{\pi i}=1$ are
equivalent since $B_{\pi i}=B_i^{-1}$ and $Y\pi=\pi Y$.
Propagation along the path now gives
$$
                      A_{Xi}=A_i,\qquad B_{Yi}=B_i
$$
everywhere.

The first equality says that the left multiplier $u_{Xi}u_i^{-1}$
is constant on each $s$ cycle. The second says that the right
multiplier $u_i^{-1}u_{\pi i}$ is constant on each $Y$ cycle.
When $X$ exchanges two $s$ cycles the two left multipliers are
inverses, giving one unconstrained letter. On an $s$ cycle fixed
setwise by $X$ the multiplier squares to one, and it equals one
if $X$ fixes any site of that cycle. The same description holds
for $\pi$ acting on the $Y$ cycles.

These are **all** the relations on the multipliers. In fact, pin
any $u_i=1$ and traverse the path from there. At an $X$ step
multiply on the left by the prescribed multiplier of the current
$s$ cycle. At a $\pi$ step multiply on the right by that of the
current $Y$ cycle. The inverse rules give the required equations
at both ends of each step. There is no remaining circuit to test.
These constructions are inverse substitutions over every group.

## A planar half with arbitrary paired rows

Put $c$ equal to the cyclic order of $k$ rows. Choose a perfect
matching $\tau$ of the rows with $c\tau$ a full cycle. We can
do this in at least $(k/2-1)!!$ ways. Pair up the $k/2$ successive
doublets in the order of $c$ arbitrarily. For matched doublets
$(a,a'),(b,b')$ use $(a\,b)(a'\,b')$ in $\tau$. To see that
$c\tau$ is full, insert the matched doublets successively. In
the cyclic order of the product the path entering $a$ visits
$a,b'$ and exits just after $a'$ in the underlying row order.
Similarly the path entering $b$ visits $b,a'$ and exits just
after $b'$. Thus insertion preserves one cycle, including
when the two doublets are consecutive. The first two doublets
alone give one cycle.

On each row use sites $0,\ldots,m-1$ in order as one $s$ cycle.
Add one site $*$ fixed by $s$. Write $L=m-1$. Define $\pi$
initially by
$$
         (1_i\,2_i)(3_i\,4_i)\cdots((L-2)_i\,(L-1)_i),
                 \qquad (L_i\,0_{ci})
$$
at every row $i$. Replace the external pair at one prescribed
row $r$ by $(L_r\,*)$, fixing $0_{cr}$. The pair $s,\pi$ is
connected plane. Indeed its external transpositions connect the
rows and $*$ in a path. Taking these first on $s$ leaves a
single cycle. Every internal pair then splits a cycle, since
its two positions are consecutive on their row and none of
the other transpositions uses them. This gives the plane
cycle equality.

For each pair of rows take its smaller member $i$ and put
$j=\tau i$. Let $X$ match $t_i$ to $(t+1)_j$ modulo $m$ and
fix $*$. This commutes with $s$. Ignoring the external $\pi$
arrows on these rows, the remaining $X,\pi$ paths connect
$0_i$ to $L_j$ and $0_j$ to $L_i$. The latter is a single
$X$ edge. The former successively uses
$$
       (2h)_i,\ (2h+1)_j,\ (2h+2)_j,\ (2h+1)_i,\ (2h+2)_i
$$
for $0\le h<(m-2)/2$, finishing with the step $(m-2)_i,L_j$.
Together these paths visit every site of the two rows. Restoring
the external transpositions before the replacement makes a
single circuit, since passage from one row start to the next
is $c\tau$. The replacement at $r$ cuts the circuit into one
path and adds the endpoint $*$.

## Using a second arbitrary half

Make a second such half independently, with the same dimensions
and the same conventions. Denote its permutations by
$\widehat s,\widehat\pi,\widehat X$. Map its alternating path
to the first, exchanging edge types, by the unique bijection $J$
sending the $\widehat X$ fixed endpoint to the $\pi$ fixed
endpoint. Then
$$
               J\widehat X J^{-1}=\pi,\qquad
               J\widehat\pi J^{-1}=X.
$$
Take $Y=J\widehat s J^{-1}$. This commutes with $\pi$ and the
other required pair $X,Y^{-1}$ is connected plane by the second
half. Here inversion and exchanging the two generators preserve
the plane equality because one of them is an involution.

Every nontrivial $s$ cycle is exchanged with another by $X$,
and every nontrivial $Y$ cycle is exchanged with another by
$\pi$. The two singleton cycles contribute no letter. The
path calculation therefore gives the free group of rank
$k/2+k/2=k$.

Finally the first half $s,\pi$ is fixed independently of the
two row matchings. Any simultaneous conjugacy must fix the
unique $\pi$ singleton and hence every site by transitivity.
The $X$ arrows recover $\tau$. Likewise the second half has
fixed $\widehat s,\widehat\pi$. Its conjugator $J$ is uniquely
recovered from $Y,X$ by the same fixed point argument on
$\widehat\pi$. Now $J^{-1}\pi J$ recovers the second matching.
Thus no further naming factor is needed.

[Checks](verify_twin_path.py) verify the two halves, the integral
rank of the test matrix and the free substitutions over a
nonabelian group.
