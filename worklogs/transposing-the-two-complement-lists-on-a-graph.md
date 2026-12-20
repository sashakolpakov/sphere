# Transposing the two complement lists on a graph

Use the [two-complement criterion](two-independent-complements-in-the-six-return-mother.md)
for the free mother with six returns. Permutations act rightmost first and words
are read in traversal order. Let $S$ be a long cycle on $m$ sites, with
$$
 P,P'\le S,\qquad D\le P^{-1}S,\qquad D'\le(P')^{-1}S,\qquad
 \lambda P'\lambda^{-1}=P.
$$
Here $\le$ is the shortest transposition prefix relation. Set
$$
 E=D'D^{-1},\qquad J=E^{-1}(P')^{-1}P,\qquad
 \mu=\lambda E,\qquad \nu=\mu J=P^{-1}\lambda P.
$$
Write $W(A;r)=1$ for the products of the $r_i$ in forward order around
every $A$ cycle. The original test over any group $K$ is
$$
              s_{Pi}=s_i,\qquad W(\lambda;s)=W(\mu;s)=1.       \tag{1}
$$

## Numerical assumptions

Write $\mathcal T,\mathcal F,\mathcal F'$ for the partitions into orbits of
$(P,P',E),(\lambda,E),(\mu,J)$ respectively, and $t,F,F'$ for the numbers of
parts. Put $k=c(P)$. Use three checks.

* $\lambda$ preserves each $\mathcal T$ part setwise.
* $c(\lambda)+c(\mu)+c(E)=m+2F$.
* $c(\mu)+c(\nu)+c(J)=m+2F'$.

These checks are necessary for a pass, since they follow from full binary
rank of (1) by the [two plane equalities](counting-conjugators-by-the-common-block-orbits.md#binary-rank-forces-both-plane-equalities).
We use also the [exact balance](counting-conjugators-by-the-common-block-orbits.md#exact-balance-of-the-two-comparisons),
valid even before the checks,
$$
                         |E|+|J|=2(k-t),                       \tag{2}
$$
with $|A|=m-c(A)$. Below we assume the three checks, without assuming
full rank or knowing whether (1) passes.

## Transpose

Make a bipartite graph $\Gamma$ with vertex classes $\mathcal F,\mathcal F'$.
It has two sets of directed edges.
$$
 \begin{array}{cll}
 d_i:\mathcal F(i)\to\mathcal F'(i)
      &\text{one edge per }\mu\text{ cycle},&d_{\mu i}=d_i,\\
 u_i:\mathcal F'(P^{-1}i)\to\mathcal F(i)
      &\text{one edge per }\lambda\text{ cycle},&u_{\lambda i}=u_i .
 \end{array}
$$
These are well defined since $P^{-1}\lambda=\nu P^{-1}$. Use one word per
$P$ cycle. Its consecutive edges are
$$
            d_i\, u_{Pi}\, d_{Pi}\, u_{P^2i}\cdots ,
       \quad\text{equivalently}\quad W(P; d_{P^{-1}i}u_i)=1.     \tag{3}
$$
Fix the labels on any spanning forest of $\Gamma$ to one.

**The resulting graph has $t$ components and $k$ remaining edges. Its
$k$ relations (3) give a presentation isomorphic to (1).** In particular
one can prove normal generation on either side, even over noncommuting
targets. The two word lengths in total are both $2m$ before the tree pins.
A chosen forest allows elimination of whole letters, including every
occurrence of each chosen edge.

## A plane graph before identifying the edges

First use one vertex per $E$ cycle and one per $J$ cycle. Use the same edge
formulas with these vertices and keep a separate edge for every site in
each direction. Call this graph $\Delta$. Its components are the orbits of
$E,J,P$, which are exactly $\mathcal T$ since $P'=P J^{-1}E^{-1}$.
Indeed each $d_i$ links the two vertices of the same site, and each
$u_{Pi}$ links the $J$ vertex of $i$ to the $E$ vertex of $Pi$.
Passing to $\Gamma$ does not merge components because $\lambda$ preserves
the parts. Now (2) and the two plane checks give
$$
 c(\lambda)+c(\mu)-F-F'+t=k
$$
by averaging, proving the count of remaining edges.

At each $E$ vertex use the cyclic order
$(u_i,d_i,u_{Ei},d_{Ei},\ldots)$, and at each $J$ vertex use
$(d_i,u_{Pi},d_{Ji},u_{PJi},\ldots)$. In the edge names here each
occurrence denotes the end at that vertex. Following the directed edges
and turning to the next end reads (3). Following the opposite rotation
on directed edges reads
$$
                W(P';d_{E^{-1}(P')^{-1}i}u_i)=1.               \tag{4}
$$
Indeed after $u_i$ this turn uses $d_{E^{-1}i}$ and then
$u_{P J^{-1}E^{-1}i}=u_{P'i}$. The ordinary rotation circuits in
the backward direction reverse those walks. There are $2k$ circuits,
$2m$ edges and $c(E)+c(J)$ vertices. Equation (2) gives Euler equality
on all components.

Read (3) on $\Delta$ by copying each label from $\Gamma$. The opposite
list (4) follows automatically since $d_{E^{-1}i}=d_{\lambda i}$,
$u_i=u_{\lambda i}$ and $\lambda P'=P\lambda$. Thus every solution
of (3) integrates to potentials $y_i$ constant on $E$ cycles and $y'_i$
constant on $J$ cycles, with
$$
                d_i=y_i^{-1}y'_i,\qquad
                u_i=(y'_{P^{-1}i})^{-1}y_i.                    \tag{5}
$$
For the integration rule, normalize labels on a spanning tree of each
component to one by vertex changes. The remaining edges connect the
rotation circuits as a tree. Indeed this circuit graph is connected
after contracting the spanning tree, and Euler equality gives one fewer
remaining edges than circuits. Peeling its leaves sets every remaining
label to one. Undoing the vertex changes gives (5), unique up to one
common left factor per component.

## The inverse labels

Given (5), put
$$
                 s_i=y_{\lambda^{-1}i}y_i^{-1}
                      = y'_{\mu^{-1}i}(y'_i)^{-1}.              \tag{6}
$$
The second expression follows because $\mu^{-1}=E^{-1}\lambda^{-1}$,
$y$ is constant on $E$ and $d$ is constant on $\mu$. Both lists telescope.
By the $J$ invariance of $y'$ the second expression at $P^{-1}i$ is
$$
 s_{P^{-1}i}=y'_{\nu^{-1}P^{-1}i}(y'_{P^{-1}i})^{-1}
            =y'_{P^{-1}\lambda^{-1}i}(y'_{P^{-1}i})^{-1}.
$$
This equals $s_i$ by (5) and $u_{\lambda^{-1}i}=u_i$.

Conversely suppose (1) holds. It gives $W(\nu;s)=1$ by $P$ invariance.
Apply [plane integration](double-cosets-along-permutation-paths-in-the-mother.md#the-group-and-the-action)
to the identical lists on $(\lambda,\mu)$ and on $(\mu,\nu)$.
For the first pair obtain $s_i=f_i^{-1}f_{\lambda i}=f_i^{-1}f_{\mu i}$.
Then $y_i=f_{\lambda i}^{-1}$ is constant on $E$ and gives the first
expression of (6). The second pair likewise gives $y'$ constant on $J$
and the second expression of (6). Equating the expressions proves
$d_{\mu i}=d_i$ in (5). Equating $s_i$ with $s_{P^{-1}i}$ as above
proves $u_{\lambda i}=u_i$. The words (3) telescope since
$d_i u_{Pi}=y_i^{-1}y_{Pi}$.

For precision about basing, the choices of $y,y'$ from (1) differ by
right factors at the $\mathcal F,\mathcal F'$ vertices. This is exactly
the change $z\mapsto l^{-1}zr$ for an edge from a vertex with factor
$l$ to one with factor $r$. Normalize a spanning forest of $\Gamma$
and set one chosen potential to one in each $\mathcal T$ part.
This is possible and unique by propagation from the chosen vertex of
$\Gamma$, with the root factor prescribed by that potential. Conversely
use these same base potentials for (5) on $\Delta$. Both passages now
return the identical labels, with no remaining conjugacy, by the respective
uniqueness assertions. All formulas are word substitutions, so applying
them to the presented groups gives the claimed isomorphism.

## A restriction on the banks

This additional consequence of (1) needs neither the numerical checks
nor the balance. Let $\mathcal G$ be the orbits of $(P,\lambda)$.
For each part $g$ take the cyclic group generated by $q_g$ of order
the gcd of the lengths of its $P$ cycles. Use the free product of these
cyclic groups, with an order-one factor interpreted as trivial. Basing at
one site, form the prefix values
$$
                       x_{Si}=x_i q_{\mathcal G(i)} .
$$
These are consistent around $S$, and
$$
                       x_{Pi}=x_{P'i}=x_{Si}.
$$
Indeed the product around each $P$ or $P'$ block is one, since
$\lambda$ identifies the two block systems within each part. A complete
noncrossing system of blocks has product one by deleting consecutive
innermost blocks. The open interval from a site to the next site of
its block is such a complete system, proving the identities.

Put $y_i=x_{Si}$. Then $y$ is constant on $P^{-1}S$ and $(P')^{-1}S$
cycles, so it is constant on $E$. The values
$s_i=y_{\lambda^{-1}i}y_i^{-1}$ telescope in both lists. They also equal
$x_{\lambda^{-1}i}x_i^{-1}$ since the two right increments agree.
Using $x_{Pi}=x_{Si}$ and its primed counterpart gives $s_{Pi}=s_i$.
Consequently on a pass $\lambda$ preserves the actual $x$ values.

In particular, if all blocks have size $d$, map every factor generator
to $1$ in the additive group $\mathbb Z/d$. Numbering sites along $S$,
$\lambda$ preserves residues modulo $d$ pointwise. For two-site blocks
this excludes every interchange of the odd and even banks.

[Checks of the graph, the two integrations and the bank restriction](verify_transpose_complements.py)
