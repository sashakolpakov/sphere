# Two systems of interval words in the modular mother

Choose two cyclic orders $P,Q$ of $4g$ distinct marks. The same
$g$ red pairs and $g$ blue pairs partition the marks in both orders.
In each order require each colour separately to be noncrossing.
Permutations act rightmost first. Require
$$
                         c(P^{-1}Q)=2g .                        \tag{1}
$$
Fixed points are allowed.

Put one letter at one end of each red pair and its inverse at
the other end. Ignore blue marks when reading a product. For each
blue pair $x,y$ impose just
$$
                        W_P(x,y)=W_Q(x,y),                     \tag{2}
$$
where $W$ reads from $x$ to $y$ in the indicated forward order.
Choosing the other direction in both orders inverts both words since
the full red word freely reduces to 1 in either order.

Count the simultaneous classes giving the trivial group in (2),
preserving colours and orders, and call the count $E_g$.
The orientation chosen on each pair is immaterial. Then
$$
                   D_g=E_g,
$$
where $D_g$ is the [compressed two-order count](removing-unmarked-gaps-from-two-full-orders.md).
In particular unbounded $\log(1+E_g)/g$ is equivalent to the sphere
lower bound. The input to (2) consists of just two marked circles,
with no auxiliary gap placements or unknown permutations on extra
positions. The group has exactly $g$ generators and $g$ relators.
One can interchange red and blue throughout.

Two separate templates of paired circles cost $\exp(O(g))$ choices
by the two Catalan counts in each. Hence it suffices to find two
templates admitting sufficiently many bijections of their red and
blue pairs, with end correspondences, subject to (1) and (2).
After fixing an origin on each, forgetting the origins loses at
most $(4g)^2$.

## From gaps to marks

Temporarily use symbols $h_i$ at the marks, pin one to 1, identify
the symbols at every pair, and take for $\gamma=P^{-1}Q$ the equations
$$
               \prod_{i\in C} h_i^{-1}h_{Qi}=1
                  \qquad(C\text{ a cycle of }\gamma).           \tag{3}
$$
The product follows the forward cycle order. Expanded from a
compressed record, each linear list of marks in a gap stays
consecutive in both orders. All marks except the last of each
list are fixed by $\gamma$, and the last marks carry the old
relative permutation. Thus the number of cycles is
$(4g-m)+(m-2g)=2g$ for $m$ old gaps. The fixed-point equations
identify consecutive symbols as required and the rest give the old
equations.

Conversely cut the expanded orders into maximal common runs by
keeping the steps $Pi=Qi$. There is a break since (1) excludes
$P=Q$. Each run becomes one gap and the induced relative permutation
has no fixed point. The number of gaps $m$ satisfies $m-2g\ge1$.
A pass under (3) forces the pairs on these gaps to be a forest.
Indeed the $2g$ pair identifications and $2g$ cycle equations have
binary rank $4g-1$ on a pass. Summing the cycle equations gives
the only dependence, so taking all pair identifications together
with the fixed-point equations gives independent rows. Thus the
compressed record meets all the requirements and the two operations
are inverse on isomorphism classes. It remains to compare (2) and (3).

## A connected permutation pair

Let $R$ interchange the two marks of every red pair and fix the
blue marks. Put
$$
                   U=PR,\qquad V=QR .
$$
Noncrossing gives $c(U)=c(V)=g+1$. In the bipartite graph of their
cycles give the $U$ shore the inverse rotation and the $V$ shore the
forward rotation. There is an edge per mark $i$ from its $V$ vertex
to its $U$ vertex, labelled $h_i$.

A circuit starting backwards on edge $Ri$ then reads edge $Qi$
forwards and continues backwards at $R\gamma i$. By red equality
its products give (3). The cycle sum vanishes modulo two separately
on every connected component. Thus a pass of (3) requires connectivity
by the single-dependence argument. If connected, the graph is plane
since $c(U)+c(V)+c(U^{-1}V)=4g+2$ by (1).

Connectivity also follows from a pass of (2). If disconnected
take arbitrary group values $l_i$ constant on each component,
not all equal. The increments $l_i^{-1}l_{Pi}$ and $l_i^{-1}l_{Qi}$
are identical since $l_{Pi}=l_{Qi}=l_{Ri}$. They are trivial at
blue marks and inverse at red partners. Hence they solve (2) by
telescoping, with at least one nontrivial red letter since $P$
is full.

## Exact group substitution

On the connected graph, the circuit products are trivial exactly
when there exist potentials $p_i,q_i$ constant on $U,V$ cycles
respectively with
$$
                           h_i=q_i p_i^{-1}.
$$
Indeed normalize on a spanning tree and eliminate the remaining
edge labels by the dual tree. Equivalently one may propagate the
potentials along paths since all closed products vanish. Fix both
potentials to 1 at the pinned mark. This makes them unique.
Red equality is now precisely
$$
                 p_i^{-1}p_{Pi}=q_i^{-1}q_{Qi}
$$
on red marks, with the common value inverted at the partner mark.
The increments are 1 at blue marks. At a blue pair $x,y$ the equality
$h_x=h_y$ says
$p_x^{-1}p_y=q_x^{-1}q_y$, exactly (2).
Conversely integrate the same red letters around $P,Q$ from the
pinned mark. Both total products are 1. For a red mark $i$, the
product from $i$ through $Ri$ inclusive freely reduces to 1 since
all interior red pairs are complete. Thus $p_{PRi}=p_i$ and
$q_{QRi}=q_i$. At blue marks the same identities hold by the
trivial increment. These are the required potentials and both
constructions are inverse in any group.

In fact a passing (2) always gives $c(P^{-1}Q)\le2g$ by connectivity
and the permutation cycle inequality. Thus in a lower construction
checking **at least** $2g$ cycles suffices. A necessary abelian test
is that the difference of the two signed red-by-blue crossing matrices
has determinant $\pm1$, by taking the exponent sums in (2).

[Word and rotation checks](verify_modular_interval_words.py)
