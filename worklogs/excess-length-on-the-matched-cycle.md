# Excess length on the matched cycle

Use [the three independent column permutations](minimum-length-column-permutations-on-the-matched-cycle.md).
Thus $rM$ is full on $2d$ cells, $n=24d+1$, and the columns are
$L_j\tau_j$ with
$$
                   h=\sum_j(n-c(\tau_j))=d+s.
$$
Write $A',C'$ for the resulting coefficients.

**Theorem.** Suppose the coefficient action is transitive,
$c(A')+c(C')+c(A'C')=n+2$, and the positive presentation has
trivial binary character space. Then $s\ge0$, and the number of
records consisting of the oriented matching and the three
permutations is at most
$$
                              K^d d^{O(s)}                         \tag{1}
$$
with absolute constants. This applies in particular to group $C_3$
with the coefficient equality. For $s=O(d/\log d)$ the count is
exponential. The estimate still allows a factorial scale for
linear excess.

We use the directed path factorization of each permutation cycle
and the three cycle products in the
[minimum-length proof](minimum-length-column-permutations-on-the-matched-cycle.md#cycle-rank-with-repeated-rows).
They have $4h$ transpositions in total, counting every occurrence.
Keep the roles, retained classes and four incidences of
[the visit-name proof](exponential-recovery-for-mixed-column-exchanges.md).

## The rank budget

The row and letter graphs on the $d$ pairs and ground are
connected. Indeed the left and right binary nullspaces of the
original matrix have dimension $d$, and the two lists of path
differences project to the incidence columns of these graphs.
A missing rank would leave a nonzero binary null vector after
the changes. This also gives $h\ge d$.

For each of the three cycle products, make a graph on the original
cycles of its last factor $A,C,D$ with one edge per transposition,
as in [the rank proof](mixed-column-exchange-rank.md). Write $r_i$
for its rank and $m_i$ for the number of merges in the actual
order, so $m_i\ge r_i$. Write $r_*$ for the rank in $C,D$ after
identifying all ignored cycles to one vertex. We have
$$
 2d\le r_*\le r_C+r_D\le m_C+m_D\le 2d+2s,
 \qquad m_A+m_C+m_D=2d+2s.                                     \tag{2}
$$
For the first inequality keep just the $d$ path edges of a row
spanning tree. The exchange rank proof with repeated rows applies
to this subset. Its rank argument uses the row tree alone. Adding
back the other edges cannot lower rank. The last equality follows
from the original and final coefficient sums being equal.

## Two sheets with up to $s$ independent discrepancies

Use the actual names in
[the four incidence comparisons](exponential-recovery-for-mixed-column-exchanges.md#names-at-the-four-incidences).
For binary assignments constant on these links, let $w_v$ be
the bit of visit $v$. We claim that the vectors
$$
                          (w_v+w_{Mv})_{v}                        \tag{3}
$$
span a space of dimension at most $s$.

Lift $P$ by adding $p(12v+11)=w_{rv}+w_{Mv}$ and zero elsewhere.
Lift $\alpha$ and the path transpositions without sheet changes.
The comparison argument applies verbatim through the construction
of row and letter bits $f,g$. Indeed its three potentials are
preserved for every path transposition, even in reverse order.
The doubled cycle counts force two coefficient orbits, and the
differences under $Q'(P')^{-1}$ vanish by the binary character
hypothesis. Thus for the sheet change $\epsilon_j(x)$ on the
**original** incidence in row $x$ of column $j$,
$$
            f(\tau_j^{-1}x)+g(L_j x)=\epsilon_j(x).              \tag{4}
$$

Put $b_j(x)=f(x)+f(\tau_j^{-1}x)$. Its sum on each permutation
cycle is zero. Write this vector uniquely in the basis of endpoint
differences of the chosen paths in that column. Combining the
columns gives $h$ coefficients.

Choose a row spanning tree and set its $s$ complementary
coefficients to zero. All the coefficients must then vanish.
At a leaf away from ground only one path edge can give a nonzero
$b_j(x)$ among the incidences of that $\mathcal R$, and at just
one port. On those rows $\epsilon_j(x)=0$. By (4) all the other
ports give equal row and letter bits, since there $b_j(x)=0$.
The internal incidence graph stays connected on removing one
port, so its missing row and letter bits agree too. Thus the
possible discrepancy vanishes and the tree edge has zero
coefficient. Prune and repeat.

With all $b_j=0$, equation (4) holds for the original columns
using $f(x)$. As in the two-sheet proof, $f$ is constant per
cell, agrees on matched cells and $f_v+w_v$ is constant along
$rM$. This makes (3) zero. All incidence conditions and (4)
are linear in the bits. On their joint solution space the map
(3) therefore factors through the $s$ complementary coefficients.
Every link assignment has an extension to $f,g$, proving the
dimension claim.

## At most $5s$ extra names

Form $J$ using the actual pair at every end active in either
graph and a fresh root vertex at each inactive end. In one
component let $q$ be the number of pair vertices, $t$ the number
of roots and $e$ the number of edges. Then $e\ge q$. A spanning
tree of the row graph assigns one parent edge to each pair,
and that edge belongs to its component of $J$. Thus
$$
                  \sum (e-q)=s,\qquad t\le 1+e-q.               \tag{5}
$$
An edge with both ends inactive forms a component with two roots
and no pair vertex. Remove these edges from $J$, recording both
actual row numbers directly, at cost $n^{O(s)}$. They have no
retained contacts and account for one unit of excess each.
Their two inactive ends must have equal bits in the actual link
system, one linear constraint per such edge. Below let $s_0$ be
their number. In (5) the sum over the remaining components is
$s-s_0$.

In each remaining component build the link graph of the visit-name
proof, with a separate symbol for each root even for repeated rows.
Let $b$ count its connected components containing a name symbol,
including the root symbols. Components of retained classes alone
need no names. We show
$$
                               \sum(b-1)\le5s.                    \tag{6}
$$

First take the ordinary rooted trees ($e=q,t=1$). Every child
is active in both graphs at its incoming edge. Indeed in each
graph the $k$ vertices of a child subtree have just $k$ incident
edges available toward their spanning tree, including the
incoming one. As before, adding a child gives two rank increments
after the ignored cycles are collapsed. Both child names link to
old names except possibly at a third rank increment. Hence $b-1$
is at most the rank of that tree's collapsed graph minus $2q$.
These surpluses total at most $2s$. To check this, the collapsed
graphs for distinct components intersect only at ground. Each
remaining component also has rank at least $2q$, by keeping the
edges of the row spanning tree assigned to its $q$ vertices and
using the rank argument on that component. The bound follows
from (2).

Let $\mathcal U$ consist of all the other remaining components.
Those with $e=q$ have no roots. By (5) the others have at most
$2(s-s_0)$ roots in total. Take independent bits on all the
name-containing link components in $\mathcal U$, and put zero
on any other retained classes there. This gives $\sum_{\mathcal U} b$
parameters. Extend to each ordinary rooted tree by using a
constant bit on it. The bit points to the bit of the actual
visit of its one root. Follow these arrows to a prescribed bit
in $\mathcal U$, or assign zero to a directed cycle of trees
and propagate back. This extension is linear.

To satisfy the actual link equations it now suffices to impose
one equality at each root in $\mathcal U$ and one for each
removed edge. These cost at most $2(s-s_0)+s_0$ dimensions.
Requiring all mate differences (3) to vanish loses at most $s$
more. The surviving assignments are constant on the name symbols
of each component in $\mathcal U$, because mates agree and each
edge carries at least one direct $A$ link. Thus their dimension
is at most $|\mathcal U|$. Adding the rooted-tree bound proves
(6).

## Encoding the excess

Store the abstract components and their marks as in the
[exponential decoder](exponential-recovery-for-mixed-column-exchanges.md#an-exponential-record).
A spanning tree per component costs $O(d)$ bits altogether,
since $h\le 3(n-1)$. The number of edges outside a component's
tree is $1+e-q-t$, at most $1+e-q$. One such extra edge per
component costs only two vertex marks. Store the at most $s$
additional edges by endpoint indices. Record the directed paths
and the local tie marks as in the minimum-length proof.
Use one minimum-name seed per component as before. For every
other name-containing part of its link graph supply one actual
name in a deterministic order, at cost $(2d)^{5s}$ by (6).

The following changes handle the three coefficient graphs.

* For $A$ and for the giant component of $C$, use the ordered darts
  of the visit-name proof. In either connected graph with $v$
  vertices, $e$ edges and $m$ merges, the final number of cycles
  is $e-v+2-2u$, where $u=m-(v-1)\ge0$. By (2) the sum of these
  $u$'s is at most $2s$. The case without darts is immediate.
  Apply the disjoint dart swaps of a spanning tree first. On the
  resulting single cyclic order $\sigma$ there are $l=e-v+1$
  remaining swaps forming a matching $B$ with $l+1-2u$ cycles
  of $B\sigma$. The graph on these last cycles using the edges
  of $B$ is connected, since $\langle B\sigma,B\rangle$
  contains $\sigma$. Select its spanning tree of $l-2u$ edges.
  Undoing those swaps joins the cycles into one. Thus storing
  the other $2u$ swaps explicitly gives a known single order on
  which the tree swaps all split. Encode those by a noncrossing
  matching. Positions and coincident dart orders cost $O(d)$
  bits as before, plus $n^{O(s)}$ choices for the explicit swaps.
* In $D$, let $k$ count the distinct ignored classes in a
  connected component. Identifying ignored vertices lowers the
  rank by $\max(k-1,0)$ there. By (2), at most $4s$ ignored
  vertices in total belong to components with $k\ge2$. Each
  ignored $D$ cycle has at most two sites, of bounded incidence
  multiplicity by the directed path convention. Supply the actual
  names at all these exceptional ignored contacts directly.
  All other paths between ignored ends still use a single
  ignored class and follow the old visit rule.

These records propagate every name and recover all path edges,
including the removed edges. Closing the directed paths gives the
three column permutations and proves (1).

[Checks of mate differences, symbol components and dart forests](verify_matched_cycle_excess.py)
