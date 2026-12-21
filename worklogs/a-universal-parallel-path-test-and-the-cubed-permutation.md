# A universal parallel-path test and the cubed permutation

Use the [parallel paths in the free mother](two-functional-diagrams-on-parallel-paths-in-the-free-mother.md).
Take $f,t$ both permutations on $n$ sites, so no zero targets.
Write $L$ for the prescribed full cycle. Set
$$
              Y=t f^{-1},\qquad Z=t^{-1}f t .
$$
These are $D^{-1},E$ in the two-list notation. Compose rightmost
first. Call $U$ a prefix of $L$ if $|U|+|U^{-1}L|=n-1$ in
transposition length. Count the named pairs $t,f$ passing both
list tests and the full group test
$$
                         z_i z_{ti}=z_{f i}.                    \tag{1}
$$
Let $P_n$ be their number.

* The superexponential lower bound for unmarked spheres is equivalent
  to unbounded $\log(1+P_n)/n$. For this equivalence one may even
  require $Y,Z$ to be prefixes of $L$, transitive together, with
  $Y^2=1$ and $Z$ having cycles of size at most three.
* If $t^3=1$ the count is at most $K^n$ for an absolute $K$.
  Here $Y,Z$ may have any cycle sizes, with any number of joint
  orbits, and trivial abelianization suffices in (1).

The first statement locates the full problem on the single simple
bipartite graph consisting of one direct edge and $n$ paths of length
three. The second uses the two lists, including their relative orders.

## From the twisted square

One has
$$
                     t^2=Y t Z .
$$
Conversely, given $Y,Z,t$ with this equation, $f=Y^{-1}t=t Z t^{-1}$
recovers the data. The substitution $x_i=z_{ti}$ changes (1)
exactly to $x_i x_{ti}=x_{Zi}$. This is the
[universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
with unknown $t$.

Suppose both $Y,Z$ are prefixes of $L$. In the second list put the
single incoming end before the outgoing mark at each block. This
is noncrossing since the cycles of $Z$ follow $L$ on noncrossing
parts. In the first list put the single end after the mark,
using the cycles of $Y^{-1}$ which follow the reverse order.
The cuts now match automatically and the ends correspond by $t^2$
because $Y^{-1} t^2=t Z$. Thus every passing square with these
prefixes contributes to $P_n$, with no need to choose a new $L$
for each solution. The [involutive coefficient refinement](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
gives the additional restrictions in the first statement. For the
other direction the paths have only $3n+1$ sites, including one
direct edge, and their partitions recover both permutations.
Use the [free-mother comparison](two-functional-diagrams-on-parallel-paths-in-the-free-mother.md#the-permutations-and-the-group).

## The converse for arbitrary orders on the ends

Give a site sign $+$ if its incoming end comes before its mark
and $-$ otherwise, separately in each list. For a noncrossing
list with bijective function the sign is constant on each function
cycle. To see this, the interval of positions strictly between
the two matched positions has even size. Since blocks have size
two, the incoming position of the target has opposite parity
to the outgoing position of the source. This is precisely sign
agreement. A cycle on plus sites must follow the circular order
and one on minus sites its reverse. Indeed on the cycle alone
a noncrossing perfect matching has an adjacent pair. In the plus
case, for a nonsingleton cycle this must join a mark to the
incoming end of the next block. Contracting those blocks keeps
one plus block and preserves the cycle. Induction gives its order.
Reverse the circle for minus. Different cycles cannot interlace
since each is connected by its own chords and consecutive block
positions.

Write $\epsilon$ for the signs in the first list. The signs in
the second are $-\epsilon(ti)$. Thus $Y^{-1}$ preserves
$\epsilon$, and $Z$ preserves $\epsilon\circ t$. It follows
that $f=t Z t^{-1}$ preserves $\epsilon$, so $t=Y f$ does too.
Consequently signs are opposite at every site, $Y,Z$ preserve
the same two subsets, and on each subset they are prefixes of
the same circular order, reversing it on one subset.

In particular $Y,Z$ satisfy the plane cycle test on every joint
orbit. For an algebraic check restrict to a joint orbit of size $b$.
The restrictions remain prefixes of a common full cycle on it.
The triangle inequality via that cycle gives
$|Y^{-1}Z|\le 2b-2-|Y|-|Z|$ there. The reverse bound is the
permutation Euler inequality.

## No choices matching the joint orbits

The group test forces $t$ to preserve each orbit of $\langle Y,Z\rangle$.
For a binary function $v$ constant on those orbits put
$x_i=v_{ti}-v_i$. Then
$$
 x_i+x_{ti}=v_{t^2 i}-v_i=v_{t Z i}-v_{Z i}=x_{Z i}.
$$
Trivial abelianization forces $x=0$. Since this holds for every
such $v$, the assertion follows. The group presentation splits
as a free product over the orbits, so its integral test applies
separately on each.

Now impose $t^3=1$. On each orbit the
[order-three bound](order-three-solutions-of-the-universal-twisted-square.md)
gives exponentially many named choices for $t$ at the prescribed
coefficients. Multiply these bounds over the orbits. The two
lists themselves have at most $2^{2n}4^{2n}$ choices by marking
each block and recording two noncrossing matchings. This proves
the second assertion.

[Checks](verify_universal_parallel_paths.py) compare the cuts, the
two systems of group words, prefix and orbit tests, and the
order-three conclusion.
