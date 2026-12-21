# Connected disagreement sets in the flag mother

Use the [short opposite returns](short-opposite-returns-in-the-flag-mother.md)
in the flag mother $\Gamma=A_4*_{C_3}S_3$. Write $c$ for cycle count,
including singletons, and multiply rightmost first. Fix $A,C$ and $B,C$,
where $C$ is a perfect matching. For $h$ commuting with $C$ put
$$
                     B_h=h^{-1}Bh,\qquad D_h=A^{-1} B_h.
$$
The support test uses the graph $G_h$ containing the $C$ pairs and
a clique on $F\cup AF$ for every $D_h$ cycle $F$. Given a second
alignment $g$ agreeing at the root, the nontrivial cycles of $h^{-1}g$
have to stay within components of $G_h$ induced on its support.

There are fixed pairs on arbitrarily large numbers $n$ of names
with $\exp(\Omega(n\log n))$ inequivalent alignments satisfying
all the following conditions.

* Each of the three pairs is transitive and plane, meaning that
  $c(U)+c(V)+c(U^{-1}V)=n+2$. Also $c(A)+c(B_h)+c(C)=n+2$.
* Every opposite return has length two. All alignments fix a common name.
* For **every ordered pair** of distinct alignments the entire support
  of $h^{-1}g$ is connected in $G_h$. The inverse permutations can
  also have connected disagreements on the fixed graph $G_1$.

Thus even pairwise connectedness in these specific graphs cannot
give the exponential upper bound. We compute the word group and
bound **all** alternative matchings at this cycle profile that
pass even the binary test.

## Two orders and an imprimitive action

Take two full cycles $s,t$ on $k\ge 2$ indices. On $4k$ names put
$$
 A=\prod_i(a_i\, b_i\, c_i\, d_i),\qquad
 C=\prod_i(b_i\, a_{s i})(c_i\, d_i),\qquad
 D=\prod_i(a_i\, b_i)(d_i\, c_{t i}),\qquad B=AD.
$$
The cycles of $B$ are the $b_i$ singletons, one cycle alternating
$a_i,c_i$ in reverse $t$ order, and the $d_i$ in forward $t$ order.
The $A,C$ and $A,D$ graphs on the indices each consist of a full circuit
and a loop per vertex. For $B,C$ the singletons meet the alternating
cycle and the latter meets the $d$ cycle. Thus the required pairs are
connected. Their plane equalities follow from
$$
 c(A)=k,\quad c(B)=c(AC)=k+2,\quad c(D)=c(C)=2k,\quad c(BC)=k .
$$
Indeed $BC$ has cycles $(a_i\,b_{s^{-1}i}\,c_i\,d_{t i})$.
For an involution $C$ one has $c(BC)=c(B^{-1}C)$ and similarly for $A$.

Keep $s$ fixed. Any permutation $p$ of the indices acts on the four
roles in the packets
$$
                    U_i=(a_i,c_i,d_i,b_{s^{-1}i})
$$
by $h_p U_i=U_{p i}$, preserving order inside a packet. This
homomorphism centralizes $C$. Replacing $B$ by $B_{h_p}$ just
replaces $t$ everywhere by $p^{-1}tp$. In $G_{h_p}$ each packet
is connected by the matching and the $A$ arrows, which belong to
the cliques. Contracting packets leaves in particular the edges
of $s$ and $p^{-1}tp$.

## A bounded-degree graph and many permutations

For every sufficiently large multiple $d$ of 12 there is a
simple connected graph $H$ of absolutely bounded degree on $d$
points and a set $\mathcal L$ of permutations fixing point 1
such that
$$
       |\mathcal L|\ge (d-1)!\,d^{-d/2},
$$
and the disagreement set for any distinct two members induces a
connected graph in $H$. The same holds for their inverses.

Use three independent uniform partitions into groups of size $r=12$.
There is an absolute $\delta>0$ such that the partitions can be
chosen so that every nonempty subset of size at most $\delta d$
meets a group in exactly one point. Indeed, a given set of size
$j\ge 2$ without a singleton intersection in a partition must
lie in at most $\ell=\lfloor j/2\rfloor$ groups. For $\delta<1/r$
the probability is at most
$$
 \binom{d/r}{\ell}(r\ell/d)^j
 \le (e r j/(2d))^{j/2}.
$$
Cubing and summing over the sets of size $j$ gives at most
$(K\sqrt{j/d})^j$ for an absolute $K$. Choose $K\sqrt\delta<1/2$.
Summing from 2 to $\delta d$ tends to zero by the summable geometric
majorant. A singleton itself already works.

Make each group a clique. Add edges so that any disjoint sets of
size at least $\delta d$ have an edge between them. For example
add the undirected edges of $L$ independent uniform permutations.
The probability of missing any such pair is at most
$3^d\exp(-L\delta^2d)$, so an absolute $L$ suffices. Add a spanning
path as well.

For every permutation fixing 1 record the sum of its values modulo
$d$ on every group, and do the same for its inverse. There are at
most $d^{6d/12}$ possible records. Take a largest class. A disagreement
set cannot meet any group in just one point since the $d$ symbols
have distinct residues. Each connected component of the disagreement
set inherits this property by the cliques. Thus each component has
more than $\delta d$ points, and the added edges rule out two
components. This proves both claims simultaneously.

## Putting the permutations into the two orders

Take $w$ at least the degree bound of $H$, an absolute constant.
Use $k=wd$ indices $(i,r)$ with $1\le r\le w$. Each $\sigma\in
\mathcal L$ acts as $p(i,r)=(\sigma i,r)$. For $s$ take an Euler
circuit of the graph obtained by doubling each edge of $H$. A
vertex appears as a departure as often as its original degree.
Pad each to $w$ appearances by consecutive repeats, and use one
distinct index $(i,r)$ per appearance of $i$. Let $t$ read the
$w$ indices of a point consecutively in role order, then move on
to the next point in numerical order.

In every conjugate $p^{-1}tp$ the $w$ roles of any one point
still occur consecutively. A disagreement set of two alignments
is the union of all $w$ packets at every point of disagreement.
These packets connect within each point via the conjugate of $t$.
The $s$ edges connect the points by the induced subgraph of $H$.
The proof for the inverse disagreements in $G_1$ uses the inverse
records instead. The whole first point is fixed. Different $p$ give
different $B_{h_p}$, since a centralizer element of $t$ fixing one
index is trivial. Simultaneous naming costs at most $4k$ by
transitivity of $A,C$. This proves the asserted growth.

## The exact word group

In the [two-letter equations](one-free-involution-in-the-flag-mother.md)
write $u_i$ for the $A$ letters, $z_i$ for the singleton $B$ letters,
and $v,w'$ for its two long cycles in the order listed above.
Pin $u_1=v=1$ at $a_1$ (using any one index as 1). The equations are
$$
                u_i z_i=u_{s i}v,\qquad u_i v=u_i w'.
$$
Thus $w'=1$ and $z_i=u_i^{-1}u_{s i}$. The group is precisely
$F_{k-1}$ on the remaining $u_i$. The obstruction persists for
every choice of the two orders.

## A bound allowing arbitrary changes to the matching

Fix $A,B$ on $n$ names. Vary the matching $C$ subject to connected
plane pairs $A,C$ and $B,C$, and the binary requirement that
$$
 fA=f,\quad gB=g,\quad (f+g)C=f+g
      \quad\Longrightarrow\quad f,g\text{ constant}.             \tag{1}
$$
These conditions hold for every pass of the two-letter test.
In the graph on $B$ cycles with one edge per pair of $C$, retain
only nonbridges, including loops. Let $b$ bound the number of
vertices incident to retained edges. The number of matchings is
at most
$$
                            K^n b!                               \tag{2}
$$
for an absolute $K$. The same holds with $A,B$ exchanged.

The retained edges connect all the $A$ cycles in their own graph.
Indeed let $f$ be any binary function on the $A$ cycles equal
at both ends of every retained edge. Place the value $f_i+f_{Ci}$
on each $B$ edge. It is supported on bridges and thus is the
difference of a function $g$ on the $B$ vertices. To construct
$g$ contract the components after deleting bridges and integrate
on the remaining tree. Equation (1) now forces $f$ constant.

Specify the subset of names in the retained edges. The induced
rotation on these slots is the first return of $B$. Its retained
graph with these rotations is plane on each component by edge
deletion. Specify the anonymous components as a list of rooted
plane maps in $O(n)$ bits. For example mark a spanning tree in
each, give its plane tree word, distribute other ends in its
corners, and give their noncrossing matching after contracting
the tree. Single-vertex components use one corner before adding
the other ends. Sizes and roots also fit in the bound. Matching
the anonymous vertices to their known cycles costs at most $b!$.
Matching their cyclic starts costs at most the product of the
positive retained degrees, at most exponential in their sum.
This determines every retained pair.

In the connected retained graph on $A$ cycles choose a deterministic
spanning tree. Its transpositions applied to $A$ produce a single
known cycle. The remaining pairs are noncrossing in this order since
every further transposition must split a cycle to attain plane
equality. Thus even the entire remaining matching costs $O(n)$ bits,
proving (2).

A singleton $B$ cycle can only be incident to a bridge. Consequently
$b\le2$ for **every** possible repair keeping the above $B$ cycle type.
Even allowing $A,B$ to vary over connected plane pairs costs only
exponentially many anonymous pairs by the same plane-map count.
In particular retaining all the order information while passing
the group test requires changing more than the incidence of the
matching. A superexponential family in this reduction must have
unbounded $b\log(2+b)/n$ on both sides along a common subsequence.

[Checks](verify_connected_disagreements.py) verify the three pairs,
the agreement graphs, the character dimension and the bridge argument.
