# Erasing generator names in a complete fold

Use the [opposite graph of a complete fold](visible-links-in-complete-folds-of-the-cubic-mother.md)
in the flag mother $\Gamma=A_4*_{C_3}S_3$. We count up to simultaneous
conjugation. For $k$ generators there are $k+1$ word circuits and
$2n$ darts. The opposite poles of generator $x$ each have $2d_x$
darts. Thus $\sum_x d_x=n/2$. We require the opposite graph properties
recalled below. They follow in the complete two-vertex fold with
$k+1$ words. Normal generation alone is insufficient for this argument.

**Result.** For any division of the generator names into sets
$A,B$, put $h=|B|$. The log count, maximizing over the specified
range of inputs, is at most a constant times
$$
 n+\sum_{x\in A}d_x\log(2+d_x)
 +\log(2+n)\sqrt{h\left(n+\sum_{x\in A}d_x^2\right)} .               \tag{1}
$$
This gives an exponential bound whenever $\sum d_x\log(2+d_x)=O(n)$.
In particular it removes the previous restriction $d_x\le3$ for
**every fixed** maximum degree. With no degree hypothesis the
count is at most
$$
                  \exp\big(O(n\sqrt{\log(2+n)})\big).               \tag{2}
$$
One may use the best division separately on every input.

For (2) take $A=\{x:d_x\le 2^j\}$ for $1\le j\le b$, with
$b=\lceil\sqrt{\log_2(2+n)}\rceil$. The middle term of (1) is
$O(nb)$. The sums over $j$ of the following two quantities are
both $O(n)$ by geometric summation.
$$
    X_j=2^{-j}\left(n+\sum_{x\in A}d_x^2\right),\qquad
    Y_j=2^j |B|.
$$
Choose $j$ with $X_j+Y_j=O(n/b)$ and use
$\sqrt{X_jY_j}\le (X_j+Y_j)/2$.

## The two permutation records

On the darts let $\rho$ rotate the poles, $\alpha$ pair the links
and $\psi$ exchange opposite poles by cyclic order, allowing
reversal. The rotation $(\rho,\alpha)$ is connected and plane.
In the [opposite graph construction](visible-links-in-complete-folds-of-the-cubic-mother.md#a-second-plane-graph-recorded-without-its-letters)
there is a local matching $\theta$ inside each pole commuting
with $\psi$. Each of the three matchings exchanges entering and
departing darts. On entering darts put
$$
                   C=\alpha\theta,\qquad I=\theta\psi.
$$
The graph $G$ has vertices the $C$ cycles, with their displayed
orders, and edges the transpositions of $I$. It is plane and
connected of rank $k$. Reading the signed pole at the starting
visit along each oriented edge maps its based loop group onto
$F_k$.

Encode $G$ without the generator names, by a rooted ordered spanning
tree and noncrossing complementary edges, with a bit per edge for
membership in $B$. This costs $O(n)$ bits. Name each departing dart
by its entering partner under $\theta$. Consequently all three
matchings are known before finding any poles. The equations
$\alpha\theta=C$ and $\theta\psi=I$ on entering darts determine
the other two matchings once $\theta$ is fixed.
It remains to find $\rho$.

## Removing many visits at once

Initially make only these links visible on the dart set.
$$
                  \alpha,\qquad\theta_A,\qquad\psi_B .
$$
Adding **at most $h$** selected $\theta_B$ links gives the same
components as adding all $\theta_B$ links. This uses the number of
erased names, irrespective of their total number of visits.

Indeed let $I_B$ keep the $B$ transpositions, fixing the other
entering darts. The visible components are indexed by cycles of
$CI_B$, whereas with all $\theta_B$ they are indexed by the
orbits of $C,I_B$. Write $G_B$ for the corresponding spanning
subgraph of $G$. In multiplying $C$ by the transpositions of
$I_B$, use a spanning forest of $G_B$ first. Each of these steps
joins two cycles. Each remaining transposition increases the
cycle count by at most one. Thus
$$
             c(CI_B)-\#\operatorname{orb}(C,I_B)
                      \le \beta(G_B)\le h .                       \tag{3}
$$
For the second inequality, the map on binary cycle spaces given
by the generator readings is onto $\mathbb F_2^k$ and its source
has dimension $k$, so it is injective. The cycle space of $G_B$
maps into only $h$ coordinates. Choose any forest of the required
additional identifications. Their endpoints are already known
through $\theta$ and can simply be marked.

From here, compare darts of $A$ in one visible component. Whenever
they belong to the same pole, join their $\psi$ images. Exhaust
these comparisons in any order. There is no restriction that
comparisons be locally drawable next to one another.

**All darts become connected.** The initial components after (3)
are precisely the vertices obtained by contracting $G_B$. On the
remaining edges the directed comparisons are exactly the folds
identifying targets at a common source with the same signed
label, in both directions. Setting the $B$ generators to one
preserves surjectivity onto $F_{|A|}$, and every fold preserves
the loop image. At closure, suppress duplicate arrows. In this
deterministic graph adjacent inverse letters must backtrack,
so every generator has a one-edge closed walk at the basepoint.
No other vertex can be reached. If $A$ is empty this is immediate
from connectivity of $G$.

## Reading the comparisons

Use an auxiliary graph $J$ with all $\rho$ edges, all $\alpha$
edges, the $\psi_B$ edges, and a new centre joined to each dart of
its pole for each pole of $A$. Write $p(i)$ for this centre when
defined. The graph has $O(n)$ vertices and edges. We claim that
its vertices admit distinct integer addresses $a$ in a consecutive
interval such that
$$
      \sum_{ij\in E(J)}\log(2+|a(i)-a(j)|)
$$
is at most a constant times (1).

Given this claim, send only differences on the listed edges,
in a fixed order at each dart, using self-delimiting signed
integers. For $\rho$ the target is unknown. For the stars the
name of the centre is also unknown. Write $b_i=a(p(i))-a(i)$.
The difference across a known $\theta_A$ link $ij$ is $b_i-b_j$.
Send also the differences for the selected links in (3) directly
at cost $O(h\log(2+n))$, absorbed by (1).

In every visible component integrate differences from an arbitrary
origin as in [relative addresses](relative-addresses-and-all-directed-folds-in-the-flag-mother.md#relative-addresses-for-partly-known-graphs).
For two visible darts of $A$ in it one can compare
$a(i)+b_i$ with $a(j)+b_j$ since the unknown translation cancels.
Equality is exactly the same-pole test. The new link from $\psi i$
to $\psi j$ has known difference $b_{\psi i}-b_{\psi j}$. After
closure all addresses are available up to one translation, so
each outgoing $\rho$ difference identifies its target. This
recovers the original signed rotation, with a bit per generator
if its positive direction is marked.

## Pricing the differences

Use graph Euler genus, allowing either sign of a cyclic
correspondence. The graph $J$ has Euler genus at most $2h$.
Indeed replace each vertex of the given plane rotation by its
cyclic list of darts. For each pole in $A$ add its centre and
the spokes in this cyclic order. For each pair in $B$, the
two corresponding lists and the matching between them form
a prism with the two prescribed end cycles. Identifying these
ends to the two reserved face boundaries costs at most two in
Euler genus, with either orientation. Equivalently in signed
rotations this removes two boundary circuits and replaces them
by the quadrangle circuits along the matching, as many new
circuits as new edges. Importantly the many $\theta_B$ chords
are absent from $J$.

Here is the edge count for reducing this graph to a planar
one. Put $M=\sum_{v\in V(J)}\deg(v)^2=O(n+\sum_{x\in A}d_x^2)$.
When $h>0$, replace each vertex of degree $d$ by a $d$ by $d$
grid with its incident ports attached in order along one side.
This preserves the Euler genus bound by the rotation order.
Use the [planarizing subgraph bound, Erickson, Lecture 22, pp. 3–4](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/22-planarization.pdf)
on this expanded graph. It gives $O(\sqrt{hM})$ vertices whose
deletion leaves a planar graph. To apply the triangulated version,
take the induced rotation with its boundary circuits capped,
and subdivide and triangulate the faces at linear total size.
One may use two flag subdivisions to separate repeated incidences.
Charge a deleted subdivision vertex on an old edge to one endpoint
and ignore deletions off the old graph. If the size is $O(h)$
the same bound follows by deleting everything.

In a grid with $s<d$ deletions one whole row and all but at most
$s$ columns survive. Thus at most $s$ terminals need be discarded
to leave all the others connected. If $s\ge d$ discard them all.
Contracting the surviving connected pieces now gives a planar graph
on the original vertices after removing $O(\sqrt{hM})$ edges.
For $h=0$ no edges need removal.

On this planar graph the
[variable degree layout](counting-by-the-excess-rank-of-a-flag-subgroup.md#naming-all-the-folded-edges-before-finding-the-matching)
costs $O(n+\sum_{x\in A}d_x\log(2+d_x))$. To recall the argument,
recursively place the pieces at a balanced planar separator in
consecutive intervals. At size $m$, the $O(\sqrt m)$ separator
vertices of degree at most $m^{1/4}$ charge
$O(m^{3/4}\log(2+m))$ bits, summable by charging the vertices
of each subproblem equally. At larger degrees a cut edge costs
$O(\log(2+d))$ at a separator endpoint of degree $d$ and is
charged only once. Adding back the removed edges at the full
logarithmic price proves the claim and (1).

[Checks of the erasure bound and asynchronous reconstruction](verify_erasing_generator_names.py)
