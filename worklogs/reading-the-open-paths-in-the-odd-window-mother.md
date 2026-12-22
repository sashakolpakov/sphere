# Reading open paths from two permutations of the odd window mother

Use the [odd window words](odd-positive-windows-and-a-square-root-in-the-mother.md)
with the [singleton extension](singletons-in-the-odd-window-test.md).
Write $I=\operatorname{Fix}(J)$, $X$ for the other sites and $d$ for
the total degree. Put
$$
             R=J^{-1}D,\qquad M=D J,\qquad H=M R=D^2 .
$$
Permutations act rightmost first. Assume $D,J$ are transitive
together, $cR+cM+cH=d+2$, and the abelianization of the odd
window group is zero modulo two. This last assumption is weaker
than its required triviality. Work up to simultaneous conjugacy.

The **partial action** on $X$ retains $J$ there and just the arrows
$i\to Di$ within $X$. It has $t$ components, meaning joint orbits
using both directions of all these arrows. With $X$ empty there
is only the full $D$ cycle. Otherwise the following bounds hold,
with $C$ absolute.

* At any fixed partial action the number of admissible reconnections
  through the singleton sites is at most $C^d t!$. For a connected
  partial action this is exponential even if there are linearly many
  open paths.
* With **all** partial actions allowed, let $b_\ell$ count cycles of
  $D$ of length $2\ell$ lying entirely in $X$. The number for a
  prescribed list of these counts is at most
  $$
              C^d\prod_{\ell\ge1}(2b_\ell-1)!! .                 \tag{1}
  $$
  In particular this is exponential whenever
  $\sum_\ell b_\ell\log(1+b_\ell)=O(d)$. Arbitrarily many other
  even cycles are allowed.
* For a fixed partial action there is also a bound
  $$
            C^d\prod_{j=1}^t\prod_\ell(2b_{j,\ell}-1)!! ,        \tag{2}
  $$
  where $b_{j,\ell}$ counts just the indicated closed cycles inside
  component $j$. Repeated components of bounded size are free at
  exponential scale. The empty double factorial is one.

If the integral abelianization vanishes, at **any fixed partial
action**, the logarithm of one plus the number of reconnections
is at most
$$
                   \frac{|X|}{6}\log\log(3d)+O(d).               \tag{4}
$$
This is a bound on one family of completions. Its quantifier on
the partial action matters if that action also varies.

## Recovering a graph on the active sites

The binary condition used below is
$$
       f_{Di}=f_i,\qquad \sum_{i\in U} f_i=0\quad
         (U\text{ any }J\text{ cycle})\quad\Longrightarrow\quad f=0.
                                                                    \tag{3}
$$
Indeed set $z_i=f_i$ in the odd window equations over the additive
binary group. All $u_i$ vanish and the product equations become the
displayed sums. This works also at singleton sites.

First the pair $R,M$ is transitive. If $a$ is constant on its orbits,
then
$$
             a_{Di}=a_{J^{-1}i},\qquad a_{J^{-1}Di}=a_i .
$$
Thus $f_i=a_i+a_{J^{-1}i}$ passes (3). This makes $a$ constant under
$J$ and then $D$, proving the claim. The count of $R,M$ up to names
is consequently exponential in $d$. This is the usual permutation
pair code at $cR+cM+c(MR)=d+2$ using a rooted ordered incidence
tree, its remaining slots and a noncrossing matching in tree order.
Marking $I$ costs another $d$ bits.

From $R,M,I$ alone make a graph $F$ on $X$.

1. Keep the $R,M$ links whose two ends are active.
2. At each $y\in I$, pair $R^{-1}y$ with $M^{-1}y$ if active, and
   pair $Ry$ with $My$ if active. For each pair both sites are active
   or both are idle.

In terms of the partial action these additional edges join $i$ to
$J^{-1}i$ at every start or end of an open path. Indeed the two
predecessors of $y$ are $D^{-1}y,J^{-1}D^{-1}y$, and its successors
are $J^{-1}Dy,Dy$. Include paths with just one site. The graph is
independent of the reconnection. In detail an internal arrow $i\to j$
gives the two links
$$
                  i\longrightarrow J^{-1}j,\qquad
           J^{-1}i\longrightarrow j
$$
of types $R,M$ respectively. These rules recover all of $F$ in
either description.

**The components of $F$ are precisely the partial components.**
All edges stay inside those components. Conversely let $a$ be
constant on $F$ components. Put $f_i=a_i+a_{J^{-1}i}$ on $X$ and
extend by zero on $I$. The two internal links imply $f_i=f_j$
at each internal arrow, while the extra edges force zero at every
open end. The sums on $J$ cycles vanish by cancellation. Now (3)
shows that $a$ is constant on $J$ cycles and hence along every
internal arrow. This proves the assertion.

For fixed partial data the alignment of the two copies of $F$ costs
at most $t!C_0^d$ choices. Indeed the degree is at most four and
one can map each connected component along a rooted spanning tree,
choosing the root image and then at most four choices per step.
This recovers $J$ on $X$ and therefore everywhere, and $D=MJ^{-1}$.
This proves the first bound.

## Exact recovery on paths and the remaining roots

No alignment is needed to read the paths. For $y\in I$ we know
$Dy=My$, and hence the entire $D$ cycle containing $y$ by iterating
$H=D^2$ from $y$ and $My$. Any two such descriptions agree on
a true input. On those cycles we know $J^{-1}i=R D^{-1}i$ as well.
This determines every position of every open path.

Off those cycles the only possibilities for $D$ come from square
roots of the remaining $H$. An odd cycle of $D$ gives a single
cycle of $H$ with unique cycle-preserving square root. A cycle
of length $2\ell$ pairs two $\ell$ cycles with $\ell$ choices of
relative phase. Mark the cycles in pairs by one bit each, group
by length, and choose their matchings. The product of the phase
counts is at most $2^d$. This gives (1) because $J=DR^{-1}$.

Both $H$ cycles of any such pair are in a common $F$ component
by the component assertion. At fixed partial input the lists
of counts on components of the decoded $F$ can be recorded in
$O(d)$ bits by a composition of cycle lengths per component.
Thus matching separately on each component gives (2).

For instance at a fixed partial action with many repeated components
one may additionally divide the first bound by the product of the
factorials of their multiplicities. Permuting identical input copies
does not change the transported partial action. All these choices act
freely on the set of alignments.

## Combining both counts by size

Assume the integral test. For a component $j$ of size $m_j$ with
$r_j$ cycles of $J$, there are at most $r_j/2\le m_j/6$ even
closed $D$ cycles. To see this, use the
[forced permutation on the relators](odd-positive-windows-and-a-square-root-in-the-mother.md#two-consequences-of-rank).
The argument there for the block matrix applies without change
at $k_i=1$ since the $u$ variable at a singleton equals its $z$
variable after imposing the product row. Each even closed cycle
gives an alternating vector whose sums on the $J$ cycles are
supported in component $j$. These vectors are independent and
change sign under the forced permutation. The space of such
vectors supported on $r_j$ coordinates has dimension at most
$\lfloor r_j/2\rfloor$, by using only even permutation cycles
contained entirely in the support set. This proves the assertion.
In particular $\sum_\ell b_\ell\le |X|/6$ also in (1).

Use the alignment code only on the components with $m_j>\log(3d)$.
There are at most $d/\log(3d)$ of these, so even an arbitrary
ordering of them costs $O(d)$ bits. Use the root code separately
on each remaining component, without aligning them to the input.
The open paths already have names on the decoded $R,M$ copy.
The internal $D$ images in each small component are recovered
there by its square roots, and in each large one by its alignment.
The total log cost of matching cycles on the small components is
at most
$$
             \sum_{m_j\le\log(3d)}\frac{m_j}{6}\log m_j
                \ \le\ \frac{|X|}{6}\log\log(3d).
$$
This proves (4). If only the binary condition is used, the same
proof works with $1/3$ instead of $1/6$. The indicators of the
closed cycles project to independent vectors on the $r_j$ word
coordinates by (3).

[Checks of the two graph descriptions and the inverse on open paths](verify_odd_window_path_decoder.py).
