# A third plane pair from the switched return rank

Use the [cycle-power test](cycle-powers-and-a-switched-tree-in-the-free-mother.md)
with $t=S^{-1}q$, $u=r^{-1}qr$ and the endpoint difference
$p=q'^{-1}q$. These are permutations of $d$ names.
Let $o(a,b)$ denote the number of joint orbits, and set
$$
 g(a,b)=\tfrac12\big(d+2o(a,b)-c(a)-c(b)-c(a^{-1}b)\big).
$$
A plane pair in this note means $g=0$, with any number of orbits.

**Necessary condition.** Every pass satisfies
$$
             g(t,u)=g(tp^{-1},up^{-1})=0.
$$
In particular the two pairs have the same number of orbits, namely
$(1+c(t^{-1}u))/2$. This works at binary rank alone. For example
if $h$ is the component count of the switched graph and $b$ the
binary rank of its projected walk rows, then
$$
                 \max\{g(t,u),g(tp^{-1},up^{-1})\}\le h-1-b.       \tag{1}
$$
When the first pair is plane the whole nonabelian word test on
any component with prescribed tree labels has a simpler form.
One may use a variable $y$ per $t$ cycle and $z$ per $u$ cycle,
with one pinned vertex per joint orbit, and the equations
$$
                   x_{[i]_p}=y_{[i]_t}^{-1} z_{[i]_u}           \tag{2}
$$
for all sites. Each solution on edge letters of the walk rows
has exactly one such normalized extension.

## A linear calculation on three lists

First take arbitrary $t,u,p$ with $g(t,p)=g(u,p)=0$.
Work over any field. For a permutation $v$ let $D_v$ be the
space of functions constant on its cycles, and let
$A_v=D_v^\perp$ be the lists having zero sum around each cycle.
For $x\in A_v$ choose a primitive $f$ satisfying
$x_i=f(vi)-f(i)$. On $A_v$ use the well-defined form
$$
                   B_v(x,y)=\sum_i f(i)y_i .
$$
Changing the primitive adds an element of $D_v$. By telescoping
products of primitives,
$B_v(x,y)+B_v(y,x)=-\sum_i x_i y_i$.
Also $B_v(x,x)$ equals the sum of $x_i x_j$ over all unordered
pairs of distinct sites in a common $v$ cycle. This equals the sum over
all unordered pairs since the cross terms between distinct cycles
vanish. Thus the difference of two such forms on the common domain
is alternating even in characteristic two.

On $F=A_t\cap A_u$ take $B=B_t-B_u$. Its radical $R$ consists
precisely of the lists
$$
                  x_i=f(ti)-f(i)=f(ui)-f(i).                    \tag{3}
$$
Indeed this is enough for orthogonality. Conversely if the two
primitives differ by a vector orthogonal to $F$, their difference
belongs to $D_t+D_u$, so they can be adjusted to coincide.
In (3) $f$ is constant on the cycles of $ut^{-1}$ with kernel
of the difference map of dimension $o(t,u)$. Thus
$$
       \dim R=c(t^{-1}u)-o(t,u),\qquad
       \dim F=d-c(t)-c(u)+o(t,u),\qquad
       \dim(F/R)=2g(t,u).
$$
In fact $R$ is the span of the rows for cycles of $K=t^{-1}u$
reading $+i,-ui$ at each step $i$. Taking coefficients $\lambda$
constant on $K$, the sum has coordinates
$\lambda_i-\lambda_{u^{-1}i}$. Take $f(i)=\lambda_{u^{-1}i}$
to obtain exactly (3).
Let $\pi$ sum the coordinates over each cycle of $p$ separately.
On $F\cap\ker\pi=F\cap A_p$, the forms $B_t$ and $B_u$ both
agree with $B_p$ by the radical calculation for the two plane
pairs. Thus this subspace has zero pairing with itself under $B$.
Its image modulo $R$ has dimension at most $g(t,u)$ since it is
contained in its orthogonal complement in the nondegenerate
quotient. It follows that
$$
              g(t,u)\le\dim\pi F-\dim\pi R.                    \tag{4}
$$
This estimate does not require a group pass.

## Application to the switched tree

The two endpoint equalities in the tree calculation give
$g(t,p)=g(q,p)=0$ by equality in both Euler inequalities.
Conjugation by $r$ preserves $p$, so $g(u,p)=0$ too.
The edges in the switched graph have endpoints indexed by
$\langle t,p\rangle$ and $\langle u,p\rangle$ orbits, using
$r$ to name the latter by $\langle q,p\rangle$ orbits.
Hence $\pi F$ consists of circulations on this graph, of
dimension at most $h-1$. The space $\pi R$ is precisely the span
of the projected walk rows. This proves the first bound in (1).

For the other bound use $tp^{-1},up^{-1},p^{-1}$ in place
of $t,u,p$. The first two plane hypotheses persist by interchanging
the cycle counts in the Euler inequalities. The orbits used
for the graph are unchanged. The new return is $p K p^{-1}$,
and both names $i,ui$ in each step are changed by $p$. Thus the
projected rows are literally the same. This proves (1). At a pass
$b=h-1$ by the tree criterion. For the claimed common orbit count
use $c(t)+c(u)=c(tp^{-1})+c(up^{-1})=d+1$.

## Integrating the labels

On the bipartite graph of $t,u$ cycles use an oriented edge
$i$ from $[i]_t$ to $[i]_u$. Take a spanning forest. For arbitrary
edge labels on the forest there is a unique set of potentials
as in (2) after pinning one vertex per component. Their induced
labels on all edges solve the walk equations by cancellation.

To see uniqueness on the other edges, use the graph on $K$
cycles whose edges are the sites joining their two appearances
in the walk lists. In each joint orbit it is connected since
$K,u$ generate the same orbits as $t,u$. Its edges outside the
first forest form a tree per orbit. Their number is right by
$g(t,u)=0$, and a disconnection would give a nonempty cut
supported on the first forest. Such a cut is a binary sum of
closed walks in that forest's ambient graph, impossible on a
forest. Eliminate these remaining edge labels using the walks
at leaves of the second tree inwards. This shows all labels
agree with the potential solution. Requiring the labels equal
on $p$ cycles gives exactly (2).

[Checks on the forms and projected walks](verify_switched_plane_pairs.py)
